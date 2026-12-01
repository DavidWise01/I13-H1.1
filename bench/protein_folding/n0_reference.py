import sys
D=[(1,0),(0,1),(-1,0),(0,-1)]
def bnb(seq,bound='simple',slack=0):
    n=len(seq); H=[c=='H' for c in seq]
    cap=[0]*(n+1)                      # max new contacts that beads k..n-1 can still add
    for k in range(n-1,-1,-1): cap[k]=cap[k+1]+(H[k]*(3 if k in (0,n-1) else 2))
    # parity: on a square lattice only odd/even pairs touch
    he=[0]*(n+1); ho=[0]*(n+1)
    for k in range(n-1,-1,-1): he[k]=he[k+1]+(H[k] and k%2==0); ho[k]=ho[k+1]+(H[k] and k%2==1)
    best=[0]; nodes=[0]
    def pot(k):
        if bound=='simple': return cap[k]
        return min(cap[k], 2*min(he[0],ho[0])+2)   # parity-limited
    def rec(xs,ys,k,c,turned):
        nodes[0]+=1
        if k==n:
            if -c<best[0]: best[0]=-c
            return
        if c+pot(k)-slack<=-best[0]: return     # cannot beat current best
        x,y=xs[-1],ys[-1]
        for dx,dy in D:
            qx,qy=x+dx,y+dy
            if not turned and dy<0: continue
            hit=False; add=0
            for j in range(k):
                if xs[j]==qx and ys[j]==qy: hit=True; break
                if H[k] and j<k-1 and H[j] and abs(xs[j]-qx)+abs(ys[j]-qy)==1: add+=1
            if hit: continue
            xs.append(qx); ys.append(qy); rec(xs,ys,k+1,c+add,turned or dy!=0); xs.pop(); ys.pop()
    rec([0,1],[0,0],2,0,False); return best[0],nodes[0]
if __name__=="__main__":
    for s in ["HPHPPHHPHPPHPH","HPHPPHHPHPPHPHHPHP"]:
        for b in ("none","simple","parity"):
            if b=="none":
                import importlib; e,nn=bnb(s,'simple',slack=10**6); print(f"n={len(s)} no pruning   min {e} nodes {nn:,}")
            else: e,nn=bnb(s,b); print(f"n={len(s)} {b:8s} min {e} nodes {nn:,}")
        e,nn=bnb(s,'simple',slack=-1); print(f"n={len(s)} known-bad: bound too tight by 1 -> min {e} nodes {nn:,}")
