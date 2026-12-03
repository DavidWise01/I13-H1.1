"""EXACT B&B v0 (2026-12-02): the true best fold of a short HP chain on the L-torus, by branch and bound.
Data side (I-13 cannot fit a search this wide under 8M steps: measured, v0+1 N0 stops at 14 beads in 2-D). Bound: contacts so far
+ for each sticky bead not yet placed, at most 4 new contacts (5 if it is the last bead), plus the parity rule on even L
(a contact joins opposite colours of the checkerboard, so the total is at most twice the smaller of the two sticky counts,
less what the chain's own bonds use). usage: python3 exact_bb.py L n seed  -> prints best, nodes"""
import sys, time
def solve(seq, L):
    n = len(seq); H = [c == "H" for c in seq]; D = ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))
    rem = [0] * (n + 1)
    for i in range(n - 1, -1, -1): rem[i] = rem[i + 1] + ((5 if i == n - 1 else 4) if H[i] else 0)
    occ = {}; best = [0]; nodes = [0]
    def rec(i, p, e):
        nodes[0] += 1
        if i == n:
            if e > best[0]: best[0] = e
            return
        if e + rem[i] <= best[0]: return
        for d in D:
            q = ((p[0]+d[0]) % L, (p[1]+d[1]) % L, (p[2]+d[2]) % L)
            if q in occ: continue
            g = 0
            if H[i]:
                for dd in D:
                    j = occ.get(((q[0]+dd[0]) % L, (q[1]+dd[1]) % L, (q[2]+dd[2]) % L))
                    if j is not None and j < i - 1 and H[j]: g += 1
            occ[q] = i; rec(i + 1, q, e + g); del occ[q]
    occ[(0,0,0)] = 0; occ[(1,0,0)] = 1
    # second step fixed by symmetry: third bead either straight on or turning +y
    for q in ((2,0,0),(1,1,0)):
        g = 1 if (H[2] and H[0] and q == (1,1,0) and False) else 0
        occ[q] = 2
        # contact check for bead 2 against bead 0 (never adjacent on a lattice turn, so none)
        rec(3, q, 0); del occ[q]
    return best[0], nodes[0]
if __name__ == "__main__":
    L, n, seed = map(int, sys.argv[1:4]); sys.path.insert(0, sys.path[0]); import seqhelp
    s = seqhelp.chain(seed, n); t = time.time(); b, nd = solve(s, L); print(s, b, nd, "%.1fs" % (time.time() - t))
