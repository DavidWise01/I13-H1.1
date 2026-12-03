import numpy as np, json, sys
sys.path.insert(0,'/home/claude/thirds'); import rangetest as RT
ST=json.load(open('/home/claude/spoiler/stair.json')); g0=np.array(ST['grid'])
def bracket_ok(L,R,p,q): return (not RT.inside(L,p,q)) and (not RT.inside(R,p,q))
def measure(p,q,b,c,w):
    RT.S.B[0]=b
    if not RT.inside(c,p,q):
        xs=np.linspace(c-3*w,c+3*w,121); hit=[x for x in xs if RT.inside(x,p,q)]
        if not hit: return None
        c=hit[len(hit)//2]
    span=max(4*w,1e-4)
    while not bracket_ok(c-span,c+span,p,q): span*=2
    L=RT.edge(c,c-span,p,q); R=RT.edge(c,c+span,p,q)
    ok=RT.inside(L+1e-8,p,q) and RT.inside(R-1e-8,p,q) and not RT.inside(L-1e-7,p,q) and not RT.inside(R+1e-7,p,q)
    return dict(b=b,L=L,R=R,w=R-L,edge_check=bool(ok))
out={}
for p,q in [(1,2),(2,3),(3,5),(5,8)]:
    rho=np.array(ST['res']['0.075']['rho']); near=g0[np.abs(rho-p/q)<5e-4]
    if len(near)==0: print(p,q,'not on the b=0.075 staircase'); continue
    c=float(np.median(near)); w=float(near.max()-near.min()+2*(g0[1]-g0[0])); rows=[]
    for b in [0.075,0.0375,0.01875]:
        r=measure(p,q,b,c,w)
        if r is None: print(p,'/',q,'b',b,'lost',flush=True); break
        rows.append(r); c=(r['L']+r['R'])/2; w=r['w']; print(f'{p}/{q} b {b:.5f} [{r["L"]:.10f}, {r["R"]:.10f}] width {r["w"]:.5e} edges ok {r["edge_check"]}',flush=True)
    for k in range(len(rows)-1): rows[k]['ratio']=rows[k]['w']/rows[k+1]['w']
    out[f'{p}/{q}']=rows
json.dump(out,open('fibsteps.json','w'),indent=1)
# across the recursion at fixed b: width of F_k/F_(k+1) over width of the next
for b_i,b in enumerate([0.075,0.0375,0.01875]):
    ws=[out[k][b_i]['w'] for k in ('1/2','2/3','3/5','5/8') if k in out and len(out[k])>b_i]
    print('b',b,'successive Fibonacci width ratios',[round(ws[i]/ws[i+1],3) for i in range(len(ws)-1)])
