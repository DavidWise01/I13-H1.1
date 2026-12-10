# tailbound v0 (2026-12-10): an upper bound on the score of any fold that keeps a given core (beads 0..CUT-1) and regrows the tail.
# The 32x4x4 wrap-around lattice is bipartite (all sides even), so a hug always joins an even-index bead to an odd-index bead
# (bead i always sits on cells of parity (i + shift) mod 2). Score = core-internal hugs (fixed) + tail-internal TI + cross X.
#   capacity of a tail sticky bead = 6 neighbour cells - bonded neighbours (2; the last bead 1) = 4 (or 5)
#   cross hugs X_e (even tail beads with core) <= F_e = free core faces on cells an even tail bead could take; same for odd
#   TI + X_e <= C_e (sum of even tail sticky capacities), TI + X_o <= C_o
# bound = core_internal + max over TI of [TI + min(F_e, C_e - TI) + min(F_o, C_o - TI)].  Loose by construction (it ignores
# that the tail must be one connected self-avoiding path); if it is above the record, it does not show the record is optimal.
import sys,os,json
sys.path.insert(0,os.getcwd()); import seqhelp
L=(32,4,4); S=seqhelp.chain(1201,300); H=[c=='H' for c in S]; N=300; CUT=int(sys.argv[2]) if len(sys.argv)>2 else 210
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
nb=lambda p:[tuple((p[k]+d[k])%L[k] for k in range(3)) for d in D]
P=[tuple(v%L[k] for k,v in enumerate(p)) for p in json.load(open(sys.argv[1]))['coords'][:N]]
par=lambda c:sum(c)%2; shift=(par(P[0])-0)%2              # cell parity of bead i = (i + shift) % 2
assert all(par(P[i])==(i+shift)%2 for i in range(N)), 'lattice not bipartite in this fold?'
core=set(P[:CUT]); at={p:i for i,p in enumerate(P[:CUT])}
CI=sum(1 for i in range(CUT) if H[i] for q in nb(P[i]) if q in at and at[q]>i+1 and H[at[q]])
F={0:0,1:0}   # free faces, keyed by the parity of the TAIL bead index that could sit in the free cell
for i in range(CUT):
    if not H[i]: continue
    for q in nb(P[i]):
        if q in core: continue
        F[(par(q)-shift)%2]+=1          # a tail bead j sitting in q has (j+shift)%2 == par(q)  ->  j parity = par(q)-shift
cap=lambda j:6-(1 if j==N-1 else 2)
C={0:sum(cap(j) for j in range(CUT,N) if H[j] and j%2==0),1:sum(cap(j) for j in range(CUT,N) if H[j] and j%2==1)}
best=max((t+min(F[0],C[0]-t)+min(F[1],C[1]-t),t) for t in range(0,min(C[0],C[1])+1))
# the actual split of the given fold, for comparison
at_all={p:i for i,p in enumerate(P)}
TI=sum(1 for i in range(CUT,N) if H[i] for q in nb(P[i]) if q in at_all and at_all[q]>i+1 and at_all[q]>=CUT and H[at_all[q]])
X=sum(1 for i in range(CUT,N) if H[i] for q in nb(P[i]) if q in at and at[q]<CUT and H[at[q]] and abs(at[q]-i)>1)
print(json.dumps({'fold':sys.argv[1],'cut':CUT,'core_internal':CI,'free_faces_by_tail_parity':F,'tail_capacity_by_parity':C,
  'this_fold':{'tail_internal':TI,'cross':X,'score':CI+TI+X},'bound':{'score':CI+best[0],'at_tail_internal':best[1]}}))
