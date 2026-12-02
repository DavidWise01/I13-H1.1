"""Patricia, ported to any chain (v0+1 of the referee generator; gen_referee.py stays frozen for N1).

usage: python3 gen_referee_any.py <fold.json> <out.i13> --seq <H/P> [--torus L] [--claim n]
Open box: same packing and method as before (p = x*128*128 + y*128 + z, coordinates 1..126, packed-difference bonds,
          parity-strided scans), with the chain's letters written in as an array instead of N1's rule.
Torus:    p = x*L*L + y*L + z, every cell 0..L^3-1 and whole; bonds and contacts decode and go the short way round
          (a packed difference is ambiguous on a torus: L-1 is both a wrapped z-step and a y+1,z-1 diagonal).
          Her checkerboard shortcut (scan only every second bead) holds only when L is even. When L is odd she scans every bead.
A generator, not a judge: the program it writes is the judge. Written once by hand; data is filled in per fold.
"""
import json, sys
a = sys.argv; src_fold, out = a[1], a[2]
seq = a[a.index("--seq") + 1]; T = int(a[a.index("--torus") + 1]) if "--torus" in a else 0
f = json.load(open(src_fold)); coords, claim = f["coords"], f["energy"]
if "--claim" in a: claim = int(a[a.index("--claim") + 1])
N = len(seq); assert len(coords) == N and set(seq) <= {"H", "P"}
B = 128
P = [x * T * T + y * T + z for x, y, z in coords] if T else [x * B * B + y * B + z for x, y, z in coords]
if "--poke" in a:  # data-side known-bads: --poke i value  (replace one packed cell)
    i = a.index("--poke"); P[int(a[i + 1])] = float(a[i + 2]) if "." in a[i + 2] else int(a[i + 2])
STRIDE = 2 if (T == 0 or T % 2 == 0) else 1
if "--stride" in a: STRIDE = int(a[a.index("--stride") + 1])   # planted-bug hook only
L_ = lambda v: "[" + ", ".join(str(x) for x in v) + "]"
H = [1 if c == "H" else 0 for c in seq]
geo_open = """
I B <- 128
I B2 <- B * B
I B4 <- B2 * B2
def in_range(I v) {
    if v < 1 { -> 0 }
    if v > B - 2 { -> 0 }
    -> 1
}
def coords_ok(I i) {
    if i >= N { -> 1 }
    I p <- P[i]
    if p % 1 != 0 { -> 0 }
    I z <- p % B
    I y <- ((p - z) / B) % B
    I x <- (p - z - y * B) / B2
    if in_range(x) * in_range(y) * in_range(z) == 0 { -> 0 }
    -> coords_ok(i + 1)
}
// open box: two packed positions are neighbours iff their difference squared is 1, B^2 or B^4
def touching2(I a, I b) {
    I d <- b - a
    I dd <- d * d
    if (dd - 1) * (dd - B2) * (dd - B4) == 0 { -> 1 }
    -> 0
}
"""
geo_torus = f"""
I TL <- {T}
def coords_ok(I i) {{
    if i >= N {{ -> 1 }}
    I p <- P[i]
    if p % 1 != 0 {{ -> 0 }}
    if p < 0 {{ -> 0 }}
    if p >= TL * TL * TL {{ -> 0 }}
    -> coords_ok(i + 1)
}}
def short(I a, I b) {{
    I d <- a - b
    if d < 0 {{ d <- 0 - d }}
    if TL - d < d {{ -> TL - d }}
    -> d
}}
// torus: decode, then the short way round on each circle
def touching2(I a, I b) {{
    I az <- a % TL
    I bz <- b % TL
    I ay <- ((a - az) / TL) % TL
    I by <- ((b - bz) / TL) % TL
    I ax <- (a - az - ay * TL) / (TL * TL)
    I bx <- (b - bz - by * TL) / (TL * TL)
    if short(ax, bx) + short(ay, by) + short(az, bz) == 1 {{ -> 1 }}
    -> 0
}}
"""
src = f"""// REFEREE (any chain{", torus L = " + str(T) if T else ", open box"}): proves whether a proposed fold is legal, and scores it.
// Written by gen_referee_any.py from {src_fold.split('/')[-1]}. The searcher's claim is just a number to test.
// Scan stride {STRIDE}: {"the checkerboard shortcut (only same-parity beads collide, only opposite-parity beads touch)" if STRIDE == 2 else "every bead (an odd torus is not a checkerboard: a seam joins same-parity cells)"}.
// A logic benchmark on the HP lattice model, not a physical protein model.

I N <- {N}
I STRIDE <- {STRIDE}
I CLAIMED <- {claim}
I P <- {L_(P)}
I H <- {L_(H)}
{geo_torus if T else geo_open}
// HS[j] = largest i <= j in j's stride class with H[i] == 1, else -1
def fill_hs(I a, I j) {{
    if j >= N {{ -> a }}
    I v <- 0 - 1
    if H[j] == 1 {{ v <- j }}
    if v < 0 {{ if j >= STRIDE {{ v <- a[j - STRIDE] }} }}
    a[j] <- v
    -> fill_hs(a, j + 1)
}}
I HS <- fill_hs({L_([0]*N)}, 0)
def bonds_ok(I i) {{
    if i >= N - 1 {{ -> 1 }}
    if touching2(P[i], P[i + 1]) == 0 {{ -> 0 }}
    -> bonds_ok(i + 1)
}}
def hit(I q, I j) {{
    if j < 0 {{ -> 0 }}
    if P[j] == q {{ -> 1 }}
    -> hit(q, j - STRIDE)
}}
def free_ok(I i) {{
    if i >= N {{ -> 1 }}
    I j <- i - 2
    if STRIDE == 1 {{ j <- i - 1 }}
    if hit(P[i], j) == 1 {{ -> 0 }}
    -> free_ok(i + 1)
}}
def touch_count(I q, I j) {{
    if j < 0 {{ -> 0 }}
    I nx <- 0 - 1
    if j >= STRIDE {{ nx <- HS[j - STRIDE] }}
    -> touching2(P[j], q) + touch_count(q, nx)
}}
// contacts with earlier beads at least 2 back along the chain (bonded neighbours don't count)
def contacts(I i) {{
    if i >= N {{ -> 0 }}
    I c <- 0
    I start <- i - 3
    if STRIDE == 1 {{ start <- i - 2 }}
    if H[i] == 1 {{ if start >= 0 {{ c <- touch_count(P[i], HS[start]) }} }}
    -> c + contacts(i + 1)
}}
I COORDS_OK <- coords_ok(0)
I BONDS_OK <- 0
if COORDS_OK == 1 {{ BONDS_OK <- bonds_ok(0) }}
I SELF_AVOIDING <- free_ok(0)
I VALID <- COORDS_OK * BONDS_OK * SELF_AVOIDING
I CONTACTS <- contacts(0)
I ENERGY <- 0 - CONTACTS
I VERDICT <- 0
if VALID == 1 {{ if ENERGY == CLAIMED {{ VERDICT <- 1 }} }}
"""
open(out, "w").write(src)
