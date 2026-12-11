"""reobserve v0+2: polynomial hash H = sum b_i * 131^(n-1-i) mod 1000000007, run in I-13 (divide and conquer:
H(lo,hi) = H(lo,mid) * 131^(hi-mid) + H(mid,hi)). Python only reads bytes and writes the program.
hashes(paths, ledger, stem) -> {path: hash string}. Run from reobserve/."""
import re
SRC='''I PR <- 1000000007
I BASE <- 131
def phPow(I b, I e) { if e == 0 { -> 1 } I h <- phPow(b, (e - e % 2) / 2) I hh <- (h * h) % PR if e % 2 == 1 { -> (hh * b) % PR } -> hh }
def phLin(I A, I i, I hi, I acc) { if i >= hi { -> acc } -> phLin(A, i + 1, hi, (acc * BASE + A[i]) % PR) }
def phH(I A, I lo, I hi) { if hi - lo <= 32 { -> phLin(A, lo, hi, 0) } I mid <- lo + (hi - lo - (hi - lo) % 2) / 2 -> ((phH(A, lo, mid) * phPow(BASE, hi - mid)) % PR + phH(A, mid, hi)) % PR }
'''
def hashes(paths,LG,stem,projected):
    src=SRC
    for k,p in enumerate(paths):
        b=open(p,'rb').read(); src+=f"I A{k} <- [{', '.join(map(str,b))}]\nI PH{k} <- phH(A{k}, 0, {len(b)})\n"
    o,n=LG.launch(stem,src,projected)
    return {p:o[f'PH{k}'] for k,p in enumerate(paths)},n
