"""casimir v0: ghost-row test. Interior sum of each Jacobian form vs the same form on the ghost rows i = -1 (axis side) and i = M (wall).
X and P are re-read from the generated sums_*.i13 (no new solve)."""
import sys,json,re
sys.path.insert(0,'../ring_wide'); from wide import lib,SQ,run
M,NZ=15,32
import subprocess
def keep(stem,src):
    open(stem+'.i13','w').write(src); r=subprocess.run([wide.I13 if 'wide' in globals() else '/home/claude/i13-h1.1/target/release/i13','run',stem+'.i13'],capture_output=True,text=True)
    open(stem+'.out','w').write(r.stdout)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-900:])
    v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); v['_steps']=re.search(r'(\d+) step',r.stdout).group(1); return v
G='''
// interior (0..M-1) and ghost rows (-1, M) sums of jpp, jpx, jxp for J(P, F) with F at offset o
def row(I P, I F, I o, I i, I j, I a, I b, I c) { if j >= NZ { -> [a, b, c] }
  -> row(P, F, o, i, j + 1, a + jpp(P, 0, F, o, i, j), b + jpx(P, 0, F, o, i, j), c + jxp(P, 0, F, o, i, j)) }
def rows(I P, I F, I o, I i, I ie, I a, I b, I c) { if i >= ie { -> [a, b, c] } I R <- row(P, F, o, i, 0, 0, 0, 0) -> rows(P, F, o, i + 1, ie, a + R[0], b + R[1], c + R[2]) }
I IN <- rows(P, X, OFF, 0, M, 0, 0, 0)
I AX <- rows(P, X, OFF, -1, 0, 0, 0, 0)
I WL <- rows(P, X, OFF, M, M + 1, 0, 0, 0)
I INPP <- IN[0]
I INPX <- IN[1]
I INXP <- IN[2]
I AXPP <- AX[0]
I AXPX <- AX[1]
I AXXP <- AX[2]
I WLPP <- WL[0]
I WLPX <- WL[1]
I WLXP <- WL[2]
I INA <- (IN[0] + IN[1] + IN[2]) / 3
I GHA <- (AX[0] + AX[1] + AX[2] + WL[0] + WL[1] + WL[2]) / 3
I CLOSE <- INA + GHA
'''
out={}
for tag,off in (('ns','MN'),('nh','0')):
    s=open(f'sums_{tag}.i13').read()
    xl=re.search(r'^I X <- .*$',s,re.M).group(0); pl=re.search(r'^I P <- .*$',s,re.M).group(0)
    src=lib(M,NZ,0.0,0.02)+SQ+xl+'\n'+pl+f'\nI OFF <- {off}\n'+G
    open(f'ghost_{tag}.i13','w').write(src)
    v=keep(f'ghost_{tag}',src); n=int(v['_steps']); out[tag]={k:float(v[k]) for k in ['INPP','INPX','INXP','AXPP','AXPX','AXXP','WLPP','WLPX','WLXP','INA','GHA','CLOSE']}; out[tag]['vm']=n
    print(tag,out[tag],flush=True)
json.dump(out,open('ghost.json','w'),indent=1)
