# SHAPE GAUGE v0 (2026-12-02): soundness + effect of the torus shape ceiling (torus_bounder_v0p2.i13) on exactly solved chains.
# usage: python3 shape_gauge.py <L> <n> <count> <seed> <H fraction>
import random, subprocess, re, sys
HERE='/home/claude/i13-h1.1/bench/protein_folding'; I13=HERE+'/../../target/release/i13'
src=open(HERE+'/ceiling_gauge.py').read(); exec(src[:src.index('def ceilings')]); HERE='/home/claude/i13-h1.1/bench/protein_folding'; I13=HERE+'/../../target/release/i13'
def ceil2(seq,L):
    ha=", ".join("1" if c=="H" else "0" for c in seq)
    p=open(HERE+"/bounder.i13").read().split("I N1C <-")[0]+f"I TL <- {L}\nI HSEQ <- [{ha}]\nI TN <- {len(seq)}\n"
    p+=open(HERE+"/torus_bounder.i13").read()+open(HERE+"/torus_bounder_v0p1.i13").read()+open(HERE+"/torus_bounder_v0p2.i13").read()
    open('/tmp/sg.i13','w').write(p);o=subprocess.run([I13,'run','/tmp/sg.i13'],capture_output=True,text=True).stdout
    g=lambda k:int(re.search(rf'^{k} = (-?\d+)',o,re.M).group(1));return g('TORUS_CEILING_V1'),g('TORUS_CEILING_V2'),g('SHAPE_CEILING')
L,n,cnt,seed,ph=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]);r=random.Random(seed)
unsound=helps=tight1=tight2=0;rows=0;gain=0
for _ in range(cnt):
    s=''.join('H' if r.random()<ph else 'P' for _ in range(n))
    if s.count('H')<2: continue
    e=exact(s,L);c1,c2,sh=ceil2(s,L);rows+=1
    if c2<e: unsound+=1;print('UNSOUND',s,e,c2)
    if c2<c1: helps+=1;gain+=c1-c2
    tight1+=c1==e;tight2+=c2==e
print(f'L={L} n={n} pH={ph} chains={rows}: unsound {unsound} | shape lowers the ceiling on {helps} (total {gain} points) | tight before {tight1}, after {tight2}')
