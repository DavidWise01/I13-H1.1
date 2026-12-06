import json,sys
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16
d=json.load(open('q_free.json')); h=d['h']; X0,X=d['X0'],d['X']
S=wide.Sim(M,NZ,0.01,0.04); S.L=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
P0=S.psi(X0); P1=S.psi(X)
E=[r[1] for r in h]; D=[r[2] for r in h]
src=f'''I X0 <- {wide.arr(X0)}
I X1 <- {wide.arr(X)}
I P0 <- {wide.arr(P0)}
I P1 <- {wide.arr(P1)}
def ip(I PA, I XB, I XA, I k, I acc) {{ if k >= MN {{ -> acc }} I s <- sv((k - k % NZ) / NZ) -> ip(PA, XB, XA, k + 1, acc + PA[k] * s * XB[k] + XA[MN + k] * XB[MN + k] / s) }}
I AOV <- ip(P1, X0, X1, 0, 0) / ip(P0, X0, X0, 0, 0)
I AOV_SYM <- ip(P0, X1, X0, 0, 0) / ip(P0, X0, X0, 0, 0)
def eh(I x, I k, I t, I s) {{ if k > 30 {{ -> s }} I t2 <- t * x / k -> eh(x, k + 1, t2, s + t2) }}
def ex(I x) {{ if x < 0 {{ -> 1 / ex(0 - x) }} if x > 1 {{ I q <- ex(x / 2) -> q * q }} -> eh(x, 1, 1, 1) }}
def lr(I y, I k, I t, I s) {{ if k > 60 {{ -> s }} -> lr(y, k + 2, t * y * y, s + t / k) }}
def ln(I x) {{ if x > 2 {{ -> ln(x / 2) + 0.6931471805599453 }} if x < 1 {{ -> ln(x * 2) - 0.6931471805599453 }} I y <- (x - 1) / (x + 1) -> 2 * lr(y, 1, y, 0) }}
I RATE_INIT <- {D[0]!r} / {E[0]!r}
I RATE_MEAN <- ln({E[0]!r} / {E[-1]!r}) / 1.6
I RATE_LATE <- ln({E[30]!r} / {E[-1]!r}) / 0.4
I RATE_END <- {D[-1]!r} / {E[-1]!r}
I A_RATE <- 0 - ln(AOV) / 1.6
I CALL_B <- ex(0 - 1.6 * 0.43)
I ENERGY_KEPT <- {E[-1]!r} / {E[0]!r}
'''
v=S.go(src); out={k:float(v[k]) for k in ('AOV','AOV_SYM','RATE_INIT','RATE_MEAN','RATE_LATE','RATE_END','A_RATE','CALL_B','ENERGY_KEPT')}
out['zc_end']=h[-1][4]; out['vm']=S.vm+d['vm']; print(out); json.dump(out,open('lawconst.json','w'),indent=1)
