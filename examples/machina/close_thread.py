r"""close_thread (casimir v2, 2026-12-09): one command for the closing steps, in the order the guard needs them.
 1. chain_tool on the spec: every row and link must hold.
 2. tamper known-bad: one digit of KEY in FILE changed in a copy; the chain must refuse something.
 3. seals for the new evidence files, appended as S rows (checksums computed in I-13 by seal_check.py).
 4. M row for the thread page if missing, then reseal_meta.py (all meta seals recomputed through I-13).
Python only moves text; every check and checksum runs in I-13. Commit stays a separate, deliberate step.
Usage: close_thread.py SPEC OUT_PREFIX TAMPER_FILE TAMPER_KEY EARNED NEW_EVIDENCE..."""
import sys,re,os,subprocess,json
spec,out,tf,tk,earned,*new=sys.argv[1:]
def chain(prefix,*extra):
    r=subprocess.run(['python3','chain_tool.py',spec,prefix,*extra],capture_output=True,text=True); o=r.stdout
    g=lambda k:int(re.search(rf'^{k} = (\d+)',o,re.M).group(1)); return g('A_ALL'),g('A_OF'),g('B_ALL'),g('B_OF'),re.findall(r'^(OK_\w+) = 0$',o,re.M)
a,ao,b,bo,bad=chain(out)
if (a,b)!=(ao,bo): sys.exit(f'CLOSE FAIL chain: rows {a}/{ao} links {b}/{bo} {bad}')
print(f'chain: rows {a}/{ao}, links {b}/{bo}')
src=open(tf).read(); m=re.search(rf'^({re.escape(tk)} = -?[0.]*)(\d)',src,re.M)
d=m.group(2); nd=str((int(d)+1)%10); kb=os.path.join(os.path.dirname(out),'kb_'+os.path.basename(tf))
open(kb,'w').write(src[:m.end(1)]+nd+src[m.end(2):])
_,_,_,_,bad=chain(out+'_kb','--swap',f'{os.path.relpath(tf)}={kb}')
if not bad: sys.exit('CLOSE FAIL known-bad: tampered digit passed the chain')
print('known-bad: one digit of',tk,'->',bad)
seal=open('SEAL.md').read(); n=max(int(x) for x in re.findall(r'^S(\d+) \|',seal,re.M))
ev=new+[out+'.out',out+'_kb.out']
tmp='<!-- SEAL -->\n'+''.join(f'S{n+1+i} | {p} | ck | 0 | {earned}\n' for i,p in enumerate(ev))+'<!-- /SEAL -->\n'
open('_close.md','w').write(tmp); subprocess.run(['python3','seal_check.py','_close.md'],capture_output=True)
ck=dict(re.findall(r'^CK_(S\d+) = (\d+)$',open('_close_check.out').read(),re.M))
open('SEAL.md','a').write('<!-- SEAL -->\n'+''.join(f'S{n+1+i} | {p} | ck | {ck[f"S{n+1+i}"]} | {earned}\n' for i,p in enumerate(ev))+'<!-- /SEAL -->\n')
for f in ('_close.md','_close_check.i13','_close_check.out'): os.path.exists(f) and os.remove(f)
print(f'sealed S{n+1}..S{n+len(ev)}')
page='BOUND_t_'+os.path.basename(spec).replace('.json','.md'); meta=open('SEAL_META.md').read()
if f'| {page} |' not in meta:
    k=max(int(x) for x in re.findall(r'^M(\d+) \|',meta,re.M)); i=meta.rindex('<!-- /SEAL -->')
    open('SEAL_META.md','w').write(meta[:i]+f'M{k+1:02d} | {page} | ck | 0 | {earned}\n'+meta[i:])
print(subprocess.run(['python3','reseal_meta.py'],capture_output=True,text=True).stdout.strip())
