# AUDIT — factory-moments (P047-Q2 / N186)

## Claims under audit (constructor A, finished 2026-12-08 07:37 PT; `constructor_A.md`)
Uniform version (U_α) in HNP's model vs the Besov condition (B_α) Σ k^{2α−1}E_k(f) < ∞ (the openness block's suggested characterisation). Theorem A:
(B_α) ⇒ (U_α) with an explicit uniform tail (modest; in Taylor's convention it follows from his construction). Theorem B: for every α > 0 a sum of separated
bumps has (U_α) and E_k ≍ k^{−2α}, so (B_α) is not necessary. Proposition C (0 < α < 1): the cusp ½ + c|x−½|^{2α} has E_k ≍ k^{−2α} but is not in (U_α)
(via Lorentz's inequality). Corollary C1: (U_α) is not characterised by any monotone or ≍-invariant condition on (E_k(f)). Conjecture D (a local
characterisation) open; the cusp for α ≥ 1 open.

## Launched (2026-12-08 07:38 PT)
- Hostile audit (all claims + literature): bc-9d4779be… → `audit_hostile.md`.
- Blind reconstruction, level 1 (I1 = Thm A, I2 = Thm B, I3 = Prop. C, I4 = Cor. C1): bc-f48238bb… → `blind_reconstruction.md`.

## Hostile audit (bc-9d4779be…, `audit_hostile.md`), finished 2026-12-08 08:18 PT — recorded by the coordinator
**Overall VALID WITH FIXES** (eight minor, fully specified fixes; none changes a statement). VALID: the [BF] toolbox, Lemma 0.1, Proposition A0, Lemma A1,
**Theorem A**, **Theorem B (a), (b)**, **Proposition C (a)–(c)** (HNP Result 11 applied correctly; a short elementary replacement, checked by LP, needing the
tail bound only near ½, is given in the report), **Corollary C1**. VALID WITH FIXES: §1 reformulation (one-line monotonicity remark); Lemma B1 (one symbol
used for two families of constants); remarks on Theorems A and B (Theorem A's novelty statement and a missing citation); §6 (wording); §7 (the weight exponent
in (L_α) and Conjecture D fixed at 2q+2). Novelty: Theorem A follows routinely from Taylor's mixture construction (in his counting and in HNP's); Theorem B,
Proposition C(b)/(c) and Corollary C1 appear NEW (nothing on α-th moments found in works citing HNP or Nacu–Peres, arXiv, web).
Status: hostile passed.

## Blind reconstruction, level 1 (bc-f48238bb…, `blind_reconstruction.md`), finished 2026-12-08 08:24 PT — recorded by the coordinator
All four claims **VALID** with complete own proofs; no statement changed: I1 (Theorem A; via a new bound on Bernstein coefficients at degree n ≥ 4m² and
constant gaps at dyadic degrees), I2 (Theorem B; explicit sum of separated polynomial bumps of height ≍ w^{2α} at degree ≍ w^{−2}, "dilated-max" majorants,
inverse estimate E_k ≳ k^{−2α}), I3 (Proposition C; the obstruction h_n″ ≲ n^{1−α} at the cusp forces P_{1/2}(N > n) ≳ n^{−α}; two proofs of the key lemma, one via
Lorentz's inequality, one elementary), I4 (Corollary C1; even at k = 0).

## Coordinator's verdict (2026-12-08 08:24 PT)
**VERIFIED (hostile audit + blind reconstruction): Theorem A** ((B_α) ⇒ (U_α); routine from Taylor's construction), **Theorem B** (a sum of separated bumps is in
(U_α) with E_k ≍ k^{−2α}: (B_α) is not necessary), **Proposition C** (0 < α < 1: the cusp ½ + c|x−½|^{2α} has E_k ≍ k^{−2α} but is not in (U_α)), **Corollary C1**
((U_α) is not characterised by any monotone or ≍-invariant condition on (E_k(f))). Fixes: the eight minor fixes of the hostile audit. **N186 PARTIAL**: Conjecture D
(a local characterisation) and the cusp for α ≥ 1 open.

