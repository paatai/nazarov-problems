Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Read: n017_paper_NFC_audit_version/main.tex, md5 f6f29bbbcc492bd1411623af73547705, and main.pdf, 8 pages (the same main.tex is on the branch, commit e2b602d21). Auditor 2. Started 2026-12-30 12:13 PT, finished 2026-12-30 12:30 PT. The report of auditor 1 was not opened.

All theorems, corollaries, lemmas and remarks are true as printed, and the proofs are complete, Theorem 1.6 included. Fatal 0, major 0, minor 1 (what the companion paper [DC] shows), cosmetic 1. One optional strengthening with a short complete proof: for u = |x|^(-a), n-2 < a < n, there is no certificate for ANY weight v that is not 0. All new texts were compiled together: 8 pages, no number changes.

# N017, paper NFC, audit 2 of 2: "The condition of Cotlar and Sadosky in higher dimensions: finitely many auxiliary operators do not help"

## 1. Statements

| statement | verdict | what I derived |
|---|---|---|
| Definition 1.1 and the remarks after it | right | a certificate gives the inequality on S_V; weaker requirements than the full condition |
| Theorem 1.2 | VALID | Section 2.1: independence over R, A^T N A; (2.1) for all A, (2.2) by summation over the lattice; error terms of the restriction to the plane; Lemma 2.2; the vector c with c_0 = 0 |
| Lemma 2.2 | VALID | identity for each fixed xi; expansion in 1/lambda up to second order; differentiation in phi; the points eta_0 with eta_0.tau = 0 by finite-dimensional closure |
| **Corollary 1.3** | VALID | see Section 2 |
| Remark 1.4(a), (b), Remark 2.1 | VALID | (a) N_1 applied to g = H_2 f, C >= C_1; (b) both parts satisfy the reality condition |
| Theorem 1.5, Lemma 3.1 | VALID | common majorant from kappa > 0; Fejer means in theta; exceptional set; Gaussian limit; both cases; every 0 < p < infinity |
| **Theorem 1.6** and the comments after it | VALID | see Section 2 |
| Remark at the end of Section 3 | VALID | |

## 2. The points of the task

**Theorem 1.6.** (1) Hoelder with the exponents q = p/(p-2) and p/2 for the measure u dx: the weight hu satisfies the hypothesis of Theorem 1.2 with L' >= 2L/p. (2) Theorem 1.2 for hu, gv: the auxiliary operators, their number, C and the polynomial may depend on g, only V, omega_0 and Pi are fixed; so for every admissible g the integral of gv over the planes x' + Pi^perp is bounded on bounded sets. (3) If v is not 0, there are c, E, E' as in the text (v is finite; Fubini). The function g = alpha(x') on E has int g^q v dx <= c^(-1) const int alpha^q, because E is bounded, and int gv dx'' >= c^2 alpha(x') on E'. As q is finite, there is an unbounded alpha in L^q(E') with a small norm: contradiction. For n = 2 the same with E' = E. No gap. (4) The comment is right, too: the supremum over g gives C^(p/2); for the Hilbert transform necessity follows from Maurey and Rubio de Francia, because (1+x^2)^(-1) is integrable against hu and gv; |x|^(-a) with n-2 < a < n is an A_p weight.

**Corollary 1.3.** The integral of |x|^(-a) over the (n-2)-planes is c |x'|^(n-2-a), finite exactly for a > n-2, locally integrable in the plane because a < n, and unbounded at x' = 0. V exists, because finitely many open dense sets and the open set where the gradient of m_1 is not 0 have a common point. n = 2 is included. The bound n-2 is sharp by [DC, Proposition 6.1, Remark 6.2] (compared; -n < a < n-2, T = R_jR_k).

**Quotations.**

| source | opened | result |
|---|---|---|
| Nazarov, Treil, Volberg, arXiv math/9711209, Section 8, p. 29 | yes | "it seems impossible to provide in their frame ..." exact |
| Nazarov, Treil, Volberg 2008, arXiv math/0702758, footnote 1 | yes | "No generalization of this condition ..." exact |
| Cotlar, Sadosky 1975, Section 5, remark (e) | yes | "the most important question is to extend the above considerations to L^p and R^n": exact |
| Cruz-Uribe, Perez, introduction | yes (Numdam) | "do not extend to higher dimensions or more general operators": exact |
| Sadosky 2008, Section 8.2 | yes | the criterion for p not 2 is u-boundedness in L^(p*), 1/p* = |1-2/p|; for p > 2 this is p* = q, in agreement with Theorem 1.6 |
| Cotlar, Sadosky 1979, 1983, 1990; Garcia-Cuerva, Rubio de Francia | no | data as in the lists of the papers above; 1979 and 1983 agree with the references of Nazarov, Treil and Volberg |
| [DC, Section 1.3, Theorems 1.5 to 1.7, Proposition 6.1, Remark 6.2] | yes | issues 1 and 2 |

**Numerically** (`check_lemma22.py`, evidence only): for three systems with symbols that are not analytic (bump functions) the matrix mu'(phi) mu'(phi)^* lies in the span of the matrices mu(xi) mu(xi+eta)^* up to 2e-15, also if only |xi| > 20 is used and the span is not the whole space.

## 3. Issues

**Issue 1 (minor). Section 1.1.** "hold only for trivial pairs of weights" is not what [DC] proves for systems in the plane: there v is bounded on bounded sets, more is not said.

Old (NFC1):

```latex
In \cite{DC} it was shown that for one multiplier operator, for the vector of the Riesz transforms and for some other systems on $\R^n$, $n\ge2$, conditions of this form hold only for trivial pairs of weights. But for $n\ge3$ and the system of all Riesz transforms of order two they are not trivial \cite[Proposition~6.1]{DC}.
```

New (NFC1):

```latex
In \cite{DC} it was shown that for one multiplier operator and for the vector of the Riesz transforms on $\R^n$, $n\ge2$, a condition of this form holds only if $v\le b\le Cu$ with a constant $b$, and that for systems with real-analytic symbols in the plane it holds only if $v$ is bounded on bounded sets. But for $n\ge3$ and the system of all Riesz transforms of order two it holds also for some unbounded weights $u=v$ \cite[Proposition~6.1 and Remark~6.2]{DC}.
```

**Issue 2 (cosmetic). Section 1.4.** In [DC] the identity is required for all f in S_0 and not only in S_V, and for analytic symbols the annihilators are not determined, only shown to be polynomials.

Old (NFC2):

```latex
In \cite{DC} all annihilators, that is all $N$ with \eqref{eq:a}, were determined for one operator, for the vector of the Riesz transforms, and for systems with real-analytic symbols in the plane, where they are polynomials.
```

New (NFC2):

```latex
In \cite{DC} all annihilators, that is all $N$ with \eqref{eq:a} for all $f\in\cS_0$, were determined for one operator and for the vector of the Riesz transforms; for real-analytic symbols in the plane that are linearly independent together with $1$ it was shown that they are polynomials.
```

## 4. Optional

**O1 (a stronger conclusion, complete proof).** (2.2) holds with the same L as in the theorem. So A_phi is integrable against (1+|x'|)^(-L) on the plane, and a polynomial with this property has degree less than L-2 and is 0 for L <= 2. For u = |x|^(-a), n-2 < a < n, the integral of |x'|^(n-2-a) (1+|x'|)^(-2) over the plane is finite (at 0 because a < n, at infinity because a > n-2). So for this u there is no certificate for any v that is not 0. This agrees with [DC, Theorem 1.5]: v <= b <= Cu forces b = 0. It has been read by nobody else.

Old (O1a):

```latex
The weights in the corollary do not depend on the auxiliary operators.
```

New (O1a):

```latex
The weights in the corollary do not depend on the auxiliary operators. For $u=|x|^{-a}$ with $n-2<a<n$, $a>0$, there is a certificate for no weight $v\ne0$ at all, see the end of Section~\ref{ss:end}.
```

Old (O1b):

```latex
By Lemma~\ref{lem:poly} this is \eqref{eq:planes} with $P=|m_1'(\varphi_0)|^{-2}A_{\varphi_0}$. \qed
```

New (O1b):

```latex
By Lemma~\ref{lem:poly} this is \eqref{eq:planes} with $P=|m_1'(\varphi_0)|^{-2}A_{\varphi_0}$. \qed

The proof gives also a bound for the degree of $P$. By \eqref{eq:slab} $\int_\Pi|A_{\varphi_0}|(1+|x'|)^{-L}dx'<\infty$, so the degree is less than $L-2$, and $P=0$ if $L\le2$. Hence, if $\int_{\R^n}u(x)(1+|x'|)^{-2}dx<\infty$, then there is a certificate only for $v=0$. For $n-2<a<n$, $a>0$, the weight $u=|x|^{-a}$ has this property, because $\int_{\R^2}|x'|^{n-2-a}(1+|x'|)^{-2}dx'<\infty$.
```

**O2.** Sheet N017 (md5 e995d98b), Theorem on certificates, (iv), (v) and the text after it agree with the paper; Theorem 1.6 is more general than the sentence there on p > 2.

## 5. Formal points

Three runs, 8 pages, no undefined references, no overfull boxes; no label twice, all entries cited. First line, author line, pdfauthor, acknowledgment in order; no other names of products, no e-mail address. Bibliographic data compared with Crossref. Fonts: see the note in the report on PT (cm-super).

## Log
- 12:13 PT: skeleton; reading started. Report 1 is not opened.
- 12:20 PT: whole paper read once; derivations follow section by section.
- 12:22 PT: derived: Section 2 (linear independence over R, (2.1), (2.2), restriction to the plane, Lemma 2.2, end), Corollary 1.3 (all n, range of a, existence of V), Remark 1.4(a), (b), Theorem 1.6 with the comments after it, Section 3 (Lemma 3.1, Gaussian vectors, both cases, last remark): correct. Next: quotations.
- 12:24 PT: quotations compared with the sources: Nazarov-Treil-Volberg 1997/99, Section 8 (arXiv math/9711209, p. 29) and 2008 (arXiv math/0702758, footnote 1): exact; Cruz-Uribe and Perez, introduction: exact; Cotlar and Sadosky 1975, remark (e): exact; Sadosky 2008, Section 8.2: u-boundedness in L^(p*). Next: [DC, Proposition 6.1], the form of the criterion for p > 2, build.
- 12:27 PT: [DC, Theorems 1.5-1.7, Proposition 6.1, Remark 6.2] compared: two sentences on [DC] are not exact (issues). Program check_lemma22.py: the linear algebra behind Lemma 2.2 for symbols that are not analytic: confirmed. Bibliography compared with Crossref, build in order. Texts are being written.
- 12:28 PT: found a stronger form of Theorem 1.2 and Corollary 1.3 (optional): by (2.2) the degree of P is less than L-2; for u = |x|^(-a), n-2 < a < n, one can take L = 2, so P = 0 and there is no certificate for ANY v that is not 0.
- 12:30 PT: texts compiled, report final.
