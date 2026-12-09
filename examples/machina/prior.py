r"""prior (2026-12-09): has this been asked before? Run BEFORE writing a recommendation or a call.
Greps every examples/*/README.md for each keyword (case-insensitive) and prints, per hit, the thread, the line and the
section heading it sits under, so a repeat shows up as its own heading. Exit status 1 if any hit lies in a thread other
than the one named with --own (so a script can refuse to proceed silently).
Usage: prior.py [--own THREAD] KEYWORD [KEYWORD ...]"""
import glob,os,re,sys
args=sys.argv[1:]; own=None
if args[:1]==['--own']: own,args=args[1],args[2:]
here=os.path.dirname(os.path.abspath(__file__)); hits=0
for f in sorted(glob.glob(os.path.join(here,'..','*','README.md'))):
    th=os.path.basename(os.path.dirname(f)); head='(top)'
    for n,l in enumerate(open(f,encoding='utf-8'),1):
        if l.startswith('## '): head=l.strip()[3:][:90]
        for k in args:
            if re.search(re.escape(k),l,re.I):
                if th!=own: hits+=1
                print(f'{th:16s} L{n:<5d} [{k}] under: {head}'); break
print(f'PRIOR: {hits} hit(s) outside {own or "any own thread"}'); sys.exit(1 if hits else 0)
