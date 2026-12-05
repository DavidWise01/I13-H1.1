r"""The superconducting Casimir shift warmed from 0 to Tc, in I-13 (1 nm vacuum gap, 1 um^2, aluminium as in examples/sc_shift).
 Temperature enters twice:
  - the electrode: Delta(T) from the BCS gap equation (bcs.py, in I-13); the Mattis-Bardeen T = 0 spectral shape is kept
    with Delta -> Delta(T), and the superfluid weight is scaled by tanh(Delta / 2kT), so omega_s^2 is proportional to
    Delta tanh(Delta/2kT) (dirty limit; exact for the weight, approximate for the shape: AMBER);
  - the field: a free energy over Matsubara frequencies, F/A = (kT / (8 pi d^2)) sum'_l I(zeta_l), zeta_l = l h,
    h = 4 pi k T d / (hbar c). The sum is taken term by term for l = 0..L (trapezoid weights 1/2 at both ends); beyond zeta_L
    it is replaced by its integral (hbar c / (32 pi^2 d^3)) int I dzeta (Euler-Maclaurin), log-trapezoid to 1e6 zeta_g0.
  - l = 0: TM gives nothing (both mirrors are perfect there); TE gives int x ln(1 - r^2 e^-x) dx with
    r = (x - sqrt(x^2 + Ws^2))/(x + sqrt(x^2 + Ws^2)), Ws = 2 d omega_s(T) / c; the Drude metal's TE at zero frequency is 0."""
import subprocess,re,math,sys,json,os
sys.path.insert(0,'/home/claude/infer'); from gen import lit
sys.path.insert(0,'/home/claude/scshift'); import scshift as S
I13='/home/claude/i13-h1.1/target/release/i13'
B=json.load(open('bcs.json'))['rows']; TC=0.00018*1.602176634e-19/(1.76388*1.380649e-23)
TL=open('/tmp/claude-0/TL.txt').read()
EXTRA='''
def l01(I j, I acc) { if j > 40 { -> acc * (1 / 40) / 3 } I x <- j / 40  -> l01(j + 1, acc + sw(j, 40) / (1 + x * x / (RG * RG))) }
def lhi(I T, I i, I acc) { if i > NT { -> acc * (LX / NT) / 3 } I x <- expz(i * LX / NT)  -> lhi(T, i + 1, acc + sw(i, NT) * T[i] * x / (1 + x * x / (RG * RG))) }
def ws2(I T) { -> TH * (2 * SIG0 / (PI * E0)) * WG * (l01(0, 0) + lhi(T, 0, 0)) }
def i0te(I W2, I x0, I L, I j, I M, I acc) {
  if j > M { -> acc * (L / M) / 3 }
  I x <- x0 * expz(j * L / M)  I K <- sqrtz(x * x + W2)  I r <- (x - K) / (x + K)
  -> i0te(W2, x0, L, j + 1, M, acc + sw(j, M) * x * x * ln1p(0 - r * r * expz(0 - x)))
}
def msum(I T, I D, I h, I i, I e, I L, I acc) {
  if i >= e { -> acc }
  I z <- i * h  I xi <- z * C / (2 * D)  I en <- epsn(xi)  I dl <- TH * deps(T, xi)
  I R <- xint(z, en, dl, lnk(60 / z, 0), 0, 300, 0, 0)
  I w <- 1
  if i == L { w <- 0.5 }
  -> msum(T, D, h, i + 1, e, L, acc + w * (R[0] + R[1]))
}
def tsum(I T, I D, I z0, I lz, I i, I e, I n, I acc) {
  if i >= e { -> acc }
  I z <- z0 * expz(i * lz / n)  I xi <- z * C / (2 * D)  I en <- epsn(xi)  I dl <- TH * deps(T, xi)
  I R <- xint(z, en, dl, lnk(60 / z, 0), 0, 300, 0, 0)
  I w <- 1
  if i == 0 { w <- 0.5 }
  if i == n { w <- 0.5 }
  -> tsum(T, D, z0, lz, i + 1, e, n, acc + w * z * (R[0] + R[1]))
}
'''
def head(t,gap):
    h=S.CONST.replace('I WG <- 2 * 0.00018 * EV / HBAR\n',f'I WG <- 2 * 0.00018 * {lit(gap)} * EV / HBAR\n')+S.LIB+f'I NT <- {S.NT}\nI LX <- {lit(S.LX)}\n'
    th=f'I TH <- tanhz({lit(gap*1.76388/(2*t))})\n'
    return h+'def tanhz(I x) { I e <- expz(0 - 2 * x)  -> (1 - e) / (1 + e) }\n'+th
def run(src):
    fn=f'/tmp/claude-0/warm_{os.getpid()}.i13'; open(fn,'w').write(src); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
    if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-600:]+r.stderr[-600:])
    return dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)),int(re.search(r'(\d+) step',r.stdout).group(1))
def shift(t,gap,L=40,NTAIL=160,CH=5):
    T=t*TC; vm=0; hd=head(t,gap)+S.DEPS+EXTRA+f'I T <- {TL}\nI D <- 0.000000001\nI ZG0 <- 2 * D * 2 * 0.00018 * EV / HBAR / C\nI H <- 4 * PI * KB * {lit(T)} * D / (HBAR * C)\n'
    v,s=run(hd+'I W2 <- ws2(T) * (2 * D / C) * (2 * D / C)\nI X0 <- sqrtz(W2) * 0.000001\nI I0 <- i0te(W2, X0, lnk(60 / X0, 0), 0, 300, 0)\n'); vm+=s
    i0=float(v['I0']); acc='0'
    for a in range(1,L+1,CH):
        b=min(a+CH,L+1); v,s=run(hd+f'I A <- msum(T, D, H, {a}, {b}, {L}, {acc})\n'); vm+=s; acc=lit(float(v['A']))
    msum=float(acc); tacc='0'
    for a in range(0,NTAIL+1,CH):
        b=min(a+CH,NTAIL+1)
        v,s=run(hd+f'I ZL <- {L} * H\nI LZ <- lnk(ZG0 * 1000000 / ZL, 0)\nI A <- tsum(T, D, ZL, LZ, {a}, {b}, {NTAIL}, {tacc})\n'); vm+=s; tacc=lit(float(v['A']))
    v,s=run(hd+f'''I ZL <- {L} * H
I LZ <- lnk(ZG0 * 1000000 / ZL, 0)
I PM <- KB * {lit(T)} / (8 * PI * D * D) * 0.000000000001 / KB
I PT <- HBAR * C / (32 * PI * PI * D * D * D) * (LZ / {NTAIL}) * 0.000000000001 / KB
I F0 <- PM * 0.5 * {lit(i0)}
I FM <- PM * {acc}
I FT <- PT * {tacc}
I TOT <- F0 + FM + FT
'''); vm+=s
    return dict(t=t,gap=gap,l0_K=float(v['F0']),matsubara_K=float(v['FM']),tail_K=float(v['FT']),total_K=float(v['TOT']),vm=vm)
if __name__=='__main__':
    sel=[float(x) for x in os.environ['TS'].split(',')]; out=[]
    for row in B:
        if row['t'] in sel:
            r=shift(row['t'],row['gap'],L=int(os.environ.get('L','40'))); out.append(r); print(json.dumps(r),flush=True)
    json.dump(out,open(os.environ.get('OUT','warm.json'),'w'),indent=1)
