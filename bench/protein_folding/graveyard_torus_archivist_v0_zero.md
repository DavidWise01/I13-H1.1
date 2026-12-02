TOMBSTONE · torus_archivist.i13 (v0) as the live filer (2026-12-02)
WHAT IT WAS   The torus archivist with one 31-bit contact-map fingerprint per fold.
KILLED BY     Two findings while adding the second fingerprint:
              (1) a fold with no H-H contacts gets fingerprint 0, and the publisher counts a 0 slot as empty: refusal 23;
              (2) a best score of 0 never "improves" on the empty ledger's 0, so the best-entry pointer stays 0: refusal 24.
              A legal ledger holding an all-P fold could never be published. Shown on a real 10-bead all-P fold on the 3-torus.
CAUSE         The empty ledger's zeros doubled as values: 0 meant both "no fingerprint" and "fingerprint 0", and best 0
              meant both "nothing filed" and "filed, scoring 0".
REPLACED BY   torus_archivist_v0p1.i13: fingerprint = sig1 * 2^21 + sig2 + 1 (never 0), and the first accepted fold always
              sets the best. Same 16-slot ledger; the publisher is unchanged and passes the all-P ledger (code 0).
WHY IT'S KEPT A sentinel value that can also be a real value is a hole waiting for its input. Ours waited for a chain with
              nothing sticky in it.
