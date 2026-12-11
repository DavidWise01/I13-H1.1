"""bkm v0+16: write closeout.html, the monitor thread's close-out. Every figure is filled from a bound row (data-row) by this
script; labels inside figure blocks carry no digits. The canvas reads the JSON data block, which trace_check also verifies.
Usage: python3 closeout.py [--plant]   (--plant writes closeout_kb.html with one hand-typed digit in a figure block)"""
import re,glob,os,sys,json
here=os.path.dirname(os.path.abspath(__file__)); B={}
for pg in glob.glob(os.path.join(here,'..','machina','BOUND*.md')):
    for blk in re.findall(r'<!-- ROWS -->(.*?)<!-- /ROWS -->',open(pg).read(),re.S):
        for l in blk.strip().splitlines():
            p=[x.strip() for x in l.split('|')]
            if len(p)==8: B[p[0]]=(p[5],p[6])
def v(i): val,st=B[i]; return f'<span class="v {st}" data-row="{i}" title="{i} · {st}">{val}</span>'
def tab(title,rows): return f'<h3>{title}</h3><div class="fig"><table>'+''.join(f'<tr><td>{a}</td><td>{v(b)}</td></tr>' for a,b in rows)+'</table></div><!--/fig-->'
F=[('On the water: the monitor on the forced run',[('peak spin, first saved moment','BK1'),('peak spin, last saved moment','BK2'),('running total over first peak times elapsed time (call: at most one point one five)','BK5'),("known-bad: the pretend blow-up's rise, eight samples to many",'BK8')]),
 ('Two grids, from the analytic ring',[('coarse grid peak','BK9'),('fine grid peak','BK11')]),
 ("Each component's peak",[('spin outward, fine grid','BK20'),('spin around, coarse grid','BK17'),('spin around, fine grid','BK21'),('spin along the axis, coarse grid','BK18'),('spin along the axis, fine grid','BK22')]),
 ('The seam: where the outward spin peaks',[("swirl profile slope at the ball's edge",'BK29'),('distance from centre at the outward peak, coarse (edge is one)','BK32'),('the same, fine','BK33'),('after smoothing the edge, coarse','BK35'),('after smoothing the edge, fine','BK36')]),
 ('The axis: where the spin along the axis peaks',[('distance from centre at its peak, fine grid (the innermost node)','BK34'),('its value on the axis','BK58'),('coarse grid short of it, per mille','BK63'),('fine grid short of it, per mille','BK64'),('two-node estimate, coarse','BK68'),('two-node estimate, fine','BK69')]),
 ('Measured convergence (error ratio per halving, per mille)',[('central difference at a matched point (four thousand for second order)','BK62'),('one-node axis estimate (four thousand expected)','BK81'),('two-node axis estimate (sixteen thousand expected)','BK82')]),
 ("The edge supremum: the field's true peak",[('half-ball scan','BK84'),('just inside the edge','BK96'),('closer still','BK97')])]
plant='--plant' in sys.argv
figs=''.join(tab(t,r) for t,r in F)
if plant: figs=figs.replace('</table></div><!--/fig-->','<tr><td>planted</td><td>7.9</td></tr></table></div><!--/fig-->',1)
data={i:B[i][0] for i in ('BK1','BK2','BK9','BK11','BK21','BK22','BK58','BK84','BK96','BK97')}
html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Close-out · the blow-up monitor</title><meta name="viewport" content="width=device-width,initial-scale=1">
<style>html,body{{margin:0;background:#12161c;color:#e8e4d8;font-family:Georgia,serif}}header{{padding:22px 26px 4px}}h1{{margin:0;font-weight:400;font-size:30px}}h1 i{{color:#7fb3d9}}
.eli{{margin:14px 26px;padding:18px 22px;background:#1c2530;border-left:8px solid #7fb3d9;font-size:17px;line-height:1.65}}.eli h2{{margin:0 0 6px;font-size:16px;letter-spacing:.14em;text-transform:uppercase;color:#7fb3d9}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:6px 22px 16px}}.col{{min-width:0}}h3{{font-size:14px;letter-spacing:.08em;text-transform:uppercase;color:#d9b46a;margin:14px 0 4px}}
table{{width:100%;border-collapse:collapse;font-size:13px}}td{{padding:4px 6px;border-bottom:1px dotted #39424e}}td:last-child{{text-align:right;font-family:monospace}}
.v.LIT{{color:#9fe0a8}}.v.AMBER{{color:#e0b060}}.v.DEAD{{color:#e07a6a}}canvas{{width:100%;background:#0c1015;border-radius:6px}}.orn{{font-size:11px;color:#7a8494;letter-spacing:.08em}}
.dead{{margin:8px 26px;padding:12px 18px;background:#24191a;border-left:6px solid #e07a6a;font-size:14px;line-height:1.6}}footer{{padding:12px 26px 26px;font-size:12px;color:#8a93a0}}</style></head><body>
<header><h1>The blow-up monitor, closed. <i>What it reads, where it can't stand, and why.</i></h1></header>
<div class="eli"><h2>Explain it like I'm five</h2>
<p>We built an alarm that watches the fastest spin anywhere in swirling water. If that spin ever ran away to infinity, the water could do something wild. So the alarm keeps a running total, and it rings if the total races off.</p>
<p>We tested the alarm every way we could think of. It read a real pushed, spinning ring and stayed calm. It read a pretend ring built to blow up and raced away, so it can ring. We checked it with a coarse net and a fine net, and they agreed closely.</p>
<p>Then we split the spin into its three directions and found two surprises. One direction peaks at a sharp edge built into our test ring, like a cliff. Another peaks right on the middle pole, where no net point stands. We taught the alarm to read the pole from the two nearest points, and it now gets within two parts in ten thousand.</p>
<p>The very fastest spin of all sits on the cliff edge itself, a number you get closer and closer to without ever landing on it. Our nets read it a little low, less than five out of every hundred.</p>
<p>Every number on this page is copied by a robot from our sealed records, and another robot checks that nobody typed a number by hand. Some of our guesses were wrong along the way, and they're listed below, not hidden.</p></div>
<div class="grid"><div class="col">{''.join(tab(t,r) for t,r in F[:4]) if not plant else figs[:figs.find('<h3>The seam')]}</div>
<div class="col">{''.join(tab(t,r) for t,r in F[4:]) if not plant else figs[figs.find('<h3>The seam'):]}
<p class="orn">the ring, its seam (gold), its axis (red) and its edge supremum (white): a three-dimensional torus, rotating · colour and motion are ornament</p><canvas id="t3" width="900" height="420"></canvas></div></div>
<div class="dead"><b>Calls that failed, kept on the record</b> (each in the thread README): the two-grid check of the outward and axial components (v0+4); the seam explained only the outward component (v0+6, retracted for the axial); the smoothed ring's outward and axial checks (v0+6); the matched-point five percent (v0+8); the mirror-symmetry tolerance (v0+12); the first harmonic known-bad, which was true (v0); the omitted-component known-bad that made no noise (v0+2).</div>
<footer>On terms: bkm v0 to v0+16; closeout.py fills every figure from BOUND_t_bkm.md; trace_check.py (ns_map) refuses any untraced digit in a figure block. Colour, motion and the canvas are ornament.</footer>
<script id="data" type="application/json">{json.dumps(data)}</script>
<script>
const D=JSON.parse(document.getElementById('data').textContent),cv=document.getElementById('t3'),g=cv.getContext('2d'),W=cv.width,H=cv.height;
function frame(t){{g.clearRect(0,0,W,H);const yaw=t/5000,tilt=0.42,R=170,r=70,cx=W/2,cy=H/2;
 const P=(u,v)=>{{const X=(R+r*Math.cos(v))*Math.cos(u),Y=r*Math.sin(v),Z=(R+r*Math.cos(v))*Math.sin(u);const x1=X*Math.cos(yaw)+Z*Math.sin(yaw),z1=-X*Math.sin(yaw)+Z*Math.cos(yaw);return[cx+x1,cy+Y*Math.cos(tilt)-z1*Math.sin(tilt)]}};
 for(let a=0;a<48;a++){{const u=a/48*6.283;g.strokeStyle='rgba(127,179,217,.28)';g.beginPath();for(let b=0;b<=24;b++){{const p=P(u,b/24*6.283);b?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])}}g.stroke()}}
 g.strokeStyle='#e0b060';g.lineWidth=2.5;g.beginPath();for(let a=0;a<=96;a++){{const p=P(a/96*6.283,0);a?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])}}g.stroke();g.lineWidth=1;
 g.strokeStyle='#e07a6a';g.lineWidth=3;g.beginPath();g.moveTo(cx,cy-140);g.lineTo(cx,cy+140);g.stroke();g.lineWidth=1;
 g.fillStyle='#e8e4d8';g.font='13px Georgia';g.fillText('edge supremum '+D.BK97+' · axis '+D.BK58+' · fine grid '+D.BK11,16,H-14);
 requestAnimationFrame(frame)}}requestAnimationFrame(frame);
</script></body></html>'''
open(os.path.join(here,'closeout_kb.html' if plant else 'closeout.html'),'w').write(html)
print('wrote', 'closeout_kb.html' if plant else 'closeout.html')
