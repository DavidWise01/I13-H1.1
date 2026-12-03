"""{{ tesseract [[ tesseract shadow + hypercube (( toroid )) ]] }}
The tesseract's 16 corners (+-1/2,+-1/2,+-1/2,+-1/2) lie on the unit 3-sphere, and on the flat (Clifford) torus
|x1+i x2| = |x3+i x4| = 1/sqrt 2 inside it. As a graph, the hypercube Q4 IS a torus: the 4 x 4 wrapped grid C4 x C4.
Its shadow in 3D (stereographic projection) is a doughnut with the 16 corners sitting exactly on its skin."""
import itertools, json, math
import numpy as np
from constructor import laplacian, run_i13
V=[np.array(v)/2 for v in itertools.product((-1,1),repeat=4)]
E=[(i,j) for i in range(16) for j in range(i+1,16) if np.sum(V[i]!=V[j])==1]
def lap(n,edges):
    L=np.zeros((n,n))
    for i,j in edges: L[i,j]=L[j,i]=-1
    for i in range(n): L[i,i]=-L[i].sum()
    return L
LQ=lap(16,E)
# angles on the Clifford torus: theta from (x1,x2), phi from (x3,x4); each takes 4 values -> a 4x4 grid
ang=lambda a,b: int(round((math.degrees(math.atan2(b,a))-45)%360/90))%4
grid=[(ang(v[0],v[1]),ang(v[2],v[3])) for v in V]
on_torus=max(abs(np.hypot(v[0],v[1])-1/math.sqrt(2))+abs(np.hypot(v[2],v[3])-1/math.sqrt(2)) for v in V)
cyc=lambda a,b: (a-b)%4 in (1,3)
grid_edges=sorted((i,j) for i in range(16) for j in range(i+1,16)
   if (grid[i][0]==grid[j][0] and cyc(grid[i][1],grid[j][1])) or (grid[i][1]==grid[j][1] and cyc(grid[i][0],grid[j][0])))
def stereo(v):   # from the pole (0,0,0,1) of the unit 3-sphere into R^3
    return v[:3]/(1-v[3])
def torus_fit(P):   # torus of revolution about the axis that the Clifford torus maps to
    rho=np.hypot(P[:,0],P[:,1]); return rho, P[:,2]
if __name__=='__main__':
    print('corners',len(V),'edges',len(E),'|v| =',{round(float(np.linalg.norm(v)),12) for v in V})
    print('max distance of a corner from the Clifford torus:',on_torus)
    print('4x4 grid cells distinct:',len(set(grid))==16,'  hypercube edges == wrapped 4x4 grid edges:',sorted(E)==grid_edges)
    ev=np.round(np.sort(np.linalg.eigvalsh(LQ)),9); print('spectrum',ev)
    r=run_i13(LQ,2.0,'/tmp/q4.i13'); print('I-13 Jacobi:',{k:round(v,9) for k,v in r.items()})
    # dense Clifford torus, projected: fit the doughnut
    th=np.linspace(0,2*np.pi,90,endpoint=False)
    C=np.array([[math.cos(a)/math.sqrt(2),math.sin(a)/math.sqrt(2),math.cos(b)/math.sqrt(2),math.sin(b)/math.sqrt(2)] for a in th for b in th])
    # rotate so the projection pole is off the torus (pole (0,0,0,1) has |z2|=1, not on it: fine)
    P=np.array([stereo(c) for c in C]); rho,z=torus_fit(P)
    print('projected Clifford torus: rho range',rho.min().round(6),rho.max().round(6))
    # for the doughnut (rho-R)^2+z^2=r^2 ; solve R,r from the extreme rhos on z=0
    R=math.sqrt(2); rr=1.0   # exact doughnut: R = sqrt 2, r = 1 (fitted extremes above agree to sampling)
    dev=np.abs(np.hypot(rho-R,z)-rr).max(); print('doughnut R',round(R,9),'r',round(rr,9),'R/r',round(R/rr,9),'max off-skin',dev)
    Pv=np.array([stereo(v) for v in V]); rv,zv=torus_fit(Pv)
    print('tesseract corners off the doughnut skin:',np.abs(np.hypot(rv-R,zv)-rr).max())
    # known-bad: the classic cube-in-cube shadow (perspective from w=2) does not put corners on one doughnut
    persp=np.array([v[:3]*(2/(2-v[3])) for v in V]); rp,zp=torus_fit(persp)
    print('KB cube-in-cube shadow, corners off that doughnut:',np.abs(np.hypot(rp-R,zp)-rr).max().round(6))
    # known-bad: stretch the 4th axis -> corners leave the Clifford torus
    S=[np.array([v[0],v[1],v[2],v[3]*1.3]) for v in V]; S=[s/np.linalg.norm(s) for s in S]
    print('KB stretched tesseract, max off Clifford torus:',round(max(abs(np.hypot(s[0],s[1])-1/math.sqrt(2)) for s in S),6))
    # known-bad: rewire one edge of the grid
    bad=list(E); i,j=bad[0]; k=[x for x in range(16) if x not in (i,j) and (i,x) not in E and (x,i) not in E][0]; bad[0]=(i,k)
    rb=run_i13(lap(16,bad),2.0,'/tmp/q4bad.i13'); print('KB one edge rewired, I-13:',{k2:round(v,6) for k2,v in rb.items() if k2 in ('GAP','CLAIM_OK','ZERO_MODES')}, 'spectrum',np.round(np.sort(np.linalg.eigvalsh(lap(16,bad))),4))
    json.dump(dict(V=[v.tolist() for v in V],E=E,grid=grid,R=R,r=rr),open('tesseract.json','w'))
