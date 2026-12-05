"""Decompose the v-identity's miss for one mode, exactly, in the theta*-frame."""
import numpy as np, json
src=open('vside.py').read().split("from scipy.interpolate")[0]
src=src.replace("return dict(c=(y.real+x.imag**2/2)/q,X=x,y=y,u=uS,up=upS,v=vS,un=u.at(KEEP),a=a,n=n,R1q=R1.at(q))",
                "return dict(c=(y.real+x.imag**2/2)/q,X=x,y=y,u=uS,up=upS,v=vS,un=u.at(KEEP),a=a,a2=a2,n=n,U=u,V=v,N2=N2,nn=nn,beta=beta)")
exec(src)
s1=complex(-0.477930,-0.776232); rows=[]
for (p,q) in ((17711,28657),(28657,46368),(46368,75025),(75025,121393)):
    for n0 in (q-p,p):
        KEEP=n0; on=cNF(p,q,4*q); off=cNF(p,q,4*q,kill=[n0])
        a=off['a']; a2=off['a2']; n=off['n']; Mo=-n[0]; U=off['U']
        an=a[n0+Mo]; f=lambda m: 1j*m*a[m+Mo]
        un=on['un']; dup=1j*n0*un; phi1=s1-off['u']
        # own coefficient: v_n = N2_n / den_n ; ratio to delta u' = N2_n/(i n a_n)
        N2n=on['N2'][n0-on['nn'][0]]; own=N2n/(1j*n0*an)
        g2part=a2[n0+Mo]/(1j*n0*an); convpart=sum(1j*(n0-k)*a[n0-k+Mo]*U.at(k) for k in range(-Mo,n0+Mo+1) if -Mo<=n0-k<=len(a)-1-Mo)/(1j*n0*an)
        dv=on['v']-off['v']; vown=on['V'].at(n0); cross=(dv-vown)/dup
        miss=dv/dup+phi1
        # candidate formulas
        T_g2=g2part+s1                                          # push's own log corrections
        upn=sum(1j*k*U.at(k) for k in range(-Mo,n0))            # u' summed only below n
        dlnf=(np.log(f(n0+1))-np.log(f(n0-1)))/2
        T_conv_pred=1j*upn*dlnf; T_conv=convpart-off['u']
        r=dict(q=q,n=n0,miss=miss,own_plus_phi1=own+phi1,T_g2=T_g2,T_conv=T_conv,T_conv_pred=T_conv_pred,cross=cross,resid=miss-(T_g2+T_conv+cross))
        rows.append({k:([v.real,v.imag] if isinstance(v,complex) or isinstance(v,np.complexfloating) else v) for k,v in r.items()})
        print(f"q={q:6d} n={n0:6d}: miss {miss.real:+.6f}{miss.imag:+.6f}i | push log corr {T_g2.real:+.6f}{T_g2.imag:+.6f}i | convolution {T_conv.real:+.6f}{T_conv.imag:+.6f}i (Taylor pred {T_conv_pred.real:+.6f}{T_conv_pred.imag:+.6f}i) | cross {cross.real:+.6f}{cross.imag:+.6f}i | unexplained {abs(r['resid']):.1e}")
json.dump(rows,open('miss2.json','w'),indent=1)
