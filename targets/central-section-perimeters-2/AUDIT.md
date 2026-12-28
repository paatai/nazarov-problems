Curated by Paata Ivanisvili

# AUDIT — target `central-section-perimeters-2` (N115; 22 December 2026, times PT)

Problem: N115 (Gardner, *Geometric Tomography*, Problem 7.6, two bodies; Alfonseca–Nazarov–Ryabogin–Yaskin 2023, §7, Problem 4): do equal perimeters of all central sections force two origin-symmetric convex bodies in ℝ³ to coincide? Related: N114 (constant perimeters), which is not touched.

> **Note of 28 December 2026, 13:43 PT.** D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, arXiv:2612.37613v1 (submitted on 22 December 2026, 10:06 PT), announced for every n ≥ 3 two non-congruent origin-symmetric convex bodies in ℝⁿ with equal surface areas of all central hyperplane sections. The proof is Theorem 3 of a second preprint, Hexagon 2612.06353v1 (23 December 2026; read, not checked line by line). Like constructor A it uses variations with the factor cos 4φ of a long cylinder with a bent side, a determinant that changes its sign, and a degree argument. The result of this file (n = 3) was recorded on 22 December at 06:34 PT.

## Claim (constructor A)
`constructor_A.md`, md5 5dd7358867eaae64d3d3e33e6ea75544 (04:40 PT, frozen); with the section "Errata after the audit" appended: md5 fc09eb04138bbc0236feb6e4db0fd3e3. `code_A/` is evidence only. Note on N114: `NOTE_N114.md` (no theorem).
- Theorem 1(a): an origin-symmetric convex body K₁ with C^∞ boundary of positive curvature and a rotation U with UK₁ ≠ K₁ such that all central sections of K₁ and UK₁ have equal perimeters.
- Theorem 1(b): such bodies K₁, K₂ with K₁ of revolution and K₂ not of revolution.
- Uncountably many pairs in both cases, arbitrarily close in C^m.

## Verdict: VERIFIED — N115 is disproved (the answer to the question is NO)

| Check | File, md5 | Time | Result |
|---|---|---|---|
| Hostile audit A | `audit_hostile_A.md`, 26f6b5d942326773ae03f4ec4231aca9 | 05:32 | all claims VALID, no required fix; 13 additions and corrections of wording; novelty: new as far as we can tell |
| Blind reconstruction A (level 1, no hints) | `blind_reconstruction_A.md`, final version c3412beb69cfc2ac76fd6a97b6faa53a (06:41; see "Final version" below). Recorded was 1de583d770d3c524d575212367cdf0e6 (state of 06:34; since 06:27 only two estimates in Section 5 were written out and Sections 8, 9 added) | 06:27 | all claims VALID, no correction of the statements; own complete proof by another route |
| Hostile audit B | `audit_hostile_B.md`, b980334dbf8631df3e3e7671de23df1a | 06:47 | all claims VALID, no gap; seven small points (F1–F7), none in the proof of the theorem; novelty: new as far as we can tell. Added to this table after the record |

*Hostile audit A.* Every formula recomputed by hand; two further critical readings of the file alone (Sections 1–4, 7.3, 9.1, 10; Sections 4–9), both without an error. Own programs (`code_audit_A/`): a pair K₁ (of revolution, aspect ratio 3), K₂ (not of revolution, convex) at relative distance 10^{−3} found from the statement only, perimeters equal up to 6·10^{−14}, exponential convergence in the resolution; the two relations at the spherical ends (Lemma 8.1), the limit c → ∞ (Lemma 9.2), and the coincidence of the zero of the 2×2 determinant with the singularity of the full mode-4 operator (c = 5: w = 0.40085 and 0.40084) confirmed. Later (05:56 PT) the wording of Hamilton's Theorems II.3.1.1 and III.1.1.1 was compared with quotations in the literature: the hypotheses are the ones used in Proposition 3.1.

*Blind reconstruction A.* Written from `blind_statements_A.md` only. Differences from the constructor's proof: (1) radial functions; after an integration by parts along the circles ρ ↦ per_ρ is real-analytic from H^k to H^{k+1/2}, with a derivative that is Fredholm of index 0 between these spaces, so the implicit function theorem in Banach spaces replaces the theorem of Nash and Moser; (2) the path consists of long ellipsoids of revolution (semi-axes 1, 1, √(1+N²)), changed by the relative amount tN^{−2} in a zone near the equator, instead of cylinders with spherical ends; (3) for the ellipsoid the kernel of the mode 4 is symmetric in suitable variables, and the regularity at the poles becomes a 2×2 matrix 𝒲(t) with N^{10}det 𝒲(t) → c·t, c ≠ 0; (4) part (a) of the statement is deduced from part (b).

*Third reading (recorder, 06:28–06:34 PT).* The reconstruction was read line by line; it is complete. The two steps in question are proved, not only computed. (i) Proposition 12: the limit N^{10}det 𝒲(t) → −½m₀(Q₀)²m₁(Q₁)I(g)·t is derived with error terms from Lemma 9 (uniform inversion of the Volterra operator in a weighted norm), Lemma 10 (∫f̂₁ = 0 and ∫z²f̂₁ ≠ 0 by the Laplace transform) and Lemma 11 (comparison with the cylinder); c ≠ 0 by the choice (6.1) of g. (ii) The parity count: the splitting of Lemma 8 has the Schur complement 𝒲(t); only finitely many modes are singular somewhere on the path; for the largest n with odd parity all multiples have even parity (Proposition 5); the end points are chosen outside a countable set. An independent program (not stored) gave for one g the slope of N^{10}det 𝒲(t): 0.0189, 0.0135, 0.0121, 0.0118 for N = 8, 16, 32, 64, against the predicted 0.0117, and the value at t = 0 tends to 0.

*Final version of the blind reconstruction (compared with the recorded one on 22 December 2026, 21:56 PT).* The statements and the course of the proof are the same. One estimate is stronger: in (3.2) it is now |∂_T e_t| ≤ c/(1+T)² instead of c/(1+T). Proposition 12 needs the stronger form, because the bound for ∂_{v*}E₁ contains the term T∂_T e_t, which has to be O(δ) for T of the order 1/δ. The final version proves (3.2) and writes out this step. Both were derived again for this note and are correct: with q₁ = O(δt) and q(T) = (1+q₁T/(1+T))^{−3/2} − 1 one has q/T = q₁h(q₁T/(1+T))/(1+T), h analytic, so (q/T)′ = O(δt(1+T)^{−2}). The other changes are a sentence on notation, the reason for |Q| ≤ cZ^{−2} on the cylinder, one more numerical test, and the literature.

## Fixes
None required. The points of Section 4 of the audit are appended to `constructor_A.md` as "Errata after the audit" (justifications of one or two lines, two numerical values, wording of credits).

*Points of hostile audit B.* F2–F6 are settled by these errata and by the sheet. F1 (the path of bodies is changed a little before the parity argument) and the first half of F3 (Yaskin's theorem is uniqueness within the class of polytopes) are on the sheet. F7: "uncountably many pairs" is trivial by dilation, and the proof gives more: no two of the pairs are dilates of each other, because Γ_τ(e₃) does not depend on τ. This is Theorem 1(a) of the paper, and the sheet says it for (a) since 22 December 2026, 20:11 PT.

## Known and new
- Known: the question (open according to Gardner's update of 14 September 2026); uniqueness for polytopes (Yaskin 2010), for C¹ star bodies of revolution (Howard–Nazarov–Ryabogin–Zvavitch, unpublished, as reported), infinitesimally at the ball (Rusu 2008), in C² near the ball (this project, `targets/central-section-perimeters`); counterexamples without symmetry (Ryabogin–Yaskin 2013).
- New as far as we can tell: Theorem 1. A related method (weighted circle transform, tame right inverse) for another question: Z. He, unrefereed manuscript, 7 December 2026, doi:10.5281/zenodo.24913750.

## Open
Constant perimeters (N114); convex bodies close to the ball only in the Hausdorff metric; ℝⁿ, n ≥ 4 (intrinsic volumes V_i of k-dimensional central sections, i < k).

## Record
Sheet N115 (new Section 3; "Previous results" corrected), sheet N114 (one cross-reference), `catalog/openness/D_convex.md` (one dated line in the block P137-Q4), index entry N115: progress full, result disproved. Papers: `paper/section-perimeters-nonuniqueness` (final, passed two paper audits), `paper/central-section-perimeters` (earlier results; version 1.1 has a dated note).
