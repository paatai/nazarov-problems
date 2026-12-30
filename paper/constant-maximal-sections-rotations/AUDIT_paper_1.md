Curated by Paata Ivanisvili

# N110, paper audit 1 of paper/constant-maximal-sections-rotations

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 4 (one of them on the sheet), cosmetic 4.
main.tex md5 6f03127b0ea6cb97023c8c329fa44a47 (draft 1, commit d4617d178, 10 pages); sheet problem.tex md5 c9413371da76a520bf6480e59fe2c8d4. Time: 30 December 2026, 01:36 PT to 30 December 2026, 01:50 PT. I read every line of main.tex and the compiled PDF and derived every step again. The report of the second auditor was not opened.

All theorems are true as printed. The proofs are complete, up to one false inequality between two norms, which changes only a constant (issue 1). The question of the source stays open, and the paper says so in the abstract, in Section 1.1 and in Section 6.

## Table of statements

| Statement | Verdict |
|---|---|
| Theorem 1.1 | VALID |
| Remark 2.2 (integrator only) | VALID |
| Lemma 3.1, Theorem 1.3 | VALID |
| Proposition 3.2, Theorem 1.4, Corollary 1.5 | VALID (issue 7 cosmetic) |
| Theorem 1.6 | VALID |
| Proposition 4.1, Section 4.2, Lemma 4.4, Theorem 1.7 | VALID |
| Theorem 1.8 (a), (b), Corollary 1.9 | VALID |
| Theorem 1.10 with the C² norm (integrator only) | VALID WITH FIX (issue 1; a constant, not the statement) |
| Facts (F1) to (F4), (1.12) | VALID (issue 3: source of (F4)) |
| Section 1 and Section 6 | correct, except issues 2, 6, 8 |
| Sheet N110, items (x), (xi), (xii), first page, open part | agree with the paper; one sentence to correct (issue 4) |

## Part 1. Quotations from the companion paper [RAP] (opened: main.tex and main.pdf on the branch)

| Used as | Source | Result |
|---|---|---|
| (F1) | Lemma 2.5, (2.6) with g = 1, δ = t | correct |
| (F2) | Proposition 8.1 | correct; stated there for all odd φ ≠ 0, also complex-valued |
| (F3), (1.11) | Proposition 6.15, same norm ‖·‖_{C²} | correct; the bound C‖f‖³ follows from V_f ≤ \|Σ\|‖f‖² |
| (F4) | (6.5) | true for f ∈ C², but (6.5) stands in the proof of Lemma 6.4, where f is holomorphic (issue 3) |
| Proposition 3.2 | Sections 7.1 to 7.3 | correct: the hypothesis of Theorem 1.5 is used only in the last sentences of 7.3; Proposition 6.13 there allows different open sets for M_K and P_K; division by sup\|f̃_i\| in place of max(μ_o(0), μ_e(0)) is harmless, because the quotient tends to 1 |
| Section 5.1 | Lemmas 2.3(c), 2.12, 3.5, 5.3, Proposition 4.1 | correct; none of them uses that V_p is constant. The hypotheses of 4.1 (t_* = 1 ≤ t, N ≥ N_∘, good point) hold |
| Corollary 1.9 | Lemma 2.7(a) | correct (t = 0) |
| Lemma 4.4 | proof of Lemma 6.7(c) | correct, also for h_K of class C² |
| [CS], Theorems A, C; [CPMS], Theorem 1 | opened | correct |

## Part 2. Sections 2 to 5, own derivation

- **Theorem 1.1, Remark 2.2: VALID.** 0 ∈ K_y by averaging; inradius of the N-gon |x|cos(π/N); Fubini. Remark: β ≤ π/N, 2cosβ cos(π/N−β) = cos(π/N)+cos(2β−π/N); for the prism the angle between −v and the nearest vertex is π/(2N) for even N and, as (N+1)π/N − (π+π/(2N)) = π/(2N), also for odd N.
- **Lemma 3.1, Theorem 1.3, Theorem 1.4, Theorem 1.6: VALID.** Linear part invariant under γ_i, hence b_i ∈ E^⊥; the limit is invariant under all rotations of E; ∂_uφ = 0 on C_u for u ∈ E; {|Im z| ≤ sinh(ρ/2)} is compact in Q_ρ.
- **Corollary 1.5: VALID.** 122/2 = 61 > 60; dihedral group of order ≥ N_0/2 has a rotation of order ≥ N_0/4.
- **Proposition 4.1: VALID.** Covariance P_l'; E V = |Σ|(P_l'(1) − P_l'(0)²); (4.2) with exponent −d/2 (Jacobi index (d−1)/2); s_l² ≤ C l^{6−d} for all d ≥ 3 (the integral ∫(1+x)^{−d}x^{d−3}dx converges); −r−½log(1−2r) ≤ 2r² for |r| ≤ ¼ (at r = ¼: 0.0966 ≤ 0.125); union bound; α − (d−2)/2 + 2 = α + (6−d)/2.
- **Section 4.2, Lemma 4.4, Theorem 1.7: VALID.** Classes C^{m+2}, C^{m+1}, C^{m−1}, C^{m−2} are right, ∂_ε³M ∈ C^{m−5}, m ≥ k+5. The coefficients of the Taylor formula are determined pointwise.
- **Theorem 1.8, Corollary 1.9: VALID.** (a) η e^{(2T+1)L} ≥ (c_*+\|Σ\|)μ_p(T)²; (b) c_d = min(½, 1/(20\|Σ\|)).
- **Theorem 1.10: VALID WITH FIX** (issue 1: one false inequality between norms, only a constant changes).

## Part 3. Program and numerical tests

- `code/check_axis.py` (3 s): output identical with `check_axis_output.txt`; it tests what it says (Theorem 1.1 and the factor of Remark 2.2, equality for the prism).
- Own test of (4.2) and of s_l² = O(l^{6−d}): d = 3, 4, 5, 6, 7, 9 and l up to 401, all quotients bounded.
- Own test of Proposition 4.1 for d = 3, l = 7, 15, 31, 61: the mean of V_φ agrees with |Σ|(P_l'(1) − P_l'(0)²) within the sampling error; standard deviation over the directions divided by the mean, times l^{1/2}: 1.10, 1.20, 1.05, 1.05.
- Build: three runs of pdflatex, no warnings, no overfull or underfull boxes, 10 pages.

## Part 4. Quotations, credits, literature

- Opened, quotation and use correct: [ANRY23, §7, Problem 1 and last sentence] (authors' preprint), [NRZ13, p. 2] and [NRZ14] (arXiv), [GRYZ12, Section 4] (arXiv), [RYZ12, remark after Question 10] (authors' version), [Gar26, p. 37] (Version 3.0, 14 September 2026), [RAP], [CS, Theorems A, C], [CPMS, Theorem 1], [SYM, Section 1].
- Bibliographic data checked with Crossref: [ANRY23], [Bon26], [GRYZ12], [Gro96], [NRZ13], [NRZ14], [RYZ12]: correct.
- Not opened: [Bon26, p. 271], [Gar06], [Gro96], [Sze75]. Theorem 7.32.2 of [Sze75] is the right theorem as far as I know it (Jacobi index (d−1)/2), and (4.2) was tested numerically.
- Section 1.5 claims novelty with the usual reservation. I know of no earlier source for Theorems 1.1 to 1.10. I made no systematic search of my own.
- Issues 1 to 4 of the hostile audit of A3, A4, A6 (`audit_hostile_A346.md`) are settled in the paper; issues 5 and 6 concern the wording of the old texts.
- I wrote the texts of the issues below into a scratch copy: it compiles without warnings and without overfull boxes, 11 pages in place of 10. So the page number has to be changed in STATUS.md and on the sheet ("10~pp.").

## Part 5. Formal points

Author line, pdfauthor and acknowledgments sentence are correct. No names of companies or products outside this sentence, no e-mail address, no undefined reference. STATUS.md agrees with the paper.

## Issues: necessary changes

**1 (minor).** Section 5.3 (iii), Theorem 1.10, line 415 of main.tex. With the norms of Section 1.4 (‖f‖_{C¹} = sup|f| + sup|∇f|, ‖f‖_{C²} = max(|f|+|∇f|+|∇²f|)) the inequality ‖f‖_{C¹} ≤ ‖f‖_{C²} is false in general, because the two suprema may be attained at different points. For zonal functions on S² of degree at most 7 I found the quotient ‖f‖_{C¹}/‖f‖_{C²} = 1.07 (operator norm of the Hessian) and 1.04 (Hilbert–Schmidt norm). The factor 2 always suffices. The display after it stays as it is: for δ₁ < δ/4 and A ≥ 1 we have 2 sup|V_{f_o}−V_p| ≤ 2|Σ|δ₁(4Aδ+δ₁) ≤ 9|Σ|Aδδ₁, and C₁ depends only on d.
Old:
```latex
since $\|f_o\|_{C^1}\le\|f\|_{C^1}\le A\delta$,
```
New:
```latex
since $\|f_o\|_{C^1}\le\|f\|_{C^1}\le2\|f\|_{C^2}\le2A\delta$,
```

**2 (minor).** Abstract, (4), line 50 of main.tex. As printed the sentence is false: the constant functions, and the sums of a constant and a linear function, are nonlinear solutions of V_φ = const and polynomials. Theorem 1.8(b) is about odd functions.
Old:
```latex
(4) Nonlinear solutions of the equation of second order that belongs to the question cannot be approximated well by spherical polynomials of any degree.
```
New:
```latex
(4) Odd solutions of the equation of second order that belongs to the question cannot be approximated well by spherical polynomials of any degree, unless they are linear.
```

**3 (minor).** Section 1.7, (F4), line 191 of main.tex. Equation (6.5) of [RAP] stands in the proof of Lemma 6.4, whose hypothesis is that f is holomorphic on Q_ρ. Theorem 1.10 uses it for f ∈ C². The statement is true for f ∈ C² (I checked the derivation), but the reader must be told.
Old:
```latex
if $\|f\|_{C^2}\le1$ \cite[(6.5)]{RAP}.
```
New:
```latex
if $\|f\|_{C^2}\le1$. This is \cite[(6.5)]{RAP}, stated there for holomorphic $f$; the proof uses only $f\in C^2(\Sd)$.
```

**4 (minor).** Sheet N110, item (xi), line 347 of problem.tex. For d = 3 the theorem excludes only the Hölder norms of order α < ½. Norms of order between ½ and 1 are not excluded, and they contain no derivatives. The paper itself is correct at this point (Section 1.3 and Section 6 (2)).
Old:
```latex
a proof of uniqueness by an inequality of this kind has to use derivatives of $M_K$.
```
New:
```latex
a proof of uniqueness by an inequality of this kind has to use a stronger norm of $M_K$; a H\"older norm must have an order of at least $\frac{d-2}2$.
```

**5 (cosmetic).** Theorem 1.10, statement, line 154 of main.tex. The number C_d is used in the statement but not introduced there.
Old:
```latex
For every $d\ge3$ and $A<\infty$ there is $c=c(A,d)>0$ with the following property.
```
New:
```latex
Let $C_d$ be the number in Theorem~\ref{t:poly}. For every $d\ge3$ and $A<\infty$ there is $c=c(A,d)>0$ with the following property.
```

**6 (cosmetic).** Section 1.5, line 163 of main.tex. "No counterexample has a centre of symmetry … The same is true for bodies with some other groups" says something else than what is meant.
Old:
```latex
The same is true for bodies with some other groups of symmetries \cite{CPMS,SYM}.
```
New:
```latex
Some other groups of symmetries are excluded, too \cite{CPMS,SYM}.
```

**7 (cosmetic).** Proof of Corollary 1.5, line 265 of main.tex. "In particular one of order N_0'" needs N_0' ≥ 2, because a rotation of order N is defined for N ≥ 2 only.
Old:
```latex
Let $N_0'$ and $\eps'$ be the numbers $N_0$ and $\eps$ of Theorem~\ref{t:near} for $d=3$ and $\rho$.
```
New:
```latex
Let $N_0'$ and $\eps'$ be the numbers $N_0$ and $\eps$ of Theorem~\ref{t:near} for $d=3$ and $\rho$; we may assume that $N_0'\ge2$.
```

**8 (cosmetic).** Section 1.6, Theorems 1.3 and 1.4, line 170 of main.tex. Proposition 3.2 gives the convergence of a subsequence only.
Old:
```latex
converge to a solution of the equation of second order.
```
New:
```latex
converge, after passing to a subsequence, to a solution of the equation of second order.
```

## Optional improvements

1. **Theorem 1.1 with the better factor.** Remark 2.2 proves c₂ − c₁ ≤ tan²(π/(2N))·c₂ for N ≥ 3, about half of π²c₂/(2N²) for large N. It could stand in the theorem and in the abstract.
2. **Theorem 1.8(b):** the hypothesis that φ is orthogonal to the linear functions is not used in the proof and can be dropped.
3. **Proof of Theorem 1.6:** "the set of convex bodies with interior points" → "the set of convex bodies" (Section 1.1 contains the interior points in the definition); a reference for the continuity of M_K would help.

DONE, 30 December 2026, 01:50 PT.
