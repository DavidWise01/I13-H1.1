# tripcompare v0 (2026-12-09): two arms, start by start, with a sign test. Pairs trips by their start file (TRIP-LOG: start).
# v0.2: when a start line carries 'seed N', the pairing key is start + seed (well 58 on).
# v0.1: --by order pairs the arms in the order given (for trips that share a start file, e.g. several trips from the 270).
# Usage: python3 tripcompare.py [--by order] TRIPDIR... --vs TRIPDIR...   (each TRIPDIR holds a log.txt; each start at most once per arm)
import sys,re
from math import comb
a=sys.argv[1:]; BY='start'
if a[:2]==['--by','order']: BY='order'; a=a[2:]
i=a.index('--vs'); A,B=a[:i],a[i+1:]
def read(dirs):
    out={}
    for d in dirs:
        t=open(d.rstrip('/')+'/log.txt').read()
        s=re.search(r'TRIP-LOG: start (\S+) family (\d+)',t); e=re.search(r'TRIP-LOG: (?:NOWARM: )?end \S+ (?:score \d+ )?family (\d+)',t)  # v0.3: well 62's no-warm trips write 'NOWARM: end FILE score N family'
        if not (s and e): print(f'SKIP {d}: no start or no end line'); continue
        sd=re.search(r'TRIP-LOG: start \S+ family \d+ seed (\d+)',t)
        key=(s.group(1)+(' seed '+sd.group(1) if sd else '')) if BY=='start' else f'#{len(out):02d} {d.rstrip("/").split("/")[-1]}'
        assert key not in out, f'start {key} twice in one arm (use --by order)'
        out[key]=(int(s.group(2)),int(e.group(1)),d)
    return out
RA,RB=read(A),read(B)
if BY=='order':
    RB={a:RB[b] for a,b in zip(sorted(RA),sorted(RB))}
keys=sorted(set(RA)&set(RB))
for k in sorted(set(RA)^set(RB)): print(f'UNPAIRED {k}')
print(f'{"start":44} {"from":>4} {"A":>4} {"B":>4} {"A-B":>4}')
d=[]
for k in keys:
    x=RA[k][1]-RB[k][1]; d.append(x); print(f'{k[-44:]:44} {RA[k][0]:>4} {RA[k][1]:>4} {RB[k][1]:>4} {x:>+4}')
n=len(d); w=sum(x>0 for x in d); l=sum(x<0 for x in d); m=w+l
p=sum(comb(m,j) for j in range(w,m+1))/2**m if m else 1.0
print(f'pairs {n}: A better {w}, equal {n-m}, B better {l}; mean A-B {sum(d)/n if n else 0:+.3f}; one-sided sign test (ties dropped) p = {p:.4f}')
