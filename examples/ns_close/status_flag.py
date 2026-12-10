"""ns_close v0+1: spend over the 5 review threads, split by each ledger's own "test" flag (launch.py v0+4).
Real side: total from the flag alone; estimates (uo2's pre-#67 crash note) still read from entries. Test side: charged, and
measured = entries neither replayed nor unmeasured. --unflag PATH reads one ledger as if its flag were missing (known-bad).
Python reads and moves text; sums run in I-13 through launch.py."""
import json,glob,os,sys,hashlib
sys.path.insert(0,'../machina'); from launch import Ledger
TH=['ns_review','leak_scale','upwind_order','wide_limiter','runner_steps']
unflag=sys.argv[sys.argv.index('--unflag')+1] if '--unflag' in sys.argv else None
stem=sys.argv[1]
rc=re_=tc=tm=0
for t in TH:
    for f in sorted(glob.glob(f'../{t}/*.json')):
        d=json.load(open(f))
        if not(isinstance(d,dict) and 'spent' in d and 'runs' in d): continue
        test=d.get('test') is True and os.path.relpath(f,'..')!=unflag
        if test:
            tc+=d['spent']; tm+=sum(x[1] for x in d['runs'] if not({'replayed','unmeasured'}&set(map(str,x[3:]))))
        else:
            rc+=d['spent']; last={}
            for x in d['runs']:
                if x[0].startswith('correction_') and len(x)>3 and 'estimate' in str(x[3]): re_+=last[x[0][11:]]+x[1]
                else: last[x[0]]=x[1]
src=f"""// ns_close v0+1 {stem}: ledger sums split by the test flag{' (unflagged: '+unflag+')' if unflag else ''}; literals listed in DERIVED.md
I REALCH <- {rc}
I EST_REAL <- {re_}
I MEAS_REAL <- REALCH - EST_REAL
I TESTCH <- {tc}
I TESTMEAS <- {tm}
I MEAS_GRAND <- MEAS_REAL + TESTMEAS
I CH_GRAND <- REALCH + TESTCH
I V0_MEAS <- 36854625
I DIFF_V0 <- MEAS_GRAND - V0_MEAS
"""
open(stem+'.i13','w').write(src)
Ledger('close_ledger.json',stop=3000,guard=200).launch(stem,src,150)
