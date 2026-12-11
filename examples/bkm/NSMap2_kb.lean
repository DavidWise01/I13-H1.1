/-
bkm v0+16 · the map's counts after C14, written by script from pc_map.out (map_check's own output); no number typed by hand.
settled 11 + settled with a failure 1 + untouched 2 = rows 14.
-/
namespace NSMap2
def settled : Nat := 11
def settledFail : Nat := 1
def untouched : Nat := 2
def rows : Nat := 14
theorem counts_add : settled + settledFail + untouched = rows := by decide
theorem c14_added : rows = 13 + 1 := by decide
-- KNOWN-BAD: one row too many; must fail
theorem kb_off_by_one : settled + settledFail + untouched = rows + 1 := by decide
end NSMap2
