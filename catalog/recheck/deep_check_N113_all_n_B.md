Curated by Paata Ivanisvili

# Second reader's check: N113 (the eighth Busemann–Petty problem) in all dimensions

**VERDICT: CONFIRMED (all n ≥ 3).** Every origin-symmetric convex body in ℝⁿ, n ≥ 3, that satisfies equation (2) of N113 in the weak sense is an ellipsoid. I found no gap and no wrong step. Theorem 1.2 (a(IK) ≤ 0.70·(475/n)·a(K) for all symmetric convex bodies, n ≥ 475) is confirmed as well.

**Finite verification: every check was reproduced rigorously** (exact rationals or ball arithmetic) with programs written from the printed description and with my own witnesses. The author's archive is not public, so nothing was taken from it.

**What the verdict rests on, besides classical theorems:** three unrefereed preprints of 2026. I read the proofs of the statements that are used and find them right (section 3). Dimensions 3–22 need only the first of them (Kipp–Milman, elementary), dimensions 23–46 also the second (Letwin), dimensions 47–474 all three. For n ≥ 475 the text uses all three, but the third can be replaced by a classical bound (end of section 3).

This supports SOLVED (answer: yes) for N113, with the remark that this text and its three inputs are unrefereed.

Text checked: Shihao Shao, *Affine entropy and the eighth problem of Busemann and Petty*, arXiv:2612.41857v1 (25 December 2026; automated assistance disclosed by the author). Numbers of equations and lemmas are those of the PDF. I did not read the report of the first reader or the sweep folders of 29 December.

## 1. The logic, read from the end

Notation: a = a(K) ≥ 0 is the entropy deficit (1.2), an affine invariant that is zero only for ellipsoids; b = a(IK); A = e^{−b}. For a solution with a > 0 the text needs:

| n | what must be true | rests on |
|---|---|---|
| 3–22 | Lemma 5.2 with A₀ = A_min(n) contradicts (2.8) | §§2, 3, 5 only |
| 23–46 | a < a_*(0) = 0, impossible | (6.2) for 1−γ ≥ .026; determinant comparison (7.3) for 0 ≤ 1−γ ≤ .026 |
| 47–52 | b > 3.37 against b < 3.20 for a ≤ a_* | (7.3), then (6.3) at k = .996; harmonic part |
| 53–474 | b ≥ L·a against b < (L−.12)·a, 0 < a ≤ a_*, L = 10/(1+g_n) − 1 | (3.8); (6.2), and (7.3) for n ≤ 57; harmonic part |
| ≥ 475 | b ≥ 5a/(4.1+.58 log s) against b ≤ .70 a/s, s = n/475 | (3.9), Theorem 1.2 |

The ranges in (4.2) cover 23–474 without holes. The section argument and the harmonic argument use different linear positions of K; only a and b are carried from one to the other, and both are invariant. No circularity: the bound for M₄ comes from the heat estimate with A₀,…,A₃ and is then used for A₄. For 3 ≤ n ≤ 22 the whole proof is short: Sections 2, 3, 5 and a table of 20 numbers.

## 2. Analytic part: re-derived by hand

- **(a) Geometry.** Lemma 3.1 (T ⊆ γΓT, the mixed volume minimum, both bounds on p), the double cone bound h_K s ≤ M, the determinant det∇²(‖y‖²/2) = Πκ'ᵢ/h^{n+1}, the logarithmic moment (3.4)–(3.6), Proposition 3.2. The two occurrences of log δ are independent: one comes from Minkowski's inequality for K, the other from vol(T°) ≥ γ^{−n}. The case δ ≥ 1 cannot occur: (4−g_n)a ≤ (1−δ)[n(1+g_n)−g_n a] was derived for every δ > 0, and the bracket is positive. g_n < 4 holds for 3 ≤ n ≤ 474 (g₃ = 1.679, g₄₇₄ = 2.788).
- **(b) Proposition 2.2.** The identity (A.1), inequality (A.2), the existence of the positions with E τ = I and E H(τ) = 0, and the three consequences. .18933 = .1815 + .00783 (computed maxima .181459 and .0078209). Part (ii) may be applied to a solution: z_K is positive and Lipschitz, so by Caffarelli's theorem K has a C^{2,α} boundary of positive curvature, ‖·‖²_K/2 is C^{1,1} with Hessian between two positive constants off 0, and mollification passes to the limit.
- **(c) Section 5.** Multipliers of the cosine transform, Lemma 5.1, the algebraic identity behind Lemma 5.2, the monotonicity in A.
- **(d) Sections 6–7.** The plateau lemma 6.1, (6.1), the weighted group, the determinant bound (7.3), the three restrictions (7.4), (7.6), (7.8) on the same spectrum, the dual form (7.9). G and B need not commute; one label I₁ serves the whole set of directions, which is why H(q) is paid only once.
- **(e) Sections 8–12.** Lemma 8.1 with interiority of the maximum; (1.4): the inputs of degree j−1 and j+1 carry the coefficients jη_{j−1} and −(n+j−2)η_{j+1}, which are equal; the split p_i; Proposition 9.2 (all four steps); first contact; the heat estimate (10.6); the two tail kernels and (10.8); the parity lemma B.1; the return to the angular law B.2; the directional cubic (B.8); the row integrals (C.3)–(C.6); the uniformity in n ≥ 475 (each factor discarded in Section 12 is monotone in the right direction).
- The approximation arguments (Step 4 of Proposition 9.2, continuity of the position map, smoothing in Lemma B.1) were read and found right, but I did not write them out again in full.

## 3. External theorems, compared with the sources

- **Kipp–Milman, arXiv:2611.41211v1**, (2.1)–(2.2), Lemma 2.2, (2.6)–(2.9), App. A.1: quoted correctly. Proof read and re-derived: right.
- **Letwin, arXiv:2607.24164v1**, Theorem 1.2 (Var⟨MX,X⟩ ≤ 8 tr M², equality for exponentials): quoted correctly. Proof read (moment map, twice differentiated Monge–Ampère equation, Brascamp–Lieb, Stein kernel, H^{−1} inequality): right. It takes the regularity of the moment map from Klartag (2014).
- **Balasubramanian–Kasiviswanathan, arXiv:2610.07728v3**, (2.5)–(2.6) and Theorem 3.2, needed for degrees 3, 4, 5 only (constants 33, 623.3, 14718): quoted correctly, same tensor norm. I read Section 2.2, all of Section 3 and the compactness lemma, and re-derived Proposition 3.1 (joint maximum over measure and test function): right. Its scalar criterion is certified for the three steps needed; its variation identity was tested to more than 20 digits on random laws. The main theorem of that paper (Poincaré constant ≤ 25) is not used by Shao, and I did not check it.
- **Böröczky–Figalli–Ramos**, manuscript of 13 May 2026, Theorem 9.2.6 (Caffarelli): says exactly what is needed.
- Taken as known: Busemann's convexity theorem and intersection inequality, Cauchy, Minkowski, Blaschke–Santaló, Prékopa, Brascamp–Lieb, Caffarelli's contraction theorem, stability of optimal transport, the weighted Neumann–Bochner formula, Funk–Hecke.

**For n ≥ 475 the third preprint is dispensable in the proof of Theorem 1.1.** There it enters only through the third moment H₃, and its place can be taken by the bound C_P ≤ 16n/(log 2)² from Kannan–Lovász–Simonovits (1995, Theorem 5.1) and Cheeger's inequality. Then b ≤ .7113·a/s, which still contradicts (3.9) (`without_P.py`). This is my remark, not in the text.

## 4. Finite verification

| Check | n | Status | Result |
|---|---|---|---|
| Scalar inequalities of Prop. 2.2 (three parts) | all | **rigorous** | printed N and the seven printed coefficients agree |
| g_n < 4; nB_n > 2; B_n < 2.15 | 3–474; 3–474; 23–474 | **rigorous** | |
| (5.7), first exponent, A₀ = A_min(n) | 3–22 | **rigorous** | n = 22: .04963582 < .04992940, as printed |
| (5.7), second exponent | 23–52 | **rigorous** | A < e^{−2.51} (n ≤ 46), A < e^{−2.30} (47–52) |
| (6.2) | 23–474 | **rigorous** (exact rationals) | γ > .974 (n ≤ 98), γ > .973 (n ≥ 99) |
| (7.3) with (6.3), (7.7), (7.9), own witnesses | 23–57 | **rigorous** | 117 intervals of 1−γ and 425 of q; and 6 and 6 for [0,.004], n = 47–52 (paper: 188 and 993; 6 and 12) |
| the one row printed in the paper | 23 | **rigorous** | certified as printed |
| (6.3) at k = .996 | 47–52 | **rigorous** | A < .0326,…,.0341 < e^{−3.37} = .03439 |
| Lemma 8.1, moments, heat, rows, contact (9.9), C_λ/λ | 47–474 | **rigorous** | all 428 pass; with the paper's D every printed digit is reproduced (r_*, λ, 3.146 … 2.956; 2.09916 against 2.25405 at n = 53) |
| tilt inequalities, constant .31 | 47–474 | **rigorous** | |
| Section 12 and (3.9) | ≥ 475 | **rigorous** | A₂ = 12.700, A₃ = 1284.20, d₃ = .01015, d₅ = .04446, R_{≥6} = .45180; b/a ≤ .6377/s |
| criterion for the degrees 3, 4, 5 in the third preprint | all | **rigorous** | |

Reproduced only numerically: nothing. Not reproduced: nothing. Not possible: a comparison with the author's files. The DOI 10.5281/zenodo.25621925 is not registered (404 on 29 December 2026, 09:12 PT), and arXiv has only v1.

## 5. Attacks that failed (floating point, no certificates)

- Prop. 2.2 on ℓ_p balls, 2 ≤ n ≤ 2000: J/a ≥ 16.9 (claimed ≥ 5), a/n ≤ .1707 (claimed ≤ .18934). (A.1) in dimension two for a non-separable map: 10 digits. V/D ≤ 2.26 in dimension one (claimed ≤ 3.2).
- Section 5: (5.5) on eight bodies of revolution with C_T = I; a search for T ⊆ γΓT with γ < 1 (n = 3, 6, 10, 22) finds only γ > 1.01.
- Lemma 6.1: 10 500 random densities with concave (n−1)st root, n = 3–474, no excess above 10^{−11}.
- Section 7: the worst eigenvalue distribution, computed directly as a primal linear program for 10 dimensions, is negative in all of them (largest value −.0066, n = 46). (7.4), (7.6), (7.8) by sampling on cube, cross-polytope, ball and a product.
- (1.4) for n = 5 and 9, degrees 3–9: 6 digits. All energy bounds of Sections 10–11 on five bodies, n = 50: true values smaller by factors from 10 to 10⁶.
- Theorem 1.2, n = 475 and 1000: a(IK)/a(K) is about 7·10^{−6} and 2·10^{−6} for the cube and the cylinder, at most 10^{−4} for the other bodies of revolution tried. (A first run in a badly scaled position gave false violations; they disappear on finer grids.)

## 6. Weakest points

1. **47 ≤ n ≤ 59.** Here the argument needs the numerical constants of the third preprint as they stand. If 33, 623.3, 14718 are multiplied by 1.05, the test fails for n = 47, 48, 53 with the parameters (s_±, d_n) of the paper; by 2, it fails for 47 ≤ n ≤ 59 and passes for the larger n that I tried (60–63, 70, 100, 200). For exponential variables the true norms are only 14.7, 107.3, 1004, so a false constant is unlikely, but an error in that preprint would reopen these dimensions first (47–474 use it formally).
2. Thin margins, all certified: n = 22 (0.6 %), k = .996 at n = 52 (.03378 against .03439), n = 53 (margin .035 in b/a), (6.2) for large n (holds up to k = .9732 at n = 474, used at .973).
3. The proof cannot be checked from the paper alone for 23 ≤ n ≤ 57, because the witnesses are only in the archive. The file `matrix_witnesses.txt` closes this.

## 7. Errors and omissions in the text

No error that affects the proof, and no misprint in a formula or constant that I used. Two remarks:

- Section 12, table in Appendix D: u₄ = .09026 is the value after dropping the factor 1/(1+2/n); the displayed majorant gives .08988. Harmless.
- Lemma 5.2 uses A < 1 and γ < 1; they are stated at the beginning of Section 5, not in the lemma.

## 8. Comparison with N113

Same bodies and same equation. (1.1) is an equality of measures, dS_K = nκ_n c z_K^{n+1} dσ with σ a probability measure; this is the weak sense of the sheet, with another constant. No smoothness and no closeness to an ellipsoid is assumed. The result contains the known cases n = 3 (Ryabogin–Tatarko–Yaskin–Zvavitch), n = 3–6 and n ≥ n₀ (this project), and settles 7 ≤ n < n₀, which was open.

## 9. Not checked

- Historical remarks, the references for them, and the claims about priority.
- The classical theorems listed in section 3, beyond their constants and normalizations.
- The parts of the three preprints that are not used.

## 10. Files

`code_deep_check_N113_B/`: `run_all.sh` runs the rigorous programs (`prop22`, `first_exclusion`, `floor_all`, `matrix_verify`, `tilt_facts`, `harmonic`, `large_n`, `without_P`, `appell_check`, `identities`); `outputs.txt`, `harmonic_results.csv` and `matrix_witnesses.txt` hold results and witnesses; `matrix_search.py` finds the witnesses; `tests_*.py` and `outputs_tests.txt` are the attacks of section 5. "Rigorous" means: certified by exact rational arithmetic or by the ball arithmetic of python-flint 0.9.0; the complete run takes about ten minutes on one core.

Written on 29 December 2026 (interim version 09:46 PT, final version 11:13 PT) by an automated reader of this project.
