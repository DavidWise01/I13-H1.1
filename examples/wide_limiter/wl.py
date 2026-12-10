"""wide_limiter v0 W2/W3: stage A of wide.Sim (the shared solver, now with lim) from q_pair_L snapshot 0, flag off and on;
R and N compared in I-13 with upwind_order's swC_stA.out / swM_stA.out. wide.run is routed through launch.py v0+2."""
import sys,json,re,itertools
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from launch import Ledger
LG=Ledger('wl_ledger.json',3.6e6,0.3e6); cnt=itertools.count()
PR=[215000,305000,1100000,60000]
def run(src):
    i=next(cnt); v,n=LG.launch(f'wl_{TAG}_{i}',src,PR[min(i%4,3)] if i<4 else 60000); return v,n
wide.run=run
T=json.load(open('../keep_spinning/q_pair_L.json'))['snaps']; MN=224
def ref(f):
    t=open(f).read(); g=lambda k:[float(re.search(rf'^{k}{q} = (\S+)$',t,re.M).group(1)) for q in range(2*MN)]; return g('r'),g('n')
res={}
for TAG,lim,f in (('off','central','../upwind_order/swC_stA.out'),('on','minmod','../upwind_order/swM_stA.out')):
    cnt=itertools.count()
    S=wide.Sim(7,32,0.01,0.04,lim=lim); S.L=S.L.replace('I H <- 0.0625','I H <- 0.125')
    R,N,d=S.stage(T[0],'A'); r0,n0=ref(f)
    v,_=LG.launch(f'wl_{TAG}_cmp',f'def ab(I x) {{ if x < 0 {{ -> 0 - x }} -> x }}\ndef dmx(I A, I B, I k, I n, I m) {{ if k >= n {{ -> m }} I e <- ab(A[k] - B[k]) if e > m {{ -> dmx(A, B, k + 1, n, e) }} -> dmx(A, B, k + 1, n, m) }}\nI R <- {wide.arr(R)}\nI R0 <- {wide.arr(r0)}\nI N <- {wide.arr(N)}\nI N0 <- {wide.arr(n0)}\nI DR <- dmx(R, R0, 0, {2*MN}, 0)\nI DN <- dmx(N, N0, 0, {2*MN}, 0)\n',40000)
    res[TAG]=dict(DR=v['DR'],DN=v['DN']); print(TAG,res[TAG],flush=True)
json.dump(res,open('wl.json','w'))
