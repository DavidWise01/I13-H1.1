r"""v0+22: implicit midpoint on the coarse ring. Args: tag nu nsteps. Every stage runs in I-13 (wide.Sim);
the fixed-point loop and the convergence test are computed in I-13 too (ax2 and a max-abs reduction)."""
import sys,json
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ
tag=sys.argv[1]; nu=float(sys.argv[2]); NS=int(sys.argv[3])
S=wide.Sim(M,NZ,nu,0.04,False); S.L=S.L.replace('I H <- 0.0625','I H <- 0.125')
X=wide.rd(S.go(wide.INIT_RING(3)+wide.outs('x','X',2*MN)),'x',2*MN)
def mid_and_diff(Xn,Y):
    # in I-13: Xm = (Xn + Y)/2 and nothing else needed here; diff computed after the new Y
    v=S.go(f'I A <- {wide.arr(Xn)}\nI B <- {wide.arr(Y)}\nI XM <- ax2(A, B, 1, Y, 0, MN)\n'
           'def hf(I O, I k) { if k >= 2 * MN { -> O } O[k] <- O[k] / 2 -> hf(O, k + 1) }\nI H2 <- hf(XM, 0)\n'+wide.outs('m','H2',2*MN))
    return wide.rd(v,'m',2*MN)
def step_from(Xn,R):
    v=S.go(f'I A <- {wide.arr(Xn)}\nI R <- {wide.arr(R)}\nI N <- ax2(A, R, DT, Y, 0, MN)\n'+wide.outs('n','N',2*MN))
    return wide.rd(v,'n',2*MN)
def maxdiff(P,Q):
    v=S.go(f'I A <- {wide.arr(P)}\nI B <- {wide.arr(Q)}\ndef md(I k, I m) {{ if k >= 2 * MN {{ -> m }} I d <- A[k] - B[k]  if d < 0 {{ d <- 0 - d }} if d > m {{ -> md(k + 1, d) }} -> md(k + 1, m) }}\nI MD <- md(0, 0)\n')
    return float(v['MD'])
hist=[]
for n in range(NS+1):
    R0,Y,d=S.stage(X,'A'); hist.append(dict(n=n,E=d[0],DIS=d[1],POW=d[2]))
    if n==NS: break
    passes=1
    while passes<int(sys.argv[4]) if len(sys.argv)>4 else 10:
        Xm=mid_and_diff(X,Y); Rm,_=S.stage(Xm,'B',X,R0)  # mode B returns F(Xm) as R; N unused
        Yn=step_from(X,Rm); dd=maxdiff(Yn,Y); Y=Yn; passes+=1; hist[-1].setdefault("dYs",[]).append(dd)
        if dd<1e-12: break
    hist[-1]['passes']=passes; hist[-1]['last_dY']=dd
    X=Y
    print(tag,n,'E %.15e'%d[0],'passes',passes,'dY %.1e'%dd,'vm',S.vm,flush=True)
json.dump(dict(tag=tag,nu=nu,h=hist,vm=S.vm),open(f'q_mid_{tag}.json','w'))
