r"""v0+34: recompute SEAL_META.md values through the house language (seal_check.py) after an intended change."""
import re,subprocess
t=open("SEAL_META.md").read(); b=re.sub(r"(M\d\d \| \S+ \| ck \| )\d+",r"\g<1>0",t); open("_meta_boot.md","w").write(b)
subprocess.run(["python3","seal_check.py","_meta_boot.md"],capture_output=True)
ck=dict(re.findall(r"^CK_(M\d+) = (\d+)$",open("_meta_boot_check.out").read(),re.M))
t=re.sub(r"(M\d\d) \| (\S+) \| ck \| \d+",lambda m:f"{m.group(1)} | {m.group(2)} | ck | {ck[m.group(1)]}",t); open("SEAL_META.md","w").write(t)
import os; [os.remove(f) for f in ("_meta_boot.md","_meta_boot_check.i13","_meta_boot_check.out")]
print("resealed",len(ck))
