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
- Launched 2026-12-06 19:28 PT (bc-26967d91…, `blind_reconstruction.md`): T0 (= Lemma 1.1), T1 (= Theorem A), T2 (= Theorem B).
- Finished 21:13 PT: **all VALID (level 1)**; exact-arithmetic check `code_blind/chain_check.py`. T0 VALID (interior approximation, mean value theorem and
  a limit give (a), (c), (d); a negative semidefinite Hessian gives concavity on segments whose relative interior is interior). T1 VALID (split X into a
  point with u = 0, where B = 0, and a point Y on uv = L; harvest with (c), pay once with (d), land on a rescaled copy of X; B/u drops by
  (λ−1)ℓ[c − δ₁(λ+1)/(2λ)] > 0 per cycle, contradicting 0 ≤ B/u ≤ 1). T2 VALID via a stronger statement: alternating harvests with splits toward the
  origin exclude every δ₁ < 4c/K, without (b) (and ρ_K = 3K/(K+½)² < 4/K always) — the stronger bound is NOT hostile-checked. Disclosure in the file:
  after finishing, a search accidentally displayed a few NOTE §§4–6 table lines (no proof text); the reconstruction was complete before that.

## Verdict (21:15 PT)
- **VERIFIED (hostile + blind): Theorem A — for all δ, P, c > 0 and 0 ≤ δ₁ < 2c no function on Ω̂ satisfies (27), even in its weakest reading
  (0 ≤ B ≤ u; the A- and L-conditions in integrated form; concavity on segments in Ω̂); with fix A1 (interior chain) the same holds for every
  B ∈ C²(int Ω̂) satisfying (27) in int Ω̂. This covers the range δ₁ < c needed in the authors' proof of Theorem 6.1, so the Bellman function asked for
  in P087-Q3 does not exist — N022 SOLVED (answer no). Theorem B (thresholds K·uv: no B when δ₁ < 3Kc/(K+½)²) VERIFIED as well.**
- Hostile-only (need a blind check before use as results): Proposition C (the authors' scheme works with any threshold K ≥ 1; fix C1), Propositions D, E
  (fix D1); the blind reconstruction's stronger bound δ₁ < 4c/K is blind-only (needs a hostile check). Open: K > 1 + √3/2 in the range not covered,
  δ₁ ≥ 2c, the authors' Theorem 9.1 without hypothesis (31).
- Disclosure reviewed by the coordinator (21:16 PT): the verdicts and checks for T0–T2 were complete before the accidental display of NOTE table lines (no proof
  text); only Remark 2 (not a verified claim) was edited afterwards. The verdict stands.
