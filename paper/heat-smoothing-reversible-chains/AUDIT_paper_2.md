Curated by Paata Ivanisvili

# Paper audit 2: `paper/heat-smoothing-reversible-chains` (N213)

**Verdict: ACCEPT WITH FIXES.** All theorems and all proofs are valid as written. No fatal and no major issue; 3 minor (N1, N2, N4), 1 cosmetic (N3), 8 optional.
Read: `main.tex`, md5 956861aad014f791fce840cf5cf25122 (625 lines, 14 pages). Started: Thursday 31 December 2026, 01:03 PT. Finished: 01:34 PT. The report of the other auditor was not opened.

## 1. Statements
No fatal and no major issue. N1-N4 and O1-O8 are in Sections 2 and 3.

| Statement | Verdict | What was checked |
|---|---|---|
| (1.2), (1.6), (1.7), (1.8) | VALID | Cauchy-Schwarz gives 4(p-1)/p^2; upper factor 1 for ab >= 0 (AM-GM), 2 for a > 0 > b (Young) |
| Theorem 1.1, Lemma 2.1 | VALID | (2.1) at x = 1 and x = M; all 2M eigenvalues; kappa = 1/p'-1/2; (2.3), also for m = 1; Riemann sums; the energy of f_{G,M} is Theta, because f_p(M+1) = 0 |
| Remark 2.2 | VALID | tree with beta^{x-1} vertices at level x; all numbers in (b) recomputed; (c) Hahn-Banach |
| Theorem 1.2, Lemma 3.1 | VALID (O4) | v, W, (3.2); Y is the annihilator of Z; compactness for all S^m K together, support of F, Fatou, strip |
| Theorem 1.3(a), lower bound; Lemmas 4.1, 4.2, 4.3 | VALID | see Section 4; arg of p/2+(p-2)/2 e^{i alpha}, harmonic measure, 4 log 8 < 9, (4.1), a_p |
| Theorem 1.3(a), upper bound | VALID | (4.2)-(4.5); h = (p-2)/(4p), growth e^{h abs(s)}, abs(c_m) <= e^{h l}, argument of the sine <= 0.457 h, ph+1-p/2 = -(p-2)/4, n = L, l = sqrt L; the finite chains are the even functions of Section 2 with beta = e^rho and M+1 points |
| Theorem 1.3(b) | VALID (O2) | e^{-5/2}(8e^{-5/2})^L <= 0.054 |
| Theorem 1.4 | VALID (O7) | Farkas for the finite system, shift by tau w^1, injectivity of the linear forms, inverse limit, Markov-Kakutani |
| Corollary 1.5, Remark 5.1 | VALID | N+eps(I-E), rational eigenvalues, common denominator; values z and z' at (+-1,1,...,1) |
| Theorem 1.6 and the text after it | VALID | (6.1)-(6.3), both cases of Hoelder's inequality, constant 2^{1+p-q} |
| Theorem 7.1 | VALID | products of signs; separation from a closed convex set |
| Theorem 7.2 and the text after it | VALID (N2) | k_0(t+kappa), (nm+1)e^{-delta m}, q_1 = 1+e^2(p-1); change of time for general chains |
| Proposition 7.3 | VALID | AM-GM, Jensen, (1.6) |
| Theorem 7.4 | VALID (N1, N2) | see Section 4 |
| Theorem 7.5, example | VALID | law of eta_i psi_t(g_i); C = pi^2/(4w^2)+1 <= 4/w^2, constant w^2/(2p) |
| Proposition 7.6, commuting involutions | VALID (O5) | see Section 4; E_i F_y = (E_i f)_y, mean over y |
| Remark 7.7 | VALID | density, energy 0.0645, d* = 2.9142, quotient 0.0222 < 0.023, finite quotients |
| Proposition 7.8 and the text after it | VALID (O1) | abs(a-b) < l_-, 8 sqrt(beta) > l_+; (NH)(1), (NH)(2), (N^2H)(1), order (beta-1)^3 |
| Section 1.4 (what was known) | VALID WITH FIX (N3, N4) | see Section 6 |
| Section 8 | sensible | nothing in the paper answers these questions |

## 2. Necessary changes (old text, new text)
All old texts occur exactly once. The program `AUDIT_paper_2_code/fixes.py` makes the changes.

**N1 (minor), line 509, proof of Theorem 7.4.** Wrong section number: w_tau, N_tau and N*_tau are defined in Section 1.5 ("The method") of [GS]; Section 1.4 there is "The dual form, and consequences".
```
OLD: We use the notation of \cite[Section~1.4]{GS}: for
NEW: We use the notation of \cite[Section~1.5]{GS}: for
```

**N2 (minor), line 507, after Theorem 7.4.** Section 1.3 ("is true for all functions") and the text after Theorem 7.2 ("in Gauss space for all functions") claim more than Theorem 7.4, which is stated for polynomials. The larger claim is true; one sentence is missing.
```
OLD: so in the second inequality the factor $p-1$ cannot be replaced by a number less than $\frac p2$.
NEW: so in the second inequality the factor $p-1$ cannot be replaced by a number less than $\frac p2$. The polynomials are dense in $L^p(\gamma)$ and invariant under $P_t$, so they are a core of $N$, and both inequalities hold for all $f\ne0$ in the domain of $N$ in $L^p(\gamma)$.
```
(Or write "for all polynomials" in both places.)

**N3 (cosmetic), line 130, Section 1.4.** (1.5) is the energy form, and this is Theorem 1.18 of [HMO17]; Theorem 1.17 is the equivalent bound for the decay.
```
OLD: see \cite[Theorem~1.17 and Proposition~5.5]{HMO17}; so
NEW: see \cite[Theorems~1.17 and~1.18 and Proposition~5.5]{HMO17}; so
```

**N4 (minor), line 132, Section 1.4, "The cube, p > 2".** The sentence "Better exponents of t follow from complex hypercontractivity" is not true for all p > 2. The exponent in place of 2 is 1/beta_p with beta_p = (2/pi) arcsin(2 sqrt(p-1)/p), and it is less than 2 only for p < 4+2 sqrt 2 = 6.83. Ivanisvili and Nazarov say so themselves after their Corollary 1.1: for p > 4+2 sqrt 2 the bound of Meyer is better. [GS, Section 1.3] has the restriction.
```
OLD: Better exponents of $t$ follow from complex hypercontractivity, see Eskenazis and Ivanisvili \cite[Theorem~11]{EI20} and Ivanisvili and Nazarov \cite{IN22}.
NEW: For $2<p<4+2\sqrt2$ better exponents of $t$ follow from complex hypercontractivity, see Eskenazis and Ivanisvili \cite[Theorem~11]{EI20} and Ivanisvili and Nazarov \cite[Corollary~1.1]{IN22}.
```

## 3. Optional changes
The exact replacements are in `AUDIT_paper_2_code/fixes.py`. O1 and the credits O2, O3, O7, O8 are recommended.

* **O1, line 574, before "Hence a certificate for $p=4$".** On the cube the eigenvalues are integers and the degrees obey a parity rule. A reader may think that a certificate could use this. It could not; add: `As in the proof of Corollary~\ref{cor:nofield} one can have even positive integers as eigenvalues here, because the inequalities $|a-b|<j<a+b$ for $j\ne0$ are strict. Then $j\equiv a+b$ modulo $2$, as on the cube.`
* **O2 (credit), after Theorem 1.3, before "The next theorem explains".** On the cube a bound like (b) was known. Also (b) is true for values in any Banach space X: apply Lemma 4.1 to E<k,P_t f> with k in L^{r'}(X*). Add: `Part (b) is true, with the same proof, for functions with values in any Banach space, and it implies $\|Nf\|_r\ge\frac d{10L}\|f\|_r$. On the cube, for functions with spectrum in $[d,d+m]$, a bound $\|Nf\|_r\ge c\,\frac dm\,\|f\|_r$ is due to Eskenazis and Ivanisvili \cite[Theorem~10]{EI20}, for $1<r<\infty$ and values in $K$-convex Banach spaces, where $c$ depends on $r$ and on the space.`
* **O3 (credit), line 136.** Strichartz says explicitly that there are no such functions with a transform supported on a nontrivial subset: `cannot vanish on an interval, and by duality` -> `cannot vanish on an interval \cite[Section~6]{Str83}, and by duality`.
* **O4, line 81, after Theorem 1.2.** I_p is defined for finite chains only. Add before "This is an interval": `Here $I_p(f)$ is defined as for finite chains, with the integral over $[0,R]$ with the weight $e^{-x^2/2}$ in place of $\E$.`
* **O5, line 545, Prop. 7.6.** The factor kl/2 is right if each transposition is counted once: `For every pair $y\in Y_x$, $y'\in Y_{x'}$ with $x\ne x'$ we take` -> `For every unordered pair $\{y,y'\}$ with $y\in Y_x$, $y'\in Y_{x'}$ and $x\ne x'$ we take`.
* **O6, line 523, end of the proof of Theorem 7.4.** The letter x means e^{2 tau} in this proof; points of R^n are y there: `C\exp\frac{(|x|+1)^2}{2rA}` -> `C\exp\frac{(|y|+1)^2}{2rA}`.
* **O7 (credit), line 112, after Theorem 1.4.** The easy half of the duality theorem has a known pattern; the sheet N213, item (xxii), names the source, and I compared it. Add: `The step from \textup{(F)} to \textup{(U)} uses a known device: an inequality for two points gives an inequality for all symmetric Markov semigroups; see Carbonaro and Dragi\v{c}evi\'c \cite[Section~7]{CD17}, who use it with a Bellman function. The converse is the main point of the theorem.` New reference before [CS74]: `\bibitem[CD17]{CD17} A.~Carbonaro, O.~Dragi\v{c}evi\'c, \emph{Functional calculus for generators of symmetric contraction semigroups}, Duke Math.\ J.\ \textbf{166} (2017), no.~5, 937--974; arXiv:1308.1338 (numbers of the arXiv version).`
* **O8 (credit), line 130, after (1.5).** [GS, Section 1.3] names an earlier source for functions with mean zero; this paper does not. Add after "so the linear rate holds if $d$ is the spectral gap.": `For diffusions and $p>2$ such a bound, with another constant, was proved before by Cattiaux, Guillin and Roberto \cite[Theorem~1.4]{CGR10}.` New reference before [CS74]: `\bibitem[CGR10]{CGR10} P.~Cattiaux, A.~Guillin, C.~Roberto, \emph{Poincar\'e inequality and the $L^p$ convergence of semi-groups}, Electron.\ Commun.\ Probab.\ \textbf{15} (2010), 270--280; arXiv:1003.0784 (numbers of the arXiv version).`

Test on copies: with N1-N4, and with N1-N4 and O1-O8, the paper compiles without warnings and without overfull boxes, and all numbers of statements, equations and sections stay the same. In both cases it has 15 pages in place of 14 (page 14 is full now).

## 4. Own derivations
Every proof was derived from the printed text, and all formulas were read a second time at the end. No gap was found.

**The three statements that nobody else had read**
* **Prop. 7.6.** One transposition for every UNORDERED pair {y,y'}, y in Y_x, y' in Y_x', repeated r_xx' times. Nf(y) = 1/2 sum_x' m_x' r_xx' (f(x)-f(x')) = (kl/2) N_X f_X(x), because m_x' r_xx' = k l w(x,x')/pi(x). E over Y with the counting measure is k times E over (X,pi). So I_p and all eigenvalues are multiplied by kl/2: VALID. The walks have rational pi and w for rational beta, and every beta in (1,1+min{1,c'/4}] is admitted in Section 2.
* **Theorem 1.3(a), lower bound.** Lemma 4.1 (Taylor polynomial of 1/A; 2^L binom(2L,L) <= 8^L), Lemma 4.2 (p/2+(p-2)/2 e^{i alpha} lies in the cone of the angle arcsin(1-2/p) = pi/2-theta_p), Lemma 4.3: |U| <= 8^{-L} on the rays for rho >= rho_0 = 4L log 8/gamma; harmonic measure (2/pi) arctan((T/rho_0)^{pi/(2 theta)}) >= 1/2 min{1,...}; needed: >= 1/(3L); T = rho_0 (2/(3L))^{2 theta/pi} <= 4 log 8 L^{1-2 theta/pi}/gamma, 4 log 8 = 8.318 < 9. cos theta_p = 1-2/p, 1-2 theta_p/pi = omega_p. (4.1): 1/2 <= 2T p^2/(4(p-1)) I_p, a_p = (p-1)(p-2)/(9p^3): VALID.
* **Theorem 7.4.** d w/d tau = 2x sum d dbar w (A' = B' = x), D_j w = -zeta_j w, int (NK) Phi w = sum int d_jK D_j Phi w; J' as printed; (1-u')x r/2 = u'(1-r/2) for u' = rx/(rx+2-r); tau -> 0; density; |K_sigma| <= C exp((|x|+1)^2/(2rA)), rA > 1; e^{2 tau} = 1+(2/r)(e^{2t}-1), 2/r = 2(p-1)/p. VALID, given the quoted statements of [GS] (compared, see Section 6).

**The others:** Theorem 1.1, 1.2, 1.3(a) upper bound, 1.3(b), 1.4, Corollary 1.5, 1.6, 7.1, 7.2, Prop. 7.3, 7.5, 7.8, Remarks 2.2, 5.1, 7.7: every formula derived again, all correct; the main points are in the table of Section 1.

## 5. Own tests
Programs: folder `AUDIT_paper_2_code/`. Evidence, no part of a proof. The five programs of the writer run and give the numbers in STATUS.md.

1. **Remark 2.2(b)** (`walk_min.py`, own program, null space of the low modes with 400 digits): p = 4, beta = 9, d = 7.83: 0.576, 0.486, 0.442, 0.417 for M = 24, 48, 96, 160; limit bound 0.3923. The printed numbers are right. (My first version did the orthogonalization in double precision and gave 0.395, 0.393 for M = 96, 160. That was wrong: the entries of the null space have the size 1e25 to 1e43.)
2. **Theorem 1.6** (`checks.py`): 3000 random chains with 3 to 7 points, p = 2.2, 3, 4, 7, both directions: largest quotient to the bound 0.777; error of N^ v^ = ((N+a)v)^ below 3e-15.
3. **Prop. 7.6**: beta = 3/2, M = 3: 114 points, 8370 transpositions; N f = (kl/2) N_X f_X up to 3e-14.
4. **Theorem 7.4**: 4000 random polynomials in two variables with complex coefficients, degree <= 6, p = 2, 2.5, 3, 4, 6: both inequalities hold (equality up to rounding for single Hermite components with p = 2).
5. **Remark 7.7**: 0.06450, 2.91421, quotient 0.02213 < 0.023. **Text after Prop. 7.8**: for beta = 1.02, 1.05, 1.2, 1.5, 2 between 2.9 and 4.9 per cent of |e_1^2|^2 lies above 2 lambda(theta_1). **Section 7.3 (example)**: e^{-tN}psi >= e^{-Ct}psi for w = 1, .7, .4.
6. **Theorem 1.2** (`curv.py`, p = 4): the minimum of I_4(f)/(D R^2) decreases with R: D = 1: 0.87, 0.67, 0.53, 0.47, 0.41 for R = 3, 5, 7, 9, 11; D = 3: 0.78, 0.70, 0.61, 0.57, 0.50. The limit is at most 3/(16 D). The convergence is slow, as for the cycle walks.
7. **Lemmas 4.1, 4.2 and the lower bound of Theorem 1.3(a)** (`wedge.py`): quotients to the bounds at most 0.125 (Lemma 4.1) and 1 (Lemma 4.2 on the boundary rays; for the angle 1.12 theta_p contractivity fails, so the test can see it); I_p(f) >= 9 a_p L^{-omega_p} lambda_1 in 20000 random cases.
8. **O1** (`rule.py`): walk with beta = 2, M = 24, eigenvalues changed to even integers, eigenfunctions kept: the rates stay positive, and the 380 coefficients of the products f_a f_b obey the product rule and the parity rule. **O2** (`banach.py`): 3000 random chains, values in l_1 and l_infinity, r = 1, 2, 4, infinity: both bounds hold.
9. **Theorem 1.3(a), upper bound** (`explicit.py`): the explicit function of Section 4.4, without the cut at n. |Psi| <= e^{h|s|}, and no frequency below j_0 (up to 1e-13). For p = 4 and l = 50, 200, 1000, 5000: I_4(f) = 0.216, 0.221, 0.220, 0.219 stays bounded, lambda_1 = 0.31, 0.40, 0.52, 0.66 grows, and the quotient is 0.69, 0.55, 0.43, 0.33. For p = 10 and l = 50, 200, 1000, 3000 the quotient is 0.32, 0.23, 0.16, 0.12. The eigenfunctions and eigenvalues of the finite chains are right.
10. **Proof of Theorem 7.4, inequality for polynomials K** (`holo.py`): 4000 random complex polynomials in one variable, 1.05 < r < 1.95: the quotient of the two sides is at most 1 (with 1.25 r/2 in place of r/2 in u it reaches 1.69, so the test can see an error). For K = e^{a zeta} with imaginary a there is equality by hand calculation, so u(tau) is best possible.

## 6. Quotations and credits; formal points
Opened and compared:
* [GS] (`paper/heat-smoothing-gauss-space`, md5 554533c892461f87650271c66da840b7, final, version 1.0): Theorem 1.1, Theorem 1.4 (convexity on (0,infinity), complex polynomials), Lemmas 3.1, 3.3, equation (3.1): as quoted. **The notation is in Section 1.5, not in Section 1.4** (necessary change).
* [HMO17] arXiv v. of July 2015: Conjecture 1.1 (1 < p < infinity), Theorem 1.3 with the remark after it, Theorem 1.17 (the energy form is Theorem 1.18), Proposition 5.5: as quoted.
* [MN14] arXiv: Lemma 5.4 (p >= 2), Remark 5.5 (questions 2 and 3 refer to Lemma 5.4, so p >= 2): as quoted.
* [HI26] arXiv:2612.36345, 22 December 2026: Theorem 1.1 has real d-tails f with ||N f||_p < eps d ||f||_p, 1 <= p <= q < 2: as quoted.
* [Cort26] version 2 of 17 December 2026: Theorem 1 (rate (p-1)/(256p^2) d/(1+floor(log2 d))^2) and Theorem 5 (at most 2/p+O((log(d+1)/d)^{1/2})): as quoted. [OL] Theorem 1.1(c): 1/75: as quoted. [EI20] (arXiv version): Theorem 11 is the right number; Theorem 10 is not quoted, see O2. [IN22] Corollary 1.1 and the remark after it: see N4. [CD17] (arXiv version, Section 7): see O7. [CGR10] (arXiv version 2, Theorem 1.4; diffusions, p > 2): see O8.
* [Str83, Section 6]: "the Fourier expansion of a function in L^p for p < 2 will be analytic in lambda, so there can be no such (nonzero) functions whose Fourier expansions are supported on nontrivial subsets": as quoted, see optional change O3. [MRSS04, Theorem 3.4]: holomorphic in a strip: as quoted. [DST88]: the L^p spectrum of hyperbolic space is a parabolic region that depends on p: as quoted. [CMS00] (extracted text): the L^p spectrum on the homogeneous tree is the image of a strip that depends on p: as quoted. [LP95]: sector arccos|1-2/p|, confirmed by the introductions of Haase-Kunstmann-Vogt and of arXiv:1503.02895.
* Bibliographic data of [CMS00], [CS74], [DST88], [EI20], [HMO17], [IN22], [Kes59], [LP95], [Mey84], [MN14], [MRSS04], [Str83]: agree with Crossref.
* **Formal points.** Own build of the audited text: 14 pages, no warnings, no overfull boxes, the same text as main.pdf. 18 references, all cited, in alphabetical order. Author line, PDF data and acknowledgment are as in the other papers of the project.

## 7. Not checked
* Not opened: [CS74], [Kes59], [Tur84], [BGL14], [Mey84]. The full text of [LP95] could not be opened; the angle is confirmed by later papers. [Str83] was seen only as extracted text.
* The proofs of [GS], [OL], [HI26], [Cort26] and of the other sources were not read again; only their statements were compared. Theorems 7.4 and 7.5 and the remarks on Gauss space depend on [GS].
* Novelty: only three short searches (general symmetric semigroups; lower Bernstein bounds; chains as quotients of sums of transpositions). They gave no earlier source for Theorem 1.1, Theorem 1.2 or Prop. 7.6. The known counterexamples of Li and Sire (arXiv:2109.07952) are for powers of the Laplace operator that do not generate Markov semigroups. The paper itself says that the search was brief.
* From the target folder I saw only the table of verdicts and the list of steps in one report, and from the sheet N213 the items (xii), (xiv), (xix)-(xxii), all after my own derivation.
