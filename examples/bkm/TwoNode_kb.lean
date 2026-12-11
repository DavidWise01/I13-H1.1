/-
bkm v0+10 · the two-node axis estimate is exact for an even quartic (Lean 4 core, `grind`).
Near the axis G(s) = a·s² + b·s⁴ (+ higher even powers). With nodes at H and 2H:
  16·G(H) − G(2H) = 16aH² + 16bH⁴ − 4aH² − 16bH⁴ = 12·a·H²,
so (16·G(H) − G(2H)) / (6H²) = 2a = ω_z on the axis, with no b term: the s⁴ part cancels exactly. The one-node
2·G(H)/H² = 2a + 2bH² keeps it. That's why the two-node error falls about 16× per halving (measured 15.597) and the
one-node about 4× (measured 3.958).
-/
namespace TwoNode

def G (a b s : Int) : Int := a * s * s + b * s * s * s * s

theorem two_node_exact (a b H : Int) : 16 * G a b H - G a b (2 * H) = 12 * a * (H * H) := by
  unfold G; grind

theorem one_node_residual (a b H : Int) : G a b H = a * (H * H) + b * (H * H * H * H) := by
  unfold G; grind

-- KNOWN-BAD: the one-node reading claimed exact (no b term); must fail
theorem kb_one_node_exact : ∀ (a b H : Int), G a b H = a * (H * H) := by
  intro a b H; unfold G; grind

end TwoNode
