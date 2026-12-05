# Anton walks with a swap move, through the eleven gates

Follows `examples/soa_neurons`. Starting from Anton's admitted 51 neurons, the move set now has two moves:
- **drop:** remove one neuron;
- **swap:** remove two neurons and add back one that was pruned.

Both moves shrink the payload by one. A numpy proposer ranks every move by its worst-case training margin
(for 51 neurons: 51 drops plus 1,275 x 77 swaps), and I-13 scores the proposal.

## The decision, shaped by the stated architecture (`arch11.py`)

The full architecture of Anton, as stated: `{{ (1 [2 (3 [4] (5 [(6)] (7 [8 (9) [10 {11 } ] ] ) ) ) ] ) }}`.
It is balanced. Each numeral's bracket depth and enclosing bracket:

| numeral | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| depth | 3 | 4 | 5 | 6 | 6 | 8 | 7 | 8 | 9 | 9 | 10 |
| enclosed by | ( | [ | ( | [ | ( | ( | ( | [ | ( | [ | { |

How the string is used:
- **Gates.** The 264 training pairs split into 11 gates of 24 (264 = 11 x 24). Gate n sits at numeral n. The pairs are
  ordered hardest first under the parent, so gate 1 holds the 24 smallest margins.
- **Order and early exit.** A candidate runs the gates in the string's order, outer to inner, one I-13 program per gate.
  The first gate it fails ends the candidate, and gates it never reached count as N1.
- **The verdict.** Every bracket becomes one `meet()`, giving
  `meet(G1, meet(G2, ... meet(G10, G11)))`. Then `STEP = meet(ARCH, ANCESTRY)` and `FINAL = embassy(ARCH, HOLD, ANCESTRY)`, all
  in `sun_of_anton.i13`, unchanged.

`meet` is a minimum on the trits (N1 < P0 < P1), so it is associative. The nesting therefore fixes the **order** the gates
are evaluated in, not the verdict. With early exit, the order is what saves work: the 20 moves scored at the stop failed
at gate 1.6 on average (32 gate programs instead of 220). The bracket kinds `( [ {` are recorded but not used: no rule
for them was stated.

## Result

| | |
|---|---|
| walk | 14 swaps, 51 → **37** neurons, every step exact on all 11 gates (154 gate programs) |
| stop | the 20 best-ranked remaining moves, scored in I-13: all STEP -1 |
| frozen walk end, held-out | **262 / 265** (all 529: 526) |
| Anton FINAL | **-1** (arch +1, held-out -1): **the 51-neuron incumbent is retained** |
| known-bad swap (two largest contributors out, smallest pruned in) | fails at gate 1, STEP -1 |

159,130,118 VM steps, 189 gate programs.

## Audit (`swap_audit.py`, reported, never used to select)

- **No network on the walk passes held-out.** Every one, from 50 down to 37, is exact on training and wrong on 1 to 5
  held-out pairs. The best is 44 neurons (264 / 265). The first swap already breaks held-out exactness.
- **With all 529 pairs as evidence**, the same walk from the same 51 stops at **45**, which is exact on all 529. The best
  known set is still the 43 from `examples/soa_neurons`.
- So the swap move does not reach 43. With half the evidence it overshoots into networks that only fit the half it saw,
  and GA-108 refuses them. With all the evidence it stops at 45.
