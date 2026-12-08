r"""v0+32 one-digit tamper sweep: one copy per row, that row's value changed in its LAST written digit
(dg, ap: last digit +1, or -1 if it is 9; eq: last digit +1, or -1 if 9; agree: count - 1); lt rows excluded (a ceiling binds a bound,
not a value). Runs the I-13 checker (bound_check2.py) on each copy."""
import re,subprocess
txt=open("BOUND.md").read(); lines=txt.split("\n"); idx=[]; inrows=False
for i,l in enumerate(lines):
    if l.strip()=="<!-- ROWS -->": inrows=True; continue
    if l.strip()=="<!-- /ROWS -->": inrows=False; continue
    if inrows and len(l.split("|"))==8: idx.append(i)
def bump(v):
    k=max(j for j,ch in enumerate(v) if ch.isdigit()); d=int(v[k]); nd=d+1 if d<9 else d-1
    return v[:k]+str(nd)+v[k+1:]
res=[]
for n,i in enumerate(idx):
    p=[x.strip() for x in lines[i].split("|")]; op,v=p[4],p[5]
    if op=="lt": res.append((p[0],op,v,"-",None,[],0)); continue
    nv=str(int(v)-1) if op.startswith("agree") else bump(v)
    L=lines[:]; L[i]=" | ".join(p[:5]+[nv]+p[6:]); fn=f"sweep2/BOUND_d{n:02d}.md"; open(fn,"w").write("\n".join(L))
    out=subprocess.run(["python3","bound_check2.py",fn],capture_output=True,text=True).stdout
    mm=int(re.search(r"MISMATCHES = (\d+)",out).group(1)); bad=re.findall(r"^OK_(\S+) = 0$",out,re.M); steps=int(re.search(r"(\d+) step",out).group(1))
    res.append((p[0],op,v,nv,mm,bad,steps))
done=[r for r in res if r[4] is not None]; caught=[r for r in done if r[4]==1 and r[5]==[r[0]]]
with open("sweep2/sweep_table.txt","w") as f:
    for r in res: f.write(f"{r[0]:5s} {r[1]:12s} {r[2]:>11s} -> {r[3]:>11s}  mismatches {r[4]}  refused {','.join(r[5])}  steps {r[6]}\n")
    f.write(f"ROWS {len(res)} TAMPERED {len(done)} EXCLUDED_LT {len(res)-len(done)} CAUGHT_EXACTLY_ON_OWN_ROW {len(caught)} TOTAL_STEPS {sum(r[6] for r in res)}\n")
print(open("sweep2/sweep_table.txt").read().splitlines()[-1])
for r in done:
    if not (r[4]==1 and r[5]==[r[0]]): print("SURVIVED:",r[:6])
