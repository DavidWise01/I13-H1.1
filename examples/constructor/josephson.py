"""Josephson read the same way as Mandelbrot and Julia, in I-13.
Overdamped junction (RSJ), dimensionless:  d phi/dt = idc + iac sin(t) - sin phi.   Drive period T = 2 pi.
Look once per period (stroboscopic map). Pinned to 0: phi starts at 0 (the Mandelbrot route); the second route
starts at phi = 2 (the Julia route). Find the cycle the map locks into (q periods, p turns of the phase = Shapiro
step p/q), carry the derivative round it:  lambda = exp( integral of -cos phi dt ) over the cycle.  gap = 1 - |lambda|."""
import math, re, subprocess, json, sys
I13='/home/claude/i13-h1.1/target/release/i13'
BODY=r'''
def tay(I x2, I term, I k, I acc) {
    if k > 17 { -> acc }
    I t <- 0 - term * x2 / ((k + 1) * (k + 2))
    -> tay(x2, t, k + 2, acc + t)
}
def red(I x) {
    if x > PI { -> red(x - 2 * PI) }
    if x < 0 - PI { -> red(x + 2 * PI) }
    -> x
}
def sin(I x) {
    I y <- red(x)
    if y > PI / 2 { y <- PI - y }
    if y < 0 - PI / 2 { y <- 0 - PI - y }
    -> tay(y * y, y, 1, y)
}
def cos(I x) { -> sin(x + PI / 2) }
def fp(I p, I d, I idc, I iac) { -> idc + iac * d - sin(p) }
def table(I a, I j, I n) {
    if j > n { -> a }
    a[j] <- sin(j * H / 2)
    -> table(a, j + 1, n)
}
// one RK4 step on (phi, s), s = integral of -cos phi
def rk(I st, I idc, I iac) {
    I p <- st[0]
    I j <- st[2]
    I d0 <- DRV[2 * j]
    I d1 <- DRV[2 * j + 1]
    I d2 <- DRV[2 * j + 2]
    I k1 <- fp(p, d0, idc, iac)
    I l1 <- 0 - cos(p)
    I k2 <- fp(p + H / 2 * k1, d1, idc, iac)
    I l2 <- 0 - cos(p + H / 2 * k1)
    I k3 <- fp(p + H / 2 * k2, d1, idc, iac)
    I l3 <- 0 - cos(p + H / 2 * k2)
    I k4 <- fp(p + H * k3, d2, idc, iac)
    I l4 <- 0 - cos(p + H * k3)
    -> [p + H / 6 * (k1 + 2 * k2 + 2 * k3 + k4), st[1] + H / 6 * (l1 + 2 * l2 + 2 * l3 + l4), j + 1, st[3]]
}
def steps(I st, I idc, I iac, I n) {
    if n == 0 { -> st }
    -> steps(rk(st, idc, iac), idc, iac, n - 1)
}
// one drive period, then fold the phase back into (-pi, pi], counting turns in st[3]
def fold(I st) {
    if st[0] > PI { -> fold([st[0] - 2 * PI, st[1], st[2], st[3] + 1]) }
    if st[0] <= 0 - PI { -> fold([st[0] + 2 * PI, st[1], st[2], st[3] - 1]) }
    -> st
}
def per(I st, I idc, I iac) {
    I e <- steps([st[0], st[1], 0, st[3]], idc, iac, NS)
    -> fold(e)
}
def many(I st, I idc, I iac, I n) {
    if n == 0 { -> st }
    -> many(per(st, idc, iac), idc, iac, n - 1)
}
// first q in 1..QMAX where the folded phase returns: returns [q, turns, s] or [0, 0, 0]
def lock(I p0, I st, I idc, I iac, I q) {
    if q > QMAX { -> [0, 0, 0] }
    I e <- per(st, idc, iac)
    I d <- e[0] - p0
    if d * d < 0.000000000001 { -> [q, e[3], e[1]] }
    -> lock(p0, e, idc, iac, q + 1)
}
def expo(I x) {
    // exp by halving to small argument then Taylor, then squaring back
    if x < 0 - 0.5 { I h <- expo(x / 2)
        -> h * h }
    if x > 0.5 { I h <- expo(x / 2)
        -> h * h }
    -> ex(x, 1, 1, 1)
}
def ex(I x, I term, I k, I acc) {
    if k > 20 { -> acc }
    I t <- term * x / k
    -> ex(x, t, k + 1, acc + t)
}
I PI <- 3.141592653589793
'''
def program(idc,iac,p0,claim_p=None):
    return BODY+"I ZERO <- ["+", ".join(["0"]*129)+"]\n"+f"""I NS <- 64
I H <- 2 * PI / NS
I QMAX <- 4
I DRV <- table(ZERO, 0, 2 * NS)
I A <- many(fold([{p0!r}, 0, 0, 0]), {idc!r}, {iac!r}, 20)
I L <- lock(A[0], [A[0], 0, 0, 0], {idc!r}, {iac!r}, 1)
I Q <- L[0]
I P <- L[1]
I LAM <- expo(L[2])
I GAP <- 1 - LAM
if Q == 0 {{ GAP <- 0 - 1 }}
I CLAIM_OK <- 0
if Q > 0 {{ if P == {claim_p if claim_p is not None else -999} {{ CLAIM_OK <- 1 }} }}
"""
def run(idc,iac,p0,claim_p=None,path='/tmp/josephson.i13'):
    open(path,'w').write(program(idc,iac,p0,claim_p)); r=subprocess.run([I13,'run',path],capture_output=True,text=True)
    if r.returncode: return dict(error=(r.stdout+r.stderr)[-600:])
    v={k:float(x) for k,x in re.findall(r'^([A-Z_]+) = (-?[\d.e+-]+)$',r.stdout,re.M)}
    return dict(Q=int(v['Q']),P=int(v['P']),LAM=v['LAM'],GAP=v['GAP'],CLAIM_OK=int(v['CLAIM_OK']))
if __name__=='__main__':
    print(run(0.5,0.0,0.0,0))
