# BOOK MIRROR v0.1 (2026-12-05): adds scheme 'ring' (any wrap-around box LX LY LZ, first N balls); every other scheme
# is passed to the frozen book_mirror.py. Counts unordered pairs, so a 2-wide side (where +1 and -1 meet) is not double-counted.
import sys,subprocess,json,seqhelp
if sys.argv[1]!='ring':
    print(subprocess.run(['python3','book_mirror.py']+sys.argv[1:],capture_output=True,text=True).stdout.strip()); sys.exit()
f=sys.argv[2]; L=list(map(int,sys.argv[3:6])); n=int(sys.argv[6])
S=seqhelp.chain(1201,300)[:n]; P=[tuple(p) for p in json.load(open(f))['coords'][:n]]; pos={p:i for i,p in enumerate(P)}
st=lambda a,b:sum(min((x-y)%l,(y-x)%l) for x,y,l in zip(a,b,L))
if len(pos)!=n or any(st(a,b)!=1 for a,b in zip(P,P[1:])) or any(not 0<=p[k]<L[k] for p in P for k in range(3)): print('ILLEGAL'); sys.exit()
pairs=set()
for i,p in enumerate(P):
    if S[i]!='H': continue
    for ax in range(3):
        for s in (1,-1):
            q=list(p); q[ax]=(q[ax]+s)%L[ax]; j=pos.get(tuple(q))
            if j is not None and S[j]=='H' and abs(i-j)>1: pairs.add((min(i,j),max(i,j)))
print(len(pairs))
