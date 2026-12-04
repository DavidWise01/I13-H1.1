//! perfect (v0, 2026-12-04): exhaustive search with a WASTE BUDGET. Is there a fold of SEQ on the open cubic lattice that wastes
//! at most K faces of its binding colour (sticky free faces touching a plain bead or an empty cell)? Contacts = ceiling - waste,
//! so K = 0 asks for a perfect fold, and the smallest K that answers YES gives the exact best fold.
//! Bead i sits on colour i % 2 (bead 0 at the origin). Binding colour = fewer sticky free faces (4 each, 5 at a chain end).
//! Prunes: waste so far + (open binding-adjacent cells that no remaining other-colour sticky bead can fill) > K.
//! usage: perfect SEQ K CAP [L]   (L: even torus side, v0+2; omitted = open lattice)   -> prints VERDICT nodes ceiling waste contacts and the fold
use std::env;
const D: [(i32, i32, i32); 6] = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)];
struct S { tl: i32, h: Vec<bool>, bind: Vec<bool>, oafter: Vec<i32>, n: usize, w: i32, off: i32, grid: Vec<i16>, stamp: Vec<u32>, st: u32,
           pos: Vec<(i32,i32,i32)>, nodes: u64, cap: u64, k: i32, found: Option<(Vec<(i32,i32,i32)>, i32)> }
impl S {
    // v0+2 (2026-12-04): torus mode. With L > 0 every coordinate wraps mod L (L even keeps the checkerboard).
    fn id(&self, p: (i32,i32,i32)) -> usize {
        if self.tl > 0 { let l = self.tl; return (((p.0.rem_euclid(l)) * l + p.1.rem_euclid(l)) * l + p.2.rem_euclid(l)) as usize; }
        (((p.0 + self.off) * self.w + p.1 + self.off) * self.w + p.2 + self.off) as usize }
    fn at(&self, p: (i32,i32,i32)) -> i32 { self.grid[self.id(p)] as i32 }
    fn waste_add(&self, i: usize, q: (i32,i32,i32)) -> i32 {
        let mut c = 0;
        for d in D.iter() { let j = self.at((q.0+d.0, q.1+d.1, q.2+d.2)); if j < 0 || j as usize + 1 == i { continue; }
            let j = j as usize; if self.bind[j] && !self.h[i] { c += 1; } if self.bind[i] && !self.h[j] { c += 1; } }
        c
    }
    fn demand(&mut self) -> (i32, i32) { // open cells next to binding sticky beads, and binding faces against empty cells
        self.st += 1; let (mut cells, mut faces) = (0, 0);
        for k in 0..self.pos.len() { if !self.bind[k] { continue; } let p = self.pos[k];
            for d in D.iter() { let r = (p.0+d.0, p.1+d.1, p.2+d.2); if self.at(r) < 0 { faces += 1; let ix = self.id(r);
                if self.stamp[ix] != self.st { self.stamp[ix] = self.st; cells += 1; } } } }
        (cells, faces)
    }
    fn rec(&mut self, i: usize, plane: u8, waste: i32) {
        if self.found.is_some() || self.nodes > self.cap { return; }
        self.nodes += 1;
        if i == self.n { let (_, faces) = self.demand(); if waste + faces <= self.k { self.found = Some((self.pos.clone(), waste + faces)); } return; }
        let p = *self.pos.last().unwrap();
        for d in D.iter() {
            if plane == 0 && !(*d == (1,0,0) || *d == (0,1,0)) { continue; }
            if plane == 1 && *d == (0,0,-1) { continue; }
            let q = (p.0+d.0, p.1+d.1, p.2+d.2);
            if self.at(q) >= 0 { continue; }
            let wa = waste + self.waste_add(i, q);
            if wa > self.k { continue; }
            let ix = self.id(q); self.grid[ix] = i as i16; self.pos.push(q);
            let (cells, _) = self.demand(); let allow = if self.bind[i] { 1 } else { 0 };
            if wa + (cells - allow - self.oafter[i + 1]).max(0) <= self.k {
                let np = if plane == 2 || d.2 != 0 { 2 } else if plane == 1 || d.1 != 0 { 1 } else { 0 };
                self.rec(i + 1, np, wa);
            }
            self.pos.pop(); self.grid[ix] = -1;
        }
    }
}
fn main() {
    let a: Vec<String> = env::args().collect();
    let seq: Vec<bool> = a[1].chars().map(|c| c == 'H').collect(); let k: i32 = a[2].parse().unwrap(); let cap: u64 = a[3].parse().unwrap();
    let n = seq.len(); let mut capc = [0i32; 2];
    for (i, &h) in seq.iter().enumerate() { if h { capc[i % 2] += if i == 0 || i == n - 1 { 5 } else { 4 }; } }
    let b = if capc[0] <= capc[1] { 0 } else { 1 };
    let bind: Vec<bool> = (0..n).map(|i| seq[i] && i % 2 == b).collect();
    let mut oafter = vec![0i32; n + 1]; for i in (0..n).rev() { oafter[i] = oafter[i + 1] + (seq[i] && i % 2 != b) as i32; }
    let tl: i32 = if a.len() > 4 { a[4].parse().unwrap() } else { 0 };
    if tl > 0 { assert!(tl % 2 == 0 && tl >= 4 && (n as i32) <= tl * tl * tl, "torus L must be even, >= 4, and hold the chain"); }
    let w = if tl > 0 { tl } else { 2 * n as i32 + 3 }; let off = if tl > 0 { 0 } else { n as i32 + 1 };
    let mut s = S { tl, h: seq.clone(), bind, oafter, n, w, off, grid: vec![-1; (w * w * w) as usize], stamp: vec![0; (w * w * w) as usize], st: 0,
                    pos: vec![], nodes: 0, cap, k, found: None };
    // v0+1 (2026-12-04): SHORTAGE FIRST. Sequence-only floor on waste (shortage.i13): a binding sticky bead with fewer
    // other-colour sticky partners on the whole chain than free faces wastes the difference in every fold. Floor > K: NO at once.
    let lbs: i32 = (0..n).filter(|&i| s.bind[i]).map(|i| { let f = if i == 0 || i == n - 1 { 5 } else { 4 };
        let p = (0..n).filter(|&j| seq[j] && j % 2 != b && j + 1 != i && j != i + 1).count() as i32; (f - p).max(0) }).sum();
    if lbs > k { println!("NO nodes 0 ceiling {} shortage {}", capc[b], lbs); return; }
    let o = s.id((0,0,0)); s.grid[o] = 0; s.pos.push((0,0,0));
    if n > 1 { let wa = s.waste_add(1, (1,0,0)); let o1 = s.id((1,0,0)); s.grid[o1] = 1; s.pos.push((1,0,0)); if wa <= k { s.rec(2, 0, wa); } }
    let ceiling = capc[b];
    match &s.found {
        Some((f, wst)) => { let c: Vec<String> = f.iter().map(|p| format!("[{},{},{}]", p.0, p.1, p.2)).collect();
            println!("YES nodes {} ceiling {} waste {} contacts {} fold [{}]", s.nodes, ceiling, wst, ceiling - wst, c.join(",")); }
        None => println!("{} nodes {} ceiling {}", if s.nodes > cap { "UNDECIDED" } else { "NO" }, s.nodes, ceiling),
    }
}
