# leak_scale: the gatekeeper's post-run check, then how the swirl floor leak scales with the grid

## v0 · 2026-12-10 · pre-registration (written before any code change or run; frozen, later material appended as v0+n)

Opened from ns_review's closing recommendation. **prior.py:** "post-run check" hits only ns_review's own recommendation text, where the idea was written; "leak scaling", "red state" and "fixed Courant" have 0 hits.

### Part A: the gatekeeper's post-run check (`machina/launch.py`)

ns_review v0+5 ran at 2.54× its projection and past its stop, because `launch()` only checks the projection before a run.

**Change:**

- After every run, `check(stem)` compares the measured steps against the projection (red above 1.5×) and the ledger's total spend against the stop (red above it). The reason is written into the ledger file.
- While a ledger is red, `launch()` refuses every new program.
- `reprice(note)` clears red and records why, so an override is always on the record.
- `replay(stem, n, projected)` writes a past entry without running it, for known-bads.

| call | statement |
|---|---|
| A1 known-bad | replaying ns_review v0+5 (761,905 against 300,000, stop 0.6M) turns red with both reasons (price ×2.54, stop) |
| A2 known-bad | the next `launch()` on that red ledger is refused, and no program runs (no `.out` is written) |
| A3 known-good | a replayed 290,000 against 300,000 under its stop stays green, and the next launch runs |
| A4 | after `reprice()`, the red ledger launches again, and the override is recorded |

### Part B: does the floor leak shrink as O(h²)?

**STOP-FLAG on the brief's theory, first principles.** "Second order" is a statement about *smooth* fields: the truncation error is h²·(third derivative). The swirl G starts as a **kink**: G = RA·K·p, p = s²·g(r) with g(1) = 0 and g′(1) ≠ 0, so G falls linearly to the edge and is exactly 0 beyond it. At a kink the third derivative doesn't exist, so the h² bound doesn't apply.

The first undershoot can be worked out directly. At the first outside node behind the edge, one Euler stage gives

G* ≈ −DT·u·G_in/(2h), with G_in ≈ g′·δ, where δ is the distance from the edge to the first inside node, some fraction of h set by how the grid happens to sit against the edge.

So:

- at **fixed DT**, the birth undershoot is O(1) in h: no convergence at all;
- at **fixed Courant number** (DT ∝ h, the standard way to refine), it is **O(h)**;
- O(h²) would need a smooth G.

**Counter-call:** the leak converges at first order, not second, with alignment scatter from δ/h.

**Probe, re-priced from measured costs.** The brief's full test (10 fine steps at fixed Courant) costs about 13M per fine step, so about 130M, which is not proportionate. I measure the **birth** amplitude instead: one Euler stage from t = 0, the quantity v0+5 already bound on the coarse grid (MINC = −0.0012967 at DT = 0.04, H = 0.125, in `ns_review/upwind.out`).

**Fine grid.** H = 0.0625, M = 15, NZ = 64, DT = 0.02 (fixed Courant). It has the same wall at s = 1 and the same z-length 4, with the same INIT_RING(3), a = 0.6, z0 = 1.0.

- Every coarse node is also a fine node: coarse (i, j) is fine (2i + 1, 2j). So the two starts must agree **exactly** there, which gives a free exact control.
- Since the coarse outside node starts at G = 0, its Euler value is exactly linear in DT. The coarse value at DT = 0.02 is therefore exactly half of MINC (fixed-DT comparison, no rerun needed).

| call | statement |
|---|---|
| B0 control | fine G0 equals coarse G0 at all 224 nested nodes, to 1e-12 |
| B0-KB known-bad | the same comparison shifted one fine cell in z disagrees by more than 1e-3 |
| B1 (brief, O(h²)) | at fixed Courant, coarse min / fine min ≥ 3 |
| **B2 (counter-call, O(h))** | at fixed Courant, the ratio is in [1.4, 2.8] |
| B3 (O(1) at fixed DT) | at fixed DT = 0.02, the ratio (coarse min / 2) / fine min is in [0.6, 1.6] |
| B4 | the fine grid has 10–20 negative nodes after the stage (coarse 7; the edge has about twice as many nodes) |

**Price.** Four programs, each under the 7M cap:

| program | projected |
|---|---|
| init | 0.4M |
| forward transform | 1.75M (coarse 210k × 8.3 for M·NH·NZ) |
| tri + inverse | 2.5M |
| tendency + checks at 960 nodes | 3.5M (about 3.4k per node + literals) |
| **total** | **8.2M** (stop 11M, guard 1.5M) |

Under the new check, probe the init program first and re-price at 1.5×.

### v0 deviation · 2026-12-10 (appended during the run)

The new gate fired on this thread's first program. `fine_init` measured 602,592 against 400,000 (1.51×), so the ledger went red and `fine_fwd` was refused.

- **Cause:** I priced the 960-node initialisation and forgot its 1,920-value output block, about 0.2M.
- **Re-pricing (rule: re-project everything):** fwd 1.75M and inv 2.5M stand, because they are scaled from measured coarse runs whose outputs were included. The tendency program's 3.5M stands (3.4k/node measured, plus 160k of literals). New total 8.35M, under the 11M stop.
- **Override recorded** in `fine_ledger.json` with `reprice()`. A4 in practice, not only in the test.

### v0 results · 2026-12-10 (fine run 5,758,726 steps in total: init 602,592, fwd 1,477,174, inv 2,154,413, tendency 1,524,547; the first went 1.51× and the gate caught it)

**Part A (gate):**

| call | result | stamp |
|---|---|---|
| A1 replay of ns_review v0+5 turns red | red, with both reasons (2.54×, spent 761,905 > stop 600,000) | **LIT** |
| A2 next launch refused, nothing runs | refused, no `.out` written | **LIT** |
| A3 an in-price replay stays green and launches | green, ran | **LIT** |
| A4 reprice lets launches resume, on record | ran, override recorded | **LIT**, and used for real on `fine_init` |

**Part B (birth amplitude, one Euler stage from t = 0):**

| grid | H | DT | min G after the stage | where | negatives |
|---|---|---|---|---|---|
| coarse (ns_review v0+5) | 0.125 | 0.04 | −0.0012967 | (2, 4): s 0.375, z 0.5 | 7 |
| coarse, DT halved (exactly linear) | 0.125 | 0.02 | −0.00064836 | same | 7 |
| **fine** | 0.0625 | 0.02 | **−0.00042985** | (7, 9): s 0.5, z 0.5625 | 12 |

| call | measured | stamp |
|---|---|---|
| B0 nested nodes agree exactly | max difference **0** (G and η); fine max G = coarse max G = 0.27736 | **LIT** |
| B0-KB shifted one fine cell | 11.7 | **LIT** (noise made) |
| B1 (brief, O(h²)) ratio at fixed Courant ≥ 3 | **3.02** | **LIT** (barely) |
| **B2 (counter-call, O(h)) ratio in [1.4, 2.8]** | 3.02 | **DEAD** |
| B3 (O(1) at fixed DT) ratio in [0.6, 1.6] | 1.51 | **LIT** |
| B4 10–20 negatives on the fine grid | 12 | **LIT** |

**Rethink (house rule after a failure).**

1. **My bands were inconsistent with each other.** B3 allowed up to 1.6 at fixed DT. Fixed Courant is exactly 2× the fixed-DT ratio here (the coarse value is linear in DT), so B3's band maps to up to 3.2, but B2 stopped at 2.8. I wrote two bands for one quantity that didn't agree. That's an error in the pre-registration, recorded.
2. **One ratio from two grids cannot fix an order when there is O(1) alignment scatter.** log₂ 3.02 = 1.59 sits between first and second order. "B1 LIT" says the brief's threshold was cleared, not that the leak is O(h²).
3. **The likely physics (first principles, AMBER):**
   - ns_review v0+4 measured the coarse minimum as a small difference of two large pushes: advection −0.1045 against viscosity +0.0720, net −0.0325 (31% of the advection).
   - At fixed Courant, the diffusion number ν·DT/h² **doubles** under refinement (0.0256 → 0.0512). The smoothing grows relative to the push, and the net shrinks faster than either part.
   - So the measured ratio mixes an advective birth (expected O(h) from the kink) with a viscous cancellation that refines differently. The 3.02 is a composite, not an order.

**Test that separates them (v0+1, below):** advection alone at the edge-adjacent nodes on both grids, with an alignment correction taken from the edge values themselves.

## v0+1 · 2026-12-10 · separating advection from viscosity, with alignment measured. Pre-registration (written before any run)

**First principles.** At a node just outside the support, the advective push is about u·G_edge/(2h), where G_edge is the value at the nearest inside node. A linear kink gives G_edge ≈ g′·δ, with δ the edge-to-node distance, set by alignment. At fixed Courant (DT ∝ h), the advective birth DT·A is ∝ G_edge.

| call | statement |
|---|---|
| C1 | advection-only birth ratio (coarse/fine min of DT·A over edge-adjacent outside nodes, fixed Courant) is within 25% of the edge-G ratio (mean G over support boundary nodes, coarse/fine). The kink model, alignment included. |
| C2 | the kink is O(h): the edge-G ratio is in [1.4, 2.8] |
| C3 | the viscous share V/\|A\| at each grid's min node is larger on the fine grid than the coarse one's 0.69 (the diffusion number doubled) |
| C4 control | the full (A + V) min reproduces −0.0012967 (coarse) and −0.00042985 (fine) exactly |

**Method.** Only outside nodes with a support node within Chebyshev 1 are computed, since only they can change sign in one stage. The coarse grid uses snapshot 0 + `psi0.json`, DT = 0.04. The fine grid uses the saved `fine_init`/`fine_inv` arrays, DT = 0.02. Support boundary nodes are support nodes with a non-support 4-neighbour (the axis is not an edge).

**Price:** coarse about 0.2M (literals 32k + ~30 nodes × 3.4k + an edge pass); fine about 0.45M (literals 140k + ~60 nodes × 3.4k + an edge pass). **0.65M**, stop 1.0M, guard 0.2M, under the checked ledger.

### v0+1 results · 2026-12-10 (split_coarse 181,494; split_fine 672,956 = 1.495×, just inside the line; combine 46)

The combine was refused before launch (spend + guard > stop) and ran after a recorded override, with the stop raised to 1.1M for that 5k program only.

| grid | full min, DT·(A + V) | A at that node | V at that node | viscous share | advection-only min (DT·A) | mean G on boundary | boundary nodes | near nodes |
|---|---|---|---|---|---|---|---|---|
| coarse | −0.0012967 | −0.1045 | +0.0720 | 0.69 | −0.005242 | 0.0918 | 11 | 19 |
| fine | −0.00042985 | −0.0215 | **0** | **0** | −0.003659 | 0.0357 | 25 | 39 |

| ratio, coarse/fine at fixed Courant | value | log₂ |
|---|---|---|
| full birth | 3.017 | 1.59 |
| advection only | **1.432** | 0.52 |
| boundary G | 2.572 | 1.36 |

| call | measured | stamp |
|---|---|---|
| C1 advective ratio within 25% of the boundary-G ratio | −44% | **DEAD** |
| C2 boundary G scales O(h), ratio in [1.4, 2.8] | 2.572 | **LIT** |
| C3 viscous share bigger on the fine grid | 0 (the fine minimum sits where viscosity can't reach) | **DEAD** |
| C4 control: full minima reproduced | both, to 1e-15 (links L1, L2) | **LIT** |

**Rethink (house rule).** Both new calls died, and the reason they died is the finding.

- **The deepest fine-grid node is diagonal-only.** Its 5-point viscous term is exactly 0 in one stage, so nothing cancels its push. On the coarse grid the deepest node is 4-adjacent, and viscosity cancels 69% of its push.
- **Advection alone barely converges** (×1.43, order ≈ 0.5). The strongest advective pushes on the fine grid sit at 4-adjacent nodes, where the doubled diffusion number cancels most of them. What survives as the minimum is the weaker push at a node viscosity can't reach.
- **So the full ×3.02 is a change of which node class holds the minimum, not a convergence order.** Neither O(h²) (brief) nor O(h) (me) describes it. Two grids and a stencil-class crossover can't support a power law.
- **The mean boundary G is a poor proxy for alignment.** It averages all 11 or 25 boundary nodes, while the birth is set at one node. C1 failed on that.

### Closing table · leak_scale · 2026-12-10 (thread closed)

| part | answer | stamp |
|---|---|---|
| A gate | `launch.py` now checks every run after it ends. Red on over 1.5× price or past the stop; red refuses; reprice records the override. Tested on a replay of the real over-run, and it **fired for real on this thread's first program (1.51×)**. | LIT |
| B0 nesting | fine and coarse starts agree exactly at all 224 shared nodes | LIT |
| B birth scaling | coarse/fine birth ratio ×3.02 at fixed Courant: brief's "≥ 3" cleared, my O(h) band failed. **Not an order.** | mixed |
| v0+1 split | advection alone ×1.43; the full ×3.02 comes from a 4-adjacent node (viscosity cancels 69%) giving way to a diagonal-only node (viscosity 0) as the deepest | 2 DEAD, explained |

**Bottom line:** the floor leak's birth shrinks ×3 when the grid is halved at fixed Courant, but not by any clean power law. The size depends on which stencil class hosts the edge node, and that is set by where the grid happens to sit against the ball. **ns_review's decision stands:** keep Arakawa, flag the ≤ 1% artifact. The order of convergence would need at least three grids with alignment averaged, about 50M+. **Not recommended:** the decision doesn't depend on it.

**What the board can't see:** the leak at later times on the fine grid (only the birth was measured), and any third grid.

Bound: LS1–LS16 (3 DEAD; LS8 and LS9 are the same number under the two rival calls), links L1–L4, seals S150–S159. RULEBOOK v0+67.

## Closing table (standard form) · leak_scale · 2026-12-10

*Appended by close_audit v0+1. The original closing text above is unchanged; this block restates it in the form `machina/closing_check.py` reads. Each reason is the thread's own line, with table cells joined by " — " and bold marks removed.*

**Stamps:** 16 rows, 13 LIT, 0 AMBER, 3 DEAD

- LS8: B2 (counter-call, O(h)) ratio in [1.4, 2.8] — 3.02 — DEAD
- LS13: C1 advective ratio within 25% of the boundary-G ratio — −44% — DEAD
- LS14: C3 viscous share bigger on the fine grid — 0 (the fine minimum sits where viscosity can't reach) — DEAD
