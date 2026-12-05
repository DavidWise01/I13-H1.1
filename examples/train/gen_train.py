"""Training inside I-13: forward + backward + SGD update for the one-head flag network, one minibatch per program.
 All parameters live in one packed array TH (13,015 numbers); the gradient in one packed array G of the same layout.
 The host only carries numbers between programs (shortest round-trip decimals, exact); every multiply and add is I-13's.
 `mirror_step` is the same computation in pure Python, in the same order, for the bit-for-bit check."""
import numpy as np, sys
sys.path.insert(0,'/home/claude/infer'); from gen import lit, arr
PC=False
KEYS=['E','Pos','Wq','Wk','Wv','Wo','W1','b1','U','bu']
def layout(M):
    off={}; o=0
    for k in KEYS: off[k]=o; o+=int(np.size(M[k]))
    return off,o
def pack(M): return np.concatenate([np.ravel(np.array(M[k],float)) for k in KEYS]).tolist()
def unpack(M,th):
    off,_=layout(M); out=dict(M)
    for k in KEYS: out[k]=np.array(th[off[k]:off[k]+int(np.size(M[k]))]).reshape(np.shape(M[k])).tolist()
    return out
SRC='''// one SGD step of the flag network, entirely in I-13. TH = parameters (packed), G = gradient (packed).
def dT(I off, I v, I vo, I k, I n, I acc) {{ if k >= n {{ -> acc }} -> dT(off, v, vo, k + 1, n, acc + TH[off + k] * v[vo + k]) }}
def tT(I off, I g, I c, I r, I rows, I cols, I acc) {{ if r >= rows {{ -> acc }} -> tT(off, g, c, r + 1, rows, cols, acc + TH[off + r * cols + c] * g[r]) }}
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
// ---- forward pieces
def bXm(I T, I X, I i, I m) {{ if m >= D {{ -> X }} X[i * D + m] <- TH[oE + T[i] * D + m] + TH[oPos + i * D + m] -> bXm(T, X, i, m + 1) }}
def bX(I T, I X, I i, I m) {{ if i >= L {{ -> X }} -> bX(T, bXm(T, X, i, 0), i + 1, 0) }}
def bKVr(I off, I X, I K, I i, I r) {{ if r >= D {{ -> K }} K[i * D + r] <- dT(off + r * D, X, i * D, 0, D, 0) -> bKVr(off, X, K, i, r + 1) }}
def bKV(I off, I X, I K, I i, I r) {{ if i >= L {{ -> K }} -> bKV(off, X, bKVr(off, X, K, i, 0), i + 1, 0) }}
def bq(I X, I q, I r) {{ if r >= D {{ -> q }} q[r] <- dT(oWq + r * D, X, (L - 1) * D, 0, D, 0) -> bq(X, q, r + 1) }}
def bs(I q, I K, I s, I i) {{ if i >= L {{ -> s }} s[i] <- dv(q, 0, K, i * D, 0, D, 0) * SC -> bs(q, K, s, i + 1) }}
def bom(I a, I V, I o, I i, I m) {{ if m >= D {{ -> o }} o[m] <- o[m] + a[i] * V[i * D + m] -> bom(a, V, o, i, m + 1) }}
def bo(I a, I V, I o, I i, I m) {{ if i >= L {{ -> o }} -> bo(a, V, bom(a, V, o, i, 0), i + 1, 0) }}
def br(I X, I o, I r, I m) {{ if m >= D {{ -> r }} r[m] <- X[(L - 1) * D + m] + dT(oWo + m * D, o, 0, 0, D, 0) -> br(X, o, r, m + 1) }}
def bz(I r, I z, I k) {{ if k >= H {{ -> z }} z[k] <- dT(oW1 + k * D, r, 0, 0, D, TH[ob1 + k]) -> bz(r, z, k + 1) }}
def bh(I z, I h, I k) {{ if k >= H {{ -> h }} h[k] <- relu(z[k]) -> bh(z, h, k + 1) }}
def bl(I h, I lg, I j) {{ if j >= P {{ -> lg }} lg[j] <- dT(oU + j * H, h, 0, 0, H, TH[obu + j]) -> bl(h, lg, j + 1) }}
// ---- backward pieces (each returns the updated packed gradient G)
def gval(I pj, I j, I y) {{ if j == y {{ -> (pj - 1) / B }} -> pj / B }}
def addat(I G, I i, I v) {{ G[i] <- G[i] + v -> G }}
def bg(I pr, I y, I g, I j) {{
  if j >= P {{ -> g }}
  g[j] <- gval(pr[j], j, y)
  -> bg(pr, y, g, j + 1)
}}
def gUk(I G, I g, I h, I j, I k) {{ if k >= H {{ -> G }} G[oU + j * H + k] <- G[oU + j * H + k] + g[j] * h[k] -> gUk(G, g, h, j, k + 1) }}
def gU(I G, I g, I h, I j, I k) {{ if j >= P {{ -> G }} -> gU(addat(gUk(G, g, h, j, 0), obu + j, g[j]), g, h, j + 1, 0) }}
def gzval(I g, I zk, I k) {{ if zk > 0 {{ -> tT(oU, g, k, 0, P, H, 0) }} -> 0 }}
def bgz(I g, I z, I gz, I k) {{
  if k >= H {{ -> gz }}
  gz[k] <- gzval(g, z[k], k)
  -> bgz(g, z, gz, k + 1)
}}
def gW1m(I G, I gz, I r, I k, I m) {{ if m >= D {{ -> G }} G[oW1 + k * D + m] <- G[oW1 + k * D + m] + gz[k] * r[m] -> gW1m(G, gz, r, k, m + 1) }}
def gW1(I G, I gz, I r, I k, I m) {{ if k >= H {{ -> G }} -> gW1(addat(gW1m(G, gz, r, k, 0), ob1 + k, gz[k]), gz, r, k + 1, 0) }}
def bt(I off, I g, I rows, I cols, I out, I c) {{ if c >= cols {{ -> out }} out[c] <- tT(off, g, c, 0, rows, cols, 0) -> bt(off, g, rows, cols, out, c + 1) }}
def goutj(I G, I off, I u, I w, I wo, I cols, I i, I j) {{ if j >= cols {{ -> G }} G[off + i * cols + j] <- G[off + i * cols + j] + u[i] * w[wo + j] -> goutj(G, off, u, w, wo, cols, i, j + 1) }}
def gouter(I G, I off, I u, I w, I wo, I rows, I cols, I i, I j) {{ if i >= rows {{ -> G }} -> gouter(goutj(G, off, u, w, wo, cols, i, 0), off, u, w, wo, rows, cols, i + 1, 0) }}
def bga(I go, I V, I ga, I i) {{ if i >= L {{ -> ga }} ga[i] <- dv(go, 0, V, i * D, 0, D, 0) -> bga(go, V, ga, i + 1) }}
def bgs(I a, I ga, I gsum, I gs, I i) {{ if i >= L {{ -> gs }} gs[i] <- a[i] * (ga[i] - gsum) * SC -> bgs(a, ga, gsum, gs, i + 1) }}
def bgq(I gs, I K, I gq, I m) {{
  if m >= D {{ -> gq }}
  gq[m] <- sumi(gs, K, m, 0, 0)
  -> bgq(gs, K, gq, m + 1)
}}
def sumi(I gs, I K, I m, I i, I acc) {{ if i >= L {{ -> acc }} -> sumi(gs, K, m, i + 1, acc + gs[i] * K[i * D + m]) }}
def gKVn(I G, I gs, I q, I a, I go, I X, I i, I m, I n) {{
  if n >= D {{ -> G }}
  G[oWk + m * D + n] <- G[oWk + m * D + n] + gs[i] * q[m] * X[i * D + n]
  G[oWv + m * D + n] <- G[oWv + m * D + n] + a[i] * go[m] * X[i * D + n]
  -> gKVn(G, gs, q, a, go, X, i, m, n + 1)
}}
def gKVm(I G, I gs, I q, I a, I go, I X, I i, I m) {{ if m >= D {{ -> G }} -> gKVm(gKVn(G, gs, q, a, go, X, i, m, 0), gs, q, a, go, X, i, m + 1) }}
def gKV(I G, I gs, I q, I a, I go, I X, I i, I m, I n) {{ if i >= L {{ -> G }} -> gKV(gKVm(G, gs, q, a, go, X, i, 0), gs, q, a, go, X, i + 1, 0, 0) }}
def tk(I gs, I q, I i, I n, I m, I acc) {{ if m >= D {{ -> acc }} -> tk(gs, q, i, n, m + 1, acc + TH[oWk + m * D + n] * (gs[i] * q[m])) }}
def tv(I a, I go, I i, I n, I m, I acc) {{ if m >= D {{ -> acc }} -> tv(a, go, i, n, m + 1, acc + TH[oWv + m * D + n] * (a[i] * go[m])) }}
def gXEn(I G, I T, I gs, I q, I a, I go, I gql, I gr, I i, I n) {{
  if n >= D {{ -> G }}
  I x <- tk(gs, q, i, n, 0, 0) + tv(a, go, i, n, 0, 0)
  I y <- lastfix(x, gql, gr, i, n)
  G[oE + T[i] * D + n] <- G[oE + T[i] * D + n] + y
  G[oPos + i * D + n] <- G[oPos + i * D + n] + y
  -> gXEn(G, T, gs, q, a, go, gql, gr, i, n + 1)
}}
def gXE(I G, I T, I gs, I q, I a, I go, I gql, I gr, I i, I n) {{ if i >= L {{ -> G }} -> gXE(gXEn(G, T, gs, q, a, go, gql, gr, i, 0), T, gs, q, a, go, gql, gr, i + 1, 0) }}
def lastfix(I x, I gql, I gr, I i, I n) {{ if i == L - 1 {{ -> x + (gql[n] + gr[n]) }} -> x }}
def seq(I G, I T, I y) {{
  I X <- bX(T, ZLD, 0, 0)
  I K <- bKV(oWk, X, ZLD, 0, 0)
  I V <- bKV(oWv, X, ZLD, 0, 0)
  I q <- bq(X, ZD, 0)
  I a <- softmax(bs(q, K, ZL, 0), L, ZL)
  I o <- bo(a, V, ZD, 0, 0)
  I r <- br(X, o, ZD, 0)
  I z <- bz(r, ZH, 0)
  I h <- bh(z, ZH, 0)
  I pr <- softmax(bl(h, ZP, 0), P, ZP)
  I g <- bg(pr, y, ZP, 0)
  I G1 <- gU(G, g, h, 0, 0)
  I gz <- bgz(g, z, ZH, 0)
  I G2 <- gW1(G1, gz, r, 0, 0)
  I gr <- bt(oW1, gz, H, D, ZD, 0)
  I G3 <- gouter(G2, oWo, gr, o, 0, D, D, 0, 0)
  I go <- bt(oWo, gr, D, D, ZD, 0)
  I ga <- bga(go, V, ZL, 0)
  I gs <- bgs(a, ga, dv(ga, 0, a, 0, 0, L, 0), ZL, 0)
  I gq <- bgq(gs, K, ZD, 0)
  I G4 <- gouter(G3, oWq, gq, X, (L - 1) * D, D, D, 0, 0)
  I G5 <- gKV(G4, gs, q, a, go, X, 0, 0, 0)
  -> gXE(G5, T, gs, q, a, go, bt(oWq, gq, D, D, ZD, 0), gr, 0, 0)
}}
def pcorrect(I T, I y) {{
  I X <- bX(T, ZLD, 0, 0)
  I a <- softmax(bs(bq(X, ZD, 0), bKV(oWk, X, ZLD, 0, 0), ZL, 0), L, ZL)
  I h <- bh(bz(br(X, bo(a, bKV(oWv, X, ZLD, 0, 0), ZD, 0, 0), ZD, 0), ZH, 0), ZH, 0)
  -> softmax(bl(h, ZP, 0), P, ZP)[y]
}}
def updj(I G, I i, I e, I out) {{ if i >= e {{ -> out }} out[i] <- step1(i, G[i]) -> updj(G, i + 1, e, out) }}
def step1(I i, I gi) {{ if i >= FROM {{ -> TH[i] - LR * gi }} -> TH[i] }}
def upd(I G, I i, I N, I out) {{ if i >= N {{ -> out }} -> upd(G, i + 128, N, updj(G, i, mn(i + 128, N), out)) }}
def mn(I a, I b) {{ if a < b {{ -> a }} -> b }}
I P <- {P}
I L <- {L}
I D <- {D}
I H <- {H}
I B <- {B}
I SC <- {SC}
I LR <- {LR}
I FROM <- {FROM}
I oE <- {oE}
I oPos <- {oPos}
I oWq <- {oWq}
I oWk <- {oWk}
I oWv <- {oWv}
I oWo <- {oWo}
I oW1 <- {oW1}
I ob1 <- {ob1}
I oU <- {oU}
I obu <- {obu}
I TH <- {TH}
I ZD <- {ZD}
I ZL <- {ZL}
I ZH <- {ZH}
I ZP <- {ZP}
I ZLD <- {ZLD}
I G0 <- {ZN}
'''
def program(M,th,batch,lr,emit='theta',train_from=0):
    off,N=layout(M)
    src=SRC.format(P=M['P'],L=M['L'],D=M['D'],H=M['H'],B=len(batch),SC=lit(M['S']),LR=lit(lr),FROM=train_from,**{'o'+k:off[k] for k in KEYS},TH=arr(th),
                   ZD=arr([0]*M['D']),ZL=arr([0]*M['L']),ZH=arr([0]*M['H']),ZP=arr([0]*M['P']),ZLD=arr([0]*(M['L']*M['D'])),ZN=arr([0]*N))
    g='G0'
    for n,(T,y) in enumerate(batch):
        src+=f'I T{n} <- {arr(T)}\n'+(f'I pc{n} <- pcorrect(T{n}, {y})\n' if PC else '')+f'I G{n+1} <- seq({g}, T{n}, {y})\n'; g=f'G{n+1}'
    if emit=='grad': src+=''.join(f'I g_{i} <- {g}[{i}]\n' for i in range(N))
    else: src+=f'I NEW <- upd({g}, 0, {N}, {g})\n'+''.join(f'I t_{i} <- NEW[{i}]\n' for i in range(N))
    return src
# ---------------- the mirror ----------------
def _ep(x,k,n): return 1.0 if k>=n else 1+x/k*_ep(x,k+1,n)
def _ex(x):
    k=0
    while not x>-0.5: x=x/2; k+=1
    y=_ep(x,1,18)
    for _ in range(k): y=y*y
    return y
def _softmax(s):
    m=s[0]
    for v in s[1:]:
        if v>m: m=v
    e=[_ex(v-m) for v in s]; z=0
    for v in e: z=z+v
    return [v/z for v in e]
def mirror(M,th,batch,lr,emit='theta',train_from=0):
    off,N=layout(M); P,L,D,H=M['P'],M['L'],M['D'],M['H']; SC=float(M['S']); B=len(batch); TH=th
    def dT(o,v,vo,n,acc):
        for k in range(n): acc=acc+TH[o+k]*v[vo+k]
        return acc
    def tT(o,g,c,rows,cols):
        acc=0
        for r in range(rows): acc=acc+TH[o+r*cols+c]*g[r]
        return acc
    def dv(a,ao,b,bo,n):
        acc=0
        for k in range(n): acc=acc+a[ao+k]*b[bo+k]
        return acc
    G=[0]*N; pcs=[]
    for T,y in batch:
        X=[TH[off['E']+T[i]*D+m]+TH[off['Pos']+i*D+m] for i in range(L) for m in range(D)]
        K=[dT(off['Wk']+r*D,X,i*D,D,0) for i in range(L) for r in range(D)]
        V=[dT(off['Wv']+r*D,X,i*D,D,0) for i in range(L) for r in range(D)]
        q=[dT(off['Wq']+r*D,X,(L-1)*D,D,0) for r in range(D)]
        a=_softmax([dv(q,0,K,i*D,D)*SC for i in range(L)])
        o=[0]*D
        for i in range(L):
            for m in range(D): o[m]=o[m]+a[i]*V[i*D+m]
        r=[X[(L-1)*D+m]+dT(off['Wo']+m*D,o,0,D,0) for m in range(D)]
        z=[dT(off['W1']+k*D,r,0,D,TH[off['b1']+k]) for k in range(H)]
        h=[v if v>0 else 0 for v in z]
        pr=_softmax([dT(off['U']+j*H,h,0,H,TH[off['bu']+j]) for j in range(P)]); pcs.append(pr[y])
        g=[(pr[j]-1)/B if j==y else pr[j]/B for j in range(P)]
        for j in range(P):
            for k in range(H): G[off['U']+j*H+k]=G[off['U']+j*H+k]+g[j]*h[k]
            G[off['bu']+j]=G[off['bu']+j]+g[j]
        gz=[tT(off['U'],g,k,P,H) if z[k]>0 else 0 for k in range(H)]
        for k in range(H):
            for m in range(D): G[off['W1']+k*D+m]=G[off['W1']+k*D+m]+gz[k]*r[m]
            G[off['b1']+k]=G[off['b1']+k]+gz[k]
        gr=[tT(off['W1'],gz,c,H,D) for c in range(D)]
        for i in range(D):
            for j in range(D): G[off['Wo']+i*D+j]=G[off['Wo']+i*D+j]+gr[i]*o[j]
        go=[tT(off['Wo'],gr,c,D,D) for c in range(D)]
        ga=[dv(go,0,V,i*D,D) for i in range(L)]
        gsum=dv(ga,0,a,0,L); gs=[a[i]*(ga[i]-gsum)*SC for i in range(L)]
        gq=[]
        for m in range(D):
            acc=0
            for i in range(L): acc=acc+gs[i]*K[i*D+m]
            gq.append(acc)
        for i in range(D):
            for j in range(D): G[off['Wq']+i*D+j]=G[off['Wq']+i*D+j]+gq[i]*X[(L-1)*D+j]
        for i in range(L):
            for m in range(D):
                for n in range(D):
                    G[off['Wk']+m*D+n]=G[off['Wk']+m*D+n]+gs[i]*q[m]*X[i*D+n]
                    G[off['Wv']+m*D+n]=G[off['Wv']+m*D+n]+a[i]*go[m]*X[i*D+n]
        gql=[tT(off['Wq'],gq,c,D,D) for c in range(D)]
        for i in range(L):
            for n in range(D):
                x=0
                for m in range(D): x=x+TH[off['Wk']+m*D+n]*(gs[i]*q[m])
                x2=0
                for m in range(D): x2=x2+TH[off['Wv']+m*D+n]*(a[i]*go[m])
                x=x+x2
                yv=x+(gql[n]+gr[n]) if i==L-1 else x
                G[off['E']+T[i]*D+n]=G[off['E']+T[i]*D+n]+yv
                G[off['Pos']+i*D+n]=G[off['Pos']+i*D+n]+yv
    if emit=='grad': return G,pcs
    return [TH[i]-lr*G[i] if i>=train_from else TH[i] for i in range(N)],pcs
