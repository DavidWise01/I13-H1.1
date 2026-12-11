/-
bkm v0+4 · the scaled harmonic bound, general in m, by induction (Lean 4 core).
S(m) = Σ_{k=1}^{2^m} ⌊2^m / k⌋. Step: the first 2^m terms of S(m+1) are ⌊2·2^m/k⌋ ≥ 2·⌊2^m/k⌋, and the last 2^m terms
(k = 2^m+1 .. 2^(m+1)) are each ≥ 1. So S(m+1) ≥ 2·S(m) + 2^m, S(0) = 1, and 2·S(m) ≥ (m+2)·2^m for every m.
The brief's 2·S(m) ≥ (m+2)·2^(m−1) follows. Dividing by 2^m: Σ 1/k ≥ S(m)/2^m ≥ 1 + m/2 (the last step is the stated
inequality 1/k ≥ ⌊2^m/k⌋/2^m, not formalised here: core Lean has no rationals).
-/
namespace Harmonic2

def S (m : Nat) : Nat := ((List.range (2 ^ m)).map (fun k => 2 ^ m / (k + 1))).sum

theorem sum_le_sum_map {f g : Nat → Nat} : ∀ (l : List Nat), (∀ x ∈ l, f x ≤ g x) →
    (l.map f).sum ≤ (l.map g).sum
  | [], _ => by simp
  | x :: xs, h => by
      have hx := h x (by simp)
      have ih := sum_le_sum_map xs (fun y hy => h y (by simp [hy]))
      simp only [List.map_cons, List.sum_cons]
      omega

theorem sum_ge_len : ∀ (l : List Nat), (∀ x ∈ l, 1 ≤ x) → l.length ≤ l.sum
  | [], _ => by simp
  | x :: xs, h => by
      have hx : 1 ≤ x := h x (by simp)
      have ih := sum_ge_len xs (fun y hy => h y (by simp [hy]))
      simp only [List.length_cons, List.sum_cons]
      omega

theorem sum_map_mul2 (f : Nat → Nat) : ∀ (l : List Nat), (l.map (fun k => 2 * f k)).sum = 2 * (l.map f).sum
  | [] => by simp
  | x :: xs => by simp only [List.map_cons, List.sum_cons, sum_map_mul2 f xs]; omega

theorem step (m : Nat) : 2 * S m + 2 ^ m ≤ S (m + 1) := by
  have hp : 2 ^ (m + 1) = 2 ^ m + 2 ^ m := by rw [Nat.pow_succ]; omega
  have split : List.range (2 ^ (m + 1)) = List.range (2 ^ m) ++ (List.range (2 ^ m)).map (fun k => 2 ^ m + k) := by
    rw [hp, List.range_add]
  unfold S
  rw [split, List.map_append, List.sum_append, List.map_map]
  -- first block: termwise 2·⌊2^m/(k+1)⌋ ≤ ⌊2^(m+1)/(k+1)⌋
  have h1 : 2 * ((List.range (2 ^ m)).map (fun k => 2 ^ m / (k + 1))).sum ≤
      ((List.range (2 ^ m)).map (fun k => 2 ^ (m + 1) / (k + 1))).sum := by
    rw [← sum_map_mul2]
    apply sum_le_sum_map
    intro k _
    have : 2 ^ (m + 1) = 2 * 2 ^ m := by rw [Nat.pow_succ]; omega
    rw [this]
    exact Nat.mul_div_le_mul_div_assoc 2 (2 ^ m) (k + 1)
  -- second block: 2^m terms, each ≥ 1
  have h2 : 2 ^ m ≤ ((List.range (2 ^ m)).map ((fun k => 2 ^ (m + 1) / (k + 1)) ∘ (fun k => 2 ^ m + k))).sum := by
    have hl := sum_ge_len ((List.range (2 ^ m)).map ((fun k => 2 ^ (m + 1) / (k + 1)) ∘ (fun k => 2 ^ m + k))) (by
      intro x hx
      simp only [List.mem_map, List.mem_range, Function.comp] at hx
      obtain ⟨k, hk, rfl⟩ := hx
      apply (Nat.le_div_iff_mul_le (by omega)).mpr
      omega)
    simpa using hl
  omega

theorem bound : ∀ m, (m + 2) * 2 ^ m ≤ 2 * S m
  | 0 => by decide
  | m + 1 => by
      have ih := bound m
      have st := step m
      have hp : 2 ^ (m + 1) = 2 * 2 ^ m := by rw [Nat.pow_succ]; omega
      rw [hp]
      have e1 : (m + 1 + 2) * (2 * 2 ^ m) = (m + 2) * (2 * 2 ^ m) + 2 * 2 ^ m := by
        rw [show m + 1 + 2 = (m + 2) + 1 by omega, Nat.succ_mul]
      have e2 : (m + 2) * (2 * 2 ^ m) = 2 * ((m + 2) * 2 ^ m) := Nat.mul_left_comm _ _ _
      rw [e1, e2]
      generalize (m + 2) * 2 ^ m = A at *
      generalize 2 ^ m = x at *
      omega

theorem brief_form (m : Nat) : (m + 2) * 2 ^ (m - 1) ≤ 2 * S m := by
  have h := bound m
  have : 2 ^ (m - 1) ≤ 2 ^ m := Nat.pow_le_pow_right (by omega) (by omega)
  have : (m + 2) * 2 ^ (m - 1) ≤ (m + 2) * 2 ^ m := Nat.mul_le_mul_left _ this
  omega

-- KNOWN-BAD: (m + 3) in place of (m + 2); false at m = 0 (3 > 2); must fail
theorem kb_too_strong : ∀ m, (m + 3) * 2 ^ m ≤ 2 * S m := by
  intro m
  have := bound m
  omega

end Harmonic2
