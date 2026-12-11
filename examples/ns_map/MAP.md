# The Navier–Stokes map · 2026-12-10

What the 15 closed threads say about each item in the owner's Navier–Stokes material, as ns_review v0 inventoried it. Each finding cites the bound row that holds its number, as `ID:STAMP`; `map_check.py` verifies every citation against the bound pages.

<!-- MAP -->
| row | item | the material and its claim | what the closed threads found | cites | status |
|---|---|---|---|---|---|
| C1 | 1 | ud0 World II `the-navier-stokes.html` and its 9 sister spheres: the Poiseuille residual "vanishes to 1e-9 at every y" | true, but a fixed 1e-9 tolerance raised false alarms at 6 of 20,280 slider settings. An ε-scaled tolerance gives 0 of 20,280, and a tampered page still turns red. The fix is in ud0 #1, **open, waiting on the owner** | NR56:LIT, NR57:LIT, NR59:LIT, NR60:LIT, NR61:LIT | settled |
| C2 | 2 | this repo's `navier_stokes/`: 2D periodic NS in I-13; Taylor–Green to 1e-15, order 3.95, dE/dt = −2νZ | no closed thread re-tested it; it stands on its own tables | | untouched |
| C3 | 3 | this repo's axisymmetric swirl solvers (the swirling Hill vortex): the grid keeps the swirl's physics | the ceiling holds (max G fell at all 20 steps) but **the floor leaked** (min G −0.0025). Upwind removes it; a minmod limiter keeps G ≥ 0 over a full step and over 4 steps with rising margins. Under forcing, a cautious gauge warns from 3B with no real negative. The value margin never drops below 0.776; the frozen headroom is 4.3–8.2×; the real step is clean past 11.4×. My guesses at the step's edge were wrong twice | NR2:LIT, NR4:DEAD, NR41:LIT, UO32:LIT, FS2:LIT, FR1:LIT, DV2:LIT, VM1:LIT, HD1:LIT, HD14:LIT, FT8:DEAD, SE7:DEAD | settled with a failure |
| C4 | 4 | oasis `audits/`: the forced-blowup release audits ("axial outflow confirmed / geometric-failure claim unproven") | no closed thread re-tested them | | untouched |
| C5 | 5 | mayhem `spheres/stokes/` (24 pages + index): "numeric identities proved on load" | 25 of 25 pass as written; tampering fails visibly. Millikan leaves out slip: the true speed is 117.66 µm/s, 7.9% above the page's 108.40. The fix is in mayhem #36, **open, waiting on the owner**. 5 of the facts are definitional (LIT as arithmetic, weak as evidence) | NR49:LIT, NR51:LIT, NR52:LIT, NR53:LIT, NR54:LIT, NR62:LIT, NR63:LIT | settled |
| C6 | 6 | toph-cortex provenance record for the news coverage (four claims kept apart, no fake digest) | no closed thread re-tested it; it is a record, not a computation | | untouched |
| C7 | 7 | convergence records of the unforced-blowup claim (mathematics UNKNOWN, reproduction NOT_ESTABLISHED) | no closed thread re-tested them | | untouched |
| C8 | 8 | mayhem `spheres/navier-stokes/` (14 sheets): live solvers with self-checks (Taylor–Green e^(−2νt), Poiseuille flux, the impulsive plate …) | 14 of 14 pass as written, all against closed forms or benchmarks; a tampered Taylor–Green rate fails visibly | NR48:LIT, NR50:LIT | settled |
| C9 | 9 | ud0 World V (13 pictures + the critic page): "navier stokes, six terms" | the critic page is honest ("not a census and not a solution"). The registry lists 0 of the 14 Stokes pages. **"Six terms"** is still the owner's naming: the momentum balance has four terms, plus one force and one constraint. Flagged, not changed | NR64:LIT, NR66:LIT | settled |
| C10 | 10 | 0root.ai home page and `/llms.txt` | no line names Navier, Stokes or fluid; nothing to test | | untouched |
| C11 | 11 | THE INDEX: World V's Stokes pages missing (the lag), and the counts 2,049 and 5,233 | the lag is real (World V is 4.85% listed). 2,049 is World I and 5,233 is all five worlds, both right. 0 spheres are double-listed. The front-door label wording is **the owner's call, waiting** | NR64:LIT, NR65:LIT, NR113:LIT, NR142:LIT | settled |
| C12 | flag | "ring" / "torroid": the owner's word for the swirling flow | every solver thread ran a swirling **Hill's spherical vortex**, a ball with no hole. No closed thread has run a true vortex ring (a torus with a hole); two_ring is a link audit, not a flow | | untouched |
| C13 | flag | "solved" (the prize question, as quoted in outside coverage) | the records keep observation and proof apart. No closed thread tests blowup, and this 15 × 64 axisymmetric grid can't: its swirl obeys a maximum principle (C3), which is the opposite of the growth the question turns on | | untouched |
<!-- /MAP -->

**Reading it.** Of 13 rows, 5 are settled, 1 is settled with a failure, and 7 are untouched (counts from `map_check.py`, which caught my first draft saying 6 and 6).
- **Settled:** the parts of your history that make **checkable numerical claims** (C1, C5, C8, C9, C11, and C3 with its failures). Every fault found there is fixed, except the two whose fixes are open pull requests on your repos (ud0 #1, mayhem #36).
- **Untouched by design:** the **records** (C4, C6, C7), which make no computation to re-test; the home page (C10), which has nothing to test; and "solved" (C13), which this grid can't reach.
- **Untouched, and the next real topics:** C2, your 2D solver, never cross-checked against the axisymmetric line; and C12, a true **vortex ring with a hole**, which is what your word "torroid" names and what no thread has built.

## Correction · 2026-12-10 (appended; the table above stays as written)

**Row C12 misreads the owner's word.** The owner defined it himself in toroidal_flow's brief: *"its a torroidal flow not a dougnat"*. "Torroid" names the **toroidal circulation**, fluid up the core, out over the top, down the outside and back in, which Hill's spherical vortex is. It does not name a ring with a hole. So the 14 solver threads (C3) **did** run the owner's toroidal flow. C12 should read: *settled, via C3's citations; a thin-cored ring with a hole is a different member of the same family and is untested*. Found by prior.py while pre-registering the next thread, before any run.

## Update · 2026-12-11 (appended)

- **C12** (the owner's "torroid"): per the correction above, settled through C3, which is Hill's vortex, the owner's toroidal flow.
- **A thin vortex ring with a hole,** the other end of the family, is now measured and closed (thread thin_ring, TN1–TN44): it travels at 0.717 of Kelvin–Saffman in the 1-radius tube, rising to 0.861 as the wall moves out, with a fitted no-wall limit of about 0.90 (AMBER).
- **Next untouched real topic:** C2, the owner's 2D periodic solver, never cross-checked against the swirling line.

## Update · 2026-12-11 (appended)

- **C2** (the owner's 2D periodic solver): **settled for the shared core.** Its one-step Taylor–Green decay matches Heun's factor to 1.1e-16 (N 8) and 1.1e-15 (N 16), and the swirling solver's matches to 1.65e-16 on its own diffusion eigenmode (thread cross_check, CX1–CX18). Their advection is not cross-checked: the two geometries share no common nonlinear flow on these grids.
- **What's left untouched:** C4, C6, C7 (records, nothing to compute), C10 (the home page, nothing to test), C13 ("solved", out of this grid's reach). Every checkable numerical item in the owner's Navier–Stokes material has now been tested.

## v0+1 table · 2026-12-11 (appended; v0's table above stays as written; map_check reads this one)

<!-- MAP -->
| row | item | the material and its claim | what the closed threads found | cites | status |
|---|---|---|---|---|---|
| C1 | 1 | ud0 World II `the-navier-stokes.html` and its 9 sister spheres: the Poiseuille residual "vanishes to 1e-9 at every y" | true, but a fixed 1e-9 tolerance raised false alarms at 6 of 20,280 slider settings. An ε-scaled tolerance gives 0 of 20,280, and a tampered page still turns red. The fix is in ud0 #1, **open, waiting on the owner** | NR56:LIT, NR57:LIT, NR59:LIT, NR60:LIT, NR61:LIT | settled |
| C2 | 2 | this repo's `navier_stokes/`: 2D periodic NS in I-13; Taylor–Green to 1e-15, order 3.95, dE/dt = −2νZ | one Heun step on Taylor–Green hits Heun's factor to 1.1e-16 (N 8) and 1.1e-15 (N 16); the swirling solver matches its own diffusion eigenmode to 1.65e-16; a 1% ν error shows in both. Advection is not cross-checked: the two geometries share no common nonlinear flow on these grids | CX15:LIT, CX16:LIT, CX18:LIT, CX7:LIT, CX13:LIT | settled |
| C3 | 3 | this repo's axisymmetric swirl solvers (the swirling Hill vortex): the grid keeps the swirl's physics | the ceiling holds (max G fell at all 20 steps) but **the floor leaked** (min G −0.0025). Upwind removes it; a minmod limiter keeps G ≥ 0 over a full step and over 4 steps with rising margins. Under forcing, a cautious gauge warns from 3B with no real negative. The value margin never drops below 0.776; the frozen headroom is 4.3–8.2×; the real step is clean past 11.4×. My guesses at the step's edge were wrong twice | NR2:LIT, NR4:DEAD, NR41:LIT, UO32:LIT, FS2:LIT, FR1:LIT, DV2:LIT, VM1:LIT, HD1:LIT, HD14:LIT, FT8:DEAD, SE7:DEAD | settled with a failure |
| C4 | 4 | oasis `audits/`: the forced-blowup release audits ("axial outflow confirmed / geometric-failure claim unproven") | no closed thread re-tested them | | untouched |
| C5 | 5 | mayhem `spheres/stokes/` (24 pages + index): "numeric identities proved on load" | 25 of 25 pass as written; tampering fails visibly. Millikan leaves out slip: the true speed is 117.66 µm/s, 7.9% above the page's 108.40. The fix is in mayhem #36, **open, waiting on the owner**. 5 of the facts are definitional (LIT as arithmetic, weak as evidence) | NR49:LIT, NR51:LIT, NR52:LIT, NR53:LIT, NR54:LIT, NR62:LIT, NR63:LIT | settled |
| C6 | 6 | toph-cortex provenance record for the news coverage (four claims kept apart, no fake digest) | no closed thread re-tested it; it is a record, not a computation | | untouched |
| C7 | 7 | convergence records of the unforced-blowup claim (mathematics UNKNOWN, reproduction NOT_ESTABLISHED) | no closed thread re-tested them | | untouched |
| C8 | 8 | mayhem `spheres/navier-stokes/` (14 sheets): live solvers with self-checks (Taylor–Green e^(−2νt), Poiseuille flux, the impulsive plate …) | 14 of 14 pass as written, all against closed forms or benchmarks; a tampered Taylor–Green rate fails visibly | NR48:LIT, NR50:LIT | settled |
| C9 | 9 | ud0 World V (13 pictures + the critic page): "navier stokes, six terms" | the critic page is honest ("not a census and not a solution"). The registry lists 0 of the 14 Stokes pages. **"Six terms"** is still the owner's naming: the momentum balance has four terms, plus one force and one constraint. Flagged, not changed | NR64:LIT, NR66:LIT | settled |
| C10 | 10 | 0root.ai home page and `/llms.txt` | no line names Navier, Stokes or fluid; nothing to test | | untouched |
| C11 | 11 | THE INDEX: World V's Stokes pages missing (the lag), and the counts 2,049 and 5,233 | the lag is real (World V is 4.85% listed). 2,049 is World I and 5,233 is all five worlds, both right. 0 spheres are double-listed. The front-door label wording is **the owner's call, waiting** | NR64:LIT, NR65:LIT, NR113:LIT, NR142:LIT | settled |
| C12 | flag | "ring" / "torroid": the owner's word for the swirling flow | by the owner's own brief ("a torroidal flow not a dougnat") this is Hill's vortex, which C3's threads ran. The ring with a hole, the family's other end, was also run: 0.717 of Kelvin–Saffman in a 1-radius tube, 0.861 with the wall at 1.56 | NR2:LIT, FS2:LIT, VM1:LIT, TN12:LIT, TN40:LIT | settled |
| C13 | flag | "solved" (the prize question, as quoted in outside coverage) | the records keep observation and proof apart. No closed thread tests blowup, and this 15 × 64 axisymmetric grid can't: its swirl obeys a maximum principle (C3), which is the opposite of the growth the question turns on | | untouched |
<!-- /MAP -->


## v0+2 table · 2026-12-11 (appended; earlier tables stay as written; map_check reads this one)

<!-- MAP -->
| row | item | the material and its claim | what the closed threads found | cites | status |
|---|---|---|---|---|---|
| C1 | 1 | ud0 World II `the-navier-stokes.html` and its 9 sister spheres: the Poiseuille residual "vanishes to 1e-9 at every y" | true, but a fixed 1e-9 tolerance raised false alarms at 6 of 20,280 slider settings. An ε-scaled tolerance gives 0 of 20,280, and a tampered page still turns red. The fix is in ud0 #1, **open, waiting on the owner** | NR56:LIT, NR57:LIT, NR59:LIT, NR60:LIT, NR61:LIT | settled |
| C2 | 2 | this repo's `navier_stokes/`: 2D periodic NS in I-13; Taylor–Green to 1e-15, order 3.95, dE/dt = −2νZ | one Heun step on Taylor–Green hits Heun's factor to 1.1e-16 (N 8) and 1.1e-15 (N 16); the swirling solver matches its own diffusion eigenmode to 1.65e-16; a 1% ν error shows in both. Advection is not cross-checked: the two geometries share no common nonlinear flow on these grids | CX15:LIT, CX16:LIT, CX18:LIT, CX7:LIT, CX13:LIT | settled |
| C3 | 3 | this repo's axisymmetric swirl solvers (the swirling Hill vortex): the grid keeps the swirl's physics | the ceiling holds (max G fell at all 20 steps) but **the floor leaked** (min G −0.0025). Upwind removes it; a minmod limiter keeps G ≥ 0 over a full step and over 4 steps with rising margins. Under forcing, a cautious gauge warns from 3B with no real negative. The value margin never drops below 0.776; the frozen headroom is 4.3–8.2×; the real step is clean past 11.4×. My guesses at the step's edge were wrong twice | NR2:LIT, NR4:DEAD, NR41:LIT, UO32:LIT, FS2:LIT, FR1:LIT, DV2:LIT, VM1:LIT, HD1:LIT, HD14:LIT, FT8:DEAD, SE7:DEAD | settled with a failure |
| C4 | 4 | oasis `audits/`: the forced-blowup release audits ("axial outflow confirmed / geometric-failure claim unproven") | axial_flow v0: the audit reads the figure correctly. Unforced, swirl peaked at the midplane pumps axial INFLOW; the figure's outflow comes when the swirl dips at the midplane. So the outflow is supplied by forcing or profile, not by swirl alone. The proof claim is untested. | AF3:LIT, AF7:LIT | settled |
| C5 | 5 | mayhem `spheres/stokes/` (24 pages + index): "numeric identities proved on load" | 25 of 25 pass as written; tampering fails visibly. Millikan leaves out slip: the true speed is 117.66 µm/s, 7.9% above the page's 108.40. The fix is in mayhem #36, **open, waiting on the owner**. 5 of the facts are definitional (LIT as arithmetic, weak as evidence) | NR49:LIT, NR51:LIT, NR52:LIT, NR53:LIT, NR54:LIT, NR62:LIT, NR63:LIT | settled |
| C6 | 6 | toph-cortex provenance record for the news coverage (four claims kept apart, no fake digest) | no closed thread re-tested it; it is a record, not a computation | | untouched |
| C7 | 7 | convergence records of the unforced-blowup claim (mathematics UNKNOWN, reproduction NOT_ESTABLISHED) | no closed thread re-tested them | | untouched |
| C8 | 8 | mayhem `spheres/navier-stokes/` (14 sheets): live solvers with self-checks (Taylor–Green e^(−2νt), Poiseuille flux, the impulsive plate …) | 14 of 14 pass as written, all against closed forms or benchmarks; a tampered Taylor–Green rate fails visibly | NR48:LIT, NR50:LIT | settled |
| C9 | 9 | ud0 World V (13 pictures + the critic page): "navier stokes, six terms" | the critic page is honest ("not a census and not a solution"). The registry lists 0 of the 14 Stokes pages. **"Six terms"** is still the owner's naming: the momentum balance has four terms, plus one force and one constraint. Flagged, not changed | NR64:LIT, NR66:LIT | settled |
| C10 | 10 | 0root.ai home page and `/llms.txt` | no line names Navier, Stokes or fluid; nothing to test | | untouched |
| C11 | 11 | THE INDEX: World V's Stokes pages missing (the lag), and the counts 2,049 and 5,233 | the lag is real (World V is 4.85% listed). 2,049 is World I and 5,233 is all five worlds, both right. 0 spheres are double-listed. The front-door label wording is **the owner's call, waiting** | NR64:LIT, NR65:LIT, NR113:LIT, NR142:LIT | settled |
| C12 | flag | "ring" / "torroid": the owner's word for the swirling flow | by the owner's own brief ("a torroidal flow not a dougnat") this is Hill's vortex, which C3's threads ran. The ring with a hole, the family's other end, was also run: 0.717 of Kelvin–Saffman in a 1-radius tube, 0.861 with the wall at 1.56 | NR2:LIT, FS2:LIT, VM1:LIT, TN12:LIT, TN40:LIT | settled |
| C13 | flag | "solved" (the prize question, as quoted in outside coverage) | the records keep observation and proof apart. No closed thread tests blowup, and this 15 × 64 axisymmetric grid can't: its swirl obeys a maximum principle (C3), which is the opposite of the growth the question turns on | | untouched |
<!-- /MAP -->

- **C4 moved from untouched to settled** by axial_flow v0 (AF3, AF7). Still untouched: C6, C7 (records), C10 (the home page) and C13 ("solved", beyond this grid).
