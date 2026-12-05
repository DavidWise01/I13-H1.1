r"""Outer shell, {{ state ; mandel / JOSEPHSON \ julia }} at a real temperature. The lock law's junction with thermal noise:
   dphi/dt = i_dc + i_ac sin t - sin phi + xi(t),   <xi(t) xi(t')> = 2 gamma delta(t - t'),   gamma = k_B T / E_J,
 E_J = hbar I_c / (2e) the Josephson energy. Euler-Maruyama, 200 steps per drive period, written in I-13. Noise from a
 Park-Miller generator (s <- 16807 s mod 2^31 - 1, exact in f64) and a sum of 12 uniforms minus 6 (unit variance).
 Mirrored bit for bit in Python. Operating point: the centre of the 1/1 Shapiro step at i_ac = 1.2, b = 0 (i_dc = 1.30).
 Phase slips = (phi_end - phi_end at gamma 0, same run length) / 2 pi, over 100 periods (five I-13 programs of 20)."""
import subprocess,re,sys,math,json
sys.path.insert(0,'/home/claude/infer'); from gen import lit
sys.path.insert(0,'/home/claude/soa'); from gen_adam import _sqrtz
I13='/home/claude/i13-h1.1/target/release/i13'
import os
IAC,IDC,NS,PER=float(os.environ.get('IAC','1.2')),float(os.environ.get('IDC','1.30')),200,int(os.environ.get('PER','20'))
BB=float(os.environ.get('B','0'))
PI=3.141592653589793; TPI=2*PI; DT=TPI/NS
LIB='''
I PI <- 3.141592653589793
I TPI <- 2 * PI
def sin_h(I x2, I k, I n) { if k >= n { -> 1 } -> 1 - x2 / ((2 * k) * (2 * k + 1)) * sin_h(x2, k + 1, n) }
def red(I t) { I x <- t % TPI  if x > PI { -> x - TPI } if x < 0 - PI { -> x + TPI } -> x }
def sinr(I t) { I x <- red(t)  -> x * sin_h(x * x, 1, 24) }
def newton(I x, I y, I i) { if i >= 8 { -> y } -> newton(x, (y + x / y) / 2, i + 1) }
def scale(I y, I k) { if k == 0 { -> y } if k > 0 { -> scale(y * 2, k - 1) } -> scale(y / 2, k + 1) }
def sq4(I x, I k) { if x < 1 { -> sq4(x * 4, k - 1) } if x >= 4 { -> sq4(x / 4, k + 1) } -> scale(newton(x, 1.5, 0), k) }
def sqrtz(I x) { if x <= 0 { -> 0 } -> sq4(x, 0) }
def stab(I T, I j) { if j >= NS { -> T } T[j] <- sinr(j * DT) -> stab(T, j + 1) }
def g12(I W, I k) {
  if k >= 12 { W[2] <- W[2] - 6 -> W }
  W[1] <- (16807 * W[1]) % 2147483647
  W[2] <- W[2] + W[1] / 2147483647
  -> g12(W, k + 1)
}
def step(I W, I ST, I j) {
  I W2 <- W
  W2[2] <- 0
  I W3 <- g12(W2, 0)
  W3[0] <- W[0] + DT * (IDC + IAC * ST[j] - sinr(W[0]) - BB * sinr(2 * W[0])) + SQ * W3[2]
  -> W3
}
def per(I W, I ST, I j) { if j >= NS { -> W } -> per(step(W, ST, j), ST, j + 1) }
def run(I W, I ST, I p) { if p >= PER { -> W } -> run(per(W, ST, 0), ST, p + 1) }
'''
def program(gamma,W):
    head=f'I BB <- {lit(BB)}\nI NS <- {NS}\nI PER <- {PER}\nI DT <- TPI / NS\nI IDC <- {lit(IDC)}\nI IAC <- {lit(IAC)}\nI GAM <- {lit(gamma)}\n'
    body=f'I SQ <- sqrtz(2 * GAM * DT)\nI ST <- stab([{", ".join(["0"]*NS)}], 0)\nI R <- run([{lit(W[0])}, {lit(W[1])}, 0], ST, 0)\nI PH <- R[0]\nI SEED <- R[1]\n'
    src=LIB.split('def stab')[0]+head+'def stab'+LIB.split('def stab')[1]+body
    open(f'/tmp/claude-0/kel_{os.getpid()}.i13','w').write(src); r=subprocess.run([I13,'run',f'/tmp/claude-0/kel_{os.getpid()}.i13'],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-400:]+r.stderr[-400:])
    v=dict(re.findall(r'^(PH|SEED) = (\S+)$',r.stdout,re.M)); return [float(v['PH']),float(v['SEED'])],int(re.search(r'(\d+) step',r.stdout).group(1))
# ---- mirror, same order
def m_sin_h(x2,k,n): return 1 if k>=n else 1-x2/((2*k)*(2*k+1))*m_sin_h(x2,k+1,n)
def m_red(t):
    x=math.fmod(t,TPI)
    return x-TPI if x>PI else x+TPI if x<0-PI else x
def m_sinr(t): x=m_red(t); return x*m_sin_h(x*x,1,24)
def mirror(gamma,W):
    DTm=TPI/NS; SQ=_sqrtz(2*gamma*DTm); ST=[m_sinr(j*DTm) for j in range(NS)]; ph,s=W
    for p in range(PER):
        for j in range(NS):
            g=0
            for k in range(12): s=math.fmod(16807*s,2147483647); g=g+s/2147483647
            g=g-6; ph=ph+DTm*(IDC+IAC*ST[j]-m_sinr(ph)-BB*m_sinr(2*ph))+SQ*g
    return [ph,s]
if __name__=='__main__':
    GAMMAS=[float(g) for g in os.environ.get('GAMMAS','0,0.03,0.1,0.2,0.3,0.5,1.0').split(',')]; SEEDS=[int(x) for x in os.environ.get('SEEDS','11,23,37,41').split(',')]; out=[]; vm=0; ok=0; n=0
    for gm in GAMMAS:
        for sd in SEEDS:
            W=[0.0,float(sd)]
            for half in range(100//PER):
                W2,s=program(gm,W); vm+=s; M=mirror(gm,W); n+=1; ok+=(W2==M); W=W2
            out.append(dict(gamma=gm,seed=sd,phi=W[0])); print(f'gamma {gm:4}: seed {sd:2d}  phi_end {W[0]:.6f}',flush=True)
    ref={o['seed']:o['phi'] for o in out if o['gamma']==0}
    for o in out: o['slips']=(o['phi']-ref[o['seed']])/TPI
    summ={}
    for gm in GAMMAS:
        sl=[o['slips'] for o in out if o['gamma']==gm]; summ[gm]=dict(mean_abs=sum(abs(x) for x in sl)/len(sl),net=sum(sl)/len(sl))
        print(f'gamma {gm:4}: slips per 100 periods |mean| {summ[gm]["mean_abs"]:.3f}  net {summ[gm]["net"]:+.3f}')
    print('mirror bit-identical programs:',ok,'of',n,'| VM steps',vm)
    json.dump(dict(runs=out,summary=summ,mirror=[ok,n],vm=vm,idc=IDC,iac=IAC,steps_per_period=NS,periods=2*PER),open(os.environ.get('OUT','noise.json'),'w'),indent=1)
