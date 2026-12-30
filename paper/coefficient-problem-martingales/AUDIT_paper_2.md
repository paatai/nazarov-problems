Curated by Paata Ivanisvili

# Paper audit 2: paper/coefficient-problem-martingales (N141, N142)

**Verdict: ACCEPT WITH FIXES.** There is no mathematical error: all statements are true as printed, with the printed constants. The fixes are 3 minor and 4 cosmetic points of attribution and wording.

- Text read: main.tex, md5 0a95187139530e05add63a7511327c6c (849 lines; commit 9477d62af, unchanged in the newest commit aeb7eb4b7), and main.pdf, md5 3c4e7bf00f8d590fab798c8e531ea44d, 19 pages.
- Report finished: 01:10 AM PT, December 30, 2026. The report of the other auditor was not opened.
- Method: every proof was derived again line by line, twice; all constants were computed again by hand. No numerical experiments.

## 1. Statements

| Statement | Result | Constants that were computed again |
|---|---|---|
| Section 2.1, 2.2 (reductions, complex scalars) | VALID WITH FIX (issue 3) | factor 2 (Helly), 2c/pi |
| Lemma 2.1 (random signs) | VALID | delta = c^2/8, 4r >= c^2/8, c^2/32, c^2/41 |
| Lemma 3.1 (random walk) | VALID | E r(t) <= t, 2*2^(1/2) + 8 = 10.83 <= 11, 3/4 |
| Theorem 5 (criterion) | VALID | 121*4^theta <= 484, (121/3)*4^theta <= 162 |
| Proposition 6 (reflexive span) | VALID | |
| Theorem 1 (UMD) | VALID | citation: issue 6 |
| Theorem 7 (infinite families) | VALID | sum A_j^2 <= 2; 250; 2000; 700 |
| Remark 5.1 | VALID | |
| Lemma 6.1 (density) | VALID | 2^(1/2) D |
| Theorem 8 (L^1(nu;E), C(T;Y)) | VALID | 6 s^(2/3) q^(1/3); 4.56 <= 5; A = 5D^2; D^8 c^-8 |
| Lemmas 7.1, 7.2 (Calderon product) | VALID | Steps 1-3, (i)-(v); gamma >= kappa/2 |
| Theorem 9 (Banach lattices) | VALID | H^2 = (pi/2) D^2; 1.12 D^2 <= 2 D^2; 1/6; 11/17 |
| Theorem 10 (projections of weak type) | VALID | 5.42 <= 6; C D^2 c^-4; complex case: issue 3 |
| Proposition 9.1, Theorem 11 (C*-algebras) | VALID | kappa, kappa_0; 3D/kappa_0 = 3*256^3 D^15 c^-6 |
| Lemma 10.1 (Gaussian functions) | VALID | 4 abs(b)/c_1 |
| Lemma 10.2 (occupation times) | VALID | phi(0) = 8M+2; 80; 81/162 = 1/2 |
| Lemma 10.3 (fixed point) | VALID | 32/3 + 15/4 = 14.42 <= 15 |
| Theorem 2 (all spaces) | VALID | 648 + 4 = 652; 1296 n p H_1; e^12 >= 652*32 |
| Corollary 4 | VALID | rho = 1/(4m) < 1/(2m) |
| Theorem 3 (K-convexity) | VALID | tau_ii = 1, Xi = 0, (15*64)^(1/2)/c_1 |
| "Dual condition is necessary", equivalences after Theorem 11, the isometry x -> phi_x | VALID | |

## 2. Necessary changes

**1 (minor, attribution; abstract, line 44).** The sentence says that the criterion gives the case of $C^*$-algebras. This is false: Theorem 11 is proved with Bang's method, as the paper itself says after Theorem 10. Also, the criterion alone is for finite families only.
OLD:
```latex
More generally it is enough that some norm between the norm of $X^*$ and a geometric mean of this norm and the Euclidean norm of the coefficients has one of two martingale properties. This gives the conjecture for the spaces $C(T;Y)$ with a UMD space $Y$, and for real scalars also for the self-adjoint part of every $C^*$-algebra and for the Banach lattices whose dual has cotype~$2$.
```
NEW:
```latex
More generally, for finite families it is enough that some norm between the norm of $X^*$ and a geometric mean of this norm and the Euclidean norm of the coefficients has one of two martingale properties. This criterion, together with an approximation by finite-dimensional spaces, gives the conjecture for the spaces $C(T;Y)$ with a UMD space $Y$ and, for real scalars, for the Banach lattices whose dual has cotype~$2$. With Bang's method we prove it, for real scalars, also for the self-adjoint part of every $C^*$-algebra.
```

**2 (minor, credit; Section 1.3 "Tools", line 194).** "For another purpose" is not right. [CPB, Proposition 11] has the same walk (in discrete time) and the same conclusion: L(V) <= 16 M^2/c^2 if the norm of X^* has martingale cotype 2 with the constant M. Up to the absolute constant this is the case theta = 0 of Theorem 5(b) for real scalars, z_j = 0 and linearly independent x_j.
OLD:
```latex
The random walk in Section~\ref{sec:walk} was used in \cite[Proposition~11]{CPB} for another purpose.
```
NEW:
```latex
The random walk in Section~\ref{sec:walk} is that of \cite[Proposition~11]{CPB}, in continuous time. That proposition contains, for real scalars, $z_j=0$ and linearly independent $x_j$, the case $\theta=0$ of Theorem~\ref{thm:crit}(b) for the norm $N(y)=\|\sum_jy_jx_j\|$. New here are the use of \eqref{eq:D} by means of random signs in Theorem~\ref{thm:crit}(a), and the comparison with a power $\theta>0$ of the Euclidean norm.
```

**3 (minor, logic; Section 2.2, line 218, and Section 8, line 497).** For Theorem 10 the complex case does not follow formally from the real one, because P is complex-linear and X, as a real space, is not of the form in the theorem for real scalars. The proof in Section 8 does cover the complex case; only the two sentences must be corrected.
OLD (line 218):
```latex
Therefore, if one of Theorems~\ref{thm:umd}--\ref{thm:kconv}, \ref{thm:crit}, \ref{thm:inf}, \ref{thm:ct} or~\ref{thm:proj} holds for real scalars, it also holds for complex scalars, with another absolute constant. (The seminorms in Theorems~\ref{thm:crit} and~\ref{thm:inf} are used for real $y$ only.)
```
NEW:
```latex
Therefore, if one of Theorems~\ref{thm:umd}--\ref{thm:kconv}, \ref{thm:crit}, \ref{thm:inf} or~\ref{thm:ct} holds for real scalars, it also holds for complex scalars, with another absolute constant. (The seminorms in Theorems~\ref{thm:crit} and~\ref{thm:inf} are used for real $y$ only. In Theorem~\ref{thm:proj} the projection $P$ is linear over $\K$, so that the complex case is not a special case of the real one; see Section~\ref{sec:proj}.)
```
OLD (line 497):
```latex
Let first the family be finite and the scalars real; for complex scalars see Section~\ref{ssec:complex}, where the seminorm $N$ below is used for real coefficients and the functionals $\re x_j$.
```
NEW:
```latex
Let first the family be finite. If $\K=\C$, we regard $X$ as a real space and solve the problem for the functionals $\re x_j$ and the numbers $\re z_j$; this is enough, and by Section~\ref{ssec:complex} the $\re x_j$ satisfy \eqref{eq:B} and $\|\sum_jy_j\re x_j\|=\|\sum_jy_jx_j\|$ for real $y_j$. So in both cases Theorem~\ref{thm:crit}(b) for real scalars will be applied, and the seminorm $N$ below is used for $y\in\R^m$. The spaces $L^p(\mu)$ and the projections $P$, $P'$ are those over $\K$.
```

**4 (cosmetic; line 174).** The bound here has the order c^-4, but [HI] has the better order c^-2; the reader should know this. "The last class" is unclear, because H^infty was just mentioned, and "does not follow" sounds like a proved statement.
OLD:
```latex
Then Theorem~\ref{thm:proj} gives another proof of a result of \cite{HI}. The last class does not follow from the criterion; here we use Bang's method.
```
NEW:
```latex
Then Theorem~\ref{thm:proj} gives another proof of the theorem of \cite{HI} that $H^\infty$ is large, with a bound of the order $c^{-4}$; the best bound in \cite{HI} has the order $c^{-2}$. For the next class of spaces we do not use the criterion but Bang's method.
```

**5 (cosmetic; the finite-dimensional statement, lines 66, 100, 190, 202).**
(a) Line 66: for complex X the equivalence in [RED, Theorem 2(b)] is with bodies in C^m. OLD:
```latex
a statement on convex bodies in $\R^m$ with constants
```
NEW:
```latex
a statement on absolutely convex bodies in $\K^m$ with constants
```
(b) Line 100: if X has infinite dimension, this set need not be closed. OLD:
```latex
If $V$ is the set of the vectors $(x_j(f))_{j\le m}$, $\|f\|\le1$, then $d(V)\ge c$ is the dual condition, and $L(V)$ is the best bound in the coefficient problem with $z_j=0$.
```
NEW:
```latex
If $V$ is the closure of the set of the vectors $(x_j(f))_{j\le m}$, $\|f\|\le1$, then $d(V)\ge c$ is the dual condition, and $L(V)$ is the infimum of the bounds with which the coefficient problem with $z_j=0$ is solvable.
```
(c) Line 190: [RED, Theorem 8] is stated for real scalars only. OLD:
```latex
and $L(V)\le C(\ln(em))^{C\eps}$ of \cite[Theorem~8]{RED} are better.
```
NEW:
```latex
and, for $\K=\R$, $L(V)\le C(\ln(em))^{C\eps}$ of \cite[Theorem~8]{RED} are better.
```
(d) Line 202: the reduction to finite dimension is [RED], not Theorem 5; gamma tends to 0, not to infinity; for complex V the sum needs a modulus. OLD:
```latex
By Theorem~\ref{thm:crit} a counterexample needs bodies $V_n$ with $d(V_n)\ge c$ such that for all $A$ and $\theta<1$ the constants in the two martingale inequalities tend to infinity for all seminorms $N_n$ with $h_n\le N_n\le A\,h_n^{1-\theta}|\cdot|^\theta$, where $h_n(y)=\max_{v\in V_n}\sum_jy_jv_j$.
```
NEW:
```latex
By \cite{RED} and Theorem~\ref{thm:crit} a counterexample needs bodies $V_n$ with $d(V_n)\ge c$ and $L(V_n)\to\infty$, and then for all $A$ and $\theta<1$ the numbers $\beta_+(N_n)$ and $1/\gamma(N_n)$ tend to infinity for every choice of seminorms $N_n$ with $h_n\le N_n\le A\,h_n^{1-\theta}|\cdot|^\theta$, where $h_n(y)=\max_{v\in V_n}|\sum_jy_jv_j|$.
```

**6 (cosmetic, citation; line 313).** Theorem 4.3.3 of [HNVW] says "reflexive"; "superreflexive" is Corollary 4.3.8. The proof needs only "reflexive". OLD:
```latex
UMD spaces are superreflexive (Maurey \cite{Mau}, Aldous \cite{Ald}; see \cite[Theorem~4.3.3]{HNVW}).
```
NEW:
```latex
UMD spaces are reflexive, and even superreflexive (Maurey \cite{Mau}, Aldous \cite{Ald}; see \cite[Theorem~4.3.3 and Corollary~4.3.8]{HNVW}).
```

**7 (cosmetic; line 192).** The letter q is not explained, and the two papers of Talagrand should be separated. OLD:
```latex
For $q>2$ Talagrand proves that both properties are equivalent, and for $q=2$ that they are not.
```
NEW:
```latex
Talagrand proves that the corresponding two properties with an exponent $q>2$ in place of $2$ are equivalent \cite{TalQ}, and that the Orlicz property does not imply cotype~$2$ \cite{TalO}.
```

## 3. Optional improvements

1. Ball's question (does cotype 2 of Y suffice?), which [CP] and [CPB] discuss, gets new positive cases here for real scalars; one sentence at the end of Section 1.3 would do. It follows from Theorem 9(a) with X = Y^*, finite families and a weak* limit, and from Theorem 11:
```latex
For real scalars, Theorem~\ref{thm:latt}(a) with $X=Y^*$ and a weak$^*$ limit, and Theorem~\ref{thm:cstar}, give positive answers to the question of Ball that is discussed in \cite[Corollary~4]{CPB} for the Banach lattices $Y$ of cotype~$2$ and for the closed subspaces $Y$ of $\fA^*_\sa$.
```
2. Junge's paper has appeared: \emph{On cotype and summing properties in Banach spaces}, Illinois J. Math. \textbf{46} (2002), no. 2, 331--356.
3. Formula (1.6), definition of L(V): add "$\min\emptyset=\infty$", as in [CPB] and [RED].
4. Section 1.4, first paragraph: begin with "Let $z_j=0$". For other z_j the norm of the drift is at most 2q(tau)/Lambda, and q(tau) is controlled only in the mean (Lemma 3.1).
5. Section 2.1: name Helly's theorem for the statement on the open unit balls.

## 4. Comparison with the sheets N141 and N142

| Sheet | Paper | Result |
|---|---|---|
| N141 (xiii) | Lemma 2.1 | agrees |
| N141 (xiv)(a), (b), (c) | Theorem 5, Theorem 7 | agrees |
| N141 (xv) | Theorem 1, Theorem 8(b), Corollary 4 | agrees |
| N141 (xvi)(a), (b), (c) | Theorem 11, Theorem 9(b), Theorem 9(a) | agrees |
| N141 (xvii)(a) | Theorem 10 | agrees |
| N141 (xviii) | Theorem 2, Theorem 3, Corollary 4 | agrees |
| N142 (xi), (xii) | Proposition 6; Theorems 8(b), 9(b), 11 | agrees |

The sheets need no correction. Theorem 8(a) (subspaces of L^1(nu;E)) is not on the sheet of N141; one sentence in (xv) could be added. The sheet gives the right credit for the walk ("those of (xii)"); after change 2 the paper agrees with it.

## 5. Quotations, sources, formal points

- Quotation "a lot of people now (me among them) believe that it is false": agrees word for word with the extract in catalog/papers/P014.md. The author's text and the Russian original could not be opened from here, so the page numbers 272, 273, 282 are not checked.
- Opened and correct: Haagerup 1983 (Theorem 3.2), Lust-Piquard 1997 (Theorem 5 and its proof), Ball-Carlen-Lieb (Proposition 3), Johnson's answer 22587, abstracts of Talagrand (Invent. Math. 107) and Junge.
- Checked only through texts that quote them: HNVW (4.2.7, 4.2.15, 4.3.3, 4.3.8), Pisier 1986 (Theorem 1.2), Revuz-Yor (VI, 1.5 and 1.6), Lindenstrauss-Tzafriri II (1.d.8, 1.f.16).
- Not opened; used as known results: Ledoux-Talagrand (Theorem 4.12), Lindenstrauss-Tzafriri II (1.b.6, 1.d.4), Aldous, Maurey, Nelson, Pisier 1979, Talagrand (Invent. Math. 110), de Leeuw-Katznelson-Kahane.
- Companion papers [CP], [CPB], [RED], [HI]: all cited statements and numbers compared with their texts; correct except for changes 2, 4, 5(a), 5(c).
- PDF: 19 pages, first page and pdfauthor correct, the sentence in the acknowledgments correct, no undefined references, no line beyond the margin, no e-mail address, no forbidden names.
