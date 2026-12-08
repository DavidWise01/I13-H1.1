r"""v0+33 seal checker. Python only reads SEAL.md rows and hands each cited file's bytes to the house language;
the weighted checksum C = sum (i+1)*b_i mod 1000000007, the plain control sum, and every comparison run in I-13.
Usage: seal_check.py PAGE [--only RID] [--swap RID PATH] [--plain]   (--swap: read RID's bytes from PATH instead; for known-bads)"""
import re,sys,subprocess
args=sys.argv[1:]; page=args[0]; only=None; swap={}
if "--only" in args: only=args[args.index("--only")+1]
plain="--plain" in args
if "--swap" in args: k=args.index("--swap"); swap[args[k+1]]=args[k+2]
rows=[]
for blk in re.findall(r"<!-- SEAL -->(.*?)<!-- /SEAL -->",open(page).read(),re.S):
    for ln in blk.strip().splitlines():
        p=[x.strip() for x in ln.split("|")]
        if len(p)==5: rows.append(p)   # id | file | ck | value | earned
if only: rows=[r for r in rows if r[0]==only]
L=["// seal_check: generated from "+page,"I P <- 1000000007",
"def lin(I A, I i, I hi, I acc) { if i >= hi { -> acc } -> lin(A, i + 1, hi, (acc + (i + 1) * A[i]) % P) }",
"def ck(I A, I lo, I hi) { if hi - lo <= 32 { -> lin(A, lo, hi, 0) } I mid <- lo + (hi - lo - (hi - lo) % 2) / 2 -> (ck(A, lo, mid) + ck(A, mid, hi)) % P }",
"def plin(I A, I i, I hi, I acc) { if i >= hi { -> acc } -> plin(A, i + 1, hi, acc + A[i]) }",
"def ps(I A, I lo, I hi) { if hi - lo <= 32 { -> plin(A, lo, hi, 0) } I mid <- lo + (hi - lo - (hi - lo) % 2) / 2 -> ps(A, lo, mid) + ps(A, mid, hi) }"]
oks=[]
for rid,f,op,v,earned in rows:
    b=open(swap.get(rid,f),"rb").read()
    L.append(f"I B_{rid} <- [{', '.join(str(x) for x in b)}]")
    L.append(f"I CK_{rid} <- ck(B_{rid}, 0, {len(b)})")
    if plain: L.append(f"I PS_{rid} <- ps(B_{rid}, 0, {len(b)})")
    L.append(f"I OK_{rid} <- 0"); L.append(f"if CK_{rid} == {v} {{ OK_{rid} <- 1 }}"); oks.append(f"OK_{rid}")
L.append(f"I ROWS <- {len(rows)}"); L.append("I CONFIRMED <- "+(" + ".join(oks) if oks else "0")); L.append("I MISMATCHES <- ROWS - CONFIRMED")
prog=page.replace(".md","_check.i13"); open(prog,"w").write("\n".join(L)+"\n")
r=subprocess.run(["/home/claude/i13-h1.1/target/release/i13","run",prog],capture_output=True,text=True)
out=r.stdout or r.stderr; open(prog.replace(".i13",".out"),"w").write(out)
print(out.splitlines()[0]); print("\n".join(l for l in out.splitlines() if l.startswith(("ROWS","CONFIRMED","MISMATCHES","CK_","PS_")) or (l.startswith("OK_") and l.endswith("= 0"))))
