r"""v0+27: two coaxial rings at z = 1.0 and 2.75 (P75); v0+23 original: two coaxial rings (or one) on the coarse radial grid with NZ = 32 (z-length 4), Heun, nu = 0.01, dt = 0.04.
Args: tag (P = pair, L = lone) nsteps. Saves the state after every step; ring centres and radii are computed afterwards in I-13."""
import sys,json
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,32; MN=M*NZ
tag=sys.argv[1]; NS=int(sys.argv[2])
S=wide.Sim(M,NZ,0.01,0.04,False); S.L=S.L.replace('I H <- 0.0625','I H <- 0.125')
init=wide.INIT_RING(3).replace('def ir(I X, I k) {','def ir(I X, I k, I zz) {').replace('I zp <- ((k % NZ) * H - Z0) / RA','I zp <- ((k % NZ) * H - zz) / RA')
init=init.replace('if r >= 1 { X[k] <- 0  X[MN + k] <- 0 -> ir(X, k + 1) }','if r >= 1 { -> ir(X, k + 1, zz) }')
init=init.replace('X[k] <- (KK * KK * p + C * sp * sp) / sp / RA / sv(i)  X[MN + k] <- RA * KK * p -> ir(X, k + 1) }','X[k] <- X[k] + (KK * KK * p + C * sp * sp) / sp / RA / sv(i)  X[MN + k] <- X[MN + k] + RA * KK * p -> ir(X, k + 1, zz) }')
init=init.replace('I X <- ir(Y, 0)', 'I X <- ir(ir(Y, 0, 1.0), 0, 2.75)' if tag.startswith('P') else 'I X <- ir(Y, 0, 1.0)')
assert 'ir(X, k + 1)' not in init.replace('ir(X, k + 1, zz)','')
X=wide.rd(S.go(init+wide.outs('x','X',2*MN)),'x',2*MN)
snaps=[X[:]]; E=[]
for n in range(NS+1):
    R1,X1,d=S.stage(X,'A'); E.append(d[0])
    if n==NS: break
    _,X=S.stage(X1,'B',X,R1); snaps.append(X[:])
    print(tag,n,'E %.6f'%d[0],'vm',S.vm,flush=True)
json.dump(dict(tag=tag,NS=NS,E=E,snaps=snaps,vm=S.vm),open(f'q_pair_{tag}.json','w'))
