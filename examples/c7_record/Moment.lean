/-
c7_record v0 · the impulse moment is the only nontrivial z·sⁿ moment that viscosity cannot move (Lean 4 core, no Mathlib).
The 3-D axisymmetric viscous operator on η = ω_φ/s is ∂ss + (3/s)∂s + ∂zz. Its adjoint, weighted by s ds dz, sends z·sⁿ to
((n+1)·n − 3·n)·z·sⁿ⁻²: (s·f)_ss gives (n+1)n, the −3 ∂s term gives −3n, and ∂zz of z·sⁿ is 0.
Proved here: the coefficient equals n(n − 2), and it vanishes only at n = 0 and n = 2 (the impulse).
The calculus step (from the operator to the coefficient) is checked numerically in I-13 (cr_moment.i13), not in Lean.
-/
namespace C7Moment

def coef (n : Int) : Int := (n + 1) * n - 3 * n

theorem coef_eq (n : Int) : coef n = n * (n - 2) := by
  unfold coef
  rw [Int.add_mul, Int.one_mul, Int.mul_sub]
  omega

theorem coef_zero_iff (n : Nat) : coef n = 0 ↔ n = 0 ∨ n = 2 := by
  rw [coef_eq]
  constructor
  · intro h
    rcases Int.mul_eq_zero.mp h with h0 | h2
    · left; omega
    · right; omega
  · intro h
    rcases h with h | h <;> subst h <;> decide

theorem impulse_untouched : coef 2 = 0 := by decide

end C7Moment
