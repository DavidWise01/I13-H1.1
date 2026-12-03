import numpy as np, json, sys
sys.path.insert(0,'/home/claude/josephson'); import scan
scan.NS=64; scan.h=scan.T/64; IAC=1.2; B=[0.0]
scan.f=lambda p,t,idc,iac: idc+iac*np.sin(scan.W*t)-np.sin(p)-B[0]*np.sin(2*p)
scan.dfp=lambda p: -np.cos(p)-2*B[0]*np.cos(2*p)
ST=np.linspace(-np.pi,np.pi,16,endpoint=False)
def half(idc):
    p=ST.copy(); s0=np.zeros_like(p)
    for _ in range(300): p,s0=scan.period_map(p,s0,idc,IAC)
    p=np.mod(p+np.pi,2*np.pi)-np.pi
    for _ in range(30):
        q,s=scan.period_map(p.copy(),np.zeros_like(p),idc,IAC); q2,s2=scan.period_map(q.copy(),s,idc,IAC)
        F=q2-p-2*np.pi; d=np.exp(s2)-1; d=np.where(np.abs(d)<1e-14,1e-14,d)
        p=p-np.clip(F/d,-0.5,0.5)
    q,s=scan.period_map(p.copy(),np.zeros_like(p),idc,IAC); q2,s2=scan.period_map(q.copy(),s,idc,IAC)
    F=q2-p-2*np.pi; one=(q-p)/(2*np.pi)
    good=(np.abs(F)<1e-11)&(np.exp(s2)<1)&(np.abs(one-np.round(one))>1e-4)
    if good.any(): i=np.argmax(good); return True,float(p[i]),float(np.exp(s2[i]))
    return False,None,None
def bis(lo,hi):
    for _ in range(46):
        m=(lo+hi)/2
        if half(m)[0]: lo=m
        else: hi=m
    return (lo+hi)/2
if __name__=='__main__':
    out=[]; guess=0.92; width=0.15
    for b in [0.6*2**-k for k in range(8)]:
        B[0]=b; mid=None
        for d in np.concatenate([[0],np.ravel(np.column_stack([np.linspace(1,40,40)*max(width,4e-4)/20,-np.linspace(1,40,40)*max(width,4e-4)/20]))]):
            if half(guess+d)[0]: mid=guess+d; break
        if mid is None: print('b',b,'lost',flush=True); break
        L=bis(mid,mid-max(4*width,2e-3)); R=bis(mid,mid+max(4*width,2e-3))
        # the interval must be clean: sample inside
        inside=all(half(L+(R-L)*f)[0] for f in (0.1,0.3,0.5,0.7,0.9))
        width=R-L; guess=(L+R)/2
        out.append(dict(b=b,left=L,right=R,width=width,clean=inside)); print('b %.6f  [%.10f, %.10f]  width %.5e  clean %s'%(b,L,R,width,inside),flush=True)
    for k in range(len(out)-1): out[k]['ratio_to_next']=out[k]['width']/out[k+1]['width']; print('b %.5f -> b/2 : width ratio %.4f'%(out[k]['b'],out[k]['ratio_to_next']))
    B[0]=0.0; kb=half(guess)[0]; print('KB b = 0 at the last centre: half lock?',kb)
    json.dump(dict(iac=IAC,sweep=out,b0_half=kb),open('sweep3.json','w'),indent=1)
