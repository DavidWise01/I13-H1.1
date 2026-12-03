# BOOK MIRROR (v0, 2026-12-03): ledger_mirror.py's schemes plus 'plain' (sticky contacts) and 'cone'. Independent of I-13.
import sys,subprocess,json,seqhelp
sch=sys.argv[1]
if sch not in ('plain','cone'):
    print(subprocess.run(['python3','ledger_mirror.py']+sys.argv[1:],capture_output=True,text=True).stdout.strip()); sys.exit()
S=seqhelp.chain(1201,300); P=json.load(open(sys.argv[2]))['coords']; pos={tuple(p):i for i,p in enumerate(P)}
if len(pos)!=300 or any(sum(min((x-y)%8,(y-x)%8) for x,y in zip(a,b))!=1 for a,b in zip(P,P[1:])): print('ILLEGAL'); sys.exit()
t=0
if sch=='cone':
    hx=sys.argv[3]; code=[int(hx[k:k+2],16) for k in range(0,600,2)]; w=[int(x) for x in sys.argv[4].split(',')]; ph=sys.argv[5]
for i,p in enumerate(P):
    if S[i]!='H': continue
    for ax in range(3):
        q=list(p); q[ax]=(q[ax]+1)%8; j=pos.get(tuple(q))
        if j is None or S[j]!='H' or abs(i-j)<=1: continue
        if sch=='plain': t+=1; continue
        a,b=code[i],code[j]; bd=sum((((a>>(3-f))&1)&((b>>(7-f))&1))+(((b>>(3-f))&1)&((a>>(7-f))&1)) for f in range(4))  # v0: + binds tighter than &; caught by the book
        t+=bd*(w[0] if ax==2 else (w[1] if (int(ph[i])-int(ph[j]))%2==0 else w[2]))
print(t)
