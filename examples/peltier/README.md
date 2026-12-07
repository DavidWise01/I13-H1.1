# peltier: the toroid as a Kelvin + Peltier heat machine, and its 81 codons

## v0 call (written before the run, 2026-12-07)
**The brief, as written:** "kelvin+peltier only as in {{ quad a push, sector 1 pull, move toward the light ; quad b pull, sector 2 push, move away from the light ; quad c push, sector 3 pull, move towards the dark ; quad d pull, sector 1 push, move away from the dark }}[ ^ 4 ^ 3 - codons ]^2(binary yes / no ) --> {}"

**Reading (flagged, best guess):**
- **Kelvin + Peltier** are the two thermoelectric effects.
  - **Peltier:** a current through a junction moves heat from one side to the other. One side pushes heat out, the other pulls it in.
  - **Kelvin:** Kelvin's relation Π = S·T. The heat a junction pumps is proportional to its own temperature. That makes the pump depend on the state it creates.
- **The machine:** 7 nodes.
  - Quads a, b are the light half; c, d are the dark half.
  - Sectors 1, 2, 3 run round the ring.
  - **Conduction:** a–b = 1 and c–d = 1 (within each half); a–c = 0.2 and b–d = 0.2 (across the halves). The sectors form a ring, s1–s2–s3–s1, with conductance 1. Every quad–sector pair conducts 0.2. Every node leaks to space (T₀ = 1) at 0.1.
- **Each line of the brief is one Peltier couple:** a quad and a sector, with current S·I = 0.3.
  - **Push quad** (a, c): heat S·I·T_s leaves its sector and S·I·T_q arrives at the quad.
  - **Pull quad** (b, d): the reverse.
  - Each end also gets Joule heat 0.005.
- **Codons:** each quad picks one sector, which is 3⁴ = 81 programs. The brief's own program is a→1, b→2, c→3, d→1.
  - "^4 ^3" could also be read as 4³ = 64, which would mean each sector picks a quad. But the brief's program has sector 1 twice, so it is a quad→sector map, and that family has 81 members.
- **Binary yes/no:** each codon answers two questions at steady state.
  - **Q1:** does heat move toward the light (light half warmer than dark, ΔT_LD > 0)?
  - **Q2:** does it set up a gradient round the ring (the sectors at different temperatures)?
  - **→ {}** is the set of codons answering yes/yes.
- **Solve:** steady state by relaxation (300 sweeps), in the house language.

**Calls (from first principles, before running):**
1. **Peltier alone (Π fixed at S·T₀) gives ΔT_LD = 0 for every codon.**
   - Light gets one push (a) and one pull (b); dark the same (c, d).
   - Which sector each uses changes where the heat comes from, not how much the light side nets.
   - So Q1 is decided by **Kelvin's term alone**, and it is small: |ΔT_LD| < 5% of the sector spread, for every codon.
2. **Q2 is pure counting.** A sector stays neutral only if it hosts as many push quads as pull quads.
   - Exactly 15 of the 81 codons balance every sector. **66 make a ring gradient.**
   - The brief's codon (a1 b2 c3 d1) is one of the 66:
     - sector 1 hosts a push and a pull, so it is neutral;
     - sector 2 hosts a pull and warms;
     - sector 3 hosts a push and cools.

**Control that must make noise:** flip quad b to push. The light half then nets two pushes, and ΔT_LD must jump to many times the largest Kelvin-only value.

## v0 result (2026-12-07)
- **Solver:** Gauss–Seidel, 200 sweeps per codon, one codon per program.
- **Cost:** about 122M VM steps per mode, 367M for all three modes.
- **Output:** each mode's rows are in `q_<mode>.json`. A row holds ΔT_LD, the sector spread, the largest residual, and T for nodes a, b, c, d, s1, s2, s3.

| mode | largest \|ΔT_LD\| over 81 codons | largest residual | sector spread, 15 balanced codons | sector spread, 66 unbalanced codons |
|---|---|---|---|---|
| Peltier only (Π = S·T₀) | **3.4 × 10⁻¹¹** | 3.5 × 10⁻¹⁰ | (Joule only) | up to 0.308 |
| **Kelvin + Peltier** (Π = S·T) | **6.3 × 10⁻⁷** (at the residual floor) | 7.0 × 10⁻⁶ | 0.0026–0.0051 | **0.215–0.612** |
| control, quad b flipped to push | **0.89** | 1.3 × 10⁻⁴ | — | — |

**The brief's codon (a→1, b→2, c→3, d→1), Kelvin + Peltier:**
- Light quads: T_a = T_c (dark quad) = 1.589; T_b = T_d = 1.271.
- Sectors: s1 = 1.409, **s2 = 1.525 (warm)**, **s3 = 1.307 (cool)**.
- ΔT_LD = 0; ring spread = 0.218.

**Calls:**
1. **LIT.** With Peltier alone, ΔT_LD = 0 for all 81 codons (to 10⁻¹¹).
   - With Kelvin added, ΔT_LD stays at the convergence floor (≤ 6 × 10⁻⁷, against residuals of 7 × 10⁻⁶). "Kelvin decides Q1" is therefore moot: **Q1 is "no" for every codon.**
   - Kelvin does change the machine in another way: it warms the whole machine (codon 21's temperatures rise by about 0.3). With Π = S·T, the hot end gives out more than the cold end takes in, and that difference is the work the current does.
2. **Split.**
   - As written (gradient > 10⁻⁹), Q2 is "yes" for all 81, so the call is **DEAD**. I forgot that Joule heat alone sets up a small ring gradient wherever the legs land unevenly.
   - The **15 / 66 split is exact** on the physics. The 15 codons whose sectors are Peltier-balanced sit at 0.003–0.005 (Joule only). The 66 unbalanced ones sit at 0.215–0.612, a gap of more than 40×. But that threshold was chosen after the run, so this part is **AMBER**.

**Control LIT:** flipping quad b to push drives ΔT_LD up to 0.89 and turns Q1 to "yes" for all 81.

**The answer to "→ {}":** the yes/yes set is **empty**, {}. The program moves heat round the ring (66 of 81 codons), but never toward the light or the dark. The reason:
- Each half holds one push and one pull, and every quad touches every sector equally.
- So where a couple lands never steers heat between the halves.
- Moving heat toward the light needs a half with two pushes, which is exactly what the control did.

## v0+1 call (written before the run, 2026-12-07): pinned to {−+{x, y : z}}, each quad touching only its own sector
**The brief:** break the symmetry that kept the answer empty: each quad touches only the sector it couples to, "at least pin to {-+{ x,y : z } }".

**Reading (flagged, best guess):**
- **Pin every node in space with signed coordinates.**
  - The ring has radius R = 1 and tube radius r = 0.4. The sectors sit on the ring at φ = 59.75°, 179.5° and 299.75°.
  - Each quad sits in the tube cross-section at its own sector's angle, at (±r out/in, ±r up/down): a = (+, +), b = (−, +), c = (+, −), d = (−, −). Up (+z) is the light half.
- **Conductance is geometry:** 1/distance between pinned nodes. Only these links exist:
  - the quad pairs a–b and c–d (within each half), and a–c and b–d (across the halves);
  - each quad to its **own** sector;
  - the sector ring.
- Leak to space (0.1), S·I = 0.3 and Joule heat (0.005) are as in v0.
- Because a quad now lives where its codon puts it, the network itself changes from codon to codon. That is what breaks v0's even-handedness.

**Calls:**
1. Some codons now tip heat toward the light. The yes/yes set is no longer empty, but holds fewer than half of the 81.
2. The brief's codon (a→1, b→2, c→3, d→1) tips toward the light (ΔT_LD > 0).
3. **Peltier only (Π fixed):** the tilt is also non-zero, so the pinned network alone tips heat. It is smaller than with Kelvin's term.

**Control:** v0's even-handed network (already on disk) must still give {}.

## v0+1 result (2026-12-07)
**Run:** `pinned.py`, 200 Gauss–Seidel sweeps per codon. Each node's position and the conductance matrix are built per codon in the house language. Cost: about 127M VM steps per mode, 254M in all.

| mode | largest ΔT_LD | Q1 yes (as called, > 10⁻⁹) | toward light / toward dark / level (\|ΔT_LD\| > 10⁻⁴) | largest residual | the brief's codon 21: ΔT_LD, rank |
|---|---|---|---|---|---|
| **Kelvin + Peltier** | **0.0382** | **36** | **24 / 24 / 33** | 1.1 × 10⁻⁵ | **+0.0382, tied for the top** |
| Peltier only (Π fixed) | 0.0287 | 36 | 24 / 24 / 33 | 5.7 × 10⁻⁷ | +0.0286, 2nd |
| v0 network (control, on disk) | 6 × 10⁻⁷ | 0 | 0 / 0 / 81 | — | 0 |

The top four codons tie at +0.0382 (15, 21, 34, 59). Their mirror images tie at −0.0382 (29, 55, 66 and one more).

**Calls:**
1. **LIT.** The yes/yes set is no longer empty, and holds fewer than half the codons. As called (> 10⁻⁹), it holds 36.
   - 12 of those 36 sit at the solver's noise level (10⁻⁹ to 10⁻⁴), so the clean count is **24 toward the light**.
   - Exactly 24 others go **toward the dark**: the pinned geometry is mirror-symmetric, so every codon that tips light has a twin that tips dark.
   - The 10⁻⁴ cut was chosen after the run, so the 24 is AMBER.
2. **LIT.** The brief's codon tips toward the light, and ties for the strongest tilt of all 81.
   - Reason (AMBER): in a1 b2 c3 d1, quads a and d share sector 1. d dumps heat into sector 1 and a draws it out, so heat crosses dark → sector 1 → light by the shortest pinned path.
3. **LIT.** With Peltier alone (Π fixed), the tilt is still there (0.0287). The pinned network does the tipping; Kelvin's term adds about a third more (0.0382).

**Control LIT:** v0's even-handed network gives {}, as before.

## v0+2 call (written before the run, 2026-12-07): neither horizontal nor vertical, pinned on the diagonal
**The brief, as written:** "should be horizontal nor vertical. so pin to vector a = 0,0,0 vector b = 1,1,1 vector c = 3,3,3 vector d = 6,6,6 vector e = 9,9,9"

**Reading (flagged, best guess):**
- The machine's axis is the body diagonal (1,1,1), so it is neither horizontal nor vertical. Five pins sit on it at a = 0, b = 1, c = 3, d = 6, e = 9 (each times (1,1,1)).
- The gaps are 1, 2, 3, 3. 0, 1, 3, 6 are the triangular numbers, whose next member would be 10; the brief has 9, which keeps the last two gaps equal. Kept as written.
- **Two parts:**
  1. **Tilt test.** Turning the v0+1 machine so its axis lies on the diagonal can change nothing. Conductance is 1/distance, and a rigid turn keeps every distance. Checked on all 81 codons' conductance matrices in the house language.
  2. **The diagonal chain.**
     - Five nodes at those pins, every pair linked at conductance 1/distance, each leaking to space at 0.1.
     - Each node is a Peltier site, push (+) or pull (−), with Kelvin's Π = S·T (S·I = 0.3) and Joule heat 0.005.
     - 2⁵ = 32 sign patterns (binary yes/no). The brief's pattern is a +, b −, c +, d −, with e both ways.
     - **The lean** is T_e − T_a along the diagonal, with e taken as the light end.

**Calls:**
1. **LIT by first principles:** every conductance of every codon is unchanged by the tilt, to 10⁻¹².
2. The brief's pattern leans along the diagonal: T_e − T_a ≠ 0.
3. **The uneven pins break the mirror.**
   - With pins 0, 1, 3, 6, 9, the mean lean over the 32 patterns is not zero, and the light and dark counts differ.
   - **Control:** with even pins 0, 1, 2, 3, 4, the chain reads the same from either end. The mean lean must be exactly 0 and the counts equal.

## v0+2 result (2026-12-07)
**Changes made after the call, both forced by the first runs:**
1. **Single sites ran away.** A push site alone, with no partner, creates heat from nothing, and the leak can't hold it. So each Peltier element became a **junction couple** between neighbouring pins (a–b, b–c, c–d, d–e), as in v0.
   - Four junctions give 2⁴ = **16** patterns, not 32.
   - The brief's a +, b −, c +, d − is pattern 5.
2. **At S·I = 0.3, the couple chain on the wide pins still ran away.** The conduction (1/distance over gaps up to 9√3) is too weak to carry off what Kelvin's Π = S·T pumps, so the pumping feeds itself. S·I was lowered to **0.1** for both pin sets.

**Convergence:** 150 and 250 sweeps agree to 1.3 × 10⁻¹³ (uneven) and 8 × 10⁻¹⁰ (even). **Cost:** about 26M VM steps (6.4M tilt + 2 × 9.7M chains). The failed launches added about 60M.

| | value |
|---|---|
| tilt: largest change in any conductance, all 81 codons | **6.7 × 10⁻¹⁶** |
| the old z-axis after the turn | (0.5774, 0.5774, 0.5774) |
| uneven pins 0,1,3,6,9: mean lean over 16 patterns | **+0.0121** |
| uneven: toward e / toward a | 8 / 8 |
| uneven: the brief's pattern a+ b− c+ d− | **−0.1058** (toward a, the origin end) |
| even pins 0,1,2,3,4 (control): mean lean | **2 × 10⁻¹⁵** |
| even: toward e / toward a / level | 6 / 6 / 4; leans come in exact ± pairs |
| even: the brief's pattern | **0 exactly** |

**Calls:**
1. **LIT.** Tilting onto the diagonal changes nothing: every conductance stays to 10⁻¹⁵. Direction alone carries no physics here; only distances do.
2. **LIT.** The brief's pattern leans on the uneven diagonal, −0.106, toward the origin end a. On even pins it is exactly level.
3. **Split.**
   - "The mean lean is non-zero" is **LIT**: +0.0121, against 10⁻¹⁵ on even pins.
   - "The light and dark counts differ" is **DEAD**: 8 / 8. The unevenness shifts every lean the same way, toward e, without moving any across zero.

**Control LIT:** the even pins read the same from either end, so the leans pair up exactly and the mean vanishes.

**Finding:** pin spacing sets a **runaway threshold** for Kelvin pumping. The same current that the compact v0 network carried safely ran away on the 0, 1, 3, 6, 9 diagonal.
