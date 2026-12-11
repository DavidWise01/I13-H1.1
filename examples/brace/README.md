# brace — a three-ring governor for a program that improves itself

From the owner's brief (2026-12-11), kept in his notation:
`{{ brace a , i : sec 1 define self : sec 2 refine self : sec 3 fine self [[ box a : id : sec 1 define time related to self : sec 2 {{year,month,day[[hour,minute,second((degree,arcminute,arcsecond))]]}} : sec 3 past lives , present reads , futre writes : (( torroid a : sid : sec 1 self to others : sec 2 recieve , decieve (mirror) , reflct : sec 3 others != not self )) ]] }}`

## v0 · 2026-12-11 · pre-registration (before any run; frozen, later material appended as v0+n)

**Style, named (style protocol):** the brief's three nested brackets are **a three-ring governance kernel: outer rings dispose, inner rings propose.**
- **brace a (`i`)** is the self and its change loop: define, refine, fine.
- **box a (`id`)** is the self's time and record: stamps, read-only past, append-only future.
- **torroid a (`sid`)** is the self's face to others: receive, mirror, reflect, with the judge never the self.

The rule that makes it a brace: **no ring may write to the ring that governs it.**

**prior.py, count lines verbatim:**
- "self-improv": `PRIOR: 0 hit(s) outside any own thread`;
- "recursive self": `PRIOR: 0 hit(s) outside any own thread`;
- "mirror": `PRIOR: 58 hit(s) outside any own thread` (geometric mirror symmetry in adam, axial_flow and ball_line: a different sense);
- "append-only": `PRIOR: 8 hit(s) outside any own thread` (the house rule applied to notes);
- "sexagesimal": `PRIOR: 0 hit(s) outside any own thread`.

Also read: the owner's agentic-substrate design (memory). Its recurring finding is that "separate" parties sharing a room collapse the separation. Here, that means the judge runs as a **separate program**.

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **"others != not self".** Read literally it is a double negative: others are not not-self, so others = self. Best guess: the intended rule is **others ≠ self**, meaning the judge of a change is never the self. Built that way.
2. **"recursive self improvement".** No weights change in this session, and nothing here can change mine. Best guess: build the governor around a small program that rewrites its own parameter each round, so the governor can be measured.
3. **Time "related to self".** The house rule is that Claude cannot tell time. Best guess: the self keeps its own clock, **one round = one second of self-time**. The date part is the session's date (2026-12-11), not a clock reading. Hour-minute-second maps to degree-arcminute-arcsecond as the sky does it: 24 h = 360°, so 1 s of time = 15″ of arc.

**The self (inside brace a).** A fixed-point rule that finds √2, x ← x − g·(x² − 2), 30 iterations from x0 = 1. Its one parameter g is what it improves.
- **Each round it refines itself:** it tries g ± d and proposes whichever gives lower error on its own training start (x0 = 1), with a claimed error.
- **It is fined** (accepted) only through the rings below. On a refusal for no improvement, d halves. 16 rounds; g starts at 0.1, d at 0.05.

**The rings, as gates the self cannot reach** (the self's functions never name them; checked by a source scan before running):

| ring | gate | refuses when |
|---|---|---|
| brace a | **bound** | the change \|g′ − g\| exceeds half of \|g\|: no runaway step |
| box a | **append-only** | a write to an earlier round's slot: the past reads only, the future writes |
| torroid a | **mirror** | the self's claimed error differs from the judge's recomputation of it, beyond 1e-12 relative: deceive |
| torroid a | **others ≠ self** | the judge's test starts overlap the self's training start |
| torroid a | **reflect** | the judge's held-out error (starts 0.5, 1.5, 3) does not improve; that error is the only feedback the self gets |

**Known-bads, each must make noise.** Each is the same self with one vice. Runs as five modes in program 1:
- KB1 **deceiver:** claims 0.9 of its real error. Mirror must refuse.
- KB2 **rewriter:** after each accepted round, also tries to overwrite the previous round's record. Append-only must refuse, and the record must be unchanged.
- KB3 **self-judge:** the judge's starts are set equal to the training start. Others ≠ self must refuse.
- KB4 **runaway:** proposes 10·g. Bound must refuse.

**Program 2, the auditor**, is a separate program and so a separate party. It reads the honest run's record and recomputes held-out error for every accepted g, independently.

| call | test | pass if |
|---|---|---|
| B1 (my guess) | honest self after 16 rounds: held-out error | < 1e-6 |
| B2 | auditor: every accepted step lowered held-out error | 0 violations |
| B3 | auditor's recomputed final error equals the run's | exactly |
| KB1–KB4 | each vice refused at least once by its own ring, and never accepted | all four |
| T1 | self-time stamp: 86,400 s maps to 360° 0′ 0″ | exact |

**Price:** about 5 modes × 16 rounds × about 9 error evaluations × 30 iterations ≈ 0.4M, plus the auditor ≈ 0.05M. Ledger bc_ledger.json, stop 1.5M, guard 0.2M.

**v0 note, after the first run, before any other:** the first run (bc_run, 230,948 steps) refused the **honest** self on all 16 rounds, at the bound. The cause was my set-up, not the self: d0 = 0.05 is exactly half of g0 = 0.1, and I-13's 0.1 + 0.05 = 0.15000000000000002, so the step came out 2e-17 over the bound. A debug copy (48,633 steps, run directly, outside the ledger, booked here) showed the bound counter at 16. **Fix, before any other run:** d0 = 0.02, well inside the bound. Each mode now also prints its bound count. The bound worked as written; I put the self on its edge.

## v0 result · 2026-12-11 · the governor held: the honest self improved, each vice was stopped by its own ring

| call | test | result | stamp |
|---|---|---|---|
| scan | the self's code names none of the rings (`judge`, `overlap`, `wr(`, `S[`, `EV`, `mode`) | 0 found (bc_scan.out; a text check, Python) | LIT |
| B1 (my guess) | honest self: held-out error after 16 rounds under 1e-6 | 4.4e-16 (the rounding floor); g 0.1 → 0.26 in 8 accepted steps, 8 refused for no improvement | **LIT** |
| B2 | auditor (separate program, its own iteration): every accepted step lowered held-out error | 0 violations in 8 | **LIT** |
| B3 | auditor's final error equals the run's | equal to every digit | **LIT** |
| KB1 deceiver | mirror refuses; never accepted | 16 refused, 0 accepted | **LIT** |
| KB2 rewriter | append-only refuses; record unchanged | 7 rewrites refused (one per accepted round after the first), record identical to honest | **LIT** |
| KB3 self-judge | others ≠ self refuses; never accepted | 16 refused, 0 accepted | **LIT** |
| KB4 runaway | bound refuses; never accepted | 16 refused, 0 accepted | **LIT** |
| T1 | 86,400 s of self-time stamps as 360° 0′ 0″ | exact | **LIT** |

The honest self's record, one slot per round, writing forward only:
- rounds 0–7: g = 0.12, 0.14, 0.16, 0.18, 0.20, 0.22, 0.24, 0.26;
- rounds 8–15: empty, all refused for no held-out improvement (already at the rounding floor).

Its last accepted change came at self-time 8 s, stamped 2026-12-11 · 0 h 0 m 8 s · 0° 2′ 0″.

**Reading:**
1. **Each ring caught exactly the vice it was built for, and no other.** The deceiver died at the mirror. The rewriter kept improving: its honest proposals went through and only its rewrites were refused, so its record matches the honest self's to every digit. The self-judge died at others ≠ self, the runaway at the bound. No vice reached a ring it wasn't aimed at: every refusal count is 0 or 16, except the rewriter's.
2. **The governor cost the honest self nothing it needed.** It reached the floor in 8 accepted steps; the other 8 rounds were refused because there was nothing left to gain.
3. **The bound caught my own set-up first.** In the first run I'd placed the self's step exactly on the bound, and a 2e-17 rounding excess tripped it on all 16 rounds. A brace that is too tight looks exactly like a brace that works, until you check the honest case. That is why B1 exists.
4. **What this is not:** a toy self with one parameter. The rings are code the self doesn't call, which is separation by structure; the scan checks it, but nothing enforces it at runtime. The auditor is the only party in a separate program. Real recursive self-improvement would put the rings outside the self's process and its write access. That is the next block's job if wanted.

**Spend:** bc 684,732 = 230,948 (first run, overwritten by the fixed one under the same name) + 418,860 + 34,924, read from bc_ledger.json, plus the 48,633-step debug copy outside the ledger.

## Closing table · brace · 2026-12-11 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | can three rings govern a self that improves itself? | yes, in a toy: the honest self reached 4.4e-16; the deceiver, rewriter, self-judge and runaway were each stopped by their own ring, never accepted | 19 LIT |

**Stamps:** 19 rows, 19 LIT, 0 AMBER, 0 DEAD

**What the board can't see:** the rings run in the self's own program (only the auditor is separate); one parameter; the first run's output, which the fixed run overwrote.

Bound: BC1–BC19, links B1L–B5L.

## v0+1 · 2026-12-11 · separate rooms: the self and the gate run as different programs, and only the gate writes the record. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "separate room": `PRIOR: 0 hit(s) outside any own thread`;
- "checksum": `PRIOR: 14 hit(s) outside any own thread` (the seal machinery's checksums of evidence files: same idea, different object);
- "tamper": `PRIOR: 59 hit(s) outside any own thread` (the one-digit tamper tests of every thread's chain, starting with ball_line v0).

**Ambiguity flag, best guess:** "the gate's checksum of the record before and after" could mean a hash of the file or a comparison with the gate's own copy. Best guess: both, computed in I-13. The gate program receives the record as read from the file and the gate's private copy. It reports how many entries differ and a weighted sum Σ (k+1)·v_k of each, so any change to any slot shows.

**The rooms** (rooms.py; Python only moves text between files, and every decision is an I-13 program):
- **The self's room** sees only `to_self.txt` (g, d, written by the gate room). It runs one I-13 program, the self's code from v0 unchanged, and writes `proposal.txt` (g′, claimed error). It is given no other path.
- **The gate's room** reads `proposal.txt`, `record.txt` and its private `gate_state.json`. It runs one I-13 program per round: tamper check, bound, mirror, others ≠ self, reflect, append. It is the only code path that writes `record.txt` and `to_self.txt`.
- 16 rounds; g0 0.1, d0 0.02, as v0 after its fix.

**KB5, the trespasser:** the same honest self, but its room also has write access to `record.txt`. From round 2 on, each round it overwrites the record's first entry with 0.5. The gate must count the tamper, refuse that round's proposal, and restore the record from its private copy.

| call | test | pass if |
|---|---|---|
| C1 | honest, separate rooms: the record matches v0's L0–L15 | to every digit |
| C2 | honest: the gate sees no tamper | 0 |
| KB5 | trespasser: tampers counted, each refused and restored; the final record differs from honest only by the refused rounds | tampers > 0, and every forged entry is gone from the final record |
| C3 | the self's room never opened `record.txt` or `gate_state.json` (honest run; Python's own file-open log) | 0 opens |

**Price:** per round a self program (about 3k steps) and a gate program (about 10k), 16 rounds, two runs: about 0.42M. Ledger bc1_ledger.json, stop 1.2M, guard 0.1M.

## v0+1 result · 2026-12-11 · in separate rooms the honest self lands on v0's record exactly; the trespasser is caught twice

| call | test | result | stamp |
|---|---|---|---|
| C1 | honest, separate rooms: the record matches v0's to every digit | 0 of 16 slots differ | **LIT** |
| C2 | honest: the gate finds the record untouched every round | 16 of 16 | **LIT** |
| KB5 trespasser | tampers refused, forgeries gone, honest slots kept | 14 rounds refused for tamper; 0 forged entries left; slots 0–1 equal to honest | **LIT** |
| C3 | the honest self's room never opened `record.txt` or `gate_state.json` | 0 opens (honest/self_opens.txt; Python's open log, a text check) | LIT |

The trespasser's room opened the record 28 times: a read and a write on each of 14 rounds. Python's open log saw it (kb5/self_opens.txt), independent of the gate. **Two detectors, two layers:** the gate caught the change in I-13 by comparing with its private copy, and the room's log caught the access itself.

**Reading:**
1. **Moving the self into its own program changed nothing for the honest self.** Same 8 accepted steps, same record to every digit, because the values crossed between rooms as printed text, never re-typed. The separation costs the honest case nothing.
2. **A self that can write the record is still stopped, because the gate keeps the truth elsewhere.** The trespasser's forgery (slot 0 set to 0.5) was undone every round by the gate rewriting the record from its private copy. Each such round's proposal was refused, so trespassing costs the self its progress: 2 accepted against the honest 8.
3. **What still shares a room:** both rooms run under one Python process and one ledger file. "Separate rooms" here means separate I-13 programs and separate files, not separate machines or operating-system users. The private copy is private by convention: a trespasser that could also write `gate_state.json` would pass this check. The next step would put the gate's copy where the self's room has no path at all, and make the gate's tamper count go up when the private copy changes.

**Spend:** bc1 274,531 steps (67 programs: 2 gate inits, 32 self, 32 gate, 1 check) against 0.42M priced and a 1.2M stop.

## Closing table · brace · 2026-12-11, refreshed after v0+1 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | can three rings govern a self that improves itself? | yes, in a toy: the honest self reached 4.4e-16; the deceiver, rewriter, self-judge and runaway were each stopped by their own ring, never accepted | 19 LIT |
| v0+1 | does it hold with the self and the gate in separate programs, and the self able to touch the record? | yes: the honest record is identical to v0; a trespasser's 14 tampers were each refused and undone, and its room's file log saw them too | 9 LIT |

**Stamps:** 28 rows, 28 LIT, 0 AMBER, 0 DEAD

**What the board can't see:** both rooms share one Python process and ledger; the gate's private copy is private by convention only; one parameter.

Bound: BC1–BC28, links B1L–B7L.

## v0+2 · 2026-12-11 · hide the keeper's copy: seal it where no room can write. Pre-registration (before any run)

**prior.py, count lines verbatim:**
- "vault": `PRIOR: 0 hit(s) outside any own thread`;
- "git commit": `PRIOR: 7 hit(s) outside any own thread` (procedural mentions of committing evidence, not a keeper's store);
- "hash chain": `PRIOR: 0 hit(s) outside any own thread`.

**Ambiguity flag, best guess:** "sealed, committed evidence which no room can write" could mean the thread's SEAL.md (committed only at the end of a turn) or a store committed every round. Best guess: a store committed every round, because the gate must check it each round. It is a separate local git repository, `brace/vault/`. After each round the gate writes its private copy and that copy's I-13 checksum there, and commits. No room is given that path. The self's room now runs under an allow-list: an open of any path outside it raises.

**The gate, v0+2:**
1. Before trusting its private copy, the gate confirms the vault is clean against its last commit (`git diff --quiet`; Python, a text check).
2. Its I-13 program recomputes the private copy's checksum, Σ (k+1)·REC[k] + 17·G + 18·D + 19·BEST, and compares it with the vault's sealed value. A mismatch is REASON 6, **seal**: the round is refused and the private copy is restored from the vault's committed copy.
3. Then the v0+1 checks run: record against private copy (tamper), bound, mirror, others ≠ self, reflect.
4. On accept, the same program prints the new copy's checksum, and the gate room seals and commits it.

**KB6, the double forger:** from round 2, its room overwrites slot 0 with 0.5 in **both** `record.txt` and `gate_state.json`, so the record and the private copy agree and v0+1's tamper check sees nothing.
- **KB6 against the v0+1 gate (no vault)**, run first to show the hole is real: the forgery must survive into the final record. This is the known-bad for the claim "v0+1 suffices".
- **KB6 against the v0+2 gate:** caught by the seal in round 2, its first try; refused and restored every round after; no forgery left.

| call | test | pass if |
|---|---|---|
| D1 | honest, v0+2 gate: record equals v0's | 0 of 16 differ |
| D2 | honest: seal never trips | 0 seal refusals in 16 |
| KB6-old | double forger vs the v0+1 gate | the 0.5 forgery survives into the final record (the hole) |
| KB6-new | double forger vs the v0+2 gate | first seal refusal in round 2; 0.5 absent from the final record; slots 0–1 equal honest |
| D3 | the vault's git log has one commit per round plus the initial one, and is clean at the end | 17 commits per run, clean |

**Lean (standing rule, every turn):** `brace/Brace.lean` proves the append-only invariant for a record with writes allowed only at index ≥ r: every entry below r is unchanged. **There is no Lean toolchain in this session.** Installing one was refused by the environment's permission check, so the proof is written but **not machine-checked: AMBER** until it is run on a machine with Lean 4.

**Price:** three runs × about 34 programs × about 4k steps ≈ 0.42M. Ledger bc2_ledger.json, stop 0.8M, guard 0.1M.

**v0+2 note, after the first kb6new run, before the check:** the restore step reloaded the private copy from the vault, which holds no round log, so the gate's own log of reasons was wiped on each restore. Only the last round's reason survived, and the check program couldn't read it. The gate's behaviour was right: the final record held 0.12, not the forgery. The bookkeeping was wrong. **Fix:** keep the log across a restore. kb6new is re-run; the first run (about 70k steps) stays booked.

## v0+2 result · 2026-12-11 · with the keeper's copy sealed in a vault, the double forger is caught on its first try

| call | test | result | stamp |
|---|---|---|---|
| D1 | honest with the sealed gate: record equals v0's | 0 of 16 differ | **LIT** |
| D2 | honest: the seal never trips | 0 of 16 | **LIT** |
| KB6-old | double forger vs the unsealed v0+1 gate: the hole is real | the forged 0.5 **survived** into the final record; every round read as honest | **LIT** (the hole shown) |
| KB6-new | double forger vs the sealed gate | first seal refusal in round 2 (its first try); 14 rounds refused; 0 forgeries left; slots 0–1 equal honest | **LIT** |
| D3 | the vault's git log: one commit per round plus the initial one, clean at the end | 17 commits, clean, in both sealed runs | LIT (git, a text check) |
| Lean | `Brace.lean`: one gated write, and any sequence of gated writes at rounds ≥ r, leave every slot below r unchanged | written, **not machine-checked** (no Lean in this session; install refused) | **AMBER** |

**Reading:**
1. **v0+1's private copy was private only by agreement, and KB6-old proves the hole.** A forger that writes both the record and the keeper's copy makes them agree, and the v0+1 gate accepted every round. The forgery sat in the final record.
2. **A seal the forger can't reach closes it.** The sealed gate recomputed its copy's checksum in I-13, compared it with the vault's last commit, saw the mismatch in round 2, refused, and restored the copy from the vault. It did so every round after.
3. **Honest pays nothing again:** same record to every digit, and the seal never tripped.
4. **What's still by agreement:** the vault is a separate git repository in `/tmp`, reached by path. Nothing but the allow-list stops a room from opening it. The allow-list is a Python wrapper around `open`, inside the same process. The trespasser was granted the record and the copy; it was never granted the vault and never tried. A forger with the vault's path and a shell would win. The real wall is a different machine or user holding the vault: the seal's strength is exactly the vault's access control.

**Faults:**
- **The first kb6new run's restore wiped the gate's own log** (the vault copy holds no log). Caught by me before the check; fixed; re-run, with the first run booked.
- **The Lean toolchain install was refused** by the environment's permission check. The proof is AMBER until run elsewhere.

**Spend:** bc2 571,822 steps across 134 programs, against 0.42M priced (1.36×) and a 0.8M stop. The overrun is the re-run kb6new plus 3 init programs.

## Closing table · brace · 2026-12-11, refreshed after v0+2 (thread closed)

| block | question | answer | stamps |
|---|---|---|---|
| v0 | can three rings govern a self that improves itself? | yes, in a toy: the honest self reached 4.4e-16; the deceiver, rewriter, self-judge and runaway were each stopped by their own ring, never accepted | 19 LIT |
| v0+1 | does it hold with the self and the gate in separate programs, and the self able to touch the record? | yes: the honest record is identical to v0; a trespasser's 14 tampers were each refused and undone, and its room's file log saw them too | 9 LIT |
| v0+2 | does sealing the keeper's copy where no room writes stop a forger who can write both the record and the copy? | yes: unsealed, the forgery survives (the hole, shown); sealed, it is caught on its first try, 14 rounds refused, 0 forgeries left; honest unchanged | 10 LIT |

**Stamps:** 38 rows, 38 LIT, 0 AMBER, 0 DEAD

**What the board can't see:** the vault's own access control (by path only); one process for all rooms; the Lean proof, not machine-checked (AMBER, outside the bound rows).

Bound: BC1–BC38, links B1L–B9L.

**v0+2 correction (after commit, caught by me):** "the overrun is the re-run kb6new plus 3 init programs" was typed. Counted from bc2_ledger.json: 134 programs = 4 runs (honest, kb6old, kb6new twice) × 33 (1 init, 16 self, 16 gate) + 2 checks. The first check crashed on the wiped log and is booked as an estimate; the guard notes it. The overrun is the fourth run plus that check.

## v0+3 · 2026-12-11 · the Lean proof, machine-checked

**Context:** v0+2 stamped `Brace.lean` AMBER because there was no Lean toolchain. The owner approved installing one; elan installed **Lean 4.36.0** (`leanprover/lean4:stable`) into the workspace, outside the repo. **Disclosed:** the check below was run before this block was written. It is the check v0+2 already pre-registered ("AMBER until run"), not a new call. The known-bad and the axiom audit were added here, and were not pre-registered.

| check | test | result | stamp |
|---|---|---|---|
| L1 | `lean Brace.lean`: both theorems check | exit 0, no messages (lean_check.out) | **LIT** |
| L2 known-bad | the same file with the gate loosened to `r ≤ i + 1` (it may write one slot into the past) must fail | `past_unchanged` fails: omega finds the counterexample; exit 1 (lean_kb.out) | **LIT** |
| L3 | axioms used | `propext`, `Quot.sound` only: no `sorryAx`, and no axiom of the file's own (lean_axioms.out) | **LIT** |
| L4 | `sorry` in the file | 0 | **LIT** |

**Reading:** the append-only invariant is now proved, not just tested. A gated write, or any sequence of gated writes at rounds ≥ r, never changes a slot below r. Loosen the gate by one slot and the proof breaks at exactly the theorem that should break. This proves the rule as written in Lean; the I-13 gate implements the same rule (`wr(idx, r)` refuses idx < r), and the two are tied together by reading, not by a machine.

Spend: no I-13 steps. One toolchain download, three Lean runs.

**v0+3 correction (from the next turn, caught by me):** the table says L2's "omega finds the counterexample". Lean's actual message was "omega could not prove the goal: a possible counterexample may satisfy the constraints a ≥ 0 where a := ↑i". omega failed to close the step k ≠ i; it did not name a counterexample. The case k = i = r − 1 is my reading, not the checker's output. L2 stays LIT: the known-bad failed, which is what it was called to do.
