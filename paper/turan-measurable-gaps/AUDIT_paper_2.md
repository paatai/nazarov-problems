Curated by Paata Ivanisvili

# N129, paper turan-measurable-gaps: paper audit 2 (hostile referee)

**Verdict: ACCEPT WITH FIXES.** Paper: 0 fatal, 0 major, 1 minor, 3 cosmetic. Sheet: 1 minor. Finished 2026-12-30 00:41 PT.
Read: paper/turan-measurable-gaps/main.tex, md5 f8c1298b853955379442a32d41575718 (464 lines), main.pdf md5 53b9bd8ac133428243b7ee9000762fd9; sheet problem.tex md5 61eb24351deef19320789c9a006e5fb1; commit 839ebf735.
Started 2026-12-30 00:23 PT. Not read: the report of the other auditor.

## Result

All proofs were read line by line and the main steps derived again; details are in the notes below. No statement had to be changed.

**Points of special care.** Lemma 3.2 (Goluzin, area method, new text): statement and proof VALID. Lemma 2.3 (case of equality): VALID, also with vanishing coefficients and for real intervals.

| Statement | Decision |
|---|---|
| Theorem 1.1 (gaps at most 2.19/\|I\|, factor n c_n(r)) | VALID |
| Theorem 1.2 (symmetric lists, factor c_n(r)) | VALID |
| Corollary 1.3 | VALID |
| Theorem 1.4 (constant 21, geometric mean) | VALID (constant recomputed: 20.9875) |
| Lemma 2.1, Corollary 2.2 | VALID |
| Lemma 2.3 | VALID |
| Lemma 3.1, Lemma 3.2, Lemma 3.3, Remark 3.4 | VALID |
| Lemma 4.1, choice of the nodes, (4.1), (4.2), Remark 4.2 | VALID |
| Lemma 5.1; Sections 5.2 to 5.7 | VALID |
| Quoted results: [L1, Theorem 1.3], [L2, Theorems 1.1, 1.2, Prop. 1.4, Lemmas 10.2, 10.3], Friedland Theorem 1.2, NSV Section 2 | agree with the sources |
| Section 1.3, paragraph "Univalent functions" | VALID WITH FIX (issue 1) |

### Issues (fatal: none; major: none)

**1 (minor; Section 1.3, line 107).** "The quotient of two functions u, v takes no value twice if and only if no nontrivial linear combination of u and v has two zeros" is false for functions with common zeros
(u = z^2, v = z), and the paper applies it to such functions: for n >= 4 every combination has the n-2 >= 2 common zeros. The proof of Lemma 3.1 is correct, because it uses q/omega. Replace the first sentence by
```latex
The quotient of two functions $u,v$ takes no value twice if and only if no nontrivial linear combination of $u$ and $v$ has two zeros besides the common zeros of $u$ and $v$.
```
**2 (cosmetic; Section 1.4, line 110).** The argument of the expression itself may be near pi (the derivative is negative between x^* and x). Replace "Goluzin's inequality shows that its argument is smaller than $\pi/2$ if $h|I|\le2.19$" by
```latex
Goluzin's inequality shows that, up to a real factor of known sign, its argument is smaller than $\pi/2$ in absolute value if $h|I|\le2.19$
```
**3 (cosmetic; Section 5.4, line 341).** $(S_m)$ is one-sided. Replace "do not change under affine changes of the variable" by
```latex
do not change under increasing affine changes of the variable
```
**4 (cosmetic; line 55).** The bound $c_n(r)\le(4r)^{n-1}$ is in the proof, not in the statement, of [L1, Theorem 1.3]. Replace "by \cite[Theorem~1.3]{L2} and by Laplace's formula" by
```latex
by \cite[Theorem~1.3 and its proof]{L2} and by Laplace's formula
```

### Sheet problem.tex (one minor issue)

**S1 (lines 80 and 185).** By Theorem 1.2, inequality (*) holds with A = 4 and without any factor for symmetric lists with gaps at most pi/|I|. Both lists of settled cases omit this. Line 80: after "(fourth item)" insert
```latex
, and for symmetric lists of frequencies whose gaps are at most $\pi/|I|$ (fifth item)
```
Line 185: replace "then $(*)$ holds with $A=4$ up to the factor $n$." by
```latex
then $(*)$ holds with $A=4$ up to the factor $n$; for symmetric lists with gaps at most $\pi/|I|$ it holds with $A=4$ and without this factor.
```
Otherwise the two items on this paper agree with it. After the audits "draft" has to be changed (lines 36 and 199).

### Optional improvements

O1 (end of the first paragraph of Section 1.1): after "up to a factor $n$, for all lists of frequencies without large gaps" add ", and without this factor for symmetric lists". O2 (Section 1.1): for products add "(here $n$ need not be the number of terms)".
O3 (Section 5.5): by (1.2) the constant 4e for intervals can be replaced by 4; then Turan's book is not needed there.

### Not checked

The LaTeX source was not compiled (no TeX here). Not opened: Goluzin, Boole, Turan, Remez, Nehari, Langer, Troch, Carnicer-Mainar-Pena (for the last four the bibliographic data agree with Crossref) and Nazarov 1993. For the latter a published summary
(C. Marx) confirms Lemma 1.3 (Langer's bound, same form) and the order reduction; "Section 1.4" agrees with the hostile audit. No proof depends on these sources except through the classical theorems of Descartes, Banach, Boole and Turan.

## Notes, section by section
**Sections 1.1, 1.2 (statements).** (1.2): c_n <= n rho^{n-1} from sum(2k+1) = n^2; c_n <= (4r)^{n-1} rechecked with P_k(2r-1) <= C(2k,k) r^k. Lower bound T_{n-1}(2r-1) >= rho^{n-1}/2: correct.
Corollary 1.3 follows from Theorem 1.1 (inserted frequencies with coefficient 0); K and the remark on o(n/|I|) correct. Credits: see below.
**Lemma 2.1.** VALID. (a) sign rule for real exponential sums, measure of theta = ang_j, Banach indicatrix folded mod pi. (b) signs in (2.2): lambda_1 dominates at +i infinity, lambda_n at -i infinity;
zeros on the boundary lines handled by a smaller strip. n = 1: both sides 0.
**Corollary 2.2.** VALID. (b) four cases m+|phi|+ang(phi+m) <= 2 pi rechecked, also m = pi and phi = pi; zero coefficients by Hurwitz. Dimension n-k after the corollary: correct.
**Lemma 2.3 (case of equality; new).** VALID. Zero coefficients: gaps of the shorter list are blocks of k_s gaps of Lambda, sum k_s <= n-1; term < (k+2)pi <= 2 pi k for k >= 2 (strict because h(beta-alpha) < pi);
if all k_s = 1 then an end frequency is missing and sum k_s <= n-2. So N < n-1 in both cases. No zeros on the two lines (wider strip still has h l' <= pi). Equality forces V_beta = total variation,
so the argument is nondecreasing; d/dy arg q(beta+iy) = Re(q'/q): sign correct. Real version: alpha < a, beta in (tau,b], continuity at tau. n = 1 trivial.
**Lemma 3.1.** VALID. Width of Sigma is pi/h, so Cor. 2.2(b) applies. No common zero of u/omega and v/omega (choose a second point), f injective and open, image not the whole sphere, basis change v' = u-cv.
(3.1): sign of Phi_f rechecked; s in T allowed. Moebius invariance and the polynomial case f(z) = z correct.
**Lemma 3.2 (Goluzin, new text).** VALID, statement and proof. Re-derived: F is symmetric and exists on D x D; Psi' dw is holomorphic at infinity because sum gamma = 0, and its domain (complement of G(|zeta| <= R'),
max|z_mu| < R' < R) is simply connected; Psi(G(zeta)) = g(zeta) - sum x_j zeta^{-j}/j + const; dA-formula with boundary of M = -Gamma, large circles contribute O(1/rho); result pi(sum |x_j|^2 R^{-2j}/j - sum j|g_j|^2 R^{2j});
R -> 1: left side by monotone convergence, right side since |x_j| <= C max|z_mu|^j; g_0 drops out because sum delta = 0. Numerical test with 8 univalent functions (goluzin.py): ratio at most 1, with equality for the Koebe function.
**Lemma 3.3 (sign rule), Remark 3.4.** VALID. (a) tan maps |Re w| < pi/4 onto D; Phi_f = kappa' Phi_G; e^B formula and gamma, delta rechecked; Q(gamma) = 2 log cos((u1+u3)/2) - log cos u1 - log cos u3 <= -2 log cos 1.095 = 1.5616 < pi/2.
(b) real structure of U; f maps the real interval onto an open arc of the circle, hence monotone after a real Moebius map; signs from the poles at x^* and x. 2.1947... correct.
**Lemma 4.1.** VALID. Exact identity l_j(x-delta_j;t') = l_j(x;t''); t''_i in (t_j,t_i] for i > j, in [t_i,t_j) for i < j; in the stated order no two nodes meet, all stay in [t_1,t_n]; T has n-2 points (empty for n = 2).
**Choice of the nodes, (4.1).** VALID. sigma(E') = J for compact E' (both cases y > a, y = a); delta_j = |[a,t_j] \ E'| nondecreasing; a+e < x because E is closed and x not in E.
**Theorem 1.1.** VALID. (4.2): |I'|/e <= r and c_n increasing. Fekete points in the closed interval J, |l_j| <= 1 on J, x-delta_j in [a,x]; compact exhaustion with c_n continuous; second inequality from (1.2).
**Theorem 1.2.** VALID. dim V_0 = n-1, at most n-2 zeros in J because x is a further zero; n alternation points; w(x) = 1; sign of l_j(x;t') is (-1)^{n-j}; all evaluation points brought to x by Lemma 2.3
(n-1 zeros in [a,t_n'], h(x-a) < pi, t_n' < x-delta_j); works for complex p. Limit case h|I| = pi by uniform convergence.
**Corollary 1.3.** VALID. **Remark 4.2.** Limit recomputed: arcs hE of angle h eps/2 and hJ of angle h eps, chord distances 2 sin((h|I|-2pi)/2) and 2, same constant C_n: ratio 2 sin((h|I|-2pi)/2), > 1 iff h|I| > 7pi/3. Correct.
**Lemma 5.1, first inequality.** VALID. Compact exhaustion; case N_0 = 0; subharmonic in each pole on the connected set (sphere minus E) with boundary E; Boole with multiplicities; int_0^1 log(1/v+a) = (1+1/a)log(1+a).
**Lemma 5.1, second inequality.** VALID. e^l is concave (Cauchy-Schwarz); 2.8131 + 1.1947a - e^{l(a)} >= 1.1e-4, minimum near a = 3/2.
**5.2.** VALID. (S_{n-1}) => Theorem 1.4 by theta_i-weights; m = 0; "exactly m+1 terms" since log(21(b-x_1)/|E|) >= 0.
**5.3.** VALID. Near c = b: cases x >= b-kappa (uses b-x >= tau(c)), k < m (|p| bounded on R), k = m (p = i^{-m}p^{(m)}(b) times the divided difference; difference would have a zero of order m+1;
Hermite-Genocchi). Existence: domain closed, W usc, W -> -infinity as x -> -infinity uniformly for c <= c_eps. Case x^* = c^*: difference formula recomputed, limit gives W <= m. (5.3): correct.
**5.4.** VALID. Re p'(0) = -m and |p| <= (1+|t|)^m from the maximum in x at the interior point 0 (c^* > 0); |p'(0)-i sigma| >= Theta (opposite signs); q has at most m terms, q(0) != 0; ess sup E = 1; the strict inequality gives the contradiction.
**5.5.** VALID. |I|/|J| = 1+sqrt t; G harmonic with boundary values gamma, growth O(log), jump at 0 bounded: Poisson integral by Phragmen-Lindelof; e^{iSz/2}p has frequencies in [0,S]; lower half-plane symmetric.
(The constant 4e for intervals is weaker than (1.2), so the use of Turan's lemma is safe in any normalization.)
**5.6, beginning.** Strip |Re z| < 3 has width 6: N_0 <= m+3S/pi. Poisson-Jensen formula for radius 3: correct.
**5.6, 5.7, Theorem 1.4.** VALID. p'/p = (u_x - i u_y) + sum(1/(t-z_k) + conj z_k/(9-conj z_k t)); |last sum| <= N/2; gradient of a positive harmonic function 2R/(R-t)^2 = 6/(3-t)^2 <= 3/2; u(0) >= 0 by Jensen;
Schwarz-Pick factor (2 Omega/pi) R/(R^2-t^2) correct. Numbers recomputed: 0.296497, 3.018553, 3.010105, 0.718610, coefficients of A 5.7466 and 2.5582, 12.49573 and 8.43106, final constant 20.9875 < 21 (20.9877 with the rounded coefficients 12.496 and 8.4311).
**Section 6.** Consequence of Cor. 1.3 for total length o(n/|I|): correct ((n+K)(4r)^K = e^{o(n)} for fixed r).
**Companion papers (opened).** [L1 in print] = paper/turan-exact-l2: Theorem 1.3 gives sup_I|p|^2 <= sum(2k+1)P_k(2r-1)^2 * mean_J|p|^2 for real frequencies, so (1.2) is right.
c_n(r) <= (4r)^{n-1} for all n, r >= 1: P_k(2r-1) = sum C(k,j)^2 r^{k-j}(r-1)^j <= C(2k,k) r^k and (2k+1)(C(2k,k)/4^k)^2 <= 3/4 (decreasing in k >= 1), so sum_{k<n} (2k+1)C(2k,k)^2 <= 16^{n-1}.
[L2 in print] = paper/turan-measurable-progressions: Theorems 1.1, 1.2(a), Lemmas 10.2, 10.3 as cited; Remark 4.2 agrees with them (the bound of Lemma 10.2 is attained for one arc).
**Sources opened by me.** Friedland, arXiv:2606.24823, Theorem 1.2 (geometric mean, absolute constant not specified, complex frequencies): described correctly. Nazarov-Sodin-Volberg, arXiv:math/0108212, p. 8: Markov-type "moving zeroes" argument, verbatim.
Crossref: Carnicer-Mainar-Pena, Langer, Nehari, Troch agree. [L2], [L3]: versions 1 and 1.3 are the current ones; "2e for polynomials" follows from Prop. 1.4 there (linear factors as limits of two-term factors; lower bound with (t-beta/2)^N).
**Sheet, items "frequencies without large gaps" and "all real frequencies, constant 21".** Statements, constants and proof outlines agree with the paper (compared line by line).
Nazarov 1993 could not be opened from here (mathnet.ru and web.archive.org do not answer); the places Theorem 1.5, Section 1.4, Lemma 1.3 agree with the older papers and with the hostile audit.
**Sheet, lines 80 and 185.** No error, but incomplete: by Theorem 1.2, (*) holds with A = 4 and WITHOUT a factor for symmetric lists with gaps at most pi/|I|; the lists of settled cases there do not name this case.
**Numerical attempts to refute (n129_paper_gaps_audit2_code/).** lemmas.py: Cor. 2.2(b) and Lemma 2.3 (150 sums with n-1 prescribed complex zeros), sign rule (1242 cases, h(b-a) = 2.19, and 3.10 for symmetric lists), Lemma 4.1 (2348 cases), n <= 6: no violation.
theorems.py: extremal ratios by linear programs for n = 2, 3, 4 and E = 1 to 3 intervals (260 cases): at most 0.47 c_n (symmetric) and 0.50 c_n (general); value for E never larger than for J (0.9987, 0.9997).
Lemma 5.1 (4000 cases): valid; values above 0 in a coarse quadrature disappear with a finer one.
**Records (opened after my reading).** AUDIT.md of the target: the three deviations of the paper from the audited text (Lagrange interpolation with Lemma 4.1, Lemma 2.3, proof of Lemma 3.2) are exactly the parts re-derived above. All fixes of the hostile audit are carried out.
Literature search (web, arXiv listing): no constant better than 316 for the supremum found; a talk of August 2026 (Mimica, Lazar, Loheac) still uses 316. Nothing contradicts Section 1.3.
