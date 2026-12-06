import json,sys
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
exec(open('trmap.py').read().split("v=S.go(src)")[0])
zc=d['h'][-1][4]
src+=('I SP <- SPEED\n'
 'def rs(I k, I li, I lo, I dk_i, I dk_o) { if k >= MN { -> [li, lo, dk_i, dk_o] } I i <- (k - k % NZ) / NZ  I z <- (k % NZ) * H  I r <- FL[k] - SP * T[k]\n'
 f'  I up <- 0  if z >= {zc!r} {{ up <- 1 }} if z < {zc!r} - 1 {{ up <- 1 }}\n'
 '  if up > 0 { if i <= 2 { -> rs(k + 1, li + r, lo, dk_i, dk_o) } -> rs(k + 1, li, lo + r, dk_i, dk_o) }\n'
 '  if i <= 2 { -> rs(k + 1, li, lo, dk_i + r, dk_o) } -> rs(k + 1, li, lo, dk_i, dk_o + r) }\n'
 'I RR <- rs(0, 0, 0, 0, 0)\nI R_LI <- RR[0]\nI R_LO <- RR[1]\nI R_DI <- RR[2]\nI R_DO <- RR[3]\n')
v=S.go(src)
out={k:float(v[k]) for k in ('R_LI','R_LO','R_DI','R_DO','SPEED')}; out['sum']=sum(out[k] for k in ('R_LI','R_LO','R_DI','R_DO')); print(out)
json.dump(out,open('resid.json','w'),indent=1)
