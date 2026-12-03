"""In spaces:  { [ ( [ ( [ 6 x {} x 6 ] ( [ ( [ ])])])])]) }
Read it, build it, and let the brackets matter: a box [ ] is an open line of 4, a ring ( ) a closed loop of 4,
the core 6 x {} x 6 a 6-by-6 wrapped grid with the {} as its seam. The house language diagonalises each piece
on its own (Jacobi rotations); the whole is the sum of its pieces."""
import re, json, itertools, subprocess
import numpy as np
from constructor import laplacian, program, I13, JACOBI
S="{ [ ( [ ( [ 6 x {} x 6 ] ( [ ( [ ])])])])]) }"
def parse(s):
    toks=re.findall(r'\d+|x|[\[\]\(\)\{\}]',s); st=[]; opens=[]; bad=[]; atoms=[]
    close={']':'[',')':'(','}':'{'}
    for i,t in enumerate(toks):
        if t in '[({': st.append(t); opens.append((t,len(st)))
        elif t in '])}':
            if st and st[-1]==close[t]: st.pop()
            else: bad.append((i,t))
        else: atoms.append((t,len(st)))
    return dict(tokens=toks,opens=opens,unmatched=bad,atoms=atoms,left=''.join(st))
MIRROR=r'''
def has_partner(I M, I n, I v, I j) {
    if j >= n { -> 0 }
    if abs_i(M[j * n + j] - v) < 0.000001 { -> 1 }
    -> has_partner(M, n, v, j + 1)
}
def mirrored(I M, I n, I i, I span) {
    if i >= n { -> 1 }
    if has_partner(M, n, span - M[i * n + i], 0) == 0 { -> 0 }
    -> mirrored(M, n, i + 1, span)
}
I MIRROR <- mirrored(D, N, 0, LAMBDA_MAX)
'''
def path(n):
    L=np.zeros((n,n))
    for i in range(n-1): L[i,i+1]=L[i+1,i]=-1
    for i in range(n): L[i,i]=-L[i].sum()
    return L
def diag(Lp, claim, tag):
    open(f'/tmp/sp_{tag}.i13','w').write(program(Lp,claim)+MIRROR)
    out=subprocess.run([I13,'run',f'/tmp/sp_{tag}.i13'],capture_output=True,text=True).stdout
    return {k:float(v) for k,v in re.findall(r'^([A-Z_]+) = (-?[\d.e+-]+)$',out,re.M)}
if __name__=='__main__':
    P=parse(S); kinds=[k for k,_ in P['opens']]
    print('opens',len(kinds),'braces',kinds.count('{'),'boxes',kinds.count('['),'rings',kinds.count('('),'unmatched',P['unmatched'],'atoms',P['atoms'])
    pieces={'core 6x{}x6 (a 6 by 6 wrapped grid)':(laplacian([6,1,6]),1.0),'box [ ] = open line of 4':(path(4),2-2**0.5),'ring ( ) = loop of 4':(laplacian([4]),2.0),'ring of 6 (one side of the core)':(laplacian([6]),1.0)}
    res={}
    for i,(nm,(Lp,claim)) in enumerate(pieces.items()):
        if len(Lp)>20: r={'skipped':'36 cells: over the house language step ceiling; read from its two rings of 6'}
        else: r=diag(Lp,claim,i)
        ev=np.round(np.sort(np.linalg.eigvalsh(Lp)),9); res[nm]=dict(i13=r,numpy=ev.tolist()); print(nm,'| I-13',{k:round(v,6) for k,v in r.items() if k in ('GAP','LAMBDA_MAX','MIRROR','CLAIM_OK')} if 'skipped' not in r else r,'| numpy',np.unique(ev))
    # the whole: core (C6 x C6) x 5 boxes (P4) x 4 rings (C4); notes = all sums of one note per piece
    nb,nr=kinds.count('['),kinds.count('(')
    fac=[np.linalg.eigvalsh(laplacian([6]))]*2+[np.linalg.eigvalsh(path(4))]*nb+[np.linalg.eigvalsh(laplacian([4]))]*nr
    from collections import Counter
    tot=Counter({0.0:1})
    for f in fac:
        new=Counter()
        for a,c in tot.items():
            for b in f: new[round(a+b,7)]+=c
        tot=new
    vals=sorted(tot); cells=sum(tot.values()); top=vals[-1]
    mirror=all(round(top-v,7) in tot and tot[round(top-v,7)]==tot[v] for v in vals)
    print('whole: cells',cells,'distinct notes',len(vals),'gap',vals[1],'top',top,'mirror',mirror)
    # the same with every box made a ring (known-bad / contrast): mirror returns
    fac2=[np.linalg.eigvalsh(laplacian([6]))]*2+[np.linalg.eigvalsh(laplacian([4]))]*(nb+nr)
    t2=Counter({0.0:1})
    for f in fac2:
        new=Counter()
        for a,c in t2.items():
            for b in f: new[round(a+b,7)]+=c
        t2=new
    v2=sorted(t2); m2=all(round(v2[-1]-v,7) in t2 and t2[round(v2[-1]-v,7)]==t2[v] for v in v2)
    print('contrast, every box a ring: distinct',len(v2),'gap',v2[1],'mirror',m2)
    json.dump(dict(parse=P,pieces=res,whole=dict(cells=cells,distinct=len(vals),gap=vals[1],top=top,mirror=mirror),allrings=dict(distinct=len(v2),gap=v2[1],mirror=m2),notes=[[v,tot[v]] for v in vals]),open('spaces.json','w'))
