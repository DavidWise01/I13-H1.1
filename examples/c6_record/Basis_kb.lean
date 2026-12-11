-- known-bad: claim a hash-type NOT_ESTABLISHED claim, combined with a public report, carries public-report strength; must fail
namespace C6BasisKB
inductive Basis | publicReport | allegation | denial | notEstablished
  deriving DecidableEq
def strength : Basis → Nat
  | .publicReport => 2 | .allegation => 1 | .denial => 1 | .notEstablished => 0
def comb (a b : Basis) : Nat := min (strength a) (strength b)
theorem upgrade : comb .notEstablished .publicReport = strength .publicReport := by decide
end C6BasisKB
