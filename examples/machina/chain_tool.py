"""chain_tool: the link checker (from ball_line v0's chain.py, made general; 2026-12-09).
Spec (JSON): {"name": str, "rows": [row ids], "sources": {NAME: [path from machina/, KEY]}, "consts": {NAME: "number typed in some program"},
              "links": [[ID, expr, target_expr, tol, claim]]}
(a) every row id is re-read from its evidence file and compared with its bound value at the row's digits -> OK_<id>;
(b) every link: LK_<ID> = expr, OK_L_<ID> = |expr - target| <= tol. Expressions are I-13, over V_<row id>, B_<row id>, X_<source>, K_<const>.
Python only reads text and writes I-13; all comparison and arithmetic run in I-13.
Usage: python3 chain_tool.py SPEC.json OUT_PREFIX [--swap PATH_FROM_MACHINA=OTHER_PATH ...]"""
import re,sys,os,subprocess,glob,json
from decimal import Decimal
here=os.path.dirname(os.path.abspath(__file__))
spec=json.load(open(sys.argv[1])); out=sys.argv[2]; swap={}
a=sys.argv[3:]
while a:
    if a[0]=='--swap': k,v=a[1].split('=',1); swap[os.path.normpath(os.path.join(here,k))]=os.path.abspath(v); a=a[2:]
    else: sys.exit('bad arg '+a[0])
rows={}
for pg in [os.path.join(here,'BOUND.md')]+sorted(glob.glob(os.path.join(here,'BOUND_t_*.md'))):
    for blk in re.findall(r"<!-- ROWS -->(.*?)<!-- /ROWS -->",open(pg).read(),re.S):
        for l in blk.strip().splitlines():
            p=[x.strip() for x in l.split('|')]
            if len(p)==8: rows[p[0]]=p
            elif re.fullmatch(r'[A-Z]+\d+',p[0]): sys.exit(f"row {p[0]} in {os.path.basename(pg)} has {len(p)} fields, not 8: a '|' inside its description splits it. Reword the description.")  # thin_ring v0 lesson
def val(rel,key):
    path=os.path.normpath(os.path.join(here,rel)); path=swap.get(path,path)
    m=re.search(r'^'+re.escape(key)+r' = (\S+)$',open(path).read(),re.M)
    if not m: sys.exit(f'{key} not in {path}')
    return format(Decimal(m.group(1)),'f')
lit=lambda s: format(Decimal(s),'f')
src=[f'// chain_tool: {spec["name"]} (generated). (a) rows re-read at their digits; (b) links.',
     'def ab(I a) { if a < 0 { -> 0 - a } -> a }','def ok(I v, I b, I tol) { if ab(v - b) <= tol { -> 1 } -> 0 }']
for i in spec['rows']:
    r=rows[i]; d=len(r[5].split('.')[1]) if '.' in r[5] else 0; tol='0.5' if d==0 else f'0.5 / {10**d}'
    src+=[f'I V_{i} <- {val(r[2],r[3])}',f'I B_{i} <- {lit(r[5])}',f'I OK_{i} <- ok(V_{i}, B_{i}, {tol})']
for k,(rel,key) in spec.get('sources',{}).items(): src.append(f'I X_{k} <- {val(rel,key)}')
for k,v in spec.get('consts',{}).items(): src.append(f'I K_{k} <- {lit(v)}')
for lid,expr,tgt,tol,claim in spec['links']:
    src+=[f'// {lid}: {claim}',f'I LK_{lid} <- {expr}',f'I OK_L_{lid} <- ok(LK_{lid}, {tgt}, {lit(tol)})']
src.append('I A_ALL <- '+(' + '.join(f'OK_{i}' for i in spec['rows']) or '0'))
src.append(f'I A_OF <- {len(spec["rows"])}')
src.append('I B_ALL <- '+(' + '.join(f'OK_L_{l[0]}' for l in spec['links']) or '0'))
src.append(f'I B_OF <- {len(spec["links"])}')
open(out+'.i13','w').write('\n'.join(src)+'\n')
o=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run',out+'.i13'],capture_output=True,text=True).stdout
open(out+'.out','w').write(o); print(o)
