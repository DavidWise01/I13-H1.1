# regions v0 (2026-12-10): where a ring fold (32x4x4) gets its hugs. Per 30-bead block: hugs touching the block; block-by-block
# hug matrix; sticky beads with unused room (an empty neighbour cell, or a plain non-bonded neighbour).
# Usage: python3 regions.py FOLD.json [FOLD.json ...]  -> one JSON line per fold. Hugs are recounted here and must equal the mirror's score.
import sys,os,json,subprocess
sys.path.insert(0,os.getcwd()); import seqhelp
L=(32,4,4); S=seqhelp.chain(1201,300); H=[c=='H' for c in S]; B=30
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
for f in sys.argv[1:]:
    P=[tuple(p) for p in json.load(open(f))['coords'][:300]]; P=[(a%L[0],b%L[1],c%L[2]) for a,b,c in P]
    at={p:i for i,p in enumerate(P)}; hugs=[]; free=0; room=[]
    for i,p in enumerate(P):
        if not H[i]: continue
        r=0
        for d in D:
            q=tuple((p[k]+d[k])%L[k] for k in range(3)); j=at.get(q)
            if j is None: r+=1
            elif abs(j-i)>1 and H[j] and j>i: hugs.append((i,j))
            elif abs(j-i)>1 and not H[j]: r+=1
        if r: room.append(i); free+=r
    M=[[0]*10 for _ in range(10)]
    for i,j in hugs: a,b=sorted((i//B,j//B)); M[a][b]+=1
    mirror=int(subprocess.run(['python3','book_mirror_v0p1.py','ring',f,'32','4','4','300'],capture_output=True,text=True).stdout.strip())
    assert len(hugs)==mirror, f'{f}: recount {len(hugs)} != mirror {mirror}'
    per=[sum(M[min(a,b)][max(a,b)] for b in range(10)) for a in range(10)]
    print(json.dumps({'fold':f,'hugs':len(hugs),'per_block':per,'matrix':M,'sticky_with_room':len(room),'room_units':free}))
