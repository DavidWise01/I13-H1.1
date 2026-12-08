# Score the cold-walk snapshots, count distinct folds (distance > 0 after best slide), link 270s at <=50 beads.
import glob,subprocess,sys
sys.path.insert(0,'archive/ring/w49'); from fams import ld,dist
fs=sorted(glob.glob('archive/ring/w51/c270_*/snaps/*.json'))+sorted(glob.glob('archive/ring/w51/c270_*/end.json'))
sc={f:subprocess.run(['python3','book_mirror_v0p1.py','ring',f,'32','4','4','300'],capture_output=True,text=True).stdout.strip() for f in fs}
for w in sorted(set(f.split('/')[3] for f in fs)): print(w,' '.join(sc[f] for f in fs if f.split('/')[3]==w))
known=sorted(glob.glob('archive/ring/plateau270/*.json'))
P=[ld(f) for f in known]; names=[f.split('/')[-1] for f in known]
snaps=[f for f in fs if 'snaps' in f]
distinct=[]
for f in snaps:
    A=ld(f)
    if all(dist(A,B)>0 for B in distinct+P): distinct.append(A)
print('snapshots',len(snaps),'distinct new folds (not equal to a known 270 or an earlier snapshot)',len(distinct))
h=[f for f in fs if sc[f]=='270']
far=0
for f in h:
    d=min(dist(ld(f),B) for B in P); far=max(far,d)
print('270 snapshots/ends',len(h),'farthest from nearest known 270:',far)
print('above 270:',[f for f in fs if sc[f].isdigit() and int(sc[f])>270])
