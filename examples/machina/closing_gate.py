r"""closing_gate (close_audit v0+2, 2026-12-10): the closing check at the commit door.
Usage: python3 closing_gate.py [--staged] --all | THREAD...   (run from machina/). --staged: read from the git index.
A thread is checked only if its README has a line STARTING with '## Closing table' (the section closing_check.py reads) and it has
a bound page BOUND_t_<thread>.md; a heading merely mentioned in prose does not trigger. Refusal lines: '// REFUSE <thread>: ...'.
Text check only (closing_check.py), no machine steps. Exit 1 if any triggered thread fails."""
import os,re,sys,glob,subprocess,tempfile
# v0+1 (close_audit v0+3): --staged reads README and bound page from the git index (the bytes the commit records), not the working tree
staged='--staged' in sys.argv; sys.argv=[a for a in sys.argv if a!='--staged']
tmp=tempfile.mkdtemp()
def src(rel):
    if not staged: return rel if os.path.exists(rel) else None
    top=subprocess.run(['git','rev-parse','--show-prefix'],capture_output=True,text=True).stdout.strip()
    path=os.path.normpath(os.path.join(top,rel))
    r=subprocess.run(['git','show',':'+path],capture_output=True,text=True)
    if r.returncode!=0: return None
    out=os.path.join(tmp,rel.replace('/','_').replace('..','up')); open(out,'w').write(r.stdout); return out
ths=[os.path.basename(os.path.dirname(p)) for p in sorted(glob.glob('../*/README.md'))] if '--all' in sys.argv else sys.argv[1:]
trig=ok=ref=0
for t in ths:
    rd=src(f'../{t}/README.md'); bp=src(f'BOUND_t_{t}.md')
    if not rd or not bp or not re.search(r'^## Closing table',open(rd).read(),re.M): continue
    trig+=1; r=subprocess.run(['python3','closing_check.py',t,rd,bp],capture_output=True,text=True)
    if r.returncode==0: ok+=1
    else:
        ref+=1; why='; '.join(l[3:] for l in r.stdout.splitlines() if l.startswith('//')) or 'counts or section'
        print(f'// REFUSE {t}: closing table fails closing_check.py ({why})')
print(f'TRIGGERED = {trig}\nPASSED = {ok}\nREFUSED = {ref}')
sys.exit(1 if ref else 0)
