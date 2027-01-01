Curated by Paata Ivanisvili

# AUDIT: target `riesz-reflectionless-additions` (problems N047, N055, N060, N054; 29 December 2026, PT)

**Subject.** Four additions that are independent of each other. They were found by the literature search of this project (`catalog/recheck/sweep_2026_12_29_older/`) and collected in `constructor_A.md`. Part A: the maximum principle for the Riesz transform at s = 1 (N047). Part B: growth of reflectionless measures along a sequence of radii (N055). Part C: reflectionless measures with a continuous field for d−1 < s < d (N060). Part D: solutions with atoms of C(ν) = 0 (N054).

## Verdict: all four parts VERIFIED (hostile audit and blind reconstruction passed)

No fatal error was found in any part. The statement of Part C had to be corrected (see below); the corrected statement was proved by the blind reader.

1. **Part A (N047).** Let d ≥ 2. There is C = C(d) with θ_μ = sup_{x,r} μ(B(x,r))/r ≤ C sup_{supp μ}|R¹μ|, and therefore sup_{ℝ^d}|R¹μ| ≤ C′ sup_{supp μ}|R¹μ|, for all μ = ρ dm_d with ρ ≥ 0 continuous and with compact support. The constant is not explicit. For d = 2 the statement is classical.
2. **Part B (N055).** Let 1 < s < d−1, and let μ ≠ 0 be nice (μ(B(x,r)) ≤ Λr^s) and reflectionless. Then limsup_{R→∞} R^{−g}μ(B(0,R)) = ∞ (B1) for every g < s−1 if s ≤ 5 or s ≥ d−3 or d ≤ 19; (B2) for every g < 4 if s ≥ 5; (B3) for every g < (s+1)/2 if s ≥ max(3, d−7). (B4) is the inequality for the phases of Gamma functions that is used for d ≤ 19.
3. **Part C (N060).** Let d ≥ 2, d−1 < s < d, and let μ ≠ 0 be a *locally finite* measure with ∫(1+|x|)^{−s−1}dμ < ∞ whose renormalized field F is continuous on ℝ^d and 0 on supp μ. (C1) If F is bounded, then μ = c·m_d. (C2) If the growth condition (G) holds, then up to a rigid motion μ = c·m_d or μ = c·(x_d)_+^{(s−d+1)/2}dx. (C3) If μ is homogeneous, the same holds without (G).
4. **Part D (N054).** Let ν be a finite complex measure with the atoms m_j at z_j, C(ν) = 0 |ν|-a.e. and C_*ν ∈ L¹(|ν|). (D1) (𝒞ν(z))² = Σ_j m_j²(z−z_j)^{−2} for almost every z. (D2) ν(ℂ)² = Σ_j m_j²; if ν ≥ 0, then ν is 0 or a single atom. Compact support is not needed.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | a926d7b889a00a9a312260ff7bddbf7b | the audited text, all four parts (11:42 PT) |
| `blind_statements_A.md` | e375985257d8491c8c3e34bbd7e947cf | statements for the blind reader (11:43 PT) |
| `audit_hostile_AD.md` | 5c8a2034024fef560a3a2fc1261e2d48 | hostile audit of Parts A and D (11:44 to 12:33 PT) |
| `audit_hostile_BC.md` | a0788939b3ee42bf7ff7804a84029cf6 | hostile audit of Parts B and C (11:44 to 12:31 PT) |
| `blind_reconstruction_AD.md` | eccb53e39c33c8e76d9447ef18129733 | blind reconstruction of Parts A and D, level 1 (11:45 to 12:35 PT) |
| `blind_reconstruction_BC.md` | b1f6173301ac9c9ddf108ca370b605bc | blind reconstruction of Parts B and C, level 1 (11:56 to 12:44 PT) |

Both audits record the md5 of the constructor's text and of the statements given above. The programs are in `code_audit_AD/`, `code_audit_BC/`, `code_blind_AD/`, `code_blind_BC/`. Exact arithmetic is used in one place only, the polynomial inequality for (B4); it was done twice (rational polynomials with a Sturm count, and two computer algebra systems). All other computations are evidence only. All checks were made by automated readers.

## Checks, claim by claim

| Claim | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| A: density bound and maximum principle, s = 1, d ≥ 2 | VALID | PROVED, by a shorter route (Sections 0 to 6) |
| B1 for s ≤ 5 or s ≥ d−3 (Theorem A of the text) | VALID; fixes B-1 to B-5 | PROVED (Theorem B.9 with Lemma B.6(a), (b)) |
| B1 for d ≤ 19, B4 (Lemma 1) | VALID; exact arithmetic redone | PROVED (Lemma B.4, Proposition B.5, Lemma B.6(c)) |
| B2, B3 (Theorem A′ and Lemma 2) | VALID; fix B-3 | PROVED (Theorem B.9 with Lemma B.6(a), (d)) |
| C1, C2 | VALID WITH FIXES C-1, C-2, C-3 | PROVED under "locally finite"; C1 twice |
| C, second proof for bounded F without continuity (sketch) | gap in step (b); VALID WITH FIX C-4 | not examined |
| C3 (homogeneous measures) | VALID WITH FIXES C-1, C-5 | PROVED under "locally finite" |
| D1 | VALID | PROVED (Section 7) |
| D2 | VALID; compact support not needed | PROVED (Section 8), also without compact support |

## Corrections of statements

- **Part C (S-1, found by the hostile audit at 12:05 PT and independently by the blind reader).** In `blind_statements_A.md` the measure of C1 to C3 is "nice" (μ(B(x,r)) ≤ Λr^s for all balls). For d−1 < s < d this excludes m_d and the half-space measure, and by Jaye and Nazarov (II, Proposition 3.3) no μ ≠ 0 satisfies the hypotheses. The word has to be "locally finite". The blind reader proved C1 to C3 under the corrected hypothesis and did not use niceness, so the reconstruction counts.
- **Part B (S-2).** "Uniformly diffuse at infinity" is a separate hypothesis of Lemma 10.1 of Jaye and Nazarov (II); it holds for every nice measure.
- **Part A.** The bracket of A1 on what is known is not exact: for d−1 < s < d the source is Eiderman, Nazarov and Volberg (C^∞ densities); the inequality with the coefficient 1 in front of sup_{supp μ}|R^sμ| is Theorem E(a) of `paper/riesz-max-principle`.
- **Part D.** The atoms determine (𝒞ν)² and not ν (D3): the branch of the square root is not determined.

## Fixes required by the audits, and where they are carried out

RM = `paper/riesz-max-principle` (version 2), RG = `paper/reflectionless-growth` (version 3), RP = `paper/reflectionless-products` (version 18), PV = `paper/pv-cauchy-structure` (version 2).

| Fix | Content | Where |
|---|---|---|
| A1 | 0 ≤ φ ≤ 1 in formula (5) | not needed: RM takes the proof of the blind reader, which does not use (5) |
| A2 | definition of the class of limits, closedness, hypotheses of (4) | RM, Section 9: definition of limit measures and the lemmas after it |
| A3 | cut-off χ₁, transversal components, Fatou | not needed (the step was replaced by the virial identity (9.10)); all cut-offs of the new proof are written out |
| A4, A7 | sources for the known ranges and for (E); d = 2 is classical; exact list of what is open | RM, Sections 1.4, 8 and 9; sheet N047 |
| A5, A6 | remarks (a), (b), (c) and the "by-product" on AD-regular measures are sketches | not used anywhere |
| B-1 | approximation of general ν in the positivity step | RG, Proposition 14.9, Step 3 of the proof |
| **B-2** | **credit to S. Eilertsen (2001) for the positivity, and to Maz'ya and Plamenevskii for σ = 2** | RG: abstract, Sections 1.4 and 1.6, beginning of Section 14, references; sheet N055 |
| B-3 | two meanings of κ | RG, Section 14: κ is only the exponent of the field; the constant of the fractional Laplacian is c_σ |
| B-4 | diffuseness; cut-off of the field at its centre | RG, Section 14.3, Step 1 |
| B-5 | the pole at ξ = 0 for l ≥ 1 | not needed: RG works with the multipliers of the kernel, which have no pole |
| C-1, S-1 | "locally finite", not "nice" | RP, Theorem CF and Section 25; sheet N060, item (33) |
| C-2 | the one-dimensional step without items (17), (19) of the sheet | RP, Lemma 25.6: elementary argument on the line |
| C-3 | credits: Caffarelli, Ros-Oton and Serra (2017); Caffarelli, Salsa and Silvestre (2008); Bañuelos and Bogdan (2004) | RP, Section 25.7 and references; sheet N060, item (33) (without Bañuelos and Bogdan) |
| C-4 | second proof for bounded fields without continuity | checked by one reader only (the auditor's fix); not claimed; RP, Remark 25.13(d) |
| C-5 | the trace on the sphere is in the form domain | RP, Section 25.6, (2b) |
| D1 | credit to Melnikov, Poltoratski and Volberg, Theorems 2.2 and 2.6 | PV, Remark 11.2; sheet N054, (F) |
| D2 | compact support is not needed | PV, Proposition 11.1(c), (d) |
| D3 | "the atoms determine (𝒞ν)², not the branch" | PV, Remark 11.3(b); sheet N054, (F)(d) |

## Credits, all given in the papers (texts opened by the integrator are marked *)

- *J. Mateu, L. Prat, J. Verdera, Indiana Univ. Math. J. 60 (2011), Lemma 1: positivity of the symmetrized scalar kernels for s = 1; the paper says that the control of one component by the others was known to S. Semmes.
- L. Prat, X. Tolsa (2015), Main Lemma 3.1: the pointwise bound of the curvature for s < 1, model for the bound used here.
- *S. Eilertsen, J. Funct. Anal. 185 (2001), 342–366, Introduction (6), Section 5 (41) and the Remark at its end (read in a machine-read full text): the positivity for (0,2] ∪ [n/2−2, n/2) and the exact condition.
- *M. Melnikov, A. Poltoratski, A. Volberg, arXiv:0704.0621, Theorem 2.2 (the formula for measures without atoms) and Theorem 2.6 (positive measures).
- *B. Jaye, F. Nazarov II, Lemma 10.1; K. Bogdan, T. Kulczycki, M. Kwaśnicki (2008), Theorem 1 and Lemma 8.

## Which proof is printed

- **Part A:** the proof of the blind reader (shorter: the inequality with the factor 1/2 and the virial identity instead of the constructor's test functions).
- **Part B:** the multipliers of the blind reader (they need no analytic continuation) together with the localization of the constructor (one cut-off and an iteration instead of the blind reader's two steps).
- **Part C:** the proof of the blind reader.
- **Part D:** the proof of the blind reader, in the more general form that the hostile auditor suggested (S2 in Section 9 of his report).

## Reading by the integrator

The integrator derived every step of the four printed proofs again while he wrote them (until 16:03 PT), and he read the new sections completely a second time after the papers were built (until 16:38 PT). He found no error. He repeated the polynomial computation of (B4) in exact arithmetic (`paper/reflectionless-growth/code/gamma_phase_exact.py`), and he compared the formula for the multipliers in Section 14.2 with numerical integration in 8 cases (agreement to about 10⁻⁸; evidence only). This reading is not independent of the texts above and does not count as a check.

## Statements in the papers that go beyond the two checks

They were written by the integrator, or were checked by one reader only. The paper auditors should read them first. *(Added on 31 December 2026: both auditors of each paper have checked the statement on this list that belongs to it: all five are correct. On item 2 auditor 2 remarks that d = 22 can be added.)*

1. RG, Proposition 14.9: only the term l = 0 is kept for the lower bound (a shorter form of the audited step).
2. RG, Remark 14.23: every g < min{s − 1, s + 18 − d}; so for 20 ≤ d ≤ 28 a part of the open range is covered, and all of it for d = 20 and d = 21. This follows from Lemma 14.4(c). The blind reader has it; the hostile audit does not mention it.
3. RP, Proposition 25.3 (marked ‡ in the paper): for a diffuse measure with a continuous field "reflectionless" means "the field is constant on the support". The hostile audit has the argument for product measures (fix C-2).
4. PV, Proposition 11.1(a), (b): the formula with the term 2𝒞(C(ν)ν) and the equivalence. The hostile auditor states it (S2); the blind reader proved the direction from the solution to the formula.
5. RM, Theorem F, last sentence: the maximum principle at s = 1 for finite measures with compact support and ν(B(x,r)) ≤ Λr^β, β > 1, for instance on round m-spheres, m ≥ 2. It follows from Part A by mollification.

## Status after this target

The four problems stay partial; the status is decided by the coordinator and by independent readers. N047: open for 4/3 + η_d ≤ s < d − 1. N055: Question 10.4 (all large R) is not touched; the version for a sequence of radii is open for s = 2 (d ≥ 4) and for 8 ≤ s < d − 7 (d ≥ 20). *(Added on 30 December 2026: the answer is yes for all d ≥ 3 and all s ∈ (1, d − 1), integer or not, see `targets/riesz-growth-remaining-orders/AUDIT.md`.)* N060: the full description is open, in particular for measures with a discontinuous field. N054: the solutions with atoms for which C_*ν is not integrable are open. The new parts of the four papers have not yet had a paper audit. *(Added on 31 December 2026: each of them has had two paper audits, and the four papers are final since 29 December 2026: `paper/riesz-max-principle`, version 2, 17:38 PT; `paper/reflectionless-growth`, version 3, 17:41 PT; `paper/reflectionless-products`, version 18, 17:44 PT; `paper/pv-cauchy-structure`, version 2, 17:45 PT.)*
