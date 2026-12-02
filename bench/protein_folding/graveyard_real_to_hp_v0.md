TOMBSTONE · real_to_hp.sh v0 (2026-12-01)
WHAT IT WAS   Two sed passes mapping amino-acid letters to H/P: hydrophobic letters -> H, then the rest -> P.
KILLED BY     Its own first output: three real proteins came back all P, and the pipeline "proved" each best at 0.
CAUSE         Histidine's one-letter code is H. The second pass caught every H the first pass had just written.
REPLACED BY   v0+1: one tr call, every letter mapped once.
WHY IT'S KEPT A wrong answer can be signed and proven. The referee checked the fold and the bounder checked the
              ceiling, and both were right about the chain they were given. Neither checks the chain itself.
