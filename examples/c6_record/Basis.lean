/-
c6_record v0 · claims kept apart can't combine into more than their weakest (Lean 4 core, no Mathlib).
The record's four bases with an evidential strength: PUBLIC_REPORT 2, ATTRIBUTED_ALLEGATION 1, ATTRIBUTED_DENIAL 1, NOT_ESTABLISHED 0.
A conjunction of claims carries the minimum strength. Proved: the combination never exceeds either input, it is commutative,
NOT_ESTABLISHED absorbs everything, and an allegation plus a denial never adds up to a public report.
-/
namespace C6Basis

inductive Basis | publicReport | allegation | denial | notEstablished
  deriving DecidableEq, Repr

def strength : Basis → Nat
  | .publicReport => 2 | .allegation => 1 | .denial => 1 | .notEstablished => 0

def comb (a b : Basis) : Nat := min (strength a) (strength b)

theorem comb_le_left (a b : Basis) : comb a b ≤ strength a := by
  unfold comb; exact Nat.min_le_left _ _

theorem comb_le_right (a b : Basis) : comb a b ≤ strength b := by
  unfold comb; exact Nat.min_le_right _ _

theorem comb_comm (a b : Basis) : comb a b = comb b a := by
  unfold comb; exact Nat.min_comm _ _

theorem notEstablished_absorbs (b : Basis) : comb .notEstablished b = 0 := by
  cases b <;> decide

theorem two_sides_not_a_report : comb .allegation .denial < strength .publicReport := by decide

end C6Basis
