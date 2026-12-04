"""PERFECT SEARCH v0 (2026-12-04): does a chain have a PERFECT fold, one that wastes no face of its binding colour (so its
contacts equal the checkerboard ceiling exactly)? Exhaustive, so the answer is a proof: YES (with a fold), NO (none exists),
or UNDECIDED (node cap hit). Data side: an exhaustive search does not fit under I-13's 8M-step ceiling (same reason as
ceiling_gauge.py). Open cubic lattice. Bead i sits on colour i % 2. Binding colour = the one whose sticky beads have fewer
free faces (4 each, 5 at a chain end); a tie picks colour 0.
Prunes: (1) a plain bead touching a binding sticky bead off the chain; (2) open faces of placed binding sticky beads that
must still be filled by a sticky bead outnumber the sticky beads left that can reach them.
usage: python3 perfect_search.py SEQ [cap]   or   python3 perfect_search.py --random N COUNT SEED [cap]   or   --known"""
import sys, random
D = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
def add(a, d): return (a[0]+d[0], a[1]+d[1], a[2]+d[2])
def caps(S):
    n = len(S); c = [0, 0]
    for i, s in enumerate(S):
        if s == 'H': c[i % 2] += 5 if i in (0, n-1) else 4
    return c
def search(S, cap=2_000_000):
    n = len(S); c = caps(S); b = 0 if c[0] <= c[1] else 1
    bindH = [s == 'H' and i % 2 == b for i, s in enumerate(S)]
    otherH_after = [0] * (n + 1)
    for i in range(n - 1, -1, -1): otherH_after[i] = otherH_after[i+1] + (S[i] == 'H' and i % 2 != b)
    occ = {}; pos = []; nodes = [0]; found = [None]
    def ok(i, q):
        for d in D:
            j = occ.get(add(q, d))
            if j is None or j == i - 1: continue
            if bindH[j] and S[i] == 'P': return False
            if bindH[i] and S[j] == 'P': return False
        return True
    def demand():
        cells = set()
        for k in range(len(pos)):
            if bindH[k]:
                for d in D:
                    r = add(pos[k], d)
                    if r not in occ: cells.add(r)
        return len(cells)
    def rec(i, plane):
        if found[0] is not None or nodes[0] > cap: return
        nodes[0] += 1
        if i == n:
            if demand() == 0: found[0] = list(pos)
            return
        p = pos[-1]
        for d in D:
            if plane == 0 and d not in ((1,0,0),(0,1,0)): continue
            if plane == 1 and d == (0,0,-1): continue
            q = add(p, d)
            if q in occ or not ok(i, q): continue
            occ[q] = i; pos.append(q)
            allow = 1 if bindH[i] else 0
            if demand() - allow <= otherH_after[i+1]:
                rec(i + 1, 2 if (plane == 2 or d[2] != 0) else (1 if (plane == 1 or d[1] != 0) else 0))
            pos.pop(); del occ[q]
    occ[(0,0,0)] = 0; pos.append((0,0,0))
    if n > 1:
        occ[(1,0,0)] = 1; pos.append((1,0,0))
        if ok(1, (1,0,0)): rec(2, 0)
    else: found[0] = list(pos)
    verdict = 'YES' if found[0] else ('UNDECIDED' if nodes[0] > cap else 'NO')
    return verdict, min(c), nodes[0], found[0]
def recount(S, P):
    pos = {q: i for i, q in enumerate(P)}
    assert len(pos) == len(P) and all(sum(abs(a-b) for a, b in zip(x, y)) == 1 for x, y in zip(P, P[1:]))
    return sum(1 for i, q in enumerate(P) if S[i] == 'H' for d in D
               if (j := pos.get(add(q, d))) is not None and j > i + 1 and S[j] == 'H')
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--known':
        cube = []
        for z in range(3):
            xs = range(3) if z % 2 == 0 else range(2, -1, -1)
            for xi, x in enumerate(xs):
                ys = range(3) if (z * 3 + xi) % 2 == 0 else range(2, -1, -1)
                for y in ys: cube.append((x, y, z))
        ctr = cube.index((1, 1, 1)); idx = {q: i for i, q in enumerate(cube)}
        S = ['P'] * 27; S[ctr] = 'H'
        for d in D:
            j = idx[add((1, 1, 1), d)]
            if abs(j - ctr) > 1: S[j] = 'H'
        S = ''.join(S); v, ce, nd, F = search(S)
        print(f"KNOWN-GOOD {S} centre bead {ctr}: verdict {v} ceiling {ce} nodes {nd}" + (f" recount {recount(S, F)}" if F else ''))
        sys.exit()
    if a[0] == '--random':
        N, cnt, seed = int(a[1]), int(a[2]), int(a[3]); cap = int(a[4]) if len(a) > 4 else 2_000_000
        r = random.Random(seed); tally = {'YES': 0, 'NO': 0, 'UNDECIDED': 0}
        for _ in range(cnt):
            S = ''.join(r.choice('HP') for _ in range(N)); v, ce, nd, F = search(S, cap); tally[v] += 1
            print(f"{S} ceiling {ce:2d} {v:9s} nodes {nd}" + (f" recount {recount(S, F)}" if F else ''))
        print(f"SUMMARY n={N}: {tally}"); sys.exit()
    S = a[0]; v, ce, nd, F = search(S, int(a[1]) if len(a) > 1 else 2_000_000); print(S, v, ce, nd, F and recount(S, F))
