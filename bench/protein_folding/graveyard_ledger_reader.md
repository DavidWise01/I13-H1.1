# TOMBSTONE: the ledger's first score reader (2026-12-03)
- WHAT IT WAS: `colour_ledger.sh` v0 read the judge's score with `grep -oP '(COLOUR_SCORE|BIT_SCORE|BONDS|SCORE) = \K[0-9]+' | head -1`.
- KILLED BY: a person reading the output, not a control. Every colour record was "refused: judge says 0", the known-bad included.
- CAUSE: "BONDS" also matches inside "BROKEN_BONDS = 0", which the colour judges print first. The known-bad (claim 217) was refused, but for the wrong reason, so its refusal proved nothing.
- REPLACED BY: the same pattern with a word boundary, `\b(…)`, so BROKEN_BONDS never matches. Rerun: the known-bad is refused as "judge says 216, claim 217"; the six colour records seal as lines 5–9; an illegal fold is refused as illegal.
- WHY IT'S KEPT: a known-bad that is refused for the wrong reason is silence wearing noise's clothes. Check WHY it was refused, not only THAT it was.
