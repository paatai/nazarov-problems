Curated by Paata Ivanisvili

# Hostile audit A of targets/distributional-uncertainty-3 (N131, Theorems A and B)

22 December 2026, first version 06:12 PT, final version 06:15 PT. Audited file: `constructor_A.md`, md5 576f67edd8b385f55605b57dbf0d65a6. Also read: `NOTE.md` (md5 0108aad17b5c261e844a04570c7d25d3), `SKETCH.md`, `code_A/`, `blind_statements_A.md`; no other `blind_*` file. Notation as in the audited file; T = b|E|, a = |E|.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Lemma 1 (regularization of E) | **VALID** | new as far as I can tell; short, from Nazarov's Turan lemma |
| Theorem B (fragmentation of E costs only C e^{eta b\|E\|}) | **VALID** | new as far as I can tell |
| Theorem A (separated pieces: C(E,Sigma) <= C e^{(pi+eta) b\|E\|}) | **VALID** | new as far as I can tell |
| Optimality of the exponent in Theorem A | **VALID** | known (two intervals) |
| Both theorems with E and Sigma exchanged | **VALID** | |
| `NOTE.md`, Facts 1-3 | **VALID** | elementary; Fact 1 is worth one line on two sheets (Section 5) |

No fatal and no major issue. The fixes of Section 4 concern two degenerate cases, one overstatement in the discussion (F5), one citation, missing credits and the wording. The result is a partial result for N131: it does not change the known range pi <= kappa* < 10.6 for two general sets.

## 2. Line-by-line check

**Preliminaries.** 1/C <= delta <= 2/C follows from C = 1/(1-gamma), delta = 1-gamma^2 (N93, Section 2.2). P_E P_Sigma is Hilbert-Schmidt with norm (|E||Sigma|)^{1/2}, so the minimum in delta is attained. gamma(E,Sigma) = gamma(Sigma,-E); so the exchange of the roles is correct in both theorems (in Theorem B the new set is a union of intervals on the side of Sigma).

**(T1).** Theorem 1.3 of `paper/abn-constant`: one set a bounded interval, the other of finite measure, C <= (2 pi/eta_1 + 3/2) e^{(pi+eta_1)|B||J|}. It is applied to B = N and to the function P_{J_j} f, whose spectrum lies in the interval J_j. All hypotheses hold; the constant depends on eta_1 only.

**(T2).** Compared with the author's English text of N93: Theorem 1.5, sup_I |p| <= (316 |I|/|S|)^{n-1} sup_S |p| for n real frequencies ("arbitrary interval" by a linear substitution). Polynomial coefficients: the approximation by qM exponentials is uniform on I; if frequencies coincide there are fewer terms, which is harmless because 316|I|/|S| >= 1. The L^2 form: |S \ S'| < |S|/2 by Chebyshev, so |S'| >= kappa|I|/2; correct.

**(T3).** N93, Theorem 2.2, with 130 and 66. Correct. **(T4).** Fuchs-Slepian for large T, delta <= 1 for bounded T. Correct.

**Lemma 1.** 2Lc = y, q Lambda y = eta, y log(L/(2 pi e)) = R + eta: correct. Number of cells <= 1/((1-kappa)c) <= 2/c. Remainder: Cauchy's inequality and integration give the factor M/(2(2M-1)) <= 1/2. Summation over the cells is legitimate because the bound on a cell contains only the integral of |g_j^{(M)}|^2 over the same cell; then Plancherel, ||g_j^{(M)}|| <= (2 pi b)^M ||g_j||. From M >= LcT: 2 pi e c T/M <= 2 pi e/L < 1, and then the power 2M may be replaced by the smaller 2LcT; this holds also for M = 1 and small T. Turan step: 2B int_S |p|^2 <= 4B int_S |f|^2 + 4B int_S |f-p|^2, together 4B + 2 <= 6B. Exponent: 2qM Lambda <= 2q Lambda + 2q Lambda L c T = 2q Lambda + eta T. C_1 = (12q/kappa) e^{2q Lambda}. All correct.

**Theorem B.** R = 66q, |Sigma| <= qb, and (T3) gives e^{-66qT} <= 130 delta; so delta(E*,Sigma) <= 131 C_1 e^{eta T} delta. Correct.

**Theorem A.** kappa = eta/128, eta_1 = eta/8, eta_2 = eta/4.
- d^2/(8 sigma^2) = (pi+3)T; the bounds for phi_j on J_j and on J_i use only that J_i has distance >= d/2 from J_j^+. (5) follows because the errors on J_j and on the other J_i live on disjoint sets.
- Kernel: ||k_j||_1 <= 4((pi+3)T/pi)^{1/2} = 5.60 T^{1/2}; r = (2(pi+3)/pi) T/d = 3.91 T/d <= 4a/K; |N| <= |E*| + 2rQ_0 <= (1+3 kappa)a, because E* has at most Q_0 components.
- |N||J_j| <= (1+3 kappa)T; (pi+eta_1)(1+3 kappa) <= pi + 0.2222 eta (exact maximum 0.2016 eta). T_0 depends on q, eta, kappa_0, C_1, that is, on q and eta. Final exponent pi + 0.48 eta, and T^{-1} e^{0.52 eta T} is bounded below. For T < T_0: delta >= e^{-66 q T_0}/130. All correct.

**Optimality.** P_J = P_J P_Sigma for J in Sigma; correct.

## 3. The points of attack

1. *Uniformity in E.* E enters only through a = |E|: in the number of the cells of E*, in |E*|, and in |I \ E| >= kappa|I| on the other cells. No compactness and no limit in E is used.
2. *Lemma 1.* The danger is that Turan's lemma with qM frequencies costs e^{cT} with a large c. It does not, because the cells have length c a with a tiny c: the number of Taylor coefficients is y T/2 with y = eta/(q Lambda), and the Taylor error is still e^{-(R+eta)T/2} because L is exponentially large in 1/y. This is the only source of the enormous constants.
3. *One-interval theorem.* See (T1). N is even a finite union of intervals.
4. *Separation.* r/a = (2(pi+3)/pi) b/d does not depend on T. So K depends on q and eta only (K = 8Q_0/kappa), also as T tends to infinity. K = 3*10^218 for q = 2, eta = 1; for eta = 0.1 about 10^2451.
5. *Small b|E|.* Covered by (T3); in Lemma 1 the case M = 1 is correct.
6. *Is it trivial?* No. For a fragmented E the off-diagonal blocks P_{J_i} P_E P_{J_j} are not small for any separation (E periodic with period 1/|c_i-c_j|), and smearing by the cut-offs increases the measure of a fragmented E without bound. The regularization is needed.

## 4. Required fixes (all minor)

- **F1** (Section 4). If there is only one interval, no distance d is given; put d = Kb. (One can put d = Kb in all cases.)
- **F2** (Section 4). E* can be empty. Then N is empty, |N| = 0, and the use of (T1) is trivial. Say so.
- **F3** (Section 6). Donoho-Stark, Theorem 10 (p. 920): W an interval, T a union of n intervals of equal length, minimal separation Delta tending to infinity. The parenthesis "no rate" is not correct: the proof (p. 921) contains an additive error of order 1/Delta for fixed n and |T|. This error says nothing about leakages that are exponentially small in |T||W|. Correct the parenthesis. (Hogan-Lakey 2012 was not opened; leave it out or mark it so.)
- **F4** (Section 6). **Credits.** Spectra in unions of intervals are a known subject: O. Kovrijkine, Proc. Amer. Math. Soc. 129 (2001), no. 10, 3037-3047 (arXiv:math/0012186), Theorem 2: for spectra in n intervals of length b at arbitrary positions the constant in the Logvinenko-Sereda theorem depends on n, not on the positions. If |E| < infinity, R \ E is thick (intervals of length 2|E|, density 1/2), so this theorem gives C(E,Sigma) <= C_n^{1+b|E|}, with C_n doubly exponential in n. For lacunary sequences of intervals: O. Kovrizhkin, Contemp. Math. 320 (2003), 249-257, and J. Math. Anal. Appl. 288 (2003), no. 2, 606-633; M. Saucedo, S. Tikhonov, arXiv:2603.21950 (March 2026, unrefereed preprint). None of them contains the exponent pi or Theorem B.
- **F5** (Section 5, last clause of the sentence "so such pairs never beat intervals"; an **overstatement**). Theorem A gives the exponent pi b|E|, where b is the length of the windows. This is at most pi|E||Sigma| only if b <= |Sigma|, for instance if Sigma is a union of intervals and b is the length of the longest one. If Sigma is thin inside its windows (|Sigma| < b), Theorem A does not show that intervals of measure |Sigma| are worse. Write: "so unions of boundedly many, widely separated intervals never beat one interval". The paragraph "In particular" under the claims is correct as it stands.
- **F6** (Section 8). The sheet text must say that K is enormous and that E* may have the larger measure |E|/(1-kappa). "Fragmentation is harmless" is acceptable only together with the factor e^{eta b|E|}.
- **F7** (optional simplification). Since 0 <= phi_j <= 1, the operator phi_j(D) has norm at most 1 on L^2; the factor 6T^{1/2} in front of ||1_{R \ E*} f|| is not needed. Then Theorem A follows from Theorem B in a few lines (Section 7).
- **F8** (`NOTE.md`, Section 1). N134 has four passes now, items (4)-(8).

## 5. `NOTE.md` (N130(a))

The file contains no Proposition 4. It has Facts 1-3, a Section 4 (missing statements) and a Section 6 (proposed text, that is, Fact 1). I checked all of it.
- **Fact 1: correct and worth one line on the sheets N130 and N134.** A majorant of |f| on R is a majorant on R_-, and alpha_f(a) <= int_a^infinity Phi^2, beta_f(b) <= int_b^infinity Psi^2. So question (a) of N130 with a constant C implies N134 with the same C. It is elementary and orders the two problems; neither sheet says it now.
- **Fact 2: correct** (Theorem 1 of `distributional-uncertainty-2` for the pairs (a_k, K b_k); alpha_f(a_k) is of smaller order because C > 4 pi^2 K).
- **Fact 3: correct** (tau_f(R_k), sigma_f(R_k) = O(e^{-C' a_k b_k}); C^2 <= 8 pi^4 C'/c). For c > pi the conclusion f = 0 is Morgan's one-sided theorem and needs no condition on alpha, beta. Not for the sheet.
- Sections 3 and 4 are a fair description of the obstruction.

Accepted text for N130, end of "Our progress" (before the credits):
> \noindent\emph{Relation to N134.} In N134 the condition on $|f|$ is imposed on the whole line. Since a majorant of $|f|$ in distribution on $\R$ is also one on $\R_-$, a positive answer to question~(a) with some constant $C$ would give a positive answer to N134 with the same $C$. So a proof of (a) must in particular remove the logarithm in \cite[Theorem~2.4]{N93}; conversely, a negative answer to N134 would give a negative answer to (a).

Accepted text for N134:
> \noindent\emph{Relation to N130.} Question~(a) of N130 asks for the same conclusion when $\Phi$ majorizes $|f|$ only on $\R_-$. A positive answer there with some constant $C$ would give a positive answer here with the same $C$; a negative answer here would give a negative answer there.

## 6. Literature (22 December 2026)

Twenty-four arXiv queries (Amrein-Berthier, Nazarov's inequality, annihilating pairs, Logvinenko-Sereda, unions of intervals, multiband operators, Donoho-Stark, plunge region), three web searches, titles of all works that OpenCitations lists for Reznikov 2010 (4), Kovrijkine 2001 (69), Tikhonov-Yuditskii 2020 (10) and Jaming 2007 (65). Opened: arXiv:2607.19192 (one interval only; no statement on unions or on two general sets), arXiv:math/0012186, arXiv:2603.21950, arXiv:2610.32082 (introduction; multiband prolate matrices: number of eigenvalues in the transition region, not the top eigenvalue), Donoho-Stark 1989, pp. 920-922, N93 (Theorems 1.5 and 2.2). No version of Theorem A or B was found. **Novelty verdict: new as far as I can tell**, by short proofs from known tools.

## 7. Accepted wording for the sheet N131

> \item (New as far as we can tell.) \emph{Separated pieces.} For every integer $q\ge1$ and every $\eta\in(0,1]$ there are $K,C<\infty$, depending only on $q$ and $\eta$, such that the following holds. If one of the two sets, say $\Sigma$, is contained in at most $q$ intervals of length at most $b$ whose mutual distances are at least $Kb$, then $C(E,\Sigma)\le Ce^{(\pi+\eta)b|E|}$ for every measurable $E$ of finite measure. If $\Sigma$ contains an interval of length $b$, the exponent $\pi b|E|$ cannot be lowered. So for a union of boundedly many, widely separated intervals the exponent is that of the longest one, for every measurable $E$, and such pairs satisfy the corrected conjecture, although neither set need be an interval. (The value of $K$ given by the proof is enormous.)
> \item (New as far as we can tell.) \emph{Reduction to finitely many intervals.} For every $q$, $\eta\in(0,1]$ and $\kappa\in(0,\frac14]$ there are $Q_0,C<\infty$, depending only on $q,\eta,\kappa$, such that: if $\Sigma$ is contained in at most $q$ intervals of length at most $b$, at arbitrary positions, then for every measurable $E$ with $0<|E|<\infty$ there is a union $E^*$ of at most $Q_0$ intervals with $|E^*|\le|E|/(1-\kappa)$ and $C(E,\Sigma)\le Ce^{\eta b|E|}\,C(E^*,\Sigma)$.
> Both statements hold with the roles of $E$ and $\Sigma$ exchanged.

*Previous results* (new item): Kovrijkine's theorem and what it gives (F4). *What remains open:* two general sets; already pairs in which $\Sigma$ consists of two intervals with a gap comparable to their length; unboundedly many pieces.

*Short proof for the sheet* (checked; the step from B to A is simplified as in F7). Let $\delta(E,\Sigma)=1-\|P_\Sigma P_E\|^2$. This is the smallest value of $\int_{\R\setminus E}|f|^2$ for $\|f\|=1$, $\operatorname{supp}\hat f\subset\Sigma$, and $1/C\le\delta\le2/C$. Let $T=b|E|$.

(1) *Second statement.* Let $f$ be extremal for $\delta(E,\Sigma)$, $f=\sum_{j\le q}e^{2\pi ic_jt}g_j$ with spectra of $g_j$ in $[0,b]$. Divide $\R$ into intervals $I$ of length $c|E|$, and let $E^*$ be the union of those with $|E\cap I|>(1-\kappa)|I|$. There are at most $2/c$ of them, and $|E^*|\le|E|/(1-\kappa)$. On each $I$ replace the $g_j$ by their Taylor polynomials of degree less than $M=\lceil LcT\rceil$ at an end point; this gives $p_I$. By $\|g_j^{(M)}\|\le(2\pi b)^M\|g_j\|$ the sum of all $\int_I|f-p_I|^2$ is at most $q(2\pi ecT/M)^{2M}\le q(2\pi e/L)^{2LcT}$. If $I\not\subset E^*$, then $|I\setminus E|\ge\kappa|I|$, and Nazarov's Turan lemma \cite[Theorem~1.5]{N93} for the at most $qM$ frequencies of $p_I$ (polynomial coefficients are limits of exponential sums) gives $\int_I|p_I|^2\le C(q,\kappa)e^{2qM\Lambda}\int_{I\setminus E}|p_I|^2$ with $\Lambda=\log(632/\kappa)$. Choose first $Lc=\eta/(2q\Lambda)$ and then $L$ so large that $q(2\pi e/L)^{2LcT}\le qe^{-(66q+\eta)T}$. Summation gives $\delta(E^*,\Sigma)\le\int_{\R\setminus E^*}|f|^2\le C(e^{\eta T}\delta(E,\Sigma)+e^{-66qT})$, and $e^{-66qT}\le130\,\delta(E,\Sigma)$ by \cite[Theorem~2.2]{N93}, since $|\Sigma|\le qb$.

(2) *First statement.* By (1), applied with $\kappa=\eta/128$ and $\eta/4$, we may assume that $E$ is a union of at most $Q_0$ intervals (the measure grows by a factor $\le1+2\kappa$). Let $\Sigma\subset J_1\cup\dots\cup J_q$, let $d=Kb$ be the minimal distance, and let $f$ be extremal for $\delta=\delta(E,\Sigma)$. Let $\phi_j$ be the convolution of the indicator function of the $\frac d2$-neighbourhood of $J_j$ with the Gaussian density of standard deviation $d/(8(\pi+3)T)^{1/2}$. Then $0\le\phi_j\le1$ and $|\phi_j-\mathbf 1_{J_j}|\le2e^{-(\pi+3)T}$ on $\Sigma$, and the inverse Fourier transform $k_j$ of $\phi_j$ satisfies $\int_{|t|\ge r}|k_j|\le6T^{1/2}e^{-(\pi+3)T}$ for $r=4|E|/K$. Let $f_j$ be the part of $f$ with spectrum in $J_j$ and $N$ the $r$-neighbourhood of $E$. For $T\ge1$ we get $\|f_j\|_{L^2(\R\setminus N)}\le\delta^{1/2}+8T^{1/2}e^{-(\pi+3)T}$. Moreover $|N|\le|E|+2rQ_0\le(1+\kappa)|E|$ if $K=8Q_0/\kappa$, and some $f_j$ has norm at least $q^{-1/2}$. The theorem for one interval, applied to $N$ and $J_j$, gives $\|f_j\|_{L^2(\R\setminus N)}\ge c(q,\eta)e^{-(\pi+\eta/4)T/2}$. So $\delta\ge c(q,\eta)e^{-(\pi+\eta/4)T}$ for $T\ge T_0(q,\eta)$, and for smaller $T$ one uses \cite[Theorem~2.2]{N93}. $\square$

(In (2) T may be kept as b times the measure of the original set; the factor 1+2 kappa is absorbed: (pi + eta/8)(1+3 kappa) <= pi + eta/4.)

## 8. Numerics (evidence only)

`check_numerics.py` (own code; periodic model of length 16, step 1/64; alternating maximisation over E from 18-22 starts), b = 1, -log of the smallest leakage:

| \|E\| | one interval | two, gap 0.5 | gap 1 | gap 2 | gap 5 |
|---|---|---|---|---|---|
| 1 | 1.53 | 2.42 | 2.30 | 2.19 | 2.20 |
| 2 | 3.99 | 4.96 | 4.84 | 4.80 | 4.71 |
| 3 | 6.91 | 7.89 | 7.74 | 7.58 | 7.56 |

The best sets E are strongly fragmented (up to 12 components). The gain against one piece stays below 1 in the exponent and does not grow with |E|. This agrees with the constructor's table and suggests that Theorem A holds already for gaps of the size of b. `check_constants.py`: Taylor error, kernel norms, tails, exponents: all bounds hold.

## 9. What stays open

Gaps comparable to b (for two intervals of equal length and an arbitrary E this is the smallest open case); a bound for K of reasonable size; any number of pieces; two general sets.
