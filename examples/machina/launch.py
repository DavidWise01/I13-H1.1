r"""launch (2026-12-09, promoted from psi_mms/mms2.py): admission control for I-13 runs.
Ledger(path, stop, guard, cap=7e6).launch(stem, src, projected) refuses a program whose projection exceeds the per-program cap,
or would push spent + projected + guard past the stop; runs it, keeps stem.out, records measured vs projected.
v0+1 (2026-12-10, leak_scale A): post-run check(). A run measured over 1.5x its projection, or a ledger spent past its stop,
turns the ledger red (reason saved in the file); a red ledger refuses every launch until reprice(note) records an override.
replay(stem, n, projected) writes a past entry without running it (for known-bads). Measured per-node price note:
Arakawa J + e2 at one node of the swirl grid is about 3.4k steps (ns_review v0+5)."""
import json,os,re,subprocess,sys
I13='/home/claude/i13-h1.1/target/release/i13'
class Ledger:
    def __init__(s,path,stop,guard,cap=7.0e6):
        s.path,s.stop,s.guard,s.cap=path,stop,guard,cap
        s.d=json.load(open(path)) if os.path.exists(path) else {'spent':0,'runs':[]}
    def save(s): json.dump(s.d,open(s.path,'w'),indent=1)
    def check(s,stem):
        r=[x for x in s.d['runs'] if x[0]==stem][-1]; why=[]
        if r[1]>1.5*max(r[2],1): why.append(f'{stem} measured {r[1]:,} = {r[1]/max(r[2],1):.2f}x its projection {r[2]:,}')
        if s.d['spent']>s.stop: why.append(f'spent {s.d["spent"]:,} > stop {s.stop:,.0f}')
        if why: s.d['red']='; '.join(why); s.save(); print('RED:',s.d['red'],flush=True); return 'red'
        return 'green'
    def replay(s,stem,n,projected):
        s.d['spent']+=n; s.d['runs'].append([stem,n,round(projected),'replayed']); s.save(); return s.check(stem)
    def reprice(s,note):
        s.d.setdefault('repriced',[]).append([s.d.pop('red',None),note]); s.save()
    def launch(s,stem,src,projected):
        if s.d.get('red'): sys.exit(f'REFUSED {stem}: ledger red ({s.d["red"]}); reprice() first')
        if projected>s.cap: sys.exit(f'REFUSED {stem}: projected {projected:,.0f} > cap {s.cap:,.0f}')
        if s.d['spent']+projected+s.guard>s.stop: sys.exit(f'REFUSED {stem}: spent {s.d["spent"]:,} + projected {projected:,.0f} + guard {s.guard:,.0f} > stop {s.stop:,.0f}')
        open(stem+'.i13','w').write(src); r=subprocess.run([I13,'run',stem+'.i13'],capture_output=True,text=True); open(stem+'.out','w').write(r.stdout)
        m=re.search(r'(\d+) step',r.stdout); n=int(m.group(1)) if m else int(s.cap)
        s.d['spent']+=n; s.d['runs'].append([stem,n,round(projected)]); s.save()
        print(f'{stem}: {n:,} (projected {projected:,.0f}, {n/max(projected,1):.2f}x) spent {s.d["spent"]:,}',flush=True)
        s.check(stem)
        if 'RUN OK' not in r.stdout: sys.exit(stem+' FAILED '+r.stdout[-400:]+r.stderr[-400:])
        return dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)),n
