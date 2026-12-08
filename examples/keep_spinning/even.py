r"""v0+26: the even pair as one ring on period 2: NZ = 16, coarse grid, K = 3 ring at z0 = 1.0, nu = 0.01, dt = 0.04, Heun, 20 steps, snapshots saved."""
import sys,json
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ
S=wide.Sim(M,NZ,0.01,0.04,False); S.L=S.L.replace('I H <- 0.0625','I H <- 0.125')
X=wide.rd(S.go(wide.INIT_RING(3)+wide.outs('x','X',2*MN)),'x',2*MN)
snaps=[X[:]]; E=[]; ZC=[]
for n in range(21):
    R1,X1,d=S.stage(X,'A'); E.append(d[0]); ZC.append(d[3])
    if n==20: break
    _,X=S.stage(X1,'B',X,R1); snaps.append(X[:])
    print('E',n,'%.15e'%d[0],'vm',S.vm,flush=True)
json.dump(dict(E=E,ZC=ZC,snaps=snaps,vm=S.vm),open('q_even.json','w'))
