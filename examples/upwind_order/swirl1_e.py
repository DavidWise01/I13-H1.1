"""upwind_order v0+8 F5: the energy-like sum E of the state after the minmod step (psi solve + esum, in I-13), compared in I-13
with central's E after its step, which is q_pair_L's stored E[1] (the stage-A diagnostic of snapshot 1)."""
import sys,json
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr,outs,rd,lit; from launch import Ledger
M,NZ=7,32; MN=M*NZ
L=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
LG=Ledger('swirl1_ledger.json',7.5e6,0.5e6)
XN=json.load(open('swirl1_M.json'))['XN']; E1=json.load(open('../keep_spinning/q_pair_L.json'))['E'][1]
v,_=LG.launch('swE_fwd',L+f'I X <- {arr(XN)}\nI D <- fwd(src(X, Z1, 0), Z2, CT, ST, 0, M * NH)\n'+outs('d','D',2*MN),215000); D=rd(v,'d',2*MN)
v,_=LG.launch('swE_inv',L+f'I D <- {arr(D)}\nI P <- inv(tri(D, Z2, Q, KT, 0), Z1, CT, ST, 0, MN)\n'+outs('p','P',MN),305000); P=rd(v,'p',MN)
v,_=LG.launch('swE_e',L+f'I X <- {arr(XN)}\nI P <- {arr(P)}\nI SE <- esum(X, P, 0, 0, MN)\nI EM <- PI * SE * H * H\nI EC <- {lit(E1)}\nI REL <- (EM - EC) / EC\n',60000)
print({k:v[k] for k in ('EM','EC','REL')})
