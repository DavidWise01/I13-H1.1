"""N0 v0+1 generator: same search tree as N0 (identical node count), cheaper per node."""
import sys; sys.path.insert(0,__import__('os').path.dirname(__file__))
from n0_reference import bnb
seq=sys.argv[1]; out=sys.argv[2]; n=len(seq)
exact,_=bnb(seq,'simple',slack=-10**6) if n<=18 else (None,None)
mirror,nodes=bnb(seq,'simple')
if exact is None: exact=mirror      # beyond brute-force reach, the mirror is the reference
assert exact==mirror
L=lambda v:"["+", ".join(str(x) for x in v)+"]"
src=f"""// N0 v0+1: exact 2D HP folding by branch and bound ({n} beads), cheaper per node.
// Same search tree as N0 (identical node count). Changes, all inside I-13:
//   positions packed as one number p = x * 64 + y, so a cell check is one compare
//   contact test is one compare: d = P[j] - q, touching iff (d*d - 1) * (d*d - 4096) == 0
//   the contact scan visits only H beads, via HS[j] = previous same-parity H bead at or below j
// A logic benchmark on the HP lattice model, not a physical protein model.

I N <- {n}
I H <- {L([int(c=='H') for c in seq])}
I ORACLE_MIN <- {exact}
I ORACLE_NODES <- {nodes}

def fill_cap(I a, I k) {{
    if k < 0 {{ -> a }}
    I c <- 2
    if k == N - 1 {{ c <- 3 }}
    a[k] <- H[k] * c + a[k + 1]
    -> fill_cap(a, k - 1)
}}
I CAP <- fill_cap({L([0]*(n+1))}, N - 1)

// HS[j] = largest i <= j with i % 2 == j % 2 and H[i] == 1, else -1
def fill_hs(I a, I j) {{
    if j >= N {{ -> a }}
    I v <- 0 - 1
    if H[j] == 1 {{ v <- j }}
    if v < 0 {{ if j >= 2 {{ v <- a[j - 2] }} }}
    a[j] <- v
    -> fill_hs(a, j + 1)
}}
I HS <- fill_hs({L([0]*n)}, 0)

def occupied(I P, I j, I q) {{
    if j < 0 {{ -> 0 }}
    if P[j] == q {{ -> 1 }}
    -> occupied(P, j - 2, q)
}}

def contacts(I P, I j, I q) {{
    if j < 0 {{ -> 0 }}
    I d <- P[j] - q
    I dd <- d * d
    I add <- 0
    if (dd - 1) * (dd - 4096) == 0 {{ add <- 1 }}
    I nxt <- 0 - 1
    if j >= 2 {{ nxt <- HS[j - 2] }}
    -> add + contacts(P, nxt, q)
}}

def search(I P, I k, I c, I turned, I S) {{
    S[1] <- S[1] + 1
    if k == N {{
        if 0 - c < S[0] {{ S[0] <- 0 - c }}
        -> S
    }}
    if c + CAP[k] <= 0 - S[0] {{ -> S }}
    I p <- P[k - 1]
    S <- place(P, k, c, turned, S, p + 64, 0)
    S <- place(P, k, c, turned, S, p + 1, 1)
    S <- place(P, k, c, turned, S, p - 64, 0)
    if turned == 1 {{ S <- place(P, k, c, turned, S, p - 1, 1) }}
    -> S
}}

def place(I P, I k, I c, I turned, I S, I q, I vert) {{
    if occupied(P, k - 2, q) == 1 {{ -> S }}
    I add <- 0
    if H[k] == 1 {{ if k >= 3 {{ add <- contacts(P, HS[k - 3], q) }} }}
    P[k] <- q
    I t <- turned
    if vert == 1 {{ t <- 1 }}
    -> search(P, k + 1, c + add, t, S)
}}

I R <- search({L([0,64]+[0]*(n-2))}, 2, 0, 0, [0, 0])
I MIN_ENERGY <- R[0]
I NODES <- R[1]
I VERDICT <- 0
if MIN_ENERGY == ORACLE_MIN {{ if NODES == ORACLE_NODES {{ VERDICT <- 1 }} }}
"""
open(out,'w').write(src); print(f"{out}: n={n} oracle {exact} nodes {nodes}")
