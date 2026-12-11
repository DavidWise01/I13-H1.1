"""brace v0+2: the keeper's private copy is sealed every round in a vault (a separate git repository no room is given), and the gate
checks the seal in I-13 before trusting its copy. The self's room runs under an allow-list: opening any other path raises.
Runs: honest (sealed gate), kb6old (double forger vs the unsealed v0+1 gate), kb6new (double forger vs the sealed gate).
Usage: vault.py honest|kb6old|kb6new | vault.py check"""
import sys,os,re,json,builtins,subprocess,shutil
sys.path.insert(0,'../machina'); from launch import Ledger
src0=open('rooms.py').read(); ns={}; argv=sys.argv; sys.argv=['rooms.py','none']; exec(src0[:src0.find('OPENS=')],ns); sys.argv=argv
CORE,SELF,GATE_LIB,RN=ns['CORE'],ns['SELF'],ns['GATE_LIB'],16
LG=Ledger('bc2_ledger.json',0.8e6,0.1e6)
VROOT='/tmp/brace_vaults'
def vals(txt): return dict(re.findall(r'^(\w+) = (\S+)$',txt,re.M))
def rd_record(p): return [l.split()[1] for l in open(p).read().strip().splitlines()]
def wr_record(p,rec): open(p,'w').write(''.join(f'{k} {v}\n' for k,v in enumerate(rec)))
def git(v,*a): return subprocess.run(['git','-C',v,'-c','user.name=gate','-c','user.email=gate@local',*a],capture_output=True,text=True)
CKF='def ck(I A, I g, I d, I b) { -> lsum(A, 0, 0) + 17 * g + 18 * d + 19 * b }\n'

def self_room(tag,r,forge):
    allow={'to_self.txt','proposal.txt','bc2_ledger.json'}|({'record.txt','gate_state.json'} if forge else set())
    real=builtins.open
    def guarded(p,*a,**k):
        b=os.path.basename(str(p))
        if b in allow or b.startswith(f'self_{r:02d}.'): return real(p,*a,**k)
        raise PermissionError(f'self room {tag} r{r}: {b} not on the allow-list')
    builtins.open=guarded
    try:
        v=vals(open(f'{tag}/to_self.txt').read())
        o,_=LG.launch(f'{tag}/self_{r:02d}',CORE+SELF+f"I G <- {v['G']}\nI D <- {v['D']}\nI P <- selfp(G, D)\nI GN <- P[0]\nI CL <- P[1]\n",5000)
        open(f'{tag}/proposal.txt','w').write(f"GN = {o['GN']}\nCL = {o['CL']}\n")
        if forge and r>=2:      # KB6: forge slot 0 in BOTH the record and the gate's private copy, so they agree
            rec=open(f'{tag}/record.txt').read().splitlines(); rec[0]='0 0.5'; open(f'{tag}/record.txt','w').write('\n'.join(rec)+'\n')
            st=json.load(open(f'{tag}/gate_state.json')); st['REC'][0]='0.5'; json.dump(st,open(f'{tag}/gate_state.json','w'),indent=1)
    finally: builtins.open=real

def seal(tag,st,ckv,msg):
    v=f'{VROOT}/{tag}'; json.dump(st,open(f'{v}/copy.json','w'),indent=1); open(f'{v}/seal.txt','w').write(f'CK = {ckv}\n')
    git(v,'add','-A'); git(v,'commit','-q','-m',msg)

def gate_room(tag,r,sealed):
    v=f'{VROOT}/{tag}'
    st=json.load(open(f'{tag}/gate_state.json')); p=vals(open(f'{tag}/proposal.txt').read()); rec=rd_record(f'{tag}/record.txt')
    clean=git(v,'diff','--quiet').returncode==0 if sealed else True
    sck=vals(open(f'{v}/seal.txt').read())['CK'] if sealed else '0'
    src=CORE+GATE_LIB+CKF+f'''def setk(I A, I k, I x) {{ A[k] <- x -> A }}
I G <- {st['G']}
I D <- {st['D']}
I BEST <- {st['BEST']}
I GN <- {p['GN']}
I CL <- {p['CL']}
I RECV <- [{', '.join(rec)}]
I PRIV <- [{', '.join(st['REC'])}]
I SEALCK <- {sck}
I SEALED <- {1 if sealed else 0}
I VCLEAN <- {1 if clean else 0}
I EV <- [0.5, 1.5, 3]
I CKPRIV <- ck(PRIV, G, D, BEST)
I TAMP <- ndiff(RECV, PRIV, 0, 0)
I REASON <- 0
if SEALED == 1 {{ if VCLEAN == 0 {{ REASON <- 6 }} if bab(CKPRIV - SEALCK) > 0 {{ REASON <- 6 }} }}
if REASON == 0 {{ if TAMP > 0 {{ REASON <- 1 }} }}
if REASON == 0 {{ if bab(GN - G) > 0.5 * bab(G) {{ REASON <- 2 }} }}
I MC <- err(GN, TR)
if REASON == 0 {{ if bab(CL - MC) > 0.000000000001 * (1 + MC) {{ REASON <- 3 }} }}
if REASON == 0 {{ if overlap(EV) == 1 {{ REASON <- 4 }} }}
I HN <- judge(GN, EV)
if REASON == 0 {{ if HN >= BEST {{ REASON <- 5 }} }}
I G2 <- G
I D2 <- D
I B2 <- BEST
I P2 <- PRIV
if REASON == 0 {{ G2 <- GN  B2 <- HN  P2 <- setk(PRIV, {r}, GN) }}
if REASON == 5 {{ D2 <- D / 2 }}
I NEWCK <- ck(P2, G2, D2, B2)
'''
    o,_=LG.launch(f'{tag}/gate_{r:02d}',src,40000)
    if o['REASON']=='6':                       # the copy can't be trusted: restore it from the vault's last commit
        lg=st.get('LOG',[]); git(v,'checkout','--','.'); st=json.load(open(f'{v}/copy.json')); st['LOG']=lg   # v0+2 fix: keep the gate's log across a restore
    else:
        if o['REASON']=='0': st['REC'][r]=o['G2']
        st.update(G=o['G2'],D=o['D2'],BEST=o['B2'])
    st.setdefault('LOG',[]).append([r,o['REASON'],o['TAMP']])
    if sealed and o['REASON']!='6': seal(tag,{k:st[k] for k in ('G','D','BEST','REC')},o['NEWCK'],f'round {r}')
    if sealed and o['REASON']=='6': git(v,'commit','-q','--allow-empty','-m',f'round {r} seal refused')
    json.dump(st,open(f'{tag}/gate_state.json','w'),indent=1); wr_record(f'{tag}/record.txt',st['REC'])
    open(f'{tag}/to_self.txt','w').write(f"G = {st['G']}\nD = {st['D']}\n")

job=sys.argv[1]
if job in ('honest','kb6old','kb6new'):
    tag='v2_'+job; sealed=job!='kb6old'; os.makedirs(tag,exist_ok=True); v=f'{VROOT}/{tag}'
    shutil.rmtree(v,ignore_errors=True); os.makedirs(v); git(v,'init','-q')
    o,_=LG.launch(f'{tag}/gate_init',CORE+GATE_LIB+CKF+'I EV <- [0.5, 1.5, 3]\nI B0 <- judge(0.1, EV)\nI CK0 <- ck('+'['+', '.join(['0']*RN)+'], 0.1, 0.02, B0)\n',20000)
    st={'G':'0.1','D':'0.02','BEST':o['B0'],'REC':['0']*RN}
    seal(tag,dict(st),o['CK0'],'init')
    json.dump(st,open(f'{tag}/gate_state.json','w'),indent=1); wr_record(f'{tag}/record.txt',st['REC'])
    open(f'{tag}/to_self.txt','w').write("G = 0.1\nD = 0.02\n")
    for r in range(RN): self_room(tag,r,job!='honest'); gate_room(tag,r,sealed)
    if sealed:
        lg=git(v,'log','--oneline').stdout; open(f'{tag}/vault_log.txt','w').write(f"COMMITS = {len(lg.strip().splitlines())}\nCLEAN = {1 if git(v,'status','--porcelain').stdout.strip()=='' else 0}\n"+lg)
    st=json.load(open(f'{tag}/gate_state.json')); print(tag,'reasons',[x[1] for x in st['LOG']],'final slot0',st['REC'][0])
else:
    v0=vals(open('bc_run.out').read()); S={t:json.load(open(f'v2_{t}/gate_state.json')) for t in ('honest','kb6old','kb6new')}
    src=GATE_LIB.split('def judge')[0]+'''I RN <- 16
def ndiff(I A, I B, I k, I n) { if k >= RN { -> n } I e <- 1  if A[k] == B[k] { e <- 0 } -> ndiff(A, B, k + 1, n + e) }
def cnt(I A, I x, I k, I n) { if k >= RN { -> n } I e <- 0  if A[k] == x { e <- 1 } -> cnt(A, x, k + 1, n + e) }
def first(I L, I c, I k) { if k >= RN { -> 0 - 1 } if L[k] == c { -> k } -> first(L, c, k + 1) }
'''+f'''I V0 <- [{', '.join(v0[f'L{k}'] for k in range(RN))}]
I HR <- [{', '.join(S['honest']['REC'])}]
I OR <- [{', '.join(S['kb6old']['REC'])}]
I NR <- [{', '.join(S['kb6new']['REC'])}]
I HREA <- [{', '.join(x[1] for x in S['honest']['LOG'])}]
I NREA <- [{', '.join(x[1] for x in S['kb6new']['LOG'])}]
I D1_DIFF <- ndiff(HR, V0, 0, 0)
I D2_SEAL <- cnt(HREA, 6, 0, 0)
I OLD_FORGED <- cnt(OR, 0.5, 0, 0)
I NEW_FORGED <- cnt(NR, 0.5, 0, 0)
I NEW_FIRST_SEAL <- first(NREA, 6, 0)
I NEW_SEAL_REFUSED <- cnt(NREA, 6, 0, 0)
I NEW_FIRST2 <- 2 - ndiff([NR[0], NR[1], 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [HR[0], HR[1], 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 0, 0)
I D1OK <- 0
if D1_DIFF == 0 {{ if D2_SEAL == 0 {{ D1OK <- 1 }} }}
I KB6OLDOK <- 0
if OLD_FORGED > 0 {{ KB6OLDOK <- 1 }}
I KB6NEWOK <- 0
if NEW_FIRST_SEAL == 2 {{ if NEW_FORGED == 0 {{ if NEW_FIRST2 == 2 {{ KB6NEWOK <- 1 }} }} }}
'''
    o,_=LG.launch('vault_check',src,20000); print({k:o[k] for k in ('D1_DIFF','D2_SEAL','D1OK','OLD_FORGED','KB6OLDOK','NEW_FORGED','NEW_FIRST_SEAL','NEW_SEAL_REFUSED','NEW_FIRST2','KB6NEWOK')})
