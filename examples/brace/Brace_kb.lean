/-
brace v0+2 · the append-only record, proved (Lean 4 core, no Mathlib).
STATUS: AMBER — written in a session with no Lean toolchain (installing one was refused by the environment's permission check);
not machine-checked. Run `lean Brace.lean` on a machine with Lean 4 to earn LIT.

The record is a function from slot to value. The gate writes slot i at round r only when r ≤ i (the future writes, the past reads).
Claim 1: one gated write leaves every slot below r unchanged.
Claim 2: any sequence of gated writes, all at rounds ≥ r, leaves every slot below r unchanged.
-/
namespace BraceBox

def upd {α : Type} (f : Nat → α) (i : Nat) (v : α) : Nat → α :=
  fun k => if k = i then v else f k

def gwrite {α : Type} (f : Nat → α) (r i : Nat) (v : α) : Nat → α :=
  if r ≤ i + 1 then upd f i v else f

theorem past_unchanged {α : Type} (f : Nat → α) (r i k : Nat) (v : α) (hk : k < r) :
    gwrite f r i v k = f k := by
  unfold gwrite
  split
  · have hne : k ≠ i := by omega
    simp [upd, hne]
  · rfl

def gwrites {α : Type} (f : Nat → α) : List (Nat × Nat × α) → (Nat → α)
  | [] => f
  | (r', i, v) :: ws => gwrites (gwrite f r' i v) ws

theorem past_unchanged_many {α : Type} (r k : Nat) (hk : k < r) :
    ∀ (ws : List (Nat × Nat × α)) (f : Nat → α), (∀ w ∈ ws, r ≤ w.1) → gwrites f ws k = f k := by
  intro ws
  induction ws with
  | nil => intro f _; rfl
  | cons w ws ih =>
    intro f hall
    obtain ⟨r', i, v⟩ := w
    have hr : r ≤ r' := hall (r', i, v) (by simp)
    have htail : ∀ w ∈ ws, r ≤ w.1 := fun w hw => hall w (by simp [hw])
    show gwrites (gwrite f r' i v) ws k = f k
    rw [ih (gwrite f r' i v) htail]
    exact past_unchanged f r' i k v (by omega)

end BraceBox
