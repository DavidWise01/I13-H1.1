"""ns_review v0+4 step 1: psi at tape snapshot 0 with the solver's own Poisson routine (two programs, as wide.Sim.psi),
launched through machina/launch.py. Python copies the snapshot and the intermediate transform as literals."""
import sys,json
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
T=json.load(open('../keep_spinning/q_pair_L.json'))['snaps']; M,NZ=7,32; MN=M*NZ; NH=NZ//2+1
L=wide.lib(M,NZ,0.01,0.04).replace('I H <- 0.0625','I H <- 0.125')+wide.SQ
led=Ledger('outflow_ledger.json',2.0e6,0.4e6)
v,_=led.launch('psi0_a',L+f'I X <- {wide.arr(T[0])}\nI D <- fwd(src(X, Z1, 0), Z2, CT, ST, 0, M * NH)\n'+wide.outs('d','D',2*MN),600000)
D=wide.rd(v,'d',2*MN)
v,_=led.launch('psi0_b',L+f'I D <- {wide.arr(D)}\nI P <- inv(tri(D, Z2, Q, KT, 0), Z1, CT, ST, 0, MN)\n'+wide.outs('p','P',MN),600000)
json.dump(wide.rd(v,'p',MN),open('psi0.json','w'))
print('psi saved')
