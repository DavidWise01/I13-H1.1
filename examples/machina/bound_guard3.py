r"""v0+34 incremental guard (v3 2026-12-09: all BOUND*.md pages; one-row forgery pages; duplicate row ids refused). Against HEAD:
 1) BOUND.md checks in full (cheap, ~9k steps);
 2) seal rows (SEAL.md, SEAL_META.md) re-checked only where the row line or its file changed since HEAD;
 3) lint in full: no `ap` row except the frozen legacy R3 (which has its dg twin R3d);
 4) one-digit forgery only on BOUND.md rows added or changed since HEAD: each must be refused on its own row.
All checksums and comparisons run in the house language (bound_check2.py, seal_check.py). Exits non-zero on any failure."""
import re,subprocess,sys,os
def sh(*a): return subprocess.run(a,capture_output=True,text=True).stdout
def head(path):
    pre=subprocess.run(["git","rev-parse","--show-prefix"],capture_output=True,text=True).stdout.strip()
    r=subprocess.run(["git","show","HEAD:"+pre+path],capture_output=True,text=True)
    if r.returncode!=0 and "does not exist" not in r.stderr and "exists on disk, but not in" not in r.stderr: sys.exit("guard: cannot read HEAD ("+r.stderr.strip()+"); refusing rather than treating every row as new")
    if r.returncode!=0 and path=="BOUND.md": sys.exit("guard: BOUND.md missing from HEAD ("+r.stderr.strip()+"); refusing")
    return r.stdout
changed_files={os.path.normpath(os.path.relpath(os.path.join(sh("git","rev-parse","--show-toplevel").strip(),f))) for f in sh("git","diff","HEAD","--name-only").split()}
fail=[];steps=0
def st(o):
    m=re.search(r"(\d+) step",o); return int(m.group(1)) if m else 0
import glob
PAGES=["BOUND.md"]+sorted(glob.glob("BOUND_t_*.md"))   # v3: BOUND.md is the frozen archive; each thread binds on its own page BOUND_t_<thread>.md (other BOUND_*.md names are planted known-bads)
for pg in PAGES:
    o=sh("python3","bound_check2.py",pg); steps+=st(o)
    if re.search(r"MISMATCHES = (\d+)",o).group(1)!="0": fail.append(pg+" does not check")
for page in ["SEAL.md","SEAL_META.md"]:
    if not os.path.exists(page): continue
    old=set(head(page).splitlines())
    for l in open(page).read().splitlines():
        if not re.match(r"[SM]\d\d \|",l): continue
        rid,f=[x.strip() for x in l.split("|")][:2]
        if l in old and os.path.normpath(f) not in changed_files: continue
        o=sh("python3","seal_check.py",page,"--only",rid); steps+=st(o)
        if re.search(r"MISMATCHES = (\d+)",o).group(1)!="0": fail.append(f"{page} {rid} ({f}) does not check")
def rows(txt):
    R=[]
    for blk in re.findall(r"<!-- ROWS -->(.*?)<!-- /ROWS -->",txt,re.S):
        R+=[[x.strip() for x in l.split("|")] for l in blk.strip().splitlines() if len(l.split("|"))==8]
    return R
cur=[];old=set();ids={}
for pg in PAGES:
    rr=rows(open(pg).read()); cur+=rr; old|={" | ".join(r) for r in rows(head(pg))}
    for r in rr: ids.setdefault(r[0],[]).append(pg)
for k,v in ids.items():
    if len(v)>1: fail.append(f"row id {k} appears on more than one page: {v}")
LEGACY={"R3"}
for r in cur:
    if r[4]=="ap" and r[0] not in LEGACY: fail.append(f"lint: {r[0]} is ap (tolerance 0.01 not below one last digit)")
def bump(v): k=max(j for j,ch in enumerate(v) if ch.isdigit()); d=int(v[k]); return v[:k]+str(d+1 if d<9 else d-1)+v[k+1:]
new=[r for r in cur if " | ".join(r) not in old]
if os.environ.get("GUARD_SELFTEST"): ids=set(os.environ["GUARD_SELFTEST"].split(",")); new=[r for r in cur if r[0] in ids]
os.makedirs("sweep4",exist_ok=True)
for r in new:
    if r[4]=="lt" or r[0] in LEGACY: continue   # a ceiling binds a bound; R3 survives one digit by design (twin R3d)
    nv=str(int(r[5])-1) if r[4].startswith("agree") else bump(r[5])
    fr=" | ".join(r[:5]+[nv]+r[6:])
    t=open(ids[r[0]][0]).read().replace(" | ".join(r),fr) if r[4].startswith("agree") else "<!-- ROWS -->\n"+fr+"\n<!-- /ROWS -->\n"
    fn=f"sweep4/G_{r[0]}.md"; open(fn,"w").write(t)
    o=sh("python3","bound_check2.py",fn); steps+=st(o); bad=re.findall(r"^OK_(\S+) = 0$",o,re.M)
    if bad!=[r[0]]: fail.append(f"sweep: {r[0]} survived a one-digit forgery")
    for x in (fn,fn.replace(".md","_check2.i13"),fn.replace(".md","_check2.out")):
        if os.path.exists(x): os.remove(x)
print(f"GUARD3 {'FAIL' if fail else 'PASS'} | new/changed rows forged: {len(new)} | steps {steps}")
for f in fail: print("  ",f)
sys.exit(1 if fail else 0)
