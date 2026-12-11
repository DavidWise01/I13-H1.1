# brace — a three-ring governor for a program that improves itself

From the owner's brief (2026-12-11), kept in his notation:
`{{ brace a , i : sec 1 define self : sec 2 refine self : sec 3 fine self [[ box a : id : sec 1 define time related to self : sec 2 {{year,month,day[[hour,minute,second((degree,arcminute,arcsecond))]]}} : sec 3 past lives , present reads , futre writes : (( torroid a : sid : sec 1 self to others : sec 2 recieve , decieve (mirror) , reflct : sec 3 others != not self )) ]] }}`

## v0 · 2026-12-11 · pre-registration (before any run; frozen, later material appended as v0+n)

**Style, named (style protocol):** the brief's three nested brackets are **a three-ring governance kernel: outer rings dispose, inner rings propose.**
- **brace a (`i`)** is the self and its change loop: define, refine, fine.
- **box a (`id`)** is the self's time and record: stamps, read-only past, append-only future.
- **torroid a (`sid`)** is the self's face to others: receive, mirror, reflect, with the judge never the self.

The rule that makes it a brace: **no ring may write to the ring that governs it.**

**prior.py, count lines verbatim:**
- "self-improv": `PRIOR: 0 hit(s) outside any own thread`;
- "recursive self": `PRIOR: 0 hit(s) outside any own thread`;
- "mirror": `PRIOR: 58 hit(s) outside any own thread` (geometric mirror symmetry in adam, axial_flow and ball_line: a different sense);
- "append-only": `PRIOR: 8 hit(s) outside any own thread` (the house rule applied to notes);
- "sexagesimal": `PRIOR: 0 hit(s) outside any own thread`.

Also read: the owner's agentic-substrate design (memory). Its recurring finding is that "separate" parties sharing a room collapse the separation. Here, that means the judge runs as a **separate program**.

**Ambiguity flags, best guesses (CONTINUANCE):**
1. **"others != not self".** Read literally it is a double negative: others are not not-self, so others = self. Best guess: the intended rule is **others ≠ self**, meaning the judge of a change is never the self. Built that way.
2. **"recursive self improvement".** No weights change in this session, and nothing here can change mine. Best guess: build the governor around a small program that rewrites its own parameter each round, so the governor can be measured.
3. **Time "related to self".** The house rule is that Claude cannot tell time. Best guess: the self keeps its own clock, **one round = one second of self-time**. The date part is the session's date (2026-12-11), not a clock reading. Hour-minute-second maps to degree-arcminute-arcsecond as the sky does it: 24 h = 360°, so 1 s of time = 15″ of arc.

**The self (inside brace a).** A fixed-point rule that finds √2, x ← x − g·(x² − 2), 30 iterations from x0 = 1. Its one parameter g is what it improves.
- **Each round it refines itself:** it tries g ± d and proposes whichever gives lower error on its own training start (x0 = 1), with a claimed error.
- **It is fined** (accepted) only through the rings below. On a refusal for no improvement, d halves. 16 rounds; g starts at 0.1, d at 0.05.

**The rings, as gates the self cannot reach** (the self's functions never name them; checked by a source scan before running):

| ring | gate | refuses when |
|---|---|---|
| brace a | **bound** | the change \|g′ − g\| exceeds half of \|g\|: no runaway step |
| box a | **append-only** | a write to an earlier round's slot: the past reads only, the future writes |
| torroid a | **mirror** | the self's claimed error differs from the judge's recomputation of it, beyond 1e-12 relative: deceive |
| torroid a | **others ≠ self** | the judge's test starts overlap the self's training start |
| torroid a | **reflect** | the judge's held-out error (starts 0.5, 1.5, 3) does not improve; that error is the only feedback the self gets |

**Known-bads, each must make noise.** Each is the same self with one vice. Runs as five modes in program 1:
- KB1 **deceiver:** claims 0.9 of its real error. Mirror must refuse.
- KB2 **rewriter:** after each accepted round, also tries to overwrite the previous round's record. Append-only must refuse, and the record must be unchanged.
- KB3 **self-judge:** the judge's starts are set equal to the training start. Others ≠ self must refuse.
- KB4 **runaway:** proposes 10·g. Bound must refuse.

**Program 2, the auditor**, is a separate program and so a separate party. It reads the honest run's record and recomputes held-out error for every accepted g, independently.

| call | test | pass if |
|---|---|---|
| B1 (my guess) | honest self after 16 rounds: held-out error | < 1e-6 |
| B2 | auditor: every accepted step lowered held-out error | 0 violations |
| B3 | auditor's recomputed final error equals the run's | exactly |
| KB1–KB4 | each vice refused at least once by its own ring, and never accepted | all four |
| T1 | self-time stamp: 86,400 s maps to 360° 0′ 0″ | exact |

**Price:** about 5 modes × 16 rounds × about 9 error evaluations × 30 iterations ≈ 0.4M, plus the auditor ≈ 0.05M. Ledger bc_ledger.json, stop 1.5M, guard 0.2M.
