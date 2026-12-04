import os, sys, json
os.environ.update(P='55',Q='89',WG='3.276e-16'); sys.argv=['measq.py','256']
from measq import *
from multiprocessing import Pool
if __name__=='__main__':
    b=0.006; mid=arb('0.8366268158716568560606674509')   # bracket mid from m89.out
    res={}
    with Pool(2) as P:
        for kind,start in (('min','0.83662681587165691577961540971679199'),):
            i0=arb(start); f0=extremes(i0.str(45,radius=False),b,P)[kind]
            i1=(i0+(arb('1e-20') if kind=='max' else arb('-1e-20'))); f1=extremes(i1.str(45,radius=False),b,P)[kind]
            for it in range(6):
                i2=(i1-f1*(i1-i0)/(f1-f0)).mid(); f2=extremes(i2.str(45,radius=False),b,P)[kind]
                print(kind,it,i2.str(38,radius=False),f2.str(4,radius=False),flush=True)
                i0,f0,i1,f1=i1,f1,i2,f2
                if abs(float(f2))<1e-40 or abs(float(f2-f0))<1e-60: break
            res[kind]=i2
    res['max']=arb('0.83662681587165658815167442944654647337'); w=res['min']-res['max']; print('55/89 b=0.006 WIDTH',w.str(15,radius=False))
    json.dump(dict(L=res['max'].str(40,radius=False),R=res['min'].str(40,radius=False),width=w.str(15,radius=False)),open('meas_89.json','w'),indent=1)
