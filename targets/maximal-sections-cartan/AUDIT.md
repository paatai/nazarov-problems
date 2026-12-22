Curated by Paata Ivanisvili

# AUDIT — target `maximal-sections-cartan` (N110; 22 December 2026, PT)

**Status: VERIFIED (hostile audit and blind reconstruction). N110 stays partial; its question stays open.**

## 1. Object

M_K(u): volume of the largest section of K orthogonal to u; P_K(u): volume of the projection on u^⊥; A_K(u): volume of the section through 0. The class: convex bodies in ℝ^{3m+2}, m = 1, 2, 4, 8, invariant under SO(3), SU(3), Sp(3), F_4 on traceless Hermitian 3×3 matrices over ℝ, ℂ, ℍ, 𝕆.

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 832951492ca7398cd0c36d4324e37073 (12:03; frozen) | Theorems 1–3, Corollary 4 |
| `constructor_A2.md` | 0e0177aacc8d85c78c97429bca66650f (12:20; frozen) | Theorem 5, Corollary 6 |
| `constructor_A3.md` | 78b3e41c85d063d587dee40191745677 (12:30; frozen) | Theorems 11, 12, Corollary 13 |
| `audit_hostile_A.md`, `audit_hostile_A2.md`, `audit_hostile_A3.md` | 9d59f02c6bc3504e4b9729a6c42c626e, 817c4cd6d92a78fd046e0bd6512e11f2, c5904cfbeb389159e0764077c1ac94e2 | hostile audits; code in `code_audit_A/` |
| `blind_statements_A.md`, `_A2.md`, `_A3.md` | 96c0b527cb5c339f0e4314ed1badb75f, ba683a79ee53adc0f22bb9ada0f22db4, 0c7db219c94a624a4419413c11375af8 | statements only |
| `blind_reconstruction_A.md`, `_A2.md`, `_A3.md` | 0494054f888db09695773073e23edb1e, 021287b7666e9291b9541272bb5264f6, 83805b9fee15888b67a9509ebd0d8bbb | own complete proofs; code in `code_blind_A/` |

**Recorded statements** (sheet N110, Part B, items (v), (vi)):
1. *Second order.* An odd invariant function φ of class C^{1,1} with V_φ constant is 0. [Theorem 1]
2. *Exact relation.* ℓ_m(P_K−A_K) = 0 for every invariant convex body with C² boundary of positive curvature, and for every invariant convex body with P_K constant. [Theorem 2; Lemma 8 of the second report]
3. *Near the ball, without smoothness.* There is ε > 0 such that every invariant K with (1−ε)B ⊂ K ⊂ (1+ε)B and P_K, M_K constant is a ball. [Theorem 5; it contains Theorem 3]
4. *Cohomogeneity one.* Let Γ ⊂ O(d), d ≥ 3, be a closed group with an orbit of codimension ≤ 1 in the sphere. A Γ-invariant convex body with P_K, M_K constant is a ball, if d ∉ {5, 14, 26}, or if it is close to the ball. [Corollaries 4, 6, 13]
5. *ℝ⁸, all bodies.* Let K ⊂ ℝ⁸ be an SU(3)-invariant convex body. If P_K−M_K is constant in a neighbourhood of {u ∈ S⁷: det u = 0}, then K is a ball. More precisely, for every such K, at q = diag(1,0,−1)/√2 and with derivatives along u_ε = cos ε q + sin ε q′: (P_K−A_K)″ = 9(P_K−A_K), and (P_K−M_K)″ ≥ 5(P_K−M_K) ≥ 0, with P_K = M_K at q only for balls. [Theorems 11, 12. The form with P_K−M_K was found independently by the auditor (`audit_hostile_A3.md`, Section 5) and by the blind reader (`blind_reconstruction_A3.md`, end of Section 5).]

## 2. Checks

| Check | Time (PT) | Result |
|---|---|---|
| Hostile audit, first report | 12:03–12:33 | all claims VALID; F1 (a range of exponents stated too narrowly), F2–F4 (a number, wording, a reference) |
| Hostile audit, second report | 12:22–12:33 | all claims VALID; G1 (the estimate cited for the Radon transform is not quite the one that is used; proof supplied) |
| Hostile audit, third report | 12:33–12:41 | all claims VALID; no fix |
| Blind reconstruction, first report, level 1 | 12:03–12:54 | Claims 1–4 VALID, own complete proofs; Claim 3 in a stronger form (it is enough that P_K−M_K is constant; C²-closeness also for m = 2) |
| Blind reconstruction, second report, level 1 | 12:21–12:54 | Claims 1–4 VALID, own complete proofs |
| Blind reconstruction, third report, level 1 | 12:33–12:54 | Claims 1–3 VALID, own complete proof; only P_K−M_K need be constant; the constant 4 is best possible, equality only for balls |
| Third reading, when recording | 12:41–13:14 | the blind reports read completely; no gap |

The auditor and the recorder are the same reader; the blind reader worked independently of both.

**Comparison of the proofs.**
* *The relation ℓ_m(P_K−A_K) = 0.* Constructor: expansion in Gegenbauer polynomials and two applications of Saalschütz's summation formula. Blind reader: the Fourier transform of the indicator function of the indefinite matrices is a function of the determinant; so λ_max−λ_min is the cosine transform of a distribution on {det u = 0} (a finite part for m = 1). Common: the function λ_max−λ_min is linear on the chambers, a boundary point and its normal lie in the same chamber, and the divergence theorem.
* *Near the ball.* Both compare a mean value with −ℓ_m(M_K−A_K). The one-sided bound for the second derivative of the section function is proved in two ways: by the relation between the angles of position and normal (constructor), and by the gauge function, whose second derivative along the normal has a bounded integral because of convexity (blind reader).
* *Constants.* −ℓ_m(m_φ²) ≤ Θ_m∫V_φ with Θ_m = 0.71, 0.43, 0.46, 0.43, recomputed by the auditor in exact arithmetic; the blind reader has equivalent bounds from an own program.
* *ℝ⁸.* Both proofs use Harish-Chandra's formula and end with the same Cauchy–Schwarz inequality. The identity (P_K−A_K)″ = 9(P_K−A_K) is proved with the divergence theorem in ℝ⁸ (constructor), and by explicit integrals in the plane of diagonal matrices (blind reader; the auditor has a similar argument). The coefficients agree after the change of notation (recomputed).

**Numerical evidence** (no proof uses it): the relation for random invariant bodies and, in 9 or more digits, for bodies without smoothness; Lemma 9 for radii of curvature between 0.05 and 1.95 in ℝ⁵; the formulas of the third report against direct geometry in ℝ⁸, and exactly for hulls of one orbit.

## 3. Errata (the three reports are frozen; the corrections are listed here)

| Fix | Place | Correction |
|---|---|---|
| F1 | first report, Section 6, end | the formulas (1.1) for ℓ_1 hold on H^t_inv for t > 2 (not only for t > 5/2); Section 7(b) uses t = 5/2. The proof given there covers t > 2 |
| F2 | first report, after Lemma 6 (not used) | best constant for m = 1: 0.4770, not 0.475 |
| F3 | first report, Section 12 | the constant 0.71 is for d = 5 only; text on the sheet |
| F4 | first report, references | g ∈ {1,2,3,4,6} is in Part II of Münzner's paper |
| G1 | second report, Lemma 10 | Theorem II.5.1 of Natterer's book controls derivatives in the offset variable only. The estimate with derivatives in u follows from ∂_{u_j}A_f = −∂_tA_{x_jf} and interpolation (`audit_hostile_A2.md`, Section 5) |
| H1 | third report, Section 5, Remark 1, and Section 6 (not used) | the constant 4 is not attained by a convex body of the class other than a ball: for a circular arc with centre cq′, c ≠ 0, the normal at one of the walls is outside the closed chamber. The constant is best possible as a supremum (blind reader, Section 6; checked by the recorder) |

## 4. Known and new

* **Known:** isoparametric hypersurfaces with three principal curvatures (Cartan 1939), the possible numbers of principal curvatures (Münzner 1980/81), Harish-Chandra's formula; a ball if P_K = M_K; Aleksandrov's theorem; equality M_K = P_K at a mirror hyperplane (item (i) of the sheet).
* **New as far as we can tell** (searches of 22 December 2026 by the auditor and by the blind reader): all statements of Section 1. No text was found that treats P_K together with M_K or A_K for bodies with isoparametric symmetry. The Fourier transforms of homogeneous distributions on Euclidean Jordan algebras, on which the blind proof of the relation in 2 is based, are known (B. Blind, Bull. Soc. Math. France 125 (1997), 493–528).

## 5. What this gives for N110, and what remains

1. No convex body near the ball whose symmetry group has cohomogeneity at most one is a counterexample, and in ℝ⁸ this holds without closeness to a ball.
2. Open: invariant bodies far from the ball in dimensions 5, 14, 26. By the relation in 2 a counterexample there needs the quotient of −ℓ_m(M_K−A_K) and the mean value of P_K−M_K to be 1; in a random search over about 850 bodies it was at most 0.47, 0.42, 0.39, 0.37 for m = 1, 2, 4, 8 (evidence only). Open as before: the question itself in every dimension, also near the ball without symmetry; Lemma V.

## 6. Not recorded

* First report, Section 8: remarks on groups of higher cohomogeneity (not audited); Section 9: the differential equation for m = 2 (only its linear part was checked).
* Second report, Section 6, Remark 2 (numerical bounds for bodies of constant brightness in the class).
* Third report, Remarks 2 and 3 (comparison with bodies of revolution, other m).
* Two further reports in this folder, `constructor_A4.md` (ℝ¹⁴, Sp(3), 12:54) and `constructor_A5.md` (ℝ²⁶, F_4, 13:13): bodies far from the ball. Their checks were not complete at the time of this record.

Recorded 22 December 2026, 13:14 PT: sheet N110 (head, items (v), (vi) of Part B, credits, open points, references), `catalog/openness/D_convex.md`, entries for `catalog/recheck/LOG.md` and `PROGRESS.md`, index entry.
