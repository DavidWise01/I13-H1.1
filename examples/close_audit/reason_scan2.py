"""close_audit v0 scan 2: map each DEAD row to its call label through the row's own description (the first token like C3, E1, O1b, U3
after the thread name and optional version), then look in that version's README block (from its '## vX ·' heading to the next '## v')
for a line naming the label and the word DEAD. Prints '// ID label vX: n | first line', then FOUND / DEAD. Text check only."""
import re,sys
th=sys.argv[1]
rows=[[x.strip() for x in l.split('|')] for l in open(f'../machina/BOUND_t_{th}.md')]
dead=[p for p in rows if len(p)==8 and re.match(r'[A-Z]+\d+$',p[0]) and p[6]=='DEAD']
txt=open(f'../{th}/README.md').read().splitlines()
def block(ver):
    hd=re.compile(rf'^## {re.escape(ver)} ·'); out=[];on=False
    for l in txt:
        if l.startswith('## v'): on=bool(hd.match(l))
        elif on: out.append(l)
    return out
found=0
for p in dead:
    ver=p[7].split()[-1]; m=re.match(rf'{th} (?:v0(?:\+\d+)? )?([A-Z]+\d+[a-z]?)\b',p[1]); lab=m.group(1) if m else '?'
    hit=[l for l in block(ver) if re.search(rf'(?<![\w+]){re.escape(lab)}(?![\w])',l) and 'DEAD' in l]
    found+=bool(hit); print(f'// {p[0]} {lab} {ver}: {len(hit)} | {hit[0][:140] if hit else "-"}')
print(f'DEAD = {len(dead)}\nFOUND = {found}')
