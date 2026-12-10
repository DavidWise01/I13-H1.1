# Make a known-bad for tail-only tools: dent the 270 twice in the tail (beads 210-299) by re-threading two separate
# 2-bead windows into worse legal positions. The tail-only polisher must then find a gain; the core-only one must not.
import sys,os,json,itertools,subprocess
sys.path.insert(0,os.getcwd()); import seqhelp
L=(32,4,4); S=seqhelp.chain(1201,300); H=[c=='H' for c in S]
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
nb=lambda p:[tuple((p[k]+d[k])%L[k] for k in range(3)) for d in D]
P=[tuple(v%L[k] for k,v in enumerate(p)) for p in json.load(open('archive/ring/best_ring32_270.json'))['coords'][:300]]
def hugs(P):
    at={p:i for i,p in enumerate(P)}; n=0
    for i,p in enumerate(P):
        if H[i]:
            for q in nb(p):
                j=at.get(q)
                if j is not None and j>i+1 and H[j]: n+=1
    return n
base=hugs(P); done=[]
for i in range(215,295):
    if any(abs(i-j)<8 for j in done): continue
    occ=set(P)-{P[i],P[i+1]}; best=None
    for a in nb(P[i-1]):
        if a in occ: continue
        for b in nb(a):
            if b in occ or b==a or P[i+2] not in nb(b): continue
            Q=P[:]; Q[i]=a; Q[i+1]=b
            if (a,b)==(P[i],P[i+1]): continue
            d=hugs(Q)-base if not done else hugs(Q)-hugs(P)
            if d<0 and (best is None or d>best[0]): best=(d,Q)
    if best: P=best[1]; done.append(i)
    if len(done)==2: break
json.dump({'coords':[list(p) for p in P]},open('archive/ring/known_bad/r270_tail_dent.json','w'))
sc=subprocess.run(['python3','book_mirror_v0p1.py','ring','archive/ring/known_bad/r270_tail_dent.json','32','4','4','300'],capture_output=True,text=True).stdout.strip()
print('dented windows at beads',done,'| score',sc,'(was',base,')')
