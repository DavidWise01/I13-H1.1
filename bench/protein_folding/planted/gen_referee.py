"""Write an I-13 referee program for one HP fold on the 8x8x8 torus, run it, and parse its verdict.
The referee checks the fold (bonds, collisions), counts H-H contacts, and computes the parity
ceiling from the sequence alone. OPTIMAL = valid and contacts == ceiling: a proof of optimality."""
import subprocess, re, sys, json
import os
I13 = os.environ.get('I13_BIN', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../target/release/i13'))
BODY = r'''
def abs_i(I v) {
    if v < 0 { -> 0 - v }
    -> v
}
def wrapd(I a, I b) {
    I d <- abs_i(a - b)
    if d > 4 { -> 8 - d }
    -> d
}
def cellid(I x, I y, I z) { -> x * 64 + y * 8 + z }
def nxt(I v) { -> (v + 1) % 8 }
def broken(I i, I n) {
    if i >= n - 1 { -> 0 }
    I d <- wrapd(XS[i], XS[i + 1]) + wrapd(YS[i], YS[i + 1]) + wrapd(ZS[i], ZS[i + 1])
    I b <- 0
    if d != 1 { b <- 1 }
    -> b + broken(i + 1, n)
}
def place(I occ, I i, I n) {
    if i >= n { -> occ }
    I c <- cellid(XS[i], YS[i], ZS[i])
    if occ[c] == 0 { occ[c] <- i + 1 }
    -> place(occ, i + 1, n)
}
def collide(I occ, I i, I n) {
    if i >= n { -> 0 }
    I c <- cellid(XS[i], YS[i], ZS[i])
    I hit <- 0
    if occ[c] != i + 1 { hit <- 1 }
    -> hit + collide(occ, i + 1, n)
}
def pair(I occ, I i, I c) {
    I o <- occ[c]
    if o == 0 { -> 0 }
    I j <- o - 1
    if abs_i(i - j) <= 1 { -> 0 }
    if SEQ[j] == 0 { -> 0 }
    -> 1
}
def contacts(I occ, I i, I n) {
    if i >= n { -> 0 }
    I c <- 0
    if SEQ[i] == 1 {
        c <- pair(occ, i, cellid(nxt(XS[i]), YS[i], ZS[i])) + pair(occ, i, cellid(XS[i], nxt(YS[i]), ZS[i])) + pair(occ, i, cellid(XS[i], YS[i], nxt(ZS[i])))
    }
    -> c + contacts(occ, i + 1, n)
}
def faces(I i, I n) {
    if i == 0 { -> 5 }
    if i == n - 1 { -> 5 }
    -> 4
}
def side(I p, I i, I n) {
    if i >= n { -> 0 }
    I s <- 0
    if SEQ[i] == 1 {
        if i % 2 == p { s <- faces(i, n) }
    }
    -> s + side(p, i + 1, n)
}
def min_i(I a, I b) {
    if a < b { -> a }
    -> b
}
I N <- LEN
I OCC <- place(ZERO512, 0, N)
I BROKEN_BONDS <- broken(0, N)
I COLLISIONS <- collide(OCC, 0, N)
I CONTACTS <- contacts(OCC, 0, N)
I CEILING <- min_i(side(0, 0, N), side(1, 0, N))
I VALID <- 0
if BROKEN_BONDS == 0 {
    if COLLISIONS == 0 { VALID <- 1 }
}
I SANE <- 0
if CONTACTS <= CEILING { SANE <- 1 }
I OPTIMAL <- 0
if VALID == 1 {
    if CONTACTS == CEILING { OPTIMAL <- 1 }
}
I CLAIM_OK <- 0
if VALID == 1 {
    if CONTACTS == CLAIM { CLAIM_OK <- 1 }
}
'''
def program(seq, C, claim):
    arr = lambda v: '[' + ', '.join(str(x) for x in v) + ']'
    head = (f"// I-13 referee: one HP fold on the 8x8x8 torus ({len(seq)} beads)\n"
            f"I SEQ <- {arr([1 if c == 'H' else 0 for c in seq])}\n"
            f"I XS <- {arr([c[0] for c in C])}\nI YS <- {arr([c[1] for c in C])}\nI ZS <- {arr([c[2] for c in C])}\n"
            f"I ZERO512 <- {arr([0]*512)}\nI LEN <- {len(seq)}\nI CLAIM <- {claim}\n")
    return head + BODY
def judge(seq, C, claim, path='/tmp/referee.i13'):
    open(path, 'w').write(program(seq, C, claim))
    p = subprocess.run([I13, 'run', path], capture_output=True, text=True)
    if p.returncode: return dict(error=(p.stdout + p.stderr)[-400:])
    return {k: int(float(v)) for k, v in re.findall(r'^([A-Z_]+) = (-?[\d.]+)$', p.stdout, re.M)
            if k in ('BROKEN_BONDS', 'COLLISIONS', 'CONTACTS', 'CEILING', 'VALID', 'SANE', 'OPTIMAL', 'CLAIM_OK')}
if __name__ == '__main__':
    d = json.load(open('chain300.json'))
    print(judge(d['seq'], d['C'], 254))
