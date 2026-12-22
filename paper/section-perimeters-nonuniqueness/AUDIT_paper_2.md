Curated by Paata Ivanisvili

# Paper audit 2: paper/section-perimeters-nonuniqueness (N115)

Audited file: `main.tex`, md5 4ee8babfc10c378d333d80a5b9ac9eb8 at the start and at the end (21 pages). 22 December 2026, 05:59 to 06:23 PT. The file of the other paper auditor was not opened. The hostile audit of the target was opened only after I had read and checked all proofs of the paper.

## Verdict: ACCEPT WITH FIXES (FATAL 0, MAJOR 0, MINOR 6)

Theorems 1 and 2 are correct as printed, and the proofs are complete. The two bodies really differ, and the answer to the question quoted in Section 1.1 (Problem 7.6 of the book, two bodies in R^3; Problem 4 of the survey) is negative. The paper does not claim more than this: constant perimeters and dimensions n >= 4 are said to be open. The minor points concern one wrong number, missing arguments of two scripts, a sign in a remark that is not used, one bibliography entry and one word. `code_audit2/fixes.diff` (md5 e990348bf2d3a692ed2aacb0530fafe3, `patch -p1` in the paper folder) contains all changes of `main.tex`; tested on a copy: 21 pages, three runs, no warnings. `code_audit2/fixes_code.diff` (md5 ecde48ba458e1cdc73873a3857a7e5b8) changes the defaults of one script.

## 1. Issues

| No. | Class | Place | Issue | Fix |
|---|---|---|---|---|
| 1 | MINOR | Section 11.2 | "up to 4.1*10^-9" is wrong. The stored output has the differences 4.08, 1.50, 4.10, 2.18, 3.89, 3.33, 0.89 and 4.60 (times 10^-9) | 4.6*10^-9 |
| 2 | MINOR | Section 11.2, `code/pair_aspect3.py` | Run as shipped, the script diverges (all results are nan): its defaults are amplitude 0.05, degree 36, modes up to 12. The stored output belongs to the arguments 0.003 60 5; with them I reproduced it exactly, except for the times. Neither the text nor the output says so | name the arguments in the text; better also change the defaults (`fixes_code.diff`) |
| 3 | MINOR | Section 11.3 | `constant_perimeters_search.py` stops without arguments; the needed ones (D4 14 and O 18) are only in the script | name them in the text |
| 4 | MINOR | Remark 7.2 | For j = 2 the kernel tends to T_2(0) = -1, not to 1. So the computation leads to the printed number with the opposite sign. The conclusion (no change of sign) is right, and the remark is not used | "up to the factor T_2(0) = -1" |
| 5 | MINOR | [He26] | The DOI leads to a deleted record, so the reader cannot check the sentence in Section 1.3. The text is readable at the address that the sheets N110 and N114 give | add the address |
| 6 | MINOR | Section 1.3, "Near generic bodies" | Proposition 3.2 is about functions in the class G (smooth bodies of positive curvature); the summary says "two bodies" | "two smooth bodies of positive curvature" |

## 2. Proofs, line by line

I re-derived the following by hand.

* **Section 2.** E_y-(E_p)' = -(Gamma+Gamma_tt)(Gamma^2+Gamma_t^2)^(-3/2); part (ii) of Lemma 2.1. Lemma 2.2: the expansion converges in the operator norm. Lemma 2.3: the kernel 4 omega/sin|x| on the projective plane, the symbol 8 pi omega/|xi|, ellipticity, index 0 by the path to the weight 1 (continuous in the operator norm by Lemma 2.2). The estimate (ii) is stable near a compact set of weights. Correct.
* **Section 3.1.** Bordering, det S = 0 iff singular (this uses the index 0), singular points isolated, product formula for blocks. Correct.
* **Proposition 3.1.** The map Phi is smooth tame; D Phi has the right sign. (3.6): commutator formula, then Lemma 2.3(ii) for Omega^J g (even, but not in X; this is allowed), interpolation; the loss of derivatives does not depend on k. The derivative is bijective at all points of the open set, as Theorem III.1.1.1 of Hamilton requires; the family of inverses is continuous and tame, so II.3.1.1 applies. D_e m(tau,0) = S(tau). The degree argument is correct, and it gives a solution for every small epsilon.
* **Lemma 4.1.** N+rG'', G^2+r(N^2+G'^2), the factor 4(1+P^2): correct. (4.6) correct. **Lemma 4.2** correct.
* **Lemma 5.1.** The three identities (1-2+1, 1-6/5+1/5, 1/5-6/5+1), the exponents 3/2 and 5/2, the remainder O(sigma^(7/2)), the contraction factor O(sigma_1), the Volterra equation for sigma >= sigma_1. The derivative of the Abel integral exists also if G'' has jumps. Correct.
* **Lemmas 6.1, 6.2, 6.3.** Every term of (6.3), (6.6) and (6.7) recomputed. The constants depend only on Z and C_0; nothing depends on sigma_*. The choice of t_0 and then of epsilon_0 closes the estimate. Q is finite, because b is continuous on [t_0, sigma_1]. Correct.
* **Lemma 7.1.** (7.2), W' = 6(kappa'/kappa)W for the Laplace transforms, W(0+) = 64 w_*; if m = 0 on S, then W -> 0. Correct. This is what makes A_* unique up to a factor.
* **Section 8.** Tangent sphere, C^{1,1} junction, N > 0, (H1) up to r < v_c^2, (H2) for all r >= 0. Smoothing: h_delta is smooth and positive, e_delta does not depend on tau (near v_c the function psi_tau vanishes), both moments are restored inside (z_1,z_2). So Gamma_{c,tau,delta} is smooth at the poles and at the junction, and it is affine in tau. **Lemma 8.2:** Upsilon, the factor 1/Upsilon of the normal velocity, the conformal map, w_i Upsilon^(-2) sqrt(1-x^2) = x^(2i). Correct for all continuous a with |a| <= C(1+v).
* **Section 9.** (9.6) is a necessary condition only; together with the index 0 it is sufficient for the bordered operator. Lemma 9.1: the majorant is integrable. Lemma 9.2: (P^(-2)+c^(-2)psi_tau)(1+O_V(c^(-2))) uniformly for P >= v_c; the two regions of the remaining part give C/V and C L(c)/c. Proposition 9.3: I_0 I_4-I_2^2 = pi^2/256, last component tau. The order of the choices (first c, then delta) is right.
* **Section 10.** Step 1: high modes, uniformly on the compact family. Step 2: a common s_0. Steps 3-5: for the largest n in J all multiples mn, m >= 2, have even parity, so some tau_i has odd total order in X_n; the block of M_0 is never singular. g is not 0, because |l(g)| = epsilon. K_2 is invariant under R_{2 pi/n} with n >= 4, so a second axis would make it a ball. Step 6: correct.

**Statements that the checks of the target do not cover** (list of STATUS.md):

| Statement | Result |
|---|---|
| Proposition 3.2 (open dense set, local uniqueness) | proof complete and correct (the path (1-s)|x|+s Gamma extends to an open interval, and singular points are isolated) |
| Remark 7.2 (mode 2) | correct up to the sign, issue 4 |
| Section 1.3: the central section has the largest perimeter among parallel sections | correct: (A-A)/2 lies in the central section and has the perimeter of A |
| Section 1.5: a negative answer for (n,k,i) gives one for (n-1,k,i) | correct for k <= n-2 |
| Lemma 2.3 with the explicit kernel; the new smoothing | correct, see above |

## 3. Own computations (evidence only, folder code_audit2/)

They were written for this audit and use neither the scripts of the paper nor those of the target.

1. `check_blocks.py`. Lemma 2.1 against differences of polygon lengths: relative error 1e-11. Lemma 4.1 for j = 0, 2, 4, 8: 5e-9. Lemma 8.2 for four functions a: the relative moments i = 0, 1 are about 1e-11, the moment i = 2 is not 0. The function A_* from a null space computation: one zero on (0,8), at 0.816; the values agree with Figure 1(b).
2. `own_limit.py` (Lemma 9.2, collocation instead of a Volterra solver): for three functions psi the matrix c^2 D converges to the limit matrix, with deviations proportional to 1/c for c = 10, 20, 40, 80 (for example 0.173, 0.103, 0.056, 0.029). Its determinant has the sign of the integral of psi A_*: positive for one psi, negative for the two others. So the change of sign is seen directly. (The solutions must be normalized by integrals. A normalization by the data at the point v = 0 is ill-posed in a least-squares fit; my first version did this and seemed to contradict the lemma.)
3. `own_pair.py`: the block of the mode 4 at K(a), from the first variation without the weight omega. The determinant changes its sign at a = 0.1528, 0.1549, 0.1553 for the degrees 60, 80, 100 (paper: 0.15542), and the second singular value stays away from 0.
4. `own_pair_newton.py`: a pair. For harmonics of degree at most 88, a = 0.155348 and max|Gamma_2/Gamma_1-1| = 1.05e-3. The perimeters for 60 random planes, computed as polygon lengths without derivatives, lie between 6.31 and 12.74 and agree up to 1.3e-8 (9.5e-8 for degree 64). The first-order perturbation alone gives 4.5e-5. The image of K_2 under a rotation about the axis has the same perimeters (9e-9). K_2 is convex on 400 random great circles.
5. All scripts of the paper were rerun; the outputs agree with the stored ones, if the arguments of issues 2 and 3 are used.

## 4. Literature

*Opened:* Gardner's update, version 3.0 (quotation, p. 12); the survey [ANRY23] in the authors' preprint; [RYZ13], [RY13], [Yas10]; Rusu's thesis (quotation; Conjecture 1 is for convex bodies and i <= k-1; Theorem 7); [Tao26] (Corollary 1.2); Hamilton's article (II.2.2.7, II.3.1.1); the text of [He26]; the companion paper (Theorems A and C, Corollaries A.1 and B.1); Crossref data of the articles. All quotations and attributions are right. *Not opened:* the book [Gar06] itself (Problem 7.6 is quoted alike in three of the sources above; Theorem 7.2.3 and Corollary 7.2.7 are quoted by Rusu and Yaskin), [SSV12], [Hor85], [Qui80], [Bom93], and the unpublished [HNRZ]. *Search* (22 December 2026, web and arXiv): no earlier answer, positive or negative, for origin-symmetric convex bodies.

## 5. Status of the problem

The paper supports "solved (negative answer)" for the question about two bodies in R^3. This should not be extended to constant perimeters (one body a ball) or to n >= 4. When I wrote this, the target folder contained no finished blind reconstruction.

## Addendum (22 December 2026, 07:18 PT, at the merge): the parts that were rewritten after this audit

The audit above refers to `main.tex` with md5 4ee8babfc10c378d333d80a5b9ac9eb8. The writer changed the text later (md5 d90d9ed5dfb36b0ecc43a28c4a4d3c7a; all six points of Section 1 are included there). I read the complete difference of the two files and checked the new proofs from the beginning, before I read the report of paper audit 1. Result: **all correct, no new issue.**

| New or changed part | What I checked |
|---|---|
| Section 2.1, Lemmas 2.2 and 2.3 (weights of finite smoothness, all H^k) | the symmetries of the rotated weights; the sum over the two degrees; density of smooth functions; the index along the path to the weight 1 |
| Lemma 2.4 (the perimeter map is analytic from H^k to H^(k+1/2)) | every product has at most one factor with more than k/2 rotations; the integration by parts moves the derivative along the circle to the other factors; c' is even in the direction (the parity of the derivatives of E in p compensates the number of factors with a derivative along the circle); c' contains derivatives of order at most k/2+2, so k-2 >= m_0+k/2+2 is what is needed, and this is k >= 2m_0+8; passage from smooth functions to H^k |
| Proof of Proposition 3.1 without the theorem of Nash and Moser | Step 1: the implicit function theorem in H^k, D m = S at e = 0. Step 3: the bordered operator on the whole space of even functions is stable for weights close in C^(m_0+k_0+1), and k-2 >= m_0+k_0+3 gives this; in the differentiated identity all terms with at least two blocks lie in H^(k_0+3/2), so (3.6) gains one derivative; induction |
| Proposition 3.2(ii) (local diffeomorphism) and the sentence on perimeter functions in Section 1.3 | inverse function theorem; H^k-closeness with k >= 4 gives closeness in C^2, hence convexity |
| Theorem 1(a), last sentence, and Step 5 in Section 10 | the parameter tau_i is chosen before m; the value of the gauge function at the pole does not depend on tau, so no two pairs are dilates of each other |
| Corrections in Lemma 5.1, Section 6.1, Lemma 6.3, Remark 7.2, Lemma 8.2 | correct |

The defaults of `code/pair_aspect3.py` are now those of the stored output; a new run agrees with it.
