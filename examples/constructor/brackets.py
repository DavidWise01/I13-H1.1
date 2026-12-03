"""The primitive hung on every bracket of the string  {1[2(3[4(5[[6](7[8((9)[10])])])])])}
odd label n = ( ring of n beads  -> sits on the 1/n bulb: its notes are |1 - lam^k|^2, k = 0..n-1, lam = root multiplier
even label n = [ box (path) of n -> sits on the 1/(2n) bulb, read on the upper half only (k = 0..n-1): the mirror fold
brace 1      = the cusp c = 1/4, lam = 1, order 1: one bead, note 0
Two independent reads per bracket, both in I-13:
  DYN  = period of z^2+c at the bulb CENTRE (dynamics, the Mandelbrot route)
  ORD  = order of the root multiplier lam = 1 - sqrt(1-4c) at the bulb ROOT (algebra, no iteration)
They must agree. Notes come from lam's powers; TRACE must equal 2 x edges of the ring/path."""
import cmath, math, re, subprocess, json, sys, itertools
import numpy as np
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(1,'/home/claude/primitive'); from primitive import BODY, card
I13='/home/claude/i13-h1.1/target/release/i13'
EXTRA=r'''
def csqrt(I a, I b) {
    I r <- sqrt(a * a + b * b)
    I re <- sqrt((r + a) / 2)
    I im <- sqrt((r - a) / 2)
    if b < 0 { im <- 0 - im }
    -> [re, im]
}
def rootlam(I cx, I cy) {
    I s <- csqrt(1 - 4 * cx, 0 - 4 * cy)
    -> [1 - s[0], 0 - s[1]]
}
def cpow(I a, I b, I k, I pr, I pi) {
    if k == 0 { -> [pr, pi] }
    -> cpow(a, b, k - 1, pr * a - pi * b, pr * b + pi * a)
}
def order(I a, I b, I k) {
    if k > 48 { -> 0 }
    I p <- cpow(a, b, k, 1, 0)
    I dx <- p[0] - 1
    if dx * dx + p[1] * p[1] < 0.000000000001 { -> k }
    -> order(a, b, k + 1)
}
def note(I a, I b, I k) {
    I p <- cpow(a, b, k, 1, 0)
    I dx <- 1 - p[0]
    -> dx * dx + p[1] * p[1]
}
def trace(I a, I b, I k, I m) {
    if k >= m { -> 0 }
    -> note(a, b, k) + trace(a, b, k + 1, m)
}
def lownz(I a, I b, I k, I m, I best) {
    if k >= m { -> best }
    I v <- note(a, b, k)
    if v > 0.000000001 { if v < best { best <- v } }
    -> lownz(a, b, k + 1, m, best)
}
def topn(I a, I b, I k, I m, I best) {
    if k >= m { -> best }
    I v <- note(a, b, k)
    if v > best { best <- v }
    -> topn(a, b, k + 1, m, best)
}
'''
def centre(p,q):
    """Newton on f_c^q(0)=0 from the root pushed outward by the bulb-radius estimate."""
    lam=cmath.exp(2j*math.pi*p/q); cr=card(lam)
    if q==1: return 0j, cr
    nrm=lam*(1-lam)/2; nrm/=abs(nrm); c=cr+nrm*math.sin(math.pi*p/q)/q**2
    for _ in range(200):
        z=0j; dz=0j
        for _ in range(q): dz=2*z*dz+1; z=z*z+c
        step=z/dz; c-=step
        if abs(step)<1e-15: break
    return c, cr
# brackets of the string, in order
STR='{1[2(3[4(5[[6](7[8((9)[10])])])])])}'
BR=[(1,'{')]+[(n,'[' if n%2==0 else '(') for n in range(2,11)]
def spec(kind,n):   # which bulb, how many notes read
    if kind=='{': return 1,1,0        # q, notes read, edges (one bead, no edge)
    if kind=='(': return n,n,n        # ring C_n
    return 2*n,n,n-1                  # box P_n: bulb 1/(2n), upper half, n-1 edges
def program(items,nreal=None):
    nreal=nreal or len(items)
    out=[BODY,EXTRA]
    for i,(cc,cr,m,claim) in enumerate(items):
        out.append(f"""I LD{i} <- lam({cc.real!r}, {cc.imag!r}, 0.0, 0.0)
I DYN{i} <- LD{i}[2]
I RL{i} <- rootlam({cr.real!r}, {cr.imag!r})
I ORD{i} <- order(RL{i}[0], RL{i}[1], 1)
I AGREE{i} <- 0
if DYN{i} == ORD{i} {{ if DYN{i} > 0 {{ AGREE{i} <- 1 }} }}
I CLAIM_OK{i} <- 0
if ORD{i} == {claim} {{ if AGREE{i} == 1 {{ CLAIM_OK{i} <- 1 }} }}
I TRACE{i} <- trace(RL{i}[0], RL{i}[1], 0, {m})
I LOW{i} <- lownz(RL{i}[0], RL{i}[1], 0, {m}, 99)
I TOP{i} <- topn(RL{i}[0], RL{i}[1], 0, {m}, 0)
""" + ''.join(f"I N{i}_{k} <- note(RL{i}[0], RL{i}[1], {k})\n" for k in range(m)))
    # the whole: sum rule. gap = smallest nonzero note of any factor, top = sum of tops
    out.append("I GAP <- " + ''.join(f"min2(LOW{i}, " for i in range(nreal-1)) + f"LOW{nreal-1}" + ')'*(nreal-1) + "\n")
    out.append("I TOPALL <- " + ' + '.join(f"TOP{i}" for i in range(nreal)) + "\n")
    out.insert(2,"def min2(I a, I b) {\n    if a < b { -> a }\n    -> b\n}\n")
    return '\n'.join(out)
def run(items,path,nreal=None):
    open(path,'w').write(program(items,nreal)); p=subprocess.run([I13,'run',path],capture_output=True,text=True)
    if p.returncode: raise SystemExit((p.stdout+p.stderr)[-2000:])
    return {k:float(x) for k,x in re.findall(r'^([A-Z_]+[\d_]*) = (-?[\d.e+-]+)$',p.stdout,re.M)}
def lap(kind,n):
    if kind=='{': return np.zeros(1)
    A=np.zeros((n,n))
    for i in range(n-1): A[i,i+1]=A[i+1,i]=1
    if kind=='(' and n>2: A[0,-1]=A[-1,0]=1
    return np.sort(np.linalg.eigvalsh(np.diag(A.sum(1))-A))
if __name__=='__main__':
    items=[];meta=[]
    for n,kind in BR:
        q,m,e=spec(kind,n); cc,cr=centre(1,q); items.append((cc,cr,m,q)); meta.append(dict(label=n,kind=kind,q=q,notes_read=m,edges=e,centre=[cc.real,cc.imag],root=[cr.real,cr.imag]))
    # known-bads
    KB=[('KB1 ring 3 put at c=0.3 (outside the set)',complex(0.3,0),card(cmath.exp(2j*math.pi/3)),3,3),
        ('KB2 ring 3 claimed as period 4',centre(1,3)[0],centre(1,3)[1],3,4),
        ('KB3 box 4 read on the FULL circle of bulb 1/8',centre(1,8)[0],centre(1,8)[1],8,8)]
    v=run(items+[(c,r,m,cl) for _,c,r,m,cl in KB],'/home/claude/brackets/brackets.i13',len(items))
    R=dict(string=STR,brackets=[],kb=[])
    ok_all=True
    for i,md in enumerate(meta):
        notes=np.array(sorted(v[f'N{i}_{k}'] for k in range(md['notes_read']))); truth=lap(md['kind'],md['label'])
        err=float(np.max(np.abs(notes-truth))); tr_ok=abs(v[f'TRACE{i}']-2*md['edges'])<1e-9
        row=dict(md,DYN=int(v[f'DYN{i}']),ORD=int(v[f'ORD{i}']),AGREE=int(v[f'AGREE{i}']),CLAIM_OK=int(v[f'CLAIM_OK{i}']),trace=v[f'TRACE{i}'],trace_ok=tr_ok,low=v[f'LOW{i}'],top=v[f'TOP{i}'],notes=notes.tolist(),err_vs_laplacian=err)
        ok_all&= row['AGREE']==1 and row['CLAIM_OK']==1 and tr_ok and err<1e-9
        R['brackets'].append(row)
        print(f"{md['kind']}{md['label']:>2}  bulb 1/{md['q']:<2} centre {cc.real if False else md['centre'][0]:+.6f}{md['centre'][1]:+.6f}i  DYN {row['DYN']:>2}  ORD {row['ORD']:>2}  agree {row['AGREE']}  trace {row['trace']:.6f} (2x{md['edges']})  low {row['low']:.6f}  vs-Laplacian {err:.1e}")
    for j,(name,c,r,m,cl) in enumerate(KB):
        i=len(meta)+j; notes=sorted(v[f'N{i}_{k}'] for k in range(m))
        row=dict(name=name,DYN=int(v[f'DYN{i}']),ORD=int(v[f'ORD{i}']),AGREE=int(v[f'AGREE{i}']),CLAIM_OK=int(v[f'CLAIM_OK{i}']),trace=v[f'TRACE{i}'])
        if j==2: row.update(count=len(notes),path_P4_count=4,path_P4_trace=6.0,caught=(abs(row['trace']-6)>1e-6 or len(notes)!=4))
        if j==0: row['caught']=row['AGREE']==0
        if j==1: row['caught']=row['CLAIM_OK']==0
        R['kb'].append(row); print(name,row)
    R['GAP_i13']=v['GAP']; R['TOP_i13']=v['TOPALL']
    # whole object in Python: distinct notes of the product (sum rule)
    S={0.0}
    for b in R['brackets']:
        S={round(s+t,9) for s in S for t in set(np.round(b['notes'],9))}
    allv=sorted(S); cells=math.prod(b['notes_read'] for b in R['brackets'])
    top=max(allv); mirror=all(round(top-x,9) in S for x in allv)
    R['whole']=dict(cells=cells,distinct=len(allv),gap=allv[1],top=top,mirror=mirror)
    print('whole:',R['whole'],' I-13 GAP',v['GAP'],' TOP',v['TOPALL'],' ok_all',ok_all)
    R['ok_all']=ok_all; R['kb_all_caught']=all(k['caught'] for k in R['kb']); R['top_match']=abs(v['TOPALL']-R['whole']['top'])<1e-6; R['gap_match']=abs(v['GAP']-R['whole']['gap'])<1e-8
    R['whole']={k:(float(x) if not isinstance(x,bool) and not isinstance(x,int) else x) for k,x in R['whole'].items()}
    print('kb caught',R['kb_all_caught'],'top match',R['top_match'],'gap match',R['gap_match'])
    json.dump(R,open('brackets.json','w'),indent=1,default=lambda o: o.item() if hasattr(o,'item') else str(o))
