r"""v0+33 two-line forgeries: each copy changes TWO rows (last digit) at once; the I-13 checker must report MISMATCHES = 2 naming both."""
import re,subprocess
pairs=[("L0a","T33"),("T10","T11"),("T20","T21"),("R3d","T1"),("T24","T28"),("L2","T32")]
txt=open("BOUND.md").read(); lines=txt.split("\n"); res=[]; tot=0
def bump(v): k=max(j for j,ch in enumerate(v) if ch.isdigit()); d=int(v[k]); return v[:k]+str(d+1 if d<9 else d-1)+v[k+1:]
for a,b in pairs:
    L=lines[:]
    for i,l in enumerate(L):
        p=[x.strip() for x in l.split("|")]
        if len(p)==8 and p[0] in (a,b): p[5]=bump(p[5]); L[i]=" | ".join(p)
    fn=f"sweep3/BOUND_pair_{a}_{b}.md"; open(fn,"w").write("\n".join(L))
    o=subprocess.run(["python3","bound_check2.py",fn],capture_output=True,text=True).stdout
    mm=int(re.search(r"MISMATCHES = (\d+)",o).group(1)); bad=sorted(re.findall(r"^OK_(\S+) = 0$",o,re.M)); st=int(re.search(r"(\d+) step",o).group(1)); tot+=st
    res.append(f"{a}+{b}: mismatches {mm} refused {','.join(bad)} both_named={bad==sorted([a,b])} steps {st}")
res.append(f"PAIRS {len(pairs)} BOTH_NAMED {sum('both_named=True' in r for r in res)} TOTAL_STEPS {tot}")
open("sweep3/pair_sweep.txt","w").write("\n".join(res)+"\n"); print("\n".join(res))
