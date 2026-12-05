"""Python mirror of the three verdict trees; cross-checks I-13's counts and finds the fewest failed gates the WRAP tree admits."""
import itertools,json
R=json.load(open('brackets.json'))
meet=min
def tor(a,b): s=a+b; return s-3 if s>1 else s+3 if s<-1 else s
def con(a,b): return a if a==b else 0 if 1 in (a,b) else -1
def meet2(a,b): return min(a,b)
F={k:eval('lambda G: '+R[k]['expr']) for k in R}
for k,f in F.items():
    pats=list(itertools.product((-1,1),repeat=11)); adm=[p for p in pats if f(p)==1]
    print(k,'admitted',len(adm),'(I-13:',R[k]['ADMITTED'],')','fewest failures among unsafe admissions:',min([p.count(-1) for p in adm if -1 in p],default=None),
          '| example:',next((''.join('x' if g<0 else '.' for g in p) for p in sorted(adm,key=lambda p:p.count(-1)) if -1 in p),None))
