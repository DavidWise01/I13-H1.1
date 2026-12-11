/-
axiswin v0 · the axis value is linear in the swirl strength (Lean 4 core, `grind`/`decide`).
1. g(0) = 3/4 for every K: with D = K/(3·j₁(K)) − 1 and C·D = (3/4)·K² (the definition of C), g(0) = (C/K²)·D = 3/4.
   Integer-scaled, division-free form: if 4·C·D = 3·K·K then 4·(C·D) = 3·(K·K), so (C·D)/(K·K) is 3/4.
2. ω_z on the axis = 2·K·g(0)/RA with g(0) = 3/4 and RA = 3/5; scaled by 2·4·3 to clear denominators: 2·axis(K) = 5·K.
-/
namespace AxisLinear

theorem g0_identity (C D K : Int) (h : 4 * C * D = 3 * K * K) : 4 * (C * D) = 3 * (K * K) := by grind

-- axis(K) = 2·K·(3/4)/(3/5) = (5/2)·K. Cleared of fractions: (2·K·3·5)·2 = 5·K·(4·3)
theorem axis_linear (K : Int) : (2 * K * 3 * 5) * 2 = 5 * K * (4 * 3) := by grind

-- the four values tested: 2·axis = 5K gives 15, 20, 25, 30 for K = 3..6 (axis 7.5, 10, 12.5, 15)
theorem axis_values : (List.map (fun K => 5 * K) [3, 4, 5, 6]) = [15, 20, 25, 30] := by decide

-- KNOWN-BAD: claims 2·axis = 6K (axis = 3K); must fail
theorem kb_six : ∀ (K : Int), (2 * K * 3 * 5) * 2 = 6 * K * (4 * 3) := by
  intro K; grind

end AxisLinear
