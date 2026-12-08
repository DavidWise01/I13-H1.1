r"""v0+23 analysis: from q_pair_P.json and q_pair_L.json, write pair_anal.i13 that tracks each ring's centre (periodic,
Voronoi split against previous centres) and radius (s^3 eta weighted mean s), all in I-13; Python only embeds the saved etas."""
import json,sys,subprocess
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ=7,32; MN=M*NZ
P=json.load(open('q_pair_P.json')); L=json.load(open('q_pair_L.json'))
etaP=[x for s in P['snaps'] for x in s[:MN]]; etaL=[x for s in L['snaps'] for x in s[:MN]]
NSN=len(P['snaps'])
src=f'''// v0+23 analysis in the house language. H = 1/8, z-length 4, NZ = 32, M = 7. Weight w = eta * s^3.
I H <- 0.125
I M <- {M}
I NZ <- {NZ}
I MN <- {MN}
I LZ <- 4
I NSN <- {NSN}
I EP <- {wide.arr(etaP)}
I EL <- {wide.arr(etaL)}
def md(I a, I n) {{ -> ((a % n) + n) % n }}
def off(I z, I c) {{ -> md(z - c + 2, LZ) - 2 }}
def ab(I a) {{ if a < 0 {{ -> 0 - a }} -> a }}
// sums for one snapshot: ring A centred cA, ring B centred cB (two = 0 means everything goes to A). Returns [WA, WdA, WsA, WB, WdB, WsB]
def sums(I E, I n, I k, I cA, I cB, I two, I O) {{ if k >= MN {{ -> O }}
  I i <- (k - k % NZ) / NZ  I j <- k % NZ  I s <- (i + 1) * H  I z <- j * H  I w <- E[n * MN + k] * s * s * s
  I dA <- off(z, cA)  I dB <- off(z, cB)
  if two > 0 {{ if ab(dB) < ab(dA) {{ O[3] <- O[3] + w  O[4] <- O[4] + w * dB  O[5] <- O[5] + w * s -> sums(E, n, k + 1, cA, cB, two, O) }} }}
  O[0] <- O[0] + w  O[1] <- O[1] + w * dA  O[2] <- O[2] + w * s -> sums(E, n, k + 1, cA, cB, two, O) }}
// track: T[4n] = centre A, T[4n+1] = radius A, T[4n+2] = centre B, T[4n+3] = radius B
def track(I E, I n, I cA, I cB, I two, I T) {{ if n >= NSN {{ -> T }}
  I O <- sums(E, n, 0, cA, cB, two, [0, 0, 0, 0, 0, 0])
  I nA <- cA + O[1] / O[0]  I nB <- cB  I rB <- 0
  if two > 0 {{ nB <- cB + O[4] / O[3]  rB <- O[5] / O[3] }}
  T[4 * n] <- nA  T[4 * n + 1] <- O[2] / O[0]  T[4 * n + 2] <- nB  T[4 * n + 3] <- rB -> track(E, n + 1, nA, nB, two, T) }}
I TP <- track(EP, 0, 1.0, 2.4, 1, {wide.arr([0]*(4*NSN))})
I TL <- track(EL, 0, 1.0, 0, 0, {wide.arr([0]*(4*NSN))})
I DT <- 0.04
I T_END <- (NSN - 1) * DT
I V_BACK <- (TP[4 * (NSN - 1)] - TP[0]) / T_END
I V_FRONT <- (TP[4 * (NSN - 1) + 2] - TP[2]) / T_END
I V_LONE <- (TL[4 * (NSN - 1)] - TL[0]) / T_END
I HALF <- (NSN - 1) / 2
I V_LONE_1ST <- (TL[4 * HALF] - TL[0]) / (HALF * DT)
I V_LONE_2ND <- (TL[4 * (NSN - 1)] - TL[4 * HALF]) / (HALF * DT)
I LONE_HALF_CHANGE <- ab(V_LONE_2ND - V_LONE_1ST) / V_LONE_1ST
I R_BACK_0 <- TP[1]
I R_BACK_END <- TP[4 * (NSN - 1) + 1]
I R_FRONT_0 <- TP[3]
I R_FRONT_END <- TP[4 * (NSN - 1) + 3]
I R_LONE_0 <- TL[1]
I R_LONE_END <- TL[4 * (NSN - 1) + 1]
I DR_BACK_VS_LONE <- (R_BACK_END - R_BACK_0) - (R_LONE_END - R_LONE_0)
I DR_FRONT_VS_LONE <- (R_FRONT_END - R_FRONT_0) - (R_LONE_END - R_LONE_0)
I C_BACK_0 <- TP[0]
I C_FRONT_0 <- TP[2]
I C_LONE_0 <- TL[0]
I GAP_0 <- TP[2] - TP[0]
I GAP_END <- TP[4 * (NSN - 1) + 2] - TP[4 * (NSN - 1)]
'''
open('pair_anal.i13','w').write(src)
r=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run','pair_anal.i13'],capture_output=True,text=True).stdout
open('pair_anal.out','w').write(r); print(r.splitlines()[0]); print('\n'.join(l for l in r.splitlines() if l[:2] in ('V_','LO','R_','DR','C_','GA','T_')))
# centre series for the ad
json.dump(dict(),open('/dev/null','w'))
