# AUDIT — trig-variance (N094, trigonometric ensembles on 𝕋^m)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 02:07 PT)
`constructor_A.md` (md5 faf2ef8b…, 823 lines, final save 02:04 PT) and `code_A/`, by bc-644584fa (sixth-pass follow-up of
N094). STATUS: PROVED.

**Claims** (m ≥ 2, every L ≥ 1; C_m finite, not effective):
- Theorem A: Var N(f_L) ≤ C_m L^m (1 + L^m ‖K_L‖_1), for the cube and the ball cutoffs.
- Theorem 1 (the NS16 ensemble, cube cutoff): Var N(f_L) ≤ C_m L^m (1 + log L)^m.
- Theorem 2 (ball cutoff): Var N(f_L) ≤ C_m L^{(3m−1)/2}.
- Remark 10.1 (any hyperoctahedrally invariant convex cutoff, L^{3m/2}): not audited separately.
- Proposition 11.1: NS16 Theorem 3 alone gives o(L^{2m}) for the cube, with no rate.

**Route:**
- *Transplanted* from the verified Kostlan proof (`targets/kostlan-variance/`): the discriminant structure, the jump
  (now at most 1, with one Morse ball), the BV and pivotal identity, the two-point Kac–Rice formula, and the time integral.
- *New:*
  - full two-point rank for L ≥ 2 (an order-4 recurrence);
  - two-point non-degeneracy uniform in L: near the diagonal by a fourth-moment variance, in the middle range by the limit
    field and compactness, in the far range by a summation-by-parts bound |∂^α k_L(w)| ≤ C/|w|_∞ for |α| ≤ 2;
  - the kernel L¹ norms (Dirichlet kernels; for the ball, Yudin's argument with Bessel decay).

**Novelty:** new as far as the constructor can tell. BMM25 Theorem 4 needs decaying correlations and concerns one field.

**Numerics (m = 2):** Var N/L² is in [0.13, 0.16] for the cube and in [0.092, 0.100] for the ball (L = 4…64), so the truth is
likely of order L^m for both.

**Checks launched (2026-12-21 02:07 PT):**
- hostile audit A (bc-102882b0), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-88530cfb), from `blind_statements_A.md` (claims T1–T5), writing `blind_reconstruction_A.md` and
  `code_blind_A/`.
