r"""Fresh pre-registered scan (PREDICTION2.md). Scan-B pressure. Near the wall the quad sampler now reads pressure
 between the last row and the wall value p(1) = (4 p_{M-1} - p_{M-2})/3 (the second-order Neumann ghost), instead of 0;
 the fresh grid reaches s up to 0.99, the first scan never past 0.85, so earlier results are untouched."""
import sys,json,itertools
import second,window,melted
melted.QQ=melted.QQ.replace('def gv2(I U, I o, I i, I j) { if i >= M { -> 0 } -> U[o + i * NZ + (j + NZ) % NZ] }',
 'def gv2(I U, I o, I i, I j) { if i >= M { if o == 3 * MN { -> (4 * U[o + (M - 1) * NZ + (j + NZ) % NZ] - U[o + (M - 2) * NZ + (j + NZ) % NZ]) / 3 } -> 0 } -> U[o + i * NZ + (j + NZ) % NZ] }')
assert 'o == 3 * MN' in melted.QQ
def W(t,s):
    R=-0.1+0.005*min(max(t-50,0),5); L=-0.15-0.01*(t-40)
    return t>=40 and s<=R+1e-9 and s>=L-1e-9
def I(t,s): return 28<=t<=32 and -0.08-1e-9<=s<=-0.02+1e-9
WT=[37.5+5*k for k in range(9)]; WS=[round(-0.3875+0.025*k,4) for k in range(17)]
IT=list(range(26,35)); IS=[round(-0.12+0.01*k,3) for k in range(15)]
if __name__=='__main__':
    part,nparts=int(sys.argv[1]),int(sys.argv[2])
    ns=json.load(open('/home/claude/i13-inference/examples/ring_wide/ns.json')); X=ns['X']; zc=ns['h'][-1][4]
    U4,res,fm,vm=window.build(X,2); out=dict(vm=vm,cells={})
    cells=[('W',t,s) for t in WT for s in WS]+[('I',t,s) for t in IT for s in IS]
    for g,t,s in cells[part::nparts]:
        q,v=second.read(U4,zc,t,s,n=24); out['vm']+=v
        p={k:q[k][0] for k in 'abcd'}; gp=sorted((abs(p[x]-p[y]),x+y) for x,y in itertools.combinations('abcd',2))
        out['cells'][f'{g}_{t}_{s}']=dict(p=p,closest=gp[0][1],margin=gp[1][0]-gp[0][0],holds=gp[0][1]=='ad')
    json.dump(out,open(f'fresh_{part}.json','w'),indent=1)
