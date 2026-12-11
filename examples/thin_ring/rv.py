"""thin_ring v0+5: exact u_z by central differences of the exact ring psi (rq.py's quadrature), against the grid's u_z.
Usage: rv.py T1p | T1m | T2a | T2b | cmp.  T1 +/- H/8 at 4x4 (one program each); T2 pairs at 2x2 (H/8 and H/16)."""
import sys,re
sys.path.insert(0,'../machina'); from launch import Ledger
src0=open('rq.py').read(); ns={}; exec(src0[:src0.find("if job in ('leg','legkb')")],ns); BASE=ns['BASE']
LG=Ledger('tr4_ledger.json',13.0e6,0.5e6); H=0.0625; job=sys.argv[1]
if job in ('T1p','T1m'):
    s=0.4375+(H/8 if job=='T1p' else -H/8)
    v,_=LG.launch('rv_'+job,BASE+f'I PSI <- cells({s}, 1.0, 0, 0, 4, 0)\n',4.0e6); print(job,v['PSI'])
elif job in ('T2a','T2b'):
    d=H/8 if job=='T2a' else H/16
    v,_=LG.launch('rv_'+job,BASE+f'I PP <- cells({0.0625+d}, 1.0, 0, 0, 2, 0)\nI PM <- cells({0.0625-d}, 1.0, 0, 0, 2, 0)\n',1.9e6); print(job,v['PP'],v['PM'])
else:
    P=lambda f:dict(re.findall(r'^(\w+) = (\S+)$',open(f).read(),re.M))
    a,b=P('rv_T1p.out')['PSI'],P('rv_T1m.out')['PSI']; t2a,t2b=P('rv_T2a.out'),P('rv_T2b.out')
    g=[P(f) for f in ('tr_psi.out','tr_psi_M20.out','tr_psi_M24.out')]
    fit=open('rq_fit.i13').read(); fit=fit[:fit.find('I A1 <-')]
    src=fit+f'''I H <- 0.0625
I D <- H / 8
I S1 <- 0.4375
I S2 <- 0.0625
I UX1 <- ({a} - {b}) / (2 * D) / S1
I UX2 <- ({t2a['PP']} - {t2a['PM']}) / (2 * D) / S2
I UX2H <- ({t2b['PP']} - {t2b['PM']}) / (2 * (D / 2)) / S2
I UX2BAD <- 0 - UX2
I CONVD <- (UX2 - UX2H) / UX2
'''
    for k,(ip,im,s) in enumerate(((464,336,0.4375),(80,0,0.0625)),1):
        for w,gg in zip('ABC',g):
            pm=gg[f'p{im}'] if im else '0'
            src+=f'I G{k}{w} <- ({gg[f"p{ip}"]} - {pm}) / (2 * H) / {s}\n'
    src+='''I F1 <- pinf(G1A, G1B, G1C)
I F2 <- pinf(G2A, G2B, G2C)
I UG1 <- F1[0]
I UG2 <- F2[0]
I RV1 <- UG1 / UX1
I RV2 <- UG2 / UX2
I RV1M24 <- G1C / UX1
I SGOOD <- 0
if UX2 > 0 { SGOOD <- 1 }
I SBAD <- 0
if UX2BAD > 0 { SBAD <- 1 }
'''
    open('rv_cmp.i13','w').write(src)
    v,_=LG.launch('rv_cmp',src,150000); print({k:v[k] for k in ('UX1','UX2','UX2H','CONVD','G1A','G1B','G1C','UG1','UG2','RV1','RV2','RV1M24','SGOOD','SBAD')})
