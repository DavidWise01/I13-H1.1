r"""Fourth pre-registered scan (PREDICTION4.md): rule W2 on a fresh offset grid, narrow-tube ring, scan-B pressure."""
import sys,json,itertools
import second,window,scan2
def L(t): return max(-0.2125-0.015*(t-45),-0.325)
KN=[(57.5,-0.0875),(62.5,-0.0625),(67.5,-0.0625),(72.5,-0.0375),(77.5,-0.0125)]
def R(t):
    if t<=57.5: return -0.0875
    for (t0,r0),(t1,r1) in zip(KN,KN[1:]):
        if t0<=t<=t1: return r0+(r1-r0)*(t-t0)/(t1-t0)
    return KN[-1][1]
def W2(t,s): return t>=40 and s>=L(t)-1e-9 and s<=R(t)+1e-9
TT=[38.75+2.5*k for k in range(16)]; SS=[round(-0.38125+0.025*k,5) for k in range(16)]
if __name__=='__main__':
    part,nparts=int(sys.argv[1]),int(sys.argv[2])
    ns=json.load(open('/home/claude/i13-inference/examples/ring_wide/ns.json')); X=ns['X']; zc=ns['h'][-1][4]
    U4,res,fm,vm=window.build(X,2); out=dict(vm=vm,cells={})
    for t,s in [(t,s) for t in TT for s in SS][part::nparts]:
        q,v=second.read(U4,zc,t,s,n=24); out['vm']+=v
        p={k:q[k][0] for k in 'abcd'}; g=sorted((abs(p[x]-p[y]),x+y) for x,y in itertools.combinations('abcd',2))
        out['cells'][f'{t}_{s}']=dict(p=p,closest=g[0][1],margin=g[1][0]-g[0][0],holds=g[0][1]=='ad')
    json.dump(out,open(f'w2_{part}.json','w'),indent=1)
