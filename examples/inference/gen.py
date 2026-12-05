"""Emit I-13 programs for the network: inference (batches) and the Fourier view of a weight matrix.
 Every float is written as the shortest round-trip positional decimal, so the I-13 lexer reads back the exact double."""
import numpy as np, json
def lit(x): return np.format_float_positional(float(x),unique=True,trim='-')
def arr(v): return '['+', '.join(lit(x) for x in v)+']'
INFER='''// tiny network for (a + b) mod P, inference only. Weights are data; the law is here.
// h_k = relu(A[a,k] + B[b,k] + c_k)   logit_j = d_j + sum_k W[j,k] h_k   (left fold, k ascending)
def relu(I x) {{ if x > 0 {{ -> x }} -> 0 }}
def hid(I A, I B, I c, I a, I b, I h, I k, I H) {{
  if k >= H {{ -> h }}
  h[k] <- relu(A[a * H + k] + B[b * H + k] + c[k])
  -> hid(A, B, c, a, b, h, k + 1, H)
}}
def dot(I W, I h, I j, I k, I H, I acc) {{
  if k >= H {{ -> acc }}
  -> dot(W, h, j, k + 1, H, acc + W[j * H + k] * h[k])
}}
def best(I W, I d, I h, I j, I P, I H, I bj, I bv) {{
  if j >= P {{ -> bj }}
  I v <- dot(W, h, j, 0, H, d[j])
  if v > bv {{ -> best(W, d, h, j + 1, P, H, j, v) }}
  -> best(W, d, h, j + 1, P, H, bj, bv)
}}
def top(I W, I d, I h, I j, I P, I H, I bv) {{
  if j >= P {{ -> bv }}
  I v <- dot(W, h, j, 0, H, d[j])
  if v > bv {{ -> top(W, d, h, j + 1, P, H, v) }}
  -> top(W, d, h, j + 1, P, H, bv)
}}
I P <- {P}
I H <- {H}
I A <- {A}
I B <- {B}
I c <- {c}
I W <- {W}
I d <- {d}
I Z <- {Z}
'''
def infer_program(M,inputs,top_logit=True):
    P,H=M['P'],M['H']
    src=INFER.format(P=P,H=H,A=arr(np.ravel(M['A'])),B=arr(np.ravel(M['B'])),c=arr(M['c']),W=arr(np.ravel(M['W'])),d=arr(M['d']),Z=arr([0]*H))
    for a,b in inputs:
        src+=f'I h_{a}_{b} <- hid(A, B, c, {a}, {b}, Z, 0, H)\n'
        src+=f'I p_{a}_{b} <- best(W, d, h_{a}_{b}, 1, P, H, 0, dot(W, h_{a}_{b}, 0, 0, H, d[0]))\n'
        if top_logit: src+=f'I t_{a}_{b} <- top(W, d, h_{a}_{b}, 1, P, H, dot(W, h_{a}_{b}, 0, 0, H, d[0]))\n'
    return src
def reference(M,a,b):
    """pure-Python forward pass in exactly the I-13 order"""
    P,H=M['P'],M['H']; A,B,c,W,d=M['A'],M['B'],M['c'],M['W'],M['d']
    h=[0.0]*H
    for k in range(H):
        x=A[a][k]+B[b][k]+c[k]; h[k]=x if x>0 else 0
    bj,bv=0,None
    for j in range(P):
        s=d[j]
        for k in range(H): s=s+W[j][k]*h[k]
        if bv is None or s>bv: bj,bv=j,s
    return bj,bv
FOURIER='''// The Fourier view of one weight matrix M (P rows indexed by a residue, H columns),
// computed inside I-13: power(f) = sum_k |sum_a M[a,k] e^(-2 pi i f a / P)|^2.
// cos/sin by Taylor series in Horner form after reduction to [-pi, pi]. No new alphabet.
I PI <- 3.141592653589793
def cos_h(I x2, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 - x2 / ((2 * k - 1) * (2 * k)) * cos_h(x2, k + 1, n) }}
def sin_h(I x2, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 - x2 / ((2 * k) * (2 * k + 1)) * sin_h(x2, k + 1, n) }}
def red(I t) {{ if t > PI {{ -> t - 2 * PI }} -> t }}
def cosr(I t) {{ I x <- red(t)  -> cos_h(x * x, 1, 24) }}
def sinr(I t) {{ I x <- red(t)  -> x * sin_h(x * x, 1, 24) }}
def ctab(I f, I a, I P, I t) {{
  if a >= P {{ -> t }}
  t[a] <- cosr(2 * PI * ((f * a) % P) / P)
  -> ctab(f, a + 1, P, t)
}}
def stab(I f, I a, I P, I t) {{
  if a >= P {{ -> t }}
  t[a] <- sinr(2 * PI * ((f * a) % P) / P)
  -> stab(f, a + 1, P, t)
}}
def proj(I M, I T, I k, I a, I P, I H, I acc) {{
  if a >= P {{ -> acc }}
  -> proj(M, T, k, a + 1, P, H, acc + M[a * H + k] * T[a])
}}
def power(I M, I C, I S, I k, I P, I H, I acc) {{
  if k >= H {{ -> acc }}
  I re <- proj(M, C, k, 0, P, H, 0)
  I im <- proj(M, S, k, 0, P, H, 0)
  -> power(M, C, S, k + 1, P, H, acc + re * re + im * im)
}}
def spec(I M, I f, I P, I H, I Z) {{
  -> power(M, ctab(f, 0, P, Z), stab(f, 0, P, Z), 0, P, H, 0)
}}
I P <- {P}
I H <- {H}
I M <- {M}
I Z <- {Z}
'''
def fourier_program(Mat,P,H,freqs):
    src=FOURIER.format(P=P,H=H,M=arr(np.ravel(Mat)),Z=arr([0]*P))
    for f in freqs: src+=f'I pow_{f} <- spec(M, {f}, P, H, Z)\n'
    return src
