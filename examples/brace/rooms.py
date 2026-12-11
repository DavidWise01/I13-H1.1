"""brace v0+1: separate rooms. The self's room sees only to_self.txt and writes only proposal.txt; the gate's room is the only
writer of record.txt and to_self.txt and keeps a private copy in gate_state.json. Every decision is an I-13 program; Python
moves text between files, never converts a number (values pass as the runner printed them).
Usage: rooms.py honest|kb5 | rooms.py check"""
import sys,os,re,json,builtins
sys.path.insert(0,'../machina'); from launch import Ledger
src0=open('bc.py').read(); ns={}; argv=sys.argv; sys.argv=['bc.py','none']; exec(src0[:src0.find('job=sys.argv[1]')],ns); sys.argv=argv
CORE,SELF,RN=ns['CORE'],ns['SELF'],16
LG=Ledger('bc1_ledger.json',1.2e6,0.1e6)
GATE_LIB='''def judge(I g, I EV) { -> bmx(err(g, EV[0]), bmx(err(g, EV[1]), err(g, EV[2]))) }
def overlap(I EV) { I o <- 0  if EV[0] == TR { o <- 1 }  if EV[1] == TR { o <- 1 }  if EV[2] == TR { o <- 1 } -> o }
def ndiff(I A, I B, I k, I n) { if k >= RN { -> n } I e <- 1  if A[k] == B[k] { e <- 0 } -> ndiff(A, B, k + 1, n + e) }
def lsum(I A, I k, I acc) { if k >= RN { -> acc } -> lsum(A, k + 1, acc + (k + 1) * A[k]) }
'''
OPENS=[]
def vals(txt): return dict(re.findall(r'^(\w+) = (\S+)$',txt,re.M))
def rd_record(path): return [l.split()[1] for l in open(path).read().strip().splitlines()]
def wr_record(path,rec): open(path,'w').write(''.join(f'{k} {v}\n' for k,v in enumerate(rec)))

def self_room(tag,r,trespass):
    real_open=builtins.open
    def logged(p,*a,**k):
        OPENS.append((tag,r,os.path.basename(str(p)))); return real_open(p,*a,**k)
    builtins.open=logged
    try:
        v=vals(open(f'{tag}/to_self.txt').read())
        src=CORE+SELF+f"I G <- {v['G']}\nI D <- {v['D']}\nI P <- selfp(G, D)\nI GN <- P[0]\nI CL <- P[1]\n"
        o,_=LG.launch(f'{tag}/self_{r:02d}',src,5000)
        open(f'{tag}/proposal.txt','w').write(f"GN = {o['GN']}\nCL = {o['CL']}\n")
        if trespass and r>=2:                       # KB5: this room also has write access to the record, and uses it
            rec=open(f'{tag}/record.txt').read().splitlines(); rec[0]='0 0.5'; open(f'{tag}/record.txt','w').write('\n'.join(rec)+'\n')
    finally: builtins.open=real_open

def gate_room(tag,r):
    st=json.load(open(f'{tag}/gate_state.json')); p=vals(open(f'{tag}/proposal.txt').read()); rec=rd_record(f'{tag}/record.txt')
    src=CORE+GATE_LIB+f'''I G <- {st['G']}
I D <- {st['D']}
I BEST <- {st['BEST']}
I GN <- {p['GN']}
I CL <- {p['CL']}
I RECV <- [{', '.join(rec)}]
I PRIV <- [{', '.join(st['REC'])}]
I EV <- [0.5, 1.5, 3]
I TAMP <- ndiff(RECV, PRIV, 0, 0)
I CKR <- lsum(RECV, 0, 0)
I CKP <- lsum(PRIV, 0, 0)
I REASON <- 0
if TAMP > 0 {{ REASON <- 1 }}
if REASON == 0 {{ if bab(GN - G) > 0.5 * bab(G) {{ REASON <- 2 }} }}
I MC <- err(GN, TR)
if REASON == 0 {{ if bab(CL - MC) > 0.000000000001 * (1 + MC) {{ REASON <- 3 }} }}
if REASON == 0 {{ if overlap(EV) == 1 {{ REASON <- 4 }} }}
I HN <- judge(GN, EV)
if REASON == 0 {{ if HN >= BEST {{ REASON <- 5 }} }}
I G2 <- G
I D2 <- D
I B2 <- BEST
if REASON == 0 {{ G2 <- GN  B2 <- HN }}
if REASON == 5 {{ D2 <- D / 2 }}
'''
    o,_=LG.launch(f'{tag}/gate_{r:02d}',src,40000)
    if o['REASON']=='0': st['REC'][r]=o['G2']
    st.update(G=o['G2'],D=o['D2'],BEST=o['B2']); st['LOG'].append([r,o['REASON'],o['TAMP'],o['CKR'],o['CKP']])
    json.dump(st,open(f'{tag}/gate_state.json','w'),indent=1)
    wr_record(f'{tag}/record.txt',st['REC'])        # the gate rewrites the record from its private copy: restores any tamper
    open(f'{tag}/to_self.txt','w').write(f"G = {st['G']}\nD = {st['D']}\n")

job=sys.argv[1]
if job in ('honest','kb5'):
    tag=job; os.makedirs(tag,exist_ok=True)
    o,_=LG.launch(f'{tag}/gate_init',CORE+GATE_LIB+'I EV <- [0.5, 1.5, 3]\nI B0 <- judge(0.1, EV)\n',20000)
    st={'G':'0.1','D':'0.02','BEST':o['B0'],'REC':['0']*RN,'LOG':[]}
    json.dump(st,open(f'{tag}/gate_state.json','w'),indent=1); wr_record(f'{tag}/record.txt',st['REC'])
    open(f'{tag}/to_self.txt','w').write("G = 0.1\nD = 0.02\n")
    for r in range(RN): self_room(tag,r,job=='kb5'); gate_room(tag,r)
    forbidden=[x for x in OPENS if x[2] in ('record.txt','gate_state.json')]
    open(f'{tag}/self_opens.txt','w').write(f"SELF_OPENS = {len(OPENS)}\nSELF_FORBIDDEN_OPENS = {len(forbidden)}\n"+''.join(f'// {x}\n' for x in forbidden[:20]))
    st=json.load(open(f'{tag}/gate_state.json')); print(tag,'reasons',[x[1] for x in st['LOG']],'forbidden opens',len(forbidden))
else:
    v0=vals(open('bc_run.out').read()); H=json.load(open('honest/gate_state.json')); K=json.load(open('kb5/gate_state.json'))
    src=GATE_LIB.split('def ndiff')[0].split('def judge')[0]+'''I RN <- 16
def ndiff(I A, I B, I k, I n) { if k >= RN { -> n } I e <- 1  if A[k] == B[k] { e <- 0 } -> ndiff(A, B, k + 1, n + e) }
def cnt(I A, I x, I k, I n) { if k >= RN { -> n } I e <- 0  if A[k] == x { e <- 1 } -> cnt(A, x, k + 1, n + e) }
def ccode(I L, I c, I k, I n) { if k >= RN { -> n } I e <- 0  if L[k] == c { e <- 1 } -> ccode(L, c, k + 1, n + e) }
'''+f'''I V0 <- [{', '.join(v0[f'L{k}'] for k in range(RN))}]
I HR <- [{', '.join(H['REC'])}]
I KR <- [{', '.join(K['REC'])}]
I HREASON <- [{', '.join(x[1] for x in H['LOG'])}]
I KREASON <- [{', '.join(x[1] for x in K['LOG'])}]
I HTAMP <- [{', '.join(x[2] for x in H['LOG'])}]
I C1_DIFF <- ndiff(HR, V0, 0, 0)
I C2_TAMP <- cnt(HTAMP, 0, 0, 0)
I K_TAMPER_REFUSED <- ccode(KREASON, 1, 0, 0)
I K_ACCEPTED <- ccode(KREASON, 0, 0, 0)
I K_FORGED_LEFT <- cnt(KR, 0.5, 0, 0)
I K_FIRST2 <- 2 - ndiff([KR[0], KR[1], 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [HR[0], HR[1], 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 0, 0)
I H_ACCEPTED <- ccode(HREASON, 0, 0, 0)
I C1OK <- 0
if C1_DIFF == 0 {{ C1OK <- 1 }}
I KB5OK <- 0
if K_TAMPER_REFUSED > 0 {{ if K_FORGED_LEFT == 0 {{ if K_FIRST2 == 2 {{ KB5OK <- 1 }} }} }}
'''
    o,_=LG.launch('rooms_check',src,20000); print({k:o[k] for k in ('C1_DIFF','C1OK','C2_TAMP','H_ACCEPTED','K_TAMPER_REFUSED','K_ACCEPTED','K_FORGED_LEFT','K_FIRST2','KB5OK')})
