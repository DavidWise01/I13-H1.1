"""casimir v1: inviscid ghost-row leak of circulation on the lone-ring tape (keep_spinning q_pair_L.json), against the
viscous axis and wall face terms of circulation/budget.i13. Snapshots 0,5,10,15,20; psi from wide.py's own solve.
Python only moves text; every number below is computed in I-13 and kept as .out next to its .i13."""
import sys,json,re,subprocess
sys.path.insert(0,'../ring_wide'); import wide
M,NZ=7,32; MN=M*NZ
def keep(stem,src):
    open(stem+'.i13','w').write(src); r=subprocess.run([wide.I13,'run',stem+'.i13'],capture_output=True,text=True)
    open(stem+'.out','w').write(r.stdout)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-900:])
    v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); v['_steps']=int(re.search(r'(\d+) step',r.stdout).group(1)); return v
T=json.load(open('../keep_spinning/q_pair_L.json'))
PROG='''
// circulation rate pieces at one snapshot. Gamma = sum s*eta over cells (circulation thread units).
// L_IN: inviscid rate over the interior, sum(-J(psi,eta) + J(G,G/s^2)) with Arakawa J;
// L_AX, L_WL: the same expression on the ghost rows i = -1 and i = M (prediction: L_IN = L_AX + L_WL)
def rowj(I P, I X, I GQ, I i, I j, I acc) { if j >= NZ { -> acc } -> rowj(P, X, GQ, i, j + 1, acc - ja(P, 0, X, 0, i, j) + ja(X, MN, GQ, 0, i, j)) }
def rows(I P, I X, I GQ, I i, I ie, I acc) { if i >= ie { -> acc } -> rows(P, X, GQ, i + 1, ie, acc + rowj(P, X, GQ, i, 0, 0)) }
def rsum(I X, I i, I j, I acc) { if j >= NZ { -> acc } -> rsum(X, i, j + 1, acc + X[i * NZ + j]) }
I GQ <- gq(X, Z1, 0)
I L_IN <- rows(P, X, GQ, 0, M, 0)
I L_AX <- 0 - rows(P, X, GQ, -1, 0, 0)
I L_WL <- 0 - rows(P, X, GQ, M, M + 1, 0)
I L_CLOSE <- L_IN - L_AX - L_WL
I NUV <- 0.01
I V_AX <- 0 - 2 * NUV / H * rsum(X, 0, 0, 0)
I V_WL <- 0 - NUV / (H * H) * (7 * H) * (7 * H) / (7.5 * H) * rsum(X, M - 1, 0, 0)
I V_AX2 <- 0 - 2 * (2 * NUV) / H * rsum(X, 0, 0, 0)
'''
out={}; vm=0
for n in (0,5,10,15,20):
    X=T['snaps'][n]
    S=wide.Sim(M,NZ,0.01,0.04); S.L=S.L.replace('I H <- 0.0625','I H <- 0.125')
    P=S.psi(X); vm+=S.vm
    v=keep(f'leak_{n:02d}',S.L+f'I X <- {wide.arr(X)}\nI P <- {wide.arr(P)}\n'+PROG); vm+=v['_steps']
    out[n]={k:float(v[k]) for k in ('L_IN','L_AX','L_WL','L_CLOSE','V_AX','V_WL','V_AX2')}; out[n]['vm_sum']=v['_steps']; out[n]['vm_psi']=S.vm
    print(n,out[n],'total',vm,flush=True)
json.dump(dict(snaps=out,vm=vm),open('wake_leak.json','w'),indent=1)
