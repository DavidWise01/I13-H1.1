import json
from kappa import lock
if __name__=='__main__':
    out={}
    for b in (0.01,0.005):
        if b==0.01:
            r35=lock(3,5,b,0.80,1.00); r58=lock(5,8,b,r35['R'],1.00); r813=lock(8,13,b,r35['R'],r58['L'])
            r1321=lock(13,21,b,r813['R'],r58['L']); r2134=lock(21,34,b,r813['R'],r1321['L'])
            rs=[r35,r58,r813,r1321,r2134]
        else:
            r813=lock(8,13,b,0.80,1.00) if False else None
            a=out['8/13@0.01']['L']-0.003; c=out['5/8@0.01']['R']+0.003
            r1321=lock(13,21,b,out['3/5@0.01']['R'],c)
            r813b=lock(8,13,b,out['3/5@0.01']['R'],r1321['L'])
            r2134=lock(21,34,b,r813b['R'],r1321['L'])
            rs=[r813b,r1321,r2134]
        for r in rs: out[f"{r['p']}/{r['q']}@{b}"]=r
        json.dump(out,open('small.json','w'),indent=1)
