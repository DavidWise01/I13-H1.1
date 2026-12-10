r"""closing_check (fine_step v0+2, 2026-12-10): check a thread's closing table against its bound page.
Usage: python3 closing_check.py THREAD [README] [BOUND_PAGE]. The closing section is everything from the LAST line starting '## Closing table' to the end (v0+1; v0 read the first).
Exit 0 only if every DEAD row id on BOUND_t_<thread>.md appears there as '- ID: <reason of 20+ chars>' and the section's line
'**Stamps:** R rows, L LIT, A AMBER, D DEAD' matches the page. Text check only; prints KEY = value lines."""
import re,sys,os
th=sys.argv[1]; rd=sys.argv[2] if len(sys.argv)>2 else f'../{th}/README.md'
# v0+2 (close_audit v0+3): optional third argument, the bound page to read (closing_gate --staged passes the index copy)
bp=sys.argv[3] if len(sys.argv)>3 else f'BOUND_t_{th}.md'
rows=[[x.strip() for x in l.split('|')] for l in open(bp)]
rows=[p for p in rows if len(p)==8 and re.match(r'[A-Z]+\d+$',p[0])]
c={s:sum(p[6]==s for p in rows) for s in ('LIT','AMBER','DEAD')}
# v0+1 (close_audit): read the LAST closing section, so an appended standard block wins
txt=open(rd).read(); i=txt.rfind('\n## Closing table'); sec=txt[i:] if i>=0 else ''
dead=[p[0] for p in rows if p[6]=='DEAD']; listed=[d for d in dead if re.search(rf'^- {d}: .{{20,}}',sec,re.M)]
m=re.search(r'\*\*Stamps:\*\* (\d+) rows, (\d+) LIT, (\d+) AMBER, (\d+) DEAD',sec)
counts_ok=int(bool(m) and tuple(map(int,m.groups()))==(len(rows),c['LIT'],c['AMBER'],c['DEAD']))
for d in dead:
    if d not in listed: print(f'// MISSING reason for {d}')
print(f'ROWS = {len(rows)}\nLIT = {c["LIT"]}\nAMBER = {c["AMBER"]}\nDEAD = {c["DEAD"]}\nDEAD_LISTED = {len(listed)}\nCOUNTS_MATCH = {counts_ok}\nSECTION_FOUND = {int(i>=0)}')
sys.exit(0 if i>=0 and counts_ok and len(listed)==len(dead) else 1)
