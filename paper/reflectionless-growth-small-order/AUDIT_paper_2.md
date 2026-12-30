Curated by Paata Ivanisvili

# Second hostile audit of paper/reflectionless-growth-small-order (N055)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 2, cosmetic 4. Audited: main.tex md5 9a40f4aea3ed7ae21f7f92042b357eea (13 pages), commit 2fa3287e9. Started Tuesday 29 December 2026, 23:40 PT, finished 23:56 PT. All proofs were derived again line by line. Numbers of formulas are those of the PDF; lines are those of main.tex.
(An older report with this file name, on version 3 of paper/reflectionless-growth, is in the repository as paper/reflectionless-growth/AUDIT_paper_2_v3.md, same content.)

## 1. Table of statements

| statement | verdict | what was checked |
|---|---|---|
| (1.2), (1.6), (2.1) | VALID | second integral as an iterated integral (inner integral first, needs int f = 0); dyadic sums |
| Lemma 2.1 | VALID | absolute convergence as a double integral under (2.1), exchange of x and y, q = 0 along radii with M(2R) <= 2^{g+1}M(R) |
| Lemma 2.2 | VALID | constants; algebra f chi(x)(chi(y)-chi(x)) - ... = (f(x)-f(y))chi chi - [f chi^2(x) - f chi^2(y)] |
| (3.1), Lemma 3.1 | VALID | choice of j, geometric sum 8^{-(j-i)}, pairs outside B(x,4rho), T_r = 0 for r >= l; constant depends on d, s only |
| Lemma 3.2 | VALID | mollified test functions, dominated convergence, weak limit |
| Prop. 3.3 => Theorem 1.3 | VALID | diagonal part uniform in eps, scales [1/N,N], theta -> 0 and then N -> infinity |
| Lemma 3.4 | VALID | bracket O(|y-x|^2); second term antisymmetric; third term gives the factor 1-theta |
| Lemma 3.6 | VALID | all exponents of the substitution, L_l in L^1 (theta > 0 used for l = 1), C_0, continuation for l = 0, 1, arguments p, q, a |
| Lemma 3.7 | VALID | both cases, (3.13)-(3.16), 32 theta_0, lower bound for m_0 for |xi| <= 2 and >= 2 |
| Prop. 3.5, Theorem 1.3 | VALID | j-hat(0) = 0, Plancherel, independence of theta |
| (4.1), (4.2), Lemma 4.1 | VALID | 3g = 2s; no smallness of the density at small scales is used |
| (4.3), (4.4), Lemma 4.2 (new proof) | VALID | sum over i -> min{1,(t/R)^s}; three parts; 2(g-s) = -2s/3; tail -> 0 for fixed T |
| Theorem 1.1 | VALID | end of proof |
| (5.1), Lemma 5.1 | VALID | n, 8^{bn}; limits psi_n -> 1_I; sign of the term with H; test function f = 1 for q |
| Lemma 5.2, (5.3), (5.4) | VALID | modulus of the cut-off V on R^d, powers of l, AM-GM |
| Theorem 1.2 | VALID | eta = alpha^{1/(s+1)}, exponent ((s+3)g'-2s)/(s+1) |
| Remark 6.1 (new, unchecked before) | VALID | (6.1) numerically for d <= 11, s <= 3, s >= d-3 (d <= 200); A < pi at theta = 0 from [SF, Prop. 4.3]; limits l, y -> infinity uniform; y -> 0 for l = 0, 1, >= 2; first-order term for l = 0 |
| Remark 6.2 | plausible, not proved in the paper (it says so) | symmetrization: the error is a thin-triangle integral of size (th-th')^2/(th+th'); the two limits are correct |

## 2. Issues
**1 (minor), Section 1.3, "The inequality", line 112: normalization of the density in the theorem of Tolsa and Verdera.** The text says "where $\theta$ is the density of $\nu$", just after $r^{-1}\nu(B(\cdot,r))$. With $\theta=\lim r^{-1}\nu(B(x,r))$ the formula is false; it holds for the density with respect to length. Checks: segment [-1,1] with density 1: both sides 2pi^2/3; unit circle: both sides 2pi^3 (with the other normalization the right side is 4pi^3). The source itself defines theta without the factor 2 and then says that theta coincides with the density with respect to length; only the second is compatible with its formula. Replace by:
`where $\theta(x)=\lim_{r\to0}(2r)^{-1}\nu(B(x,r))$ is the density of $\nu$ with respect to length.`

**2 (minor), Section 1.3, "Sequences of radii", line 108: a result of the companion paper is missing.** By [RM, Theorem 1] there is no nice reflectionless measure other than 0 if d >= 3 and 1 < s < 4/3+eta_d. So Theorems 1.1 and 1.2 are empty there, and the reader is not told (the other two growth papers say it). Replace "For $d-1<s<d$ there is no nice reflectionless measure $\mu\ne0$ \cite[Proposition~3.3]{JN19}." by:
`There is no nice reflectionless measure $\mu\ne0$ for $d-1<s<d$ \cite[Proposition~3.3]{JN19} and, if $d\ge3$, for $1<s<\frac43+\eta_d$ with some $\eta_d>0$ \cite[Theorem~1]{RM}; for these $s$ Theorems~\ref{thm:sequence} and~\ref{thm:large} are empty.`

**3 (cosmetic), abstract, line 37.** "where $C$ depends only on $s$ and $d$": in Theorem 1.3 C depends on phi, too. Replace by:
`where $C$ depends only on $s$, $d$ and the function that defines the density at a given scale`

**4 (cosmetic), Section 1.3, line 112.** [SF, Theorem 1.1] is the identity; that it is an integral of squares for s <= 3 is [SF, Corollary 1.3]. After "as an integral of squares" add:
` (the positivity is \cite[Corollary~1.3]{SF})`

**5 (cosmetic), open problem (3), line 629.** Tolsa's definition of a reflectionless measure is narrower. Replace "This is \cite[Question~4.10]{Tol26}." by:
`This is \cite[Question~4.10]{Tol26}; there it is also assumed that the Riesz transform is bounded on $L^2(\mu)$.`

**6 (cosmetic), sheet N055, problem.tex line 212, step 4.** The sheet describes the older proof of M(R) = o(R^g), not Lemma 4.2 of the paper. Both are correct. To agree with the paper, replace "If $\limsup R^{-g}M(R)$ were positive, then, [...] and the integral would be infinite. Hence $M(R)=o(R^g)$" by:
`Since $D_r(x)\le\int_r^\infty|U_t(x)|\frac{dt}t$, one gets for every $T\ge2$ the bound $(R^{-g}M(R))^3\le C(T^{-2s}+T^{-2s/3})+o(1)$ as $R\to\infty$, where $C$ may depend on $\mu$; the term $o(1)$ is $C\log T$ times the part of the integral with $r\ge R/T$. Hence $M(R)=o(R^g)$`

The texts 1-5 were compiled in a copy (without warnings, still 13 pages).

## 3. Optional improvements
* Remark 6.1, line 614: for s = 4 the condition (6.1) holds up to d = 15 [SF, Corollary 1.3(d)], strictly: `for $s=4$ and $6\le d\le15$` (add `see \cite[Corollary~1.3(d)]{SF} for $d\ge12$`).
* Open problem (3): for Ahlfors-David regular measures and s = d-1 the answer is yes (companion paper flat-reflectionless-measures); one sentence would help.

## 4. Sources opened / not opened
Opened and compared: arXiv:1507.08329v1 (Sections 1, 2.3, Prop. 3.3, Section 10; the quotation of Question 10.4 is verbatim), arXiv:1409.8556v1 (Lemma 7.1), arXiv:2607.16457 (Section 4, Question 4.10), arXiv:2609.32179 ((1.3), Theorems 1.1-1.3), Tolsa-Verdera (Theorem 2 and its proof up to (6)); companion papers RM (Thms 1, 3, 7, Cor. 4), SF (Thm 1.1, 1.2, Cor. 1.3, Prop. 4.3, 5.3, 6.5), Gr (Thms 1, 3), RAD (Thms 1.1, 1.2).
Not opened: [Ste70] (the Fourier transform formula is standard; checked for l = 0 and through the numerical test of Lemma 3.6 in the project).

## 5. Points asked for in the task
* *Infinite mass.* (2.1) is used for every integral at infinity in Section 2; the second integral of (1.2) is a double integral only after (2.1), and the paper uses it so. In Section 5 (2.1) is not available, and K(x-y)-K(-y) is used; the limits psi_n -> 1_I are dominated (first integral: psi_1 has compact support and the distance is >= 6R; second: O(R|x|^{-s-1})). (4.4) and the end of Section 5.4 use Fatou, the tail in Lemma 4.2 dominated convergence with (4.4). In (4.3) the iteration uses the a priori bound F(R) <= C_mu R^g, which holds.
* *Hypotheses of quoted theorems.* [RM, Theorem 3] needs non-integer s < d-1 and its condition (1.4), which holds for s <= 3; the paper states this correctly. [Gr, Theorem 3(i)] needs s < d-1: "d >= 5" for s = 3 is correct. [RAD, Theorem 1.2] needs s > 2. [SF, Prop. 5.3 and 6.5] need a good pair: true for s <= 3. b_*(2) = 1/5, b_*(3) = 0.0105, b_*(4) = 0.0033 agree with [Gr].
* *Novelty claims.* Correct against the companion papers: s = 2 and the end point g = 2 for s = 3 (Theorem 1.1); s = 2, 3 (Theorem 1.2). No new literature search was made.
* *Formal points.* Author, pdfauthor, acknowledgment sentence, no other names, no e-mail address, no undefined reference, no overfull box: in order.

## 6. Own numerical tests (double precision, no proof depends on them)
Lemma 3.6 for d = 3, l = 0, 1, 2, three pairs (s,theta), xi = 0.7 and 2.3: quadrature against the formula, difference < 0.001. (3.6) for a signed radial density (d = 3, s = 2, theta = 0.02): 26.17787 against 26.17786. Lemma 3.7: 40000 random cases, d < 60: 0 < A < pi, (3.14), (3.16) never violated. Remark 6.1: 9 pairs with s > 3: A < pi, slope at y = 0 as predicted. (6.1): true on a grid for d <= 11 and for s <= 3, s >= d-3, d <= 200.
