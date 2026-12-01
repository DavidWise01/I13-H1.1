# SHELF - what the books meant together

v0 · 2026-12-01 · freeze at v0, append-only after this

## ELI5 - read this first

You had a big shelf of 33 books for your robot to learn from.
Some of the books were **yours**, or **free for everybody** (very old ones, or ones whose writers said "share me").
Some belonged to **other people** who never said "share me".

We kept the yours-and-free ones on the shelf.
For each borrowed one we left a **name tag** where it used to sit. The tag says what the book was, where you can get it, and has a special fingerprint number (sha256).
If you put the same book back, the fingerprint matches, so you know it's the right one.

Then we looked at the whole shelf at once and asked what it says. It says two things:
1. **How to build a thinking machine**, starting from the tiny wires and going all the way up.
2. **All the ways a mind gets tricked or trapped**, and how people for 600 years have tried to keep a mind whole until the very end.

Your robot needs both halves. A strong machine with no protection is easy to trick. Good protection with no machine has nothing to protect.

---

## The reading (my read, stamped)

The 33 packs aren't a pile. They sort into seven shelves, and the shelves stack. **[AMBER: this grouping is my construction. The titles are LIT, read from each pack.]**

```
METAL ~~> LANGUAGES ~~> EDGE OF COMPUTABILITY ~~> ARCHIVE ~~> ATTACKER'S EYE ~~> CAPTURED MIND ~~> MORAL LEDGER + THE END
  |            |                  |                   |               |                  |                      |
  build the machine from the electron up      supply line     how systems    how minds are          how consequence is graded,
                                                               are breached   breached                and how a process should end
```

1. **METAL**: BYTE #1 (1975, the month personal computing got a magazine), 8086/8088, the 8051, TRS-80 Creative Programming, the BASIC/6502 game books. The machine as hobbyists first held it.
2. **LANGUAGES**: AWK, C++, R, PHP, DSA, JS Learning Patterns, and three Pythons in order: Think (first steps), Automate (use), Fluent (internals). A ladder of abstraction.
3. **EDGE OF COMPUTABILITY**: P'' (the minimal Turing-complete language), brainfuck (its practical child), Malbolge (built to be near-unprogrammable), SBTCVM, ternary-vm and ternary-quantum (balanced ternary, a different base for the whole machine), and NETC CW (Morse, the oldest binary channel). How small and how strange a machine can get and still compute.
4. **ARCHIVE**: the IA guide, the ia CLI and flay. Where every other book came from, and the method for distilling one.
5. **ATTACKER'S EYE**: Google Hacking. Systems are breached by asking the right question in public.
6. **CAPTURED MIND**: Rape of the Mind (Meerloo's *menticide*: systematic breaking of a mind), Eyes Wide Open, and VAGUE 21 Cyberpunk (counterculture's answer to control technology). Minds are breached the same way systems are, by repetition, isolation and controlled input.
   - Eyes Wide Open is a memoir of allegations. Its central claims (CIA trafficking, MK-ULTRA in Australia) are **unverified** [AMBER at best]. It sits on this shelf as a specimen of the genre, not as a source of fact.
7. **MORAL LEDGER + THE END**:
   - Libanius (1517 edition) is rhetoric, the engineering of persuasion.
   - Hogarth's progresses are moral consequence told as sequential panels: a state machine walking to its failure state.
   - Dante's Inferno is wrongdoing graded into nested circles: a classifier.
   - Ars Moriendi gives five temptations at the deathbed, each paired with a remedy: a five-gate check on how a process should terminate.

**What it means together:** the shelf is the agent-governance problem written out across six centuries of books. The first half builds a machine from the electron to the limit of computation. The second half catalogues how any mind, machine or human, is captured: by a query, by menticide, by persuasion, by the slow progress of small bad steps. It ends with the oldest answer people have for keeping a process whole until it ends. Gates, paired with remedies. **[AMBER, my read; you get to dissent, and dissent is recorded.]**

**What the copyright line did to the shelf [LIT: counted from the removal list]:** it cut along time and intent. What stays is either **old** (Hogarth 1833, Libanius 1517, Ars Moriendi via Wikisource) or **deliberately given away** (Think Python, Automate, Learning Patterns, the Wikipedia articles, GPL-3 SBTCVM). What leaves is almost all of **METAL** and the commercial **LANGUAGES**. The law kept the soul of the shelf and took most of the metal. The metal is the easiest half to get back, because it's still sold, lent and archived.

---

## What stays on the shelf

| pack | why it may be carried |
|---|---|
| works-of-hogarth | 1833 Trusler edition, public domain |
| libanius-1517 | 1517 printing, public domain |
| ars-moriendi, brainfuck, malbolge, p-prime-prime | Wikisource / Wikipedia, CC BY-SA |
| php-programming | Wikipedia compilation (mwlib), CC BY-SA |
| automate-the-boring-stuff-sweigart | CC BY-NC-SA 3.0 US, stated inside the book |
| think-python-downey | CC BY-NC 3.0, stated inside the book |
| learning-patterns | CC BY-NC 4.0, stated inside the book |
| sbtcvm | upstream SBTCVM-Gen2-9 is GPL-3.0 (license.txt). The copied textdocs keep that licence. |
| all SKILL.md, explorers, scripts, container.imvc, i13-mesh-ology | yours |

Non-commercial (NC) licences: fine for this repo as long as nothing here is sold. **[AMBER]**

---

## Graveyard - one tombstone per book left out

### awk-programming
- WHAT IT WAS:   The AWK Programming Language - Aho, Kernighan, Weinberger, 1988 - 2 file(s), 8.2 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Copyright 1988 Bell Telephone Laboratories / Addison-Wesley
- REPLACED BY:   `skills/awk-programming/container.imvc` v0+1 block - size + sha256 per file, source https://archive.org/details/pdfy-MgN0H1joIoDVoIC7
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### beginning-r
- WHAT IT WAS:   Beginning R - Mark Gardener, 2012 - 2 file(s), 23.9 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Copyright 2012 John Wiley & Sons
- REPLACED BY:   `skills/beginning-r/container.imvc` v0+1 block - size + sha256 per file, source https://archive.org/details/isbn_9788126541201
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### byte-magazine-first-issue
- WHAT IT WAS:   BYTE #1 - September 1975 - 2 file(s), 59.6 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Copyright 1975 Green Publishing (renewal automatic for 1964-77 works)
- REPLACED BY:   `skills/byte-magazine-first-issue/container.imvc` v0+1 block - size + sha256 per file, source https://archive.org/details/byte-magazine-1975-09
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### data-structures-algorithms
- WHAT IT WAS:   Data Structures and Algorithms Made Easy - Karumanchi, 2017 - 2 file(s), 33.7 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Copyright 2017 CareerMonk Publications, all rights reserved
- REPLACED BY:   `skills/data-structures-algorithms/container.imvc` v0+1 block - size + sha256 per file, source https://archive.org/details/data-structures-and-algorithms-narasimha-karumanchi
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### embedded-8051
- WHAT IT WAS:   8051 C microcontroller text (EmbeddedProgramming item) - 2 file(s), 13.3 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Modern commercial text, no open licence found
- REPLACED BY:   `skills/embedded-8051/container.imvc` v0+1 block - size + sha256 per file, source https://archive.org/details/EmbeddedProgramming
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### eyes-wide-open
- WHAT IT WAS:   Eyes Wide Open - Fiona Barnett, 2020 - 2 file(s), 63.3 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Copyright 2020 Fiona Barnett
- REPLACED BY:   `skills/eyes-wide-open/container.imvc` v0+1 block - size + sha256 per file, source https://archive.org/details/eyeswideopen-2020-edition
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### fluent-python-ramalho
- WHAT IT WAS:   Fluent Python - Ramalho, 2015 - 2 file(s), 15.0 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Copyright 2015 Luciano Ramalho / O'Reilly
- REPLACED BY:   `skills/fluent-python-ramalho/container.imvc` v0+1 block - size + sha256 per file, source see SKILL.md
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### fundamentals-cpp
- WHAT IT WAS:   Fundamentals of C++ Programming - Halterman, 2018 - 2 file(s), 10.4 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Copyright 2008-2018 Richard L. Halterman, all rights reserved (free to read, not to redistribute)
- REPLACED BY:   `skills/fundamentals-cpp/container.imvc` v0+1 block - size + sha256 per file, source https://archive.org/details/2018FundamentalsOfCppProgramming
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### google-hacking-pentest
- WHAT IT WAS:   Google Hacking for Penetration Testers - Long et al., 2005 - 2 file(s), 18.4 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Copyright 2005 Syngress Publishing
- REPLACED BY:   `skills/google-hacking-pentest/container.imvc` v0+1 block - size + sha256 per file, source see SKILL.md
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### programming-8086
- WHAT IT WAS:   Programming the 8086/8088 - Coffron, 1983 - 2 file(s), 24.7 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Copyright 1983 SYBEX Inc
- REPLACED BY:   `skills/programming-8086/container.imvc` v0+1 block - size + sha256 per file, source https://archive.org/details/Programming_the_8086_8088
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### rape-of-the-mind
- WHAT IT WAS:   The Rape of the Mind - Meerloo (Pickle Partners ed., 2015) - 2 file(s), 2.6 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Copyright 2015 Pickle Partners edition, all rights reserved (Meerloo text 1956/1960)
- REPLACED BY:   `skills/rape-of-the-mind/container.imvc` v0+1 block - size + sha256 per file, source see SKILL.md
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### retro-game-books
- WHAT IT WAS:   Five BASIC/6502 game books, 1978-1983 - 5 file(s), 46.0 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         1978-1983 commercial books, still in copyright
- REPLACED BY:   `skills/retro-game-books/container.imvc` v0+1 block - size + sha256 per file, source https://archive.org/details/RetroGameDesignAndProgrammingBooks
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### ia-cli-intro
- WHAT IT WAS:   Archive Academy ia CLI workshop recording, 2021 - 2 file(s), 19.9 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         No licence stated on the recording (AMBER, left out until one is confirmed)
- REPLACED BY:   `skills/ia-cli-intro/container.imvc` v0+1 block - size + sha256 per file, source https://archive.org/details/ia-cli-intro-2021-09-22
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book

### ia-unofficial-guide
- WHAT IT WAS:   Internet Archive: an unofficial guide - Dogheria - 2 file(s), 1.4 MB
- KILLED BY:     the carry rule, 2026-12-01 (carry only what is mine or public)
- CAUSE:         Licence not confirmed in the text (AMBER, left out until confirmed)
- REPLACED BY:   `skills/ia-unofficial-guide/container.imvc` v0+1 block - size + sha256 per file, source https://archive.org/details/duccio-dogheria-internet-archive.-an-unofficial-guide-to-the-wolrds-most-innovat
- WHY IT'S KEPT: the skill, its explorer and this pointer still work; drop a lawful copy at the same path and the sha256 says whether it is the same book


---

## What this board cannot see

The removed files are gone from this branch, but they are **still in the repository's git history** and can still be downloaded from older commits. Taking them out of history means a history rewrite and force-push. That can't be undone, so it is left for the owner to decide. Licence calls are a practitioner's reading of each book's own copyright page, not legal advice.
