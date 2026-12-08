r"""v0+33 guard: run whenever BOUND.md or SEAL.md changes (installed locally as a git pre-commit hook).
1) BOUND.md checks (I-13), 2) SEAL.md checks (I-13), 3) lint: no `ap` row passes (its 0.01 tolerance is not below one step of a 2-decimal value) except named frozen LEGACY rows that also have a dg twin
   (v0+33 fix: the first version excused any ap row with a dg row on the same variable, and a planted loose row X9 slipped through),
4) one-digit forgery sweep (bound_sweep2.py): every non-ceiling row refused on its own row, except rows that have a dg twin.
Exits non-zero on any failure."""
import re,subprocess,sys
def sh(*a): return subprocess.run(a,capture_output=True,text=True).stdout
fail=[]
o=sh("python3","bound_check2.py","BOUND.md"); m=re.search(r"MISMATCHES = (\d+)",o)
if not m or m.group(1)!="0": fail.append("BOUND.md does not check")
o=sh("python3","seal_check.py","SEAL.md"); m=re.search(r"MISMATCHES = (\d+)",o)
if not m or m.group(1)!="0": fail.append("SEAL.md does not check")
rows=[]
for blk in re.findall(r"<!-- ROWS -->(.*?)<!-- /ROWS -->",open("BOUND.md").read(),re.S):
    rows+=[[x.strip() for x in l.split("|")] for l in blk.strip().splitlines() if len(l.split("|"))==8]
dgs={(r[2],r[3]) for r in rows if r[4]=="dg"}
LEGACY={"R3"}
twinned={r[0] for r in rows if r[4]=="ap" and r[0] in LEGACY and (r[2],r[3]) in dgs}
for r in rows:
    if r[4]=="ap" and r[0] not in twinned: fail.append(f"lint: {r[0]} is ap (tolerance 0.01 not below one last digit) and is not frozen legacy with a dg twin")
import glob,os
for f in glob.glob("sweep2/BOUND_d*"): os.remove(f)   # v0+33: no leftovers from an earlier, longer page
o=sh("python3","bound_sweep2.py")
for l in o.splitlines():
    if l.startswith("SURVIVED:"):
        rid=re.search(r"\('(\S+)'",l).group(1)
        if rid not in twinned: fail.append(f"sweep: {rid} survived a one-digit forgery")
print("GUARD", "FAIL" if fail else "PASS", "| twinned exceptions:", ",".join(sorted(twinned)) or "none")
for f in fail: print("  ",f)
sys.exit(1 if fail else 0)
