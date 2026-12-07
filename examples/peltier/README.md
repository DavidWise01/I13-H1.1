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
