"""fine_step v0 diagnosis of S4: split E = PI*H^2*(sum P*s*w + sum G^2/s) into its swirl part (G^2/s, needs no psi) and its
meridional part (the rest), at X0 and X2. E0 and E2 are copied from stA.out and efin.out (listed in DERIVED.md)."""
import sys,json; sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina'); import wide; from wide import arr; from launch import Ledger
LG=Ledger('fs_ledger.json',18.0e6,0.5e6)
X0=json.load(open('../leak_scale/fine_init.json')); X2=json.load(open('stB.json'))['X2']
src=wide.lib(15,64,0.01,0.0166,lim='minmod')+wide.SQ+'''def gs(I X, I k, I acc) { if k >= MN { -> acc } I s <- sv((k - k % NZ) / NZ) -> gs(X, k + 1, acc + X[MN + k] * X[MN + k] / s) }
'''+f'''I XA <- {arr(X0)}
I XB <- {arr(X2)}
I E0 <- 0.5583544251787753
I E2 <- 0.5519150865649819
I GA <- PI * H * H * gs(XA, 0, 0)
I GB <- PI * H * H * gs(XB, 0, 0)
I MA <- E0 - GA
I MB <- E2 - GB
I DE_PCT <- 100 * (E2 - E0) / E0
I DG_PCT <- 100 * (GB - GA) / E0
I DM_PCT <- 100 * (MB - MA) / E0
I G_SHARE <- (GB - GA) / (E2 - E0)
'''
v,n=LG.launch('diag',src,150000); print({k:v[k] for k in ('DE_PCT','DG_PCT','DM_PCT','G_SHARE','GA','GB','MA','MB')})
