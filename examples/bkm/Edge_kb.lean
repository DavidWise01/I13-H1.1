/-
bkm v0+6 · why multiplying by (1 − r²) removes the edge kink, in discrete form (Lean 4 core, `grind`).
On an integer grid with the edge at N and step h, take f(x) = g(x)·(N² − x²). If g(N) = 0:
  f(N) − f(N − h) = −g(N − h) · h · (2N − h).
So the difference quotient (f(N) − f(N−h)) / h = −g(N−h)·(2N − h) carries the factor g(N−h), which tends to g(N) = 0
as h shrinks (g continuous). The unsmoothed difference g(N) − g(N−h) = −g(N−h) has no factor h, so its quotient
−g(N−h)/h keeps the slope g′(N) ≠ 0: the kink. Exact integer identities; the limit is the stated step, not formalised.
-/
namespace Edge

theorem smoothed_diff (gN gm N h : Int) (h0 : gN = 0) :
    gN * (N * N - N * N) - gm * (N * N - (N - h) * (N - h)) = -(gm * h * (2 * N - h)) := by
  subst h0; grind

theorem unsmoothed_diff (gN gm : Int) (h0 : gN = 0) : gN - gm = -gm := by
  subst h0; grind

-- KNOWN-BAD: claims the unsmoothed edge difference also carries a factor h; must fail
theorem kb_unsmoothed_has_h : ∀ (gm h : Int), (0 : Int) - gm = -(gm * h) := by
  intro gm h; grind

end Edge
