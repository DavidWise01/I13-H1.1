"""thin_ring v0+9: the self-push of each core piece, which v0+7/v0+8 skipped. Each piece is a thin ring of mass m at s, filling
a patch of area (1/2) a^2 (ln u_hi - ln u_lo) dtheta; treated as a uniform disc of the same area, it pushes itself along z at
m/(4 pi s) (ln(8 s / r_p) - 1/4). SC = sum over the upper-half targets of m m s^2 that. Usage: rs.py sc TAG A NU NT | cmb"""
import sys,re,os
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina')
from launch import Ledger
src0=open('rk.py').read(); ns={'__name__':'rk'}; sys.argv_keep=sys.argv; sys.argv=['rk.py','none']
exec(src0[:src0.find("job=sys.argv[1]")],ns); sys.argv=sys.argv_keep
LIB,nodes=ns['LIB'],ns['nodes']
LG=Ledger(os.environ.get('RSL','tr8')+'_ledger.json',{'tr8':1.0e6,'tr8b':1.2e6,'tr9':9.5e6}[os.environ.get('RSL','tr8')],{'tr9':0.3e6}.get(os.environ.get('RSL','tr8'),0.1e6))   # v0+9 note 2: RSL=tr8b
job=sys.argv[1]
if job=='sc':
    tag,a,nu,nt=sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
    full=nodes(a,nu,nt); hdr=full[:full.index('def ms(')]   # v0+9 reprice: constants, rh and th only; no node arrays
    src=hdr+'''def pa(I j) { I ku <- (j - j % NT) / NT  I ulo <- UL + ku * DU  -> 0.5 * CA * CA * (ln1(ulo + DU) - ln1(ulo)) * 2 * PI / NT }
def sc(I c, I c1, I acc) { if c >= c1 { -> acc }
  I HT <- NT / 2  I i <- (c - c % HT) / HT * NT + c % HT  I s <- RR + rh(i) * cs(th(i))  I rp <- sqrtz(pa(i) / PI)
  I k <- (lnx(8 * s / rp, 0) - 0.25) / (4 * PI * s) -> sc(c + 1, c1, acc + MM * MM * s * s * k) }
I SC <- sc(0, NUU * NT / 2, 0)
'''
    v,n=LG.launch(f'rs_{tag}',src,330000); print(tag,v['SC'],n)
elif job=='cmb':
    P=lambda f:dict(re.findall(r'^(\w+) = (\S+)$',open(f).read(),re.M))
    G={'M612':(0.11,['m612a','m612b','m612c'],'m612'),'M812':(0.11,['m812a','m812b','m812c','m812d'],'m812'),
       'T612':(0.0225,['t612a','t612b','t612c'],'t612'),'T812':(0.0225,['t812a','t812b','t812c','t812d','t812e'],'t812')}
    src=LIB+'I GAM <- 1 - '+repr(ns['UL'])+'\ndef ab(I x) { if x < 0 { -> 0 - x } -> x }\n'
    for g,(a,tags,st) in G.items():
        src+=f'I NUM_{g} <- '+' + '.join(P(f'rk_{t}.out')['NUM'] for t in tags)+'\n'
        src+=f'I DEN_{g} <- '+' + '.join(P(f'rk_{t}.out')['DEN'] for t in tags)+'\n'
        src+=f'''I SC_{g} <- {P(f"rs_{st}.out")["SC"]}
I K_{g} <- ks({a})
I RAT_{g} <- NUM_{g} / DEN_{g} / GAM / K_{g}
I RATC_{g} <- (NUM_{g} + SC_{g}) / DEN_{g} / GAM / K_{g}
I RATF_{g} <- (NUM_{g} - SC_{g}) / DEN_{g} / GAM / K_{g}
'''
    src+='''I H1D <- ab(RATC_T812 - RATC_T612) / RATC_T812
I H1OK <- 0
if H1D < 0.005 { H1OK <- 1 }
I H2D <- ab(RATC_T812 - 1)
I H2OK <- 0
if H2D < 0.01 { H2OK <- 1 }
I SHAREC <- RATC_M812 / RATC_T812
I H3D <- ab(SHAREC - RAT_M812 / RAT_T812)
I H3OK <- 0
if H3D < 0.005 { H3OK <- 1 }
I KBF <- ab(RATF_T812 - 1)
I KBU <- ab(RAT_T812 - 1)
I KBOK <- 0
if KBF > KBU { KBOK <- 1 }
I M1D <- ab(RATC_M812 - RATC_M612) / RATC_M812
'''
    open('rs_cmb.i13','w').write(src)
    v,_=LG.launch('rs_cmb',src,100000); print({k:v[k] for k in v if k.startswith(('RAT','SC_','H1','H2','H3','SHARE','KB','M1'))})
# v0+10: middle ring a/R 0.12 (a = 0.054) at (6, 12); combiner cmb10
if job=='cmb10':
    P=lambda f:dict(re.findall(r'^(\w+) = (\S+)$',open(f).read(),re.M))
    G={'Q612':(0.054,['q612a','q612b','q612c'],'q612'),'M612':(0.11,['m612a','m612b','m612c'],'m612'),'M812':(0.11,['m812a','m812b','m812c','m812d'],'m812')}
    src=LIB+'I GAM <- 1 - '+repr(ns['UL'])+'\ndef ab(I x) { if x < 0 { -> 0 - x } -> x }\n'
    for g,(a,tags,st) in G.items():
        for q in ('NUM','DEN'): src+=f'I {q}_{g} <- '+' + '.join(P(f'rk_{t}.out')[q] for t in tags)+'\n'
        src+=f'''I SC_{g} <- {P(f"rs_{st}.out")["SC"]}
I K_{g} <- ks({a})
I RAT_{g} <- NUM_{g} / DEN_{g} / GAM / K_{g}
I RATC_{g} <- (NUM_{g} + SC_{g}) / DEN_{g} / GAM / K_{g}
I RATF_{g} <- (NUM_{g} - SC_{g}) / DEN_{g} / GAM / K_{g}
'''
    src+='''I J1D <- ab(RATC_Q612 - 0.986)
I J1OK <- 0
if J1D < 0.005 { J1OK <- 1 }
I E24 <- 1 - RATC_M812
I E12 <- 1 - RATC_Q612
I PEXP <- ln1(E24 / E12) / lnm(2)
I KBD <- ab(RATF_Q612 - 1)
I KBOK <- 0
if KBD > 0.01 { KBOK <- 1 }
I PRED2 <- 1 - E24 / 4
I PREDL <- 1 - E24 / 4 * lnx(8 * RR / 0.054, 0) / lnx(8 * RR / 0.11, 0)
'''
    open('rs_cmb10.i13','w').write(src)
    v,_=LG.launch('rs_cmb10',src,100000); print({k:v[k] for k in v if k.startswith(('RAT','J1','E2','E1','PEXP','KB','PRED'))})
