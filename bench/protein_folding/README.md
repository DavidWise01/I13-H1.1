# Protein folding benchmark

These targets exercise the checked I13 compiler and reference VM with a
deterministic lattice-folding workload. They are logic benchmarks, not physical
protein models.

## N1 — hydrophobic oracle

`n1_hydrophobic_oracle.i13` reconstructs a connected, self-avoiding
731-residue walk. Its optimized inverse lattice map checks the three positive
spatial neighbors of each residue, counting every undirected noncovalent
contact exactly once. Locked globals:

```text
RESIDUES=731 MOVES=730 HYDROPHOBIC_RESIDUES=399
HYDROPHOBIC_CONTACTS=365 BROKEN_BONDS=0 COLLISIONS=0
ENERGY=-365 VALID=1 VERDICT=1
```

The original quadratic scan hit the VM's exact 8,000,000-step ceiling after
27.065 seconds. The inverse-map form is the benchmark's optimized baseline.
Integer quotients are formed explicitly as `(n - n%d) / d` because I13 `/`
uses numeric division rather than implicit floor division.

## N2 — collision oracle

`n2_collision_oracle.i13` traverses a four-site unit square twice and returns
to the origin. It counts every equal-site residue pair, rather than only
immediate backtracking. Locked globals:

```text
RESIDUES=9 COLLISION_PAIRS=6 BROKEN_BONDS=0 ENERGY=60000 VERDICT=1
```

Run when the Rust toolchain is installed:

```sh
cargo run --offline --bin i13 -- check bench/protein_folding/n1_hydrophobic_oracle.i13
cargo run --offline --bin i13 -- run bench/protein_folding/n1_hydrophobic_oracle.i13
cargo run --offline --bin i13 -- check bench/protein_folding/n2_collision_oracle.i13
cargo run --offline --bin i13 -- run bench/protein_folding/n2_collision_oracle.i13
```

Full Cargo -> I13 -> Wasm -> benchmark receipt:

```sh
cargo build --offline --bin i13
target/debug/i13 build bench/protein_folding/n1_hydrophobic_oracle.i13 \
  -o bench/protein_folding/n1_hydrophobic_oracle.wasm
node bench/protein_folding/run_wasm_bench.mjs \
  bench/protein_folding/n1_hydrophobic_oracle.wasm
```

The Wasm backend lowers arrays to a private bounded linear-memory arena. N3
locks VM-compatible clone-on-write behavior: each `ArraySet` copies the source
allocation, changes the copy, and returns its new handle while the original
array remains unchanged.

N4 starts the arena at one 64 KiB page and grows only as allocations require,
up to a fixed 16-page / 1 MiB maximum. `n4_arena_growth.i13` proves successful
cross-page growth. `n4_arena_exhaustion.i13` proves deterministic trapping at
the cap, and the stress runner proves a fresh instance remains executable.

N5 adds `i13_reset` and witnesses same-instance recovery as one three-plane
transition per global: `[payload, kind, bound]` moves from initial, through the
trapped state, back to `[0, 0, 0]`. Frame depth returns to `1` and heap offset
returns to `0`; repeating the trap/reset cycle proves the instance is reusable.

N6 canonicalizes each phase as sorted `[name, payload, kind, bound]` tuples plus
frame and heap, hashes all three phases with SHA-256, and binds them into one
transition-chain hash. Two independent Wasm instances must produce identical
receipts before `n6_state_receipt.json` is accepted.

N7 stores the canonical phase states in the receipt and independently
recomputes every phase and chain hash. Its tamper suite changes payload, kind,
bound, frame, and heap separately, then flips one bit in each stored hash. All
mutations must be rejected and are recorded in `n7_tamper_report.json`.

N8 adds a replay fence over the exhaustion and recovery Wasm SHA-256 digests,
a canonical benchmark contract, and the N6 transition chain. The replay suite
swaps each artifact independently, alters the contract, and flips the binding;
it also checks one-bit artifact corruption and binary truncation. All six
substitutions must be rejected in `n8_replay_report.json`.

N9 applies an exact receipt schema and rejects missing or extra fields, wrong
types, reordered axes, duplicate or unsorted globals, fractional counters,
malformed hashes, and attempts to expand the memory contract.

N10 is the complete one-command finish line. It rebuilds every Wasm module,
grades every successful workload, drives arena exhaustion to the fixed
1 MiB cap, runs every negative gate, and writes a deterministic SHA-256
manifest over every source, binary, receipt, and report:

```sh
node bench/protein_folding/run_full_suite.mjs target/debug/i13
```

## N11 — CFTR-1480 multidomain compression

`n11_cftr_1480.i13` maps the complete 1,480-residue CFTR chain into five
deterministic regions: TMD1 (380), NBD1 (270), regulatory (180), TMD2 (340),
and NBD2 (310). Twelve membrane helices occupy 252 positions. Native and
ΔF508 paths traverse the same domain map; removal of residue 508 changes the
hydrophobic count by one and the locked fold signature by 13.

The 3/2/1 compression is executable: region, helix, and hydrophobic inputs
produce closed/open witnesses `152443` and `152483`, then compress to one
`RECOGNITION=1`. Reference VM and Wasm must agree on all 18 locked globals.

## N12 — permutation invariance and mutation locality

`n12_cftr_permutation.i13` evaluates all six orderings `123, 132, 213, 231,
312, 321` of domain, helix, and hydrophobic inputs. Elementary symmetric terms
make the compression independent of presentation order: all native paths lock
to `1064117`, and all ΔF508 paths lock to `1062599`.

The mutation-locality gate requires the difference `1518` while domain and
helix topology remain unchanged. Six native witnesses and six mutant witnesses
must each converge to one recognition; any permutation or exterior topology
drift returns `VERDICT=0`.

## N13 — unresolved α-synuclein ensemble

`n13_asyn_ensemble.i13` changes the oracle shape for a 140-residue
intrinsically disordered protein. It preserves three regions—N-terminal (60),
NAC (35), and C-terminal (45)—but refuses to claim one native conformation.
Solution and membrane contexts must each retain four populated state bins.

The solution witness is `[34,35,35,36]`; the membrane witness is
`[35,34,35,36]`. Both have diversity score `7349`. E46K may change the signed
charge surrogate from `18` to `20`, but region topology stays fixed. A
`[140,0,0,0]` single-fold answer is explicitly rejected. This is an ensemble
preservation benchmark, not a claim to solve α-synuclein aggregation dynamics.

---
## v0+1 · 2026-12-01 · N0 — exact folding by branch and bound

N1–N13 **check** folds they are given. N0 is the first bench that **finds** one. It does an exact search over every 2D square-lattice fold of a 14-bead HP chain, pruning any partial chain that can no longer beat the best fold found so far.

- `n0_exact_14.i13`: sequence `HPHPPHHPHPPHPH`. It finds the minimum **−6** in exactly **9,340** nodes, against 174,556 unpruned, and sets VERDICT=1 only if both numbers match the references.
- `n0_reference.py`: the same search in Python, plus brute force with pruning off. The oracle minimum comes from brute force, independently of the search.
- `gen_n0.py`: writes the .i13 for any sequence, since array literals have to be written out in full.
- Grid parity: bead j always sits on a cell with (x+y)%2 == j%2. So only same-parity beads can block a cell and only opposite-parity beads can touch it, and each scan skips every other bead. That cut steps enough for 14 beads to fit the VM's 8,000,000-step ceiling.

**Known-bad inputs (each must set VERDICT=0):**
- bound tightened by 2 gives −5
- a bead's contact scan starting at k−1 counts its bonded neighbour and gives −7
- an occupancy stride of 3 lets beads overlap and gives −10
- the sequence changed with the oracle left alone gives VERDICT 0

**Limit (LIT):** 15 beads and up exceed 8,000,000 VM steps. The Wasm backend's 1 MiB array arena is smaller than the copies the search makes. Going larger needs a tighter bound, a raised ceiling (the author's call), or the sampling route.

**Finding on N1 (LIT):** N1's fold is computed from the residue index, so its −365 is the energy of one chosen shape. A 3D end+corner Metropolis search starting from that shape reached **−374**, with chain validity and energy recounted at the end. So −365 is not the minimum for N1's sequence. The run was time-boxed and is not byte-reproducible; saving that fold so N1's own code can score it is the next step.

**Graveyard:**
WHAT IT WAS diagonal-contact known-bad · KILLED BY the parity scan · CAUSE diagonal cells share a bead's parity, so the opposite-parity contact scan never visits them and the mutation can't fire · REPLACED BY the bonded-neighbour known-bad · WHY IT'S KEPT it shows a known-bad can be made unreachable by a correct optimisation, and has to be rechecked after every one

---
## v0+2 · 2026-12-01 · optimising N0: what the language is best at

Measured with `i13 trace` on the 10-bead run (426 nodes):

- **Where N0's steps go:** 60% is the two bead scans (`occupied` 31%, `contacts` 29%). By opcode, 43% is `Ask` (reading a variable), most of it arguments passed on every recursive call.
- **`n0_exact_14_v0p1.i13` (kept):** positions are packed as one number `x*64 + y`, the contact test is one compare `(d*d-1)*(d*d-4096) == 0`, and the contact scan visits only H beads through an `HS` table built in I-13. Steps per node drop **305 → 231 (−24%)** and 14 beads drops 93 → 73 ms. The tree is the same 9,340 nodes. Generator: `gen_n0_v0p1.py`.
- **Reach is unchanged:** 15 beads and up still exceed 8,000,000 steps. The 15-bead prefix has an unusually large tree (61,451 nodes).

**What the language is best at (measured):** checking, not searching. N1 scores a 731-bead fold in 63 ms; exact search stops at 14 beads. The language charges for every variable read, so short, few-argument code is cheap and wide search is expensive. The natural role is referee: any searcher proposes a fold, and an I-13 bench proves its validity and score.

**Graveyard:**
- WHAT IT WAS a free-cell parity bound · KILLED BY measurement · CAUSE sound but only 1.0–1.1× fewer nodes at 14–24 beads, and up to 4× more work per node · REPLACED BY nothing; the old bound stays · WHY IT'S KEPT it shows the old bound is already close to what this problem allows
- WHAT IT WAS greedy move ordering (v0+2) · KILLED BY `i13 trace` · CAUSE 18% fewer nodes but 292 vs 231 steps per node, because the ordering loop passes 11 arguments 4 times per node; net slower (154 vs 73 ms) · REPLACED BY v0+1 · WHY IT'S KEPT the same idea wins in Python and loses in this language. The cost model is different, and optimisations don't carry over between languages

---
## v0+3 · 2026-12-01 · the referee and the runner

Folding problems are fast to check and slow to search. This splits them into two jobs.

**The referee (I-13):** `gen_referee.py` writes `referee_*.i13` for any proposed fold of N1's 731-bead chain. It trusts only the coordinates and the claimed energy:
- it recomputes the H/P sequence with N1's own `is_hydrophobic`, copied verbatim from `n1_hydrophobic_oracle.i13`
- every coordinate must decode to 1..126
- every bond must be one lattice step
- no two beads may share a cell
- it counts the contacts itself

VERDICT=1 only if the fold is legal and the count equals the claim. One run takes about 0.8 s.

**Calibration (LIT):** N1's serpentine gives ENERGY −365, 399 H beads, VERDICT 1. Five known-bads each give VERDICT 0: a wrong claim, two beads in one cell, a stretched bond, swapped beads, and coordinates outside the range. The out-of-range fold **passes the bond check**, because the packing wrap-around preserves the differences, and only the range check catches it.

**The runner (Rust, `searcher/`):** pull moves plus simulated annealing, one chain per core. It proves nothing and writes `{energy, coords}` JSON for the referee. `cargo build --release`, then `hp-searcher <seconds> <seed> <out.json> --from serpentine|<fold.json>`.

**Result:** 90 s on 2 cores starting from N1's fold reached **−591**, and the referee says VERDICT 1 (`n1_fold_591.json`, `referee_n1_591.i13`). A second 90 s leg from that fold found nothing better, so the runner plateaus at −591 with this schedule. −591 is a floor, not the minimum. The contact upper bound for this sequence is 797.

**Note:** the −591 fold's bounding box is 13×13×12, looser than N1's 9×9×10. Packing beads tightly isn't the same as packing the H beads together.

---
## v0+4 · 2026-12-01 · the archivist (hand-written I-13)

`archivist.i13` is hand-written I-13 and frozen at v0. It keeps a ranked, deduplicated, hash-chained, append-only ledger of folds of N1's 731-bead chain.
- **It re-referees every entry itself:** range, bonds, collisions and its own contact count, which must equal the claim. Nothing is filed on the runner's word.
- **Duplicates are judged by contact map** (which bead touches which), summarised as a weighted sum mod 2³¹−1. Rotations, mirrors and shifts have identical maps, so all 48 cube symmetries collapse with no geometry. Two different maps could share a signature (AMBER).
- **Every outcome is sealed into CHAIN:** accepted, rejected, duplicate or full. Reorder or edit any entry and the final CHAIN changes.
- **The scan jumps:** bonds are one step long, so a bead D steps away lets the scan skip D−1 beads. One backward scan finds both collisions and contacts.
- **Cost:** about 4.0M of the VM's 8,000,000 steps per fold, so **one fold per volume**. `archive_volumes.sh` builds each volume as frozen code + the previous volume's closing ledger + one entry + `archivist_close.i13` (readout). The runner now writes `<out>.line`, a ready-to-append entry, so the pipeline is Rust runner → I-13 archivist with no other language in between.

**`archive/` (LIT):**

| volume | entry | outcome |
|---|---|---|
| 1 | the refereed −591 fold | accepted |
| 2 | the same fold rotated 90°, mirrored and shifted | same signature 1200886719 → **duplicate** |
| 3 | the −591 fold claimed as −600 | **rejected** |
| 4 | N1's −365 | accepted; best stays −591 at entry 1 |

Closing CHAIN: 1300460638.

**Known-bad:** the same four entries filed in a different order give the same counts but CHAIN 1388852550 and a different best entry, so history can't be quietly rewritten.

**Graveyard:**
- WHAT IT WAS the first archivist scan (separate collision and contact scans, bead by bead) · KILLED BY a profile: 96% of 6.27M steps were those two scans · REPLACED BY one jumping scan, 4.04M steps, identical signature · WHY IT'S KEPT the identical signature (1200886719 before and after) is the proof the rewrite finds exactly the same contacts

---
## v0+5 · 2026-12-01 · the challenger (hand-written I-13 red team) and archivist v0+1

`challenger.i13` is hand-written I-13. A run is `archivist*.i13` + `challenger_data.i13` (the −591 fold, plus the true energy of its first 60 beads, counted outside I-13: −22) + `challenger.i13`. It shrinks the chain to its first 60 beads, since the first 60 beads of a legal fold are a legal fold and the archivist's code doesn't depend on length, so all nine trials fit in one run of about 0.55M steps.

| trial | forgery | must be |
|---|---|---|
| T1 | genuine fold | accepted |
| T2 | claim one contact better than the truth | rejected |
| T3 | one coordinate out of range | rejected |
| T4 | whole chain slid up until its lowest bead sits on z = 127 | rejected |
| T5 | one bond stretched to three steps | rejected |
| T6 | last bead moved onto an occupied cell, bond still legal | rejected |
| T7 | same fold filed twice | duplicate |
| T8 | its mirror image | duplicate |
| T9 | forged header (best score 50 better, nothing filed) | seal must differ |

**Result (LIT):**
- Against `archivist.i13` (v0): **7/8, VERDICT 0.** T9 failed: the v0 seal covered entries but not the carried header, so a forged best score was invisible.
- Against **`archivist_v0p1.i13`**: **8/8, VERDICT 1.** v0+1 folds a digest of the whole 16-slot incoming ledger into the seal at every filing. v0 stays frozen.
- A full 731-bead filing on v0+1 costs 4,040,772 steps, 472 more than v0. The `archive/` volumes were sealed by v0 and stay as filed. New volumes should use v0+1.

**Limit:** a forger who rewrites every later volume and recomputes every seal can't be stopped from inside the ledger. The defence is to hold a published seal somewhere else.

**Graveyard:**
- WHAT IT WAS T4 as first drafted (slide the chain up by a fixed 66) · KILLED BY the archivist, who accepted it, correctly · CAUSE on this fold, +66 is a plain legal translation, so it was never a forgery · REPLACED BY sliding until the lowest bead sits on z = 127, which is always illegal · WHY IT'S KEPT the red team's own trials need known-bads too. A forgery that isn't one makes a red team look weaker than it is

---
## v0+6 · 2026-12-01 · the conductor (brain in I-13, hands in shell)

The house language can't launch a program or read a file, so the conductor is two hand-written parts:
- **`conductor.i13`, the brain:** `decide(S)` is a **pure function** of a 15-slot state array. It returns [action, runner-seconds, seed]:
  - 1 continue from the best fold, 2 fresh start, 3 red team
  - 10 stop: budget, 11 stop: gap closed, 12 stop: plateau, 13 stop: red team failed, 14 stop: runner caught lying
  - Order of checks: alarms, red team if due, reasons to stop, work.
  - BEST is always the archivist's best on file, never the runner's claim.
- **`conductor.sh`, the hands:** they do only what the brain decides. They run the runner, file through `archivist_v0p1.i13` with the ledger header carried from volume to volume, run the red team (`challenger.i13`), and log the spend in work units: runner-seconds bought and VM steps used. They never judge the clock.

**Brain tests (LIT):** `conductor_test.i13` has 12 cases covering every action and the edges between them (gap 97 vs 101, a budget trimmed to the last 4 runner-seconds, overspend). **12/12, 1,651 steps.** Three sabotaged brains each fail the battery: one without the red-team alarm, one that never runs the red team, and one that never restarts.

**Live runs (LIT, budget 12 runner-s, legs of 4):**

| run | setup | turns | stop |
|---|---|---|---|
| A | normal | fresh −548 → continue −559 (filed, accepted) → red team 8/8 → leg 3 claims −559, **not filed** (192 steps vs ~4M) | budget |
| B | runner lies on leg 2 (−9999) | the archivist rejects it | **runner caught lying** |
| C | red team runs against `archivist.i13` (v0, header hole) | 7/8 | **red team failed** |
| D | gap target 300 | gap 237 after leg 1 | **gap closed** |

The runner is time-boxed, so energies vary between runs. The stop decisions don't.

**Graveyard:**
- WHAT IT WAS a brain that read and wrote the state as globals · KILLED BY the language (functions may not assign globals: E0302) · REPLACED BY `decide(S)`, a pure function of a state array · WHY IT'S KEPT the language's no-hidden-state rule turned out to be the right design: nothing outside S can steer a decision
- WHAT IT WAS filing every leg's claim · KILLED BY run A: two legs re-claimed the best fold, and each cost ~4M VM steps to mark a duplicate · REPLACED BY not filing a claim that's no better than the best on file · WHY IT'S KEPT a lie always claims to be better, so it's still filed and still caught (run B after the fix)

---
## v0+7 · 2026-12-01 · the second referee (hand-written I-13, N-version)

`second_referee.i13` is an independent implementation of the referee's judgement. It uses the same specification (what a legal fold is, N1's sequence rule retyped) and a deliberately different algorithm:

| | referee / archivist | second referee |
|---|---|---|
| bonds | packed difference squared, 3-factor test | decoded \|dx\|+\|dy\|+\|dz\| = 1 |
| range | decode, bounds | decode, bounds, **re-encode must equal the original** |
| collisions | same-parity backward scan | **merge sort** by cell, then adjacent equal cells |
| contacts | opposite-parity jumping scan | **binary search** of each H bead's 6 neighbour cells |

A run is a data block (P, CLAIM, and the referee's REF_VALID / REF_ENERGY for the same fold) + `second_referee.i13`. It outputs VALID2, ENERGY2, VERDICT2 and **AGREE**. AGREE means both call the fold illegal, or both call it legal with the same energy. An illegal fold's energy means nothing, and the two count bad geometry differently (−362 vs −365, −591 vs −589), so it isn't compared.

**Result (LIT):**
- **22/22 folds AGREE:** 16 genuine (−591 and its rotated copy, −365, −547, all seven conductor legs) and 6 forgeries, including a new full-length collision with every bond legal.
- **Cost:** about **1.78M steps per fold, less than half the referee's 4.04M.** In this language, sorting once beats scanning repeatedly.

**Known-bads, a bug planted in one referee and caught by the other (each AGREE 0):**
- **In the referee:** contacts along x dropped. It now calls the good −591 fold invalid, −386, because its bond check uses the same test. The second referee says legal, −591.
- **In the second referee:** the z−1 neighbour skipped. It gives −485 against −591.
- **In the second referee:** the clash check switched off. It calls the legal-bond collision legal.

**Graveyard:**
- WHAT IT WAS the first second referee (every bead pair for collisions, every H–H pair for contacts) · KILLED BY the VM's 8,000,000-step ceiling, on every fold · CAUSE 267,000 pairs at ~30 steps each; I estimated the cost instead of measuring it · REPLACED BY sort + binary search, about 1.78M steps · WHY IT'S KEPT the cheaper algorithm is also the more independent one; the step ceiling pushed the design somewhere better

---
## v0+8 · 2026-12-01 · the bounder (hand-written I-13) and the palette

`bounder.i13` computes three independent ceilings on H–H contacts in the 3D cubic lattice, from counting alone, and takes the lowest:
- **PARITY:** bonds alternate checkerboard colour, so every contact joins an even H to an odd H. Contacts ≤ the free faces of either side (4 per bead, 5 at a chain end).
- **BONDS:** every face of every H bead is a contact, an H–H bond, an H–P bond, or open. So 6nH = 2C + 2bHH + bHP + rest, giving C ≤ (6nH − bHP)/2 − bHH.
- **SURFACE:** the same face count using the H set's outer surface, which is at least 6k where k³ ≤ nH² (projection areas, Loomis–Whitney). So C ≤ (6nH − 6k)/2 − bHH.

**N1 (LIT, 81,676 steps):** parity **797**, bonds 798, surface 946, so the **ceiling is 797** and the gap to −591 is 206. The bounder did not shrink 797. This sequence has 619 H–P bonds out of 730, so the H beads are short of faces before geometry matters, and a tighter ceiling needs more than counting.

**`bounder_test.i13`** (12 chains of 10–11 beads, solved exactly outside I-13):
- **SOUND:** every ceiling ≥ the true maximum. 12/12. The ceilings sit 38 contacts above the truth in total, and none is exactly tight.
- **RECOUNT:** every ceiling, and N1's three, equals the same formulas computed independently outside I-13. 12/12, N1 ✓. **VERDICT 1.**
- **Known-bads, each VERDICT 0:**
  - parity halved → SOUND 11
  - surface overstated → SOUND 6
  - **H–H bonds subtracted twice → SOUND 12** (missed) but RECOUNT 0 (caught)

**Graveyard:**
- WHAT IT WAS a soundness-only test battery · KILLED BY known-bad 2, which passed it · CAUSE on 10-bead chains the bonds ceiling has so much slack that a formula error stays above the truth · REPLACED BY SOUND + RECOUNT · WHY IT'S KEPT a loose bound hides small mistakes in its slack, so a bound needs an independent recount as well as a soundness test

**`palette.i13`:** every member of the firm chooses its own colour from a number its own work produced this session. Hue = fingerprint mod 360, saturation = 30 + (fingerprint ÷ 360) mod 41. Five of seven chose a blue (211–268°), the referee a sea-green (159°), the bounder an olive (77°). The open publisher seat has no work yet, so no colour.

- **Correction (v0+8.1, 2026-12-01):** the line above says five of seven chose a blue (211–268°). 268° renders violet. Four chose blue (211–238°), the second referee chose violet (268°).

## v0+9 (2026-12-01): the Publisher, and the firm's name

The last seat. `publisher.i13` is hand-written I-13; `publish.sh` is its hands; the log is `seals/PUBLISHED.log`.
**Where seals go:** that call wasn't made, so it defaults to an append-only log in this repo. Pointing it at the public corpus as well is one copy step, and it is the step that closes the gap below.

- A line is `[line no., 16 closing slots, PUB]`, where PUB(k) = seal(seal(PUB(k-1), k), digest(closing k)).
- `decide(P, N)` refuses on 13 codes (21–26 for a closing that isn't a possible ledger, 31–37 for one that can't follow the last line). `audit` re-reads the log from line 1 (41 = line order, 42 = seal mismatch).
- The Publisher re-runs each volume itself. It never takes a closing someone hands it.

Test (`publisher.i13 + publisher_test.i13`, 29,683 steps), green on the first run:
- **LIT:** 4/4 true closings publish, and 13/13 forged closings are refused with the right code.
- **LIT:** all 4 PUBs match a separate Python mirror.
- **LIT:** the audit catches 4 of 4 tamperings (edit, drop, swap, forged seal) at the right line.
- **AMBER:** if a line is dropped and every later line is re-sealed, the log reads clean. **Only an outside copy of an old PUB catches it**, and that case is tested too (`REWRITE_ANCHOR_CATCHES = 1`).

Planted bugs, all caught:
- no worse-best check: REFUSED 12/13
- PUB ignores the line number: MIRROR 0/4
- no line-order check: CAUGHT 2/4

Live run on the real volumes: vol1 → vol2 → vol2 again (refused, 33) → vol3 → vol4 → vol1 again (refused, 31). The log has 4 lines, the audit is clean, and LAST PUB = 1465543069. A copy with one number edited is caught by the audit at line 3, code 42.

**Colour (palette v0+1):** 1465543069 gives hue 349, saturation 51. That's crimson, the only red on the team.

**The firm's name: Even, Odd & Partners.** Every contact on the lattice joins an even bead to an odd one. The referee's collision rule, the Bounder's 797 and the jumping scan all come from that one fact. The firm also works in pairs: one finds, one checks.

## v0+10 (2026-12-01): fold any chain

Until now the runner and the second referee were wired to N1 alone. Both now take any chain.
- The runner takes `--seq <H/P string>` (2–1000 beads). Without it, it runs N1 exactly as before.
- `fold_any.sh` runs the pipeline: runner (Rust) ~~> second referee (I-13, with the sequence read from an array) ~~> bounder (I-13 ceiling).
- If the refereed score equals the ceiling, the fold is **proven best**.

The second referee's algorithm is unchanged; only `N` and `hydro` are substituted when the run is assembled.

| chain | runner | refereed | ceiling | result |
|---|---|---|---|---|
| 12 small chains, exact best known | 12/12 hit, 0.5 s each | | | **LIT** |
| all-H, 27 | −28 | signed | −28 | **PROVEN BEST** (the 3×3×3 cube) |
| all-H, 64 | −81 | signed | −81 | **PROVEN BEST** (the 4×4×4 cube) |
| 20 beads, the 2D go-to fold's chain, folded in 3D | −11 | signed | −16 | gap 5 |
| 26 beads | −17 | signed | −21 | gap 4 |
| random 100 (seed 2026) | −54…−57 | signed | −66 | gap 9; a 30 s run beat the 6 s runs |
| random 300 (seed 1201) | −235 | signed | −299 | gap 64 |

Known-bads, all caught by the second referee:
- claim inflated by 1: VERDICT 0
- one bead nudged: BONDS 0
- two beads in one cell: CLASH

AMBER: on mixed chains the gap is still open. A gap means either the search is short or the ceiling is loose, and nothing here can tell which.

Not yet per-chain:
- Patricia (`gen_referee.py` is N1-only)
- the archivist and the publisher (both key on N1's ledger)

Folding is still on the HP lattice: two letters on a grid, not a real protein.

## v0+11 (2026-12-01): why not real, measured

`real_to_hp.sh` maps a real amino-acid sequence to H/P. A residue becomes H when its Kyte–Doolittle hydropathy is above 0, so I V L F C M A are H and the other 13 are P. Each chain was run through `fold_any.sh` on two seeds; both seeds agreed.

| protein (sequence) | as H/P | signed | ceiling |
|---|---|---|---|
| Trp-cage, 20 | PHPHPPHPPPPPPPPPPPPP | −2 | −3. The −2 is best by hand: the only H pairs allowed to touch are (1,6) and (3,6), since odd beads can only touch even ones and bonded neighbours don't count |
| insulin B chain, 30 | HHPPPHHPPPHHPHHPHHHPPPPHHPPPPP | −13 | −17 |
| villin headpiece HP35 | HPPPPHPHHHPHPPPHHHPHPHPPPPPHPPPPPHH | −13 | −18 |

What this shows: the firm can fold a real sequence, but only after the sequence is turned into the toy. A signed answer is then a statement about the toy.
- Trp-cage: its real core forms around tryptophan 6, and this mapping calls tryptophan P.
- Trp-cage: its real helix needs angles a cubic grid doesn't have.
- Insulin B: in life it is half of a two-chain protein held by disulfide bonds.

Recommended, not built: a fourth ceiling, PAIRS, that counts the eligible opposite-parity H pairs directly. It would have closed the Trp-cage gap.

Graveyard: `graveyard_real_to_hp_v0.md`. The v0 mapping turned histidine's H back into P, and the pipeline signed and "proved" three all-P chains. **The firm checks folds, not inputs.**

## v0+12 (2026-12-01): the quantum wall, at physics level 0

Correction to v0+11 and its ad. Nature's exact rule **is** written down: it is quantum mechanics for every electron and nucleus. What can't be done is running it at protein size. `quantum_wall.i13` counts the cost, hand-written.

- Trp-cage alone, in vacuum, no water: C98H149N27O29. That is 303 atoms and 1,158 electrons. **LIT:** it weighs 2,169.5 Da, matching the known mass of about 2,169.
- In the smallest textbook orbital set there are 919 orbitals, so 1,838 spin slots.
- An exact state needs C(1838, 1158) amplitudes, a **525-digit number** (1.868 × 10^524). **LIT:** I-13's mantissa method and Python's exact big integer agree.
- Atoms in the observable universe are about 10^80, an 81-digit number. The exact Trp-cage state is **444 more digits** than that.
- 266 two-level systems (qubits) already hold more amplitudes than there are atoms in the universe. Simulating electrons is the original job quantum computers were proposed for.

Terminology: this is the *quantum origin of chemistry*. *Quantum biology* is the field where quantum effects act directly in a living process (photosynthetic energy transfer, enzyme tunnelling, magnetoreception); folding mostly isn't one of those. Practical folding work uses classical approximations whose numbers come from quantum calculations on small pieces.

AMBER: the residue atom table was typed from memory into both I-13 and the Python mirror, so the mirror checks the arithmetic, not the table. The mass match is the independent check on the table.

## v0+13 (2026-12-01): the Planck scale, counted

`planck_count.i13` builds the Planck scale from three measured constants (ħ, G, c). Numbers ride as [mantissa, exponent] pairs because the VM takes no `1e-34` literals. Python agrees with every figure below. **LIT**

- Planck length 1.616 × 10^-35 m; Planck time 5.391 × 10^-44 s; Planck energy 1.221 × 10^19 GeV.
- A carbon–carbon bond is about **10^25** Planck lengths. Chemistry, and the protein's electron bill, sit at the atomic scale, about 25 orders of magnitude above Planck.
- The Planck energy is about **10^15** times the largest collider's 13.6 TeV. Nobody has looked at a Planck-sized region, and no planned machine comes close.
- Trp-cage (2.67 nm³ at 1,350 kg/m³) holds about 6.3 × 10^77 Planck cells, a **78-digit** number.
- The observable universe (radius 4.4 × 10^26 m) holds about 8.5 × 10^184 Planck cells, a **185-digit** number.
- The exact electron state of Trp-cage needs a **525-digit** number of amplitudes. That is **340 digits more** than the Planck cells in the observable universe. The quantum-chemistry wall is combinatorics at the atomic scale, not Planck-scale geometry.

Terminology: "Planck foam" in the accepted wording is *spacetime foam* (or *quantum foam*): a proposed structure of spacetime at the Planck length. No accepted theory describes it and no measurement has resolved it. **AMBER:** a Planck "bubble" has a size that can be computed, but nothing measured exists for it.

## v0+14 (2026-12-01): the spectral wheel, six axioms or {{x,y:z′}}²

`spectral_wheel.i13` puts his map in code. A 360° wheel has three bands: visible 1–120, infrared 121–240, ultraviolet 241–360. His ranges share the points 120 and 240, and each boundary goes to the lower band. The six axioms:

| | axiom | rule |
|---|---|---|
| A1 | circle | every position is an angle t from 1 to 360 |
| A2 | bands | band = ceil(t/120) |
| A3 | halves | the first 60° of a band is +, the last 60° is − |
| A4 | axes | visible = x, infrared = y, ultraviolet = z′; z′ closes the seam back to visible |
| A5 | directions | (band, half) ↔ the six lattice steps ±x ±y ±z′, one-to-one |
| A6 | square | a squared step loses its sign: (±x)² = x². Six directions fold onto three bands, giving {{x,y:z′}}² |

**LIT:** all six axioms hold for every angle 1–360. The firm's lattice has exactly these six steps, so every bond of every fold has a place on the wheel. A teleported bead shows up as a broken bond, never as a seventh direction (known-bad: 2 broken).

**Results** (I-13 and Python agree):

- **The firm's hues:** 1 visible (the Bounder, 77°), 5 infrared (Runner, Patricia, Archivist, Challenger, Conductor), 2 ultraviolet (Second Referee, Publisher).
- **N1's −591 fold:** x / y / z′ bonds are 241 / 250 / 239.
- **N1's starting snake:** 649 / 72 / 9, which is 89% visible. The search took the fold from nearly all-visible to an even three-way split. A compact fold can't favour an axis.
- **The 4×4×4 cube:** 23 / 20 / 20.
- **Villin as a toy:** 9 / 12 / 13.

**FLAG:** the physical spectrum is a line, not a circle. In wavelength order it runs UV (10–380 nm) → visible (380–750 nm) → IR (750 nm–1 mm). His wheel keeps that cyclic order and glues IR back to UV.

The bands are also nothing like equal in width. Measured in powers of ten of wavelength: visible spans 0.30, UV 1.58, IR 3.13. Giving each band 120° is a choice of the map, not a fact about light.

## v0+15 (2026-12-01): toroidal

"Toroidal" for a grid means **periodic boundary conditions**: each axis wraps around, so the L×L×L box becomes a 3-torus, T³. On the spectral wheel that is visible × infrared × ultraviolet, three circles. The wheel's IR-to-UV glue was the first gluing; this glues all three axes.

- `torus_referee.i13` (hand-written I-13) checks a fold on the torus: wrapped bonds, clashes, contacts. It also reports how many contacts cross a seam and how many join same-parity beads.
- `torus_cases.py` writes the test data only (filling snakes plus known-bads).

**LIT, measured** (I-13 = Python mirror):

| L | all-H fill, contacts | across a seam | same-parity | open-box best |
|---|---|---|---|---|
| 3 | 55 | 27 | **27** | 28 |
| 4 | 129 | 48 | 0 | 81 |
| 5 | 251 | 75 | **75** | 176 |
| 6 | 433 | 108 | 0 | 325 |

Filling the torus gives 2L³+1 contacts every time: every cell has six filled neighbours. Known-bads: a moved bead and a shared cell both come back VALID 0.

**Which of the Bounder's ceilings survive the torus:**
- **BONDS** (face counting) holds on every torus, exactly tight at 2n+1. It only counts each bead's own faces, so it can't tell a torus from open space.
- **PARITY** (checkerboard) holds only when L is even, where it is exactly tight. With L odd, a seam glues an even cell to an even cell and same-parity contacts appear: 55 > 52 at L = 3, 251 > 248 at L = 5. **DEAD on odd tori.**
- **SURFACE** (Loomis–Whitney) is broken on every torus. It assumes the cluster has an outside, and a torus has none. **DEAD on any torus.**

Caught by the I-13 referee, not by the mirror: my first snake generator (copied from N1's 9-wide serpentine) breaks between layers whenever L is even. The referee refused the L = 4 fold. The Python mirror built the same broken data and missed it. The generator is fixed: the row direction now follows a global row counter.

## v0+16 (2026-12-01): the team, refit for the toroidal world

- **Runner:** `--torus L` (3–40). Coordinates wrap modulo L, the start is a torus snake, and a chain longer than L³ is refused. Without the flag it runs exactly as before: N1 and `fold_any.sh` re-checked.
- **Referee:** `torus_referee.i13` (v0+15) judges every torus fold.
- **Bounder:**
  - `torus_bounder.i13` keeps FACES, keeps PARITY only when L is even, and drops SURFACE. For odd L it repairs PARITY with +3L².
  - `torus_bounder_v0p1.i13` adds **PAIRS**: contacts ≤ the number of H pairs allowed to touch. That means opposite parity at least 3 apart, or, on an odd torus only, same parity at least L−1 apart, because an odd loop has to wind around the torus.
- **Pipeline:** `fold_torus.sh` runs the runner, then the torus referee, then the torus bounder.

**LIT:**
- Exam on exactly solved torus chains (n = 10, L = 3 and 4): the runner hit the exact best **8 of 8**.
- The torus ceiling is sound on **38 of 38** exactly solved chains, tight on some, and proves one.
- A planted error (same-parity pairs needing 5 extra steps) goes unsound on 2 of 34 chains: caught.
- All-H fills at L = 3, 4, 5 are proven best at 55, 129 and 251.

**Finding:** the same random 300-bead chain, 8 s per run, scored open 231, L=7 torus 234, L=8 230, L=10 228. The wrap barely helps a mixed chain; its score is limited by its sequence, not by walls.

**AMBER, not yet refit:**
- the second referee: there is one torus judge, so one hand
- the archivist and publisher (they key on N1's packing)
- the conductor
- the challenger

The odd-L ceiling is still loose on H-rich chains.

## v0+17 (2026-12-01): the second referee moves onto the torus

`torus_second_referee.i13` is hand-written I-13. The open-space `second_referee.i13` stays frozen; its merge sort, merge and binary search are copied unchanged.

The torus referee and this second referee check the same things by different methods:

| check | torus referee | second referee |
|---|---|---|
| wrapped bonds | ring arithmetic, (a − b + L) % L, folded | min(\|d\|, L − \|d\|) per axis, summed |
| clashes | all pairs | sorted keys, neighbours in order |
| contacts | all pairs | the 6 wrapped neighbour cells, by binary search |

`fold_torus.sh` v0+1 signs a fold **only when both judges agree** and the claim matches ("SIGNED x2"); otherwise it reports "JUDGES DISAGREE".

**LIT:**
- **11 of 11 folds signed by both judges, with identical counts:** 8 exam chains, the all-H fills at L = 3 and 5, and a 300-bead fold on L = 8 (633k steps for the second judge).
- **Forgeries on the 300-bead fold, all refused by both judges, who agree:**
  - claim inflated by 1: VERDICT 0
  - bead moved: VALID 0
  - two beads on one cell: VALID 0
  - a cell outside the box: VALID 0
- **Planted bugs in the second referee, all caught as AGREE 0:**
  - no short way round: legal wrapped bonds refused
  - x − 1 neighbour not wrapped: 223 against 229, which shows that 6 contacts cross the x seam
  - clash check removed: a shared cell passes

### v0+17.1 correction (2026-12-01)
v0+17 said the x − 1 sabotage "shows that 6 contacts cross the x seam". Wrong: **10** contacts on that fold cross the x seam (Python count). The sabotage only blinds the −x lookup. It still finds the 4 x-seam contacts whose lower-numbered bead looks +x, and misses the 6 whose lower-numbered bead has to look −x. The catch (AGREE 0) stands.

## v0+18 (2026-12-01): the archivist and the publisher on the torus

`torus_archivist.i13` is hand-written I-13. It keeps the same 16-slot ledger as `archivist_v0p1.i13`, so **the publisher works on it unchanged**.

- **Re-refereeing:** every fold is re-refereed on the L-torus, using the short-way-round distance and all pairs.
- **Signature:** taken over the contact map, as before. It is now also the same under every symmetry of the torus: a fold moved round a circle has the same map.
- **New, IDENTITY:** an empty ledger is seeded with the chain's identity (L, N and its letters). A torus ledger can't pass for another chain's, and every seal after it carries the identity.
- **`torus_archive.sh`:** files one fold per volume, about **4.85M steps per 300-bead fold**.

**LIT, 300-bead chain on the 8-torus** (entries in `archive/torus/`):

| entry | outcome |
|---|---|
| the −229 fold | accepted |
| the same fold moved +3 x and +5 y round the torus | duplicate |
| the same fold turned a quarter turn | duplicate |
| the same fold, claim inflated by one | rejected |
| a second runner leg, −228 | accepted |

- **Python mirror:** the same contacts (229, 229, 228) and the same signatures, with the shifted copy's equal to the original's.

**Planted bugs in the archivist, all caught:**
- no short way round: the legal fold is rejected
- duplicate check removed: the shifted copy is accepted as new
- identity seed removed: the same broken fold leaves an identical CHAIN in two different chains' ledgers (449835089 twice); with the seed they differ (40599248 / 1879136824)

**Publisher, unchanged:** `SEALS=… bash publish.sh tvol1..5` publishes 5 lines and refuses a re-filed tvol3 (code 31, the archive shrank). The audit is clean, LAST PUB 141934838. The log is `seals/TORUS_L8_N300.log`.

**Roster on the torus: 6 of 8.** Still to move: the conductor and the challenger.

## v0+19 (2026-12-02): the conductor on the torus

`torus_conductor.sh` holds the hands; the brain is **`conductor.i13`, unchanged**. It reads only 15 numbers, so it doesn't care which world it's in.

Each leg goes: runner `--torus L --seq`, then the torus archivist (re-referees and files), then the torus second referee (re-judges the same fold).
- The ceiling is the torus bounder's, computed once in I-13 at the start.
- When the two judges disagree, the hands report it to the brain as a failed red team: RED_VERDICT 0, stop 13, "the house's checks failed".
- There is no torus challenger yet, so the red-team turn is set out of reach (RED_EVERY 999). **AMBER.**

**Live runs, ledgers in `archive/torus/conductor_run_*.txt`. LIT, every stop fired:**

| run | setup | stop |
|---|---|---|
| A | 300 beads, L = 8 | **10, budget**: −229 → −230, gap 71. Legs no better than the best are not filed. |
| B | the claim on leg 2 replaced with a lie | **14, runner lying**: the archivist rejects it and judge 2 refuses it; the judges agree |
| C | a broken second judge (−x lookup not wrapped) | **13, checks failed**: judge 2 refused a fold the archivist accepted |
| D | all-H 27 on L = 3 | **11, gap closed**: −55 = ceiling, proven, after 1 runner-second |
| E | 10 beads on L = 4 (exact best −4) | **12, plateau**: the first live firing of the plateau stop |

Run E is the first time the plateau stop has fired outside the brain's test battery, so that stop moves from AMBER to **LIT**. The fold it stopped on is the exact best, while the ceiling still says −7. Stopping at the plateau saved 26 of 30 runner-seconds.

**Roster on the torus: 7 of 8.** Still to move: the challenger.

Ads (outside the repo) now take their random chains from one helper. It refuses a one-letter chain, which was the per-bead-generator bug that shipped twice.

## v0+20 (2026-12-02): the challenger on the torus; all eight on the torus

`torus_challenger.i13` is hand-written I-13 and runs against `torus_challenger_fixture.i13`: a fixed 60-bead chain on the 5-torus and a −33 fold of it signed by both judges.

It files one genuine fold and twelve forgeries against the torus archivist's own `file()`:
- claim inflated
- a bead nudged
- two beads on one cell
- a cell past the box
- a diagonal across a seam
- a fractional cell
- a negative alias
- an identity swap
- a slid duplicate
- a forged header
- **two aimed aliases**: a quiet P bead re-spelled one whole box up or down the x circle, with every bond and the score left intact

**LIT:** the real archivist accepts the genuine fold and catches 12 of 12 (1.27M steps).

**Sabotaged archivists:**

| archivist | red team | verdict |
|---|---|---|
| no short way round | 9/12 | 0 |
| no duplicate check | 11/12 | 0 |
| handed header not sealed | 11/12 | 0 |
| no end-of-box check | 11/12 (caught by aimed alias T12) | 0 |
| no fraction check | 12/12 | 1, redundant by arithmetic (LIT) |
| no negative check | 12/12 | 1, redundant against every forgery built (AMBER) |

My first version had only blunt cell forgeries and missed the end-of-box sabotage; see `graveyard_torus_challenger_v0_blunt.md`.

**Conductor v0+1:** the red-team turn is back (`RED_EVERY`, default 2), with the known-bad hook `CH_ARCHIVIST`.
- **Run F:** 300 beads, red team 12/12, stopped on budget at −231, gap 70.
- **Run G:** red team against the no-end-of-box archivist scored 11/12, giving **stop 13**.

**Roster on the torus: 8 of 8.**

## v0+21 (2026-12-02): every worker a colour / anticolour pair

The request was "chrome/antichrome pair for QCD". The accepted terms are **colour charge** and **anticolour**. A colour–anticolour pair is a quark–antiquark pair, a **meson**, and it is colour-neutral, a **colour singlet**. **Colour confinement:** only colour-neutral things exist on their own.

`qcd_pairs.i13` is hand-written I-13.

**Physics at level 0, LIT:** on the T3/T8 weight plane, scaled to integers, red = (1, 1), green = (−1, 1), blue = (0, −2).
- red + green + blue = (0, 0): a baryon can be neutral
- each colour plus its own anticolour = (0, 0): a meson can be neutral
- known-bad: red with anti-green = (2, 0), not neutral

**The firm, mapped:**
- Each worker carries a colour (round-robin r, g, b).
- Its **anti-worker** is the set of attacks aimed at it (forgeries, planted bugs, sabotaged partners), carrying the anticolour.
- A caught attack binds into the pair. An attack proven harmless binds too. An attack that gets through leaves the worker's colour showing.
- **AMBER:** a real meson's colour is a superposition (r r̄ + g ḡ + b b̄)/√3, so fixed colours here are bookkeeping.

**Results:**
- **v0:** 7 of 8 pairs are singlets. The **Challenger** (blue) had one open attack, the never-proven negative check, so the firm's net colour was **(0, −2)** and CONFINED was 0.
- **Known-bad:** if the referee misses one fraud, 6 of 8 pairs are singlets and the net colour is (−1, −1).
- **Fix, torus challenger v0+2:** T14 slides the genuine fold so bead 0 sits on cell (0, 0, L−1), then re-spells it **−1**. The archivist decodes with signed remainders, so −1 is the same cell round the z circle and every bond stays legal.
  - The real archivist rejects it, and catches 13 of 13.
  - The archivist with no negative check accepts it as legal: the red team scores 12/13, VERDICT 0.
  - The other sabotage results are unchanged, and the slid fold's control is accepted.
  - **The negative check is now proven needed (AMBER → LIT).** That supersedes the AMBER in `graveyard_torus_challenger_v0_blunt.md`.
- **v0+1:** 8 of 8 pairs are singlets, the **firm's net colour is (0, 0), and CONFINED is 1.**

## v0+22 (2026-12-02): each worker 2×2 + 1, with white, black and gray added

`qcd_quincunx.i13` is hand-written I-13. Each worker gets four cells around a centre:

| cell | what it holds |
|---|---|
| **colour** (top left) | the worker's colour charge |
| **anticolour** (top right) | every attack aimed at it |
| **gray** (centre) | a **meson**: colour bound to its anticolour, the attacks caught or proven harmless |
| **white** (bottom left) | a **baryon**: the worker plus two partners of the other two colours, red + green + blue |
| **black** (bottom right) | the **vacuum**: nothing there, so the open items nobody has attacked yet |

**Physics at 0, LIT:** white, gray and black all sit at the origin (0, 0) of the weight plane: the three routes to colourless. "White" is QCD's own informal word for colour-neutral. Gray and black are this build's names.

**Results** (I-13 = Python mirror):

| cell | count | note |
|---|---|---|
| gray bound | **8/8** | |
| white closed | **6/8** | the third team (Conductor red, Publisher green) has only two members and sums to (0, 2), anti-blue showing |
| black empty | **5/8 → 6/8** | see below |
| **neutral in all five** | **4/8** | runner, second referee, bounder, challenger |

- **Known-bad:** two greens in the first team gives white 3/8 and all-five 2/8.
- **White can't fully close with eight members.** Round-robin colouring gives 3 red, 3 green and only **2 blue**, and three baryons need three of each. **Recommended, not built:** a ninth member, blue. That is the firm's call.
- **Black, the three open items:**
  1. **Patricia (the referee):** N1-only; her generator has no per-chain or torus port.
  2. **Archivist:** contact-map signatures can collide; there is no second, independent signature.
  3. **Publisher: closed this turn.** Both seal logs were posted outside the repo (`even-odd-partners/seals/` on the record site), and the home logs' last PUBs match the outside copies (MATCH ×2). The drop-and-reseal attack now has its anchor.

## v0+23 (2026-12-02): a permutation cube for every worker, {{5×5}}^{{5}}

**Terms:**
- "Permutation cube" is not a standard term. Every reshuffle of a worker's five cells (colour, anticolour, gray, white, black) is a **5×5 permutation matrix**, and all of them together are the **symmetric group S₅**: 5! = **120** elements.
- The literal (5×5)⁵ = 25⁵ = 9,765,625. That counts something else.
- Stacking one matrix's powers P¹…P⁵ gives a **5×5×5 cube**, and its top layer is the identity exactly when **P⁵ = I**. That holds for **25 = 5×5** of the 120: the identity plus the 24 five-cycles.

`permutation_cube.i13` is hand-written I-13. It builds all 120 from their factorial-base (Lehmer) codes. **LIT, I-13 = Python:**
- 120 real permutations
- 25 come home after 5 steps
- known-bad: a non-bijective "map" ([1,1,2,3,4]) is not a permutation and never comes home

**The audit:** each worker's cells read neutral (1) or charged (0).
- Every worker has stabilizer 12, orbit 10 (= C(5, 2) = C(5, 3)), and 12 × 10 = 120. That is 0 orbit-stabilizer failures in 8.
- **108 of 120** reshuffles change the reading, so they are caught. The other 12 swap equal cells and leave the data byte-identical: harmless, not hidden.
- **A reshuffle can never change the number of neutral cells.** A forger can't make a worker look more colourless by shuffling its record, only move which cell is open. Position-wise reading catches every such move.

## v0+24 (2026-12-02): the three open items, finished; nine of nine colourless in all five cells

**1. Patricia on any chain.** `gen_referee_any.py`; her v0 generator stays frozen for N1.
- **Open box:** her method is unchanged, with the chain's letters written in as an array.
- **Torus:** p = x·L² + y·L + z, and cells must be whole numbers in 0..L³−1. Bonds and contacts decode and take the short way round. A packed difference is ambiguous on a torus: L−1 is both a wrapped z-step and a y+1, z−1 diagonal.
- **Her checkerboard shortcut** (scan only same-parity beads) is kept when L is even and switched off when L is odd.
- **LIT:** 9 of 9 folds match the other judges: open box n = 20/26/27/300, and tori L = 3/4/5 (fills), L = 5 (60 beads), L = 8 (300 beads).
- **Known-bads:** claim +1, alias +L³, −1, a fraction and a shared cell are all refused.
- **Planted bug:** the old shortcut forced onto the odd 3-torus counts 28 instead of 55. It misses exactly the 27 same-parity seam contacts. Caught (VERDICT 0).

**2. A second, independent Archivist fingerprint.** `torus_archivist_v0p1.i13`; v0 is frozen and now in the graveyard.
- **sig2** = Σ (j+1)·((i+1)³ mod P2) mod P2, with P2 = 2097143 (prime, under 2²¹). It is stored with sig1 in **one** slot as sig1·2²¹ + sig2 + 1, under 2⁵², exact in f64.
- **LIT:** the publisher's worst-case seal is still under 2⁵³, and the Python mirror's fingerprints match.
- **Collision demo:** with sig1 shrunk to mod 5, v0 calls a genuinely different fold a **duplicate**, and v0+1 tells them apart.
- **Same behaviour on real data:** the 300-bead entries give the same outcomes (~4.86M steps per fold), the challenger scores 13/13, and the publisher's audit is clean.
- **Found on the way and fixed (see the tombstone):** a zero-contact fold had fingerprint 0 and best-entry 0, so the publisher refused it (23, then 24). Now it passes with code 0.
- The torus conductor v0+2 files with v0+1. Live check: L = 3 all-H, red team 13/13, gap closed.

**3. The ninth seat: the Witness (blue).** `witness.i13`, hand-written.
- **What it does:** holds the home seal log and the outside copy, re-audits both with the publisher's own audit, requires the copy to match home line for line, and refuses a home log shorter than its copy. A lagging copy is legal, and its LAG is reported.
- **LIT:** both real logs agree with their prions copies (code 0).
- **Known-bads, all caught:**

| known-bad | caught as |
|---|---|
| home edited | 51 at line 3 |
| home dropped and re-sealed | 54 |
| home cut | 54 |
| copy forged | 52 at line 2 |
| home line 2 edited and the whole log re-sealed at the same length | **53 at line 2** |

- The re-sealed log passes the publisher's own audit alone (code 0). Only the outside copy catches it.
- **Planted bugs:** with no line compare, the same-length re-seal passes (so the compare is load-bearing). With no length check, the run fails noisily on an out-of-bounds read.
- **Colour:** hue 158°, saturation 37%, from the torus PUB it witnessed. That is one degree from Patricia's 159°.

**Quincunx v0+2, nine workers** (I-13 = Python mirror): **gray 9/9, white 9/9** (team 3 = red + green + blue = (0, 0); 3 blues now), **black 9/9, neutral in all five 9/9.**

## v0+25 (2026-12-02): the open-box archivist gets its second fingerprint

`archivist_v0p2.i13` is hand-written I-13 (v0 and v0+1 stay frozen). It does what the torus archivist v0+1 does, inside the open box's jumping scan:
- **Packing:** the scan packs three numbers in one return value: count + 2048·Σ(j+1) + 2048·8192·Σ(j+1)². That is at most 4.5×10¹³: exact in f64 and still far from the −10¹⁵ collision flag.
- **Fingerprints:** sig1 is unchanged (Σ (i+1)(j+1)² mod 2³¹−1, with i the later bead). sig2 = Σ (j+1)·((i+1)³ mod P2) mod P2.
- **Storage:** one slot holds sig1·2²¹ + sig2 + 1, so the 16-slot ledger and the publisher are unchanged.
- **Zero-contact fixes**, as on the torus: the +1, and the first accepted fold always sets the best.

**LIT:**
- **Same outcomes on the archive's four real entries:** −591 accepted, its rotated copy a duplicate, the −600 fraud rejected, −365 accepted. That costs about +15k steps per fold (~4.11M), still one fold per volume.
- **Python mirror:** 591 and 365 contacts; sig1 = 1200886719 and 1676613695 (identical to v0+1's); fingerprints 2518441985332047 and 3516113765422970, matching I-13 exactly.
- **Open-box challenger:** 8/8, VERDICT 1.
- **Collision demo on the two real folds:** with sig1 shrunk to mod 2, v0+1 files −365 as a **duplicate** of −591. v0+2 accepts both (acc 2, dup 0).
- **Publisher:** the four new volumes publish and the audit is clean.
- **Conductor v0+1** files with v0+2. Live run: leg −541 accepted, red team 8/8 twice, stop 10 (budget).

`archive_volumes.sh` v0+1 accepts `ARCHIVIST_FILE`. **Both archivists, open box and torus, now carry two fingerprints.**

## v0+26 (2026-12-02): the 300-bead torus gap with all nine at work; the Witness on every post

**The Witness after every post.** `post_prions.py` (outside the repo) runs `witness.i13` on each home seal log against its outside copy *before* updating the copy. Any disagreement refuses the whole post. A lagging copy is legal.

Known-bad: with a doctored outside copy, the Witness answered code 52 at line 2, the post was refused, and nothing was committed.

**The 300-bead chain on the 8-torus, with all nine at work.** `torus_conductor.sh` ran with BUDGET 120, LEG 20, RED_EVERY 3 and SEED 11 (ledger `archive/torus/conductor_run_GAP.txt`). Every member touched the result:
- **Runner:** leg 1 found **−241**. The best before was −231.
- **Archivist v0+1:** accepted it.
- **Second referee:** agreed.
- **Challenger:** red team 13/13.
- Legs 2–5 found nothing better; the two fresh starts reached −237.
- **Conductor:** **stop 12, plateau**, with 20 of 120 runner-seconds unspent.
- **Patricia** (`gen_referee_any.py`, stride 2): VALID, 241, VERDICT 1. The Python mirror agrees: legal, 241.
- **Bounder:** ceiling 301.
- **Publisher:** sealed it in `seals/TORUS_L8_N300_RUN2.log` (PUB 99646750). It is a new log because the v0+1 archivist's ledger is a new chain.
- **Witness:** checked it as it was posted.

**Gap: 70 → 60. AMBER.** That is 1.59 contacts per H bead found against 1.98 allowed. On small exactly-solved torus chains the ceiling ran about twice the true best (for example exact 4 against ceiling 7), and the long legs here plateaued. That points at a **loose ceiling** more than a short search, but nothing here proves it.

## v0+27 (2026-12-02): measuring the torus ceiling's looseness

`ceiling_gauge.py`: Python finds the exact best by trying every fold (data side; I-13 can't fit a full 10-bead torus search under its 8M-step ceiling). Every ceiling comes from the I-13 torus bounder.

**Which ceiling binds at 300 beads:** parity (checkerboard) **301**; faces 305; pairs 5702 (useless at this size).

**Exactly solved, LIT** (sound on every chain, ceiling ≥ exact):

| L | n | chains | ceiling/exact | exact per H | parity per H | tight |
|---|---|---|---|---|---|---|
| 4 | 10 | 12 | 1.45 | 0.45 | 1.41 | 7/12 |
| 6 | 10 | 12 | 1.39 | 0.51 | 1.55 | 8/12 |
| 4 | 8 | 8 | 1.44 | 0.41 | 1.46 | |
| 4 | 10 | 8 | 1.50 | 0.62 | 1.71 | |
| 4 | 12 | 8 | 1.48 | 0.61 | 1.68 | |

At these sizes the **pairs** ceiling binds, and parity sits about 2.7× above the truth. The true best per H is still climbing with n.

**RETHINK of v0+26.** I said the 300-bead gap was "mostly a loose ceiling" because small chains ran about 2× under the ceiling. That was the wrong evidence: at small n a different ceiling binds, and the truth per H is still rising. **That evidence is withdrawn.**

**Middle of the curve, AMBER.** Runner, 3 seeds × 6 s; the best found is a floor under the truth, so ceiling/found is an upper limit on the looseness:

| n | L | best found | per H | ceiling | per H | ceiling/found |
|---|---|---|---|---|---|---|
| 30 | 4 | 14 | 1.00 | 16 | 1.14 | 1.14 |
| 60 | 6 | 45 | 1.32 | 60 | 1.76 | 1.33 |
| 120 | 6 | 78 | 1.53 | 100 | 1.96 | 1.28 |
| 300 | 8 | 224 | 1.52 | 293 | 1.99 | 1.31 |

**Saturation test at n = 60:** 4 new seeds × 30 s (5× the time) give 44, 45, 44, 45. Nothing beats 45, so the search looks saturated, and n = 60's 1.33 ratio is most likely the ceiling's own looseness.

**Revised read, AMBER and on better evidence:** in the size range where the checkerboard ceiling binds, it runs about a third above what folds achieve. The 300-bead chain's −241 against 301 (1.25) fits that, so most of its gap of 60 is likely the ceiling. A tighter ceiling needs shape: counting faces and colours has gone as far as it can.

## v0+28 (2026-12-02): the shape ceiling, and the 5× test at 120 beads

**5× test at 120 beads** (n = 120, L = 6): 4 new seeds × 30 s give 80, 79, 79, 79. The 6 s best was 78. So there was a little room (+2), unlike n = 60 (+0). Ceiling 100 ÷ 80 = **1.25**, and the read stands: mostly ceiling (AMBER).

**`torus_bounder_v0p2.i13`: a shape ceiling from first principles**, hand-written I-13.
- **Faces:** 6k = 2·(contacts + HH bonds) + surface, so contacts = (6k − surface)/2 − HH bonds, and any lower bound on the sticky core's surface is a ceiling.
- **Bond bound (old):** every sticky–plain bond is a surface face, so surface ≥ bHP.
- **Shape bound (new):** projection counting gives k² ≤ mx·my·mz (the lines the core meets along each axis), so mx + my + mz ≥ 3k^{2/3}. Every line the core meets but doesn't fill has at least 2 surface faces along it, and at most ⌊k/L⌋ lines per axis are full. So surface ≥ 2(mx + my + mz) − 6⌊k/L⌋.
- **The ceiling** uses the larger of the two surface bounds.

**LIT** (`shape_gauge.py`; exact answers from trying every fold, ceilings from I-13):
- **Sound on 44 exactly solved chains.** Tight on the all-H fills (L = 3, 4, 5: 55, 129, 251).
- **Effect by stickiness:**

| chains | ceiling lowered on | points cut |
|---|---|---|
| half-H | 0/12 | 0 |
| 85% H | 2/12 | 6 |
| 90% H (L = 3, n = 10) | 12/12 | 51 |
| 90% H (L = 4, n = 12) | 7/8 | 40 |

- **Planted bug:** without the full-lines correction the fills come out 28 and 81, below the truth (55 and 129). Those are the open-box cube values, so the planted bug reverts to the open-box surface rule, already shown to fail on a torus.

**The 300-bead chain:** k = 152, bHH = 73, bHP = **156**. The shape bound gives surface ≥ **58**, so the bonds dominate: no change, and the ceiling stays 301.

**RETHINK: the shape ceiling helps sticky-rich chains, not half-sticky ones.** On a half-H chain the sticky–plain bonds already force more surface than the core's shape does. The 300-bead gap needs a different idea, about where the plain beads go. Every plain bead bonded to the core occupies a cell beside it, and those cells can't also hold sticky beads. **Next idea, not built:** count how many of the core's surface faces those plain beads must cover, and how many cells they need.

## v0+29 (2026-12-02): where the skin goes; the open-box shape rule

**`surface_audit.i13`** (hand-written probe): every face of every sticky bead is a contact, an HH bond, an HP bond, a **loose P** (a plain bead not chained to it) or **empty**. Identity: contacts = (6k − skin)/2 − HH bonds, and it checks on every fold below.

- **The −241 fold** (k = 152): skin 284 = 156 HP-bond faces + **67 loose-P + 61 empty**. That is **128 "unfloored" faces**, the skin no ceiling has a floor for, worth exactly the gap below the face-count ceiling (305 − 241 = 64). **LIT.**
- Unfloored skin by fold:

| fold | k | unfloored skin |
|---|---|---|
| exact optima, n = 12, L = 4 (8 folds) | 5–8 | 12–22 |
| saturated n = 60 fold | 34 | 47 |
| −241 fold, n = 300 | 152 | 128 |
| n = 120 fold (−79) | 51 | **47** |

- **A law that failed (DEAD):** n = 60 and n = 300 both fit unfloored ≈ 4.49·k^{2/3}. Predicting the *unseen* n = 120 chain with it gives ~72, but we had already found 80, and its fold's constant is **3.42**. There is no law; it's two points of coincidence.
- **What follows (AMBER):** if the 300-bead core could be as tidy as the 120-bead one (constant 3.42), the identity allows about 256 contacts, not 241. **The 300 may have room**, which weakens v0+27's "mostly ceiling" read again. The concrete lead is to search for tidier cores, with less loose and empty skin.
- **No sound floor on loose + empty skin was found.** A core whose whole surface is covered by its bonded P beads isn't ruled out by counting.

**`bounder_v0p1.i13`: the shape rule for the open box** (v0 frozen).
- Every line the core meets has at least 2 surface faces (runs end at empty cells, walls included), so surface ≥ 2·⌈3k^{2/3}⌉ (smallest s with s³ ≥ 27k²). It takes the larger of that and the HP-bond floor.
- **LIT:** sound on all 12 exactly solved chains, and exact on the all-H cubes (28, 81).
- It **lowers the ceiling on 8 of 12**; total gap to exact goes 38 → **19**. The cause is rounding: v0 rounded the cube root down *before* multiplying by 3. N1: unchanged at 797 (parity binds).
- **Planted bug** (3 faces per line instead of 2): the all-H 27 ceiling drops below the exact 28. Caught.

## v0+30 (2026-12-02): steering the runner (no gain); a longer leg (−243)

**N.1 as written was a no-op.** contacts = (6k − chained − crowded − empty)/2 − HH bonds, and k, the chained faces and the HH bonds are fixed by the chain. So "penalise crowded + empty skin" is exactly "maximise contacts". The one non-trivial variant, penalising **empty** faces only with a weight fading to 0 over each leg, is built as runner `--tidy w` (v0+3, default off):
- The local empty-face delta covers the moved beads plus the beads next to every cell a moved bead left or entered.
- A running total is asserted against a full recount at the end of every thread, as the contact count already was.

**Measured, DEAD:** 300 beads, L = 8, seeds 31–34, 15 s each:

| weight | best | mean |
|---|---|---|
| 0 | −234 | 232.75 |
| 0.25 | −231 | 226.75 |
| 0.5 | −231 | 229.75 |
| 1.0 | −228 | 223.75 |

Every weight did worse than none. See `graveyard_tidy_penalty.md`.

**Re-running the 300:** 4 seeds × 60 s continuing from the −241 fold gave **−243**, −241, −241, −241.
- **−243 judged by all LIT:** archivist v0+1 accepted it as best (entry 2 of the RUN2 ledger, with the header taken from its sealed line); the publisher appended line 2 (PUB 679261071, audit clean); Patricia 243; the second referee 243, AGREE; the Python mirror legal, 243.
- Fold: `archive/torus/best_243.json`.
- **Gap 60 → 58.**
- **Skin audit:** unfloored 128 → 124; **empty 61 → 44, crowded 67 → 80**. The better fold is more compact, with plain beads filling the holes. That is the opposite of what the empty-face penalty pushed for early.

## v0+31 (2026-12-02): more patience (−245)
Four legs of 125 s each (twice v0+30's), seeds 51–54, continuing from `best_243.json`: **−243, −245, −243, −243**. One of four improved again; the doubled time did not raise that rate on this sample of four.
- **Archivist v0+1** filed −245 as RUN2 entry 3, header taken from sealed line 2: ACCEPTED 3, BEST_ENTRY 3, CHAIN 2104751763 (4,866,153 steps).
- **Publisher:** line 3, PUB 1302664967; the audit of all 3 lines comes back clean.
- **Patricia** 245, VERDICT 1. The **second referee** gives 245, AGREE. The **Python mirror** says legal, 245. Known-bad: Patricia handed a claim of −246 for the same fold refuses it, VERDICT 0 (LIT).
- **Skin audit** (−243 → −245): HP 156 → 156, loose P 80 → 77, empty 44 → 43, unfloored 124 → 120. Identity OK. The gain came from tightening the unfloored skin, as on −241 → −243.
- **Gap:** ceiling 301 (parity), found 245, **gap 56** (was 58).
Files: `archive/torus/best_245.json`, `archive/torus/run2_vol3.i13`, `archive/torus/legs_125s.txt`; `seals/TORUS_L8_N300_RUN2.log` line 3.

## v0+32 (2026-12-02): patience rounds until two come back empty (−247)
`legs.sh` (v0) makes one round one call: legs from a start fold. On a gain it runs three judges and a known-bad claim of one point too many, which Patricia must refuse, before anything is filed. If all pass, the fold is filed by archivist v0+1 on the RUN2 ledger (header = last sealed line) and sealed, and a skin audit is run. `seqhelp.py` (the one chain generator) now lives in the repo. Rule: 4 seeds × 120 s per round, stop after two empty rounds in a row.

| round | start | seeds | legs | result |
|---|---|---|---|---|
| 1 | −245 | 61–64 | −246 −245 −245 −245 | −246, line 4, PUB 562160467 |
| 2 | −246 | 71–74 | −246 ×4 | empty |
| 3 | −246 | 81–84 | −246 −246 −247 −246 | −247, line 5, PUB 1600043861 |
| 4 | −247 | 91–94 | −247 ×4 | empty |
| 5 | −247 | 101–104 | −247 ×4 | empty, stop |

Both gains: Patricia, second referee (AGREE) and Python mirror equal, known-bad refused (VERDICT 0), publisher audit of the whole log clean. 2 gains in 20 legs. **Gap 301 − 247 = 54.**

**Skin, and a retraction.** The four sealed folds −243 / −245 / −246 / −247 give:
- loose P: 80 / 77 / 66 / 58
- empty: 44 / 43 / 52 / 58
- unfloored: 124 / 120 / 118 / 116

The unfloored total is *forced*: HP bonds and HH bonds are fixed by the chain, so the identity makes each extra contact remove exactly 2 unfloored faces. Only the split between loose P and empty carries information. v0+30/v0+31 read "empty fell" as "the clump fills its holes late". From −245 on, empty **rises** while loose P falls. That reading is withdrawn (AMBER → DEAD): no consistent hole-filling pattern is seen. Recipe 2.3 (the late nudge) loses the evidence it was resting on.

## v0+33 (2026-12-02): a codon book for each of the eight
**Terms.** A *codon* is a three-letter word over U C A G: 4³ = 64 of them. A book that gives each codon a meaning is a *codon table* (a *genetic code*). Nature's is *degenerate* (64 codons, 21 meanings), and most of the slack sits in the third letter, the *wobble*. The eight workers each get a book. The Witness, seat 9, sits in the centre with none: it reads the others.

`codons.i13` (v0, hand-written) holds nature's code as level-0 data plus the eight books, and measures each. The Python mirror agrees on every number.

| book | meanings | single-letter changes that keep the meaning (of 576) | of those, on letter 3 |
|---|---|---|---|
| nature | 21 | 138 (24%) | 128 |
| runner | 10 | 288 | 192 |
| bounder | 64 | 0 | 0 |
| Patricia | 16 | 192 | 192 |
| second referee | 16 | 192 | 0 (its wobble is the middle letter) |
| archivist | 16 | 192 | 192 |
| publisher | 16 | 192 | 192 |
| challenger | 64 | 0 | 0 |
| conductor | 17 | 192 | 96 |

**Nature at level 0 [LIT]:**
- 3 stops.
- Middle letter U: all 16 codons sticky (IVLFCMA). Middle A: 0 sticky (14 plain, 2 stops).
- A one-letter change between two non-stop codons keeps the sticky/plain class 384 times out of 526 (73%).

The house's sticky/plain split is mostly written in the middle letter.

**Known-bads [LIT]:** a book with one codon pointing at meaning 99 shows 1 fault. A one-to-one book shows 0 synonymous changes; a constant book shows all 576. Every mutation is a different codon, and undoing it returns home (0 faults).

**Wired: the runner (v0+4, `--codons`, off by default; the default path makes the same random draws as before).** Each try draws a codon:
- b1 picks the move: U pull anywhere, C pull at a sticky bead, A regrow a loop, G regrow a loop through a sticky bead. *Regrow* is new: cut a loop of 2/3/4/6 beads and re-thread it by a random self-avoiding walk that still meets its neighbours.
- b2 picks the loop length.
- b3 is wobble.

The running-energy recount holds.

**Result [AMBER, no help shown]:**
- On the −247 plateau, the same seeds 91–94 that pulls alone left at −247: 4 × 115 s with codons gives −247 ×4.
- From the plain start, 5 s, one seed: codons −225 against pulls −231.
- Regrow is accepted about 57% of the time, against about 5% for pulls. That points to most regrows putting the loop back where it was: spent tries, not progress (suspected, not yet counted).

The other seven books are tables only [AMBER]: their meanings are assigned, not wired into the workers.
Files: `codons.i13`, runner v0+4, `archive/torus/codons/` (per-letter tallies of the four legs).

## v0+34 (2026-12-02): quadratic books, 3 × 2 × 1 × 3, and −252
**Reading of the brief.**
- *Quadratic* (strictly: degree two) is read two ways. (a) Every book has two letters that carry meaning, so 4² = 16 meanings, plus one wobble letter. (b) The firm, with each worker at the centre of the other eight, is a *quadratic form*: a symmetric 8 × 8 matrix Q, read in Jacobi space.
- *3 × 2 × 1 × 3* = the 3! orderings of the jobs (what, where, wobble) over a codon's three letters, times the 3 *reading frames*.

**`codons_v0p1.i13` (hand-written, appended; v0 frozen) [LIT, numpy agrees on every number]:**
- The 18 readings give **6 distinct books**. For a single codon, a frame shift is a rotation of its letters, which is already one of the orderings.
- All eight books are quadratic: 16 meanings each, 192 harmless slips each, all on the wobble letter.
- Orderings: runner 0, Patricia 1, second referee 2, challenger 3, archivist = publisher 4, bounder = conductor 5. Eight workers over six orderings, so two pairs share.
- **Q[i][j] = codon pairs both books call harmless.** It is symmetric (0 asymmetric cells), entries 0 or 96. Power sums 768 / 221184 / 70778880 give **eigenvalues 384, 192, 192, 0 ×5**. In Jacobi space the eight workers collapse onto three axes, one per wobble position: {archivist, publisher, bounder, conductor}, {runner, Patricia}, {second referee, challenger}.
- **The two judges share 0 harmless slips:** independent, as N-version judging wants. Known-bad: give the second referee Patricia's ordering, and they share 96 (loud).

**Runner v0+5 `--quad`:** the quadratic runner book. The second letter is *where* for a pull (which quarter of the chain) and *how much* for a regrow (2/3/4/6). A regrow that would put every bead back where it was is now refused and counted.
- **Counted [LIT]:** about 40% of regrow tries are no-change moves. Under v0+4 they made up about 70% of accepted regrows. That confirms v0+33's suspicion.
- **Plateau test:** the same seeds 91–94, 115 s from −247. Earlier results there: pulls alone −247 ×8 legs; codons v0 −247 ×4. Quad: **−247, −252, −247, −247**.

−252 was filed by `legs_v0p1.sh` (v0 + `EXTRA` runner options and `LEGS_DIR` to file legs already run). Checks: Patricia and the second referee both −252, verdict 1; Python −252; the known-bad claim −253 is refused. RUN2 sealed line 6, PUB 332422989, audit of 6 lines clean. Skin: loose P 65, empty 41, unfloored 106.
- **Gap 301 − 252 = 49.** It is **one hit in four [AMBER]**. It is the first leg off the plateau in 16 tried there, but one seed does not yet prove the quadratic book is why.

## v0+35 (2026-12-02): the stencil and its confluence (his meaning of "quadratic")
**Correction of reading.** v0+34 read "quadratic" as 4² meanings per book. That was my reading. His meaning is **a centre focus made explicit by the seats around it**. The accepted terms are a *stencil* (or *neighbourhood*), and *concurrent vectors* for his "vectors of confluence". The v0+34 work stays as measured.

**His nine cells** are left-rear {upper, centre, bottom}, centre {upper, FOCUS, bottom} and right-front {upper, centre, bottom}. They form a 3 × 3 stencil standing on the cube's **diagonal plane x = y** (Miller indices (1 −1 0)): an ocho tilted through the cube, not the full 26-cell surround. {{n}}^{{n}} is taken with n = 3: each seat is itself a 3 × 3 × 3 (27 cells), so the stencil holds 243 = 3⁵. 64 is not n^n for any whole n. The Witness stands on the FOCUS (the cubit, where the fold sits). Each worker's vector of confluence is −p and points into it.

**Seats:** runner (1,1,1) ↔ publisher (−1,−1,−1) · conductor (1,1,0) ↔ archivist (−1,−1,0) · challenger (1,1,−1) ↔ second referee (−1,−1,1) · bounder (0,0,1) ↔ Patricia (0,0,−1). Opposite seats cancel, and each opposite pair must **balance** on the live fold:
- claimed = sealed;
- reported best = filed best;
- forgeries tried = caught, with the moved control passing;
- ceiling ≥ counted;
- and all six readings of the focus energy agree.

**`confluence.i13` (hand-written) [LIT, numpy agrees]:**
- Inflow sums to (0, 0, 0). No antipode is missing and no seat is off the plane.
- Vector lengths: 1 ×2, √2 ×2, √3 ×4.
- The quadratic form M = Σ p pᵀ = [[6,6,0],[6,6,0],[0,0,6]]. Traces 18 / 180 / 1944, det 0. **Jacobi axes:** left-rear ↔ right-front diagonal λ = 12, upper ↔ bottom λ = 6, plane normal λ = 0, each checked as M v = λ v. The 8 × 8 Gram table has the same nonzero spectrum (12, 6). The confluence is planar.

**`confluence.sh`** gathers every seat's live reading and hands them to the I-13 file. On the −252 fold: claim −252 = sealed −252, conductor −252 = archivist −252, forgeries 13 = 13 (control ok), ceiling 301 ≥ Patricia 252 = second referee 252. **CONFLUENCE = 1, gap 49.**

**Known-bads [LIT]:**
- In the file: sealed off by one → 1 fault. A missed forgery → 1. A count above the ceiling → 1. The bounder mis-seated at the bottom → z sum −2 and 2 antipodes missing.
- Through the hands: the stale −247 fold against the −252 seal → 3 faults, CONFLUENCE 0.
- **Caught for real:** my first version of the hands read the wrong column of the seal line (the line number instead of BEST_ENERGY), sealed = 0, so CONFLUENCE was 0. That is a control catching a fault in its own hands. Fixed (field 6).

## v0+36 (2026-12-02): the centre {{i}} lays down the arrows
{{i}} is read as the **imaginary unit** (i² = −1); multiplying by i is a quarter turn. The centre of the stencil *is* {{i}}, and it now **lays the eight arrows outward** itself. A seat on the stencil's plane is the Gaussian integer u + iv (u along the cube's diagonal, v up–down), sitting at (u, u, v) in the cube. The centre lays them in two sweeps of four quarter turns:
- edges: 1, i, −1, −i → conductor, bounder, archivist, Patricia;
- corners: (1+i)·iᵏ → runner, second referee, publisher, challenger.

`confluence_v0p1.i13` (hand-written, runs after the frozen v0) and `confluence_v0p1.sh`. Python agrees [LIT]:
- i² = −1, i⁴ = 1.
- The laid arrows equal v0's hand-typed seats: 0 faults. Each seat is landed once.
- Sum of the eight = 0 + 0i, by 1 + i + i² + i³ = 0.
- Every opposite pair is the same arrow times i²: 0 faults, matching v0's opposite table.
- The plane's own form is |seat|² = 2u² + v². Summed over the ring: 12 and 6, v0's Jacobi axes.
- On the −252 fold, v0 still balances: CONFLUENCE 1, **CENTRE_LAID_IT 1**.

**Known-bads [LIT]:**
- A centre turning by (1+i) never comes home: (1+i)⁴ = −4.
- A hand-typed seat with the publisher flipped upright → 1 lay fault.
- One arrow landed twice → 2 landing faults (one seat doubled, one empty).

## v0+37 (2026-12-02): every seat lays its own eight · confluence in every filing · quad rounds from −252
**`confluence_v0p2.i13` (hand-written, runs after v0 and v0+1) [LIT, Python agrees].** Every seat is itself a centre, and its own {{i}} lays its eight by the same quarter turns. A seat z owns the cells 3z + w (w = 0 or one of the eight arrows). Two levels are two balanced-ternary digits.
- The 9 × 9 = 81 cells (u, v ∈ −4..4) are laid with **0 gaps and 0 doubles**. In the cube that fills the whole diagonal plane x = y of a 9 × 9 × 9 (81 of 729).
- Around all 9 centres, the eight sub-arrows cancel and sub-opposites are i² apart: 0 faults. **CENTRE_LAID_LEVEL2 = 1.**
- **Unreached:** quarter turns by i never leave the plane, so i reaches 9 of each seat's 27 cells. 18 per seat, 162 in all, lie off the plane along its normal (the zero axis). Reaching them needs a turn out of the plane, a second unit beside i. Counted, not hidden.
- **Known-bads:** a centre scaling by 2 leaves 32 gaps and 24 doubles; by 4, 32 gaps.

**Confluence in every filing:** `confluence_v0p2.sh` (v0+1 hands plus the level-2 file) and `legs_v0p2.sh` (EXTRA defaults to `--quad`). After every filing it runs the confluence check and prints FAULT if CONFLUENCE ≠ 1 or the check comes back empty. Standalone on the −252 filing: CONFLUENCE 1, CENTRE_LAID_IT 1, CENTRE_LAID_LEVEL2 1. **Not yet exercised inside a live filing [AMBER]:** no round below found a gain.

**Quad rounds from −252** (4 seeds × 120 s, stop after two empty rounds): seeds 111–114 → −252 ×4; seeds 121–124 → −252 ×4. Stop. **0 gains in 8 legs.** Together with v0+34's 1 in 4, that is 1 gain in 12 quad legs. The case that the quadratic book, rather than luck, made the −252 jump is **weaker [AMBER]**. Gap stays 49.

## v0+38 (2026-12-02): turns out of the plane · the in-filing check proven · fresh climbs
**Flags.** In quaternions a bare unit (i, j, k) used as a rotation q v q* is a **half** turn; the quarter turn about an axis is (1 + unit)/√2. Also, v0+36's i was a quarter turn in the plane's own coordinates, not a rigid turn in the cube: it swaps a diagonal step (length √2) with an upright step (length 1), which is why the axes there were 12 and 6.

**`confluence_v0p3.i13` (hand-written, after v0..v0+2) [LIT, Python's quaternions agree].** Two lattice quarter turns in space:
- **J**: about the upright, (x, y, z) → (−y, x, z) = quaternion (1+k)/√2.
- **K**: about left–right, (x, y, z) → (x, −z, y) = (1+i)/√2.

Starting from the 9 cells the flat i lays in each seat:
- flat i reaches **9** of 27;
- with J, **15**: exactly the cells with x + y even (0 faults);
- with J and K, **27**. Unreached over the nine seats goes **162 → 108 → 0**.

Why all 27: J and K sweep all six diagonal planes, and any three numbers from {−1, 0, 1} have two of equal size, so every cell sits on one of them.

Checks: J⁴ and K⁴ come home; J² moves 24 cells; J and K disagree on 24 cells when swapped (they do not commute); lengths kept. **Known-bad:** a mirror (swap x, y) reaches only the same 9.

**The in-filing check, proven** (`legs_v0p3.sh` with `confluence_v0p3.sh`, in a scratch copy; the real log is untouched at −252):
- An honest re-filing of line 6 gives CONFLUENCE 1.
- A doctored publisher seals honestly, then raises field 6 of its own line by one. The publisher's own audit still passes, because it ran before the tamper. The in-filing check reads sealed −251 against claimed −252: **BALANCE_FAULTS 1, CONFLUENCE 0, "FAULT: THIS FILING DOES NOT BALANCE"** [LIT]. The confluence caught what the publisher's self-audit could not.

**Fresh climbs from the plain start** (60 s, same seeds 131–134):

| seed | 131 | 132 | 133 | 134 | mean |
|---|---|---|---|---|---|
| pulls | −241 | −241 | −244 | −241 | 241.75 |
| quad | −241 | −241 | −242 | −243 | 241.75 |

- The move sets tie [LIT for these 8 runs]: no sign the quad book helps from scratch.
- No fresh run gets near −252; the record came from long continuation. Whether −252 is a dead end stays open [AMBER].

Files: `confluence_v0p3.i13`, `confluence_v0p3.sh`, `legs_v0p3.sh`, `archive/torus/fresh/`.

## v0+39 (2026-12-02): long loops · the filing check now refuses · long climbs from fresh starts
**Runner v0+6 `--bigloops`:** regrow lengths 6/8/10/12 instead of 2/3/4/6 (the second letter still picks which). Measured on the −252 fold, 5 s: about 5% of long re-threads change nothing, against about 40% for short ones [LIT].

**`legs_v0p4.sh` + `confluence_v0p4.sh`: refuse, not just shout.** The seal is written to a **staged** copy of the log, the volume and best fold go to a staging folder, and the confluence check reads the staged copy (`SEALS_LOG`). Only CONFLUENCE = 1 moves them into place; anything else prints REFUSED and exits 2. Proven in a scratch copy [LIT]:
- An honest re-filing of line 6 → sealed.
- A crooked publisher (shaves a point after its own audit) → **REFUSED**. The real log is byte-identical to before (5 lines, last −247), with no volume and no best file written.

**Plateau with long loops:** `legs_v0p4.sh`, EXTRA "--quad --bigloops", seeds 141–144, 120 s from −252 → −252 ×4. No gain, so the live refusal path was not exercised.

**Long climbs from fresh starts (quad + long loops):**
- 140 s from the plain start, seeds 151–154: −242, −244, −245, −245 (mean 244.0, up from 241.75 at 60 s).
- The two −245 folds continued 135 s each, two seeds each (161–164): −245 ×4.

Both fresh routes stall at −245, 7 below the sealed −252. No second route past −252 was found. The −252 funnel is the deepest seen [AMBER: 4 fresh starts is a small sample]. Gap stays 49.

Files: runner v0+6, `legs_v0p4.sh`, `confluence_v0p4.sh`, `archive/torus/climb/`.

## v0+40 (2026-12-02): shaking −252
**Runner v0+7 `--kick k`:** force k random 12-bead re-threads before annealing, accepted whatever they cost. The leg's best starts as the unkicked fold, so a kick can never worsen the claim. A separate "best reached after the kick" line is printed.

**Kick size, 2 s probes from −252:** 1 → −239; 2 → −235; 4 → −208; 10 → −159; 30 → −101.

**Round 1** (`legs_v0p4.sh`, kick 3, seeds 171–174, 120 s): −252 ×4, no gain. That number hides the recovery, so the readout above was added.

**Round 2** (kick 3, seeds 181–184, 115 s, 2 threads each) [LIT]:
- After the kick: −212..−228.
- Best reached after the kick: −245, −240, −240, −234, −241, −241, −243, −239 (mean 240.4).
- **0 of 8 threads returned to −252.**

**DEAD** as a method at this size and time; tombstone `graveyard_kick3.md`. −252 is a narrow, deep valley, not one shake from a deeper one. Two empty rounds, so the stop rule is met. Gap stays 49. `archive/torus/kick/` holds the leg outputs.

## v0+41 (2026-12-02): four implicit, one explicit · {{ −+5 [[n]]⁴ ((n))³ }}^2^3
**Flags:**
- "4 implicit, one explicit to make 5" is a **quincunx** (four around one).
- `^2^3` is ambiguous: as a tower (the convention) x^(2³) = x⁸; left to right, (x²)³ = x⁶. Both are computed; the tower is the reading taken.
- `[[ ]]` and `(( ))` are read as grouping: for a whole n, rounding changes nothing.
- The `−+` cannot matter, because the first square removes it.

**`quincunx_power.i13` (hand-written; runs after the Gaussian-integer lines of confluence_v0p1.i13) [LIT, Python agrees on every limb]:**
- **The quincunx in the firm:** the centre i is the 1 explicit thing; its 4 quarter-turn arrows are implicit. The 4 corners are implicit twice over: (1+i)iᵏ = iᵏ + iᵏ⁺¹, 0 faults. The whole 8-seat stencil comes from one explicit generator.
- **At n = 3** (the house nesting base): 5 = the quincunx, n⁴ = 81 (the two-level laid plane, v0+37), n³ = 27 (a seat's cube, v0+38). Reading ^2 as the two laying levels and ^3 as the three turns i, J, K is a mapping, not a measurement [AMBER].
- X = ±5·3⁷ = ±10,935.
  - **X^(2³) = X⁸ = 204,432,669,151,312,709,849,027,937,890,625 (33 digits).**
  - **(X²)³ = X⁶ = 1,709,671,705,179,880,612,640,625 (25 digits).**
- In powers of n: (5n⁷)⁸ = 390,625 n⁵⁶ and (5n⁷)⁶ = 15,625 n⁴².
- **Exact arithmetic:** base-10000 limbs, cross-checked by a second route (X⁸ = (X²)⁴, X⁶ = (X³)²): 0 faults. Sign of (−1)² = 1.

**Known-bads:**
- One limb of X⁸ tampered → caught.
- Plain f64 gets X⁸'s last four digits wrong: I-13 gives …4512 and Python's float gives …0544, against the exact …0625. Exact limbs are required past 2⁵³.

From here each line's fix slots in the reply's ASCII take the quincunx shape: one explicit move at the centre, four implicit around it.

## v0+42 (2026-12-02): −5 and +5 are ten things, plus one: eleven
**Correction of v0+41.** v0+41 said the −+ "cannot matter". That is true of the *value*, since (−X)² = (+X)². It is false of the *count*: −5 and +5 are two sets of five, 10 things, and with the centre 11. Squaring is a two-to-one map that merges each ± pair. Both facts stand.

**Flag:** the 11-dimensional theory is **M-theory**; superstring theories are 10-dimensional. Its 11 is split 10 space + 1 time (or 4 large + 7 compact), not 5 + 5 + 1. The count matches. A mechanism linking ±5 + 1 to it is **not shown [AMBER]**.

**`elevenfold.i13` (hand-written) [LIT, numpy agrees]:** five axes, each with a + tip and a − tip, around one centre: the 5-D plus sign (cross-polytope).
- **11 things.** The ten tips sum to 0. Opposite tips are −1 (i²) apart: 0 faults.
- **The 45 pairs:** 40 neighbours at distance² 2 and 5 opposites at distance² 4; nothing else.
- **Quadratic form** M = Σ v vᵀ = **2·I₅** (0 cells off). Trace 10, det 32. In Jacobi space all five axes weigh 2 (the planar stencil of v0+35 weighed 12 / 6 / 0).
- **What squaring sees:** the ten tips give **5** distinct squares (each ± pair merges), so 5 + centre = **6** things survive the square. The 11 are there before squaring, and the form sees 6.
- **The firm's cube holds 3 of the 5 axes:** i gives ±1, ±i; J and K add up–down. That is 6 tips in the cube, and **2 axes lie beyond it**.

**Known-bads:** an eleventh + tip with no − partner leaves the sum at 1. A tip skewed onto two axes breaks 9 of the 45 pair distances. (A first draft of the lone-tip test added 1 by hand and could not fail; it was replaced before commit with a real eleventh tip.)

## v0+43 (2026-12-02): eleven, at the physics level
**`m11.i13` (hand-written) [arithmetic LIT, Python agrees].**
- **Odd dimension 2n+1:** rotations pair 2n directions into n planes (± each) and leave 1 unpaired. For D = 11 the weights of the vector are ±e₁..±e₅ and 0. **ELEVENFOLD (v0+42) is exactly the weight diagram of the 11-dimensional vector representation of SO(11).** This explains the form ±n + 1, not why n = 5.
- **Why n = 5.** Minimal real spinor size (Lorentzian), D = 4..13: 4, 8, 8, 16, 16, 16, 16, **32**, 64, 128. With Q supercharges the massless helicity span is Q/8: 4 at Q = 32 (−2..+2), 8 at Q = 64. Taking the established premise that no interacting massless field has spin above 2 (taken as given, not derived here), Q ≤ 32, and **the largest dimension with a 32-component spinor is 11**. So 32 = 2⁵ forces five planes, and 11 = 2·5 + 1.
- **The spinor, built:** 32 corners (±½ per plane), summing to 0; 80 edges of the 5-cube. Every edge is one step along one of the ten tips, 16 per axis. The ±5 are the moves between supercharge states.
- **Counts that rhyme [AMBER, no mechanism]:** field strengths 4 and 11 − 4 = 7 (the 2-brane's dual is the 11 − 2 − 4 = 5-brane), 4 large + 7 curled = 11, and the cubit's 7 palms of 4 digits, 7 + 4 = 11.
- **Known-bads:** "ten dimensions need 32" → caught (minimal is 16); a twelve-dimensional spinor gives span 8 > 4 → caught.

## v0+44 (2026-12-02): galactic, who orbits whom
**Flags.** There is no Nibiru and no "Nibiru sun": no observation supports either. Our Sun has no known companion star. "Planet Nine" is a real hypothesis, but it would orbit our own Sun. A star cannot orbit a planet, and the Sun orbits the galaxy's whole mass, not Sgr A* alone (both computed below).

**`galactic.i13` (hand-written) [arithmetic LIT, Python agrees; the inputs are standard measured values, AMBER as inputs]:**
- **Mass inside the Sun's orbit** = v²R/G = **1.009 × 10¹¹ suns**. Sgr A* (4.3 million) is **43 per million** of it. Pulled by the black hole alone, the Sun would move at **1.5 km/s**, not 230.
- **One galactic lap ≈ 219 million years.**
- **The Sun's tidal radius** (where its pull beats the galaxy's tide) = **1.22 pc ≈ 252,000 AU**. Proxima at 1.30 pc lies outside it and is not bound to us. Any companion sun would have to sit closer than every known star.
- **Lighter orbits heavier:** the Sun–Earth balance point is 449 km from the Sun's centre (inside the Sun). Sun–Jupiter is 1.06 Sun radii out, and the Sun carries 0.095% of the relative motion.
- **The real chain outward:** Earth → Sun → galactic centre → Local Group (with Andromeda) → Laniakea's flow. **5 counted, 1 uncounted above** (what Laniakea moves toward). The count he reached for holds, without Nibiru.
- **Against the ±5 + 1 = 11 reading:** each orbit is a rotation in a plane with two senses, but all five orbital planes live in the same 3-D space. 3-D has room for **1** independent rotation plane (3 = 2·1 + 1), and 11-D has **5**. The galactic chain is five *nested* rotations, not five *independent* ones; the mapping to 11 dimensions is a rhyme [AMBER].
- **Known-bads:** a companion sun at 2 pc comes out unbound; a sun orbiting a planet fails the balance test.

## v0+45 (2026-12-02): the orbit chain as a toy model
**Correction of reading.** v0+44 read the galactic chain as a claim about the sky and argued physics against it. He meant a **toy model**: bodies in orbit as a way to collate the eleven, not reality. v0+44's physics stands as physics, but its DEAD stamp on his proposal is withdrawn; it judged a reading he did not make.

**As a model it works:** give each body its own plane. Five independent orbits need 2 × 5 = 10 dimensions, and the uncounted one is the axis that no orbit moves: 10 + 1 = 11. The accepted name for the largest set of independent rotations is the **maximal torus**: for 11 dimensions, five circles (T⁵).

**`orbit_model.i13` (hand-written) [LIT, Python agrees]:**
- 11 dimensions, 5 bodies, 1 uncounted axis.
- The turns of different bodies **commute** (0 faults): they are independent. The uncounted axis never moves.
- Rank (most independent turns): 5 in 11-D, 1 in 3-D. Known-bad: two bodies sharing an axis (nested in the same 3-D) do **not** commute, matching v0+38's J/K. A sixth body does not fit in 11-D.
- **When the whole system first returns** (body k turns every k ticks, so one lap = 4k ticks): **144 ticks**, by stepping. Turn counts at 144: 144, 72, 48, 36, 28, all multiples of 4.
- **Self-correction [caught by a second method]:** the lcm shortcut predicted 240. It wrongly required every body to sit on a lap boundary at the same tick. A body that finishes early waits at home until its next turn (body 5: 7 laps by tick 140, still home at 144). The shortcut is DEAD; the stepping run is the measurement.

## v0+46 (2026-12-02): five influences, five turns
**Flags:**
- **Influences:** physics has four fundamental interactions: gravity, electromagnetism, weak and strong. "Weak" and "strong" are two of them. "Medium" is read as electromagnetism, the one between them in strength. Fission and fusion are nuclear *processes*, not forces. Gravity is the one absent.
- **Angles:** 90°, 120°, 180°, 300°, 360° are turns of order 4, 3, 2, 6, 1, exactly the turns a lattice allows (the **crystallographic restriction**). His list is that whole set.

**`five_turns.i13` (hand-written) [LIT, Python agrees]:**
- **The search:** all 2 × 2 whole-number matrices with entries −2..2 and determinant 1. Orders found (≤ 12): 1 ×1, 2 ×1, 3 ×4, 4 ×10, 6 ×4. Orders 5, 7, 8 and 9–12: **0**. (Order 4 found ten times shows the search detects orders when they exist.)
- **The reason at the ground:** a lattice turn is a whole-number matrix, so its trace 2 cos θ is a whole number in −2..2. θ ∈ {180, 120, 90, 60, 0}. A five-fold turn would need 2 cos 72° ≈ 0.618.
- **His five, each as a whole-number turn in its own lattice** (square for 90, hexagonal for 120 and 300): orders 4, 3, 2, 6, 1. Traces 0, −1, −2, 1, 2, **each possible trace used exactly once**.
- **Five bodies, one turn each per tick:** all home together at **tick 12** (the lcm of 4, 3, 2, 6, 1, checked here by stepping, not assumed).
- **His pairing** weak→90, medium→120, strong→180, fission→300, fusion→360 is kept as stated: a model's assignment, not derived [AMBER].

## v0+47 (2026-12-02): the five turns on the folding cube
**`cube_turns.i13` (hand-written) [LIT, numpy agrees].** Search: every 3 × 3 matrix with entries −1..1 whose rows are unit length and at right angles.
- **48 symmetries:** 24 turns (det +1) and 24 turn-plus-mirrors (det −1).
- **Turn orders:** 1 ×1, 2 ×9, 3 ×8, 4 ×6, **6 ×0**; no 5, 7 or 8. Turn-plus-mirror orders: 2 ×10, 4 ×6, 6 ×8.
- **His five on the cube:** 90° (order 4), 120° (order 3, about the body diagonals), 180° and 360° are present as true turns. **300° (six-fold) is absent as a turn**; it exists only fused with a mirror (8 such). The flat crystal allows all five; the folding cube keeps four cleanly.
- **The sealed −252 fold:** only the identity carries it onto itself, up to sliding round the torus. So it has **48 × 512 = 24,576 same-score copies** on the L = 8 torus. A future archivist can file a canonical form and spot duplicates.
- **Known-bad (Python side):** an 8-bead straight ring along x registers 8 self-symmetries, so the detector makes noise when symmetry is there.

## v0+48 (2026-12-02): a family name for every fold
**`canon.i13` (hand-written) + `canon.sh`:** of a fold's 48 × 512 twins (cube symmetries × slides round the L = 8 torus), take the **smallest**, read bead by bead after pinning bead 0 at (0,0,0), and fingerprint it (two keys). The 48 symmetries are found by search inside the file.
- **Caught on the way:** arrays travel by value in the house language. A first draft filled the symmetry table in a copy, left it all zeros, and ran past the 8M-step budget. Fixed by handing the table back through every return; the run now takes 0.46M steps.

**Results [LIT, Python agrees on every key]:**
- **Twins share a key (the known-bad):** the −252 fold, and the same fold turned 90° about z and slid by (3, 5, 1), both give KEY 1979712 / 1108222372.
- **All six sealed records are different families:** −241, −243, −245, −246, −247, −252 each have a distinct key and 1 self-symmetry. No twin has been filed twice so far.
- **The symmetric ring is now checked in I-13:** an 8-bead straight ring gives 8 self-symmetries (v0+47 checked this only in Python).

Next: the archivist refuses a filing whose family key is already on the ledger.

## v0+49 (2026-12-02): the family check at the door, and the names of every run
**`legs_v0p5.sh`:** before staging, the new fold is named by `canon.sh`. A name already in `archive/torus/families.txt` is **REFUSED as a twin** (exit 3, nothing staged); a filed fold appends its name. The ledger was seeded with the six sealed records. Honest scope: while only strict gains file, a twin of a filed record cannot be a gain, so this guards against tampering and future rule changes (filing ties, say), not against an ordinary run.

**Proven in a scratch copy [LIT]:**
- **Known-bad:** the −252 fold turned ¼ about z and slid (3, 5, 1), offered as a gain over −247 with the full ledger. All three judges pass it (it is a legal −252 fold), but the door says *REFUSED: TWIN of −252*. Nothing is staged; the log is byte-unchanged; the ledger stays at 6 families.
- **Control:** the same fold with the ledger rolled back to before −252 files as a new family. The staged confluence check gives 1, it is sealed as line 6, and its name is appended.

**Every run's fold, named** (`archive/torus/names_of_runs.txt`): 20 folds → **13 families**.
- The 8 fresh starts (v0+38) are 8 different families.
- The four kicked runs (v0+40) all name as −252 itself. Each leg's "best" was its unkicked start, now confirmed by name.
- The continuations from the two fresh −245 folds (v0+39) returned **the same fold they started from**, not new folds at −245: b161 and b162 are a153's family, b163 and b164 are a154's. "Stuck at −245" was literally no movement.
- Apart from the kicks, no run's fold is a twin of a sealed record.

## v0+50 (2026-12-02): what a search actually does
**Runner v0+8:**
- **`moved`:** the output JSON says whether the best fold differs from the start, and stderr prints "NO MOVEMENT" when the best is the start, bead for bead. Checked: from −252 for 5 s, moved false; fresh, moved true.
- **`--snap k dir`:** thread 0 writes its current fold k times through the leg.
- **`--thi x`:** the hottest temperature of each cycle (default 1.6).

**Snapshots, 60 s, 20 each, every one named [LIT]:**
- **From −252 at the default 1.6:** the first snapshot is already −126, with 0 of 300 beads in their starting cells. Energy climbs and crashes four times, once per cycle. 20 snapshots = **20 families**, min −238.
- **Fresh at 1.6:** 20 snapshots = 20 families, min −238. **Indistinguishable.**

**The finding: the default schedule melts the record.** Every "continuation" since v0+30 was a fresh start that remembered nothing. Tombstone: `graveyard_hot_continuation.md`. This explains v0+49 (continuations returned their own start) and v0+40 (kicks never came home).

**Cold continuation (30 s from −252):**

| --thi | energies seen | beads still in their start cell |
|---|---|---|
| 0.8 | −164..−228 | 0–2 |
| 0.5 | −217..−234 | 3–34 |
| 0.3 | −244..−251 | 181–249 |
| 0.2 | −250..−252 | 274–282 |

At 0.2–0.3 a leg finally explores *around* the record. No deeper fold in these 30 s legs, so whether it helps is not yet shown [AMBER]. **The first real test of "patience from the record" is now possible.**

## v0+51 (2026-12-02): the first real patience test: −254
`legs_v0p5.sh`, EXTRA "--quad --bigloops --thi 0.25" (a cool run that keeps the record; v0+50), 4 seeds × 120 s, stop after two empty rounds.

| round | start | seeds | legs | result |
|---|---|---|---|---|
| 1 | −252 | 221–224 | −254 −252 −252 −252 | **−254**, sealed line 7, PUB 193888414 |
| 2 | −254 | 231–234 | −254 ×4 | empty |
| 3 | −254 | 241–244 | −254 ×4 | empty, stop |

**−254: the first live filing through every gate [LIT].**
- Patricia and the second referee both −254, verdict 1; Python −254; the one-point-too-high claim −255 refused.
- **Family door:** new family 1692570 / 1751515632, now in `families.txt` (7 families).
- **Staged confluence:** 1 (claim = sealed = −254), then sealed as line 7, with the audit of 7 lines clean.
- Skin: loose P 61, empty 41, unfloored 102.

**Gap 301 − 254 = 47.**

**Reading [AMBER, one hit]:** the hot "continuations" from −252 found nothing in 20 legs (v0+37 to v0+40). Those were fresh starts in disguise. The first round of cool continuations found −254. One hit in 12 cool legs is thin evidence, but it is the first gain ever made *from* a record rather than beside it.

## v0+52 (2026-12-02): which gentle setting? None, so far
Same seeds 251–254, 4 × 120 s from −254, through `legs_v0p5.sh`:

| setting | legs | result |
|---|---|---|
| heat 0.3 (constant) | −254 ×4 | empty |
| heat 0.2 (constant) | −254 ×4 | empty |
| breathing 0.4 → 0.2 (runner v0+9 `--tlo`) | −254 ×4 | empty |

With v0+51's rounds 2–3 at 0.25, **0 of 20 gentle legs went past −254**. Over all gentle legs: **1 gain in 24** (the −254 itself). No setting stands out on this sample [AMBER]; the −254 valley resists gentle search as −252 resisted hot search. Gap stays 47. The ceiling under that gap, whether 301 is near the truth, is now the biggest unknown.

Runner v0+9: `--tlo x` sets the coolest temperature of each cycle (default 0.28).

## v0+53 (2026-12-02): how loose is the ceiling? Measured where the truth is known
**`exact_bb.py`** (data side; I-13 cannot fit a search this wide): exact best fold on the L = 8 torus by branch and bound. Bound: contacts so far + 4 per unplaced sticky bead (5 for the last). Ceilings from the I-13 torus bounder (v0+2 shape ceiling).

**12 chains, 10–14 beads [LIT for these chains]** (`archive/torus/gauge_trend_10_14.txt`): the ceiling overshoots the true best by

| beads | overshoot by chain |
|---|---|
| 10 | 1, 1, 1, 2 |
| 12 | 2, 1, 1, 1 |
| 14 | 2, 1, 1, **5** |

The 5 is a 14-bead chain with 8 sticky beads: true best 6, ceiling 11. With true bests of only 3–6, that is 20–80% relative overshoot. Every ceiling is sound (≥ the truth), as v0+14 found at 10–11 beads.

**The cost wall [LIT]:** the search tree grows about **63× per 2 beads** (seed 7: 223,582 nodes at 12 beads, 0.2 s; 14,036,532 at 14, 13.3 s). 16 beads did not finish in 300 s. With this bound, exact truth stops near 15 beads.

**What it does not say [AMBER]:** whether 301 is tight for 300 beads. Small-chain overshoot (absolute 1–5) cannot be scaled honestly to 300. The 49 → 47 gap remains split unknowably between real room and ceiling slack. The way forward is a sharper bound (a parity-and-faces bound per partial fold for the solver, and a tighter 300-bead ceiling), not more runs.

## v0+54 (2026-12-03): a faster exact search, and the ceiling's slack at 16 beads
**`exact/` (hp-exact, Rust, data side)** + **`exact_down.sh`**.
- **Validated:** reproduces all 12 exact answers of v0+53 (10–14 beads): 12/12 MATCH.
- **Two pruning ideas measured, neither helped [LIT]:**
  - *Checkerboard bound*, min(UE + PE, UO + PO, UE + UO): node counts identical to the plain bound on all 12 chains. The placed beads' free faces are too generous for it ever to bind.
  - *Stepping down from the I-13 ceiling* ("is there a fold with ≥ T?"): no real saving, because proving "nothing reaches truth + 1" still searches nearly the whole tree.
- The weakness is the cap of 4 new contacts per unplaced sticky bead. What helped is raw speed (Rust).

**16 beads, 4 chains** (`archive/torus/gauge_trend_16.txt`):

| chain | ceiling | exact | overshoot | time |
|---|---|---|---|---|
| 1 | 8 | 6 | 2 | 4.6 s |
| 2 | 11 | 6 | 5 | 43.5 s |
| 3 | 12 | — | timed out at 240 s | — |
| 4 | 13 | 9 | 4 | 12.9 s |

- **Overshoot by length:** 10 beads 1, 1, 1, 2 · 12 beads 2, 1, 1, 1 · 14 beads 2, 1, 1, 5 · 16 beads 2, 5, 4.
- **The ceiling's slack grows with length and is largest on sticky-heavy chains [LIT for these chains].** Whether it keeps growing toward 300 beads is a trend from 15 points [AMBER]. If it does, much of the 47 gap is ceiling, not room. That would make −254 closer to the true best than the gap suggests.

## v0+55 (2026-12-03): colours, and 42
**His brace:** {{ brace [[ box (( toroid \gap/ || )) ]] }}, and {{ r8, b8, g8 = 24 + 8 QCD = 32 ±5 directions = 42 }}. Bands: [0, 17.5) Mandelbrot pinned to 0 · [17.5, 33.5) Julia pinned to 0 · [33.5, 42] the junction (\|//|\ linear to parallel).

**Flags:**
- "!" is the factorial sign; read that way the sum is 120,978, so it is read as emphasis.
- "QCD" is quantum chromodynamics.
- "Juliet" is the Julia set.
- "Josophene junction" is the Josephson junction.
- A superconducting ring interrupted by a junction is a **SQUID**, so ((toroid \gap/ ||)) names a real device.
- Colour already lives in the firm (qcd_pairs, quincunx; every worker colour-neutral), but not yet in the chain: beads are only sticky or plain.

**`colors42.i13` (hand-written) [LIT, Python agrees]:**
- **The count:** 3 colours × 8 workers = 24. Gluons **derived**: 3 × 3 = 9 colour–anticolour pairings minus 1 fully neutral mix = 8 (= 3 × 3 traceless hermitian matrices: 2 diagonal + 3 pairs × 2). 24 + 8 = 32; + 10 tips = **42**. The bands' widths 17.5 + 16 + 8.5 tile 42 exactly.
- **Mandelbrot, pinned (z starts at 0):** c = 0, −1, −2, 0.25 and i stay bounded; c = 0.5 and 1 escape.
- **Julia, pinned (c = 0):** bounded exactly inside the unit circle. 0.5, 0.99, 1 and i stay; 1.01 escapes; (0.7, 0.7) at radius 0.99 stays; (0.71, 0.71) at radius 1.004 escapes.
- **The junction:** current = Ic sin(phase step). At 0, no current; at a quarter turn, full current; at a half turn, none.
- **Rhyme [AMBER]:** the 32 here equals the 32 states of an 11-D spinor (m11.i13). Same number, no shown link.
- **Known-bads:** the factorial reading gives 120,978 ≠ 42; counting all 9 pairings as gluons gives 43.

## v0+56 (2026-12-03): 24-bit colour, done properly
**Correction of v0+55.** "r8!, b8!, g8!" means **8 bits per channel** (his meaning: how many colours r, g, b can make), not emphasis. The accepted term is *bit depth*. The count is a power of two, not a factorial: 2⁸ = 256 levels per channel, 256³ = 2²⁴ = **16,777,216** colours (24-bit "true colour"); 8! = 40,320 counts orderings. v0+55's 24 + 8 = 32 is the real **32-bit colour**: the extra 8 bits are the **alpha** (transparency) channel, which is what shadows and layers are made of.

**Terms:** shade (toward black), tint (toward white), tone (toward grey). "Tempo" is read as tone/tint. "Temperature" is two things: warm/cool hue (a painter's convention, done here) and Kelvin blackbody colour (needs measured colour-matching tables; next).

**`color24.i13` (hand-written) [LIT, Python's colorsys agrees]:**
- **Counts:** 256 levels; 16,777,216 colours; 4,294,967,296 with alpha; 2²⁴ check 1.
- **The hue wheel:** red 0, yellow 60, green 120, cyan 180, blue 240, magenta 300.
- **His turns as hue turns:** shifting the channels (r, g, b) → (b, r, g) is exactly a **120°** turn; the complement (255 − each) is exactly **180°**. 0 faults over four colours. R, G and B sit at the order-3 turn of v0+46.
- **Shade, tint and tone keep the hue** (all 1). A red → blue gradient's middle stop is hue 300 (magenta).
- **A shadow is a shade:** black laid over a colour at alpha a equals mixing that colour toward black by a (three alphas checked).
- **Warm/cool (convention [AMBER]):** red and yellow warm; green and blue cool.
- **Known-bads:** swapping two channels is not a 120° turn (0); a red overlay is not a shade (0).

## v0+57 (2026-12-03): the necklace in colour
**The rule (Claude's derivation of "folding with added colour"):** each sticky bead carries a colour charge R, G or B (seeded: `colourhelp.py`, seed 42 → 56 R, 44 G, 52 B; 148 plain). **A contact counts only between unlike colours.** Colour "wants to be neutral", the QCD idea of v0+55 written as a folding rule.

**Runner v0+10 `--colors`:** one letter per bead, R/G/B/P. Both the full count and the running count apply the unlike-colour rule; the running-total self-checks hold.

**`colour_referee.i13` (hand-written) + `colour_judge.sh`:** checks every cell used once and every bond one step with wrap. Counts plain contacts, the colour score, like-colour contacts, and the split by pair (RG, GB, BR). 138k steps. **Known-bad:** a bead moved into another's cell → collisions 1, broken bonds 2, LEGAL 0.

**Results (judged by I-13; Python agrees):**

| fold | plain contacts | colour score | like-colour | RG / GB / BR |
|---|---|---|---|---|
| sealed −254, recoloured | 254 | 164 | 90 (35%) | 48 / 55 / 61 |
| coloured fresh, seed 304, 60 s | 228 | **216** | 12 (5%) | 66 / 64 / 86 |
| coloured gentle from −254, seed 312 | 225 | 215 | 10 | 74 / 59 / 82 |

- **Fresh coloured runs (60 s):** −214, −210, −211, −216. **Gentle from the −254 fold:** −211, −215, −210, −205.
- **The trade [LIT]:** the colour-sorted fold gives up 26 plain contacts to cut like-colour contacts from 90 to 12. The −254 fold is colour-blind: 164 is close to the two-thirds a random colouring would give (169).
- **Not sealed [AMBER]:** the archivist and seal pipeline score plain contacts. The coloured best is judged by I-13 but has no ledger of its own yet. Files: `archive/torus/colour/`.

## v0+58 (2026-12-03): the pinwheel deals the colours
**Primer:** his 366 pinwheel (read from his own write-up, H378): `{{ 1–122, +, quantum infrared, hydrogen [[ 122–244, ±, quantum chrome, oxygen (( 244–366, −, quantum ultraviolet, nitrogen )) ]] }}`, turning through 2³ = 8 colour layers.

**The deal (Claude's derivation [AMBER]):** the wheel turns 8 times down the 300-bead chain. Bead *i* lands on day `floor(i·8·366/300) mod 366 + 1` and takes that day's band: infrared → R, chrome → G, ultraviolet → B. Plain beads stay P. The folding rule is unchanged from v0+57: a contact counts only between unlike colours.

**Flags:** "plank" → **Planck** (the Planck length, 1.616255 × 10⁻³⁵ m, a measured constant supplied as input). "From 0" has no place on a log scale, since a wavelength of 0 is undefined. Read as **10⁰ = 1 metre** [AMBER]. That gives a ruler 34.7915 decades long, 0.116 decades per bead.

**`pinwheel_colours.i13` (hand-written) + `pinwheel_judge.sh` [LIT]:**

| quantity | value |
|---|---|
| beads per band | 100 / 100 / 100 |
| sticky beads per band (IR / chrome / UV) | 47 / 51 / 54 (the seed-42 dice gave 56 / 44 / 52) |
| colour blocks along the chain | 24 = 8 turns × 3 bands |
| known-bad: 7 turns | 21 blocks |
| known-bad: nf = 10 | bands of 101 days (his own KB-1) |
| checksum Σ (i+1)·charge | 49757: I-13 and the hands' letter string agree |
| known-bad: one letter changed | DISAGREES (49758) |

**The ruler:** physical infrared (1 mm–700 nm) falls on beads 26–52, visible light (700–400 nm) on beads 53–54, ultraviolet (400–10 nm) on beads 55–68. On a 366-day wheel the visible band would be **2.56 days, not 122**. **DEAD as a spectrum:** equal thirds do not match the real bands. The wheel is kept as a fair dealer, which is the job it was given here.

**Runs (60 s each; judged by I-13, Python agrees on p401):**

| fold | plain | score under the pinwheel | like-colour | score under the seed-42 dice |
|---|---|---|---|---|
| pinwheel fresh, seed 401 | 222 | **210** | 12 | 145 |
| pinwheel gentle from −254, seed 411 (thi 0.25) | 220 | 202 | 18 | 143 |
| sealed −254 | 254 | 160 | 94 | 164 |
| dice best 216 (v0+57) | 228 | 156 | 72 | **216** |

- Fresh seeds 402 and 403 each scored 207.
- **Finding [LIT]:** each colour champion is tailored to its own deal. On the other colouring it scores near chance: 145 vs 222 · ⅔ ≈ 148, and 156 vs 228 · ⅔ = 152.
- The pinwheel keeps 94.6% of its plain contacts; the dice kept 94.7%. Fairer balance did not change how hard the problem is [AMBER, one run each].
- **Known-bad:** a bead moved into another's cell → collisions 1, broken bonds 2, LEGAL 0.
- **Waste:** one stray 60-second run on the default 731 chain (`--help` read as seconds). The output was moved out of the repo, not committed.
- Files: `archive/torus/pinwheel/` (colours.txt, p401–403, q411).

## v0+59 (2026-12-03): the walk that repeats
**Flags:**
- "torrodial" → toroidal.
- "diodic" read as one-way, like a diode (in maths: an irreversible map).
- "walk mandel from 0 to the right … repeat": on the real axis the set is [−2, ¼]. Walking right you exit at ¼. The repeating is on the left. **DEAD as stated; LIT mirrored.**

**`mandel_walk.i13` (hand-written), 2.6M steps:** iterates z ← z² + c from 0. It reports the step at which the orbit escapes (negative), or the smallest cycle length p ≤ 64 with |z_(k+p) − z_k| < 1e-9 after 3000 steps of burn-in.

| c | 0.1 | 0.2 | 0.25 | 0.26 | 0.3 | 0.5 | 1 |
|---|---|---|---|---|---|---|---|
| result | 1 | 1 | none | esc 30 | esc 12 | esc 5 | esc 3 |

| c | −0.5 | −1 | −1.3 | −1.38 | −1.395 | −1.45 | −1.75 | −1.76 | −1.9 | −2.1 |
|---|---|---|---|---|---|---|---|---|---|---|
| result | 1 | 2 | 4 | 8 | 16 | none | none | 3 | none | esc 1 |

- Python agrees on all 17 points. **LIT**
- **Edges [AMBER, a limit of the instrument]:** c = ¼ and c = −1.75 are where a cycle is born; it closes too slowly for 3000 steps. "None" there is not chaos.
- c = −2: 0 → −2 → 2 → 2 … the orbit lands on a fixed point after 2 steps, but 0 is not on the cycle.
- **Known-bad:** at c = −1 the cycle-of-3 test must fail; it does (0).

**The cyclic ruler [LIT]:** a log ruler's fractional part repeats every decade, so 1 m to Planck is a coil of 34 full turns + 0.7915, at 8.59 beads per turn. Visible light sits from 0.602 to 0.845 of a turn, an arc of 0.243.

## v0+60 (2026-12-03): the three gates of the set
**His claim:** "no matter where you walk, to be in bounds you are always somewhere on a mandel." **LIT by definition.** The set is exactly the c whose walk from 0 stays bounded. The content is in proving it over a finite walk.

**`mandel_gates.i13` (hand-written), 2.5M steps:** a 21 × 21 grid (re −2 .. ½, im −1.25 .. 1.25, step ⅛), 500 steps per point, four verdicts:
- **VIOLATED (NO):** |z| > 2. Certain after a finite walk. From first principles: if |z| > 2 and |z| ≥ |c|, then |z² + c| ≥ |z|(|z| − 1) > |z|, so the distance keeps growing.
- **HOLD (YES):** in bounds and a cycle p ≤ 16 closes to 1e-9. The repeat is the witness.
- **UNDECIDABLE:** in bounds, no cycle. "Not out yet" is not "in": chaos, slow edges and late leavers all land here.
- **CONTRADICTION:** escaped and cycled. Must never fire.

| HOLD | VIOLATED | UNDECIDABLE | CONTRADICTION | cycles 1 / 2 / 3 / 4 / 5+ |
|---|---|---|---|---|
| 81 | 334 | 26 | 0 | 64 / 11 / 2 / 0 / 4 |

- Python and the ad's in-browser recomputation agree on every count. **LIT**
- **Known-bads:** gate(escaped, cycled) → CONTRADICTION (4); gate(neither) → UNDECIDABLE (3), not folded into yes or no.
- **The asymmetry [LIT]:** a finite walk can certify NO and can witness YES only by a repeat. Everything else waits at the third gate. This is the same four-way split as the TRIAD's HOLD / VIOLATED / UNDECIDABLE / CONTRADICTION.

## v0+61 (2026-12-03): the junction
**Flags:** "Josephne" / "josophene" → **Josephson junction** (two superconductors across a thin barrier; the current depends only on the phase difference). "juliet" → **Julia set**: c fixed, a walk from every z. The Mandelbrot set is the parameter plane: one walk per c, always from 0.

**Reading of `{{ mandel /``-Josephne____ juliet }}` [AMBER]:** two planes joined across a barrier. The wire is z = 0. From first principles, z ↦ z² + c has slope 2z, which vanishes only at z = 0. That fold point is the one point the Mandelbrot side follows. The `/``-____` shape is read as a barrier profile, rising on the Mandelbrot side and falling to ground on the Julia side, not computed.

**`junction_long.i13` (hand-written):** the 26 undecided points of v0+60 (listed by the hands in `archive/mandel/undecided_26.txt`; I-13 re-checks each is still undecided at 500 steps) walk on to 20,000 steps in 2,000-step chunks, with the cycle cap raised to 64. Run in 9 batches of ≤ 3 points, 23M steps; two whole-list runs hit the 8M cap first.

| now HOLD | now VIOLATED | still UNDECIDABLE | CONTRADICTION | MISLISTED |
|---|---|---|---|---|
| 17 (cycles: 1 ×10, 6 ×2, 7 ×2, 17 ×2, 3 ×1) | 0 | 9 | 0 | 0 |

- Python agrees: 17 / 0 / 9. **LIT**
- **Known-bad:** c = 1 slipped into the list is caught as MISLISTED (1).
- **No "not yet" became NO [LIT on this grid]:** every resolution was YES.
- **The nine:** −¾ (1 → 2 split), −1¼ (2 → 4 split) and ¼ (cusp) are birth points. There the orbit creeps toward a cycle it never closes, so more steps will not decide them [AMBER]. −1.5 and −1.875 are on the chaotic real segment. ¼ ± ½i and −1 ± ¼i hug the edge.

## v0+62 (2026-12-03): the creep meter
**The question:** are the 9 still-undecided points of v0+61 closing in on a cycle? For p in {1, 2, 4, 8}, the gap is g_p(n) = |z_(n+p) − z_n|. Take the p with the smallest gap at n = 16,000. RATIO = g_p(16000) / g_p(1000): CREEPING if < ½, STALLED otherwise. The exponent is −log₁₆ RATIO (gap ~ n^−exponent).

**`creep_meter.i13` (v0) + `creep_meter_v0p1.i13` (hand-written); Python agrees to every printed digit:**

| c | best p | ratio | exponent | verdict | multiplier m |
|---|---|---|---|---|---|
| ¼ | 1 | 0.00397 | 1.99 | CREEPING | 2z* = 1 (cusp) |
| −¾ | 2 | 0.0156 | 1.50 | CREEPING | 2z* = −1 (half turn) |
| −1¼ | 4 | 0.0157 | 1.50 | CREEPING | 4(c+1) = −1 (half turn) |
| ¼ ± ½i | 4 | 0.0309 | 1.25 | CREEPING | 2z* = ±i (quarter turn), z* = ±½i |
| −1 ± ¼i | 8 | 0.0287 | 1.28 | CREEPING (v0+1; v0 said STALLED at 0.505) | 4(c+1) = ±i (quarter turn) |
| −1.5 | 4 | 3.33 | −0.43 | STALLED | (chaotic segment) |
| −1.875 | 2 | 0.998 | 0.00 | STALLED | (chaotic segment) |

- **Seven of the nine are exact birth points [LIT]:** |m| = 1, checked in I-13 from first principles. The fixed point has m = 2z*. The 2-cycle has m = 4ab = 4(c + 1), because ab = c + 1. The 1/8 grid lands on them exactly.
- **Rule [AMBER, fits 4 points, not derived]:** for a 1/q turn the exponent is 1 + 1/q (2, 1.5, 1.25).
- **Known-bad:** a walker already on its cycle (c = −1) reads gap exactly 0 at step 1,000, so the meter must not form 0/0.
- **DEAD:** v0's lengths {1, 2, 4} missed the two quarter-turn points on the 2-bulb (tombstone: `graveyard_creep_v0.md`).
- **Cost:** 6M steps in 5 batches.

## v0+63 (2026-12-03): the creep rule, called in advance
**Derivation.** At a cycle being born with multiplier m = e^(2πi/q), shift to the point being approached (z = z* + w). If the q-fold map is w ↦ w + a·w^(q+1) + …, with every lower power cancelled, then w ~ n^(−1/q) and the gap a·w^(q+1) ~ n^(−(1 + 1/q)).
- **Checked [LIT]:** c = ¼ gives f(w) = w + w² (I-13 coefficient 1.000). c = −¾ gives f²(w) = w − 2w³ + w⁴: the w² term cancels (I-13 reads 0.002 at w = 0.001; w³ coefficient −1.999).
- **Every q [AMBER]:** the cancellation is shown algebraically for q = 1, 2 only; q = 3, 4, 5 are measured.

**`creep_rule.i13` (hand-written), blind points:** on the main cardioid, z* = m/2 and c = z* − z*², with √3 and √5 by Newton's method in I-13. Python agrees.

| turn | c | gap ratio (pred) | exponent (pred) | distance ratio (pred) |
|---|---|---|---|---|
| ⅓ | −0.125 + 0.6495i | 0.0264 (0.0248) | 1.311 (1.333) | 0.407 (0.397) |
| ⅕ | 0.3568 + 0.3286i | 0.0344 (0.0359) | 1.215 (1.200) | 0.560 (0.574) |

- **Result [LIT]:** both predictions were written down before the walk. Exponents land within 2%; distances within 3%.
- **Residual [AMBER]:** the remaining error is finite n (16,000 steps), with slower corrections not modelled.
- **Known-bad:** the ⅓-turn point measured at the wrong length p = 1 shrinks at the distance's rate (0.408), not the gap's (0.025). The meter tells lengths apart.
- 1.5M steps.

## v0+64 (2026-12-03): why every turn cancels
**Proof (first principles).** At a fixed point with turn m, one step is f(w) = m·w + w². A near-identity change of coordinates removes the w^k term unless m^(k−1) = 1. For a primitive 1/q turn that happens only when q divides k − 1. So w², …, w^q can all be removed, and the step becomes u ↦ m·u·(1 + β·u^q + …).

Going round q times, mᑫ = 1 and u^q is unchanged by the turn to leading order, so fᑫ(u) = u + qβ·u^(q+1) + …. The lowest term of fᑫ − id is unchanged by a near-identity coordinate change. That holds for every q, provided β ≠ 0.

**`creep_proof.i13` (hand-written), 79k steps:** composes f q times as a complex power series to degree 7 and reads fᑫ(w) − w. Python agrees.

| q | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| largest coefficient, degrees 1..q | 0 | 0 | 3e−16 | 0 | 1e−14 | 2e−14 |
| degree q+1 coefficient | 1 | −2 | 4.5 + 0.866i | −10 − 6i | 16.91 + 27.98i | 6 − 100.46i |

- **Cancellation for every q [LIT, proof].**
- **β ≠ 0 [LIT through q = 6; AMBER beyond].**
- **Known-bad:** composing 4 times with a 1/5 turn does not cancel (lower coefficients up to 6.98).
- **Not yet expanded [AMBER]:** the bulb cycles (−1¼, −1 ± ¼i) need the same series on the cycle's return map. The argument is identical; the expansion has not been run.

## v0+65 (2026-12-03): three bodies, one way home
**His notation:** `{{ body ; x,y:z }}^{{n}}^{{n}}`, with x8, y8 : `z{v}`, and z = the starting vector `{{ x,y || x,y }}`.

**Reading [AMBER]:**
- x, y: 8 bits of cell plus 6 bits below the cell, on a plane that wraps (a torus, L = 16384).
- z: each body's starting vector, tail ‖ head. Velocity = head − tail, the same role as z₀ in z² + c.
- n × n: 3 bodies × their slots.

**Flags:**
- "the three body problem" is the accepted name (three masses under mutual gravity; no general closed form; chaotic).
- With z given to the start, the motion is flat, and flat-plane gravity falls off as 1/r. Pull: k = trunc(G·d / (r² + ε)), G = 10⁵, ε = 2.5 × 10⁵.

**`three_body.i13` (hand-written), whole numbers only.** Each step is KICK (v += pull at x), then DRIFT (x += v, wrapped). To undo a step: x −= v, then v −= pull at that x.

| check | result |
|---|---|
| 500 forward, 500 back | return error **0** [LIT] |
| total momentum, start / end | 0, 0 / 0, 0, exactly [LIT] |
| known-bad: undo in the wrong order | 32,362 off [LIT] |
| 1-unit nudge of body 0's head: gap at steps 8 / 32 / 64 / 128 | 8 / 410 / 6,556 / 21,732 [LIT] |
| doubling time (steps 8 → 64) | ≈ 5.8 steps [LIT] |

- Python agrees on every number (also 2,000 forward / back: return error 0).
- **Fixed before commit [DEAD → tombstone in the README only]:** at exactly half-way round (d = 8192), both directions are equally short, so each body saw the other ahead of it. Momentum drifted 0 → 22 in Python. Rule: at half-way the two pulls cancel, so that axis contributes 0 (`lean`).
- **Repeat [LIT, by counting]:** the step is a bijection on a finite set (positions mod L; velocities bounded in practice). So the orbit must return exactly to its start, with no transient. The period is not measured: the state space is about 2^84 at these sizes.
- **Cost:** 8.4M steps; one run lost to the 8M cap (2,000 steps cut to 500).

## v0+66 (2026-12-03): four numbers, one bridge
**His line:** three bodies, one Mandelbrot set, one Julia ("juliet") set: 2 implicit, 1 explicit, + 1 Josephson bridge `{{ z = x{},y{},x{},y{} }}`.

**Reading [AMBER]:** z is four numbers, which makes two complex numbers (c, z₀). The z² + c family lives in that 4-number space.
- **Implicit:** the Mandelbrot set is the slice z₀ = 0. A Julia set is the slice with c fixed.
- **Explicit:** the full z.
- **Bridge:** the point z₀ = 0, which lies in both slices (the junction of v0+61).
- Each body's starting vector tail ‖ head is the same four numbers.

**`bridge4.i13` (hand-written):** for each c it gives the Mandelbrot verdict (z₀ = 0, 500 steps) and counts the pieces of the Julia slice. The slice is a 25 × 25 grid on [−1.6, 1.6]², 100 steps. Pieces are counted with the Euler characteristic χ = (Q1 − Q3 − 2·QD)/4 over 2 × 2 windows (8-neighbour pieces minus holes), in one sweep with no flood fill.

| c | 0 | −0.5 | −1 | −0.12+0.75i | 0.35+0.35i | 0.28+0.01i | −0.75+0.15i | 0.3 |
|---|---|---|---|---|---|---|---|---|
| Mandelbrot | in | in | in | in | in | out | out | out |
| Julia χ (filled px) | 1 (177) | 1 (149) | 1 (75) | 1 (71) | 1 (95) | 10 (62) | 4 (4) | 0 (0) |

- **In ⇔ one piece: 8 of 8 [LIT].** Python agrees exactly once it counts the same number of steps.
- **Known-bad:** a picture with two separate blobs counts χ = 2.
- **Outside counts depend on walk length [AMBER]:** the scout, one step shorter, got 8 and 6. The dust thins as the walk lengthens; the inside piece does not move.
- **Grid limit [AMBER]:** at 41 × 41 the rabbit (−0.12 + 0.75i) splits at its pinch points (χ = 3).
- **Three bodies as (c, z₀) [AMBER, scaling is mine: x/4096 − 2]:** all three starting vectors land outside, escaping in 3, 2 and 9 steps. Body 2 sits near the top of the set.
- **Cost:** 5.2M steps. I-13 arrays do not grow, so the blank picture is supplied in the header.

## v0+67 (2026-12-03): the bridge says yes
**`bridge_grid.i13` (hand-written):** the test from `bridge4.i13`, run over all 441 points of the `mandel_gates.i13` grid. "In" means the walk from 0 stays for 500 steps. Settings: a 13 × 13 Julia picture on [−1.6, 1.6]², 40 steps. Seven batches of 3 rows, 36M steps in all.

| in & one piece | in & not one | **out & one piece** | out & not one |
|---|---|---|---|
| 102 | 5 | **0** | 334 |

- Python agrees exactly, with the same distance test (x² + y² > 4). An earlier scout that used |z|² differed at c = −2. **LIT**
- **One-sided [LIT on this grid]:** no outside point gave a one-piece slice. The 5 misses are all inside points with slices too thin for the grid: −1 ± 0.125i, −0.125 ± 0.875i, and −2. At −2 the walk is 0 → −2 → 2 → 2 (|z|² = 4 exactly) and the slice is the segment [−2, 2], which the grid cuts.
- **The bridge as a YES witness [AMBER; Python only, its grid totals match I-13 exactly]:** 24 of the 26 points undecided in v0+60 have a one-piece slice. The 2 that don't are −0.125 ± 0.875i, the thinnest slices; v0+61 found them cycling with period 6. A one-piece slice is a witness, not a proof.
- **Grid scouting (Python):**

| picture | steps | agree | note |
|---|---|---|---|
| 9 × 9 | 20 | 429 | coarse: glues real dust |
| 11 × 11 | 30 | 435 | |
| 13 × 13 | 40 | 437 | best |
| 25 × 25 | 100 | 424 | fine pixels lose thin threads |

- **DEAD:** "finer grid, fewer misses".
- **DEAD:** last turn's "2–3 calls" estimate. At the 25 × 25 settings this run would have cost about 280M steps.
- **Standing note:** his misspellings are watermarks; they are no longer flagged.

## v0+68 (2026-12-03): thin threads, and the necklace coloured by gate
### Part 1: a finer picture only where the slice is thin
A thin slice has no width, so no pixel centre lands on it at any grid size (v0+67: 25 × 25 did worse). **`julia_thick.i13` (hand-written):** walk each pixel with its slope z′ ← 2z·z′. If it escapes (r² > 10⁶), the slice is about D = r·ln r / (2|z′|) away. The pixel touches the slice if it stays bounded or if D < h, where h = R/(NG − 1). The test is compared squared, so no square root is needed. ln is built in I-13: halve to [1, 2), then the series 2(t + t³/3 + …). ln 2 = 0.6931471805599451 and ln 1000 = 6.907755278982135, both matching Python.

| run | result |
|---|---|
| Python, all 441, 13 × 13, walk 200 (also walk 400; also 25 × 25) | in & one 107, in & not 0, out & one 0, out & not 334: **441 / 441** |
| Python, walk 100 | 2 false yeses: −0.375 ± 0.625i |
| I-13, the 7 hard points (5 old misses + the 2), walk 200 | **7 / 7** [LIT] |
| I-13 known-bad, walk 100 | 5 / 7: both false yeses return [LIT] |

- **The rule [LIT]:** the Julia walk must outlast the bridge point's own escape time. Both false yeses have z₀ = 0 escaping at step 154; at 100 steps the picture cannot yet show the split.
- **Not run in I-13 [AMBER]:** the full thickened 441 (≈220M steps).
- **DEAD:** "a finer grid will fix it".

### Part 2: the necklace coloured by gate
**`gate_colours.i13` (hand-written):** bead i takes grid point i (raster order, the first 300 of 441). A sticky bead takes the verdict of its point: VIOLATED → R, HOLD → G, UNDECIDABLE → B. Plain beads stay P.
- Sticky beads: **99 R, 38 G, 15 B**. Checksum 37349 from both I-13 and Python. Colour string in `archive/torus/colour/gate_colours.txt`.
- **Ceiling [LIT, counting]:** every scoring contact needs a G or B bead (R–R scores nothing). Each of the 53 G/B beads has 4 free sides on the L = 8 torus, so score ≤ 212. A fold's own ceiling is 212 − (its G–B contacts).

**Runs (60 s; judged by I-13):**

| fold | plain | gate score | like-colour | RG / GB / BR |
|---|---|---|---|---|
| g501 | 192 | 171 | 21 | 115 / 14 / 42 |
| g502 | 198 | 173 | 25 | 123 / 7 / 43 |
| **g503** | 199 | **176** | 23 | 124 / 10 / 42 |
| sealed −254, recoloured | 254 | 117 | 137 | |
| pinwheel 210, recoloured | 222 | 112 | 110 | |
| dice 216, recoloured | 228 | 126 | 102 | |

- Best 176 of ≤ 212 (83%); g503's own ceiling is 212 − 10 = 202. **Not sealed [AMBER].**
- **Again [LIT]:** every fold fits only the colouring it was made for.
- Files: `archive/torus/gate/`.

## v0+69 (2026-12-03): the generational grid
**His line:** "its generational the grid should be 1^10 − 1^inf^10n × 1^10n − 1^inf^10n, thats the matrix primitive maybe".

**Concept flags:**
- 1^(anything) = 1 as plain arithmetic, but **1^∞ is an indeterminate form** in limits ((1 + 1/n)ⁿ → e).
- A **primitive matrix** is a non-negative square matrix with some power entirely positive; it has one dominant growth rate.

**Reading [AMBER]:** generation n has side 10ⁿ over the same window. The **10 × 10 split is the primitive**: every cell has 100 children. A cell is MIXED if its children disagree (some in, some out). The growth of mixed cells per generation, log₁₀(ratio), is the edge's box-counting dimension: its "growth rate".

**`generations.i13` (hand-written):** generation 1 and its 10,000 generation-2 children, 200-step walks, in 10 batches (one parent row each), 23M steps. Two 5-row batches first hit the 8M cap.

| | generation 1 (10 × 10) | generation 2 (100 × 100) | generation 3 (1000 × 1000) |
|---|---|---|---|
| in | 26 (I-13 = numpy) | 2446 (I-13 = numpy) | 244,278 (numpy) |
| area | 1.625 | 1.529 | 1.527 |
| mixed | **32** (I-13 = numpy) | 584 (numpy) | 13,706 (numpy, edge-refined) |

- **Edge dimension [AMBER]:** log₁₀(584/32) = 1.261, then log₁₀(13706/584) = 1.370, still rising.
- **Generation 3 is edge-refined [AMBER]:** only cells adjacent to a verdict change at 1000 × 1000 were split (17,172 candidates). Thin filaments whose neighbours all agree are missed, so 13,706 is a lower bound.
- **Fine scale [AMBER]:** 200-step walks smooth the finest detail (v0+68's rule: the walk must outlast the escape time).
- **Symmetry check [LIT]:** the I-13 counts for parent rows j and 9 − j are identical, as the set's up–down mirror requires.
- **Known-bad:** the far-corner parent (−1.875 − 1.125i) has 0 of 100 children in, so it is not mixed. **Weak:** its good news is silence. A stronger known-bad is listed as a fix.

## v0+70 (2026-12-03): three jobs: generation 4, a fair gate deal, patience
### Generation 4 (numpy, `gen4_sample.py`) [AMBER: sampled, outside check only]
The edge's growth rate is the mean number of mixed children per mixed parent. Each sampled parent is split to its 10 × 10 children, and each child is judged by its 10 × 10 grandchildren. All walks are 1,000 steps.

| step | mixed parents sampled | mixed children per mixed parent | dimension |
|---|---|---|---|
| gen 1 → 2 | 32 (all) | 16.44 ± 1.26 | 1.216 |
| gen 2 → 3 | 95 | 19.42 ± 0.99 | 1.288 |
| gen 3 → 4 | 100 | 33.34 ± 2.37 | 1.523 |

- Still rising. Gen 1 → 2 at 200 steps (v0+69) gave 18.25; the shorter walk blurs the edge into more mixed cells.

### A fair gate deal (`fair_gate_colours.i13`, hand-written) [LIT]
Pool: the 10,000 generation-2 centres, visited at q = (p · 7919) mod 10000. Each sticky bead takes the next point whose colour still has room, with quotas R 51 / G 51 / B 50.
- Run in 6 batches (two larger batches hit the 8M cap first). Checksum **55579** in both I-13 and Python; 1,551 points looked at.
- **Uneven order [AMBER]:** only about 3% of points are undecided, so the last 43 sticky beads are all B.

| fold (60 s) | plain | fair score | like-colour | RG / GB / BR |
|---|---|---|---|---|
| **f601** | 217 | **206** | 11 | 69 / 62 / 75 |
| f602 | 218 | 205 | 13 | 64 / 72 / 69 |
| f603 | 215 | 206 | 9 | 60 / 65 / 81 |
| g503 (lopsided fold) | 199 | 132 | 67 | |
| sealed −254 | 254 | 164 | 90 | |

### Patience from 176 (lopsided gate colours, `--from g503 --thi 0.25`)
Four seeds scored 180, 180, 179, 180 (q511: plain 206, GB 9, like-colour 26). The ceiling stays ≤ 212, and q511's own is 212 − 9 = 203. **Not sealed [AMBER].**

Files: `archive/torus/fairgate/`, `archive/torus/gate/q511–q514.json`, `archive/torus/colour/fair_gate_colours.txt`.

## v0+71 (2026-12-03): the primitive of eight, and colour as 2³
**His line:** "its a primitive of 8s so try that lol. or 2^3 everything has a color or lack of color".

**Reading [AMBER]:** the generational split is 8 × 8, so generations are 8, 64, 512, 4096 across. Colour is 3 bits (R, G, B switched on or off): 8 colours, with 000 a lack of colour.

### Primitive 8 (numpy, `gen8_sample.py`, 1,000-step walks) [AMBER: sampled]
| step | scale | mixed kids per mixed parent | dimension (log₈) | base 10 at a matching scale |
|---|---|---|---|---|
| gen 1 → 2 | 1/8 → 1/64 | 13.70 ± 1.17 (20 parents, all) | 1.259 | 1.216 |
| gen 2 → 3 | 1/64 → 1/512 | 14.09 ± 0.56 | 1.272 | 1.288 |
| gen 3 → 4 | 1/512 → 1/4096 | 19.96 ± 1.11 | 1.440 | 1.523 (reaches 1/10⁴) |

Base 8 and base 10 agree within about 5% at matching scales. The roughness belongs to the edge, not to the ruler.

### Colour as 2³ (`colours8.i13`, hand-written)
- **The code:** a point's 3 bits are its ancestry. Bit k says whether its generation-k ancestor cell (side 8, 64, 512) is in, by a 200-step walk from the cell centre. Code = 4·b₁ + 2·b₂ + b₃.
- **The pool:** the 262,144 generation-3 cells, visited at (p · 7919) mod 2¹⁸.
- **The deal:** quotas of 19 per code (152 sticky = 8 × 19). Plain beads lack colour (0).
- **Code frequency (numpy, 20,000 points):** 0: 70.7%, 7: 20.2%, 4: 4.0%, 3: 3.4%, and 1, 2, 5, 6 under 0.5% each.
- **I-13 run:** 17 batches (one hit the 8M cap and was split), 5,542 points sifted. Checksum **85107** matches Python. String in `archive/torus/colour/colours8.txt`.

### Bit-difference scoring
- **Runner v0+11:** `--colors8 DIGITS` weighs each sticky–sticky contact by popcount(cᵢ ⊕ cⱼ), from 0 to 3. `--colors` is the 1-bit case.
- **`colour8_referee.i13` + `colour8_judge.sh`:** same legality checks; the bits are read by halving, since I-13 has no XOR.
- **Known-bads:** differ(0, 7) = 3 and differ(5, 5) = 0. A moved bead gives collisions 1, broken bonds 2, LEGAL 0.

| fold | plain | bit score | contacts by bits differing (0 / 1 / 2 / 3) | per contact |
|---|---|---|---|---|
| **e801** (60 s) | 212 | **507** | 7 / 21 / 66 / **118** | 2.39 |
| e802 | 224 | 505 | 11 / 30 / 74 / 109 | 2.25 |
| e803 | 212 | 499 | 11 / 23 / 58 / 120 | 2.35 |
| sealed −254 (blind to these colours) | 254 | 382 | 41 / 82 / 93 / 38 | **1.50** = chance |
| f601 (fair gate) | 217 | 342 | 18 / 80 / 95 / 24 | 1.58 |

- The runner's own energy (−507) and the I-13 judge agree. **LIT**
- **Control [LIT]:** the colour-blind fold scores exactly the chance value for two random 3-bit codes (1.5 bits).
- **Ceiling [AMBER, loose]:** ≤ 3 × 301 = 903.

## v0+72 (2026-12-03): four forces, in and out
**His line:** "each bead has 8 colors {{ 0w, 0x, 0y, 0z }} + input + output, each w,x,y,z is a foundational particle force of weak, medium, strong, and or fission fussion".

**Concept flags:**
- Physics lists four fundamental forces: gravity, electromagnetism, weak, strong.
- "Medium" is not a named force. By strength it sits where electromagnetism does, so x is read as electromagnetism [AMBER].
- Fission and fusion are processes (the strong force against electromagnetic repulsion; the weak force is needed in the sun's chain), so z is read as the nuclear-process channel [AMBER].

**Reading [AMBER]:**
- 8 = 4 forces × (input, output). Code = 16·(inputs w x y z) + (outputs w x y z).
- A contact bonds on force f for each direction in which one bead's output meets the other's input: 0–8 per contact, a donor/acceptor rule.
- Plain beads carry no channels (kept comparable with v0+57 onward; "each bead" could mean plain beads too).
- Forces are unweighted.

**`forces8.i13` (hand-written), the fair deal:** channel k of sticky bead s is on iff (A_k·s + 3k + 1) mod 152 < 76, with A = 7, 11, 13, 17, 21, 23, 25, 27 (odd, coprime to 152, so each is a shuffle). Every channel is on for exactly 76 of the 152 beads [LIT]. Checksum 2824426 in both I-13 and Python; 94 distinct codes. Hex string in `archive/torus/colour/forces8.txt`.

**Runner v0+12:** `--forces HEX` (2 hex digits per bead). The weight is popcount(out_i & in_j) + popcount(out_j & in_i).

**`force8_referee.i13` + `force8_judge.sh`:** bits are read by halving. Known-bads: all-in against all-out = 4; full against full = 8; in against in = 0.

| fold | plain | bonds | w / x / y / z | per contact |
|---|---|---|---|---|
| **k901** (60 s) | 219 | **613** | 169 / 146 / 150 / 148 | 2.80 |
| k902 | 214 | 601 | 158 / 153 / 145 / 145 | 2.81 |
| k903 | 210 | 603 | 151 / 149 / 151 / 152 | 2.87 |
| sealed −254 (blind) | 254 | 515 | 132 / 128 / 124 / 131 | **2.03** (chance 2.00) |
| e801 (3-bit fold) | 212 | 445 | | 2.10 |

- The runner's energy and the I-13 judge agree [LIT].
- **Control [LIT]:** the blind fold sits at chance, 4 forces × 2 directions × ¼ = 2.
- Not sealed.

## v0+73 (2026-12-03): every bead breathes
**His line:** "each bead has 10 inputs, 8 force carriers and then gravity/void forces, push/pull in/out contract/expand, they each breath".

**Concept flags:**
- Gravity is the fifth fundamental force, so the list now covers all of them.
- "Void" is not a force in physics. The nearest real thing is the outward push of empty space (dark energy / the cosmological constant). It is read here as the push to gravity's pull [AMBER].

**Reading [AMBER]:**
- 10 inputs = the 8 carriers + gravity (pull, contract) + void (push, expand).
- Every bead breathes on its own phase, a wave down the chain.
- Touching beads both contracting pull (+1); both expanding push (−1); one of each, 0.

**`breath.i13` (hand-written), the cancellation [LIT]:** a breath of 16 slices, contracting for C of them. With C = 8, the net pull − push over a full breath is **0 for all 256 phase pairs**. In step, a pair pulls half and pushes half; out of step, it is never both. Python agrees.
- **Known-bad:** with C = 10 the breath does not cancel (worst net 4; in-step net +4).
- **Consequence:** an even breath adds nothing to a resting fold. It can only matter while the fold moves.

**Runner v0+13, `--breath G PERIOD LAMBDA`:** bead i contracts while frac(t/PERIOD + i/LAMBDA) < ½; plain beads breathe too. The breath is a search bias only: the scored energy stays force bonds.

**Paired seeds 901–903 (forces8 deal, 60 s, judged by I-13):**

| | 901 | 902 | 903 | mean |
|---|---|---|---|---|
| no breath (v0+72) | 613 | 601 | 603 | 605.7 |
| gentle `--breath 0.15 15 30` | 601 | 606 | 591 | 599.3 |
| strong `--breath 0.5 7.5 30` | 586 | 575 | 580 | 580.3 |

- **Strong breath: DEAD** as a search aid (tombstone: `graveyard_strong_breath.md`).
- **Gentle breath:** within noise [AMBER, 3 seeds].
- **Next:** an uneven breath, which does not cancel.

## v0+74 (2026-12-03): five jobs: three breaths, forces by strength, gyroscopes
**His line:** the three options, plus "make them gyroscopic and have a shadow that tethers to spacetime/fabric".

**Concept flags:**
- **Gyroscopic rigidity:** a spinning body keeps its axis fixed in space, held by the inertial frame.
- **Shadow and tether [AMBER, our reading]:** the bead's spin axis (its invisible pointer) is tethered to the fabric, i.e. the lattice, not to the chain.
- **Forces by rank [AMBER]:** real strengths span about 10³⁹, too wide to use as weights, so they are weighted by rank: w 1, x 2, y 3, z 4.

**Runner v0+14:**
- `--breath-duty D`: contract for the fraction D of each breath.
- `--breath-plain`: only plain beads breathe.
- `--fweights a,b,c,d`: weights for the four forces.
- `--spins DIGITS`: axis 0/1/2 per bead. A contact along axis d bonds only if neither bead spins about d.
- The weight now takes the contact's direction.

**`spins.i13` (hand-written):** sticky bead s spins about s mod 3, giving 51 / 51 / 50. Checksum 23328 in both I-13 and Python.
- **Chance of passing the gate:** same axis (1/3) × 4/6 + different axes (2/3) × 2/6 = 8/18 = 44%.

**`force10_referee.i13` + `force10_judge.sh`:** weights, spin gate, per-force bond counts.
- Known-bad: a same-axis contact along that axis is refused.
- With weights 1,1,1,1 and no spins it reproduces k901 = 613.

**Breaths (forces8, scored on unweighted bonds, seeds 901 / 902 / 903):**

| breath | scores | mean |
|---|---|---|
| none | 613 / 601 / 603 | 605.7 |
| even, gentle | 601 / 606 / 591 | 599.3 |
| lopsided `--breath-duty 0.625` | 591 / 591 / 588 | 590.0 |
| plain beads only | 589 / 585 / 603 | 592.3 |

Every breath is below no breath. **DEAD** as search aids at these settings (3 seeds each).

**Forces weighted 1,2,3,4 (judged by I-13):**

| run | scores |
|---|---|
| old heat | 1365 / 1373 / 1350, below unweighted k901 judged the same way (1503): **DEAD**, see `graveyard_cold_weights.md` |
| heat × 2.5 (`--thi 4 --tlo 0.7`) | **1533 / 1550 / 1556** |
| W903 bonds by force (w / x / y / z) | 138 / 135 / 156 / 170: leans on the strong channels |
| sealed −254, blind | 1284 |

**Gyroscopic (weighted + spins, heat × 2.5):**

| fold | score | contacts passing the equator gate |
|---|---|---|
| G901 | **1116** | 142 of 178 = **80%** |
| G902 | 1081 | 134 / 156 |
| G903 | 1080 | 133 / 158 |
| sealed −254, blind | 522 | 105 / 254 = **41%** (chance 44%) |

- At the old heat the gyroscopic runs gave 988 / 951 / 953.
- G901 bonds by force (w / x / y / z): 87 / 104 / 107 / 125.

## v0+75 (2026-12-03): precession, the breath settled, and the colour ledger
### Precession (`precess.i13`, hand-written) [LIT]
On the cube, an axis precesses x → y → z (a third of a turn about the long diagonal). Over the 3 phases, a contact along any axis d passes the equator gate **2 times if the beads share an axis, 1 time if not, whatever d is: 0 of 27 cases break it** (I-13 and Python).
- **Known-bad:** an x↔y swap wobble is not direction-blind (z–z pairs: 0 passes along z, 2 along x).
- **Runner v0+15, `--precess`:** weight = weighted bonds × (2 if same spin else 1), the score in thirds. Run at heat thi 5 / tlo 0.9 (scale ≈ mean weight × 4/3).
- **`force11_referee.i13` + `force11_judge.sh`:** adds PR mode. Without precession it reproduces G901 = 1116.

| fold | score | same-spin contacts |
|---|---|---|
| P901 | 2221 | 104 / 203 = 51% |
| **P902** | **2292** | 124 / 199 = **62%** |
| P903 | 2261 | 117 / 189 = 62% |
| G901 (gyro, not precessing) | 1847 | 77 / 178 = 43% |
| W903 (weighted, no spins) | 2078 | 68 / 209 = 33% |
| sealed −254 | 1639 | 72 / 254 = 28% |

Chance for same-spin is 1/3. **Prediction confirmed [LIT]:** precessing folds pack like spins.

### The breath, six seeds (seeds 901–906, forces8, unweighted bonds)
| breath | scores | mean | below none | one-sided permutation p |
|---|---|---|---|---|
| none | 613 601 603 598 609 601 | 604.2 | | |
| gentle, even | 601 606 591 598 594 598 | 598.0 | 6.2 | 0.051 |
| lopsided 0.625 | 591 591 588 613 583 587 | 592.2 | 12.0 | 0.025 |
| plain only | 589 585 603 597 603 598 | 595.8 | 8.3 | 0.035 |

- **No breath beats no breath [LIT].**
- **"Breath hurts" [AMBER]:** suggestive; correcting for three tests moves p to ~0.08–0.15.

### The colour ledger (`colour_ledger.sh`, `ledger_mirror.py`, `seals/COLOUR_LEDGER.log`) [LIT]
- **Append-only and hash-chained:** each line = sha256(previous chain hash + line), first 16 hex digits.
- **A record seals only if:**
  - the fold is legal;
  - the I-13 judge's score equals the claim;
  - an independent Python recount (`ledger_mirror.py`) equals the claim;
  - the fold is not already sealed.
- **Nine sealed:** forces 613, forces_weighted 1556, gyroscope 1116, precession 2292, dice_rgb 216, pinwheel_rgb 210, gate_lopsided 180, gate_fair 206, bits3 507. The chain verifies from genesis in Python and in the ad's browser.
- **Refused:**
  - claim 217 for the 216 fold ("judge says 216");
  - an illegal fold (bead moved onto another);
  - re-sealing the 613 fold.
- **Tombstone `graveyard_ledger_reader.md`:** the first reader matched BONDS inside BROKEN_BONDS. It refused every colour record, the known-bad included, for the wrong reason. Caught by a person, not a control.

## v0+76 (2026-12-03): the magic angle, patience, and one book
### Cone precession (`cone.i13`, hand-written) [LIT]
A top's axis circles at angle θ from vertical. A contact along e bonds by (1 − (a_i·e)²)(1 − (a_j·e)²). Averaged over a turn:
- vertical contacts: sin⁴θ;
- horizontal contacts: 1 − sin²θ + sin⁴θ(¼ + ⅛ cos 2Δ), where Δ is the phase gap between the two beads.

Checks:
- **Exact:** the 8-phase average (exact for these degree-4 trig polynomials) matches the formulas at four tilts and eight gaps, worst error 1.1e−16.
- **Magic angle:** sin²θ = ⅔ (θ = 54.74°, the cube diagonal–edge angle), where vertical = horizontal (Δ-averaged) = 4/9.
- **Known-bad:** dropping the cos 2Δ term is off by 0.125.

**Runner v0+16, `--cone V,HIN,HQUAD --cphase DIGITS`:** sticky bead s takes phase s mod 4 (38 each). Integer weights:

| tilt | V / HIN / HQUAD | heat scale (mean weight) |
|---|---|---|
| 90° | 72 / 27 / 9 | 36 |
| magic | 32 / 36 / 28 | 32 |
| 45° | 8 / 19 / 17 | 14.7 |

**Vertical share of contacts (chance 1/3; uncone k901/k902: 0.31 / 0.32):**

| tilt | contacts | bonds |
|---|---|---|
| 90° | **0.58 / 0.55** | 0.61 / 0.59 |
| magic | **0.34 / 0.29** | 0.32 / 0.30 |
| 45° | **0.17 / 0.20** | 0.15 / 0.19 |

Prediction confirmed on both seeds [LIT].

### Patience from the sealed records (60 s, cool heat)
| record | result |
|---|---|
| forces | 613 → 613 |
| precession | 2292 → **2296** |
| bits3 | 507 → 507 |
| fair gate | 206 → **209** |

### One book (`book.sh`, `book_mirror.py`, `seals/BOOK.log`) [LIT]
- **Genesis line:** anchored to the plain torus seal log's last line (sha d7fa9e46…) and the colour ledger's head (80ddb78e…).
- **15 records:**
  - plain −254 (re-judged: I-13 PLAIN_CONTACTS = mirror = 254);
  - the 9 colour/force records, re-judged;
  - precession 2296 and fair gate 209;
  - cone_90 27378, cone_magic 19772, cone_45 9715 (`cone_referee.i13` + `cone_judge.sh`).
- **The chain verifies from genesis.**
- **Refusals:** plain claim 255; re-seal of the 613 fold.
- **The book caught a bug [control]:** the cone mirror read `x & y + z` as `x & (y + z)` (Python precedence). The house judge said 27378 and the mirror 10035, so the seal was refused. Fixed (parentheses), then resealed.

## v0+77 (2026-12-03): the Witness meets text logs
The ad rack's Witness (I-13: `publisher.i13` + `witness.i13`) compares each home seal log with its outside copy, and it reads numbers only. Last post, `COLOUR_LEDGER.log` (names, hex hashes) had no outside copy yet and went up unchecked. This post the copy existed, the I-13 read failed, and the Witness returned −1 and **refused the whole post**: the right outcome.

**Fix, in the poster (v0+2, outside this repo) [AMBER, not yet I-13]:**
- Numeric logs keep the I-13 Witness.
- Text logs get a text witness: the outside copy must be an unaltered prefix of the home log (append-only; lag allowed), and the home log's hash chain must verify from genesis.

**Known-bads [LIT]:**
- outside copy altered (1556 → 1557) → code 2;
- home chain broken (judge=507 → 508) with an exact-prefix copy → code 3;
- honest copy lagging 5 lines → code 0, lag 5.

**Fault on the record:** the first run of those known-bads was itself wrong. It edited a line that didn't hold 1556, so it changed nothing and "passed", and the post went out before that was caught. The post was sound because the real copies were untampered; the known-bads were then redone correctly.

**`BOOK.log`** went up fresh (no outside copy existed), so the Witness checks it from the next post on.

## v0+78 (2026-12-03): the whole curve, the house text witness, and −254 holds
### Tilt sweep (30 s each, seed 960, forces8 + `--cone`; weights ×200 from the cone formulas; heat × mean weight) [AMBER: one seed]
| tilt | 0° | 15° | 30° | 45° | **54.74°** | 60° | 75° | 90° |
|---|---|---|---|---|---|---|---|---|
| V / HIN / HQ | 0/200/200 | 1/187/187 | 12/155/152 | 50/119/106 | 89/100/78 | 112/92/64 | 174/79/35 | 200/75/25 |
| vertical share | 0.077 | 0.116 | 0.115 | 0.200 | **0.317** | 0.438 | 0.518 | 0.515 |

The share rises from upright to flat and crosses ⅓ at the magic angle (0.317 there).

### The plain −254, four more tries (from best_254, `--thi 0.25`, 60 s, seeds 971–974)
All four end at −254. The record holds (ceiling 301, gap 47). **DEAD:** "more cool patience will beat it" at this heat and length.

### House text witness (`text_witness.i13` + `text_witness.sh`) [LIT]
The hands turn each line into its character codes (lossless); I-13 does the rest:
- the outside copy must equal home code for code, line for line, as far as it goes;
- home may not be shorter than the copy;
- HOUSE_HEAD = a chain over all of home with the publisher's own `seal`.

Codes: 0 agree, 53 differ (LINE), 54 home shorter.

| case | result |
|---|---|
| real copy | 0 |
| known-bad: copy altered on line 2 (1556 → 1557) | **53, line 2** |
| known-bad: one character changed on line 4 | **53, line 4** |
| known-bad: home cut to 5 lines | **54** |
| honest copy lagging 5 lines | 0, lag 5 |
| BOOK.log vs its rack copy | 0 |

**Poster v0+3:** text logs are judged by the I-13 text witness; the SHA-256 chain check stays as a second gate.

## v0+79 (2026-12-03): error bars, a pivot that can't fit, SHA-256 in I-13, spinors and entanglement
### Tilt curve with error bars (3 seeds: 960, 961, 962; 30 s each) [LIT]
| tilt | 0° | 15° | 30° | 45° | 54.74° | 60° | 75° | 90° |
|---|---|---|---|---|---|---|---|---|
| mean vertical share | 0.096 | 0.102 | 0.109 | 0.179 | **0.339** | 0.421 | 0.521 | 0.548 |
| sd | 0.017 | 0.016 | 0.008 | 0.024 | 0.038 | 0.019 | 0.003 | 0.029 |

The mean curve crosses ⅓ at **54.4°** (linear interpolation); predicted 54.74°.

### Pivot move (runner v0+17, `--pivot P`) [DEAD]
- Four runs from −254 held at −254.
- 20,000 random pivots on the −254 fold: 0.91% legal, and the legal ones are whole-fold rigid turns (298 of 300 beads).
- Tombstone: `graveyard_pivot.md`.

### SHA-256 in I-13 (`sha256.i13` + `sha256_check.sh`) [LIT]
- **Arithmetic only:** words are whole numbers below 2³²; shifts and rotations by division; XOR and AND bit by bit.
- **Constants derived in I-13:** the first 64 primes by trial division (the 64th is 311); K = fractional parts of their cube roots; H₀ = fractional parts of the square roots of the first 8, both by Newton. K[0] = 1116352408 = 0x428a2f98 and K[63] = 0xc67178f2.
- **"abc":** `ba7816bf…f20015ad`, equal to Python (2.06M steps).
- **Book line 1:** I-13 recomputes sha256(line 0's chain + " " + line 1) = `bd2b8c1eb3af9759…`. CHAIN_MATCH = 1.
- **Known-bad:** score 254 → 255 gives CHAIN_MATCH = 0.
- About 4M steps per line; a full book check = 15 one-line runs (not yet run).

### Spinors and entanglement (`spinors.i13`), real arithmetic in the x–z plane [LIT]
- **Sign flip:** a spinor turned 360° reads −1 and returns at 720°. An arrow is +1 at 360°.
- **Overlap |⟨a|b⟩|² = (1 + cos)/2:** same axis 1, perpendicular 0.5, opposite 0.
  - **Link:** same : perpendicular = 2 : 1, the same ratio as the precession weights. The sealed precession fold (2296) is also the spinor-overlap fold.
- **Singlet (|01⟩ − |10⟩)/√2,** computed entry by entry: E(a, b) = −cos(a − b). CHSH (0°, 90° / 45°, 135°) = **−2.8284 = −2√2**; Python agrees.
- **Known-bads:**
  - unentangled pair (both up along z): CHSH 1.414;
  - classical limit (all 16 ready-answer sets): **2**.
- **For the fold [AMBER, measurement only]:** palindrome partners (i, 299 − i) that are both sticky: 35. Touching in the −254 fold: 0.

---
## v0+80 (2026-12-03): the whole book in I-13 SHA-256, entangled partners in the fold, a make-room move

Called before running: entangled and independent spins within 5%; blind −254 fold ≈ 254 under either; partners touch fewer than 5 times.

### The whole book through I-13's SHA-256 [LIT]
- All 15 lines: I-13 re-derives each chain hash from the previous chain + the line. **15 of 15 CHAIN_MATCH = 1**, each equal to Python. About 3.93M steps per line, 59M in all.
- **Known-bad:** line 1 with 254 → 253: CHAIN_MATCH = 0.
- The new line 16 (below) was checked the same way the moment it was sealed: CHAIN_MATCH = 1.

### Entangled partners in the fold (`entangle.i13` + `entangle.sh`) [LIT]
- **Rule (first principles):** a bond is a pair answering opposite: an up bead (force 48: input x, output w) meets a down bead (84: input w, output x); weight 2. Up–up and down–down weigh 0.
- **Entangled deal:** beads 0–149 dealt up/down; bead 299 − i always the opposite of bead i (the singlet). **Independent deal:** every bead dealt alone.
- **I-13 counts per deal:**

| deal | locked partners | sticky partners opposite | sticky pairs able to bond |
|---|---|---|---|
| ent1 | 150/150 | 35/35 | 0.502 |
| ent2 | 150/150 | 35/35 | 0.502 |
| ind1 | 74/150 | 21/35 | 0.503 |
| ind2 | 83/150 | 13/35 | 0.503 |
| **same (known-bad)** | 0 | 0/35 | **0** |

- **Blind −254 fold** scored under each deal: 254, 256, 252, 276. Chance, as called. Under "same": 0.
- **Folded (seed 971, 60 s, heat ×1):** ent1 **382**, ent2 **390**; ind1 **386**, ind2 **388**. I-13 judge = Python mirror on all four. Entangled mean 386 vs independent 387: **no effect, as called.**
- **Partner touches:** ent 2, 1; ind 1, 3. Entanglement does not pull partners together: they sit 2 to 297 beads apart along the chain.
- **What the folds did learn:** 191–195 of 205–214 contacts are opposite pairs (92%), against 50% by chance. The fold sorts itself so that touching pairs answer opposite, whether or not they are partners.
- **Sealed:** BOOK line 16 `entangled 390`, chain `e84a8101015173c3`.

### Make-room move (runner v0+18, `--room P`) [move LIT · claim DEAD]
- Cut 16–24 beads at a sticky bead; re-thread through the holes, leaning to contacts (odds exp(gain/T)).

| heat | walked through | kept with change | beads moved | final |
|---|---|---|---|---|
| 0.25 | 34% | 0.6% of those | 2.3 | −254, −253 |
| 0.6 | 33% | 1.3% | 5.1 | −228, −219 |
| 1000 | 25% | ~100% | 18.1 | −75, −87 |

- From −254: four runs (991–994) all end at −254.
- From scratch, seed 995, 60 s: with room −240, plain −239. A tie on one seed.
- Tombstone: `graveyard_room.md`.

**LEDGER v0+80:** about 20 calls. 16 I-13 SHA runs (63M steps) + 1 for line 16; 5 I-13 entangle runs (135k steps); 4 entangled folds + 4 I-13 judges; 4 room runs from −254, 3 room probes, 2 from-scratch runs. **Waste:** 2 mirror calls with missing arguments; one from-scratch run killed by an environment restart and rerun (60 s).

---
## v0+81 (2026-12-04): neighbour twins (a theorem), the ceiling's slack, a double make-room move

**Concept flag:** beads i and i + 1 always touch, but that touch is the chain link, never a scoring contact. Entangling every i with i + 1 forces spins to **alternate** along the chain. Called before running (first principles): the 8-torus is a checkerboard (8 is even), every chain step changes colour, so touching beads are an ODD number apart and so carry opposite spins under alternation: **every contact bonds, score = exactly 2 × contacts; the −254 fold → 508.** The looser reading, pairs (0,1), (2,3), … entangled, called at chance.

### Neighbour twins (`twins_slack.i13` + `twins_slack.sh`) [LIT]
- **The −254 fold in I-13:** 254 contacts, **0** joining beads an even distance apart. Alternating score **508** exactly. Python agrees on every field.
- **Known-bad:** alternation flipped from bead 150 on: 254 on the −254 fold (half its contacts cross the break), 298 on the alt fold.
- **Folded (seed 971, 60 s):** alternating **488 = 2 × 244**: the spin rule disappears and the problem becomes plain folding (the heat was left at ×1, half what the weight rule asks: a cooler anneal). Pairs-only: **394, 386**, against independent spins 386, 388 last turn: chance, as called. I-13 judge = Python mirror on all three.
- **Sealed:** BOOK line 17 `twins_dimer 394`, line 18 `twins_alternating 488`. Both re-hashed in I-13 SHA-256: CHAIN_MATCH 1.

### The ceiling's slack on the −254 fold [LIT counts · AMBER reading]
| cell colour | sticky faces (capacity) | touching sticky | touching plain | touching empty |
|---|---|---|---|---|
| 0 | 309 | 254 | 31 | 24 |
| **1 (binds the ceiling)** | **301** | **254** | **30** | **17** |

- For 301, every one of colour 1's 301 free sticky faces must touch a sticky bead: none may face plain or empty. The record misses by 47 = 30 plain + 17 empty.
- The alternating fold (244) misses by 57 = 39 plain + 18 empty. A better fold mostly hides fewer plain beads against sticky ones.
- Ceiling gauge (earlier): where exact answers are known, this ceiling runs about a third above them. 301 / 254 = 1.19: **−254 is likely closer to the true top than the 47-contact gap suggests.** AMBER: no proof.

### Double make-room move (runner v0+19, `--room2 P`) [move LIT · claim DEAD]
- 6 s probes from −254: 14% walk through; hot, 22.4 beads moved per move; at 0.25 heat, 1% kept, 2 beads moved.
- Four 60 s runs (1001–1004): all end at −254. Tombstone: `graveyard_room2.md`.

**LEDGER v0+81:** about 14 calls. I-13: twins+slack ×2 (188k steps each), 2 SHA line checks (7.9M), 3 force judges. Runner: 2 probes, 4 room2 runs, 3 twin folds (7 × 60 s). **Waste:** none caught; the alternating fold ran at half the heat its weight rule asks (kept, flagged).

---
## v0+82 (2026-12-04): aimed moves, the heat test, the ceiling as a surface

### The ceiling is a surface (`ceiling_surface.i13` + `ceiling_surface.sh`) [identity LIT · tightening DEAD]
- **Every sticky face is one of three things:** a contact, a sticky–sticky chain link, or surface (against plain or empty). So **6n = 2C + 2·bHH + S**, i.e. **C = 3n − bHH − S/2 = 383 − S/2** for this chain (n = 152, bHH = 73).
- **Checked in I-13 on two folds:** −254 fold S = 258 → 254 ✓; alternating fold S = 278 → 244 ✓. Python agrees.
- **Known-bad:** move sticky bead 155 (chain-linked to sticky 156) to an empty cell: identity fails (predicted 253, counted 254). The first known-bad moved bead 150, a plain bead, which cannot touch the count: it was silent. Caught by me before shipping; fixed.
- **What 301 means:** S = 164. Floors on S by counting: 156 (forced sticky–plain chain links), 164 (colour imbalance: the same ceiling). By shape: a 152-cell slab (two full layers + a 3-row band) has S = **144**, so shape cannot forbid 164.
- **So 301 cannot come down by counting or shape alone.** Tombstone: `graveyard_ceiling_count.md`. To gain one contact, the record must lose 2 surface faces from its whole cluster.

### Heat test: half heat (thi 0.8, tlo 0.14) vs full (1.6, 0.28), from scratch, 60 s, seeds 1021–1025 [AMBER]
| seed | 1021 | 1022 | 1023 | 1024 | 1025 | mean | sd |
|---|---|---|---|---|---|---|---|
| full | 241 | 242 | 240 | 237 | 238 | 239.6 | 2.07 |
| half | 242 | 244 | 239 | 241 | 240 | 241.2 | 1.92 |
- Half wins 4 of 5; paired difference +1.6 ± 1.8, t = 1.97, two-sided p = 0.12 (4 df). The hint survives, unproven. All counts re-done by the Python mirror.

### Aimed make-room move (runner v0+20, `--aim P`) [move LIT · claim DEAD]
- 6 s probes from −254: 51% walk through; at 0.25 heat 5.7% of changed moves kept (random cut 0.6%), 2.3 beads per kept move; hot, 8.5 beads.
- Four 60 s runs (1011–1014): all end at −254. Tombstone: `graveyard_aim.md`.
- **Three moves of three kinds have now bounced off −254.**

**LEDGER v0+82:** about 12 calls. I-13: surface identity ×4 runs (266k steps each). Runner: 2 probes, 4 aimed runs, 10 heat runs (14 × 60 s). **Waste:** one known-bad that could not make noise (a plain bead moved), rerun on a sticky bead.

---
## v0+83 (2026-12-04): shells — noble gases from helium, the 168 closure, the island, and the fold's closed-shell beads

**Concept flags.** (1) Noble gases close ELECTRON shells. (2) The island of stability is NUCLEAR: proton and neutron shells; its neutron number is 184, not 168. (3) 168 is real, on two other ladders (below). (4) 164 = 168 − 4 is tested as a coincidence, by control.

### Three shell ladders from first principles (`shells.i13` + `shells.sh`) [LIT]
- **Electrons (noble gases):** orbital (n, l) holds 2(2l + 1); fill by n + l, ties by smaller n; a period closes just before each new s orbital. **2, 10, 18, 36, 54, 86, 118, 168, 218** (He, Ne, Ar, Kr, Xe, Rn, Og, then the next two by the same rule).
- **Nucleons in a plain 3D well (harmonic):** shell N holds (N+1)(N+2). Closures **2, 8, 20, 40, 70, 112, 168, 240**.
- **Nucleons with spin-orbit:** the top level of shell N (2N + 2 places) drops into the shell below: **2, 8, 20, 28, 50, 82, 126, 184**.
- Python agrees on all three. **Helium is a closure on all three ladders** (HELIUM_MAGIC_IN_ALL_THREE = 1): two electrons close the first shell; two protons and two neutrons both close the first nuclear shell.
- **168 is on two ladders:** the electron rule and the plain well. Up to 20,000 those two ladders share only **2 and 168**. No mechanism ties them (one is a filling order, the other a well's degeneracy) [AMBER on meaning].
- **The island:** spin-orbit moves the plain well's 168 closure up by the shell-7 top level, 2·7 + 2 = **16**, to **184**. That 16 is 2N + 2 at N = 7; that it equals 2⁴ is coincidence.

### 164: control across 400 random chains [correlation DEAD]
- 164 = skin a perfect fold of OUR chain needs: 2(3n − bHH − 301). Over 400 random 300-bead chains it ranges 134–270 (mean 179.6); 19 chains land on exactly 164, 13 on 168, 58 in 164–168. It is a property of the sequence, hit by about 1 chain in 20. `N164_ANYWHERE = 0`: on no shell ladder.

### What does correlate: closed-shell beads [counts LIT · analogy AMBER]
- A sticky bead with zero skin has no face left to bond: a **closed shell** (the fold's noble gas). Plain chain neighbours are skin no fold can remove: the bead's fixed **valence**.
- Sticky beads by fixed skin 0 / 1 / 2: **40 / 68 / 44** (sum 156 = the forced skin).
- **Record:** skin histogram 0..6 = **26, 46, 42, 26, 10, 2, 0**. Closed: 26, all from the 40 that can close (65%). Excess skin beyond fixed: **102**; a perfect fold allows 8.
- Alternating fold: 24 closed.

**LEDGER v0+83:** about 7 calls. I-13 shells ×3 runs (124k steps each). Python: 3 checks, 400-chain control. **Waste:** one I-13 run whose lists did not print (I-13 shows numbers, not lists); unpacked and rerun.

---
## v0+84 (2026-12-04): nobility is necessary, not sufficient; the threading conditions; the heat hint dies

**Link derived first:** a 301 fold has zero waste on the binding colour and exactly 8 on the other; each waste face opens at most one bead, so a 301 fold must close **every closable binding-colour bead and at least 32 of the 40 closable overall.** Nobility is a necessary condition for the ceiling.

### Threading conditions (`threading.i13` + `threading.sh`) [LIT counts · verdict UNDECIDABLE]
- Measures any fold against (a) binding waste 0, (b) other waste 8, (c) binding closable all closed and closed ≥ 32. Also contacts two ways: capacity − waste, and direct.
- **Known-bad:** tear sticky link 155–156. First check (colour-difference identity) was silent: the tear removes one face on each colour and cancels. Added the direct count: 253 derived vs 254 direct, CONTACTS_AGREE 0. Caught by me before shipping.

| fold | contacts | binding waste (need 0) | other waste (need 8) | binding closed / 20 | closed (need ≥ 32) |
|---|---|---|---|---|---|
| record −254 | 254 | 47 | 55 | 12 | 26 |
| nobility from −254 (1031) | 254 | 47 | 55 | 12 | 26 |
| **nobility fresh (1033)** | 240 | 61 | 69 | **18** | **35** |
| nobility fresh (1034) | 236 | 65 | 73 | 14 | 28 |

- Python agrees on capacities, waste, closable and closed.
- **Verdict on the threading question: UNDECIDABLE.** These conditions are necessary, not sufficient. No fold meets (a). A fold can meet the closed-count condition (35 ≥ 32) and still waste 61 faces: closing beads moves the skin onto others rather than removing it.

### Nobility bonus (runner v0+21, `--noble W`) [LIT · as called]
- +W per closed-shell sticky bead, counted locally (the beads next to every cell a move empties or fills); the kept fold is the best of contacts + bonus. A full recount at the end must agree (assert).
- Called: closure up, contacts not. **From −254 (1031, 1032):** no change, 26 closed. **Fresh, half heat (1033, 1034):** 35 and 28 closed at 240 and 236 contacts. Plain fresh half-heat folds close 27, 15, 24 at 240–244.
- Logging slip: for 1034 my batch printed the other thread's line (32 closed, −235); the saved fold is 28 closed, 236. Numbers above are from the saved files.

### Heat test settled: 10 paired seeds [DEAD]
| | 1021 | 1022 | 1023 | 1024 | 1025 | 1026 | 1027 | 1028 | 1029 | 1030 | mean |
|---|---|---|---|---|---|---|---|---|---|---|---|
| full | 241 | 242 | 240 | 237 | 238 | 240 | 245 | 241 | 241 | 240 | 240.5 |
| half | 242 | 244 | 239 | 241 | 240 | 237 | 241 | 240 | 238 | 240 | 240.2 |
- Difference −0.3 ± 2.6, t −0.37, p 0.72; half wins 4 of 10. Tombstone: `graveyard_half_heat.md`.

**LEDGER v0+84:** about 11 calls. I-13: threading ×9 runs (137k steps each), shells ×3. Runner: 1 smoke test, 4 nobility runs, 10 heat runs (14 × 60 s). **Waste:** one silent known-bad (fixed with a direct count); one misprinted batch line (corrected from the files).

---
## v0+85 (2026-12-04): the first condition IS the score; perfect folds on small chains; readings sealed for every record

### "Pay for the first condition" = pay for the score [LIT, by identity]
- **Concept flag:** every contact uses exactly one binding-colour free face, so **contacts = binding capacity − binding waste**, always; and **other waste = binding waste + (other capacity − binding capacity)**, always. Rewarding conditions (a) or (b) is rewarding contacts. Only (c), closing beads, was ever a separate lever (paid for in v0+84).
- **Checked on every archived legal 300-bead fold: 182 of 182.** No fold run needed.

### Perfect folds on small chains (`perfect_search.py`, exhaustive, data side) [LIT per chain · AMBER for 300]
- **Question:** does a chain have a fold wasting NO binding-colour face (contacts = checkerboard ceiling exactly)? Exhaustive search with two prunes; the answer per chain is a proof: YES, NO, or UNDECIDED (node cap). Open cubic lattice. Data side: exhaustive search does not fit under I-13's 8M-step ceiling.
- **Known-good:** a 27-bead 3×3×3 serpentine with the centre bead sticky and its four off-chain neighbours sticky: **YES**, recount 4 = ceiling 4 (906 nodes).

| n | chains | YES | NO | UNDECIDED |
|---|---|---|---|---|
| 12, 16, 20 | 12 each | 0 | 36 | 0 |
| 24 | 30 | 0 | 27 | 3 |
| 28 | 30 | 0 | 23 | 7 |
| 30 | 30 | **1** | 23 | 6 |
| 30, 70% sticky | 30 | 0 | 29 | 1 |

- **By ceiling:** 4 → YES 1, NO 3, UNDECIDED 1; 5–8 → NO 4; 9–16 → NO 18, UNDECIDED 6; 17+ → NO 84, UNDECIDED 9.
- **The only YES** (`PHHHPHPHPHPPPPPHPHPPPHPPPPPPPP`, ceiling 4) has ONE sticky bead on its binding colour: perfection means burying a single bead. Every decided chain with ceiling 5 or more is NO (106, plus 29 sticky-rich).
- **Read [AMBER]:** perfect folds exist only in the trivial case at these sizes. At 300 beads with ceiling 301, a perfect fold is very likely impossible, so the true best sits below 301 by an unknown margin, consistent with −254 being near the top.

### Readings sealed for every record (`readings.sh`, `seals/READINGS.log`) [LIT]
- Each BOOK line's fold is found by its hash, measured by I-13's threading meter, refused unless the derived and direct contact counts agree, and sealed in its own hash chain (genesis names the BOOK head).
- All 18 lines read. Refusals checked: a missing line (99), a line read twice (1). Chain verified in Python; the last link re-derived by I-13 SHA-256: CHAIN_MATCH 1.
- What the readings show: the record (line 1) has the least waste of any fold in the book (47); the spin, force and cone folds waste 57–123, because their scores reward other things.

**LEDGER v0+85:** about 12 calls. I-13: threading ×18 (137k steps each), 1 SHA line (3.9M). Python: identity on 182 folds; 177 exhaustive searches (largest batch about 4.6 min). **Waste:** a dead line in the known-good builder, removed before the batches; one batch outran the call's wait and finished in the background.

**Correction to v0+85 (2026-12-04):** the batches searched **156** chains (36 + 90 random, 30 sticky-rich), 157 with the known-good, not 177 as the ledger line says. Caught by me after the ad posted; ad corrected on the rack.

---
## v0+86 (2026-12-04): a waste budget — open chains settled, one step past perfect, the exact gap below perfect

**One search for all three:** `searcher/src/bin/perfect.rs` (Rust; exhaustive search doesn't fit I-13's 8M-step ceiling). "Is there a fold wasting at most K binding-colour faces?" Contacts = ceiling − waste, so K = 0 is perfect, K = 1 is one step past, and the smallest K that answers YES gives the **exact best fold**. About 3.7M folds a second, against Python's ~40k.
- **Port check:** both known YES chains give the same node counts as Python (906, 104).
- **Exactness check:** 12 random 10-bead chains, exact best by smallest K vs plain brute force (every fold, no pruning): **12 of 12 agree**.

### Open chains settled (K = 0, 500M folds each) [LIT per chain]
- **Count correction:** last turn's "22 undecided" was my error; the files hold **17** (16 random + 1 sticky-rich).
- 11 of the 16 random became proofs of NO; 5 stay open. The sticky-rich one stays open (its 29 siblings: NO).
- **Perfect-fold tally, all 156 chains: 149 NO, 1 YES, 6 open.** The YES is still the single-buried-bead chain.

### One step past perfect (K = 1, 50M folds) [LIT per chain]
- 140 NO, 2 YES, 14 open. Both YES chains have ceiling 4 (one binding sticky bead). No chain with ceiling 5 or more comes within one face of perfect.

### The exact gap below perfect (smallest K, 50M folds per K) [LIT per chain · trend AMBER]
| n | solved | mean ceiling | mean exact best | mean waste | ceiling / best | best per sticky |
|---|---|---|---|---|---|---|
| 12 | 12 of 12 | 10.8 | 4.2 | 6.7 | 2.86 | 0.61 |
| 16 | 11 of 12 | 16.5 | 7.5 | 8.9 | 2.15 | 0.80 |
| 20 | 8 of 12 | 16.0 | 8.6 | 7.4 | 1.86 | 0.88 |
- Unsettled (budget ran out at K = 4, 8, 10, 11, 13): those values are floors on their waste. The n = 20 row is biased to the easier chains.
- **Read:** the ceiling's overshoot falls as chains grow (2.86 → 2.15 → 1.86 exact; about 1.3 at 30–120 beads from earlier searches; 1.19 for the 300-bead record). Perfect stays out of reach at every size measured; the ceiling just gets less loose.

**LEDGER v0+86:** about 11 calls. Rust: 16 chains × up to 500M folds, 156 × up to 50M, 36 exact-best ladders, 30 sticky × up to 500M. Python: 12 brute-force checks. **Waste:** one parser index error (the fold read as the contact count), fixed before any result; the "22" count error from last turn, corrected above.

### v0+86 addendum (2026-12-04): the rack's chain gate refused READINGS v0 [control caught it]
- Posting the next ad, the rack's second witness gate refused `seals/READINGS.log` (code 3): the house rule chains a text log's first line from the word "genesis", and v0 hashed its genesis line alone. The I-13 prefix witness had passed it.
- It had reached the rack unwitnessed on its first post: the poster only witnessed logs it had seen before. **Poster v0+4:** a text log's first post must now verify its chain from genesis. Known-bad (a broken-chain log) refused, code 3; the old v0 would now be refused too.
- **Fix:** v0 tombstoned (`graveyard_readings_v0.md`, log kept at `archive/graveyard_readings_v0.log`); `readings_v0p1.sh` re-read all 18 lines into `seals/READINGS_V0P1.log` under the house rule; Python verifies the chain on all 19 lines. The v0 copy stays on the rack, superseded.
- **Scoreboard:** caught by a control, not a person.

---
## v0+87 (2026-12-04): open chains settled backwards, proofs pushed to 24 beads, the overshoot fit falsified by the record

**Concept flag:** a warm start ("start each budget from the last fold found") speeds up finding a YES but cannot shorten a NO: a NO proof covers every fold. What helps for free: **a chain read backwards is the same problem**, and the search prunes very differently from the other end. Each chain now races forwards against backwards; the first decided answer wins.
- **Check:** backwards agrees with forwards on 30 of 30 proven chains (K = 1).
- **Why it can be dramatic:** chain `PPPHPHPPPHPPPPPPPPHPPPPP` has one binding sticky bead needing 4 sticky partners and only 3 exist on the whole chain. Backwards, that bead is placed 6th and the shortage shows at once (NO in 31 folds); forwards it comes 19th and 2B folds are not enough. **Fix (recommended):** a static lower bound on waste (partners available per binding bead, counted from the sequence) before any search.

### Open chains (K = 0, race, 1B folds each direction) [LIT per chain]
- 5 of 6 settled, all NO (31, 7, 15,722, 9,466,645, 6,257 folds; four of them backwards; the sticky-rich one included). 1 stays open (`PPHPHHHPPPHPHHPPHPHPHPHPHPPPHH`).
- **Perfect-fold tally, all 156 chains: 154 NO, 1 YES, 1 open.**
- Driver bug: the first race read one finished search's output twice (empty the second time) and crashed after 4 chains; fixed to read each once, restarted from the 5th; the 4 results kept.

### Exact best pushed out (race, 20M folds per K per direction)
| n | solved | unsettled | mean ceiling / best |
|---|---|---|---|
| 12 | 12 | 0 | 2.856 |
| 16 | 11 | 0 | 2.149 |
| 20 | 8 | 0 | 1.856 |
| 24 | 10 | 20 | 1.587 |
| 28, 30 | 1 each | 9 each | too few to use |
- Past 20 beads most ladders run out of budget; the 24-bead mean is the easier third.

### Fit and predict [DEAD as a prediction · AMBER bracket]
- `overshoot_fit.i13`: shape from first principles (skin ∝ n^(2/3), ceiling ∝ n ⇒ overshoot ∝ n^(−1/3)), scale by least squares, cube roots by Newton. Known-goods: synthetic a = 2 recovered (1.99999…), synthetic c = 1.5 recovered; the falsified flag reads 1 or 0 as it should.
- **Form 1** r = 1 + a·n^(−1/3): a = 2.95 → **209** at 300. **Form 2 (rethought)** f = 1 − 1/r = c·n^(−1/3): c = 1.31 → **242**. **Both below the sealed 254: falsified by the record.** Python agrees.
- **Why:** f·n^(1/3) = 1.49, 1.35, 1.25, 1.07, not constant: at 12–24 beads waste falls faster than a surface law (exponent 0.79). Free-exponent fits say 285 (on f) and 298 (on r): no firm number.
- **Honest answer:** the 300-bead best is between **254** (a fold we hold) and **301** (the ceiling). Tombstone: `graveyard_surface_fit.md`.

**LEDGER v0+87:** about 13 calls. Rust: 6 open chains × 2 directions × up to 1B folds; 50 ladders × 2 directions × 20M per K; 30 backward checks. I-13: 5 fit runs (~26k steps each). **Waste:** one driver crash (double read), restarted with no lost results.

---
## v0+88 (2026-12-04): the shortage counted first, the torus like with like, and a fresh hunt to −253

### Shortage first (`shortage.i13` + `shortage.sh`; `shortage_flow.py`; `perfect` v0+1) [LIT]
- **Sequence-only floor on waste:** a binding sticky bead with fewer other-colour sticky partners (not its chain neighbours) on the whole chain than free faces wastes the difference in every fold. I-13 sums it; a max-flow version in Python (each partner can share only its own faces, one contact per pair) is the cross-check.
- I-13 = Python on 12 of 12. The flow bound is never stronger than the per-bead count on these chains (0 of 156).
- **Never above a proven minimum waste:** 0 violations on 43 chains; exact on 6 of them.
- **Explains 22 of the 154 NO verdicts from the sequence alone**; the other 132 need geometry. The 300-bead chain: floor 0 (the sequence alone forbids nothing).
- `perfect` v0+1 answers NO with 0 folds tried when the floor exceeds K; both known-goods still YES at the same node counts.

### Like with like: exact answers on a 4×4×4 torus (`perfect` v0+2, optional L) [LIT per chain]
- Torus mode wraps every coordinate mod L (L even, ≥ 4; an odd L is refused). **Checked against torus brute force: 12 of 12.**
| n | solved on torus | ceiling / best (torus) | same chains, open vs torus best |
|---|---|---|---|
| 12 | 12 of 12 | 2.856 | 4.17 vs 4.17 (never higher) |
| 16 | 11 of 12 | 2.080 | 7.50 vs 8.00 (higher on 4 of 10) |
| 20 | 5 of 12 | 1.752 | 6.80 vs 7.00 (1 of 5) |
| 24 | 3 of 10 | 1.422 | 7.00 vs 7.33 (1 of 3) |
- The torus helps by about half a contact, never hurts (0 of 30 pairs lower), and is harder to settle. Space matters far less than size: the forecast's failure (v0+87) stands.

### A fresh hunt (seed 2001, the record's own recipe) [LIT · call partly met]
- Called: below 254, around 245–252. Fresh 600 s: **−249**; cool continuation 120 s (`--quad --bigloops --thi 0.25`): **−251**; again: **−253**. Below 254 as called; one above the called range.
- **A new family:** it shares 38 of the record's 254 contact pairs (15%). Two unrelated lineages now sit at 253 and 254.
- I-13 torus referee 253 = Python mirror 253; threading readings: binding waste 48, closed 22 of 32 needed. **Sealed BOOK line 19** `torus_plain_family2 253` (judge `plain_judge.sh`, new: the I-13 torus referee for book.sh), read into READINGS_V0P1 line 19, link re-derived by I-13 SHA-256: CHAIN_MATCH 1.

**LEDGER v0+88:** about 18 calls. Runner: 840 s (one lineage). Rust: 36 + 10 torus ladders × 2 directions × 20M per K; 24 brute-force checks (12 open-equivalent on torus). I-13: shortage 15 runs, referee 2, readings 1, SHA 1. **Waste:** two builds run from the wrong folder (cargo picked the parent crate), rerun; a few calls to find how plain folds were judged before writing `plain_judge.sh`.

---
## v0+89 (2026-12-04): a geometry ceiling, a third lineage, splicing (dead), and a second family at 254

### Geometry ceiling (`geometry_floor.i13` + `geometry_floor.sh`) [LIT, open lattice only]
- **Derivation:** contacts = 3·nH − bHH − S/2 (face count). A set of k unit cells casts three shadows with areas a, b, c, and abc ≥ k² (each cell is fixed by its shadows' coordinates); every line through the set crosses its skin at least twice, so S ≥ 2(a + b + c) ≥ 6(abc)^(1/3) ≥ 6k^(2/3). In whole numbers: the smallest even S with S³ ≥ 216k². **Not valid on a torus**: a full line there has no skin (a 152-cell slab on the 8-torus has 144).
- **Checks:** an 8-bead all-sticky chain → ceiling 5, exactly the 2×2×2 cube's 12 edges less 7 chain links. A chain proven at 15: parity ceiling 29 → geometry ceiling 16.
- **Never below a proven best: 0 of 43.** Combined ceiling = proven best on 5 of 43. Mean overshoot of the ceiling: **2.12× (parity) → 1.29× (parity and geometry)**.
- **Rules out a perfect fold on 144 of 156 chains with no search** (146 together with the shortage count). The one chain with a perfect fold, the known-good and the open chain are not ruled out (geometry ceilings 12, 6, 20 against parity 4, 4, 13). I-13 = Python on 10 of 10.
- The 300-bead chain read on an open lattice: 297 (S ≥ 172); on the record's torus the bound says nothing.

### Third lineage (seed 3001, the record's recipe) [LIT]
- Fresh 600 s **−250** → cool **−251** → cool **−251**. A third family: shares 24 contacts with the record (10%), 31 with the newcomer (12%); 11 shared by all three.

### Splicing [DEAD] — tombstone `graveyard_splice.md`
- Families align on at most 12 of 300 beads. Legal children: 52 / 70 / 88 per pair, inside the chain 6 / 16 / 9; none above its better parent.
- Best inside-cut child (newcomer × third, 242) annealed cool to 254; **control: the unspliced newcomer, same anneal, same seed → the same 254 fold** (254 of 254 contacts shared); second seed 253.

### A second family at 254 [LIT]
- The newcomer's family, one more cool leg: **254**, sharing only 40 contacts (16%) with the original record. **Sealed BOOK line 20** `torus_plain_family2_254` (I-13 referee 254 = mirror 254), read into READINGS_V0P1 line 20 (binding waste 47, closed 22 of 32 needed), link re-derived by I-13 SHA-256: CHAIN_MATCH 1.
- **Two unrelated families now tie at 254**, a third stops at 251.

**LEDGER v0+89:** about 15 calls. Runner: 840 s (third lineage) + 3 × 120 s cool legs. Python: splice over 3 pairs (48 × 6 alignments each), geometry ceiling on 156 chains. I-13: geometry ceiling 13 runs, referee 2, readings 1, SHA 1. **Waste:** none caught.

---
## v0+90 (2026-12-04): a torus shadow ceiling, the third family's patience, and two more lineages — three summits at 254

### Torus shadow ceiling (`torus_shadow.i13`, `torus_shadow.py`) [LIT on small tori · DEAD for 301]
- **Called before computing:** the 8-torus holds a 152-cell slab with skin 144, so no shape-only bound can push the 300-bead ceiling below 311; the tool cannot touch 301.
- **Derivation:** along each axis, f full and p partial wrapping lines; a partial line crosses skin ≥ 2 times, full/empty 0: S ≥ 2(px + py + pz). L·f + p ≤ k ≤ L·f + (L−1)·p, f + p ≤ L². Shadows: k² ≤ Π(f + p) (holds on any product of sets). Minimise.
- **I-13 = Python on 7 of 7** (k = 1, 10, 16, 20, 64 on L = 4; 30 on L = 6; 152 on L = 8 in 6.5M steps). Sanity: 1 cell → 6; a full box → 0.
- **4-torus proven bests:** never undercut (0 of 31); beats parity on 22 of 31; combined ceiling exact on 3.
- **300 beads:** skin floor 68 → ceiling 349. Tombstone: `graveyard_torus_shadow_301.md`.

### Patience for the third family [LIT]
- Three more cool legs (3004–3006, 120 s each): **−251, −251, −251.** It does not reach 254. (Leg 3004 shared the cores with my I-13 runs for a few minutes: it got less search than the others.)

### Two more lineages (the record's recipe) [LIT]
| seed | fresh 600 s | cool 1 | cool 2 |
|---|---|---|---|
| 5001 | −246 | −249 | −249 |
| 6001 | −250 | −253 | **−254** |
- **Contact overlap, all five families:** 8–15% between any two.
- **Five independent lineages: three stop at exactly 254 (record, family 2, family 5), the others at 251 and 249. None above.** Read [AMBER]: 254 is either the true best or the wall this search recipe hits; the bracket stays 254–301.
- **Sealed BOOK line 21** `torus_plain_family5_254` (I-13 referee 254 = mirror 254), READINGS_V0P1 line 21 (binding waste 47, closed 26 of 32), link re-derived by I-13 SHA-256: CHAIN_MATCH 1.

**LEDGER v0+90:** about 13 calls. Runner: 3 × 120 s + 2 × (600 + 2 × 120) s = 34 min. I-13: torus shadow 7 runs (largest 6.5M steps), referee, readings, SHA. **Waste:** my I-13 runs overlapped one patience leg (it ran with less CPU); my guess that the 300-bead case wouldn't fit in I-13 was wrong (it did, at 6.5M).

---
## v0+91 (2026-12-04): not higher, depth — the −254 well: its notation, its profile, its axes, its cores

**His frame:** "it's elliptical and it's not higher, it's depth", with {{ x ; yz ; yz [ y ; xz ; xz ( z ; xy ; xy ) ] }}, the three zeros (Mandelbrot, Julia, the bridge), gravity, and homeostasis.
- **The notation is the shadow ceiling (v0+89/90), written exactly:** each axis with the plane it projects onto, counted twice (a line along x crosses the skin going in and coming out; those lines are counted by the yz shadow). Skin ≥ 2(|yz| + |xz| + |xy|).
- **"Depth" is right:** the score is an energy; −254 is a well's depth. Questions become: how deep, what shape, does it pull back.
- **"Elliptical":** the accepted name is the **principal axes** of the well (Jacobi space: rotate until the quadratic form is diagonal; contours become ellipses).
- **Homeostasis:** the well's **restoring pull** to its set point.
- **Concept flag:** the accepted Planck length is **1.616255 × 10⁻³⁵ m** (√(ħG/c³)); the figure given was 1.61658. In this model the counterpart is the one-cell lattice step, the smallest move there is [AMBER: analogy, no physical link claimed].
- **The three zeros:** c = 0, z = 0 is the super-attracting fixed point: everything inside the unit circle falls to 0, faster each step. The deepest well those maps have.

### The well's profile: kick and return (runner `--kick k`, cool 30 s, 2 seeds) [LIT]
| kicks (12-bead re-threads) | knocked to | best after |
|---|---|---|
| 1 | −237, −249 | **−254, −254** |
| 2 | −231, −238 | **−254, −254** |
| 4 | −185, −202 | −254, −248 |
| 8 | −182, −181 | −238, −244 |
| 16 | −143, −121 | −238, −236 |
| 32 | −125, −97 | −239, −234 |
- **Homeostasis, local:** 1–2 kicks always return to −254 (4 of 4); the rim sits near 4 kicks (1 of 2 returns); 8+ escape into neighbouring wells at −234…−244. Whether the return is the same fold is not recorded (the runner keeps the unkicked fold as its best); the depth is.

### The shape at the bottom: 60 low-heat snapshots (thi = tlo = 0.25) [LIT counts · AMBER reading]
- Contacts 249–254 (mean 252.7) while 9–40 beads sit off their record cells.
- **Principal axes of the wobble (Jacobi space), rms:** 3.57, 3.32, 2.01, 1.83, 1.62, 1.50…: two soft, nearly equal directions, then stiffer ones (axis 1 / axis 6 = 2.38; axis 1 carries 23% of all wobble). **Elliptical, not round.**
- **Bowl test:** deficit vs squared displacement, correlation 0.60; log-log exponent 0.68 on r² (1.0 = a parabola): the cost grows like r^1.36. **A flat-bottomed cup with a steep rim**, as the kick ladder says. AMBER: a lattice landscape is stepped, and this is one temperature.

### The cores as ellipsoids (`core_ellipse.i13` + `core_ellipse.sh`) [LIT]
- Gyration tensor of the sticky beads, unwrapped along the chain, diagonalised by **Jacobi rotations** in I-13 (square roots by Newton only). **Known-good:** a rotated diag(9, 4, 1) returns exactly 9, 4, 1 (off-diagonal 1.5e−16). numpy agrees on every fold.
| fold | depth | semi-axes (rms) | long / short | unwrapped span x, y, z (box 8) |
|---|---|---|---|---|
| record | 254 | 5.68, 2.80, 2.31 | 2.46 | 17, 17, 12 |
| family 2 | 254 | 5.05, 2.77, 1.75 | 2.88 | 13, 11, 17 |
| family 5 | 254 | 4.83, 3.46, 1.96 | 2.47 | 15, 12, 14 |
| family 3 | 251 | 6.26, 2.71, 2.24 | 2.79 | 21, 13, 13 |
| family 4 | 249 | 6.18, 2.19, 2.03 | 3.04 | 12, 25, 12 |
- **Every core is an ellipsoid (long axis 2.5–3× the short), and every core wraps the torus** (span > 8 on every axis). The two shallower families have one direction wrapping about three times (21, 25) and the longest long axes (6.2 vs 4.8–5.7 for the 254s) [AMBER: 5 folds].
- **Flag on my own measure:** a core that wraps the box has no single ellipse; these axes describe each core as its chain lays it down, not the well.

**LEDGER v0+91:** about 10 calls. Runner: 12 kick runs × 30 s + 60 s of snapshots. I-13: Jacobi ellipsoid 6 runs (≤ 30k steps). Python: PCA over 60 snapshots × 900 coordinates. **Waste:** none caught.

---
## v0+92 (2026-12-04): neighbouring wells, the floor at three heats, three 254 wells compared — and a correction

**Correction to v0+91:** "cost grows like r^1.36" is **not robust**. 19 of the 60 snapshots sit at exactly 254 (no deficit). Clamping them to 0.5 to take logs gave 1.36; dropping them gives 0.49 (`well_tools.py` re-check). Caught by me when the new tool disagreed. Replaced by a **binned profile** (mean deficit per quarter of distance, nothing clamped or dropped). "Flatter than a bowl" stands; the number does not. Issue 125 corrected on the rack.

Called before running: the flat floor holds at all three heats; the three 254 wells differ; most landings won't connect back.

### The record's floor at three heats (60 snapshots each) [LIT]
| heat | scores | beads off home | Jacobi axes (rms, top 4) | ax1/ax6 | profile r : mean deficit |
|---|---|---|---|---|---|
| 0.15 | 253–254 | 4–32 | 1.88 1.48 1.31 1.22 | 1.87 | 4.8:0.06 5.6:0 6.0:0 7.1:0.11 |
| 0.25 | 249–254 | 9–40 | 3.57 3.32 2.01 1.83 | 2.38 | 5.3:0.12 7.2:1.00 9.7:1.87 12.6:2.13 |
| 0.40 | 220–251 | 36–297 | 18.0 12.9 10.3 8.8 | 2.39 | 24.8:10.3 43.6:22.0 52.5:24.5 56.5:22.9 |
- **0.15: truly flat. 0.25: a terrace about 2 deep that levels off. 0.40: out of the well** (up to 297 beads off home). The call "holds at all three heats" fails at 0.40: there is no floor there to measure. **The ellipse holds at every heat** (ax1/ax6 1.9–2.4).

### Three 254 wells compared (heat 0.25) [LIT counts · AMBER reading]
| well | scores | beads off home | axes (top 4) | ax1/ax2 | far-quarter deficit | 2 shoves (thread 1) | 4 shoves |
|---|---|---|---|---|---|---|---|
| record | 249–254 | 9–40 | 3.57 3.32 2.01 1.83 | **1.07** | 2.13 | 254, 254 | 254, 248 |
| family 2 | 248–254 | 13–70 | 4.04 2.69 2.47 2.35 | 1.50 | 3.67 | 245, 252 | 249, 246 |
| family 5 | 246–254 | 13–70 | 3.87 2.63 2.35 2.28 | 1.47 | 3.00 | 254, 248 | 251, 249 |
- **Same depth, different shapes, as called.** The record's floor is the tightest, with two equal soft axes; families 2 and 5 have one dominant soft axis, wobble further and rise faster. The record is also the most forgiving under shoves. Earlier core ellipsoids (v0+91) also differ: long/short 2.46, 2.88, 2.47.

### Neighbouring wells (8 and 16 shoves from the record, 3 seeds each) [LIT]
| landing | contacts | shared with record | return (cool 60 s) | return shares with landing / record |
|---|---|---|---|---|
| 8 shoves | 246, 241, 237 | 63%, 56%, 54% | 247, 246, 244 | 91/63, 58/48, 63/44 |
| 16 shoves | 235, 241, 235 | 37%, 36%, 20% | 240, 246, 242 | 71/34, 83/34, 71/22 |
- **0 of 6 returns reach 254**: each settles in its own well (58–91% of its landing's contacts). At cool heat the neighbouring wells do not connect back. Landings share 10–47% with each other: distinct wells. 8-shove wells keep most of the record's contacts (a nearby valley); 16-shove wells keep a third.
- I-13 torus referee: all 12 folds legal, counts match.

**LEDGER v0+92:** about 11 calls. Runner: 6 kicks × 30 s, 4 snapshot runs × 60 s, 8 shove tests × 30 s, 6 returns × 60 s (≈ 17 min). I-13 referee 12 runs. **Waste:** none in runs; one published number (1.36) withdrawn.

---
## v0+93 (2026-12-04): the passes, the shaken neighbours, and a count of valleys

### A pulled walk (runner v0+22, `--pull TARGET W`) [LIT]
- A bonus W per contact shared with a target fold steers a walk between valleys; energy (plain contacts) is unchanged. The run reports the route's **peak** (its worst point) and the target contacts it ends with; a full recount at the end must agree (assert).
- **Flag:** one route's peak is an upper bound on the pass, not the pass itself.
- Build slips, both caught before any real run: the setup first read the sequence before the runner had set it (moved after); the report first printed every cycle (~14 MB in a 5 s test; moved to the end of the run). W = 1 barely moves (a lost contact cancels a shared one): W = 3 used.

### The passes (pull to the record, W = 3, 60 s, heat 0.25, 6 landings × 2 threads) [LIT for the completed route]
| landing | thread 1: peak, final, shared /254 | thread 2: peak, final, shared /254 |
|---|---|---|
| 16 shoves #1 (240) | −202, −240, 224 | −196, −220, 186 |
| 16 shoves #2 (246) | −200, −221, 180 | −201, −217, 185 |
| 16 shoves #3 (242) | −207, −221, 98 | −201, −207, 111 |
| 8 shoves #1 (247) | −221, −244, 218 | −226, −244, 218 |
| 8 shoves #2 (246) | −221, −227, 190 | **−222, −254, 254** |
| 8 shoves #3 (244) | −225, −235, 158 | −215, −224, 184 |
- **One route crossed all the way:** from the 246 valley to the record itself (254 contacts, every one of them the record's; I-13 referee: legal, 254). **That pass costs at most 32 contacts below the record (24 below the landing).** The other 11 routes did not arrive in 60 s; their peaks are not passes.

### Shaking the neighbours (warm-to-cool cycles, heat 0.5 → 0.1, 60 s) [LIT]
- **0 of 6 reached 254:** 241, 246, 243, 247, 246, 244, each still sharing 12–63% with the record (as before). I-13 referee: all legal, counts match.

### Counting the valleys (16 new shoves of 8 or 16 kicks + the 6 earlier landings) [LIT counts · AMBER total]
- **22 landings, 22 distinct valleys** (same valley = ≥ 70% shared contacts). Robust to the cutoff: 21 at 60%, 18 at 50%. The most any two landings share is 61% (median 19%).
- Depths 229–248; none at 254; their overlap with the record 12–82%.
- **No valley was found twice, so the total cannot be estimated, only bounded: far more than 22.** The country around 254 is rugged: almost every shove finds a new valley, and only an explicit pull has walked one back.

**LEDGER v0+93:** about 14 calls. Runner: 6 pulls × 60 s, 6 shakes × 60 s, 16 shoves × 30 s (≈ 20 min). I-13 referee 7 runs. **Waste:** one ~14 MB test output from the misplaced report (5 s run), and a build that would have crashed on the first real pull (caught in the smoke test).

---
## v0+94 (2026-12-04): lowering the pass, longer walks, and counting the valleys by recapture

Called before running: gentler pulls lower the pass but arrive less often; a repeat or two turns up.

### Lowering the pass (re-cross from the 246 valley, 120 s, 2 routes each) [LIT · nothing arrived]
| W | peak, final, shared /254 (thread 1) | thread 2 |
|---|---|---|
| 1.5 | −224, −234, 172 | −231, −238, 153 |
| 2 | −222, −229, 163 | −220, −234, 185 |
| 3 (new seed) | −221, −230, 180 | −223, −239, 163 |
- **0 of 6 routes arrived**, at any strength, with twice last turn's time. Last turn's one crossing (peak −222) looks lucky; its pass (≤ 32 below 254) stands as the only measured one. Gentler pulls did not produce lower peaks on routes that arrive, because none arrived. The call is untested, not confirmed.

### The other walks, given 120 s (W = 3) [LIT · nothing arrived]
- 16-shove #1: 186, 213 shared · #2: 194, 193 · #3: 128, 115 · 8-shove #1: 210, 217 · #3: 191, 155. **0 of 10 arrived.** No new passes. Peaks −194 to −227 are not passes (routes unfinished).

### Counting the valleys (`recapture.i13`; 59 landings of 8 kicks: 48 new × 10 s + 11 earlier) [counts LIT · total AMBER]
- **The count, derived:** n landings make n(n−1)/2 pairs; with N equally likely valleys a pair repeats with chance 1/N; seen R repeats, N ≈ n(n−1)/(2R); seen none, N ≥ n(n−1)/(2 ln 20) at 95% (unequal valleys only make repeats commoner, so it stays a lower bound). ln by its series in I-13 (ln 20 = 2.995732…, = Python).
- **Known-good (simulation, 2000 draws each):** true N = 50, 200, 800 → median estimates 50, 214, 856.
- **Correction:** last turn's reply said 22 shoves with no repeat meant "well above 200"; the bound is **N ≥ 77**.
- **The answer depends on the definition of "same valley":**
| same valley = sharing ≥ | repeated pairs (of 1711) | N |
|---|---|---|
| 80% | 0 | ≥ 571 (95%) |
| 70% | 1 | ≈ 1711 (95%: about 300 to 68,000) |
| 60% | 34 | ≈ 50 |
| 50% | 200 | ≈ 9 |
- **Why the loose cutoffs mislead:** every landing starts from the record and keeps about half its contacts, so two landings share contacts *through the record* even in different valleys. At the strict cutoffs the valleys number in the hundreds or more. Landing depths 228–253.
- **Read [AMBER]:** "how many valleys" needs a definition stronger than contact overlap, e.g. "a cool walk from one ends in the other".

**LEDGER v0+94:** about 11 calls. Runner: 8 pulled walks × 120 s, 48 shoves × 10 s (≈ 24 min). I-13: recapture 4 runs. Python: estimator simulation (6,000 draws), overlap counting. **Waste:** none in runs; one wrong bound in last turn's reply (corrected).

---
## v0+95 (2026-12-04): what a valley is — two definitions agree; short crossings never arrive

### Family resemblance removed (compare only contacts the record doesn't have) [LIT]
- Each landing's new contacts: 44–159 (about 44% of it). Overlap on new contacts only: **median 8%, highest 34%.**
- Repeats in 1,711 pairs: 1 at a 30% cutoff, **0 at 50% or stricter → at least 571 valleys (95%).** v0+94's "about 9" at 50% was entirely shared parentage: DEAD.

### Valleys as basins (`perfect`-free; runner quench) [LIT]
- **Definition:** a valley is a basin, where a cold walk ends. Each of the 59 landings cooled at heat 0.1 for 10 s; its best fold is its bottom; two landings share a valley if their bottoms are the same fold.
- Bottoms: 230–253 (mean 240.4); each gained only 1.5 contacts on average and kept 95% of its landing (landings were already near their bottoms).
- **No two bottoms are the same:** bottom-to-bottom overlap median 33%, highest 73%; 0 pairs at ≥ 90%. **At least 571 basins (95%)**, by `recapture.i13` (I-13 = 571.15).
- **The two definitions agree: at least 571 valleys lie within eight shoves of the record.**
- Deepest bottoms: two at **253** (sharing 69% and 81% with the record; 15% with family 2, 10–12% with family 5): close relatives of the record in separate basins one contact shallower. One at 250. I-13 referee: all legal, counts match. None of 59 bottoms is the record.

### A hundred short crossings, scaled to 40 walks × 2 routes (pull W = 3, 15 s, from the 246 valley) [LIT · DEAD as a method]
- **0 of 80 routes arrived**; best 237 of 254 shared; route peaks −210 to −227 (unfinished routes, not passes).
- **All crossings so far: 1 of 108 routes** (1 of 12 at 60 s; 0 of 16 at 120 s; 0 of 80 at 15 s). The one measured pass (≤ 32 below 254) stays a single sample. Short walks do not substitute for long ones.

**LEDGER v0+95:** about 9 calls. Runner: 59 quenches × 10 s + 40 pulls × 15 s (≈ 20 min). I-13: referee 3, recapture 1. Python: new-contact overlaps, basin comparison. **Waste:** none caught.

---
## v0+96 (2026-12-04): a new record, −255 — found by nudging a 253 basin

Called before running: the 253s rarely drop to 254; long walks find a second pass more often; nothing deeper than 254. **The first and third calls were wrong.**

### Nudging the two 253 bottoms (kick 1 or 2, cool 30 s, 3 seeds; then a 60 s patient leg) [LIT]
| bottom | 1 kick (thread 1, thread 2) | 2 kicks | patient leg |
|---|---|---|---|
| 10 (253) | 252 255 · **255** 247 · **255 255** | 242 **255** · **255** 252 · 244 **255** | **255** |
| 11 (253) | 253 246 · 253 254 · 253 253 | 253 253 · 242 253 · **255** 253 | 253 |
- **−255, a new record, one deeper than the −254 that stood since v0+51.** Runner −255 = I-13 torus referee (legal, 255) = Python mirror 255, on every 255 file checked.
- **From bottom 10:** 7 saved 255 folds, 6 distinct, all sharing ≥ 91% with each other: a 255 plateau. The sealed one shares 91% with bottom 10 and 70% with the old record: **a relative of the record, not a new family.**
- **From bottom 11:** a second, different 255 (69% shared with bottom 10's, 75% with the old record, 81% with its own bottom).
- **Sealed:** BOOK line 22 `torus_plain_255` (readings: binding waste 46 = 301 − 255, closed 28 of 32), line 23 `torus_plain_255_b`; both links re-derived by I-13 SHA-256 (CHAIN_MATCH 1). `archive/torus/best_255.json` = line 22's fold.
- **How it was found:** shoves (v0+92) → cold slides to basin bottoms (v0+95) → two bottoms at 253 → one or two kicks from them. Nudging a *near-relative's* basin went where five fresh lineages, three new moves, splicing and patience from −254 itself never did.

### Long walks home (pull W = 3, 300 s, from the 246 valley) [LIT · nothing arrived]
- Shared at the end: 228, 195, 215, 168 of 254. **0 of 4 arrived.** Overall: 1 crossing in 112 routes. No second pass.

### Shoving further (30 shoves of 16 kicks, each slid cold to its bottom) [LIT]
- Bottoms 224–243 (mean 232.8); **none at 254 or deeper**; 17–72% shared with the record; no two the same (highest 48%): at least 145 more valleys (I-13). Deep valleys sit near the record, not far out.

**LEDGER v0+96:** about 12 calls. Runner: 12 nudges × 30 s, 2 patient × 60 s, 2 long walks × 300 s, 30 × (10 + 10) s (≈ 30 min). I-13: referee 4, readings 2, SHA 2, recapture 1. **Waste:** none caught. **The bracket is now 255–301.**

---
## v0+97 (2026-12-04): the 255 plateaus, why the nudge worked, and the road again from 255

Called before running: the plateau holds tens of 255s; lower bottoms rarely or never reach 255; 256 possible but unlikely.

### The 255 plateaus (60 snapshots at heat 0.15 from each sealed 255) [LIT]
- From line 22's fold: 51 of 60 at 255, **21 distinct contact sets**, none above 255 (range 254–255). From line 23's: 48 at 255, **5 distinct**, range 252–255. With v0+96's: **29 distinct 255s.**
- Within a plateau every pair shares ≥ 95%; across them at most 71%: **two separate plateaus.**

### Why nudging the 253s worked [LIT counts · AMBER reading]
- **Controls,** same protocol (1 or 2 kicks, cool 30 s, 2 seeds × 2 threads) on three lower bottoms of the same 59: **250 → best 251; 246 → 248; 240 → 243. None reached 254.**
- Static: the two winners ranked 1st and 2nd of 59 by depth; by overlap with the old record only 14th (70%) and 2nd (82%); the most record-like bottom (#56, 82%) sat at 248. I-13 readings: winner bottom 10 had the most closed beads (30; bottom 11: 25; controls 21–24) and the least binding waste (48 vs 51–61).
- **Read:** a nudge usually buys one or two contacts, so it breaks the record from bottoms already within about two of it. But see the road below: once, a 250 bottom reached 255.

### The road again, from 255 (30 shoves of 8 kicks → cold slide → nudge the 2 best bottoms) [LIT]
- Bottoms 231–250 (best five: 250, 248, 247, 247, 247); no 253s this time.
- Nudging the 250 (road bottom 15): 253, 247 · 249, 246 · 253, **255** · 251, 253; the 248 (bottom 20): 246–251. **No 256.**
- **The 255 it found is a third distinct 255:** at most 77% like any of the 29 known (74% / 60% with lines 22 / 23). Runner = I-13 referee = mirror = 255. **Sealed BOOK line 24** `torus_plain_255_c`, read into READINGS_V0P1, link re-derived by I-13 SHA-256: CHAIN_MATCH 1.
- So the 250 → 255 jump happened once in 8 threads here, against 0 of 8 for the 250 control: nudges are usually small but not always.

**LEDGER v0+97:** about 11 calls. Runner: 2 × 60 s snapshots, 12 control nudges, 30 × 20 s road, 8 road nudges (≈ 22 min). I-13: threading 5, referee 1, readings 1, SHA 1. **Waste:** the road's top-5 bottom list went to stderr and was never printed; recomputed from the files.

---
## v0+98 (2026-12-04): patience on the 255 plateaus, how rare the jump is, and what makes a 255

Called before running: no 256; the jump to 254+ happens mainly from 251–252, rarely from 247–249.

### Patience on the three 255 plateaus (120 s cool leg + two 1-kick nudges each) [LIT]
- Patience: 255, 255, 255. Nudges (2 threads each): 255 250 · 255 255 | 254 244 · 245 255 | 254 255 · 250 255. **No 256.** Each plateau returns to 255; none drops further.

### How common the five-point jump is (every bottom on file at 247–252: 11 bottoms, 247–250; 2 kicks, 2 seeds × 2 threads) [LIT]
| start | tries | best | 254+ | mean gain |
|---|---|---|---|---|
| 250 | 8 | 253 | 0 | +0.2 |
| 249 | 12 | 250 | 0 | −3.4 |
| 248 | 8 | 253 | 0 | +0.1 |
| 247 | 16 | 250 | 0 | −0.9 |
- **0 of 44.** With v0+97: **1 try in 60 from a bottom at 250 or below has reached 255** (under 2%). The call is half met: rare from 247–249 (none); untested from 251–252 (no bottoms on file there).

### What makes a 255 (3 sealed 255s vs 3 sealed 254s) [LIT counts · AMBER reading]
| fold | binding waste | closed | core axes (rms) | unwrapped span x, y, z |
|---|---|---|---|---|
| 255 line 22 | 46 | 28 | 3.88, 2.79, 1.49 | 17, **9**, 12 |
| 255 line 23 | 46 | 27 | 3.90, 2.79, 1.34 | 14, **9**, 12 |
| 255 line 24 | 46 | 27 | 3.87, 2.83, 1.50 | 17, **9**, 12 |
| 254 record | 47 | 26 | 5.68, 2.80, 2.31 | 17, 17, 12 |
| 254 family 2 | 47 | 22 | 5.05, 2.77, 1.75 | 13, 11, 17 |
| 254 family 5 | 47 | 26 | 4.83, 3.46, 1.96 | 15, 12, 14 |
- **All three 255 cores are more compact:** long axis 3.87–3.90 against 4.83–5.68, and in one direction they span only 9 cells, barely past the 8-cell box: **they hardly wrap that way.** Every 254 core spans 11–17 in all three. They also close a little more (27–28 against 22–26).
- 141 contacts appear in all 30 known 255s; 134 of them are in the old record (its heritage), 29 in family 2, 20 in family 5. Chain gaps of that shared core: 47 short (< 20), 42 mid, 52 long (≥ 100).
- **Read [AMBER]:** three against three; the 255s may share compactness because all three descend from the record's neighbourhood. A wider test needs 255s from other families.

**LEDGER v0+98:** about 10 calls. Runner: 3 × 120 s, 6 nudges, 22 jump nudges × 30 s (≈ 20 min). I-13: threading 6, core ellipse 6 (alongside the runs: mild CPU sharing). **Waste:** none caught.

---
## v0+99 (2026-12-04): a new record, −256 — from a gentle shove off the first 255 plateau

Called before running: a 255 from family 2 or 5's road at most 254; gentle shoves give some 251–252 bottoms; steering by closed beads does not make 256. **The third call held; the record came from the second experiment instead.**

### A 255 from another family? (the road that worked, from family 2 and family 5: 15 shoves of 8 kicks → cold slide → nudge the 2 best bottoms) [LIT · no]
- Family-road bottoms 250 and below (best six: 250, 248, 246, 245, 245, 244). Family 2's nudges: 243–249. Family 5's best bottom (f5_12): **254** in 4 of 8 threads, never 255. **No 255 outside the record's family: the "tighter" test stays open** (AMBER).

### Bottoms at 251–252 (24 gentle shoves of 4 kicks from the first 255, cold slide, nudge every bottom ≥ 251 with 2 kicks) [LIT]
- Bottoms: 255, 255, 254, 253, 253, 252, 252, 251, 251, 250 ×3 … 237. Gentle shoves mostly don't escape the plateau.
- Nudges, 2 seeds × 2 threads: from **252**: 254 254 · 248 243 | 253 253 · 252 247 — best 254; from **251**: 252 244 · 253 252 | 250 251 · 251 252 — best 253; from 253: 255 once in 8; from 254: 255 in 2 of 4. **The jump to 255 needs a start of 253 or more; from 251–252 the best is 254.**
- **And the record:** gentle shove #22 (4 kicks, 10 s, from the first 255) settled at **−256**. Runner −256 = I-13 torus referee (legal, 256) = Python mirror 256 = I-13 threading (binding waste 45 = 301 − 256; derived and direct counts agree). It shares 94–95% of its contacts with the first 255 plateau: **that plateau's edge, one deeper.**
- **Sealed BOOK line 25** `torus_plain_256` (readings: closed 28 of 32), link re-derived by I-13 SHA-256: CHAIN_MATCH 1. `archive/torus/best_256.json`.
- Next door, a first look: a 120 s cool leg from 256 holds at 256; 6 gentle shoves reach 256 once, nothing deeper.
- Core: axes 3.87, 2.78, 1.48; unwrapped span 17, 9, 12: the same compact, barely-wrapping shape as the 255s.

### Steering by closed beads (`--noble 0.5`, 120 s from the first 255, the local stand-in for compactness) [LIT · as called]
- Both runs keep 255 with 29 closed beads; their folds share 95% with the first plateau. No 256.
- **Flag:** on the torus, less skin *is* the score (C = 383 − S/2); the 255s' real difference (unwrapped span) is not local, so it cannot be rewarded move by move.

**LEDGER v0+99:** about 13 calls. Runner: 30 family shoves + slides, 16 family nudges, 24 gentle shoves + slides, 18 near nudges, 2 noble × 120 s, then 120 s + 6 shoves from 256 (≈ 45 min). I-13: referee, threading, readings, SHA, core ellipse. **Waste:** my scripts' bottom lists went to a log they never reached (twice); depths recomputed from the files. **The bracket is now 256–301.**

---
## v0+100 (2026-12-05): no 257; a second 256 on the same plateau; the other plateaus and family 5 have no deeper edge

Called before running: (A) no 257 from 24 gentle shoves of the 256, ~70% sure; (B) the 255b and 255c plateaus give 256 at most once between them; (C) family 5 holds at 254, no 255. **All three held.**

Same recipe for all three: gentle shove (4 kicks, 10 s, `--thi 0.25`), cold slide to the bottom (10 s at 0.1), then nudge the 3 best bottoms with 2 kicks, 2 seeds × 30 s. Archive: `archive/torus/well10/`.

### (A) Gentle shoves from 256 (24) [LIT · no 257]
- Bottoms: **256**, 254, 253, 252, 250, 249, 248, 247 ×2 … 232. Nudges from 256: 256, 248; from 254: 248, 254; from 253: 253, 253.
- **The 256 that came back is a different fold:** 246 of its 256 contacts are the record's. Runner = I-13 referee (legal, 256) = mirror 256. **Sealed BOOK line 26** `torus_plain_256_b`; READINGS line 26 identical to line 25 (binding waste 45, closed 28 of 32). Core axes 3.87, 2.79, 1.48: the record's shape. `archive/torus/best_256b.json`.
- With v0+99's 6 shoves: **0 deeper in 30.** I-13 edge meter: a deeper edge here is below **9.5%** per shove (95%).

### (B) Gentle shoves on the 255b and 255c plateaus (12 each) [LIT · no deeper edge]
- 255b: bottoms 255, 254, 251, 250 ×2 … 240; the 255 shares 251 of 255 contacts with 255b (the same plateau, back where it began). Nudges: 255, 250, 254, 254, 251, 250.
- 255c: bottoms 254, 249, 248 ×2 … 234; nudges 254, 255, 249, 244, 247, 249.
- **0 of 24 went deeper.** Across all three 255 plateaus: 1 deeper in 48 shoves (rate 2.1%; I-13: below 6.1% if it were zero). **Only the first plateau has shown a deeper edge so far** (AMBER: 12 shoves each cannot tell a 4% plateau from a 0% one; the bound at 12 is 22%).

### (C) Gentle shoves around family 5's 254 (24, from `hunt/cool6003.json`) [LIT · no 255]
- Bottoms: 253, 253, 252, 251 ×3, 250 ×3 … 234. **None came back to 254.** The 255-family plateaus gave back their own level 1–2 times in 12–24 shoves; family 5 gave it back 0 times in 24.
- Nudges from the 253s: 251, 251, 254, 250; from 252: 243, 252. Best 254.
- **Read [AMBER]:** family 5's 254 sits in a narrower well than the 255/256 plateaus: a 4-kick shove usually cannot find its way back. That fits "tight waist" as narrow, not just compact; it does not test whether family 5 can go deeper.

### New I-13 instrument: `edge_rate.i13` + `edge_rate.sh NS HS` [LIT]
- Deeper landings HS out of NS shoves: rate HS/NS, and if none, the 95% ceiling 1 − exp(ln 0.05 / NS) (ln by the atanh series, exp by its series). It matches Python at NS = 24: 0.1173461561549.
- Known-bad: HS = 5, NS = 3 must and does raise SANE = 0.

**LEDGER v0+100:** about 22 calls. Runner: 72 shoves + slides (1,440 runner-s), 24 nudges (720 runner-s), on 2 cores. I-13: edge meter ×7, referee, threading, readings, core ellipse. **Waste:** my first launch ran under `sh` (no shebang; `export -f` failed) and I waited on it for one full poll before checking. **The bracket stays 256–301; there are now two 256 folds.**

---
## v0+101 (2026-12-05): the 256 plateau mapped: at least 14 folds, one connected tableland, no way down from it yet

Called before running: (A) the twin has no 257 either, ~75%; (B) cool walks find at least 5 distinct 256 folds; (C) family 5 still tops out at 254. **All three held.** Archive: `archive/torus/well11/`; one copy of each distinct 256 in `archive/torus/plateau256/F00–F13.json`.

### (B) Census by cool walks (8 × 30 s from each 256, `--thi 0.1 --tlo 0.1`, 6 snapshots each) [LIT]
- **All 96 snapshots are at exactly 256**, and every walk's best is 256: at this heat the walks never leave the plateau, and never go deeper.
- **13 distinct 256 folds** (distinct by contact set, so a fold slid around the torus counts once). The record is F0 and the twin is F5, and walks from **either** start visit **both**: one connected tableland, not two.
- Every census fold shares ≥ 242 of its 256 contacts with the record.
- **I-13 recapture** on the 16 walk endings (9 repeated pairs out of 120): N ≈ **13.3**, against 13 seen. Visits are uneven (F0, F2 and F3 are common), which makes this estimate run low; the twin's shoves found a **14th** (below). Read: about 14 or a few more [AMBER]. `plateau_census.py SCORE DIRS…` is the new Python tool.

### (A) Gentle shoves of the twin (24 × 4 kicks, slide, nudge the 3 best) [LIT · no 257]
- Bottoms: **256 ×7**, 252, 251 ×4, 249 … 236. The seven 256s are census folds F3 ×2, F12, F4, F1, F7, and **one new (F13)**. Nudges: 256, 255, 253, 250, 244, 245.
- **The twin comes home 7 times in 24; the record came home 1 time in 30.** Read [AMBER]: the twin sits nearer the middle of the tableland, the record nearer its rim.
- With the record's 30: **0 deeper in 54 shoves of the plateau.** I-13 edge meter: a deeper edge is below **5.4%** per shove (95%).

### (C) Family 5: strong shoves out, then gentle ones (12 × 8 kicks; the 4 best bottoms × 6 gentle shoves; nudge the 3 best) [LIT · no]
- Strong-shove bottoms: 249, 247, 246, 244 … 234. Gentle-stage bottoms: 248, 246, 245, 244 ×3 … 232. Nudges: 237–249.
- **Leaving the hole made things worse:** nothing came back above 249. Family 5's 254 is a narrow pit, and the land around it is low.

**LEDGER v0+101:** about 12 calls. Runner: 24 + 12 + 24 shoves with slides (1,200 runner-s), 16 walks × 30 s (480), 12 nudges × 30 s (360), on 2 cores. I-13: recapture, edge meter ×2. **Waste:** none caught. **The bracket stays 256–301; the floor is a tableland of at least 14 folds.**

- **Addendum v0+101 (same day):** 234 of the record's 256 contacts are held by all 14 plateau folds; the remaining 22 are the ones that shuffle as you cross the tableland. [LIT]

---
## v0+102 (2026-12-05): the plateau is bigger than we said (correction); its edges slope down through one region of the fold; still no 257

Called before running: (A) warm walks leave the plateau, mostly stepping to 255, and break contacts from the shuffling set, ~60%; (B) no 257 from the folds nearest the record, ~80%; (C) the shuffling contacts cluster in one region, ~65%. **All three held. One published claim did not (correction below).**

### CORRECTION to v0+101 and rack Issue 146 [DEAD]
- "About 14 folds" and "surveyed end to end" were wrong. Warm walks found **20 more 256 folds**, none among the 14: **at least 34**. The cool walks never left 256, so they and the repeat count only saw one patch. Tombstone: `graveyard_cool_census.md`. The 20 are archived as `plateau256/N00–N19.json`.
- All 34 still share **229** contacts (the 14 shared 234). The new folds share 238–251 contacts with the record.

### (A) Warm walks (4 × 30 s from each 256 at heat 0.18 and at 0.25, 10 snapshots each) [LIT]
- All 16 walks dip below 256 and come back to 256; every walk's best is 256. **None went deeper.**
- First step down off 256 (15 walks seen stepping): to **255 ten times, 254 five times**.
- **Which contacts break first** (lost since the walk's last 256 snapshot): 84 from the shuffling set (45 contacts across the 14 folds), 32 from the shared core (234), 3 from outside both. **Per contact, shuffling contacts break about 14 times as often as core ones** (1.87 against 0.14). The plateau's edges slope down through the same region where it shuffles.
- At heat 0.25 one walk (a4) went through 9 new 256 folds in a row: a separate patch.

### (B) Gentle shoves from the folds nearest the record (F11, F01, F07: 8 each, 4 kicks) [LIT · no 257]
- Bottoms: 256 ×4 (F5, F3, F2 and a new N4), 255, 254, 252 ×2 … 240. Nudges: 256, 256, 256, 250, 248, 241.
- **0 deeper in 78 shoves of the plateau.** I-13 edge meter: below **3.8%** per shove (95%).

### (C) Where the shuffle lives: new I-13 meter `shuffle_cluster.i13` + `shuffle_cluster.sh FOLD "beads"` [LIT]
- The record's 22 shuffling contacts involve **30 sticky beads**, from **10 separate stretches of the chain** (12–17, 38, 112–119, 130–144, 158–166, 219–228, 254–258, 266, 276–279, 289–293).
- Mean torus distance between those beads, over the mean for all sticky beads: **RATIO 0.859** (I-13 = Python to 13 digits). Controls: random beads 1.002, one tight block 0.714.
- Fair null (the beads of 22 random contacts from the same fold, because contacts come in touching pairs): 1 in 2,000 as tight (p ≈ 0.0005). **The shuffle sits in one region of space, gathered from all along the chain.**
- Fix along the way: the first version ran 60 square-root steps per pair and hit the VM's 8-million-step cap; 8 steps from (x+1)/2 is exact enough for distances ≤ 7.

**LEDGER v0+102:** about 16 calls. Runner: 16 warm walks × 30 s (480 runner-s), 24 shoves with slides (480), 6 nudges × 30 s (180), on 2 cores. I-13: shuffle meter ×3 (after one step-cap failure), edge meter. Python: 2 null tests × 2,000 draws. **Waste:** the step-cap run. **Caught by a control:** the bead-pair null, which tightened the comparison from "below all 2,000" to "1 in 2,000".

---
## v0+103 (2026-12-05): the plateau counted again (at least 47, warm walks near saturation); freezing the core gives 256, never 257; fresh starts land far away

Called before running: (A) warm walks will not saturate; the unseen-count estimate ≥ 60, ~60%; (B) freezing the 229 core contacts gives no 257 but new 256 folds, ~85%; (C) fresh starts do not reach 256 and share under 60% of the record's contacts, ~80%. **(A) missed. (B) and (C) held.** Archive: `archive/torus/well13/`; new folds `plateau256/M00–M12.json`.

### Runner v0+23: `--pull FILE.keys W` [LIT]
- A pull target ending in `.keys` is read as a plain list of contact keys (i·1000 + j). With W = 1000, breaking one costs 1000: a freeze. `archive/torus/core229.keys` holds the 229 contacts shared by all 34 folds.
- The runner's own end-of-run recount held: 229 of 229 in all 12 frozen runs.
- **A control that was silent, caught:** the W = 0 control also printed "229 of 229". That number is never updated when W = 0, so it proves nothing. A recount in Python of the control's snapshots found **224**: unfrozen, the core does break. The freeze is real; the runner's printout at W = 0 is not a control. [LIT]

### (A) Warm walks until they repeat (16 more × 60 s at heat 0.25, 20 snapshots, from 8 different plateau folds) [DEAD as called]
- With v0+102's 16 walks: 32 walks saw **36** distinct 256 folds. Seen by 1 walk: 10; by 2: 8; by 3: 7; by 4: 4; up to 9 walks. No walk went above 256.
- **New I-13 meter `unseen.i13`** (`unseen.sh M SOBS Q1 Q2`): rare folds met 0, 1 and 2 times stand roughly 1 : x : x²/2, so unseen ≈ (M−1)/M · Q1²/(2·Q2). Here: **unseen ≈ 6.05, total ≥ 42.05**. Known-bad: Q1 + Q2 > SOBS raises SANE = 0 (it does). I-13 = Python.
- **The estimate is a floor, and it is already beaten:** with the frozen-core walks, **47 distinct 256 folds are known**. Warm walks reach one part of the plateau well (singletons only 28%); other parts need other moves. The prediction of ≥ 60 was wrong for the warm-walk part, and the true total is still open [AMBER].
- **All 47 hold the same 229 contacts**, including the warm-walk folds that were never forced to.

### (B) Search inside the shuffling region (core frozen; 3 × 60 s from each of F00, F05, N04, N10; heat 0.3 → 0.15) [LIT · no 257]
- Every run ends at 256; route lows 250–253. **31 distinct 256 folds, 8 of them new. Nothing above 256.**
- Read [AMBER]: with the 229 fixed, the ~70 contacts' worth of room left over cannot be arranged past 256 by these moves. A 257, if one exists, has to break the core.

### (C) Fresh starts (12 × 60 s from the straight chain, then a 10 s cold slide) [LIT · far away, not deep]
- Bottoms 243 at best (243, 240, 239 …). They share **20–33** contacts with the record and keep 19–32 of the core. **Different folds entirely, but 13+ below the plateau.**
- Read: 60 s from scratch is far too short to say whether a separate 256 family exists. This only shows where the fresh runs land, not what lies there [AMBER].

**LEDGER v0+103:** about 15 calls. Rust: one flag (built once). Runner: 16 warm × 60 s, 13 frozen × 60 s, 12 fresh × 70 s (2,620 runner-s) on 2 cores. I-13: unseen meter ×3, edge meter. **Waste:** one analysis call ran past its 120 s window and had to be collected. **Caught by a person (me) and a control:** the W = 0 printout that looked like a control and was not.

---
## v0+104 (2026-12-05): the core cannot be opened and refilled; the surface is buried in plain beads; fresh starts reach 251 elsewhere; 256 is not a Fibonacci number

Called before running: (A) releasing the slice nearest the shuffling region allows movement but no 257, ~75%; (B) 10-minute fresh starts reach 252–255, not 256, sharing under 40% with the record, ~70%; (C) no empty cell anywhere touches 3 or more sticky beads, ~60%. **(A) held but tested less than meant (see below); (B) missed low (251); (C) held for the record and fails for some other plateau folds.** Archive: `archive/torus/well14/`.

### Runner v0+24: the pull is counted whenever a target is set [LIT]
- Was: the shared count moved only when W > 0, so v0+103's W = 0 control printed a constant. Now a W = 0 run counts without steering (control from the record at heat 0.3: 226 and 228 of 229, honest), and W < 0 pushes the target contacts apart. The end-of-run recount assert passes in every run.

### (A) Releasing and breaking the core, one slice at a time [LIT · no 257]
- The 229 core contacts, ordered by distance from the shuffling region's centre on the torus, cut into 6 slices of 38–39 (`core_minus_sN.keys`, `slice_sN.keys`).
- **Released** (the other ~191 frozen; 2 × 60 s per slice, heat 0.3 → 0.15): every run ends 255–256, 7 new-or-old 256 folds per slice, 1 new 256 overall. **But the released contacts never broke** (38 of 38 held, one snapshot 37): released is not opened, so this tested nothing new.
- **Broken** (15 s with the slice pushed apart, W = −2, then 45 s free refold): the slice opens fully (0–1 of 38 left), the fold drops to **227–239**, and refolding reaches **235–249, never back to 256**. Slices 0–1 (nearest the shuffling region) recover best (249, 249); far slices 235–246. Two runs per slice: a hint, not a trend [AMBER].
- Read: the core is a deep commitment. Opening any 38 of it costs 17–29 contacts that a minute of refolding cannot win back.

### (C) Where the open faces point: new I-13 meter `face_room.i13` + `face_room.sh FOLD [CLAIM]` [LIT]
- The record's 254 open sticky faces (the face identity's S, so C = 383 − 254/2 = 256; IDENTITY_HOLDS = 1): **37 face empty cells, 217 face plain beads.** The open surface is 85% buried under plain beads.
- The 30 shuffling beads carry 50 of the 254 (5 to empty, 45 to plain): their fair share, not more.
- Empty cells by sticky neighbours: 181 with none, 25 with one, 6 with two, **none with three or more**. A sticky bead dropped into any empty cell can make at most 2 contacts. I-13 = Python cell for cell.
- Known-bad: claiming 257 for the same fold breaks the identity (IDENTITY_HOLDS = 0).
- Other plateau folds: F05 has 36 faces to empty (pockets ≤ 2); N04 has 42 (one pocket of 3); M00 has 38 (a **pocket of 4, beside the shuffling region**); N10 has 40 (a pocket of 3). They are still 256: a pocket only pays if a sticky bead can reach it without losing as much. **Why 256 caps it [AMBER]:** gaining a contact needs plain beads to move out of the way: many-bead moves, not single-bead ones.

### (B) Long fresh starts (4 × 600 s from the straight chain, then 20 s cold) [LIT · 251]
- Bottoms **251**, 244, 243, 242. They share 23–32 contacts with the record, 20–33 with family 2 and family 5, and **29–42 with each other**: four different regions, none near the known ones, none at 256 yet.

### The question asked: "is the 256 a Fibonacci sequence of a box 1131 with a toroid 1121 inside?" [256 = Fibonacci: DEAD; arithmetic: LIT]
- **Flag (concept):** in this model the torus is not inside a box. It *is* the box, an 8 × 8 × 8 box whose opposite faces are glued together, so a bead leaving one face comes back in on the other.
- New I-13 meter `zeckendorf.i13` (any whole number is exactly one sum of non-neighbouring Fibonacci numbers). I-13 = Python:
  - 256 is **not** a Fibonacci number (233 and 377 are its neighbours); 256 = 233 + 21 + 2.
  - 1131 = 987 + 144 (two terms). 1121 = 987 + 89 + 34 + 8 + 3 (five). 383 = 377 + 5 + 1. 127 = 89 + 34 + 3 + 1.
  - 512 needs six terms, more than the meter holds; it says so with REST = 1 instead of answering wrong.
- What does hold: the box side, 8, is a Fibonacci number, and 256 is exactly half of the box's 512 cells. **That half is a coincidence:** the count comes from the face identity, 256 = 383 − 254/2, and the record's 254 open faces have nothing to do with 512. Change the bead count and the half disappears while the identity still holds.

**LEDGER v0+104:** about 22 calls. Rust: one fix (built once). Runner: 12 released × 60 s, 12 broken × 60 s, 4 long × 620 s (4,000 runner-s) on 2 cores, with the two batches overlapping for part of the time. I-13: face room ×6 (incl. the known-bad), Zeckendorf ×8 (after one name clash with a built-in, `big`). **Waste:** the released-slice runs answered a question I had not meant to ask; one I-13 name clash.

---
## v0+105 (2026-12-05): lifting the blanket fails like aim; the blanket was smaller than we said (correction); a 10-minute refold reaches 253; the 251 region holds at 251

Called before running: (A) lift reaches no 257, same wall as aim, ~80%; (B) a 10-minute refold gets a pried slice back to 253–255, not 256, ~60%; (C) the 251 region climbs to 253–254, not 256, ~70%. **(A) and (B) held; (C) missed (251).** Archive: `archive/torus/well15/`.

### CORRECTION to v0+104 and rack Issue 153 [DEAD]
- "217 of 254 open faces pressed on plain beads: 85% buried; one bead at a time will not do it" overstated the blanket. **156 of those 217 are the chain's own sticky–plain links**: the plain bead is the sticky bead's chain neighbour, and no fold can move it away. I-13 `face_room_v0p1` counts them directly: 156, equal to the sequence's 156 sticky–plain links. **Liftable: 61. Avoidable open faces in all: 98 (37 to air, 61 liftable).**
- This is fixed by the identity, not by the fold: open faces S = 2(383 − C), forced = 156, so **avoidable = 610 − 2C**. At 256: 98. **A 301 fold needs avoidable = 8.**

### (A) Runner v0+25 `--lift P` [DEAD · tombstone `graveyard_lift.md`]
- Six 120 s runs (record at 0.25 ×2 and 0.35 ×2, F05 at 0.25 ×2): every best 256. Live: ~7M proposed, 1 in 5 walks through, all of those move a bead, ~4% kept, 1.5 beads per kept move.
- **Waste caught by a control:** the first six "lift" runs passed `--lift 0.3` as one quoted word that split in transit; the runner saw `--lift` with no value and ran without it. Caught because a live room-type move prints a `room:` line, and none appeared. Those six are plain controls (all 256); rerun properly.

### (B) A pried slice given 10 minutes (15 s pushed apart, then 600 s free, heat 0.25 → 0.1) [LIT]
- Slice 0 (nearest the shuffling region): back to **253**, rebuilding only 13 of its 38 contacts. Slice 5 (farthest): **248**, 11 of 39.
- With 45 s these slices reached 249 and 245: ten minutes buys 3–4 contacts, and the fold rebuilds a *different* slice, not the old one.

### (C) The 251 region (fresh start long_4: 12 shoves of 8 kicks + 12 of 4, cold slides, nudge the 4 best) [LIT · no climb]
- Bottoms: 251, 251 (back home), 247, 246, 245 … 228. Nudges: 251, 250, 249, 248, 247, 245, 244, 238. **The road that took 253 → 256 finds nothing from 251.**

**LEDGER v0+105:** about 18 calls. Rust: one move (built once). Runner: 2 × 615 s pry, 6 lift × 120 s (+ 6 wasted × 120 s), 24 shoves with slides, 8 nudges (≈ 3,600 runner-s) on 2 cores. I-13: face room v0+1 (the forced/liftable split). **Waste:** the six lift runs without lift (720 runner-s). **Caught by a person (me):** my own overstated blanket.

---
## v0+106 (2026-12-05): moving single beads can add at most 3 contacts; rebuilt from scratch, the shuffling region comes back to 256; four more distant regions, none deep

Called before running: (A) rebuilding the shuffling region from scratch gives 255–256, not 257, ~75%; (B) the binding colour's wasted faces mostly sit alone, no cell collects 3+, ~55%; (C) 10-minute fresh starts reach 248–252, each in a new region, ~70%. **(A) held. (B) half held: mostly alone (32 of 38 cells), but one cell does collect 3. (C) held on new regions, but the depths ran low (248, 248, 247, 243).** Archive: `archive/torus/well16/`; 2 new 256 folds `plateau256/R00–R01.json` (49 known).

### (B) Counting the 98, by colour: new I-13 meters `pocket_colour.i13` and `single_room.i13` [LIT · the bound AMBER]
- **First principles:** the 8-torus can be coloured like a chessboard, and a cell's six neighbours all have the other colour. So every face pointing into a cell comes from one colour, and a contact always joins the two colours. **A wasted face closes only when a sticky bead of the other colour comes to sit in the cell it points at.**
- `pocket_colour` on the record: binding colour **45** wasted faces into **38 cells** (32 with one face, 5 with two, 1 with three); other colour 53 into 43 (35/6/2). **45 and 53 match the threading meter's binding and other waste exactly**, by a separate route. 45 + 53 = 98 = 610 − 2·256 (AVOID_HOLDS = 1; a false claim of 257 gives 0). I-13 = Python cell for cell.
- **Fillers:** the sticky beads that could fill the binding cells (the other colour) hold 1 contact (2 beads), 2 (9), 3 (29), 4 (36), 5 (1). None holds 0.
- A filler moved into a cell of k faces closes k and breaks its own c: net **k − c**. `single_room` pairs the richest cells with the poorest fillers (an exchange argument shows that's best) and keeps the positive gains: **at most +3 (to 259) by moving single beads**, even ignoring the chain and any plain bead in the way. Known-good: one free filler beside a 3-face cell gives +3. Known-bad: a negative count raises SANE = 0.
- **32 of the 45 binding faces sit alone in their cell, and no single filler can close one at a profit** (k = 1, every c ≥ 1). Reaching 301 means closing all 38 cells together. It is a collective rebuild or nothing.

### (A) Rebuild, not repair (core frozen at W = 1000; 300 s from the record, heat 1.2 → 0.1) [LIT · no 257]
- The heat really erased the region: the record's 27 non-core contacts fell to **4, 5, 6 and 12** at their lowest. Route lows 244.
- **All four rebuilt to 256 and no further.** 2 new 256 folds turned up along the way.
- The saved "best" of a run that starts at 256 is the start (best only moves on a strict improvement), so new folds were counted from snapshots.

### (C) Four more 10-minute fresh starts [LIT · far, not deep]
- Bottoms **248, 248, 247, 243**. They share at most 48 contacts with any earlier fresh start, family 2, family 5 or the record, and 26–40 with each other: four new regions. With v0+104's: **8 long fresh starts, 8 different regions, best 251.**

**LEDGER v0+106:** about 17 calls. Runner: 4 rebuilds × 300 s, 4 fresh × 620 s (3,680 runner-s) on 2 cores. I-13: pocket colour ×2 (incl. the known-bad), single room ×3. **Waste:** two polls that ran out before the last fresh starts finished (they started late in the queue).

---
## v0+107 (2026-12-05): the record is 12-window optimal (15.9 million re-threadings, none better); none of the +3 survives with the chain attached; half the fold cannot be rebuilt in 5 minutes

Called before running: (A) no window of ≤ 8 consecutive beads beats 256, ~80%; (B) with the chain attached none of the +3 survives, best net 0, ~65%; (C) half-fold rebuilds return 254–256, ~75%. **(A) held, out to 12. (B) held, worse than called: every move that is possible at all loses 6 or more. (C) missed: 228–232.** Archive: `archive/torus/well17/`.

### (A) Group moves of consecutive beads: new exact tool `window_search.py FOLD LMAX` [LIT]
- Every window of L consecutive beads (2 ≤ L ≤ 12, at every position) re-threaded in every legal way, ends anchored to the beads outside it, through empty cells and its own cells. Contacts recounted for each.
- **Record: 3,212 windows, 15,898,352 re-threadings, best gain 0.** 1,588 re-threadings tie at 256 (more plateau neighbours). L ≤ 8: 84,640 tried; L ≤ 10: 1,066,845; L ≤ 12: 15.9M. **No group move of up to 12 consecutive beads improves the record.**
- Controls: a cold-quenched 253 also shows no gain (cold bottoms are window-optimal; a silent known-bad, so not trusted alone). A hot, unquenched 249 snapshot does: +1 in window 198–199, and I-13's referee confirms the result legal at **250**.

### (B) The +3, with the chain attached: new exact tool `group_move.py FOLD O F CELL L1 L2` [LIT · none survives]
- The single-move count's best cells: (6,1,1) with 3 waiting faces, but **holding plain bead 56**; (5,1,0) with 2, holding plain bead 70; and empty cells (7,0,3) and (5,7,6) with 2 each. Best fillers: bead 176 (1 contact), bead 124 (1), bead 72 (2).
- Two-window move: window 1 re-threads the occupant out of the cell, window 2 brings the filler in.
  - 176 → (6,1,1): **impossible** (windows up to 9 and 6). 72 → (6,1,1): possible, best **−6**.
  - 176 → (5,1,0): possible, best **−9**.
  - 176 or 124 → (7,0,3) or (5,7,6): **impossible** with any window up to 11 beads.
- Known-good: forcing bead 198 into its improved cell on the hot snapshot recovers the +1 (I-13 referee: legal, 250). The first known-good tried (bead 6 into an empty neighbour) found no move; a crowded spot, not a fault, as the second shows.
- **The +3 was optimistic, as stated: with the chain attached, the moves it counted cannot be made or lose 6–9.**

### (C) Half the fold rebuilt (the record's contacts inside one chain half frozen, 66 or 61 of them; everything else melted at 1.2 and cooled to 0.1 over 300 s) [LIT · missed]
- Halves: 66 contacts within beads 0–149, 61 within 150–299, **129 across**: freezing one half frees about 3/4 of the contacts.
- Melted to ~127 at the hottest; rebuilt to **231, 232 (lower half kept) and 227, 228 (upper half kept)**, sharing 79–90 contacts with the record. No 256 met. Five minutes rebuilds about 100 contacts out of the 190 freed.

**LEDGER v0+107:** about 15 calls. Runner: 4 × 300 s (1,200 runner-s). Python exact search: ≈ 6 minutes for L ≤ 12, plus the two-window runs. I-13: referee ×3 (both known-goods and the hot control). **Waste:** two known-goods that did not test anything (one crashed on a bead with no empty neighbour, one picked a crowded bead); the third did. **Silent control noted:** the cold 253 known-bad.

---
## v0+108 (2026-12-05): no group move beats the record (14-bead windows: 258.5M; pairs of 7-bead windows: 228M; pairs of 8: 2.18 billion); an hour of rebuilding half the fold reaches 243; the runner's anneal is four cycles (correction)

Called before running: (A) no pair of short windows beats 256, ~80%; (B) an hour gets the half-melted fold to 245–252, ~70%; (C) 14-bead windows find nothing better, ~85%. **(A) and (C) held. (B) missed: 243.** Archive: `archive/torus/well18/`.

### CORRECTION to the descriptions of v0+104, v0+106 and v0+107 [the numbers stand; the words were wrong]
- `searcher/src/main.rs` line 691: the anneal runs in **four equal cycles** (cycle = secs / 4), each from --thi down to --tlo. So v0+107's "5-minute rebuild" was **four 75-second melt-and-cool rounds**, v0+104 and v0+106's "10-minute fresh starts" were four 150-second rounds, and this turn's hour is four 15-minute rounds. Each round re-melts what the last one built; the reported best is the best over all four.

### (C) Windows of up to 14 beads: new Rust tool `searcher/src/bin/windows.rs` (`windows FOLD SEQ single LMAX`) [LIT]
- A port of `window_search.py`. Mirrors it to the unit: Python counted the unchanged path once per window and Rust skips it, so Rust = Python − windows: 84,640 − 2,058 = **82,582** (L ≤ 8); 15,898,352 − 3,212 = **15,895,140** (L ≤ 12); ties 621 and 1,588 identical. About 70× faster.
- **L ≤ 14: 3,783 windows, 258,525,584 re-threadings, best gain 0, 2,306 ties.**
- Known-bad: the hot 249 snapshot gives +1; I-13's referee confirms the result legal at 250.
- L ≤ 15 was **killed for memory**: the port collects every path of a window before testing it. Streaming the paths is the fix.

### (A) Two windows at once: `windows FOLD SEQ pair L2` [LIT]
- Every pair of disjoint windows (1 to L2 beads each, at least one fixed bead between them along the chain) whose beads start within L1 + L2 + 1 lattice steps of each other, re-threaded jointly, **both moving**. Farther apart they cannot touch, so their gains add, and each alone is already known to gain nothing; that makes the distance filter exact, not a guess.
- Record: L2 = 2: 5,483 joint re-threadings; 3: 75,316; 4: 614,199; 5: 4,258,670; 6: 28,759,538; 7: **228,142,152**; 8: **2,182,721,497** (1,387,311 window pairs). **Best gain 0 every time.** Ties at 256 on L2 = 8: 97,988.
- Known-bad: the hot 249 snapshot gives +1 in pair mode too; I-13 referee: legal, 250.
- **The record is a local optimum for every move of up to 14 consecutive beads, and for every move of two separate runs of up to 8 beads each.**

### (B) Half the fold rebuilt over an hour (record's 66 contacts within beads 0–149 frozen; 3,600 s, heat 1.2 → 0.1, four 15-minute rounds) [LIT · missed]
- Lowest after melting: ~120. Best of the rounds: 239, 242, then 243 in the last. **243**, sharing 85 contacts with the record. Four 75-second rounds had reached 232; four 15-minute rounds reach 243.

**LEDGER v0+108:** about 16 calls. Rust: one new tool (built once). Exact search: ≈ 15 minutes of CPU in all (2.18 billion pair re-threadings in 11 minutes). Runner: one 3,600 s run on the second core. I-13: referee ×2 (both known-bads). **Waste:** the L ≤ 15 run (killed for memory after 3.4 minutes); the snapshot list first read in the wrong order (snap100 sorts before snap11). **Caught by a person (me):** four cycles per run, not one cool.

---
## v0+109 (2026-12-05): no group move beats the record: 16 beads in a row (2.88 billion), three runs at once up to 5 beads each (2.93 billion); an overnight rebuild is running

Called before running: (A) 15–16-bead windows find nothing better, ~85%; (B) no triple of short runs beats 256, ~85%; (C) the overnight rebuild, read next turn, beats 243 but stays below 252, ~65%. **(A) and (B) held. (C) is still running.** Archive: `archive/torus/well19/`.

### Rust `windows` v0+1: `stream LMIN LMAX` and `triple L3` [LIT]
- **stream** tests each route the moment it is generated, so no route list is held in memory. It reproduces the stored-route mode exactly: 2..12 beads, **15,895,140** re-threadings, 1,588 ties. Known-bad: the hot 249 snapshot gives +1; I-13's referee confirms the result legal at 250.
- **15 beads: 781,632,487 re-threadings, best gain 0** (428 ties). **16 beads: 2,876,916,655, best gain 0** (479 ties). Last turn's 14 stands: every window of up to 16 consecutive beads is now covered.
- **triple** moves three disjoint runs together, all three moving, kept only when the runs are joined by at least two "near" links (a run that cannot touch the other two just adds its own gain, already known to be zero; the near test is the same exact distance bound as the pair mode). Known-bad: hot 249 gives +1, legal at 250 by the I-13 referee.
- Record: 1 bead each: 409 joint moves; 2: 218,300; 3: 9,062,218; 4: 172,030,966; **5: 2,925,006,373 (120,101,680 window triples). Best gain 0 every time.** Ties at 256 with three 5-bead runs: 430,232.
- **The record is locally optimal for every move of up to 16 consecutive beads, of two runs of up to 8 beads, and of three runs of up to 5 beads.** About 6.8 billion exact re-threadings this turn and 2.5 billion last turn, none better.

### (C) Half the fold, overnight (record's 66 contacts within beads 0–149 frozen; 21,600 s, heat 1.2 → 0.1, four 90-minute rounds) [running]
- Started this turn in the background, snapshots every 72 s to `archive/torus/well19/night_lo/`. When this was written it was still in its first, hot round. Read next turn; the workspace may stop it after this reply, in which case the snapshots show how far it got.

**LEDGER v0+109:** about 12 calls. Rust: two modes (built once). Exact search: ≈ 47 minutes of CPU (2.88 B + 2.93 B + 0.78 B + 0.17 B + smaller), sharing two cores with the overnight run. I-13: referee ×3 (the three known-bads). **Waste:** none caught.

---
## v0+110 (2026-12-05): 17 beads in a row (10.5 billion), none better; the overnight run was stopped (tombstone); twelve cooler fresh starts reach 240–246 in twelve new regions; one long round is no better than four short ones

Called before running: (A) 17-bead windows find nothing better, ~90%; (B) cooler fresh starts reach 248–252, none 256, ~75%; (C) one 45-minute round rebuilds the half fold to 240–248, ~60%. **(A) held; (B) missed low (246); (C) held (243).** Archive: `archive/torus/well20/`.

### The overnight run [DEAD · tombstone `graveyard_overnight.md`]
- The workspace stopped it soon after the last reply: 28 of 300 snapshots (≈ 34 minutes, inside the first 90-minute round), best 234. Background runs do not outlast a reply.

### Runner v0+26 `--cycles N` [LIT]
- N melt-and-cool rounds per run (default 4, unchanged). Checked on an 8 s run from the record: `--cycles 1` melts once and cools once (139 → 232); the default shows four saw-teeth (181 → 227, 156 → 228, 163 → 216, 141 → 220).

### (A) 17 beads in a row (`windows … stream 17 17`) [LIT]
- **282 windows, 10,507,686,428 re-threadings, best gain 0**, 538 ties. 3,139 CPU-seconds.
- **Every window of up to 17 consecutive beads is now covered** (≈ 14.2 billion re-threadings for lengths 15–17 alone).

### (B) Another peak? Twelve cooler fresh starts (150 s, one round, heat 0.6 → 0.1, then 20 s cold) [LIT · missed low]
- Bottoms 240, 241 ×3, 242 ×2, 243, 244 ×4, **246**. They share 22–42 contacts with the record, 26–39 with any earlier fresh start, and at most 33 with each other: **twelve new regions, none deep.**
- Compared with v0+104 and v0+106 (four 150 s rounds at the default heat 1.6 → 0.28): 242–251. One cooler round is not better per run.
- With these, 20 long fresh starts have landed in 20 different regions; the best is still 251, and nothing found from scratch has come near 256.

### (C) Half the fold, one 45-minute round (`--cycles 1`, 2,700 s, heat 1.2 → 0.1, record's 66 contacts within beads 0–149 frozen) [LIT]
- Snapshot thread: 161 → 238, flat at 238 for its last third. The runner's two threads ended at **238 and 243**; the run's saved best is the 256 start (a best only moves on a strict improvement), so the 243 fold is not kept.
- Four 15-minute rounds reached 243; one 45-minute round, 243. **Round length is not what limits the rebuild.**

**LEDGER v0+110:** about 17 calls. Rust: one option (built once). Exact search: 3,139 CPU-s (17 beads). Runner: 12 × 170 s + one 2,700 s run, sharing the two cores with the exact search. **Waste:** the overnight run (stopped by the workspace, as warned); the 243 fold from (C), not saved.

---
## v0+111 (2026-12-05): the runner keeps each thread's best after it leaves the start; pulling toward the record's floor from scratch hurts (215–219); forty short fresh starts land in forty different regions

Called before running: (A) the fix keeps every thread's departed best, LIT on test, ~95%; (B) floor-seeded fresh starts reach 248–254, keep much of the 229, none past 256, ~75%; (C) forty short fresh starts land in about forty regions, best ≤ 246, ~70%. **(A) and (C) held; (B) missed badly (215–219, 96–115 of 229).** Archive: `archive/torus/well21/`.

### Runner v0+27: AWAY folds [LIT]
- Each thread also keeps the best fold it reached after it first fell **8 or more contacts** below its start, and main writes it to `OUT.tN.json` (recounted by the runner before writing). A run that starts on the record and melts no longer loses what it rebuilt (v0+110's 243 was lost that way).
- First version counted any uphill step as leaving, so a thread that stepped off and straight back handed in a fold 2 beads from the start (256). Fixed with the 8-contact margin. Test (6 s from the record, one round from heat 1.2): threads saved **246 and 250**; I-13's referee: both legal at those counts.

### (B) Fresh starts pulled toward the record's floor (6 × 300 s from the straight chain, one round 0.6 → 0.1, reward 2 per held contact of the 229) [LIT · missed]
- Best **215–219**; the 229 floor contacts held at the end: **96–115**. Unpulled fresh starts reach 240–246 in half the time.
- Read [AMBER]: the floor's contacts only fit together inside the record's whole shape; rewarding them before that shape exists drags the chain into knots. The floor is a consequence of the fold, not a way into it.

### (C) Forty short fresh starts (60 s, one round 0.6 → 0.1, then 10 s cold) [LIT]
- Bottoms 232–**245** (median 238.5). Pairs share at most **40** contacts (mean 21.9); with the record, at most 36.
- Grouped as one region when two share ≥ 150 contacts (plateau folds share ≥ 229; different fresh regions ≤ 48): **40 regions from 40 runs**, no region met twice.
- I-13 `unseen` (M = 40, SOBS = 40, Q1 = 40, Q2 = 0): with no repeats it falls back to Q1(Q1 − 1)/2 and gives **total ≥ 800**. That number is a floor and a weak one, since it grows with every new singleton. Read [AMBER]: **at least hundreds of regions**; one-minute searches have not met the same one twice.
- With the 20 long fresh starts, 60 runs from scratch have found 60 regions. Best from scratch is still 251.

**LEDGER v0+111:** about 17 calls. Rust: one fix, built twice (the margin). Runner: 6 × 300 s + 40 × 70 s (4,600 runner-s) on 2 cores. I-13: referee ×4 (the test folds), unseen ×1. **Waste:** the first AWAY rule (caught on its first test: one saved fold was 2 beads from the start).

---
## v0+112 (2026-12-05): what the regions agree on is short loops; the best short run climbs to 248; a gentle melt of the record, polished by exact windows, walks back onto the 256 plateau, not past it

Called before running: (A) climbing the best short runs reaches 247–250, ~70%; (B) contacts shared across regions are mostly short loops and the record has most of them, ~70%; (C) a gentle melt rebuilds to 252–256, a hard melt to 240–245, none past 256, ~75%. **(A) held (248). (B) held. (C) held for the gentle melt (252–255) and ran higher than called for the hard melt (246–249).** Archive: `archive/torus/well22/`.

### (B) What the 60 regions agree on [LIT]
- 60 fresh-start bottoms (40 short, 12 cooler, 8 long): 14,432 contacts, 4,906 distinct.
- **Every contact found in 30 or more regions joins beads exactly 3 apart along the chain** (19 contacts; the record has 17). In 40+ regions: 4 contacts; in 50+: 1. All of them 3 apart, the tightest loop the lattice allows (beads an even number apart are always the same colour and can never touch; 3 is the least odd gap).
- Long-range contacts (9 or more apart) are 80% of all contacts and are specific to each region.
- **The record's contacts are 2.4 times as common across regions as other regions' contacts** (6.46 regions each, against 2.73); 22 of the record's contacts appear in no other region.
- New I-13 meter `short_loops.i13`: the sequence offers **81** sticky pairs 3 apart (Python agrees; known-good: 10 sticky beads give 7). The record uses **36**; regions use 19–36 (mean 27.4). The record ties the best region on short loops; its lead is in the long-range contacts.

### (A) Climbing the four best short runs (245, 244, 244, 243): 8 gentle shoves each, slides, nudges [LIT]
- One climb: **244 → 248** (short run 23, one shove). The other three: no gain. Nudges: 238–244.
- The exact window search (up to 12 beads) finds no gain on the 248: it is locally optimal too.

### (C) Melt and rebuild from the record, every thread's departed best now kept (300 s, one round) [LIT]
- Heat 1.2 → 0.1: threads' bests 246, 249, 247, 249. Heat 0.5 → 0.1: **252, 252, 254, 255**. All four gentle-melt folds refereed legal by I-13 at their counts.
- **Polishing with the exact search:** the 255 and one 254 are locally optimal (no gain in 16.4 million single-window re-threadings each; the 255 none in 28.1 million pair re-threadings either). The 252 was not:
  - single windows: 252 → 253 → 254; then single windows stuck;
  - pairs of windows (up to 6 each): 254 → 255, then 255 → **256**; then single windows (up to 12) and pairs (up to 6) both stuck.
  - Every step refereed legal by I-13 (253, 254, 255, 256).
- **The 256 it reached is one of the 49 known plateau folds** (all 229 floor contacts held, 250 of the record's). **Melt gently, then polish exactly: a new, deterministic way back onto the plateau. It does not lead past it.**

**LEDGER v0+112:** about 16 calls. Runner: 32 shoves with slides, 8 nudges, 4 × 300 s melts (≈ 2,200 runner-s) on 2 cores. Exact search: ≈ 10 single and 4 pair runs (≈ 220 million re-threadings). I-13: short loops ×2, referee ×10. **Waste:** a stale result file copied by the first polish loop (deleted; caught because its fold had shown no gain); a wrong file name in one call; a broken pipe from my own `head -1` (harmless: the result was already written).

---
## v0+113 (2026-12-05): "take one ball, how many arrows inside of that ball where another ball can connect to it, and are all the balls the same size"

**Flag (concept):** his "arrows" are the lattice directions, and their number per site is the **coordination number**, z. On the cubic lattice z = 6.

New I-13 meter `arrows.i13` (Python agrees on every number) [LIT]:
- **One ball: 6 arrows.** A middle ball spends 2 on its chain neighbours and has **4 free**; an end ball spends 1 and has **5 free**. Both ends of this chain are sticky.
- **All 152 sticky balls: 610 free arrows** (= 6·152 − 2·73 − 156, the face identity's 610).
- **By colour:** a ball's chessboard colour is fixed by its place on the chain (each step changes colour). Sticky balls at even places: 77, with **309** free arrows; at odd places: 75, with **301**. Every contact joins an even-place ball to an odd-place ball, so contacts ≤ min(309, 301) = **301**. The parity ceiling, derived from the arrows alone. Counting arrows without colour gives only 610/2 = 305.
- **The record uses 512 of the 610** (256 contacts × 2). By how many free arrows touch another sticky ball: 74 balls use all 4, 56 use 3, 18 use 2, 2 use 1, and **both end balls use all 5**.

**Are all the balls the same size?** **Yes, in this model** [LIT, by construction]: every ball fills exactly one cell of the 8 × 8 × 8 wrap-around box (512 cells, 300 balls, 212 empty). Sticky and plain balls differ only in whether they attract. **In a real protein they do not**: the building blocks differ in size and shape, and that is one of the things this model leaves out on purpose.

**LEDGER v0+113:** about 4 calls. I-13: arrows ×1. Python: the mirror and the record's per-ball count. No search runs.

---
## v0+114 (2026-12-05): "and there is never a time it becomes noble for stability for other balls" — it does: half the record's sticky balls are full, and the contacts around them are the ones that hold

**Flag (concept):** his "noble" is half right. A noble gas is full because its shell is closed and it makes no bonds. Here a ball is full because every free arrow is already bonded: the accepted term is **saturated** (fully coordinated), like a carbon with all four bonds used. Both share the key property: a full ball has no arrow left to offer, so no new ball can connect to it.

Two definitions, both measured (Python; the saturated count and the contact sum also in I-13) [LIT]:
- **Saturated:** every free arrow touches a sticky ball (4 of 4 in the middle, 5 of 5 at an end). Record: **76 of 152**. New I-13 meter `noble.i13`: NOBLE = 76, CONTACTS = 256 (= sum of used arrows / 2). Known-bad: a ball using 5 of 4 arrows gives SANE = 0.
- **Enclosed (the runner's `closed`, used by `--noble`):** all 6 neighbours sticky, chain neighbours included. Record: **28**, the same 28 the readings have carried.
- 49 plateau folds: saturated 76–78 (mean 76.6), enclosed mean 28.5. 60 fresh regions: saturated 48–75 (mean 63.0), enclosed mean 19.7; **saturation tracks contacts across the regions, correlation 0.85.**
- Saturated balls cluster: 65% of their contact partners are saturated too (50% of sticky balls are). Their contacts sit in the 229 core 92% of the time (all contacts: 89%).

**Stability for other balls [LIT, cause AMBER]:** record contacts, and how often each survives the v0+112 melt-and-rebuild runs (8 rebuilt folds):

| contact between | count | survive, gentle melt | survive, hard melt |
|---|---|---|---|
| two saturated balls | 100 | 99% | 98% |
| one saturated ball | 106 | 97% | 96% |
| neither | 50 | 90% | 91% |

- Contacts touching a full ball are lost about **one-tenth as often** (1–2% against 9–10%). Read [AMBER]: full balls sit in the dense middle of the fold, so being buried may be the cause and fullness the sign of it; this table cannot separate the two.
- Rewarding fullness directly was tried (v0+21, `--noble`: held 255, no 256). Fullness comes with a good fold; asking for it first does not make one, the same lesson as the 229 floor (v0+111).

**LEDGER v0+114:** about 4 calls. I-13: noble ×2 (record and known-bad). Python: the counts across 110 folds and the survival table. No search runs.

---
## v0+115 (2026-12-05): depth holds the contacts, fullness only helps near the surface; the 45 missing contacts sit near the surface; melt-and-polish keeps falling back into known folds

Called before running: (A) fullness still holds contacts better with depth held equal, ~55%; (B) the 45 unused binding-colour arrows sit mostly on shallow balls, ~70%; (C) the melt-and-polish loop finds new 256 folds but no 257, ~85%. **(A) half held: only near the surface. (B) held. (C) half held: no 257, and no new 256 either.** Archive: `archive/torus/well23/`.

### (A) Fullness or depth? [LIT · small groups AMBER]
- Depth of a ball: empty cells among the 26 cells around it (fewer = deeper). Sticky balls: median 2. Full balls average 1.1; balls not full, 4.2. Full balls are deep.
- Survival of the record's contacts over the 8 rebuilt folds of v0+112, split by depth (pair average ≤ median = deep) and fullness:

| | both full | one full | neither |
|---|---|---|---|
| deep | 98% (92) | 98% (58) | 97% (8) |
| shallow | 98% (8) | 95% (48) | 90% (42) |

- **Deep contacts hold whether or not their balls are full. Near the surface, fullness helps: 90% → 95% → 98%.** Depth explains most of last turn's table; fullness adds something only at the surface. The deep-neither and shallow-both groups are 8 contacts each.

### (B) Where the 45 missing contacts are [LIT]
- Unused free arrows: **45 on odd-place sticky balls** (of 301), 53 on even-place (of 309). I-13 `noble.i13` on the 75 odd-place balls: used arrows sum to 256 (CONTACTS = 128 by its halving), i.e. **every contact uses exactly one odd-place arrow**; 39 of the 75 are full.
- The 45 sit on **36 balls**: 27 missing one contact, 9 missing two. Those balls average **4.1** empty cells around them, against 2.7 for all sticky balls: **near the surface.**
- Only 7 of the 36 are in the shuffling region, its fair share (it holds 15 of the 75 odd-place balls). The missing contacts are spread over the surface, not gathered in one place.

### (C) Melt and polish, eight rounds (melt 120 s at heat 0.5, take the threads' best, polish with windows up to 10 and pairs up to 5 until stuck, carry any 256 forward) [LIT]
- Rounds: 254→255→256, 255→256, 253→254, 254→256, 254 (already stuck), 255→256, 255→256, 252→253. **Five rounds reached 256, none more.** All five refereed legal at 256 by I-13.
- **Every one is a known fold.** Rounds 1 and 2 returned to the record itself, contact for contact; the others share 250–253 contacts with it and hold all 229 floor contacts. No new 256 (49 still known).
- Read [AMBER]: a gentle melt is too gentle to leave the record's own patch, and the polish is exact, so it walks back down the same slope. The loop is a strong way home and a weak way out.

**LEDGER v0+115:** about 9 calls. Runner: 8 × 120 s melts. Exact search: the polishing steps (each window ≤ 10: ~1M re-threadings; pairs ≤ 5: ~4M). I-13: noble ×1, referee ×5. Python: the depth table and the missing-arrow map. **Waste:** one awk pattern that failed (the referee checks were redone).

---
## v0+116 (2026-12-05): every 256 fold leaves the same balls short; the record is an attractor (melted to 248, polished back to itself); surface-only search stays on the plateau

Called before running: (A) surface-only search reaches 256 at best, ~80%; (B) harder melts polish back to 254–256 with at least one new 256, ~50%; (C) plateau folds mostly leave the same balls short, ~65%. **(A) held. (B) half: three of four back to 256, but no new fold. (C) held, more strongly than called.** Archive: `archive/torus/well24/`.

### (C) The plateau's missing contacts are the same everywhere [LIT]
- **All 49 known 256 folds leave exactly 45 odd-place arrows unused** (asserted per fold; it must, since 301 − 256 = 45), on 35–36 balls each.
- **32 balls are short in every one of the 49 folds.** Any two folds share 94% of their short balls (overlap over union; least 87%). Only 38 of the 75 odd-place sticky balls are ever short anywhere on the plateau.
- In the 60 fresh regions, those 32 balls are short 61% of the time, hardly above the 57% for any odd-place ball. **The shortage belongs to this plateau's shape, not to the sequence.** A 257 needs an arrangement where these balls are not short, which no fold on this plateau has.

### (A) Surface-only search (the record's 128 deep contacts frozen, both balls with ≤ median empty cells around them; 4 × 180 s, heat 0.6 → 0.1) [LIT · no 257]
- Freeze held (128 of 128); route lows 220–222. Every thread's departed best: **256**; no polish gain. Distinct folds: the record and three known plateau folds (sharing 249–252 with it). No new 256.

### (B) Harder melts, then polish (120 s, one round, heat 0.8 and 1.2, two each) [LIT]
- Melts: 250, 252 (0.8); 248, 251 (1.2). Polish (windows ≤ 10, pairs ≤ 5): 250 → 252 → 254 → 256; 252 → 253 (stuck); 248 → 252 → 254 → 256; 251 → 254 → 256. Pair moves gained 2 at a time.
- **All three that reached 256 reached the record itself**, contact for contact, refereed legal by I-13.
- **The record is an attractor:** melted down to 248 and polished exactly, it walks straight back to itself. With v0+115 (rounds 1–2 also returned to the record), 5 of 8 polished 256s are the record.

**LEDGER v0+116:** about 9 calls. Runner: 4 × 180 s + 4 × 120 s. Exact search: the polishing steps. I-13: referee ×7. Python: the 49-fold comparison. **Caught by a person (me):** a fragile argument pipeline for the job list, replaced before it ran.

---
## v0+117 (2026-12-05): "now add in the $hadows please should be 512 right" — yes: 512 cells, and 512 contact ends; the whole box accounted edge by edge

**Flag (reading):** "shadows" can mean three things here, so all three were counted: the empty cells the balls leave, each contact's other end, and the fold's shadow on the walls. The first two give 512; the walls do not.

New I-13 meter `ledger512.i13` + `ledger512.sh FOLD CLAIM` (Python agrees on every number) [LIT]:
- **Cells: 512 = 300 balls + 212 empty.** The box is 8 × 8 × 8.
- **Contact ends: 512 = 2 × 256.** Each contact is one arrow on each of its two balls.
- **Edges: 1,536 = 3 × 512** (each cell owns its +x, +y, +z edge), every one exactly one kind:

| edge joins | count |
|---|---|
| empty – empty | 480 |
| empty – ball | 312 |
| chain bond | 299 |
| sticky contact | **256** |
| sticky – plain touch (not chain neighbours) | 61 |
| plain – plain touch | 128 |
| **total** | **1,536** |

- The 61 sticky–plain touches are v0+105's **61 liftable blanket faces**, counted from the other side. The 312 empty–ball edges include v0+105's 37 sticky faces to air.
- Known-good: CELLS = 512, EDGES = 1536, CHAIN = 299. Known-bad: claiming 257 for the record gives CLAIM_OK = 0.
- **The two 512s are not the same thing.** Cells are fixed at 512 by the box; contact ends are 2 × contacts and would be 514 for a 257. They meet only at 256 (the same half-the-box coincidence flagged in v0+104).
- **Wall shadows** (cells covered when the fold is projected along each axis): 51, 64 and 56 of 64; 171 of 192 in all. Not 512.

**LEDGER v0+117:** about 4 calls. I-13: ledger ×2 (record, known-bad). Python: the edge mirror and wall shadows. No search runs.

---
## v0+118 (2026-12-05): the empty space is one network with one sealed hole; the best fresh starts are already at their local tops; polishing alone has a narrow bowl, and cooling is what brings a fold home

Called before running: (A) the empty space is mostly one connected network that wraps the box, few sealed holes, ~70%; (B) polished fresh-start folds stop between 246 and 252, ~70%; (C) light damage polishes home to the record, heat ≥ 0.8 lands elsewhere, ~60%. **(A) held. (B) held only trivially: none moved at all. (C) missed: even the lightest damage did not come home.** Archive: `archive/torus/well25/`.

### (A) The shape of the empty space (the record) [LIT]
- **212 empty cells in 2 pieces: one of 211 cells, and one sealed single hole.** The big piece wraps around the box along x and z (not y): a continuous sheet of empty space between periodic images of the fold.
- The sealed hole is lined by 2 sticky and 4 plain balls.
- Empty-cell faces touch **275 plain balls and 37 sticky**: plain balls line the void. 37 = v0+104's sticky faces to air, counted from the empty side.
- New I-13 meter `holes.i13`: EMPTY = 212, SEALED = 1, LINED_PLAIN = 275, LINED_STICKY = 37 (Python agrees; the component and wrap test are Python).

### (B) Polishing the best fresh starts (windows ≤ 8, pairs ≤ 4) [LIT · no climb]
- 251, 248, 248, 247, 246, 245 and the 248 climber: **no gain on any.** Each region's best fold is already at its local top; another bowl, if higher, is not reached by polishing what we have.

### (C) How wide is the record's bowl, for exact polishing alone? (10 s held at one heat, the fold taken as it is, then polished with windows ≤ 8 and pairs ≤ 4) [LIT · missed]

| heat held | damaged to | polished to | steps |
|---|---|---|---|
| 0.4 | 241, 239 | 243, 242 | 2, 3 |
| 0.6 | 188, 187 | 209, 206 | 11, 12 |
| 0.8 | 142, 155 | 188, 192 | 24, 16 |
| 1.0 | 149, 133 | 189, 188 | 25, 21 |

- **Nothing comes home, not even from 241.** I-13 referee: the 0.6 polish legal at 209, the 0.4 polish legal at 243.
- Compare v0+116: melted to 248 **and cooled**, the fold polished back to the record three times out of three. Read [AMBER]: polishing alone has a narrow bowl; a hot snapshot is disordered in many places at once, which windows of 8 beads and pairs of 4 cannot undo. **Cooling does the coarse work; polishing only finishes it.**

**LEDGER v0+118:** about 8 calls. Runner: 8 × 10 s holds. Exact search: 140 polish steps (windows ≤ 8, pairs ≤ 4). I-13: holes ×1, referee ×2. Python: components, wrap test, polish bookkeeping.

---
## v0+119 (2026-12-05): "ball 257 is a {{ : : }} fulcrum, it circles back to 1 + one degree or arcsecond lol"

**Flag (concept), and pushback:** "circles back to 1" is **wraparound** (modular arithmetic): 257 mod 256 = 1. That holds in a counter that wraps at 256 (an 8-bit byte). **Contact counts do not wrap:** a 257 fold is one more than 256, not back at 1. What does wrap in this model is position: the box is a ring of 8 cells on each axis.

New I-13 meter `fulcrum.i13` (remainder by repeated subtraction, primality by trial division) [LIT]:
- **257: remainder by 256 = 1, prime, and = 2^8 + 1.** It is the number one past a full 8-bit turn, and it is prime.
- 256: remainder 0, not prime. 301: remainder 45 (= 301 − 256 = the record's binding waste; that is subtraction, not a cycle).

**Where "around once, plus one" does live: the chain's stretch around the ring** [LIT · reading AMBER]
- Unwrapping the chain step by step (each bond one cell), the record stretches across **17 cells in x (twice around an 8-cell ring, plus one)**, 10 in y (once, plus two), 13 in z (once, plus five). End to end it moves (−7, 1, −1). The twin is identical.
- The best fresh start (251) stretches 23, 9, 12. "Plus one" is a fact of this fold's x stretch, not a rule of good folds.
- No measured quantity in this model is an angle, so "one degree or arcsecond" has no counterpart here [AMBER].

**LEDGER v0+119:** about 3 calls. I-13: fulcrum ×3 (257, 256, 301). Python: the chain unwrap for three folds. No search runs.

---
## v0+120 (2026-12-05): the record's bowl has a rim above 150 contacts; the other regions don't climb under melt, cool and polish; winding does not track score

Called before running: (A) held at heat and cooled, the record comes home from heat 1.2 but not from 3.0, ~60%; (B) at least one other region climbs past 251, ~35%; (C) winding has no clear link to score, ~65%. **(C) held; (A) and (B) missed.** Archive: `archive/torus/well26/`.

### (A) The bowl's rim: held 10 s at one heat, then cooled 120 s (0.5 → 0.1, one round), then polished (windows ≤ 10, pairs ≤ 5) [LIT · missed]

| heat held | fell to | cooled to | polished to |
|---|---|---|---|
| 1.2 | 124, 149 | 239, 244 | no gain |
| 1.6 | 107, 106 | 242, 240 | no gain |
| 2.0 | 96, 94 | 241, 242 | no gain |
| 3.0 | 91, 93 | 240, 242 | no gain |

- **None comes home.** The 244 shares only 74 contacts with the record. I-13 referee: legal at 244.
- Compare v0+116: cooled straight down from heat 1.2 without a hold, the fold bottomed out near 248–251 on the way and polished home every time. **The rim of the bowl lies between those falls and 150: once the record falls below about 150 it is lost.** Also v0+118: hot snapshots at 239–241 polished only to 243. The bowl is narrow in count and narrower still in order.

### (B) Melt, cool and polish the seven best other-region folds (120 s, 0.5 → 0.1, then polish) [LIT · no climb]
- 251, 248, 248, 247, 246, 245, 248: **each returned to exactly its start's score**, and polishing added nothing. The best (251) returned to its own start fold (I-13 referee: legal at 251). Each region's best fold is its own small attractor.

### (C) Winding: new I-13 meter `winding.i13` [LIT]
- Follows the chain bond by bond without wrapping; reports the stretch along each axis. Record: **17, 10, 13** (Python agrees). Known-good: 5 straight bonds give a stretch of 6. Known-bad: a 2-cell bond gives SANE = 0.
- 49 plateau folds: longest stretch 13–17 (median 17), total of the three 36–40: compact.
- 60 regions: longest 14–42 (median 22), total 36–76. **Correlation with score: −0.11 (total), −0.07 (longest).** How far the chain winds does not predict how good the fold is.

**LEDGER v0+120:** about 7 calls. Runner: 8 × (10 + 120) s + 7 × 120 s on 2 cores. Exact search: 15 polish attempts (no gains). I-13: winding ×3 (incl. known-good and known-bad), referee ×2.

- **Correction to v0+120 (same day):** "The 244 shares only 74 contacts with the record" is wrong: the measured count is **29**. I wrote the line before the measurement returned. The 244 is an unrelated region, not a near miss. [LIT]

---
## v0+121 (2026-12-05): CORRECTION — the record was never melted and brought home; at heat 0.5 it dissolves in seconds and nothing brings it back; every bowl measured is that narrow

Called before running: (A) the rim lies between heats 0.6 and 0.8, ~60%; (B) other regions' bowls are as narrow or narrower, ~55%; (C) slow fresh starts reach 245–252, no 256, ~80%. **(A) missed: even 0.5 does not come home. (B) held: equally narrow. (C) held at the low end (239–245).** Archive: `archive/torus/well27/`.

### CORRECTION to v0+112, v0+115, v0+116 and v0+118 [DEAD · tombstone `graveyard_attractor.md`]
- The folds "melted to 248–255 and polished home" were each thread's best **after leaving the start**, caught in the first instants of the run. They still held **215–254 of the record's 256 contacts** (32 folds measured; most 241–254). They were nicks, not melts.
- So "the record is an attractor", "melted to 248, polished back to itself" and "cooling does the coarse work" are withdrawn. What stands: **polishing repairs a fold that is still about 95% the record.**

### (A) Traced: what heat 0.5 does to the record (120 s, 0.5 → 0.1, snapshot every 10 s) [LIT]
- Contacts / shared with the record: **222/24** at 10 s, then 233/26, 238/22, 242/27 … 244/26 at 120 s. **The record dissolves within the first 10 s** (24 shared is the level two unrelated folds share) and the cool builds an unrelated 244.
- Held 10 s at heat 0.5, 0.6, 0.7 (falling to 207, 205; 183, 193; 161, 169), then cooled and polished: **233–242, sharing 19–34 contacts with the record.** None home. Holds at 0.8–1.0 were dropped as answered (and their first launch had failed on a seed typed as "08"; see ledger).

### (B) The other regions' bowls (the 251 and the 248; held 10 s at 0.6 and 0.8, cooled, polished) [LIT]
- 251: fell to 195 / 145, rebuilt 246 / 237, sharing 31 / 36 with its start. 248: fell to 186 / 146, rebuilt 243 / 243, sharing 24 / 27. **None home; every bowl measured is that narrow.**

### (C) Six slow fresh starts (300 s, one round 0.6 → 0.1) [LIT]
- **244, 241, 241, 239, 241, 245** (I-13 referee: the 244 legal). Long single cools from scratch do no better than earlier methods; best from scratch is still 251.

**LEDGER v0+121:** about 14 calls. Runner: 6 + 4 held-and-cooled runs (130 s each), 6 × 300 s fresh, 1 traced 120 s run. Polishing: 16 folds, no gains. I-13: referee ×1. **Waste:** a seed computed as `$((…+08))`, which bash reads as a bad octal number, killed the job list after heat 0.7 (6 of 22 jobs ran); the follow-up script then lacked run permission and the waiter failed silently. **Caught by a person (me):** the attractor misreading, by measuring shared contacts for the first time.

---
## v0+122 (2026-12-05): the record melts between heat 0.35 and 0.4; polishing repairs a dent of at most ~20 contacts; cool-and-polish from scratch stays low

Called before running: (A) polishing repairs dents keeping ≥ ~235 shared contacts, ~55%; (B) the record bends without dissolving only below heat 0.3, ~65%; (C) cool-and-polish cycles from scratch reach 246–252, no 256, ~80%. **(A) held (236 is the lowest that came home). (B) missed: it holds up to 0.35. (C) missed low (239–243).** Archive: `archive/torus/well28/`. Every number below was measured before it was written.

### (B) The melting point [LIT]
Held at one heat for 60 s, snapshot every 10 s (contacts / shared with the record):

| heat | 10 s | 20 s | 30 s | 40 s | 50 s | 60 s |
|---|---|---|---|---|---|---|
| 0.15 | 256/250 | 256/247 | 256/250 | 256/250 | 256/250 | 256/252 |
| 0.20 | 256/246 | 255/244 | 255/246 | 255/255 | 255/243 | 256/247 |
| 0.25 | 255/246 | 254/245 | **256/256** | 254/242 | 254/242 | 255/249 |
| 0.30 | 253/250 | 255/250 | 255/238 | 251/239 | 253/246 | 255/245 |
| 0.35 | 252/243 | 255/244 | 246/218 | 245/215 | 253/245 | 254/245 |
| 0.40 | 252/245 | 239/144 | 227/81 | 219/55 | 222/43 | 215/32 |

- **Up to 0.35 the record bends and holds** (215–256 of its own contacts); at 0.25 it passes back through itself exactly. **At 0.40 it dissolves** within a minute; at 0.5 (v0+121) within 10 s. **The melting point lies between 0.35 and 0.40.**
- While bending, nothing went above 256.

### (A) How big a dent can polishing repair? (1–8 random 12-bead re-threads, a 0.05 s quench, then polish with windows ≤ 10 and pairs ≤ 5) [LIT]
- Dents measured by contacts shared with the record. **Came home:** 256 → record, 255 → record, **236 → a known 256 fold** (I-13 referee: legal, 256).
- **Did not:** 235 (stuck at 252), 228, 225, 221, 220, 213, 213, 206, 203, 202, 198, 184, 159, 155, 138 shared. The deeper dents gained a few contacts and stopped.
- **Polishing's reach is a dent of about 20 contacts.** The record's bowl, for exact polishing, is about that wide.

### (C) Cool and polish from scratch (60 s cool 0.6 → 0.1, polish; then twice: 40 s at 0.3 → 0.1, polish) [LIT · low]
- 240 → 243, 236 → 240, 238 → 239, 239 → 241. **No better than other methods;** best from scratch is still 251.

**Read [AMBER]:** heat 0.30–0.35 is the window where the record moves without breaking. A long walk there is the most promising place left to look for a 257 next door; every walk so far near the record was at 0.1–0.25.

**LEDGER v0+122:** about 7 calls. Runner: 6 × 60 s traces, 18 dents, 4 × (60 + 2 × 40) s cycles. Polishing: 18 dents + 12 cycle polishes. I-13: referee ×1.

---
## v0+123 (2026-12-05): "instead of a 256 box make it a 256 torroid, in {{ quad a 64 bits, sector 1 [[ quad b 64 bits, sector 2 (( quad c, 64 bits, sector 3 {{ quad d, 64 bits, sector 1 }} )) ]] }}"

**Flag (constraint):** a 256-cell toroid cannot hold our chain: 300 balls need 300 cells. **Reading committed to:** four quads of 64 cells (4 × 4 × 4 each) joined in a ring a → b → c → d → a, a **16 × 4 × 4 wrap-around box** of 256 cells, sectors 1, 2, 3, 1 around it (d's sector 1 meets a's across the wrap). All sides even, so the chessboard and the ceiling argument hold. **Chain:** the first 150 balls of our sequence (76 sticky): 150 of 256 cells is 59%, the same packing as 300 in 512. Archive: `archive/ring/`.

### Runner v0+28: `--torus3 X Y Z` [LIT]
- A wrap-around box with three even sides (4–40). `dims()` feeds the cell index, the wrap step, the wrap distance, the starting snake, the size check and the packed output. With plain `--torus L` it is [L, L, L] and everything behaves as before: regression, the record at heat 0.1 for 3 s: legal, 256 (I-13 referee).
- Not yet generalised: `--pull` from a coordinates file still measures distance in a cube.

### New I-13 meter `ring_referee.i13` + `ring_judge.sh FOLD LX LY LZ N` [LIT]
- Legal = every bond one wrapped step, no shared cells; contacts = sticky pairs one step apart, not chain neighbours. Agrees with the runner (120 on a 5 s test; 125 on the best). Known-bad: one ball moved onto another's cell gives LEGAL = 0.

### The ceiling for 150 balls (I-13 `arrows.i13`, N = 150) [LIT]
- Free sticky arrows: even places 157, **odd places 148**. **Ceiling 148.**

### Four runs of 120 s in the ring, four in an 8 × 8 × 4 slab (also 256 cells) [LIT]
- Ring: 124, 121, **125**, 124. Slab: 120, 124, 123, 123. **Shape barely matters at this size; best 125, 23 under the ceiling.** I-13 referee: the 125 legal.

### The best ring fold, quad by quad (occupancy as one 64-bit word per quad; bit = 16·(x mod 4) + 4y + z) [LIT]

| quad | sector | occupancy word | balls | sticky | contacts inside |
|---|---|---|---|---|---|
| a | 1 | 0xFFFFFFFFFBFF997C | 56 | 37 | 60 |
| b | 2 | 0xFFFFFFFBFFFFFFFF | 63 | 31 | 46 |
| c | 3 | 0x00000000CC79FFFF | 25 | 8 | 9 |
| d | 1 | 0x9360000000000000 | 6 | 0 | 0 |

- Across the seams: a|b 4, b|c 6, c|d 0, **d|a 0**. The four words hold 150 set bits, one per ball.
- **The fold does not use the ring as a ring.** It packs into a and b as a dense plug. Read [LIT by arithmetic]: the 4 × 4 cross-section wraps on both of its axes, so a plug that fills it has **no surface on four of its six sides**; only its two ends are exposed. That is the cheapest shape the box allows, so the far sector (d) stays empty and the sector-1 seam carries nothing.

**LEDGER v0+123:** about 8 calls. Rust: one option (built once; cube regression passed). Runner: 8 × 120 s + one 5 s test. I-13: ring referee ×3 (incl. known-bad), arrows ×1, cube referee ×1.

---
## v0+124 (2026-12-05): no width makes the fold loop the ring: thin rings get a plug, wider ones a lump; 300 balls in a 32 × 4 × 4 ring plug up but don't beat the cube; 150 balls reach 128

Called before running: (A) 16 × 8 × 8 gives a plug, 16 × 12 × 12 a blob, neither loops, ~70%; (B) 300 balls in a 32 × 4 × 4 ring score above the cube's 256, ~60%; (C) 600 s runs push the 150 balls to 127–132, ~60%. **(A) half: 8 × 8 made a lump, not a plug; nothing looped. (B) missed (248 best in 120 s). (C) held (128).** Archive: `archive/ring/`.

### When does a plug win? New I-13 meter `plug.i13` [LIT · the rule AMBER]
- A plug filling a cross-section of A cells exposes 2A faces; a cube-shaped blob of N balls exposes 6·N^(2/3). The plug wins while **A < 3·N^(2/3)**: 84.69 for 150 balls, 134.44 for 300 (cube root by Newton; Python agrees to the last digit).
- It counts faces of the whole cluster, sticky or plain, so it is a guide, not a law: see 16 × 8 × 8 below.
- In the 8 × 8 × 8 cube each cross-section is 64 < 134, so for 300 balls a slab beats a blob there too: **the record is a slab**, which is why its empty space is one sheet wrapping two directions (v0+118).

### Shapes, layer by layer along the ring (balls per layer) [LIT]
- **16 × 8 × 8, 150 balls:** 117 and 114 contacts. A lump about 7 layers deep (peak 41 of 64 per layer), **no full layer**. The rule said plug; a plug of 150 would be about 2.3 layers thick, too thin to keep the plain balls outside, so the lump wins.
- **16 × 12 × 12, 150 balls:** 115 and 117. A lump, as predicted.
- **32 × 4 × 4, 300 balls:** 238, 244, 241, **248** (I-13 ring referee: legal, 248). **A plug:** a continuous band of 18–21 layers, 11–16 of them nearly full (16 cells each). As predicted, but not better than the cube: the same 120 s in a 16 × 8 × 4 slab of 512 cells gave 242 and 241, and fresh starts in the 8 × 8 × 8 cube reach about 240–251.
- **No fold in any ring used the ring as a loop.** Thin: a plug. Wide: a lump. The wrap that matters is the one across, not the one around.

### 150 balls in the 16 × 4 × 4 ring, 600 s (four 150 s rounds) [LIT]
- **125 and 128** (I-13 ring referee: both legal). Best now 128, 20 under the ceiling of 148.

**LEDGER v0+124:** about 6 calls. Runner: 10 × 120 s + 2 × 600 s on 2 cores. I-13: plug ×5, ring referee ×3. Python: layer profiles. **Waste:** one analysis crashed on a run still in progress (rerun after it finished).

---
## v0+125 (2026-12-05): 257 contacts — in the 32 × 4 × 4 ring, not the cube; the plug gives way to the lump near 40 cells across; slab starts in the cube do no better

Called before running: (A) the long ring passes 250 but not 256, ~70%; (B) a plug up to a cross-section of about 32 cells, a lump above, ~55%; (C) slab-preserving cube starts beat ordinary fresh starts but don't reach 256, ~50%. **(A) missed — upward: 257. (B) held (crossover between 36 and 48). (C) missed (237–246).** Archive: `archive/ring/w29/`.

### (A) 300 balls in the 32 × 4 × 4 ring (512 cells, the same as the cube) [LIT]
- Two 600 s runs from the straight chain (four 150 s rounds): **251 and 257**. The 257 is thread 1 of run 2 (294 million tries).
- **I-13 ring referee: LEGAL = 1, CONTACTS = 257** (and Python's independent count agrees). Known-bad (two balls in one cell): LEGAL = 0. Archived: `archive/ring/best_ring32_257.json`.
- Its shape: **a plug about 20 layers long** (layers 26–13 around the wrap, 11–16 balls of 16 in each), layers 15–25 empty.
- **This is not a record for the 8 × 8 × 8 cube problem**, which stands at 256: it is the same chain in a different box. The ceiling is the same 301 (it comes from the arrows, not the box), and the face identity still gives 257 = 383 − 252/2: 96 avoidable faces instead of 98.
- **The box shape matters:** in a ring 4 × 4 across, a plug shows only 32 faces of skin; the 8 × 8 × 8 cube's best is a slab showing far more. Twelve gentle shoves from the earlier 248 plug reached 249 at most; the 257 came from a fresh long run.
- Not sealed in BOOK.log: the book's referee is cube-only. Sealing ring folds needs the book to accept the ring referee [AMBER].

### (B) Where the plug gives way (150 balls, rings 16 long, 2 × 120 s each) [LIT]

| cross-section | cells | contacts | full layers | shape |
|---|---|---|---|---|
| 4 × 6 | 24 | 124, 121 | 4, 3 | plug |
| 4 × 8 | 32 | 126, 123 | 3, 3 | plug |
| 6 × 6 | 36 | 123, 121 | 2, 1 | in between |
| 6 × 8 | 48 | 121, 119 | 0, 0 | lump |

- The crossover is **near 40 cells**, about half the face-count rule's 85 (v0+124). The rule counts all faces alike; a real plug must also keep its plain balls outside, which a thin plug cannot. The rule is retired as a predictor of shape [the 85: DEAD; the observed 40: LIT for these runs].
- 126 in a 16 × 4 × 8 ring is 150 balls' best at 120 s (the 16 × 4 × 4 ring reached 128 in 600 s).

### (C) The cube, from a slab, below the melting point (300 s, heat 0.35 → 0.1, from the starting snake, which is a slab) [LIT · missed]
- **246, 237, 238, 244.** All stayed slabs (thinnest-axis layers down to 8–15 balls), none better than ordinary fresh starts (240–251). Keeping the shape is not enough; the record's slab is sorted in a way these are not.
- The record itself, layer by layer along y: 59, 64, 57, 37, 16, 8, 15, 44: a slab, confirmed.

**LEDGER v0+125:** about 8 calls. Runner: 2 × 600 s, 12 shoves (10 + 10 s), 8 × 120 s, 4 × 300 s on 2 cores. I-13: ring referee ×4 (incl. known-bad). Python: counts and layer profiles. **Waste:** one analysis read runs still in progress (rerun).

---
## v0+126 (2026-12-05): the 257 holds; the record book seals folds from any box (BOOK line 27); 16 × 8 × 4 makes 243–244

**Slip first:** no predictions were written down before this turn's runs were launched. Nothing below is scored as a call [AMBER].

### (1) Pushing the 32 × 4 × 4 ring's 257 [LIT · no gain]
- Two 480 s warm runs from the 257 (heat 0.3 → 0.08): best **257**, the very same fold (coordinates identical).
- Six shoves (kick 4, 10 s, then 10 s cold): came back to 257, 254, 250, 253, 249, 257. None above.
- The 257 is locally steady under the moves we have, like the cube's 256.

### (2) Other 512-cell boxes [LIT, partial]
- Only three boxes of 512 cells have every side at least 4: 8 × 8 × 8, 16 × 8 × 4, 32 × 4 × 4.
- **16 × 8 × 4, two 300 s runs from the straight chain: 244, 243.** That is about where the cube's fresh starts land (240–251), below the long ring's 251/257 (600 s, so not equal effort).
- **64 × 4 × 2 was refused by the runner** ("--torus3 takes three even sides from 4 to 40"). Both the 2-wide side and the 64-long side are out of range. A 2-wide side meets itself (a step up and a step down land on the same cell), so each cell has 5 neighbours, not 6. Running it needs a runner change; not done [the guard: LIT, caught by a control].
- Best by box so far: **ring 32 × 4 × 4: 257 · cube: 256 · 16 × 8 × 4: 244.** Unequal search time; not a ranking yet [AMBER].

### (3) The record book seals folds from any box [LIT]
- `book_mirror_v0p1.py`: the frozen mirror plus a `ring` scheme (LX LY LZ N). It counts unordered pairs, so a 2-wide side cannot double-count. Old schemes pass through unchanged (the cube 256 still mirrors as 256).
- `book_v0p1.sh`: the frozen book.sh, pointed at the new mirror. The judge is the I-13 ring referee (`ring_judge.sh`).
- **Sealed: BOOK line 27, `ring32x4x4_257 257 86b080bfc5ca84b7 judge=257 mirror=257 chain=5cf3b21e01aea10c`.** The box is in the name; it is not a cube record.
- Known-bads, all refused: an illegal fold (two balls in one cell): "illegal fold (LEGAL=0)"; a claim of 258: "judge says 257, claim 258"; sealing the 257 twice: "already in the book".

**LEDGER v0+126:** about 9 calls. Runner: 2 × 480 s, 6 shoves (10 + 10 s), 2 × 300 s, 2 refused at start. I-13: ring referee ×4 through the book (seal + 3 known-bads). Python: mirror counts on every fold. **Waste:** two refused runs (cheap); predictions not called.

---
## v0+127 (2026-12-06): a fair race of four boxes; the runner learns thin boxes; the polisher learns any box, and the 257 survives it

Calls were written and committed before any run (`archive/ring/w31_calls.md`, commit 8791bc6). **Scored: (A) order ring > cube > 16×8×4 held by best-of-three, but by one contact each, which is within noise [AMBER]; the ring passing 250 missed; no box above 257 held. (B) the thin box below all three held. (C) no polishing gain on the 257 held.**

### (A) The fair race: 3 runs × 300 s per box, from the straight chain, same runner, same moves [LIT]

| box | neighbours a cell | ceiling | three runs | best | mean |
|---|---|---|---|---|---|
| 32 × 4 × 4 ring | 6 | 301 | 245, 244, 243 | **245** | 244.0 |
| 8 × 8 × 8 cube | 6 | 301 | 244, 243, 237 | 244 | 241.3 |
| 16 × 8 × 4 | 6 | 301 | 243, 242, 242 | 243 | 242.3 |
| 64 × 4 × 2 (thin) | 5 | 226 | 187, 184, 184 | 187 | 185.0 |

- **The three thick boxes are a dead heat at 300 s.** The spread inside one box (cube: 237–244) is bigger than the gap between boxes. The 257 and 256 came from far longer searching. No ranking of the thick boxes stands [AMBER].
- The thin box is a different game: its ceiling is **226** (each ball has 5 neighbours: one along the 2-wide side), and it reaches 187 of it (83%). The thick boxes reach 245 of 301 (81%) at the same time.

### (B) Runner v0+29: thin boxes [LIT]
- `dirs()`: the direction table built for the box. On a 2-wide side the step up and the step down are the same cell, so that side gives one direction, not two; elsewhere it is the old table in the old order. The guard now takes even sides from 2 to 64.
- Check on a 3 s thin fold: runner 175 = Python mirror 175 = I-13 ring referee 175 (legal) = any-box polisher 175.
- **Slip, caught by a person (me):** my find-and-replace also rewrote the table's own initialiser, so `dirs()` called itself and every run hung at 0% CPU. The first race launch was lost (about 600 s); fixed, smoke-tested, relaunched.

### (C) The polisher for any box (`searcher/src/bin/windows_any.rs`, `--box X Y Z`, `--out FILE`) [LIT]
- Regression: on the cube's 256 it reproduces the frozen polisher exactly (1475 windows, 9249 re-threadings, 332 ties, gain 0).
- Known-bad 1 (wrong box): the ring 257 read as a cube counts 226, not 257.
- Known-bad 2 (a dent): the 257 re-threaded at a 5-bead window to 255; the polisher finds **gain +2**, back to 257 (mirror 257, I-13 legal). A shoved-and-cooled 249 had **not** worked as a known-bad (gain 0: its cold finish already polished it).
- **The 257, polished: every window of 2–14 beads (124.8 million re-threadings) and every pair of windows up to 6 beads each (5.4 million): gain 0.** It is locally steady, as the cube's 256 was.
- The four race winners, every window up to 9 beads: gain 0 each.
- `--out` ends the single shared /tmp file that once let a polish loop copy a stale result.

**LEDGER v0+127:** about 16 calls. Runner: 12 × 300 s on 2 cores, plus 2 lost runs (~600 s each, the hang). Polisher: one 14-bead stream, one pair-6 pass, five 8–9-bead passes, two known-bads. I-13: ring referee ×2. **Waste:** the hung first launch (~600 s, two cores); one wait that overran its call.

---
## v0+128 (2026-12-06): at 900 s the ring pulls clear of the cube and the block; the thin box reaches 188 and is sealed (BOOK 28, 29)

Calls committed before any run (`archive/ring/w32_calls.md`, be6fabf). **Scored: (A) "still a dead heat" MISSED, the ring separated; "every thick box rises 3+" MISSED, the cube rose 1; "nothing beats 257" held. (B) "thin 189–195" MISSED (188); "reaches 200" correctly unlikely; "polishing gains nothing" held. (C) seal held, the 188 claim refused held (and then a real 188 appeared).**

### (A) The longer fair race: 3 runs × 900 s per box, straight start, same runner and moves [LIT]

| box | 300 s (v0+127) best | 900 s runs | best | mean |
|---|---|---|---|---|
| 32 × 4 × 4 ring | 245 | 248, 249, 251 | **251** | 249.3 |
| 16 × 8 × 4 block | 243 | 247, 243, 246 | 247 | 245.3 |
| 8 × 8 × 8 cube | 244 | 245, 245, 245 | 245 | 245.0 |
| 64 × 4 × 2 thin (ceiling 226) | 187 | 184, 186, 188 | 188 | 186.0 |

- **All three ring runs beat all six cube and block runs.** If box shape did not matter, the ring taking the top three of nine has a chance of 1 in 84 (C(9,3)). Not proof from three runs, but the dead heat at 300 s was a too-short race [ring ahead at 900 s: LIT for these runs; "box shape doesn't matter": DEAD at 900 s].
- My read: in the ring a plug shows only two small end faces, and the search can grow it layer by layer; the cube and block have to build a compact shape with more skin. The gap opens with time because growing a plug is a long, steady job.
- The cube's three 245s are three different folds (hashes 0f43…, 2e1c…, 55a7…): a plateau, like the 256 plateau.
- Still below the long-searched records: ring 257, cube 256.

### (B) The thin box's longer search [LIT]
- 900 s runs gave 184, 186 and **188**, a new best (was 187); 83% of its ceiling of 226, the same share as at 300 s.
- Polishing: the 188, every window of 2–12 beads (575,454 re-threadings): gain 0. The three thick winners, every window up to 9 beads: gain 0.

### (C) Sealed in the record book [LIT]
- **BOOK 28: `thin64x4x2_187 187 … judge=187 mirror=187`.** Known-bads refused: a claim of 188 for it ("judge says 187"); the same fold read in the 32 × 4 × 4 box ("illegal fold").
- **BOOK 29: `thin64x4x2_188 188 9c7f04b894c97710 judge=188 mirror=188 chain=fc652ad0fd687f1f`.**

**LEDGER v0+128:** about 14 calls (9 of them waits). Runner: 12 × 900 s on 2 cores (10,800 core-seconds). Polisher: one 12-bead stream, three 9-bead passes. I-13 ring referee ×4 through the book. **Waste:** one result read made while the last two runs were still going (re-read).

---
## v0+129 (2026-12-06): six runs a box, every ring run beats every cube run (1 in 924); the ring's plug condenses, it does not grow; a cube held as a slab reaches 247 but not the ring

Calls committed before any run (`archive/ring/w33_calls.md`, cf174ef). Ground arithmetic in the calls: 152 sticky balls as a 4 × 4 plug show 32 faces of skin, as an 8 × 8 slab 128, as a compact lump about 171. **Scored: (A) every ring run beats every cube run HELD; ring mean ahead by 3+ HELD (3.67). (B) "full layers rise in steps through the run" MISSED: they rise within each round and are wiped at every reheat; "the plug appears early and only tidies after" HELD. (C) "the slab start is no better than plain cube (≤ 246)" MISSED by one: two runs made 247; "it cannot learn the ring's trick" held (247 = the ring's worst run).**

### (A) Six 900 s runs each [LIT]
- Ring 32 × 4 × 4: 248, 249, 251 (v0+128) and 248, 247, 248 (new): mean **248.5**.
- Cube 8 × 8 × 8: 245, 245, 245 (v0+128) and 246, 243, 245 (new): mean **244.8**.
- **All six ring runs beat all six cube runs** (lowest ring 247 > highest cube 246). By chance, 1 in C(12,6) = 924. Exact permutation test on the difference of means (3.67): 1 of 924 arrangements as extreme, p = 0.0011.
- At 900 s the box shape matters, and the ring is the better box for this chain [LIT for this runner and these moves]. Records still: ring 257, cube 256.

### (B) Watching one ring run (30 snapshots of thread 0's current fold, every 29 s) [LIT]
- The runner anneals in 4 rounds; each reheat (near 232, 465 and 697 s) melts the fold back to about 135–141 contacts.
- **In every round the plug is there at once**: right after a reheat the balls already sit in one long, loose plug spanning 26–27 of the 32 layers. It does not start small and grow.
- **Then it condenses**: the span shrinks to 21–22 layers while the nearly full layers (14+ of 16 balls) rise from 7–11 to 15–17, and contacts climb to 239–244 by the end of the round.
- So my v0+128 read, "a plug grows a layer at a time", is wrong in its mechanism: it is a long loose plug squeezing shorter [DEAD]. The ring's advantage stays: it gives the melted chain a plug shape for free, and condensing a plug is a one-way, one-axis job.

### (C) The cube started as a slab and held below melting (heat 0.35 → 0.1, one round) [LIT]
- **242, 247, 247** (mean 245.3). Thinnest-axis layer profiles stayed slab-like (e.g. 25, 48, 63, 64, 57, 33, 4, 6).
- Even with plain cube runs (mean 244.8, best 246), within noise; equal to the ring's worst run, below its mean. The slab's two 8 × 8 faces (128 faces of skin) cannot become the ring's two 4 × 4 ends (32): the trick belongs to the box.

**LEDGER v0+129:** about 14 calls (8 waits). Runner: 9 × 900 s on 2 cores (8,100 core-seconds), 30 snapshots. Python: profiles, permutation test (924 arrangements, exact). **Waste:** one wait that overran its call because I misread a run's elapsed time.

---
## v0+130 (2026-12-06): the ring reaches 263 (BOOK 30); the cube must break its symmetry before it can squeeze; a wider ring does as well as the 4 × 4

Calls committed before any run (`archive/ring/w34_calls.md`, 2c5a81a). **Scored: (A) "16 × 4 × 8 below 248.5" MISSED (mean 250.0); "32 × 2 × 8 near 188" HELD (191); "above 195" correctly unlikely. (B) the cube film call HELD. (C) "neither run from the 257 beats it" MISSED, both did (263, 260); "at least one returns to 250+" held.**

### (C) Two 900 s runs started from the 257, heated to 0.4 (just above melting) [LIT]
- **263 and 260.** The 263: I-13 ring referee LEGAL = 1, CONTACTS = 263; mirror 263. 222 of 300 beads moved from the 257: a reworked fold, not a touch-up.
- **Sealed: BOOK 30, `ring32x4x4_263 263 a82e1ad7b25f922c judge=263 mirror=263 chain=f49a9d14b91e6df0`.** Known-bad, a claim of 264: refused ("judge says 263").
- Polished, every window of 2–12 beads (11.1 million re-threadings): gain 0.
- Why heat 0.4 worked where v0+126's warm runs (0.3 → 0.08) came back to the very same 257: just above melting, the plug partly melts and re-squeezes, four times a run; below it, the fold only shuffles in place [AMBER: two runs].
- **Not a record for the cube** (still 256). Ring best: 263 of a ceiling of 301.
- [nobody asked] The 263's sticky core is split in two by a wall of plain balls: its layers 8 and 9 hold 12 and 10 balls, none sticky. The best 16 × 4 × 8 fold shows the same dip (7 and 6 sticky in its middle layers) [observed; why: AMBER].

### (A) Ring widths, 3 × 900 s each, from the straight chain [LIT]

| box | ends of the plug | neighbours | ceiling | runs | mean |
|---|---|---|---|---|---|
| 32 × 4 × 4 (v0+128/129) | 16 | 6 | 301 | 248, 249, 251, 248, 247, 248 | 248.5 |
| 16 × 4 × 8 | 32 | 6 | 301 | 253, 249, 248 | 250.0 |
| 32 × 2 × 8 | 16 | 5 | 226 | 190, 194, 189 | 191.0 |

- 16 × 4 × 8 against 32 × 4 × 4: difference 1.5, permutation test p = 16/84 = 0.19. **Level, not better or worse** [AMBER]. Its best fold is a plug of 5 full layers (of 32).
- **My skin rule (fewer end faces wins) is not enough** [DEAD as a predictor between these two]: 64 end faces did as well as 32.
- 32 × 2 × 8 beats 64 × 4 × 2 (mean 191 against 186) at the same ceiling of 226: the best 5-neighbour box so far, 194 (86%).
- Fairness note: the last 32 × 2 × 8 run ran alone for its final minutes, with both cores. It scored lowest (189).

### (B) Filming the cube (30 snapshots of one 900 s run) [LIT]
- After every reheat the cube is a cloud: every layer along every axis holds 20–50 of 64 balls.
- **Late in each round it breaks the symmetry**: it picks one axis, empties one or two layers there (down to 3–6 balls) and fills others to 60–64 of 64, which is a slab. It picked y, then x, x, z in the four rounds. The slab appears only about 170 s into a 232 s round.
- The ring's plug is there from the first snapshot after a reheat. **The ring box breaks the symmetry for the chain; the cube must spend its round doing it.** This replaces "a free plug" as the read of why the ring wins at equal time [AMBER, one film each].
- The film's run reached 243.

**LEDGER v0+130:** about 17 calls (9 waits). Runner: 9 × 900 s on 2 cores, 30 snapshots. Polisher: a 12-bead stream on the 263. I-13 ring referee ×3 (check, seal, known-bad). Python: profiles, one permutation test. **Waste:** none beyond waiting.

---
## v0+131 (2026-12-07): warm and settle again: the ring climbs 263 → 265 → 267 (BOOK 31, 32); the cube's 256 does not move; the "wall" is a lamella

Calls committed before any run (`archive/ring/w35_calls.md`, 48b7412). **Scored: (A) "at least one beats 263" HELD (265, 267); "any reaches 270" correctly unlikely. (B) "at least one beats 256" MISSED; "all three come back to 250+" HELD. (C) "a wall in most good ring folds" HELD (43 of 46); "more common higher up" HELD (every fold from 252 up).**

### (A) From the 263, three 900 s runs at heat 0.4 [LIT]
- **265, 263, 267.** The 265 (122 beads moved): I-13 legal, **BOOK 31**; a claim of 266 refused. The 267 (142 beads moved from the 263, 124 from the 265): I-13 LEGAL = 1, CONTACTS = 267, **BOOK 32, `ring32x4x4_267 267 412f22f1dde5f81c judge=267 mirror=267 chain=49656defd777d32c`**; a claim of 268 refused.
- The ladder so far: 257 → 263 → 265 → 267, each by melting the best a little and letting it settle. 34 short of the ceiling of 301. Ring folds; the cube record stays 256.
- **Lost runs, caught by me:** the first third pair (ring and cube) was stopped while I was paused and wrote nothing (the runner writes only at the end). Both were rerun with new seeds (41106, 41107); the 267 came from the rerun.

### (B) From the cube's 256, three 900 s runs at heat 0.4 [LIT · missed]
- Best in all three: the 256 itself (never beaten). Their best folds after leaving the start: 254, 255, 256, 256, 255. The two away-256s are 30 and 32 beads from the record (see the check output in the commit for whether they were already among the known plateau folds).
- The trick that lifted the ring did not lift the cube. My read: the cube must re-choose its slab axis after every partial melt (v0+130's film), the ring never has to [AMBER].

### (C) The wall of plain beads is a lamella [LIT for the count, AMBER for the reason]
- **Name, STOP-FLAG-INFORM on my own word:** "wall" → **lamella**; whole layers of one kind sorted between layers of the other is **lamellar microphase separation**, what chains of two bonded kinds of bead do when they cannot fully separate.
- Lamella = a layer inside the plug with 8+ balls and no sticky ball, sticky layers on both sides. **43 of 46 distinct 32 × 4 × 4 folds scoring 248+ have one; every fold from 252 up does.** Many are relatives of the 257 lineage; across separate fresh runs, 6 of 8.
- Not one long plain stretch parking: the 263's lamella holds beads 35–51, 79–80, 221–222, 252–265 and 291–296. The chain's longest plain run is 6 (192–197).
- Why, from the faces: a 4 × 4 wrap-around cross-section has no "outside" beside the plug. Plain balls mixed into a layer meet sticky ones sideways (up to 4 in-layer faces); sorted into their own layer they meet them only along the ring. Measured: the 263 (with lamella) wastes 46 sticky faces sideways on plain balls and 16 along the ring; a 248 without one wastes 67 and 24 [one pair: AMBER].
- The 265 and 267 keep it (layers 8, and 8–9).

**LEDGER v0+131:** about 13 calls (6 waits). Runner: 6 × 900 s on 2 cores, plus 2 lost runs (~900 s each, both cores) rerun. I-13 ring referee ×5 (2 checks, 2 seals, 2 known-bads… one shared). Python: lamella census over 46 folds, face directions. **Waste:** the two lost runs.

**v0+131 addendum (same day):** the two away-256s from (B) are **new** plateau folds, not among the 50 on disk; saved as `plateau256/W35a.json` and `W35b.json` (52 known). The cube's 256 plateau keeps widening while its top does not move. Correction to the ledger line above: I-13 ring referee ×6 (2 direct checks of the 265 and 267, 2 seals, 2 refused claims).

**v0+131 correction (same day):** "The 265 and 267 keep it (layers 8, and 8–9)" is wrong under this block's own rule (8+ balls, none sticky, sticky on both sides). The 267's lamella is **layer 8 only** (10 balls, none sticky); its layer 9 holds 6 balls, none sticky, below the 8-ball line. The 265's is layer 8 (10 balls; its layer 9 has 1 sticky). Caught when drawing the ad, whose first draft also marked a plain end-cap layer as a lamella; both fixed.

---
## v0+132 (2026-12-07): the ladder stalls at 267 (no heat beats it); the 267 has at least 7 twins, all with the lamella at layer 8; a placed lamella could not be built yet

Calls committed before any run (`archive/ring/w36_calls.md`, 3ac2f51). **Scored: (A) "at least one beats 267" MISSED; "0.38 mostly returns the 267" HELD, but so did every heat; "0.40 best" NO WINNER (no heat beat 267; 0.40 found 4 of the 6 new twins). (B) "the lamella start begins higher" held on paper (186 against 183), but the start had no real lamella; "ends higher" held on paper (251 against 250, one run each: noise).**

### (A) From the 267: 2 × 900 s at heat 0.38, 0.40 and 0.42 [LIT]
- **All six runs: best 267, the start itself.** The ladder 257 → 263 → 265 → 267 stalls here this round.
- Best folds after leaving the start (beads moved from the 267): 0.38: 267 (47), 264 (33), 266 (29), 266 (47); 0.40: 267 (43), 267 (16), 267 (104), 267 (82); 0.42: 266 (113), 267 (19), 262 (56), 265 (50).
- **The 267 is a plateau: 7 distinct 267 folds** (the record and 6 twins, 16 to 104 beads from it), saved in `archive/ring/plateau267/`. **Every one has the lamella at layer 8**; one (7bf48672) has it at layers 8–9. Like the cube's 256, the best has many equal neighbours, and no better one turned up within reach.
- All heats wander about as far (16–113 beads); none climbs. Two runs a heat cannot rank them [AMBER].

### (B) Starting with the lamella placed on purpose [DEAD as built; the question stays open]
- `archive/ring/w36/build_start.py`: a greedy chain-laying walk (one-step lookahead), 400–3000 tries per mode.
  - **soft aim** (sticky beads penalised in layers 7–8): legal start, 186 (I-13 legal). But no real lamella: layers 7–8 still held 6 and 2 sticky beads.
  - **control** (no lamella aim): legal start, 183.
  - **hard rule** (no sticky bead in 7–8): the walk built its plug around the other side of the ring, missing the zone: 183, no lamella.
  - **box rule** (sticky only in layers 0–6 and 9–15, forcing both blocks): all 3000 walks dead-ended. Needs a walk that can back up.
- 900 s runs from the soft-aim start and the control: **251 and 250.** One run each, and the soft start had no real lamella, so this says nothing yet about a placed lamella.

**LEDGER v0+132:** about 17 calls (9 waits). Runner: 8 × 900 s on 2 cores. Constructor: 4 modes, ~5,300 walks. I-13 ring referee ×4 (the built starts) plus 2 loud failures on missing files (my path slip). **Waste:** the path slip; the hard and box constructor modes (no usable start).

---
## v0+133 (2026-12-07): no twin climbs; the plateau grows to 10; "layer 8" was inheritance, not a place; the backtracking builder fails too

Calls committed before any run (`archive/ring/w37_calls.md`, 4d42b37). **Scored: (A) "a twin beats 267" MISSED. (B) "the shift keeps every score" HELD (0 of 217 changed); "the twins' place is inheritance" HELD. (C) "the builder finds a legal start" MISSED; the rest could not be scored.**

### Concept flag, on my own v0+132 claim [STOP-FLAG-INFORM]
- The ring wraps, so sliding a whole fold along it changes nothing: a **translation symmetry**. "All seven 267s have the lamella at layer 8" says only that they share a frame, inherited from the 257 they all descend from. The meaningful measure is where the lamella sits **within the sticky core**, which survives any slide.

### (B) The shift control and the lamella's place within the core [LIT]
- All 7 twins slid by each of 1–31 layers: **score unchanged in all 217 cases**; I-13 on one slid copy (13 layers): LEGAL, 267. A known-good that must stay silent, and did.
- Share of sticky beads on the smaller side of the lamella: **every twin 0.29**, the same as their ancestor, the long-run 257 (0.29). In independent runs: 0.20, 0.22, 0.24, 0.28, 0.36, 0.40, 0.43, 0.45, 0.50. **The lamella has no preferred place; the twins inherited theirs.** Its presence in good folds (v0+131) stands; v0+132's ad line about "the same spot" is withdrawn.

### (A) Warming each of the 6 twins (heat 0.40, 900 s) [LIT · no climb]
- All six: best 267, the start. Away bests: 267, 265, 266, 267, 264, 266, 266, 265, 266, 267, 265, 265.
- 3 more distinct 267 folds found: **the 267 plateau now holds 10** (`archive/ring/plateau267/`).
- Counting the earlier six runs from the record, 12 warm runs from the plateau have not climbed. The warm-and-settle ladder has stopped [LIT for 12 runs].

### (C) The backtracking builder [DEAD as built]
- `archive/ring/w37/build_bt.py`: depth-first, best-first ordering, backs up when stuck, node budget.
  - v0: sticky beads confined to layers 0–6 and 9–15 (box) or 0–15 (control), plain to 19 layers. **No walk finished, in either mode.** My fault in part: 304 cells for 300 beads asks for a near-perfect packing.
  - v0.1: plain beads anywhere. Still none finished.
  - v0.2: a reach check (the next sticky bead must be able to get back to an allowed layer in time). Still none.
  - Debug: with no zone rule at all it finishes instantly (164). **The hard zone rule is what traps it**: the walk packs tightly, drifts around the wrap, and backing up 20,000–50,000 steps cannot undo an early mistake.
- The honest next tool is a nudge inside the runner's own scoring (a small reward for plain beads in chosen layers), not a hand-built walk. No runs from built starts this round.

**LEDGER v0+133:** about 20 calls (6 waits). Runner: 6 × 900 s on 2 cores. Builder: 3 versions + 1 debug, all quick. Python: 217-case shift test, lamella placement over 23 folds. I-13 ×1 (the slid copy). **Waste:** the three builder versions; two waits that overran.

---
## v0+134 (2026-12-07): the stripe is plain runs, not a zig-zag's shadow; the 267 plateau is 3 families; shoves don't climb; the runner learns a wall reward, and it doesn't help yet

Calls committed before any run (`archive/ring/w38_calls.md`, 4dfeec1). **Scored: (Q) "lamella beads mostly from -s-s- sites" MISSED (0%); "bonds leave along the ring" held but is true by construction (see below); "both side layers sticky-rich" MISSED (one side ~50%, the other usually plain). (M) "one family" MISSED (3 families at ≤50 beads). (P) "a shove beats 267" correctly unlikely. (R) the reward was built and tested.**

### (Q) His question: is the stripe "- - - - plus a -s-s-s- shadow", anisotropic? [LIT]
- Reading taken: the lamella = the plain halves of alternating chain stretches, their sticky halves a "shadow" in the next layer, direction-dependent. STOP-FLAG-INFORM: his word "antistropiced" names **anisotropic** (different along different directions).
- **Not zig-zag halves:** 25% of the chain's plain beads sit at -s-s-s- sites (37 of 148), but **0% of the lamella's beads** do, in all ten 267s. The lamella is built from plain *runs* (consecutive plain beads), not from alternating stretches.
- **No shadow on both faces:** the layer on one side is 50% sticky; on the other side it is usually a thin second plain layer (0% sticky). The wall is about 1½ plain layers, sticky on one face only.
- **My own flag:** "100% of chain bonds leaving the lamella run along the ring" is true by construction (leaving a whole layer can only go along x), so it is not evidence of anisotropy [that number: DEAD as evidence].
- Real anisotropy: 41–42% of all chain bonds run along the ring, against 33% if no direction were favoured [LIT, mild].

### (M) Map of the 267 plateau [LIT]
- Ten folds, pairwise 13–116 beads apart (best slide around the ring). Linked at ≤ 30 beads: 7 families; at ≤ 50: **3 families**. Nearest twin per fold: 13, 13, 16, 16, 16, 34, 34, 36, 70, 90.

### (P) Bigger push: one shove per 267 (kick 6, 10 s, then 50 s cool) [LIT · no climb]
- Bottoms: 260, 262, 265, 264, 263, 261, 263, 258, 258, 258. None reached 267.

### (R) Runner v0+30: `--wall X1 X2 W` [LIT for the tool; no gain yet]
- A bias on acceptance only: plain beads in layers X1–X2 count +1, sticky −1, times W, over the moved beads (the same pattern as `--pull`). The contact count and best fold are untouched, so no score can be inflated by it.
- 8 s checks from the straight chain: no reward 237 (layers 7–8 sticky 10, 8); W = 0.5: 235 (2, 0); W = 5: 228 (0, 1). The reward clears the layers; strong reward costs contacts. Runner = mirror in all three.
- **Two 900 s runs at W = 0.5: 250 and 248** (I-13: the 250 legal). Mean 249 against the six plain 900 s runs' 248.5: no difference at two runs [AMBER]. The wall layers still held a few sticky beads (2, 4 and 5, 1) by the end.

**LEDGER v0+134:** about 12 calls. Runner: 10 shoves (60 s each), 3 × 8 s checks, 2 × 900 s. Python: stripe measures and the plateau map. I-13 ×1. **Waste:** none beyond waiting.

---
## v0+135 (2026-12-07): how many rows of sticky beads (his question) [LIT]
- Read as: slices across the ring (each 4 × 4 = 16 cells), counted in the 267 record; straight lines of 4 inside a slice counted as a second reading.
- **The 267: 18 of the 32 slices hold sticky beads; 7 are sticky-rich (12+ of 16); 1 is all sticky (16 of 16).** Per slice, around the ring: 6, 2, 1, 10, 11, 12, 12, 8, 0, 0, 7, 16, 15, 5, 1, then 12 empty slices (0 beads), then 12, 12, 12, 4, 6. (Slices 8–9 hold beads but none sticky: the stripe.)
- Straight lines of 4 sticky beads inside a slice: 41 of 256 possible.
- Across all ten 267s: 17–18 slices with sticky, 7 sticky-rich, 1 all-sticky in every one; 38–43 lines of 4. The count is a plateau trait, not one fold's accident.

---
## v0+136 (2026-12-07): the 267 cut into 17.5-bead chunks (his request) [LIT]
- STOP-FLAG-INFORM: a bead cannot be split, so 17.5-bead chunks are chunks of 17 and 18 alternating, cut at floor(17.5·k) (a Beatty sequence): 0, 17, 35, 52, 70, … 297. That makes 17 chunks of 17–18 beads and a 3-bead stub (297–299). (First stated as a 2-bead stub in the reply; corrected before shipping.)
- Each chunk lands in 2–7 neighbouring slices of the ring (most in 3–5): the chain lays itself down chunk by chunk, roughly in order around the ring. Chunks 1–5 fill slices 2–8; 6–11 cross the wrap (26–31 and 0–4); 12–13 cross the stripe (chunk 13, beads 210–226, spans slices 4–12, the main bridge over it); 14–18 fill slices 9–14.
- Of the 267 hugs, 59 are inside a chunk and 208 between chunks (78%). Chunks 4, 5 and 13 make the most hugs with others (37 each); chunk 12 (only 4 sticky of 18) the fewest (10).

---
## v0+137 (2026-12-07): 17.5 as an overflow (his framing: valence 9.8–10.2, a binary word of 16/32, "17.5 is an overflow")
- STOP-FLAG-INFORM, concepts: chemical **valence** is the number of bonds an atom makes (carbon 4, at most ~6–7); 9.8–10.2 is not a valence. Ten is the **closed shell** (10 electrons, neon), the "noble" idea of earlier turns; the lattice's own number is the **coordination number** (6 neighbours, 4 free mid-chain). "Gray space bit" read as **Gray code** (a binary order where neighbours differ by one bit).
- **The overflow, measured [LIT]:** a ring slice is a 16-cell word (4 × 4). 17.5 / 16 = 1.094, an overflow of 9.4%. **None of the 17 full chunks fits in one slice**; they touch 2–9 slices (min 2).
- Nearest real number to his 10: beads of a chunk spilling outside its fullest slice, **mean 10.4** (7–14) [LIT, outside 9.8–10.2]. A chunk puts only ~7 beads in any one slice: chunks lie along the ring, not across it.
- Nothing else measured lands in 9.8–10.2 (sticky per chunk 8.82, plain 8.65, hugs per sticky bead 3.51, beads per occupied slice 15.0). One listed candidate, "sticky per chunk + 1 = 9.82", was a forced fit (the +1 was invented) [DEAD as evidence].

---
## v0+138 (2026-12-07): one tie joins the two sides (his "valence and bits to cross a nibble to join two sides") [LIT]
- STOP-FLAG-INFORM: his "conglomerate" fits loosely; the exact term for a chain stretch running through a non-sticking layer to join two packed blocks is a **tie molecule** (tie chain). His "nibble" (4 bits): a 4 × 4 slice of 16 cells is addressed by exactly a nibble.
- Joins are of two kinds: **bonds** (the chain, the "valence") and **hugs** (sticky contacts). Across a stripe 2 slices thick, no hug can reach.
- **In all ten 267s: exactly one stretch of chain crosses the stripe (beads 221–222), and 0 hugs join the two sticky blocks.** The two blocks are held together by one tie of 3 bonds. Beads 0–220 on one side, 223–299 on the other.
- The tie is a straight rod along the ring: beads 218–226 run x = 5 … 12 at one place in the cross-section, sequence H H H P P H H (as bits 111 00 11). The "00" — the two plain beads — sit one in each stripe slice (8, 9).
- Sticky split at the tie: 108 before, 44 after = 71 : 29, the same split the lamella share gave (v0+133). One cut, two measures, one number.

---
## v0+139 (2026-12-07): the tie, tested three ways
- **(1) Cut test [LIT]:** a cut between beads 221 | 222 leaves **0 hugs** across, in all ten 267s. Known-bad cuts at bead 150 and 75 leave 45–58 and 45–53: the test can fail, and does where it should.
- **(2) Ties in other folds [LIT]:** independent ring folds (245+) cross each stripe with **1–7 ties, mostly 2–3**; only one independent fold (w32 r1, 248) uses a single tie. Every descendant of the 257 uses the same single tie (beads 218–226, HHHPPHH or HHHPPHHH). One tie is this lineage's habit, not a rule. The single-tie lineage is the one that reached 257–267; multi-tie folds top out at 251 — a correlation tangled with lineage [AMBER].
  - **Every tie in every fold crosses on a plain run of at least 2 (PP or longer); none on a single plain bead [LIT].**
- **(3) The pattern [AMBER]:** HHHPPHH occurs 3 times in the chain (beads 92, 218, 288); the tie uses 218. The chain's bits offer three places; something else picks one. (HPPH: 26 times; PP: 70.)

---
## v0+140 (2026-12-07): the tie, separated from the family; a law that is only geometry; the 92 copy refused

Calls committed before any run (`archive/ring/w39_calls.md`, 9241688). **Scored: (A) "a warmed 251 passes 257" MISSED (256, 255); "they keep 2+ ties" HELD. (B) "a stripe tied near bead 95" MISSED; "within 5 of the control" not scorable (no stripe); the 288 copy ruled out by arithmetic, HELD. (C) "1-slice stripes still use 2+ plain beads" MISSED (31 of 42 use one).**

### Correction to v0+139 [DEAD]
- "Every tie crosses on a plain run of 2 or more" was measured on the beads *around* each crossing; the extra plain beads sat just outside the stripe. Counting beads *inside* the stripe, 31 of 42 crossings of 1-slice stripes use exactly one bead.
- What holds, over 87 crossings in 51 folds: no crossing uses fewer beads than the stripe is thick (0 violations). This is geometry, not a finding: a stripe has no sticky beads and a chain step moves at most one slice [LIT as a passing known-good]. Minimal crossings are the common case: 31 of 42 (1-slice), 34 of 43 (2-slice).

### (A) Warming the independent multi-tie 251s (heat 0.40, 900 s) [LIT]
- race900 251 → **255** (2 ties, beads 34 and 253); long600 251 → **256** (2 ties, beads 126 and 192). Neither passed 257; both kept 2 ties.
- **A 2-tie fold reached 256, one short of the single-tie 257.** One tie is not needed to get near the top; v0+139's "single tie goes with high scores" loses most of its weight [AMBER → weak].

### (B) Steering the tie (runner v0+31: `--split K W` with `--wall X1 X2 W`) [LIT for the tool]
- `--split`: beads before K rewarded below the wall, beads from K on above it. Bias only, like `--wall`; the contact count and the best fold are untouched.
- **Arithmetic first:** a tie at the 288 copy would split the sticky beads 148 : 4 — no second block to tie. Ruled out without a run. The 92 copy: 48 : 104. The real tie (218): 107 : 44.
- 8 s checks: K = 95 put 95/95 beads below and 171/205 above; K = 222 put 212/222 and 75/78.
- **900 s: control K = 222 → 250, tie at bead 221 (the known tie reproduced). K = 95 → best 251 (I-13 legal) with no stripe at all; its other thread 248 with a stripe tied at bead 237, not 95.** The chain would not hold a tie at the 92 copy under this steering [one run each: AMBER].

---
## v0+141 (2026-12-08): the 2-tie family climbs to 261; bead 95 refused twice; the inside/around counts made separate

Calls committed before any run (`archive/ring/w40_calls.md`, aecf3b0). **Scored: (A) "passes 257" HELD (259, 261); "reaches 263+" MISSED; "stays 2-tie if it climbs" HELD (261: 2 ties). (B) "a tie within 10 beads of 95" MISSED. (C) the known-bad fired, HELD.**

### (A) The ladder from the 2-tie 256 (warm 0.40, 900 s rungs) [LIT]
- Rung 1: **259** (two stripes, 5 ties). Rung 2: 259, no gain (best 259). Rung 3 (two runs from the 259): **261** and 259.
- **The 261: I-13 LEGAL = 1, CONTACTS = 261**; mirror 261. One stripe (slices 10–11), crossed by **2 ties** (beads 127–129 and 192–196). 294 of 300 beads differ from the 267 even after the best slide: a separate family. Archived `best_ring32_2tie_261.json`.
- **A multi-tie family climbed 256 → 259 → 261 by the same warm-and-settle ladder.** The single-tie family's only remaining edge is its head start (267 vs 261) [single tie as a cause: DEAD].

### (B) Bead 95, gently (wall 0.15 + split 0.15, 900 s), then a free settle (heat 0.30, 900 s) [LIT · refused]
- Gentle run: 249, 249, 247: the two best folds have **no stripe**; the third has one stripe tied at beads 46, 90, 113 and 231 — the 90 is within 5 of 95, but alongside three others.
- Free settle from the 249: **257** (I-13 not run; mirror 257), one stripe crossed 4 times (beads 184, 222, 237, 283) — the steered layout did not survive the settle.
- Twice now the chain has not held a single tie near bead 95 [AMBER, 3 runs].

### (C) `stripe_tools.py` (v0 + v0.1): the inside/around counts made separate [LIT]
- Named functions: `beads_inside(P, region, a, b)` and `beads_around(seq, a, b, m)`, plus `stripes()` and `crossings()`.
- Known-bad replaying the v0+139 slip, over 56 ring folds: **35 crossings of 1-slice stripes use one bead inside; all 35 have "PP" within the 3-bead margin around.** The two counts disagree in every case — exactly how the wrong rule looked true. (v0, on a 12-fold sample, found no such crossing and could not fire; widened to the archive in v0.1.)

**LEDGER v0+141:** about 13 calls (5 waits). Runner: 6 × 900 s on 2 cores, three rounds. I-13 ×2 (259, 261). Python: stripe_tools + the known-bad over 56 folds. **Waste:** the first known-bad sample was too small to fire.

---
## v0+142 (2026-12-08): every ladder has stalled; both families sit on plateaus; bead-95 steering retired

Calls committed before any run (`archive/ring/w41_calls.md`, 7152829). **Scored: (A) "the 261 passes 263" MISSED; "reaches 267+" MISSED. (B) "a never-warmed fold climbs 3+" MISSED. (C) retirement done.**

### Concept check before running
- The 267 plateau's 3 families (v0+134): families 1 and 2 had each been warmed already (12 runs, v0+132/133). Only family 3 (`8df40080`) never had been. Warming the others again would have repeated spent work; skipped.

### (A) Three more rungs from the 2-tie 261 (heat 0.40, 900 s; 4 runs) [LIT · stall]
- Best of every run: 261, the start. Away bests 258–261.
- **The 261 has twins:** two other 261 folds, 36 and 42 beads from it (6 and 2 ties). Saved in `archive/ring/plateau261/`. The 2-tie family has its own plateau, as the 267 does.

### (B) Folds never warmed [LIT · no climb]
- Family 3 of the 267 plateau (`8df40080`): best 267, the start. One away fold is a **new 267** (`2ac71990`, 68 beads from the start): **the 267 plateau now holds 11.**
- The bead-95 settle's 257: best 257, the start (away folds 257, 4–7 ties).

### (C) Bead-95 steering retired [graveyard/steer_bead95.md]
- Three runs refused it; the control at 222 always worked. Leading guess: a split at 95 leaves 48 sticky beads on one side (32 : 68), too few to hold a stripe.

### Where this leaves the warm-and-settle ladder
- It lifted the single-tie family 257 → 263 → 265 → 267 and the 2-tie family 256 → 259 → 261, then stopped both. 18 warm runs from the 267 plateau and 4 from the 261 have not climbed. Each family's top is a plateau the ladder can walk along but not up [LIT for these runs].

---
## v0+143 (2026-12-08): joints polished, plateaus walked, the ring thread banked

Calls committed before any run (`archive/ring/w42_calls.md`, 4e88b3a). **Scored: (A) "a pair gain at the ties" MISSED (0). (B) "most snapshots at the top" HELD (30/30); "10+ distinct" HELD (30); "wanders 50+ beads" MISSED (26 and 45). (C) WORKFLOW written.**

### (A) Pair re-threading focused on the joints (`windows_any` v0.1: `--focus "beads" R`) [LIT]
- 261, both windows within 6 beads of its ties (127–129, 192–196), up to 8 beads each: **gain 0** over 21.4 million re-threadings (30,730 ties).
- 267, within 4 beads of its tie and its stripe-face sticky beads (17 beads): **gain 0** over 11.8 million; every change cost 3+ (no ties): the stripe faces are packed solid.
- Regression: no focus, pair 4 on the 261: gain 0, as before.
- Known-bads: the single-window dent of the 257 could not be repaired by pair mode (a one-window repair is not a pair move — the wrong kind of known-bad, caught by me). Replaced by the 267 dented at two windows (beads 195–199 and 40–44, 262): **focused pair mode found +5, back to 267** [the method works].

### (B) Cold plateau walks (600 s at heat 0.02, 30 snapshots each) [LIT]
- From the 267: **30/30 snapshots at 267, all 30 distinct**, 6–26 beads from the start (widest pair 33). From the 261: **30/30 at 261, all distinct**, 15–45 beads from the start (widest pair 50). **None above the start.**
- Both tops are wide plateaus; the 267's walk stays nearer home than the 261's. The machine restarted during the walks; both restarted from scratch and ran their full 600 s (the first 4 snapshots read were from the restart).

### (C) `archive/ring/WORKFLOW.ascii` + `WORKFLOW_reader.html` [LIT]
- One page: six tracks (boxes, why the ring wins, the ladder, the stripe, tools, his frames), legend, scoreboard (control vs person), every retracted LIT stamp, and what the board cannot see. Reader at 60/100/150 columns.

---
## v0+144 (2026-12-08): the hour-long walk; a slice rebuilt whole; the cube's plateau counted

Calls committed before any run (`archive/ring/w43_calls.md`, 0851186). **Scored: (A) "40+ new in the last 50 snapshots" HELD, barely (~42); "none above 267" HELD. (B) "90+ distinct cube 256s" HELD (99); "a warmed never-warmed 256 beats 256" correctly unlikely. (C) "a slice-rebuild gain" correctly unlikely (0); "a dented slice fully repaired" MISSED (+3 of 5: the dents span two slices).**

### (A) The 267, walked cold for 3,600 s in six 600 s legs (heat 0.02, 198 snapshots) [LIT]
- **198 of 198 snapshots at 267, 184 distinct folds, none above.** New folds per quarter: 49, 47, 46, 40 — the walk has begun to revisit, slowly. Distance from the start never passed 27 beads.
- Read [AMBER]: the cold walk explores a large cloud of 267s close to the record and has not exhausted it; it is too cold to cross to the far families (the 3 families of v0+134 sit up to 116 beads apart). Not small enough to suggest a hidden higher fold; not exhausted enough to call the count.
- **Restart-safe legs:** the machine restarted twice this turn and relaunched the first, single-run batch from scratch. The walks were rebuilt as 600 s legs, each from the previous leg's last snapshot, finished legs skipped on re-run. Slip, caught by me at once: leg seeds must be multiples of 1000 for the runner to write snapshots; relaunched with seeds stepping by 1000.

### (B) The cube [LIT]
- Cold walk from the 256, 1,800 s in three legs (99 snapshots): **99 of 99 at 256, all distinct, none above**, within 30 beads of the start.
- The two never-warmed cube plateau folds (W35a, W35b), warmed at 0.40 for 900 s: both 256, no climb. (The record itself was warmed three times in v0+131.)
- The cube's 256 is a wide plateau too, like the ring's 267.

### (C) Rebuilding whole slices (`windows_any` v0.2–v0.3: `slice LMAX WIDTH`) [LIT]
- Every chain piece passing through a band of WIDTH adjacent ring slices is re-threaded together, every combination (pieces up to 12 beads; a cap of 20 million combinations per band).
- **Gain 0 on the 267 and the 261 at widths 1, 2 and 3** (up to ~40 million combinations a fold). At width 3 one band per fold hit the cap (not fully searched); at width 2 one band of the 261 did.
- Known-bad: the 267 dented at two windows (262): **+3 at every width** (not the full +5: each dent spans two slices; the pair mode of v0+143 gets all 5).
- Width 1 is small (~1,300 combinations): a single slice's pieces are short and pinned at both ends.

---
## v0+145 (2026-12-08): the 267 plateau is at least four islands; the wide ring climbs to 258; the capped bands, honestly

Calls committed before any run (`archive/ring/w44_calls.md`, 52caec9). **Scored: (A) "within 30 beads of another family" MISSED (66 nearest); "dips and recovers" HELD; "above 267" correctly unlikely. (B) "still gain 0" HELD where it finished (1 of 3 bands); 2 bands still capped. (C) "the wide ring passes 257" HELD (258); "passes 267" correctly unlikely.**

### (A) Warm walk from the record 267 (heat 0.15, three 600 s legs, 99 snapshots) [LIT]
- **98 of 99 snapshots at 267 (one at 266), none above.** Heat 0.15 barely dents a fold this tight.
- **The 267 plateau now has 4 families** at the 50-bead linkage of v0+134: the eleventh fold (`2ac71990`, v0+142) sits apart from the rest. The walk stayed within 18 beads of its own family (nearest approach 1) and came no closer than **66, 92 and 93 beads** to the other three.
- At heat 0.15 the families are separate islands; whether a hotter walk joins them is open [AMBER].

### (B) The capped bands, rerun one at a time (`windows_any` v0.4: env `SLICE_X`, `SLICE_CAP`) [LIT, partial]
- Regression with the default cap: identical (267, width 2: 699,548 re-threadings, gain 0).
- 261, width 2, band at slice 13: **finished, 191.5 million combinations, gain 0** (best −2).
- 261 width 3 (slice 12) and 267 width 3 (slice 11): **still capped at 200 million**, no gain within (best −2, −4). These two bands are not fully searched; finishing them needs shorter pieces or a smarter search.

### (C) The wide ring 16 × 4 × 8, given the ladder (heat 0.40, 900 s rungs, from its 253) [LIT]
- Rung 1: 253 (no climb). Rung 2: **254**. Rung 3: **258**. **I-13: LEGAL = 1, CONTACTS = 258.** Archived `best_ring16x4x8_258.json`.
- Shape: two sticky blocks (slices 5–7, 10–12; 32 cells a slice) with a dip at slices 8–9 (6 and 9 sticky) — a stripe forming, not yet clean.
- The wide ring climbs on the same ladder; it is 9 behind the 32 × 4 × 4's 267, from three rungs.

**LEDGER v0+145:** about 13 calls (5 waits). Runner: 3 × 600 s walk legs, 3 × 900 s rungs. Polisher: ~590 million slice combinations in three bands. I-13 ×1 (258). **Waste:** one wait overran its call; a restart, absorbed by the legs.

---
## v0+146 (2026-12-08): heat carries the 267 off its island into new, lower valleys; the wide ring stalls at 258; one band finished, one needs a bound

Calls committed before any run (`archive/ring/w45_calls.md`, b935093). **Scored: (A) "the wide ring passes 260" MISSED (258); "reaches 267+" correctly unlikely. (B) "within 30 beads of another family" MISSED (63 nearest); "a cooled end returns to 267" MISSED (263–264); "a cooled end lands nearer another family than home" MISSED (home was nearest every time). (C) "the bands finish with pieces ≤ 8" HELD but hollow (see below); "gain 0" HELD.**

### (B) Hot walk from the record 267 (heat 0.28, three 600 s legs, each end cooled 120 s) [LIT]
- Hot snapshots: 262–267 in leg 1, 261–266 in leg 2, 260–265 in leg 3. The walk **left home**: 15 beads at its nearest in leg 1, 62 and 66 in legs 2 and 3. It came no closer than 63 beads to any other 267 family.
- **Cooled ends: 264, 263, 264**, 69–91 beads from home and 106–156 from the other families: **new valleys, a few hugs below 267**, not other 267 islands.
- Read [AMBER]: the islands are separated by more than a warm walk crosses; heat moves the fold into fresh basins that cool lower. The landscape near 267 is many valleys, the 267s among the deepest found.

### (A) Wide ring 16 × 4 × 8: three more rungs from the 258 (heat 0.40, 900 s) [LIT · stall]
- All three rungs: best 258, the start. Away bests 257–258: the 258 has twins.

### (C) The two capped bands, smarter [LIT, partial]
- Pieces of at most 8 beads: both "finished" (73 and 133 combinations, gain −2 and −3) — hollow, since the long pieces that made the search huge were frozen.
- 267, band at slice 11: **every piece of at most 11 beads: 73 combinations, gain 0.** Only a single 12-bead piece makes it explode. Done for pieces ≤ 11.
- 261, band at slice 12: pieces of 9–10 beads alone exceed 200 million combinations. **Not finished**; it needs a bound that drops any partial combination which can no longer recover the hugs already lost. Recorded, not rushed.

**LEDGER v0+146:** about 13 calls (5 waits). Runner: 3 × 600 s hot legs + 3 × 120 s cools, 3 × 900 s rungs. Polisher: ~800 million slice combinations across the band trials. **Waste:** the ≤ 8 band runs (hollow).

---
## v0+147 (2026-12-08): 268 — a new ring record, by leaving the island first (BOOK 33); the slice search finished with a bound; ten trips, ten valleys

Calls committed before any run (`archive/ring/w46_calls.md`, 8960b95). **Scored: (A) "the bound reproduces +3 and agrees" HELD; "finishes the 261 band" HELD; "gain 0 there" HELD. (B) "a new valley passes 266" HELD (268); "one passes 267" HELD — the 5% call. (C) "8+ distinct valleys" HELD (10 of 10); "one cools back to 267" HELD (3 of 10); "most cool to 262–265" MISSED (5 of 10).**

### (B) 268 [LIT]
- Path: the 267 record → hot walk leg 1 (heat 0.28, 600 s, v0+146) → cooled to a new valley, **264** → one warm rung (heat 0.40, 900 s) → **268** (thread 1).
- **I-13: LEGAL = 1, CONTACTS = 268**; mirror 268. **Sealed: BOOK 33, `ring32x4x4_268 268 cd3ac26eee00e146 judge=268 mirror=268 chain=4c36b560a3dc4937`.** Known-bad, a claim of 269: refused ("judge says 268").
- 119 beads from the 267 record, 90 from the nearest known 267, 293 from the 261. Same architecture as the 267s: **one tie at beads 221–222, a lamella at slices 8–9.**
- The other two new valleys: 263 → 265; 264 → 264.
- **What it says:** 22 warm runs from the 267 plateau never climbed; one hot excursion off the plateau, cooled, then warmed, did. The step up was beside the island, not on it. Ring record 267 → 268 (ceiling 301). The cube record stays 256.

### (C) Ten hot-then-cool trips from the 267 (200 s at heat 0.28 with snapshots, then 60 s cool from the last snapshot) [LIT]
- Cooled depths: 263, 264, 264, 264, 265, 266, 266, 267, 267, 267. **10 distinct valleys among 10 trips** (none within 30 beads of another).
- Three cooled back to 267, in folds 9, 23 and 47 beads from the nearest known 267. None near the three valleys of v0+146 (88+ beads).
- **Design slip, caught by the run:** the first design cooled each trip from its "away" fold, which exists only if a run falls 8+ below its start; trip 1 never did and had nothing to cool. Rebuilt to cool from each trip's last snapshot (its true end); all trips rerun under the one design.

### (A) A bound for the slice search (`windows_any` v0.5, env `SLICE_PRUNE=1`) [LIT]
- With pieces 0..k−1 placed, the hugs among settled beads are fixed; unplaced pieces can add at most one hug per free arrow of their sticky beads. If that cannot beat the original count, the branch is dropped. Pruned runs answer "is there a gain?" only (ties and negative bests incomplete).
- Known-bad: the double-dented 262 at width 2: **+3**, same as unpruned, with 45,331 full combinations instead of 691,635 (74,563 branches pruned).
- Agreement: 261 band at slice 13 (width 2) — unpruned 191.5 million combinations, no gain; pruned, no gain, 21 full combinations.
- **Finished at last:** 261, slice 12, width 3, pieces ≤ 12: no gain (361 million branches pruned, 13,438 full combinations). 267, slice 11, width 3, pieces ≤ 12: no gain (all 125.8 million branches pruned before a full combination).
- **Every band of the slice search, widths 1–3, is now complete for the 267 and the 261: gain 0.**

**LEDGER v0+147:** about 17 calls (6 waits). Runner: 3 × 900 s rungs, 10 trips (200 + 60 s), plus one design restart. Polisher: pruned and unpruned checks. I-13 ×3 (check, seal, refused claim). **Waste:** the first trip design (and ~4 minutes of valley 1, restarted with it); a machine restart, absorbed.

---
## v0+148 (2026-12-08): the recipe, tried three ways — no new record; the 268 holds

Calls committed before any run (`archive/ring/w47_calls.md`, 4dd1f8b). **Scored: (A) "a trip beats 268" MISSED; "a trip reaches 266+" HELD (268, 267). (B) "a valley beats 268" correctly unlikely (no); "a valley beats its own start" HELD (6 of 10). (C) "a cube trip beats 256" MISSED.**

### (A) The recipe from the 268 (two trips: 200 s at heat 0.28 with snapshots, 60 s cool from the last snapshot, 900 s warm at 0.40) [LIT]
- Trip a: hot snapshots 266–268 (200 s at 0.28 barely moved it), cooled 268, warm 268.
- Trip b: hot 265–266, cooled 267, warm 267.
- No climb. The 267 → 264 → 268 path came from a 600 s hot leg (v0+146); 200 s may be too short an excursion [AMBER].

### (B) The ten valleys of v0+147, warmed 600 s each at 0.40 [LIT]
- 267 → 267, 264 → 265, 263 → 264, 266 → 267, 264 → 266, 265 → 267, 267 → 267, 266 → 266, 267 → 267, 264 → 265.
- **6 of 10 climbed, by 1–2;** two new valleys reached 267. None passed 268.

### (C) The recipe on the cube's 256 (two trips, 8 × 8 × 8) [LIT]
- Hot snapshots 253–256; both cooled to 256 and warmed to 256. No climb. Cube record stays 256.

### Standing
- Ring 32 × 4 × 4: **268** (BOOK 33). Cube: 256. Wide ring 16 × 4 × 8: 258. Two-tie family: 261.
- The recipe's one success used a long hot leg; short trips (200 s) have now been tried 14 times with no climb past their start's record.

**LEDGER v0+148:** about 14 calls (9 waits). Runner: 4 trips (200 + 60 + 900 s), 10 × 600 s warm, ~5,300 s on 2 cores. **Waste:** none beyond waiting; a machine restart early in the batch, absorbed.

---
## v0+149 (2026-12-08): the long leg, matched; a second 268 found; polish finds nothing

Calls committed before any run (`archive/ring/w48_calls.md`, a1db37c). **Scored: (A) "beats 268" MISSED [DEAD]; "reaches 266+" HELD (268, 267) [LIT]. (B) "beats 256" MISSED [DEAD]. (C) "any polish gain" MISSED [DEAD]; every tool fired on its known-bad.**

### (A) The 268 recipe with the 600 s hot leg (600 s at 0.28 with snapshots, 120 s cool from the last snapshot, 900 s warm at 0.40), two trips [LIT]
- Trip a: hot snapshots 259–267; cooled 264; warm 267 (103 beads from the record: another valley).
- Trip b: hot snapshots 264–268 (eight of ten were 268); cooled 268; warm 268.
- **Trip b's 268 is a different fold: 36 beads from the record (best slide), checked by the house-language ring referee (LEGAL, 268).** Its second thread found a third 268, 18 beads from the second. Kept in `archive/ring/plateau268/` (3 folds).
- No climb past 268. The 268 is now a small plateau, not a single fold.

### (B) Same recipe on the cube's 256, two trips (8 × 8 × 8) [LIT]
- Hot snapshots 249–255; cooled 256 and 254; warm 256 and 256. Both are 256s near the record (24 and 9 beads off); refereed LEGAL 256, kept as `plateau256/W48a`, `W48b`. Cube record stays 256.

### (C) Polishing the 268, each tool checked first on the known-bad (the 267 double-dented to 262, now kept in `archive/ring/known_bad/`) [LIT]
| tool | known-bad gain | 268 gain |
|---|---|---|
| single windows, stream 2–14 | +3 (stream 2–10) | 0 (150.2 million re-threadings) |
| focused pairs at the tie (21 beads: 221, 222 and the sticky beads on the stripe faces) | +5 | 0 (13.9 million) |
| pruned slice rebuild, width 1 / 2 / 3, pieces ≤ 12 | +3 / +3 / +3 | 0 / 0 / 0 (none capped) |
- The second 268, stream 2–12: gain 0 (10.1 million re-threadings).

### Standing
- Ring 32 × 4 × 4: **268** (BOOK 33), now 3 known folds. Cube: 256. Wide ring 16 × 4 × 8: 258. Two-tie family: 261.
- The 600 s hot leg moved one trip into a new valley (267) and kept the other on the 268 plateau; neither climbed. The one past success (267 → 264 → 268) has not repeated in 4 long-leg or short-leg trips from the 268 [AMBER: two trips is a small sample].

**LEDGER v0+149:** about 16 calls (7 waits). Runner: 4 trips (600 + 120 + 900 s), ~6,500 s on 2 cores, relaunched once from scratch by a machine restart (restart-safe legs; nothing lost but time already spent). Polisher: 4 tools × 2 inputs, plus one extra stream. House-language referee ×7. **Waste:** the pre-restart part of the trips.

---
## v0+150 (2026-12-08): **269 — a new ring record**, from a 267 family that had never had the long trip

Calls committed before any run (`archive/ring/w49_calls.md`, c788bb9). **Scored: (A) "20 of 30 walk snapshots distinct" HELD (30 of 30) [LIT]; "every walk 268 in one family" HELD [LIT]; "a 269 on the walks" correctly unlikely (none). (B) "a trip from the 268 beats it" MISSED [DEAD]; "4 of 6 end at 266+" HELD (6 of 6) [LIT]; "a new 268 fold" HELD [LIT]. (C) "a family trip reaches 268" HELD [LIT]; "a family trip ends above 267", called at ~5%, HELD: 269 [LIT]. (D) "every log names its snapshot and the hot low" HELD (9 of 9) [LIT]; known-bad fired.**

### (C) The long trip (600 s hot at 0.28, 120 s cool, 900 s warm) once from each 267 family that had never had it
| start (267 family) | hot low (snapshots) | cooled | warm best |
|---|---|---|---|
| 2ac71990 | 266 | 267 | 268 |
| **7bf48672** | 261 | 268 | **269** (both thread files: 269 and 269) |
| 8df40080 | 262 | 267 | 267 |
- **The 269: house-language ring referee LEGAL = 1, CONTACTS = 269; Python mirror 269. Sealed in the book, entry 34, chain 8b7af9ca629c465f.** Known-bad: the same fold claimed as 270 was REFUSED ("judge says 269, claim 270"). Archived `archive/ring/best_ring32_269.json`.
- Note: this seal's name is `ring32_269`, not `ring32x4x4_269` as entries 31–33 are. The book is append-only; the name stays, this line records it.
- **Where it sits:** 130 beads from the 267 it started from, 89 from the 268 record, 102 from the 267 record. Its two thread files are 12 beads apart.
- **Same architecture as the 268 and the 267s: one lamella (slices 8–9, stripe faces 7 and 10) and one tie, beads 221–222.** A different family arrived at the same plan.
- Polish: single windows, stream 2–12, on the 269: gain 0 (13.1 million re-threadings). Known-bad first: the double-dented 262 → 265 (+3).

### (A) Cold walks (0.02, 300 s, 10 snapshots) from the three 268s [LIT]
- All 30 snapshots and all 3 ends scored 268. All 30 snapshots are distinct folds. Walks went at most 20–23 beads from their starts; the whole set (3 known + 30) has diameter 49 beads: one family, one island.

### (B) Six long trips from the 268 record [LIT]
| trip | hot low | cooled | warm best |
|---|---|---|---|
| t1 | 262 | 263 | 266 |
| t2 | 266 | 267 | 268 (119 beads from every known 268) |
| t3 | 265 | 265 | 267 |
| t4 | 266 | 268 | 268 (10 beads from a known one) |
| t5 | 266 | 267 | 268 |
| t6 | 263 | 267 | 268 (69–70 beads from every known 268) |
- No trip passed 268. **268 is now 5 families** at the 50-bead linkage (44 folds: 36 / 3 / 2 / 2 / 1). The 11 new trip 268s were refereed LEGAL 268 and kept in `archive/ring/plateau268/w49/`.

### (D) Fix: trip logs [LIT]
- Each trip's `log.txt` now carries `TRIP-LOG:` lines: the hot leg's lowest snapshot score (the true minimum between snapshots is not seen, and the line says so), the snapshot it cooled from with its score, and the file it warmed from with its score.
- Known-bad: a fake runner that writes no snapshot. The trip logged `NO SNAPSHOT - trip stopped, nothing cooled` and stopped. Known-good: a 20 s / 5 s / 5 s trip wrote all three lines.

### Standing
- **Ring 32 × 4 × 4: 269** (BOOK 34). Cube: 256. Wide ring 16 × 4 × 8: 258. Two-tie family: 261.
- Read [AMBER]: of 11 long trips so far, the 7 from the 268 never climbed; 2 of the 3 from untried 267 families reached 268 or 269. Fresh starting families look like better fuel than the record itself. Three trips is a small sample.

**LEDGER v0+150:** about 30 calls (19 waits). Runner: 3 × 300 s cold walks, 9 long trips (600 + 120 + 900 s), ~15,500 s of runs on 2 cores. Polisher: 2 runs. House-language referee ×14, book ×2 (one refused known-bad, one seal). **Waste:** none recomputed; the long wait is the cost of nine full trips.

---
## v0+151 (2026-12-08): **270 — a new ring record**, two steps away from the 268; a second 269 family; the book checks names

Calls committed before any run (`archive/ring/w50_calls.md`, df085fe). **Scored: (A) "a trip from the 269 or 7bf48672 beats 269" MISSED [DEAD]; "2 of 3 end at 268+" MISSED (1 of 3) [DEAD]. (B) "a 268-family trip reaches 269" HELD [LIT]; "a 268-family trip beats 269", called at ~5%, HELD: 270 [LIT]; "2 of 4 end at 267+" HELD (4 of 4) [LIT]. (C) "every polish tool fires on the known-bad" HELD [LIT]; "any polish gain on the 269" MISSED [DEAD]. (D) the book's name check was built and tested before the calls; not scored.**

### (B) One long trip (600 s hot at 0.28, 120 s cool, 900 s warm) from each new 268 family of well 49
| start (268 family) | hot low (snapshots) | cooled from | warm best |
|---|---|---|---|
| f2ac7 (from the 2ac71990 trip) | 263 | 269 | **269** (all three thread files) |
| f7bf4-t1 (the 269 trip's other thread) | 263 | 267 | 267 |
| **t2** (from the 268 record's trip t2, 119 beads from every other 268) | 262 | 270 | **270** (all three thread files) |
| t6 | 264 | 265 | 268 |
- **The 270: house-language ring referee LEGAL = 1, CONTACTS = 270; Python mirror 270. Sealed with book v0.2, entry 35 (`ring32x4x4_270`), chain 788a4fc1d94aab2f.** Known-bad: the same fold claimed as 271 under a matching name was REFUSED by the judge ("judge says 270, claim 271"). Archived `archive/ring/best_ring32_270.json`; its three thread files (16–25 beads apart) in `archive/ring/plateau270/`.
- **The hot leg itself reached 270:** trip t2's snapshots read 264 262 268 268 269 269 270 268 269 270. Heat 0.28 did not only knock the fold down; it carried it up.
- **Its line:** 267 record → (hot excursion, v0+146) → 268 record → (well 49, trip t2) → a 268 119 beads away → (this trip) → 270. The 270 is 81 beads from that 268, 110 from the 268 record, 118 from the 269.
- **The second 269 family:** from the 268 that 2ac71990's trip made. Three 269 folds, 124–140 beads from the 269 record. Refereed LEGAL 269 ×3; kept in `archive/ring/plateau269/` with the record and its twin. 269 now has 2 families (5 folds).
- **Same architecture again:** the 270 and the new 269 both have one lamella (slices 8–9, faces 7 and 10) and one tie at beads 221–222. Five families at three record levels share it.

### (A) Long trips from the 269 and its 267 [LIT]
- 269 trip a: hot low 262, cooled 268, warm 268. 269 trip b: 264, 267, 267. 7bf48672 again (new seed): 262, 265, 267.
- The record itself did not climb again. Over the last two wells: **9 trips from records → 0 climbs past their start; 7 trips from fresh families → 2 new records (269, 270) and a second 269.** [AMBER: 16 trips, and the lanes are not equal; see below.]

### (C) Polishing the 269 (known-bad first: the double-dented 262) [LIT]
| tool | known-bad gain | 269 gain |
|---|---|---|
| focused pairs at the tie (21 beads) | +5 | 0 (3.27 million re-threadings) |
| pruned slice rebuild width 1 / 2 / 3, pieces ≤ 12 | +3 / +3 / +3 | 0 / 0 / 0 (none capped) |
- The 270, single windows stream 2–12: gain 0 (10.4 million). Known-bad stream 2–10: +3.

### (D) Book v0.2 (`book_v0p2.sh`) [LIT]
- For box schemes, a seal's name must read `<shape><LX>x<LY>x<LZ>_<CLAIM>[_tag]`, with the box taken from the mirror arguments. Checked before the judge runs.
- Known-bad: `ring32_269` REFUSED; `ring16x4x8_269` (wrong box) REFUSED. Known-good: `ring32x4x4_269` passed the name check and was then refused as a duplicate (fold already in the book as entry 34). Entry 34's name stays as sealed.

### Caveats [AMBER]
- A machine restart relaunched the batch from scratch early on (restart-safe legs).
- The last trip's warm leg (t6) ran alone at the end, so it got about twice the CPU of the others. The polish runs (nice 19) also shared the cores with trips. Seconds are not equal work across trips.

### Standing
- **Ring 32 × 4 × 4: 270** (BOOK 35). 269: 2 families. 268: 5 families. Cube: 256. Wide ring 16 × 4 × 8: 258. Two-tie family: 261.

**LEDGER v0+151:** about 28 calls (15 waits). Runner: 7 long trips, ~11,300 s of runs on 2 cores. Polisher: 10 runs (4 known-bad). House-language referee ×12; book ×5 (2 name refusals, 1 duplicate refusal, 1 judge refusal, 1 seal). **Waste:** the pre-restart part of the batch.

---
## v0+152 (2026-12-08): the 270 is one tight island; trips from the new folds reach 269, not 270; equal cores at last

Calls committed before any run (`archive/ring/w51_calls.md`, 537642e). Flagged reading: "the two new 269s" = the record's twin (`p269_01_w49_f7bf4_t0`) and the second-family 269 (`p269_w50_f2ac7_warm`). **Scored: (A) "beats 270" MISSED [DEAD]; "reaches 270" MISSED [DEAD]; "3 of 4 end at 268+" HELD (3 of 4) [LIT]. (B) "all 30 walk snapshots at 270" HELD; "20 of 30 distinct" HELD (29); "one family" HELD; "a 271" correctly unlikely (none) [LIT]. (C) pinning HELD, known-bad fired [LIT]. (D) every snapshot score logged HELD (4 of 4) [LIT].**

### (A) Long trips (600 s hot at 0.28, 120 s cool, 900 s warm), each lane pinned to its own core
| start | hot snapshot scores, in order | cooled | warm best |
|---|---|---|---|
| 270 thread t0 | 266 266 264 263 268 266 268 265 262 267 | 267 | 267 |
| 270 thread t1 | 267 267 268 269 267 268 268 269 268 268 | 268 | **269** (a third 269 family: 86 beads from every known 269, 71 from the 270) |
| 269 twin | 269 268 268 266 264 264 266 266 268 267 | 267 | 268 |
| 269, second family | 269 268 269 269 269 269 269 269 269 269 | 269 | 269 (35 beads from the nearest known 269: same family) |
- Both new 269s refereed LEGAL 269 and added to `archive/ring/plateau269/`. 269 now has 3 families.
- No trip reached 270. The 270's own threads fell to 267 and 269. The fresh-fold rule [AMBER] did not hold here: these starts were siblings of records, not newcomers from other families.

### (B) Cold walks (0.02, 300 s, 10 snapshots) from the three 270s [LIT]
- All 30 snapshots and all 3 ends: 270. 29 of 30 snapshots are distinct folds. Walks went 16–25 beads from their starts.
- **The 270 set (3 + 30 folds) has diameter 26 beads: one family, a tighter island than the 268's (49).**

### (C) Fix: equal compute [LIT]
- Each lane runs `taskset -c 0` or `taskset -c 1`, so every run has exactly one core all the time, whether or not the other lane is busy. Checked live: the pinned run showed affinity mask 2 (core 1 only); the known-bad, an unpinned run, showed mask 3 (both cores).
- No analysis or polish ran on the cores while trips were running; scoring and polish waited until DONE.
- Note: pinned runs write fewer thread files (one thread found nothing better than its start in some legs); scores are read from what exists.

### (D) Fix: every snapshot score in the log [LIT]
- New line: `TRIP-LOG: hot snapshot scores in order: …`. Known-good (20 s trip before launch) and all 4 real trips carry it. The table in (A) is copied from those lines, not rescored by hand.

### Polish of the 270, after the trips (known-bad first: the double-dented 262) [LIT]
| tool | known-bad gain | 270 gain |
|---|---|---|
| focused pairs at the tie (19 beads) | +5 | 0 (18.7 million re-threadings) |
| pruned slice rebuild width 1 / 2 / 3, pieces ≤ 12 | +3 / +3 / +3 | 0 / 0 / 0 (none capped) |
- With v0+151's single-window pass (gain 0), the 270 has now had every polishing tool.

### Standing
- **Ring 32 × 4 × 4: 270** (BOOK 35), 1 family (33 folds). 269: 3 families. 268: 5 families. Cube: 256. Wide ring 16 × 4 × 8: 258. Two-tie family: 261.

**LEDGER v0+152:** about 24 calls (12 waits). Runner: 3 × 300 s walks, 4 long trips, ~7,400 s of pinned runs. Polisher: 8 runs after the trips. House-language referee ×2. **Waste:** one launch failed (script not executable), relaunched at once.

---
## v0+153 (2026-12-09): work clock and family labels; strangers make strangers, but no new record

Calls committed before any run (`archive/ring/w52_calls.md`, 9d8ede5). **Scored: (A) "a 269-C trip beats 270" MISSED; "reaches 270" MISSED; "both end at 268+" MISSED (267, 268) [DEAD]. (B) "a far-268 trip reaches 269+" HELD (269) [LIT]; "beats 270" correctly unlikely. (C) "a far-edge 268-A trip reaches 269+" MISSED (268, 264) [DEAD]; "beats 270" correctly unlikely. (D) work clock: built and tested before the calls; recorded, not scored. (E) "every log names start and end family" HELD (6 of 6) [LIT]. (F) "at least one trip ends in a NEW family" HELD (4 of 6) [LIT].**

### (D) Runner v0+32: `--tries N`, a work clock [LIT]
- Each thread stops after N tries instead of N seconds. The schedule (heat cycle, snapshot times, tidy fade) runs on the work clock `el = secs × tries / N`, so a run does the same work on any machine and after any restart.
- Test: the same seed with `--tries 8000000`, run alone and then slowed (sharing its core with another run): **8,003,584 tries both times, identical output files.** Known-bad: the same pair seconds-limited (3 s) did 3,149,824 tries alone and **1,556,480 slowed**: half the work for the same "time".
- In the batch: **every leg of all 6 trips did exactly the same work**: hot 600,002,560 tries, cool 120,000,512, warm 900,001,792 (counts stop on a 4,096-try boundary).
- The machine restarted mid-batch and killed the 4 running trips. They were relaunched from scratch; with the work clock, a rerun of a leg is the same leg, so the restart cost time but changed no result.

### (E) Family labels: `archive/ring/famlabel.py` v0 + `archive/ring/families.json` [LIT]
- `build` groups every known fold at 267–270 into families (single linkage at ≤ 50 beads, best slide) and names them by score and letter (268-A, 268-B …). `label FILE` gives `SCORE:FAMILY`, `SCORE:NEW(nearest N)` if no known fold of that score is within 50 beads, or `SCORE:unmapped` if none of that score is known.
- Each trip log now opens with `TRIP-LOG: start … family …` and closes with `TRIP-LOG: end … family …`.
- Checks: the 270 record labels 270-A; well 51's 267 from the 270 sister labels NEW (nearest 121), as it should.

### (A–C) Six trips, work-limited, pinned one per core
| start (family) | hot snapshots, in order | cooled | warm best | end family |
|---|---|---|---|---|
| 269-C (stranger), seed a | 267 264 266 267 266 262 261 266 267 266 | 266 | 267 | 267: NEW (nearest 101) |
| 269-C (stranger), seed b | 269 269 269 266 269 268 269 269 269 268 | 268 | 269 | **269: NEW (nearest 54) → now 269-D** |
| 268-C (f7bf4-t1) | 268 266 268 267 267 269 269 268 269 268 | 268 | **269** | **269-A, the 269 record's family** |
| 268-E (t6) | 268 268 268 268 267 267 267 266 264 267 | 267 | 268 | 268: NEW (nearest 56) |
| 268-A far edge (t5_warm_t1), seed a | 268 268 267 267 267 267 265 267 262 264 | 264 | 268 | 268: NEW (nearest 64) |
| 268-A far edge, seed b | 265 266 266 266 266 265 264 265 263 262 | 262 | 264 | 264: unmapped |
- Both 269s refereed LEGAL 269 and filed in `archive/ring/plateau269/`; `families.json` rebuilt (old copy kept as `w52/families_before.json`). 269 now: A 3 folds, B 4, C 1, D 1.
- **268-C's trip landed in the 269 record's own family.** 268-C was the sister thread of the trip that made the 269, so two threads from one 267 have now converged on one 269 island.
- Read [AMBER]: strangers keep making new families (4 of 6 trips ended in a NEW family), but none of these climbed past 269. The two records came from 2 of 9 stranger trips.

### Standing
- **Ring 32 × 4 × 4: 270** (BOOK 35), 1 family. 269: 4 families. 268: 5 known families plus 2 new folds outside them. Cube: 256. Wide ring 16 × 4 × 8: 258. Two-tie family: 261.

**LEDGER v0+153:** about 26 calls (12 waits). Runner: 6 trips × 1.62 billion tries; ~4 trips' worth of hot and warm legs rerun after a machine restart. Rust: 1 build. Referee ×2. **Waste:** the restart (about 30 minutes of trips rerun; same work, same result).
- **Correction (v0+153, same day):** "2 of 9 stranger trips" above is wrong. Stranger trips so far: 3 in well 49, 4 in well 50, 4 in well 52 (269-C ×2, 268-C, 268-E; the two 268-A far-edge trips are home-family, not strangers) = **11, with 2 records (269, 270)**.

---
## v0+154 (2026-12-09): a doubled hot leg sinks the newcomers; checkpoints and a watchdog make restarts cheap

Calls committed before any run (`archive/ring/w53_calls.md`, f56aad1). **Scored: (A) "beats 270" MISSED; "reaches 270" MISSED; "2 of 4 reach 269+" MISSED (0 of 4) [DEAD]. (B) "the longer hot leg goes lower than well 52's stranger median" HELD (261) [LIT], but the call's baseline was wrong, see below. (C) "2 of 4 end in a NEW family" MISSED (1 of 4; three ended at 264–266, scores with no known folds, so "unmapped", not "NEW") [DEAD].**

### Four trips: hot 1.2 billion tries at 0.28 (doubled), cool 120M, warm 900M; pinned; checkpointed
| start (family) | hot snapshots, in order | cooled | warm best | end family |
|---|---|---|---|---|
| 269-D | 269 268 267 268 268 268 269 269 269 267 | 267 | 268 | 268: NEW (nearest 82) |
| 268-F | 264 261 265 262 261 267 265 263 266 263 | 263 | 264 | 264: unmapped |
| 268-G | 265 267 266 267 265 264 262 261 260 263 | 263 | 265 | 265: unmapped |
| 267-E | 262 266 261 264 265 266 266 265 264 266 | 266 | 266 | 266: unmapped |
- Every leg did exactly its work: 1,200,001,024 / 120,000,512 / 900,001,792 tries.
- **The doubled hot leg went lower (median low 261 vs 265 for well 52's four stranger trips) and the trips came home lower too: mean end 265.75 vs 268.25.** No trip climbed past its start; three of four ended 2–4 below it. Read [AMBER, 4 trips]: more heat is not more fuel. Well 50's 270 rose *during* a 600M hot leg; a longer leg gives a lucky rise more time to be lost again before the snapshot that gets cooled.
- **Call (B) baseline error:** the call file says well 52's stranger median was 262.5. Recomputed: the four stranger trips' lows (261, 266, 266, 264) have median **265**; all six well-52 trips, 263. 262.5 matches neither. The call holds against both true baselines (261 is lower), and the error is recorded here.

### Fix: checkpoints (runner v0+33, `--ckpt N`) [LIT]
- Every N tries each thread writes its whole search state (random-number state, try count, current and best folds, the fold it reached after leaving the start, snapshot count, temperature) to `OUT.ckpt.tT`, by atomic rename. If that file exists when the run starts, the run resumes from it. It needs `--tries`, so the resumed run is the same run, try for try.
- Test: a 20M-try hot leg killed at 9 s (checkpoint at 8M tries) and rerun **resumed at 8,000,000 tries and ended on the same fold and the same ten snapshots, file for file, as an uninterrupted run.** Known-bad: a checkpoint with its energy altered was refused ("checkpoint energy does not recount").
- It refuses tidy, noble, pull and breath weights, whose running counts it does not save. Diagnostic counters (per-move statistics) restart at 0 on resume.
- In the batch every leg wrote checkpoints every 100M tries. No restart hit the batch, so no real resume happened this well; the machine restarted only after DONE.

### Fix: watchdog (`watchdog.sh` v0.1) [LIT]
- Run on every poll: prints DONE when the batch log ends in DONE, RUNNING when the batch script is alive, otherwise relaunches it and logs the relaunch. The batch (`archive/ring/w53/well53.sh`) is restart-safe at two levels: a done marker per leg, and a checkpoint inside each leg.
- Tests: (1) nothing running, no DONE → relaunched; (2) running → left alone, one copy; (3) killed mid-run → relaunched, one copy; (4) DONE → left alone.
- **v0 failed test 1:** it searched for the script name and found its own command line, so it always answered RUNNING and would never have relaunched. v0.1 matches only `/bin/bash SCRIPT`.
- No boot hook was possible: this machine's process 1 is a sandbox agent, and there is no cron or init system to start anything after a restart. The watchdog runs from each poll instead.

### Family labels v0.1
- Well 52's three NEW ends were refereed (LEGAL 268, 268, 267) and added to the reference: 268-F, 268-G, 267-E. No earlier fold's label changed.

### Standing
- **Ring 32 × 4 × 4: 270** (BOOK 35). 269: 4 families. 268: 7 families plus 1 new fold. Cube: 256. Wide ring 16 × 4 × 8: 258. Two-tie family: 261.

**LEDGER v0+154:** about 30 calls (9 waits). Runner: 4 trips × 2.22 billion tries. Rust: 1 build. Referee ×3. **Waste:** the wrong baseline in call (B); one wait returned no result when the machine restarted (after DONE; nothing lost).

---
## v0+155 (2026-12-09): a quarter of the heat, cooled from the best moment: every call held, no record

Calls committed before any run (`archive/ring/w54_calls.md`, 3323a41), **with baselines computed by `archive/ring/tripstats.py` from well 53's logs**, not typed from memory. **Scored: (A) "mean end beats 265.75" HELD (267.75) [LIT]; "a trip climbs past its start" HELD (1 of 4) [LIT]; "beats 270" correctly unlikely (none). (B) "median hot low above 261.0" HELD (262.5) [LIT]. (C) "mean cooled above 265.25" HELD (267.75) [LIT]. (D) "best snapshot is not the last in 2 of 4" HELD (3 of 4) [LIT].**

### Fix: baselines from code — `archive/ring/tripstats.py` v0 [LIT]
- Reads every `*/log.txt` under the given well folders and prints per trip: start score, hot low, best hot snapshot, cooled (the score the warm leg started from), end; then medians, means, end − start and the number of climbs. Well 53's output is pasted verbatim into the calls file and kept as `w54/baseline_w53.txt`; well 54's is `w54/result_w54.txt`.

### Fix: cool from the best snapshot, 20 snapshots (`archive/ring/w54/well54.sh`) [LIT]
- The hot leg writes 20 snapshots (was 10). The cool leg starts from the highest-scoring one, the latest among ties (was: the last one). The log now shows both: `last snapshot … (score)` and `cooled from … (score; best snapshot, latest among ties)`.
- Known-good before launch: a 20M-try test trip cooled from snap18 (268) instead of the last, snap19 (267).

### Four trips: same starts and seeds as well 53; hot 300M tries (a quarter); cool 120M; warm 900M
| start (family) | hot low | best snapshot (last) | warm best | end − start | end family |
|---|---|---|---|---|---|
| 269-D | 265 | 269 at #17 (last 268) | 269 | 0 | 269: NEW (nearest 74) → **269-E** |
| 268-F | 261 | 267 at #18 (last 266) | 267 | −1 | 267: NEW (nearest 92) |
| 268-G | 264 | 267 at #19 (the last) | 267 | −1 | 267: NEW (nearest 106) |
| **267-E** | 259 | **268 at #16** (last 266) | **268** | **+1** | 268: NEW (nearest 74) |
- tripstats, well 54 against well 53: hot low median 262.5 vs 261.0; cooled mean 267.75 vs 265.25; **end mean 267.75 vs 265.75**; climbs 1 vs 0.
- **267-E's climb happened inside the hot leg**: snapshots 15 and 17 read 268, and cooling from #16 kept it. Cooling from the last snapshot would have started at 266.
- All four ends refereed LEGAL (269, 268, 267, 267) and added to the reference; `famlabel.py` v0.2, `families.json` rebuilt, no earlier label changed. 269 now has 5 families, 268 has 9, 267 has 7.
- **Confounded [AMBER]:** two things changed at once (a quarter of the heat, and cooling from the best snapshot), so this well cannot say which one helped. The snapshot choice alone lifted the cooling start by +1.25 on average (best 268, 267, 267, 269 vs last 266, 266, 267, 268).

### Standing
- **Ring 32 × 4 × 4: 270** (BOOK 35). Cube: 256. Wide ring 16 × 4 × 8: 258. Two-tie family: 261.

**LEDGER v0+155:** about 22 calls (7 waits). Runner: 4 trips × 1.32 billion tries. Referee ×4. **Waste:** none recomputed; no restart hit the batch.

---
## v0+156 (2026-12-09): the two changes, split: each worth about one hug; 150M heat is no better than 300M; the 270 stays home

Calls committed before any run (`archive/ring/w55_calls.md`, 4d2803f), baselines pasted from `tripstats.py` output. **Scored: (S) "sp_n268g reproduces well 54 exactly" HELD (identical cool.json and warm.json) [LIT]; "mean end below 267.75" HELD (266.75) [LIT]; "mean end above 265.75" HELD (266.75) [LIT]. (H) "mean end at least 267.75" HELD, by a tie (267.75) [LIT]; "median hot low above 262.5" MISSED (261.0) [DEAD]; "a climb" MISSED (0) [DEAD]. (R) "beats 270" correctly unlikely; "both end at 269+" HELD (270, 270) [LIT]; "a NEW 270 family" MISSED (both 270-A) [DEAD]. (F) "tripstats reports last and cool-from for all 10" HELD [LIT], after a fix (below).**

### (S) The split: well 54's hot legs reused, cooled from the LAST snapshot
- Hot legs are deterministic (one thread, pinned, tries-limited), so this arm copied well 54's four hot legs and changed only where cooling starts; cool and warm seeds as in well 54.
- **Known-good: n268g's best snapshot was its last, so its split trip must equal well 54's. It did: cool.json and warm.json are byte-identical.** This is the work clock's first end-to-end repeat of a full cool + warm.
| arm (same 4 starts, same seeds) | hot | cool from | mean end | climbs |
|---|---|---|---|---|
| well 53 | 1.2B | last | 265.75 | 0 |
| **split (this well)** | 300M | last | **266.75** | 0 |
| well 54 | 300M | best | 267.75 | 1 |
| 150M (this well) | 150M | best | 267.75 | 0 |
- **Read [AMBER, 4 trips per arm]: the shorter heat was worth about +1.0 hug on average (265.75 → 266.75), and cooling from the best snapshot about +1.0 more (266.75 → 267.75).** Halving the heat again, to 150M, added nothing (267.75 → 267.75) and the hot legs went *lower* (median low 261.0 vs 262.5), so the gain from less heat stops somewhere between 150M and 300M.

### (H) 150M hot, best snapshot
- Ends 267, 268, 267, 269 (n267e, n268f, n268g, s269d): every trip ended at or one below its start; 268-F's trip came back to its own family.

### (R) The 270 itself, 300M hot + best snapshot, 2 trips
- Hot snapshots: trip a 270 268 269 268 269 268 267 268 268 268 269 267 269 268 268 269 269 263 264 262; trip b 270 269 270 267 269 269 270 269 269 268 269 266 270 270 270 270 269 270 269 270.
- Both ended at 270, both in 270-A (15 and 23 beads from the record), refereed LEGAL 270. Not a new family, not a climb.
- **A flaw this exposed:** trip a's only 270 snapshot was #0, taken right after leaving the start, so "best snapshot" sent it back home to cool. The rule needs a distance condition: the best snapshot that is not the start (or not within a few beads of it).

### (F) tripstats v0.1 → v0.2 [LIT]
- v0.1 added `last` and `coolfrom`. It read the first `cooled from` line, but a COOLFROM=last log has two (the best-snapshot line, then the override), so v0.1 would have reported the best snapshot for every split trip. Caught on the first split log, before any result was read; v0.2 reads the last such line. All 10 trips report correctly.

### Also
- The split arm's s269d end is a NEW 268 (nearest known 105), refereed LEGAL 268, added as 268-J (`famlabel.py` v0.3; no earlier label changed).

### Standing
- **Ring 32 × 4 × 4: 270** (BOOK 35), 1 family (now 35 folds). Cube: 256. Wide ring 16 × 4 × 8: 258. Two-tie family: 261.

**LEDGER v0+156:** about 24 calls (10 waits). Runner: 10 trips (4 split trips needed only cool + warm: 1.02B tries each; 4 at 1.17B; 2 at 1.32B). Referee ×5. **Saved:** four hot legs (1.2B tries) reused instead of rerun.

---
## v0+157 (2026-12-09): eight trips per arm confirm the best-snapshot gain; leaving the 270's family costs a hug; 200M edges 300M

Calls committed before any run (`archive/ring/w56_calls.md`, 0445aea), baselines from `tripstats.py`. **Scored: (A) "BEST minus LAST over 8 starts > 0" HELD (+0.75) [LIT]; "at least +0.5" HELD [LIT]. (B) "a270b falls back and copies well 55 exactly" HELD (warm.json identical) [LIT]; "a270a does not copy" HELD (cooled from snap04, 58 beads) [LIT]; "an away trip ends in a NEW 270 family" MISSED [DEAD]; "beats 270" correctly unlikely; "away mean below best mean" HELD (269.25 vs 270.00) [LIT]. (C) "200M mean end at least 267.75" HELD (268.00) [LIT].**

### Self-correction, recorded in the calls before the run
Last turn I wrote that the 270 trip "a" was sent home because its best snapshot was the start. `snapsel.py` measured that snapshot at 15 beads from the record: not the start, but inside the record's own family (≤ 50 beads). A 10-bead rule would not have changed it. The fix therefore uses the family distance: `COOLFROM=away` = the best snapshot at least 50 beads from the start, falling back to best (and saying so) if none is that far.

### New tool: `archive/ring/snapsel.py` v0 [LIT]
- `snapsel.py START SNAPDIR last|best|away [D]` prints the chosen snapshot, its score, its distance from the start (best slide) and `ok` or `fallback`. Known-bad: D = 999 on the 270 trip gives `fallback`. On the four old stranger trips, away(50) picks the same snapshot as best (79, 74, 53, 97 beads), so the rule only changes anything near a record.
- `well56.sh`: `SAMEAS=dir` copies a finished trip's cool and warm when the chosen snapshot is the same file (determinism), and `REUSE` waits instead of failing if the hot leg it needs is not done.

### (A) Eight trips per arm: best snapshot vs last snapshot, 300M hot
| start | best | last | diff |
|---|---|---|---|
| 269-E | 268 | 267 | +1 |
| 267-F | 267 | 267 | 0 |
| 267-G | 267 | 267 | 0 |
| 268-J | 268 | 267 | +1 |
| 267-E (well 54/55) | 268 | 266 | +2 |
| 268-F (well 54/55) | 267 | 266 | +1 |
| 268-G (well 54/55) | 267 | 267 | 0 |
| 269-D (well 54/55) | 269 | 268 | +1 |
- **Mean +0.75; 5 better, 3 equal, 0 worse; one-sided sign test p = 1/32 = 0.031.** Last turn's +1.0 (4 trips) shrinks to +0.75 with 8, but it never went the wrong way. Best-snapshot cooling is now the default [LIT for "never worse in 8"; AMBER for the size].
- Every hot leg was shared: each new start ran one 300M hot leg, and its LAST trip reused it.

### (B) The 270 with COOLFROM=away (≥ 50 beads)
| trip | best snapshot (beads) | away snapshot (beads) | best arm end | away arm end |
|---|---|---|---|---|
| a | 270 at #0 (15) | 269 at #4 (58) | 270 | 269: NEW → 269-F |
| b | 270 at #19 (23) | none ≥ 50: fallback, copied | 270 | 270 (copy) |
| c | 270 (inside the family) | 269 (≥ 50) | 270 | 269: NEW → 269-G |
| d | 270 (inside the family) | 268 (≥ 50) | 270 | 269: NEW → 269-G |
- Away trips mean 269.25, best trips 270.00. **Leaving the 270's family costs about a hug, and finds new 269 families (two of three landed in the same one, 269-G).** All three refereed LEGAL 269 and filed. Trip b never got 50 beads from home in 20 snapshots.

### (C) 200M hot, best snapshot, the four old starts
- Ends 268 (267-E), 268 (268-F), 267 (268-G), 269 (269-D): mean 268.00, one climb (267 → 268). On these same four starts: 150M 267.75, **200M 268.00**, 300M 267.75, 1.2B 265.75 [AMBER: one trip makes the 0.25].

### Fix: the rack (posting script v0+2) [LIT]
- The leak check now names the word and checks only the ad being posted. A leak in an ad already on the rack is printed as a warning with its author and date. Known-bad: an ad with "abci13z" was refused ("still contains ['i13']"), and nothing was written. The held Issue 336 then posted, with a warning naming ad-333 (`.i13`, posted by another Claude session).

### Families
- `famlabel.py` v0.4: new 268s from bJ and h200_n267e (268-K, 268-L) and the three away 269s (269-F, 269-G) added; no earlier label changed. Families now: 267: 7, 268: 12, 269: 7, 270: 1.

### Standing
- **Ring 32 × 4 × 4: 270** (BOOK 35). Cube: 256. Wide ring 16 × 4 × 8: 258. Two-tie family: 261.

**LEDGER v0+157:** about 40 calls (21 waits). Runner: 4 hot legs at 300M + 2 at 300M for the 270, 4 at 200M; 14 cool+warm legs; 1 copy (a270b). Referee ×5. **Saved:** 6 hot legs reused or shared and one full cool+warm copied. **Cost note:** the largest batch so far (about 22 billion tries).
- **Correction (v0+157 ledger, same day):** recounted in code: 13 cool+warm legs at 300M-start (8 new-start trips + 5 on the 270), not 14, plus 4 full 200M trips; total ≈ 19.9 billion tries, not "about 22 billion".

---
## v0+158 (2026-12-09): the new 269 families hold at 269; 200M never loses to 300M in 8 pairs; a longer warm does not help the far-side trips

Calls committed before any run (`archive/ring/w57_calls.md`, 989a0dc). **Scored: (1) "beats 270" MISSED; "reaches 270" MISSED [DEAD]; "mean end at least 268.5" HELD (269.0) [LIT]. (2) "200M better in more pairs than worse" HELD (3 vs 0) [LIT]; "sign test p < 0.05" correctly unlikely (p = 0.125). (3) "a 1.8B warm ends higher than its 900M warm" MISSED (0 of 3) [DEAD]; "reaches 270" MISSED [DEAD].**

### (1) Long trips from the new 269 families (200M hot, best snapshot)
- 269-F ×2: both ended 269, both back in 269-F. 269-G ×2: both ended 269, both back in 269-G. All refereed LEGAL 269.
- Their hot legs reached 269 often (trip G-c: 15 of 20 snapshots at 269) but never 270. These families sit one hug under the record and fall back into themselves.

### (2) 200M vs 300M hot, paired over 8 starts (same seeds), via `tripcompare.py`
- **200M better in 3, equal in 5, worse in 0; mean +0.375; p = 0.125.** Together with well 56: on the four old starts 200M also never lost. 200M becomes the default hot leg [AMBER: not significant at 8 pairs, but never worse].

### (3) Far-side 270 trips, warm 1.8B instead of 900M (same hot leg, cool file and warm seed)
- Ends 269, 269, 268 against 269, 269, 269: better 0, equal 2, worse 1. Twice the warm work did not climb back to 270 and once lost a hug (trip d ended in a NEW 268, nearest known 86). The far side's lost hug is not a warm-length problem.

### Fix: `archive/ring/tripcompare.py` v0 → v0.1 [LIT]
- v0 pairs two arms by start file and prints the start-by-start table, wins/ties/losses, the mean and a one-sided sign test (ties dropped). Known-good before the calls: it reproduced well 56's table (5–3–0, p = 0.0312); known-bad: an arm against itself gives 0–2–0, p = 1.
- Its guard fired on (3): three trips share the 270 as their start, so start-pairing is ambiguous ("start … twice in one arm"). v0.1 adds `--by order`. The start-paired result on well 56 is unchanged.

### Standing
- **Ring 32 × 4 × 4: 270** (BOOK 35). Recipe now: 200M hot at 0.28, 20 snapshots, cool from the best snapshot, cool 120M, warm 900M.

**LEDGER v0+158:** about 26 calls (18 waits). Runner: 8 trips at 200M (1.22B each) and 3 warm legs at 1.8B: ≈ 15.2 billion tries. Referee ×7. **Waste:** none recomputed; one tripcompare call stopped by its own guard (useful).

---
## v0+159 (2026-12-10): the hugs that matter are all in the tail; the 270's island and the 269 families are closed to this recipe

Calls committed before any run (`archive/ring/w58_calls.md`, b9808e3). **Scored: (R) "beats 270" correctly unlikely (none); "6 of 8 end at 270" HELD (8 of 8) [LIT]; "a NEW 270 family" MISSED [DEAD]. (H) "reaches 270" MISSED [DEAD]; "ends in a different 269 family" MISSED [DEAD]; "mean end at least 269.0" HELD, by a tie [LIT].**

### Measured first: where the hugs are — `archive/ring/regions.py` v0 [LIT]
- Recounts a fold's hugs itself (must equal the mirror's score, or it stops; known-bad: a fold with two beads swapped makes it stop, not count), then reports hugs per 30-bead block, a block-by-block hug matrix, and sticky beads with unused room.
- Over all 35 known 270-A folds and all 13 known 269 folds (`w58/regions_compare.txt`):
  - **Beads 0–209 (blocks 0–6) give the same hug counts in every 269 and 270 fold: 39, 38, 59, 47, 50, 33, 30** (269 family averages within 0.7). The coordinates are not the same (14–55 beads differ from the 270 there, `w58/core_vs_tail.txt`), but the hug bookkeeping is.
  - **All the difference is in the tail, beads 210–299.** The 270 has 18 hugs inside beads 240–269 (the 269s average 14.5) and 8 between 210–239 and 240–269 (269s: 11.1). All 35 270-A folds share one per-block vector.
  - Sticky beads with unused room: 270-A 54, the 269s 56.4.
- Read [AMBER]: the search has solved the first 210 beads the same way every time; the record is decided in the last 90. That is the next place to aim.

### (R) Eight 200M trips from eight different 270-A folds
- All eight ended at 270, all in 270-A, 13–29 beads from the record; hot legs fell as low as 262 and came back. Two trips were interrupted by a machine restart and **resumed from their warm-leg checkpoints at 300,000,000 tries** (the first real resume; the watchdog relaunched the batch twice).

### (H) The stuck 269s, cool leg from 0.15 instead of 0.1 (same hot legs and seeds as well 57)
- 0 better, 4 equal, 0 worse. **All four ended on exactly the same fold as well 57 (distance 0 after the best slide).** The cool leg's starting heat in this range changes nothing that survives the warm leg.

### Fix: the seed on the start line; `tripcompare.py` v0.2 [LIT]
- Start lines now read `TRIP-LOG: start FILE family F seed S`. tripcompare pairs by start + seed when the logs carry it; on older logs it pairs as before (well 56's pair gives the same line).

### Standing
- **Ring 32 × 4 × 4: 270** (BOOK 35). The 270-A island (35 folds) and every 269 family return to themselves under hot 200M / best snapshot / cool / warm.

**LEDGER v0+159:** about 32 calls (16 waits). Runner: 8 trips at 200M (1.22B each) + 4 cool+warm legs (1.02B each) ≈ 13.8 billion tries, plus the part of two warm legs redone after the restart up to the 300M checkpoint (nothing before it). Region analysis: 48 folds. Referee: none new (no new folds).

---
## v0+160 (2026-12-10): core and tail swap freely; the score is set by the tail alone; the tail-only search barely moves

Calls committed before any run (`archive/ring/w59_calls.md`, 464ea3a). **Scored: (T) "beats 270" correctly unlikely (none); "all 8 end at 269+" HELD (8 × 270) [LIT]; "a NEW 270 family" MISSED [DEAD]. (W) "tail-only windows of 15-16 find a gain" MISSED (0) [DEAD].**

### Graft test — `archive/ring/w59/graft.py` [LIT]
- For each 269 family, the 270 was slid onto the 269's core (the slide with the fewest core beads in different cells, 14–55 beads still different), and the two halves exchanged at bead 210.
- **14 of 14 hybrids are legal (no overlaps, bond 209–210 intact). Every 269 core + the 270's tail scores 270; the 270's core + every 269 tail scores 269.** The seven new 270s were refereed LEGAL 270 by the house-language judge (all fall in 270-A). Kept as `w59/graft_*.json`.
- So the 90-bead tail carries the whole difference, and any of the known cores accepts any of the known tails.

### Per-bead tail hugs — `archive/ring/w59/tailbeads.py` [LIT]
- Beads 0–209: 357 hug ends in the 270 and in every 269 (mean 357.0). Beads 210–299: 183 vs 181.0.
- The 270's tail gives a fourth hug to beads 284, 262, 240 and 242 (each beaten by 9, 11, 8 and 10 of the 13 269s), and pays at bead 290 (1 hug vs 3.15) and bead 226 (2 vs 3.38).

### New tools [LIT]
- **Runner v0+34 `--freeze LO HI`:** only beads LO..HI may move; any other move is refused before it is applied. Test: 20M hot tries with `--freeze 210 299` moved 0 core beads; without it, 22–31.
- **`windows_any` v0.6 `BEAD_LO`/`BEAD_HI`:** windows restricted to a bead range. Known-bad `known_bad/r270_tail_dent.json` (the 270 dented at tail beads 233 and 250, 270 → 264): tail-only stream 2–10 repaired it to 268; core-only found 0.
- **`post_prions.py` v0+3:** refuses an ad number already on the remote rack (known-bad: a copy posted as 361 was refused, naming the ad that holds 361); a failed push now undoes the local commit and stops [AMBER: that path not exercised].

### (T) Eight tail-only trips from the 270 (`--freeze 210 299`, 200M hot, best snapshot)
- All eight ended at 270 in 270-A. **Core beads moved: 0 in all eight. Tail beads moved: 1–8.** 81 million moves were refused by the freeze in one trip alone. With the core held, the tail hardly changes: the hot legs dipped to 267–269 and came straight back to (nearly) the same tail.
- A first launch of this batch ran unfrozen (the script read FREEZE once at start); caught from the process list before any trip finished, killed, fixed (FREEZE read at call time), relaunched.

### (W) Tail-only polish of the 270, windows of 15 and 16 beads (after the trips)
- Known-bad first: tail-dent 264 → 268. The 270: **gain 0** at 15 (128 million re-threadings, 75 windows) and 16 (318 million, 74 windows); both runs completed.

### Read [AMBER]
- The core is interchangeable and the tail decides the score, but the record's tail is locally tight: every window up to 16 beads inside it is already optimal, and a frozen-core annealer cannot move it more than 8 beads.

### Standing
- **Ring 32 × 4 × 4: 270** (BOOK 35).

**LEDGER v0+160:** about 34 calls (10 waits). Runner: 8 frozen trips (1.22B tries each ≈ 9.8 billion) + one aborted unfrozen launch (a few seconds). Polisher: 446 million tail re-threadings + known-bad checks. Graft + per-bead analysis: 13 folds. Referee ×7. **Waste:** the unfrozen launch.

---
## v0+161 (2026-12-10): no tail can pass 282 on this core; tails grown from scratch climb from 247 to 269; a hotter frozen trip leaves the record's tail and loses a hug or two

Calls committed before any run (`archive/ring/w60_calls.md`, e8e3de5). **Scored: (G) "a regrown-tail trip reaches 268+" HELD (268, 269, 267, 268) [LIT]; "reaches 270" MISSED [DEAD]; "mean end at least 260" HELD (268.0) [LIT]. (X) "tail moves more than 8 beads in 3 of 4" HELD (4 of 4: 52-76 tail cells changed) [LIT]; "beats 270" correctly unlikely; "all 4 end at 269+" MISSED (268, 269, 268, 269) [DEAD].**

### Upper bound — `archive/ring/w60/tailbound.py` v0 [LIT for the arithmetic, AMBER as a bound: loose]
- The 32 × 4 × 4 wrap-around lattice is bipartite, so every hug joins an even-index bead to an odd-index one. With the core (beads 0–209) fixed: score = core-internal + tail-internal + core–tail. A tail sticky bead can hug at most 4 (the last bead 5); core–tail hugs are capped by the free faces of core sticky beads, split by the parity of the tail bead that could sit there.
- **On the 270's core: no tail can score above 282.** The 270 itself is 167 + 80 + 23 = 270. On the seven 269 cores: 282–285.
- Known-good: cut at bead 300 (nothing to regrow) gives exactly 270; cut at 0 gives 301, the whole-chain ceiling recorded earlier.
- Read: the bound leaves at most 12 hugs of room and does not prove 270 optimal; it ignores that the tail must be one connected path.

### Tails grown from scratch — `archive/ring/w60/regrow.py` v0 [LIT]
- Grows beads 210–299 bead by bead into free cells on the fixed core, each step weighted by exp(weight × new hugs), avoiding dead ends; the mirror agrees with its counts. 20,000 attempts per weight, ~43% trapped. Best tails: 240 (weight 1), 246 (2), 247 (3 and 5).
- **Four frozen-core trips (hot 0.45) from the four best regrown tails (247, 246, 246, 246) ended at 268, 269, 267, 268: +21 to +23 each.** The 269 (g_1) is a NEW 269 family (nearest known 80), refereed LEGAL 269. Their tails share little with the record's (68–74 of 90 tail cells differ).

### (X) Frozen-core trips from the 270, hot 0.45 (well 59 used 0.28)
- At 0.45 the tail does leave: 52–76 of 90 tail cells changed (at 0.28: 1–8 beads). But all four came back lower: 268, 269, 268, 269. Both 269s are NEW families (nearest 65 and 82), refereed LEGAL 269.

### Fix: the command line in the log [LIT]
- Each leg now writes `TRIP-LOG: cmd …` with the exact command it runs. Known-good: a FREEZE test trip showed `--freeze 210 299` on all 3 legs; known-bad: without FREEZE, 0 of 3. In the batch every leg's line shows the freeze and heat 0.45.

### Also
- Two machine restarts during the batch; the watchdog relaunched it both times, and two warm legs resumed from their checkpoints at 400,000,000 tries.
- `families.json` rebuilt with the three new 269s (269-H, 269-I, 269-J); no earlier label changed.

### Standing
- **Ring 32 × 4 × 4: 270** (BOOK 35). Tails grown fresh and then annealed reach 269; the record's tail, heated, falls to 268–269 and does not come back.

**LEDGER v0+161:** about 30 calls (10 waits). Runner: 8 frozen trips ≈ 9.8 billion tries. Regrowth: 60,000 tail attempts (~5 s each batch of 20,000). Bound: 10 evaluations. Referee ×3.

## v0+162 (2026-12-10): four turns around one singlet at every bead; none beats 270, and the record sits on a closed island
Calls first: `archive/ring/w61_calls.md` (three commits, each before its runs). Tools: `archive/ring/w61/turns.c` (exhaustive single, double and segment turns), `archive/ring/w61/walk.c` (never-revisit walk above a floor). Results: `w61/depth12.txt`, `w61/walk.txt`.
- The idea: at each bead, the rest of the chain is turned upside down, backward, inversed or shadowed, or left alone (the singlet). Inversed is upside down then backward, so the four are not independent. A real shadow (a flat projection) breaks bonds, so shadowed is the reflection in the floor.
- Known-good / known-bad: the scorer reads 270 on the record and refuses bead 5 set onto bead 9. The house-language referee agrees: LEGAL 1, CONTACTS 270; known-bad gives LEGAL 0.
- Single turns: 47 of 1,196 legal (3.9%), 19 of those change the score, best 270 [LIT]. 29 of the 47 swing 51-150 beads. On this ring the turns are not all rigid, unlike the cube box's pivot grave.
- Double turns: 712,816 per fold, 0.37-0.38% legal, best 270, next 268 [LIT].
- Segment turns (ends fixed on one lattice line, 3 isometries): 5.9-6.2% legal, best 270 [LIT].
- Walk: floor 269 closes at 16-32 folds, all 270, no 269 anywhere. Floor 265 closes at 272-464 folds. Floor 260 closes at 1,000-3,192 folds. Top is 270 in every case [LIT].
- Five distinct 270 folds tried: `best_ring32_270.json` and `plateau270/p270_w50_t2_warm.json` are the same fold saved twice (byte-identical inputs).
- Calls scored: beats 270 (all ~3-6%): none, right. Single-turn legal share under 3%: WRONG (3.9%). Double under 1%: right. Segment flips exist: right. >1,000 distinct 270s on the walk: WRONG (16-32). The 260 walk hits the cap: WRONG (it closed by itself).
- Read [AMBER]: from the top, these turns are a dead end. They may still help as a move inside hot trips, where the fold is loose. Graveyard: `graveyard/graveyard_four_turns.md`.

## v0+163 (2026-12-10): his four turns as a runner move find two new 270 families; walks from all sixteen 269s close below 270; one duplicate marked
Calls first: `archive/ring/w62_calls.md` (committed 6f7197b before any run). Script: `archive/ring/w62/well62.sh` (well 60's trip with TURNS= and NOWARM=).
- Runner v0+35: `--turns P` (searcher/src/main.rs). With probability P, a move is either a tail turn (U, B, I or S on every bond after a random bead) or a stretch turn (beads i<j on one lattice line; the middle gets the half-turn about that line or a mirror in one of its two planes; ends fixed). Known-good: `--turns 1.0` for 3M tries accepted 4.2% of turn moves and ended LEGAL 270. Known-bad: `--turns 0` counts none [LIT].
- (T) Four seed-paired trips from the 270 (hot 0.28 for 200M tries, cool 0.1 -> 0.02 for 120M tries from the best snapshot, no warm leg). Plain ended 270, 269, 270, 269. With `--turns 0.02` they ended 270, 270, 270, 270. Turns better in 2 pairs, tied in 2, worse in 0. One-sided sign test with ties dropped: p = 0.25 (two of two). A lean, not a proof [AMBER].
- NEW 270 families, not called: 270-B (`plateau270/p270_w62_t1.json`, 153 beads from the nearest 270-A; the hot leg was cooled from a snapshot 165 beads from the start) and 270-C (`p270_w62_t2.json`, 62 beads away). Both pass the house-language referee (LEGAL 1, CONTACTS 270); known-bad copies give LEGAL 0. `famlabel.py build`: 0 old labels changed, 2 added. The 270 plateau now holds 7 distinct folds in 3 families [LIT].
- Turn moves counted 4.0M in each hot leg and 2.4M in each cool leg. This matches 0.02 x 200M and 0.02 x 120M [LIT].
- (W) Walk (floor 260, never revisit) from all 16 folds at 269, in 10 families: every walk closes by itself (640 to 5,720 folds), none reaches 270. The largest 269 island (269-B, `p269_w50_f2ac7_warm`) holds 128 folds at 269, against 16-32 at 270 on the 270-A island [LIT].
- (D) `archive/ring/DUPLICATES.md`: best_ring32_270.json = plateau270/p270_w50_t2_warm.json, by coordinate hash. It is the only duplicate at 267-270. A planted copy is caught (known-bad tested).
- (C) Ceiling: the record is 270 against a ceiling of 282 for the 270-A body, a gap of 12. The 269 bodies have ceilings of 282-285, gaps 13-16. The new 270-B and 270-C bodies have no ceiling computed yet.
- Fixes: `watchdog.sh` v0.2 refuses one-argument calls and sees "bash SCRIPT" launches. Caught when a poll with a missing argument tried a relaunch; only one copy ever ran. `tripcompare.py` v0.3 reads NOWARM end lines; the old full-trip logs still parse (0 skips).
- Calls scored: walk reaches 270: no (called ~10%). Biggest 269 island > 32: YES (128; called ~50%). Turns higher in 3+ of 4 pairs: no (2 of 4; called ~25%). Any trip beats 270: no (~3%). Mean ends within 1 hug: YES (269.5 vs 270.0; ~60%).
