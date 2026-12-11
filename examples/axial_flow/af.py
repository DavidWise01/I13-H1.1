"""axial_flow v0 (helpers prefixed af*: an unprefixed uz/ab/ex shadowed the solver library's own; caught by the runner): a swirl puck (or its inverse) on thin_ring's v0 grid, unforced. One Euler stage builds spin from the swirl
(P = 0 at the start, since eta = 0), then the psi solve of the new state gives u_z on the axis at z0 +- 0.25.
Usage: af.py stage puck|inv  |  af.py psi puck|inv"""
import sys,re
sys.path.insert(0,'../ring_wide'); sys.path.insert(0,'../machina')
import wide; from wide import arr,rd; from launch import Ledger
MG=15; MN=MG*64; import os
LG=Ledger(os.environ.get('AFL','af')+'_ledger.json',{'af':16.0e6,'af2':13.0e6}[os.environ.get('AFL','af')],0.5e6)   # v0 note: AFL=af2
L=wide.lib(MG,64,0.01,0.0166,lim='minmod')+wide.SQ+'''I AC <- 0.25
I BZ <- 0.3
I Z0 <- 2.0
def afx(I x) { if x < 0 - 0.5 { I h <- afx(x / 2) -> h * h } -> 1 + x * (1 + x / 2 * (1 + x / 3 * (1 + x / 4 * (1 + x / 5 * (1 + x / 6 * (1 + x / 7)))))) }
def afz(I z) { -> afx(0 - (z - Z0) * (z - Z0) / (BZ * BZ)) }
def afu(I P, I j) { -> (at(P, 0, 1, j) - at(P, 0, 0 - 1, j)) / (2 * H) / sv(0) }
'''
job,prof=sys.argv[1],sys.argv[2]
zf={'puck':'afz(j * H)','inv':'(1 - 0.8 * afz(j * H))'}[prof]
L+=f'''def afs(I X, I k) {{ if k >= MN {{ -> X }} I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)
  X[MN + k] <- (1 - afx(0 - s * s / (AC * AC))) / (2 * PI) * {zf} -> afs(X, k + 1) }}
def afg(I A, I B, I k, I m) {{ if k >= MN {{ -> m }} -> afg(A, B, k + 1, mx(m, ab(A[MN + k] - B[MN + k]))) }}
def afm(I A, I k, I m) {{ if k >= MN {{ -> m }} -> afm(A, k + 1, mx(m, ab(A[k]))) }}
'''
if job=='stage':
    src=f'''I X <- afs({arr([0.0]*(2*MN))}, 0)
I P <- {arr([0.0]*MN)}
I R <- rhs(X, P, gq(X, Z1, 0), Y, 0, MN)
I N <- ax2(X, R, DT, Y, 0, MN)
I DGMAX <- afg(N, X, 0, 0)
I EMAX <- afm(N, 0, 0)
I G0MAX <- afm(gq(X, Z1, 0), 0, 0)
'''+''.join(f'I n{q} <- N[{q}]\n' for q in range(MN))
    v,_=LG.launch(f'af_stage_{prof}',L+src,4.6e6); print(prof,{k:v[k] for k in ('DGMAX','EMAX','G0MAX')})
else:
    v=dict(re.findall(r'^(\w+) = (\S+)$',open(f'af_stage_{prof}.out').read(),re.M)); N=rd(v,'n',MN)
    src=f'''I N <- {arr(N+[0.0]*MN)}
I D <- fwd(src(N, {arr([0.0]*MN)}, 0), {arr([0.0]*(2*MN))}, CT, ST, 0, M * NH)
I P <- inv(tri(D, {arr([0.0]*(2*MN))}, Q, KT, 0), {arr([0.0]*MN)}, CT, ST, 0, MN)
I UZU <- afu(P, 36)
I UZD <- afu(P, 28)
I UZ0 <- afu(P, 32)
I SYM <- ab(UZU + UZD) / ab(UZU)
I INFLOW <- 0
if UZU < 0 {{ if UZD > 0 {{ INFLOW <- 1 }} }}
I OUTFLOW <- 0
if UZU > 0 {{ if UZD < 0 {{ OUTFLOW <- 1 }} }}
'''
    o,_=LG.launch(f'af_psi_{prof}',L+src,4.0e6); print(prof,{k:o[k] for k in ('UZU','UZD','UZ0','SYM','INFLOW','OUTFLOW')})
