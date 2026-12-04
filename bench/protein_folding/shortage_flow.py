"""SHORTAGE FLOW v0 (2026-12-04): the sequence-only waste bound, made stronger by max flow (data side, cross-check for
shortage.i13). Binding sticky bead b offers f_b faces; each can touch one other-colour sticky bead j (|i-j| > 1), at most one
contact per pair (two cells share one face); bead j offers f_j faces. Max contacts <= max flow; waste >= ceiling - flow.
Ignores geometry, so it is a floor on waste, never a ceiling."""
from collections import deque
def faces(i,n): return 5 if i in (0,n-1) else 4
def bounds(S):
    n=len(S);c=[0,0]
    for i,s in enumerate(S):
        if s=='H': c[i%2]+=faces(i,n)
    b=0 if c[0]<=c[1] else 1
    B=[i for i in range(n) if S[i]=='H' and i%2==b];O=[j for j in range(n) if S[j]=='H' and j%2!=b]
    lb1=sum(max(0,faces(i,n)-sum(1 for j in O if abs(i-j)>1)) for i in B)
    # flow network: 0 source, 1..|B| binding, then |O| others, sink last
    N=2+len(B)+len(O);t=N-1;cap={};adj=[[] for _ in range(N)]
    def e(u,v,w): cap[(u,v)]=cap.get((u,v),0)+w;cap.setdefault((v,u),0);adj[u].append(v);adj[v].append(u)
    for a,i in enumerate(B):
        e(0,1+a,faces(i,n))
        for k,j in enumerate(O):
            if abs(i-j)>1: e(1+a,1+len(B)+k,1)
    for k,j in enumerate(O): e(1+len(B)+k,t,faces(j,n))
    flow=0
    while True:
        par={0:None};q=deque([0])
        while q and t not in par:
            u=q.popleft()
            for v in adj[u]:
                if v not in par and cap[(u,v)]>0: par[v]=u;q.append(v)
        if t not in par: break
        v=t;m=10**9
        while par[v] is not None: m=min(m,cap[(par[v],v)]);v=par[v]
        v=t
        while par[v] is not None: cap[(par[v],v)]-=m;cap[(v,par[v])]+=m;v=par[v]
        flow+=m
    return c[b],lb1,c[b]-flow
