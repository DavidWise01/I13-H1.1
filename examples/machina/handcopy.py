"""handcopy: find numbers typed by hand into evidence programs (guard v4 rule; 2026-12-09).
A row's evidence program is its .out file's .i13. Scalar lines only (I NAME <- expr, not array literals); a decimal with >= 10 digits after the point is a hit.
Programs whose first 3 lines mention 'generated' or 'chain_tool' are exempt (their numbers are read from files by the generator).
A hit is allowed only if DERIVED.md lists the row id or the program's file name. Usage: python3 handcopy.py [--report] (report mode scans every bound row)."""
import re,os,glob,sys
here=os.path.dirname(os.path.abspath(__file__))
DEC=re.compile(r'(?<![\w.])\d+\.\d{10,}')
# mathematical constants typed as constants are not copies of data: pi, e, ln 2, sqrt 2 (matched on their first 10 decimals)
CONST=('3.1415926535','2.7182818284','0.6931471805','1.4142135623')
def rows_all():
    out=[]
    for pg in [os.path.join(here,'BOUND.md')]+sorted(glob.glob(os.path.join(here,'BOUND_t_*.md'))):
        for blk in re.findall(r"<!-- ROWS -->(.*?)<!-- /ROWS -->",open(pg).read(),re.S):
            for l in blk.strip().splitlines():
                p=[x.strip() for x in l.split('|')]
                if len(p)==8: out.append(p)
    return out
def listed(rid,derived_path=None,prog=None):
    t=open(derived_path or os.path.join(here,'DERIVED.md')).read()
    if prog and os.path.basename(prog) in t: return True
    return re.search(r'(^|[\s|(,])'+re.escape(rid)+r'([\s|),]|$)',t,re.M) is not None
def hits(row):
    prog=os.path.normpath(os.path.join(here,re.sub(r'\.out$','.i13',row[2])))
    if not os.path.exists(prog): return prog,None
    lines=open(prog).read().splitlines()
    if any(('generated' in l.lower()) or ('chain_tool' in l) for l in lines[:3]): return prog,[]
    h=[]
    for n,l in enumerate(lines,1):
        m=re.match(r'\s*I\s+\w+\s*<-\s*(.*)$',l)
        if not m or m.group(1).lstrip().startswith('['): continue
        for d in DEC.findall(m.group(1)):
            if not d.startswith(CONST): h.append((n,d))
    return prog,h
def check(rowlist,derived_path=None):
    bad=[]
    for r in rowlist:
        prog,h=hits(r)
        if h and not listed(r[0],derived_path,prog): bad.append((r[0],os.path.relpath(prog,here),h))
    return bad
if __name__=='__main__' and '--report' in sys.argv:
    allr=rows_all(); bad=check(allr); seen=0
    for r in allr:
        prog,h=hits(r)
        if h: seen+=1
    print(f'rows {len(allr)} | rows whose program has typed long decimals: {seen} | of those NOT in DERIVED.md: {len(bad)}')
    for rid,prog,h in bad: print(f'  {rid}: {prog} lines {[n for n,_ in h][:6]} e.g. {h[0][1]}')
