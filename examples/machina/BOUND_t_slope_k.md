# BOUND_t_slope_k: the slope_k thread's bound rows (2026-12-10). Evidence: I-13 runner outputs under ../slope_k/.
<!-- ROWS -->
SK1 | slope_k P5 known-bad stencil phi 1 psi 0: k (must be 1.5) | ../slope_k/sk_kb.out | KA | dg | 1.5 | LIT | slope_k v0
SK2 | slope_k P5 known-bad stencil phi 0 psi 1: k (must be 0.5) | ../slope_k/sk_kb.out | KB | dg | 0.5 | LIT | slope_k v0
SK3 | slope_k P1 max abs difference dt*madv vs the k reconstruction over active nodes at 8B, times 1e18 (forge-detectable form of 7.8e-18) | ../slope_k/sk_id_scaled.out | ID_E18 | dg | 7.80626 | LIT | slope_k v0
SK36 | slope_k P1 that difference is under 1e-12 (1 = yes) | ../slope_k/sk_id_scaled.out | ID_OK | dg | 1 | LIT | slope_k v0
SK4 | slope_k P3 min exact self-coefficient over active nodes at 2A (at or above the margin) | ../slope_k/sk_1.out | SC_2A | dg | 0.00547035 | LIT | slope_k v0
SK5 | slope_k P3 min exact self-coefficient over active nodes at 2B (at or above the margin) | ../slope_k/sk_1.out | SC_2B | dg | 0.00227936 | LIT | slope_k v0
SK6 | slope_k P3 min exact self-coefficient over active nodes at 3A (at or above the margin) | ../slope_k/sk_2.out | SC_3A | dg | 0.00247519 | LIT | slope_k v0
SK7 | slope_k P3 min exact self-coefficient over active nodes at 3B (at or above the margin) | ../slope_k/sk_2.out | SC_3B | dg | -0.000299581 | LIT | slope_k v0
SK8 | slope_k P3 min exact self-coefficient over active nodes at 4A (at or above the margin) | ../slope_k/sk_3.out | SC_4A | dg | -7.89205e-05 | LIT | slope_k v0
SK9 | slope_k P3 min exact self-coefficient over active nodes at 4B (at or above the margin) | ../slope_k/sk_3.out | SC_4B | dg | -0.00239873 | LIT | slope_k v0
SK10 | slope_k P3 min exact self-coefficient over active nodes at 5A (at or above the margin) | ../slope_k/sk_4.out | SC_5A | dg | -0.00216349 | LIT | slope_k v0
SK11 | slope_k P3 min exact self-coefficient over active nodes at 5B (at or above the margin) | ../slope_k/sk_4.out | SC_5B | dg | -0.00400729 | LIT | slope_k v0
SK12 | slope_k P3 min exact self-coefficient over active nodes at 6A (at or above the margin) | ../slope_k/sk_5.out | SC_6A | dg | -0.00376429 | LIT | slope_k v0
SK13 | slope_k P3 min exact self-coefficient over active nodes at 6B (at or above the margin) | ../slope_k/sk_5.out | SC_6B | dg | -0.00428965 | LIT | slope_k v0
SK14 | slope_k P3 min exact self-coefficient over active nodes at 7A (at or above the margin) | ../slope_k/sk_6.out | SC_7A | dg | -0.00405074 | LIT | slope_k v0
SK15 | slope_k P3 min exact self-coefficient over active nodes at 7B (at or above the margin) | ../slope_k/sk_6.out | SC_7B | dg | -0.00771149 | LIT | slope_k v0
SK16 | slope_k P3 min exact self-coefficient over active nodes at 8A (at or above the margin) | ../slope_k/sk_7.out | SC_8A | dg | -0.00746434 | LIT | slope_k v0
SK17 | slope_k P3 min exact self-coefficient over active nodes at 8B (at or above the margin) | ../slope_k/sk_7.out | SC_8B | dg | -0.0106291 | LIT | slope_k v0
SK18 | slope_k P3 active nodes with a negative self-coefficient at 2A | ../slope_k/sk_1.out | NSC_2A | dg | 0 | LIT | slope_k v0
SK19 | slope_k P3 active nodes with a negative self-coefficient at 2B | ../slope_k/sk_1.out | NSC_2B | dg | 0 | LIT | slope_k v0
SK20 | slope_k P3 active nodes with a negative self-coefficient at 3A | ../slope_k/sk_2.out | NSC_3A | dg | 0 | LIT | slope_k v0
SK21 | slope_k P3 active nodes with a negative self-coefficient at 3B | ../slope_k/sk_2.out | NSC_3B | dg | 1 | LIT | slope_k v0
SK22 | slope_k P3 active nodes with a negative self-coefficient at 4A | ../slope_k/sk_3.out | NSC_4A | dg | 1 | LIT | slope_k v0
SK23 | slope_k P3 active nodes with a negative self-coefficient at 4B | ../slope_k/sk_3.out | NSC_4B | dg | 1 | LIT | slope_k v0
SK24 | slope_k P3 active nodes with a negative self-coefficient at 5A | ../slope_k/sk_4.out | NSC_5A | dg | 1 | LIT | slope_k v0
SK25 | slope_k P3 active nodes with a negative self-coefficient at 5B | ../slope_k/sk_4.out | NSC_5B | dg | 1 | LIT | slope_k v0
SK26 | slope_k P3 active nodes with a negative self-coefficient at 6A | ../slope_k/sk_5.out | NSC_6A | dg | 1 | LIT | slope_k v0
SK27 | slope_k P3 active nodes with a negative self-coefficient at 6B | ../slope_k/sk_5.out | NSC_6B | dg | 1 | LIT | slope_k v0
SK28 | slope_k P3 active nodes with a negative self-coefficient at 7A | ../slope_k/sk_6.out | NSC_7A | dg | 1 | LIT | slope_k v0
SK29 | slope_k P3 active nodes with a negative self-coefficient at 7B | ../slope_k/sk_6.out | NSC_7B | dg | 1 | LIT | slope_k v0
SK30 | slope_k P3 active nodes with a negative self-coefficient at 8A | ../slope_k/sk_7.out | NSC_8A | dg | 1 | LIT | slope_k v0
SK31 | slope_k P3 active nodes with a negative self-coefficient at 8B | ../slope_k/sk_7.out | NSC_8B | dg | 1 | LIT | slope_k v0
SK32 | slope_k P2 axial k at the 3B min node (called 1.5: phi_z 1.0) | ../slope_k/sk_2.out | KZ_3B | dg | 1.5 | LIT | slope_k v0
SK33 | slope_k axial k at the 8B min node | ../slope_k/sk_7.out | KZ_8B | dg | 1.5 | LIT | slope_k v0
SK34 | slope_k P4 axial upwind difference over G at the 8B min node (called under 0.05) | ../slope_k/sk_7.out | FZ_8B | dg | 0.0108487 | LIT | slope_k v0
SK35 | slope_k P4 radial upwind difference over G at the 8B min node (axis ghost 0; call did not name an axis) | ../slope_k/sk_7.out | FS_8B | dg | 1 | AMBER | slope_k v0
<!-- /ROWS -->
