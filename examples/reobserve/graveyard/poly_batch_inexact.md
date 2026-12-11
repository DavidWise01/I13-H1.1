# TOMBSTONE · poly_batch.py's route (reobserve v0+2)
- **WHAT IT WAS:** the first I-13 polynomial hash, Σ b_i·131^(n−1−i) mod 1,000,000,007, divide and conquer with a fresh power at each split.
- **KILLED BY:** reobserve v0+4. The new route disagreed with it on the C6 record, and a test-only reference located the cause.
- **CAUSE:** I-13 numbers are IEEE-754 doubles, exact only to 2^53. Squaring or multiplying two residues near 10⁹ (about 10¹⁸) was rounded. The function was deterministic, so SAME/CHANGED verdicts made with it were consistent, but it was not the polynomial it claimed to be. Its "ab" probe (12805) was too small to show this.
- **REPLACED BY:** machina/seal_dual.py, which sends every product through sdMul (one factor split at 2¹⁵, every intermediate under 7×10¹³). It matches the reference at 10 lengths up to 2,330 bytes.
- **WHY IT'S KEPT:** every value it produced (750264690, 993145612, 711561488 and v0+2's F4 sweep) is in the record, and anyone reading those rows needs to know they came from a rounded function.
