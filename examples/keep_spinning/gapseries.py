# v0+28 cross-check (Python reads only): re-implements the I-13 peak tracker and prints the per-step gap series.
import json,sys
H,M,NZ,LZ=0.125,7,32,4
def off(z,c): return ((z-c+2)%LZ)-2
def run(fn,cA,cB):
    S=json.load(open(fn))['snaps'];out=[]
    for sn in S:
        flat=[x for row in sn for x in row] if isinstance(sn[0],list) else sn
        om=lambda i,j:flat[i*NZ+(j%NZ)]*(i+1)*H
        def zs(c,d):
            B=None
            for i in range(M):
                for j in range(NZ):
                    z=j*H
                    if abs(off(z,d))<abs(off(z,c)): continue
                    v=om(i,j)
                    if B is None or v>B[2]: B=(i,j,v)
            i,j,b=B;a,e=om(i,j-1),om(i,j+1);den=2*(a-2*b+e);dz=H*(a-e)/den if abs(den)>0 else 0
            return c+off(j*H+dz,c)
        zA=zs(cA,cB);zB=zs(cB,cA);out.append(zB-zA);cA,cB=zA,zB
    return out
for fn,c in [("q_pair_P75.json",2.75),("q_pair_P.json",2.4)]:
    g=run(fn,1.0,c);print(fn," ".join(f"{x:.4f}" for x in g))
    print("  step growth x1e4:"," ".join(f"{(g[i+1]-g[i])*1e4:+.0f}" for i in range(20)))
