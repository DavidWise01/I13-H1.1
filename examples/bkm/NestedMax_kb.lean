/-
bkm v0+12 · refining a scan can only raise its maximum (Lean 4 core, induction).
maxL l = the largest entry of l (0 for the empty list). For any lists l and m: maxL l ≤ maxL (l ++ m).
So a refined scan that keeps the coarse points can only find an equal or higher peak, never lower; the refined 7.8426
over the coarse 7.7949 is that, and the edge probe's 7.8538 is that again.
-/
namespace NestedMax

def maxL : List Nat → Nat
  | [] => 0
  | x :: xs => max x (maxL xs)

theorem le_append : ∀ (l m : List Nat), maxL l ≤ maxL (l ++ m)
  | [], m => Nat.zero_le _
  | x :: xs, m => by
      have ih := le_append xs m
      simp only [List.cons_append, maxL]
      omega

theorem mem_le : ∀ (l : List Nat) (x : Nat), x ∈ l → x ≤ maxL l
  | [], x, h => by simp at h
  | y :: ys, x, h => by
      simp only [List.mem_cons] at h
      simp only [maxL]
      rcases h with rfl | h
      · omega
      · have := mem_le ys x h; omega

-- KNOWN-BAD: refining can lower the max (reverse inequality for all lists); must fail
theorem kb_refine_lowers : ∀ (l m : List Nat), maxL (l ++ m) ≤ maxL l := by
  intro l m; induction l with
  | nil => simp [maxL]
  | cons x xs ih => simp only [List.cons_append, maxL]; omega

end NestedMax
