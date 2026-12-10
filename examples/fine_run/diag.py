"""fine_run v0 diagnosis, one I-13 program: for the five states s0..s4 (start of step 2 = fine_step's step-1 end, then the end of steps
2..5) with their own psi, energy E_k = PI*H^2*esum and DIS_k = 2*PI*NU*H^2*dsm; per step n = 2..5 (k = n - 2): DE_PCT, viscous loss
VISC_PCT = 100*DT*(DIS_k + DIS_k+1)/2/E_k, residual NUM_PCT = DE_PCT + VISC_PCT (sign as fine_step diag3). No literal is hand-copied."""
import sys,json,re; sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr,rd; from launch import Ledger
LG=Ledger('fr_ledger.json',72.0e6,1.0e6); MN=960
S=[(json.load(open('../fine_step/stB.json'))['X2'],rd(dict(re.findall(r'^(\w+) = (\S+)$',open('../fine_step/p2_inv.out').read(),re.M)),'p',MN))]
for n in (2,3,4,5): d=json.load(open(f'step{n}.json')); S.append((d['X2'],d['P2']))
src=wide.lib(15,64,0.01,0.0166,lim='minmod')+wide.SQ
for k,(X,P) in enumerate(S):
    src+=f'I X{k} <- {arr(X)}\nI P{k} <- {arr(P)}\nI E{k} <- PI * H * H * esum(X{k}, P{k}, 0, 0, MN)\nI DIS{k} <- 2 * PI * NU * H * H * dsm(X{k}, 0, 0, MN)\n'
for k in range(4):
    n=k+2; src+=f'I DE_PCT_{n} <- 100 * (E{k+1} - E{k}) / E{k}\nI VISC_PCT_{n} <- 100 * DT * (DIS{k} + DIS{k+1}) / 2 / E{k}\nI NUM_PCT_{n} <- DE_PCT_{n} + VISC_PCT_{n}\n'
src+='I NUM_MAX_ABS <- 0\n'+''.join(f'I NUM_MAX_ABS <- mx(NUM_MAX_ABS, ab(NUM_PCT_{n}))\n' for n in (2,3,4,5))
v,n=LG.launch('diag',src,1.3e6); print({k:v[k] for k in v if re.match(r'(E\d|DE_|VISC_|NUM_)',k)})
