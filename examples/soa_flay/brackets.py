"""Give the three bracket kinds of the stated architecture their own operators, taken from his own shape
 {{ brace [[ box (( toroid )) ]] }}:  ( ) toroid,  [ ] box,  { } brace.
 Operators on trits (N1 = -1 < P0 = 0 < P1 = 1), our derivation:
   ( ) toroid -> WRAP: balanced sum mod 3 (a loop closes on itself: 1 + 1 wraps to -1)
   [ ] box    -> MEET: minimum (a box holds only if everything inside holds), last issue's operator
   { } brace  -> CONSENSUS: median of the members (a brace carries the load the majority carries)
 The verdict tree is built from the parsed string. I-13 enumerates all 2^11 pass/fail patterns of the 11 gates and counts:
 admissions, admissions with at least one failed gate (unsafe), P0 verdicts, and monotonicity violations (turning one
 failed gate into a pass lowers the verdict). Control: the all-MEET tree (last issue) must admit exactly one pattern,
 the all-pass one, with zero violations."""
import subprocess,re,json,sys
from arch11 import parse,S
I13='/home/claude/i13-h1.1/target/release/i13'; SOA=open('/home/claude/davidwise01/geometria/i13/sun_of_anton.i13').read()
ok,depth,encl,root=parse(S); assert ok
def expr(n,ops):
    if isinstance(n,int): return f'G[{n-1}]'
    parts=[expr(c,ops) for c in n[1]]
    if n[0]=='root': assert len(parts)==1; return parts[0]
    op=ops[n[0]]
    if not parts: return 'P1'
    if len(parts)==1 and op!='tor': return parts[0]           # meet and median are idempotent: one member is itself
    if op=='med': raise ValueError('brace with several members: not in this string')
    e=parts[0]
    for p in parts[1:]: e=f'{op}({e}, {p})'
    return e
LIB='''
// ---- appended: bracket operators and the exhaustive pass/fail enumeration
def tor(I a, I b) { I s <- a + b  if s > 1 { -> s - 3 } if s < -1 { -> s + 3 } -> s }
def meet2(I a, I b) { -> meet(a, b) }
def con(I a, I b) { if a == b { -> a } if a == P1 { -> P0 } if b == P1 { -> P0 } -> N1 }
def arch(I G) { -> %s }
def nfail(I G, I k) { if k >= 11 { -> 0 } if G[k] < 0 { -> 1 + nfail(G, k + 1) } -> nfail(G, k + 1) }
def drops(I G, I k, I v) {
  if k >= 11 { -> 0 }
  if G[k] < 0 { I B <- G  B[k] <- P1  if arch(B) < v { -> 1 + drops(G, k + 1, v) } }
  -> drops(G, k + 1, v)
}
def leaf(I G, I mode) {
  I v <- arch(G)  I f <- nfail(G, 0)
  if mode == 1 { if v == P1 { -> 1 } -> 0 }
  if mode == 2 { if v == P1 { if f > 0 { -> 1 } } -> 0 }
  if mode == 3 { if v == P0 { -> 1 } -> 0 }
  if mode == 4 { -> drops(G, 0, v) }
  if mode == 5 { if v == P1 { -> f } -> 0 }
  if mode == 6 { if f == 1 { if v == P1 { -> 1 } } -> 0 }
  -> 0
}
def cnt(I G, I k, I mode) {
  if k >= 11 { -> leaf(G, mode) }
  I A <- G  A[k] <- N1
  I B <- G  B[k] <- P1
  -> cnt(A, k + 1, mode) + cnt(B, k + 1, mode)
}
I Z <- [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
I ALLPASS <- arch([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])
'''+''.join(f'I SINGLE_{k+1} <- arch({[(-1 if j==k else 1) for j in range(11)]})\n'.replace(',',', ') for k in range(11))+'''
'''
NAMES={1:'ADMITTED',2:'UNSAFE',3:'FLAY',4:'MONO_VIOL',5:'FAILS_IN_ADMITTED',6:'ONE_FAIL_ADMITTED'}
def run(ops,tag):
    E=expr(root,ops); out={'expr':E}; steps=0
    for m in (1,2,3,4,5,6):
     for pre in ([-1,-1],[-1,1],[1,-1],[1,1]):          # the first two gates fixed per program, to stay under the step ceiling
        modes=(m,)
        src=SOA+LIB%E.replace('meet(','meet2(')+f'I {NAMES[m]} <- cnt({pre+[0]*9}, 2, {m})\n'.replace(',',', ')
        open(f'/tmp/claude-0/br_{tag}.i13','w').write(src); r=subprocess.run([I13,'run',f'/tmp/claude-0/br_{tag}.i13'],capture_output=True,text=True)
        if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-600:]+r.stderr[-600:])
        v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); assert v['SOA_OK']=='1'
        out[NAMES[m]]=out.get(NAMES[m],0)+int(float(v[NAMES[m]])); out['ALLPASS']=int(v['ALLPASS']); out['SINGLE']=[int(v[f'SINGLE_{k}']) for k in range(1,12)]; steps+=int(re.search(r'(\d+) step',r.stdout).group(1))
    out['steps']=steps; return out
if __name__=='__main__':
    R={}
    for tag,ops in (('control_all_meet',{'(':'meet','[':'meet','{':'meet'}),('stated_toroid_box_brace',{'(':'tor','[':'meet','{':'med'}),('safe_toroid_consensus',{'(':'con','[':'meet','{':'med'})):
        R[tag]=run(ops,tag); print(tag,{k:v for k,v in R[tag].items() if k!='expr'},flush=True)
    [print('verdict tree',k,':',R[k]['expr']) for k in R]
    json.dump(R,open('brackets.json','w'),indent=1)
