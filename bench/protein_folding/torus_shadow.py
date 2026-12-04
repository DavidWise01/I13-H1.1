"""TORUS SHADOW v0 (2026-12-04): a skin floor for k sticky cells on an L-torus (data side; cross-check for torus_shadow.i13).
Along axis a the box splits into L*L wrapping lines; P_a = lines the cluster meets, F_a of them full, p_a = |P_a| - f_a partial.
A partial line crosses the skin at least twice, a full or empty one never: S >= 2(p_x + p_y + p_z). Counting cells:
L f_a + p_a <= k <= L f_a + (L-1) p_a, and f_a + p_a <= L*L. Shadows: k^2 <= |P_x| |P_y| |P_z| (each cell is fixed by its three
shadows; true on any product of sets, so on the torus too). Minimise 2(p_x+p_y+p_z) over whole numbers meeting all of it.
Shape only: it can never exceed the true minimum skin (a 152-cell slab on the 8-torus has 144)."""
import math
def pairs(k,L):
    out=[]
    for f in range(0,k//L+1):
        for p in range(0,L*L-f+1):
            if L*f+p<=k<=L*f+(L-1)*p: out.append((f,p))
    return out
def skin_floor(k,L):
    if k==0: return 0
    if k>=L**3: return 0
    pr=sorted(pairs(k,L),key=lambda x:x[1]);best=None;kk=k*k
    for fx,px in pr:
        if best is not None and 6*px>=best: break
        for fy,py in pr:
            if py<px: continue
            if best is not None and 2*(px+2*py)>=best: break
            need=-(-kk//((fx+px)*(fy+py)))
            for fz,pz in pr:
                if pz<py: continue
                if fz+pz>=need:
                    v=2*(px+py+pz)
                    if best is None or v<best: best=v
                    break
    return best
def ceiling(S,L):
    n=len(S);nh=S.count('H');b=sum(S[i]=='H' and S[i+1]=='H' for i in range(n-1));c=[0,0]
    for i,s in enumerate(S):
        if s=='H': c[i%2]+=5 if i in(0,n-1) else 4
    return min(c),3*nh-b-skin_floor(nh,L)//2
if __name__=='__main__':
    import sys,seqhelp
    print('8-torus, 152 sticky cells: skin floor',skin_floor(152,8),'| the 300-bead chain: parity, torus-shadow ceilings',ceiling(seqhelp.chain(1201,300),8))
