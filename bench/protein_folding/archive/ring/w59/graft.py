# graft v0 (2026-12-10): put the 270's tail (beads 210-299) on each 269 family's core (beads 0-209), and the reverse.
# The donor fold is slid (wrap-around translation, all 512 slides) to the slide that best matches the receiver's core
# (fewest core beads in different cells). Reports: core beads still different, overlaps (two beads in one cell),
# whether bond 209-210 is a neighbour step, and the mirror's score when the hybrid is legal.
import sys,os,json,subprocess
sys.path.insert(0,os.getcwd()); sys.path.insert(0,'archive/ring/w49')
import numpy as np
from fams import ld
L=np.array([32,4,4]); CUT=210
def best_slide(A,B):   # slide B onto A, matching beads 0..CUT-1
    best=None
    for dx in range(32):
        for dy in range(4):
            for dz in range(4):
                C=(B+[dx,dy,dz])%L; n=int((C[:CUT]!=A[:CUT]).any(1).sum())
                if best is None or n<best[0]: best=(n,C)
    return best
def check(P,name):
    cells=[tuple(p) for p in P]; over=len(cells)-len(set(cells))
    d=np.abs(P[CUT-1]-P[CUT]); d=np.minimum(d,L-d); bond=int(d.sum())==1
    sc='-'
    if over==0 and bond:
        json.dump({'coords':P.tolist()},open('/tmp/graft.json','w'))
        sc=subprocess.run(['python3','book_mirror_v0p1.py','ring','/tmp/graft.json','32','4','4','300'],capture_output=True,text=True).stdout.strip()
        if sc.isdigit(): json.dump({'coords':P.tolist()},open(f'archive/ring/w59/graft_{name}.json','w'))
    return over,bond,sc
T=ld('archive/ring/best_ring32_270.json')
fam=json.load(open('archive/ring/families.json')); reps={}
for k,v in sorted(fam.items()):
    if v.startswith('269') and v not in reps: reps[v]=k
print('family  core-diff | 269 core + 270 tail: overlaps bond score | 270 core + 269 tail: overlaps bond score')
for f,k in sorted(reps.items()):
    A=ld(k); n,Ts=best_slide(A,T)
    H1=np.vstack([A[:CUT],Ts[CUT:]]); H2=np.vstack([Ts[:CUT],A[CUT:]])
    o1,b1,s1=check(H1,f+'_core269_tail270'); o2,b2,s2=check(H2,f+'_core270_tail269')
    print(f'{f:6} {n:5}     | {o1:4} {str(b1):5} {s1:>4}                | {o2:4} {str(b2):5} {s2:>4}')
