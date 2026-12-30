Curated by Paata Ivanisvili

# Paper audit MR_1 (hostile referee 1): N052(a), N047, "No reflectionless measures in the middle range: Riesz transforms of dimension 1 < s <= 7/5 in R^3"

**Verdict: ACCEPT WITH FIXES** (0 fatal, 0 major, 1 minor, 3 cosmetic). main.tex md5 `f735696bfdb7ccae0b642996da8e1246`, main.pdf md5 `f8d7d769b64437a671075f84d38e943c`, commit 9d5132c28 (identical with the files in EX/integration/n047R10/stage2). 30 December 2026, 14:33 to 15:17 PT. The report MR_2 was not opened.

**What is proved.** For d = 3 and every s with 1 < s < 7/5 + eps_1 (eps_1 > 0, not explicit) the only reflectionless measure with mu(B(x,r)) <= r^s is 0, and the maximum principle holds. The proof is complete, given (a) the quoted theorems of `reflectionless-cubic-identity` and `riesz-max-principle` (hypotheses checked, proofs not audited again), (b) the computer verification of Proposition 6.4, which assumes IEEE arithmetic and accurate library functions. All three programs were run completely by me: 0 failures, the numbers of the paper are reproduced. An own program, written from the text and the data format only, gives the same matrix as each of the three programs.

## Table of statements (line of main.tex)

| No. | Statement | Verdict |
|---|---|---|
| Thm 1.3 (67) | mu = 0 for 1 < s < 7/5 + eps_1 | VALID (computer-assisted) |
| Thm 1.4 (71) | maximum principle for the same s | VALID |
| Prop 2.2 (113) | two facts from [CI] | VALID (hypotheses of [CI, Theorem 5, Prop. 7.3] hold) |
| Lemma 2.4 (132) | energy estimate | VALID |
| Lemma 2.6 (150) | Riesz transform constant on mu | VALID |
| Definition 3.2 (certificate), Thm 3.5 (184, 203) | certificate gives mu = 0 | VALID |
| Lemma 3.9 (221) | majorant integrable | VALID |
| Lemma 3.10 (244) | integral of the kernel is 0 | VALID |
| Lemma 3.11 (253) | positivity for the measure | VALID |
| Remark 3.14 (290) | role of the origin | VALID |
| Lemma 4.9 (343) | bounds (M) under (4.5) | VALID, all cases derived again |
| Lemma 4.16 (392) | Q >= gamma_0 u(e_1)^2 gives (P) | VALID |
| Lemma 5.3 (430) | extension | VALID |
| Prop 5.7 (461) | identity with fluxes under (5.5) | VALID, also tested end to end |
| Remark 5.9 (501) | exact square | VALID |
| (5.11)-(5.13), Thm 5.14 (528) | pointwise criterion | VALID |
| Prop 6.4 (569) | matrix inequality | VALID (computer-assisted; three programs run, 0 failures) |
| Sections 6.3, 6.4 | scaling, covering, description of the programs | VALID WITH FIX (Issues 2, 3, cosmetic) |
| Lemma 7.1 (616) | openness | VALID |
| Introduction, credits, abstract | | VALID WITH FIX (Issue 1) |
| Sheets N052, N047, N055 | | VALID WITH FIX (Issues 1, 4) |

## Issues

**Issue 1 (minor; false sentence on credit). Section 1.5, line 90, and sheet N052, end of "Novelty and credit for part (a)".** The paper says that identities of Pohozaev type *for the extension* are in the work of Ros-Oton and Serra. They are not. [ROS14] proves an identity for the fractional Laplacian without the extension and says on p. 2: "For such extension, some Pohozaev type identities are proved in [4, 5, 6]", that is, Brandle-Colorado-de Pablo-Sanchez, Cabre-Cinti, Cabre-Tan. I opened the arXiv versions: [CC14, Lemma 3.1] is exactly the identity for the multiplier (x, lambda) in half-balls, and the paper of Brandle et al. has it in the section on nonexistence. [ROS14] is not used elsewhere.
Old:
```latex
Identities of Pohozaev type for the extension, which are used in Section~\ref{s:local}, are in the work of Ros-Oton and Serra \cite{ROS14}.
```
New:
```latex
Identities of Pohozaev type for the extension, like the one in Section~\ref{ss:id}, are known, see for example \cite{BCPS13} and \cite[Lemma~3.1 of the arXiv version]{CC14}.
```
In the bibliography delete `\bibitem{ROS14}` and insert before `\bibitem{CS07}` (data compared with Crossref):
```latex
\bibitem{BCPS13}
C.~Br\"andle, E.~Colorado, A.~de~Pablo and U.~S\'anchez, \emph{A concave--convex elliptic problem involving the fractional Laplacian}, Proc. Roy. Soc. Edinburgh Sect. A \textbf{143} (2013), no.~1, 39--71; arXiv:1006.4510.

\bibitem{CC14}
X.~Cabr\'e and E.~Cinti, \emph{Sharp energy estimates for nonlinear fractional diffusion equations}, Calc. Var. Partial Differential Equations \textbf{49} (2014), no.~1--2, 233--269; arXiv:1207.6194.
```
Sheet N052, old: `identities of Pohozaev type for it are in the work of Ros-Oton and Serra \cite{ROS14}.` New: `identities of Pohozaev type for it are known, see for example \cite{BCPS13} and \cite[Lemma~3.1 of the arXiv version]{CC14}.` The entry `ROS14` of the sheet is replaced by the two entries above.

**Issue 2 (cosmetic). Section 6.4, "Polynomials", line 594.** The factor is not w^{s-7/5} near x and near 0: with this factor alone the entries are unbounded as z -> 0 for s < 7/5. The program uses (w/z)^{s-7/5} there. The proof is not affected (both factors are positive).
Old: `The matrix $\widehat M$ is multiplied by the positive factor $w^{s-\frac75}$.`
New: `The matrix $\widehat M$ is multiplied by a positive factor: $(w/z)^{s-\frac75}$ near $\bx$ and near $0$, and $w^{s-\frac75}$ elsewhere.`

**Issue 3 (cosmetic). The same paragraph.** The order 8 is right only for the coefficients of 1 and s-s_0; the coefficient of (s-s_0)^2 is expanded to the order 4 (`Q3=4` in the program).
Old:
```latex
With respect to $s$ this is Taylor's formula of order $2$, with respect to the coordinates it has the order $8$, and the remainder is in Lagrange's form: the Taylor coefficients of the next order are evaluated on the whole cell.
```
New:
```latex
With respect to $s$ this is Taylor's formula of order $2$ about the centre $s_0$, where the coefficient of $(s-s_0)^2$ is enclosed for all $s$ in the interval. With respect to the coordinates this coefficient has the order $4$, and those of $1$ and $s-s_0$ have the order $8$. The remainders are in Lagrange's form: the Taylor coefficients of the next order are evaluated on the whole cell.
```

**Issue 4 (cosmetic). Sheet N052, outline of the proof of Theorem VI, step (4).** Old: `with exponents and coefficients that are rational and depend on $s$ in an affine way;` New: `whose exponents and coefficients are affine functions of $s$ with rational coefficients;`

After Issues 1 to 3 the paper has 14 pages (test build, no undefined reference, no overfull box); the sheets N052 and N047 say "13~pp.; draft, two paper audits pending", which has to be changed at the merge anyway. `apply_corrections.py` in the code folder carries out Issues 1 to 3.

## Optional improvements

1. Section 1.6, "we did not try to find the largest interval": this becomes outdated if the texts R12 and R13 (up to s = 1.45 and 1.471; their checks were still open at 15:10 PT) pass.
2. Theorem 5.14: the condition H > 0 is contained in "M(p) is positive definite", because H is the entry of M(p) for the direction orthogonal to P. One could say so in brackets.
3. Title: "No nonzero reflectionless measures ...", since the zero measure is reflectionless. The short form is understandable.
4. `paper/riesz-max-principle`, Section on the scope, still says that the problem is open for 4/3 + eta_d <= s < d-1. A dated note there, as in `reflectionless-cubic-identity`, would help.

## Sources

Opened (arXiv versions): [JN18], [JN19], [EN18], [ENV14], [PT15], [CBFG23], [ROS14], and the two new ones; the six companion papers in the version of the same commit. **Not opened** (bibliographic data compared with Crossref only): [CS07], [NTV03], [Vih96], [Mel95], [MPV05]. The proof needs none of them: what is used of [CS07] is proved in Lemma 5.3.

## Derivations (what I derived again)

**Points 2 and 3 of STATUS.md, read by the integrator only: no gap.**
*Conditions (4.5), Lemma 4.9.* The five requirements of Definition 3.2 are equivalent to (4.1), (4.5): theta > s is j_0 < 1, j_d < s' and l + s' > s + 1; tau < A - 2s is max(j_0,j_d) < l + s' - s; e_0 < sigma is s' < s + 2; s < sigma < 2 is s < s' < 4 - s. Case (I): (r_1 r_2)^{-sigma}(r_1/r_2)^{kappa/2} = r_1^{-s} r_2^{-s'}, with n_0 instead of kappa/2: r_1^{1-s'} r_2^{-s-1}; all four configurations derived again. Case (II): x_1 = z, y, x derived again; alpha(large, small) has the exponent j_0, alpha(small, large) has j_d. Case (III): (4.14) derived again; the five exponents of delta are -2l+1-s', -2l-j_0+1-s', -2l-j_d, -l-s, -l-s-1, and theta is the largest number for which all are >= theta - A.
*Conditions (5.5), Proposition 5.7.* Step 1: divergence of (5.8) derived again term by term ((N-s-1) = kappa, N-s-3 = -2n_0). Step 2: at t = delta only -t^a d_tU(...) survives, limit gamma Q[m]; the other terms are O(t^{1+a}+t^{1-a}). Step 3: weighted area of a half-sphere C r^{s'}; second line of (5.8): W = O(rho), O(1), O(1/|p|), so (5.5) is exactly what is needed; first line O(rho^{-s}) at the pole, O(1+|p|^{-j_0}+|p|^{-j_d}) at 0, o(|p|^{-s'}) at infinity (h_0 -> 0 because l < s/2 and j_0 < 1; the last term needs kappa < 2). Monotone convergence is used correctly for q - lambda c^2 >= 0.
**Section 2.** Lemma 2.4: Cauchy-Schwarz twice, 4R <= 8R, exponent s - e_0: right. Lemma 2.6: the two integrals of (2.1) give -int f V d mu: right.
**Section 3.** Lemma 3.9: contributions R^{-(A-2s)} m(36R); R^{-A+tau+s} S_tau(2R) m(36R) (small R: -A+s+4 > 2-s; large R: max(3s,2s+tau)-A); case (III) reduces to these two: right. Lemmas 3.10, 3.11, proof of Theorem 3.5: right (e' < sigma < 3 for the mollification; b continuous off the diagonal).
**Lemma 4.16, Lemma 5.3, (5.10)-(5.13), Theorem 5.14:** right; exponent 6-A+2(s'+l-4) = s'-s-2; lambda(p) = 1/(M^{-1})_{44}; gamma_0 depends only on M.
**Section 6.1:** kappa, n_0, A, j_d, (6.3), w(p/|p|^2) = w(p)/|p|, H - H_0 = O(rho^{0.8-s}), the bounds s < 1.405 and s < 1.41: right.

**Quoted results, compared with the sources of the same commit.** [CI, Theorem 5]: hypotheses "s in (1,d-1) not an integer, k = ceil(s), (H): s <= 3 or ...", mu != 0 nice reflectionless; for d = 3, 1 < s < 2 they hold, k = 2: gives Prop. 2.2(a). [CI, Prop. 7.3]: h_kappa(R) <= C m R^{-kappa}, 0 < kappa < 4-2s, nu = chi_R mu, m <= mu(B(0,2R)); with 9R for R and sigma = s + kappa/2 in (s,2) this is the formula in the proof of Prop. 2.2(b), the cut-off is right. [CI, Theorem 1] (d >= 3, 1 < s < 4/3 + eta_d) and [CI, Lemma 2.2] (s_n -> s, the same Lambda, eps_n(T) -> 0; in Lemma 7.1 eps_n = 0): hypotheses hold, used correctly. [MP, Theorem E(a),(b)] (0 < s < d-1 = 2, continuous density of compact support): right. Remark 5.9: the form is Q_x of [CI, (1.7)] with p = -u: right.

**Does the first program compute the function of the text? Yes.** Own program `own_M.py` (written from (4.2), (4.3), (5.6), (5.11), (6.1) to (6.3) and the data format only; automatic differentiation, 80 to 1200 digits) against `verify_S.cpp`, which is compiled unchanged in a harness (`harness1.cpp`): (1) 240 random points (p,s), all four regions, log z down to -61: all 11 entries (10 entries of the scaled matrix and H) lie in the printed enclosures (width <= 2e-9); (2) 136 random cells with s-intervals up to the whole interval, 36 of them end cells z <= e^{-T}: at 6 random points of each cell (in the end cells with log z down to -T-450) the 8976 values lie in polynomial +- remainder. So the enclosures, also those at the limits z = 0, are right in every test. The factor is not exactly the one in the text, see Issue 2. The exact condition of Section 6.1 holds; numbers of terms 98, 122, 85: right.

**Second and third program: the same function, the same answer.** The exact term list of the second program (`gen11.py`: 126 groups, 13514 terms) agrees with `own_M.py` at 75 random points (log z down to -120), 675 entries, largest difference 1e-56. The third program: 160 random points and 120 random cells (18 end cells), 8360 entries, all inside. I read the three sources line by line for the logic of the tests: Lagrange remainders on the whole cell, affine part minus row-sum bound at the 8 corners (convexity), Gershgorin after a congruence, coverings of the half-plane (discs 1/e, 1/e, |p| >= e and the rectangle; disc 1/2 and |p| <= 1, >= 1; discs e^{-7/8} and |p| >= e^{3/4}), end cells with z in [0, e^{-80}] as an interval (sup of z^g |log z|^k): no gap found. The tangential diagonal entry of M in the polar frame is H, so M > 0 contains H > 0.

**Section 7.** Lemma 7.1, proofs of Theorems 1.3 and 1.4: derived again, right (eps_n(T) <= C_2 T^{s+1}/n; the ranges (1,4/3], [1.333,1.4] and openness fit together).

**Exact check of (4.1), (4.4), (4.5), (5.5)** for every one of the 309 terms (own program `flux.py`, rational arithmetic, end points of the interval): true for s in [1.333, 1.4] and also for [1.4, 1.402]; smallest margins of the exponents in (5.5): 0.79 at the pole, 0.63 at 0, 0.2 at infinity. Smallest eigenvalues of the scaled matrix (own search, not rigorous): 2.5e-4 (pole), 1.0e-4 (origin), 9.5e-5 (infinity); at s = 1.402 near infinity -4.4e-4: the remarks at the end of Section 6.4 are right.
**Introduction and sources (opened).** Question 1.2(a) of [JN19]: verbatim. [JN19, Prop. 3.3], [JN18, Lemma 7.1] (0 < s < d), [EN18, Conj. 1.1, Theorem 2.3], [CBFG23], companion papers [BC], [NI], [MI], [CB], [MP, Theorem F]: described correctly. All bibliographic data agree with Crossref.

**Complete runs of the programs.** First program: 25494 cells, 212792 evaluations, 18393115 boxes, 0 failures, all numbers of the table in Section 6.4 reproduced (17 minutes on one processor). Second: 68666 boxes, 116 strips, 0 failures. Third: 131762 + 734128 + 632359 + 3184376 = 4682625 boxes, 0 failures; for s in [1.4, 1.401] 0 failures too (3 minutes), so the remark eps_1 = 0.001 is right. `check_matrix.py`, `check_identity.py`: the printed numbers are reproduced. Library functions (own test `libm.py`, 60000 random arguments each): the largest errors of exp, log, sin, cos, sqrt are below 0.13 of the allowance 2^-50; the calls are made with rounding to nearest.

**End-to-end test (own programs, double precision, not rigorous).** (1) `endtoend.py`: five measures m with Gaussian densities, s = 1.333, 1.36, 1.37, 1.39, 1.4. gamma*Q[m], computed as an integral over R^3 from (4.15) only, against the integral over the half-space of R^4: the first line of (5.6) gives gamma*Q[m] with relative differences 4e-9 to 4e-8, and the second line gives 0 (at most 2e-8). So no flux is missing in Proposition 5.7, also at infinity, where the integrals converge slowly. (2) `gram.py`: the form Q of (4.15), again without extension and matrix, on 26 Gaussian densities (angular modes 0 and 1, centres and widths of all sizes around both singular points): smallest normalized eigenvalue 0.014, min Q/u(e_1)^2 = 0.054, 0.049, 0.045 for s = 1.333, 1.3667, 1.4. This agrees with (4.17).

**Sentence "not positive any more if s is larger than about 1.5" (Section 1.6):** it agrees with the working notes of the project (smallest eigenvalue -8e-4 at s = 1.5 for one weight and one function H). It is marked as numerical. Fine.
**Sheets N052, N047, N055** (all sentences that are new in commit 9d5132c28, against the paper): the statements, the ranges, the lists of open s and the outline are right. One sentence on credit is wrong, as in the paper (Issue 1); one wording (Issue 4).
**Form.** First page and pdfauthor: right. Acknowledgments sentence: right, no other name of a product, no e-mail address. First lines of all files of the folder: right. Own compilation: 13 pages, no undefined reference, no overfull box; all 18 references are cited; the titles of the companion papers are right.

## Log
- 30 December 2026, 14:33 PT: main.tex and STATUS.md read once; skeleton.
- 14:37 PT: Sections 2 to 5 and 6.1 derived again by hand, no gap. All three programs started.
- 14:38 PT: quoted results compared; second program: 68666 boxes and 116 strips, 0 failures (complete run, 1 minute with 2 threads); third program: 0 failures (complete run, 4 minutes); first program still running.
- 14:44 PT: own evaluation of M(p;s) compared with verify_S.cpp at random points and on random cells: agreement.
- 14:48 PT: second and third program compared with own evaluation; Section 7.
- 14:50 PT: exact conditions, eigenvalues, sources of the introduction; first issues.
- 15:02 PT: first program finished (all numbers agree); third program for [1.4, 1.401]; sheets, form, second complete reading of the text.
- 15:10 PT: end-to-end test of Proposition 5.7 and of (4.17) with own programs: agreement.
- 15:17 PT: final verdict, exact texts, test build of the corrections. Own programs and logs: `n047_AUDIT_paper_MR_1_code/` (`own_M.py`, `harness1.cpp`, `cmp1.py`, `cmp2.py`, `cmp3.py`, `flux.py`, `eig.py`, `libm.py`, `endtoend.py`, `gram.py`, `apply_corrections.py`, `logs.txt`).
