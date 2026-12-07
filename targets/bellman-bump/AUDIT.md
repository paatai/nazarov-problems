# AUDIT — target bellman-bump (P087-Q3; problem N022)

Claims (constructor_A.md, unaudited): **full answer NO.** Theorem A: for all δ, P, c > 0 and 0 ≤ δ₁ < 2c no function on Ω̂ satisfies the weak form (W)
of (27) ((a) 0 ≤ B ≤ u, (c), (d), (e) local concavity; (b) not used); Lemma 1.1: smooth (27) ⇒ (W) on the segments used, so no smooth or locally
concave B satisfies (27) in the range δ₁ < c needed for the authors' Theorem 6.1. Proof: midpoint concavity along an explicit dyadic chain with
charges on L = uv. Proposition C (the proof of Theorem 6.1 works with any threshold L ≥ K·uv); Theorem B (no B for threshold K when
δ₁ < 3Kc/(K+½)², i.e. all δ₁ < c for K ≤ 1 + √3/2); Propositions D (scaling reduction B = uF(uv, L, A)), E (no u-linear solutions).
Open: thresholds K > 1.866; the authors' Theorem 9.1 without hypothesis (31). Exact-arithmetic checks in `code_A/`.

## Hostile audit (+ literature)
- Launched 2026-12-06 19:28 PT (bc-510cda0c…, `audit_hostile.md`).
- Finished 20:01 PT (`audit_hostile.md`; scripts in `code_audit/`): **no fatal error. Theorem A answers P087-Q3 as posed** (no B for any δ, P, c > 0
  and δ₁ < 2c, covering the range δ₁ < c needed by the authors' scheme). VALID: Theorem A (in the weak form (W)), Theorem B, Proposition E.
  VALID WITH FIXES: the extension of Theorem A to smooth (27) (Lemma 1.1 wrongly says every segment used is interior — Fix A1: an interior θ-chain with
  D_j^θ = (2^j, s2^{−j}, 2^{j−j*}s, θ2^{j−j*}), θ ∈ (δ₁(1+2^{−m})/(2c), 1), checked exactly in `code_audit/audit_chain.py`; or Fix A1′: a continuity limit
  for the one boundary segment), Proposition C (Fix C1: the B₁ copied from the paper's §8 tends to −∞ as A → 0; use NRTV's form with N/(A+1)),
  Proposition D (Fix D1: the case F_s = 0 in the Hessian criterion).
- Novelty: NEW AS FAR AS WE CAN TELL (NRV was never published beyond arXiv; none of its 7 citing works treats (27)). The one-sided bump conjecture is
  open in refereed work (an unrefereed 2026 preprint claims it). Open: thresholds K > 1 + √3/2, Theorem 9.1 without (31), δ₁ ≥ 2c.

## Blind reconstruction (level 1)
- Launched 2026-12-06 19:28 PT (bc-26967d91…, `blind_reconstruction.md`): T0 (= Lemma 1.1), T1 (= Theorem A), T2 (= Theorem B). Pending.
