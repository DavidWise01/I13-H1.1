/-
toolfix v0+1 · why a 17-digit bound value can't be guarded (Lean 4 core).
The sweep forges a row by changing its last digit. For bkm's dropped BK6 value, 2.1553571428571425, changing that digit to
4 or 6 gives the same IEEE double: the forgery is invisible. Core Lean's kernel cannot evaluate Float (it's opaque to `decide`),
so these are checked by `native_decide`, which trusts the compiled evaluator (axiom Lean.ofReduceBool). Stamp AMBER for that.
-/
namespace Resolution

theorem same_double_up : (2.1553571428571425 : Float) == (2.1553571428571426 : Float) := by native_decide
theorem same_double_down : (2.1553571428571425 : Float) == (2.1553571428571424 : Float) := by native_decide
-- and a guardable value for contrast: changing its last digit changes the double
theorem guardable_moves : (7.616462763509568 : Float) != (7.616462763509569 : Float) := by native_decide

-- KNOWN-BAD: claims the forged value is a different double; must fail
theorem kb_forgery_visible : (2.1553571428571425 : Float) != (2.1553571428571426 : Float) := by native_decide

end Resolution
