/-
bkm v0+14 · why the corrected monitor can't read lower than the uncorrected one (Lean 4 core).
The corrected peak is Wc = max(W, A): the larger of the grid's peak W and the axis estimate A. For all a b: a ≤ max a b
and b ≤ max a b. So Wc ≥ W at every state, whatever the axis estimate says.
-/
namespace MaxGe

theorem left_le (a b : Nat) : a ≤ max a b := Nat.le_max_left a b
theorem right_le (a b : Nat) : b ≤ max a b := Nat.le_max_right a b

-- and over a whole trajectory: if each corrected entry is a max with the uncorrected one, the corrected list is pointwise ≥
theorem pointwise : ∀ (w a : List Nat), ∀ i, (hi : i < w.length) → (hj : i < (List.zipWith max w a).length) →
    w[i] ≤ (List.zipWith max w a)[i] := by
  intro w a i hi hj
  simp only [List.getElem_zipWith]
  exact Nat.le_max_left _ _

-- KNOWN-BAD: claims the max never exceeds its first argument; must fail
theorem kb_max_le_left : ∀ (a b : Nat), max a b ≤ a := by
  intro a b; omega

end MaxGe
