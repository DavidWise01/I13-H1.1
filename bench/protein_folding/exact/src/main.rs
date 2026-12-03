//! HP-EXACT v0 (2026-12-03): the true best fold of a short HP chain on the L-torus (L even), by branch and bound.
//! Bound for the contacts still to come (each is counted when its later bead is placed, so it touches an unplaced bead):
//!   checkerboard: a contact joins an even-index bead to an odd-index one (L even), so
//!   future <= min( UE + PE,  UO + PO,  UE + UO )
//!   UE / UO = sum over unplaced sticky beads of that parity of their face budget (4, or 5 for the last bead),
//!   PE / PO = sum over placed sticky beads of that parity of their currently empty neighbour cells.
//! v0+1: hp-exact L SEQ target T : is there a fold with at least T contacts? (prunes as if T-1 were already found)
//! usage: hp-exact L SEQ [plain]   ("plain" uses only the v0 Python bound: + 4 per unplaced sticky bead)
use std::env;
const D: [[i32; 3]; 6] = [[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];
struct S { l: i32, n: usize, h: Vec<bool>, grid: Vec<i32>, pos: Vec<[i32; 3]>, best: i32, nodes: u64, plain: bool, cap: Vec<i32> }
impl S {
    fn idx(&self, p: [i32; 3]) -> usize { let l = self.l; (((p[0] % l + l) % l) * l * l + ((p[1] % l + l) % l) * l + ((p[2] % l + l) % l)) as usize }
    fn nb(&self, p: [i32; 3], d: usize) -> [i32; 3] { [p[0] + D[d][0], p[1] + D[d][1], p[2] + D[d][2]] }
    fn bound(&self, i: usize) -> i32 {
        if self.plain { return self.cap[i..].iter().zip(&self.h[i..]).map(|(c, &h)| if h { *c } else { 0 }).sum(); }
        let (mut ue, mut uo, mut pe, mut po) = (0, 0, 0, 0);
        for k in i..self.n { if self.h[k] { if k % 2 == 0 { ue += self.cap[k] } else { uo += self.cap[k] } } }
        for k in 0..i { if self.h[k] {
            let mut f = 0; for d in 0..6 { if self.grid[self.idx(self.nb(self.pos[k], d))] < 0 { f += 1 } }
            if k % 2 == 0 { pe += f } else { po += f }
        } }
        (ue + pe).min(uo + po).min(ue + uo)
    }
    fn rec(&mut self, i: usize, e: i32) {
        self.nodes += 1;
        if i == self.n { if e > self.best { self.best = e } return; }
        if e + self.bound(i) <= self.best { return; }
        let p = self.pos[i - 1];
        for d in 0..6 {
            let q = self.nb(p, d); let qi = self.idx(q);
            if self.grid[qi] >= 0 { continue; }
            let mut g = 0;
            if self.h[i] { for dd in 0..6 { let j = self.grid[self.idx(self.nb(q, dd))]; if j >= 0 && (j as usize) + 1 < i && self.h[j as usize] { g += 1 } } }
            self.grid[qi] = i as i32; self.pos[i] = q;
            self.rec(i + 1, e + g);
            self.grid[qi] = -1;
        }
    }
}
fn main() {
    let a: Vec<String> = env::args().collect();
    let l: i32 = a[1].parse().unwrap(); let seq = &a[2]; let plain = a.len() > 3 && a[3] == "plain";
    let target: Option<i32> = if a.len() > 4 && a[3] == "target" { Some(a[4].parse().unwrap()) } else { None };
    let n = seq.len(); let h: Vec<bool> = seq.chars().map(|c| c == 'H').collect();
    let cap = (0..n).map(|k| if k == n - 1 { 5 } else { 4 }).collect();
    let mut s = S { l, n, h, grid: vec![-1; (l * l * l) as usize], pos: vec![[0; 3]; n], best: 0, nodes: 0, plain, cap };
    // symmetry: bead 0 at origin, bead 1 at +x, bead 2 straight on or turning to +y
    s.grid[0] = 0; s.pos[0] = [0,0,0]; let i1 = s.idx([1,0,0]); s.grid[i1] = 1; s.pos[1] = [1,0,0];
    if let Some(t) = target { s.best = t - 1; }
    for q in [[2,0,0],[1,1,0]] { let qi = s.idx(q); s.grid[qi] = 2; s.pos[2] = q; s.rec(3, 0); s.grid[qi] = -1; }
    match target { Some(t) => println!("{} target {} {} {}", seq, t, if s.best >= t { "REACHED" } else { "NOT_REACHED" }, s.nodes), None => println!("{} {} {}", seq, s.best, s.nodes) }
}
