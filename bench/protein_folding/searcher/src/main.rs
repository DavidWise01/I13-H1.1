//! hp-searcher: the runner. Hunts low-energy folds of N1's 731-bead HP chain on the
//! 3D cubic lattice with pull moves + simulated annealing, one chain per CPU core.
//! It proves nothing. Every fold it reports is handed to the I-13 referee, and only a
//! VERDICT = 1 from the referee makes the fold believed.
//!
//! usage: hp-searcher <seconds> <seed> <out.json> [--from serpentine|<fold.json>]
//! also writes <out>.line: a ready-to-append entry for archivist.i13
//! A logic benchmark on the HP lattice model, not a physical protein model.

use std::{env, fs, sync::OnceLock, thread, time::Instant};

/// the chain being folded: N1 by default, or any H/P string given with --seq (v0+1)
static SEQ: OnceLock<Vec<bool>> = OnceLock::new();
#[inline]
fn nn() -> usize { SEQ.get().unwrap().len() }
/// toroidal world (v0+2): side of the periodic box, 0 = the ordinary open grid
static TORUS: OnceLock<i32> = OnceLock::new();
/// v0+3: --tidy w, a fading penalty on sticky faces that look at empty space (0 = off, the default)
static TIDY: OnceLock<f64> = OnceLock::new();
/// v0+32 (2026-12-08): --tries N limits each thread by work, not seconds. The schedule (heat cycles, snapshots, tidy fade)
/// then runs on a work clock: el = secs * tries / N. With --tries the run is the same on any machine and after any restart.
static TRIES: OnceLock<u64> = OnceLock::new();
/// v0+33 (2026-12-09): --ckpt N writes each thread's whole search state to OUT.ckpt.tT every N tries (atomic rename) and, if that
/// file exists when the run starts, resumes from it. Needs --tries (the work clock), so the resumed run is the same run, try for try.
/// Refused with tidy, noble, pull or breath weights (their running counts are not saved). Diagnostic counters restart at 0.
static CKPT: OnceLock<(u64, String)> = OnceLock::new();
/// v0+34 (2026-12-10): --freeze LO HI: only beads LO..=HI may move. Any proposed move that would shift a bead outside that range
/// is refused before it is applied (counted in FROZEN_REFUSED). Used to search the tail (beads 210-299) with the core held fixed.
static FREEZE: OnceLock<(usize, usize)> = OnceLock::new();
static FROZEN_REFUSED: std::sync::atomic::AtomicU64 = std::sync::atomic::AtomicU64::new(0);
fn ck_coords(v: &[[i32; 3]]) -> String { v.iter().map(|q| format!("{} {} {}", q[0], q[1], q[2])).collect::<Vec<_>>().join(" ") }
fn ck_parse(s: &str) -> Vec<[i32; 3]> { let n: Vec<i32> = s.split_whitespace().map(|x| x.parse().unwrap()).collect(); n.chunks(3).map(|c| [c[0], c[1], c[2]]).collect() }
static CODONS: OnceLock<bool> = OnceLock::new();
/// v0+5 (2026-12-02): --quad = the quadratic runner book (16 meanings: what x where, wobble on letter 3; codons.v0p1 ordering 0)
static QUAD: OnceLock<bool> = OnceLock::new();
#[inline]
fn tl() -> i32 { *TORUS.get().unwrap() }
/// v0+28 (2026-12-05): --torus3 X Y Z, a wrap-around box that need not be a cube (all three even, so the chessboard still holds).
/// dims() is the box; with plain --torus L it is [L, L, L] and every path below behaves exactly as before.
static TD: OnceLock<[i32; 3]> = OnceLock::new();
fn dims() -> [i32; 3] { if let Some(d) = TD.get() { *d } else { let t = tl(); [t, t, t] } }
const S: i32 = 128; // grid side; legal coordinates are 1..=126 (the referee checks the same range)
const DIRS: [[i32; 3]; 6] = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]];
/// v0+29 (2026-12-06): thin boxes. On a side of 2, a step up and a step down land in the same cell, so that axis gives one
/// neighbour, not two. dirs() is DIRS with the duplicate dropped (5 directions per 2-wide side); on every other box it is DIRS.
static DL: OnceLock<Vec<[i32; 3]>> = OnceLock::new();
fn dirs() -> &'static [[i32; 3]] {
    DL.get_or_init(|| { let d = dims(); DIRS.iter().copied().filter(|v| !(tl() > 0 && (0..3).any(|k| v[k] == -1 && d[k] == 2))).collect() })
}

/// N1's sequence rule, copied from n1_hydrophobic_oracle.i13 (the referee recomputes it in I-13).
fn hydro(i: usize) -> bool {
    let i = i as i64;
    ((i * 17 + (i - i % 3) / 3 + 5) % 11) < 6
}

/// N1's fixed snake through a 9x9x9 cube, moved to the middle of the grid.
fn serpentine(i: usize) -> [i32; 3] {
    let z = (i / 81) as i32;
    let w = (i % 81) as i32;
    let row = w / 9;
    let y = if z % 2 == 0 { row } else { 8 - row };
    let col = (i % 9) as i32;
    let x = if (row + z) % 2 == 0 { col } else { 8 - col };
    [x + 60, y + 60, z + 60]
}

/// any chain up to 1000 beads: rows of 10 in one plane, inside the legal range
fn flat_snake(i: usize) -> [i32; 3] {
    let row = (i / 10) as i32;
    let col = (i % 10) as i32;
    let x = if row % 2 == 0 { col } else { 9 - col };
    [x + 60, row + 14, 64]
}

/// fills an L-torus row by row; the row direction follows a global row counter, so it stays connected for any L
fn torus_snake(i: usize) -> [i32; 3] {
    let d = dims(); let (lx, ly) = (d[0] as usize, d[1] as usize);
    let z = i / (lx * ly);
    let r = (i / lx) % ly;
    let y = if z % 2 == 0 { r } else { ly - 1 - r };
    let c = i % lx;
    let x = if (z * ly + r) % 2 == 0 { c } else { lx - 1 - c };
    [x as i32, y as i32, z as i32]
}

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        let mut x = self.0;
        x ^= x << 13;
        x ^= x >> 7;
        x ^= x << 17;
        self.0 = x;
        x
    }
    fn below(&mut self, n: usize) -> usize {
        (self.next() % n as u64) as usize
    }
    fn unit(&mut self) -> f64 {
        (self.next() >> 11) as f64 / (1u64 << 53) as f64
    }
}

#[inline]
fn gi(q: [i32; 3]) -> usize {
    if tl() > 0 { let d = dims(); return ((q[0] * d[1] + q[1]) * d[2] + q[2]) as usize; }
    ((q[0] * S + q[1]) * S + q[2]) as usize
}
#[inline]
fn inb(q: [i32; 3]) -> bool {
    if tl() > 0 { return true; } // a torus has no edge
    q.iter().all(|&c| c >= 1 && c <= S - 2)
}
#[inline]
fn add(a: [i32; 3], b: [i32; 3]) -> [i32; 3] {
    let t = tl();
    if t > 0 { let d = dims(); return [(a[0] + b[0] + d[0]) % d[0], (a[1] + b[1] + d[1]) % d[1], (a[2] + b[2] + d[2]) % d[2]]; }
    [a[0] + b[0], a[1] + b[1], a[2] + b[2]]
}
#[inline]
fn sub(a: [i32; 3], b: [i32; 3]) -> [i32; 3] {
    let t = tl();
    let dm = dims();
    let w = |d: i32, t: i32| -> i32 { if t > 0 { let r = ((d % t) + t) % t; if r > t / 2 { r - t } else { r } } else { d } };
    if t > 0 { return [w(a[0] - b[0], dm[0]), w(a[1] - b[1], dm[1]), w(a[2] - b[2], dm[2])]; }
    [a[0] - b[0], a[1] - b[1], a[2] - b[2]]
}
#[inline]
fn adj(a: [i32; 3], b: [i32; 3]) -> bool {
    let d = sub(a, b);
    d[0].abs() + d[1].abs() + d[2].abs() == 1
}

struct Chain {
    p: Vec<[i32; 3]>,
    h: Vec<bool>,
    grid: Vec<u16>, // bead index + 1, 0 = empty
    mark: Vec<bool>,
}

impl Chain {
    fn new(p: Vec<[i32; 3]>) -> Self {
        let cells = if tl() > 0 { let d = dims(); d[0] * d[1] * d[2] } else { S * S * S };
        let mut grid = vec![0u16; cells as usize];
        for (i, &q) in p.iter().enumerate() {
            assert!(inb(q), "start bead {} out of range", i);
            assert!(grid[gi(q)] == 0, "start fold collides at bead {}", i);
            grid[gi(q)] = (i + 1) as u16;
        }
        for i in 1..nn() {
            assert!(adj(p[i - 1], p[i]), "start fold has a broken bond at {}", i);
        }
        Chain { h: SEQ.get().unwrap().clone(), p, grid, mark: vec![false; nn()] }
    }
    #[inline]
    fn at(&self, q: [i32; 3]) -> Option<usize> {
        let v = self.grid[gi(q)];
        if v == 0 { None } else { Some(v as usize - 1) }
    }
    /// full recount, used only for checks
    fn energy(&self) -> i32 {
        let mut c = 0;
        for i in 0..nn() {
            if !self.h[i] { continue; }
            for d in dirs().iter().copied() {
                if let Some(j) = self.at(add(self.p[i], d)) {
                    if j > i + 1 && self.h[j] { c += weightd(i, j, d); }
                }
            }
        }
        -c
    }
    /// v0+13 (2026-12-03): the breath. Every bead (plain too) breathes: bead i contracts while frac(ph + i / lam) < 1/2,
    /// else expands. Touching beads both contracting: gravity pulls (-1); both expanding: void pushes (+1); else 0.
    /// Contacts touching the moved beads, each counted once. A SEARCH bias only: never part of the scored energy.
    fn breathe(&self, moved: &[usize], ph: f64, lam: f64) -> f64 {
        let (duty, plain_only) = BREATH2.get().copied().unwrap_or((0.5, false));
        // v0+14: --breath-duty D contracts for the fraction D of each breath (0.5 = even, which cancels);
        // --breath-plain lets only plain beads breathe (sticky beads hold still: 0)
        let sg = |i: usize| -> f64 { if plain_only && self.h[i] { 0.0 } else if (ph + i as f64 / lam).fract() < duty { 1.0 } else { -1.0 } };
        let mut c2 = 0.0;
        for &i in moved {
            for d in dirs().iter().copied() {
                if let Some(j) = self.at(add(self.p[i], d)) {
                    if (j as isize - i as isize).abs() > 1 {
                        let (si, sj) = (sg(i), sg(j));
                        if si == sj && si != 0.0 { c2 += si * if self.mark[j] { 1.0 } else { 2.0 }; }
                    }
                }
            }
        }
        -(c2 / 2.0)
    }
    /// contacts touching the marked (moved) beads, each counted once
    fn local(&self, moved: &[usize]) -> i32 {
        let mut c2 = 0;
        for &i in moved {
            if !self.h[i] { continue; }
            for d in dirs().iter().copied() {
                if let Some(j) = self.at(add(self.p[i], d)) {
                    if (j as isize - i as isize).abs() > 1 && self.h[j] {
                        c2 += weightd(i, j, d) * if self.mark[j] { 1 } else { 2 };
                    }
                }
            }
        }
        -(c2 / 2)
    }
    /// v0+3 (2026-12-02): faces of affected H beads that look at an empty cell. Affected = the moved beads, plus every bead
    /// sitting next to a cell a moved bead left or entered (passed in as `cells`). Each bead counted once.
    fn empties(&self, moved: &[usize], cells: &[[i32; 3]], seen: &mut Vec<usize>) -> i32 {
        seen.clear();
        let mut n = 0;
        let mut visit = |b: usize, ch: &Chain, seen: &mut Vec<usize>, n: &mut i32| {
            if !ch.h[b] || seen.contains(&b) { return; }
            seen.push(b);
            for d in dirs().iter().copied() { if ch.at(add(ch.p[b], d)).is_none() { *n += 1; } }
        };
        for &b in moved { visit(b, self, seen, &mut n); }
        for &c in cells { for d in dirs().iter().copied() { if let Some(b) = self.at(add(c, d)) { visit(b, self, seen, &mut n); } } }
        n
    }
    /// full count of H faces looking at empty cells, used only for checks
    fn empties_all(&self) -> i32 {
        let mut n = 0;
        for i in 0..nn() { if self.h[i] { for d in dirs().iter().copied() { if self.at(add(self.p[i], d)).is_none() { n += 1; } } } }
        n
    }
    /// move beads; on any collision or broken bond, undo and return false
    fn apply(&mut self, mv: &[(usize, [i32; 3])], old: &mut Vec<(usize, [i32; 3])>) -> bool {
        old.clear();
        for &(i, _) in mv { old.push((i, self.p[i])); self.grid[gi(self.p[i])] = 0; }
        let mut placed = 0;
        let mut ok = true;
        for &(i, q) in mv {
            if !inb(q) || self.grid[gi(q)] != 0 { ok = false; break; }
            self.grid[gi(q)] = (i + 1) as u16;
            placed += 1;
        }
        if ok {
            for &(i, q) in mv { self.p[i] = q; }
            for &(i, _) in mv {
                if (i > 0 && !adj(self.p[i], self.p[i - 1])) || (i + 1 < nn() && !adj(self.p[i], self.p[i + 1])) {
                    ok = false;
                    break;
                }
            }
            if !ok {
                for &(_, q) in mv { self.grid[gi(q)] = 0; }
                for &(i, q) in old.iter() { self.p[i] = q; self.grid[gi(q)] = (i + 1) as u16; }
                return false;
            }
            return true;
        }
        for &(_, q) in &mv[..placed] { self.grid[gi(q)] = 0; }
        for &(i, q) in old.iter() { self.grid[gi(q)] = (i + 1) as u16; }
        false
    }
    fn revert(&mut self, old: &[(usize, [i32; 3])]) {
        for &(i, _) in old { self.grid[gi(self.p[i])] = 0; }
        for &(i, q) in old { self.p[i] = q; self.grid[gi(q)] = (i + 1) as u16; }
    }
}

/// One pull move. In the mapped frame the anchor is bead k+1 and beads k, k-1, ... are pulled.
/// fwd = false mirrors the chain so the pull runs the other way.
fn pull(ch: &Chain, rng: &mut Rng, out: &mut Vec<(usize, [i32; 3])>, force: Option<usize>) -> bool {
    out.clear();
    let fwd = rng.below(2) == 0;
    let m = |k: isize| -> usize { if fwd { k as usize } else { nn() - 1 - k as usize } };
    let k = match force { Some(b) => (if fwd { b } else { nn() - 1 - b }) as isize, None => rng.below(nn()) as isize };
    if k == nn() as isize - 1 {
        // free end: hop to any empty neighbour of its bonded partner
        let q = add(ch.p[m(k - 1)], dirs()[rng.below(dirs().len())]);
        if !inb(q) || ch.at(q).is_some() { return false; }
        out.push((m(k), q));
        return true;
    }
    let pk = ch.p[m(k)];
    let pa = ch.p[m(k + 1)];
    let u = dirs()[rng.below(dirs().len())];
    let l = add(pa, u);
    let dl = sub(l, pk);
    if dl.iter().filter(|&&c| c != 0).count() != 2 || dl.iter().map(|c| c.abs()).sum::<i32>() != 2 { return false; }
    if !inb(l) || ch.at(l).is_some() { return false; }
    out.push((m(k), l));
    if k == 0 { return true; }
    let c = add(pk, u); // completes the square pa, l, c, pk
    if c == ch.p[m(k - 1)] { return true; }
    if !inb(c) || ch.at(c).is_some() { return false; }
    out.push((m(k - 1), c));
    let mut last = c;
    let mut j = k - 2;
    while j >= 0 {
        let oj = ch.p[m(j)];
        if adj(oj, last) { break; }
        let np = ch.p[m(j + 2)]; // old cell of bead j+2, just vacated
        out.push((m(j), np));
        last = np;
        j -= 1;
    }
    true
}


/// v0+4 (2026-12-02): the Runner's codon book. Codon c in 0..64 reads as three letters b1 b2 b3 over U C A G (c = 16 b1 + 4 b2 + b3).
///   b1 = what:  U pull at any bead · C pull at a sticky bead · A regrow a loop anywhere · G regrow a loop through a sticky bead
///   b2 = loop length for A and G: 2, 3, 4, 6 beads (a pull ignores it: synonymous)
///   b3 = wobble: ignored by every move (synonymous), as nature mostly ignores its third letter
/// Must match RUNNER_BOOK in codons.i13.
const LOOP: [usize; 4] = [2, 3, 4, 6];
/// v0+6 (2026-12-02): --bigloops swaps the regrow lengths for 6, 8, 10, 12 (the second letter still picks which)
const BIGLOOP: [usize; 4] = [6, 8, 10, 12];
static BIG: OnceLock<bool> = OnceLock::new();
/// v0+7 (2026-12-02): --kick k forces k random 12-bead re-threads before annealing, accepted whatever they cost.
/// The leg's best still starts as the unkicked start fold, so a kick can never make the claim worse.
static KICK: OnceLock<usize> = OnceLock::new();
/// v0+10 (2026-12-03): --colors STRING gives every sticky bead a colour charge (R, G or B; P for plain beads).
/// A contact then counts only between UNLIKE colours: colour wants to be neutral. Without it, every H-H contact counts.
static COL: OnceLock<Vec<u8>> = OnceLock::new();
fn unlike(i: usize, j: usize) -> bool { match COL.get() { Some(c) => c[i] != c[j], None => true } }
/// v0+11 (2026-12-03): --colors8 DIGITS gives every bead a 3-bit colour 0..7 (2^3: each bit a colour on or off; 0 = lack of
/// colour). A contact between sticky beads then weighs the number of bits that differ (0 to 3). --colors is the 1-bit case.
static COL8: OnceLock<Vec<u8>> = OnceLock::new();
/// v0+12 (2026-12-03): --forces HEX gives every bead 8 channels, 2 hex digits each: high nibble = inputs (w x y z),
/// low nibble = outputs (w x y z). A contact bonds on force f when one bead's output meets the other's input, either way.
static FORCES: OnceLock<Vec<u8>> = OnceLock::new();
/// v0+13: --breath G PERIOD LAMBDA : breath strength G, one breath every PERIOD seconds, phase wave of LAMBDA beads
static BREATH: OnceLock<(f64, f64, f64)> = OnceLock::new();
static BREATH2: OnceLock<(f64, bool)> = OnceLock::new();
/// v0+14 (2026-12-03): --fweights a,b,c,d weighs bonds on w, x, y, z (integers; default 1,1,1,1).
/// --spins DIGITS gives every bead a spin axis 0 (x), 1 (y), 2 (z), held fixed in the lattice (gyroscopic rigidity: the
/// axis is tethered to the fabric, not the chain). A contact bonds only if its direction is perpendicular to BOTH axes.
static FW: OnceLock<[i32; 4]> = OnceLock::new();
static SPINS: OnceLock<Vec<u8>> = OnceLock::new();
fn axis_of(d: [i32; 3]) -> u8 { if d[0] != 0 { 0 } else if d[1] != 0 { 1 } else { 2 } }
/// v0+15 (2026-12-03): --precess : the spin axes precess x -> y -> z about the long diagonal. Averaged over the 3 phases a
/// contact passes the gate 2 times if the two beads share an axis, 1 time if not, whatever its direction (precess.i13).
/// The weight is then (bonds) x (2 or 1): the score in thirds of a full precession.
static PRECESS: OnceLock<bool> = OnceLock::new();
/// v0+16 (2026-12-03): --cone V,HIN,HQUAD with --cphase DIGITS (0..3, quarter turns): every top's axis circles at a fixed angle
/// about vertical (z). Turn-averaged weight (cone.i13): vertical contacts V; horizontal contacts HIN if the two beads' phases
/// differ by 0 or a half turn, HQUAD if by a quarter turn. Bonds are multiplied by that weight.
static CONE: OnceLock<([i32; 3], Vec<u8>)> = OnceLock::new();
fn weightd(i: usize, j: usize, d: [i32; 3]) -> i32 {
    if let Some((w, ph)) = CONE.get() {
        let f = if axis_of(d) == 2 { w[0] } else if (ph[i] as i32 - ph[j] as i32).rem_euclid(2) == 0 { w[1] } else { w[2] };
        return weight(i, j) * f;
    }
    if let Some(sp) = SPINS.get() {
        if PRECESS.get().copied().unwrap_or(false) { return weight(i, j) * if sp[i] == sp[j] { 2 } else { 1 }; }
        let a = axis_of(d); if sp[i] == a || sp[j] == a { return 0; }
    }
    weight(i, j)
}
fn weight(i: usize, j: usize) -> i32 {
    if let Some(f) = FORCES.get() {
        let (a, b) = (f[i], f[j]);
        let fw = FW.get().copied().unwrap_or([1, 1, 1, 1]);
        let mut s = 0;
        for k in 0..4 { // k = 0 is w: input bit 7, output bit 3
            let (ib, ob) = (7 - k, 3 - k);
            s += fw[k] * ((((a >> ob) & 1) & ((b >> ib) & 1)) + (((b >> ob) & 1) & ((a >> ib) & 1))) as i32;
        }
        return s;
    }
    if let Some(c) = COL8.get() { return (c[i] ^ c[j]).count_ones() as i32; }
    if unlike(i, j) { 1 } else { 0 }
}
/// v0+8 (2026-12-02): --snap k dir : thread 0 writes its CURRENT fold k times, evenly through the leg, to dir/snapNN.json
static SNAP: OnceLock<(usize, String)> = OnceLock::new();
/// v0+8: --thi x sets the hottest temperature of each cycle (default 1.6). The default melts a 300-bead record within the
/// first moments of a leg (snapshot finding), so a "continuation" is really a fresh start; a low --thi keeps the start.
static THI: OnceLock<f64> = OnceLock::new();
/// v0+9 (2026-12-02): --tlo x sets the coolest temperature of each cycle (default 0.28), for a breathing schedule
static TLO: OnceLock<f64> = OnceLock::new();
fn tdist(a: [i32; 3], b: [i32; 3]) -> i32 { let d = sub(a, b); d[0].abs() + d[1].abs() + d[2].abs() }
/// Cut beads s..s+len-1 out and re-thread them by a random self-avoiding walk that still meets its neighbours.
/// Proposes only; Chain::apply judges collisions and bonds.
/// v0+17 (2026-12-03): --pivot P. With probability P a move is a PIVOT: pick bead k and a side (head or tail); rebuild
/// that whole side bond by bond with one of the cube's 47 non-identity symmetries (axis permutation x signs) applied to
/// every bond step. One move can swing 150 beads: something cool patience cannot do. apply() vacates before placing.
static PIVOT: OnceLock<f64> = OnceLock::new();
fn pivot(ch: &Chain, rng: &mut Rng, out: &mut Vec<(usize, [i32; 3])>) -> bool {
    out.clear();
    let n = nn();
    let k = 1 + rng.below(n - 2);
    let perms = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]];
    let (pm, sg) = loop {
        let pm = perms[rng.below(6)];
        let sg = [if rng.below(2) == 0 { 1 } else { -1 }, if rng.below(2) == 0 { 1 } else { -1 }, if rng.below(2) == 0 { 1 } else { -1 }];
        if !(pm == [0, 1, 2] && sg == [1, 1, 1]) { break (pm, sg); }
    };
    let step = |a: [i32; 3], b: [i32; 3]| -> [i32; 3] {
        let mut d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]];
        for c in d.iter_mut() { if *c > 1 { *c = -1; } else if *c < -1 { *c = 1; } } // on the torus a bond reads 7 or -7 across the wrap
        d
    };
    let turn = |d: [i32; 3]| -> [i32; 3] { [sg[0] * d[pm[0]], sg[1] * d[pm[1]], sg[2] * d[pm[2]]] };
    let tail = rng.below(2) == 0;
    let mut cur = ch.p[k];
    if tail {
        for j in k + 1..n { let d = turn(step(ch.p[j - 1], ch.p[j])); cur = add(cur, d); out.push((j, cur)); }
    } else {
        for j in (0..k).rev() { let d = turn(step(ch.p[j + 1], ch.p[j])); cur = add(cur, d); out.push((j, cur)); }
    }
    true
}
/// v0+35 (2026-12-10, well 62): --turns P. With probability P a move is one of HIS FOUR TURNS around the singlet:
/// half the time a tail turn (pick bead k, turn every bond after it by U (x,-y,-z), B (-x,y,z), I (-x,-y,-z) or S (x,y,-z));
/// half the time a STRETCH turn (beads i<j that share two coordinates, so they sit on one lattice line; the beads between them
/// get one of the 3 isometries that fix that line: the half-turn about it or a mirror in one of the two planes holding it).
/// Ends stay put in a stretch turn. Only the four sign flips: no axis swaps (the ring is 32 long and 4 wide).
static TURNS: OnceLock<f64> = OnceLock::new();
static TURN_TRIED: std::sync::atomic::AtomicU64 = std::sync::atomic::AtomicU64::new(0);
fn turns(ch: &Chain, rng: &mut Rng, out: &mut Vec<(usize, [i32; 3])>) -> bool {
    out.clear();
    let n = nn(); let d = dims();
    let wrapc = |v: i32, l: i32| -> i32 { ((v % l) + l) % l };
    if rng.below(2) == 0 {
        let sgs = [[1, -1, -1], [-1, 1, 1], [-1, -1, -1], [1, 1, -1]];
        let sg = sgs[rng.below(4)];
        let k = 1 + rng.below(n - 2);
        let step = |a: [i32; 3], b: [i32; 3]| -> [i32; 3] { let mut v = [b[0] - a[0], b[1] - a[1], b[2] - a[2]]; for c in v.iter_mut() { if *c > 1 { *c = -1; } else if *c < -1 { *c = 1; } } v };
        let mut cur = ch.p[k];
        for j in k + 1..n { let s = step(ch.p[j - 1], ch.p[j]); cur = add(cur, [sg[0] * s[0], sg[1] * s[1], sg[2] * s[2]]); out.push((j, cur)); }
        true
    } else {
        let i = rng.below(n - 2);
        let mut cands: [usize; 64] = [0; 64]; let mut nc = 0;
        for j in i + 2..(i + 64).min(n) { let same = (0..3).filter(|&a| ch.p[i][a] == ch.p[j][a]).count(); if same == 2 && nc < 64 { cands[nc] = j; nc += 1; } }
        if nc == 0 { return false; }
        let j = cands[rng.below(nc)];
        let ax = (0..3).find(|&a| ch.p[i][a] != ch.p[j][a]).unwrap();
        let o: Vec<usize> = (0..3).filter(|&a| a != ax).collect();
        let k = rng.below(3);
        for m in i + 1..j { let mut q = ch.p[m]; for (qi, &a) in o.iter().enumerate() { if k == 0 || k == qi + 1 { q[a] = wrapc(2 * ch.p[i][a] - ch.p[m][a], d[a]); } } out.push((m, q)); }
        true
    }
}
fn regrow(ch: &Chain, rng: &mut Rng, out: &mut Vec<(usize, [i32; 3])>, len: usize, sticky: bool) -> bool {
    out.clear();
    let n = nn();
    if len >= n { return false; }
    let s = if sticky {
        let mut h = rng.below(n);
        let mut tries = 0;
        while !ch.h[h] { h = rng.below(n); tries += 1; if tries > 64 { return false; } }
        let back = rng.below(len);
        if h < back { 0 } else { (h - back).min(n - len) }
    } else { rng.below(n - len + 1) };
    let e = s + len; // first bead after the loop
    // grow away from a fixed neighbour; toward the other one if it exists
    let (from, target, order): (usize, Option<usize>, Vec<usize>) = if s > 0 {
        (s - 1, if e < n { Some(e) } else { None }, (s..e).collect())
    } else { (e, None, (s..e).rev().collect()) };
    let mut cur = ch.p[from];
    let mut used: Vec<[i32; 3]> = Vec::with_capacity(len);
    for (k, &b) in order.iter().enumerate() {
        let left = (len - 1 - k) as i32; // beads still to place after this one
        let mut cand = [[0i32; 3]; 6];
        let mut nc = 0;
        for d in dirs().iter() {
            let q = add(cur, *d);
            if !inb(q) || used.contains(&q) { continue; }
            if let Some(o) = ch.at(q) { if o < s || o >= e { continue; } }
            if let Some(t) = target {
                let dt = tdist(q, ch.p[t]);
                if dt == 0 || dt > left + 1 || (tl() % 2 == 0 && (left + 1 - dt) % 2 != 0) { continue; }
            }
            cand[nc] = q; nc += 1;
        }
        if nc == 0 { return false; }
        let q = cand[rng.below(nc)];
        out.push((b, q)); used.push(q); cur = q;
        let _ = b;
    }
    true
}

/// v0+18 (2026-12-03): --room P. With probability P a move is a MAKE-ROOM re-thread: cut a stretch of 16 to 24 beads around a
/// sticky bead and grow it back bead by bead through the holes it left and any empty cell, choosing each next cell with odds
/// exp(new weighted contacts / temperature) among the cells that can still reach the far end. A blind 20-bead walk almost never
/// lands well in a 59%-full box; a leaning walk makes room where the contacts are. Proposes only; Metropolis judges the total.
static ROOM: OnceLock<f64> = OnceLock::new();
fn room(ch: &Chain, rng: &mut Rng, out: &mut Vec<(usize, [i32; 3])>, temp: f64) -> bool {
    out.clear();
    let n = nn();
    let len = 16 + rng.below(9);
    if len + 2 >= n { return false; }
    let mut h = rng.below(n); let mut tries = 0;
    while !ch.h[h] { h = rng.below(n); tries += 1; if tries > 64 { return false; } }
    let s = { let back = rng.below(len); if h < back + 1 { 1 } else { (h - back).min(n - len - 1) } };
    let e = s + len;
    let (from, t) = (s - 1, e);
    let mut cur = ch.p[from];
    let mut used: Vec<([i32; 3], usize)> = Vec::with_capacity(len);
    for b in s..e {
        let left = (e - 1 - b) as i32;
        let mut cand = [[0i32; 3]; 6]; let mut wt = [0f64; 6]; let mut nc = 0; let mut tot = 0.0;
        for d in dirs().iter() {
            let q = add(cur, *d);
            if !inb(q) || used.iter().any(|u| u.0 == q) { continue; }
            if let Some(o) = ch.at(q) { if o < s || o >= e { continue; } }
            let dt = tdist(q, ch.p[t]);
            if dt == 0 || dt > left + 1 || (tl() % 2 == 0 && (left + 1 - dt) % 2 != 0) { continue; }
            let mut g = 0;
            if ch.h[b] {
                for d2 in dirs().iter() {
                    let r = add(q, *d2);
                    let who = match ch.at(r) { Some(o) if o < s || o >= e => Some(o), _ => used.iter().find(|u| u.0 == r).map(|u| u.1) };
                    if let Some(o) = who { if (o as isize - b as isize).abs() > 1 && ch.h[o] { g += weightd(b, o, *d2); } }
                }
            }
            let w = (g as f64 / temp.max(1e-6)).min(60.0).exp();
            cand[nc] = q; wt[nc] = w; tot += w; nc += 1;
        }
        if nc == 0 { return false; }
        let mut x = rng.unit() * tot; let mut k = 0;
        while k + 1 < nc && x >= wt[k] { x -= wt[k]; k += 1; }
        let q = cand[k];
        out.push((b, q)); used.push((q, b)); cur = q;
    }
    true
}

/// v0+19 (2026-12-04): --room2 P. A DOUBLE make-room move: cut TWO stretches of 10 to 16 beads whose sticky centres sit within
/// 3 steps of each other but at least 30 beads apart on the chain, then grow both back (first, then second) through the union
/// of their holes, leaning to contacts as --room does. The sequence cannot be reordered; what the two stretches trade is SPACE:
/// one can take cells the other gave up. Proposes only; Metropolis judges the total.
static ROOM2: OnceLock<f64> = OnceLock::new();
fn room2(ch: &Chain, rng: &mut Rng, out: &mut Vec<(usize, [i32; 3])>, temp: f64) -> bool {
    out.clear();
    let n = nn();
    let pick = |rng: &mut Rng| -> Option<usize> { for _ in 0..64 { let h = rng.below(n); if ch.h[h] { return Some(h); } } None };
    let h1 = match pick(rng) { Some(h) => h, None => return false };
    let mut h2 = n;
    for _ in 0..200 { if let Some(h) = pick(rng) { if (h as isize - h1 as isize).abs() >= 30 && tdist(ch.p[h], ch.p[h1]) <= 3 { h2 = h; break; } } }
    if h2 == n { return false; }
    let mut cuts: Vec<(usize, usize)> = Vec::new();
    for &h in [h1, h2].iter() {
        let len = 10 + rng.below(7);
        let back = rng.below(len);
        let s = if h < back + 1 { 1 } else { (h - back).min(n - len - 1) };
        cuts.push((s, s + len));
    }
    cuts.sort();
    if cuts[0].1 + 1 >= cuts[1].0 { return false; }
    let incut = |o: usize| cuts.iter().any(|&(s, e)| o >= s && o < e);
    let mut used: Vec<([i32; 3], usize)> = Vec::with_capacity(32);
    for &(s, e) in cuts.iter() {
        let mut cur = ch.p[s - 1];
        for b in s..e {
            let left = (e - 1 - b) as i32;
            let mut cand = [[0i32; 3]; 6]; let mut wt = [0f64; 6]; let mut nc = 0; let mut tot = 0.0;
            for d in dirs().iter() {
                let q = add(cur, *d);
                if !inb(q) || used.iter().any(|u| u.0 == q) { continue; }
                if let Some(o) = ch.at(q) { if !incut(o) { continue; } }
                let dt = tdist(q, ch.p[e]);
                if dt == 0 || dt > left + 1 || (tl() % 2 == 0 && (left + 1 - dt) % 2 != 0) { continue; }
                let mut g = 0;
                if ch.h[b] {
                    for d2 in dirs().iter() {
                        let r = add(q, *d2);
                        let who = match ch.at(r) { Some(o) if !incut(o) => Some(o), _ => used.iter().find(|u| u.0 == r).map(|u| u.1) };
                        if let Some(o) = who { if (o as isize - b as isize).abs() > 1 && ch.h[o] { g += weightd(b, o, *d2); } }
                    }
                }
                let w = (g as f64 / temp.max(1e-6)).min(60.0).exp();
                cand[nc] = q; wt[nc] = w; tot += w; nc += 1;
            }
            if nc == 0 { return false; }
            let mut x = rng.unit() * tot; let mut k = 0;
            while k + 1 < nc && x >= wt[k] { x -= wt[k]; k += 1; }
            let q = cand[k];
            out.push((b, q)); used.push((q, b)); cur = q;
        }
    }
    true
}

/// v0+20 (2026-12-04): --aim P. An AIMED make-room move: pick a sticky bead with at least one BAD free face (a face against a plain
/// bead or an empty cell: one of the 47 the record wastes), cut 6 to 16 beads around it and grow them back leaning to contacts,
/// exactly as --room does. Same move, different target: the stretch is chosen where a contact is missing, not at random.
static AIM: OnceLock<f64> = OnceLock::new();
fn bad_face(ch: &Chain, i: usize) -> bool {
    if !ch.h[i] { return false; }
    for d in dirs().iter() {
        match ch.at(add(ch.p[i], *d)) {
            None => return true,
            Some(j) => { if (j as isize - i as isize).abs() > 1 && !ch.h[j] { return true; } }
        }
    }
    false
}
fn aim(ch: &Chain, rng: &mut Rng, out: &mut Vec<(usize, [i32; 3])>, temp: f64) -> bool {
    out.clear();
    let n = nn();
    let mut h = n;
    for _ in 0..256 { let k = rng.below(n); if bad_face(ch, k) { h = k; break; } }
    if h == n { return false; }
    let len = 6 + rng.below(11);
    let back = rng.below(len);
    let s = if h < back + 1 { 1 } else { (h - back).min(n - len - 1) };
    let e = s + len;
    let mut cur = ch.p[s - 1];
    let mut used: Vec<([i32; 3], usize)> = Vec::with_capacity(len);
    for b in s..e {
        let left = (e - 1 - b) as i32;
        let mut cand = [[0i32; 3]; 6]; let mut wt = [0f64; 6]; let mut nc = 0; let mut tot = 0.0;
        for d in dirs().iter() {
            let q = add(cur, *d);
            if !inb(q) || used.iter().any(|u| u.0 == q) { continue; }
            if let Some(o) = ch.at(q) { if o < s || o >= e { continue; } }
            let dt = tdist(q, ch.p[e]);
            if dt == 0 || dt > left + 1 || (tl() % 2 == 0 && (left + 1 - dt) % 2 != 0) { continue; }
            let mut g = 0;
            if ch.h[b] {
                for d2 in dirs().iter() {
                    let r = add(q, *d2);
                    let who = match ch.at(r) { Some(o) if o < s || o >= e => Some(o), _ => used.iter().find(|u| u.0 == r).map(|u| u.1) };
                    if let Some(o) = who { if (o as isize - b as isize).abs() > 1 && ch.h[o] { g += weightd(b, o, *d2); } }
                }
            }
            let w = (g as f64 / temp.max(1e-6)).min(60.0).exp();
            cand[nc] = q; wt[nc] = w; tot += w; nc += 1;
        }
        if nc == 0 { return false; }
        let mut x = rng.unit() * tot; let mut k = 0;
        while k + 1 < nc && x >= wt[k] { x -= wt[k]; k += 1; }
        let q = cand[k];
        out.push((b, q)); used.push((q, b)); cur = q;
    }
    true
}

/// v0+25 (2026-12-05): --lift P. LIFT THE BLANKET: 217 of the record's 254 open sticky faces press on plain beads. Pick a plain bead
/// that covers sticky faces (two or more preferred), cut 6 to 16 beads around it and grow them back leaning to contacts, as --aim
/// does; but the plain bead's old cell is closed to every plain bead of the stretch, so the blanket must move: the cell is left
/// open or taken by a sticky bead. Aim cut around the sticky bead; lift cuts around the plain one. Proposes only; Metropolis judges.
static LIFT: OnceLock<f64> = OnceLock::new();
fn covers(ch: &Chain, k: usize) -> usize {
    if ch.h[k] { return 0; }
    let mut c = 0;
    for d in dirs().iter() { if let Some(j) = ch.at(add(ch.p[k], *d)) { if ch.h[j] && (j as isize - k as isize).abs() > 1 { c += 1; } } }
    c
}
fn lift(ch: &Chain, rng: &mut Rng, out: &mut Vec<(usize, [i32; 3])>, temp: f64) -> bool {
    out.clear();
    let n = nn();
    let mut h = n; let mut h1 = n;
    for _ in 0..256 { let k = rng.below(n); let c = covers(ch, k); if c >= 2 { h = k; break; } if c == 1 && h1 == n { h1 = k; } }
    if h == n { h = h1; }
    if h == n || h < 1 || h + 1 >= n { return false; }
    let lifted = ch.p[h];
    let len = 6 + rng.below(11);
    let back = rng.below(len);
    let s = if h < back + 1 { 1 } else { (h - back).min(n - len - 1) };
    let e = s + len;
    let mut cur = ch.p[s - 1];
    let mut used: Vec<([i32; 3], usize)> = Vec::with_capacity(len);
    for b in s..e {
        let left = (e - 1 - b) as i32;
        let mut cand = [[0i32; 3]; 6]; let mut wt = [0f64; 6]; let mut nc = 0; let mut tot = 0.0;
        for d in dirs().iter() {
            let q = add(cur, *d);
            if !inb(q) || used.iter().any(|u| u.0 == q) { continue; }
            if q == lifted && !ch.h[b] { continue; }
            if let Some(o) = ch.at(q) { if o < s || o >= e { continue; } }
            let dt = tdist(q, ch.p[e]);
            if dt == 0 || dt > left + 1 || (tl() % 2 == 0 && (left + 1 - dt) % 2 != 0) { continue; }
            let mut g = 0;
            if ch.h[b] {
                for d2 in dirs().iter() {
                    let r = add(q, *d2);
                    let who = match ch.at(r) { Some(o) if o < s || o >= e => Some(o), _ => used.iter().find(|u| u.0 == r).map(|u| u.1) };
                    if let Some(o) = who { if (o as isize - b as isize).abs() > 1 && ch.h[o] { g += weightd(b, o, *d2); } }
                }
            }
            let w = (g as f64 / temp.max(1e-6)).min(60.0).exp();
            cand[nc] = q; wt[nc] = w; tot += w; nc += 1;
        }
        if nc == 0 { return false; }
        let mut x = rng.unit() * tot; let mut k = 0;
        while k + 1 < nc && x >= wt[k] { x -= wt[k]; k += 1; }
        let q = cand[k];
        out.push((b, q)); used.push((q, b)); cur = q;
    }
    true
}

/// v0+21 (2026-12-04): --noble W. A closed-shell sticky bead has all six neighbour cells holding sticky beads (no skin). Each
/// one earns a bonus W (lower score). Counted locally: only beads next to a cell a move empties or fills can change.
static NOBLE: OnceLock<f64> = OnceLock::new();
fn closed(ch: &Chain, i: usize) -> bool {
    if !ch.h[i] { return false; }
    for d in dirs().iter() { match ch.at(add(ch.p[i], *d)) { Some(j) if ch.h[j] => {}, _ => return false } }
    true
}
fn noble_set(ch: &Chain, mv: &[(usize, [i32; 3])], set: &mut Vec<usize>) {
    set.clear();
    for &(i, q) in mv {
        set.push(i);
        for c in [ch.p[i], q] { for d in dirs().iter() { if let Some(j) = ch.at(add(c, *d)) { set.push(j); } } }
    }
    set.sort_unstable(); set.dedup();
}
fn noble_count(ch: &Chain, set: &[usize]) -> i32 { set.iter().filter(|&&i| closed(ch, i)).count() as i32 }

/// v0+24 (2026-12-05): the shared count is now kept whenever a target is set, at any W (W = 0 counts without steering; W < 0 pushes the target contacts apart). Was: v0+22 (2026-12-04): --pull TARGET W. A bonus W for every contact the fold shares with TARGET (same two beads touching), so a
/// walk can be steered from one valley toward another. Energy (plain contacts) is unchanged; the run reports the route's PEAK
/// energy (its worst point: one route's saddle, an upper bound on the true pass) and how many target contacts it ends with.
static PULL: OnceLock<(std::collections::HashSet<u64>, f64)> = OnceLock::new();
/// v0+30 (2026-12-07): --wall X1 X2 W. A bias, not a score: each plain bead in layers X1..=X2 (first axis) counts +1,
/// each sticky bead there -1; the move's change in that count, times W, is subtracted from the acceptance score.
/// The contact count e and the best fold are untouched, so a reported result cannot be inflated by the bias.
static WALL: OnceLock<(i32, i32, f64)> = OnceLock::new();
/// v0+31 (2026-12-07): --split K W, used with --wall X1 X2. Beads before K count +1 when below the wall (layer < X1),
/// beads from K on count +1 when above it (layer > X2). Bias only, like --wall: e and the best fold are untouched.
static SPLIT: OnceLock<(usize, f64)> = OnceLock::new();
fn split_count(ch: &Chain, moved: &[usize]) -> i32 {
    match (SPLIT.get(), WALL.get()) { (Some(&(k, _)), Some(&(a, b, _))) => moved.iter().map(|&i| { let x = ch.p[i][0]; if (i < k && x < a) || (i >= k && x > b) { 1 } else { 0 } }).sum(), _ => 0 }
}
fn wall_count(ch: &Chain, moved: &[usize]) -> i32 {
    match WALL.get() { None => 0, Some(&(a, b, _)) => moved.iter().map(|&i| { let x = ch.p[i][0]; if x >= a && x <= b { if ch.h[i] { -1 } else { 1 } } else { 0 } }).sum() }
}
fn shared_moved(ch: &Chain, moved: &[usize], tgt: &std::collections::HashSet<u64>, buf: &mut Vec<u64>) -> i32 {
    buf.clear();
    for &i in moved {
        if !ch.h[i] { continue; }
        for d in dirs().iter() { if let Some(j) = ch.at(add(ch.p[i], *d)) {
            if ch.h[j] && (i as isize - j as isize).abs() > 1 { let k = (i.min(j) * 1000 + i.max(j)) as u64; if tgt.contains(&k) { buf.push(k); } } } }
    }
    buf.sort_unstable(); buf.dedup(); buf.len() as i32
}

/// v0+27 (2026-12-05): each thread also keeps AWAY, the best fold it reached after it first fell 8 or more contacts below its start (a run that
/// starts on a record and melts would otherwise only ever hand back the start). main writes each thread's AWAY fold to OUT.tN.json.
static AWAY: std::sync::Mutex<Vec<(usize, i32, Vec<[i32; 3]>)>> = std::sync::Mutex::new(Vec::new());
fn run(start: Vec<[i32; 3]>, secs: f64, seed: u64) -> (i32, Vec<[i32; 3]>, u64, u64, i32) {
    let mut ch = Chain::new(start);
    let mut rng = Rng(seed.wrapping_mul(0x9E3779B97F4A7C15) | 1);
    let mut e = ch.energy();
    let e0 = e;
    let (mut best, mut bestp) = (e, ch.p.clone());
    let e_start = e; let (mut left, mut away, mut awayp) = (false, i32::MAX, Vec::new());
    let kick = KICK.get().copied().unwrap_or(0);
    if kick > 0 {
        let (mut done, mut tries_k) = (0usize, 0u64);
        let (mut kv, mut ko) = (Vec::new(), Vec::new());
        while done < kick && tries_k < 10_000_000 {
            tries_k += 1;
            if regrow(&ch, &mut rng, &mut kv, 12, false) && !kv.iter().all(|&(i, q)| ch.p[i] == q) && ch.apply(&kv, &mut ko) { done += 1; }
        }
        e = ch.energy();
        eprintln!("kick: {} re-threads of 12 beads, energy {} -> {}", done, e0, e);
    }
    let mut after_kick = e; // v0+7: best reached after the kick, reported apart from the start
    let (mut mv, mut old, mut moved) = (Vec::new(), Vec::new(), Vec::new());
    let (mut cells, mut seen): (Vec<[i32; 3]>, Vec<usize>) = (Vec::new(), Vec::new());
    let tidy: f64 = TIDY.get().copied().unwrap_or(0.0);
    let mut emp = if tidy > 0.0 { ch.empties_all() } else { 0 };
    // v0+26 (2026-12-05): --cycles N splits the run into N melt-and-cool rounds (default 4, as before). One long round is --cycles 1.
    let ncyc: f64 = std::env::args().collect::<Vec<_>>().windows(2).find(|w| w[0] == "--cycles").and_then(|w| w[1].parse().ok()).unwrap_or(4.0);
    let (t_hi, t_lo, cycle) = (THI.get().copied().unwrap_or(1.6f64), TLO.get().copied().unwrap_or(0.28f64), secs / ncyc);
    let t_lo = t_lo.min(t_hi);
    let t0 = Instant::now();
    let (mut tries, mut acc) = (0u64, 0u64);
    let mut temp = t_hi;
    let (bg, bper, blam) = BREATH.get().copied().unwrap_or((0.0, 1.0, 1.0));
    let mut ph = 0.0f64;
    let snap = SNAP.get().cloned().filter(|_| seed % 1000 == 0);
    let mut snaps_done = 0usize;
    let codons = CODONS.get().copied().unwrap_or(false);
    let mut stat = [[0u64; 4]; 4]; // per first letter: tries, accepted, accepted-and-better, no-change re-threads
    let quad = QUAD.get().copied().unwrap_or(false);
    let big = BIG.get().copied().unwrap_or(false);
    let mut nset: Vec<usize> = Vec::new();
    let mut pbuf: Vec<u64> = Vec::new();
    let mut sht: i32 = if let Some(p) = PULL.get() { let all: Vec<usize> = (0..nn()).collect(); let mut b = Vec::new(); let c = shared_moved(&ch, &all, &p.0, &mut b); c } else { 0 };
    let mut peak = e;
    let nobw0 = NOBLE.get().copied().unwrap_or(0.0);
    let mut nobt: i32 = if nobw0 > 0.0 { (0..nn()).filter(|&i| closed(&ch, i)).count() as i32 } else { 0 };
    let mut bestc = e as f64 - nobw0 * nobt as f64; let mut bestnob = nobt;
    let mut rst = [0u64; 5]; // v0+18 make-room: proposed, walked through, changed a bead, legal+accepted-and-changed, beads moved
    let ckf = CKPT.get().filter(|c| c.0 > 0).map(|c| (c.0, format!("{}.ckpt.t{}", c.1, seed % 1000)));
    let mut resumed_at = u64::MAX;
    if let Some((_, f)) = &ckf {
        assert!(TRIES.get().copied().unwrap_or(0) > 0, "--ckpt needs --tries");
        assert!(tidy == 0.0 && nobw0 == 0.0 && PULL.get().is_none() && bg == 0.0, "--ckpt refuses tidy, noble, pull and breath");
        if let Ok(txt) = fs::read_to_string(f) {
            let m: std::collections::HashMap<&str, &str> = txt.lines().filter_map(|l| l.split_once(' ')).collect();
            let g = |k: &str| *m.get(k).unwrap_or_else(|| panic!("checkpoint {} lacks {}", f, k));
            rng.0 = g("rng").parse().unwrap(); tries = g("tries").parse().unwrap(); acc = g("acc").parse().unwrap();
            ch = Chain::new(ck_parse(g("p"))); e = g("e").parse().unwrap(); assert_eq!(e, ch.energy(), "checkpoint energy does not recount");
            best = g("best").parse().unwrap(); bestp = ck_parse(g("bestp"));
            left = g("left") == "1"; away = g("away").parse().unwrap(); awayp = ck_parse(g("awayp"));
            after_kick = g("after_kick").parse().unwrap(); snaps_done = g("snaps_done").parse().unwrap();
            temp = f64::from_bits(g("temp").parse().unwrap()); ph = f64::from_bits(g("ph").parse().unwrap()); peak = g("peak").parse().unwrap();
            resumed_at = tries;
            eprintln!("thread {}: RESUMED from {} at {} tries (energy {}, best {})", seed % 1000, f, tries, e, best);
        }
    }
    loop {
        if let Some((every, f)) = &ckf {
            if tries > 0 && tries % every == 0 && tries != resumed_at {
                let txt = format!("rng {}\ntries {}\nacc {}\ne {}\nbest {}\nleft {}\naway {}\nafter_kick {}\nsnaps_done {}\ntemp {}\nph {}\npeak {}\np {}\nbestp {}\nawayp {}\n",
                    rng.0, tries, acc, e, best, left as u8, away, after_kick, snaps_done, temp.to_bits(), ph.to_bits(), peak, ck_coords(&ch.p), ck_coords(&bestp), ck_coords(&awayp));
                let tmp = format!("{}.tmp", f); fs::write(&tmp, txt).unwrap(); fs::rename(&tmp, f).unwrap();
            }
        }
        tries += 1;
        if tries & 4095 == 0 {
            let el = match TRIES.get().copied() { Some(n) if n > 0 => secs * tries as f64 / n as f64, _ => t0.elapsed().as_secs_f64() };
            if el >= secs { break; }
            let f = (el % cycle) / cycle;
            temp = t_hi * (t_lo / t_hi).powf(f);
            ph = el / bper;
            if let Some((k, dir)) = &snap {
                while snaps_done < *k && el >= secs * (snaps_done as f64 + 1.0) / (*k as f64 + 1.0) {
                    let co: Vec<String> = ch.p.iter().map(|q| format!("[{},{},{}]", q[0], q[1], q[2])).collect();
                    fs::write(format!("{}/snap{:02}.json", dir, snaps_done), format!("{{\"energy\":{},\"coords\":[{}]}}\n", e, co.join(","))).unwrap();
                    snaps_done += 1;
                }
            }
        }
        let codon = if codons { rng.below(64) } else { 0 };
        let what = codon / 16;
        let wh = (codon / 4) % 4; // v0+5: the second letter is WHERE for a pull (which quarter of the chain), HOW MUCH for a regrow
        stat[what][0] += 1;
        let quarter = |rng: &mut Rng| -> usize { let n = nn(); wh * n / 4 + rng.below(((wh + 1) * n / 4 - wh * n / 4).max(1)) };
        let piv = PIVOT.get().copied().unwrap_or(0.0);
        let rm = ROOM.get().copied().unwrap_or(0.0);
        let rm2 = ROOM2.get().copied().unwrap_or(0.0);
        let isroom2 = rm2 > 0.0 && rng.unit() < rm2;
        let am = AIM.get().copied().unwrap_or(0.0);
        let isaim = !isroom2 && am > 0.0 && rng.unit() < am;
        let lf = LIFT.get().copied().unwrap_or(0.0);
        let islift = !isroom2 && !isaim && lf > 0.0 && rng.unit() < lf;
        let isroom = isroom2 || isaim || islift || (rm > 0.0 && rng.unit() < rm);
        let proposed = if isroom { let ok = if isroom2 { room2(&ch, &mut rng, &mut mv, temp) } else if isaim { aim(&ch, &mut rng, &mut mv, temp) } else if islift { lift(&ch, &mut rng, &mut mv, temp) } else { room(&ch, &mut rng, &mut mv, temp) }; rst[0] += 1; if ok { rst[1] += 1; if mv.iter().any(|&(i, q)| ch.p[i] != q) { rst[2] += 1; } } ok } else if piv > 0.0 && rng.unit() < piv { pivot(&ch, &mut rng, &mut mv) } else if TURNS.get().copied().unwrap_or(0.0) > 0.0 && rng.unit() < TURNS.get().copied().unwrap_or(0.0) { TURN_TRIED.fetch_add(1, std::sync::atomic::Ordering::Relaxed); let ok = turns(&ch, &mut rng, &mut mv); ok } else { match what {
            0 => if quad { let b = quarter(&mut rng); pull(&ch, &mut rng, &mut mv, Some(b)) } else { pull(&ch, &mut rng, &mut mv, None) },
            1 => { let mut h = if quad { quarter(&mut rng) } else { rng.below(nn()) }; let mut t = 0; while !ch.h[h] && t < 64 { h = if quad { quarter(&mut rng) } else { rng.below(nn()) }; t += 1; } pull(&ch, &mut rng, &mut mv, Some(h)) }
            2 => regrow(&ch, &mut rng, &mut mv, if big { BIGLOOP[wh] } else { LOOP[wh] }, false),
            _ => regrow(&ch, &mut rng, &mut mv, if big { BIGLOOP[wh] } else { LOOP[wh] }, true),
        } };
        // v0+5: a re-thread that puts every bead back where it was is refused and counted, not paid for
        if proposed && what >= 2 && mv.iter().all(|&(i, q)| ch.p[i] == q) { stat[what][3] += 1; if quad { continue; } }
        if !proposed { continue; }
        if let Some(&(lo, hi)) = FREEZE.get() { if mv.iter().any(|&(i, q)| (i < lo || i > hi) && ch.p[i] != q) { FROZEN_REFUSED.fetch_add(1, std::sync::atomic::Ordering::Relaxed); continue; } }
        moved.clear();
        for &(i, _) in &mv { moved.push(i); ch.mark[i] = true; }
        let before = ch.local(&moved);
        // v0+3: tidy weight, fading linearly to 0 over the leg; touched cells = old and new places of the moved beads
        let w = if tidy > 0.0 { tidy * (1.0 - ((match TRIES.get().copied() { Some(n) if n > 0 => secs * tries as f64 / n as f64, _ => t0.elapsed().as_secs_f64() }) / secs).min(1.0)) } else { 0.0 };
        if tidy > 0.0 { cells.clear(); for &(i, q) in &mv { cells.push(ch.p[i]); cells.push(q); } }
        let nobw = NOBLE.get().copied().unwrap_or(0.0);
        if nobw > 0.0 { noble_set(&ch, &mv, &mut nset); }
        let nob_before = if nobw > 0.0 { noble_count(&ch, &nset) } else { 0 };
        let pullw = PULL.get().map(|p| p.1).unwrap_or(0.0);
        let wallw = WALL.get().map(|w| w.2).unwrap_or(0.0);
        let wall_before = if wallw > 0.0 { wall_count(&ch, &moved) } else { 0 };
        let splitw = SPLIT.get().map(|s| s.1).unwrap_or(0.0);
        let split_before = if splitw > 0.0 { split_count(&ch, &moved) } else { 0 };
        let sh_before = if PULL.get().is_some() { shared_moved(&ch, &moved, &PULL.get().unwrap().0, &mut pbuf) } else { 0 };
        let emp_before = if tidy > 0.0 { ch.empties(&moved, &cells, &mut seen) } else { 0 };
        let br_before = if bg > 0.0 { ch.breathe(&moved, ph, blam) } else { 0.0 };
        if !ch.apply(&mv, &mut old) {
            for &i in &moved { ch.mark[i] = false; }
            continue;
        }
        let de = ch.local(&moved) - before;
        let demp = if tidy > 0.0 { ch.empties(&moved, &cells, &mut seen) - emp_before } else { 0 };
        let dbr = if bg > 0.0 { ch.breathe(&moved, ph, blam) - br_before } else { 0.0 };
        for &i in &moved { ch.mark[i] = false; }
        let dnob = if nobw > 0.0 { noble_count(&ch, &nset) - nob_before } else { 0 };
        let dsh = if PULL.get().is_some() { shared_moved(&ch, &moved, &PULL.get().unwrap().0, &mut pbuf) - sh_before } else { 0 };
        let dwall = if wallw > 0.0 { wall_count(&ch, &moved) - wall_before } else { 0 };
        let dsplit = if splitw > 0.0 { split_count(&ch, &moved) - split_before } else { 0 };
        let score = de as f64 + w * demp as f64 + bg * dbr - nobw * dnob as f64 - pullw * dsh as f64 - wallw * dwall as f64 - splitw * dsplit as f64;
        if score <= 0.0 || rng.unit() < (-score / temp).exp() {
            if isroom { let c = mv.iter().filter(|&&(i, _)| old.iter().any(|&(j, q)| j == i && q != ch.p[i])).count(); if c > 0 { rst[3] += 1; rst[4] += c as u64; } }
            e += de; sht += dsh; if e > peak { peak = e; }
            emp += demp;
            acc += 1;
            stat[what][1] += 1;
            if de < 0 { stat[what][2] += 1; }
            nobt += dnob;
            if nobw0 > 0.0 { let c = e as f64 - nobw0 * nobt as f64; if c < bestc { bestc = c; best = e; bestp = ch.p.clone(); bestnob = nobt; } }
            else if e < best { best = e; bestp = ch.p.clone(); }
            if !left && e >= e_start + 8 { left = true; } // "left" = at least 8 contacts below the start, a real departure
            if left && e < away { away = e; awayp = ch.p.clone(); }
            if e < after_kick { after_kick = e; }
        } else {
            ch.revert(&old);
        }
    }
    assert_eq!(e, ch.energy(), "running energy drifted from a full recount");
    if tidy > 0.0 { assert_eq!(emp, ch.empties_all(), "running empty-face count drifted from a full recount"); }
    if kick > 0 { eprintln!("after kick, best reached {}", after_kick); }
    if nobw0 > 0.0 { assert_eq!(nobt, (0..nn()).filter(|&i| closed(&ch, i)).count() as i32, "closed-shell count drifted"); eprintln!("noble: kept fold has {} closed-shell beads, energy {}", bestnob, best); }
    if let Some(p) = PULL.get() { let all: Vec<usize> = (0..nn()).collect(); let mut b = Vec::new();
        assert_eq!(sht, shared_moved(&ch, &all, &p.0, &mut b), "shared-contact count drifted");
        eprintln!("pull: route peak energy {}, final energy {}, shared {} of {} target contacts", peak, e, sht, p.0.len()); }
    if rst[0] > 0 { eprintln!("room: {} proposed, {} walked through, {} changed a bead, {} accepted with change (mean {:.1} beads moved), final {}", rst[0], rst[1], rst[2], rst[3], rst[4] as f64 / rst[3].max(1) as f64, e); }
    if codons {
        let nm = ["U pull", "C pull@H", "A regrow", "G regrow@H"];
        let parts: Vec<String> = (0..4).map(|w| format!("{} {}/{}/{}/{}", nm[w], stat[w][0], stat[w][1], stat[w][2], stat[w][3])).collect();
        eprintln!("codons (tries/accepted/better/no-change): {}", parts.join(" | "));
    }
    if left { AWAY.lock().unwrap().push(((seed % 1000) as usize, away, awayp)); }
    (best, bestp, tries, acc, e0)
}

fn main() {
    let a: Vec<String> = env::args().collect();
    let secs: f64 = a.get(1).and_then(|s| s.parse().ok()).unwrap_or(60.0);
    let seed: u64 = a.get(2).and_then(|s| s.parse().ok()).unwrap_or(1);
    let out = a.get(3).cloned().unwrap_or("best_fold.json".into());
    let t: i32 = a.iter().position(|s| s == "--torus").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0);
    assert!(t == 0 || (t >= 3 && t <= 40), "--torus takes a side from 3 to 40");
    let t = if let Some(i) = a.iter().position(|s| s == "--torus3") {
        let d: Vec<i32> = (1..4).map(|k| a[i + k].parse().unwrap()).collect();
        assert!(d.iter().all(|&x| x >= 2 && x % 2 == 0 && x <= 64), "--torus3 takes three even sides from 2 to 64");
        TD.set([d[0], d[1], d[2]]).unwrap(); d[0]
    } else { t };
    TORUS.set(t).unwrap();
    BIG.set(a.iter().any(|s| s == "--bigloops")).unwrap();
    if let Some(i) = a.iter().position(|s| s == "--colors") {
        let c: Vec<u8> = a[i + 1].bytes().collect();
        assert!(c.iter().all(|b| b"RGBP".contains(b)), "--colors takes R, G, B and P");
        COL.set(c).unwrap();
    }
    if let Some(i) = a.iter().position(|s| s == "--colors8") {
        let c: Vec<u8> = a[i + 1].bytes().map(|b| b.wrapping_sub(b'0')).collect();
        assert!(c.iter().all(|&b| b < 8), "--colors8 takes digits 0 to 7");
        COL8.set(c).unwrap();
    }
    if let Some(i) = a.iter().position(|s| s == "--breath") {
        let v: Vec<f64> = (1..4).map(|k| a[i + k].parse().expect("--breath takes G PERIOD LAMBDA")).collect();
        BREATH.set((v[0], v[1], v[2])).unwrap();
    }
    {
        let duty: f64 = a.iter().position(|s| s == "--breath-duty").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0.5);
        BREATH2.set((duty, a.iter().any(|s| s == "--breath-plain"))).unwrap();
    }
    if let Some(i) = a.iter().position(|s| s == "--fweights") {
        let v: Vec<i32> = a[i + 1].split(',').map(|x| x.parse().expect("--fweights takes a,b,c,d")).collect();
        FW.set([v[0], v[1], v[2], v[3]]).unwrap();
    }
    PRECESS.set(a.iter().any(|s| s == "--precess")).unwrap();
    NOBLE.set(a.iter().position(|s| s == "--noble").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0.0)).unwrap();
    LIFT.set(a.iter().position(|s| s == "--lift").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0.0)).unwrap();
    AIM.set(a.iter().position(|s| s == "--aim").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0.0)).unwrap();
    ROOM2.set(a.iter().position(|s| s == "--room2").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0.0)).unwrap();
    ROOM.set(a.iter().position(|s| s == "--room").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0.0)).unwrap();
    TURNS.set(a.iter().position(|s| s == "--turns").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0.0)).unwrap();
    PIVOT.set(a.iter().position(|s| s == "--pivot").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0.0)).unwrap();
    if let Some(i) = a.iter().position(|s| s == "--cone") {
        let v: Vec<i32> = a[i + 1].split(',').map(|x| x.parse().expect("--cone takes V,HIN,HQUAD")).collect();
        let j = a.iter().position(|s| s == "--cphase").expect("--cone needs --cphase");
        let ph: Vec<u8> = a[j + 1].bytes().map(|b| b.wrapping_sub(b'0')).collect();
        CONE.set(([v[0], v[1], v[2]], ph)).unwrap();
    }
    if let Some(i) = a.iter().position(|s| s == "--spins") {
        let c: Vec<u8> = a[i + 1].bytes().map(|b| b.wrapping_sub(b'0')).collect();
        assert!(c.iter().all(|&b| b < 3), "--spins takes digits 0 to 2");
        SPINS.set(c).unwrap();
    }
    if let Some(i) = a.iter().position(|s| s == "--forces") {
        let h = a[i + 1].as_bytes();
        assert!(h.len() % 2 == 0, "--forces takes 2 hex digits per bead");
        let c: Vec<u8> = h.chunks(2).map(|p| u8::from_str_radix(std::str::from_utf8(p).unwrap(), 16).expect("--forces takes hex")).collect();
        FORCES.set(c).unwrap();
    }
    TLO.set(a.iter().position(|s| s == "--tlo").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0.28)).unwrap();
    THI.set(a.iter().position(|s| s == "--thi").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(1.6)).unwrap();
    if let Some(i) = a.iter().position(|s| s == "--snap") { SNAP.set((a[i + 1].parse().unwrap(), a[i + 2].clone())).unwrap(); }
    KICK.set(a.iter().position(|s| s == "--kick").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0)).unwrap();
    let q = a.iter().any(|s| s == "--quad");
    QUAD.set(q).unwrap();
    CODONS.set(q || a.iter().any(|s| s == "--codons")).unwrap();
    CKPT.set((a.iter().position(|s| s == "--ckpt").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0), a.get(3).cloned().unwrap_or_default().trim_end_matches(".json").to_string())).unwrap();
    if let Some(i) = a.iter().position(|s| s == "--freeze") { FREEZE.set((a[i + 1].parse().unwrap(), a[i + 2].parse().unwrap())).unwrap(); }
    TRIES.set(a.iter().position(|s| s == "--tries").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0)).unwrap();
    TIDY.set(a.iter().position(|s| s == "--tidy").and_then(|i| a.get(i + 1)).and_then(|s| s.parse().ok()).unwrap_or(0.0)).unwrap();
    let custom = a.iter().position(|s| s == "--seq").and_then(|i| a.get(i + 1)).cloned();
    let name = match &custom {
        Some(q) => {
            assert!(q.len() >= 2 && q.len() <= 1000 && q.chars().all(|c| c == 'H' || c == 'P'), "--seq takes 2..1000 letters of H and P");
            SEQ.set(q.chars().map(|c| c == 'H').collect()).unwrap();
            format!("custom-{}", q.len())
        }
        None => { SEQ.set((0..731).map(hydro).collect()).unwrap(); "N1-731".to_string() }
    };
    if let Some(i) = a.iter().position(|s| s == "--split") { SPLIT.set((a[i + 1].parse().unwrap(), a[i + 2].parse().unwrap())).unwrap(); }
    if let Some(i) = a.iter().position(|s| s == "--wall") { WALL.set((a[i + 1].parse().unwrap(), a[i + 2].parse().unwrap(), a[i + 3].parse().unwrap())).unwrap(); }
    if let Some(i) = a.iter().position(|s| s == "--pull") {
        let txt = fs::read_to_string(&a[i + 1]).expect("read pull target");
        // v0+23 (2026-12-05): a TARGET ending in .keys is a plain list of contact keys (i*1000+j, i<j), used as-is: with a large W
        // the pull becomes a freeze on exactly those contacts (breaking one costs W).
        if a[i + 1].ends_with(".keys") {
            let set: std::collections::HashSet<u64> = txt.split_whitespace().map(|s| s.parse().unwrap()).collect();
            PULL.set((set, a[i + 2].parse().unwrap())).unwrap();
        } else {
        let nums: Vec<i32> = txt[txt.find("\"coords\"").unwrap()..].split(|c: char| !(c.is_ascii_digit() || c == '-')).filter(|s| !s.is_empty()).map(|s| s.parse().unwrap()).collect();
        let t: Vec<[i32; 3]> = nums.chunks(3).take(nn()).map(|c| [c[0], c[1], c[2]]).collect();
        let ht: Vec<bool> = SEQ.get().expect("seq before pull").clone(); let l = tl().max(1); let mut set = std::collections::HashSet::new();
        for i in 0..nn() { if !ht[i] { continue; } for j in (i + 2)..nn() { if !ht[j] { continue; }
            let dd: i32 = (0..3).map(|k| { let x = (t[i][k] - t[j][k]).rem_euclid(l); x.min(l - x) }).sum(); if dd == 1 { set.insert((i * 1000 + j) as u64); } } }
        PULL.set((set, a[i + 2].parse().unwrap())).unwrap();
        }
    }
    let start: Vec<[i32; 3]> = match a.iter().position(|s| s == "--from").and_then(|i| a.get(i + 1)) {
        Some(f) if f != "serpentine" => {
            let txt = fs::read_to_string(f).expect("read start fold");
            let nums: Vec<i32> = txt[txt.find("\"coords\"").unwrap()..]
                .split(|c: char| !(c.is_ascii_digit() || c == '-')).filter(|s| !s.is_empty())
                .map(|s| s.parse().unwrap()).collect();
            nums.chunks(3).take(nn()).map(|c| [c[0], c[1], c[2]]).collect()
        }
        _ if tl() > 0 => (0..nn()).map(torus_snake).collect(),
        _ if custom.is_some() => (0..nn()).map(flat_snake).collect(),
        _ => (0..nn()).map(serpentine).collect(),
    };
    assert!(tl() == 0 || nn() <= { let d = dims(); (d[0] * d[1] * d[2]) as usize }, "the chain is longer than the torus has cells");
    let threads = thread::available_parallelism().map(|n| n.get()).unwrap_or(1);
    let hs: Vec<_> = (0..threads)
        .map(|t| { let s = start.clone(); thread::spawn(move || run(s, secs, seed * 1000 + t as u64)) })
        .collect();
    let mut res: Vec<_> = hs.into_iter().map(|h| h.join().unwrap()).collect();
    for (t, r) in res.iter().enumerate() {
        eprintln!("thread {}: start {} best {} | {} tries, {} accepted", t, r.4, r.0, r.2, r.3);
        if TURNS.get().copied().unwrap_or(0.0) > 0.0 { eprintln!("thread {}: --turns: turn moves proposed (all threads) {}", t, TURN_TRIED.load(std::sync::atomic::Ordering::Relaxed)); }
        if let Some(&(lo, hi)) = FREEZE.get() { eprintln!("thread {}: --freeze {} {}: moves refused so far (all threads) {}", t, lo, hi, FROZEN_REFUSED.load(std::sync::atomic::Ordering::Relaxed)); }
    }
    res.sort_by_key(|r| r.0);
    let (best, p, ..) = &res[0];
    for (t, ea, pa) in AWAY.lock().unwrap().iter() {
        assert_eq!(*ea, Chain::new(pa.clone()).energy(), "away fold failed its own recount");
        let cs: Vec<String> = pa.iter().map(|q| format!("[{},{},{}]", q[0], q[1], q[2])).collect();
        let o = format!("{}.t{}.json", out.trim_end_matches(".json"), t);
        fs::write(&o, format!("{{\"energy\":{},\"thread\":{},\"away\":true,\"coords\":[{}]}}\n", ea, t, cs.join(","))).unwrap();
        eprintln!("thread {}: best after leaving the start {} -> {}", t, ea, o);
    }
    let check = Chain::new(p.clone()).energy(); // independent rebuild: legal fold + recount
    // v0+8: say plainly when the leg handed back its own start
    let moved = *p != start;
    if !moved { eprintln!("NO MOVEMENT: the best fold is the start fold, bead for bead"); }
    assert_eq!(*best, check, "best fold failed its own recount");
    let coords: Vec<String> = p.iter().map(|q| format!("[{},{},{}]", q[0], q[1], q[2])).collect();
    fs::write(&out, format!("{{\"chain\":\"{}\",\"energy\":{},\"seconds\":{},\"seed\":{},\"threads\":{},\"moved\":{},\"coords\":[{}]}}\n",
        name, best, secs, seed, threads, moved, coords.join(","))).unwrap();
    // the archivist's entry line: packed cells p = x*128*128 + y*128 + z, ready to append to a volume
    let packed: Vec<String> = if tl() > 0 {
        p.iter().map(|q| { let d = dims(); (q[0] * d[1] * d[2] + q[1] * d[2] + q[2]).to_string() }).collect() // the torus referee's packing (cube: unchanged)
    } else {
        p.iter().map(|q| (q[0] * 16384 + q[1] * 128 + q[2]).to_string()).collect()
    };
    let line = out.trim_end_matches(".json").to_string() + ".line";
    fs::write(&line, format!("LEDGER <- file(LEDGER, {}, [{}])\n", best, packed.join(", "))).unwrap();
    println!("best {} (claimed; not believed until the archivist re-referees it) -> {} + {}", best, out, line);
}
