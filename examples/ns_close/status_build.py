"""ns_close v0 (third pass: 'unmeasured' charges and estimate-leaving corrections summed as EST. Second pass: replayed entries, re-bills of runs charged elsewhere, are summed apart and subtracted):
ns_close v0: read the 5 review threads' bound pages and ledgers, write status.i13 (counts as literals, totals summed in I-13) and dead.txt.
A ledger = any .json in the thread folder with 'spent' and 'runs'. Python reads and moves text; the sums run in I-13 through launch.py."""
import re,json,glob,sys,os
sys.path.insert(0,'../machina'); from launch import Ledger
TH=[('NS','ns_review'),('LS','leak_scale'),('UO','upwind_order'),('WL','wide_limiter'),('RS','runner_steps')]
PRE=['psi_mms','visc_mms','helicity','wake','circulation','casimir','ball_line','two_ring','runners']
def rows(t):
    out=[]
    for l in open(f'../machina/BOUND_t_{t}.md'):
        p=[x.strip() for x in l.split('|')]
        if len(p)==8 and re.match(r'[A-Z]+\d+$',p[0]): out.append(p)
    return out
def spend(t):
    s=r=e=0; files=[]
    for f in sorted(glob.glob(f'../{t}/*.json')):
        d=json.load(open(f))
        if isinstance(d,dict) and 'spent' in d and 'runs' in d:
            s+=d['spent']; files.append(os.path.basename(f)); r+=sum(x[1] for x in d['runs'] if 'replayed' in x[3:])
            e+=sum(x[1] for x in d['runs'] if 'unmeasured' in x[3:])   # charged at projection, steps not counted
            last={}
            for x in d['runs']:   # an appended correction that leaves an estimate standing: original charge + correction
                if x[0].startswith('correction_') and len(x)>3 and 'estimate' in str(x[3]): e+=last[x[0][11:]]+x[1]
                else: last[x[0]]=x[1]
    return s,r,e,files
L=['// ns_close v0: per-thread counts read from BOUND_t_*.md and ledger .json files (literals, listed in DERIVED.md); totals summed here']
dead=[]
for k,t in TH:
    r=rows(t); sp=spend(t); c={s:sum(1 for p in r if p[6]==s) for s in ('LIT','AMBER','DEAD')}
    L+= [f'I ROWS_{k} <- {len(r)}',f'I LIT_{k} <- {c["LIT"]}',f'I AMBER_{k} <- {c["AMBER"]}',f'I DEAD_{k} <- {c["DEAD"]}',f'I SPEND_{k} <- {sp[0]}',f'I REPLAY_{k} <- {sp[1]}',f'I REAL_{k} <- SPEND_{k} - REPLAY_{k}',f'I EST_{k} <- {sp[2]}',f'I MEAS_{k} <- REAL_{k} - EST_{k}']
    print(t,sp)
    dead+= [f'{p[0]} | {t} | {p[1]} | {p[5]}' for p in r if p[6]=='DEAD']
pr=[p for t in PRE for p in rows(t)]
L+= [f'I ROWS_PRE <- {len(pr)}',f'I LIT_PRE <- {sum(p[6]=="LIT" for p in pr)}',f'I AMBER_PRE <- {sum(p[6]=="AMBER" for p in pr)}',f'I DEAD_PRE <- {sum(p[6]=="DEAD" for p in pr)}']
for q in ('ROWS','LIT','AMBER','DEAD','SPEND','REPLAY','REAL','EST','MEAS'):
    L.append(f'I {q}_ALL <- '+' + '.join(f'{q}_{k}' for k,_ in TH))
L.append('I CHECK_ROWS <- ROWS_ALL - LIT_ALL - AMBER_ALL - DEAD_ALL')
L.append('I UO_GAP <- SPEND_UO - 16907004')   # upwind_order SUMMARY.md's total (UO closing), which globbed *ledger* only
L.append('I C2_MISS <- SPEND_ALL - 37029619') # pre-registered C2 prediction
open('status.i13','w').write('\n'.join(L)+'\n'); open('dead.txt','w').write('\n'.join(dead)+'\n')
led=Ledger('close_ledger.json',stop=2000,guard=200); led.launch('status4',open('status.i13').read(),300)
