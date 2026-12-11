/-
reobserve v0+2 · why the seal checksum is blind to a matched pair of edits (Lean 4 core).
The checksum is a weighted sum C = Σ w_k · x_k (weights w_k = k+1; the mod p never fires on these sizes).
General: an edit vector d with Σ w_k · d_k = 0 leaves the sum unchanged, whatever the text.
Instance: the pair the I-13 search found, +4 at weight 20 and -1 at weight 80, has weighted sum 0.
Contrast: under the polynomial hash the same pair is 4·131^60 - 1 (distance 60), which is not 0 mod p = 1,000,000,007.
-/
namespace Collide

def wsum : List Int → List Int → Int
  | w :: ws, x :: xs => w * x + wsum ws xs
  | _, _ => 0

def addv : List Int → List Int → List Int
  | x :: xs, d :: ds => (x + d) :: addv xs ds
  | xs, [] => xs
  | [], _ => []

theorem wsum_add : ∀ (ws xs ds : List Int), xs.length = ds.length →
    wsum ws (addv xs ds) = wsum ws xs + wsum ws ds
  | [], _, _, _ => by simp [wsum]
  | _ :: _, [], [], _ => by simp [wsum, addv]
  | _ :: _, [], _ :: _, h => by simp at h
  | _ :: _, _ :: _, [], h => by simp at h
  | w :: ws, x :: xs, d :: ds, h => by
      simp only [List.length_cons, Nat.add_right_cancel_iff] at h
      simp only [addv, wsum, wsum_add ws xs ds h, Int.mul_add]
      omega

theorem blind (ws xs ds : List Int) (hl : xs.length = ds.length) (h0 : wsum ws ds = 0) :
    wsum ws (addv xs ds) = wsum ws xs := by
  rw [wsum_add ws xs ds hl, h0, Int.add_zero]

-- the found pair, as an edit on the two weights it touches
theorem found_pair_cancels : wsum [20, 80] [4, -1] = 0 := by decide

-- and the same pair under the polynomial hash: 4·131^60 + (p - 1) is not divisible by p
theorem poly_sees_it : (4 * 131 ^ 60 + (1000000007 - 1)) % 1000000007 ≠ 0 := by decide

-- KNOWN-BAD: claims the found pair moves the checksum; must fail
theorem kb_pair_moves : wsum [20, 80] [4, -1] ≠ 0 := by decide

end Collide
