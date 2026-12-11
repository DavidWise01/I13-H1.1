/-
precision v0 · the largest modulus whose residues square exactly in a double (Lean 4 core).
I-13 numbers are IEEE doubles: every integer up to 2^53 = 9007199254740992 is exact. A residue r of a modulus m has r < m.
Proved: if m ≤ 94906266 then r * r < 2^53 for every r < m. And the bound is tight: 94906266 is itself a residue of
m = 94906267, and its square passes 2^53.
-/
namespace Ceiling

theorem square_below (m r : Nat) (hm : m ≤ 94906266) (hr : r < m) : r * r < 2 ^ 53 := by
  have h1 : r ≤ 94906265 := by omega
  have h2 : r * r ≤ 94906265 * 94906265 := Nat.mul_le_mul h1 h1
  have h3 : 94906265 * 94906265 < 2 ^ 53 := by decide
  omega

theorem tight : 94906266 * 94906266 ≥ 2 ^ 53 := by decide

-- the modulus every flagged program used
theorem p_too_big : ¬ (1000000006 * 1000000006 < 2 ^ 53) := by decide

-- seal_dual's split multiply: a residue times a 15-bit half stays far below the ceiling
theorem split_safe (a b1 : Nat) (ha : a < 1000000007) (hb : b1 < 32768) : a * b1 < 2 ^ 53 := by
  have h2 : a * b1 ≤ 1000000006 * 32767 := Nat.mul_le_mul (by omega) (by omega)
  have h3 : 1000000006 * 32767 < 2 ^ 53 := by decide
  omega

-- KNOWN-BAD: m = 94906267 claimed safe; must fail
theorem kb_one_more (r : Nat) (hr : r < 94906267) : r * r < 2 ^ 53 := by
  have h1 : r ≤ 94906266 := by omega
  have h2 : r * r ≤ 94906266 * 94906266 := Nat.mul_le_mul h1 h1
  have h3 : 94906266 * 94906266 < 2 ^ 53 := by decide
  omega

end Ceiling
