"""Training inside I-13, v2: one array per tensor (the VM keeps every functionally-updated array until the run ends,
 so one packed 13,015-wide gradient cost 5 GB per sequence; per-tensor arrays cost ~0.35 GB).
 Same arithmetic, same order as gen_train.mirror."""
import numpy as np, sys
sys.path.insert(0,'/home/claude/infer'); from gen import lit, arr
from gen_train import KEYS, layout, pack, unpack, mirror
SRC='''// one SGD step of the flag network in I-13: forward, full backward, update. One array per tensor.
def dT(I M, I off, I v, I vo, I k, I n, I acc) {{ if k >= n {{ -> acc }} -> dT(M, off, v, vo, k + 1, n, acc + M[off + k] * v[vo + k]) }}
def tT(I M, I g, I c, I r, I rows, I cols, I acc) {{ if r >= rows {{ -> acc }} -> tT(M, g, c, r + 1, rows, cols, acc + M[r * cols + c] * g[r]) }}
def dv(I a, I ao, I b, I bo, I k, I n, I acc) {{ if k >= n {{ -> acc }} -> dv(a, ao, b, bo, k + 1, n, acc + a[ao + k] * b[bo + k]) }}
def epoly(I x, I k, I n) {{ if k >= n {{ -> 1 }} -> 1 + x / k * epoly(x, k + 1, n) }}
def esq(I y, I k) {{ if k <= 0 {{ -> y }} -> esq(y * y, k - 1) }}
def expr(I x, I k) {{ if x > -0.5 {{ -> esq(epoly(x, 1, 18), k) }} -> expr(x / 2, k + 1) }}
def vmax(I s, I i, I n, I m) {{ if i >= n {{ -> m }} if s[i] > m {{ -> vmax(s, i + 1, n, s[i]) }} -> vmax(s, i + 1, n, m) }}
def vexp(I s, I m, I i, I n, I e) {{ if i >= n {{ -> e }} e[i] <- expr(s[i] - m, 0) -> vexp(s, m, i + 1, n, e) }}
def vsum(I e, I i, I n, I acc) {{ if i >= n {{ -> acc }} -> vsum(e, i + 1, n, acc + e[i]) }}
def vdiv(I e, I z, I i, I n, I a) {{ if i >= n {{ -> a }} a[i] <- e[i] / z -> vdiv(e, z, i + 1, n, a) }}
def softmax(I s, I n, I Z) {{ I e <- vexp(s, vmax(s, 1, n, s[0]), 0, n, Z) -> vdiv(e, vsum(e, 0, n, 0), 0, n, Z) }}
def relu(I x) {{ if x > 0 {{ -> x }} -> 0 }}
def bXm(I T, I X, I i, I m) {{ if m >= D {{ -> X }} X[i * D + m] <- E[T[i] * D + m] + Pos[i * D + m] -> bXm(T, X, i, m + 1) }}
def bX(I T, I X, I i) {{ if i >= L {{ -> X }} -> bX(T, bXm(T, X, i, 0), i + 1) }}
def bKVr(I M, I X, I K, I i, I r) {{ if r >= D {{ -> K }} K[i * D + r] <- dT(M, r * D, X, i * D, 0, D, 0) -> bKVr(M, X, K, i, r + 1) }}
def bKV(I M, I X, I K, I i) {{ if i >= L {{ -> K }} -> bKV(M, X, bKVr(M, X, K, i, 0), i + 1) }}
def bq(I X, I q, I r) {{ if r >= D {{ -> q }} q[r] <- dT(Wq, r * D, X, (L - 1) * D, 0, D, 0) -> bq(X, q, r + 1) }}
def bs(I q, I K, I s, I i) {{ if i >= L {{ -> s }} s[i] <- dv(q, 0, K, i * D, 0, D, 0) * SC -> bs(q, K, s, i + 1) }}
def bom(I a, I V, I o, I i, I m) {{ if m >= D {{ -> o }} o[m] <- o[m] + a[i] * V[i * D + m] -> bom(a, V, o, i, m + 1) }}
def bo(I a, I V, I o, I i) {{ if i >= L {{ -> o }} -> bo(a, V, bom(a, V, o, i, 0), i + 1) }}
def br(I X, I o, I r, I m) {{ if m >= D {{ -> r }} r[m] <- X[(L - 1) * D + m] + dT(Wo, m * D, o, 0, 0, D, 0) -> br(X, o, r, m + 1) }}
def bz(I r, I z, I k) {{ if k >= H {{ -> z }} z[k] <- dT(W1, k * D, r, 0, 0, D, b1[k]) -> bz(r, z, k + 1) }}
def bh(I z, I h, I k) {{ if k >= H {{ -> h }} h[k] <- relu(z[k]) -> bh(z, h, k + 1) }}
def bl(I h, I lg, I j) {{ if j >= P {{ -> lg }} lg[j] <- dT(U, j * H, h, 0, 0, H, bu[j]) -> bl(h, lg, j + 1) }}
def gval(I pj, I j, I y) {{ if j == y {{ -> (pj - 1) / B }} -> pj / B }}
def bg(I pr, I y, I g, I j) {{ if j >= P {{ -> g }} g[j] <- gval(pr[j], j, y) -> bg(pr, y, g, j + 1) }}
def vacc(I G, I u, I i, I n) {{ if i >= n {{ -> G }} G[i] <- G[i] + u[i] -> vacc(G, u, i + 1, n) }}
def goutj(I G, I u, I w, I wo, I cols, I i, I j) {{ if j >= cols {{ -> G }} G[i * cols + j] <- G[i * cols + j] + u[i] * w[wo + j] -> goutj(G, u, w, wo, cols, i, j + 1) }}
def gouter(I G, I u, I w, I wo, I rows, I cols, I i) {{ if i >= rows {{ -> G }} -> gouter(goutj(G, u, w, wo, cols, i, 0), u, w, wo, rows, cols, i + 1) }}
def gzval(I g, I zk, I k) {{ if zk > 0 {{ -> tT(U, g, k, 0, P, H, 0) }} -> 0 }}
def bgz(I g, I z, I gz, I k) {{ if k >= H {{ -> gz }} gz[k] <- gzval(g, z[k], k) -> bgz(g, z, gz, k + 1) }}
def bt(I M, I g, I rows, I cols, I out, I c) {{ if c >= cols {{ -> out }} out[c] <- tT(M, g, c, 0, rows, cols, 0) -> bt(M, g, rows, cols, out, c + 1) }}
def bga(I go, I V, I ga, I i) {{ if i >= L {{ -> ga }} ga[i] <- dv(go, 0, V, i * D, 0, D, 0) -> bga(go, V, ga, i + 1) }}
def bgs(I a, I ga, I gsum, I gs, I i) {{ if i >= L {{ -> gs }} gs[i] <- a[i] * (ga[i] - gsum) * SC -> bgs(a, ga, gsum, gs, i + 1) }}
def sumi(I gs, I K, I m, I i, I acc) {{ if i >= L {{ -> acc }} -> sumi(gs, K, m, i + 1, acc + gs[i] * K[i * D + m]) }}
def bgq(I gs, I K, I gq, I m) {{ if m >= D {{ -> gq }} gq[m] <- sumi(gs, K, m, 0, 0) -> bgq(gs, K, gq, m + 1) }}
def gKn(I G, I gs, I q, I X, I i, I m, I n) {{ if n >= D {{ -> G }} G[m * D + n] <- G[m * D + n] + gs[i] * q[m] * X[i * D + n] -> gKn(G, gs, q, X, i, m, n + 1) }}
def gKm(I G, I gs, I q, I X, I i, I m) {{ if m >= D {{ -> G }} -> gKm(gKn(G, gs, q, X, i, m, 0), gs, q, X, i, m + 1) }}
def gK(I G, I gs, I q, I X, I i) {{ if i >= L {{ -> G }} -> gK(gKm(G, gs, q, X, i, 0), gs, q, X, i + 1) }}
def tk(I gs, I q, I i, I n, I m, I acc) {{ if m >= D {{ -> acc }} -> tk(gs, q, i, n, m + 1, acc + Wk[m * D + n] * (gs[i] * q[m])) }}
def tv(I a, I go, I i, I n, I m, I acc) {{ if m >= D {{ -> acc }} -> tv(a, go, i, n, m + 1, acc + Wv[m * D + n] * (a[i] * go[m])) }}
def lastfix(I x, I gql, I gr, I i, I n) {{ if i == L - 1 {{ -> x + (gql[n] + gr[n]) }} -> x }}
def bgX(I gs, I q, I a, I go, I gql, I gr, I gX, I i, I n) {{
  if i >= L {{ -> gX }}
  if n >= D {{ -> bgX(gs, q, a, go, gql, gr, gX, i + 1, 0) }}
  gX[i * D + n] <- lastfix(tk(gs, q, i, n, 0, 0) + tv(a, go, i, n, 0, 0), gql, gr, i, n)
  -> bgX(gs, q, a, go, gql, gr, gX, i, n + 1)
}}
def gEn(I G, I T, I gX, I i, I n) {{ if n >= D {{ -> G }} G[T[i] * D + n] <- G[T[i] * D + n] + gX[i * D + n] -> gEn(G, T, gX, i, n + 1) }}
def gE(I G, I T, I gX, I i) {{ if i >= L {{ -> G }} -> gE(gEn(G, T, gX, i, 0), T, gX, i + 1) }}
def gPn(I G, I gX, I i, I n) {{ if n >= D {{ -> G }} G[i * D + n] <- G[i * D + n] + gX[i * D + n] -> gPn(G, gX, i, n + 1) }}
def gP(I G, I gX, I i) {{ if i >= L {{ -> G }} -> gP(gPn(G, gX, i, 0), gX, i + 1) }}
def sgd(I W, I G, I i, I n, I out) {{ if i >= n {{ -> out }} out[i] <- W[i] - LR * G[i] -> sgd(W, G, i + 1, n, out) }}
def sgdr(I W, I G, I i, I n, I out) {{ if i >= n {{ -> out }} -> sgdr(W, G, i + 128, n, sgd(W, G, i, mn(i + 128, n), out)) }}
def mn(I a, I b) {{ if a < b {{ -> a }} -> b }}
I P <- {P}
I L <- {L}
I D <- {D}
I H <- {H}
I B <- {B}
I SC <- {SC}
I LR <- {LR}
{PARAMS}
{ZEROS}
'''
BODY='''I T{n} <- {T}
I X{n} <- bX(T{n}, ZLD, 0)
I K{n} <- bKV(Wk, X{n}, ZLD, 0)
I V{n} <- bKV(Wv, X{n}, ZLD, 0)
I q{n} <- bq(X{n}, ZD, 0)
I a{n} <- softmax(bs(q{n}, K{n}, ZL, 0), L, ZL)
I o{n} <- bo(a{n}, V{n}, ZD, 0)
I r{n} <- br(X{n}, o{n}, ZD, 0)
I z{n} <- bz(r{n}, ZH, 0)
I h{n} <- bh(z{n}, ZH, 0)
I pr{n} <- softmax(bl(h{n}, ZP, 0), P, ZP)
I pc{n} <- pr{n}[{y}]
I g{n} <- bg(pr{n}, {y}, ZP, 0)
I gU{m} <- gouter(gU{p}, g{n}, h{n}, 0, P, H, 0)
I gbu{m} <- vacc(gbu{p}, g{n}, 0, P)
I gz{n} <- bgz(g{n}, z{n}, ZH, 0)
I gW1{m} <- gouter(gW1{p}, gz{n}, r{n}, 0, H, D, 0)
I gb1{m} <- vacc(gb1{p}, gz{n}, 0, H)
I gr{n} <- bt(W1, gz{n}, H, D, ZD, 0)
I gWo{m} <- gouter(gWo{p}, gr{n}, o{n}, 0, D, D, 0)
I go{n} <- bt(Wo, gr{n}, D, D, ZD, 0)
I ga{n} <- bga(go{n}, V{n}, ZL, 0)
I gs{n} <- bgs(a{n}, ga{n}, dv(ga{n}, 0, a{n}, 0, 0, L, 0), ZL, 0)
I gq{n} <- bgq(gs{n}, K{n}, ZD, 0)
I gWq{m} <- gouter(gWq{p}, gq{n}, X{n}, (L - 1) * D, D, D, 0)
I gWk{m} <- gK(gWk{p}, gs{n}, q{n}, X{n}, 0)
I gWv{m} <- gV(gWv{p}, a{n}, go{n}, X{n}, 0)
I gX{n} <- bgX(gs{n}, q{n}, a{n}, go{n}, bt(Wq, gq{n}, D, D, ZD, 0), gr{n}, ZLD, 0, 0)
I gE{m} <- gE(gE{p}, T{n}, gX{n}, 0)
I gPos{m} <- gP(gPos{p}, gX{n}, 0)
'''
# gV: same as gK with a[i]*go[m]
SRC=SRC.replace("def tk(","def gVn(I G, I a, I go, I X, I i, I m, I n) {{ if n >= D {{ -> G }} G[m * D + n] <- G[m * D + n] + a[i] * go[m] * X[i * D + n] -> gVn(G, a, go, X, i, m, n + 1) }}\ndef gVm(I G, I a, I go, I X, I i, I m) {{ if m >= D {{ -> G }} -> gVm(gVn(G, a, go, X, i, m, 0), a, go, X, i, m + 1) }}\ndef gV(I G, I a, I go, I X, I i) {{ if i >= L {{ -> G }} -> gV(gVm(G, a, go, X, i, 0), a, go, X, i + 1) }}\ndef tk(")
GN={'E':'gE','Pos':'gPos','Wq':'gWq','Wk':'gWk','Wv':'gWv','Wo':'gWo','W1':'gW1','b1':'gb1','U':'gU','bu':'gbu'}
def program(M,batch,lr,emit='theta',train=('U','bu')):
    sz={k:int(np.size(M[k])) for k in KEYS}
    params='\n'.join(f'I {k} <- {arr(np.ravel(M[k]))}' for k in KEYS)
    zeros='\n'.join([f'I ZD <- {arr([0]*M["D"])}',f'I ZL <- {arr([0]*M["L"])}',f'I ZH <- {arr([0]*M["H"])}',f'I ZP <- {arr([0]*M["P"])}',f'I ZLD <- {arr([0]*(M["L"]*M["D"]))}']+
                    [f'I {GN[k]}0 <- {arr([0]*sz[k])}' for k in KEYS])
    src=SRC.format(P=M['P'],L=M['L'],D=M['D'],H=M['H'],B=len(batch),SC=lit(M['S']),LR=lit(lr),PARAMS=params,ZEROS=zeros)
    for n,(T,y) in enumerate(batch): src+=BODY.format(n=n,m=n+1,p=n,T=arr(T),y=y)
    nb=len(batch)
    for k in KEYS:
        if emit=='grad': src+=''.join(f'I g_{k}_{i} <- {GN[k]}{nb}[{i}]\n' for i in range(sz[k]))
        elif k in train: src+=f'I N{k} <- sgdr({k}, {GN[k]}{nb}, 0, {sz[k]}, {k})\n'+''.join(f'I t_{k}_{i} <- N{k}[{i}]\n' for i in range(sz[k]))
    return src
