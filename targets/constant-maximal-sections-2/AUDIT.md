Curated by Paata Ivanisvili

# AUDIT — target `constant-maximal-sections-2` (problem N110; Part I: 29 December 2026, Part II: 30 December 2026, PT)

Part I is about the texts A and A2 (real-analytic bodies near the ball), Part II about A3, A4, A5, A6. Part I is unchanged except for this line.

**Subject.** Bonnesen's question (Problem 1 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin, 2023; Nazarov, Ryabogin and Zvavitch 2013): is a convex body in ℝ^d, d ≥ 3, with constant maximal sections M_K and constant projections P_K a ball? Known near the ball before this target, for d = 3: the second-order equation V_φ = const, and rigidity for support functions of bounded degree (target `bonnesen-constant-sections`).

## Verdict (29 December 2026, 19:55 PT): VERIFIED (hostile audit and blind reconstruction passed); the question of the source stays OPEN

Notation: Q_ρ = {z ∈ ℂ^d : z·z = 1, |Im z| < sinh ρ}, a complex neighbourhood of the sphere.

1. **Theorem 1.** For every d ≥ 3 there is ρ_d < ∞ such that every odd function that is holomorphic on Q_{ρ_d} and has constant V_φ is linear. No bound for φ.
2. **Theorem 2.** For every d ≥ 3 there are ρ_d < ∞, ε_d > 0 such that a convex body with h_K = 1 + f, f holomorphic and |f| ≤ ε_d on Q_{ρ_d}, is a ball if M_K and P_K are constant on some non-empty open set of directions.
3. **Theorem 3.** For every ρ > 0: if Theorem 1 holds on Q_ρ, then Theorem 2 holds on Q_ρ with some ε(ρ,d) > 0.
4. **Corollary 4.** For ρ > ρ_d and A < ∞ the ball has a Hausdorff neighbourhood without counterexamples in the class |h_K| ≤ A on Q_ρ.

Checked by the hostile audit only: Proposition 7 (growth of solutions), Corollary 8 (families through the ball), Proposition 10 (waves of high frequency in the plane) of `constructor_A.md`; Remarks 1 to 3 of `constructor_A2.md`.

**Not proved, and not claimed:** smooth bodies near the ball; real-analytic bodies with a small complex neighbourhood; bodies far from the ball. ρ_d and ε_d are not computed.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A2.md` | ef82d5b1f1b9dacd9549f57eb3e56340 | main text, all d ≥ 3 |
| `constructor_A.md` | 75437e1d10c08623625aa26ba4c185ac | d = 3; Propositions 7, 10, Corollary 8 |
| `blind_statements_A2.md` | 00320b99eb31a296b19c3f20637de985 | statements for the blind reader |
| `audit_hostile_A.md` | 8986d780306c55a17a2bfcbbe70e1420 | hostile audit of both texts (in the shared folder: `n110_audit_hostile_A.md`), programs `n110_audit_code/` |
| `blind_reconstruction_A.md` | 20983b514dcb19dce8979752bf59cf94 (final version, 20:14 PT) | blind reconstruction, level 1 (in the shared folder: `n110_blind_reconstruction.md`), programs `n110_blind_code/` |

## Checks

- **Hostile audit** (19:12 to 19:42 PT): Theorems 1 to 3, Corollary 4, all lemmas, Remarks 1 and 3 VALID; also Theorems A, B, C, Propositions 7, 10 and Corollary 8 of `constructor_A.md`. Every step was derived again; the order of the constants is written out. Eleven test programs, among them: the second-order identity at real and complex directions for d = 3, 4, 5; the Laplace estimates for d = 3, 4, 5 with non-Gaussian profiles; exact formulas for ellipsoids (all d) and cubic harmonics (all d, Cartan's cubics included); the analytic continuation of the true maximum M_K for a body that is not a ball.
- **Blind reconstruction** (level 1, statements only; 19:12 to 20:14 PT): all four statements PROVED, no hypothesis added, by a different method: weighted supremum norms on Q_ρ and compactness; for Theorem 1 a quadratic functional of holomorphic functions on the disc; for Theorem 3 a blow-up at the boundary of Q_ρ. A second reader of that report found one formal gap (Section 12), which was repaired there. Theorem 1 holds also for complex-valued functions (both checks).
- Tests are evidence only; no proof depends on them. All checks were made by automated readers.

## Fixes of the audit, and where they were carried out

| Fix | Content | Where |
|---|---|---|
| F1 | Lemma 7(c) of A2: c₂ so small that s₀ ≤ δ/64 | not needed in the paper: Section 6.3 follows the blind reconstruction (Lemma 6.7) |
| F2 | proof of Lemma 2 of A2: two meanings of κ₀ | paper, Lemma 3.5 (h and h_j) |
| F3 | second-order formula for d > 3 in the class C³ | paper, Proposition 6.15: all d ≥ 3, class C², relative error |

`constructor_A2.md` and `constructor_A.md` were not changed; the fixes are in the paper only.

**Corrections.** (1) Theorem 1 is stated in the paper for complex-valued functions. (2) The hostile audit cites the introduction of Gardner, Ryabogin, Yaskin and Zvavitch (arXiv:1101.3364) for "Problem 8.9(ii)"; the passage is in Section 4. Sheet and paper have the right place. (3) The short statement "the analytic category is settled" would be wrong: Lemma V is proved for functions that are holomorphic on one fixed large neighbourhood Q_{ρ_d}, not for all real-analytic functions.

## Proofs in the paper that differ from the audited text

1. Decay of the components (Lemma 2.7) and the formula for P_K − A_K (Lemma 6.7): from the blind reconstruction, because they are shorter and give cleaner error terms.
2. The bound for the inverse of Δ + n on even functions (Lemma 6.4) uses Lemma 2.7 in place of the heat kernel.
3. New and seen by one author only: Proposition 6.15, Remark 6.17, part (c) of Lemma 2.7. The paper auditors should begin there. **Note of 29 December 2026, 21:47 PT:** both paper auditors have checked these three statements: VALID. The paper is final (commit e7e36a16d).

**Independence.** The integrator is the reader who made the hostile audit. The integration is therefore not a third independent reading.

## Known and new

New as far as we can tell (searches of 29 December 2026): Theorems 1 to 3 and Corollary 4. No earlier rigidity theorem for the pair (M_K, P_K) in an infinite-dimensional neighbourhood of the ball was found. Gardner's update of 14 September 2026 (p. 37) says that parts (ii) and (iii) of Problem 8.9 "appear to be open"; part (ii) is the question. The method is that of Wiman and Valiron (survey of Hayman 1974), with the maximum modulus in place of the power series (Macintyre 1938; Bergweiler, Rippon and Stallard 2008).

## Status of N110

`partial`, unchanged. The question is open for smooth bodies near the ball, for real-analytic bodies with a small complex neighbourhood, and for bodies far from the ball.

---

# Part II: texts A3, A4, A5, A6 (30 December 2026, PT)

**Verdict (30 December 2026): VERIFIED (hostile audit and blind reconstruction passed for all statements); the question of the source stays OPEN.**

## Statements

Notation: ℝ^d = E ⊕ F orthogonal, S(E) the unit sphere of E; a rotation of order N in a plane rotates the plane by 2π/N and is the identity on its orthogonal complement; 𝒪_L = odd spherical polynomials of degree ≤ L without linear part.

| Text | Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|---|
| A5, Theorem 19 | SO(3) on the symmetric 3×3 matrices with trace 0 (dim E = 5), any F: P_K, M_K constant on S(E) ⇒ K is O(E)-invariant; constant on S^{d−1} ⇒ ball | VALID, given Proposition 24 | PROVED, stronger: constancy of P_K − M_K near one orbit is enough; other proof |
| A5, Proposition 24 | the pointwise inequality used for Theorem 19 | VALID WITH FIXES (text); confirmed by two own programs of the auditor | not needed |
| A5, Theorem 20 | polar connected groups with −x ∈ Gx for all x ∈ E: ball | VALID | PROVED, stronger: P_K − M_K constant on S(E) ⇒ K is O(E)-invariant |
| A5, Theorem 21 | SU(3) on the Hermitian 3×3 matrices with trace 0 (dim E = 8), any F | VALID | PROVED |
| A5, Corollary 28 | groups with an orbit of codimension ≤ 1 in S(E); exception Sp(3), F₄ with F ≠ 0 | VALID, given `maximal-sections-cartan` for dimensions 14, 26 | PROVED |
| A3, Theorems 9, 10, Corollary 11 | for every ρ > 0: Lemma V on Q_ρ and local uniqueness of the ball for bodies with a rotational symmetry of order ≥ n₀(ρ,d); for d = 3 at least N₀ symmetries | VALID, given A2 | PROVED (A2 not used) |
| A4, Theorem 14 | bodies with P_K ≡ c₂ and ‖M_K − c₁‖_{C^α} ≤ η(c₂ − c₁), α < (d−2)/2, every η > 0 | VALID | PROVED |
| A4, Theorem 15 | rotation of order N: c₂ − c₁ ≤ (1 − cos(π/N))c₂ | VALID; the constant of the text was improved to 1 | PROVED, pointwise: M_K(u) ≥ cos(π/N)P_K(u) for u in the plane |
| A4, Theorem 16 | no counterexample with abs(h_K) ≤ A on Q_ρ and a rotational symmetry of order ≥ N₁(ρ,A,d), also far from the ball | VALID | PROVED |
| A6, Theorems 29, 30, 31 | osc V_p ≥ e^{−C_d L}(sup abs p)² on 𝒪_L; solutions and counterexamples near the ball are far from 𝒪_L for every L | VALID | PROVED |

**Not proved, and not claimed:** smooth bodies near the ball; real-analytic bodies with small ρ and few symmetries; bodies far from the ball without symmetries; Sp(3) and F₄ with F ≠ 0; anything new for d = 3 in A5.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A3.md` | 6ee30f5e05e0787a0afdb42c6cb7ffe7 | rotations of high order, every ρ > 0 (with dated notes) |
| `constructor_A4.md` | 9142addb7ec8e09e5d88b5c4cec583ef | almost counterexamples; rotations of order N; bodies far from the ball (with dated notes) |
| `constructor_A5.md` | 52f8eae9ef2a204b3619ec144fd43ad8 | symmetries on a subspace, SO(3) in ℝ⁵, polar groups, SU(3) (with dated notes) |
| `constructor_A6.md` | 979abf882e58d229de6e1dd95e80ec61 | solutions are far from polynomials (with dated notes) |
| `blind_statements_A3.md` | ff2c65c2a7c2121bf43b3fcaca1cd265 | statements for the blind reader |
| `blind_statements_A4.md` | 6ebd483c8d6fc553570c71a28bbfdf83 | statements for the blind reader |
| `blind_statements_A5.md` | 19ac380d85bebb5dad6651d491488f51 | statements for the blind reader |
| `blind_statements_A6.md` | 0d8a0d745d5194bee62bd35a785afaf4 | statements for the blind reader |
| `audit_hostile_A346.md` | 8d82ba64e97bce96e42eea6bf3ab6a83 | hostile audit of A3, A4, A6; programs `code_audit_A346/` |
| `audit_hostile_A5.md` | dcbf30bf080bbd1797f4413785a42660 | hostile audit of A5; programs `code_audit_A5/` (called `n110_A5_audit_code/` in the report) |
| `blind_reconstruction_A346.md` | 5b0bd63171d35c17537090320f675a53 | blind reconstruction of A3, A4, A6 |
| `blind_reconstruction_A5.md` | b0a69d13210e8211587a0b7d85cc9b06 | blind reconstruction of A5; programs `code_blind_A5/` (called `n110_A5_blind_code/` in the report) |
| `code_A/cert5iv.cpp` | c191dfcf72e84c4210d609b381b12820 | program for Proposition 24 of A5 |
| `code_A/cert5iv_out.txt` | 00e0675023148a645d2e08ef80231786 | its output |

The audited texts are the versions without the dated notes: A3 a09c1a7cd0bf846654cacefb6615484b, A4 83907b55e319df23c18fc583b6ba56be, A5 108543b58c1775d563179cbbc36bc70c, A6 38f46b38718af48e11700efa056fdfc8. Except for the notes in brackets the files here are identical with them.

## Times (PT)

Texts: the main steps of A3 and A4 were complete at 20:44 and 21:19 on 29 December; all four audited files were in the shared folder at 23:53 on 29 December. (The times in the headers of A5 and A6, 0:30 and 0:10 on 30 December, are therefore too late; the headers were not changed.) Hostile audit of A3, A4, A6: 29 December 23:56 to 30 December 0:07. Hostile audit of A5: 29 December 23:56 to 30 December 0:46. Blind reconstruction of A3, A4, A6: 29 December 23:56 to 30 December 0:23; of A5: 29 December 23:56 to 30 December 0:35. Integration: 30 December, from 0:51.

## Fixes of the audits, and where they were carried out

| Fix | Content | Where |
|---|---|---|
| A346, issue 1 | Theorem 15 with the constant 1 | note in `constructor_A4.md`; paper `constant-maximal-sections-rotations`, Theorem 1.1, in the pointwise form of the blind reconstruction |
| A346, issue 2 | A6, Remark 1: loss of a power of L only relative to the mean size of V_p | note in `constructor_A6.md`; paper, Section 6 (3) |
| A346, issue 3 | A4, Lemma 18: count of the derivatives | note in `constructor_A4.md`; in the paper Lemma 18 is replaced by Lemma 4.4 |
| A346, issue 4 | A6, Theorem 31: choice of c | note in `constructor_A6.md`; paper, Section 5.3 |
| A346, issues 5, 6 | cosmetic | notes in `constructor_A3.md`, `constructor_A4.md` |
| A5, issue 1 | the missing result of the main computer run: quotient ≤ 0.885 | note in `constructor_A5.md`, output in `code_A/cert5iv_out.txt` |
| A5, issue 2 | reason for Σ abs(v_j)/N² ≤ 1.33 | note in `constructor_A5.md` |
| A5, issue 3 | text for the sheet | sheet, items (v), (ix); `INTEGRATION.md` |
| A5, issues 4 to 7 | cosmetic | notes in `constructor_A5.md` |

## Proofs in the papers that differ from the audited texts

1. **SO(3), Theorem 1.2 of `constant-maximal-sections-symmetry`:** the local proof of the blind reconstruction, because it is shorter, gives more, and needs a computer only for one inequality between explicit functions of two variables. This proof was *not* the object of the hostile audit. The integrator has read it line by line and found no error; he checked the differential equations of Section 7.2 symbolically, the coefficients by an own quadrature over SO(3), and the computer step by an own program (`pair_inequality.cpp`; interval arithmetic, other method for the elliptic integrals), and he ran the program of the blind reader again. The proof of the constructor (global, `cert5iv.cpp`) is a second proof for constancy on all of S(E); both proofs together make the result independent of a single text. **Note of 30 December 2026, 02:27 PT:** both paper auditors have derived this local proof again, and also Section 6 (item 2): VALID. The paper is final. `pair_inequality.cpp` starts now at the double below 0.02 (the numbers between 0.02 and 0.02 + 4.2·10⁻¹⁹ were missing; the other program covers them), with the same result. The two programs use different arithmetics, but both compute the integral K with the arithmetic-geometric mean, and the author of the second one knew the reconstruction. So the paper does not call them independent any more.
2. **SU(3), Section 6 of the same paper:** new text by the integrator in the scheme of the proof for SO(3); the coefficients c = cos θ′/cos²θ, b = −sin α/(2cos²θ), D = 9sin²α/(16cos θ′cos²θ) are mentioned in the blind reconstruction (cross-check in its Section 7). Tested numerically (`check_su3.py`).
3. **Paper `constant-maximal-sections-rotations`:** compactness arguments of the blind reconstruction, but with the growth estimate and the limit theorem of the final paper `constant-maximal-sections-analytic` in place of own ones. Theorem 1.10 has the C² norm in place of the C¹² norm; Remark 2.2 (best factor for the central section) is new. Both were seen by one author only. **Note of 30 December 2026, 02:22 PT:** both paper auditors have checked them: VALID; in the proof of Theorem 1.10 a factor 2 was missing in a bound between two norms, and only the constant changes. The paper is final.

**Independence.** The hostile auditor of A5 is the integrator. The hostile audit of A3, A4, A6 and the two blind reconstructions are by other readers. All checks were made by automated readers.

## Known and new

New as far as we can tell (30 December 2026: three searches for A5, one short search for A3, A4, A6). Credits: equal constants (Bonnesen 1926; Ryabogin, Yaskin, Zvavitch), polar actions (Dadok 1985; Palais and Terng 1988), isoparametric families (Cartan 1939; Münzner 1980), formula of Harish-Chandra 1957, Minkowski's theorem, Cauchy's formula, bounds for Gegenbauer polynomials (Szegő). A paper of 22 December 2026 by Ryabogin, Tatarko, Yaskin and Zvavitch (arXiv:2612.37613) treats another question (surface areas of central sections of origin-symmetric bodies).

## Status of N110

`partial`, unchanged. Open: general bodies, also smooth bodies near the ball; the smallest missing step is Lemma V.
