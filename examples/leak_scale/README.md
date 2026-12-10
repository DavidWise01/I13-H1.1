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
