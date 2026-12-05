r"""Tilt the swirling ring and read the quads again (I-13).
 The swirling Hill vortex of issue 197 (K = 3, sphere r < 1) is rotated by theta about the y axis, which is
 perpendicular to the cut. Its axis then leans toward +x in the cut plane y = 0. Lab point (x, z) -> ring frame
 x' = c x - s z, z' = s x + c z; ring-frame velocity (sg u_s, sg u_phi, u_z) with sg = sign(x'); back to the lab:
 u_x = c ux' + s uz', u_z = -s ux' + c uz', u_y = sg u_phi. Quads by 24 x 24 midpoint sums over the disc, as in issue 197.
 Check: theta = 0 reproduces issue 197; theta = 90 must equal theta = 0 relabelled (a 90-degree turn of the picture).
 Known-bad: the velocity left in the ring frame (not rotated back to the lab); it fails the 90-degree check."""
import subprocess,re,sys,json,math,os
sys.path.insert(0,'/home/claude/infer'); from gen import lit
src=open('../swirl_ring/swirl.py').read(); exec(src[src.index('import subprocess'):src.index('def run(src)')])
def tq(bad):
    back='I ux <- ux1  I uzz <- uz1' if bad else 'I ux <- CS * ux1 + SN * uz1  I uzz <- 0 - SN * ux1 + CS * uz1'
    return f'''
def tq(I sx, I sz, I i, I j, I n, I ax, I ay, I az, I c) {{
  if i >= n {{ -> [ax / c, ay / c, az / c] }}
  if j >= n {{ -> tq(sx, sz, i + 1, 0, n, ax, ay, az, c) }}
  I x <- sx * (i + 0.5) / n  I z <- sz * (j + 0.5) / n
  if x * x + z * z >= 1 {{ -> tq(sx, sz, i, j + 1, n, ax, ay, az, c) }}
  I xp <- CS * x - SN * z  I zp <- SN * x + CS * z
  I sg <- 1  if xp < 0 {{ sg <- 0 - 1 }}
  I s <- xp * sg
  if s < 0.000000001 {{ -> tq(sx, sz, i, j + 1, n, ax, ay, az, c) }}
  I ux1 <- sg * us(s, zp)  I uz1 <- uz(s, zp)
  {back}
  -> tq(sx, sz, i, j + 1, n, ax + ux, ay + sg * uphi(s, zp), az + uzz, c + 1)
}}
'''
def run(src):
    fn=f'/tmp/claude-0/tilt_{os.getpid()}.i13'; open(fn,'w').write(src); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-500:]+r.stderr[-500:])
    return dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)),int(re.search(r'(\d+) step',r.stdout).group(1))
POS={'a':(1,1),'b':(-1,1),'c':(-1,-1),'d':(1,-1)}
def quads(deg,bad=False):
    out={}; vm=0
    for lab,(sx,sz) in POS.items():
        v,s=run(lib(3.0)+tq(bad)+f'I TH <- {lit(deg)} * PI / 180\nI CS <- cosr(TH)\nI SN <- sinr(TH)\nI QQ <- tq({sx}, {sz}, 0, 0, 24, 0, 0, 0, 0)\nI QX <- QQ[0]\nI QY <- QQ[1]\nI QZ <- QQ[2]\n')
        out[lab]=[float(v['QX']),float(v['QY']),float(v['QZ'])]; vm+=s
    return out,vm
if __name__=='__main__':
    res={}; vm=0
    for deg in [0,10,20,30,40,45,50,60,70,80,90]:
        q,s=quads(deg); res[deg]=q; vm+=s; print(deg,{k:[round(x,4) for x in v] for k,v in q.items()},flush=True)
    qb,s=quads(90,True); vm+=s
    json.dump(dict(q=res,bad90=qb,vm=vm),open('tilt.json','w'),indent=1)
