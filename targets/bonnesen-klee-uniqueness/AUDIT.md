# AUDIT — bonnesen-klee-uniqueness (N109)

## First pass (constructor A; `constructor_A.md`, md5 b3f864829468b610f596976f19561105, commit b5c9fe2c)
Claims (d = 3 unless stated; tools verified in the companion target bonnesen-constant-sections, N110): Lemma 1.1 (parity), **Lemma 2.1**
(closed form of β_{k,l} for odd k, l; nonzero iff k, l ≥ 3, sign (−1)^{(k+l−2)/2}); the binary-form (Majorana) model of ⊕H_L with the Cartan
product (classical); **Theorem A** (odd spherical polynomials with V_φ ≡ V_ψ satisfy ψ = ±φ mod H₁); **Theorem B** (bodies with h − 1 ∈ 𝒫_L,
L²-close to the ball, equal M and P ⟹ K₂ = ±K₁ + x); **Corollary C** (analytic families in 𝒫_L keep one sign); Theorem D (formal uniqueness for
smooth families, conditional on Lemmas R and U); **Proposition 6.1** (a mirror of K₁ forces M_{K₂}(u₀) = P_{K₂}(u₀)); **Theorem 6.2** (a partner of a
body of revolution is one in d ≥ 4; in d = 3 up to an odd horizontal decoration, with constant-width top and bottom faces); Remark 6.3;
Proposition 6.4 (zonal K₁ at second order); Proposition 6.5; Lemma U (open); numerics (near zero divisors of B up to degree 17).
- Hostile audit A (bc-c27d94f3…, `audit_hostile_A.md`, md5 af8b594c3cdf211e1076a7d40481d3ce), finished 07:02 PT: **no fatal error.** VALID: Lemmas
  1.1, 2.1, Theorem A with the binary-form model, Theorem B with Corollary C, Proposition 6.1, Theorem 6.2, Remark 6.3, Proposition 6.5; Theorem
  D correctly labelled conditional on Lemmas R and U; §7 numerics reproduced independently. **Serious:** Proposition 6.4(b) (ledger B11) is
  unproved as stated ("analytic near the equator" only makes A or B′ constant near 0, the open flat case); fix: require analyticity away from
  the poles. Seven minor issues (including the smoothness class of Lemma U in Theorem D and an overstated inference in §7.1). Novelty:
  Theorems A, B and 6.2 NEW AS FAR AS WE CAN TELL; the binary-form model is KNOWN.
- Blind reconstruction A, level 1 (bc-ca354736…, `blind_reconstruction_A.md`, md5 aaffa8815845177d6cf41e54849f337a), finished 07:06 PT, from
  `blind_statements_A.md`: R1 (β_{k,l}; checked exactly for odd k, l ≤ 61), R2 (Theorem A, via V_φ − V_ψ = B(φ−ψ, φ+ψ) and the absence of zero
  divisors of B on odd polynomials mod H₁, which handles all cross terms, H₁ and the sign at once), R3 (Theorem B; proves in addition that
  f ↦ M_{K_f} is C³ on 𝒫_L; evenness of the cubic remainder handles both signs; ε_L not explicit), R4 (one sign on the whole interval), R5
  (Theorem 6.2; additionally K₂|e^⊥ has constant width; the "iff" holds for any axis), R6 (Proposition 6.1, valid for all d ≥ 2) — all
  **proved** independently, no extra hypothesis.

## Coordinator's verdict (07:07 PT)
**VERIFIED (hostile audit + blind reconstruction), with the fixes of `audit_hostile_A.md`:** Lemma 2.1 (β_{k,l} ≠ 0 for odd k, l ≥ 3);
**Theorem A — second-order uniqueness: for odd spherical polynomials, V_φ ≡ V_ψ forces ψ = ±φ modulo H₁** (equivalently, the bilinear form B
has no zero divisors on odd spherical polynomials modulo H₁); **Theorem B — local uniqueness among bodies whose support function is a
spherical polynomial of bounded degree near the ball: equal M and P force K₂ = ±K₁ + x**; Corollary C (analytic families keep one sign);
**Theorem 6.2 — a body with the same M and P as a body of revolution is a body of revolution in every d ≥ 4, and in d = 3 up to an odd horizontal
decoration (constant-width faces; a strictly convex partner is a body of revolution)**; Proposition 6.1 (mirror consequence). NEW AS FAR AS WE CAN
TELL (Theorems A, B, 6.2). Not claimed: Proposition 6.4(b) as stated (unproved; hostile-only fix), Theorem D (conditional on Lemmas R and U).
Open: the uniqueness question itself; the smallest missing step is Lemma U (no zero divisors of B on smooth odd functions mod H₁).
**N109: PARTIAL (modest).** Paper: `paper/bonnesen-klee-uniqueness/`.
