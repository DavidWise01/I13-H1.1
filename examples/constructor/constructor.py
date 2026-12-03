"""Constructor:  {{ brace [[ box (( toroid \\jacobi gap/ || )) ]] }}
brace  = the whole strip of factors, e.g. 1x3x1x2x1x3x1, read as a product (x = times)
box    = the grid those factors span: one coordinate per factor (a 1 is a single point, a seam ||)
toroid = every factor wraps: coordinate k runs round a cycle of length n_k (sections wrap on their own,
         and the product of the section tori is the torus of the whole)
\\jacobi gap/ = the spectral gap of the graph Laplacian, read in Jacobi (principal-axis) coordinates:
         the I-13 program diagonalises L by Jacobi rotations and reports the smallest non-zero eigenvalue."""
import itertools, json, math, re, subprocess, sys
import numpy as np
import os
I13 = os.environ.get('I13_BIN', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../target/release/i13'))

def parse(s): return [int(t) for t in s.split('x')]
def laplacian(dims, wrap=True, drop=()):
    nodes = list(itertools.product(*[range(n) for n in dims])); idx = {v: i for i, v in enumerate(nodes)}
    N = len(nodes); Lp = np.zeros((N, N))
    for v in nodes:
        for k, n in enumerate(dims):
            if n < 2 or k in drop: continue
            for d in (1, -1):
                w = v[k] + d
                if not wrap and not (0 <= w < n): continue
                u = list(v); u[k] = w % n; j = idx[tuple(u)]
                if j != idx[v] and Lp[idx[v], j] == 0: Lp[idx[v], j] = -1
    for i in range(N): Lp[i, i] = -Lp[i].sum()
    return Lp
def cycle_eigs(n, wrap=True):
    if n == 1: return [0.0]
    if n == 2: return [0.0, 2.0]
    if wrap: return [2 - 2 * math.cos(2 * math.pi * k / n) for k in range(n)]
    return [2 - 2 * math.cos(math.pi * k / n) for k in range(n)]           # path P_n
def closed_form_gap(dims, wrap=True):
    return min(min(e for e in cycle_eigs(n, wrap) if e > 1e-12) for n in dims if n > 1)

JACOBI = r'''
def abs_i(I v) {
    if v < 0 { -> 0 - v }
    -> v
}
def newton(I x, I g, I k) {
    if k == 0 { -> g }
    -> newton(x, (g + x / g) / 2, k - 1)
}
def sqrt(I x) {
    if x <= 0 { -> 0 }
    -> newton(x, x / 2 + 0.5, 60)
}
def cols(I M, I n, I p, I q, I c, I s, I k) {
    if k >= n { -> M }
    if k != p {
        if k != q {
            I akp <- M[k * n + p]
            I akq <- M[k * n + q]
            I np <- c * akp - s * akq
            I nq <- s * akp + c * akq
            M[k * n + p] <- np
            M[p * n + k] <- np
            M[k * n + q] <- nq
            M[q * n + k] <- nq
        }
    }
    -> cols(M, n, p, q, c, s, k + 1)
}
def rot(I M, I n, I p, I q) {
    I apq <- M[p * n + q]
    if abs_i(apq) < 0.000000000001 { -> M }
    I app <- M[p * n + p]
    I aqq <- M[q * n + q]
    I theta <- (aqq - app) / (2 * apq)
    I t <- 1 / (abs_i(theta) + sqrt(theta * theta + 1))
    if theta < 0 { t <- 0 - t }
    I c <- 1 / sqrt(t * t + 1)
    I s <- t * c
    I R <- cols(M, n, p, q, c, s, 0)
    R[p * n + p] <- app - t * apq
    R[q * n + q] <- aqq + t * apq
    R[p * n + q] <- 0
    R[q * n + p] <- 0
    -> R
}
def sweep_q(I M, I n, I p, I q) {
    if q >= n { -> M }
    -> sweep_q(rot(M, n, p, q), n, p, q + 1)
}
def sweep_p(I M, I n, I p) {
    if p >= n - 1 { -> M }
    -> sweep_p(sweep_q(M, n, p, p + 1), n, p + 1)
}
def sweeps(I M, I n, I k) {
    if k == 0 { -> M }
    -> sweeps(sweep_p(M, n, 0), n, k - 1)
}
def off(I M, I n, I i) {
    if i >= n * n { -> 0 }
    I r <- i % n
    I c <- (i - r) / n
    I v <- 0
    if r != c { v <- M[i] * M[i] }
    -> v + off(M, n, i + 1)
}
def gap(I M, I n, I i, I best) {
    if i >= n { -> best }
    I d <- M[i * n + i]
    if d > 0.000001 {
        if d < best { best <- d }
    }
    -> gap(M, n, i + 1, best)
}
def zeros(I M, I n, I i) {
    if i >= n { -> 0 }
    I z <- 0
    if abs_i(M[i * n + i]) <= 0.000001 { z <- 1 }
    -> z + zeros(M, n, i + 1)
}
def top(I M, I n, I i, I best) {
    if i >= n { -> best }
    if M[i * n + i] > best { best <- M[i * n + i] }
    -> top(M, n, i + 1, best)
}
I D <- sweeps(LAP, N, SWEEPS)
I OFFDIAG <- off(D, N, 0)
I GAP <- gap(D, N, 0, 1000000)
I ZERO_MODES <- zeros(D, N, 0)
I LAMBDA_MAX <- top(D, N, 0, 0)
I CONNECTED <- 0
if ZERO_MODES == 1 { CONNECTED <- 1 }
I CLAIM_OK <- 0
if abs_i(GAP - CLAIM) < 0.000001 { CLAIM_OK <- 1 }
'''
def program(Lp, claim, sweeps=8):
    N = len(Lp); flat = ', '.join(repr(float(x)) for x in Lp.flatten())
    return f"// I-13 constructor: Jacobi diagonalisation of a torus Laplacian ({N} nodes)\nI LAP <- [{flat}]\nI N <- {N}\nI SWEEPS <- {sweeps}\nI CLAIM <- {claim!r}\n" + JACOBI
def run_i13(Lp, claim, path, sweeps=8):
    open(path, 'w').write(program(Lp, claim, sweeps))
    p = subprocess.run([I13, 'run', path], capture_output=True, text=True)
    if p.returncode: return dict(error=(p.stdout + p.stderr)[-500:])
    return {k: float(v) for k, v in re.findall(r'^([A-Z_]+) = (-?[\d.e+-]+)$', p.stdout, re.M)}
if __name__ == '__main__':
    S = '1x3x1x2x1x3x1'; dims = parse(S)
    quads = {'a': [1, 3], 'b': [1, 2], 'c': [1, 3], 'd': [1]}
    sections = {'sec1': [1, 3, 1], 'sec2': [2, 1], 'sec3': [3, 1]}
    assert sum(quads.values(), []) == dims and sum(sections.values(), []) == dims
    Lp = laplacian(dims); ev = np.sort(np.linalg.eigvalsh(Lp))
    print('nodes', len(Lp), 'numpy spectrum', np.round(ev, 6))
    print('closed-form gap', closed_form_gap(dims))
    for nm, part in list(sections.items()) + list(quads.items()):
        nz = [n for n in part if n > 1]
        print(nm, part, 'own torus gap', (closed_form_gap(nz) if nz else 'none (a point: the seam ||)'))
