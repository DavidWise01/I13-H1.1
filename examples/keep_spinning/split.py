import json,sys
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ; KAP=4.0
d=json.load(open('q_bk4f.json')); X0,Xs=d['X0'],d['X']
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base
P0=S.psi(X0); Ps=S.psi(Xs); vm=S.vm
IP='''def ip(I PA, I Y, I k, I acc) { if k >= MN { -> acc } I s <- sv((k - k % NZ) / NZ) -> ip(PA, Y, k + 1, acc + PA[k] * s * Y[k] + XA[MN + k] * Y[MN + k] / s) }
'''.replace('XA[MN + k]','X0[MN + k]')
def tend(L):
    S2=wide.Sim(M,NZ,0.01,0.04); S2.L=L
    v=S2.go(f'I X0 <- {wide.arr(X0)}\nI XS <- {wide.arr(Xs)}\nI P0 <- {wide.arr(P0)}\nI PS <- {wide.arr(Ps)}\n'+IP+
            'I R <- rhs(XS, PS, gq(XS, Z1, 0), Y, 0, MN)\nI NUM <- ip(P0, R, 0, 0)\nI DEN <- ip(P0, XS, 0, 0)\nI NRM <- ip(P0, X0, 0, 0)\n')
    return float(v['NUM']),float(v['DEN']),float(v['NRM']),S2.vm
Lflow=base.replace('I NU <- 0.01','I NU <- 0')
Lvisc=base.replace('def ja(I P, I p, I W, I w, I i, I j) {','def ja(I P, I p, I W, I w, I i, I j) { -> 0 }\ndef ja_unused(I P, I p, I W, I w, I i, I j) {')
Ltot=base
nf,den,nrm,a=tend(Lflow); nv,_,_,b=tend(Lvisc); nt,_,_,c=tend(Ltot); vm+=a+b+c
As=den/nrm; rflow=-nf/den; rfric=-nv/den; rtot=-nt/den; bal=KAP*(1/As-1)
h=d['h']; Dend=h[-1][2]; Eend=h[-1][1]
out=dict(A_s=As,call_A=4/4.43,r_fric=rfric,r_flow=rflow,r_sum=rfric+rflow,r_tot=rtot,balance=bal,mismatch=(rfric+rflow-bal)/bal,
         lin_check=(rtot-(rfric+rflow)),fric_energy_rate_half=Dend/(2*Eend),vm=vm+d['vm'])
print(json.dumps(out,indent=1)); json.dump(out,open('split.json','w'),indent=1)
