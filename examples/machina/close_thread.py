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
# v1 (fine_run v0+1): checksums through seal_batch, grouped to stay under the VM's 8M-step cap per program
import seal_batch
cks,ng=seal_batch.checksums(ev)
open('SEAL.md','a').write('<!-- SEAL -->\n'+''.join(f'S{n+1+i} | {p} | ck | {cks[p]} | {earned}\n' for i,p in enumerate(ev))+'<!-- /SEAL -->\n')
print(f'sealed S{n+1}..S{n+len(ev)} in {ng} program(s)')
page='BOUND_t_'+os.path.basename(spec).replace('.json','.md'); meta=open('SEAL_META.md').read()
if f'| {page} |' not in meta:
    k=max(int(x) for x in re.findall(r'^M(\d+) \|',meta,re.M)); i=meta.rindex('<!-- /SEAL -->')
    open('SEAL_META.md','w').write(meta[:i]+f'M{k+1:02d} | {page} | ck | 0 | {earned}\n'+meta[i:])
print(subprocess.run(['python3','reseal_meta.py'],capture_output=True,text=True).stdout.strip())
