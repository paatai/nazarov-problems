Curated by Paata Ivanisvili

# First reader's check: N113 in every dimension

**VERDICT: CONFIRMED (all n ≥ 3).** Theorem 1.1 of the text answers N113 with yes: an origin-symmetric convex body K in R^n, n ≥ 3, whose surface area measure has a density proportional to vol(K ∩ θ^⊥)^{n+1} is an ellipsoid. I found no gap and no wrong step.

- Every lemma, inequality and constant was re-derived by hand.
- Every scalar check of the paper was recomputed with rigorous arithmetic by programs written from the printed text. No threshold fails.
- For 23 ≤ n ≤ 57 the text needs numerical witnesses that are only in the author's archive, and the archive is not public. I found my own witnesses and verified them, so nothing is missing for these dimensions.
- This supports SOLVED (answer: yes) for N113, by a preprint that is not refereed.

Text: Shihao Shao, *Affine entropy and the eighth problem of Busemann and Petty*, arXiv:2612.41857v1. Checked on 29 December 2026 without knowledge of the other reader's opinion. Programs, witnesses and outputs: `code_deep_check_N113_A/`. Numbers in brackets are those of the text.

## 1. Comparison with N113

- **Equation.** (1.1) reads dS_K/(nκ_n) = c z_K^{n+1} dσ with z_K = vol_{n−1}(K ∩ u^⊥)/κ_{n−1} and σ a probability. This is equation (2) of N113 with C = c/κ_{n−1}^{n+1}. It is an equality of measures, that is, exactly the weak sense quoted on our sheet.
- **Class.** All origin-symmetric convex bodies with interior points, n ≥ 3, n = 3 included. There is no hypothesis on smoothness, position, symmetry or closeness to the ball.
- **Regularity.** It is derived, not assumed. The right side is a positive Lipschitz function, so K has a C^{2,α} boundary of positive curvature (Caffarelli). This is used once, for the determinant formula before (3.5).
- **Linear images.** The rule c → c·|det P|^{1−n} was re-derived and agrees with our sheet.

## 2. The proof in short

For a body D let 𝔞(D) ≥ 0 be the affine entropy deficit (0 only for ellipsoids). Put a = 𝔞(K) and b = 𝔞(IK), where IK is the intersection body.

1. The equation forces b to be large. By Minkowski's inequality with the test body (IK)° and a one-sided inclusion in a centroid body, b ≥ (10/(1+g_n) − 1)a for n ≤ 474, and (3.9) for n ≥ 475. Here the inequality J ≥ 5A of Proposition 2.2(ii) enters.
2. For every symmetric body, b is small. After a suitable linear map the density ρ_K^{n−1} has no harmonic of degree 2. A Gaussian transport argument then bounds b by the energies of the odd components of a vector field (Proposition 9.2).

| dimension | what gives the contradiction | inputs from 2026 |
|---|---|---|
| 3–22 | Lemma 5.2 against the volume bound (2.8) | Kipp–Milman |
| 23–46 | sections alone: Sections 5–7 with d_n = 0 | also Letwin |
| 47–52 | b > 3.37 (sections) against b < 3.20 (harmonics) | also Balasubramanian–Kasiviswanathan |
| 53–474 | b/a ≥ L_n^ent against b/a < L_n^ent − 0.12 | all three |
| ≥ 475 | Theorem 1.2, b/a ≤ 0.70·475/n, against (3.9) | all three |

## 3. What was re-derived by hand

All of Sections 2–12 and Appendices A–C, line by line. The points where I looked hardest for an error:

- **Lemma 3.1, Proposition 3.2.** Both directions of (3.3); x ≥ 1/M from the double cone; the two uses of log δ in (3.10); the change of position before (3.9).
- **Lemmas 5.1, 5.2.** Signs and size of the multipliers of the cosine transform; the exact identity behind F_n.
- **Lemma 6.1.** The sign patterns −,+,− and +,−,+,−, also when one support is longer than the other.
- **Section 7.** The entropy bound for a whole group of directions (7.4); the optimal D in (7.6); the exponential comparison behind (7.8); the direction of the substitution m ≥ 1 − R_*²(1−q) in the final bound.
- **Lemma 8.1.** The maximum is interior; the two moment comparisons for D_f; the exact remainder in (8.3).
- **Section 9.** Lemma 9.1, including the part of angular degree one that may remain in N; the completed squares; the first-contact argument of Lemma 9.3.
- **Section 10.** The equal coefficients of the inputs j−1 and j+1; the heat recursion; the multipliers (jη_{j−1})² of the odd kernel; concavity of 1/ψ.
- **Appendix A.** (A.1), the rearrangement in (A.2), the fixed point argument for the position, (A.3)–(A.4).
- **Appendix B.** Lemma B.1 (separate Poincaré constants for even and odd functions) and Lemma B.2. The bound for M_4 is used before A_4, so the recursion is not circular.
- **Section 12.** Every power of n, and why each end point test at n = 475 continues to larger n.

Only read, not written out again: the standard approximation arguments (Step 4 of Proposition 9.2, continuity in the position argument of Appendix A, smooth domains in Lemma B.1, heat regularization). I find them complete.

## 4. External theorems, compared with the originals

- **Kipp–Milman**, arXiv:2611.41211v1, (2.1), (2.2), Lemma 2.2, Appendix A.1. Statement as used. The identity I − P = 𝓛τ + Q was re-derived. Their Lemma 2.1 gives a second proof of the position in Proposition 2.2(iii).
- **Letwin**, arXiv:2607.24164v1, Theorem 1.2: Var(XᵀMX) ≤ 8 tr M² for isotropic log-concave X and every symmetric M. Same constant as used. I read the whole proof, re-derived its two steps (E tr(BHBH) ≤ 2 tr B² and the H^{−1} step) and find it right. Two of its inputs were compared with the originals and agree: Klartag, arXiv:1309.2767, assumption (1); Barthe–Klartag, arXiv:1907.01823, Proposition 10.
- **Balasubramanian–Kasiviswanathan**, arXiv:2610.07728v3, (2.5), (2.6), Theorem 3.2: c_d² ≤ (121/4)(223/10)^{d−3}. This gives exactly L_j in (2.2). I read and re-derived Sections 2.2 and 3, with the third-moment identity quoted there, and find the proof right. The scalar criterion of their Proposition 3.1 was certified for the three degrees that are used (3, 4, 5). Their Poincaré bound, the main result of that paper, is not used.
- **Artstein-Avidan–Klartag–Schütt–Werner.** Only motivation. Sign and normalization agree (their inequality is J ≥ 0). The stronger J ≥ 5A is proved in the text.
- **Regularity.** Böröczky–Figalli–Ramos, manuscript of 13 May 2026, Theorem 9.2.6: positive Hölder density with centroid 0, conclusion C^{2,α}. Covers what is used.
- **Busemann's intersection inequality.** (2.3) is inequality (1) of Litvak–Zaporozhets, arXiv:2007.06743, for hyperplanes.
- Minkowski, Blaschke–Santaló, Cauchy, Busemann's convexity theorem, Brunn–Minkowski, Prékopa, Caffarelli's contraction theorem, Brascamp–Lieb and the Bochner formula with Neumann condition are used in their standard form. I did not look up their sources.

## 5. Finite verification

The DOI 10.5281/zenodo.25621925 was not registered when I tried it (29 December, 09:06 PT). Everything below is independent of the author's programs.

| check | range | status | room |
|---|---|---|---|
| constants 5, 3.2 and .18933 of Proposition 2.2 (Appendix A) | all dimensions | reproduced rigorously | sup J = .18146 < .1815 |
| g_n < 4; constants of (3.9) | n ≤ 474; n ≥ 475 | reproduced rigorously | g_474 = 2.788; 2.977 < 3.1, .576 < .58 |
| Lemma 5.2, (5.7), three rows | 3–52 | reproduced rigorously | least at n = 22: .04963582 < .04992940, as printed |
| nB_n > 2; B_n < 2.15 | n ≤ 474; 23–57 | reproduced rigorously | B_57 = 2.060 |
| (6.2) | 23–474 | reproduced rigorously (exact rationals) | least 2.0·10⁻⁴ at n = 98 |
| (6.3), (7.3), (7.7)–(7.9) | 23–57, and 1−γ ≤ .004 for 47–52 | reproduced rigorously with my own witnesses | bound ≤ −6·10⁻⁴ |
| (8.4), (9.9), Appendices B and C, Proposition 4.2 | 47–474 | reproduced rigorously | least at n = 53: 2.0992 < 2.2541 − .12 |
| Section 12 | n = 475, and all n > 475 by monotonicity | reproduced rigorously | .638 < .70 |
| (2.2) for degrees 3, 4, 5 | all dimensions | certified rigorously | |

- **Reproduced only numerically:** nothing. **Failed thresholds:** none.
- **Not reproduced:** the author's certificate files and program logs, because they are not public.
- **Witnesses for Section 7.** Found by linear programming: 134 intervals for 1−γ and 717 for q, of which 353 use (7.8). The text reports 194 and 1005 with another choice of cells. The one row printed in the text (n = 23) was certified as well; its bound is −.189. A second program with dense grids agrees on all 717 cells.
- **Printed tables.** The values of r_*, λ and the bounds for b at n = 47–52, the two numbers at n = 53, and the six constants at n = 475 agree with my values to all printed digits.

## 6. Tests on special bodies (floating point; they certify nothing)

No violation of any inequality.

- **Proposition 2.2.** On the line the smallest J/A I could reach by minimization is 5.289, so the constant 5 is right and nearly best possible. The other two quotients stay below .132 (claim .18933) and 2.43 (claim 3.2).
- **(A.1)** for radial targets in R², R³, R⁶: both sides agree to 10⁻⁴ or better.
- **Sections 3 and 5**, 126 bodies of revolution, n = 3–57: all bounds hold. The double cone and the cylinder give equality where they should.
- **(7.4), (7.6), (7.8)** for 1080 groups of directions in the ball, cube, cross-polytope, products and cylinder: left/right at most .45, .40, .53. In Lemma 6.1 the cube and the cross-polytope give equality.
- **Odd field components** (cylinders, cones, l_p-type bodies, truncated balls, n = 47–474): at most 2.3 % of the directional bounds and 8.7 % of the total bounds.
- **Lemmas 10.1 and 10.2, Proposition 9.2** with the true moments, row integrals and energies: left/right at most .68, .60 and .48.
- **Theorem 1.2** at n = 475 (bound .70): b/a ≤ 10⁻⁴ for bodies of revolution, 9·10⁻⁶ for the cube, 1.3·10⁻⁴ for the cross-polytope. The true contraction seems to be of order 1/n², so .70·475/n is very generous.

## 7. Where the proof has least room

- **n = 46, 47 in Section 7.** The determinant comparison is tightest there. My certified bound is −6·10⁻⁴. With very short cells it improves to about −6·10⁻³ and −9·10⁻³, so the room is real but small. In all other dimensions the certified bound is below −4·10⁻³.
- **The constant 5 in Proposition 2.2(ii).** Every dimension uses it. At n = 53 the argument still works with 4.9 and fails with 4.8, while on the line, numerically, no constant above 5.29 is possible.
- **n = 22.** The 0.6 % room in (5.7) is not critical: n = 20, 21, 22 also follow by the method of Section 7, with one cell each (certified; blocks "extra" of the witness file).
- **Unrefereed inputs.** For n ≥ 47 the proof needs the bound of Balasubramanian and Kasiviswanathan. It is the longest external argument, and the one a referee should look at first.

## 8. Small omissions, with the missing line

None affects the proof.

- **Witnesses.** For 23 ≤ n ≤ 57 the text prints one certificate row only, so the proof cannot be checked from the text alone. The archive should be made public; `certificates_section_7.txt` fills the gap.
- **(7.8)** uses C·d̄² ≥ C(2ud̄ − u²), which needs C ≥ 0. This is not said. C lies between .48 and .50 for 23 ≤ n ≤ 57.
- **Inequality before (7.2)**, with ε: no reason is given. For s ≤ c_* it says d_{n+2}(s)/d_n(s) ≤ τ + ε; the quotient increases and the bound holds at c_*. For s ≥ c_* it says (s−1)²(1+n(s+1)) ≤ εD_n(s); the quotient of the two sides decreases for n ≥ 5, and ε is chosen for s = c_*.
- **Lemma 3.1** uses that L = e^a IK is convex, because h_{L°} = 1/s. This is Busemann's convexity theorem, which Section 2.2 mentions only for Section 9.
- I found no typing error that changes a formula, and no wrong cross-reference.

## 9. Dates, disclosure, earlier results

- **Submitted** on 24 December 2026, 23:01 PT (25 December, 07:01 UTC). Only v1 exists on 29 December; no journal reference and no withdrawal.
- **Disclosure.** Automated assistance is disclosed by the author, for ideas, derivations (mainly the quantitative estimates) and writing. The author states that all proofs were checked and takes full responsibility.
- **Known before, for general bodies:** n = 3 (Ryabogin, Tatarko, Yaskin and Zvavitch, 22 December 2026, cited in the text; also our Theorem 1); n = 4, 5, 6 (our sheet, computer-assisted); n ≥ n₀ with n₀ not computed (our Theorem 3, and earlier a proposed proof of Vázquez, 14 December); bodies near the ellipsoids in every dimension (Alfonseca, Nazarov, Ryabogin and Yaskin, 2021).
- **New:** all dimensions 7 ≤ n < n₀, one argument for all n ≥ 3, and Theorem 1.2 for all symmetric bodies in dimension n ≥ 475. The text does not mention our results or those of Vázquez.

## 10. Not checked

- The sources of the classical theorems named at the end of Section 4.
- The author's program, certificate data and run logs.
- The historical remarks in the introduction of the text, and the parts of the two 2026 preprints on Poincaré constants that are not used.

Written on 29 December 2026, 11:15 PT, by an automated reader of this project.
