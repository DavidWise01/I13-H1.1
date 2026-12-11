/-
bkm v0 · the discrete reason a 1/(T − t) peak makes the integral diverge (Lean 4 core, by `decide`).
Harmonic sum H(2^m) = Σ_{k=1}^{2^m} 1/k ≥ 1 + m/2, written in integers: with L = lcm(1..2^m), every L/k is exact, and
2 · Σ L/k ≥ (2 + m) · L. Checked for m = 0..6 (up to 64 terms). This is a finite check, not the general induction.
-/
namespace Harmonic

set_option maxRecDepth 100000

def lcmTo : Nat → Nat
  | 0 => 1
  | n + 1 => Nat.lcm (lcmTo n) (n + 1)

def hs (N L : Nat) : Nat := (List.range N).foldl (fun acc k => acc + L / (k + 1)) 0

def holds (m : Nat) : Bool := 2 * hs (2 ^ m) (lcmTo (2 ^ m)) ≥ (2 + m) * lcmTo (2 ^ m)

theorem harmonic_le_6 : ∀ m ∈ List.range 7, holds m = true := by decide

-- every term is exact: L is divisible by each k up to 2^6
theorem exact_terms : ∀ k ∈ List.range 64, lcmTo 64 % (k + 1) = 0 := by decide

end Harmonic
