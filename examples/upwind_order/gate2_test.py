"""upwind_order v0+6: known-bad and known-good tests of launch.py v0+2's run classifier. Each case runs in a child
process so a refusal or failure exit is observed, not fatal. G1/G2 recreate v0+5's two failure classes in small programs
(the original failing .i13 files were overwritten by their successful reruns, disclosed)."""
import subprocess,sys,os,json
def case(code):
    r=subprocess.run([sys.executable,'-c','import sys; sys.path.insert(0,"../machina"); from launch import Ledger\n'+code],capture_output=True,text=True)
    return r.returncode
for f in ('g2.json','g2_*.out'):
    if os.path.exists(f): os.remove(f)
P={'G1':'I EV <- 0\nif EV == 0 { I HR <- 1 }\nI X <- HR\n',
   'G2':'def two(I a) { -> [a, a] }\ndef pack(I A, I m) { -> [A, m] }\nI P <- pack(two(1), 3)\n',
   'G3':'I x <- 1\n',
   'G4':'def f(I k, I a) { if k >= 100 { -> a } I d <- 50 - k  -> f(k + 1, a + 1 / d) }\nI S <- f(0, 0)\n'}
proj={'G1':5000,'G2':175000,'G3':1000,'G4':3000}
res={}
for k,src in P.items():
    rc=case(f"L=Ledger('g2.json',1e6,0.1e6); L.launch('g2_{k}',{src!r},{proj[k]})")
    d=json.load(open('g2.json')); run=d['runs'][-1]
    res[k]=dict(rc=rc,charged=run[1],kind=run[3] if len(run)>3 else 'ok',amber=len(d.get('amber',[])),red=int('red' in d),spent=d['spent'])
    print(k,res[k],flush=True)
json.dump(res,open('gate2.json','w'),indent=1)
