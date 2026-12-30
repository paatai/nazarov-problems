Curated by Paata Ivanisvili

# Paper audit 2 (hostile, independent): `paper/heat-smoothing-duality-functional` (N213), version 0.9

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 1 (a missing credit, exact text below), cosmetic 0. All theorems, lemmas, constants, numbers and remarks are correct as printed. I found no gap in a proof. Four optional improvements, three of them with exact text; two make Theorem 1.4 stronger (all p >= 6 with m = 5; part (d) for all m).

- Text read: `EX/n213_paper_P_audit_version/main.tex`, md5 911870d52b2502d7726788d02f530c05 (505 lines), and `main.pdf` (10 pages), line by line. Time: 12:06 to 12:42 PT, 30 December 2026.
- The report of the other auditor (`n213_AUDIT_paper_P_1.md`) was not opened. In the target folder I only looked for remarks on the smallest dimension, after my own derivation.
- Method: every statement derived again by hand, all constants recomputed, own programs (Section 4), sources opened (Section 5).

## 1. Statements

| Statement | Result | What was derived or checked |
|---|---|---|
| Theorem 1.1, (1.1) | VALID | both steps; equality for centred Gaussians: average of log(v^2+tau^2) is 2 log(v+sigma), 4 \|\|grad R\|\|^2 = n/v; the constant 4 is best (v -> infinity) |
| Theorem 1.2 | VALID | (2.8), (2.9) with the constant 8 pi sigma/e; Laplacian of log Re z; Gaussian case W = n + (n/2) log(\|v+z\|^2/(4 v sigma)); passage to general R |
| Corollary 1.3 | VALID | steps (1)-(3), sigma/(1+sigma) = (1-rho)/2, tangent of log at 1+sigma; equality for F = exp(bx-b^2) |
| Theorem 1.4 (a) | VALID | sub-mean value property at a maximizing pair, dependence on Re z only, continuity at 0 |
| Theorem 1.4 (b), Prop. 3.5 | VALID | unique pair (r, sr), implicit function theorem, (3.2), factor 2/(1-alpha) |
| Theorem 1.4 (c), Prop. 3.6 | VALID | coefficients kappa_i rho^i, L_m, limit -g(a_1) different from 0, L_m -> infinity; L_6^2 = 2^(-5/2) 725/64 = 2.0025 for p = 4 |
| Theorem 1.4 (d), (3.4) | VALID | signs for every even m, lambda^(-2) = 1 + (e^(2 sigma)-1) sin^2 phi, (e^2-1) pi^2/8 = 7.882 <= 8, 2 <= k <= 3 sqrt(m sigma) |
| Proposition 1.5 | VALID | both directions, constant independent of n and d |
| Lemmas 2.1, 2.2 | VALID | four mean values; both derivatives act on the weight as Laplacian/4; Psi_{ss sbar sbar} = 2 eps^2/(U+eps)^3 |
| Lemmas 2.3, 2.4 | VALID | lower bound for Lambda, minimum principle, choice of a, bound 4K for the derivative, Fatou |
| Remark 2.5 (1), (2) | VALID | scaling v = n/(4K); marginals, Costa, Fisher information at most 4K |
| Lemma 3.1, Prop. 3.2, (3.1) | VALID | Schwarz lemma for fixed n; 1+alpha = 2(p-1)/p, both sign cases |
| Remarks 3.3, 3.4 | VALID | 3.3 uses [GS, Theorem 1.1(b)] |
| Table of L_m after the proof of (c) | VALID | reproduced in rational arithmetic: 5,5,6,6,7,7,8; L_8 = 22.147, 18.70, 11.09, 5.11, 3.14, 2.27, 1.21 |
| Abstract and introduction | VALID, one credit (F1) | every sentence compared with the theorems and with the sources |

## 2. The points to attack from STATUS.md

1. **Limit eps -> 0 near sigma = 0.** \|H_eps - H\| <= 2 sqrt(eps) <\|V\|>, and <\|V\|> is bounded for sigma in [0,1] and tau in a compact set, because (2.1) holds there with a constant that does not depend on sigma (substitute eta = sqrt(sigma) eta'). So the convergence is uniform up to the boundary. Fine.
2. **Minimum principle.** \|V\|^2 w_sigma <= C sigma^(-n/2) with the exponentials cancelling gives Lambda >= -2 log C_R - n/2 in the half plane; adding delta log\|1+z\| handles infinity. Fine.
3. **Approximation (Sections 2.5, 2.6).** Entropies and energies converge; for the average over tau there is a dominating function of logarithmic growth, integrable against the Cauchy density. Fine.
4. **Uniqueness in Proposition 3.5.** Equality in Hoelder's inequality forces \|v\| = u = \|f\|^(p/2) and the sign of v, since f has no zeros. The second derivative form is negative definite on the tangent space because (1+alpha)/2 < 1. Fine.
5. **Signs in (3.4) for m = 2 mod 4.** E f exp(i psi S) = (i sin psi)^m; the factor (-1)^(m/2) is the same for all terms, so nothing cancels. Tested for m = 2,...,10.
6. **Credits.** Three searches: nothing found that contains Theorem 1.1 or 1.2. One earlier paper on the Wehrl entropy for squeezed states should be named (F1).

## 3. Change

### F1 (minor, credit). Section 1.1, line 79, and bibliography, before line 472
The sentence "The change of $W$ with the width $z$ seems not to have been considered in this form" is cautious, but the function W(z) itself is not new. V. Buzek, C. H. Keitel and P. L. Knight (Phys. Rev. A 51 (1995), 2575-2593; I read pages 2581-2589 of the scan) define the entropy (4.7), p. 2582, of the phase space density for an arbitrary "quantum ruler" state, treat squeezed ruler states, and note on p. 2586 that for them Lieb's bound follows by a unitary transformation. On these pages they do not study the dependence on the width for a general state, so the claim of novelty for Theorem 1.2 stays. Their example (5.14), 1 + log cosh(xi), agrees with the Gaussian formula in Section 2.6 of the paper.

OLD:
```latex
The change of $W$ with the width $z$ seems not to have been considered in this form.
```
NEW:
```latex
The entropy of the density $(a,k)\mapsto|\ip{g_{a,k}}R|^2$, where the $g_{a,k}$ are the phase space translates of another state $g$, for example of a squeezed state, was studied by Bu\v{z}ek, Keitel and Knight \cite{BKK95}; for squeezed states they reduce the lower bound to the theorem of Lieb by a unitary transformation. We did not find a study of $W$ as a function of the complex width~$z$.
```

OLD:
```latex
\bibitem[Car91]{Car91}
```
NEW:
```latex
\bibitem[BKK95]{BKK95} V.~Bu\v{z}ek, C.~H.~Keitel, P.~L.~Knight, \emph{Sampling entropies and operational phase-space measurement. I. General formalism}, Phys.\ Rev.\ A \textbf{51} (1995), no.~3, 2575--2593.

\bibitem[Car91]{Car91}
```

## 4. Own examples and programs

- **Theorem 1.1**, n = 1: 25 random wave packets, sigma = 0.1, 0.5, 2: smallest (right - left) = 0.0034. The two steps separately, with closed formulas for polynomial times Gaussian (24 functions): average <= Lambda(sigma) (margin >= 0.0023) <= bound (margin >= 5e-6, for a function that is almost a translated Gaussian). n = 2, not products: fine.
- **Theorem 1.2**, exact test for n = 1: the limit eps -> 0 in (2.2) is Laplacian H = 4 pi sum over the zeros of V(z,.) of \|V'\|^2 w_sigma(eta). For polynomials of degree 1 to 4 times a Gaussian this agrees with finite differences of H to 5 digits.
- **Corollary 1.3**: 300 random complex polynomials, 5 values of rho: no violation.
- **Theorem 1.4 (a)**: random f >= 0, second differences of M_f positive. **(b)**: M_f''(0) with 40 digits for 4 random f on the 3-cube: agrees with the formula (relative error at most 0.0006, from the step size).
- **The counterexample**, p = 4, m = 6, supremum over (u,v) computed: M_f(sigma) + 6 sigma = 0.000 (sigma <= 1), 0.204 (2), 0.325 (3), 0.347 (5) = log L_6. The two-point function for p = 4 gives nothing for m <= 5 at every sigma tested, as the paper says.
- **(d)**: -M_f/sqrt(m sigma) <= 4.2 for alpha = 0.2, 0.5, 0.8 and m <= 40. **(3.1)**: 2.4 million pairs.
- **The open inequality (1.5)**: I tried to refute it. Cubes of dimension 3 to 7, 2 <= d < n, p from 2.05 to 20, minimization with exact gradients, one hour of computing time in total; for p -> infinity linear programs, n <= 6. The smallest quotient is 1.0000 everywhere: no counterexample. This is numerical evidence only.

## 5. Quoted theorems, credits, sheet, formal points

- Opened: [Cort26] Theorems 1, 5 and estimate (3); [GS] Theorems 1.1, 1.1(b), 1.4; [HSG] Theorem 1.1; [MN14] Remark 5.5; [HMO17] Conjecture 1.1; [HI26] abstract (number, title and date right); [Gar05]. All quoted correctly. The data of the 13 journal papers agree with Crossref. Not opened: Beckner, Carlen, Costa, Frank, Grabowski 1986, Gross, Hirschman, Lieb, Wehrl (standard results, quoted in their usual form); of Grabowski 1981 only the abstract.
- **Sheet N213**, item (xiii), "Our progress", "Still open", "Credits": every sentence agrees with the paper. If F1 is made, add to the credits of (xiii): "for squeezed coherent states see also Bu\v{z}ek, Keitel and Knight, Phys. Rev. A 51 (1995), 2575--2593".
- Formal points: author line and pdfauthor right, acknowledgments sentence right, no other product or company names, no e-mail address, no "??", no undefined or uncited reference, no text in the margins.

## 6. Optional improvements

**O1. Theorem 1.4 (c): five variables are enough for every p >= 6.** The table after the proof suggests that the dimension grows with p (6, 7, 7, 8 for p = 6, 8, 10, 20). This is only so for the two-point function. With u = 1 on {\|S\| >= 3} in five variables one gets L^2 = (3/8)^alpha (1 + 10 alpha^2/9 + 5 alpha^2 (2-alpha)^2/9) > 1 for all 2/3 <= alpha < 1. Derived by hand and checked by direct evaluation with 60 digits (p = 6: M_f + 5 sigma >= 0.00254; p = 8: 0.00631; p = 100: 0.00140, for sigma = 16). For 2.041 <= p <= 6 the L_6 of the paper is > 1 (interval arithmetic for L_6^2 = 2^(-5 alpha) (1 + 15 alpha^2 + 15 alpha^2 (3 alpha-2)^2 + alpha^2 (16-30 alpha+15 alpha^2)^2)). So m = 6 is enough for all p >= 2.041. Line 118:

OLD:
```latex
For $p=4$ this is so for $m=6$.
```
NEW:
```latex
For $p=4$ this is so for $m=6$, and for every $p\ge6$ it is so for all $m\ge5$.
```

Line 437:

OLD:
```latex
(rounded; the numbers $\kappa_j$ were computed in rational arithmetic).
```
NEW:
```latex
(rounded; the numbers $\kappa_j$ were computed in rational arithmetic).

These numbers belong to the function $u$ in the proof above, and for large $p$ another function is better. Let $m=5$, $\mathsf S=x_1+\dots+x_5$ and $\rho=e^{-\sigma}$, and let $u$ be the indicator function of the set $\{|\mathsf S|\ge3\}$. Then $\M u=\M u^2=\frac38$, and the Walsh coefficients of $u/\M u$ are $\frac13$ and $-\frac13$ at the sets with two and four elements, and $0$ at the sets with an odd number of elements. In $(P_\sigma u/\M u)^\alpha$ the coefficients at these sets are $\rho^2(\frac\alpha3+O(\rho))$ and $\rho^4\bigl(-\frac\alpha3+3\alpha(\alpha-1)\frac19+O(\rho)\bigr)$, since a set of four elements has three partitions into pairs. As in the proof of Proposition~\ref{prop:char} we get
\[
\liminf_{\sigma\to\infty}\bigl(M_f(\sigma)+5\sigma\bigr)\ge\frac12\log\Bigl(\bigl(\tfrac38\bigr)^\alpha q(\alpha)\Bigr),\qquad q(\alpha)=1+\frac{10}9\alpha^2+\frac59\alpha^2(2-\alpha)^2 .
\]
Here $q'=\frac{20}9\bigl(1-(1-\alpha)^3\bigr)$ and $q''=\frac{20}3(1-\alpha)^2$. For $\frac23\le\alpha\le1$ we have $q\,q''\le\frac83\cdot\frac{20}{27}<2$ and $(q')^2>4$, so $\log q(\alpha)-\alpha\log\frac83$ is concave on this interval. It is $0$ for $\alpha=1$, and it is positive for $\alpha=\frac23$, because $q(\frac23)^3=(\frac{1409}{729})^3>(\frac83)^2$. Hence $(\frac38)^\alpha q(\alpha)>1$ for $\frac23\le\alpha<1$, that is, for all $p\ge6$. So for $p\ge6$ inequality \eqref{eq:strong} is false for $m=5$ and large $\sigma$. If it is false for $m$, then it is false for $m+1$: take the same $u$, and multiply $v$ by $x_{m+1}$.
```

**O2. Theorem 1.4 (d) holds for all m, not only for even m.** Lines 39, 119, 440, 462:

OLD:
```latex
For these $f$ and even $m$ the decay of
```
NEW:
```latex
For these $f$ the decay of
```

OLD:
```latex
for all even $m$, $f=x_1x_2\cdots x_m$ and $\frac1m\le\sigma\le1$.
```
NEW:
```latex
for all $m\ge1$, $f=x_1x_2\cdots x_m$ and $\frac1m\le\sigma\le1$.
```

OLD:
```latex
Let $m$ be even, $f=x_1\cdots x_m$,
```
NEW:
```latex
First let $m$ be even, $f=x_1\cdots x_m$,
```

OLD:
```latex
+C_\alpha\log k+\log2\le C_\alpha'\sqrt{m\sigma} .\qed
\]
```
NEW:
```latex
+C_\alpha\log k+\log2\le C_\alpha'\sqrt{m\sigma} .
\]
Now let $m$ be odd and $f'=x_1\cdots x_{m-1}$. If $u$ and $v'$ do not depend on $x_m$ and $v=x_mv'$, then $\M f(P_\sigma u)^\alpha P_\sigma v=e^{-\sigma}\M f'(P_\sigma u)^\alpha P_\sigma v'$. So $M_f(\sigma)\ge M_{f'}(\sigma)-\sigma$, and for $(m-1)\sigma\ge1$ the claim follows from the even case, since $\sigma\le\sqrt{m\sigma}$. If $(m-1)\sigma<1$, then $1\le m\sigma<2$, and the choice $u=1$, $v=f$ gives $M_f(\sigma)\ge-m\sigma\ge-2\sqrt{m\sigma}$.\qed
```

**O3. Section 1.3, line 132: what (1.5) would give.** It is stronger than the main estimate of [Cort26]:

OLD:
```latex
and \eqref{eq:SC} is an equality. Its analogue in Gauss space is true (Remark~\ref{rem:gaussSC}).
```
NEW:
```latex
and \eqref{eq:SC} is an equality. Its analogue in Gauss space is true (Remark~\ref{rem:gaussSC}). Since $\M|R|\,N|R|\le\M R\,NR$, inequality \eqref{eq:SC} would give $\M R\,NR\ge\frac d{1+\alpha}\M R^2$. This would remove the logarithms from the main estimate in \cite{Cort26}, which says that $\M R\,NR\ge\frac d{1024(1+\lfloor\log_2d\rfloor)^2}\,\M R^2$.
```

**O4. Equality in Theorem 1.2 for n = 1.** By the formula in Section 4 the function W + (1/2) log Re z is harmonic in the half plane only if V(z,.) has no zeros. As \|V\| <= C exp(eta^2/(4 sigma)), Hadamard's theorem then gives that R is the exponential function of a quadratic polynomial, as in Hudson's theorem on Wigner functions. A remark of two lines after Theorem 1.2 could say this.

All OLD texts occur exactly once in the frozen file. I compiled the frozen file (10 pages), the file with F1 only and the file with all changes (11 pages each): no errors, no undefined references, no overfull lines.
