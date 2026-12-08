r"""v0+32: bound_check2 = bound_check + op dg (agrees to the digits stated, tolerance computed in I-13) + plain decimals (no exponents). Reads BOUND.md rows and the saved outputs; every comparison, tally and decode runs in I-13 (bound_check.i13)."""
import re,sys,subprocess
from decimal import Decimal
def dec(x):
    d=Decimal(str(float(x))) if ('e' in x.lower()) else Decimal(x)
    t=format(d,'f')
    return t if t not in ('-0',) else '0'
page=sys.argv[1]; txt=open(page).read()
rows=[]
for blk in re.findall(r"<!-- ROWS -->(.*?)<!-- /ROWS -->",txt,re.S):
    for ln in blk.strip().splitlines():
        p=[x.strip() for x in ln.split("|")]
        if len(p)==8: rows.append(p)
def val(f,var):
    t=open(f).read(); m=re.search(rf"^{re.escape(var)} = (\S+)$",t,re.M); return m.group(1)
def series(f,prefix):
    t=open(f).read(); return [(k,v) for k,v in re.findall(rf"^({re.escape(prefix)}V\d_C\d) = (\S+)$",t,re.M)]
lines=["// bound_check: generated from "+page+"; comparisons, decodes and tallies below run in the house language."]
lines.append("def absd(I a) { if a < 0 { -> 0 - a } -> a }")
lines.append("def idiv(I a, I b) { -> (a - a % b) / b }")
lines.append("def tenneg(I d, I acc) { if d <= 0 { -> acc } -> tenneg(d - 1, acc / 10) }")
lines.append("def okrow(I x, I c, I op, I d) { if op == 0 { if x == c { -> 1 } -> 0 } if op == 1 { if x < c { -> 1 } -> 0 } if op == 3 { if absd(x - c) <= tenneg(d, 1) / 2 { -> 1 } -> 0 } if absd(x - c) <= 0.01 { -> 1 } -> 0 }")
# agreement decoders
lines.append("def ag_finder(I A, I k, I c) { if k >= 30 { -> c } if idiv(A[k], 100) % 10 == 1 { -> ag_finder(A, k + 1, c + 1) } -> ag_finder(A, k + 1, c) }")
lines.append("def ag_clk(I A, I B, I k, I c) { if k >= 30 { -> c } I s1 <- idiv(A[k], 100000)  I t1 <- idiv(A[k], 1000) % 100  I s2 <- idiv(B[k], 1000000) % 1000  I t2 <- idiv(B[k], 1000) % 1000\n  if s1 == s2 { if t1 == t2 { -> ag_clk(A, B, k + 1, c + 1) } } -> ag_clk(A, B, k + 1, c) }")
lines.append("def ag_same(I A, I B, I k, I c) { if k >= 30 { -> c } if A[k] == B[k] { -> ag_same(A, B, k + 1, c + 1) } -> ag_same(A, B, k + 1, c) }")
oks=[]
for n,(rid,claim,f,var,op,v,stamp,earned) in enumerate(rows):
    if op.startswith("agree"):
        mode=op.split(":")[1]; S=series(f,var); A=[x for _,x in S]
        lines.append(f"I A{n} <- [{', '.join(A)}]")
        if mode=="finder": lines.append(f"I X{n} <- ag_finder(A{n}, 0, 0)")
        elif mode=="clk_vs_p37":
            B=[x for _,x in series("prime37.out","P37_")]; lines.append(f"I B{n} <- [{', '.join(B)}]"); lines.append(f"I X{n} <- ag_clk(A{n}, B{n}, 0, 0)")
        elif mode=="same_t30":
            B=[x for _,x in series("tick30.out","T30_")]; lines.append(f"I B{n} <- [{', '.join(B)}]"); lines.append(f"I X{n} <- ag_same(A{n}, B{n}, 0, 0)")
        opc=0
    else:
        x=dec(val(f,var)); lines.append(f"I X{n} <- {x}")
        opc={"eq":0,"lt":1,"ap":2,"dg":3}[op]
    c=dec(v); dd=len(v.split(".")[1]) if ("." in v and op=="dg") else 0
    lines.append(f"I OK_{rid} <- okrow(X{n}, {c}, {opc}, {dd})"); oks.append(f"OK_{rid}")
lines.append("I ROWS <- "+str(len(rows)))
lines.append("I CONFIRMED <- "+" + ".join(oks))
lines.append("I MISMATCHES <- ROWS - CONFIRMED")
prog=page.replace(".md","_check2.i13"); open(prog,"w").write("\n".join(lines)+"\n")
r=subprocess.run(["/home/claude/i13-h1.1/target/release/i13","run",prog],capture_output=True,text=True).stdout
open(prog.replace(".i13",".out"),"w").write(r)
print(r.splitlines()[0]); print("\n".join(l for l in r.splitlines() if l.startswith(("ROWS","CONFIRMED","MISMATCHES")) or (l.startswith("OK_") and l.endswith("= 0"))))
