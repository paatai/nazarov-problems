Curated by Paata Ivanisvili

# AUDIT — target `two-weight-tests-2` (N017; 22 December 2026, PT)

## Object
σ, w: positive locally finite measures on ℝⁿ (common point masses allowed); 1 < p < ∞, s > 0; k: a kernel with values in ℝ^m, |k(x,y)| ≤ C_0|x−y|^{−s}, with a scale invariant modulus of continuity. Local tests: the output on a cube R of the truncated operators applied to 1_R, and the dual tests. Claims of `constructor_A.md`:
1. **Theorem 1.** If |k(x,y)| ≥ c_0|x−y|^{−s}, the one-tailed A_p conditions (integrals over the complement of the cube) follow from the two local tests.
2. **Theorem 2.** For k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−s} with continuous Ω this holds for all σ, w if and only if Ω has no zero.
3. **Theorem 3.** For doubling measures ellipticity in one direction is enough, and each of the two local tests alone gives the A_p condition.
4. **Corollary 4, conditional on Theorem 3.1 of the unrefereed preprint arXiv:2612.32079v1** (called (H); used through `targets/two-weight-t1-corollaries`, Theorem C): for p = 2, doubling measures and smooth Stein elliptic kernels, for example one Riesz transform, the two local tests on indicators of cubes alone characterize boundedness.

Theorem 1 answers one of the open questions on the sheet N017 (n ≥ 2, arbitrary measures: do the local tests on cubes imply the A_2 conditions?).

## Files
- `constructor_A.md`: md5 7c488e1d4b13495f5b8ad2134e6c257f (10:14 PT; frozen, the audited version; errata below).
- `audit_hostile_A.md`: md5 a5acba7bc4cc3259458f61e29ac65856 (final, 11:10 PT).
- `blind_statements_A.md`: md5 825265a867afb723dedfa0690f53e796 (statements only); `blind_hints_A.md`: md5 0b0947a1ee59b8436536632102d07506 (not opened by the blind reader).
- `blind_reconstruction_A.md`: md5 3ca77ac21042299a118404f70cc99862 (final, 11:59 PT; level 1). The version recorded here first was that of 11:37 PT (md5 bc6a64cf167879a93c78eb9dd9fb089f). Changed since then by its author: four small points in the proofs (each component of g_0 separately and left-continuity of N in Lemma 1; cubes in place of boxes; the factor m in place of √m; the iteration for doubling measures), one more numerical test, the literature section. No claim changed.
- `code_A/`, `code_audit_A/`, `code_blind_A/`: numerics, evidence only.

## Verdicts
| Claim | Hostile audit A | Blind reconstruction A (level 1) | Depends on (H) |
|---|---|---|---|
| Theorem 1 | VALID | VALID, own proof | no |
| Theorem 2 | VALID | VALID, own proof (another example) | no |
| Theorem 3, with each single test | VALID | VALID, own proof | no |
| Corollary 4 | VALID as a conditional statement | VALID as a conditional statement | yes |

*The two proofs of Theorem 1 are different.* `constructor_A.md`: a compactness lemma at one point, then an iteration over cubes in which the exceptional points lie in one cube of half the size, and for the tails a decomposition of 1_Q into 3ⁿ cubes that contain a given point. Blind reconstruction: a compactness statement for pairs of separated cubes, with a separate lemma for measures whose mass lies in a thin layer at the boundary of a cube, then a descent to smaller scales near ∂Q, and for the tails a comparison of one large cube with small cubes around x. Common to both: the truncations separate the spheres around a point, and 2ⁿ cubes with alternating signs isolate a point of a sphere.
*Third reading.* The recorder, who is also the author of hostile audit A, read the blind reconstruction line by line before recording (its Sections 1–7): no error found.
*Numerics.* The test in `code_blind_A/null_space.txt` (no truncations, densities constant on grid cells) does not contradict F3 below, where the measure lives on two lines.

## Errata to `constructor_A.md` (required by the hostile audit; none touches a proof)
- **F1 (Section 8, credits).** Add: C. Liaw, S. Treil, Rev. Mat. Iberoam. 29 (2013), no. 1, 53–74 (arXiv:1010.6184), Theorem 5.1 (norm inequality ⟹ A_p condition for convolution kernels without zeros, no common point masses); M. T. Lacey, E. T. Sawyer, I. Uriarte-Tuero, Anal. PDE 5 (2012), no. 1, 1–60 (arXiv:0807.0246v8), Lemma 2.19 (the same for families of kernels without a common zero direction); E. T. Sawyer, B. D. Wick, Math. Z. 303 (2023), 81, and correction 307 (2024), 40 (arXiv:2207.14684v2), Lemma 37 (doubling measures, global tests); M. Alexis, J. L. Luna-Garcia, E. T. Sawyer, arXiv:2309.03743v2, Theorem 4 (doubling measures, gradient elliptic kernels, global tests on Haar functions). Two further results from the *norm* inequality, found by the blind reader: M. Alexis, J. L. Luna-Garcia, E. T. Sawyer, I. Uriarte-Tuero, arXiv:2308.15739, Proposition 30 (doubling measures, quadratic A_p condition); D. Cruz-Uribe, J. MacLellan, arXiv:2004.08988, Theorem 1.3 (weak type inequality, one measure doubling in one direction).
- **F2 (Sections 8 and 10).** The statement cited as Theorem 1(1) of arXiv:2211.01920 has this number in versions 1–4; in versions 5 and 6 it is Theorem 2(1).
- **F3 (Section 2, remark after Lemma 1; not used in any proof).** The example does not show that the truncations are needed: f changes its sign across the coordinate axes, so no kernel of the class and no measure ν ≥ 0 satisfy κν = f du dv. Correct example: n = 2, κ(y) = −1/(πy²) (Beurling–Ahlfors), ν = |y|²·(length on the two coordinate axes in [−1,1]²). Then κ|y|² = −1/π on the horizontal and +1/π on the vertical axis, so ∫_Rκdν = 0 for every square R ∋ 0 in [−1,1]², but ν ≠ 0 off the origin. So the conclusion of the remark is true.
- **F4 (Section 10, text for the sheet).** Replaced by the text on the sheet: other letters for the two tests (on the sheet 𝒯 is their sum); relation to Theorem 2(iii) of the sheet; signs, null boundaries and the case of two far apart exceptional points in the short proof; the remark that for real-valued kernels and n ≥ 2 Theorem 1 is elementary, because k has a constant sign.
- **F5 (Section 7).** "The T1 theorems for doubling measures that we found in the literature have a Muckenhoupt condition as a separate hypothesis" is true only for *local* tests; read "the T1 theorems with local tests for doubling measures".
- *Not audited:* the comment to (O1) in Section 7 ("not checked in detail"). It is not on the sheet.

## Known and new
- *Known, p = 2:* Theorem 1 for the Hilbert transform (Sawyer, arXiv:2302.13920v14) and for the vector of Riesz transforms (Li–Shen–Volberg–Wick, arXiv:2612.32079v1, Lemma 2.1); for n = 1 and general non-degenerate kernels it is in `targets/two-weight-t1-corollaries`. Necessity of the A_p condition from a *norm inequality*, from *global* tests or from tests with output in the *tripled* cube: F1 and arXiv:2211.01920. Corollary 4 with A_2 as a further hypothesis: `targets/two-weight-t1-corollaries`, Theorem C; stated as a conjecture in arXiv:2309.03743v2, Section 5.
- *New as far as we can tell:* Theorem 1 for general non-degenerate (vector-valued or complex) kernels in dimension n ≥ 2, all p; the converse in Theorem 2; Theorem 3 from local tests, and from one of them; Corollary 4 (conditional).
- *Literature line added at the recording:* W. Cao, S. Li, M. Zhou, arXiv:2612.29007v1 (17 December 2026, unrefereed): the two-weight L² problem for the Bergman projection of the disc, a degenerate kernel. Theorems 1.1, 1.3, 1.4 were read in the full text; the proofs were not checked. The wording proposed in `catalog/recheck/sweep4_B.md`, 1.2, was corrected: Theorem 1.1 uses global tests alone, but the local tests of Theorem 1.3 need a condition on the Berezin transforms in addition.

## Not recorded
Section 8 of `audit_hostile_A.md` has four additions by the auditor, with proofs: O1 (one doubling measure is enough), O2 (for general measures both tests are needed), O3 (punctured and two-sided A_p conditions), O4 (for doubling measures global Haar tests on one dyadic grid imply A_2 for every Stein elliptic kernel, a question in arXiv:2309.03743v2, Section 5). **No second reader has checked them; they are not on the sheet.**

## Open
Whether for n ≥ 2 and arbitrary measures the two tests on indicators characterize boundedness for every non-degenerate kernel (for the vector of Riesz transforms they do, by the preprint); degenerate kernels and arbitrary measures (one Riesz transform); a characterization for p ≠ 2; explicit constants in Theorems 1 and 3 (the proofs use compactness); a refereed proof of (H). **Note of 30 December 2026, 02:04 PT:** (H) has a new complete proof now, for all pairs of locally finite measures (it does not rely on results of the preprint but takes several ideas from it; `targets/two-weight-general-kernels/AUDIT.md`; hostile audit and blind reconstruction passed); Corollary 4 is therefore unconditional.

## Recorded
Sheet N017 (partial; literature status PARTIALLY SOLVED, unchanged), 22 December 2026, 11:47 PT: new Theorem 3 (Theorems 1–3 of this target); Theorem 1(c) now without A_2 for Stein elliptic kernels (Corollary 4, conditional on (H)); credits F1, F2; the literature line on the Bergman projection; "What remains open".
