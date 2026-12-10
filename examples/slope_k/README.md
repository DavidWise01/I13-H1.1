# slope_k: the exact positivity coefficient of the minmod update, node by node

## v0 · 2026-12-10 · pre-registration (derivation on paper first; before any run)

**Derivation.** `madv` uses the node's velocity on both faces. Take one axis with u > 0, Δ = G_i − G_{i−1}, and minmod slopes σ_i, σ_{i−1}:

- the advective term is dt·u·[(G_i + σ_i·H/2) − (G_{i−1} + σ_{i−1}·H/2)]/H = c·Δ·k, with c = |u|·dt/H;
- k = 1 + (φ − ψ)/2, where φ = σ_i·H/Δ and ψ = σ_{i−1}·H/Δ;
- minmod makes σ_i·H and σ_{i−1}·H the same sign as Δ and no larger in size, so φ, ψ ∈ [0, 1] and **k ∈ [½, 3/2]**;
- if Δ = 0, both slopes are 0 and the term vanishes (take k = 1);
- for u < 0 the mirror image: Δ = G_{i+1} − G_i, φ = σ_{i+1}·H/Δ, ψ = σ_i·H/Δ, k = 1 − (φ − ψ)/2.

So the stage update is G_new = G_i·(1 − c_s·k_s − c_z·k_z − V) + c_s·k_s·G_up,s + c_z·k_z·G_up,z + (viscous neighbour terms, ≥ 0). The **exact self-coefficient** is SC = 1 − c_s·k_s − c_z·k_z − V. The solver's margin is SC with k = 3/2 on both axes, the worst case.

**Two consequences, stated before measuring:**
1. SC ≥ margin always, with equality when both k = 3/2.
2. SC < 0 still does not force G_new < 0. G_new = G_i + Σ c·k·(G_up − G_i) + viscous terms, which is ≥ 0 whenever G_up is close to G_i. Flat swirl along the flow keeps G safe even with a negative self-coefficient.

**Calls.**
- P1 (the derivation, checked in I-13): at a stored stage (8B input), the advective update `dt·madv` equals −(c_s·k_s·Δ_s + c_z·k_z·Δ_z) with signs, recomputed from the slopes, at every active node, to within 1e-12.
- P2: at the 3B worst node, k_z = 1.5 (φ_z = 1.0, computed from the stored slope and difference). So SC there equals the full margin to rounding, about −0.0003, not +0.26.
- P3: min SC over active nodes at all 14 stages. SC ≥ margin at every stage; SC goes negative at the same stages as the margin, best guess, since the worst node has k_z = 1.5 at 3B.
- P4: at the node of min SC at 8B, the upwind difference relative to G, |Δ|/G_i, is small (< 0.05). That is the flat-upwind reason for no negatives.
- P5 (known-bad): a synthetic stencil with φ = 1, ψ = 0 gives k = 1.5 exactly; one with φ = 0, ψ = 1 gives k = 0.5 exactly.

**prior.py "slope-aware":** 1 hit, driven's own closing table. Read before writing.

**Price:**
- P1 identity at one stage: about 1.2M;
- P3/P4 at 14 stages: about 1M each, about 14M, in 4 programs;
- P5: tiny.

Ledger `sk_ledger.json`; stop 18M.
