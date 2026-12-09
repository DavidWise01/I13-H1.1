# tripstats v0 (2026-12-09): baselines for calls, read from trip logs, never from memory.
# v0.2 2026-12-09: coolfrom reads the last 'cooled from' line; v0.1 read the first and would have reported the best snapshot for COOLFROM=last trips.
# v0.1 2026-12-09: adds 'last' (last hot snapshot) and 'coolfrom' (score of the snapshot the cool leg started from).
#   'cooled' keeps its v0 meaning: the score the WARM leg started from (best cool file).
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
        cf=re.findall(r'cooled from \S+ \(score (\d+)',t)  # v0.2: the LAST such line (a COOLFROM=last log has two)
        rows.append(dict(trip=log.split('/')[-2],well=D.rstrip('/').split('/')[-1],start=int(start.group(1)) if start else None,
                         low=min(h),hotbest=max(h),last=h[-1],coolfrom=int(cf[-1]) if cf else None,cooled=int(cool.group(1)) if cool else None,end=int(end.group(2)) if end else None))
for r in rows: print(r)
for k in ['low','hotbest','last','coolfrom','cooled','end']:
    v=[r[k] for r in rows if r[k] is not None]
    if v: print(f'{k}: n={len(v)} median={st.median(v)} mean={st.mean(v):.2f}')
d=[r['end']-r['start'] for r in rows if r['end'] and r['start']]
if d: print(f'end-start: n={len(d)} median={st.median(d)} mean={st.mean(d):.2f} climbs={sum(1 for x in d if x>0)}')
