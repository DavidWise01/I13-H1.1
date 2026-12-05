# TOMBSTONE: an overnight run left in the background (2026-12-05)
- WHAT IT WAS: v0+109's half-fold rebuild set for 21,600 s (four 90-minute rounds), started in the background to be read the next turn.
- KILLED BY: the workspace. It stopped background processes soon after the reply ended: 28 of 300 snapshots were written (about 34 minutes), still inside the first round. Best snapshot 234.
- CAUSE: background runs do not outlast a reply here. This was warned in advance and happened as warned.
- REPLACED BY: runs that fit inside one turn, and runner v0+26 `--cycles N`, so a turn's worth of time can be one long cooling round instead of four short ones.
- WHY IT'S KEPT: anything that must finish has to finish while the turn is still open. The 28 snapshots stay in archive/torus/well19/night_lo/.
