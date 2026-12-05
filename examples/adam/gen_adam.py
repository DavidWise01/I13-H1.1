"""Adam inside I-13. One program per update: takes parameters, gradient, first and second moments and the step count;
 returns new parameters and moments. The square root is Newton's method after scaling into [1, 4) by powers of 4,
 eight iterations from 1.5, then scaled back by powers of 2: every operation exact except the Newton steps themselves.
 `adam_mirror` repeats it in pure Python in the same order."""
import numpy as np, sys
sys.path.insert(0,'/home/claude/infer'); from gen import lit, arr
from gen_train import KEYS
SRC='''// Adam, in I-13. B1 B2 LR EPS are literals; C1 = 1 - B1^t and C2 = 1 - B2^t are computed here.
def newton(I x, I y, I i) {{ if i >= 8 {{ -> y }} -> newton(x, (y + x / y) / 2, i + 1) }}
def scale(I y, I k) {{ if k == 0 {{ -> y }} if k > 0 {{ -> scale(y * 2, k - 1) }} -> scale(y / 2, k + 1) }}
def sq4(I x, I k) {{ if x < 1 {{ -> sq4(x * 4, k - 1) }} if x >= 4 {{ -> sq4(x / 4, k + 1) }} -> scale(newton(x, 1.5, 0), k) }}
def sqrtz(I x) {{ if x <= 0 {{ -> 0 }} -> sq4(x, 0) }}
def pw(I b, I t) {{ if t <= 0 {{ -> 1 }} -> b * pw(b, t - 1) }}
def mn(I a, I b) {{ if a < b {{ -> a }} -> b }}
def mupd(I Mm, I G, I i, I e, I out) {{ if i >= e {{ -> out }} out[i] <- B1 * Mm[i] + (1 - B1) * G[i] -> mupd(Mm, G, i + 1, e, out) }}
def vupd(I Vv, I G, I i, I e, I out) {{ if i >= e {{ -> out }} out[i] <- B2 * Vv[i] + (1 - B2) * (G[i] * G[i]) -> vupd(Vv, G, i + 1, e, out) }}
def pupd(I W, I Mm, I Vv, I i, I e, I out) {{ if i >= e {{ -> out }} out[i] <- W[i] - LR * (Mm[i] / C1) / (sqrtz(Vv[i] / C2) + EPS) -> pupd(W, Mm, Vv, i + 1, e, out) }}
def mall(I Mm, I G, I i, I n, I out) {{ if i >= n {{ -> out }} -> mall(Mm, G, i + 128, n, mupd(Mm, G, i, mn(i + 128, n), out)) }}
def vall(I Vv, I G, I i, I n, I out) {{ if i >= n {{ -> out }} -> vall(Vv, G, i + 128, n, vupd(Vv, G, i, mn(i + 128, n), out)) }}
def pall(I W, I Mm, I Vv, I i, I n, I out) {{ if i >= n {{ -> out }} -> pall(W, Mm, Vv, i + 128, n, pupd(W, Mm, Vv, i, mn(i + 128, n), out)) }}
I B1 <- {B1}
I B2 <- {B2}
I LR <- {LR}
I EPS <- {EPS}
I C1 <- 1 - pw(B1, {t})
I C2 <- 1 - pw(B2, {t})
'''
HP=dict(B1=0.9,B2=0.98,EPS=1e-8)
def program(th,G,m,v,t,lr,keys=KEYS):
    src=SRC.format(B1=lit(HP['B1']),B2=lit(HP['B2']),LR=lit(lr),EPS='0.00000001',t=t)
    for k in keys:
        n=len(th[k])
        src+=f'I W_{k} <- {arr(th[k])}\nI G_{k} <- {arr(G[k])}\nI M_{k} <- {arr(m[k])}\nI V_{k} <- {arr(v[k])}\n'
        src+=f'I M2_{k} <- mall(M_{k}, G_{k}, 0, {n}, M_{k})\nI V2_{k} <- vall(V_{k}, G_{k}, 0, {n}, V_{k})\nI W2_{k} <- pall(W_{k}, M2_{k}, V2_{k}, 0, {n}, W_{k})\n'
        src+=''.join(f'I p_{k}_{i} <- W2_{k}[{i}]\nI m_{k}_{i} <- M2_{k}[{i}]\nI v_{k}_{i} <- V2_{k}[{i}]\n' for i in range(n))
    return src
def _newton(x,y,i):
    while i<8: y=(y+x/y)/2; i+=1
    return y
def _sqrtz(x):
    if x<=0: return 0
    k=0
    while True:
        if x<1: x=x*4; k-=1
        elif x>=4: x=x/4; k+=1
        else: break
    y=_newton(x,1.5,0)
    while k!=0:
        if k>0: y=y*2; k-=1
        else: y=y/2; k+=1
    return y
def _pw(b,t):
    return 1 if t<=0 else b*_pw(b,t-1)
def adam_mirror(th,G,m,v,t,lr):
    B1,B2,EPS=HP['B1'],HP['B2'],HP['EPS']; C1=1-_pw(B1,t); C2=1-_pw(B2,t); out={}
    for k in KEYS:
        M2=[B1*a+(1-B1)*g for a,g in zip(m[k],G[k])]; V2=[B2*a+(1-B2)*(g*g) for a,g in zip(v[k],G[k])]
        W2=[w-lr*(a/C1)/(_sqrtz(b/C2)+EPS) for w,a,b in zip(th[k],M2,V2)]
        out[k]=(W2,M2,V2)
    return out
