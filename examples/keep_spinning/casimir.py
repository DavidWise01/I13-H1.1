r"""v0+20: the free ring (no push), saving the state every step, then Kelvin/Casimir invariants computed in the house language.
Args: tag nu [bad]. Coarse grid, 60 steps (t = 2.4), swirling ring start K = 3."""
import sys,json,math
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ
tag=sys.argv[1]; nu=float(sys.argv[2]); bad=len(sys.argv)>3
S=wide.Sim(M,NZ,nu,0.04,bad); S.L=S.L.replace('I H <- 0.0625','I H <- 0.125')
X=wide.rd(S.go(wide.INIT_RING(3)+wide.outs('x','X',2*MN)),'x',2*MN)
snaps=[X[:]]; hist=[]
for n in range(61):
    R1,X1,d=S.stage(X,'A'); hist.append((n,)+d)
    if n==60: break
    _,X=S.stage(X1,'B',X,R1); snaps.append(X[:])
G=[x for sn in snaps for x in sn[MN:]]; ETA=[x for sn in snaps for x in sn[:MN]]
NSN=len(snaps)
prog=f'''I G <- {wide.arr(G)}
I ET <- {wide.arr(ETA)}
I NSN <- {NSN}
def sm(I n, I k, I p, I acc) {{ if k >= MN {{ -> acc }} I s <- sv((k - k % NZ) / NZ)  I g <- G[n * MN + k]  I w <- 2 * PI * s * H * H
  I v <- g  if p > 1.5 {{ v <- g * g }} if p > 2.5 {{ v <- g * g * g * g }} if p > 3.5 {{ v <- ET[n * MN + k] * s * H * H }} -> sm(n, k + 1, p, acc + w * v) }}
def gam(I n, I k, I acc) {{ if k >= MN {{ -> acc }} I s <- sv((k - k % NZ) / NZ) -> gam(n, k + 1, acc + ET[n * MN + k] * s * H * H) }}
def all(I O, I n) {{ if n >= NSN {{ -> O }} O[4 * n] <- sm(n, 0, 1, 0)  O[4 * n + 1] <- sm(n, 0, 2, 0)  O[4 * n + 2] <- sm(n, 0, 3, 0)  O[4 * n + 3] <- gam(n, 0, 0) -> all(O, n + 1) }}
I INV <- all({wide.arr([0]*(4*NSN))}, 0)
'''+wide.outs('iv','INV',4*NSN)
v=S.go(prog)
inv=wide.rd(v,'iv',4*NSN)
C1=inv[0::4];C2=inv[1::4];C4=inv[2::4];GAM=inv[3::4]
E=[h[1] for h in hist]; ZC=[h[4] for h in hist]
rel=lambda a:max(abs(x-a[0]) for x in a)/abs(a[0])
out=dict(tag=tag,nu=nu,bad=bad,C1=C1,C2=C2,C4=C4,GAM=GAM,E=E,ZC=ZC,
  drift=dict(C1=rel(C1),C2=rel(C2),C4=rel(C4),E=rel(E[:len(E)])),vm=S.vm)
json.dump(out,open(f'q_cas_{tag}.json','w'))
print(tag,'drift',{k:'%.3e'%v for k,v in out['drift'].items()},'Gamma %.4f -> %.4f'%(GAM[0],GAM[-1]),'zc',' '.join('%.3f'%ZC[i] for i in range(0,61,10)),'vm',S.vm,flush=True)
