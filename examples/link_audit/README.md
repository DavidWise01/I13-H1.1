# link_audit: the link checker over the older closed threads (two-ring, circulation)

## v0 call (2026-12-09)
**Brief:** for each closed thread, list its derived claims and the rows each is built from; generate a chain program with the same tool; run it with one tamper known-bad per thread. Calls: at least one rounded-factor or circular link across the two threads; every source row re-reads cleanly.

**Disclosure first:** to build the link tables I read the programs behind each derived row before writing these calls. So the calls below are informed by that trace. That's flagged here rather than hidden; the KB and the tool's regression are the parts that can still surprise.

**What the trace found (to be checked, not yet run):**
- `keep_spinning/peak75.i13` **types numbers in by hand.**
  - A_U12 = (0.5602965452108362 + 0.5701899628934595)/2 − 0.5870666853577073, the u = 1.2 peak speeds and the lone speed;
  - LONE_PEAK_VS_CENTROID uses 0.44171969528, the lone centroid speed to **11 digits**.
  - Hand-copied, not read from their files: exactly the failure class BS24 showed.
- `keep_spinning/fix29.i13` fixes T31 by multiplying a "printed" value by 2. Whether that value was typed or read is to be checked.
- **Circulation XR2's "two under-counts cancel"** (Γ −5.2%, flux −6.9%, rate −1.8%) is the arithmetic of a definition: the grid rate is flux/Γ, so its ratio to the exact rate *is* (flux ratio)/(Γ ratio). Not circular, but it isn't evidence of anything beyond the two under-counts themselves.
- **XR3 is agreement by construction:** the "exact formula reproduces the tape's step-0 cell" compares a formula with the solver's init, which was built from the same formula. It checks transcription, not physics.
- **Cross-thread identity:** circulation's grid Γ (2.22604) and its −5.2% should be the *same numbers* as ball_speed's staircase count of the swirling ball (G3_H, dG3_H): same field, same sum.

**Link tables:**

| thread | link | built from | claim |
|---|---|---|---|
| two-ring | K1 | T5, T6, V_LONE_PEAK | T7 = (T5 + T6)/2 − V_LONE_PEAK |
| | K2a, K2b, K2c | typed constants in A_U12 | equal `peak.out` V_BACK_PEAK, V_FRONT_PEAK, V_LONE_PEAK exactly |
| | K3 | typed 0.44171969528 | equals `pair_anal.out` V_LONE within 10⁻¹⁰ (11-digit copy) |
| | K4 | T7, A_U12 from sources | T8 = T7/A_U12 |
| | K5a–d | T12–T15, H7511, H7521, H1211, H1221 | identical (ruler 1 measured by two programs) |
| | K6 | T31, T32 | T32 = 2 × T31 exactly; fix29's printed value = rad75.out's |
| | K7 | CVL1, CVL2 | T16 = (CVL2 − CVL1)/CVL1 |
| | K8 | SPLIT_PREDICTED, V_BACK, V_FRONT | T29 = SPLIT_PREDICTED/SPLIT_MEASURED, SPLIT_MEASURED = (V_BACK − V_FRONT)/mean |
| circulation | C1–C4 | budget.out, axis.out | CB1–CB4 from their components |
| | C5 | I0, I2 | XR1 = 2ν/a²·I0/I2 |
| | C6 | flux and Γ ratios | XR2 = flux ratio/Γ ratio (definitional) |
| | C7 | ball_speed count_run.out | GAMMA_GRID = G3_H and Γ ratio − 1 = dG3_H, within 10⁻⁹ |

**Calls:**
- every source row re-reads (brief);
- every link holds (mine: all hand copies except K3 are exact to the last digit; K3 holds at 10⁻¹⁰ and is AMBER as a hand copy);
- **no rounded-factor product like BS24** in these threads (mine). The brief's "≥ 1 rounded or circular link" will be **DEAD** on rounded/circular, and LIT only if hand copies and definitional/by-construction agreements are counted as weak links. I count them separately: hand copies are a hazard, not a fault, when they match.

**Known-bads (must make noise):**
- two-ring: `peak75.out` with one digit of A_U05 changed → (a) refuses T7 alone; K1 and K4 break;
- circulation: `budget.out` with one digit of GAMMA_20_VS_0 changed → (a) refuses CB3 alone; C3 breaks.

**Upgrades in the same issue:**
- **`chain.py` becomes a tool:** `machina/chain_tool.py` reads a spec (rows, sources, typed constants, links). Regression: ball_line's chain re-expressed as a spec must reproduce `ball_line/chain.out` value for value.
- **Provenance page `machina/DERIVED.md`:** every derived row with its inputs and its hazards (circular, rounded, hand-copied), meta-sealed.

**Cost:** chains ~0.01M; tool regression ~0.01M; seals + guard v3 for two thread pages and DERIVED.md ~0.6M. **≈ 0.65M.**

## v0 result (2026-12-09)
**Tool:** `machina/chain_tool.py` + JSON specs. Regression: ball_line's chain as a spec reproduces `chain.out` value for value (`regress_ball_line.out`, 782 steps). **LIT.**

| thread | rows re-read | links holding | steps |
|---|---|---|---|
| two-ring | **16 of 16** | **15 of 15** | 1,020 |
| circulation | **7 of 7** | **8 of 8** | 526 |
| two-ring KB (A_U05 tampered) | 15 (only T7 refused) | 13 (K1, K4 break) | 1,020 |
| circulation KB (GAMMA_20_VS_0 tampered) | 6 (only CB3 refused) | 7 (C3 breaks) | 526 |

| # | call | result | stamp |
|---|---|---|---|
| brief | every source row re-reads | 23 of 23 | **LIT** |
| brief | at least one rounded-factor or circular link across the two threads | none | **DEAD** |
| mine | no rounded product like BS24 | none | **LIT** |
| mine | every hand copy exact except K3 (10⁻¹⁰) | 6 exact; K3 at 2.5 × 10⁻¹² | **LIT** (K3 AMBER as a hazard) |
| mine | cross-thread identity (C7) | grid Γ equal to 8 × 10⁻¹⁵; −5.2% equal exactly | **LIT** |
| KB ×2 | tampered value refused alone; dependent links break | T7 alone, K1 + K4; CB3 alone, C3 | **LIT** |

**Reading:**
1. **The older threads are clean on arithmetic.** The ball line's two faults came from a later habit: typing rounded factors into a summary program (BS24) and checking a factor against its own input (BS18).
2. **Seven hand copies were found,** six exact and one truncated to 11 digits. They're hazards, not faults: they match today, but would not follow a re-run. They are listed in `DERIVED.md`.
3. **Two agreements are weaker than they read:**
   - **XR2's "two under-counts cancel"** is the definition rate = flux/Γ;
   - **XR3** checks a formula against a field built from the same formula (transcription, not physics).
   Both are now tagged rather than retracted: their numbers are right; their evidential weight is lower than the wording suggested.
4. **The brief's base rate (2 faults in 10 links) didn't carry over:** 0 faults in 23 links here. Faults cluster in summary steps written late in a thread, not in measurement programs.
