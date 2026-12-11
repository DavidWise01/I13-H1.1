/- ns_map v0+2 · the map's counts add up. Written by closeout2.py from z6.out (map_check's output); not typed by hand. -/
namespace NSMap
def rows : Nat := 13
def items : Nat := 11
def settled : Nat := 10
def settledFail : Nat := 1
def untouched : Nat := 2
theorem counts_add_up : settled + settledFail + untouched = rows := by decide
theorem untouched_eq : untouched = rows - 11 := by decide
theorem word_flags : rows - items = 2 := by decide
theorem untouched_are_flag_or_page : untouched ≤ rows - items + 1 := by decide
end NSMap
