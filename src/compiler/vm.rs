use super::{
    bignum::BigInt,
    diagnostic::{Diagnostic, DiagnosticCode},
    ivm::{answer, bin, cmp, Inst, IvmProgram, Op, I13_FRAME_LIMIT},
    source::Span,
    trace::{TraceEvent, TraceScope},
    validator,
};

#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Value {
    Number(f64),
    Function(usize),
    /// A bounded array, held as a handle into the per-run arena (keeps `Value: Copy`).
    Array(usize),
    /// An arbitrary-precision integer, held as a handle into the per-run bignum arena.
    Bignum(usize),
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct VmConfig {
    pub step_limit: u64,
    /// Optional stricter execution ceiling for tests/hosts. The canonical I13
    /// ceiling can never be raised above I13_FRAME_LIMIT.
    pub frame_limit: usize,
}

impl Default for VmConfig {
    fn default() -> Self {
        Self { step_limit: 8_000_000, frame_limit: I13_FRAME_LIMIT }
    }
}

#[derive(Debug, Clone, PartialEq)]
pub struct VmResult {
    pub globals: Vec<Option<Value>>,
    /// Per-global decimal strings for bignum-valued globals (resolved before the arena is dropped,
    /// since a `Value::Bignum` handle is only meaningful during the run). `None` for non-bignum slots.
    pub bignum_globals: Vec<Option<String>>,
    pub steps: u64,
    pub peak_stack: usize,
    pub max_call_depth: usize,
}

impl VmResult {
    pub fn global_number(&self, program: &IvmProgram, name: &str) -> Option<f64> {
        let slot = program.globals.iter().position(|n| n == name)?;
        match self.globals.get(slot).copied().flatten()? {
            Value::Number(value) => Some(value),
            Value::Function(_) => None,
            Value::Array(_) => None,
            Value::Bignum(_) => None,
        }
    }
}

#[derive(Debug, Clone, PartialEq)]
pub struct DebugFrameSnapshot {
    pub scope: TraceScope,
    pub pc: usize,
    pub stack: Vec<Value>,
    pub locals: Vec<Option<Value>>,
}

#[derive(Debug, Clone, PartialEq)]
pub struct DebugSnapshot {
    pub event: TraceEvent,
    pub globals: Vec<Option<Value>>,
    pub frames: Vec<DebugFrameSnapshot>,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum DebugControl {
    Continue,
    Quit,
}

#[derive(Debug, Clone, PartialEq)]
pub enum DebugRunResult {
    Completed(VmResult),
    Quit,
}

/// Deterministic reference execution for canonical IVM-13.
///
/// Calls use an explicit frame vector. I13 recursion therefore does not recurse
/// through the Rust host stack. The canonical active-frame ceiling is owned by
/// I13/IVM and is shared with generated backends.
pub fn run(program: &IvmProgram, config: VmConfig) -> Result<VmResult, Diagnostic> {
    match run_inner(program, config, None, &mut 0)? {
        RunOutcome::Completed(result) => Ok(result),
        RunOutcome::Quit => unreachable!("unobserved VM execution cannot request debugger quit"),
    }
}

/// Same as [`run`], but also returns how many steps had executed when the run ended.
/// On a runtime error the count says how far execution got; a validation failure reports 0.
pub fn run_counted(program: &IvmProgram, config: VmConfig) -> (Result<VmResult, Diagnostic>, u64) {
    let mut steps = 0u64;
    let result = match run_inner(program, config, None, &mut steps) {
        Ok(RunOutcome::Completed(result)) => Ok(result),
        Ok(RunOutcome::Quit) => unreachable!("unobserved VM execution cannot request debugger quit"),
        Err(error) => Err(error),
    };
    (result, steps)
}

/// Execute the same reference VM while emitting read-only observations before
/// each real IVM instruction executes. The observer cannot alter VM state.
pub fn run_observed(
    program: &IvmProgram,
    config: VmConfig,
    observer: &mut dyn FnMut(&TraceEvent),
) -> Result<VmResult, Diagnostic> {
    match run_inner(program, config, Some(Observer::Trace(observer)), &mut 0)? {
        RunOutcome::Completed(result) => Ok(result),
        RunOutcome::Quit => unreachable!("trace observers cannot request debugger quit"),
    }
}

/// Execute the same reference VM while exposing immutable debugger snapshots.
/// The debugger may continue or abort the session, but cannot mutate VM state.
pub fn run_debugged(
    program: &IvmProgram,
    config: VmConfig,
    observer: &mut dyn FnMut(&DebugSnapshot) -> DebugControl,
) -> Result<DebugRunResult, Diagnostic> {
    match run_inner(program, config, Some(Observer::Debug(observer)), &mut 0)? {
        RunOutcome::Completed(result) => Ok(DebugRunResult::Completed(result)),
        RunOutcome::Quit => Ok(DebugRunResult::Quit),
    }
}

enum Observer<'a> {
    Trace(&'a mut dyn FnMut(&TraceEvent)),
    Debug(&'a mut dyn FnMut(&DebugSnapshot) -> DebugControl),
}

enum RunOutcome {
    Completed(VmResult),
    Quit,
}

fn run_inner(
    program: &IvmProgram,
    config: VmConfig,
    mut observer: Option<Observer<'_>>,
    steps_out: &mut u64,
) -> Result<RunOutcome, Diagnostic> {
    if let Err(mut errors) = validator::validate(program) {
        return Err(errors.remove(0));
    }
    if config.frame_limit == 0 {
        return Err(Diagnostic::new(
            DiagnosticCode::VmCallLimit,
            "VM frame limit must be at least one",
            Span::new(0, 0, 1, 1),
        ));
    }
    let frame_limit = config.frame_limit.min(I13_FRAME_LIMIT);

    let mut globals = vec![None; program.globals.len()];
    let mut frames = vec![Frame::main()];
    let mut steps = 0u64;
    let mut peak_stack = 0usize;
    let mut max_call_depth = 0usize;
    // Bounded-array store. Array values are handles into this arena; writes are functional
    // (a write appends a new array), so arrays have value semantics and never alias. Growth is
    // bounded by the step ceiling.
    let mut arena: Vec<Vec<f64>> = Vec::new();
    // Bignum store. Arbitrary-precision integers are handles into this arena; values are
    // functional (each operation appends a new one), so bignums never alias, like arrays.
    let mut bigs: Vec<BigInt> = Vec::new();

    loop {
        let depth = frames.len() - 1;
        let scope = frames[depth].scope;
        let pc = frames[depth].pc;
        let code = code_for(program, scope);

        if pc >= code.len() {
            match scope {
                FrameScope::Main => break,
                FrameScope::Function(fid) => {
                    let span = terminal_span(code);
                    return Err(runtime_error(
                        format!("function `{}` reached the end without Return", program.functions[fid].name),
                        span,
                    ));
                }
            }
        }

        steps += 1;
        *steps_out = steps;
        if steps > config.step_limit {
            return Err(Diagnostic::new(
                DiagnosticCode::VmStepLimit,
                format!("reference VM exceeded {} steps", config.step_limit),
                code[pc].span.clone(),
            ));
        }

        let inst = code[pc].clone();
        if observer.is_some() {
            let event = make_trace_event(
                program,
                &globals,
                &frames[depth],
                frames.len(),
                scope,
                pc,
                steps,
                &inst,
            );
            match observer.as_mut().expect("observer checked above") {
                Observer::Trace(sink) => sink(&event),
                Observer::Debug(sink) => {
                    let snapshot = make_debug_snapshot(event, &globals, &frames);
                    if sink(&snapshot) == DebugControl::Quit {
                        return Ok(RunOutcome::Quit);
                    }
                }
            }
        }

        match inst.op {
            Op::Const => {
                frames[depth].stack.push(Value::Number(inst.imm));
                frames[depth].pc += 1;
            }
            Op::MakeArray => {
                let n = inst.a.max(0) as usize;
                let mut elements = vec![0.0f64; n];
                for k in (0..n).rev() {
                    elements[k] = pop_number(&mut frames[depth], &inst)?;
                }
                let handle = arena.len();
                arena.push(elements);
                frames[depth].stack.push(Value::Array(handle));
                frames[depth].pc += 1;
            }
            Op::Index => {
                let index = pop_number(&mut frames[depth], &inst)?;
                let Some(Value::Array(handle)) = frames[depth].stack.pop() else {
                    return Err(runtime_error("index applied to a non-array value", inst.span));
                };
                let array = &arena[handle];
                let i = index as i64;
                if i < 0 || i as usize >= array.len() {
                    return Err(runtime_error(
                        format!("array index {} out of range 0..{}", i, array.len()),
                        inst.span,
                    ));
                }
                let value = array[i as usize];
                frames[depth].stack.push(Value::Number(value));
                frames[depth].pc += 1;
            }
            Op::ArraySet => {
                let value = pop_number(&mut frames[depth], &inst)?;
                let index = pop_number(&mut frames[depth], &inst)?;
                let Some(Value::Array(handle)) = frames[depth].stack.pop() else {
                    return Err(runtime_error("element assignment to a non-array value", inst.span));
                };
                let len = arena[handle].len();
                let i = index as i64;
                if i < 0 || i as usize >= len {
                    return Err(runtime_error(
                        format!("array index {} out of range 0..{}", i, len),
                        inst.span,
                    ));
                }
                let mut updated = arena[handle].clone();
                updated[i as usize] = value;
                let new_handle = arena.len();
                arena.push(updated);
                frames[depth].stack.push(Value::Array(new_handle));
                frames[depth].pc += 1;
            }
            Op::Ask => {
                let value = if inst.b == 1 {
                    read_slot(&globals, inst.a, "global", &inst)?
                } else if inst.b == 0 {
                    read_slot(&frames[depth].locals, inst.a, "local", &inst)?
                } else {
                    return Err(runtime_error(format!("invalid Ask scope {}", inst.b), inst.span));
                };
                frames[depth].stack.push(value);
                frames[depth].pc += 1;
            }
            Op::Attr => {
                return Err(runtime_error(
                    "Attr has no executable I13 v0.1 semantics",
                    inst.span,
                ));
            }
            Op::Func => {
                if scope != FrameScope::Main {
                    return Err(runtime_error("Func binding is only valid in the main region", inst.span));
                }
                let slot = checked_slot(inst.a, globals.len(), "global", &inst)?;
                if inst.b < 0 || inst.b as usize >= program.functions.len() {
                    return Err(runtime_error(format!("invalid function id {}", inst.b), inst.span));
                }
                globals[slot] = Some(Value::Function(inst.b as usize));
                frames[depth].pc += 1;
            }
            Op::Answer => {
                let value = pop(&mut frames[depth], &inst)?;
                let mode = inst.b & 1;
                let global_scope = ((inst.b >> 1) & 1) == 1;
                if global_scope {
                    write_slot(&mut globals, inst.a, mode == 1, value, "global", &inst)?;
                } else {
                    write_slot(&mut frames[depth].locals, inst.a, mode == 1, value, "local", &inst)?;
                }
                frames[depth].pc += 1;
            }
            Op::Drop => {
                pop(&mut frames[depth], &inst)?;
                frames[depth].pc += 1;
            }
            Op::ToBig => {
                let n = pop_number(&mut frames[depth], &inst)?;
                let big = BigInt::from_f64_exact(n)
                    .ok_or_else(|| runtime_error("big() requires an integer value", inst.span.clone()))?;
                let handle = bigs.len();
                bigs.push(big);
                frames[depth].stack.push(Value::Bignum(handle));
                frames[depth].pc += 1;
            }
            Op::Bin => {
                let right = pop(&mut frames[depth], &inst)?;
                let left = pop(&mut frames[depth], &inst)?;
                if matches!(left, Value::Bignum(_)) || matches!(right, Value::Bignum(_)) {
                    // arbitrary-precision path: either operand a bignum promotes both.
                    let a = value_to_big(left, &bigs, &inst)?;
                    let b = value_to_big(right, &bigs, &inst)?;
                    let result = match inst.a {
                        bin::ADD => a.add(&b),
                        bin::SUB => a.sub(&b),
                        bin::MUL => a.mul(&b),
                        bin::DIV => {
                            a.divmod(&b).ok_or_else(|| runtime_error("division by zero", inst.span.clone()))?.0
                        }
                        bin::MOD => {
                            a.divmod(&b).ok_or_else(|| runtime_error("modulo by zero", inst.span.clone()))?.1
                        }
                        _ => {
                            return Err(runtime_error(
                                "bitwise operators are not defined on bignum values",
                                inst.span,
                            ))
                        }
                    };
                    let handle = bigs.len();
                    bigs.push(result);
                    frames[depth].stack.push(Value::Bignum(handle));
                    frames[depth].pc += 1;
                    continue;
                }
                let left = number_of(left, &inst)?;
                let right = number_of(right, &inst)?;
                let value = match inst.a {
                    bin::ADD => left + right,
                    bin::SUB => left - right,
                    bin::MUL => left * right,
                    bin::DIV if right == 0.0 => {
                        return Err(runtime_error("division by zero", inst.span));
                    }
                    bin::DIV => left / right,
                    bin::MOD if right == 0.0 => {
                        return Err(runtime_error("modulo by zero", inst.span));
                    }
                    bin::MOD => left % right,
                    // bitwise ops read the operands as 64-bit integers (f64 -> i64 saturates:
                    // NaN -> 0, out-of-range -> clamp), operate, and return the f64. Exact for
                    // integer values within +/-2^53; fractional parts are truncated toward zero.
                    bin::AND => ((left as i64) & (right as i64)) as f64,
                    bin::OR => ((left as i64) | (right as i64)) as f64,
                    bin::XOR => ((left as i64) ^ (right as i64)) as f64,
                    bin::SHL => (left as i64).wrapping_shl((right as i64 & 63) as u32) as f64,
                    bin::SHR => (left as i64).wrapping_shr((right as i64 & 63) as u32) as f64,
                    other => return Err(runtime_error(format!("invalid Bin operator {other}"), inst.span)),
                };
                frames[depth].stack.push(Value::Number(value));
                frames[depth].pc += 1;
            }
            Op::Cmp => {
                let right = pop(&mut frames[depth], &inst)?;
                let left = pop(&mut frames[depth], &inst)?;
                let truth = if matches!(left, Value::Bignum(_)) || matches!(right, Value::Bignum(_)) {
                    use std::cmp::Ordering;
                    let ord = value_to_big(left, &bigs, &inst)?.cmp(&value_to_big(right, &bigs, &inst)?);
                    match inst.a {
                        cmp::LT => ord == Ordering::Less,
                        cmp::GT => ord == Ordering::Greater,
                        cmp::LTE => ord != Ordering::Greater,
                        cmp::GTE => ord != Ordering::Less,
                        cmp::EQ => ord == Ordering::Equal,
                        cmp::NE => ord != Ordering::Equal,
                        other => return Err(runtime_error(format!("invalid Cmp operator {other}"), inst.span)),
                    }
                } else {
                    let left = number_of(left, &inst)?;
                    let right = number_of(right, &inst)?;
                    match inst.a {
                        cmp::LT => left < right,
                        cmp::GT => left > right,
                        cmp::LTE => left <= right,
                        cmp::GTE => left >= right,
                        cmp::EQ => left == right,
                        cmp::NE => left != right,
                        other => return Err(runtime_error(format!("invalid Cmp operator {other}"), inst.span)),
                    }
                };
                frames[depth].stack.push(Value::Number(if truth { 1.0 } else { 0.0 }));
                frames[depth].pc += 1;
            }
            Op::If => {
                let condition = pop_number(&mut frames[depth], &inst)?;
                if condition == 0.0 {
                    frames[depth].pc = checked_jump(inst.a, code.len(), &inst)?;
                } else {
                    frames[depth].pc += 1;
                }
            }
            Op::Call => {
                if inst.a < 0 {
                    return Err(runtime_error("negative call arity", inst.span));
                }
                let argc = inst.a as usize;
                if frames[depth].stack.len() < argc + 1 {
                    return Err(runtime_error("stack underflow at Call", inst.span));
                }

                let mut args = Vec::with_capacity(argc);
                for _ in 0..argc {
                    args.push(pop(&mut frames[depth], &inst)?);
                }
                args.reverse();
                let function = pop(&mut frames[depth], &inst)?;
                let Value::Function(fid) = function else {
                    return Err(runtime_error("Call target is not a function", inst.span));
                };
                let Some(def) = program.functions.get(fid) else {
                    return Err(runtime_error(format!("invalid function id {fid}"), inst.span));
                };
                if def.params.len() != argc {
                    return Err(runtime_error(
                        format!("function `{}` expects {} argument(s), got {argc}", def.name, def.params.len()),
                        inst.span,
                    ));
                }
                if frames.len() >= frame_limit {
                    return Err(Diagnostic::new(
                        DiagnosticCode::VmCallLimit,
                        format!("I13 execution exceeded {frame_limit} frames"),
                        inst.span,
                    ));
                }

                frames[depth].pc += 1;
                let mut child = Frame::function(fid, def.local_count);
                for (slot, value) in args.into_iter().enumerate() {
                    child.locals[slot] = Some(value);
                }
                frames.push(child);
                max_call_depth = max_call_depth.max(frames.len() - 1);
            }
            Op::Block | Op::End => {
                frames[depth].pc += 1;
            }
            Op::Else => {
                frames[depth].pc = checked_jump(inst.a, code.len(), &inst)?;
            }
            Op::Ret => {
                if scope == FrameScope::Main {
                    return Err(runtime_error("Return is not valid in the main region", inst.span));
                }
                let value = pop(&mut frames[depth], &inst)?;
                frames.pop();
                let caller = frames.len() - 1;
                frames[caller].stack.push(value);
            }
            Op::Halt => {
                if scope != FrameScope::Main {
                    return Err(runtime_error("Halt is only valid in the main region", inst.span));
                }
                break;
            }
        }

        for frame in &frames {
            peak_stack = peak_stack.max(frame.stack.len());
        }
    }

    let bignum_globals = globals
        .iter()
        .map(|g| match g {
            Some(Value::Bignum(handle)) => Some(bigs[*handle].to_decimal_string()),
            _ => None,
        })
        .collect();
    Ok(RunOutcome::Completed(VmResult { globals, bignum_globals, steps, peak_stack, max_call_depth }))
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum FrameScope {
    Main,
    Function(usize),
}

#[derive(Debug, Clone)]
struct Frame {
    scope: FrameScope,
    pc: usize,
    stack: Vec<Value>,
    locals: Vec<Option<Value>>,
}

impl Frame {
    fn main() -> Self {
        Self { scope: FrameScope::Main, pc: 0, stack: Vec::new(), locals: Vec::new() }
    }

    fn function(fid: usize, local_count: usize) -> Self {
        Self {
            scope: FrameScope::Function(fid),
            pc: 0,
            stack: Vec::new(),
            locals: vec![None; local_count],
        }
    }
}

fn make_trace_event(
    program: &IvmProgram,
    globals: &[Option<Value>],
    frame: &Frame,
    frame_depth: usize,
    scope: FrameScope,
    pc: usize,
    step: u64,
    inst: &Inst,
) -> TraceEvent {
    TraceEvent {
        step,
        frame_depth,
        scope: trace_scope(scope),
        pc,
        op: inst.op,
        stack_height: frame.stack.len(),
        effect: inst.effect(),
        span: inst.span.clone(),
        detail: trace_detail(program, globals, frame, inst),
    }
}

fn make_debug_snapshot(event: TraceEvent, globals: &[Option<Value>], frames: &[Frame]) -> DebugSnapshot {
    DebugSnapshot {
        event,
        globals: globals.to_vec(),
        frames: frames
            .iter()
            .map(|frame| DebugFrameSnapshot {
                scope: trace_scope(frame.scope),
                pc: frame.pc,
                stack: frame.stack.clone(),
                locals: frame.locals.clone(),
            })
            .collect(),
    }
}

fn trace_scope(scope: FrameScope) -> TraceScope {
    match scope {
        FrameScope::Main => TraceScope::Main,
        FrameScope::Function(fid) => TraceScope::Function(fid),
    }
}

fn trace_detail(program: &IvmProgram, globals: &[Option<Value>], frame: &Frame, inst: &Inst) -> String {
    match inst.op {
        Op::Const => format!("push Number({})", trace_number(inst.imm)),
        Op::ToBig => String::from("promote to bignum"),
        Op::MakeArray => format!("make array of {}", inst.a),
        Op::Index => String::from("index array"),
        Op::ArraySet => String::from("array element set"),
        Op::Ask => {
            if inst.b == 1 {
                format!(
                    "read {} -> {}",
                    trace_global_slot(program, inst.a),
                    trace_value(program, trace_slot_value(globals, inst.a)),
                )
            } else if inst.b == 0 {
                format!(
                    "read {} -> {}",
                    trace_local_slot(inst.a),
                    trace_value(program, trace_slot_value(&frame.locals, inst.a)),
                )
            } else {
                format!("read invalid-scope={} slot={}", inst.b, inst.a)
            }
        }
        Op::Attr => String::from("unsupported attribute operation"),
        Op::Ret => format!("return {}", trace_value(program, frame.stack.last().copied())),
        Op::Answer => {
            let assign = (inst.b & 1) == 1;
            let global_scope = ((inst.b >> 1) & 1) == 1;
            let mode = if assign { "assign" } else { "declare" };
            let slot = if global_scope {
                trace_global_slot(program, inst.a)
            } else {
                trace_local_slot(inst.a)
            };
            format!("{mode} {slot} <- {}", trace_value(program, frame.stack.last().copied()))
        }
        Op::Drop => format!("drop {}", trace_value(program, frame.stack.last().copied())),
        Op::Bin => {
            let right = trace_stack_from_top(&frame.stack, 0);
            let left = trace_stack_from_top(&frame.stack, 1);
            format!(
                "{} {} {}",
                trace_value(program, left),
                trace_bin(inst.a),
                trace_value(program, right),
            )
        }
        Op::Cmp => {
            let right = trace_stack_from_top(&frame.stack, 0);
            let left = trace_stack_from_top(&frame.stack, 1);
            format!(
                "{} {} {}",
                trace_value(program, left),
                trace_cmp(inst.a),
                trace_value(program, right),
            )
        }
        Op::If => {
            let condition = frame.stack.last().copied();
            let path = match condition {
                Some(Value::Number(value)) if value == 0.0 => format!("jump:{}", inst.a),
                Some(Value::Number(_)) => String::from("fallthrough"),
                _ => String::from("type-check"),
            };
            format!("condition={} path={path}", trace_value(program, condition))
        }
        Op::Call => {
            if inst.a < 0 {
                return format!("call argc={} target=<invalid>", inst.a);
            }
            let argc = inst.a as usize;
            let target = frame
                .stack
                .len()
                .checked_sub(argc + 1)
                .and_then(|index| frame.stack.get(index).copied());
            format!("call {} argc={argc}", trace_value(program, target))
        }
        Op::Block => String::from("enter block"),
        Op::Else => format!("jump:{}", inst.a),
        Op::End => String::from("end block"),
        Op::Func => format!(
            "bind {} <- {}",
            trace_global_slot(program, inst.a),
            if inst.b >= 0 {
                trace_value(program, Some(Value::Function(inst.b as usize)))
            } else {
                String::from("Function(<invalid>)")
            },
        ),
        Op::Halt => String::from("halt"),
    }
}

fn trace_stack_from_top(stack: &[Value], offset: usize) -> Option<Value> {
    stack.len().checked_sub(offset + 1).and_then(|index| stack.get(index).copied())
}

fn trace_slot_value(slots: &[Option<Value>], raw: i32) -> Option<Value> {
    if raw < 0 { None } else { slots.get(raw as usize).copied().flatten() }
}

fn trace_value(program: &IvmProgram, value: Option<Value>) -> String {
    match value {
        Some(Value::Number(value)) => format!("Number({})", trace_number(value)),
        Some(Value::Array(handle)) => format!("Array(#{handle})"),
        Some(Value::Bignum(handle)) => format!("Bignum(#{handle})"),
        Some(Value::Function(fid)) => program
            .functions
            .get(fid)
            .map(|function| format!("Function(fn{fid:04}:{})", function.name))
            .unwrap_or_else(|| format!("Function(fn{fid:04}:<invalid>)")),
        None => String::from("<empty>"),
    }
}

fn trace_global_slot(program: &IvmProgram, raw: i32) -> String {
    if raw < 0 {
        return format!("g{raw}:<invalid>");
    }
    let slot = raw as usize;
    program
        .globals
        .get(slot)
        .map(|name| format!("g{slot:04}:{name}"))
        .unwrap_or_else(|| format!("g{slot:04}:<invalid>"))
}

fn trace_local_slot(raw: i32) -> String {
    if raw < 0 { format!("l{raw}:<invalid>") } else { format!("l{:04}", raw as usize) }
}

fn trace_number(value: f64) -> String {
    if value == 0.0 && value.is_sign_negative() {
        String::from("-0")
    } else if value.fract() == 0.0 && value.is_finite() {
        format!("{value:.0}")
    } else {
        value.to_string()
    }
}

fn trace_bin(raw: i32) -> &'static str {
    match raw {
        bin::ADD => "Add",
        bin::SUB => "Sub",
        bin::MUL => "Mul",
        bin::DIV => "Div",
        bin::MOD => "Mod",
        bin::AND => "And",
        bin::OR => "Or",
        bin::XOR => "Xor",
        bin::SHL => "Shl",
        bin::SHR => "Shr",
        _ => "InvalidBin",
    }
}

fn trace_cmp(raw: i32) -> &'static str {
    match raw {
        cmp::LT => "Lt",
        cmp::GT => "Gt",
        cmp::LTE => "Lte",
        cmp::GTE => "Gte",
        cmp::EQ => "Eq",
        cmp::NE => "Ne",
        _ => "InvalidCmp",
    }
}

fn code_for(program: &IvmProgram, scope: FrameScope) -> &[Inst] {
    match scope {
        FrameScope::Main => &program.main,
        FrameScope::Function(fid) => &program.functions[fid].code,
    }
}

fn pop(frame: &mut Frame, inst: &Inst) -> Result<Value, Diagnostic> {
    frame.stack.pop().ok_or_else(|| runtime_error(format!("stack underflow at {:?}", inst.op), inst.span.clone()))
}

fn number_of(value: Value, inst: &Inst) -> Result<f64, Diagnostic> {
    match value {
        Value::Number(n) => Ok(n),
        _ => Err(runtime_error(format!("{:?} requires numeric operands", inst.op), inst.span.clone())),
    }
}

fn value_to_big(value: Value, bigs: &[BigInt], inst: &Inst) -> Result<BigInt, Diagnostic> {
    match value {
        Value::Bignum(handle) => Ok(bigs[handle].clone()),
        Value::Number(n) => BigInt::from_f64_exact(n)
            .ok_or_else(|| runtime_error("cannot use a non-integer number as a bignum", inst.span.clone())),
        _ => Err(runtime_error(format!("{:?} requires numeric operands", inst.op), inst.span.clone())),
    }
}

fn pop_number(frame: &mut Frame, inst: &Inst) -> Result<f64, Diagnostic> {
    match pop(frame, inst)? {
        Value::Number(value) => Ok(value),
        Value::Function(_) => Err(runtime_error(format!("{:?} requires numeric operands", inst.op), inst.span.clone())),
        Value::Array(_) => Err(runtime_error(format!("{:?} requires numeric operands, got an array", inst.op), inst.span.clone())),
        Value::Bignum(_) => Err(runtime_error(format!("{:?} requires a plain number here, got a bignum", inst.op), inst.span.clone())),
    }
}

fn read_slot(slots: &[Option<Value>], raw: i32, kind: &str, inst: &Inst) -> Result<Value, Diagnostic> {
    let slot = checked_slot(raw, slots.len(), kind, inst)?;
    slots[slot].ok_or_else(|| runtime_error(format!("unbound {kind} slot {slot}"), inst.span.clone()))
}

fn write_slot(
    slots: &mut [Option<Value>],
    raw: i32,
    require_existing: bool,
    value: Value,
    kind: &str,
    inst: &Inst,
) -> Result<(), Diagnostic> {
    let slot = checked_slot(raw, slots.len(), kind, inst)?;
    if require_existing && slots[slot].is_none() {
        return Err(runtime_error(format!("assignment to undeclared {kind} slot {slot}"), inst.span.clone()));
    }
    slots[slot] = Some(value);
    Ok(())
}

fn checked_slot(raw: i32, len: usize, kind: &str, inst: &Inst) -> Result<usize, Diagnostic> {
    if raw < 0 || raw as usize >= len {
        Err(runtime_error(format!("invalid {kind} slot {raw}"), inst.span.clone()))
    } else {
        Ok(raw as usize)
    }
}

fn checked_jump(raw: i32, len: usize, inst: &Inst) -> Result<usize, Diagnostic> {
    if raw < 0 || raw as usize >= len {
        Err(runtime_error(format!("invalid control target {raw}"), inst.span.clone()))
    } else {
        Ok(raw as usize)
    }
}

fn terminal_span(code: &[Inst]) -> Span {
    code.last().map(|i| i.span.clone()).unwrap_or_else(|| Span::new(0, 0, 1, 1))
}

fn runtime_error(message: impl Into<String>, span: Span) -> Diagnostic {
    Diagnostic::new(DiagnosticCode::VmRuntime, message, span)
}

#[allow(dead_code)]
fn _answer_mode_is_canonical(mode: i32) -> bool {
    matches!(mode, answer::LOCAL_DECLARE | answer::LOCAL_ASSIGN | answer::GLOBAL_DECLARE | answer::GLOBAL_ASSIGN)
}
