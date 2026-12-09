# Calls for well 57 (2026-12-09), committed before any run
Baselines (w57/baselines.txt, from tripcompare.py and the well 56 logs):
    == 300M best on the 8 starts vs 200M on the old 4 (well 56)
    start                                        from    A    B  A-B
    rchive/ring/plateau267/w52/s269c_a_warm.json  267  268  268   +0
    rchive/ring/plateau268/w52/e268a_a_warm.json  268  268  267   +1
    archive/ring/plateau268/w52/f268e_warm.json   268  267  267   +0
    rchive/ring/plateau269/p269_w52_s269c_b.json  269  269  269   +0
    pairs 4: A better 1, equal 3, B better 0; mean A-B +0.250; one-sided sign test (ties dropped) p = 0.5000
    == far-side 270 trips at 900M warm
    TRIP-LOG: warmed from w56/a270a/cool.json (score 269)
    TRIP-LOG: end w56/a270a/warm.json family 269:NEW(nearest 64)
    TRIP-LOG: warmed from w56/a270c/cool.json (score 269)
    TRIP-LOG: end w56/a270c/warm.json family 269:NEW(nearest 69)
    TRIP-LOG: warmed from w56/a270d/cool.json (score 268)
    TRIP-LOG: end w56/a270d/warm.json family 269:NEW(nearest 72)
- (1) Four long trips (200M hot, best snapshot) from the new 269 families (269-F x2, 269-G x2): any beats 270, ~10%; any reaches 270, ~30%; mean end at least 268.5, ~55%.
- (2) 200M vs 300M, paired over all 8 starts (4 new here + well 56's 4): 200M better in more pairs than it is worse, ~45%; the sign test p < 0.05 either way, ~10% (no real difference expected).
- (3) Far-side 270 trips, warm 1.8B instead of 900M, same cool files and warm seed: at least one ends higher than its 900M warm (269, 269, 269), ~50%; any reaches 270, ~35%.
- (4) Not a call: tripcompare.py v0 built and tested before this file (reproduces well 56's 5-3-0, p = 0.0312; an arm against itself gives 0-2-0, p = 1).
