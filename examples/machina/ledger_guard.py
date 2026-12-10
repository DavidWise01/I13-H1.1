r"""ledger_guard (ns_close v0+2, 2026-12-10): the test-ledger rule for commits.
A ledger is any .json holding "spent" and "runs". A ledger with any entry of kind 'replayed' (a re-bill that ran nothing)
must carry "test": true, or the commit is refused with the file named. Entries of kind 'unmeasured' are estimates: allowed in
real ledgers (a real crash before the runner printed steps), counted and reported, never refused.
Usage: python3 ledger_guard.py [ROOT=..]   (ROOT holds the thread folders; default examples/). Prints KEY = value lines.
Structural lint only: no number is computed here, so nothing runs in I-13."""
import json,glob,os,sys
root=sys.argv[1] if len(sys.argv)>1 else '..'
n=ref=est=0;msgs=[]
for f in sorted(glob.glob(os.path.join(root,'*','*.json'))):
    try: d=json.load(open(f))
    except Exception: continue
    if not(isinstance(d,dict) and 'spent' in d and 'runs' in d): continue
    n+=1; kinds=[set(map(str,x[3:])) for x in d['runs'] if isinstance(x,list)]
    rep=sum('replayed' in k for k in kinds); un=sum('unmeasured' in k for k in kinds)
    rel=os.path.relpath(f,root)
    if rep and d.get('test') is not True: ref+=1; msgs.append(f'REFUSE {rel}: {rep} replayed entr{"y" if rep==1 else "ies"} and no "test": true flag')
    if un and d.get('test') is not True: est+=un; msgs.append(f'NOTE {rel}: {un} estimate(s) in a real ledger')
for m in msgs: print('//',m)
print(f'LEDGERS = {n}\nREFUSED = {ref}\nESTIMATES_REAL = {est}')
sys.exit(1 if ref else 0)
