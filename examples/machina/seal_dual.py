r"""reobserve v0+4 (2026-12-11): the dual seal. seal_check.py (v0+33) stays frozen; this file runs the SAME weighted sum
(its def lines are read from seal_check.py, not retyped) beside a polynomial hash H = sum b_i * 131^(n-1-i) mod 1000000007.
New route for H: Horner over 32-byte blocks, blocks combined by divide and conquer with the RIGHT part a power of two in
blocks, so each split's multiplier 131^(32 * 2^d) comes from a table squared once (T0..T20), not a fresh power per split.
Rows: PAGE as SEAL.md (id | file | ck | value | earned); polynomial values in SEAL_POLY.md (id | file | ph | value | earned).
I-13 numbers are IEEE doubles (exact to 2^53), so every product goes through sdMul, which splits one factor at 2^15 and keeps
every intermediate under 7e13. A row is DUAL-OK only if the old sum matches AND (when it has a polynomial row) H matches. Python reads rows and bytes only.
Usage: seal_dual.py PAGE [--only RID[,RID..]] [--swap RID PATH] [--emit]   (--emit: print H for rows, for writing SEAL_POLY.md)
As a module: prog(rows_with_bytes) -> I-13 source; run(src) -> (outputs, steps)."""
import re,sys,subprocess,os
_sc=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'seal_check.py')).read()
OLD=[s.replace('\\"','"') for s in re.findall(r'"(def (?:lin|ck)\(.*?)"',_sc)]
NEW=['I PR <- 1000000007','I BASE <- 131',
'def sdMul(I sda, I sdb) { I sdb0 <- sdb % 32768 I sdb1 <- (sdb - sdb0) / 32768 -> (((sda * sdb1) % PR) * 32768 + sda * sdb0) % PR }',
'def sdPow(I b, I e) { if e == 0 { -> 1 } I h <- sdPow(b, (e - e % 2) / 2) I hh <- sdMul(h, h) if e % 2 == 1 { -> sdMul(hh, b) } -> hh }',
'def sdLin(I A, I i, I hi, I acc) { if i >= hi { -> acc } -> sdLin(A, i + 1, hi, (acc * BASE + A[i]) % PR) }',
'def sdTop(I m, I p, I d) { if p * 2 >= m { -> d } -> sdTop(m, p * 2, d + 1) }',
'def sdComb(I A, I SDT, I sdlo, I sdhi) { if sdhi - sdlo == 1 { -> sdLin(A, sdlo * 32, sdlo * 32 + 32, 0) } I sdd <- sdTop(sdhi - sdlo, 1, 0) I sdm <- sdhi - sdTwo(sdd) -> (sdMul(sdComb(A, SDT, sdlo, sdm), SDT[sdd]) + sdComb(A, SDT, sdm, sdhi)) % PR }',
'def sdTwo(I d) { if d == 0 { -> 1 } -> 2 * sdTwo(d - 1) }',
'def sdH(I A, I SDT, I sdn) { I sdr <- sdn % 32 I sdnb <- (sdn - sdr) / 32 I sdh <- 0 if sdnb > 0 { sdh <- sdComb(A, SDT, 0, sdnb) } -> (sdMul(sdh, sdPow(BASE, sdr)) + sdLin(A, sdnb * 32, sdn, 0)) % PR }',
'I T0 <- sdPow(BASE, 32)']+[f'I T{d} <- sdMul(T{d-1}, T{d-1})' for d in range(1,21)]+['I SDT <- ['+', '.join(f'T{d}' for d in range(21))+']']
def prog(items,old=True,new=True):
    L=(['I P <- 1000000007']+OLD if old else [])+(NEW if new else [])
    for rid,b,ck,ph in items:
        L.append(f"I B_{rid} <- [{', '.join(str(x) for x in b)}]")
        if old: L.append(f"I CK_{rid} <- ck(B_{rid}, 0, {len(b)})")
        if new: L.append(f"I PH_{rid} <- sdH(B_{rid}, SDT, {len(b)})")
        if ck is not None or ph is not None:
            L.append(f"I OKC_{rid} <- 0"); L.append(f"if CK_{rid} == {ck} {{ OKC_{rid} <- 1 }}")
            if ph is None: L.append(f"I OKP_{rid} <- 1")
            else: L.append(f"I OKP_{rid} <- 0"); L.append(f"if PH_{rid} == {ph} {{ OKP_{rid} <- 1 }}")
            L.append(f"I DUAL_{rid} <- OKC_{rid} * OKP_{rid}")
    if any(c is not None or p is not None for _,_,c,p in items):
        L.append(f"I ROWS <- {len(items)}"); L.append("I DUALOK <- "+" + ".join(f"DUAL_{r}" for r,_,_,_ in items)); L.append("I REFUSED <- ROWS - DUALOK")
    return "\n".join(L)+"\n"
def rows(page):
    out=[]
    for blk in re.findall(r"<!-- SEAL -->(.*?)<!-- /SEAL -->",open(page).read(),re.S):
        for ln in blk.strip().splitlines():
            p=[x.strip() for x in ln.split("|")]
            if len(p)==5: out.append(p)
    return out
if __name__=="__main__":
    a=sys.argv[1:]; page=a[0]; only=a[a.index('--only')+1].split(',') if '--only' in a else None
    swap={a[a.index('--swap')+1]:a[a.index('--swap')+2]} if '--swap' in a else {}
    poly={r[0]:r[3] for r in rows('SEAL_POLY.md')} if os.path.exists('SEAL_POLY.md') else {}
    R=[r for r in rows(page) if not only or r[0] in only]
    emit='--emit' in a
    items=[(r[0],open(swap.get(r[0],r[1]),'rb').read(),None if emit else r[3],None if emit else poly.get(r[0])) for r in R]
    src=prog(items); tag=os.environ.get('SD_TAG','sd'); open(f'{tag}_dual.i13','w').write(src)
    out=subprocess.run(["/home/claude/i13-h1.1/target/release/i13","run",f"{tag}_dual.i13"],capture_output=True,text=True)
    o=out.stdout or out.stderr; open(f'{tag}_dual.out','w').write(o); print(o.splitlines()[0])
    print("\n".join(l for l in o.splitlines() if l.startswith(("ROWS","DUALOK","REFUSED","PH_","CK_")) or re.match(r"(OKC|OKP|DUAL)_\S+ = 0",l)))
