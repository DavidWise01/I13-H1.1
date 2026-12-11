r"""resolution (toolfix v0+1, 2026-12-11): the bind-time resolution test. A bound value whose last digit can change without
changing the parsed double cannot be guarded: the sweep's one-digit forgery (bump, which edits the LAST digit) is invisible.
unguardable(v) is True for such a value. check(rows) returns the ids of 'dg' rows that fail. Text check, no machine steps.
Usage as a script: python3 resolution.py   (reports every bound row that fails; informational)"""
import re,glob
def unguardable(v):
    if not re.fullmatch(r'-?\d+\.\d+',v): return False
    return any(float(v[:-1]+d)==float(v) for d in '0123456789' if d!=v[-1])
def check(rows): return [r[0] for r in rows if len(r)>5 and r[4]=='dg' and unguardable(r[5])]
if __name__=='__main__':
    allr=[]
    for pg in sorted(glob.glob('BOUND*.md')):
        for blk in re.findall(r'<!-- ROWS -->(.*?)<!-- /ROWS -->',open(pg).read(),re.S):
            allr+=[[x.strip() for x in l.split('|')] for l in blk.strip().splitlines() if l.count('|')==7]
    bad=check(allr)
    print(f"ROWS = {len(allr)}\nUNGUARDABLE = {len(bad)}"); [print('// '+b) for b in bad]
