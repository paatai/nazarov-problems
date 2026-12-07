# AUDIT — target bellman-bump (P087-Q3; problem N022)

Claims (constructor_A.md, unaudited): **full answer NO.** Theorem A: for all δ, P, c > 0 and 0 ≤ δ₁ < 2c no function on Ω̂ satisfies the weak form (W)
of (27) ((a) 0 ≤ B ≤ u, (c), (d), (e) local concavity; (b) not used); Lemma 1.1: smooth (27) ⇒ (W) on the segments used, so no smooth or locally
concave B satisfies (27) in the range δ₁ < c needed for the authors' Theorem 6.1. Proof: midpoint concavity along an explicit dyadic chain with
charges on L = uv. Proposition C (the proof of Theorem 6.1 works with any threshold L ≥ K·uv); Theorem B (no B for threshold K when
δ₁ < 3Kc/(K+½)², i.e. all δ₁ < c for K ≤ 1 + √3/2); Propositions D (scaling reduction B = uF(uv, L, A)), E (no u-linear solutions).
Open: thresholds K > 1.866; the authors' Theorem 9.1 without hypothesis (31). Exact-arithmetic checks in `code_A/`.

## Hostile audit (+ literature)
- Launched 2026-12-06 19:28 PT (bc-510cda0c…, `audit_hostile.md`). Pending.

## Blind reconstruction (level 1)
- Launched 2026-12-06 19:28 PT (bc-26967d91…, `blind_reconstruction.md`): T0 (= Lemma 1.1), T1 (= Theorem A), T2 (= Theorem B). Pending.
