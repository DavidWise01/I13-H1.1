# LEDGER MIRROR (v0, 2026-12-03): an independent Python recount for every colour/force scheme, written apart from the
# house-language referees. usage: python3 ledger_mirror.py SCHEME FOLD.json [args...]  -> prints the score
import json,sys,seqhelp
S=seqhelp.chain(1201,300); L=8
def contacts(P):
    pos={tuple(p):i for i,p in enumerate(P)}; out=[]
    for i,p in enumerate(P):
        if S[i]!='H': continue
        for ax in range(3):
            q=list(p); q[ax]=(q[ax]+1)%L; j=pos.get(tuple(q))
            if j is not None and S[j]=='H' and abs(i-j)>1: out.append((i,j,ax))
    return out
def legal(P):
    if len(set(map(tuple,P)))!=len(P): return False
    for a,b in zip(P,P[1:]):
        if sum(min((x-y)%L,(y-x)%L) for x,y in zip(a,b))!=1: return False
    return True
def bonds(a,b,w):
    return sum(w[f]*((((a>>(3-f))&1)&((b>>(7-f))&1))+(((b>>(3-f))&1)&((a>>(7-f))&1))) for f in range(4))
scheme=sys.argv[1]; P=json.load(open(sys.argv[2]))['coords']; C=contacts(P); args=sys.argv[3:]
if not legal(P): print('ILLEGAL'); sys.exit()
if scheme=='rgb':      # unlike colours score 1
    col=args[0]; print(sum(1 for i,j,_ in C if col[i]!=col[j]))
elif scheme=='bits3':  # bits that differ
    col=args[0]; print(sum(bin(int(col[i])^int(col[j])).count('1') for i,j,_ in C))
else:                  # forces: hex, weights, spins|none, [precess]
    hx=args[0]; code=[int(hx[k:k+2],16) for k in range(0,len(hx),2)]; w=[int(x) for x in args[1].split(',')]
    sp=args[2]; pr=len(args)>3 and args[3]=='precess'; t=0
    for i,j,ax in C:
        b=bonds(code[i],code[j],w)
        if sp=='none': t+=b
        elif pr: t+=b*(2 if sp[i]==sp[j] else 1)
        elif int(sp[i])!=ax and int(sp[j])!=ax: t+=b
    print(t)
