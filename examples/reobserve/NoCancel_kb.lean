/-
reobserve v0+6 · no two-digit edit cancels under the polynomial hash at distances 1..60 (Lean 4 core, by `decide`).
H = Σ b_i·131^(n−1−i) mod p, p = 1000000007. Edits a (earlier) and b (later), k apart, cancel iff a·131^k + b ≡ 0 (mod p);
with either sign, iff (a·(131^k mod p)) mod p is b or p − b. Checked for every k in 1..60 and a, b in 1..9.
The record's pairs reach distance 2269; the I-13 sweep (ex_sweep.out) covers all of those. This file covers k ≤ 60 as asked.
-/
namespace NoCancel

def P : Nat := 1000000007
def pw (k : Nat) : Nat := 131 ^ k % P

def ok (k a b : Nat) : Bool :=
  (a * pw k % P != b) && (a * pw k % P != P - b)

theorem no_cancel_le_60 :
    ∀ k ∈ List.range 60, ∀ a ∈ List.range 9, ∀ b ∈ List.range 9, ok (k + 1) (a + 1) (b + 1) = true := by
  decide

theorem pw60 : pw 60 = 426376738 := by decide

-- KNOWN-BAD: claims some pair at distance 1..60 cancels; must fail
theorem kb_some_cancel : ∃ k ∈ List.range 60, ∃ a ∈ List.range 9, ∃ b ∈ List.range 9, ok (k + 1) (a + 1) (b + 1) = false := by
  decide

end NoCancel
