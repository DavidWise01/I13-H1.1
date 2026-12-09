r"""launch (2026-12-09, promoted from psi_mms/mms2.py): admission control for I-13 runs.
Ledger(path, stop, guard, cap=7e6).launch(stem, src, projected) refuses a program whose projection exceeds the per-program cap,
or would push spent + projected + guard past the stop; runs it, keeps stem.out, records measured vs projected."""
import json,os,re,subprocess,sys
I13='/home/claude/i13-h1.1/target/release/i13'
class Ledger:
    def __init__(s,path,stop,guard,cap=7.0e6):
        s.path,s.stop,s.guard,s.cap=path,stop,guard,cap
        s.d=json.load(open(path)) if os.path.exists(path) else {'spent':0,'runs':[]}
    def launch(s,stem,src,projected):
        if projected>s.cap: sys.exit(f'REFUSED {stem}: projected {projected:,.0f} > cap {s.cap:,.0f}')
        if s.d['spent']+projected+s.guard>s.stop: sys.exit(f'REFUSED {stem}: spent {s.d["spent"]:,} + projected {projected:,.0f} + guard {s.guard:,.0f} > stop {s.stop:,.0f}')
        open(stem+'.i13','w').write(src); r=subprocess.run([I13,'run',stem+'.i13'],capture_output=True,text=True); open(stem+'.out','w').write(r.stdout)
        m=re.search(r'(\d+) step',r.stdout); n=int(m.group(1)) if m else int(s.cap)
        s.d['spent']+=n; s.d['runs'].append([stem,n,round(projected)]); json.dump(s.d,open(s.path,'w'),indent=1)
        print(f'{stem}: {n:,} (projected {projected:,.0f}, {n/max(projected,1):.2f}x) spent {s.d["spent"]:,}',flush=True)
        if 'RUN OK' not in r.stdout: sys.exit(stem+' FAILED '+r.stdout[-400:]+r.stderr[-400:])
        return dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)),n
