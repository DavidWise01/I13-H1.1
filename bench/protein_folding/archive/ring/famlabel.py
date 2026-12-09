# Family labels for ring folds (32x4x4). v0 2026-12-08; v0.1 2026-12-09: well 52's NEW 267 and 268 folds added to the reference; v0.2: well 53-54's NEW folds; v0.3: well 55's NEW 268; v0.4: well 56's NEW 268s (the 269s go in plateau269/ as before).
#   python3 famlabel.py build            -> writes archive/ring/families.json from every known fold at 267..270
#   python3 famlabel.py label FILE       -> prints "SCORE:FAMILY" (nearest known fold of the same score <= 50 beads),
#                                           "SCORE:NEW(nearest N)" or "SCORE:unmapped" when no fold of that score is known
import json,sys,glob,subprocess
sys.path.insert(0,'archive/ring/w49'); from fams import ld,dist
REF={267:['archive/ring/plateau267/*.json','archive/ring/plateau267/w52/*.json','archive/ring/plateau267/w54/*.json'],
     268:['archive/ring/plateau268/*.json','archive/ring/plateau268/w49/*.json','archive/ring/plateau268/w52/*.json','archive/ring/plateau268/w54/*.json','archive/ring/plateau268/w55/*.json','archive/ring/plateau268/w56/*.json','archive/ring/w49/c268_*/snaps/*.json'],
     269:['archive/ring/plateau269/*.json'],
     270:['archive/ring/plateau270/*.json','archive/ring/w51/c270_*/snaps/*.json']}
DB='archive/ring/families.json'
def score(f): return subprocess.run(['python3','book_mirror_v0p1.py','ring',f,'32','4','4','300'],capture_output=True,text=True).stdout.strip()
def build():
    out={}
    for s,pats in REF.items():
        fs=sorted(f for p in pats for f in glob.glob(p)); P=[ld(f) for f in fs]; n=len(fs); fam=list(range(n))
        def r(i):
            while fam[i]!=i: i=fam[i]
            return i
        for i in range(n):
            for j in range(i):
                if r(i)!=r(j) and dist(P[i],P[j])<=50: fam[r(i)]=r(j)
        roots=sorted(set(r(i) for i in range(n)),key=lambda k:fs[k])
        name={k:f'{s}-{chr(65+m)}' for m,k in enumerate(roots)}
        for i,f in enumerate(fs): out[f]=name[r(i)]
    json.dump(out,open(DB,'w'),indent=0); return out
def label(f):
    s=score(f)
    if not s.isdigit(): return s
    s=int(s); db=json.load(open(DB)); ref=[k for k,v in db.items() if v.startswith(f'{s}-')]
    if not ref: return f'{s}:unmapped'
    A=ld(f); best=min((dist(A,ld(k)),k) for k in ref)
    return f'{s}:{db[best[1]]}' if best[0]<=50 else f'{s}:NEW(nearest {best[0]})'
if __name__=='__main__':
    if sys.argv[1]=='build':
        db=build(); from collections import Counter; print(sorted(Counter(db.values()).items()))
    else: print(label(sys.argv[2]))
