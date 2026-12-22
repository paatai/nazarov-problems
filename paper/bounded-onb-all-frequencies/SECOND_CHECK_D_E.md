Curated by Paata Ivanisvili

# Second check of the additions D and E to `main.tex` (revision 2)

Object: `code_audit2/optional_E.diff` (md5 ca46be0422c751736766aa82c899a5b1, Proposition 2.11, label `prop:single`) and `code_audit2/optional_D.diff` (md5 987241922ca040e137c63184e12ca898, Proposition 5.9, label `prop:laplace`). Base: `main.tex` md5 e8ea304fa45f861cb6cee5b5e5b67633 with `code_audit2/fixes_rev2.diff` (md5 955337aa1ff2d78d54da57eb76d59946). `main.tex` was not changed by this check. Date: 22 December 2026, Pacific time.

## 1. Verdicts

| Addition | Verdict | Necessary corrections |
|---|---|---|
| E, Proposition 2.11 and the sentence in Section 1.6 | **VALID** | none |
| D, Proposition 5.9 and the paragraph after it | **VALID** | none in the statement and the proof; three small changes in the text (D1 to D3 in Section 8) |

Both statements were first proved here from the statement alone (Sections 2 and 4). Then the printed proofs were read line by line (Sections 3 and 5). For D my proof is the printed one. For E my proof is different and gives more: every s in [0,1] and the order N in place of (log N)^2. It is written up as a possible Proposition 2.12 in `code_audit1/optional_E2.diff`; it still needs a second check by somebody else.

Files of this check, all in `code_audit1/`:

* `second_check_fixes_D.diff` (md5 b4e021edc6267413f44e0db7f3b665e0): recommended, D1 to D3.
* `second_check_optional.diff` (md5 6170defa95f4f915ed2fd76d951ae829): optional improvements of E and D (O1 to O4), to be applied after the first one.
* `optional_E2.diff` (md5 da13e1e348bd07542b0158d528a39995): Proposition 2.12, applies after E with or without the other two; needs a second check. It replaces the older `optional_rev2.diff`.
* `check_E_simple.py/.txt`, `check_E_distance.py/.txt`, `check_E2_all_s.py/.txt`: numerical checks.

## 2. E from the statement alone

Claim: for real frequencies with mutual distances of at least pi on an interval of length 1 a normalized eigenvector v of (D+D*)/2 can have sup d|v|^2 as large as we like. I tried to refute it with exponentials that form a Riesz system with good constants. This fails: the claim is true also for them (O2 below).

My proof. Let J = (0,L), L = m + 1/2, delta_k = pi k/m, and let the frequencies be 2 pi j + delta_k with 1 <= j <= n, 1 <= k <= m. With prod_k (z - e^{i delta_k}) = sum_l c_l z^l every f in H satisfies the recursion sum_l c_l f(x+l) = 0, and |c_0| = |c_m| = 1. Take f = T(x) e^{2 pi i n x} u(x), where T is a combination of the e^{i delta_k x} with T(l) = conj(c_l) for 1 <= l <= m, and u is a trigonometric polynomial of period 1 with frequencies in (-2 pi n, 0) that is concentrated at the integers on the scale 1/n. The weight sum_l |T(x+l)|^2 jumps at the integers from S = sum_{l>=1} |c_l|^2 to S + S^2. Since S is large for large m, the local frequency of u to the right of the integers decides, and it can be positive although u has only negative frequencies. So the largest eigenvalue lambda of A_s is at least (2 pi + c) n, for every s in [0,1]. Then (lambda - D)v = (s+i/2)v(L)k_b + (s-i/2)v(0)k_a gives |v(0)| + |v(L)| >= c n^{1/2}, and the recursion carries this size to a point x with d(x) >= 1/2. After dilation to length 1 the distances are at least (m+1/2) pi/m > pi. So sup d|v|^2 >= cN with N = mn, for every s in [0,1] and for every eigenfunction to the largest eigenvalue. This is the largest order that (1.1) permits.

## 3. E line by line

All steps are correct. The points that needed attention:

1. `1 <= r_0 <= 1+2 delta`: r_0 = 1 - 2 delta sum_{j<=n} (-1)^j/j lies in [1+delta, 1+2 delta]. Correct.
2. The three alternating sums for y = k ± 1/4: the largest terms are at most 4, 4 and 4/7. Since 9 delta < 1, R(2 pi y) > 0. Correct.
3. The residue of R at 2 pi k is r_k, not 0; so R tends to -infinity on one side, and there is a zero between the pole and that end point of the interval. The numerator of R has the degree 2n exactly, because sum r_j = 1. So the zeros are ± xi_k and are simple. Correct.
4. Distances: xi_1 > 3 pi/2, xi_{k+1} - xi_k > pi, 2 pi (n+1) - xi_n > 3 pi/2. Correct.
5. The reflection anticommutes with D, hence with D* (it is self-adjoint and unitary on H(Z_M)) and with A. Dimensions M+1 and M. So there is an even v_M in the kernel. Correct.
6. Formula (2.7): <Dv,f> = <v,Df> - i[v conj f] with [v conj f] = v(1/2)(e^{-i xi/2} - e^{i xi/2}) for even v. This gives xi v^(xi) = v(1/2) sin(xi/2). Correct, also for xi = 0.
7. v_M = T_M u_M: the exponentials with frequencies 2 pi j are orthonormal on J, so the coefficients of v_M at 2 pi j, n < |j| <= M, are -u_M^(2 pi j). Correct. The even periodic extension of a smooth even function is continuous and piecewise smooth, so its Fourier series converges uniformly. Correct.
8. T is injective: the numerator has degree at most 2n-1 and the 2n zeros 2 pi j, 0 < |j| <= n, which are different from all ± xi_k. Correct. T_M -> T in norm on the finite-dimensional U, so (u_M) is bounded. Correct.
9. The function v: the odd function in the display and R both vanish at infinity, have at most simple poles at 2 pi j, |j| <= n, and vanish at the 2n points ± xi_k; so they are proportional. The residues give omega/2 = kappa and the formula. Correct.
10. ||v||^2 <= |kappa|^2 (2.2^2 + 0.02 · 1.645) = 4.873 |kappa|^2 <= 5 |kappa|^2, and 2 delta 5^{-1/2} = 0.0894 >= 1/12. Correct.
11. The sentence in Section 1.6 is correct as it stands ("does not always have"), whether or not the eigenvalue 0 is simple. The report `AUDIT_paper_2.md`, 10.5, says that the kernel is one-dimensional; the printed proof does not show this and does not use it. It is true for large M; see O1.

`check_single.py` was run again; the output is identical with the saved file.

## 4. D from the statement alone

Let Y be a maximal set in M with mutual distances of at least eta/Lambda.

* Bernstein's inequality max|grad f| <= C' Lambda max|f| on E_Lambda and eta = 1/(2C') give max_M |f| <= 2 max_Y |f|.
* sum_{y in Y} |f(y)|^2 <= C Lambda^n ||f||^2 on E_Lambda, n = dim M. Own proof: f = e^{t Delta} h with t = Lambda^{-2} and ||h|| <= e ||f||; |f(y)|^2 <= int p_t(y,z)|h(z)|^2 dz, and sum_{y in Y} p_t(y,z) <= C Lambda^n by the Gaussian bounds for the heat kernel and the separation of Y.
* Weyl's law: Lambda^n <= C dim E_Lambda for Lambda >= 1.
* Proposition 5.7 with N = dim V, A_1 = C'' dim E_Lambda/dim V >= 1, A_2 = 2 gives the claim.

Attempts to refute it: V of dimension 1 spanned by a zonal function K(·,p) has the ratio (K(p,p))^{1/2}, of the order (dim E_Lambda)^{1/2}; this is exactly what the statement permits. More generally the bound is best possible, up to the constant, for every value of dim V (O3).

## 5. D line by line

1. Every point has a distance less than eta/Lambda from Y (maximality). M is connected and compact, so two points are joined by a minimal geodesic, and |f(x) - f(y)| <= C' Lambda max|f| · eta/Lambda = max|f|/2. Correct.
2. The constant C'' depends only on M. In [OCP, Theorem 3] the constant belongs to a triangular family; choose for every Lambda a worst set Y, then the theorem gives one constant for all of them. Correct.
3. Y is finite, A_1, A_2 >= 1, and V consists of real functions with the inner product of L^2(M). So Proposition 5.7 applies. I read its proof again: a_y with f(y) = N^{1/2}<f,a_y>, Bessel constant A_1, |a_y| <= A_1^{1/2}, then Theorem 5(b) with B = 1 for A_1^{-1/2} a_y. Correct.
4. The last two sentences: dim(E_{2 Lambda} minus E_Lambda) is asymptotically (2^n - 1) c Lambda^n, so the quotient is bounded for large Lambda; the finitely many other blocks have some finite bound, and blocks {0} are omitted. Correct. The text rightly says "real functions" and not "eigenfunctions".

## 6. The quoted theorems in the originals

| Citation | What the original says | Result |
|---|---|---|
| [FM, Theorem 2.2], J. Fourier Anal. Appl. 16 (2010), 629–657 | ||T P||_p <= c L^{K-alpha} ||P||_p for 1 <= p <= infinity and all P in the span of the phi_k with l_k <= L, if the heat kernel and T applied to it have Gaussian bounds. After the theorem this is written as ||d^m P||_p <= c L^m ||P||_p, and the introduction says that the hypotheses hold for the Laplace operator and the gradient on smooth compact manifolds without boundary | covers the use in D (p = infinity) |
| [OCP, formula (4)], J. Funct. Anal. 263 (2012), 2102–2140; text of arXiv:1105.2501 | ||grad f_L||_inf <= C L ||f_L||_inf for f_L in E_L, with a reference to [FM, Theorem 2.2] | correct |
| [OCP, Theorem 3], same text | a triangular family is a finite union of uniformly separated families (distances >= eps/L) if and only if (1/k_L) sum_j |f_L(z_{Lj})|^2 <= C int |f_L|^2 for all L >= 1 and f_L in E_L, k_L = dim E_L | correct; the normalization with dim E_Lambda is the one used in D |
| hypotheses of [OCP] | M smooth, connected, compact, without boundary, dimension at least 2; E_L is the span of the eigenfunctions with lambda_i <= L for the eigenvalues lambda_i^2, L >= 1 | the same as in Proposition 5.9 |
| [MOC, Theorem 2.3] | for every eps > 0 and L there are at least (1-eps) dim E_L orthonormal functions in E_L with a bound C_eps; compact two-point homogeneous manifolds of dimension at least 2 | correct; the quantifier of eps is missing in D (D1) |
| [DR, Corollary 1.3] | real orthonormal bases of the polynomials of degree at most n on the sphere S^d, d >= 1, with a bound C_d | correct |

Theorem 3 of [OCP] is quoted there from J. Ortega-Cerdà and B. Pridhnani, Carleson measures and Logvinenko–Sereda sets on compact manifolds, Forum Math. 25 (2013), 151–172, where it is proved. In the second author's thesis it is Theorem 2.5, deduced from a characterization of Carleson measures; I read the statement and this deduction, not the proof of the characterization. The part that D needs has the independent short proof in Section 4. It is not necessary to cite the Forum paper. The numbers "(4)" and "Theorem 3" were checked only in the arXiv version (D2).

## 7. D in the literature

I looked at the lists of works that cite Rudin's problem and its solutions (Bourgain 1985 and 2016, Shiffman, Marzo–Ortega-Cerdà), Toth–Zelditch and the Forum paper of Ortega-Cerdà–Pridhnani (lists of 22 December 2026, titles; the recent preprints also in the text), and at the arXiv listings up to 21 December 2026. I found no result about uniformly bounded orthonormal bases of spans of eigenfunctions on a general compact manifold. So "as far as we know" is justified for Proposition 5.9. Related results:

* Spheres and two-point homogeneous manifolds: [MOC], [DR], and [HWZZ] for a fixed degree. All cited.
* **Missing in D:** for one function in place of a basis there are earlier results about arbitrary subspaces. On the torus every subspace of trigonometric polynomials with frequencies in a box whose dimension is at least eps times the full dimension contains t with ||t||_inf = 1 and ||t||_2 >= C(eps,d): Kashin (1980) for d = 1 and Temlyakov (1989) for all d, stated as Theorem 2.3 in the arXiv version of Dũng–Temlyakov–Ullrich, Hyperbolic Cross Approximation (arXiv:1601.03978). For sums of eigenspaces on homogeneous manifolds Kushpel (arXiv:1505.02182) has the same with an additional logarithmic factor in the case of the maximum. For cubes and balls of frequencies on the torus and for Kushpel's spaces Proposition 5.9 gives this without the logarithm; it gives a whole basis, and it holds on every compact manifold. The earlier results should be mentioned (D3). I read them in the survey and in Kushpel's preprint, not in the papers of 1980 and 1989.
* Random functions: Burq and Lebeau, Injections de Sobolev probabilistes et applications (arXiv:1111.7310), Théorème 5: on every compact manifold of dimension at least 2 the mean of max|u| over the unit sphere of the complex span of the eigenfunctions with frequencies in (Lambda, 2 Lambda] is of the order (log Lambda)^{1/2}. So a random basis is not enough (O4, optional).
* For bases that consist of eigenfunctions the problem is different and mostly open; see Toth–Zelditch (Duke Math. J. 111, 2002) and Zelditch's lecture notes. D does not claim anything about it.

## 8. Exact corrections

Recommended (`second_check_fixes_D.diff`), all in the text of D:

* **D1.** Replace "found orthonormal systems in $E_\Lambda$ that have a uniform bound and at least $(1-\eps)\dim E_\Lambda$ elements" by "found for every $\eps>0$ orthonormal systems in $E_\Lambda$ that have a bound independent of $\Lambda$ and at least $(1-\eps)\dim E_\Lambda$ elements".
* **D2.** `\cite[formula~(4)]{OCP}` becomes `\cite[formula~(4) of the arXiv version]{OCP}`, and `\cite[Theorem~3]{OCP}` becomes `\cite[Theorem~3 of the arXiv version]{OCP}` (as for \cite{Er}).
* **D3.** After "full bases are contained in \cite{DR}." insert: "For one function in place of a basis there are earlier results. On the torus $(\R/2\pi\Z)^m$ every subspace of $E_\Lambda$ of dimension at least $\eps\dim E_\Lambda$ contains a normalized function with a bound that depends only on $\eps$ and $m$; see \cite[Theorem~2.3 of the arXiv version]{DTU}. For homogeneous manifolds this is shown in an unrefereed preprint of Kushpel \cite{Kus} with an additional logarithmic factor." The diff contains the two entries of the bibliography.

Optional (`second_check_optional.diff`), all proved in the diff with a few lines. They are mine and were checked only by me:

* **O1 (E).** The eigenvalue 0 is simple for large M. So for these sets *no* orthonormal basis of eigenvectors of (D+D*)/2 has the property, not only some. Proof: an odd f in the kernel satisfies xi f^(xi) = i f(1/2) cos(xi/2) on Z_M; xi = 0 gives f(1/2) = 0, so f = 0. Two orthonormal even functions in the kernel for infinitely many M would have, along a subsequence, orthonormal limits that are multiples of the same function.
* **O2 (E).** The distance pi can be replaced by 2 pi - eps for every eps > 0, with the same proof: take beta <= 1/4 with 4 pi beta <= eps, delta = beta/3 in place of 1/10, and k ± beta in place of k ± 1/4. For Z in 2 pi Z all normalized eigenvectors have the modulus 1, so this is a sharp contrast. For fixed beta < 1/4 the exponentials form a Riesz system with constants independent of n and M (Kadec), so good Riesz constants do not help.
* **O3 (D).** The bound of Proposition 5.9 is best possible up to C_M for every value of dim V: K(p,p) >= dim E_Lambda/vol(M) for some p, and if K(·,p) belongs to V, then sum_j f_j(p)^2 = K(p,p) for every orthonormal basis of V.
* **O4 (D).** One sentence about random functions with a reference to Burq and Lebeau.

If O1 is used, the sentence in Section 1.6 can be made stronger: "For some sets of frequencies, even real and separated ones, no orthonormal basis that consists of eigenvectors of $\frac12(D+D^*)$ has the property in Theorem~\ref{thm:main} (Proposition~\ref{prop:single})."

Not second-checked (`optional_E2.diff`): **Proposition 2.12**, real frequencies with distances of at least pi (after dilation to length 1), every s in [0,1], every normalized eigenfunction to the largest eigenvalue of A_s, sup d|v|^2 >= cN. It uses the ideas of `optional_rev2.diff`, but for simple separated frequencies, and it is shorter. It shows that in the proof of Theorem 1 the mean over the eigenfunctions and the Haar matrices cannot be avoided by a good choice of s. If it is not wanted, E alone answers the question in the introduction.

`optional_rev2.diff` (my earlier Proposition 2.11 with multiple frequencies) has the same label and place as E. It should not be used any more: E and, if wanted, Proposition 2.12 replace it.

## 9. Tests

All on copies of revision 2 with `fixes_rev2.diff`; three runs of pdflatex; no warnings, no overfull boxes, no rejected or fuzzy hunks.

| Diffs in this order | Pages | md5 of the result |
|---|---|---|
| D | 20 | 89c984fc80c3d746c2db5adddbf7309d |
| E | 21 | 31b17527f44a0d7a23cc546b61c3b529 (as reported by the author of E) |
| D, E and E, D | 21 | 5521dc67c61ba76a0ded2dbcbfce2f2d (as reported) |
| D, E, second_check_fixes_D | 22 | 0d2b1858da288ee1c4b2f1d19b638c44 |
| the same, second_check_optional | 22 | 609423267f811559e5279972d188561d |
| the same, optional_E2 (also with optional_E2 first) | 23 | 81e5a480332b0dfcfa2dc59fc0390cff |
| D, E, optional_E2 | 23 | 8e720e9d715f47c8e788fc6b95df8d9d |

Numbers (they are only a control, no proof uses them):

* `check_E_simple.txt`: for ten pairs (n,M) the second smallest modulus of an eigenvalue is about 6.9; the eigenvalue 0 is simple.
* `check_E_distance.txt`: for beta = 0.03 the smallest distance is 0.98 · 2 pi, and |v(0)| agrees with the limit formula to five digits (1.02906, 1.04245, 1.05612 for n = 10, 40, 160).
* `check_E2_all_s.txt`: for m = 7 and s = 0, 0.5, 1 the largest eigenvalue divided by 2 pi n is 1.06, 1.29, 1.70 for n = 80, and sup d|v|^2/N stays between 0.0036 and 0.0096.
