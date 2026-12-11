-- known-bad: claim the n = 3 moment is also untouched by viscosity; must fail
namespace C7MomentKB
def coef (n : Int) : Int := (n + 1) * n - 3 * n
theorem n3_untouched : coef 3 = 0 := by decide
end C7MomentKB
