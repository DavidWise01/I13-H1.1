/-
bkm v0+2 · the general harmonic block lemma (Lean 4 core, by induction, not `decide`).
Block j+1 of the harmonic series is k = 2^j + 1, ..., 2^(j+1): 2^j terms, each k ≤ 2^(j+1). So each ⌊2^(j+1)/k⌋ ≥ 1, and
the integer-scaled block sum Σ ⌊2^(j+1)/k⌋ ≥ 2^j. Since 1/k ≥ ⌊2^(j+1)/k⌋ / 2^(j+1), the block's Σ 1/k ≥ 2^j / 2^(j+1) = 1/2,
for every j. Summing m blocks plus the first term gives H(2^m) ≥ 1 + m/2, which is why ∫ dt/(T − t) diverges.
-/
namespace Block

def blk (j : Nat) : List Nat := (List.range (2 ^ j)).map (fun k => 2 ^ (j + 1) / (2 ^ j + k + 1))

theorem sum_ge_len : ∀ (l : List Nat), (∀ x ∈ l, 1 ≤ x) → l.length ≤ l.sum
  | [], _ => by simp
  | x :: xs, h => by
      have hx : 1 ≤ x := h x (by simp)
      have ih := sum_ge_len xs (fun y hy => h y (by simp [hy]))
      simp only [List.length_cons, List.sum_cons]
      omega

theorem term_pos (j k : Nat) (hk : k < 2 ^ j) : 1 ≤ 2 ^ (j + 1) / (2 ^ j + k + 1) := by
  have hp : 2 ^ (j + 1) = 2 * 2 ^ j := by rw [Nat.pow_succ]; omega
  apply (Nat.le_div_iff_mul_le (by omega)).mpr
  omega

theorem block (j : Nat) : 2 ^ j ≤ (blk j).sum := by
  have hall : ∀ x ∈ blk j, 1 ≤ x := by
    intro x hx
    simp only [blk, List.mem_map, List.mem_range] at hx
    obtain ⟨k, hk, rfl⟩ := hx
    exact term_pos j k hk
  have h := sum_ge_len (blk j) hall
  simpa [blk] using h

-- KNOWN-BAD: claims every block sums to at least 2^j + 1; at j = 0 the block is [2/2] = [1], sum 1; must fail
theorem kb_too_much : ∀ j, 2 ^ j + 1 ≤ (blk j).sum := by
  intro j
  have := block j
  omega

end Block
