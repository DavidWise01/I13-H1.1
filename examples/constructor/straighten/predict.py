import numpy as np, json, sys
import theory as T
sys.path.insert(0,'/home/claude/amp')
S=json.load(open('/home/claude/amp/small.json'))
G=json.load(open('/home/claude/thirds/range.json')); F=json.load(open('/home/claude/amp/fibsteps.json'))
cases=[]   # (label, q, measured width per unit b, current)
for p,q in [(3,5),(5,8),(8,13),(13,21),(21,34)]:
    r=S[f'{p}/{q}@0.01']; cases.append((f'{p}/{q}',q,r['w']/0.01,r['mid'],'Fibonacci, b=0.01'))
for key,q in (('1/3',3),('2/3',3)):
    r=G[key][-1]; cases.append((key,q,r['w']/r['b'],(r['L']+r['R'])/2,'third, b=0.0047'))
r=F['1/2'][-1]; cases.append(('1/2',2,r['w']/r['b'],(r['L']+r['R'])/2,'half, b=0.01875'))
out=[]
for lab,q,wm,idc,src in cases:
    R=T.ghat(idc); da=T.dalpha(idc)
    pred=4*abs(R['G'][q])/abs(da)
    out.append(dict(lab=lab,q=q,meas=wm,pred=pred,ratio=pred/wm,idc=idc,src=src,rot_err=R['rot_err']))
    print(f'{lab:6s} q={q:2d}  measured width/b {wm:.6e}  predicted 4|g_q|/(dα/di) {pred:.6e}  pred/meas {pred/wm:.4f}   (straightened to {R["rot_err"]:.1e})',flush=True)
json.dump(out,open('predict.json','w'),indent=1)
