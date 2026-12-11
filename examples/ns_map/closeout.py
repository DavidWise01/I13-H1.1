"""ns_map v0+1: write closeout.html, the Navier-Stokes topic's close-out page. Every figure is filled from a bound row
(data-row="ID") or an evidence output (data-out="file:KEY") by this script; nothing numeric is typed into a figures block.
Usage: python3 closeout.py  -> closeout.html"""
import re,glob,os,json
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
SERIES={'VM':[f'VM{i}' for i in range(1,15)],'HD':[f'HD{i}' for i in range(1,15)]}
DATA={i:B[i][0] for s in SERIES.values() for i in s}
STAGES=['2A','2B','3A','3B','4A','4B','5A','5B','6A','6B','7A','7B','8A','8B']
html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Close-out · the water, as far as it was measured</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{{--ground:#1b1915}}
html,body{{margin:0;background:var(--ground);color:#ece4d2;font-family:Georgia,serif}}
header{{padding:22px 26px 6px}} h1{{margin:0;font-weight:400;font-size:30px;letter-spacing:.01em}} h1 i{{color:#d9b46a}}
.eli{{margin:14px 26px;padding:16px 20px;background:#2a251d;border-left:6px solid #d9b46a;font-size:16px;line-height:1.6}}
.eli h2{{margin:0 0 6px;font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:#d9b46a}}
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
<header><div class="orn">Close-out page · every figure below is filled from the bound record by script and checked by trace_check.py · colours, glow and layout are ornament</div>
<h1>The water, as far as it was measured. <i>Seventeen chapters, one map, and what's still blank.</i></h1></header>
<div class="eli"><h2>Explain it like I'm five</h2>
<p>A long time ago in this story, someone asked: "find everything I ever made about how water flows, and check it." We found eleven places. Then we spent seventeen chapters checking.</p>
<p>Every place that made a promise with numbers got tested. The pipe page was right, but it cried wolf a few times, so we fixed it. The water sheets all worked. The facts about Mr. Stokes worked too, except one forgot that tiny drops slip a little.</p>
<p>The biggest chapter was the swirling-water computer. Its ceiling held: the swirl never got stronger by itself. But its floor leaked a tiny bit below zero, so we added a careful helper, and the leak stopped. Then we measured how much room it had: it could go many times faster and stay safe.</p>
<p>We also blew a smoke ring and timed it against a famous old formula. Close, once we stopped the pipe walls from crowding it. And we checked that the flat-water computer and the swirling one are built from the same bones. They are.</p>
<p>A few places can't be checked by a computer like ours: old notes, a home page, and the big question of whether water can ever blow up. Those stay blank on the map, on purpose.</p></div>
<div class="penta">
<section class="w w1"><h3>W1 · Source</h3>
<p>The owner's Navier–Stokes material: the inventory and the map (v0+1 table). The counts below are map_check's own output.</p>
<div class="fig"><table>
<tr><td>inventory items with a row</td><td>{o('z1.out','ITEMS_COVERED')}</td></tr>
<tr><td>map rows</td><td>{o('z1.out','ROWS')}</td></tr>
<tr><td>settled</td><td>{o('z1.out','SETTLED')}</td></tr>
<tr><td>settled with a failure</td><td>{o('z1.out','SETTLED_FAIL')}</td></tr>
<tr><td>untouched</td><td>{o('z1.out','UNTOUCHED')}</td></tr>
<tr><td>citations checked</td><td>{o('z1.out','CITES')}</td></tr>
</table></div><!--/fig-->
<p>Untouched: three records (nothing to compute), the home page (no fluid content), and "solved" (out of a 15-row grid's reach).</p>
<p class="orn">feedback board: dissent from any window is recorded, not resolved</p></section>
<section class="w w2"><h3>W2 · Contributions</h3>
<p>What the pages in the owner's repos claimed, and what testing found.</p>
<div class="fig"><table>
<tr><td>Stokes pages passing as written</td><td>{v('NR49')}</td></tr>
<tr><td>Millikan with slip, µm/s</td><td>{v('NR54')}</td></tr>
<tr><td>pipe page: false alarm, original</td><td>{v('NR59')}</td></tr>
<tr><td>pipe page: false alarms, patched sweep</td><td>{v('NR56')}</td></tr>
<tr><td>World V registry share listed, %</td><td>{v('NR64')}</td></tr>
<tr><td>World I slugs in THE INDEX</td><td>{v('NR113')}</td></tr>
</table></div><!--/fig-->
<p>Two fixes wait as open pull requests on the owner's repos (the pipe page; Millikan's slip).</p></section>
<section class="w w3"><h3>W3 · 1D: the swirl's floor and ceiling</h3>
<div class="fig"><table>
<tr><td>ceiling: steps where max swirl rose</td><td>{v('NR2')}</td></tr>
<tr><td>floor: min swirl, central scheme</td><td>{v('NR4')}</td></tr>
<tr><td>negatives, upwind stage</td><td>{v('NR41')}</td></tr>
<tr><td>negatives, minmod stage</td><td>{v('FS2')}</td></tr>
<tr><td>value margin, first stage</td><td>{v('VM1')}</td></tr>
<tr><td>value margin, last stage</td><td>{v('VM14')}</td></tr>
<tr><td>headroom, first stage (× speed)</td><td>{v('HD1')}</td></tr>
<tr><td>headroom, last stage (× speed)</td><td>{v('HD14')}</td></tr>
<tr><td>real step at this × speed</td><td>{v('SE4')}</td></tr>
<tr><td>… its final negatives</td><td>{v('SE7')}</td></tr>
</table></div><!--/fig-->
<canvas id="c1" width="600" height="220"></canvas><p class="orn">line: value margin per stage (data block, traced)</p></section>
<section class="w w4"><h3>W4 · 2D, interactive</h3>
<p>Drag through the 14 stored stages of the forced run: value margin (how far from empty now) and headroom (how much faster it could go).</p>
<input type="range" id="sl" min="0" max="13" value="13"><div id="rd" style="font-family:Menlo,monospace;margin:6px 0"></div>
<canvas id="c2" width="600" height="300"></canvas><p class="orn">bars: the two gauges at the chosen stage; ring: the stage marker</p></section>
<section class="w w5"><h3>W5 · 3D, and what the others left out</h3>
<canvas id="c3" width="600" height="360"></canvas><p class="orn">3D · drag to turn · thin ring's speed over Kelvin for walls 1.0 / 1.31 / 1.56 and the fitted no-wall limit (AMBER)</p>
<div class="fig"><table>
<tr><td>ring, tightest tube</td><td>{v('TN12')}</td></tr>
<tr><td>ring, wider tube</td><td>{v('TN34')}</td></tr>
<tr><td>ring, widest tube</td><td>{v('TN40')}</td></tr>
<tr><td>no wall (fit)</td><td>{v('TN43')}</td></tr>
<tr><td>two solvers, one print: miss, scaled up a billion billion times</td><td>{v('CX3')}</td></tr>
<tr><td>viscosity nudged one percent: miss</td><td>{v('CX13')}</td></tr>
</table></div><!--/fig-->
<p><b>Left out by W1–W4:</b> the thin ring's last ~10% (core resolution: needs a finer grid than the solver allows); advection in the cross-check; any blowup question; the records, which compute nothing.</p></section>
</div>
<script id="data" type="application/json">{json.dumps(DATA)}</script>
<script>
const D=JSON.parse(document.getElementById('data').textContent),ST={json.dumps(STAGES)};
const VM=[...Array(14)].map((_,i)=>+D['VM'+(i+1)]),HD=[...Array(14)].map((_,i)=>+D['HD'+(i+1)]);
(function(){{const c=document.getElementById('c1'),g=c.getContext('2d'),W=c.width,H=c.height;g.strokeStyle='#e6e9ec';g.lineWidth=3;g.beginPath();
 VM.forEach((v,i)=>{{const x=30+i*(W-60)/13,y=H-20-(v-0.7)*(H-40)/0.25;i?g.lineTo(x,y):g.moveTo(x,y)}});g.stroke();
 g.fillStyle='#c9ced3';g.font='12px Georgia';g.fillText('value margin, 2A → 8B',30,18)}})();
const sl=document.getElementById('sl'),rd=document.getElementById('rd');
function draw2(){{const k=+sl.value,c=document.getElementById('c2'),g=c.getContext('2d'),W=c.width,H=c.height;g.clearRect(0,0,W,H);
 rd.textContent=ST[k]+' · value margin '+VM[k]+' · headroom '+HD[k]+'×';
 const bars=[[VM[k],1,'#f2a46f','value margin'],[HD[k],10,'#e0763c','headroom (÷10)']];
 bars.forEach(([v,s,col,n],i)=>{{const h=(v/s)*(H-60);g.fillStyle=col;g.fillRect(80+i*220,H-30-h,120,h);g.fillStyle='#f6d2b8';g.font='13px Georgia';g.fillText(n,80+i*220,H-10)}});
 g.strokeStyle='#ffd27a';g.lineWidth=2;g.beginPath();g.arc(W-50,40,14+k,0,7);g.stroke()}}
sl.oninput=draw2;draw2();
(function(){{const c=document.getElementById('c3'),g=c.getContext('2d'),W=c.width,H=c.height;let yaw=0.6,drag=null;
 const P=[['1.0',+document.querySelector('[data-row=TN12]').textContent,'#5b7fd1'],['1.31',+document.querySelector('[data-row=TN34]').textContent,'#7d9be0'],['1.56',+document.querySelector('[data-row=TN40]').textContent,'#9fb6f0'],['∞ fit',+document.querySelector('[data-row=TN43]').textContent,'#ffd27a']];
 function pr(x,y,z){{const cx=Math.cos(yaw),sx=Math.sin(yaw),X=x*cx-z*sx,Z=x*sx+z*cx,f=600/(600+Z);return [W/2+X*f,H-40-y*f]}}
 function box(x,h,col){{const d=24,v=[[x-d,0,-d],[x+d,0,-d],[x+d,0,d],[x-d,0,d],[x-d,h,-d],[x+d,h,-d],[x+d,h,d],[x-d,h,d]].map(p=>pr(...p));
  [[4,5,6,7],[0,1,5,4],[1,2,6,5]].forEach((f,i)=>{{g.fillStyle=col;g.globalAlpha=[1,.8,.6][i];g.beginPath();f.forEach((q,j)=>j?g.lineTo(...v[q]):g.moveTo(...v[q]));g.closePath();g.fill()}});g.globalAlpha=1}}
 function frame(t){{if(drag===null)yaw=0.6+0.35*Math.sin(t/4000);g.clearRect(0,0,W,H);P.forEach(([n,r,col],i)=>{{box((i-1.5)*90,r*260,col);const q=pr((i-1.5)*90,r*260+18,0);g.fillStyle='#dfe6ff';g.font='13px Georgia';g.fillText(n,q[0]-14,q[1])}});requestAnimationFrame(frame)}}
 c.onpointerdown=e=>drag=e.clientX;c.onpointermove=e=>{{if(drag!==null){{yaw+=(e.clientX-drag)/150;drag=e.clientX}}}};c.onpointerup=()=>drag=null;requestAnimationFrame(frame)}})();
</script></body></html>
'''
open(os.path.join(here,'closeout.html'),'w').write(html); print('wrote closeout.html', len(re.findall(r'class="v',html)),'spans')
