"""precision v0 part one. Python lists integer tokens of 16+ digits (any 15-digit integer is below 1e15 < 2^53) in every .out
cited by SEAL.md, plus the known-bad big.out; one I-13 program counts, per file, tokens >= 9007199254740992.
Usage: python3 scan_out.py   (from precision/)"""
import re,os,sys,json
sys.path.insert(0,'../machina'); from launch import Ledger
rows=[l.split('|') for b in re.findall(r"<!-- SEAL -->(.*?)<!-- /SEAL -->",open('../machina/SEAL.md').read(),re.S) for l in b.strip().splitlines()]
files=sorted({'../machina/'+r[1].strip() for r in rows if len(r)==5 and r[1].strip().endswith('.out')})
files=[os.path.normpath(f) for f in files]+['big.out']
tok=re.compile(r'(?<![\d.eE])-?\d{16,}(?![\d.eE])')
hits={f:tok.findall(open(f,errors='replace').read()) for f in files}
with_t=[(f,t) for f,t in hits.items() if t]
src='I CEIL <- 9007199254740992\ndef paAbs(I x) { if x < 0 { -> 0 - x } -> x }\ndef paCnt(I V, I k, I n, I acc) { if k >= n { -> acc } I h <- 0 if paAbs(V[k]) >= CEIL { h <- 1 } -> paCnt(V, k + 1, n, acc + h) }\n'
for k,(f,t) in enumerate(with_t): src+=f"I N{k} <- paCnt([{', '.join(t)}], 0, {len(t)}, 0)\n"
src+=f"I FILES <- {len(files)}\nI WITHTOK <- {len(with_t)}\nI FLAGGED <- "+(" + ".join(f"paOne(N{k})" for k in range(len(with_t))) or "0")+"\n"
src=src.replace('def paCnt','def paOne(I n) { if n > 0 { -> 1 } -> 0 }\ndef paCnt')
LG=Ledger('pa_ledger.json',0.4e6,0.05e6); o,n=LG.launch('pa_out',src,20000)
json.dump({f"N{k}":f for k,(f,_) in enumerate(with_t)},open('pa_out_files.json','w'),indent=1)
print('files',o['FILES'],'with 16+ digit tokens',o['WITHTOK'],'flagged',o['FLAGGED'])
for k,(f,t) in enumerate(with_t): print(f'N{k}',o[f'N{k}'],f,len(t),'tokens')
