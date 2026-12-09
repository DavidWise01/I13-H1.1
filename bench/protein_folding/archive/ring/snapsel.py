# snapsel v0 (2026-12-09): choose the snapshot a trip cools from.
#   python3 snapsel.py START SNAPDIR MODE [D]   MODE = last | best | away (best among snapshots >= D beads from START, D default 10)
# Prints: FILE SCORE DISTANCE NOTE. Ties go to the latest snapshot. 'away' falls back to 'best' (NOTE=fallback) if no snapshot is far enough.
import sys,glob,subprocess,re
sys.path.insert(0,'archive/ring/w49'); from fams import ld,dist
start,sd,mode=sys.argv[1:4]; D=int(sys.argv[4]) if len(sys.argv)>4 else 10
fs=sorted(glob.glob(sd+'/snap*.json'),key=lambda f:int(re.search(r'snap(\d+)',f).group(1)))
sc=lambda f:subprocess.run(['python3','book_mirror_v0p1.py','ring',f,'32','4','4','300'],capture_output=True,text=True).stdout.strip()
S={f:int(sc(f)) for f in fs}; A=ld(start); dd={f:dist(A,ld(f)) for f in fs}
def best(c): 
    b=None
    for f in c:
        if b is None or S[f]>=S[b]: b=f
    return b
note='ok'
if mode=='last': f=fs[-1]
elif mode=='best': f=best(fs)
else:
    far=[f for f in fs if dd[f]>=D]
    f=best(far) if far else best(fs); note='ok' if far else 'fallback'
print(f,S[f],dd[f],note)
