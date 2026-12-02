# data only: snake folds that fill an L-box, all-H; plus known-bads. Expected values computed separately below.
import sys
def snake(L):
    out=[]
    for z in range(L):
        for r in range(L):
            y = r if z%2==0 else L-1-r
            for c in range(L):
                x = c if (z*L+r)%2==0 else L-1-c
                out.append((x,y,z))
    return out
def block(L,c,H):
    P=[x*L*L+y*L+z for x,y,z in c]
    return f"I L <- {L}\nI N <- {len(P)}\nI H <- [{', '.join(map(str,H))}]\nI P <- [{', '.join(map(str,P))}]\n"
L=int(sys.argv[1]); c=snake(L); kind=sys.argv[2] if len(sys.argv)>2 else "ok"
if kind=="bad_bond": c[5]=((c[5][0]+2)%L,c[5][1],c[5][2])
if kind=="bad_clash": c[7]=c[3]
print(block(L,c,[1]*len(c)),end="")
