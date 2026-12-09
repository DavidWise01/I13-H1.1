# BOUND_t_casimir: the casimir thread's bound rows (2026-12-09). Evidence: casimir v1 runner outputs (v0 not bound: its runs kept no .out).
<!-- ROWS -->
CS1 | casimir v1: inviscid ghost-row leak of circulation over the lone-ring run t = 0..0.8 (Simpson, Gamma = sum s eta units) | ../casimir/combine.out | IL | dg | -0.0766 | LIT | casimir v1
CS2 | casimir v1: leak / circulation thread's unexplained residual (measured - axis - wall) | ../casimir/combine.out | W2_RATIO | dg | 0.98 | LIT | casimir v1
CS3 | casimir v1: budget closure with the leak included (fraction of the loss) | ../casimir/combine.out | CLOSE_WITH_L | dg | 0.00002 | LIT | casimir v1
CS4 | casimir v1: known-bad KB2, closure with the leak dropped (fraction of the loss) | ../casimir/combine.out | CLOSE_WITHOUT_L | dg | 0.0034 | LIT | casimir v1
CS5 | casimir v1: leak share of the circulation loss | ../casimir/combine.out | LEAK_SHARE | dg | 0.0034 | LIT | casimir v1
CS6 | casimir v1: viscous axis share of the loss stands after the leak is moved out | ../casimir/combine.out | AXIS_SHARE_VISC | dg | 0.995 | LIT | casimir v1
CS7 | casimir v1: known-bad, viscous axis term at 2 nu over nu (leak has no nu: unchanged by construction) | ../casimir/combine.out | KB_VISC_RATIO | dg | 2 | LIT | casimir v1
CS8 | casimir v1: interior leak - ghost-row sum at snapshot 10 | ../casimir/leak_10.out | L_CLOSE | dg | 0.0000000000000 | LIT | casimir v1
<!-- /ROWS -->
