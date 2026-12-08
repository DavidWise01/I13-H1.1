r"""v0+35 loud refusal. Runs an I-13 program (or, with --wrap, takes an existing .out) and, if the program's OWN printed
WINDOW_REFUSED > 0 or any AGREE_* = 0, writes a banner as the first lines of the .out. The count is computed in I-13;
Python only copies it to the top.  Usage: run_loud.py prog.i13 | run_loud.py --wrap prog.out"""
import re,sys,subprocess
if sys.argv[1]=="--wrap": out_path=sys.argv[2]; text=open(out_path).read()
else:
    prog=sys.argv[1]; out_path=prog.replace(".i13",".out")
    r=subprocess.run(["/home/claude/i13-h1.1/target/release/i13","run",prog],capture_output=True,text=True); text=r.stdout or r.stderr
text="\n".join(l for l in text.split("\n") if not l.startswith("!!! ") and not l.startswith("BUDGET CLOSED"))   # drop an older banner
# v0+36 budget mode: a program that prints CLOSURE_RESIDUAL_FRAC gets its residual as the first line
cr=re.search(r"^CLOSURE_RESIDUAL_FRAC = (\S+)$",text,re.M)
if cr:
    r=float(cr.group(1)); text=(f"!!! BUDGET OPEN: residual {r*100:.2f}% of the change (bar 1%)\n" if abs(r)>0.01 else f"BUDGET CLOSED: residual {r*100:.2f}% of the change (bar 1%)\n")+text
ref=re.search(r"^WINDOW_REFUSED = (\S+)$",text,re.M); bad=re.findall(r"^(AGREE_\S+) = 0$",text,re.M)
n=int(float(ref.group(1))) if ref else len(bad)
if ref or re.search(r"^AGREE_",text,re.M):
    if n>0: banner=f"!!! WINDOW REFUSED in {n} place(s): {', '.join(bad)}\n!!! the ruler-2/ruler-4 answer is NOT the ring's answer for those; read nothing below as a ruler-free value\n"
    else: banner="!!! WINDOW OK: ruler 2 and ruler 4 agree everywhere this program checks\n"
    text=banner+text
open(out_path,"w").write(text); print(text.split("\n")[0]); print(text.split("\n")[1] if n else "")
