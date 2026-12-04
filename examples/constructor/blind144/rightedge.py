import sys; sys.argv=['meas.py','256']
from meas import *
from multiprocessing import Pool
if __name__=='__main__':
    b=0.0001; L=arb('0.83663277834122779117198051106315504')
    with Pool(2) as P:
        i0=L+arb('1e-25'); i1=L+arb('4e-24')
        f0=extremes(i0.str(45,radius=False),b,P)['min']; f1=extremes(i1.str(45,radius=False),b,P)['min']
        for it in range(6):
            i2=(i1-f1*(i1-i0)/(f1-f0)).mid(); f2=extremes(i2.str(45,radius=False),b,P)['min']
            print(f'min-edge iter {it}: idc={i2.str(38,radius=False)} G_min={f2.str(4,radius=False)}',flush=True)
            i0,f0,i1,f1=i1,f1,i2,f2
            if abs(float(f2))<1e-40: break
        w=i2-L; print('b=0.0001 WIDTH',w.str(12,radius=False),flush=True)
        json.dump(dict(b=b,L=L.str(40,radius=False),R=i2.str(40,radius=False),width=w.str(15,radius=False)),open('meas_0.0001.json','w'))
