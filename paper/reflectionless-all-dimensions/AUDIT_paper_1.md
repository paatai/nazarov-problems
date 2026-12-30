Curated by Paata Ivanisvili

# Paper audit 1: paper/reflectionless-all-dimensions (problems N041, N045, N050, N055, N060)

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 6 (issues 1, 2, 3, 4, 7, 9). Cosmetic: 3 (issues 5, 6, 8). Issue 9 concerns the sheet N041, all others the paper.
All theorems, propositions, lemmas, corollaries and remarks are correct as stated, and all proofs are complete. This includes the exponents of Theorem 1.2 for $s>5$, Theorem 1.7(a), (b), the common form of Theorem 1.8 and the products in Theorem 1.6(b), which had one reader before. The fixes concern sentences on what is known (open questions that are partly answered, credits), one sentence of the abstract and one of the sheet.

Text read: commit e23ed82f7, `main.tex` md5 cf87ff32ddaf8a6b7f750aca744bbc0c (1394 lines, 29 pages); sheets of the same commit. Started Tuesday 29 December 2026, 21:26 PT; finished Tuesday 29 December 2026, 21:52 PT.
Not read: the report of the second paper auditor.

## 1. Statements of the paper

I read main.tex completely, line by line, and derived every proof, constant and exponent again. Numbers are those of the built PDF.

| Statement | Result | What I recomputed |
|---|---|---|
| Lemma 2.1, comparison with [JN19, Section 2.3] | VALID | change of the ball $A$ and of the centre; $-\mathcal B_\mu(fe_i)$ is the $i$-th component of the pairing of [JN19] |
| (2.1), Lemma 2.2 | VALID | $L(X)=2\mathcal B_\mu(X)+2V\cdot\int X$; test field $\varphi(\lvert x\rvert/R)v$ |
| (3.1)-(3.3) | VALID | kernel identities; $D^{\lambda+1}$, $\lambda+1=\frac{s+1}2$ |
| Lemma 3.1, (3.4)-(3.6) | VALID | Fourier inversion, domination by $C_L\Phi$; $\int(2\cosh w)^{-1}dw=\frac\pi2$ as a test |
| Theorem 1.3(a) | VALID | $\hat k_n=\frac1\lambda\operatorname{Re}[(\gamma+i\tau)Z]$; case $h=2$: $\gamma A(A+2)+\tau^2(2A+2-\gamma)\ge\gamma(A^2+\tau^2)$; $1-\frac4{s-1}$; argument in $(-\frac\pi2,\frac\pi2)$ for $h<2$; Stirling uniformly |
| Remark 3.2 | VALID | the step from one coefficient to the form needs $d\to\infty$ (Schoenberg); see O1 |
| **Lemma 3.3** | VALID | see Section 2 |
| **Lemma 3.4, Theorem 1.3(b)** | VALID | see Section 2 |
| Remark 3.5 | VALID | $c\le\sqrt{j(s-2)}<\frac{s+1}2$; the best $j$ gives more than $\frac{s+1}2$ (numerically by at least 0.2 for $7\le s\le127$; proof: $\lvert\sqrt j-\frac12\sqrt{s-2}\rvert\le0.39<\frac12$) |
| Corollary 3.6, Lemma 3.7 | VALID | dimension $d+1$, last component of $K$ is $0$; product rule for $\psi^2X$ |
| (4.1), (4.2), Lemma 2.2 applies | VALID | $\mu(B(0,R))^3R^{-2s}\to0$; doubling radii exist because $\frac{2s}3<s$ |
| **Theorem 1.1, $s>3$** | VALID | $\kappa=1+\frac s3<4$ for $s<9$; $\frac{s+1}2\ge1+\frac s3$ for $s\ge9$; both error terms |
| Lemmas 4.1, 4.2, (4.3) | VALID | $\lvert B_x\rvert\le C\mathsf M^{-s-1}\mathsf m^{1-s}$ follows from [SF, Lemma 2.1] in both cases there |
| **Theorem 1.1, $s\le3$** | VALID | see Section 2 |
| **Theorem 1.2** (Lemma 5.1, (5.6), (5.7), Lemma 5.2, (5.8)-(5.12)) | VALID | see Section 2 |
| Remark 5.3 | VALID | $\frac12(s-1+\frac s2+1)=\frac{3s}4$ |
| Theorem 1.4 (Lemmas 6.1-6.3, (6.1)-(6.6)) | VALID | (6.3), change of variables in (b), overlap $C\varrho^{-d}$ in (c), Schur's test with $\Omega$, semicontinuity of $J$ and $T_R$, passage to all $X$ |
| Theorem 1.5 | VALID | $\tau=\tau_0A\vartheta$ gives $(\tau_0+c(\tau_0\vartheta)^{-s})A$; order of the constants |
| Theorem 1.6(a) | VALID | (7.6); $Y=v\cdot x$; $M\le I$, $\operatorname{tr}M=s$ |
| Theorem 1.6(b), products | VALID | (7.8) at $a=s-1$, $b=k-s$; (1.12); $s=1.4250516$ for $k=1$, $N=2$; both forces computed by quadrature: $\mp2.4770449$ |
| Section 7.4 | VALID, one false sentence (issue 1) | growth exponent $\frac{s+k}2+1>s$ of the half-plane example |
| Lemma 8.1, Lemma 8.2 | VALID | (8.1); decrease of the dimension |
| **Theorem 1.7** | VALID | see Section 2 |
| **Theorem 1.8, Proposition 9.1, Lemmas 9.2-9.5** | VALID | see Section 2 |
| Corollary 1.9, Remarks 9.6, 9.7 | VALID | compactness of $\mathcal K$; $s_1=k\sigma(\alpha)$ |
| Section 10, (3) and the argument after it | VALID | $\frac{\cosh u-e^{-u}}{1-e^{-u}}=\frac{e^u+1}2$; two-cluster test: $Q_p<0$ for $\vartheta=0.7$ from $s\approx200$, for $\vartheta=0.6$ from $s\approx800$ |
| Section 10, (4), (5) | VALID | (5): $\nu(B(0,1))\ge\varepsilon_0$ almost surely would give $(0,1)\in D$ |

## 2. The places named in STATUS.md, in detail

1. **Lemma 3.3: VALID.** Coefficients: $f_n=\phi_n$ for $n<j$, $f_n=\phi_n-\cosh(cw)\phi_{n-j}$ for $n\ge j$ ($\ell=\kappa$). $\lvert\hat\phi_{n-j}(\tau+ic)\rvert/\hat\phi_n(\tau)=q_n(y)$: the arguments of the Gamma functions are $M-\beta_-+iy$ and $M+\beta_+-iy$. Reduction to $y=0$: $2(M-\beta_+)=n+h+1$, the factors $n+h+1-2\nu\ge1$ for $\nu\le j\le n$, $j\le h$; convexity of $\log(1+y^2/x^2)$ (second derivative recomputed). $P(u)$: the identity $j(2\kappa-3)-c^2=j-(h-1-j)^2$ and the polynomial after the replacement were checked by computer algebra (difference $0$); value at $u=j$, $\kappa=2j$: $3(j-1)(j-2)$; coefficient: $(j-1)(4j-5)$. $q_n(0)\uparrow1$ along $n\mapsto n+2$. Numerically $\max q_n(y)=0.9916$ on 1000 test points.
2. **Lemma 3.4: VALID.** (3.10) expands correctly. Small $w$: $\varepsilon<\frac1{j(C_1+1)}$ is enough. Large $w$: $(a-1)_+^2+1\ge2(a-1)_+$. The choice of $\varepsilon$, $\eta$ is consistent: tested on a grid with the constants of the proof, $h=2,3,4,5.5,6$. The statement after the proof that the constant can be taken independent of $s$ is supported by the audit and the blind reconstruction of text C; the paper does not use it. Theorem 1.3 was tested with measures of finite energy (clusters spread over infinitely many orthogonal directions): smallest $Q/\mathcal E$ found for positive measures, $\kappa=\frac{s+1}2$, $7\le s\le25$: $0.46$; for signed measures and $\kappa=4$: $0.33,0.43,0.58,0.82$ for $s=6,7,9,20$, above the bound $1-\frac4{s-1}$.
3. **Theorem 1.2: VALID, with all exponents.** I derived (5.4)-(5.7) again without looking at the audit. $\mathcal E\le Cb(R)$ with $C$ independent of $p$ and $r$; $\delta+g-s=g-\beta$; $U\le C(1+b^{1/(2\delta)})$ because $\delta>1$; $\alpha\le g+\max\{0,\frac{\alpha-\kappa}{2\delta}\}$, fixed point $g+\frac{g-\kappa}{s-\kappa}$; $\alpha<s-1$ because $s-\kappa>1$ and $\beta-\kappa=s-1-\beta$. Lower bound: Fourier transform in Lemma 5.2 ($\frac{d+1-s}{s-1}c_1$), (5.11) with the midpoint, $\kappa=1-s+2\beta$, the integration step. $g_s$ is continuous at $s=5$ and $s=7$ ($4$ and $5$). **This is a second complete check of the exponents $\frac{s+3}2$ and $\frac{3s-1}4$.**
4. **Theorem 1.1, $s\le3$: VALID.** [SF, Theorem 1.2, Corollary 1.3(a)] ($\min(s,d-s)\le3$), [SF, (5.10)] for finite measures with growth and $g\in\mathcal G$ (degree $l=0$ there, both moment conditions) are quoted correctly. The kernel $B_x$ is that of [SF, (1.2)]. $\iiint B_x\,d\mu^3=0$ by dominated convergence with Lemma 4.1; the functional $g\mapsto\int g\,dm_x$ is a combination of two functionals.
5. **Lemma 6.3: VALID.** Kernel of $TT^*$; for $r'>r$ the condition $\Omega$ gives $u(x',r')\ge A^{-1}\mu(B(x,2\varrho r'))$. Limit: (6.6) holds under $\mathbf P$ and $\mathbf P_n$; $\mathbf P_n[\nu(B(0,4\varrho))>A]\le C_\varrho A^{-2}$.
6. **Theorem 1.7: VALID.** (a) contradiction with $A=L=n$, $c=\frac1n$; the claim on small balls; blow-up at $y_0$. (b) Schur's test with the weights $2^{-ks/2}$: exponents recomputed for $k'\ge k$ and $k'<k$; the constant contains only $c,A,\Lambda,\varepsilon_0,s,d$, not the norm of $R$. (c) differentiation theorem.
7. **Theorem 1.8: VALID.** $H_1$ is finite because $F\lvert\log F\rvert$ is bounded; $H_n<\infty$ by Gibbs' inequality; $\sum I_n\le\log\frac{e(N)}{e(1)}$. Lemma 9.3: $\lvert\psi(u)-u\rvert\le\lvert u\rvert^3$, $e^{\psi(u)}-1\le u+\frac{u^2}2+2\lvert u\rvert^3$; error $n^{-2}n^{3/2}$; limit $\sum(t_i-\frac{t_i^2}2)$. Lemma 9.4 for $a=a(\nu)$ invariant: (1.14) is applied to $h$ with $\int\lvert h\rvert d\nu$ bounded. Conditioning on $\{k(\nu)=k\}$ keeps (1.14), because $k(\nu-y)=k(\nu)$ for $y\in\operatorname{supp}\nu\ni0$. Numerical test on lattices $\alpha\Z$, $\alpha=0.7,1.5,2.5,4$: the two sides of (9.3) agree to 10 digits; for $\alpha=2.5$: $\sum_{n\le200}I_n=2.473\le\log\frac{e(200)}{e(1)}=2.568$ and $200\,I_{200}=0.501$.
8. **Theorem 1.6(b): VALID.** Besides the formulas: for $k=2$, $N=2$ I computed both forces by quadrature at $s=2.55055$: $-5.424$ and $5.427$ (exact value of the first by the formula: $-5.427$).

## 3. Issues

No fatal and no major issue. No statement of a theorem, proposition, lemma or corollary has to be changed, and no proof has a gap.

**Issue 1 (minor). Section 1.1 and Section 7.4.** The sentence in Section 7.4 is false as printed for some $s$. For $1<s\le\frac43$ (all $d\ge3$) and for $d-1<s<d$ it is proved that there is no nice reflectionless measure $\mu\ne0$: [RM, Theorem 1] and [JN19, Proposition 3.3]. The paper cites both sources in Section 1.3, but it calls the question open for every non-integer $s$, and Section 1.1 does not mention the known cases.
Line 78: replace
```latex
No other nice reflectionless measure $\mu\ne0$ is known for $s>1$; whether there are any is asked in \cite[Question~1.2]{JN19} and, for integers $s$, in \cite[Question~4.10]{Tol26}.
```
by
```latex
No other nice reflectionless measure $\mu\ne0$ is known for $s>1$. There is none if $d-1<s<d$ \cite[Proposition~3.3]{JN19} or if $1<s\le\frac43$ \cite[Theorem~1]{RM}; whether there are any for the other $s$ is an open question, asked in \cite[Question~1.2]{JN19} and, for integers $s$, in \cite[Question~4.10]{Tol26}.
```
Line 1056: replace
```latex
For non-integer $s$ it is an open question whether there are nice reflectionless measures $\nu\ne0$ \cite[Question~1.2(a)]{JN19}. A proof that there are none has to use
```
by
```latex
For non-integer $s$ it is in general an open question whether there are nice reflectionless measures $\nu\ne0$ \cite[Question~1.2(a)]{JN19}; the cases in which the answer is known are named in Section~\ref{ss:def}. A proof that there are none has to use
```

**Issue 2 (minor). Section 1.3 and Section 10, item (1).** For all large $R$ Question 10.4 has a positive answer in three ranges of $s$ ([RM, Corollary 4(a)]; sheet N055 says this in its header). The paper does not mention it and lists the question as open without restriction.
Line 234: replace
```latex
For all large $R$ it gives nothing. In this form, for a sequence of radii, the question was answered before
```
by
```latex
For all large $R$ it gives nothing. In that case the answer is known to be yes if $1<s<\frac{1+\sqrt{97}}6\approx1.81$, if $2<s<\frac{1+\sqrt{17}}2\approx2.56$, and, for $d\le11$, if $3<s<\frac{5+\sqrt{217}}6\approx3.29$ \cite[Corollary~4(a)]{RM}; for every $s$ a lower bound by a smaller power of $R$ is known \cite[Theorem~1]{Gr}. For a sequence of radii the question was answered before
```
Line 1303: replace
```latex
\item[(1)] \emph{Question~10.4 of \cite{JN19} for all large $R$.} The proof
```
by
```latex
\item[(1)] \emph{Question~10.4 of \cite{JN19} for all large $R$,} for the $s$ that are not covered by \cite[Corollary~4(a)]{RM}, see Section~\ref{ss:earlier}. The proof
```

**Issue 3 (minor (credit)). Section 1.3.** [Gr, Theorem 3(i)] contains also the case $s\le5$, with all $g<s-1$. So Theorem 1.2 repeats a known result for $2<s\le5$, $s<d-1$; the text gives the impression that it is new there. [Gr, Theorem 3] assumes $s<d-1$, which has to be said for "$s\ge d-3$".
Line 234: replace
```latex
If $d\le19$ or $s\ge d-3$, then \cite[Theorem~3]{Gr} gives all $g<s-1$.
```
by
```latex
For $s<d-1$ part~(i) of \cite[Theorem~3]{Gr} gives all $g<s-1$ if $s\le5$, or $d\le19$, or $s\ge d-3$; so for $s<d-1$ Theorem~\ref{thm:growth} is new only if $s>5$.
```

**Issue 4 (minor (credit)). Section 1.4.** The positivity in Theorem 1.3(a) for $s<d-1$, with constants that depend on $d$, is known from the companion paper [Gr]. The text names only Eilertsen's limiting case $\kappa=s-1$.
Line 249: replace
```latex
We expand in powers of $t$ instead of spherical harmonics. This gives a short proof of Theorem~\ref{thm:virial}(a) with constants that do not depend on $d$.
```
by
```latex
For $0<\kappa\le4$ and $\kappa+1<s<d-1$ the positivity was proved in \cite[Lemma~14.4(a) and Proposition~14.9]{Gr}, with constants that depend on $d$. We expand in powers of $t$ instead of spherical harmonics. This gives a short proof of Theorem~\ref{thm:virial}(a) with constants that do not depend on $d$.
```

**Issue 5 (cosmetic). Abstract.** For $s=7$ we have $\kappa=4$, and by Theorem 1.3(a) the form is coercive on signed measures in every dimension.
Line 49: replace
```latex
although the same quadratic form is indefinite on signed measures if the dimension is large.
```
by
```latex
although for $s>7$ the same quadratic form is indefinite on signed measures if the dimension is large.
```

**Issue 6 (cosmetic). Section 1.2, after (1.7).** "This" can be read as "(1.7) holds"; [JNRT20] proves the conjecture, not (1.7). The final version of [SFR] (Theorem 1.2(b)) has $d\le58$, not $57$.
Line 123: replace
```latex
This is known for $d-1<s<d$ \cite{JNRT20} and for many other pairs, among them all with $d\le57$, or $s\le14$, or $d-s\le14$ \cite{SF,SFR}.
```
by
```latex
The conjecture is known for $d-1<s<d$ \cite{JNRT20}. The inequality \eqref{eq:mpv}, and with it the conjecture, is known for many pairs, among them all with $d\le58$, or $s\le14$, or $d-s\le14$ \cite{SF,SFR}.
```

**Issue 7 (minor (literature)). Section 1.3 and the references.** The preprint of Chen, Liu and Liu of September 2026 is the closest published relative of Theorem 1.1 (a finite-energy hypothesis at infinity) for integers $s$. The sheets N051 and N052 cite it, the paper does not. No overlap with the theorems of the paper: it needs a lower growth bound and a different energy. Checked: abstract, introduction and Theorem 1.1 of the preprint.
Line 236: replace
```latex
By Theorem~\ref{thm:wolff} the Wolff energy is infinite in any case.
```
by
```latex
By Theorem~\ref{thm:wolff} the Wolff energy is infinite in any case. For all integers $s$ Chen, Liu and Liu \cite[Theorem~1.1]{CLL} refined \cite[Proposition~10.2]{JN19}: let $\mu$ be nice and reflectionless, with $R$ bounded on $L^2(\mu)$ and $\mu(B(0,r))\ge cr^s$ for large $r$; if the part of the Riesz energy in the directions orthogonal to an $s$-plane is finite, then $\supp\mu$ lies in a translate of this plane.
```
Insert before `\bibitem{ENV10}` (line 1323):
```latex
\bibitem{CLL}
L.~Chen, H.~Liu, and H.~Liu, \emph{Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs}, preprint, arXiv:2609.32179 (2026).
```

**Issue 8 (cosmetic (credit)). Section 7.2, end of the first part of the conclusion.** Constant Gaussian densities at all scales mean that the measure is uniform (the paper itself uses this in the next lines). For uniform measures the statement is Preiss's Corollary 3.16; Pigati says this in his introduction.
Line 1016: replace
```latex
(That a measure with constant Gaussian densities on its support is contained in a plane if one of its blow-downs is flat was proved by Pigati \cite{Pig}, without homogeneity.)
```
by
```latex
(A measure with constant Gaussian densities on its support is uniform. That a uniform measure is flat if one of its blow-downs is flat is due to Preiss \cite[Corollary~3.16]{Pre}; in the version of Pigati \cite[Theorem~1.1]{Pig} the Gaussian densities on the support have to be close to a constant at large scales only.)
```
Insert before `\bibitem{Tol25}` (line 1383):
```latex
\bibitem{Pre}
D.~Preiss, \emph{Geometry of measures in $\R^n$: distribution, rectifiability, and densities}, Ann. of Math. (2) \textbf{125} (1987), no.~3, 537--643, \href{https://doi.org/10.2307/1971410}{doi:10.2307/1971410}.
```

**Issue 9 (minor). Sheet N041, *What a counterexample would give*.** False for $3<s<9$: there the proof uses $\kappa=1+\frac s3<4$, and this form is positive also for signed measures. 
Line 165 of `problem.tex`: replace
```latex
The proof of (i) for $s>3$ uses a quadratic form with a fixed centre that is non-negative for positive measures in every dimension, but not for signed ones (sheet of problem N055).
```
by
```latex
The proof of (i) for $s>3$ uses a quadratic form with a fixed centre that is non-negative for positive measures in every dimension; for $s\ge9$ it is not non-negative for signed measures if $d$ is large (sheet of problem N055).
```

All replacements were carried out in copies: every old text was found exactly once; the paper compiles without errors, undefined references or overfull boxes (30 pages instead of 29), the sheet N041 too (10 pages).

## 4. Quoted results, compared with the sources

| Source | Opened ("full text": the relevant passages were read there) | Result |
|---|---|---|
| [JN19], arXiv v1: Section 2.3, Question 1.2, Propositions 3.2, 3.3, 9.2, 10.2, Lemma 10.1, Question 10.4, Section 7 | full text | numbers and contents agree; the definition of reflectionless measures is the same |
| [JN18, Lemma 7.1], [JN13, Theorem 1.1, Lemma 5.1] | full text | agree ([JN13, Lemma 5.1] is for dyadic cubes; the paper proves the version it needs) |
| [JNT, Lemma 4.4] | full text | agrees; the lemma assumes polynomial growth of the measure |
| [JNRT20] | full text | proves the conjecture for $d-1<s<d$, not the inequality (1.7) (issue 6) |
| [Tol25, Corollary 1.4], [Tol26, Question 4.10] | full text | agree |
| [Pig, Theorem 1.1] | full text | agrees; credit to Preiss is missing (issue 8) |
| [Eil] | text of the article on the publisher's page (introduction, Section 4) | "yes for $s\le5$, no for fixed $s>5$ and large $d$" agrees with $\lambda=\frac{d+1-s}2\in(0,2]\cup[\frac d2-2,\frac d2)$ |
| [BC07], [BDKY], [LT], [LTh] with [Mec, Satz 2.5], [Lee] | abstracts, introductions, main theorems | agree |
| [Vih], [MPV05], [ENV10], [Ho], [Mat95] | not opened, except the abstract of [Ho] and the preprint of [ENV10] | the statement on [Vih] agrees with [JN13, p. 2], [JN19, Section 1.2], [JNRT20, Section 1] |
| [SF, (1.2), Theorem 1.2, Corollary 1.3(a), Lemma 2.1, (5.10)] | main.tex, numbers from a build | agree |
| [SFR, Theorem 1.2] | same | $d\le58$ (issue 6) |
| [Gr, Theorems 1, 3, C, Lemma 14.4, Proposition 14.9, Remarks 14.22, 14.23] | same | agree; issues 3, 4. "$d\ge23$" is correct: $d=20,21,22$ are covered by [Gr, Remark 14.23] |
| [RM, Theorem 1, Corollary 4] | same | issues 1, 2; "$1<s<2$ along a sequence" is Corollary 4(b) |
| [RP, Theorem I] | same | agrees, $\frac{s-d+1}2=\frac{s-k}2$ for $d=k+1$ |

Registry data (title, volume, pages, year) of all 13 DOIs of the bibliography: correct. Two searches for overlapping results (reflectionless measures 2025/26; virial inequalities for nonnegative densities): only arXiv:2609.32179 (issue 7). A search does not prove novelty.

## 5. The five sheets

I read the new passages of N041, N045, N050, N055, N060 (difference to the version before 29 December, 20:55 PT) and compared them with the paper.

- N041: issue 9. The random measure, the two inequalities and their hypotheses agree with Theorem 1.4, Theorem 1.7(b), Corollary 1.9.
- N045: correct. A failure of the statement gives a failure of (1.7), so Theorem 1.4 applies; the maximum of the density can be had by rescaling and Lemma 8.1.
- N050: correct; it follows from Theorem 1.8 with $s_1\ge n$ and the exponent at infinity $\le n$. Lattices of rank $n+1$: Remark 9.7.
- N055: both theorems agree with Theorems 1.1, 1.2. The sentence "The larger exponents for $s>5$ have so far passed the hostile audit only" can be replaced by "The larger exponents for $s>5$ have passed the hostile audit and were derived again in the audit of the paper".
- N060, items (34), (35): correct. (34) is Theorem 1.6(b) with $k=1$, $N=2$, $j=d-2$; the principal value over balls also vanishes, because the density is smooth near the points in question.
- All five: "draft, paper audit pending" has to be updated after the merge.

## 6. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments sentence: exact. No other product or company names, no e-mail addresses. No undefined references, no overfull boxes, 25 references, all cited. The md5 values in STATUS.md agree with the files.

## 7. Optional improvements (not conditions)

- O1. Remark 3.2: the step from $\hat k_n(\tau)<0$ to "k is not positive" needs a word, for example: "test with $\omega_1\cdots\omega_n$ times a long wave packet in $u$ and let $d\to\infty$; then only the coefficient $k_n$ survives".
- O2. Section 10, argument after the list: "For large $\lambda$ the kernel $k$ is negative at $(u,t_0)$".
- O3. After Theorem 1.6: for integers $s$ and Ahlfors-David regular measures flatness of homogeneous reflectionless measures is known if $d\le11$ or $\min(s,d-s)\le3$ (companion paper `reflectionless-higher-codimension`, Theorem 3(ii) there).
- O4. Sheets N041, N045: the range $d\le57$ can be replaced by $d\le58$ ([SFR, Theorem 1.2(b)]); then step 3 of the proof on sheet N041 needs the same change.
- O5. Paper [Gr], Remark 14.22(b): a note that for positive measures $\kappa=\frac{s+1}2$ is admissible in every dimension (Theorem 1.3(b) here).
