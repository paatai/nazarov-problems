Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (no fatal issue, no major issue; 3 minor, 4 cosmetic; no proof changes).
Paper: `paper/multilinear-llogl/main.tex`, md5 facd9390dd9eb59922006f3e10b264f1, 8 pages. Started 29 December 2026, 22:07 PT; this version Tuesday 29 December 2026, 22:23 PT. Second paper auditor; the report of the other auditor was not opened. Numbers are those of the compiled PDF.

## 1. Statements

| Statement | Verdict | What was recomputed |
|---|---|---|
| Theorem 1 | VALID (issue 1: one hypothesis is superfluous) | stopping time, 4^kA < average ≤ 8^kA, k+1 intervals above J |
| Corollary 2 | VALID | ∫_I Mf ≤ 2∫f + C∫ f log⁺(f/A) |
| Theorem 3(a), (b) | VALID | (a^m+b)^{1/m} ≤ a + b^{1/m}; P ≥ cϑ⟨f⟩_J^m; both alternatives |
| Theorem 4(a), (b) | VALID | both exponents, geometric sums, quoted facts for p < 2 |
| Theorem 4(c) | VALID (issue 2: wrong section numbers) | the families are ⅛-porous |
| Corollary 5 and the text after it | VALID | the comparisons of the exponents; m = 1 gives 1/(3p−2) |
| Lemma 2.1 | VALID | difference of the kernels, L² bound |
| Lemma 2.2 | VALID | algebra also checked symbolically for five pairs (n,m) |
| Proposition 3.1, Steps 1–4 | VALID | see Section 2 |
| Lemma 4.1, (i)–(iv) | VALID (issue 4, cosmetic) | exponent e = nk−1+k/m, order of η and τ |
| Proposition 5.1 | VALID | σ^r w = σ, w^{1/r}σ^{1/r'} = 1, r/m = p |
| (5.2), (5.3) | VALID | compared with the source, see point 10 |
| Remark 5.2 | VALID | also the inheritance by subfamilies |
| Abstract, Sections 1.1–1.4 | VALID | 99 percent: Proposition 3.1 with δ = 1/100 |
| Section 6 | VALID WITH FIX | issue 3 |

## 2. The thirteen points of STATUS.md

I derived Sections 2 to 5 completely by hand.
1. Lemma 2.1: the difference of the two kernels is Σ_i (z_i)_j [(|z|²+t²)^{−(d+1)/2} − |z|^{−d−1} 1_{|z|>t}]. It is odd, at most C|z|t^{−d−1} for |z| ≤ t and at most Ct²|z|^{−d−2} for |z| > t. So its integral against F is at most C(Mf)^m ≤ C‖f‖_∞^{m−1}Mf, uniformly in t. Correct.
2. Lemma 2.2: the sum over i ≠ k factors as m(m−1)|k_s|²h_s^{m−2}; the sign is right.
3. Step 1: the gradient of the kernel along the path is at most Ct^{−m−1} times the kernel of u(0,1), the path has length ≤ 2, and the worst case is t·t^{m+1}. The power m+2 is right.
4. Step 2: for max|y_i| ≥ 3 the path from (x,0) to (0,1) stays at a distance ≥ c(1+|y|) from the diagonal point; |k(0,1;y)| ≤ C for the near part. So V − mRf_1 is bounded by |v(0,1)| + Cu(0,1) ≤ CZ. Correct.
5. Step 3: div X = Re w (∂_t u + ∂_x v)/|w|² ≤ 0; outward normal (sgn x, 1)dx on the graph, (0,−1)dx at the bottom; the integrand is at least log ε and at most |ζ(x,s)|/Z, which is bounded in L²(J) for fixed f. So the limit is justified.
6. Step 4: C, C_2, C_3 depend on m only; then ε(m,δ); then c(m,δ). Correct.
7. Theorem 1: correct, with the same interval on both sides.
8. Lemma 4.1: correct; for n = k = 1 we have e = 1/m > 0; first η, then τ.
9. Theorem 3(b): correct for every cube E ⊂ J of comparable size, because the case ⟨f⟩_E^m > τP is treated separately.
10. Section 5: compared with the version of the one-weight paper in the repository (md5 a7fe03fe42e3dea4f53a186463b12eaf). (5.6) and the last part of the proof of its Theorem 2(b) give (5.2); Proposition 5.3 and its display (5.2) give (5.3). Proposition 5.3 needs only mp/2 > 1, not p ≥ 2. Lemma 2.3, Lemma 5.1, Section 2.1 (thin sets), Theorem 2(c), Corollary 4(b), (c): numbers and statements agree.
11. Porosity: if Q_{I'} ⊊ Q_I in one lattice, then I' is longer than I and begins with I; all these cubes lie in two balls of radius C(n)λℓ(Q_I); 2·2^n < 8^n. Correct.
12. Remark 5.2: if R'' ∈ S', R'' ⊊ R, meets S ⊂ R_1, then R'' ⊊ R_1 (excluded by the choice of S) or R'' ⊇ R_1 (excluded by the maximality of R' in S'). Correct.
13. Section 1.3: correct. I read Stein 1969, Section 2 of Jodeit, Kenig and Shaw 1983, and Jodeit and Shaw 1982. A web search gave no earlier m-linear version.

## 3. Issues

All replacements below, those of Section 4 included, were tested together in a copy of main.tex outside the shared folder: 9 pages, no warnings.

### Issue 1 (minor). Theorem 1, Corollary 2, abstract (lines 84, 91, 94, 65)
The hypothesis that f vanishes outside I is not used in the proof of Theorem 1: all sets E_J lie in I, and Theorem 3(a) allows any support. Only Corollary 2 needs it, for the global maximal function. The classical local theorem for m = 1 (Jodeit, Kenig, Shaw, Section 2, Theorems (1) and (3)) has arbitrary support, too; as printed, Theorem 1 looks weaker than its model. The proofs do not change.
Replace
```latex
such that for every bounded interval $I$ and every bounded function $f\ge0$ that vanishes outside $I$ and is not identically zero
```
by
```latex
such that for every bounded interval $I$ and every bounded function $f\ge0$ with bounded support and $\int_If\,dx>0$
```
Replace
```latex
Under the same assumptions $\displaystyle\int_IMf\,dx
```
by
```latex
If moreover $f$ vanishes outside $I$, then $\displaystyle\int_IMf\,dx
```
Replace
```latex
For $m=1$ the function $\Ri f$ is a multiple of the Hilbert transform of $f$, and results
```
by
```latex
In Theorem~\ref{t:llogl} the support of $f$ need not lie in $I$. For $m=1$ the function $\Ri f$ is a multiple of the Hilbert transform of $f$, and results
```
In the abstract replace
```latex
\bigl(\int_I|\Ri f|^{1/m}dx+\int_If\,dx\bigr)$ if $f$ vanishes outside the interval $I$.
```
by
```latex
\bigl(\int_I|\Ri f|^{1/m}dx+\int_If\,dx\bigr)$ for every interval $I$.
```

### Issue 2 (minor, reference). Proof of Theorem 4(c), line 381
The cubes Q_I are defined at the end of Section 8.2 of the one-weight paper ("The cubes"); this section is missing in the reference. The reason why the smaller cubes lie in two balls should be said.
Replace
```latex
with the balls $D_I$ of a tree \cite[Sections~8.1, 8.3, 8.4]{MSR}. The cubes of the family that are strictly contained in $Q_I$ lie in two balls
```
by
```latex
with the balls $D_I$ of a tree \cite[Sections~8.1--8.4]{MSR}; the cubes $Q_I$ are defined at the end of Section~8.2 there. The cubes of the family that are strictly contained in $Q_I$ belong to longer words that begin with $I$. So they lie in two balls
```

### Issue 3 (minor, precision). Section 6, item 2, line 397
The result meant here (Lemma 6.4 of the paper on different weights, "The field on balanced intervals") has an additional hypothesis: the functions have almost the same relative masses on the intervals R_j. The logarithmic inequality there (Lemma 6.1) is for one function.
Replace
```latex
For $n=1$ and $m=2$ a result of this kind, with several of the operators, is contained in \cite[Section~6]{DW}.
```
by
```latex
For $n=1$ and $m=2$ a result of this kind, with several of the operators and for functions whose relative masses on the intervals of a suitable partition are almost equal, is contained in \cite[Section~6.3]{DW}.
```

### Issue 4 (cosmetic). Proof of Lemma 4.1, line 293
The sum contains the term j = 0 when max|y_i| < 1; with the number 1 in the maximum this term is excluded.
Replace
```latex
with $2^j>\max(1,|y_1|,\dots,|y_m|)$.
```
by
```latex
with $j\ge0$ and $2^j>\max(|y_1|,\dots,|y_m|)$.
```

### Issue 5 (cosmetic). Section 5, line 324
There is no source for N < ∞.
Replace
```latex
Then $N<\infty$, and $N\ge c$ by \cite[Lemma~2.3]{MSR}.
```
by
```latex
Then $N<\infty$ \cite[Section~1.2]{MSR}, and $N\ge c$ by \cite[Lemma~2.3]{MSR}.
```

### Issue 6 (cosmetic). Section 1.2, line 114
The bibliography says "numbering of arXiv:1409.4351", but no number is quoted.
Replace
```latex
\cite[Theorem~13.2]{LN}, \cite{CAR}.
```
by
```latex
\cite[Theorem~13.2]{LN}, \cite[Corollary~A.1]{CAR}.
```

### Issue 7 (cosmetic). Preamble, lines 19–51
22 macros are not used: \Z, \E, \bA, \cB, \cC, \cF, \cG, \cH, \cI, \cJ, \cK, \cM, \cP, \cR, \cU, \cV, \cZ, \vs, \avs, \dbar, \cen, \ccen. Remove them.

## 4. Optional improvements

**A (recommended). The theorem for integrable functions, and the converse.** The title promises a theorem on L log L, but Theorem 1 is an a priori inequality for bounded functions; the classical theorem is about f ∈ L¹. The extension costs a few lines, and so does the converse inequality. Then f ∈ L log L(I) if and only if |Rf|^{1/m} ∈ L¹(I), for f ≥ 0 in L¹ that vanishes outside I. I checked both proofs. Insert before Section 4 (line 280):
```latex
\begin{remark}[integrable functions, and the converse]\label{r:L1}
(i) Theorem~\ref{t:local}(a) and Theorem~\ref{t:llogl} hold for all $f\in L^1(\R)$ with $f\ge0$ and $\int_If\,dx>0$, if $\Ri f$ is defined by the continuous extension of $R^{(1)}$ to a map from $L^1\times\dots\times L^1$ to $L^{1/m,\infty}$. So, if $\int_I|\Ri f|^{1/m}dx<\infty$, then $\int_If\log^+f\,dx<\infty$. Indeed, let $f_L=\min(f,L)\one_{(-L,L)}$. By the weak type inequality $\Ri f_L\to\Ri f$ in measure as $L\to\infty$. Hence Proposition~\ref{p:most} holds for $f$, with any smaller constant in place of $c(m,\delta)$. The proofs of the two theorems do not change, because the intervals of $\cT_k$ cover at most the measure $4^{-k}|I|$, and so almost every point of $I$ lies in only finitely many intervals of $\cT$.

(ii) If $f$ vanishes outside $I$, then the two sides of \eqref{e:llogl} are comparable; for $m=1$ this is Zygmund's theorem. Indeed, by \cite[Theorem~13.2]{LN} the function $|\Ri f|$ is at most $C$ times the sum of three functions $\sum_{Q\in\cS}\av fQ^m\one_Q$ with Carleson families $\cS$, and the $m$-th root of such a function is at most $\sum_{Q\in\cS}\av fQ\one_Q$. The intervals $Q$ with $|Q|\ge|I|$ contribute at most $C\int_If\,dx$ to the integral over $I$. The other ones contribute at most $C\int_{3I}Mf\,dx$, and this is estimated as in the proof of Corollary~\ref{c:max}.
\end{remark}
```

**B. Open problem 1 (line 396): less is enough.** With the constant 1/δ in place of 4 in the stopping time argument, and with thinner families, one needs (1.3) only for |E| ≥ (1−δ)|J| with some δ(n,m) > 0. (For m = 1 this weaker statement is true for all n; it follows from the subharmonicity of |∇h|^q, q = (n−1)/n < 1, and the weak type inequality. This is my own sketch, not checked by anyone else; do not print it without a proof.)
Replace
```latex
Is Theorem~\ref{t:local}(a) true for $n\ge2$, that is, does \eqref{e:local} hold for every cube $J$ and every measurable set $E\subset J$ with $|E|\ge\frac12|J|$? By the proofs in Sections~\ref{s:line} and~\ref{s:weights} this would give
```
by
```latex
Is Theorem~\ref{t:local}(a) true for $n\ge2$? For the applications a weaker statement would be enough: there is $\delta=\delta(n,m)>0$ such that \eqref{e:local} holds for every cube $J$ and every measurable set $E\subset J$ with $|E|\ge(1-\delta)|J|$. By the proofs in Sections~\ref{s:line} and~\ref{s:weights}, with $\delta^{-1}$ in place of $4$ in the stopping time argument and with thinner families $\cS$, this would give
```

**C. Section 1.3 (line 161): the history of the case of the same ball on both sides.**
Replace
```latex
Local versions, also with the same ball on both sides for functions $f\ge0$, are due to Stein and to Jodeit, Kenig and Shaw \cite{JKS}.
```
by
```latex
He also gives a local version, with a smaller ball on the left side. The case of the same ball on both sides is treated by Jodeit and Shaw \cite{JS} for $n=1$ and by Jodeit, Kenig and Shaw \cite[Section~2]{JKS}; for functions $f\ge0$ on $\R^n$, with arbitrary support, no further condition is needed \cite{JKS}.
```
and insert before `\bibitem{JKS}`
```latex
\bibitem{JS} M.~Jodeit, Jr. and R.~K. Shaw, \emph{Extension of Stein's $L\log L$ result to the closed interval}, in: Harmonic Analysis (Minneapolis, 1981), Lecture Notes in Math., vol.~908, Springer, Berlin, 1982, 300--310.
```

## 5. Sheet (problem.tex, md5 486f25c29db936432cde68585a00e935; only the parts on this paper)

Read: first page, Theorem 11 (one weight), Theorem 12 (L log L), their proof sketches, credits, open list. They agree with the paper: exponents, the condition n = 1 or porous, "not decided" (3), the lower bounds with logarithms. I found no wrong sentence there. Theorem 12 of the sheet is weaker than Theorem 1 of the paper (it has 2I on the right side and f = 0 outside 2I). Suggestion: replace its text (from "Let $n=1$ and $m\ge2$." to the display) by
```latex
Let $n=1$ and $m\ge2$. For every bounded interval $I$ and every bounded $f\ge0$ with bounded support and $\int_If\,dx>0$
\[
\int_If\log\Bigl(e+\frac f{\langle f\rangle_I}\Bigr)dx\le C(m)\Bigl(\int_I|R_1^{(1)}(f,\dots,f)|^{1/m}dx+\int_If\,dx\Bigr).
\]
```

## 6. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments: the prescribed sentence, verbatim. No names of companies or products except there, no e-mail addresses. No undefined references, no "??" in the PDF. All 13 references are cited; the data of the published ones agree with Crossref. The text calls all companion papers "companion preprint, 2026", which is correct.

## 7. Sources

Opened and compared: the one-weight paper (repository version, see point 10); the paper on different weights (EX/integration, md5 c14e48111f676bf84d4f62ddff938e4b), Section 6; the paper for m = 1 (repository), Corollary 3(b); Lerner and Nazarov (arXiv 1508.05639): Theorem 13.2, Lemma 6.6, Section 14; Conde-Alonso and Rey (arXiv 1409.4351): Section 2 with the proof of the multilinear Corollary A.1; Stein 1969: Theorems 1–3; Jodeit, Kenig and Shaw 1983: introduction and Section 2; Jodeit and Shaw 1982: Sections 1, 2, 4.
Not opened: Fefferman–Stein, Stein–Weiss, Müller, Grafakos–Torres (two papers). They are used for standard facts; that the exponent (n−1)/n cannot be lowered, and that log|∇h| is not subharmonic for n ≥ 2, was checked with h = |X|^{1−n}.

## 8. Programs (`n028_llogl_audit_2_code/`; evidence only, no verdict depends on them)

* `line_tests.py`: random search against Proposition 3.1 (m = 2, 3, 5; δ = 1/2, 1/5, 1/20; masses far away) and against Theorem 1, also for f that does not vanish outside I. No contradiction; the largest quotient of the two sides of Theorem 1 was 1.0. For m = 2 the values of Rf were compared with a closed formula (relative error 2·10^{−8}).
* `algebra_and_gap.py`: Lemma 2.2 for (n,m) = (1,2), (1,3), (2,2), (2,3), (3,2); all exponents of Lemma 4.1(iii), of the proof of Theorem 4 and of (5.2); Lemma 4.1(ii) in the plane for 400 functions g, half of them symmetric with V_g(0) = 0: ∫_{E'}|V_g| ≥ 0.024 U.
