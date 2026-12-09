# tripstats v0 (2026-12-09): baselines for calls, read from trip logs, never from memory.
# Usage: python3 tripstats.py DIR [DIR...]  -> per trip: start score, hot low, best hot snapshot, cooled, end; then medians/means.
import sys,re,glob,statistics as st
rows=[]
for D in sys.argv[1:]:
    for log in sorted(glob.glob(f'{D}/*/log.txt')):
        t=open(log).read()
        hot=re.search(r'hot snapshot scores in order: ([\d ]+)',t)
        if not hot: continue
        h=[int(x) for x in hot.group(1).split()]
        cool=re.search(r'warmed from \S+ \(score (\d+)\)',t); end=re.search(r'TRIP-LOG: end (\S+) family (\d+)',t)
        start=re.search(r'TRIP-LOG: start \S+ family (\d+)',t)
        rows.append(dict(trip=log.split('/')[-2],well=D.rstrip('/').split('/')[-1],start=int(start.group(1)) if start else None,
                         low=min(h),hotbest=max(h),cooled=int(cool.group(1)) if cool else None,end=int(end.group(2)) if end else None))
for r in rows: print(r)
for k in ['low','hotbest','cooled','end']:
    v=[r[k] for r in rows if r[k] is not None]
    if v: print(f'{k}: n={len(v)} median={st.median(v)} mean={st.mean(v):.2f}')
d=[r['end']-r['start'] for r in rows if r['end'] and r['start']]
if d: print(f'end-start: n={len(d)} median={st.median(d)} mean={st.mean(d):.2f} climbs={sum(1 for x in d if x>0)}')
