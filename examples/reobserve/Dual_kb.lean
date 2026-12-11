/-
reobserve v0+4 · the dual seal's verdict (Lean 4 core). A file passes only if its old weighted sum AND its polynomial
hash both equal the stored values. Proved: the verdict accepts exactly when both match, so a mismatch in either is refused.
Instance (values from sd_check.out): the planted copy of S322 keeps the old sum 21696425 but its polynomial value is
634578944, not the stored 851055887, so the verdict is a refusal. And the plant's edit (+7 at weight 12, -1 at weight 84)
is invisible to the weighted sum alone.
-/
namespace Dual

def verdict (c c0 h h0 : Nat) : Bool := c == c0 && h == h0

theorem accept_iff (c c0 h h0 : Nat) : verdict c c0 h h0 = true ↔ c = c0 ∧ h = h0 := by
  simp [verdict]

theorem refuse_either (c c0 h h0 : Nat) (hne : c ≠ c0 ∨ h ≠ h0) : verdict c c0 h h0 = false := by
  cases hv : verdict c c0 h h0
  · rfl
  · exact absurd ((accept_iff c c0 h h0).mp hv) (by omega)

theorem plant_edit_cancels : (12 : Int) * 7 + 84 * (-1) = 0 := by decide

theorem plant_refused : verdict 21696425 21696425 634578944 851055887 = false := by decide

theorem old_sum_alone_passes_plant : (21696425 == 21696425) = true := by decide

-- KNOWN-BAD: an either-matches seal claimed to refuse the plant; must fail
def either (c c0 h h0 : Nat) : Bool := c == c0 || h == h0
theorem kb_either_refuses : either 21696425 21696425 634578944 851055887 = false := by decide

end Dual
