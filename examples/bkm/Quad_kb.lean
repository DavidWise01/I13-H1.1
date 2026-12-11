/-
bkm v0+8 · the innermost-node stencil is exact for the quadratic part (Lean 4 core, `grind`).
Near the axis G ≈ a·s². The innermost grid node sits at s = h and its central difference reads G(2h) and G(0):
  (G(2h) − G(0)) / (2h) / h  with  G(s) = a·s²  equals  4a·h² / (2h²) = 2a, for every h ≠ 0.
Stated without division: G(2h) − G(0) = 2a · (2h · h). So the innermost reading's error comes only from the field's
departure from a·s² (g varying with r), not from the stencil's treatment of the quadratic part.
-/
namespace Quad

def G (a s : Int) : Int := a * s * s

theorem innermost_exact (a h : Int) : G a (2 * h) - G a 0 = 2 * a * (2 * h * h) := by
  unfold G; grind

-- and at any node s = n·h the quadratic part's central difference is exactly 2a·s·(2h): no error term at all
theorem any_node_exact (a h n : Int) : G a ((n + 1) * h) - G a ((n - 1) * h) = 2 * a * (n * h) * (2 * h) := by
  unfold G; grind

-- KNOWN-BAD: claims the quotient is a, not 2a; must fail
theorem kb_half : ∀ (a h : Int), G a (2 * h) - G a 0 = a * (2 * h * h) := by
  intro a h; unfold G; grind

end Quad
