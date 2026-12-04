"""Third order, done right: lock EDGES of the truncated straightened map (coordinate-invariant), not the q-harmonic.
Edge in alpha: max_theta G = 0 (left), min_theta G = 0 (right). Then convert alpha-width to current-width."""
import sys, json, time
sys.argv=['third.py']
exec(open('third.py').read().split("out={}\nif __name__")[0])
from multiprocessing import Pool
def G(th0,al,poly):
    th=th0
    for k in range(q):
        z=acb(th.cos(),th.sin()); th=(th+al+(poly(z)).real).mid()
    return th-th0-2*PI*p
def meanG(al,poly,Ng=512):
    return sum((G(2*PI*(arb(j)+arb('0.5'))/Ng,al,poly) for j in range(Ng)),arb(0))/Ng
def edge(args):
    bs,kind=args; b=arb(bs); poly=acb_poly(step_poly(b))
    al=beta-b*b*m2c/q
    for it in range(5):
        m=meanG(al,poly); al=(al-m/q).mid()
        if abs(m)<arb('1e-40'): break
    alc=al; amp=2*abs(b)*abs(A1)
    # lobe extremum of the right kind at the centre
    ths=[arb('0.3')+arb(k)*2*PI/q/24 for k in range(25)]; vals=[G(t,alc,poly) for t in ths]
    k=max(range(25),key=lambda i: vals[i]) if kind=='max' else min(range(25),key=lambda i: vals[i])
    th=ths[k]; a=alc+(amp if kind=='min' else -amp)/q     # left edge (max G = 0) lies below the centre
    e=arb('1e-32')
    for it in range(30):
        g=G(th,a,poly); gp=G(th+e,a,poly); gm=G(th-e,a,poly); ga=G(th,a+e,poly); gpa=G(th+e,a+e,poly); gma=G(th-e,a+e,poly)
        gt=(gp-gm)/(2*e); gtt=(gp-2*g+gm)/(e*e); gat=((gpa-gma)/(2*e)-gt)/e; gaa=(ga-g)/e
        det=gaa*gtt-gt*gat
        da=(g*gtt-gt*gt)/det; dth=(gt-gat*da)/gtt
        a=(a-da).mid(); th=(th-dth).mid()
        if abs(da)<arb('1e-60') and abs(dth)<arb('1e-25'): break
    return bs,kind,a.mid().str(100,radius=False),G(th,a,poly).mid().str(5,radius=False),alc.mid().str(100,radius=False)
if __name__=='__main__':
    t=time.time()
    jobs=[(bs,k) for bs in ('1e-3','-1e-3','5e-4','-5e-4','2.5e-4') for k in ('max','min')]
    with Pool(2) as P: E=P.map(edge,jobs)
    print('edges',round(time.time()-t),'s',flush=True)
    A={}
    for bs,kind,a,f,ac in E: A.setdefault(bs,{})[kind]=arb(a); print(bs,kind,'residual G',f,' edge-centre',(arb(a)-arb(ac)).mid().str(6,radius=False))
    # d m2 / d alpha (g's fixed)
    def m2al(al): return q*G2[0].real+sum((I*m*gc(G1,m)*gc(G1,-m)*C0(m,al) for m in range(-150,151) if m!=0),acb(0)).real
    dl=arb('1e-9'); dm2a=(m2al(beta+dl)-m2al(beta-dl))/(2*dl)
    cW={}
    for bs in A:
        b=arb(bs); Wa=abs(A[bs]['min']-A[bs]['max']); cW[bs]=(Wa*q/(4*abs(b)*abs(A1))-1)/(b*b)
        print(f'b={bs}: alpha-width {Wa.mid().str(12,radius=False)}  (W_a q/(4|b A1|)-1)/b^2 = {cW[bs].mid().str(10,radius=False)}')
    cWs=(cW['1e-3']+cW['-1e-3'])/2; cWh=(cW['5e-4']+cW['-5e-4'])/2; cWR=(4*cWh-cWs)/3
    c_conv=dm2a/q-dm2/(q*ap)
    c_shift=-dlnA1*m2c/(q*ap); c_slope2=app*m2c/(q*ap*ap)
    c=cWR+c_conv+c_shift+c_slope2
    print('c_W (alpha edges, Richardson) =',cWR.mid().str(10,radius=False),'  [1e-3:',cWs.mid().str(8,radius=False),' 5e-4:',cWh.mid().str(8,radius=False),' 2.5e-4:',cW['2.5e-4'].mid().str(8,radius=False),']')
    print('c_conv (alpha->current slope) =',c_conv.mid().str(8,radius=False),'  c_shift =',c_shift.mid().str(8,radius=False),'  c_slope2 =',c_slope2.mid().str(8,radius=False))
    print('PREDICTED c =',c.mid().str(10,radius=False),'   MEASURED c = 568.06')
    meas={'1e-3':arb('2.62131249471e-23'),'1e-4':arb('2.61983880513e-24')}
    W1={bs:4*arb(bs)*abs(A1)/(q*ap) for bs in meas}; rows={}
    for bs in meas:
        b=arb(bs); W2=W1[bs]*(1+c*b*b); rows[bs]=dict(W1=W1[bs].mid().str(15,radius=False),W2=W2.mid().str(15,radius=False),meas=meas[bs].mid().str(15,radius=False),miss1=(W1[bs]/meas[bs]-1).mid().str(4,radius=False),miss2=(W2/meas[bs]-1).mid().str(4,radius=False))
        print(f'b={bs}: first order {W1[bs].mid().str(12,radius=False)}  + b^2 term {W2.mid().str(12,radius=False)}  measured {meas[bs].mid().str(12,radius=False)}  miss {rows[bs]["miss2"]} (was {rows[bs]["miss1"]})')
    json.dump(dict(cW={k:v.mid().str(12,radius=False) for k,v in cW.items()},cWR=cWR.mid().str(12,radius=False),c_conv=c_conv.mid().str(12,radius=False),c_shift=c_shift.mid().str(12,radius=False),c_slope2=c_slope2.mid().str(12,radius=False),c=c.mid().str(12,radius=False),rows=rows,m2=m2c.mid().str(15,radius=False),A2A1=[r.real.mid().str(12,radius=False),r.imag.mid().str(12,radius=False)]),open(os.environ['OUT'],'w'),indent=1)
