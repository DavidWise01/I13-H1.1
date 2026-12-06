import json,sys
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,16; MN=M*NZ
d=json.load(open('q_bk4f.json')); X0,Xs=d['X0'],d['X']; mp=json.load(open('map.json'))
base=(wide.lib(M,NZ,0.01,0.04)+wide.SQ).replace('I H <- 0.0625','I H <- 0.125')
S=wide.Sim(M,NZ,0.01,0.04); S.L=base; P0=S.psi(X0)
F=mp['flow']
src=(f'I X0 <- {wide.arr(X0)}\nI XS <- {wide.arr(Xs)}\nI P0 <- {wide.arr(P0)}\nI FL <- {wide.arr(F)}\n'
 'def ip(I PA, I Y, I k, I acc) { if k >= MN { -> acc } I s <- sv((k - k % NZ) / NZ) -> ip(PA, Y, k + 1, acc + PA[k] * s * Y[k] + X0[MN + k] * Y[MN + k] / s) }\n'
 'I DEN <- ip(P0, XS, 0, 0)\n'
 'def dzz(I A, I o, I i, I j) { -> (at(A, o, i, j + 1) - at(A, o, i, j - 1)) / (2 * H) }\n'
 'def tr(I O, I k) { if k >= MN { -> O } I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- sv(i)  I re <- 0 - dzz(X0, 0, i, j)  I rg <- 0 - dzz(X0, MN, i, j)\n'
 '  O[k] <- 0 - (P0[k] * s * re + X0[MN + k] * rg / s) / DEN -> tr(O, k + 1) }\n'
 f'I T <- tr({wide.arr([0]*MN)}, 0)\n'
 'def dot(I A, I B, I k, I acc) { if k >= MN { -> acc } -> dot(A, B, k + 1, acc + A[k] * B[k]) }\n'
 'def sm(I A, I k, I acc) { if k >= MN { -> acc } -> sm(A, k + 1, acc + A[k]) }\n'
 'I MA <- sm(FL, 0, 0) / MN\nI MB <- sm(T, 0, 0) / MN\n'
 'def cdot(I A, I B, I k, I acc) { if k >= MN { -> acc } -> cdot(A, B, k + 1, acc + (A[k] - MA) * (B[k] - MB)) }\n'
 'def cdd(I B, I k, I acc) { if k >= MN { -> acc } -> cdd(B, k + 1, acc + (B[k] - MB) * (B[k] - MB)) }\n'
 'def caa(I A, I k, I acc) { if k >= MN { -> acc } -> caa(A, k + 1, acc + (A[k] - MA) * (A[k] - MA)) }\n'
 'I CAB <- cdot(FL, T, 0, 0)\nI CAA <- caa(FL, 0, 0)\nI CBB <- cdd(T, 0, 0)\nI SPEED <- CAB / CBB\nI TSUM <- sm(T, 0, 0)\n')
v=S.go(src); import math
cab,caa,cbb=float(v['CAB']),float(v['CAA']),float(v['CBB'])
out=dict(corr=cab/math.sqrt(caa*cbb),speed_fit=float(v['SPEED']),trans_sum_unit=float(v['TSUM']),vm=S.vm)
print(out); json.dump(out,open('trmap.json','w'),indent=1)
