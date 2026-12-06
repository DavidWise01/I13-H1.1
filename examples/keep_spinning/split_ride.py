import json,sys
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ; KAP=4.0
d=json.load(open('q_ride.json')); T,Xs=d['TT'],d['X']
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base; PT=S.psi(T); Ps=S.psi(Xs); vm=S.vm
IP='def ip(I PA, I Y, I k, I acc) { if k >= MN { -> acc } I s <- sv((k - k % NZ) / NZ) -> ip(PA, Y, k + 1, acc + PA[k] * s * Y[k] + X0[MN + k] * Y[MN + k] / s) }\n'
def tend(L):
    S2=wide.Sim(M,NZ,0.01,0.04); S2.L=L
    v=S2.go(f'I X0 <- {wide.arr(T)}\nI XS <- {wide.arr(Xs)}\nI P0 <- {wide.arr(PT)}\nI PS <- {wide.arr(Ps)}\n'+IP+'I R <- rhs(XS, PS, gq(XS, Z1, 0), Y, 0, MN)\nI NUM <- ip(P0, R, 0, 0)\nI DEN <- ip(P0, XS, 0, 0)\nI NRM <- ip(P0, X0, 0, 0)\n')
    return float(v['NUM']),float(v['DEN']),float(v['NRM']),S2.vm
nf,den,nrm,a=tend(base.replace('I NU <- 0.01','I NU <- 0'))
nv,_,_,b=tend(base.replace('def ja(I P, I p, I W, I w, I i, I j) {','def ja(I P, I p, I W, I w, I i, I j) { -> 0 }\ndef ja_unused(I P, I p, I W, I w, I i, I j) {'))
vm+=a+b; As=den/nrm
out=dict(A_s=As,r_fric=-nv/den,r_flow=-nf/den,r_sum=-(nv+nf)/den,balance=KAP*(1/As-1),kept=d['h'][-1][1]/d['h'][0][1],dEdt_over_D=d['h'][-1][3]/d['h'][-1][2],zc=d['h'][-1][4],shift=d['shifts'][-1],vm=vm+d['vm'])
print(json.dumps(out,indent=1)); json.dump(out,open('split_ride.json','w'),indent=1)
