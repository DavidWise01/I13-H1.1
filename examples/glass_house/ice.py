r"""Count the glass. Square ice on a 3 x 3 torus: 9 vertices (oxygens), 18 bonds (one hydrogen each, nearer one end).
 Ice rule: every vertex has exactly two hydrogens near it. Every one of the 2^18 = 262,144 arrow patterns is checked in
 I-13 (16 programs, early exit at the first broken vertex). Python counts the same patterns independently.
 Pauling's estimate: (3/2)^N. The number of ice-rule states is the 'glass' that survives at absolute zero; the
 proton-ordered phase (ice IX in real ice) keeps one."""
import subprocess,re,itertools,math
I13='/home/claude/i13-h1.1/target/release/i13'
P2='['+', '.join(str(2**i) for i in range(18))+']'
LIB='''
I P2 <- %s
def bit(I m, I i) { -> ((m - m %% P2[i]) / P2[i]) %% 2 }
def hix(I i, I j) { -> 3 * ((j + 3) %% 3) + (i + 3) %% 3 }
def vix(I i, I j) { -> 9 + 3 * ((j + 3) %% 3) + (i + 3) %% 3 }
def inc(I m, I i, I j) { -> bit(m, hix(i - 1, j)) + (1 - bit(m, hix(i, j))) + bit(m, vix(i, j - 1)) + (1 - bit(m, vix(i, j))) }
def okv(I m, I k) { if k >= 9 { -> 1 } if inc(m, k %% 3, (k - k %% 3) / 3) == 2 { -> okv(m, k + 1) } -> 0 }
def inn(I a, I b, I acc) { if b >= 512 { -> acc } -> inn(a, b + 1, acc + okv(a * 512 + b, 0)) }
def out(I a, I e, I acc) { if a >= e { -> acc } -> out(a + 1, e, inn(a, 0, acc)) }
''' % P2
tot=0; vm=0
for c in range(16):
    src=LIB+f'I COUNT <- out({c*32}, {c*32+32}, 0)\n'
    open('/tmp/claude-0/ice.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/ice.i13'],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-400:])
    tot+=int(float(re.search(r'^COUNT = (\S+)$',r.stdout,re.M).group(1))); vm+=int(re.search(r'(\d+) step',r.stdout).group(1))
def py():
    n=0
    for m in range(2**18):
        b=lambda i:(m>>i)&1; h=lambda i,j:b(3*(j%3)+i%3); v=lambda i,j:b(9+3*(j%3)+i%3)
        if all(h((i-1)%3,j)+(1-h(i,j))+v(i,(j-1)%3)+(1-v(i,j))==2 for j in range(3) for i in range(3)): n+=1
    return n
pn=py()
print('ice-rule states on the 3x3 torus: I-13',tot,'| Python',pn,'| VM steps',vm)
print('per vertex W^(1/9) =',tot**(1/9),'| Pauling 1.5 | (3/2)^9 =',1.5**9)
import json; json.dump(dict(count=tot,python=pn,vm=vm,per_vertex=tot**(1/9),pauling=1.5**9),open('ice.json','w'))
