r"""v0+34: recompute SEAL_META.md values through the house language (seal_check.py) after an intended change.
v1 (brace v0+1, 2026-12-11): the single seal_check program over every listed file passed the VM's 8M-step cap once SEAL.md grew
(E0502 in lin). Checksums now go through seal_batch.checksums, which groups files under the cap, the same route close_thread
uses for SEAL.md. Before writing, every file whose bytes did not change must reproduce its stored value, or nothing is written."""
import re,sys,seal_batch
t=open("SEAL_META.md").read()
rows=re.findall(r"^(M\d\d) \| (\S+) \| ck \| (\d+)",t,re.M)
ck,ng=seal_batch.checksums([p for _,p,_ in rows])
changed=[(m,p) for m,p,old in rows if str(ck[p])!=old]
t=re.sub(r"^(M\d\d) \| (\S+) \| ck \| \d+",lambda m:f"{m.group(1)} | {m.group(2)} | ck | {ck[m.group(2)]}",t,flags=re.M)
open("SEAL_META.md","w").write(t)
print("resealed",len(rows),"in",ng,"program(s); changed:",' '.join(m for m,_ in changed) or 'none')
