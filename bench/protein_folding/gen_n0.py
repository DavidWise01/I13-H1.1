"""Generate bench N0 (I-13 source) for one HP sequence.
Oracle minimum comes from brute force (independent); node count from the Python mirror of the same search."""
import sys; sys.path.insert(0,__import__('os').path.dirname(__file__))
from n0_reference import bnb
seq=sys.argv[1]; out=sys.argv[2]; n=len(seq)
exact,_=bnb(seq,'simple',slack=-10**6)        # brute force: pruning disabled
mirror,nodes=bnb(seq,'simple')                # pruned, same algorithm as the I-13 code
assert exact==mirror
L=lambda v:"["+", ".join(str(x) for x in v)+"]"
src=f"""// N0: exact 2D HP folding by branch and bound ({n} beads).
// A logic benchmark on the HP lattice model, not a physical protein model.
// Beads sit on a square grid; each H-H contact between non-bonded beads scores -1.
// The search grows the chain one bead at a time and abandons any partial chain
// whose contacts so far, plus the most it could still gain, cannot beat the best fold found.
// Symmetry: the first bond points +x, and the first turn may only go +y.
// Generated from the sequence by gen_n0.py (array literals must be written out in full).

I N <- {n}
I H <- {L([int(c=='H') for c in seq])}
I ORACLE_MIN <- {exact}
I ORACLE_NODES <- {nodes}

// CAP[k] = the most new contacts beads k..N-1 can still add (2 per H bead, 3 at the chain end)
def fill_cap(I a, I k) {{
    if k < 0 {{ -> a }}
    I c <- 2
    if k == N - 1 {{ c <- 3 }}
    a[k] <- H[k] * c + a[k + 1]
    -> fill_cap(a, k - 1)
}}
I CAP <- fill_cap({L([0]*(n+1))}, N - 1)

// Grid parity: bead j always sits on a cell with (x + y) % 2 == j % 2.
// So only same-parity beads (k-2, k-4, ...) can block bead k's cell,
// and only opposite-parity beads (k-3, k-5, ...) can touch it. Each scan skips every other bead.
def occupied(I xs, I ys, I j, I qx, I qy) {{
    if j < 0 {{ -> 0 }}
    if xs[j] == qx {{ if ys[j] == qy {{ -> 1 }} }}
    -> occupied(xs, ys, j - 2, qx, qy)
}}

def contacts(I xs, I ys, I j, I qx, I qy) {{
    if j < 0 {{ -> 0 }}
    I add <- 0
    I dx <- xs[j] - qx
    I dy <- ys[j] - qy
    if H[j] == 1 {{ if dx * dx + dy * dy == 1 {{ add <- 1 }} }}
    -> add + contacts(xs, ys, j - 2, qx, qy)
}}

// S = [best energy so far, nodes visited]
def search(I xs, I ys, I k, I c, I turned, I S) {{
    S[1] <- S[1] + 1
    if k == N {{
        if 0 - c < S[0] {{ S[0] <- 0 - c }}
        -> S
    }}
    if c + CAP[k] <= 0 - S[0] {{ -> S }}
    I x <- xs[k - 1]
    I y <- ys[k - 1]
    S <- place(xs, ys, k, c, turned, S, x + 1, y, 0)
    S <- place(xs, ys, k, c, turned, S, x, y + 1, 1)
    S <- place(xs, ys, k, c, turned, S, x - 1, y, 0)
    if turned == 1 {{ S <- place(xs, ys, k, c, turned, S, x, y - 1, 1) }}
    -> S
}}

def place(I xs, I ys, I k, I c, I turned, I S, I qx, I qy, I vert) {{
    if occupied(xs, ys, k - 2, qx, qy) == 1 {{ -> S }}
    I add <- 0
    if H[k] == 1 {{ add <- contacts(xs, ys, k - 3, qx, qy) }}
    xs[k] <- qx
    ys[k] <- qy
    I t <- turned
    if vert == 1 {{ t <- 1 }}
    -> search(xs, ys, k + 1, c + add, t, S)
}}

I R <- search({L([0,1]+[0]*(n-2))}, {L([0]*n)}, 2, 0, 0, [0, 0])
I MIN_ENERGY <- R[0]
I NODES <- R[1]
I VERDICT <- 0
if MIN_ENERGY == ORACLE_MIN {{ if NODES == ORACLE_NODES {{ VERDICT <- 1 }} }}
"""
open(out,'w').write(src); print(f"{out}: n={n} oracle {exact} nodes {nodes}")
