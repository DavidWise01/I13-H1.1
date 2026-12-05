"""I-13 program for the one-layer attention model, plus a pure-Python forward pass in exactly the same order (the reference)."""
import numpy as np, sys
sys.path.insert(0,'/home/claude/infer'); from gen import lit, arr
SRC='''// one-layer attention, inference only.  x_i = E[t_i] + Pos[i]; attention from the last position;
// softmax with exp by halving + Horner Taylor + squaring; then relu MLP and the unembedding.
def dot(I M, I v, I off, I k, I n, I acc) {{ if k >= n {{ -> acc }} -> dot(M, v, off, k + 1, n, acc + M[off + k] * v[k]) }}
def mv(I M, I v, I rows, I cols, I out, I r) {{
  if r >= rows {{ -> out }}
  out[r] <- dot(M, v, r * cols, 0, cols, 0)
  -> mv(M, v, rows, cols, out, r + 1)
}}
def xvec(I E, I Pos, I T, I i, I D, I x, I m) {{
  if m >= D {{ -> x }}
  x[m] <- E[T[i] * D + m] + Pos[i * D + m]
  -> xvec(E, Pos, T, i, D, x, m + 1)
}}
def epoly(I x, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 + x / k * epoly(x, k + 1, n) }}
def esq(I y, I k) {{ if k <= 0 {{ -> y }} -> esq(y * y, k - 1) }}
def expr(I x, I k) {{ if x > -0.5 {{ -> esq(epoly(x, 1, 18), k) }} -> expr(x / 2, k + 1) }}
def scores(I T, I q, I i, I s) {{
  if i >= L {{ -> s }}
  s[i] <- dot(mv(Wk, xvec(E, Pos, T, i, D, ZD, 0), D, D, ZD, 0), q, 0, 0, D, 0) * SC
  -> scores(T, q, i + 1, s)
}}
def smax(I s, I i, I m) {{ if i >= L {{ -> m }} if s[i] > m {{ -> smax(s, i + 1, s[i]) }} -> smax(s, i + 1, m) }}
def exps(I s, I m, I i, I e) {{ if i >= L {{ -> e }} e[i] <- expr(s[i] - m, 0) -> exps(s, m, i + 1, e) }}
def total(I e, I i, I acc) {{ if i >= L {{ -> acc }} -> total(e, i + 1, acc + e[i]) }}
def norm(I e, I z, I i, I a) {{ if i >= L {{ -> a }} a[i] <- e[i] / z -> norm(e, z, i + 1, a) }}
def axpy(I o, I c, I v, I m) {{ if m >= D {{ -> o }} o[m] <- o[m] + c * v[m] -> axpy(o, c, v, m + 1) }}
def mix(I T, I a, I i, I o) {{
  if i >= L {{ -> o }}
  -> mix(T, a, i + 1, axpy(o, a[i], mv(Wv, xvec(E, Pos, T, i, D, ZD, 0), D, D, ZD, 0), 0))
}}
def resid(I xL, I o, I m, I r) {{ if m >= D {{ -> r }} r[m] <- xL[m] + dot(Wo, o, m * D, 0, D, 0) -> resid(xL, o, m + 1, r) }}
def relu(I x) {{ if x > 0 {{ -> x }} -> 0 }}
def hidden(I r, I k, I h) {{ if k >= H {{ -> h }} h[k] <- relu(dot(W1, r, k * D, 0, D, b1[k])) -> hidden(r, k + 1, h) }}
def best(I h, I j, I bj, I bv) {{
  if j >= P {{ -> bj }}
  I v <- dot(U, h, j * H, 0, H, bu[j])
  if v > bv {{ -> best(h, j + 1, j, v) }}
  -> best(h, j + 1, bj, bv)
}}
def top(I h, I j, I bv) {{
  if j >= P {{ -> bv }}
  I v <- dot(U, h, j * H, 0, H, bu[j])
  if v > bv {{ -> top(h, j + 1, v) }}
  -> top(h, j + 1, bv)
}}
def attn(I T) {{
  I xL <- xvec(E, Pos, T, L - 1, D, ZD, 0)
  I q <- mv(Wq, xL, D, D, ZD, 0)
  I s <- scores(T, q, 0, ZL)
  I e <- exps(s, smax(s, 1, s[0]), 0, ZL)
  -> norm(e, total(e, 0, 0), 0, ZL)
}}
def hid(I T, I a) {{
  I xL <- xvec(E, Pos, T, L - 1, D, ZD, 0)
  -> hidden(resid(xL, mix(T, a, 0, ZD), 0, ZD), 0, ZH)
}}
I P <- {P}
I L <- {L}
I D <- {D}
I H <- {H}
I SC <- {SC}
I E <- {E}
I Pos <- {Pos}
I Wq <- {Wq}
I Wk <- {Wk}
I Wv <- {Wv}
I Wo <- {Wo}
I W1 <- {W1}
I b1 <- {b1}
I U <- {U}
I bu <- {bu}
I ZD <- {ZD}
I ZL <- {ZL}
I ZH <- {ZH}
'''
def program(M,seqs,force=None):
    f=lambda k: arr(np.ravel(M[k]))
    src=SRC.format(P=M['P'],L=M['L'],D=M['D'],H=M['H'],SC=lit(M['S']),E=f('E'),Pos=f('Pos'),Wq=f('Wq'),Wk=f('Wk'),Wv=f('Wv'),Wo=f('Wo'),W1=f('W1'),b1=f('b1'),U=f('U'),bu=f('bu'),
                   ZD=arr([0]*M['D']),ZL=arr([0]*M['L']),ZH=arr([0]*M['H']))
    for n,T in enumerate(seqs):
        src+=f'I T{n} <- {arr(T)}\n'
        fw=force(T) if callable(force) else force
        src+=f'I A{n} <- attn(T{n})\n' if fw is None else f'I A{n} <- {arr(fw)}\n'
        src+=f'I h{n} <- hid(T{n}, A{n})\nI p{n} <- best(h{n}, 1, 0, dot(U, h{n}, 0, 0, H, bu[0]))\nI t{n} <- top(h{n}, 1, dot(U, h{n}, 0, 0, H, bu[0]))\n'+''.join(f'I a{i}_{n} <- A{n}[{i}]\n' for i in range(M['L']))
    return src
# ---------- the reference, same order
def _dot(M,v,off,n,acc):
    for k in range(n): acc=acc+M[off+k]*v[k]
    return acc
def _mv(M,v,rows,cols): return [_dot(M,v,r*cols,cols,0.0) for r in range(rows)]
def _epoly(x,k,n): return 1.0 if k>=n else 1+x/k*_epoly(x,k+1,n)
def _expr(x):
    k=0
    while not x>-0.5: x=x/2; k+=1
    y=_epoly(x,1,18)
    for _ in range(k): y=y*y
    return y
def reference(M,T,force=None):
    P,L,D,H=M['P'],M['L'],M['D'],M['H']; g=lambda k: list(np.ravel(M[k]).astype(float))
    E,Pos,Wq,Wk,Wv,Wo,W1,b1,U,bu=(g(k) for k in ('E','Pos','Wq','Wk','Wv','Wo','W1','b1','U','bu')); SC=float(M['S'])
    xv=lambda i: [E[T[i]*D+m]+Pos[i*D+m] for m in range(D)]
    xL=xv(L-1)
    if force is None:
        q=_mv(Wq,xL,D,D); s=[_dot(_mv(Wk,xv(i),D,D),q,0,D,0.0)*SC for i in range(L)]
        mx=s[0]
        for i in range(1,L):
            if s[i]>mx: mx=s[i]
        e=[_expr(si-mx) for si in s]; z=0.0
        for x in e: z=z+x
        a=[x/z for x in e]
    else: a=[float(x) for x in (force(T) if callable(force) else force)]
    o=[0.0]*D
    for i in range(L):
        v=_mv(Wv,xv(i),D,D)
        for m in range(D): o[m]=o[m]+a[i]*v[m]
    r=[xL[m]+_dot(Wo,o,m*D,D,0.0) for m in range(D)]
    h=[]
    for k in range(H):
        zk=_dot(W1,r,k*D,D,b1[k]); h.append(zk if zk>0 else 0)
    bj,bv=0,_dot(U,h,0,H,bu[0])
    for j in range(1,P):
        v=_dot(U,h,j*H,H,bu[j])
        if v>bv: bj,bv=j,v
    return bj,bv,a
