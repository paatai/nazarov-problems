Curated by Paata Ivanisvili

# AUDIT — target `maximal-sections-cartan` (N110; 22 December 2026, PT)

**Status: VERIFIED (hostile audit and blind reconstruction). N110 stays partial; its question stays open.**

*Part I (Sections 1–6) is the record of 13:14 PT on the first three reports. Part II (Sections 7–11) records the fourth and the fifth report; it removes the exceptional dimensions 14 and 26.*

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

---

# Part II. Fourth and fifth report: ℝ¹⁴ and ℝ²⁶ (22 December 2026, 14:20 PT)

**Status: VERIFIED (hostile audits and blind reconstructions). N110 stays partial.** The exceptional dimensions 14 and 26 in statement 4 of Part I are removed; only d = 5 is left, and there only bodies that are not close to the ball.

## 7. Object

| File | md5 | Content |
|---|---|---|
| `constructor_A4.md` | fa7406a3dab85b3f399d8974199f08ec (12:54; frozen) | Theorem 19, Corollary 20, Proposition 21 |
| `constructor_A5.md`, `code_A5/r26.py` | 73b3db4dd463743ada1f1a1fedc0f0a9, f1c3c73c2cb3856bd63653cb9714f67e (13:13; frozen) | Theorem 26, Corollary 27, Proposition 28; exact computer algebra is a part of the proof |
| `audit_hostile_A4.md`, `audit_hostile_A5.md` | 71c6b2c618e5cf190ecd1930b799bee0, 1c130d6771582f0716694ff54de8ba63 | hostile audits; code in `code_audit_A/` (`a4_*`, `a5_*`) |
| `blind_statements_A4.md`, `blind_statements_A5.md` | 3808ad40956162af1eeabaf8ee75d826, c09f909f49203615bc16358058bab668 | statements only |
| `blind_reconstruction_A4.md`, `blind_reconstruction_A5.md` | 558840b6bf304f07c831fad730eeea9d, c3ee53cb5757fd66c6674c5dd6860da8 | own complete proofs; code in `code_blind_A/` (`sp3_*`) and `code_blind_A5/` |

**Recorded statements** (sheet N110, Part B, items (v), (vi)):

6. *ℝ¹⁴, all bodies.* Let K ⊂ ℝ¹⁴ be an Sp(3)-invariant convex body. If P_K−M_K is constant in a neighbourhood of {u ∈ S¹³: Re tr u³ = 0}, then K is a ball. [Theorem 19; the form with P_K−M_K: `audit_hostile_A4.md`, Section 5, and, independently, `blind_reconstruction_A4.md`, Theorem 6.4]
7. *ℝ²⁶, all bodies.* Let K ⊂ ℝ²⁶ be an F_4-invariant convex body. If P_K−M_K is constant in a neighbourhood of {u ∈ S²⁵: tr u³ = 0}, then K is a ball. [Theorem 26; the form with P_K−M_K: `audit_hostile_A5.md`, Section 6, and, in one line, from Lemma 5 and Theorem 1′ of `blind_reconstruction_A5.md`: ℓ_8(P_K−M_K) = −ℓ_8(M_K−A_K) ≤ (9/10)(P_K−M_K)(q)]
8. *Cohomogeneity one.* Let Γ ⊂ O(d), d ≥ 3, be a closed group with an orbit of codimension ≤ 1 in the sphere. A Γ-invariant convex body with P_K, M_K constant is a ball if d ≠ 5; for d = 5 it is a ball if it is close to the ball. [Corollaries 6, 13, 20, 27]
9. *Section formula* for the four classes with m = 1, 2, 4, 8. [Propositions 21, 28]

No smoothness is assumed.

## 8. Checks

| Check | Time (PT) | Result |
|---|---|---|
| Hostile audit, fourth report | 12:53–13:05 | all claims VALID; no fix |
| Hostile audit, fifth report | 13:36–13:52 | all claims VALID; R1 (references for the facts on the Albert algebra) |
| Blind reconstruction, fourth report, level 1 | 13:33–13:52 | Statements 1–3 VALID, own complete proofs; only P_K−M_K need be constant, near {Re tr u³ = 0} |
| Blind reconstruction, fifth report, level 1 | 13:36–14:16 | Statements 1, 3, 4 VALID, own complete proofs with own exact computer algebra; constancy near one orbit is enough. Statement 2: own version of the section formula for all four fields; compared by the recorder: with x and u exchanged and the middle eigenvalue of x in place of u_3, its formula (1.1′) is formula (1.1) of the fourth report |
| Third reading, when recording | 13:52–14:20 | the blind reports read completely; no gap |

The auditor and the recorder are the same reader; the two blind readers worked independently of him and of each other. The second one had read the first three reports of the constructor, which its statements file quotes; neither had seen the fourth or the fifth report.

**Comparison of the proofs.**
* *Section formula.* The same idea in all proofs: condition on the middle eigenvalue; the law of the two eigenvalues of the complementary block of u is the Dixon–Anderson density (for ℍ and 𝕆: Sawyer 1997).
* *Relation of order 4 and 8.* Constructor: Theorem 2 of the first report. Auditor and both blind readers: directly from the section formula, for every invariant convex body, by an identity between polynomials; for m = 4 the value of both sides is (160U/2187)∫z⁴ξ⁴dη. So Theorem 2 of the first report and Lemma 8 of the second one are not needed here.
* *Last inequality for ℝ¹⁴.* Constructor: factor 0.885. Blind reader: another estimate, factor 0.961.
* *Last inequality for ℝ²⁶.* Constructor: estimates between moments (Lemma 31), factor 13.04/14 < 0.932. Blind reader: an a priori bound for the first two coefficients of the position of the largest section (a reflection argument), then one pointwise inequality between polynomials along the boundary arc; factor 0.9, for m = 4 and for m = 8. So there are three proofs for ℝ¹⁴ and two for ℝ²⁶.

**Computer algebra (ℝ²⁶).** The program of the constructor decides everything in rational arithmetic. It was run again, and all its results were recomputed exactly by the auditor's programs, which compute the integrals in another way (Euler's identity for homogeneous functions). The program of the blind reader (`code_blind_A5/verify.py`, also exact) is a third computation; it was run again by the recorder with the same output, and its cell argument for the pointwise inequality was read. The constants of the auditor and of the blind reader agree: U = (5/2048)C_W, and the functional of order 8 applied to E|⟨u_ε,g·x⟩| gives (28160/177147)·ξ. The largest quotient found for bodies in the class is 0.366 (1 is needed, 0.94 is proved).

**Numerical evidence** (no proof uses it): the section formula against exact moments and against random elements of F_4; both relations for polygonal bodies (relative error 4·10⁻¹⁴ and 10⁻¹⁵); all inequalities for 4000 and 3000 random polygons.

## 9. Errata (the reports are frozen)

| Fix | Place | Correction |
|---|---|---|
| R1 | fifth report, Section 2 | references for the facts (i)–(iv): I. Yokota, *Exceptional Lie groups*, arXiv:0902.0431, Proposition 2.8.2 (diagonalization) and Theorem 2.7.4 (stabilizer Spin(9), onto SO(9)); P. Sawyer, Trans. Amer. Math. Soc. 349 (1997), 3569–3584, Lemma 5.2 and Theorem 5.3 (diagonal entries of a random primitive idempotent, law of the compressed eigenvalues, for every symmetric cone); Faraut–Korányi, Corollary VII.1.3, Theorem VII.2.2, Proposition VII.2.3 (Riesz measures) |

## 10. Known and new

* **Known:** the law of the eigenvalues of a compression (Dixon, Anderson; for all symmetric cones Sawyer 1997; as the top step of the β-corners process with β = m in V. Gorin, A. Marcus, IMRN 2020, and C. Cuenca, arXiv:1807.06134, quoted by the blind reader), the facts on the Albert algebra.
* **New as far as we can tell** (searches of 22 December 2026 by the auditor, short searches by the blind readers): statements 6–8.

## 11. What remains

Open in the class: SO(3)-invariant bodies in ℝ⁵ far from the ball. There the relation is c_2−c_1 = ∫_0^1(M_K−A_K)s^{−2}ds; it contains all directions, so the method of the third to fifth report does not apply. (`NOTE_R5.md` in this folder is a note of the constructor on this case; not checked, not recorded.) Open as before: the question itself in every dimension, also near the ball without symmetry; Lemma V.

The paper `paper/constant-projections-maximal-sections` (final, 14:14 PT) contains the results of Part I (its Theorems 3 and 4), not statements 6–8.

Not recorded: the numerical suprema in the remarks of both reports.

Recorded 22 December 2026, 14:20 PT: sheet N110 (head, items (v), (vi) of Part B, credits, open points, reference [Saw97]), `catalog/openness/D_convex.md`, entries for `catalog/recheck/LOG.md` and `PROGRESS.md`, index entry.
