"""close_audit v0: for each DEAD row on BOUND_t_<thread>.md, the README lines that mention its id as a whole word (bound-row lines excluded).
Prints one '// ID: n line(s) | first line' per DEAD row, then MENTIONED / DEAD counts. Text check only."""
import re,sys
th=sys.argv[1]
rows=[[x.strip() for x in l.split('|')] for l in open(f'../machina/BOUND_t_{th}.md')]
dead=[p[0] for p in rows if len(p)==8 and re.match(r'[A-Z]+\d+$',p[0]) and p[6]=='DEAD']
lines=open(f'../{th}/README.md').read().splitlines()
m=0
for d in dead:
    hit=[l for l in lines if re.search(rf'\b{d}\b',l) and not re.match(rf'^{d} \|',l)]
    m+=bool(hit); print(f'// {d}: {len(hit)} line(s) | {hit[0][:150] if hit else "-"}')
print(f'DEAD = {len(dead)}\nMENTIONED = {m}')
