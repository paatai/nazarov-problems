# AUDIT — saw-maximal-paths (P121-Q1 / N210)

## Claims under audit (constructor A, written 2026-12-06 18:52 PT; `constructor_A.md`; never audited before 2026-12-08)
S1–S3 (M_n ≥ μn; every maximal SAW has ≥ κ_0 n turns, failure ≤ e^{−κ_0 n}); S4 (k bifurcations ⇒ |Π_max| ≥ 2^{⌈k/(2d+1)⌉}); S5–S7 (multi-valued map
principle; SAW-local maps with K options; counting bound); S8 ((Sat) ⇒ near-saturated case); S9–S11 (comparison identity, neutralising surgery, end
reservoir); S12 (combs), E1, E2 (explicit non-locality examples), S13 (tree no-go); S14 (d = 2, ν({max Θ}) ≥ 0.99: P(M_n ≤ n+1−m) ≤ 40^{−(m−1)} and
Q1 ⟺ (Sat)); S15 (conditional assembly (Sat) + (ML-A) + (ML-B) ⇒ Q1); §5.2 ((Sat) when (2d−1)q < 1 or q < p_c).

## Launched (2026-12-08 04:10 PT)
- Hostile audit (all claims + literature): bc-35020d9b… → `audit_hostile.md`.
- Blind reconstruction A, level 1 (A1 = S1–S3, A2 = S4, A3 = S5–S7, A4 = S8, A5 = S14; statements in the task message): bc-7ecd5acc… → `blind_reconstruction_A.md`.
- Blind reconstruction B, level 1 (B1 = S10, B2 = S11, B3 = S12, B4 = S13, B5 = E1/E2, B6 = S15): bc-82d4d21b… → `blind_reconstruction_B.md`.
- Constructor B on the missing lemma (ML-Sat): bc-c4196916… → `constructor_B.md`.

## Blind reconstruction A, level 1 (bc-7ecd5acc…, `blind_reconstruction_A.md`), finished 2026-12-08 04:30 PT — recorded by the coordinator
All five claims **VALID** with complete own proofs (numerical checks found no counterexample):
- A1 (S1–S3) VALID: staircase + Hoeffding even gives e^{−0.17Δ²n} (stronger than Δ²n/16).
- A2 (S4) VALID: conflict degree ≤ 2d (two path neighbours, ≤ 2d − 2 turns sharing y*); greedy colouring.
- A3 (S5–S7) VALID once three implicit conditions are stated: 𝒮(ω) ≠ ∅, ε > 0, K ≥ 1; the exponent 2d + 3 + log_2 K comes out exactly.
- A4 (S8) VALID for every d and every ν.
- A5 (S14) VALID: (a) even in the stronger form P(M_n ≤ n+1−m) ≤ 92^{−m} (m disjoint closed *-connected barriers around 0; the outer-boundary lemma is
  proved in the file); (b) follows from A4 and (a).
No constant or hypothesis had to be weakened. Status: blind A passed; hostile audit and blind B running.
