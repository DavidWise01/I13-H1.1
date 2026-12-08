r"""v0+28 tamper sweep: one copy per row, that row's claimed value moved outside its tolerance; runs the I-13 checker on each.
Alteration: eq -> value + 1; lt -> 1e-17; ap -> value + 1; agree -> value - 1."""
import re,subprocess
txt=open("BOUND.md").read()
lines=txt.split("\n"); idx=[]
inrows=False
for i,l in enumerate(lines):
    if l.strip()=="<!-- ROWS -->": inrows=True; continue
    if l.strip()=="<!-- /ROWS -->": inrows=False; continue
    if inrows and len(l.split("|"))==8: idx.append(i)
res=[]
for k,i in enumerate(idx):
    p=[x.strip() for x in lines[i].split("|")]; op,v=p[4],p[5]
    if op=="eq": nv=str(int(v)+1)
    elif op=="lt": nv="1e-17"
    elif op=="ap": nv=str(float(v)+1)
    else: nv=str(int(v)-1)
    p2=p[:5]+[nv]+p[6:]; L=lines[:]; L[i]=" | ".join(p2)
    fn=f"sweep/BOUND_t{k:02d}.md"; open(fn,"w").write("\n".join(L))
    out=subprocess.run(["python3","bound_check.py",fn],capture_output=True,text=True).stdout
    mm=int(re.search(r"MISMATCHES = (\d+)",out).group(1)); bad=re.findall(r"^OK_(\S+) = 0$",out,re.M)
    steps=int(re.search(r"(\d+) step",out).group(1))
    res.append((p[0],op,v,nv,mm,bad,steps))
caught=sum(1 for r in res if r[4]==1 and r[5]==[r[0]])
with open("sweep/sweep_table.txt","w") as f:
    for r in res: f.write(f"{r[0]:5s} {r[1]:14s} {r[2]:>10s} -> {r[3]:>10s}  mismatches {r[4]}  refused {','.join(r[5])}  steps {r[6]}\n")
    f.write(f"ROWS {len(res)} CAUGHT_EXACTLY_ON_OWN_ROW {caught} TOTAL_STEPS {sum(r[6] for r in res)}\n")
print(open("sweep/sweep_table.txt").read().splitlines()[-1])
for r in res:
    if not (r[4]==1 and r[5]==[r[0]]): print("NOT CLEAN:",r)
