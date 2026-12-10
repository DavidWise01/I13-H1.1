"""driven v0: fine_run.py with the omega line of rhs patched to add AF * X[k] (AF = 0.45, meridional vorticity grows); fine_step.py full minmod Heun step (stage, psi, go unchanged) repeated for steps 2..5 at DT 0.0166 on the fine grid.
Step 2 starts from fine_step/stB.json X2 and fine_step/p2_inv.out (psi of X2). Usage: fine_run.py N A|B  (A: stage A + psi(X1); B: stage B + psi(X2)),
fine_run.py kb (marg at DT 0.02 from the final psi). Every program goes through launch.py; finished .out files are reused on rerun."""
import sys,json,os,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr,outs,rd; from launch import Ledger
M,NZ=15,64; MN=M*NZ; DT=0.0166
LG=Ledger('dv_ledger.json',118.0e6,1.0e6)
PRICE=json.load(open('price.json')) if os.path.exists('price.json') else {'stA':4.3e6,'stB':4.3e6,'fwd':1.5e6,'inv':2.2e6,'kb':0.35e6,'diag':1.0e6}
NNEG='def nneg(I N, I k, I c, I m) { if k >= MN { -> [c, m] } I v <- N[MN + k]  I cc2 <- c  if v < 0 { cc2 <- c + 1 } -> nneg(N, k + 1, cc2, mn(m, v)) }\n'
OLDW='O[k] <- (0 - ja(P, 0, X, 0, i, j) + ja(X, MN, GQ, 0, i, j)) / s + NU * e2w(X, i, j) / (s * s)'
def L(dt):
    s=wide.lib(M,NZ,0.01,dt,lim='minmod'); assert s.count(OLDW)==1
    return s.replace(OLDW,OLDW+' + AF * X[k]')+'I AF <- 0.45\n'+wide.SQ+NNEG
def go(stem,src,kind,dt=DT):
    f=f'{stem}.out'
    if os.path.exists(f) and 'RUN OK' in open(f).read():
        print('reused',f,flush=True); return dict(re.findall(r'^(\w+) = (\S+)$',open(f).read(),re.M))
    v,n=LG.launch(stem,L(dt)+src,PRICE[kind]); return v
def psi(Xs,tag):
    v=go(f'{tag}_fwd',f'I X <- {arr(Xs)}\nI D <- fwd(src(X, Z1, 0), Z2, CT, ST, 0, M * NH)\n'+outs('d','D',2*MN),'fwd'); D=rd(v,'d',2*MN)
    v=go(f'{tag}_inv',f'I D <- {arr(D)}\nI P <- inv(tri(D, Z2, Q, KT, 0), Z1, CT, ST, 0, MN)\n'+outs('p','P',MN),'inv'); return rd(v,'p',MN)
def stage(Xs,P,st,X=None,R1=None):
    src=f'I X <- {arr(Xs)}\nI P <- {arr(P)}\nI R <- rhs(X, P, gq(X, Z1, 0), Y, 0, MN)\n'
    if st.endswith('A'): src+='I N <- ax2(X, R, DT, Y, 0, MN)\nI SE <- esum(X, P, 0, 0, MN)\nI E <- PI * SE * H * H\n'
    else: src+=f'I X0 <- {arr(X)}\nI R1 <- {arr(R1)}\nI N <- ax2(ax2(X0, R1, DT / 2, Y, 0, MN), R, DT / 2, Y, 0, MN)\n'
    src+='I NG <- nneg(N, 0, 0, 1000000)\nI NNEG <- NG[0]\nI NMIN <- NG[1]\nI MARG <- marg(P, 0, 1000000)\n'
    src+=''.join(f'I r{q} <- R[{q}]\nI n{q} <- N[{q}]\n' for q in range(2*MN))
    v=go(f'st{st}',src,'st'+st[-1])
    return [float(v[f'r{q}']) for q in range(2*MN)],[float(v[f'n{q}']) for q in range(2*MN)],{k:v.get(k) for k in ('NNEG','NMIN','MARG','E')}
def start(n):
    if n==2: return json.load(open('../fine_step/stB.json'))['X2'], rd(dict(re.findall(r'^(\w+) = (\S+)$',open('../fine_step/p2_inv.out').read(),re.M)),'p',MN)
    d=json.load(open(f'step{n-1}.json')); return d['X2'],d['P2']
job=sys.argv[1]
if False:
    P=json.load(open('step5.json'))['P2']; v=go('kb_dt02',f'I P <- {arr(P)}\nI MARG <- marg(P, 0, 1000000)\n','kb',0.02); print('kb',v['MARG'])
else:
    n=int(job); part=sys.argv[2]
    if part=='A':
        X,P=start(n); R1,X1,dA=stage(X,P,f'{n}A'); print(n,'A',dA,flush=True); P1=psi(X1,f'p{n}_1')
        json.dump(dict(X=X,R1=R1,X1=X1,P1=P1),open(f'step{n}A.json','w'))
    else:
        d=json.load(open(f'step{n}A.json')); _,X2,dB=stage(d['X1'],d['P1'],f'{n}B',d['X'],d['R1']); print(n,'B',dB,flush=True)
        P2=psi(X2,f'p{n}_2'); json.dump(dict(X2=X2,P2=P2),open(f'step{n}.json','w'))
