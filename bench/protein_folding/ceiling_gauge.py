"""CEILING GAUGE v0 (2026-12-02): how loose is the torus ceiling, measured where the truth is known.
Python finds the exact best by trying every fold (data side: I-13 can't fit a full 10-bead torus search under its 8M-step
ceiling); every ceiling comes from the I-13 torus bounder itself. usage: python3 ceiling_gauge.py <L> <n> <count> <seed>"""
import random, subprocess, sys, re
HERE = sys.path[0]; I13 = HERE + "/../../target/release/i13"
def exact(seq, L):
    n = len(seq); H = [c == "H" for c in seq]; D = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    pos = [(0,0,0), (1,0,0)]; occ = {pos[0]: 0, pos[1]: 1}; best = [0]
    def gain(i, q):
        if not H[i]: return 0
        g = 0
        for d in D:
            j = occ.get(((q[0]+d[0]) % L, (q[1]+d[1]) % L, (q[2]+d[2]) % L))
            if j is not None and j < i - 1 and H[j]: g += 1
        return g
    def rec(i, e):
        if i == n: best[0] = max(best[0], e); return
        p = pos[-1]
        for d in D:
            q = ((p[0]+d[0]) % L, (p[1]+d[1]) % L, (p[2]+d[2]) % L)
            if q in occ: continue
            occ[q] = i; pos.append(q); rec(i + 1, e + gain(i, q)); pos.pop(); del occ[q]
    rec(2, 0); return best[0]
def ceilings(seq, L):
    ha = ", ".join("1" if c == "H" else "0" for c in seq)
    src = open(HERE + "/bounder.i13").read().split("I N1C <-")[0]
    src += f"I TL <- {L}\nI HSEQ <- [{ha}]\nI TN <- {len(seq)}\n" + open(HERE + "/torus_bounder.i13").read() + open(HERE + "/torus_bounder_v0p1.i13").read()
    src += "I FACES <- TC[2]\nI PARITY <- TC[1]\n"
    open("/tmp/gauge.i13", "w").write(src); out = subprocess.run([I13, "run", "/tmp/gauge.i13"], capture_output=True, text=True).stdout
    g = lambda k: int(re.search(rf"^{k} = (-?\d+)", out, re.M).group(1))
    return g("FACES"), g("PARITY"), g("PAIRS_CEILING"), g("TORUS_CEILING_V1")
L, n, count, seed = map(int, sys.argv[1:5]); r = random.Random(seed)
rows = []
for _ in range(count):
    s = "".join(r.choice("HP") for _ in range(n))
    if s.count("H") < 2: continue
    e = exact(s, L); f, p, pr, c = ceilings(s, L)
    assert c >= e, f"UNSOUND {s} L={L} ceiling {c} exact {e}"
    rows.append((s, s.count("H"), e, f, p, pr, c)); print(f"{s} H={s.count('H'):2d} exact {e:2d} | faces {f:2d} parity {p:2d} pairs {pr:2d} -> ceiling {c:2d} gap {c-e}")
ex = sum(x[2] for x in rows); ce = sum(x[6] for x in rows); pa = sum(x[4] for x in rows); H = sum(x[1] for x in rows)
print(f"SUMMARY L={L} n={n} chains={len(rows)}: exact total {ex}, ceiling total {ce}, parity total {pa}; "
      f"ceiling/exact {ce/ex:.2f}; exact per H {ex/H:.2f}; parity per H {pa/H:.2f}; tight {sum(x[6]==x[2] for x in rows)}/{len(rows)}")
