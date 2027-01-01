Curated by Paata Ivanisvili

# AUDIT — target `constant-maximal-sections-2` (problem N110; Part I: 29 December 2026, Parts II, III and IV: 30 December 2026, PT)

Part I is about the texts A and A2 (real-analytic bodies near the ball), Part II about A3, A4, A5, A6, Part III about A7 to A11, Part IV about A12, A13, A16 and the parts of A14 and A15 that A16 uses. Parts I to III are unchanged except for this line. (Since Part III the exception Sp(3), F₄ with F ≠ 0 in Part II is settled.)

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
| `blind_reconstruction_A.md` | 81beaf4724d5139e2985155232d37c0a (final version, 20:27 PT) | blind reconstruction, level 1 (in the shared folder: `n110_blind_reconstruction.md`), programs `n110_blind_code/` |

## Checks

- **Hostile audit** (19:12 to 19:42 PT): Theorems 1 to 3, Corollary 4, all lemmas, Remarks 1 and 3 VALID; also Theorems A, B, C, Propositions 7, 10 and Corollary 8 of `constructor_A.md`. Every step was derived again; the order of the constants is written out. Eleven test programs, among them: the second-order identity at real and complex directions for d = 3, 4, 5; the Laplace estimates for d = 3, 4, 5 with non-Gaussian profiles; exact formulas for ellipsoids (all d) and cubic harmonics (all d, Cartan's cubics included); the analytic continuation of the true maximum M_K for a body that is not a ball.
- **Blind reconstruction** (level 1, statements only; 19:12 to 20:27 PT): all four statements PROVED, no hypothesis added, by a different method: weighted supremum norms on Q_ρ and compactness; for Theorem 1 a quadratic functional of holomorphic functions on the disc; for Theorem 3 a blow-up at the boundary of Q_ρ. A second reader of that report found one formal gap (Section 12), which was repaired there. Theorem 1 holds also for complex-valued functions (both checks).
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

---

# Part III: texts A7, A8, A9, A10, A11 (30 December 2026, PT)

**Verdict (30 December 2026): VERIFIED (hostile audit and blind reconstruction passed for all statements); the question of the source stays OPEN.** Theorem 47 is a conditional theorem; its hypothesis is not known.

## Statements

Notation as in Part II; κ_L = min{osc V_p : p ∈ 𝒪_L real, sup abs(p) = 1}; ρ_* = supremum of the ρ > 0 for which there is a real odd nonlinear function, holomorphic on Q_ρ, with constant V.

| Text | Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|---|
| A7, Theorem 33 | for every d ≥ 3, c > 0, ε > 0 uncountably many odd Lipschitz functions with abs(φ) ≤ ε and V_φ = c almost everywhere, common Lipschitz constant | VALID | PROVED, same method, other lemmas; Lipschitz constant 3((d−1)c/abs(C_u))^{1/2} |
| A7, Theorem 34 | d = 3: finitely many Fourier modes, twofold axis, C¹: V_φ constant on a great circle ⇒ φ linear | VALID | PROVED |
| A8, Theorem 32 (a), (b), (c) | osc V_p ≥ C_d^{-1}L^{-C_d}(sup abs(p_L))² for the component of degree L; consequences for C¹ solutions and for bodies near the ball | VALID | PROVED; nothing from A2 is used |
| A9, Theorem 39 | Sp(3) (dim E = 14) and F₄ (dim E = 26) acting on a subspace E: P_K, M_K constant on S(E) ⇒ K is O(E)-invariant; constant on S^{d−1} ⇒ ball | VALID, given `maximal-sections-cartan`, A to A5 | PROVED, given the formulas for F = {0} of the same folder; other constants (12.42 in place of 13.6, needed: < 14) |
| A9, Corollary 40 | the result on orbits of codimension ≤ 1 in S(E), dim E ≥ 3, without exceptions | VALID | PROVED |
| A9, Proposition 41 | P_K constant ⇒ exactly one largest section in every direction, position continuous and odd | VALID | PROVED (also for d = 2) |
| A10, Theorem 43 | ρ_* ≤ liminf(−log κ_L/L) ≤ limsup(−log κ_L/L) ≤ 2ρ_* | VALID, given A2 | PROVED, with a new proof of the main estimate (Proposition A there: blow-up at a point of maximum modulus); from A2 only κ_L > 0 and ρ_* < ∞ are used |
| A10, Theorem 44, Corollary 45 | a priori bound for solutions on Q_ρ; distance of C¹ solutions to 𝒪_L | VALID | PROVED |
| A11, Theorem 47 | *if* κ_L ≥ c₀L^{-C₀} for all L, then the ball is locally unique in C^k, k = k(C₀,d) | VALID as a conditional theorem | PROVED, conditional as stated; other choice of k |
| A11, Proposition 48 | κ_L → 0 | VALID | PROVED, by a simpler choice of the waves (phases ⟨θ,e⟩, away from the great circle) |

**Not proved, and not claimed:** the hypothesis of Theorem 47; Lemma V for smooth functions or for real-analytic functions with small ρ; solutions of class C¹ or C^{1,1}; Remark 2 of A11 (a sketch, not checked, not on the sheet); anything new about the existence of counterexamples.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A7.md` | 436fd99956258b68854988bd7ffe2e30 | Lipschitz solutions; a rigid class (with dated notes) |
| `constructor_A8.md` | 4d805a9372752fbea671ec02851c4e88 | component of the highest degree (with dated notes) |
| `constructor_A9.md` | ea1a1b9202eef9c7489d051a2e6dd6e1 | Sp(3), F₄ on a subspace; one largest section (with dated notes) |
| `constructor_A10.md` | 492ecf71f376c1fb835b02701ffa0225 | equivalence for real-analytic functions (with dated notes) |
| `constructor_A11.md` | 0bf3f9139905c057b75c0f740e7a1a71 | conditional result for smooth bodies (with dated notes) |
| `blind_statements_A7.md` | 612a942164b625ac439eea279f7be833 | statements for the blind reader |
| `blind_statements_A8.md` | 405c4a3d49bdf0664885b95833a42191 | statements for the blind reader |
| `blind_statements_A9.md` | 7e318d61aa338c6ab9713cd453b48e50 | statements for the blind reader |
| `blind_statements_A10.md` | fe45fabd8bd8f9240727350765686a06 | statements for the blind reader |
| `blind_statements_A11.md` | b46b0a01ff4b75804d5241fb6bad4bd0 | statements for the blind reader |
| `audit_hostile_A7.md` | f9ee12b8731e2caa7b7af4287e54c236 | hostile audit, programs `code_audit_A7/` |
| `audit_hostile_A8.md` | d2df9a6bd776302d459c3f5d5a5668d3 | hostile audit, programs `code_audit_A8/` |
| `audit_hostile_A9.md` | 350de28bdd6d5464c47fef9e77a17d77 | hostile audit, programs `code_audit_A9/` |
| `audit_hostile_A10.md` | 3baa5b21fae965251624a35543c84149 | hostile audit |
| `audit_hostile_A11.md` | 538cf5689d937464d7dd3291885fe25e | hostile audit |
| `blind_reconstruction_A7_A8.md` | 56c6ec44cb61aebe2dddee440b2381de | blind reconstruction of A7 and A8, programs `code_blind_A7/` |
| `blind_reconstruction_A9_A10_A11.md` | ab481232b4744223336d5cb193e4d00b | blind reconstruction of A9, A10, A11, programs `code_blind_A9/` |
| `code_A/r26_slices.py` | 92ed26e49565d684e8d57dd28c226f8b | exact computation for Theorem 39, dim E = 26 |
| `code_A/r26_slices.out` | 460dbadd9f3ed77bf9291b4cd0d0b787 | its output |

The audited texts are the versions without the dated notes: A7 f9c2f6dff1344a0ee27df2f9a2e9e738, A8 0c6737e417440fd50d915f664e596980, A9 736215d8ac0943f7cb22b193d9151971, A10 a251fb03d36b06586e2c29cf3d2a0c20, A11 cae29faf4551a1b61f0b9f7afa6aede6. Except for the notes in brackets the files here are identical with them. In the programs of the readers only spaces around the sign for the matrix product were added.

## Times (PT, 30 December 2026)

Texts in the shared folder: before 2:19. Hostile audit: statements of A7 and A8 tested from 1:41, before the texts were read; texts frozen at 2:19; reports finished at 2:22 (A7, A8), 2:26 (A9), 2:27 (A10), 2:28 (A11). Blind reconstruction of A7 and A8: 1:41 to 2:19; of A9 to A11: from 2:19 to 2:39. Integration: from 2:29.

## Fixes of the audits, and where they were carried out

| Fix | Content | Where |
|---|---|---|
| A7, issue 1 | "not of class C^{1,1}, the class of convex bodies": first half not proved, second half not exact | notes in `constructor_A7.md`; sheet, (xiii) |
| A7, issues 2, 3 | remark on C^{1,α} omitted; uncountably many solutions with abs(φ) ≤ ε | notes in `constructor_A7.md` |
| A8, issue 1; A11, issue 1 | C² norm in place of C¹² (improvement) | notes in `constructor_A8.md`, `constructor_A11.md` |
| A9, issues 1, 2 | number of variables; hyperplanes through p | notes in `constructor_A9.md` |
| A10, issues 1, 2 | case ρ_* = 0; wording of Remark 1 | notes in `constructor_A10.md` |
| A11, issue 2 | order of the constants | note in `constructor_A11.md` |

## Two points that both readers stress

1. *A7.* The relaxation "V_φ < c" is not sufficient. The relaxed equation contains a positive tensor field, and a wave changes this tensor by a term of order zero that contains the mean value of ∂_uφ over C_u. Both readers tested this numerically: without the mean value the error does not tend to 0.
2. *A9.* For F₄ the convexity of K in the directions of F is needed (Borell's inequality for √z on the convex set Ω). For families of slices that do not come from a convex body the final inequality is false (blind reader, numerically: factor 50).

**Independence.** The hostile auditor of A7 to A11 is the integrator, and he was also the hostile auditor of A5. The blind reconstructions are by one other reader, who wrote both reports. All checks were made by automated readers.

## Known and new

New as far as we can tell (30 December 2026). Credits: differential inclusions with Baire's theorem (Dacorogna and Marcellini 1997; for the Euler equations De Lellis and Székelyhidi 2009), Borell's inequality (1973), the Funk transform, Brunn–Minkowski with the case of equality, Cauchy's formula.

## Status of N110

`partial`, unchanged. Open: general bodies, also smooth bodies near the ball. For these the smallest missing step is the inequality κ_L ≥ c₀L^{-C₀}.

---

# Part IV: texts A12, A13, A16, and parts of A14, A15 (30 December 2026, PT)

**Verdict (30 December 2026): VERIFIED for the statements in the first table (hostile audit and blind reconstruction passed); the question of the source stays OPEN.** The second table lists what has *not* been audited.

## Statements

E = space of the Hermitian 4×4 matrices with trace 0 (dimension 15), SU(4) acts on it by conjugation; ℝ^d = E ⊕ F orthogonal, F = {0} allowed, SU(4) acts trivially on F; S(E) = unit sphere of E.

| Text | Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|---|
| A16, Theorem 58 | K ⊂ ℝ^d convex, SU(4)-invariant, P_K and M_K constant on S^{d−1} ⇒ K is a ball; no smoothness, no closeness to a ball | VALID; computer-assisted (two polynomial inequalities, checked by an own exact program); issue 1 is one missing sentence | PROVED, by a different and much shorter method; stronger: P_K constant on S(E) and M_K constant on {u ∈ S(E): −u ∈ SU(4)·u} = {tr u³ = 0} ⇒ K is O(E)-invariant. Exact computer algebra only for the signs of 170 integer coefficients |
| A13, Corollary 50 | K invariant under a non-trivial compact connected group that acts polarly on a subspace E and trivially on E^⊥, P_K and M_K constant ⇒ ball, except possibly if all irreducible factors have Weyl groups of type A_r (r ≥ 3), D_{2j+1} (j ≥ 2) or E₆ | VALID; the sentence "In particular …" after it: VALID WITH FIX (issue 2) | PROVED, given Theorems 19, 20, 21 (A5), 39 (A9) and the theorems of Dadok and Cartan |
| A16, Corollary 62 | the same, and the type A₃ with multiplicity 2, that is SU(4), is no exception any more; in ℝ^d, 3 ≤ d ≤ 8, no counterexample is invariant under a non-trivial connected polar group | VALID | PROVED, given Theorem 58 and Corollary 50 |
| A12, Theorem 49 (a), (b) | φ ∈ C¹(S^{d−1}) odd, and odd under the reflection in v^⊥; V_φ constant on the unit circle of one plane P ∋ v; k(sup abs(g_k/r))^{1/k} → 0 for the Fourier coefficients g_k ⇒ φ linear; boundedness is not sufficient | VALID | PROVED, (a) with another entire function, (b) with the same example |
| A14: Proposition 51, Lemma 53 (a), formulas (1.1), (2.1), (2.2) for P_K − A_K, (2.3) | tools for A16 | VALID, as used by A16 | not needed |
| A15: formula (2.1) and "The relation" | tools for the audited version of A16 | VALID, as used there, with issue 1 | not needed |

**NOT audited, and not on the sheet:**

| Text | Statement | Comment |
|---|---|---|
| A14, Lemma 54 and the interval program `code_A/su4_cert.py` | a convexity inequality and two integrals | not used by A16 |
| A14, Theorem 52 (a) | odd SU(4)-invariant Lipschitz functions on S¹⁴ with V_φ constant almost everywhere vanish | not checked by a second reader |
| A14, Theorem 52 (b); A15, Theorem 55, Corollary 57 | local uniqueness of the ball for these groups | contained in Theorem 58 and Corollary 62; their own proofs were not checked |
| A15, Lemma 56 | a bound for one slice | not used by A16 |

[Note of 31 December 2026, for a later reader of A14, Theorem 52 (a): one sentence is missing in Section 3 of `constructor_A14.md`, as its author remarked on 30 December. The step from m ∈ H^{13/2} to m² ∈ H^{13/2} uses that m is bounded (φ is Lipschitz) and that the bounded functions in H^s, s > 0, form an algebra.]

**Checked by one more reader only (the integrator):**

1. *Second version of A16.* The audited file is `constructor_A16_v1_audited.md`. In `constructor_A16.md` Step 4 of Lemma 59 has a new direct proof (the functional ℓ₀ of u ↦ ∫abs⟨x,gu⟩dg is 24√2(3a+4b+3c), linear on the chamber); further differences: two path names, the degree n − 2 in Remark 3, the list of points to attack. All claims are the same. The new Step 4 was derived again: correct. Issue 1 concerns a passage that this version does not use any more.
2. *(S1), (S2)* in Step 7 of the hostile report: Theorem 58 under the local hypothesis that P_K − M_K is constant near the orbit of diag(1,0,0,−1)/√2 in S(E), with the conclusion that K is O(E)-invariant; Theorem 49 for limsup k(sup abs(g_k/r))^{1/k} < (e/2)j_{0,1} = 3.268…, where this constant is best possible. Both proofs were derived again: correct. They are on the sheet with this remark.
3. *A proof by hand of the only computer-assisted step of the blind reconstruction* (concavity of g on the chamber): X − g is a sum of nine functions c·ℓ⁴/(ℓ₁ℓ₂ℓ₃), c > 0, with positive linear forms. Found by the integrator; exact check: `code_integrator_A16/hand_concavity.py`. **Seen by one author only.** It is in the paper `constant-maximal-sections-su4`, Proposition 3.4; the paper auditors should begin there. **Note of 31 December 2026:** both paper auditors have derived it again: VALID. The paper is final (commit b514f15d8).

**Not proved, and not claimed:** anything new for d = 3; bodies without symmetries; the polar groups with only factors in the list of Corollary 62, the first one being SO(3)×SO(3) on the real 3×3 matrices (dimension 9); groups that are not polar.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A12.md` | da2e5d716b0a9f5e40ff2f68d0dccaba | one circle of directions, sharp growth condition (as audited) |
| `constructor_A13.md` | 832b736c541c3004ac3aeb916c6a9781 | polar groups with one good factor (as audited; for the sentence after Corollary 50 see issue 2) |
| `constructor_A14.md` | 6c0aea653fafcccf83c690c511c05bf0 | local relation for adjoint representations; SU(4) near the ball (as audited; parts not audited, see above) |
| `constructor_A15.md` | 44cc7a93d985e3d95581b637f0b08d6c | SU(4) on a subspace, near the ball (as audited; parts not audited, see above) |
| `constructor_A16.md` | c9bf7d910866e149cef6d4d7a4150558 | SU(4), global theorem, second version |
| `constructor_A16_v1_audited.md` | f70abe1e5d8e0b578bc2fd0c6b1b4651 | the audited version of A16 |
| `blind_statements_A12.md` | 27a5656cd3710ce20eacd3f6215eb885 | statements for the blind reader |
| `blind_statements_A13.md` | c283e81a130d03d99aca166b7f60616e | statements for the blind reader |
| `blind_statements_A14.md` | 2332dc4157be5df469b1a8647eb71bd5 | statements (not used for a blind reconstruction) |
| `blind_statements_A15.md` | 8aaa8496672015c0dfacfe8e9440f206 | statements (not used for a blind reconstruction) |
| `blind_statements_A16.md` | 419cb86c795811c1ea5318a2a38f19c2 | statements for the blind reader |
| `audit_hostile_A16.md` | 554f7b2f75ce7da29f10f36ff0155a50 (final version, 10:20 PT) | hostile audit of A12, A13, A16 and of parts of A14, A15; programs `code_audit_A16/` (in the report: `n110_A16_code/`) |
| `blind_reconstruction_A16.md` | fa0b75d8d3bf54003bf189f7a95b756e | blind reconstruction of A12, A13, A16; programs `code_blind_A16/` (in the report: `n110_A16_blind_code/`) |
| `log_A.md` | 625f4292ec399ddbcaf6e61b49e8e1e9 | log of the constructor, continued |
| `code_A/su4_relation.py` | a98c708aef57719e0f53f670fcf071f8 | exact coefficients of the relation (used by A16) |
| `code_A/su4_global_check.py` | 02f0d2ce45e04facffcf843576b1e7cf | one identity between rational functions |
| `code_A/su4_global_cert.py` | 6a52e50db9069480b04bc8b2cc7c834f | certificate for the two polynomial inequalities; data `su4_global_cert.json` |
| `code_A/su4_cert.py` | 2e2386f2150f1c4477838b759b5d87e6 | interval program of A14, **not audited** |
| `code_blind_A16/concave_certificate.py` | 3dfcc6aa70906b28a549570fc6c8e07d | exact proof of the concavity of g; printed polynomials `certificate_polynomials.txt` |
| `code_integrator_A16/hand_concavity.py` | eaf63f00a023d461fdc0813f7be953fc | exact check of the decomposition of X − g |

Exploratory programs of the constructor and of the blind reader (searches, plots, numerical tests that no text quotes as a proof) were left in the working folder; those of the auditor are in `code_audit_A16/explore/`. In `code_A/su4_global_test.py` and `code_blind_A16/sanity_check.py` only spaces around the sign for the matrix product were added.

## Times (PT, 30 December 2026)

Texts: A12 2:27, A13 2:37, A14 3:20, A15 7:05, A16 8:30 (second version later). Hostile audit: 8:33 to 9:19 (all verdicts), report complete at 10:20. Blind reconstruction: 8:33 to 9:20, at the same time and without contact. Integration: from 9:40.

*Versions.* Until 31 December 2026 this folder had earlier states of two reports. `audit_hostile_A16.md` (state of 9:19 PT, md5 349e8d4b06440d580d2fbbd607caa074, still headed as a skeleton): in the final version all verdicts and issue 1 are the same; new are the filled table, Section 4 and Section 5. Section 5 is the auditor's own work on the main question and has been read by nobody else: a short lemma with proof in (b), numerical evidence in (a) and (d), a plan in (c). `blind_reconstruction_A.md` (md5 d4230810d09ada51f19fd4bccdeb0a45): in the final version the number 0.0387 of a numerical test is called a lower bound, and one more test program is named.

## Issues of the hostile audit, and where they were carried out

| Issue | Content | Where |
|---|---|---|
| 1 | "0 in the interior of K" is used silently if F ≠ {0} (A15, "The relation"; A16, Step 4 of Lemma 59) | not used any more in the second version of A16, where Step 4 has a direct proof for every F. In A15 the sentence of the report is to be read at the beginning: *The centroid of K is fixed by G, so it lies in F; P_K, M_K and, for u ∈ S(E), A_K(u,t) do not change if K is translated by a vector of F; so we may assume that the centroid is 0.* In the paper only the slices K_y are used, and 0 is an interior point of each of them (Sections 2.2, 2.3) |
| 2 | A13, sentence "In particular: a counterexample is not invariant under a group that acts on some subspace of dimension ≥ 2 transitively on the unit sphere" | **to be read as:** *… is not invariant under a compact group that acts on some subspace E′ of dimension ≥ 2 transitively on the unit sphere and trivially on the orthogonal complement of E′.* In this form it is true, but not new: the body has a mirror hyperplane then (sheet, (i)). So the sentence is not on the sheet. (A circle that also turns the complement is not excluded: (z₁,z₂) ↦ (e^{iθ}z₁, e^{2iθ}z₂).) |
| 3 | second identity of (2.2) of A16 has a proof by hand | report, Step 1; not needed in the paper |
| 4 | names c₁, c₂ used twice in A16; "Lemma 60" for Lemma 61 in two programs | cosmetic; not changed |
| 5 | credit: Proposition 51 is the dual form of the *derivative principle* of random matrix theory (Christandl, Doran, Kousidis and Walter 2014; Mejía, Zapata and Botero 2017; Kieburg and Zhang 2023) | sheet, credits; paper, after Lemma 2.5 |
| 6 | (2.2) of A14 for w = D_φ is not used by A16 | see the table of what is not audited |

The texts A12 to A16 were not changed.

## The paper

New short paper `paper/constant-maximal-sections-su4` (10 pages, DRAFT, paper audits pending): Theorem 58 in the strong form of the blind reconstruction, Corollaries 50 and 62. The proof is that of the blind reconstruction, because it is much shorter and gives more; the concavity is proved by hand (see above). The proof of A16 is a second, independent proof, and it gives the local form (S1). Theorem 49 is not in this paper; together with A7, A8, A10, A11 it belongs to a later paper on the equation V_φ = const.

**Independence.** Hostile auditor, blind reader and integrator are three different readers. The hostile auditor used own programs, and ran those of the constructor again. The blind reader saw the statements only; by a line search he also saw a few fragments of A5 and A9 about 3×3 matrices (disclosed in the report), nothing about 4×4 matrices. All checks were made by automated readers.

## Known and new

New as far as we can tell (30 December 2026, short searches). Credits: Harish-Chandra 1957, Itzykson and Zuber 1980, Dadok 1985, Cartan's classification of the symmetric spaces (tables in Helgason's book), the derivative principle, S. Bernstein's theorem on entire functions of exponential type, Brunn–Minkowski, Cauchy's formula.

## Status of N110

`partial`, unchanged. Open: general bodies, in ℝ³ and in every other dimension, also smooth bodies near the ball. For these the smallest missing step is the inequality κ_L ≥ c₀L^{-C₀}.

## Recorded (Part IV)

30 December 2026, 10:59 PT. Part IV was published in commit f5f771692 (10:29 PT); the paper `constant-maximal-sections-su4` is final since commit b514f15d8 (10:47 PT, two independent paper audits). Entered: `problems.yaml` (N110; its target stays `ball-chords-brightness`), `catalog/openness/D_convex.md` (P073-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and a dated note in `paper/constant-maximal-sections-symmetry/STATUS.md`. N110 stays **partial**, literature status STILL OPEN; no count changed.
