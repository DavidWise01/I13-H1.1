"""ns_map v0+2: write closeout2.html, the second close-out page (v0+1's closeout.py and closeout.html stay frozen).
Every figure is filled from a bound row (data-row) or an evidence output (data-out) by this script; nothing numeric is typed
into a figures block. Also writes NSMap.lean from z6.out's counts. Usage: python3 closeout2.py"""
import re,glob,os
here=os.path.dirname(os.path.abspath(__file__))
B={}
for pg in glob.glob(os.path.join(here,'..','machina','BOUND*.md')):
    for blk in re.findall(r'<!-- ROWS -->(.*?)<!-- /ROWS -->',open(pg).read(),re.S):
        for l in blk.strip().splitlines():
            p=[x.strip() for x in l.split('|')]
            if len(p)==8: B[p[0]]=(p[5],p[6])
def O(path,key): return dict(re.findall(r'^(\w+) = (\S+)$',open(os.path.join(here,path)).read(),re.M))[key]
def v(i): val,st=B[i]; return f'<span class="v {st}" data-row="{i}" title="{i} · {st}">{val}</span>'
def o(path,key): return f'<span class="v" data-out="{path}:{key}" title="{path} {key}">{O(path,key)}</span>'
def row(label,span): return f'<tr><td>{label}</td><td>{span}</td></tr>'
html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Close-out II · the water, as far as it was measured</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
html,body{{margin:0;background:#17150f;color:#ece4d2;font-family:Georgia,serif}}
header{{padding:22px 26px 6px}} h1{{margin:0;font-weight:400;font-size:30px}} h1 i{{color:#d9b46a}}
.eli{{margin:14px 26px;padding:18px 22px;background:#2a251d;border-left:8px solid #d9b46a;font-size:17px;line-height:1.65}}
.eli h2{{margin:0 0 6px;font-size:16px;letter-spacing:.14em;text-transform:uppercase;color:#d9b46a}}
.penta{{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;padding:10px 16px 16px}}
.w{{padding:12px;border-radius:6px;min-width:0;font-size:13px;line-height:1.5}}
.w h3{{margin:0 0 8px;font-size:12px;letter-spacing:.16em;text-transform:uppercase}}
.w1{{background:#3a2f1f;border-top:4px solid #c9a35a}} .w1 h3{{color:#e2c27f}}
.w2{{background:#1f3328;border-top:4px solid #4f9a7a}} .w2 h3{{color:#8fd0b2}}
.w3{{background:#2e3134;border-top:4px solid #c9ced3}} .w3 h3{{color:#e6e9ec}}
.w4{{background:#3a1f1a;border-top:4px solid #e0763c}} .w4 h3{{color:#f2a46f}}
.w5{{background:#141a2e;border-top:4px solid #5b7fd1}} .w5 h3{{color:#9fb6f0}}
.fig table{{width:100%;border-collapse:collapse}} .fig td{{padding:3px 4px;border-bottom:1px solid rgba(255,255,255,.08);vertical-align:top}}
.v{{font-family:"JetBrains Mono",Menlo,monospace;color:#fff;text-shadow:0 0 6px rgba(255,220,150,.35)}}
.v.DEAD{{color:#ff8a7a}} .v.AMBER{{color:#ffd27a}}
canvas{{width:100%;height:auto;display:block;background:rgba(0,0,0,.25);border-radius:4px}}
.orn{{font-size:10px;letter-spacing:.12em;text-transform:uppercase;opacity:.6}}
input[type=range]{{width:100%}}
@media (max-width:1000px){{.penta{{grid-template-columns:1fr}}}}
</style></head><body>
<header><div class="orn">Close-out II · every figure is filled from the bound record by closeout2.py and checked by trace_check.py · amber values are constructed, not measured outright · colours, glow and layout are ornament</div>
<h1>The water, measured as far as this machine reaches. <i>Thirteen map rows: ten settled, one fixed after failing, two out of reach.</i></h1></header>
<div class="eli"><h2>Explain it like I'm five</h2>
<p>You asked us to find everything you ever made about flowing water and check it. We made a map with thirteen spots on it. Now almost every spot has a check mark.</p>
<p>The biggest adventure was a smoke ring. It moved slower than the famous book said. We found three reasons, like three small brakes: the book's rule is for skinny rings and ours is chubby, our computer's squares are a little slow, and the walls of its tank hold it back. Multiply the three brakes together and you get exactly how slow it was.</p>
<p>We also spun some water like a merry-go-round. When the middle spins fastest, water is sucked in along the centre line, not squirted out. To squirt out, the middle has to spin slowest.</p>
<p>Some spots on the map are notes about other people's claims. We went back and checked the notes were still true. They were, though one newspaper link had vanished.</p>
<p>Two spots stay blank: the home page, which isn't about water, and the giant question of whether water can ever blow up, which our small computer can't reach. We leave them blank on purpose instead of pretending.</p></div>
<div class="penta">
<section class="w w1"><h3>W1 · Source: the map</h3>
<p>map_check's own output on the v0+4 table.</p>
<div class="fig"><table>
{row('map rows',o('z6.out','ROWS'))}
{row('inventory items covered',o('z6.out','ITEMS_COVERED'))}
{row('settled',o('z6.out','SETTLED'))}
{row('settled with a failure',o('z6.out','SETTLED_FAIL'))}
{row('untouched',o('z6.out','UNTOUCHED'))}
{row('citations checked',o('z6.out','CITES'))}
</table></div><!--/fig-->
<p>Untouched: the home page (no fluid content) and "solved" (out of an axisymmetric grid's reach).</p>
<p class="orn">feedback board: dissent from any window is recorded, not resolved</p></section>
<section class="w w2"><h3>W2 · Contributions: the records</h3>
<p>Records re-observed today, and what they still say.</p>
<div class="fig"><table>
{row('outside claim: limitations still as recorded (flag)',v('CQ7'))}
{row('news record: a not-established claim can’t be upgraded (flag)',v('PV5'))}
{row('news record: lattice violations, all pairs',v('PV1'))}
{row('swirl peaked at midplane: axis flow above it',v('AF1'))}
{row('swirl dipped at midplane: axis flow above it',v('AF5'))}
</table></div><!--/fig-->
<p>C4: the audit read the figure right; unforced, a midplane-peaked swirl pumps axial inflow, and the figure's outflow needs a dipped profile or forcing.</p></section>
<section class="w w3"><h3>W3 · 1D: the ring's three brakes</h3>
<div class="fig"><table>
{row('ring at the twenty-row wall, over Kelvin–Saffman',v('TN34'))}
{row('first brake, the formula: no grid, no wall (converged)',v('TN115'))}
{row('second brake, the grid: no-wall limit over continuum',v('TN142'))}
{row('no-wall limit of the wall fit (out-of-sample tested)',v('TN141'))}
{row('fourth wall, predicted before the run',v('TN136'))}
{row('fourth wall, measured',v('TN135'))}
{row('formula error exponent in core size',v('TN129'))}
</table></div><!--/fig-->
<p>The wall's brake is the ring at the 20-row wall over the no-wall limit; the three brakes multiply to the ring's measured speed.</p></section>
<section class="w w4"><h3>W4 · 2D, interactive: the core size</h3>
<p>Slide the core thickness a/R. Traced points: the thin core (a/R 0.05), the middle core (0.12) and v0's core (0.24), with self-push added.</p>
<div class="fig"><table>
{row('thin core',v('TN109'))}
{row('middle core',v('TN125'))}
{row('fat core',v('TN115'))}
</table></div><!--/fig-->
<input type="range" id="sl" min="0" max="2" value="2"><div id="rd" style="font-family:Menlo,monospace;margin:6px 0"></div>
<canvas id="c2" width="600" height="300"></canvas><p class="orn">bars: ring speed over Kelvin–Saffman at the chosen core size (values read from the traced spans)</p></section>
<section class="w w5"><h3>W5 · 3D: the toroid, and what W1–W4 left out</h3>
<canvas id="c3" width="600" height="380"></canvas><p class="orn">3D torus · drag to turn · three sectors sized by each brake's cost (1 − its traced value); the gold bead is the impulse centre, the one moment viscosity can't move</p>
<div class="fig"><table>
{row('[nobody asked] governor: every vice refused, never accepted (flag)',v('BC14'))}
{row('[nobody asked] governor: sealed keeper caught the double forger (flag)',v('BC38'))}
</table></div><!--/fig-->
<p><b>Left out:</b> the wall's brake itself (it is a ratio of two traced rows, not a row of its own); any 3-D blowup; the home page; the outside mathematics (UNKNOWN).</p></section>
</div>
<script>
const T=id=>+document.querySelector('[data-row='+id+']').textContent;
const pts=[['0.05',T('TN109')],['0.12',T('TN125')],['0.24',T('TN115')]];
const sl=document.getElementById('sl'),rd=document.getElementById('rd');
function draw2(){{const k=+sl.value,c=document.getElementById('c2'),g=c.getContext('2d'),W=c.width,H=c.height;g.clearRect(0,0,W,H);
 rd.textContent='a/R '+pts[k][0]+' · speed / Kelvin–Saffman '+pts[k][1];
 pts.forEach(([n,v],i)=>{{const h=(v-0.9)*(H-60)/0.1;g.fillStyle=i==k?'#f2a46f':'rgba(242,164,111,.35)';g.fillRect(60+i*180,H-30-h,110,h);g.fillStyle='#f6d2b8';g.font='13px Georgia';g.fillText('a/R '+n,60+i*180,H-10)}});
 g.strokeStyle='#ffd27a';g.setLineDash([5,5]);g.beginPath();g.moveTo(40,30);g.lineTo(W-20,30);g.stroke();g.setLineDash([]);g.fillStyle='#ffd27a';g.fillText('book = 1 (bars start at 0.9)',W-220,24)}}
sl.oninput=draw2;draw2();
(function(){{const c=document.getElementById('c3'),g=c.getContext('2d'),W=c.width,H=c.height;let yaw=0.5,pitch=0.45,drag=null;
 const ring=T('TN34'),form=T('TN115'),grid=T('TN142'),nowall=T('TN141'),wall=ring/nowall;
 const S=[[1-form,'#e0763c','formula'],[1-grid,'#ffd27a','grid'],[1-wall,'#5b7fd1','wall']],tot=S.reduce((a,s)=>a+s[0],0);
 function pr(x,y,z){{const cy=Math.cos(yaw),sy=Math.sin(yaw),X=x*cy-z*sy,Z0=x*sy+z*cy,cp=Math.cos(pitch),sp=Math.sin(pitch),Y=y*cp-Z0*sp,Z=y*sp+Z0*cp,f=700/(700+Z);return [W/2+X*f,H/2-Y*f]}}
 function frame(t){{if(drag===null)yaw=0.5+t/7000;g.clearRect(0,0,W,H);const Rr=150;let u0=0;
  S.forEach(([cost,col,n])=>{{const span=cost/tot*6.283,rr=18+cost*400;for(let a=0;a<18;a++){{const u=u0+span*a/18;g.strokeStyle=col;g.globalAlpha=.6;g.lineWidth=1.4;g.beginPath();
   for(let b=0;b<=20;b++){{const vv=b/20*6.283,p=pr((Rr+rr*Math.cos(vv))*Math.cos(u),rr*Math.sin(vv),(Rr+rr*Math.cos(vv))*Math.sin(u));b?g.lineTo(...p):g.moveTo(...p)}}g.stroke()}}
   g.globalAlpha=1;const q=pr((Rr+rr+30)*Math.cos(u0+span/2),0,(Rr+rr+30)*Math.sin(u0+span/2));g.fillStyle=col;g.font='13px Georgia';g.fillText(n,q[0],q[1]);u0+=span}});
  const z=pr(0,0,0);g.fillStyle='#d9b46a';g.beginPath();g.arc(z[0],z[1],7,0,6.283);g.fill();requestAnimationFrame(frame)}}
 c.onpointerdown=e=>drag=e.clientX;c.onpointermove=e=>{{if(drag!==null){{yaw+=(e.clientX-drag)/150;drag=e.clientX}}}};c.onpointerup=()=>drag=null;requestAnimationFrame(frame)}})();
</script></body></html>
'''
open(os.path.join(here,'closeout2.html'),'w').write(html)
z=dict(re.findall(r'^(\w+) = (\S+)$',open(os.path.join(here,'z6.out')).read(),re.M))
lean=f'''/- ns_map v0+2 · the map's counts add up. Written by closeout2.py from z6.out (map_check's output); not typed by hand. -/
namespace NSMap
def rows : Nat := {z['ROWS']}
def items : Nat := {z['ITEMS_COVERED']}
def settled : Nat := {z['SETTLED']}
def settledFail : Nat := {z['SETTLED_FAIL']}
def untouched : Nat := {z['UNTOUCHED']}
theorem counts_add_up : settled + settledFail + untouched = rows := by decide
theorem untouched_eq : untouched = rows - 11 := by decide
theorem word_flags : rows - items = 2 := by decide
theorem untouched_are_flag_or_page : untouched ≤ rows - items + 1 := by decide
end NSMap
'''
open(os.path.join(here,'NSMap.lean'),'w').write(lean)
print('wrote closeout2.html',len(re.findall(r'class="v',html)),'spans; NSMap.lean')
