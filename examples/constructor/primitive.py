"""The primitive:  {brace[{[(jacobi via mandel/julia)]} box(torroid)]}
(jacobi via mandel/julia): iterate z -> z^2 + c. Pinned to 0 (the Mandelbrot route) or from any start in the basin
(the Julia route), the orbit settles on a cycle. The map's derivative (its Jacobian, 2z) multiplied round that
cycle is the multiplier lambda; the gap is 1 - |lambda|. Both routes must give the same lambda.
box(torroid): the c-box [-2, 0.5] x [-1.25, 1.25], and the ring of multipliers |lambda| = 1 round the main cardioid,
c = lambda/2 - lambda^2/4. A ring of q beads has notes |1 - e^(2 pi i p/q)|^2: the same roots of unity
where the p/q bulbs sit on that ring."""
import cmath, math, re, subprocess, json
import os
I13=os.environ.get('I13_BIN',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../target/release/i13'))
BODY=r'''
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
// one chunk of the orbit: returns [x, y] after n steps of z <- z^2 + c, or [9999, 9999] once it escapes
def run(I x, I y, I cx, I cy, I n) {
    if n == 0 { -> [x, y] }
    if x * x + y * y > 16 { -> [9999, 9999] }
    -> run(x * x - y * y + cx, 2 * x * y + cy, cx, cy, n - 1)
}
def burn(I z, I cx, I cy, I chunks) {
    if chunks == 0 { -> z }
    -> burn(run(z[0], z[1], cx, cy, 500), cx, cy, chunks - 1)
}
// first k in 1..24 with |z_k - z_0| < tol: the period
def period(I x0, I y0, I x, I y, I cx, I cy, I k) {
    if k > 24 { -> 0 }
    I nx <- x * x - y * y + cx
    I ny <- 2 * x * y + cy
    I dx <- nx - x0
    I dy <- ny - y0
    if dx * dx + dy * dy < 0.0000000001 { -> k }
    -> period(x0, y0, nx, ny, cx, cy, k + 1)
}
// multiplier: product of the Jacobian 2z round the cycle, as a complex number [re, im]
def mult(I x, I y, I cx, I cy, I k, I mr, I mi) {
    if k == 0 { -> [mr, mi] }
    I jr <- 2 * x
    I ji <- 2 * y
    -> mult(x * x - y * y + cx, 2 * x * y + cy, cx, cy, k - 1, mr * jr - mi * ji, mr * ji + mi * jr)
}
def lam(I cx, I cy, I sx, I sy) {
    I z <- burn([sx, sy], cx, cy, 8)
    if z[0] > 9000 { -> [0, 0, 0 - 1] }
    I p <- period(z[0], z[1], z[0], z[1], cx, cy, 1)
    if p == 0 { -> [0, 0, 0] }
    I m <- mult(z[0], z[1], cx, cy, p, 1, 0)
    -> [m[0], m[1], p]
}
'''
def program(cases):
    lines=[BODY]
    for i,(cx,cy,sx,sy) in enumerate(cases):
        lines.append(f"I L{i} <- lam({cx!r}, {cy!r}, {sx!r}, {sy!r})\nI RE{i} <- L{i}[0]\nI IM{i} <- L{i}[1]\nI P{i} <- L{i}[2]\nI ABS{i} <- sqrt(RE{i} * RE{i} + IM{i} * IM{i})\nI GAP{i} <- 1 - ABS{i}\nif P{i} <= 0 {{ GAP{i} <- 0 - 1 }}\n")
    return '\n'.join(lines)
def run(cases,path='/tmp/prim.i13'):
    open(path,'w').write(program(cases)); p=subprocess.run([I13,'run',path],capture_output=True,text=True)
    if p.returncode: raise SystemExit(p.stdout+p.stderr)
    v={k:float(x) for k,x in re.findall(r'^([A-Z]+\d+) = (-?[\d.e+-]+)$',p.stdout,re.M)}
    return [dict(re=v[f'RE{i}'],im=v[f'IM{i}'],p=int(v[f'P{i}']),abs=v[f'ABS{i}'],gap=v[f'GAP{i}']) for i in range(len(cases))]
def card(l): return l/2-l*l/4
if __name__=='__main__':
    out={}
    # 1. planted multipliers on the main cardioid: pick lambda, build c, ask both routes to recover lambda
    planted=[0.9*cmath.exp(2j*math.pi/3),0.5j,-0.8,0.3+0.6j,0.95*cmath.exp(2j*math.pi*0.37)]
    cases=[]
    for l in planted:
        c=card(l); fixed=(1-cmath.sqrt(1-4*c))/2           # attracting fixed point
        cases+= [(c.real,c.imag,0.0,0.0),(c.real,c.imag,(fixed+0.05).real,(fixed+0.05).imag)]
    # 2. named points
    named=[('centre c=0',0,0),('c=-1 (period 2 centre)',-1,0),('c=-1.3 (past the period-2 bulb, which ends at -1.25)',-1.3,0),('c=-0.122+0.745i (period 3 bulb)',-0.122,0.745),('c=-1.755 (period 3 window)',-1.755,0),('KB c=0.5 (outside: escapes)',0.5,0),('KB c=-0.75 (root of the 1/2 bulb: true gap 0)',-0.75,0)]
    cases+= [(cx,cy,0.0,0.0) for _,cx,cy in named]
    R=run(cases)
    print('planted multiplier recovered by both routes (Mandelbrot from 0, Julia from beside the fixed point):')
    rec=[]
    for k,l in enumerate(planted):
        a,b=R[2*k],R[2*k+1]; m=complex(a['re'],a['im']); j=complex(b['re'],b['im'])
        rec.append(dict(planted=[l.real,l.imag],mandel=[m.real,m.imag],julia=[j.real,j.imag],err=max(abs(m-l),abs(j-l)),gap=a['gap']))
        print(f'  lambda={l:.4f}  mandel={m:.6f}  julia={j:.6f}  err={max(abs(m-l),abs(j-l)):.1e}  gap={a["gap"]:.4f}  period {a["p"]}')
    out['planted']=rec
    print('named points:'); nm=[]
    for (name,cx,cy),r in zip(named,R[2*len(planted):]):
        print(f'  {name}: period {r["p"]}  |lambda| {r["abs"]:.6f}  gap {r["gap"]:.6f}' + ('  (ESCAPED: no cycle, no gap)' if r['p']<0 else '')); nm.append(dict(name=name,c=[cx,cy],**r))
    out['named']=nm
    # 3. the torus: ring notes vs bulb roots on the multiplier circle
    tor=[]
    print('ring of q beads  vs  p/q bulb root on the multiplier circle:')
    for q in (2,3,4,5,6,7):
        for p in range(1,q):
            if math.gcd(p,q)!=1: continue
            l=cmath.exp(2j*math.pi*p/q); c=card(l); note=2-2*math.cos(2*math.pi*p/q)
            tor.append(dict(p=p,q=q,c=[c.real,c.imag],note=note,dist2=abs(1-l)**2)); print(f'  {p}/{q}: root c={c:.4f}  ring note {note:.6f}  |1-lambda|^2 {abs(1-l)**2:.6f}')
    out['torus']=tor
    json.dump(out,open('primitive.json','w'),indent=1)
