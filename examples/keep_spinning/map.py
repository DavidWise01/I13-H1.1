r"""v0+8: where the flow eats the ring. Per-cell contributions to r_flow and r_fric (same projection as split.py),
 steady strength-4 state, coarse grid 7 x 16. Control: each map must sum to the v0+6 totals."""
import json,sys
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ
d=json.load(open('q_bk4f.json')); X0,Xs=d['X0'],d['X']; ref=json.load(open('split.json'))
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base; P0=S.psi(X0); Ps=S.psi(Xs); vm=S.vm
def cellmap(L):
    S2=wide.Sim(M,NZ,0.01,0.04); S2.L=L
    src=(f'I X0 <- {wide.arr(X0)}\nI XS <- {wide.arr(Xs)}\nI P0 <- {wide.arr(P0)}\nI PS <- {wide.arr(Ps)}\n'
         'def ip(I PA, I Y, I k, I acc) { if k >= MN { -> acc } I s <- sv((k - k % NZ) / NZ) -> ip(PA, Y, k + 1, acc + PA[k] * s * Y[k] + X0[MN + k] * Y[MN + k] / s) }\n'
         'I R <- rhs(XS, PS, gq(XS, Z1, 0), Y, 0, MN)\nI DEN <- ip(P0, XS, 0, 0)\n'
         'def cm(I O, I k) { if k >= MN { -> O } I s <- sv((k - k % NZ) / NZ)  O[k] <- 0 - (P0[k] * s * R[k] + X0[MN + k] * R[MN + k] / s) / DEN -> cm(O, k + 1) }\n'
         f'I C <- cm({wide.arr([0]*MN)}, 0)\n'+''.join(f'I c{k} <- C[{k}]\n' for k in range(MN)))
    v=S2.go(src); return [float(v[f'c{k}']) for k in range(MN)],S2.vm
flow,a=cellmap(base.replace('I NU <- 0.01','I NU <- 0'))
fric,b=cellmap(base.replace('def ja(I P, I p, I W, I w, I i, I j) {','def ja(I P, I p, I W, I w, I i, I j) { -> 0 }\ndef ja_unused(I P, I p, I W, I w, I i, I j) {'))
vm+=a+b
zc=d['h'][-1][4]
def part(m,cond): return sum(m[k] for k in range(MN) if cond(k//NZ,k%NZ))
light=lambda i,j: (j*0.125)>=zc-0.0 and (j*0.125)<zc+1.0 or (j*0.125)<zc-1.0
out=dict(flow=flow,fric=fric,sum_flow=sum(flow),sum_fric=sum(fric),ref_flow=ref['r_flow'],ref_fric=ref['r_fric'],zc=zc,
  flow_light=part(flow,lambda i,j: zc<=j*0.125<zc+1 or j*0.125<zc-1),flow_dark=part(flow,lambda i,j: not (zc<=j*0.125<zc+1 or j*0.125<zc-1)),
  flow_inner=part(flow,lambda i,j:i<=2),flow_outer=part(flow,lambda i,j:i>=3),
  fric_light=part(fric,lambda i,j: zc<=j*0.125<zc+1 or j*0.125<zc-1),fric_inner=part(fric,lambda i,j:i<=2),
  flow_max=max(flow),flow_min=min(flow),argmax=[(flow.index(max(flow)))//NZ,(flow.index(max(flow)))%NZ],argmin=[(flow.index(min(flow)))//NZ,(flow.index(min(flow)))%NZ],vm=vm)
json.dump(out,open('map.json','w'),indent=1)
print({k:v for k,v in out.items() if k not in ('flow','fric')})
for i in range(M): print(f's={(i+1)/8:.3f}',' '.join(f'{flow[i*NZ+j]*100:+5.1f}' for j in range(NZ)))
