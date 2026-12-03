import json, time, numpy as np
from constructor import *
dims=parse('1x3x1x2x1x3x1'); rows=[]
def rec(name, Lp, claim, expect):
    t=time.time(); r=run_i13(Lp, claim, f'/tmp/c_{len(rows)}.i13'); dt=time.time()-t
    ok=all(abs(r.get(k,1e9)-v)<1e-6 for k,v in expect.items())
    ev=np.sort(np.linalg.eigvalsh(Lp)); npgap=min(e for e in ev if e>1e-6) if (ev>1e-6).any() else None
    rows.append(dict(name=name,result=r,expect=expect,ok=ok,numpy_gap=npgap,secs=round(dt,2)))
    print('PASS' if ok else 'FAIL', name, {k:(round(v,9) if isinstance(v,float) else v) for k,v in r.items()}, 'numpy gap', npgap, f'{dt:.2f}s')
rec('the constructor: 3 x 2 x 3 torus, claim gap 2', laplacian(dims), 2.0, dict(GAP=2, ZERO_MODES=1, CONNECTED=1, CLAIM_OK=1, LAMBDA_MAX=8))
rec('KB open box (no wrap), claim the torus gap 2', laplacian(dims, wrap=False), 2.0, dict(GAP=1, CONNECTED=1, CLAIM_OK=0))
rec('KB section 2 cut (its ring removed), claim 2', laplacian(dims, drop=(3,)), 2.0, dict(ZERO_MODES=2, CONNECTED=0, CLAIM_OK=0))
rec('KB claim a quad gap (3) for the whole', laplacian(dims), 3.0, dict(GAP=2, CLAIM_OK=0))
rec('control: a 4 x 4 torus, gap 2-2cos(pi/2) = 2', laplacian([4,4]), 2.0, dict(GAP=2, CONNECTED=1, CLAIM_OK=1))
rec('control: a 6-cycle, gap 2-2cos(pi/3) = 1', laplacian([6]), 1.0, dict(GAP=1, CONNECTED=1, CLAIM_OK=1))
json.dump(rows, open('tests.json','w'), indent=1); print(sum(r['ok'] for r in rows),'of',len(rows),'pass')
