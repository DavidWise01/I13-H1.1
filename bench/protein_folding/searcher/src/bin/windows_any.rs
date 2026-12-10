// WINDOWS v0 (2026-12-05): exact window search, ported from window_search.py and extended to pairs.
// Single mode: every window of L consecutive beads (2 <= L <= LMAX), re-threaded every legal way (ends anchored to the beads
// outside it, through empty cells and its own cells); best change in sticky contacts.
// Pair mode: every pair of disjoint, non-touching windows (each 1..=L2 beads, gap >= 1 bead along the chain) whose beads start
// within L1 + L2 + 1 lattice steps of each other (farther apart they cannot interact, so their gains just add, and each
// alone is already known to gain nothing), re-threaded jointly every legal way.
// usage: windows FOLD.json SEQ single LMAX | windows FOLD.json SEQ pair L2
// v0+1 (2026-12-05): `stream LMIN LMAX` tests each route as it is generated (no route list kept), so long windows fit in memory;
// `triple L3` moves three disjoint windows (1..=L3 beads each) together, all three moving, kept only when the three are joined
// by "near" links (a window that cannot touch the other two just adds its own gain, already known to be zero).
use std::fs;
// WINDOWS-ANY v0 (2026-12-06): windows.rs (frozen) for any wrap-around box. `--box X Y Z` (default 8 8 8) and `--out FILE`
// (default /tmp/windows_best.json) may follow the usual arguments. On a 2-wide side the two neighbours along that axis are the
// same cell; the neighbour list keeps it once, so no contact is counted twice.
use std::sync::OnceLock;
static BX: OnceLock<[i32; 3]> = OnceLock::new();
fn bx() -> [i32; 3] { *BX.get().unwrap() }
fn cell(x: i32, y: i32, z: i32) -> usize { let b = bx(); ((x.rem_euclid(b[0]) * b[1] + y.rem_euclid(b[1])) * b[2] + z.rem_euclid(b[2])) as usize }
fn xyz(c: usize) -> (i32, i32, i32) { let b = bx(); let (y, z) = (b[1] as usize, b[2] as usize); ((c / (y * z)) as i32, ((c / z) % y) as i32, (c % z) as i32) }
fn td(a: usize, b: usize) -> i32 { let (p, q) = (xyz(a), xyz(b)); let l = bx(); let f = |u: i32, v: i32, m: i32| { let d = (u - v).rem_euclid(m); d.min(m - d) }; f(p.0, q.0, l[0]) + f(p.1, q.1, l[1]) + f(p.2, q.2, l[2]) }
fn nbrs(c: usize) -> Vec<usize> { let (x, y, z) = xyz(c); let mut v = vec![cell(x + 1, y, z), cell(x - 1, y, z), cell(x, y + 1, z), cell(x, y - 1, z), cell(x, y, z + 1), cell(x, y, z - 1)]; v.sort(); v.dedup(); v }
struct W { h: Vec<bool>, nb: Vec<Vec<usize>> }
impl W {
    fn local(&self, grid: &[i32], pos: &[usize], inw: &[bool], beads: &[usize]) -> i32 {
        let mut t = 0;
        for &i in beads { if !self.h[i] { continue; }
            for &q in self.nb[pos[i]].iter() { let j = grid[q]; if j < 0 { continue; } let j = j as usize;
                if !self.h[j] || (i as i32 - j as i32).abs() <= 1 { continue; }
                if inw[j] { if j > i { t += 1; } } else { t += 1; } } }
        t
    }
    fn threads(&self, grid: &mut Vec<i32>, pos: &mut Vec<usize>, s: usize, e: usize, out: &mut Vec<Vec<usize>>) {
        fn dfs(w: &W, grid: &mut Vec<i32>, pos: &mut Vec<usize>, cur: usize, b: usize, s: usize, e: usize, path: &mut Vec<usize>, out: &mut Vec<Vec<usize>>) {
            let pb = pos[e];
            if b == e { if td(cur, pb) == 1 { out.push(path.clone()); } return; }
            for &q in w.nb[cur].iter() { if grid[q] >= 0 { continue; } if td(q, pb) as usize > e - b { continue; }
                grid[q] = b as i32; path.push(q); dfs(w, grid, pos, q, b + 1, s, e, path, out); path.pop(); grid[q] = -1; }
            let _ = s;
        }
        for i in s..e { grid[pos[i]] = -1; }
        let mut path = Vec::new(); let start = pos[s - 1];
        dfs(self, grid, pos, start, s, s, e, &mut path, out);
        for i in s..e { grid[pos[i]] = i as i32; }
    }
}
fn sdfs(w: &W, grid: &mut Vec<i32>, cur: usize, b: usize, e: usize, pb: usize, path: &mut Vec<usize>, f: &mut dyn FnMut(&Vec<i32>, &Vec<usize>)) {
    if b == e { if td(cur, pb) == 1 { f(grid, path); } return; }
    for &q in w.nb[cur].iter() { if grid[q] >= 0 { continue; } if td(q, pb) as usize > e - b { continue; }
        grid[q] = b as i32; path.push(q); sdfs(w, grid, q, b + 1, e, pb, path, f); path.pop(); grid[q] = -1; }
}
fn near(pos: &[usize], a: (usize, usize), b: (usize, usize)) -> bool {
    (a.0..a.1).any(|i| (b.0..b.1).any(|j| td(pos[i], pos[j]) as usize <= (a.1 - a.0) + (b.1 - b.0) + 1))
}
fn main() {
    let mut a: Vec<String> = std::env::args().collect();
    let mut bxv = [8, 8, 8]; let mut outf = "/tmp/windows_best.json".to_string();
    if let Some(i) = a.iter().position(|s| s == "--box") { for k in 0..3 { bxv[k] = a[i + 1 + k].parse().unwrap(); } a.drain(i..i + 4); }
    if let Some(i) = a.iter().position(|s| s == "--out") { outf = a[i + 1].clone(); a.drain(i..i + 2); }
    // v0.1 (2026-12-08): --focus "b1,b2,..." R — pair mode keeps only windows lying within R beads of a listed bead (both windows).
    let mut focus: Vec<usize> = Vec::new(); let mut fr: usize = 0;
    if let Some(i) = a.iter().position(|s| s == "--focus") { focus = a[i + 1].split(',').map(|x| x.parse().unwrap()).collect(); fr = a[i + 2].parse().unwrap(); a.drain(i..i + 3); }
    // v0.6 (2026-12-10): env BEAD_LO / BEAD_HI keep only windows lying wholly inside beads LO..=HI (single, stream and pair modes).
    let blo: usize = std::env::var("BEAD_LO").ok().and_then(|v| v.parse().ok()).unwrap_or(0);
    let bhi: usize = std::env::var("BEAD_HI").ok().and_then(|v| v.parse().ok()).unwrap_or(usize::MAX);
    let inr = |s: usize, e: usize| s >= blo && e <= bhi.saturating_add(1);
    let ok = |s: usize, e: usize| inr(s, e) && (focus.is_empty() || focus.iter().any(|&f| f + fr >= s && f < e + fr));
    BX.set(bxv).unwrap(); let nc = (bxv[0] * bxv[1] * bxv[2]) as usize;
    let txt = fs::read_to_string(&a[1]).unwrap(); let k = txt.find("coords").unwrap();
    let nums: Vec<i32> = txt[k..].split(|c: char| !(c.is_ascii_digit() || c == '-')).filter(|s| !s.is_empty()).map(|s| s.parse().unwrap()).collect();
    let mut pos: Vec<usize> = nums.chunks(3).take(300).map(|v| cell(v[0], v[1], v[2])).collect();
    let n = pos.len();
    let w = W { h: a[2].chars().map(|c| c == 'H').collect(), nb: (0..nc).map(nbrs).collect() };
    let mut grid = vec![-1i32; nc]; for (i, &c) in pos.iter().enumerate() { grid[c] = i as i32; }
    let mut inw = vec![false; n];
    let total = { let all: Vec<usize> = (0..n).collect(); w.local(&grid, &pos, &vec![false; n], &all) / 2 };
    let (mut best, mut tried, mut ties, mut nwin) = (i32::MIN, 0u64, 0u64, 0u64);
    let mut bestpos: Option<Vec<usize>> = None;
    if a[3] == "single" {
        let lmax: usize = a[4].parse().unwrap();
        for l in 2..=lmax { for s in 1..n - l { let e = s + l; if !inr(s, e) { continue; } nwin += 1;
            let beads: Vec<usize> = (s..e).collect(); for &i in &beads { inw[i] = true; }
            let old = w.local(&grid, &pos, &inw, &beads);
            let mut out = Vec::new(); w.threads(&mut grid, &mut pos, s, e, &mut out);
            let orig: Vec<usize> = beads.iter().map(|&i| pos[i]).collect();
            for th in out { if th == orig { continue; } tried += 1;
                for &i in &beads { grid[pos[i]] = -1; } for (kk, &i) in beads.iter().enumerate() { pos[i] = th[kk]; grid[th[kk]] = i as i32; }
                let g = w.local(&grid, &pos, &inw, &beads) - old;
                if g == 0 { ties += 1; } if g > best { best = g; if g > 0 { bestpos = Some(pos.clone()); } }
                for &i in &beads { grid[pos[i]] = -1; } for (kk, &i) in beads.iter().enumerate() { pos[i] = orig[kk]; grid[orig[kk]] = i as i32; } }
            for &i in &beads { inw[i] = false; } } }
    } else if a[3] == "stream" {
        let (lmin, lmax): (usize, usize) = (a[4].parse().unwrap(), a[5].parse().unwrap());
        for l in lmin..=lmax { for s in 1..n - l { let e = s + l; if !inr(s, e) { continue; } nwin += 1;
            let beads: Vec<usize> = (s..e).collect(); for &i in &beads { inw[i] = true; }
            let old = w.local(&grid, &pos, &inw, &beads);
            let orig: Vec<usize> = beads.iter().map(|&i| pos[i]).collect();
            for &i in &beads { grid[pos[i]] = -1; }
            let mut p2 = pos.clone(); let mut path = Vec::new(); let (pa, pb) = (pos[s - 1], pos[e]);
            let (mut bl, mut tl, mut tr, mut bp): (i32, u64, u64, Option<Vec<usize>>) = (i32::MIN, 0, 0, None);
            { let inw2 = &inw; let wr = &w; let beads2 = &beads; let orig2 = &orig;
              let mut f = |g: &Vec<i32>, th: &Vec<usize>| { if th == orig2 { return; } tr += 1;
                for (kk, &i) in beads2.iter().enumerate() { p2[i] = th[kk]; }
                let gn = wr.local(g, &p2, inw2, beads2) - old;
                if gn == 0 { tl += 1; } if gn > bl { bl = gn; if gn > 0 { bp = Some(p2.clone()); } } };
              sdfs(&w, &mut grid, pa, s, e, pb, &mut path, &mut f); }
            for (kk, &i) in beads.iter().enumerate() { grid[orig[kk]] = i as i32; }
            tried += tr; ties += tl; if tr > 0 && bl > best { best = bl; if bl > 0 { bestpos = bp; } }
            for &i in &beads { inw[i] = false; } } }
    } else if a[3] == "slice" {
        // v0.2 (2026-12-08): "slice LMAX [X]": for each first-axis slice X (or just the one given), take every maximal run of beads
        // sitting in X (interior runs only, at most LMAX beads each), and re-thread all of them together, every combination.
        let lmax: usize = a[4].parse().unwrap();
        // v0.3 (same day): "slice LMAX WIDTH" rebuilds a band of WIDTH adjacent slices starting at each X.
        let wid: i32 = if a.len() > 5 { a[5].parse().unwrap() } else { 1 };
        // v0.4 (2026-12-08): env SLICE_X picks one band start; env SLICE_CAP raises the per-band cap (default 20 million).
        let xs: Vec<i32> = match std::env::var("SLICE_X") { Ok(v) => vec![v.parse().unwrap()], Err(_) => (0..bx()[0]).collect() }; let lx = bx()[0];
        let capv: u64 = std::env::var("SLICE_CAP").ok().and_then(|v| v.parse().ok()).unwrap_or(20_000_000);
        for &x in &xs {
            let mut runs: Vec<(usize, usize)> = Vec::new(); let mut i = 1;
            let inb = |c: usize| (xyz(c).0 - x).rem_euclid(lx) < wid;
            while i < n - 1 { if inb(pos[i]) { let s = i; while i < n - 1 && inb(pos[i]) { i += 1; } if i - s <= lmax { runs.push((s, i)); } } else { i += 1; } }
            if runs.is_empty() { continue; } nwin += 1;
            let beads: Vec<usize> = runs.iter().flat_map(|&(s, e)| s..e).collect(); for &i in &beads { inw[i] = true; }
            let old = w.local(&grid, &pos, &inw, &beads);
            let orig: Vec<Vec<usize>> = runs.iter().map(|&(s, e)| (s..e).map(|i| pos[i]).collect()).collect();
            // v0.5 (2026-12-08): env SLICE_PRUNE=1 — branch-and-bound. With pieces 0..k-1 placed, the hugs among settled beads (A)
            // are fixed; the unplaced pieces can add at most one hug per free arrow of each of their sticky beads (U). If A + U <= old
            // (no gain possible), the branch is dropped. Pruned runs answer "is there a gain?" only; ties and negative bests are not complete.
            let prune = std::env::var("SLICE_PRUNE").map(|v| v == "1").unwrap_or(false);
            let mut rid = vec![-1i32; n]; for (r, &(s, e)) in runs.iter().enumerate() { for i in s..e { rid[i] = r as i32; } }
            fn rec(w: &W, grid: &mut Vec<i32>, pos: &mut Vec<usize>, runs: &[(usize, usize)], orig: &[Vec<usize>], k: usize, inw: &Vec<bool>, beads: &Vec<usize>, old: i32,
                   best: &mut i32, tried: &mut u64, ties: &mut u64, bestpos: &mut Option<Vec<usize>>, changed: bool, cap: &mut u64, prune: bool, rid: &Vec<i32>, pruned: &mut u64) {
                if *cap == 0 { return; }
                if prune && k > 0 && k < runs.len() {
                    let mut a = 0i32; let mut u = 0i32;
                    for &i in beads { if !w.h[i] { continue; } let ri = rid[i];
                        if ri >= k as i32 { u += w.nb[pos[i]].len() as i32 - 2; continue; }
                        for &q in w.nb[pos[i]].iter() { let j = grid[q]; if j < 0 { continue; } let j = j as usize;
                            if !w.h[j] || (i as i32 - j as i32).abs() <= 1 { continue; } let rj = rid[j];
                            if rj >= k as i32 { continue; } if rj >= 0 { if j > i { a += 1; } } else { a += 1; } } }
                    if a + u <= old { *pruned += 1; return; } }
                if k == runs.len() { if !changed { return; } *tried += 1; *cap -= 1;
                    let g = w.local(grid, pos, inw, beads) - old; if g == 0 { *ties += 1; } if g > *best { *best = g; if g > 0 { *bestpos = Some(pos.clone()); } } return; }
                let (s, e) = runs[k]; let mut t = Vec::new(); w.threads(grid, pos, s, e, &mut t);
                for th in t { let ch = changed || th != orig[k];
                    for i in s..e { grid[pos[i]] = -1; } for (kk, i) in (s..e).enumerate() { pos[i] = th[kk]; grid[th[kk]] = i as i32; }
                    rec(w, grid, pos, runs, orig, k + 1, inw, beads, old, best, tried, ties, bestpos, ch, cap, prune, rid, pruned);
                    for i in s..e { grid[pos[i]] = -1; } for (kk, i) in (s..e).enumerate() { pos[i] = orig[k][kk]; grid[orig[k][kk]] = i as i32; } }
            }
            let mut cap: u64 = capv;
            let mut pruned: u64 = 0;
            rec(&w, &mut grid, &mut pos, &runs, &orig, 0, &inw, &beads, old, &mut best, &mut tried, &mut ties, &mut bestpos, false, &mut cap, prune, &rid, &mut pruned);
            if prune { eprintln!("slice {}: {} branches pruned", x, pruned); }
            if cap == 0 { eprintln!("slice {}: capped at {} combinations", x, capv); }
            for &i in &beads { inw[i] = false; } }
    } else if a[3] == "triple" {
        let l3: usize = a[4].parse().unwrap();
        let mut ws = Vec::new(); for l in 1..=l3 { for s in 1..n - l { ws.push((s, s + l)); } }
        for x in 0..ws.len() { for y in x + 1..ws.len() { let (w1, w2) = (ws[x], ws[y]); if w2.0 <= w1.1 { continue; }
            let n12 = near(&pos, w1, w2);
            for z in y + 1..ws.len() { let w3 = ws[z]; if w3.0 <= w2.1 { continue; }
                let (n13, n23) = (near(&pos, w1, w3), near(&pos, w2, w3));
                if (n12 as u8 + n13 as u8 + n23 as u8) < 2 { continue; } // three windows joined needs at least two links
                nwin += 1;
                let beads: Vec<usize> = (w1.0..w1.1).chain(w2.0..w2.1).chain(w3.0..w3.1).collect(); for &i in &beads { inw[i] = true; }
                let old = w.local(&grid, &pos, &inw, &beads);
                let o: Vec<Vec<usize>> = [w1, w2, w3].iter().map(|&(s, e)| (s..e).map(|i| pos[i]).collect()).collect();
                let put = |grid: &mut Vec<i32>, pos: &mut Vec<usize>, (s, e): (usize, usize), th: &Vec<usize>| {
                    for i in s..e { grid[pos[i]] = -1; } for (kk, i) in (s..e).enumerate() { pos[i] = th[kk]; grid[th[kk]] = i as i32; } };
                let mut t1 = Vec::new(); w.threads(&mut grid, &mut pos, w1.0, w1.1, &mut t1);
                for th1 in t1 { if th1 == o[0] { continue; } put(&mut grid, &mut pos, w1, &th1);
                    let mut t2 = Vec::new(); w.threads(&mut grid, &mut pos, w2.0, w2.1, &mut t2);
                    for th2 in t2 { if th2 == o[1] { continue; } put(&mut grid, &mut pos, w2, &th2);
                        let mut t3 = Vec::new(); w.threads(&mut grid, &mut pos, w3.0, w3.1, &mut t3);
                        for th3 in t3 { if th3 == o[2] { continue; } tried += 1; put(&mut grid, &mut pos, w3, &th3);
                            let g = w.local(&grid, &pos, &inw, &beads) - old;
                            if g == 0 { ties += 1; } if g > best { best = g; if g > 0 { bestpos = Some(pos.clone()); } }
                            put(&mut grid, &mut pos, w3, &o[2]); }
                        put(&mut grid, &mut pos, w2, &o[1]); }
                    put(&mut grid, &mut pos, w1, &o[0]); }
                for &i in &beads { inw[i] = false; } } } }
    } else {
        let l2: usize = a[4].parse().unwrap();
        let mut ws = Vec::new(); for l in 1..=l2 { for s in 1..n - l { if ok(s, s + l) { ws.push((s, s + l)); } } }
        for (x, &(s1, e1)) in ws.iter().enumerate() { for &(s2, e2) in ws[x + 1..].iter() {
            if s2 <= e1 { continue; } // disjoint with at least one fixed bead between them (else it is one window)
            let near = (s1..e1).any(|i| (s2..e2).any(|j| td(pos[i], pos[j]) as usize <= (e1 - s1) + (e2 - s2) + 1));
            if !near { continue; } nwin += 1;
            let beads: Vec<usize> = (s1..e1).chain(s2..e2).collect(); for &i in &beads { inw[i] = true; }
            let old = w.local(&grid, &pos, &inw, &beads);
            let o1: Vec<usize> = (s1..e1).map(|i| pos[i]).collect(); let o2: Vec<usize> = (s2..e2).map(|i| pos[i]).collect();
            let mut t1 = Vec::new(); w.threads(&mut grid, &mut pos, s1, e1, &mut t1);
            for th1 in t1 {
                for i in s1..e1 { grid[pos[i]] = -1; } for (kk, i) in (s1..e1).enumerate() { pos[i] = th1[kk]; grid[th1[kk]] = i as i32; }
                let mut t2 = Vec::new(); w.threads(&mut grid, &mut pos, s2, e2, &mut t2);
                for th2 in t2 { if th1 == o1 || th2 == o2 { continue; } tried += 1; // both must move (single moves are already known)
                    for i in s2..e2 { grid[pos[i]] = -1; } for (kk, i) in (s2..e2).enumerate() { pos[i] = th2[kk]; grid[th2[kk]] = i as i32; }
                    let g = w.local(&grid, &pos, &inw, &beads) - old;
                    if g == 0 { ties += 1; } if g > best { best = g; if g > 0 { bestpos = Some(pos.clone()); } }
                    for i in s2..e2 { grid[pos[i]] = -1; } for (kk, i) in (s2..e2).enumerate() { pos[i] = o2[kk]; grid[o2[kk]] = i as i32; } }
                for i in s1..e1 { grid[pos[i]] = -1; } for (kk, i) in (s1..e1).enumerate() { pos[i] = o1[kk]; grid[o1[kk]] = i as i32; } }
            for &i in &beads { inw[i] = false; } } }
    }
    println!("contacts {} | windows {} | re-threadings {} | best gain {} | ties {}", total, nwin, tried, if tried > 0 { best } else { 0 }, ties);
    if let Some(p) = bestpos { let s: Vec<String> = p.iter().map(|&c| { let (x, y, z) = xyz(c); format!("[{},{},{}]", x, y, z) }).collect();
        fs::write(&outf, format!("{{\"coords\": [{}]}}", s.join(","))).unwrap(); println!("improved -> {}", outf); }
}
