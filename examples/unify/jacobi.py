r"""Middle shell, [[ space ; kelvin / JACOBI \ casimir ]]: Jacobi's own eigenvalue method, written in I-13, on the network
 Anton admitted (the 43 of examples/soa_split3). G = A43 A43^T is the 23 x 23 Gram matrix of the residue table: how alike
 residue a and residue b look to the 43 kept neurons. Cyclic Jacobi sweeps (rotate each off-diagonal pair to zero),
 one sweep per I-13 program, the host only carrying printed numbers between programs. Mirrored bit for bit in Python.
 PREDICTION, written before the run: G is close to circulant (translation along Z_23), so its Jacobi axes are Fourier
 modes: the large eigenvalues come in near-equal pairs, each pair spanning one frequency, and the frequencies are the
 network's notes."""
import json,subprocess,re,sys,numpy as np
sys.path.insert(0,'/home/claude/infer'); from gen import lit
sys.path.insert(0,'/home/claude/soa'); from gen_adam import _sqrtz
I13='/home/claude/i13-h1.1/target/release/i13'; N=23; NN=N*N
B=json.load(open('/home/claude/soa/fe_01.json')); keep=json.load(open('/home/claude/split3/walk3.json'))['chosen_net']
A43=np.array(B['A'])[:,keep]; H=len(keep)
EPSR='0.000000000000000001'   # 1e-18: skip a rotation when |a_pq| <= 1e-18 (|a_pp| + |a_qq|)
LIB='''
def newton(I x, I y, I i) { if i >= 8 { -> y } -> newton(x, (y + x / y) / 2, i + 1) }
def scale(I y, I k) { if k == 0 { -> y } if k > 0 { -> scale(y * 2, k - 1) } -> scale(y / 2, k + 1) }
def sq4(I x, I k) { if x < 1 { -> sq4(x * 4, k - 1) } if x >= 4 { -> sq4(x / 4, k + 1) } -> scale(newton(x, 1.5, 0), k) }
def sqrtz(I x) { if x <= 0 { -> 0 } -> sq4(x, 0) }
def ab(I x) { if x < 0 { -> 0 - x } -> x }
def tt(I M, I p, I q) {
  I apq <- M[p * 23 + q]
  I tau <- (M[q * 23 + q] - M[p * 23 + p]) / (2 * apq)
  if tau >= 0 { -> 1 / (tau + sqrtz(1 + tau * tau)) }
  -> 0 - 1 / ((0 - tau) + sqrtz(1 + tau * tau))
}
def rotk(I M, I p, I q, I c, I s, I k) {
  if k >= 23 { -> M }
  if k == p { -> rotk(M, p, q, c, s, k + 1) }
  if k == q { -> rotk(M, p, q, c, s, k + 1) }
  I akp <- M[k * 23 + p]  I akq <- M[k * 23 + q]
  M[k * 23 + p] <- c * akp - s * akq
  M[p * 23 + k] <- c * akp - s * akq
  M[k * 23 + q] <- s * akp + c * akq
  M[q * 23 + k] <- s * akp + c * akq
  -> rotk(M, p, q, c, s, k + 1)
}
def rotv(I M, I p, I q, I c, I s, I k) {
  if k >= 23 { -> M }
  I vkp <- M[529 + k * 23 + p]  I vkq <- M[529 + k * 23 + q]
  M[529 + k * 23 + p] <- c * vkp - s * vkq
  M[529 + k * 23 + q] <- s * vkp + c * vkq
  -> rotv(M, p, q, c, s, k + 1)
}
def rot(I M, I p, I q) {
  I apq <- M[p * 23 + q]  I app <- M[p * 23 + p]  I aqq <- M[q * 23 + q]
  if ab(apq) <= EPSR * (ab(app) + ab(aqq)) { -> M }
  I t <- tt(M, p, q)  I c <- 1 / sqrtz(1 + t * t)  I s <- t * c
  I M2 <- rotk(M, p, q, c, s, 0)
  M2[p * 23 + p] <- app - t * apq
  M2[q * 23 + q] <- aqq + t * apq
  M2[p * 23 + q] <- 0
  M2[q * 23 + p] <- 0
  -> rotv(M2, p, q, c, s, 0)
}
def sweepq(I M, I p, I q) { if q >= 23 { -> M } -> sweepq(rot(M, p, q), p, q + 1) }
def sweep(I M, I p) { if p >= 22 { -> M } -> sweep(sweepq(M, p, p + 1), p + 1) }
def offr(I M, I r, I c, I acc) { if c >= 23 { -> acc } if c == r { -> offr(M, r, c + 1, acc) } -> offr(M, r, c + 1, acc + M[r * 23 + c] * M[r * 23 + c]) }
def off(I M, I r, I acc) { if r >= 23 { -> acc } -> off(M, r + 1, offr(M, r, 0, acc)) }
'''.replace('EPSR',EPSR)
GRAM='''
def dotk(I A, I i, I j, I k, I acc) { if k >= HH { -> acc } -> dotk(A, i, j, k + 1, acc + A[i * HH + k] * A[j * HH + k]) }
def grow(I A, I M, I i, I j) { if j >= 23 { -> M } M[i * 23 + j] <- dotk(A, i, j, 0, 0) -> grow(A, M, i, j + 1) }
def gram(I A, I M, I i) { if i >= 23 { -> M } -> gram(A, grow(A, M, i, 0), i + 1) }
def eye(I M, I i) { if i >= 23 { -> M } M[529 + i * 23 + i] <- 1 -> eye(M, i + 1) }
'''
def emit(M): return ''.join(f'I m{i} <- R[{i}]\n' for i in range(2*NN))
def run(src):
    open('/tmp/claude-0/jac.i13','w').write(src); r=subprocess.run([I13,'run','/tmp/claude-0/jac.i13'],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-500:]+r.stderr[-500:])
    v=dict(re.findall(r'^(m\d+|OFF) = (\S+)$',r.stdout,re.M)); return [float(v[f'm{i}']) for i in range(2*NN)],float(v['OFF']),int(re.search(r'(\d+) step',r.stdout).group(1))
# ---- mirror (same order)
def m_tt(M,p,q):
    apq=M[p*23+q]; tau=(M[q*23+q]-M[p*23+p])/(2*apq)
    return 1/(tau+_sqrtz(1+tau*tau)) if tau>=0 else 0-1/((0-tau)+_sqrtz(1+tau*tau))
def m_rot(M,p,q):
    apq,app,aqq=M[p*23+q],M[p*23+p],M[q*23+q]
    if abs(apq)<=float(EPSR)*(abs(app)+abs(aqq)): return M
    t=m_tt(M,p,q); c=1/_sqrtz(1+t*t); s=t*c; M=list(M)
    for k in range(23):
        if k in (p,q): continue
        akp,akq=M[k*23+p],M[k*23+q]; M[k*23+p]=c*akp-s*akq; M[p*23+k]=c*akp-s*akq; M[k*23+q]=s*akp+c*akq; M[q*23+k]=s*akp+c*akq
    M[p*23+p]=app-t*apq; M[q*23+q]=aqq+t*apq; M[p*23+q]=0.0; M[q*23+p]=0.0
    for k in range(23):
        vkp,vkq=M[529+k*23+p],M[529+k*23+q]; M[529+k*23+p]=c*vkp-s*vkq; M[529+k*23+q]=s*vkp+c*vkq
    return M
def m_sweep(M):
    for p in range(22):
        for q in range(p+1,23): M=m_rot(M,p,q)
    return M
Gm=[0.0]*(2*NN)
for i in range(23):
    for j in range(23):
        acc=0
        for k in range(H): acc=acc+A43[i,k]*A43[j,k]
        Gm[i*23+j]=acc
for i in range(23): Gm[529+i*23+i]=1.0
src=LIB+GRAM.replace('HH',str(H))+f'I A <- [{", ".join(lit(x) for x in A43.ravel())}]\nI Z <- [{", ".join(["0"]*(2*NN))}]\nI R <- sweep(eye(gram(A, Z, 0), 0), 0)\nI OFF <- off(R, 0, 0)\n'+emit(None)
M,off,steps=run(src); Mm=m_sweep(Gm); match=[M==Mm]; tot=steps; print('sweep 1: off-diagonal sum of squares',off,'| mirror bit-identical',M==Mm,flush=True)
sw=1
while off>0 and sw<15:
    src=LIB+f'I M0 <- [{", ".join(lit(x) for x in M)}]\nI R <- sweep(M0, 0)\nI OFF <- off(R, 0, 0)\n'+emit(None)
    M,off,steps=run(src); Mm=m_sweep(Mm); tot+=steps; sw+=1; match.append(M==Mm); print(f'sweep {sw}: off {off:.3e} | mirror bit-identical {M==Mm}',flush=True)
lam=np.array([M[i*23+i] for i in range(23)]); V=np.array(M[529:]).reshape(23,23)
G=A43@A43.T; ref=np.linalg.eigvalsh(G)
print('eigenvalues vs numpy eigvalsh: max relative miss',float(np.max(np.abs(np.sort(lam)-ref))/ref.max()),'| V orthogonal to',float(np.abs(V.T@V-np.eye(23)).max()))
F=np.fft.fft(V,axis=0); Pw=np.abs(F)**2
rows=[]
for j in np.argsort(-lam):
    pf=np.array([Pw[f,j]+(Pw[N-f,j] if f else 0) for f in range(12)]); f=int(pf.argmax()); rows.append((float(lam[j]),f,float(pf[f]/pf.sum())))
for r in rows[:14]: print(f'  lambda {r[0]:12.4f}  frequency {r[1]:2d}  purity {r[2]:.4f}')
fpow=np.abs(np.fft.fft(A43,axis=0))**2; note={f:float(fpow[f].sum()+fpow[N-f].sum()) for f in range(1,12)}
json.dump(dict(keep=keep,sweeps=sw,match=match,vm_steps=tot,eig=rows,ref=ref.tolist(),freq_power=note),open('jacobi.json','w'),indent=1)
print('sweeps',sw,'VM steps',tot,'| all sweeps bit-identical:',all(match))
