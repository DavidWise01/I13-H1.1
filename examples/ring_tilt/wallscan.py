r"""The wall test (PREDICTION3.md): the same left-edge cells on issue 200's wide-tube swirling ring (31 x 64, wall at s = 2).
 Same pieces as scan2.py, with the solves split across programs to stay under the step ceiling."""
import sys,json,itertools
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
import second,window,melted,scan2
from gen import lit
M,NZ=31,64; MN=M*NZ
def z(n): return '['+','.join(['0']*n)+']'
def build(X):
    S=wide.Sim(M,NZ,0.01,0.02); P=S.psi(X)
    v=S.go(melted.QL+f'I P <- {wide.arr(P)}\nI G <- {wide.arr(X[MN:])}\nI U <- ufld(P, G, {z(3*MN)}, 0)\n'+''.join(f'I u{q} <- U[{q}]\n' for q in range(3*MN)))
    U=[float(v[f'u{q}']) for q in range(3*MN)]
    PL=window.PL2
    v=S.go(PL+f'I U <- {wide.arr(U)}\nI F <- psrc(U, Z1, 0)\nI D <- fwd(F, Z2, CT, ST, 0, M * NH)\n'+''.join(f'I d{q} <- D[{q}]\n' for q in range(2*MN))+''.join(f'I f{q} <- F[{q}]\n' for q in range(MN)))
    D=[float(v[f'd{q}']) for q in range(2*MN)]; F=[float(v[f'f{q}']) for q in range(MN)]
    v=S.go(PL+f'I D <- {wide.arr(D)}\nI PP <- inv(ptri(D, Z2, Q, KT, 0), Z1, CT, ST, 0, MN)\n'+''.join(f'I p{q} <- PP[{q}]\n' for q in range(MN)))
    Pp=[float(v[f'p{q}']) for q in range(MN)]
    v=S.go(PL+f'I PP <- {wide.arr(Pp)}\nI F <- {wide.arr(F)}\nI RES <- pres(PP, F, 0, 0, 0)\nI FM <- pres0(Z1, F, 0, 0, 0)\n')
    return U+Pp,float(v['RES']),float(v['FM']),S.vm
def read(U4,zc,deg,xo,n=24):
    S=wide.Sim(M,NZ,0.01,0.02); out={}
    for lab,(sx,sz) in melted.POS.items():
        v=S.go(melted.QL+f'I U <- {wide.arr(U4)}\nI RQ <- 0.6\nI XO <- {lit(xo)}\nI ZC <- {lit(zc)}\nI TH <- {lit(deg)} * PI / 180\nI CS <- cosr(TH)\nI SN <- sinr(TH)\n'+melted.QQ+second.QP
               +f'I A <- area(U, {sx}, {sz}, 0, 0, {n}, 0, 0, 0)\nI PM <- A[0] / A[2]\n')
        out[lab]=float(v['PM'])
    return out,S.vm
TT=[57.5,62.5,67.5,72.5,77.5]; SS=[-0.3875,-0.3625,-0.3375,-0.3125,-0.2875]
CTRL=[(45,-0.15),(57.5,-0.2375)]
if __name__=='__main__':
    part,nparts=int(sys.argv[1]),int(sys.argv[2])
    ws=json.load(open('/home/claude/i13-inference/examples/ring_wide/ws.json')); X=ws['X']; zc=ws['h'][-1][4]
    U4,res,fm,vm=build(X); out=dict(res=res,src=fm,vm=vm,zc=zc,cells={})
    cells=CTRL+[(t,s) for t in TT for s in SS]
    for t,s in cells[part::nparts]:
        p,v=read(U4,zc,t,s); out['vm']+=v; g=sorted((abs(p[x]-p[y]),x+y) for x,y in itertools.combinations('abcd',2))
        out['cells'][f'{t}_{s}']=dict(p=p,closest=g[0][1],margin=g[1][0]-g[0][0],holds=g[0][1]=='ad')
    json.dump(out,open(f'wall_{part}.json','w'),indent=1)
