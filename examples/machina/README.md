# machina: a toroid as one stateful machine, from first principles

## v0 call (written before the run, 2026-12-07)
**The brief, as written:** `{brace{n[box[n(torroid(n))]]}}`, bare metal `{{ pool || brace }}` + structure `[[ 0x00 - 0x0e ]]` + operants `(( 1 + 1 = 2 ))` = one full stateful machina.

**Reading (flagged, best guess):**
- **Pool:** 15 memory cells, addresses 0x00–0x0E.
- **Brace:** the wrap, so an address past 0x0E comes back to 0x00 (counting modulo 15). The brace is what makes the machine closed: nothing can leave.
- **Operant:** ADD (1 + 1 = 2). One register, the pointer, steps by adding.
- **State:** the pointer plus the pool (a visit count per cell).
- **Torus:** 15 = 3 × 5, and 3 and 5 share no factor. So address a ↔ (a mod 3, a mod 5) is one-to-one: the 15 cells *are* a 3 × 5 torus, with a mod 3 going round the tube (poloidal) and a mod 5 going round the ring (toroidal).
- **The nesting {brace{n[box[n(torus(n))]]}}:** the same machine inside each cell of another. When the inner pointer wraps through the brace, the outer pointer adds 1, like an odometer. With n = 2 that gives 15 × 15 = 225 states.

**Calls:**
1. The 15 addresses map to 15 distinct (tube, ring) pairs: a true torus.
2. ADD 1 returns home after exactly 15 steps, visiting every cell once: 5 turns round the tube and 3 round the ring, a winding of 3/5.
3. Of the 14 non-zero step sizes, exactly 8 (those sharing no factor with 15: 1, 2, 4, 7, 8, 11, 13, 14) fill the whole torus. The other 6 close early, after 3 or 5 steps.
4. Nested, n = 2: the machine returns home after exactly 225 steps, with all 225 states visited once.

**Known-bad control:** 16 cells (0x00–0x0F) as a 4 × 4 torus. One ADD-1 pointer can't fill it: the pair (a mod 4, a mod 4) only ever lies on the diagonal, 4 of 16 cells. This must make noise.

## v0 result (2026-12-07)
`machina.i13` run once: 30,507 VM steps, peak call depth 226. Output is in `machina.out`.

| check | result |
|---|---|
| 15 addresses → distinct (tube, ring) pairs | **15 of 15** |
| ADD 1: steps to return home / cells visited | **15 / 15** |
| ADD 1: turns round the tube / round the ring | **5 / 3** (winding 3/5) |
| step sizes 1..14 that fill all 15 cells | **8**: 1, 2, 4, 7, 8, 11, 13, 14 |
| step sizes that close early | 3, 6, 9, 12 → 5 cells; 5, 10 → 3 cells |
| nested n = 2 (odometer): steps to return / states visited | **225 / 225** |
| control, 16 cells as a 4 × 4 torus: pairs hit exactly once | **0 of 16** (4 cells touched, 4 times each) |

**Calls:**
1. **LIT.** The 15 cells are a 3 × 5 torus.
2. **LIT.** ADD 1 visits every cell once in 15 steps, winding 5 tube turns against 3 ring turns.
3. **LIT.** Exactly 8 of the 14 step sizes fill the torus. The rest trace a smaller circle on it.
4. **LIT.** Nested twice, the odometer visits all 225 states and returns home.

**Control LIT:** 0x00–0x0F (16 cells) does **not** make a torus that one ADD can walk. It only ever visits the diagonal: 4 cells, 4 times each.

**Reading (first principles):**
- **The structure 0x00–0x0E is exactly right.** 15 = 3 × 5 with no shared factor, so a single register walking by ADD lives on a torus. Add one more cell (16 = 4 × 4) and that breaks.
- **The brace is the wall.** With the wrap, the machine can't leave the torus; there is no fling. The flow's singlet (v0+18) was a soft brace: it halved the leak. Counting modulo 15 is a hard brace: the leak is zero by construction.
- **Link to the flow (AMBER, by analogy):** the flow's measured winding was q ≈ 0.32, close to 1/3 but not equal. So a speck nearly closes after 3 loops round the tube, but not exactly, and over time it covers the whole surface. In the machine, the winding is exactly 3/5 and the walk closes after 15 steps, every time.

## v0+1 call (written before the run, 2026-12-07): one stateful toroid, the motion makes the vectors
**The brief:** "too many points. should be a stateful torroid right, motion makes the vectors".

**Reading (flagged, best guess):**
- **No pinned points.** One state moves on a 3-torus, and the vectors are where its motion takes it.
- **The torus:** sides 3 × 5 × 7 = 105 cells. 3, 5 and 7 share no factor, so a single pointer P (counting mod 105) is a point (P mod 3, P mod 5, P mod 7) in x, y, z. That is v0's 3 × 5 machine with a third circle added.
- **The state** is (P, V). Each tick: P ← P + V through the brace (mod 105), then V ← V + A.
- **The brief's last vectors:** 0, 1, 3, 6, 9 means velocities 1, 2, 3, 3: speed up by 1 each tick until V = 3, then cruise. Moving by the same amount in x, y and z at once is the diagonal: neither horizontal nor vertical.

**Calls:**
1. The motion reproduces the brief's vectors as positions 0, 1, 3, 6, 9: in (x, y, z), (0,0,0), (1,1,1), then (0,3,3), (0,1,6), (0,4,2) once the brace wraps them.
2. **Cruising at V = 3 can't fill the torus.** 3 divides the 3-cell circle, so x never changes. The state visits exactly **35** cells (one 5 × 7 slice) and is home after 35 ticks.
3. Cruising at a speed sharing no factor with 105 fills all 105 cells and is home after 105 ticks. Of the speeds 1–104, exactly **48** do this (φ(105)).
4. **Speeding up forever** (V = 1, 2, 3, 4 …, so P runs through the triangular numbers): T mod 3 only ever hits {0, 1}, T mod 5 only {0, 1, 3}, and T mod 7 only {0, 1, 3, 6}. So the state reaches exactly 2 × 3 × 4 = **24** cells, never more, and repeats every 210 ticks.

**Control that must make noise:** a 3 × 3 × 5 torus (two sides share the factor 3). There, diagonal motion at V = 1 can't fill it: it reaches only 15 of 45 cells.

## v0+1 result (2026-12-07)
`motion.i13`, one run: 536,628 VM steps. Output is in `motion.out`.

| check | result |
|---|---|
| motion V = 1, 2, 3, 3 from 0: positions | 0, 1, 3, 6, 9 → (0,0,0), (1,1,1), (0,3,3), (0,1,6), (0,4,2) |
| cruise at V = 3: ticks to home / cells visited / cells off the x = 0 slice | **35 / 35 / 0** |
| cruise at V = 1: ticks to home / cells visited | **105 / 105** |
| speeds 1–104 that fill all 105 cells | **48** |
| speed up forever (triangular): cells ever reached / period | **24 / 210 ticks** |
| control, 3 × 3 × 5 torus, diagonal walk: cells reached of 45 | **15** |

**Calls:**
1. **LIT.** The motion makes the brief's vectors. 0 and 1 land on the diagonal itself; from 3 on, the brace wraps them.
2. **LIT.** Cruising at 3 locks the state into one 5 × 7 slice (x stays 0): 35 cells, home after 35 ticks. 3, 6 and 9 are all multiples of the 3-cell circle, so they never move x.
3. **LIT.** 48 of the 104 speeds fill the torus.
4. **LIT.** Speeding up forever reaches exactly 24 cells (2 × 3 × 4) and repeats every 210 ticks.

**Control LIT:** sides that share a factor (3 × 3 × 5) let the diagonal reach only 15 of 45 cells.

**Reading:**
- One state and one rule are enough to make a stateful toroid.
- The speed decides whether the motion fills the whole torus or locks into a slice of it. Speeds that share a factor with a side lock in.
- The brief's 3-6-9 cruise is exactly such a lock: it rides one slice of the toroid forever.

## v0+2 call (written before the run, 2026-12-07): two states on one toroid, swapping speeds when they meet
**Setup:** the 3 × 5 × 7 toroid of v0+1 (pointer mod 105).
- State A starts at 0 with speed 3; state B starts at 1 with speed 1.
- Each tick, both move.
- **Interaction rule:** if they land on the same cell, they swap speeds.

**Calls:**
1. They meet within 105 ticks. From first principles, the gap between them changes by −2 each tick, starting at 1. Since 2 × 53 = 106 ≡ 1 (mod 105), the first meeting is at **tick 53**.
2. After the first swap, the state now at speed 3 stays in its slice until the next meeting, and the state at speed 1 visits all 105 cells.
3. The pair's combined motion repeats every 105 ticks.
   - **Refinement written before the run:** the gap now changes by +2 per tick from 0, so they meet again every 105 ticks, at the same cell, swapping each time.
   - So, ignoring which state is which, the motion repeats every 105 ticks.
   - With names kept, the speeds only return after two swaps: **210 ticks**.

**Control that must make noise:** both at speed 3, starting at 0 and 1 (different slices). The gap stays 1 forever, so they must never meet in 1000 ticks.

## v0+2 result (2026-12-07)
`two.i13`, one run: 192,072 VM steps. Output is in `two.out`.

| check | result |
|---|---|
| first meeting | **tick 53**, at cell 54 = (0, 4, 5) |
| second meeting | **tick 158** (105 later) |
| meetings in 1000 ticks | 10 (every 105 ticks from 53; the last at 998) |
| speeds just after the first swap | A = 1, B = 3 |
| between meetings: cells A visits at speed 1 | **104** in the 104 ticks measured, plus the meeting cell on the 105th: all 105 |
| between meetings: cells B visits at speed 3 / times B leaves its slice | **35 / 0** |
| period, names kept | **210** |
| period, names ignored | **105** |
| control, both at speed 3: meetings in 1000 ticks | **0** |

**Calls:**
1. **LIT.** They first meet at tick 53, as worked out.
2. **LIT.** After the swap, B (now at speed 3) never leaves its slice: 35 cells, 0 leaks. A (now at speed 1) covers the whole toroid before they meet again.
   - The measuring window was one tick short (104 ticks). The 105th cell is the meeting cell itself.
3. **LIT, with the refinement.**
   - Ignoring which state is which, the motion repeats every 105 ticks.
   - With names kept, it takes 210, because two swaps are needed to give each state its own speed back.
   - They always meet at the same cell, 54.

**Control LIT:** both at speed 3, they never meet in 1000 ticks. The gap between them never changes.

**Reading:**
- The two states pass the "lock" back and forth. Whoever holds speed 3 rides one slice; whoever holds speed 1 sweeps the whole toroid.
- Every 105 ticks they meet at the same place and trade.
- One meeting cell, one trade, one beat of 105.

## v0+3 call (written before the run, 2026-12-07): three runners
**Setup:** the toroid of v0+1, with runners A (cell 0, speed 3), B (cell 1, speed 1) and C (cell 2, speed 2).
- Each tick all three move. Then each pair that shares a cell swaps speeds, checked in the order A–B, A–C, B–C.
- If all three land together, the swaps run in that order. Such triple meetings are counted separately.

**Calls:**
1. The trades spread to more than one cell, because there are now three different gaps.
2. Ignoring names, the combined motion repeats within 315 ticks.
3. At every moment exactly one runner holds speed 3, and while it holds it, it never leaves its slice.

**Control that must make noise:** all three at speed 3, from cells 0, 1 and 2. They must never meet.

## v0+3 result (2026-12-07)
`three.i13`, one run: 874,679 VM steps. Output is in `three.out`.

| check | result |
|---|---|
| first meeting | **tick 2** |
| cells where trades happen | **3: cells 0, 6 and 54** |
| meetings in the first 500 ticks (the run checks in 500-tick chunks) | 14 |
| triple meetings | 0 |
| ticks where the number of speed-3 holders ≠ 1 | **0** |
| times the speed-3 holder left its slice | **0** |
| period, names ignored | **105** |
| control, all at speed 3: meetings | **0** |

**Calls:**
1. **LIT.** Trades now happen at 3 cells (0, 6, 54), not 1.
2. **LIT.** Ignoring names, the motion repeats in 105 ticks, well inside 315. The third runner did not lengthen the beat.
3. **LIT.** Exactly one runner holds speed 3 at every tick, and it never leaves its slice while holding it.

**Control LIT:** at equal speeds the gaps never change, so no meetings.

**One fix during the run:** the meeting-cell tally was first kept in a separate array. The language passes arrays by value, so the marks were lost (the first readout said 0 cells for 14 meetings). The tally moved inside the state array and the run was repeated. Cost: one extra 0.87M run.

## v0+4 call (written before the run, 2026-12-07): does the beat belong to the toroid?
**Setup:** the same three runners and rule as v0+3, on a 3 × 5 × 11 toroid (165 cells, pointer mod 165).

**Calls:**
1. The beat (period, names ignored) moves to **165**.
2. The speed-3 holder still never leaves its slice. 3 divides 165, so speed 3 keeps x fixed.
3. The trade cells change from {0, 6, 54}.

**Control that must make noise:** a 3 × 5 × 6 shape. 3 and 6 share a factor, so one pointer can't address it as a single torus. A speed-1 walk of 90 steps (p mod 3, p mod 5, p mod 6) must reach only lcm(3, 5, 6) = 30 of the 90 cells.

## v0+4 result (2026-12-07)
`three165.i13`, one run: 882,477 VM steps. Output is in `three165.out`.

| check | 3 × 5 × 7 (v0+3) | **3 × 5 × 11** |
|---|---|---|
| period, names ignored | 105 | **165** |
| first meeting | tick 2 | tick 2 |
| trade cells | 0, 6, 54 | **0, 6, 84** |
| ticks without exactly one speed-3 holder | 0 | 0 |
| times the speed-3 holder left its slice | 0 | 0 |
| all at speed 3: meetings | 0 | 0 |

**Control, 3 × 5 × 6:** a speed-1 walk reaches **30 of 90** cells.

**Calls:**
1. **LIT.** The beat moves with the toroid: 105 → 165. The beat belongs to the toroid, not to the runners.
2. **LIT.** The speed-3 holder never leaves its slice.
3. **LIT, partly.** Two trade cells stay (0 and 6), and one moves (54 → 84).
   - The two that stay come from the early meetings (ticks 2 and so on), which happen before anyone has gone round the ring.
   - The one that moves sits at (N + 3)/2 in both runs: (105 + 3)/2 = 54 and (165 + 3)/2 = 84. That pattern rests on two cases only, so it is **AMBER**.

**Control LIT:** with sides that share a factor, one pointer reaches only a third of the cells.

## v0+5 call (written before the run, 2026-12-07): settle the moving bench
**Setup:** the same three runners and rule as v0+3, on 3 × 5 × 13 (195 cells) and on 3 × 7 × 11 (231 cells). Every toroid so far has had 3 as a factor, and both new ones do too, so the speed-3 lane stays.

**Calls:**
- **195 cells:** beat 195, benches **0, 6 and 99** = (195 + 3)/2, and no slice leaks.
- **231 cells (the other control for the rule):**
  - The early benches 0 and 6 survive.
  - If the moving bench depends on size alone, it lands at **(231 + 3)/2 = 117**.
  - If it lands anywhere else, the rule depends on the 5-circle, and the (N + 3)/2 pattern is DEAD.
- **Generic, both sizes:** the beat equals N, and exactly one speed-3 holder exists at every tick.

## v0+5 result (2026-12-07)
`three195.i13` and `three231.i13`: 878,563 + 880,195 VM steps. Outputs are in `three195.out` and `three231.out`.

| toroid | N | beat | benches | (N + 3)/2 | leaks | one speed-3 holder at every tick |
|---|---|---|---|---|---|---|
| 3 × 5 × 7 (v0+3) | 105 | 105 | 0, 6, 54 | 54 | 0 | yes |
| 3 × 5 × 11 (v0+4) | 165 | 165 | 0, 6, 84 | 84 | 0 | yes |
| **3 × 5 × 13** | **195** | **195** | **0, 6, 99** | 99 | 0 | yes |
| **3 × 7 × 11** | **231** | **231** | **0, 6, 117** | 117 | 0 | yes |

**Calls:** **LIT on every line.**
- The moving bench lands at (N + 3)/2 on all four toroids, including 3 × 7 × 11, which has no 5. So the rule depends on size alone, and the earlier AMBER becomes **LIT (4 of 4)**.

**Why (N + 3)/2, from first principles:**
- The third bench is where the speed-1 and speed-3 runners meet. Their gap closes by 2 each tick, so finding the meeting cell means **dividing by 2 modulo N**.
- For odd N, dividing by 2 is the same as multiplying by (N + 1)/2. That is where the "half" comes from.
- Every toroid so far has odd N (3 · odd · odd), so the half always exists. The prediction this makes: on an even toroid, dividing by 2 fails, and the pattern must break.

## v0+6 call (written before the run, 2026-12-07): break the rule on purpose, on an even toroid
**Setup:** the same three runners and rule as v0+3, on 2 × 3 × 5 = 30 cells (even).

**Calls:**
1. The speed-1 and speed-3 runners can only meet when the gap between them is even. On an even toroid the gap's parity never changes as they move (it closes by 2 each tick). It changes only through swaps with C.
2. The (N + 3)/2 bench would be 16.5, which isn't a cell. So the third bench vanishes or lands somewhere else.
3. The beat is still 30.
4. The speed-3 holder still never leaves its slice, because 3 divides 30.

**Control:** 3 × 5 × 7 again, from the same script. It must still give benches 0, 6, 54.

## v0+6 result (2026-12-07)
`three30.i13`: 875,052 VM steps. The control rerun of `three.i13` took about 0.87M. Output is in `three30.out`.

| | 30 cells (even) | 105 cells (control) |
|---|---|---|
| beat | **30** | 105 |
| benches | **0, 6** (two only) | 0, 6, 54 |
| meetings between the speed-1 and speed-3 holders (first 500 ticks) | **0** | — |
| speed 1 meets speed 2 / speed 2 meets speed 3 | 16 / 17 | — |
| leaks out of the slice / ticks without exactly one speed-3 holder | 0 / 0 | 0 / 0 |

**Calls:**
1. **LIT, and stronger than called.** The speed-1 and speed-3 holders **never meet at all**.
   - Their gap starts odd and changes by 2 each tick, so on an even toroid it stays odd for ever.
   - Swaps can't rescue it: a swap only exchanges which runner carries which speed. The two runners stand on the same cell when they swap, so the speed-1 and speed-3 positions keep the same parity.
2. **LIT.** The third bench vanishes. Only 0 and 6 remain.
3. **LIT.** The beat is 30.
4. **LIT.** No leaks, and exactly one speed-3 holder at every tick.

**Control LIT:** 3 × 5 × 7 still gives 0, 6, 54.

**Reading:** the (N + 3)/2 bench is the speed-1 / speed-3 meeting point. It exists only when the size is odd, because only then can the parity of the gap between them change.

## v0+7 call (written before the run, 2026-12-07): bring the bench back on the even track
**Setup:** 30 cells. A (speed 3) starts at 0, B (speed 1) at 3, and C (speed 2) at 4. The A–B gap is now 3. Correction: that is still odd.

**Flag, written before the run:** "start the speed-1 runner at cell 3" gives a gap of 3, which is odd, not even. The parity argument from v0+6 says that start must *also* never meet. Two runs, both called now:
- **Run 1, B at 3 (as briefed):** the speed-1 and speed-3 holders never meet; no third bench.
- **Run 2, B at 2 (even gap), C at 4:** they do meet, and a third bench appears. Every A–B meeting needs 2t ≡ 2 (mod 30), so t ∈ {1, 16}. With swaps involved the cell isn't fixed in advance, so it is called only as "appears".
- Both runs: beat 30, the lane holds.

**Control:** v0+6's start (gap 1), on disk: 0 speed-1/speed-3 meetings.

## v0+7 result (2026-12-07)
`three30_b3.i13` and `three30_b2.i13`: 875,398 + 879,163 VM steps. Outputs are in the matching `.out` files.

| start (A, B, C) | A–B gap | speed-1/speed-3 meetings | benches | beat | leaks |
|---|---|---|---|---|---|
| 0, 1, 2 (v0+6, control on disk) | 1, odd | 0 | 0, 6 | 30 | 0 |
| **0, 3, 4 (as briefed)** | **3, odd** | **0** | 2, 12 | 30 | 0 |
| **0, 2, 4 (even gap)** | **2, even** | **34** | **3, 18** (speed 1 with 3), 12 (2 with 3), 0 (1 with 2) | 30 | 0 |

The bench-by-pair split is a cross-check by direct replay in Python; the house-language run gives the same cells and counts.

**Calls:**
- **LIT.** As briefed (B at 3), the gap is still odd, so the two runners never meet and no speed-1/speed-3 bench appears. The parity argument was flagged before the run, and it held.
- **LIT.** With an even gap (B at 2), the bench comes back, and there are **two** of them, cells 3 and 18, half the toroid apart.
  - Why two: 2t ≡ c (mod 30) has two solutions when it has any, 15 ticks apart, because dividing by 2 on an even ring is two-valued.
  - On odd toroids there was one solution, so one bench.
- **LIT.** Beat 30 and no leaks in both runs.

**Reading:** on an even toroid, the odd/even class of a starting gap is a conserved label.
- Odd gap: speed 1 and speed 3 never meet.
- Even gap: they meet at **two** benches, opposite each other.
- The odd-toroid bench at (N + 3)/2 is the case where those two collapse into one.

## v0+8 call (written before the run, 2026-12-07): the gcd rule beyond 2
**Setup:** a toroid of 60 cells (3 × 4 × 5, sides pairwise coprime). Two runners: A starts at 0 with speed 5, B starts at g with speed 1. They swap speeds when they land on the same cell. Every start gap g from 1 to 59 is run for 240 ticks. The speed-5 holder keeps p mod 5 fixed, because 5 divides 60.

**Calls, from first principles:**
1. The gap closes by 4 each tick, so the runners meet only when g is a multiple of 4. That holds for 14 of the 59 gaps.
2. For those 14 gaps there are exactly **4 benches, 15 cells apart**. After each swap the gap opens by 4 per tick and closes again in 15 ticks, and both runners have then moved 15 cells (mod 60). 4 = gcd(4, 60).
3. For the other 45 gaps: no meetings.
4. The speed-5 holder never leaves its slice (p mod 5).

**Control that must make noise:** gap 2 must give 0 meetings. It is one of the 45, and is singled out because last issue's rule would have let it meet.

## v0+8 result (2026-12-07)
`gcd60.i13`: 1,502,817 VM steps. The first launch kept the bench marks outside the state, and the language passes arrays by value, so it read 0 benches (the v0+3 trap again). Cost: 1.49M wasted. Output is in `gcd60.out`.

| check | result |
|---|---|
| start gaps (1–59) that ever meet | **14** |
| …of which are multiples of 4 | **14** |
| …of which have exactly 4 benches | **14** |
| multiples of 4 that never meet | 0 |
| gap 2 (control): meetings | **0** |
| gap 4: meetings in 240 ticks / benches | 16 / **5, 20, 35, 50** |
| gap 8: benches | **10, 25, 40, 55** |
| times the speed-5 holder left its slice (all 59 sweeps) | **0** |

**Calls:** all **LIT**. Meetings happen if and only if the gap is a multiple of 4. Every meeting gap gives exactly gcd(4, 60) = 4 benches, 15 apart. No slice leaks.

**Control LIT:** gap 2 never meets.

**Reading:** the bench law, measured on three rings:
- benches = gcd(closing speed, N);
- spacing = N / gcd;
- a start can meet only if gcd divides its gap.

| ring | closing speed | benches | spacing |
|---|---|---|---|
| odd N | 2 | 1 | N |
| 30 | 2 | 2 | 15 |
| 60 | 4 | 4 | 15 |

## v0+9 call (written before the run, 2026-12-07): a fast speed that doesn't divide the ring
**Setup:** the same as v0+8, but with speeds 7 and 1 on 60 cells, so the gap closes by 6 each tick. All 59 starting gaps are swept for 240 ticks. The slice check is the same as v0+8 (does the fast holder's p mod 5 change?), now as a known-bad probe.

**Calls:**
1. Only gaps divisible by 6 meet: **9** of them (6, 12, …, 54).
2. Each meeting gap meets at **6 benches, 10 apart** (gcd(6, 60) = 6).
3. 7 doesn't divide 60, so the fast runner has no slice to hold, and the slice check must report **leaks**.

**Control:** gap 4, which met in v0+8, must never meet.

## v0+9 result (2026-12-07)
`gcd60_7.i13`: 1,633,517 VM steps. Output is in `gcd60_7.out`.

| check | result |
|---|---|
| starting gaps that ever meet | **9**, all of them multiples of 6 |
| meeting gaps with exactly 6 benches | **9 of 9** |
| gap 6 benches | 7, 17, 27, 37, 47, 57 |
| gap 12 benches | 4, 14, 24, 34, 44, 54 |
| gap 4 (control) | **0 meetings** |
| fast holder leaving its p mod 5 slice | **14,160 = 59 × 240: every tick of every run** |

**Calls:** all **LIT**.
- Only the 9 gaps divisible by 6 meet, each at gcd(6, 60) = 6 benches, 10 apart.
- The fast runner holds no slice: 7 doesn't divide 60, so every step at speed 7 changes p mod 5.

**Control LIT:** gap 4 never meets.

**Reading:** the two laws are independent.
- The **bench law** depends on the *difference* of the speeds: benches = gcd(fast − slow, N).
- The **lane law** depends on the fast speed *itself*: a lane exists only if the fast speed divides N.
- Speeds 5/1 had both. Speeds 7/1 keep the benches and lose the lane.

## v0+10 call (written before the run, 2026-12-07): when the laws collide
**Setup:** 60 cells. A starts at 0 with speed 7, B at 3 with speed 4, C at 6 with speed 1. Any pair landing on the same cell swaps speeds. The starting gaps (3, 6, 3) are each divisible by the gcd for their pair, so every pair is allowed to meet.

**Calls:**
1. Meetings between the speed-7 and speed-1 holders (difference 6) land only on cells in one class mod 10: at most 6 benches, all 10 apart.
2. Meetings between pairs whose speeds differ by 3 (7 with 4, and 4 with 1) land on cells in one class mod 20 for each pair type: at most 3 benches per type, 20 apart.
3. The beat, ignoring names, is 60.
4. The speed-4 holder never leaves its lane (p mod 4). The speed-7 holder leaves it every tick.

**Control that must make noise:** all three at speed 4 must never meet.

## v0+10 result (2026-12-07)
`collide.i13`, one run: 162,879 VM steps. Output is in `collide.out`.

| pair (by speeds held) | meetings in 240 ticks | benches | spacing |
|---|---|---|---|
| 7 with 1 (difference 6) | 12 | **17, 37, 57** | 20 |
| 7 with 4 (difference 3) | 24 | **7, 27, 47** | 20 |
| 4 with 1 (difference 3) | 12 | **7, 27, 47** | 20 |

| check | result |
|---|---|
| beat (names ignored) | **60** |
| speed-4 holder leaving its lane | **0** |
| speed-7 holder changing lane | **240 of 240 ticks** |
| control, all at speed 4 | **0 meetings** |

**Calls:** all **LIT**.
- The 7–1 benches are all ≡ 7 (mod 10). The 3-difference benches are all ≡ 7 (mod 20) for both pair types.
- The beat is 60, the speed-4 lane holds, and speed 7 has no lane.

**Unexpected (LIT):**
- The 7–1 pair uses only **3 of its 6 allowed benches**, at spacing 20, not 10. The third runner's swaps thin it out.
- All six benches together are **7, 17, 27, 37, 47, 57**, the same hexagon as v0+9's gap-6 run. Here they are split between pair types: the odd tens (17, 37, 57) for 7–1, and the even tens (7, 27, 47) for both 3-difference pairs.

**Reading:** when the laws collide, the gcd law sets which cells can be benches. The swaps then choose which of them get used, and here they shared the hexagon out evenly.

## v0+11 call (written before the run, 2026-12-07): the rulebook, and a case it has not seen
**The rulebook is `RULEBOOK.md`.** It has a new master law, L0: the swap is a pass-through, so every *speed* moves freely.

**Two corrections came out of writing it, both before any run:**
- L3's bench count is refined to g / gcd(g, a).
- v0+10's "3 of 6 benches" is retracted (DEAD): it was a triple-meeting logging artifact.

**Fresh case:** four runners with speeds 1, 2, 3, 4, starting at 0, 10, 20, 30, on 60 cells, run for 120 ticks.

**Predictions** from L0 alone, computed in the house language before the run (`predict4.i13` → `predict4.out`, 88,255 VM steps):

| speeds | d | g | meetings in 120 ticks | benches |
|---|---|---|---|---|
| 1 & 2 | 1 | 1 | 2 | 50 |
| 1 & 3 | 2 | 2 | 4 | 20, 50 |
| 1 & 4 | 3 | 3 | 6 | 10, 30, 50 |
| 2 & 3 | 1 | 1 | 2 | 50 |
| 2 & 4 | 2 | 2 | 4 | **50 only** (old L3 line said 2 benches) |
| 3 & 4 | 1 | 1 | 2 | 50 |

Ticks where three or more speeds share a cell: **2**.

**Calls:**
1. **L0:** in the swap simulation, every speed's position equals p_v(0) + v·t at every tick: **0 mismatches** in 4 × 120.
2. **L2:** the beat (names ignored) is 60.
3. **L4:** all four speeds divide 60, so no holder ever leaves its lane: 0 leaks.

**Wrong rulebook lines that must fail on this run (known-bad):**
- **W1, "benches = difference":** predicts 2 benches for speeds 2 & 4. Truth (by L0): 1. On this case it fails only there, because the other differences all divide 60. The old L3 line fails in the same place.
- **W2, "runners keep their own speed":** predicts runner A at 0 + 1·t. It must disagree with the simulation at some tick.

## v0+11 result (2026-12-07)
`sim4.i13`: 187,960 VM steps. Output is in `sim4.out`.

| check | predicted | measured |
|---|---|---|
| L0: speed positions ≠ p0 + v·t | 0 | **0** (of 480) |
| L2: beat | 60 | **60** |
| L4: lane leaks | 0 | **0** |
| 1 & 2 benches (meetings) | 50 (2) | **50 (2)** |
| 1 & 3 | 20, 50 (4) | **20, 50 (4)** |
| 1 & 4 | 10, 30, 50 (6) | **10, 30, 50 (6)** |
| 2 & 3 | 50 (2) | **50 (2)** |
| **2 & 4** | **50 only (4)** | **50 only (4)** |
| 3 & 4 | 50 (2) | **50 (2)** |

**Calls:** all **LIT**. Every bench and every meeting count the rulebook predicted was exact.

**Known-bad lines:**
- **W1** ("benches = difference") and the old L3 line both predicted 2 benches for speeds 2 & 4. Measured: 1. **They make noise, as required.**
- **W2** ("runners keep their own speed") disagreed with the simulation on **87 of 120 ticks**. **Noise, as required.**

**Rulebook status after this run:** L0 LIT (0 mismatches in 480); refined L3 LIT (6 of 6 pairs); L2 and L4 LIT on a fresh case.

## v0+12 call (2026-12-07), written before any run — try to break L0
**Change:** when two runners share a cell, the faster gives **1** unit of speed to the slower (4 & 1 → 3 & 2). A gap of 1 makes that trade the same as a swap. A gap of 0 makes it nothing. A gap of 2 or more makes it an **unequal trade**, which a pass-through cannot explain. Same race as v0+11: speeds 1, 2, 3, 4 at cells 0, 10, 20, 30, on 60 cells, run for 240 ticks.

**Calls:**
1. **L0 (as written, against speeds 1–4) fails:** mismatches > 0.
2. **Beat:** the start state (0·1, 10·2, 20·3, 30·4) never comes back within 240 ticks.
3. **Benches:** the set of meeting cells differs from v0+11's {10, 20, 30, 50}.
4. **Total speed:** stays 10 on every tick, and the unwrapped sum of positions is 60 + 10t on every tick. So the centre moves at 10/4 per tick: 0 violations.
5. **Added before the run (my own call):**
   - **L0 holds piecewise.** Between unequal trades, swaps are still pass-throughs. If I re-base L0 at each unequal trade, the re-based check has **0 mismatches**.
   - **The trades run out.** Each unequal trade lowers the sum of squared speeds by 2(gap − 1) ≥ 2. Starting from 30, the only total-10 set where no gap is 2 or more is {2, 2, 3, 3}, with a sum of squares of 26. So unequal trades are finite, the speeds settle at {2, 2, 3, 3}, and the sum of squares ends at 26.
   - **Healed beat:** after settling, the state repeats with a period that divides lcm(60/2, 60/3) = 60.

**Known-bad control:** the same program in full-swap mode. It must give 0 L0 mismatches, 0 unequal trades, a beat of 60, benches {10, 20, 30, 50}, and a sum of squares of 30.

## v0+12 result (2026-12-07)
`unequal.i13` (MODE 1): 352,866 VM steps. `unequal_ctl.i13` (MODE 0, full swap): 320,714 steps. Output is in the `.out` files. An independent Python re-simulation matched every number.

| check | call | unequal trade | full-swap control |
|---|---|---|---|
| L0 as written (speeds 1–4), mismatches | > 0 / 0 | **462** of 960 | **0** |
| L0 re-based at each unequal trade | 0 / 0 | **0** | **0** |
| unequal trades (last at tick) | finite | **1** (t = 10, at cell 10: 4 & 1 → 3 & 2) | 0 |
| final speeds; sum of squares | {2,2,3,3}; 26 | **{3,2,3,2}; 26** | {1,2,3,4}; 30 |
| return to the start state | never / 60 | **never** (240 ticks) | **60** |
| period after settling | divides 60 | **60** | 60 |
| total speed ≠ 10 (ticks) | 0 | **0** | 0 |
| unwrapped sum ≠ 60 + 10t (ticks) | 0 | **0** | 0 |
| meeting cells (meetings) | ≠ {10,20,30,50} | **{10, 50} (16)** | **{10,20,30,50} (40)** |

**Calls:** all **LIT**.
- **L0 as written breaks.** 462 = 2 lost speeds × 231 ticks (t = 10…240). Speeds 1 and 4 stop existing at tick 10.
- **L0 does not break where it matters.** Re-based at the one unequal trade, the straight-line rule has 0 mismatches. So L0 is piecewise: it holds between unequal trades and breaks only at the instant of one.
- **The trades ran out after one.** The 4 & 1 meeting at tick 10 dropped the sum of squares by exactly 4 = 2(gap − 1), from 30 to 26. That is the floor for a total of 10. After it, every remaining gap is 0 or 1, so every later trade is a plain swap.
- **Conserved quantities held:** total speed 10 and centre rate 10/4, with 0 violations either way.

**Known-bad control:** the full-swap run reproduced v0+11 exactly (0 mismatches, beat 60, benches {10, 20, 30, 50}). **The unequal run makes noise; the control stays silent, as required.**

## v0+13 call (2026-12-07), written before any run — make the settling law stall
**Setup:** 30 cells, speeds 1, 1, 5, 5 (total 12, so the most even set is {3, 3, 3, 3} with Σv² = 36), the v0+12 trade (fast gives 1 to slow), and 240 ticks (8 beats of 30).
- **Stall case:** the 1-runners start at cells 0 and 2, the 5-runners at 1 and 3. Every 1-to-5 gap is odd.
- **Control:** the 1-runners start at 0 and 10, the 5-runners at 2 and 20. Every 1-to-5 gap is even.

**Why the stall case should stall:** speeds 1 and 5 differ by 4, and g = gcd(4, 30) = 2. By L3 they meet only across an even gap, and by L5 the gap's parity never changes. Equal speeds never close their gap. So no pair can ever meet.

**Calls, stall case:**
1. 0 meetings, 0 trades of any kind, 0 unequal trades.
2. Σv² = 52 on every one of the 241 recorded ticks: a flat line, stuck 16 above the floor.
3. L0 as written: 0 misses.
4. Beat 30: speed 1 repeats every 30 ticks, speed 5 every 6, and the lcm is 30.
5. Total speed 12 and centre rate 12/4 = 3 per tick, with 0 violations.

**Calls, known-bad control:** unequal trades > 0, Σv² falls, L0 as written misses > 0, and the start never returns.
- **Prediction:** it settles at {3, 3, 3, 3} with Σv² = 36.
- **AMBER caveat:** in the control the speeds pass through mixed sets such as {2, 3, 3, 4}. A pair differing by 2 has g = gcd(2, 30) = 2 and can stall by parity too. So the control may stall above 36. If it does, that is a finding, and the control has still made its noise.

**Upgrade:** Σv² is recorded on every tick inside the state array and printed as a series.

## v0+13 result (2026-12-07)
`stall.i13`: 338,311 VM steps. `stall_ctl.i13`: 404,906 steps. Σv² is printed for every tick as `SQ_SERIES` in each `.out`. An independent Python re-simulation matched every number, including the control's trade log.

| check | call | stall (odd gaps) | control (even gaps) |
|---|---|---|---|
| contacts of any kind | 0 / > 0 | **0** | **447** |
| unequal trades | 0 / > 0 | **0** | **5** (last at t = 25) |
| Σv² series | flat 52 / falls | **52 on all 241 ticks** (0 changes) | **52 → 46 → 42 → 40 → 38 → 36** at t = 2, 6, 14, 21, 25 |
| final speeds | {1,1,5,5} / {3,3,3,3} | **{1,1,5,5}** | **{3,3,3,3}** |
| L0 as written, misses | 0 / > 0 | **0** | **940** |
| L0 restarted at each unequal trade, misses | 0 / 0 | **0** | **0** |
| return to the start | 30 / never | **30** | **never** |
| total speed ≠ 12; centre off its pace | 0; 0 | **0; 0** | **0; 0** |

**Control trade log** (tick, cell, speeds in → out):
- (2, 12, 1&5 → 2&4)
- (6, 20, 2&5 → 3&4)
- (14, 14, 1&3 → 2&2)
- (21, 28, 2&4 → 3&3)
- (25, 6, 2&4 → 3&3)

Each step lowered Σv² by exactly 2(gap − 1): 6, 4, 2, 2, 2.

**Calls:** all **LIT**.
- **The settling law stalls.** Behind a parity wall (L5), runners whose speeds differ by 4 never touch. Σv² sits at 52, 16 above the floor, for all 240 ticks.
- **The AMBER line "settling always reaches the most even set" is DEAD** as a universal statement.
- **Control:** it settled all the way to 36. The 2&4 pairs (g = 2) happened to have even gaps, so the caveat in the call did not bite here.

**Not called; observed after the run (AMBER):** after settling, the control ends as two clumps. Runners at cells 25, 25, 21 and 21 all have speed 3. Equal speeds on one cell ride together forever, and each clump counts as a meeting on every tick, which is why the control logged 447 contacts.

## v0+14 call (2026-12-07), written before any run — a leak in the wall
**Setup:** 30 cells and the v0+12 trade (fast gives 1 to slow), run for 240 ticks.
- **Walled runners:** speeds 1, 1, 5, 5 at cells 0, 2, 1, 3.
- **Fifth runner:** speed 3.
  - **Main run:** it starts on cell 6, side A (even start, with the 1s).
  - **Mirror run:** it starts on cell 7, side B (odd start, with the 5s).
- **Total speed:** 15. The five-runner floor of Σv² is 45, for {3, 3, 3, 3, 3}. The start value is 61.

**Two readings, both written now:**
- **H1, the pasted call: the wall holds.**
  - The fifth runner trades only on its own side.
  - **Cross-side trades: 0.** The side-A speed total stays at its start every tick.
  - **Σv² stops at 59 or above** (one side reaches its most even set, the other is frozen).
- **H2, my counter-call: the wall leaks.**
  - Why: every trade changes a speed by 1, so an odd speed becomes even. An even-speed runner does not change colour each tick, so the parity argument from v0+13 stops applying to it. For example, speed 2 against speed 5 closes by 3, with g = gcd(3, 30) = 3, so their meeting depends on the gap mod 3, not mod 2.
  - **Cross-side trades: > 0.** The side-A total leaves its start value, and **Σv² goes below 59** within 240 ticks.
  - I am betting on H2 for both the main and the mirror run.

**Both readings agree:** total speed stays 15 on every tick (L7). 0 violations.

**Known-bad controls for the cross-side counter** (same program, sides set by a label array):
- **Must make noise:** the v0+13 even-gap control (cells 0, 10, 2, 20), with the 1s labelled A and the 5s labelled B. Its log showed 1-with-5 trades, so cross-side trades must be > 0.
- **Must stay silent:** the v0+13 wall (cells 0, 2, 1, 3), labelled the same way. Cross-side contacts and trades must both be 0.

**Upgrade:** every trade (a contact between unequal speeds) is logged as tick, cell, runner i, runner j, and both speeds going in. Σv² and the side-A total are printed for every tick.

## v0+14 result (2026-12-07)
**Runs and costs** (outputs in the `.out` files):

| program | VM steps |
|---|---|
| `leak.i13` | 349,515 |
| `leak_mirror.i13` | 345,245 |
| `leak_noisy.i13` | 255,101 |
| `leak_silent.i13` | 236,794 |

The first pass of `leak` and `leak_mirror` (about 694K steps) was **wasted**: our house language prints only scalars, so the array outputs (series and log) were silently dropped. On the rerun, each trade is packed into one integer: `tick·10⁶ + cell·10⁴ + i·10³ + j·10² + a·10 + b`. An independent Python re-simulation matched both trade logs entry for entry. *(The unused `sqpk` helper left in the files is dead code, written after the controls ran.)*

| check | H1 (holds) | H2 (leaks) | main (5th on 6, side A) | mirror (5th on 7, side B) |
|---|---|---|---|---|
| cross-side trades | 0 | > 0 | **4** | **4** |
| side-A speed total | constant | moves | **5 → 9** (2 changes) | **2 → 6** (2 changes) |
| Σv² | stops ≥ 59 | < 59 | **61 → 45**, below 59 at t = 15 | **61 → 45**, below 59 at t = 9 |
| final speeds | — | — | **{3,3,3,3,3}**, the floor | **{3,3,3,3,3}**, the floor |
| total ≠ 15 (ticks) | 0 | 0 | **0** | **0** |
| trades (unequal), last at | — | — | 11 (6), t = 30 | 10 (6), t = 32 |

**Main-run trade log** (tick, cell, runners i & j, speeds in):
- (12, 12, 0 & 4, 1 & 3): runner 0 becomes speed **2**, an even speed.
- (14, 16, 0 & 1, 2 & 1)
- (14, 16, 0 & 4, 1 & 2)
- (14, 16, 1 & 4, 2 & 1)
- (15, 18, 0 & 3, **2 & 5**): **the first cross-side trade**, made by an even speed.
- (15, 18, 0 & 4, 3 & 2)
- (15, 18, 3 & 4, 4 & 3)
- (16, 21, 2 & 3, 5 & 3)
- (25, 27, 1 & 2, 1 & 4)
- (25, 27, 1 & 3, 2 & 4)
- (30, 18, 0 & 4, 2 & 4)

**Calls:**
- **H1 is DEAD:** the wall does not hold against a fifth runner.
- **H2 is LIT:**
  - 4 cross-side trades in each run.
  - Σv² went past 59 and reached the five-runner floor of 45 in both.
  - **All 8 of the 8 cross-side trades** have an even speed on at least one side, which is the mechanism H2 named.
- **L7 is LIT:** 0 total violations.

**Controls:**

| control | cross-side trades | cross-side contacts | contacts | Σv² | reproduces v0+13 | verdict |
|---|---|---|---|---|---|---|
| noisy | **4** | — | 447 | 52 → 36 | yes | **noise, as required** |
| silent | **0** | **0** | — | flat 52 | yes | **silent, as required** |

## v0+15 call (2026-12-07), written before any run — a leak-proof wall
**Rule:** on contact, if two speeds differ by **4 or more**, the faster gives **2** to the slower. Otherwise nothing happens. Every speed therefore stays odd. Same five runners as v0+14: speeds 1, 1, 5, 5 at cells 0, 2, 1, 3, plus a speed 3 on cell 6 (main, side A) or cell 7 (mirror, side B). 30 cells, 240 ticks.

**First-principles flag on the pasted call:** "the fifth runner trades only on its own side" predicts *some* trades. Under this rule it can trade with **nobody**: 3 differs from 1 and from 5 by 2, below the threshold of 4. The only tradeable pair is a 1 with a 5, and while all speeds stay odd, L5 and L8 keep every 1 walled from every 5.

**Calls, main and mirror:**
- 0 trades of any kind, so 0 crossings.
- Σv² flat at **61** on every tick, above 45.
- Ticks with any even speed: **0**.
- Contacts > 0: the speed 3 still meets same-side runners and passes through.
- Total speed 15: 0 violations.

**Controls:**
1. **Known-bad (must make noise):** the v0+14 one-unit trade on the main start. It must reproduce **4 crossings**, Σ 61 → 45, and even-speed ticks > 0.
2. **The trade must fire (added, so that 0 trades can't come from a broken trade):** the 2-unit rule on the v0+13 even-gap start, speeds 1, 1, 5, 5 at cells 0, 10, 2, 20. Each 1 & 5 meeting gives 3 & 3. Expected:
   - **2 trades;**
   - Σv² **52 → 44 → 36;**
   - **0** even-speed ticks.

**Upgrade:** every output is a scalar from the start:
- trades packed as tick·10⁶ + cell·10⁴ + i·10³ + j·10² + a·10 + b;
- Σv² at ticks 0, 60, 120, 180 and 240, packed;
- the minimum and maximum of Σv²;
- the count of ticks with an even speed;
- final speeds packed.

## v0+15 result (2026-12-07)
**Programs and outputs:**

| program | role | VM steps |
|---|---|---|
| `proof.i13` | main | 287,069 |
| `proof_mirror.i13` | mirror | 287,037 |
| `proof_noisy.i13` | known-bad | 333,022 |
| `proof_fire.i13` | fire check | 242,066 |

Total about 1.15M VM steps. Outputs are in the `.out` files. Every output printed as a scalar on the first pass, with no reruns. An independent Python re-simulation matched every number.

| check | call | main | mirror | known-bad (1-unit) | fire check (2-unit, even gaps) |
|---|---|---|---|---|---|
| trades (cross-side) | 0 (0) / 11 (4) / 2 | **0 (0)** | **0 (0)** | **11 (4)** | **2** |
| contacts (cross-side) | > 0 (0) | **32 (0)** | **32 (0)** | 876 (434) | 472 (471) |
| Σv² over all ticks | flat 61 / → 45 / 52 → 44 → 36 | **61 only** | **61 only** | **61 → 45** | **{52, 44, 36}** |
| ticks with an even speed | 0 / > 0 / 0 | **0** | **0** | **18** | **0** |
| total-speed violations | 0 | **0** | **0** | **0** | **0** |
| final speeds | — | 1, 1, 5, 5, 3 | 1, 1, 5, 5, 3 | 3, 3, 3, 3, 3 | 3, 3, 3, 3 |

**Calls:** all **LIT**.
- The leak-proof wall held completely. The fifth runner met same-side runners 32 times, but always with a gap of 2, so it never traded. Σv² stayed at 61, 16 above the floor.
- **The pasted line "the fifth runner trades only on its own side" is AMBER/void, not DEAD:** it never traded at all, so the line's claim was never exercised. The first-principles call (0 trades) is the one that fits.

**Controls:**
- **Known-bad:** reproduced the v0+14 trade log entry for entry (4 crossings, 18 even-speed ticks). **Noise, as required.**
- **Fire check:** the trades at (tick 2, cell 12, runners 1 & 2, 1 & 5) and (tick 10, cell 10, runners 0 & 3, 1 & 5) show the 2-unit trade works when a 1 and a 5 can meet. So "0 trades" in the main runs is the wall, not a broken trade.
- **Side note on the fire check:** the 471 cross-side contacts are the clumps riding together at speed 3. The side labels there are by speed, not by parity.

## v0+16 call (2026-12-08), written before any run — the table
**Sweep:** 90 races of 60 ticks each, on 30 cells.
- Walled runners: speeds 1, 1, 5, 5 at cells 0, 2, 1, 3.
- Fifth runner: speed v = 1…5, starting at cell c = 4…9.
- Step s = 1, 2, 3 with threshold 2s: on contact, if the gap is at least 2s, the fast runner gives s to the slow one.
- **Sides** are the starting parity of the cell: even = A, odd = B.
- **Output:** each race prints one packed number, trades·10⁸ + crossings·10⁶ + even-speed ticks·10³ + final Σv², plus 10¹⁰ if the total ever slips.
- **Cost flag:** the estimate in the recommendation (1.2M) was too low. 5,400 ticks will take a few million steps, so there is one program per step size.

**Calls (worked from first principles before running):**
1. **Step 3 (threshold 6):**
   - The largest gap in {1, 5, v} is 4, so **0 trades in all 30 races**.
   - Σv² equals its start value, 52 + v².
2. **Step 2 (threshold 4):** only a 1 and a 5 can ever trade, and while every speed stays odd the wall keeps the original 1s and 5s apart. So:
   - **v = 5 on an even cell (4, 6, 8):** exactly **1 trade** (with a 1) and **0 crossings**. Σ goes from 77 to **69**.
   - **v = 1 on an odd cell (5, 7, 9):** exactly **1 trade** (with a 5) and **0 crossings**. Σ goes from 53 to **45**.
   - **All other 24 races:** 0 trades and Σ unchanged.
   - **All 30 races:** 0 crossings.
   - Even-speed ticks are 0 except for v = 2 or 4, where the fifth runner is even on all 60 ticks. That is harmless because it never trades.
3. **Step 1 (threshold 2):**
   - **v = 1 on an even cell and v = 5 on an odd cell:** 0 trades. The fifth runner only ever meets its own speed.
   - **The other 24 races:** some trade fires.
   - **AMBER bet:** each of those 24 has at least 1 crossing within 60 ticks.
4. **All 90 races:**
   - The total speed never slips.
   - The final Σv² is never below the five-runner floor for total 12 + v.

**Anchors (known-bad and known-good, in the same programs):**
- The v0+14 rule (step 1, threshold 1) at v = 3, c = 6 **must give 4 crossings**.
- The v0+15 rule (step 2, threshold 4) at v = 3, c = 6 **must give 0 trades**.

## v0+16 result (2026-12-08)
**Programs:**

| program | VM steps | contents |
|---|---|---|
| `table_s1.i13` | 1,414,710 | 30 races + the v0+14 anchor (240 ticks) |
| `table_s2.i13` | 1,343,901 | 30 races + the v0+15 anchor |
| `table_s3.i13` | 1,175,963 | 30 races |
| `table_floor.i13` | 5,031 | corrected floor check |

Total about **3.94M**. The packed table is decoded in `table_decoded.txt`. An independent Python re-simulation matched **90 of 90** races on every field.

**Instrument fault, caught by its own flag:** in our house language `/` is float division, so `floor5` returned 52.4 instead of 35. That raised the below-floor flag on 34 races, including step-3 races with no trades, which was impossible. **The total-slip flag never fired.** The source now uses `(T − r) / 5`. Rather than rerun about 3.9M steps for one comparison, `table_floor.i13` checks the 90 final Σv² values from the outputs against the correct floors: **0 below floor**. The `.out` files are from the unfixed source.

**Calls:**

| call | result | stamp |
|---|---|---|
| Step 3: 0 trades in all 30, Σ unchanged | 30 / 30 | **LIT** |
| Step 2: 1 trade at v = 5 even cells (Σ 77 → 69) and v = 1 odd cells (Σ 53 → 45), 0 trades elsewhere, 0 crossings in all 30 | 30 / 30 exact | **LIT** |
| Step 1: 0 trades at v = 1 even and v = 5 odd | 6 / 6 | **LIT** |
| Step 1: some trade fires in each of the other 24 | **20 / 24** | **DEAD** as stated |
| Step 1 bet: at least 1 crossing wherever trades fire | **18 / 20** | **DEAD** as stated |
| Total never slips; final Σ never below the floor | 90 / 90; 0 below (corrected check) | **LIT** |
| Anchor v0+14 (step 1, threshold 1): 11 trades, 4 crossings | reproduced | **LIT (noise)** |
| Anchor v0+15 (step 2, threshold 4): 0 trades | reproduced | **LIT (silent)** |

**The six misses are one thing, found after the run: a mod-3 wall.**
- **(v, c) = (2, 5), (2, 8), (4, 4) and (4, 7): 0 trades.**
  - Speed 2 can only trade with a 5 (gap 3). They close by 3 per tick, and g = gcd(3, 30) = 3. From cells 5 and 8, the gaps to the 5s (at 1 and 3) are never a multiple of 3.
  - Speed 4 can only trade with a 1 (gap 3), so the same holds. From cells 4 and 7, the gaps to the 1s (at 0 and 2) are never a multiple of 3.
  - L3 predicted all four. I didn't apply it when writing the call.
- **(3, 4) and (3, 5): 1 trade, 0 crossings.** The 3 traded with a same-side runner, leaving two runners at speed 2 on one cell, riding together. That pair can only trade onward with a 5, and the same mod-3 wall forbids it.
- **AMBER, checked in Python only:** all six stay frozen at 600 ticks.

## v0+17 call (2026-12-08), written before any run — the wall-finder, then a prime ring
**Wall-finder (static, at the start):** for each pair (i, j) with |vᵢ − vⱼ| ≥ threshold, take g = gcd(|vᵢ − vⱼ|, N). The pair is **walled** if (pᵢ − pⱼ) mod g ≠ 0. The finder predicts "≥ 1 trade" if and only if some tradeable pair is unwalled.
- **Why this is a theorem, not a guess:** an unwalled pair meets within N/g ticks if no one's speed changes, and speeds change only by trades. So either that pair trades, or someone trades first.

**Call A, the finder on the v0+16 give-1 table (30 cells, threshold 2):**
- It agrees with the measured trade / no-trade outcome in **30 of 30** races.
- Against my v0+16 call, it corrects exactly the **4** zero-trade misses: (v, c) = (2, 5), (2, 8), (4, 4), (4, 7).
- **Flag on the pasted control ("flags exactly the 6 misses"):** the other 2 misses, (3, 4) and (3, 5), traded once and then froze. A start-only finder cannot see a wall that appears after a trade. So the start-only finder flags **4**, not 6. The re-check after each trade is part B.

**Call B, the finder re-run after each trade, at the end of each 30-cell race (60 ticks):** each race is classed as
- **floor** (all speeds within 1),
- **frozen above the floor** (every tradeable pair walled), or
- **live** (some unwalled tradeable pair remains).

(3, 4) and (3, 5) must class as **frozen**.

**Call C, give-1 on 31 cells (prime), 30 races, v = 1…5, c = 4…9:**
1. The finder reports **0 walls** in all 30. Every gcd is 1.
2. **All 30 races trade:** the 1 & 5 pair is always tradeable and unwalled.
3. **All 30 settle exactly at their floor** (35, 40, 45, 52, 59 for v = 1…5).
   - **Proof sketch:** trades are finite (L6). After the last one, any pair 2 or more apart would meet within 31 ticks. So the final state has every gap ≤ 1, which is the floor.
4. **Settle time ≤ 279 ticks**, sharper than 310. There are at most (Σ₀ − floor)/2 = 9 trades, and at most 31 ticks between trades.
5. The total never slips.

**Cost flag:** 30 × 310 ticks would be about 6M steps. Upgrade: each race stops the tick its speeds are all within 1 and records that tick. Expected total under 4M.

**Known-bad control:** the same finder run on the 30-cell table (call A) must report walls in exactly the 4 zero-trade misses, and in no other race that traded.

## v0+17 result (2026-12-08)
`finder30.i13`: 1,248,611 VM steps. `prime31.i13`: 591,203 steps. Total about **1.84M**; stopping each race at its floor kept it well under the 4M estimate. The decoded results are in `finder_decoded.txt`. An independent Python re-simulation matched **60 of 60**.

| call | result | stamp |
|---|---|---|
| **A:** the start-only finder agrees with measured trade / no-trade on the 30-cell give-1 table | **30 / 30** | **LIT** |
| **A:** it corrects exactly the 4 zero-trade misses of v0+16: (2, 5), (2, 8), (4, 4), (4, 7) | it predicts no-trade in exactly 10 races: those 4 plus the 6 I called right | **LIT** |
| **A:** the start-only finder cannot see (3, 4) and (3, 5) (they start with 2 unwalled pairs) | predicts a trade, correctly; misses the later freeze | **LIT** (the flag) |
| **B:** the re-check after trades classes (3, 4) and (3, 5) as frozen | both frozen, 6 of 6 tradeable pairs walled | **LIT** |
| **C1:** 0 walls on the prime ring | 0 in 30 | **LIT** |
| **C2:** all 30 trade | 4–6 trades each | **LIT** |
| **C3:** all 30 settle exactly at the floor | 30 / 30 | **LIT** |
| **C4:** settle by tick 279 | **max 48** (most at 23) | **LIT** (the bound is loose) |
| **C5:** total never slips | 0 flags | **LIT** |

**Class B, 30 cells, at tick 60:**
- **11** races at the floor.
- **19** races frozen above it, with every tradeable pair walled.
- **0** races still live.

So on the 30-cell table, **every stall is explained by L10 walls**. None of them was simply short of time.

## v0+18 call (2026-12-08), written before any run — tighten the clock
**Count flag:** the v0+17 table has **16** races settling at tick 23, not 17. By speed: v = 1 → 3, v = 2 → 2, v = 3 → 3, v = 4 → 6, v = 5 → 2.

**C1, arithmetic, from L0 + L3:** a speed-5 runner gains 4 cells per tick on a speed-1 runner. On 31 cells, 4⁻¹ ≡ 8, so a pair with gap (p₁ − p₅) first meets at t ≡ 8(p₁ − p₅) mod 31.

| pair | gap | first meet on 31 | first meet on 37 (4⁻¹ ≡ 28) |
|---|---|---|---|
| (1@0, 5@1) | 1 | **23** | **9** |
| (1@0, 5@3) | 3 | **7** | **27** |
| (1@2, 5@1) | — | **8** | **28** |
| (1@2, 5@3) | 1 | **23** | **9** |

The last first-meeting is **23** on 31 cells, which is the pasted call's number, and **28** on 37.

**C2, the pasted explanation, made testable:** "the races that settle at other ticks are the ones the fifth runner re-times."
- Test: run the 4-runner system (no fifth) to its settle tick.
- Call: a race settles at the 4-runner tick **iff** its tick equals it. That claim is AMBER until measured.
- Prediction, written now: the 4-runner system on 31 settles at **23**.

**C3, a clock with no ticks:** the event predictor `clock.i13` uses only L0 (straight lines) and L3 (each tradeable pair's next meeting, t ≡ gap · Δv⁻¹ mod N). It jumps from event to event and applies the same ordered trades at each event.
- **31 cells:** it must reproduce the v0+17 settle tick and trade count in **30 of 30**. This is a retrodiction.
- **37 cells:** its 30 predictions are **committed before** the tick simulation on 37 runs. The tick simulation must then match **30 of 30**.
- **Known-bad:** the claim "the 23s stay at 23" must fail on 37. At most the races the predictor itself puts at 23 may settle there.

**Cost:** the predictor is about 10 events per race, so cheap. The 37-cell tick simulation is about 0.7M VM steps.

### v0+18 predictions for 37 cells (committed before the 37-cell tick sim runs)
`clock.i13`: 953,448 VM steps (the modular inverse is found by brute-force search). Output in `clock.out`.
- **C1:** first meetings computed by the program: 23, 7, 8, 23 on 31 cells, and 9, 27, 28, 9 on 37, exactly as written by hand.
- **Retrodiction on 31:** the no-tick clock matches the v0+17 tick sim on settle tick and trade count in **30 of 30**.
- **4-runner base:** settles at **23** (4 trades, last pair 1 & 3) on 31 cells, as called. On 37 cells: **45** (4 trades, last pair 0 & 3).

**Predicted settle ticks on 37** (rows v = 1…5, columns c = 4…9):

| v | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| 1 | 22 | 33 | 45 | 22 | 11 | 24 |
| 2 | 41 | 15 | 12 | 32 | 35 | 48 |
| 3 | 45 | 25 | 45 | 43 | 45 | 46 |
| 4 | 12 | 30 | 11 | 29 | 10 | 28 |
| 5 | 45 | 27 | 32 | 37 | 19 | 28 |

Trade counts are in `clock.out`. **No race on 37 is predicted to settle at 23.** 5 races are predicted at the base tick of 45.

## v0+18 result (2026-12-08)
**Run cost:** `prime37.i13` 700,165 VM steps; with `clock.i13`, about **1.65M** in total.

| call | result | stamp |
|---|---|---|
| Count flag: 16 races at tick 23, not 17 | 16 | **LIT** (the pasted figure was off by one) |
| C1: first meetings 7, 8, 23, 23 on 31; 9, 9, 27, 28 on 37 | computed exactly | **LIT** |
| The pasted "tick 23 = the last of the slow–fast first meetings" | true: the two gap-1 pairs (0 & 2, 1 & 3) both first meet at 23 | **LIT** |
| The 4-runner system settles at 23 on 31 | 23 (4 trades) | **LIT** |
| C2, the pasted "the other races are the ones the fifth runner re-times" | true by definition (a race is re-timed exactly when its tick differs from 23), so it predicts nothing; and the other group is **14** races, not 13 | **AMBER, void as a test** |
| C3: the no-tick clock retrodicts 31 | 30 / 30 (tick and trades) | **LIT** |
| C3: **the no-tick clock predicts 37 before the run** | **30 / 30** (tick and trades), against the tick sim run afterwards | **LIT** |
| Known-bad: "the 23s stay at 23" fails on 37 | **0** races at 23 on 37 | **LIT (noise)** |
| 37 cells: 0 walls, all 30 at the floor, total never slips | 30 / 30 | **LIT** |

An independent Python re-simulation of the 37-cell tick sim gave 0 mismatches.

**Seen, not called (AMBER):** the races that settle at the 4-runner tick do not always end with the 4-runner run's last trade.
- **31 cells:** 10 of 16 end on pair 1 & 3, the same last trade as the 4-runner run. 6 end on pair 0 & 2 instead. Both gap-1 pairs meet at tick 23, and which one's trade comes last depends on the earlier history.
- **37 cells:** 4 of 5 end on the 4-runner run's last pair, 0 & 3.

So "tick 23" belongs to the ring and the starting gaps, not to any one pair of runners.

## v0+19 call (2026-12-08), written before any run — the clock with walls
**Method:** for each tradeable pair, solve Δv · t ≡ gap (mod N).
- Let g = gcd(Δv, N).
- If g does not divide the gap, the pair **never** meets: that is the wall.
- Otherwise t ≡ (gap/g) · (Δv/g)⁻¹ (mod N/g), taken as the smallest t in 1…N/g.
- The clock jumps to the earliest such t over all pairs and applies the ordered give-1 trades. It stops when all speeds are within 1 (**floor**) or no pair can ever meet (**frozen**).

**Concept flag on the upgrade:** a lookup table of inverses would still be built by search, and most differences on 30 cells have no inverse. The **extended Euclidean algorithm** returns g and the inverse in one routine of a few steps, so that is what the clock uses.

**Calls:** the comparison is against the v0+16 give-1 table (30 cells, 60 ticks) and a fresh 30-cell tick sim `tick30.i13`, which also records the tick of the last trade.
1. Trade counts: **30 / 30** match the v0+16 table.
2. Final Σv²: **30 / 30** match.
3. Verdicts: **11 floor, 19 frozen**, matching the v0+17 finder classes, 30 / 30.
4. Tick of the last trade: **30 / 30** match the tick sim. For the 11 floor races this is the settle tick; for the 19 frozen races it is the moment they froze.
5. **Cost:** the clock costs less than the tick sim (VM steps compared directly).

**Known-bad control:** the v0+18 prime-ring clock, unchanged on 30 cells. Its brute-force inverse returns 0 where none exists, so it schedules meetings that do not happen. It must disagree with the tick sim in **≥ 1** race.

## v0+19 result (2026-12-08)
**Programs** (decoded results in `wallclock_decoded.txt`):

| program | VM steps | what it ran |
|---|---|---|
| `wallclock.i13` | 721,382 | 60 races: the 30-cell table, plus the 37-cell table as a sanity check |
| `tick30.i13` | 1,063,925 | 30 races |
| `clock_bad30.i13`, first attempt | **8M, waste** | ran away and hit the VM step limit |
| `clock_bad30.i13`, rerun | 403,776 | one row, 10-event cap |

Total kept: about 2.19M. An independent Python event clock, using Python's own modular inverse and gcd, matched the I-13 tick sim **30 of 30**.

| call | result | stamp |
|---|---|---|
| 1. Trade counts match the v0+16 table | 30 / 30 | **LIT** |
| 2. Final Σv² matches | 30 / 30 | **LIT** |
| 3. Verdicts: 11 floor, 19 frozen, matching the v0+17 finder | 30 / 30 (11 / 19) | **LIT** |
| 4. Tick of the last trade matches the tick sim | 30 / 30 | **LIT** |
| 5. The clock is cheaper than the tick sim | about 12K steps per race (60 races in 721K) vs about 35K per race for the tick sim | **LIT** |
| Sanity: the clock with walls reproduces the v0+18 37-cell predictions | 30 / 30 | **LIT** |
| **Known-bad:** the prime-ring clock, unchanged, on 30 cells | first attempt: **ran past the 8M-step VM limit**. Capped rerun: **6 of 6 races fail** (hit the event cap with 0 trades; the true answer is 4–6 trades) | **LIT (noise)** |

**Why the known-bad fails:** with no inverse, its brute-force search returns 0, so it schedules every pair at t = N = 30. That is one full lap, which brings every runner back to where it was. Nothing meets, nothing trades, and it loops.

**Lesson:** a known-bad control needs a cap before it runs, not after. That cost about 8M steps, this issue's waste.

## v0+20 call (2026-12-08), written before any run — twelve runners
**Setup:** 12 runners with speeds 1…12. Speed k starts at cell **k² mod N**.
- **Flag on the start:** none was given. A linear start (speed k at cell a·k) is degenerate: positions are k·(a + t), so all 12 land on one cell at t = N − a. The quadratic start avoids that.

**Rule:** give-1 with threshold 2; trades at a tick are applied in pair order (i, j), as before.
- Total speed is 78.
- Σv² starts at 650. The floor is 510 (six 6s and six 7s), so there are at most 70 trades.

**Main run: 60 cells.**
- `tick12.i13`: ticks until the floor, or until a **tick cap of 1,500**.
- `clock12.i13`: the L12 clock (extended Euclid) jumps event to event until floor or frozen, with an **event cap of 400**.
- Both print the trade count, the last-trade tick, the final Σv², a hash of the final speeds, and a running **hash of the trade log**, H ← (31·H + t·10⁴ + i·100 + j) mod 1,000,000,007.

**Calls:**
1. **Clock and ticks agree on every trade:** equal log hash, count, last tick, final Σv² and final speeds.
2. **Verdict:** the tick run's end state, put through the wall-finder (every tradeable pair walled ⇒ frozen), matches the clock's floor-or-frozen verdict.
3. **Cost, two readings:**
   - **H-rec** (pasted): the clock uses under ⅓ of the tick run's steps.
   - **H-mine:** the clock uses **more** steps than ticking. With 66 pairs, meetings happen most ticks, and each clock event pays for up to 66 gcd/inverse solves where a tick pays for 66 cell compares.
   - I am betting on H-mine.
4. **61 cells** (prime, known-good, same rule, start k² mod 61): **0 walls**, it settles at **Σv² = 510**, and clock and ticks agree on the log hash.

**Known-bad (must make noise):** `tick12_bad.i13`, the tick run with trading switched off, run on the same 60-cell start. Its log hash and trade count must **differ** from the clock's.

**Caps** are written into every program before it runs: ticks ≤ 1,500, events ≤ 400.

## v0+20 result (2026-12-08)
| run | VM steps | trades | last trade | log hash | final Σv² | verdict | events |
|---|---|---|---|---|---|---|---|
| `clock12` (60) | **333,867** | 25 | t = 31 | 859085618 | 510 | floor | 16 |
| `tick12` (60) | **144,381** | 25 | t = 31 | 859085618 | 510 | floor | — |
| `clock12_61` | **371,611** | 27 | t = 107 | 418631561 | 510 | floor | 12 |
| `tick12_61` | **490,644** | 27 | t = 107 | 418631561 | 510 | floor | — |
| `tick12_bad` (60, trades off) | 1,379,898 | **0** | — | **0** | 650 | live | — |

Total about **2.72M** VM steps. An independent Python tick sim reproduced every hash, count and Σv².

| call | result | stamp |
|---|---|---|
| 1. Clock and ticks agree on every trade (60) | log hash, count, last tick, Σv² and speeds all equal | **LIT** |
| 2. The wall-finder verdict at the end matches | both say floor | **LIT**, but weak: nothing froze, so the "frozen" branch was not exercised |
| 3. H-rec: the clock uses < ⅓ of the tick run's steps | 60 cells: **2.31×** the tick run; 61 cells: 0.76× | **DEAD** |
| 3. H-mine: the clock costs more than ticking | 60 cells: yes, 2.31×; **61 cells: no**, 0.76× | **AMBER**: right on 60, wrong on 61 |
| 4. 61 cells: 0 walls, settles at 510, clock = ticks | 27 trades, floor at t = 107, hashes equal | **LIT** |
| Known-bad: trades off must differ from the clock | 0 trades vs 25, hash 0 vs 859085618 | **LIT (noise)** |

**What decides the cost (seen after the run, AMBER):** the number of ticks per event.
- **60 cells:** 31 ticks over 16 events, about **2 ticks per event**. A clock event (66 pair solves) costs about 21K steps; a tick costs about 4.7K. **Ticking wins.**
- **61 cells:** 107 ticks over 12 events, about **9 ticks per event**. **The clock wins.**
- **Break-even:** about 4–5 ticks per event at this size. The clock pays off on sparse races (prime rings, the slow tail), not on crowded ones.

**Waste:** the known-bad was capped at 300 ticks, but with trading off it can never reach the floor, so it ran the full 300 (1.38M steps). A cap of 60 would have said the same thing. About 1.1M steps wasted.

## v0+21 call (2026-12-08), written before any run — the hybrid clock and a race that freezes
**Hybrid rule:** tick while the last trade was ≤ 5 ticks ago. Otherwise make one L12 jump: solve every pair, jump to the earliest meeting, and trade.
- If no pair can ever meet, stop and report **frozen**.
- A trade resets the timer, so the hybrid goes back to ticking.
- **Caps** (in code): 2,000 ticks + jumps for the hybrid; the tick sim's cap is set per run (below).

**Flags:**
1. **The start is not chosen yet.**
   - Candidates: 12 runners with speeds 1…12, where speed k starts at **(k² + s·k) mod 60**, for s = 1…8.
   - The search program `hsearch.i13` runs the hybrid on each and reports its verdict and trade count.
   - **The first s that trades at least once and ends frozen is committed before any comparison run.** If none of s = 1…8 freezes, that is reported, and s widens to 16.
2. **The pasted known-bad names the wrong method.** A pure clock cannot run past a freeze: its "never" stops it. Pure ticking (no finder) is the method that cannot tell it is frozen. So the known-bad is the tick sim, which must run on to its cap (freeze tick + 60) with no more trades.
3. **Cost, worked out from the v0+20 measurements, before running:**
   - On 61 cells a tick costs ≈ 4.6K steps and a jump ≈ 31K, with meetings ≈ 9 ticks apart.
   - So the hybrid pays ≈ 5 ticks + 1 jump ≈ 54K per meeting, against the clock's 31K.

**Calls:**
- **C1:** the hybrid's trade log hash equals both pure methods' on the chosen 60-cell race. On 61 cells it equals v0+20's hash, **418631561**.
- **C2:** on the chosen race, the hybrid and the clock both say **frozen**, and the tick sim's end state, put through the wall-finder, also says frozen.
- **C3, cost:**
  - **H-rec** (pasted): the hybrid is cheaper than the cheaper pure method, on both rings.
  - **H-mine:** on 61 the hybrid costs **more** than the clock (≈ 54K vs 31K per meeting), so H-rec fails there. On the frozen 60-cell race the hybrid beats the tick sim, which cannot stop; against the clock, no call.
  - The 61-cell pure costs are reused from v0+20 (tick 490,644; clock 371,611). They are not rerun.
- **Known-bad:** the tick sim on the chosen race runs to its cap, with 0 trades after the freeze tick.

### v0+21 start chosen (committed before any comparison run)
`hsearch.i13`: 1,636,752 VM steps. Packed results are verdict·10⁶ + trades·10³ + end tick, with verdict 1 = floor and 2 = frozen.

| s | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| result | **frozen, 26 trades, t = 56** | floor, 26, t = 37 | floor, 23, t = 48 | floor, 24, t = 47 | floor, 23, t = 49 | frozen, 18, t = 34 | floor, 29, t = 70 | frozen, 18, t = 34 |

- **Chosen: s = 1**, speed k at (k² + k) mod 60. Per the hybrid, it trades 26 times and freezes at t = 56.
- The tick sim known-bad cap is therefore **56 + 60 = 116** ticks.

## v0+21 result (2026-12-08)
| run | VM steps | trades | last trade | log hash | final Σv² | verdict | stopped at | jumps |
|---|---|---|---|---|---|---|---|---|
| `hybrid60` | **270,065** | 26 | t = 50 | 207440973 | 518 | **frozen** | t = 56 | 3 |
| `clock60` | 342,023 | 26 | t = 50 | 207440973 | 518 | **frozen** | t = 50 | 15 |
| `tick60` (known-bad, no finder) | 551,026 | 26 | t = 50 | 207440973 | 518 | frozen (finder applied afterwards) | **t = 116, the cap** | — |
| `hybrid61` | **317,639** | 27 | t = 107 | **418631561** | 510 | floor | t = 107 | 3 |
| v0+20 `clock12_61` (reused) | 371,611 | 27 | t = 107 | 418631561 | 510 | floor | t = 107 | 12 |
| v0+20 `tick12_61` (reused) | 490,644 | 27 | t = 107 | 418631561 | 510 | floor | t = 107 | — |

Total this issue: about **2.82M** VM steps, including the 1.64M search. An independent Python tick sim reproduced the 60-cell hash, count, last tick and Σv².

| call | result | stamp |
|---|---|---|
| C1: the hybrid's trade log equals both pure methods' (60) and v0+20's (61) | hashes equal on both rings | **LIT** |
| C2: frozen on 60, by the hybrid, the clock, and the finder applied to the tick sim's end state | final speeds {5, 5, 6⁴, 7⁴, 8, 8}, Σv² 518 > floor 510 | **LIT** |
| H-rec: the hybrid is cheaper than the cheaper pure method, on both rings | 60: 270K < 342K (clock); 61: 318K < 372K (clock) | **LIT** |
| H-mine: the hybrid costs more than the clock on 61 | it cost 15% **less** | **DEAD** |
| Known-bad: the tick sim runs to its cap with no trades after the freeze | ran to t = 116; last trade t = 50 | **LIT (noise)** |

**Why my cost bet died:** I assumed meetings on 61 were evenly spaced, about 9 ticks apart. They are not.
- **The 61-cell trade ticks:** none until t = 39, then bursts. Five trades fall at t = 72 and six at t = 76.
- **The hybrid's path:** it ticks 5 times, makes **one jump across the empty stretch to t = 39**, ticks through the bursts, and jumps the remaining gaps. That is 3 jumps in all, against the clock's 12.
- **My mistake:** the average spacing hid the clustering.

**A fairness note:**
- **Pure ticking with a perfect stopwatch:** a tick sim told to stop exactly at the last trade (t = 50) would cost about 237K, less than the hybrid. Pure ticking cannot know it has frozen, though; that stopwatch is what the wall-finder supplies.
- **The hybrid's own lag:** it spent 6 extra ticks after the last trade (t = 50 to 56) before its jump found "never".

## v0+22 call (2026-12-08), written before any run — tune the wait
**Runs:** the hybrid (L13) only, on the two committed races:
- **60 cells**, s = 1, frozen;
- **61 cells**, start k² mod 61, settled.

Waits **W ∈ {−1, 0, 1, 2, 3, 5, 8}**: 14 runs in two programs (one per ring), each about 2M steps. **W = 5** must reproduce v0+21 exactly: 270,065 / 317,639 steps.

**Flags:**
1. **W = 0 is not the pure clock.** The rule ticks while (now − last trade) ≤ W, and that is true at the start and right after every trade, so W = 0 still takes one tick after each trade. **W = −1 never ticks, so it is the pure clock.** The calibration control is **W = −1**: its trade log must equal the clock's, and its cost must be within 5% of the pure clock's (342,023 / 371,611).
2. **Concept:** choosing W is the **ski-rental problem**. For each quiet stretch the hybrid either keeps paying a tick (rent) or pays once for a jump (buy). The classic deterministic answer is W* ≈ (cost of a jump) / (cost of a tick).
   - **60 cells:** ≈ 342K / 15 jumps ≈ 23K per jump, and ≈ 551K / 116 ticks ≈ 4.75K per tick, so **W* ≈ 4.8**.
   - **61 cells:** ≈ 31K / 4.6K, so **W* ≈ 6.7**.

**Calls:**
- **C1:** all 14 runs give the same trade log hash as their ring's pure methods: 207440973 (60) and 418631561 (61).
- **H-rec:** cost against W is U-shaped, and the cheapest W is in {2, 3, 5} on both rings.
- **H-mine:** the cheapest W is the measured value nearest W*, which is **W = 5 on 60** and **W = 5 or 8 on 61**. The curve is shallow near its minimum: the cheapest W within 10% of the next-best.
- **C2:** frozen on 60 and floor on 61 for every W.

## v0+22 result (2026-12-08)
14 programs in `wait/`, about **4.07M** VM steps in total. The table is in `wait/wait_table.txt`. Each program's step count is its run's cost.

| W | −1 (= clock) | 0 | 1 | 2 | 3 | 5 | 8 |
|---|---|---|---|---|---|---|---|
| **60 cells** (frozen) steps | 342,277 | **216,454** | 218,467 | 226,354 | 249,472 | 270,161 | 300,046 |
| jumps | 15 | 7 | 5 | 4 | 4 | 3 | 2 |
| **61 cells** (settled) steps | 371,907 | 401,118 | 344,728 | 351,786 | 350,804 | **317,743** | 358,714 |
| jumps | 12 | 11 | 8 | 7 | 6 | 3 | 3 |

| call | result | stamp |
|---|---|---|
| C1: same trade log for every W | all 14 hashes equal their ring's pure methods | **LIT** |
| C2: frozen on 60, floor on 61, for every W | 14 / 14 | **LIT** |
| Calibration: W = −1 equals the clock within 5% | 342,277 vs 342,023 (+0.07%); 371,907 vs 371,611 (+0.08%) | **LIT** |
| W = 5 reproduces v0+21 | +96 / +104 steps: the cost of the rewritten comparison `0 + (5)`, not a different run (jumps and hash identical) | **LIT**, explained |
| H-rec: U-shaped; cheapest W in {2, 3, 5} on both | 60: cheapest **W = 0**, rising steadily with W; 61: cheapest W = 5, **bumpy, not U-shaped** | **DEAD** |
| H-mine: cheapest W nearest the ski-rental W* (5 on 60, 5–8 on 61) | 61: W = 5 ✓; 60: W = 0, **not 5** | **DEAD** |
| H-mine: shallow minimum (best within 10% of the next) | 60: 216K vs 218K; 61: 318K vs 345K (8.5%) | **LIT** |

**Why the ski-rental bet failed on 60, after the run (AMBER):** I priced a jump as a constant (342K ÷ 15 jumps). It is not constant.
- **What a jump costs:** a jump solves only the **tradeable** pairs (speeds 2 or more apart).
- **Why the price falls:** as speeds converge, fewer pairs qualify, so jumps get cheaper as the race goes on.
- **On 60:** the speeds converge fast (10 trades by tick 6), so the later jumps are cheap and jumping early (W = 0) wins.
- **On 61:** the long 39-tick opening comes while all 12 speeds still differ, when a jump is at its most expensive, and only one jump is needed there whatever W is. So W = 5, which ticks through the dense bursts and jumps only the 3 big gaps, wins.

**The rule that fits both, untested (AMBER):** price each jump at the moment of choosing. Count the tradeable pairs P, and jump when the quiet stretch so far exceeds (P × solve cost) / (tick cost).

## v0+23 call (2026-12-08), written before any run — the wait that sets itself
**Rule (L13 + adaptive W):**
- Tick while (now − last trade) ≤ W(P), where W(P) = ⌊P · c_solve / c_tick⌋.
- P is the number of pairs still 2 or more apart. It is recomputed only at the start and after a step that traded, since P changes only on trades.
- c_solve (steps per pair solve) and c_tick (steps per 12-runner tick) are measured first in `calib.i13`, and the ratio is committed before any race.

**Races:** 12 runners, speeds 1…12.
- **60 cells:** s = 1 start (frozen race).
- **61 cells:** k² start.
- **67 cells (new, prime):** k² mod 67.
- On 67, the fixed waits W ∈ {−1, 0, 1, 2, 3, 5, 8} are also run, one program each.

**Pre-run reasoning (written from the v0+22 curves):** with P = 55, a solve of a few hundred steps and a tick of about 4.6K steps give W ≈ 3–4.
- On **61**, W = 3 cost 351K against the best 318K (W = 5), about 10% off.
- On **60**, P falls toward 35–46, so W ≈ 2–3. W = 2 cost 226K against the best 216K, which is 4.6%, inside 5%, just.

**Calls:**
- **C1:** same trade record (log hash) on all three rings, for the adaptive run and for every fixed W on 67.
- **C2, pasted:** the adaptive run is within 5% of the best fixed W on 60 **and** on 61.
  - **My call:** **passes on 60, fails on 61** (about 10% over).
- **C3, pasted:** on 67, the adaptive run beats every fixed W run there.
  - **My call:** AMBER, no lean. A single fixed W was best on each earlier ring, and the formula lands near the middle of the range.
- **Known-bad:** the formula with P frozen at its start value (55) on 60 must cost **more** than the adaptive run.

### v0+23 calibration (committed before any race)
**Measurements on the 61-cell start state:**

| program | VM steps |
|---|---|
| `calib_base` | 824 |
| `calib_nx` (50 jump-solves) | 1,646,783 |
| `calib_tick` (50 ticks) | 186,219 |

**Derived costs:**
- One jump-solve over P = 55 pairs costs 32,919 steps, so **c_solve ≈ 598.5 steps per pair**.
- **c_tick ≈ 3,708 steps.**
- **Ratio c_solve / c_tick = 0.1614.** So W(P) = ⌊0.1614 · P⌋: W(55) = 8, W(46) = 7, W(35) = 5, W(20) = 3.

**My pre-run estimate was wrong in its inputs.** I guessed "a few hundred steps" per solve and a 4.6K-step tick, which gave W ≈ 3–4. The measured inputs give W ≈ 8 at the start.

**Added expectation (dated, before any race; the original calls stand):**
- **61:** W stays near 8, which cost 359K in v0+22 (+13% over the best of 318K), so expect a **fail**.
- **60:** W falls 8 → 3 as P drops. The fixed W in that range cost 249–300K against the best of 216K, so expect a **fail** too.
- So my original "passes on 60" will likely die.

**Waste:** 50 repetitions was far more than needed. 5 would have given the same ratio, so about 1.5M of the calibration's 1.65M steps was waste.

## v0+23 result (2026-12-08)
**Runs:** 11 race programs in `adapt/` (table in `adapt/adapt_table.txt`) plus 3 calibration programs, about **5.75M** VM steps in total. An independent Python tick sim reproduced the 67-cell race: 33 trades, hash 406184015, last trade at t = 163.

| ring | adaptive | best fixed W (cost) | adaptive vs best | other |
|---|---|---|---|---|
| 60 | 319,530 (3 jumps) | W = 0 (216,454, v0+22) | **+48%** | frozen-P: **304,782** |
| 61 | 375,159 (4 jumps) | W = 5 (317,743, v0+22) | **+18%** | — |
| 67 | 444,312 (5 jumps) | **W = 1 (328,131)** | **+35%** | fixed W −1 / 0 / 1 / 2 / 3 / 5 / 8: 390K / 423K / **328K** / 361K / 393K / 385K / 455K |

| call | result | stamp |
|---|---|---|
| C1: same trade record on all three rings | 60, 61, 67 and all 7 fixed W on 67: hashes equal | **LIT** |
| C2 (pasted): adaptive within 5% of the best on 60 and 61 | +48% and +18% | **DEAD** |
| My original call: passes on 60 | +48% | **DEAD** |
| My post-calibration expectation: fails both | fails both | **LIT** |
| C3 (pasted): on 67 the adaptive run beats every fixed W | beats only W = 8; loses to 6 of 7 | **DEAD** |
| Known-bad: frozen P must cost more than adaptive on 60 | frozen P cost **less** (305K vs 320K) | **DEAD: the control did not make its noise** |

**Rethink (house rule after a failure):**
- **What the formula assumed:** the right wait is set by the price of a jump (∝ P). That is the fixed-price ski-rental answer, and with the measured ratio it says wait about 8 ticks at the start.
- **What the races show:** the best fixed waits are 0, 5 and 1. They are set by the **shape of the gaps between trades**, not by the jump's price.
  - On 67 the trade ticks are 45, 47, 53, 55, 61, 63, then **nothing until 116**, then bursts at 118, 132, 133, 153 and 163.
  - Once a quiet stretch passes a tick or two, it is usually long, so jumping early is right however dear the jump is.
- **Why the known-bad failed:** recomputing P costs about 66 compares per trading step. The information it buys doesn't change the decision usefully, so frozen P saves that overhead and wins.
- **Right frame (AMBER):** ski rental with a **known gap distribution**, not a known price. The best wait follows from how often a quiet tick is followed by a long gap.

**Waste:**
- About 1.5M of calibration overrun (50 repetitions where 5 would do).
- The adaptive idea itself, about 1.4M across 4 runs. That is not waste in the sense of a bug; it is the price of a wrong model, which this run was built to test.

## v0+24 call (2026-12-08), written before any run — a cost model from the gaps
**The model, mirroring the hybrid step for step:**
- Start with last = 0 and P = the starting count of tradeable pairs.
- For each next distinct trade tick T, the gap is g = T − last:
  - W = −1: one jump.
  - g ≤ W + 1: g ticks.
  - Otherwise: (W + 1) ticks, then one jump.
- Then set last = T and P = the count after T's trades.
- **End of race:**
  - floor: stop (the settle check runs before each step);
  - frozen: (W + 1) ticks, then one jump that finds "never" (with W = −1, that jump alone).
- **Cost** = c₀ + ticks · c_tick + Σ jumps J(P), with J(P) = a + b · P.

**Inputs, all measured before the model runs, 5 repeats each:**
- `cal_*.i13`: c₀ (setup + report), c_tick (one hybrid tick step, settle check included), and J at P = 55 and P = 0, which give a and b.
- `gaps_*.i13`: one tick-sim pass per ring that records each distinct trade tick and P after it.

**Flags:**
1. **The model needs P after every trade, which no earlier run recorded.** So `gaps_*` reruns the tick sim once per ring, at about 1.2M steps, which **breaks the 0.5M budget**. Stated now, before running.
2. **v0+23's c_tick (3,708) was too low.** Its loop left out the settle check (`floorok`) that the hybrid runs before every step. The new calibration copies the hybrid step exactly.

**Calls (the 21 targets are the v0+22 and v0+23 measured costs):**
- **Pasted:** the model is within 5% on **21 of 21** and picks the true best W on **3 of 3** rings.
- **Mine:**
  - **≥ 18 of 21** within 5%.
  - The best W picked on **≥ 2 of 3** rings. The 61-cell curve is bumpy, with 3 waits within 1% of one another, so a 5% model can mis-rank them.
  - **Jump counts** predicted exactly on all 21 runs, an independent check.
- **Known-bad:** the same model with every gap replaced by its ring's average gap must miss the best W on **≥ 2** rings.
  - Prediction: average gaps of about 3.3, 8.9 and 14.8 ticks against a jump of about 9 ticks give W = 3+ on 60, 8 on 61, and −1 or 0 on 67, against true bests of 0, 5 and 1. **It misses all 3.**

## v0+24 result (2026-12-08)
**Calibration** (`model/cal_*`, 5 repeats each):
- c₀ = 16,878 steps (setup + report).
- **c_tick = 4,568.6 steps**, against v0+23's 3,708, which left out the settle check.
- nx(55) = 33,795.6 and nx(11) = 8,266, so **nx(P) = 1,884 + 580.2 · P**, and a jump costs nx(P) + c_tick.

**Extraction** (`model/gaps_*`): every ring's trade-log hash matches the earlier runs.
- 60 cells: 15 distinct trade ticks, P 55 → 20 (frozen).
- 61 cells: 12 trade ticks.
- 67 cells: 12 trade ticks.

**Model:** `model/model.i13`, 110,756 steps. Predicted cost against measured:

| W | −1 | 0 | 1 | 2 | 3 | 5 | 8 | within 5% | jumps exact | best W (model / true) |
|---|---|---|---|---|---|---|---|---|---|---|
| 60 | 504K / 342K | 297K / 216K | 278K / 218K | 274K / 226K | 297K / 249K | 305K / 270K | 323K / 300K | **0 / 7** | 7 / 7 | **2 / 0** ✗ |
| 61 | 393K / 372K | 420K / 401K | 361K / 345K | 366K / 352K | 363K / 351K | 330K / 318K | 371K / 359K | **6 / 7** | 7 / 7 | **5 / 5** ✓ |
| 67 | 395K / 390K | 427K / 423K | 334K / 328K | 366K / 361K | 398K / 393K | 388K / 385K | 457K / 455K | **7 / 7** | 7 / 7 | **1 / 1** ✓ |

| call | result | stamp |
|---|---|---|
| Pasted: within 5% on 21 / 21 | **13 / 21** | **DEAD** |
| Pasted: picks the true best W on 3 / 3 | 2 / 3 | **DEAD** |
| Mine: ≥ 18 / 21 within 5% | 13 / 21 | **DEAD** |
| Mine: best W on ≥ 2 / 3 rings | 2 / 3 | **LIT** |
| Mine: jump counts exact on all 21 | **21 / 21** | **LIT** |
| Known-bad: average gaps miss the best W on ≥ 2 rings | picks 3, −1, −1 against true 0, 5, 1: **misses 3 / 3** | **LIT (noise)** |

**Where it fails: 60 cells only, always too high.** The overshoot per run, divided by its jumps (plus the final "never" jump), is about 8–10K steps every time. So the jump price is wrong on 60; the tick count is right, since the jump counts are exact.

**Mechanism, checked after the run** (`model/cal_nx55_60`, about 0.17M steps, AMBER):
- On a ring with walls, a walled pair exits `when()` before the inverse is computed, so it costs about half a solve.
- Measured nx(55) is **29,094 on 60 cells against 33,796 on 61**, which is 4.7K cheaper per jump at the start.
- On 60, P ends at 20 with **every remaining pair walled**, so the later jumps are cheaper still.
- That explains about half the overshoot directly. The rest is consistent with the walled share growing as P falls, but not yet measured.

**Cost:** about **2.24M** VM steps in total, with the extraction at 1.66M. That is over the 0.5M brief and over my own 1.2M flag.

## v0+25 call (2026-12-08), written before any run — price the walls
**The fix:** on 60 cells a jump costs a + b_open · open + b_wall · walled + c_tick.
- **Walled** means a tradeable pair whose gap fails the divisibility test, (gap mod gcd(Δv, 60)) ≠ 0, so `when()` exits before the inverse.
- All 60-cell constants are timed **on 60 cells** with 5 repeats (`model/c60_*`):
  - c₀;
  - c_tick from the 60-cell s = 1 start (trades happen in the first ticks, so trade work is included);
  - nx on three built states, speeds 1 and 3 only, so they are never at the floor:
    - (open 36, walled 0): six 1s and six 3s, all on even cells;
    - (0, 36): 1s on even cells, 3s on odd cells, so every gap is odd and g = 2;
    - (20, 0): ten 1s and two 3s, all on even cells.
  - Solve for a, b_open and b_wall.
- **Extraction:** `model/gaps_60w.i13` reruns the 60-cell pass, recording tick, open and walled after each trade tick, plus the start counts.

**Flags:**
1. **No real 60-cell state is "none walled":** every real state mixes both kinds. Hence the three built states above.
2. **"61 and 67 don't change" is true by construction:** they have no walled pairs and keep their own measured price. Not counted as a prediction.
3. **The pasted known-bad cannot exactly reproduce v0+24's 0 of 7.** Pricing walled pairs as open with 60-cell constants is a slightly different model. Its call is **≤ 1 of 7 within 5%**.
4. **Cost:** about 0.85M steps, over the 0.6M brief.

**Calls:**
- **Pasted:** the fixed model gets **≥ 6 of 7** within 5% on 60 and picks the true best W = 0.
- **Mine, AMBER:**
  - **≥ 5 of 7.** On 60, W = 0 and W = 1 measured within 1% of each other (216K vs 218K), so a model can be good and still mis-rank them.
  - **Best W ∈ {0, 1}.**
  - **b_wall < ½ · b_open:** a walled pair skips the second extended-Euclid call and the multiply.
- **Known-bad:** walled priced as open gives **≤ 1 of 7** within 5%.

## v0+25 result (2026-12-08)
**Calibration on 60 cells** (`model/c60_*`, 5 repeats; each built state minus its own setup-and-report run):

| state | open | walled | nx per jump |
|---|---|---|---|
| open36 | 36 | 0 | 17,984.6 |
| wall36 | 0 | 36 | 11,457.6 |
| open20 | 20 | 0 | 11,090.6 |

- **Solved:** a = 2,472.6, b_open = 430.9, **b_wall = 249.6**, so b_wall / b_open = **0.58**.
- c_tick = 4,526.6 on 60 cells, and c₀ = 14,558 (from v0+24's `cal_base_60`).

**Extraction** (`model/gaps_60w`, 394,277 steps; the hash matches the earlier runs, 207440973):
- At the start: **open 55, walled 0**.
- After the trade ticks, as (open, walled):

| tick | 1 | 2 | 3 | 4 | 5 | 6 | 11 | 12 | 15 | 16 | 18 | 25 | 27 | 38 | 50 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (open, walled) | (35, 18) | (28, 27) | (23, 28) | (25, 24) | (24, 25) | (16, 30) | (14, 30) | (14, 29) | (6, 32) | (6, 31) | (6, 31) | (11, 24) | (8, 24) | (3, 22) | **(0, 20)** |

**Model** (`model/model60w`, 50,650 steps; the arithmetic is re-checked in Python, identical):

| W | −1 | 0 | 1 | 2 | 3 | 5 | 8 |
|---|---|---|---|---|---|---|---|
| model | 338.7K | 218.7K | 219.9K | 226.7K | 249.4K | 268.7K | 296.7K |
| measured | 342.3K | 216.5K | 218.5K | 226.4K | 249.5K | 270.2K | 300.0K |
| error | −1.1% | +1.0% | +0.6% | +0.2% | −0.0% | −0.5% | −1.1% |

| call | result | stamp |
|---|---|---|
| Pasted: ≥ 6 of 7 within 5% on 60 | **7 / 7**, every one within 1.1% | **LIT** |
| Pasted: picks the true best W = 0 | W = 0 | **LIT** |
| Mine: ≥ 5 of 7, best W ∈ {0, 1} | 7 / 7, W = 0 | **LIT** |
| Mine: b_wall < ½ · b_open | 0.58 | **DEAD** |
| 61 / 67 unchanged | unchanged by construction (no walled pairs) | not a test |
| Known-bad: walled priced as open gives ≤ 1 of 7 | **1 / 7**, and it picks W = 1, which is wrong | **LIT (noise)** |

**Correction to v0+24's AMBER mechanism:**
- **What v0+24 said:** "walls explain about half the overshoot, measured at the start."
- **What this run found:** the 60-cell start has **0 walled pairs**. The cheaper first jump on 60 (29.1K vs 33.8K on 61) comes from cheaper arithmetic for **open** pairs on a composite ring: when g > 1, the inverse is taken mod N/g, which is smaller.
- **Where the walls do matter:** after the first trade, **18 of 53** tradeable pairs are walled. From tick 6 on, walled pairs outnumber open ones, and by tick 50 all 20 are walled.
- So the v0+24 mechanism was **half right for the wrong reason**. **Retracted:** "walled pairs at the start explain half the error." **Kept, now LIT:** walled pairs are cheaper (b_wall / b_open = 0.58), and they dominate the later jumps.

**Cost:** about **0.83M** steps in total (calibrations 0.39M, extraction 0.39M, model 0.05M), against the 0.6M brief.

## v0+26 call (2026-12-08), written before any run — the model, on a ring it has never seen
**Race:** 12 runners, speeds 1…12, on **70 cells** (70 = 2·5·7). Start: speed k at **k² mod 70** (s = 0).

**Order of work, each step committed before the next:**
1. **Calibrate on 70** (`model/c70_*`, 5 repeats), as in v0+25: c₀, c_tick, a, b_open and b_wall from the three built states.
2. **Record:** `model/rec70` runs the pure clock (L12), which is exact on every trade, adding open and walled counts at each trade tick.
   - Its step count is **not** used as a measurement, since the recording adds overhead.
   - It detects a freeze, which a blind tick pass would not (that would run to its cap, about 1.4M steps).
3. **Model:** predict the cost of every W ∈ {−1, 0, 1, 2, 3, 5, 8}, pick the cheapest, and choose the three runs:
   - the model's pick;
   - **W = −1 and W = 8**, or W = 3 if the pick is −1 or 8.
   - **These predictions are committed before any hybrid runs.**
4. **Run** those three hybrid programs on 70.

**Flags:**
1. **The brief had no calibration step.** L14 requires constants measured on the ring they price, so step 1 is added.
2. **The recording uses the clock, not ticking**, as above.
3. **Cost:** about 1.75M steps, over the 1.5M brief.

**Calls:**
- **Pasted:** all 3 measured costs within 5% of the model's predictions, and the model's pick is the cheapest of the 3.
- **Mine:** same call, LIT-leaning. The 60-cell model was within 1.1% everywhere.
  - **AMBER caveat:** c_tick is timed on the first 5 ticks of the start. If the trade density there differs from the rest of the race, tick-heavy waits drift.
- **Known-bad:** the 61-cell prices (c₀ = 16,878, c_tick = 4,568.6, nx = 1,884 + 580.2 · P, with no wall distinction), used unchanged on 70, must miss at least one of the 3 by more than 5%.

### v0+26 predictions (committed before any hybrid run on 70)
**70-cell prices** (`model/c70_*`):
- c₀ = 15,438 and c_tick = (51,453 − 28,248) / 5 = 4,641.
- The built-state timings are **identical to 60's** (a = 2,472.6, b_open = 430.9, b_wall = 249.6). They use speeds 1 and 3 only, so the inverse is trivial on either ring.
- **AMBER:** the built states do not exercise deeper Euclid chains.

**Recording** (`model/rec70`, 566,139 steps, not a measurement):
- 25 trades on 16 trade ticks, **settling at the floor at t = 42**, log hash 809486285.
- An independent Python tick sim gave the same count, hash and trade ticks.

**Model** (`model/model70`, 29,529 steps):

| W | −1 | 0 | 1 | 2 | 3 | 5 | 8 |
|---|---|---|---|---|---|---|---|
| 70-cell prices | 372,563 | 240,530 | 257,003 | 225,554 | **199,791** | 203,311 | 217,234 |
| known-bad: 61-cell prices | 503,632 | 294,189 | 301,657 | 248,137 | 204,189 | 205,060 | 218,766 |

- **Model's pick: W = 3.**
- **Runs: W = 3, W = −1, W = 8.**
- **Note:** W = 5 is predicted only 1.8% dearer than W = 3, so the pick is close but untested at 5.

## v0+26 result (2026-12-08)
**The three runs** (`model/h70_w*`; all three give 25 trades, hash 809486285, floor):

| W | predicted | measured | error | jumps |
|---|---|---|---|---|
| **3 (pick)** | 199,791 | **188,852** | **+5.8%** | 2 |
| −1 | 372,563 | 392,784 | **−5.1%** | 16 |
| 8 | 217,234 | 205,193 | **+5.9%** | 1 |

| call | result | stamp |
|---|---|---|
| All 3 within 5% | **0 / 3**, each just outside | **DEAD** |
| The model's pick is the cheapest of the 3 | W = 3: 189K < 205K < 393K | **LIT** |
| Known-bad: 61-cell prices miss at least one by more than 5% | +8.1%, +28.2%, +6.6%: misses all 3 | **LIT (noise)**, but it is not separated from the main model on the within-5% test |
| AMBER caveat: c_tick from the first 5 ticks is biased | confirmed (below) | **LIT** |
| AMBER caveat: built states under-price real jumps | confirmed (below) | **LIT** |

**After the fact:** splitting the error into tick price and jump price, with the counts from the trace.
- **Tick price:** W = 3 (35 ticks, 2 jumps) and W = 8 (41 ticks, 1 jump), solved separately for c_tick, give **4,345 and 4,354**. They agree within 0.2%, against the 4,641 measured.
  - The calibration window, ticks 1–5, holds trade ticks 1, 2 and 5. Trades make a tick dearer, so the start over-priced the average tick by about 6.7%.
- **Jump price:** W = −1 (16 jumps, 0 ticks) implies real jumps cost **1.071×** the built-state price.
  - The built states (speeds 1 and 3 only) never run a deep Euclid chain; real pairs do.

**Closing the clock thread.** What stands after v0+12 … v0+26:
- **Exact:** the trade log is identical under ticks, clock or hybrid, on every ring and every wait.
- **Exact:** the hybrid's path (its jump count) is predictable from the trace alone.
- **Within 1–6%:** its cost, from per-ring prices.
- **Right ranking:** the model picked the cheapest wait on 3 of 4 rings, and on the new ring among the 3 tested.
- **The remaining error is calibration, not the model:** time c_tick over a representative window, and time jumps on real pair mixes.

## v0+27 call (2026-12-08), written before any check — bind the rulebook
**What:** `BOUND.md` is one page.
- Every law L0–L14 plus the ring's three results, each as one or more **checkable rows**: claim, saved output file, variable, comparison, claimed value, stamp, and the version that earned it.
- **Checker:** `bound_check.py` only **reads**. It parses the page's rows and pulls the measured values from the saved `.out` files. Everything else runs in the house language (`bound_check.i13`): every comparison, every tally, and every decode of a packed value (including the 30-race agreement counts for L10, L11 and L12).

**Flags:**
1. **L1 (coprime sides) has no saved scalar output.** Its controls were only read off and written into the README. It goes on the page as **AMBER: not re-checkable from saved runs**, not as a checked row.
2. **The ring's midpoint comparison output was never saved.** `mid_compare.i13` is rerun (771 steps) to produce `mid_compare.out`. This is a rerun of a counting program, not a new physics run.

**Calls:**
- **C1:** every checkable row re-confirms from saved runs: **0 mismatches**.
- **C2 (known-bad, must make noise):** a copy of the page, `BOUND_bad.md`, with **one** claimed value altered (L13's 60-cell hash, last digit) gives **exactly 1 mismatch**, on that row.
- **Cost:** under 1M VM steps.

## v0+27 result (2026-12-08)
`BOUND.md` is written: 14 runner laws plus 3 ring results, as **41 checkable rows** (L1 marked AMBER, not checkable).
- **Checker:** `bound_check.py` reads the page and the outputs, and generates `BOUND_check.i13`, whose output is in `BOUND_check.out`.
  - *(The name differs from the call's `bound_check.i13`: the program is named after the page it checks.)*
- **In the house language:** every comparison, plus the decoding of the three 30-race agreement rows (L10, L11, L12).

| check | result | stamp |
|---|---|---|
| C1: every row re-confirms from saved runs | **41 / 41, 0 mismatches**; 5,488 VM steps | **LIT** |
| C2 known-bad: one digit changed (L13a hash 207440973 → …974) | **exactly 1 mismatch, on OK_L13a**; 5,489 VM steps | **LIT (noise)** |

**Cost:** about 12K VM steps, including the 771-step rerun of `mid_compare` that saved its output. That is well under the 1M brief.

## v0+28 call (2026-12-08), written before any run — L1 off amber, then a tamper sweep
**L1 as numbers (`l1_cover.i13`):** on sides (a, b, c), start at (0, 0, 0) and step (+1, +1, +1), each coordinate mod its side, until the walk returns home.
- The walk visits **period** distinct cells. It covers the torus iff period = a · b · c.
- First principles: period = lcm(a, b, c), so it covers **iff the sides are pairwise coprime** (Chinese remainder theorem).
- Saved for each torus: PERIOD, CELLS, and COVERS = 1 or 0.

**Calls on the six tori:**

| sides | period | cells | covers |
|---|---|---|---|
| 4 × 4 | 4 | 16 | 0 |
| 3 × 3 × 5 | 15 | 45 | 0 |
| 3 × 5 × 6 | 30 | 90 | 0 |
| 3 × 5 × 11 | 165 | 165 | 1 |
| 3 × 5 × 13 | 195 | 195 | 1 |
| 3 × 7 × 11 | 231 | 231 | 1 |

The COVERS values become 6 new rows on the page (L1a–L1f). The page goes from 41 rows to **47**, and **L1 moves from AMBER to LIT** if all 6 confirm.

**Tamper sweep (`bound_sweep.py`):** 47 copies of the page, each with **one** row's claimed value moved **outside that row's tolerance**:
- `eq`: value + 1;
- `lt`: bound tightened to 10⁻¹⁷;
- `ap`: value + 1;
- `agree`: 30 → 29;
- COVERS: 1 ↔ 0, via eq + 1 (0 → 1, 1 → 2).

**Flag:** moving a value **inside** its tolerance is a change the checker *should* accept. Loosening a `lt` bound, or shifting an `ap` value by less than 0.01, is not a tamper, and it is excluded by construction.

**Calls:**
- **C1:** the six tori give the table above, so L1a–L1f confirm and the page is **47 / 47**.
- **C2:** the sweep catches **47 of 47**, and each copy fails **exactly one row, the altered one**.
- **Known-bad, reversed (must stay silent):** the unaltered page gives **0** mismatches.
- **Cost:** L1 is a few thousand steps. The sweep is 47 × about 5.6K ≈ 0.26M, so the total is **about 0.3M**, under the 0.5M estimate.

## v0+28 result (2026-12-08)
**L1 run:** `l1_cover.i13`, 47,449 VM steps. This is more than the "few thousand" in the call, because each walk runs twice, once for PERIOD and once inside `covers`.

| sides | period | covers |
|---|---|---|
| 4 × 4 | 4 | 0 |
| 3 × 3 × 5 | 15 | 0 |
| 3 × 5 × 6 | 30 | 0 |
| 3 × 5 × 11 | 165 | 1 |
| 3 × 5 × 13 | 195 | 1 |
| 3 × 7 × 11 | 231 | 1 |

All six are exactly as called. Rows L1a–L1f are added to `BOUND.md`, and **L1 moves from AMBER to LIT**.

| call | result | stamp |
|---|---|---|
| C1: six L1 rows confirm, page 47 / 47 | **47 / 47**, 5,608 steps | **LIT** |
| C2: the sweep catches every altered row, each on its own row only | **47 / 47 caught exactly on their own row**; 263,624 steps for 47 checks (`sweep/sweep_table.txt`) | **LIT** |
| Known-bad reversed: the unaltered page is silent | 0 mismatches | **LIT** |

**Every value moved outside its row's tolerance was caught:**
- 39 `eq` rows;
- the `lt` bound tightened to 10⁻¹⁷;
- the `ap` value moved by +1;
- the 3 `agree` counts moved 30 → 29.

**Total:** about **0.32M** VM steps, under the 0.5M brief.

## v0+32 call (2026-12-08): bind the closed two-ring thread; one-digit tamper sweep
**Flags, written first:**
1. **The page's `ap` op (±0.01 absolute) is blind at ring scale.** Drifts are ~0.0006, and the retracted gap (1.7557) is 0.005 from its replacement (1.7506). Under `ap` a one-digit tamper would pass. v0+28's sweep moved `ap` values by **+1**, so it never saw this.
   - **New op `dg` (agrees to the digits stated):** pass iff |x − c| ≤ ½·10^(−d), where d = the decimals written in the row. 10^(−d) is computed in the house language.
   - A one-digit tamper (last digit ±1) moves c by 10^(−d), so it must fail.
2. **Retractions are bound as retractions:** a RETRACTED row checks the retracted number against the file that printed it, next to a row with the value that replaced it.
3. **The v0+29 dividing error** (`G_PAIR_20_VS_0` = 0.42) is fixed in a new program, `fix29.i13`. The bug was one extra /2, so the fix is ×2 on the saved value; `rad75/rad12.i13` stay frozen.
4. **The generator stops writing exponents.** `bound_check2.py` (new file; `bound_check.py` stays frozen) writes every number in plain decimal form.
5. **One-digit tamper by op:**
   - `dg`/`ap`: last digit ±1;
   - `eq`: last digit +1;
   - `agree`: −1;
   - **`lt`: excluded and stated.** A ceiling row binds a bound, not a value; tightening one digit can stay true. Those rows keep v0+28's tamper (1e-17).
6. **Price first:** one probe with a single row before the full page.

**Calls:**

| # | call |
|---|---|
| B1 | about 33 new rows, **all check** (33/33); old rows still 47/47 under `bound_check2.py` |
| B2 | every new row **fails** under its one-digit tamper, exactly on its own row |
| B3 | old `eq`/`agree` rows fail under one-digit tamper |
| **B4 (mine)** | **R3 (`ap` 81.77) SURVIVES its one-digit tamper (81.78)**, a blind row found by the sweep; fixed by adding a `dg` twin |
| cost | probe ≈ 10k steps; page ≈ 10k; sweep ≈ 80 × 10k ≈ **1M** |

## v0+32 result (2026-12-08)
**Runs (all house language; Python only reads rows and writes copies):**

| run | VM steps |
|---|---|
| `fix29.i13` | 22 |
| probe, 1 new row | 5,796 (≈ 137 steps per row) |
| full page, `bound_check2.py` | 9,131 |
| one-digit sweep, 80 copies | 730,571 |
| **total** | **≈ 0.75M**, under the brief's 1–2M |

| # | call | result | stamp |
|---|---|---|---|
| B1 | new rows all check; old rows still pass under the new checker | **81/81** (47 old + 34 new: 33 ring rows T1–T33 + R3d) | **LIT** |
| B2 | every new row fails its one-digit tamper, on its own row | **34/34** | **LIT** |
| B3 | old eq/agree rows fail their one-digit tamper | **45/45** (R2a, an `lt` ceiling, excluded and stated) | **LIT** |
| B4 (mine) | R3 (`ap`, 81.77) survives 81.78 | **survived** (saved 81.7737, within ±0.01 of 81.78); its `dg` twin R3d refused the same tamper | **LIT: blind row found and covered** |

**Retractions bound:**
- T10 (gap 1.756, peak tape) → T11 (1.751, centroid).
- T20 (Γ ratio 0.9584, full split) → T21 (1.033, dense core).
- T31 (0.4214, extra /2) → T32 (0.8428, `fix29.i13`).

Each retracted row checks that the number really was printed, so a retraction can't quietly rewrite history.

**v0+29 dividing error fixed (`fix29.i13`):** the pair's circulation ratio over 20 steps is **0.8428 (u = 0.5) and 0.8445 (u = 1.2)**, against the lone ring's 0.8422. The pair loses circulation at the lone ring's rate, to within 0.3%.

**Generator fixes:**
- `bound_check2.py` writes all numbers as plain decimals; the old exponent path in `bound_check.py` could emit `e-05`.
- A `dg` row's tolerance is computed in the house language from the digits written.

**Two-ring thread: CLOSED AND BOUND.**

## v0+33 call (2026-12-08): seal the evidence; lint, guard, two-line forgeries
**Flags, written first:**
1. **Concept: a checksum is not a seal against a careful forger.**
   - C = Σ (i+1)·b_i mod p (p = 1,000,000,007) is an **error-detecting code**. Anyone can recompute it, so a forger who edits a file can also recompute and edit its row. The seal raises a forgery from **2 coordinated edits to 3**; it does not make one impossible.
   - **Detection guarantees, from first principles:**
     - **one changed byte at i:** Δ = (i+1)·δ, with 0 < (i+1) ≤ 1,565 and 0 < |δ| ≤ 255, both below p, and p prime, so Δ ≢ 0;
     - **two bytes a, b swapped at i < j:** Δ = (j − i)(a − b) ≢ 0 whenever a ≠ b, which covers **any** swap of different bytes, not only neighbours;
     - **two compensating edits can fool it.**
   - **The tamper-proof seal already exists:** git stores every committed file under a **cryptographic content hash**, and each commit hash seals all of them. Recording the commit hash *outside the repo* is the real seal. That's a user action, recommended, not done here.
2. **The brief's "other 46 rows" premise.** Besides R3, the only old row with a decimal is R2a, a **ceiling** (`lt 1e-9`). The other 45 are exact integers or counts, so there is nothing to twin. The upgrade becomes a **lint**: any `ap` row with no `dg` twin fails the guard.
3. **Cost design.** Re-checksumming 22 KB inside every page check would multiply the sweep's cost by ~40×. So the seal gets **its own page, `SEAL.md`**, with its own checker. A known-bad on one file runs only that file's checksum.
4. **The 8M cap and recursion depth.** The checksum recurses divide-and-conquer (depth ≈ log₂ n + 32), not one call per byte.
5. **36 cited files** (34 row files plus 2 files the `agree` rows read inside the checker), **22,252 bytes**.

**Calls:**

| # | call |
|---|---|
| S1 | 36/36 seal rows check; BOUND.md still 81/81 |
| K1 | each of the 36 files, with one digit in its last line changed: its own row refuses (**36/36**) |
| K2 | neighbour swap in one file: the weighted checksum refuses; **a plain byte-sum (control) accepts it** |
| K3 | one-digit tamper of each seal row's value: refused (**36/36**) |
| F2 | two-line forgery: 6 copies with 2 rows changed at once each report **MISMATCHES = 2, naming both** |
| G | `bound_guard.py`: check + one-digit sweep + ap-without-dg lint + seal; exits non-zero on any failure; on the real tree it passes with R3 the one known, twinned exception |
| cost | probe 1 file first. Estimate ≈ 15 steps/byte, so ~0.35M per full seal; K1 + K3 ≈ 2 more fulls; the guard re-runs the 0.73M sweep. **≈ 2–3M** |

## v0+33 result (2026-12-08)
**Runs (house language; Python reads rows and bytes only):**

| run | VM steps |
|---|---|
| probe (1 file, both sums) | 74,046 |
| seal bootstrap + seal check, 0.61M each | 1.22M |
| K1 + K2 + K3 | 1.35M |
| two-line forgeries | 54,800 |
| guard runs: real tree, planted row, real tree again, after its fix | 4 × ~1.35M |
| **total** | **≈ 8M** |

The guard runs dominate the total, because every run repeats the one-digit sweep. **Over the 1–3M estimate; flagged.**

| # | call | result | stamp |
|---|---|---|---|
| S1 | seal rows check; BOUND still 81/81 | **36/36; 81/81** | **LIT** |
| K1 | one digit changed in each file's last digit-bearing line, refused on its own row | **36/36** | **LIT** |
| K2 | neighbour swap in rad75.out: weighted refuses, plain sum blind | weighted checksum moved by **exactly 2** = (j − i)(a − b), as derived; plain sum **78,963 both before and after** | **LIT** (the control was blind, as it had to be) |
| K3 | one-digit change of each seal row's value, refused | **36/36** | **LIT** |
| F2 | two rows forged at once: MISMATCHES = 2, both named | **6/6** | **LIT** |
| G | guard passes the real tree and fails a planted loose row | **first version passed the planted row X9** (it excused any `ap` row with a `dg` row on the same variable). **Fixed:** every `ap` row fails the lint except named frozen legacy rows with a twin (R3). The fixed guard **refuses X9 twice**, by the lint and by the sweep. | **AMBER → LIT after the fix** |

**Installed:** a local pre-commit hook (`.git/hooks/pre-commit`, not versioned) runs `bound_guard.py` whenever BOUND.md or SEAL.md is staged.

**Scope, honestly:**
- The seal raises a forgery of the record from 2 coordinated edits to 3.
- It does not stop a forger who recomputes it, and it does not seal BOUND.md, SEAL.md, or the checkers themselves.
- **The tamper-proof seal is the git commit hash of this commit, recorded outside the repository.**

**Correction (v0+33, same day):** the hook did not install on the first try (`.git` here is a file pointing at the real git directory). It is now installed at `git rev-parse --git-path hooks`/pre-commit. It is local and not versioned, so a fresh clone needs it installed again.

## v0+34 (2026-12-08): incremental guard, the seal sealed, versioned hook
- **`bound_guard2.py`** does four things against HEAD:
  - checks BOUND.md in full (~9k steps);
  - re-checks seal rows only where the row or its file changed;
  - lints in full (no `ap` rows except frozen R3);
  - forges only rows added or changed.
- **SEAL_META.md** seals BOUND.md, SEAL.md and the six checker/guard scripts (8 rows, house-language checksums).
  - **A page cannot hold its own checksum,** so SEAL_META itself is covered only by the git commit hash. The regress stops there by design.
  - Any intended edit to a listed file needs `python3 reseal_meta.py` in the same commit. A forger can run it too: the stated limit of a checksum.
- **Hook versioned** at `hooks/pre-commit`. Install once per clone, from the repo root:
  `cp examples/machina/hooks/pre-commit "$(git rev-parse --git-path hooks)/pre-commit"`
- **Tests:**

| test | result |
|---|---|
| clean tree | passes |
| planted loose row X9 (resealed) | **refused by lint and sweep** |
| planted digit-exact row X8 (resealed) | **passes, 1 row forged** |
| one character changed in `bound_check2.py` | **refused by its metadata seal row M03** |

- **Two faults of mine, both caught by the guard refusing my own commit:**
  1. A hook gets a relative `GIT_DIR`, so after its `cd` the guard couldn't read HEAD and treated all 81 rows as new. The hook now exports absolute `GIT_DIR` and `GIT_WORK_TREE`, and the guard **refuses** rather than assuming new when it can't read HEAD's BOUND.md.
  2. Legacy R3 was being forged although it survives by design; it is now skipped like the ceiling row.

## v0+35 call (2026-12-08): bind P1 to the checkable record; first real job for the incremental guard
**Flags, written first:**
1. **The cost call is dead by arithmetic.** Any change to BOUND.md makes the guard re-check its metadata seal row (M01): 13,135 bytes × ~24 steps/byte ≈ **0.32M per guard run**, before any forging. Expected:
   - ~0.55M per guard run (M01 + full page check + ~16 forged rows);
   - 2 runs (the known-bad, then the pass) ≈ 1.1M;
   - re-sealing the metadata (all 8 files, ~45 KB) ≈ 1.1M;
   - seal rows for the newly cited files ≈ 0.4M;
   - **≈ 2.6M in all, not 0.5M.** Only the guard's own forging stays under 0.3M.
2. **New cited files must be sealed too.** Rows citing `heart*.out`, `heart_combine.out` and `soft2.out` add 6 files to SEAL.md (rows S37–S42). Otherwise the evidence rule from v0+33 breaks.
3. **The p = 1 rates are already on the page** (T12–T15, from `cen75/cen12.out`). Binding them again from `heart*a.out` is kept on purpose: it binds that a *different program* reproduced them to the digit.
4. **Rows: 16, not ~14.** 12 drift rates (3 rulers × 4 halves), 2 exact regressions (REG2 at u = 1.2, KB), the p = 8 graveyard value, and **WINDOW_REFUSED = 3** (the agreement failure is a finding too). **97/97 expected.**
5. **Skew upgrade:** printing per-step skew needs pair tracks that were not saved, so ~4.6M of re-tracking. **Not bought this issue.** The skew function goes into the pair tracker now, so the next pair run prints it for free.
6. **Loud refusal:** `run_loud.py` runs an I-13 program and, when the program's own WINDOW_REFUSED > 0 (or AGREE_* = 0), writes a banner as the **first lines** of the .out. The count is the house language's; Python only copies it to the top. Applied to `heart_combine` and `soft2` **before** sealing them.
7. **Naming:** "weight power p" in ads, "ruler p" in READMEs, from here on. Past blocks stay as written (freeze rule); a glossary line is appended.

**Calls:**

| # | call |
|---|---|
| B1 | 97/97 rows check; 42/42 evidence seals |
| B2 | the guard forges **only the 16 new rows**; each is refused on its own row |
| B3 (known-bad) | committed **without** a re-seal, the hook refuses, **naming M01 (BOUND.md)** and **M02 (SEAL.md)** |
| B4 | after `reseal_meta.py` the hook passes |
| B5 | guard forging cost < 0.3M; whole issue ≈ 2.6M (flag 1) |

## v0+35 result (2026-12-08)
**Runs (house language):**

| run | VM steps |
|---|---|
| `heart_combine` re-run with banner | 18,833 |
| seal bootstrap for 6 files | 87,777 |
| full SEAL check | 697,567 |
| guard, known-bad (refused) | 770,804 |
| re-seal metadata | not printed; est. ~0.9M from file sizes |
| guard, pass | 770,808 |
| page check | 10,958 |
| **total** | **≈ 3.3M** (flagged call: ≈ 2.6M; brief: 0.5M) |

| # | call | result | stamp |
|---|---|---|---|
| B1 | 97/97 rows; 42/42 seals | **97/97; 42/42** | **LIT** |
| B2 | guard forges only the 16 new rows, each refused on its own row | **16 forged, all refused on their own rows** (the guard fails any row that isn't) | **LIT** |
| B3 (known-bad) | commit without re-seal refused, naming M01 and M02 | **refused: "M01 (BOUND.md) does not check", "M02 (SEAL.md) does not check"** | **LIT** |
| B4 | after `reseal_meta.py` the hook passes | **passed; commit 5c4a54a** | **LIT** |
| B5 | guard forging < 0.3M | **≈ 0.19M** (16 × ~11k + one 11k page check); each guard run in all 0.77M, of which ≈ 0.58M is re-checking the two changed pages' seals | **LIT** for forging; the 0.5M issue total is **DEAD**, as flagged |

**Ring work: CLOSED.**
- **Bound:** P1's direction (H-rows, LIT) and its ruler-dependent size (HW1).
- **Open, recorded as such:** P1's size has no ruler-free value on M = 7.
- **Not bought:** the per-step skew run (helper built in, ~4.6M).
- **Lock code to record outside the repository: 5c4a54a2d6d0dc67921df55412fd63bd6c76daf8.**
