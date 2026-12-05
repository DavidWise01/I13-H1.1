import os, numpy as np, json, importlib
res={}
for tag,S1,S2 in (('right','-0.443599-0.923618j','-6.158485-1.415546j'),('wrong(1.2 tails)','-0.477930-0.776232j','-5.92399-0.60447j')):
    os.environ['S1']=S1; os.environ['S2']=S2
    import nf_frame, sums; importlib.reload(nf_frame); importlib.reload(sums)
    c=[nf_frame.cNF(p,q,4*q)[0] for p,q in ((17711,28657),(75025,121393))]
    r=sums.run(2*np.pi*2/(1+5**.5),None,131072,sums.s1inf)
    res[tag]=dict(c=c,Imu=r['u'].imag,K=r['K']); print(tag,res[tag],flush=True)
json.dump(res,open('kb10.json','w'),indent=1)
