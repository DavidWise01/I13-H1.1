r"""v0: Kelvin + Peltier toroid, 7 nodes (quads a b c d, sectors 1 2 3), 81 quad->sector codons, steady state by
Gauss-Seidel in the house language. Args: mode = kelvin | fixed | flipb. Python only builds literals and moves numbers."""
import sys,json,subprocess,re
I13='/home/claude/i13-h1.1/target/release/i13'
mode=sys.argv[1]; KM=0 if mode=='fixed' else 1; SB=1 if mode=='flipb' else -1
K=[[0]*7 for _ in range(7)]
def link(i,j,k): K[i][j]=K[j][i]=k
link(0,1,1); link(2,3,1); link(0,2,0.2); link(1,3,0.2); link(4,5,1); link(5,6,1); link(6,4,1)
for q in range(4):
    for s in range(4,7): link(q,s,0.2)
Kf=[x for r in K for x in r]
def run(c0,c1,sweeps):
    src=f'''I KK <- {Kf}
I K0 <- 0.1
I T0 <- 1
I SI <- 0.3
I JJ <- 0.005
I KM <- {KM}
I SG <- [1, {SB}, 1, 0 - 1]
I P3 <- [1, 3, 9, 27]
def sec(I c, I q) {{ I d <- P3[q]  I u <- (c - c % d) / d -> 4 + u % 3 }}
def ksum(I T, I i, I j, I nm, I dn, I w) {{ if j >= 7 {{ if w > 0.5 {{ -> dn }} -> nm }} I k <- KK[i * 7 + j] -> ksum(T, i, j + 1, nm + k * T[j], dn + k, w) }}
def pump(I c, I i, I q, I nm, I dn, I w) {{ if q >= 4 {{ if w > 0.5 {{ -> dn }} -> nm }} I s <- sec(c, q)  I g <- SG[q]  I a <- nm  I b <- dn
  if i == q {{ a <- a + JJ  if g > 0 {{ if KM > 0 {{ b <- b - SI }} if KM < 1 {{ a <- a + SI * T0 }} }} if g < 0 {{ if KM > 0 {{ b <- b + SI }} if KM < 1 {{ a <- a - SI * T0 }} }} }}
  if i == s {{ a <- a + JJ  if g > 0 {{ if KM > 0 {{ b <- b + SI }} if KM < 1 {{ a <- a - SI * T0 }} }} if g < 0 {{ if KM > 0 {{ b <- b - SI }} if KM < 1 {{ a <- a + SI * T0 }} }} }}
  -> pump(c, i, q + 1, a, b, w) }}
def node(I T, I c, I i) {{ if i >= 7 {{ -> T }} I nm <- ksum(T, i, 0, K0 * T0, 0, 0)  I dn <- ksum(T, i, 0, 0, K0, 1)
  I n2 <- pump(c, i, 0, nm, dn, 0)  I d2 <- pump(c, i, 0, nm, dn, 1)  T[i] <- n2 / d2 -> node(T, c, i + 1) }}
def sweep(I T, I c, I n) {{ if n >= {sweeps} {{ -> T }} -> sweep(node(T, c, 0), c, n + 1) }}
def res(I T, I c, I i, I m) {{ if i >= 7 {{ -> m }} I nm <- ksum(T, i, 0, K0 * T0, 0, 0)  I dn <- ksum(T, i, 0, 0, K0, 1)
  I r <- pump(c, i, 0, nm, dn, 0) - pump(c, i, 0, nm, dn, 1) * T[i]  if r < 0 {{ r <- 0 - r }} if r > m {{ -> res(T, c, i + 1, r) }} -> res(T, c, i + 1, m) }}
def all(I O, I c) {{ if c >= {c1} {{ -> O }} I T <- sweep([1, 1, 1, 1, 1, 1, 1], c, 0)  I b <- 10 * (c - {c0})
  O[b] <- (T[0] + T[1] - T[2] - T[3]) / 2  I mx <- T[4]  I mn <- T[4]  if T[5] > mx {{ mx <- T[5] }} if T[6] > mx {{ mx <- T[6] }} if T[5] < mn {{ mn <- T[5] }} if T[6] < mn {{ mn <- T[6] }}
  O[b + 1] <- mx - mn  O[b + 2] <- res(T, c, 0, 0)  O[b + 3] <- T[0]  O[b + 4] <- T[1]  O[b + 5] <- T[2]  O[b + 6] <- T[3]  O[b + 7] <- T[4]  O[b + 8] <- T[5]  O[b + 9] <- T[6] -> all(O, c + 1) }}
I O <- all({[0]*(10*(c1-c0))}, {c0})
'''+''.join(f'I o{k} <- O[{k}]\n' for k in range(10*(c1-c0)))
    open(f'/home/claude/work/pelt_{mode}.i13','w').write(src)
    r=subprocess.run([I13,'run',f'/home/claude/work/pelt_{mode}.i13'],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise SystemExit(r.stdout[-600:]+r.stderr[-600:])
    v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); n=int(re.search(r'(\d+) step',r.stdout).group(1))
    return [float(v[f'o{k}']) for k in range(10*(c1-c0))],n
SW=int(sys.argv[2]) if len(sys.argv)>2 else 200; CH=int(sys.argv[3]) if len(sys.argv)>3 else 9
rows=[];vm=0
for c0 in range(0,81,CH):
    o,n=run(c0,min(c0+CH,81),SW); vm+=n
    rows+= [o[10*k:10*k+10] for k in range(len(o)//10)]
out=dict(mode=mode,sweeps=SW,rows=rows,vm=vm)
json.dump(out,open(f'q_{mode}.json','w'))
dl=[r[0] for r in rows]; sp=[r[1] for r in rows]; rs=[r[2] for r in rows]
q1=sum(1 for x in dl if x>1e-9); q2=sum(1 for x in sp if x>1e-9); both=[c for c in range(81) if dl[c]>1e-9 and sp[c]>1e-9]
print(mode,'max|dLD| %.3e'%max(abs(x) for x in dl),'max spread %.3e'%max(sp),'max residual %.2e'%max(rs),'Q1 yes',q1,'Q2 yes',q2,'yes/yes',len(both),'codon21',[round(x,6) for x in rows[21]],'vm',vm)
