# The three bracket kinds get their own operators

Follows `examples/soa_swap`, where the 11-gate verdict was all `meet()`. Because `meet` is a minimum, the nesting there
only set the order the gates were checked in. Here each bracket kind combines trits its own way, so the nest decides the
verdict. The meanings come from the stated shape `{{ brace [[ box (( toroid )) ]] }}`: `( )` toroid, `[ ]` box,
`{ }` brace. The operators are our derivation:

| bracket | meaning | operator on trits (N1 < P0 < P1) |
|---|---|---|
| `[ ]` | box: holds only if everything inside holds | MEET, the minimum (unchanged) |
| `{ }` | brace: carries what the majority carries | median. In this string every brace has a single member, so it is the identity here. |
| `( )` | toroid, version A: **WRAP**, a loop that closes on itself | balanced sum mod 3 (1 + 1 wraps to -1) |
| `( )` | toroid, version B: **CONSENSUS**, the loop agrees or flays | equal members pass through; one P1 against a non-P1 gives P0; otherwise N1 |

The verdict trees, from the parsed string (`brackets.py`):

    WRAP:      tor(G1, meet(G2, tor(tor(G3, G4), tor(tor(G5, G6), tor(G7, meet(meet(G8, G9), meet(G10, G11)))))))
    CONSENSUS: the same tree with con for tor

## Every pass/fail pattern, enumerated in I-13 (2^11 = 2,048 patterns; `sun_of_anton.i13` unchanged)

| law | admitted | admitted with a failed gate | FLAY (P0) | monotonicity violations |
|---|---|---|---|---|
| MEET (control, last issue) | 1 | 0 | 0 | 0 |
| **WRAP** | 849 | **848** | 848 | 3,222 |
| **CONSENSUS** | 1 | **0** | 1,024 | 0 |

- **WRAP is unsafe.** Two failed gates can cancel: failing gates 1 and 2 and passing the rest is admitted, and that is the
  smallest such pattern. A single failure is never admitted. A Python mirror of the three trees agrees with I-13's counts.
- **CONSENSUS is safe and monotone.** It admits only the all-pass pattern, like MEET, but it splits the refusals:
  failing only the outermost gate, or passing the outermost gate while failing somewhere inside, gives P0 FLAY rather than
  N1 HOLD. Where a failure sits in the nest now changes the verdict.

## Real candidates (`real_gates.py`), all 11 gates scored in I-13, no early exit

61 candidates: 40 random drops and swaps from the admitted 51, the 20 best-ranked moves at the swap walk's end (37), and
the known-bad swap. 671 gate programs, 530,650,469 VM steps. Every one of the 61 fails at least one gate.

| law | admitted | FLAY | HOLD |
|---|---|---|---|
| MEET | 0 | 0 | 61 |
| WRAP | **48, including the known-bad** | 4 | 9 |
| CONSENSUS | 0 | 13 | 48 |

- **Why WRAP fails this badly.** The gates are ordered hardest first, so real failures pile up at gates 1 and 2, and the
  most common real pattern (`xx.........`, 10 of 61) is exactly WRAP's smallest unsafe pattern. The known-bad, with 10 of
  11 gates failed, is admitted. WRAP is not usable as a gate combiner.
- **CONSENSUS is informative.** Its 13 FLAY candidates fail 1.6 gates on average (1 to 4); its 48 HOLD candidates fail 5.3
  (2 to 10). FLAY marks the near misses.
