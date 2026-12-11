r"""v0+34 incremental guard (v3 2026-12-09: all BOUND*.md pages; one-row forgery pages; duplicate row ids refused.
 v4 2026-12-09: 5) HANDCOPY: a new/changed row whose evidence program types a 10+-digit decimal on a scalar line is refused unless DERIVED.md lists the row or the program (handcopy.py; GUARD_DERIVED overrides the page, for known-bads);
 6) every BOUND_t_<thread>.md needs specs/<thread>.json, and when the page or its spec changed, chain_tool must report every row and every link holding;
 7) the check files written for thread pages are removed;
 8) (ns_close v0+2) ledger_guard.py: a ledger with a 'replayed' entry must carry "test": true;
 9) (close_audit v0+2) closing_gate.py --all: every closed thread passes closing_check.py). Against HEAD:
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
import resolution   # toolfix v0+1: refuse unguardable new rows at bind time, before the sweep spends on them
for rid in resolution.check(new): fail.append(f"bind: {rid} has a last digit below double resolution; no one-digit forgery can be seen")
if os.environ.get("GUARD_BINDONLY"):   # toolfix v0+1: stop after the bind check (tests), before any machine step
    [print("  ",f) for f in fail]; print(f"BIND_CHECKED = {len(new)}\nBIND_REFUSED = {sum(f.startswith('bind:') for f in fail)}"); sys.exit(1 if fail else 0)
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
# v4: 5) hand copies on new/changed rows
import handcopy
for rid,prog,h in handcopy.check(new,os.environ.get("GUARD_DERIVED")):
    fail.append(f"HANDCOPY: row {rid} reads {prog}, which types {len(h)} long decimal(s) (line {h[0][0]}: {h[0][1]}); list it in DERIVED.md or read it from its file")
# v4: 6) a spec per thread page, run when the page or the spec changed
import glob as _g
for pg in sorted(_g.glob("BOUND_t_*.md")):
    th=pg[len("BOUND_t_"):-3]; sp=f"specs/{th}.json"
    if not os.path.exists(sp): fail.append(f"SPEC: {pg} has no {sp}"); continue
    if open(pg).read()!=head(pg) or open(sp).read()!=head(sp):
        o=sh("python3","chain_tool.py",sp,f"sweep4/spec_{th}"); steps+=st(o)
        g=lambda k: re.search(rf"^{k} = (\S+)$",o,re.M)
        if not (g("A_ALL") and g("A_ALL").group(1)==g("A_OF").group(1) and g("B_ALL").group(1)==g("B_OF").group(1)):
            fail.append(f"SPEC: {sp} does not hold (rows {g('A_ALL') and g('A_ALL').group(1)}/{g('A_OF') and g('A_OF').group(1)}, links {g('B_ALL') and g('B_ALL').group(1)}/{g('B_OF') and g('B_OF').group(1)})")
        for x in (f"sweep4/spec_{th}.i13",f"sweep4/spec_{th}.out"):
            if os.path.exists(x): os.remove(x)
# v4 (ns_close v0+2): 8) the ledger rule: a ledger with a 'replayed' entry must carry "test": true
o=sh("python3","ledger_guard.py")
for l in o.splitlines():
    if l.startswith("// REFUSE"): fail.append("LEDGER: "+l[3:])
# v4 (close_audit v0+2): 9) every closed thread (line-start '## Closing table') passes closing_check.py
o=sh("python3","closing_gate.py","--all")
for l in o.splitlines():
    if l.startswith("// REFUSE"): fail.append("CLOSING: "+l[3:])
# v4: 7) remove the check files written next to thread pages
for x in _g.glob("BOUND_t_*_check2.*"): os.remove(x)
print(f"GUARD4 {'FAIL' if fail else 'PASS'} | new/changed rows forged: {len(new)} | steps {steps}")
for f in fail: print("  ",f)
sys.exit(1 if fail else 0)
