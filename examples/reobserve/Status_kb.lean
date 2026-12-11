/-
reobserve v0 · the drift classifier, proved (Lean 4 core). Inputs: fetched today (Bool); blob comparison and I-13 hash
comparison, each `none` when there is no baseline, else `some equal?`. The classifier is the one the I-13 program runs.
Proved for every input: GONE exactly when not fetched; CHANGED exactly when fetched and some available fingerprint differs;
SAME exactly when fetched, none differs and at least one matches; NEW exactly when fetched and there is nothing to compare.
-/
-- KNOWN-BAD: the GONE branch is dropped; gone_iff must fail
namespace Reobserve

inductive Status | gone | changed | same | new
  deriving DecidableEq, Repr

def cls (f : Bool) (be he : Option Bool) : Status :=
  if be = some false ∨ he = some false then .changed
  else if be = some true ∨ he = some true then .same
  else .new

def allInputs : List (Bool × Option Bool × Option Bool) :=
  [false, true].flatMap fun f => [none, some false, some true].flatMap fun be =>
    [none, some false, some true].map fun he => (f, be, he)

theorem gone_iff : ∀ x ∈ allInputs, (cls x.1 x.2.1 x.2.2 = .gone ↔ x.1 = false) := by decide
theorem changed_iff : ∀ x ∈ allInputs,
    (cls x.1 x.2.1 x.2.2 = .changed ↔ (x.1 = true ∧ (x.2.1 = some false ∨ x.2.2 = some false))) := by decide
theorem same_iff : ∀ x ∈ allInputs,
    (cls x.1 x.2.1 x.2.2 = .same ↔ (x.1 = true ∧ x.2.1 ≠ some false ∧ x.2.2 ≠ some false ∧
      (x.2.1 = some true ∨ x.2.2 = some true))) := by decide
theorem new_iff : ∀ x ∈ allInputs, (cls x.1 x.2.1 x.2.2 = .new ↔ (x.1 = true ∧ x.2.1 = none ∧ x.2.2 = none)) := by decide
theorem covers : allInputs.length = 18 := by decide

end Reobserve
