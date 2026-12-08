r"""v0+33 seal known-bads. K1: each cited file copied with one digit in its last digit-bearing line changed -> its own row must refuse.
K2: one file with two neighbouring different bytes swapped -> weighted checksum refuses, plain byte-sum (control) is unchanged.
K3: each seal row's value changed in its last digit -> refused. Every checksum and comparison runs in I-13 via seal_check.py."""
import re,subprocess
rows=[[x.strip() for x in l.split("|")] for l in open("SEAL.md").read().splitlines() if re.match(r"S\d\d \|",l)]
def run(*a):
    o=subprocess.run(["python3","seal_check.py",*a],capture_output=True,text=True).stdout
    return int(re.search(r"MISMATCHES = (\d+)",o).group(1)),int(re.search(r"(\d+) step",o).group(1)),o
rep=[];tot=0
k1=0
for rid,f,_,v,_ in rows:
    b=bytearray(open(f,"rb").read()); lines=b.split(b"\n"); i=max(j for j,l in enumerate(lines) if re.search(rb"\d",l))
    off=sum(len(l)+1 for l in lines[:i]); k=off+max(m.start() for m in re.finditer(rb"\d",lines[i])); d=b[k]-48; b[k]=48+(d+1 if d<9 else d-1)
    p=f"sweep3/{rid}_k1.bin"; open(p,"wb").write(b); mm,st,_=run("SEAL.md","--only",rid,"--swap",rid,p); tot+=st; k1+=(mm==1)
    rep.append(f"K1 {rid} {f}: byte {k} '{chr(48+d)}'->'{chr(b[k])}'  refused={mm==1}  steps {st}")
k3=0
txt=open("SEAL.md").read()
for rid,f,_,v,_ in rows:
    nv=v[:-1]+str((int(v[-1])+1) if v[-1]!="9" else 8); t=txt.replace(f"{rid} | {f} | ck | {v} |",f"{rid} | {f} | ck | {nv} |")
    p=f"sweep3/SEAL_{rid}_k3.md"; open(p,"w").write(t); mm,st,_=run(p,"--only",rid); tot+=st; k3+=(mm==1)
    rep.append(f"K3 {rid}: {v}->{nv}  refused={mm==1}  steps {st}")
# K2: neighbour swap in rad75.out, with the plain-sum control
rid=[r for r in rows if r[1].endswith("rad75.out")][0][0]; f=[r for r in rows if r[0]==rid][0][1]
b=bytearray(open(f,"rb").read()); k=next(j for j in range(len(b)//2,len(b)-1) if b[j]!=b[j+1] and chr(b[j]).isdigit() and chr(b[j+1]).isdigit())
b[k],b[k+1]=b[k+1],b[k]; p=f"sweep3/{rid}_k2.bin"; open(p,"wb").write(b)
mm,st,o=run("SEAL.md","--only",rid,"--swap",rid,p,"--plain"); tot+=st; ps_bad=re.search(r"PS_\S+ = (\d+)",o).group(1); ck_bad=re.search(r"CK_\S+ = (\d+)",o).group(1)
_,st2,o2=run("SEAL.md","--only",rid,"--plain"); tot+=st2; ps_ok=re.search(r"PS_\S+ = (\d+)",o2).group(1)
rep.append(f"K2 {rid} {f}: bytes {k},{k+1} swapped  weighted refused={mm==1} (ck {ck_bad})  plain sum altered {ps_bad} vs original {ps_ok}: control_blind={ps_bad==ps_ok}")
rep.append(f"K1_REFUSED {k1}/{len(rows)}  K3_REFUSED {k3}/{len(rows)}  TOTAL_STEPS {tot}")
open("sweep3/seal_sweep.txt","w").write("\n".join(rep)+"\n"); print("\n".join(rep[-2:]))
