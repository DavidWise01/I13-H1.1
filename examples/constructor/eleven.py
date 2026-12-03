"""`string` 11m:  {1[2(3[4(5[[6](7[8((9)[10])])])])])}
Read the string, then build the ten-axis hypercube Q10 it numbers. Q10 is a torus too: five 4-rings (C4^5),
one ring per (-,+) pair of axes. Its spring matrix has exactly 11 distinct notes: a centre and 5 either side."""
import itertools, re, json, math, subprocess
import numpy as np
S="{1[2(3[4(5[[6](7[8((9)[10])])])])])}"
def parse(s):
    toks=re.findall(r'\d+|[\[\]\(\)\{\}]',s); st=[]; shells=[]; nums=[]; errors=[]
    close={']':'[',')':'(','}':'{'}
    for t in toks:
        if t in '[({': st.append(t); shells.append((t,len(st)))
        elif t in '])}':
            if st and st[-1]==close[t]: st.pop()
            else: errors.append((t,len(nums)))
        else: nums.append((int(t),len(st),''.join(st)))
    return dict(shells=shells,nums=nums,errors=errors,open=''.join(st))
def q(n):
    V=list(itertools.product((0,1),repeat=n)); idx={v:i for i,v in enumerate(V)}
    L=np.zeros((len(V),len(V)))
    for v in V:
        for k in range(n):
            u=list(v);u[k]^=1;L[idx[v],idx[tuple(u)]]=-1
    for i in range(len(V)): L[i,i]=n
    return V,L
I13='/home/claude/i13-h1.1/target/release/i13'
RINGS=r'''
// five 4-rings (C4), each with notes 0, 2, 2, 4.  Count how many ways the five notes add to each total 0..20.
def ways(I r, I total) {
    if r == 0 {
        if total == 0 { -> 1 }
        -> 0
    }
    if total < 0 { -> 0 }
    -> ways(r - 1, total) + 2 * ways(r - 1, total - 2) + ways(r - 1, total - 4)
}
I N0 <- ways(5, 0)
I N2 <- ways(5, 2)
I N4 <- ways(5, 4)
I N6 <- ways(5, 6)
I N8 <- ways(5, 8)
I N10 <- ways(5, 10)
I N12 <- ways(5, 12)
I N14 <- ways(5, 14)
I N16 <- ways(5, 16)
I N18 <- ways(5, 18)
I N20 <- ways(5, 20)
I CORNERS <- N0 + N2 + N4 + N6 + N8 + N10 + N12 + N14 + N16 + N18 + N20
def count_nonzero(I k) {
    if k > 20 { -> 0 }
    I c <- 0
    if ways(5, k) > 0 { c <- 1 }
    -> c + count_nonzero(k + 2)
}
I DISTINCT_NOTES <- count_nonzero(0)
def first_gap(I k) {
    if k > 20 { -> 0 }
    if ways(5, k) > 0 { -> k }
    -> first_gap(k + 2)
}
I GAP <- first_gap(2)
def peak(I k, I best, I at) {
    if k > 20 { -> at }
    if ways(5, k) > best { -> peak(k + 2, ways(5, k), k) }
    -> peak(k + 2, best, at)
}
I CENTRE <- peak(0, 0, 0)
I SYMMETRIC <- 0
if N0 == N20 { if N2 == N18 { if N4 == N16 { if N6 == N14 { if N8 == N12 { SYMMETRIC <- 1 } } } } }
'''
if __name__=='__main__':
    P=parse(S)
    print('numbers (value, depth, stack):'); [print('  ',x) for x in P['nums']]
    kinds=[k for k,_ in P['shells']]; print('shells',len(kinds),'brace',kinds.count('{'),'boxes [',kinds.count('['),'toroids (',kinds.count('('),'unmatched closers',P['errors'],'left open',repr(P['open']))
    V,L=q(10); ev=np.round(np.linalg.eigvalsh(L),8); vals,counts=np.unique(ev,return_counts=True)
    print('Q10 corners',len(V),'distinct notes',len(vals),list(zip(vals.astype(int).tolist(),counts.tolist())))
    print('binomial check',[math.comb(10,k) for k in range(11)])
    # Q10 == C4^5 : pair axes (0,1),(2,3)...; ring position of a pair (a,b) along the 4-cycle 00-01-11-10
    pos={(0,0):0,(0,1):1,(1,1):2,(1,0):3}
    grid=[tuple(pos[(v[2*i],v[2*i+1])] for i in range(5)) for v in V]
    E1=sorted((i,j) for i in range(len(V)) for j in range(i+1,len(V)) if L[i,j]==-1)
    E2=sorted((i,j) for i in range(len(V)) for j in range(i+1,len(V)) if sum(1 for a,b in zip(grid[i],grid[j]) if a!=b)==1 and all((a-b)%4 in (0,1,3) for a,b in zip(grid[i],grid[j])))
    print('Q10 edges',len(E1),'== C4^5 edges:',E1==E2)
    open('/tmp/rings.i13','w').write(RINGS); out=subprocess.run([I13,'run','/tmp/rings.i13'],capture_output=True,text=True).stdout
    R={k:int(float(v)) for k,v in re.findall(r'^([A-Z0-9_]+) = (-?[\d.]+)$',out,re.M)}; print('I-13:',R)
    # known-bads
    V9,L9=q(9); v9=np.unique(np.round(np.linalg.eigvalsh(L9),8)); print('KB nine axes: distinct notes',len(v9),'(no single centre)' if len(v9)%2==0 else '')
    Lb=L.copy(); i,j=E1[0]; k=[x for x in range(1024) if Lb[i,x]==0 and x!=i][0]
    Lb[i,j]=Lb[j,i]=0; Lb[j,j]-=1; Lb[i,k]=Lb[k,i]=-1; Lb[k,k]+=1
    print('KB one edge rewired: distinct notes',len(np.unique(np.round(np.linalg.eigvalsh(Lb),6))))
    json.dump(dict(parse=P,notes=list(zip(vals.astype(int).tolist(),counts.tolist())),i13=R),open('eleven.json','w'))
