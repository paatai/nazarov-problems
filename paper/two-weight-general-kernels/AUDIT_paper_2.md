Curated by Paata Ivanisvili

# Paper audit 2: paper/two-weight-general-kernels, version 0.91 (N017)

**Verdict: ACCEPT WITH FIXES.** All statements are true as printed; I found no gap in a proof. This holds also for Theorems 1.1 and 1.5, whose blind reconstruction is not finished: every step of Sections 2 to 7 was derived again. The fixes concern credits (4 minor points) and wording (2 cosmetic points).

- Text read: main.tex, md5 3cba0d8b09abbad214d9b5705bc10694 (1196 lines), and main.pdf, md5 fb8a3b95570f53cebe46bc237b3ebe9e, 27 pages, in the package integration/n017v2.
- Report finished: 02:04 AM PT, December 30, 2026. The report of the other auditor was not opened.
- Method: derivation by hand, line by line. Programs (no proof value): Lemma 5.1 for scalar and matrix measures and trees with singletons that split off (1,500 cases, largest quotient 1.000000000004, so the constant 1 is attained); Lemma 5.4; the decomposition in Lemma 9.5 (20,000 cases); Lemmas 2.3, 3.1(a), 3.2 on the line. No violation.

## 1. Statements

| Statement | Result | What was derived or computed again |
|---|---|---|
| Lemmas 2.1, 2.2, 2.3 | VALID, credit missing (change 2) | sum over dyadic subcubes; u_i V_i <= C A^2; factor 4A; the point 0 |
| Lemma 3.1 | VALID | 8 sqrt(n); choice of L; splitting X/3; (d) |
| Lemma 3.2 | VALID | factor 16; induction with C_2 = 4^n; sum of 2^m F_m |
| Lemma 3.3 | VALID | m(x,y) <= (4/3) rho(y); number of cubes in W(y); y = t |
| Lemmas 4.1, 4.2 | VALID | 2*2^(ni) descendants; (c) for mu = w and t in P with l(P) <= l_t |
| (4.6), Lemma 4.3, (4.8) | VALID | probability; exponents n + 1/2 and >= n for gamma = 1/(4n+2) |
| Lemmas 4.4, 4.5, 4.6 | VALID | theta = 1/(2(n+1)), eta = 1/(2(n+1)^2); only separate derivatives; i_0; new singletons |
| Lemmas 5.1, 5.2, 5.3, 5.4, Remark 5.5 | VALID | the number q_P cancels; tau to 0 on the range of mu-hat(P); (5.12) |
| Lemma 5.6 | VALID | constant 5 <= 6; i + 1 terms |
| Lemmas 6.1, 6.2 | VALID | m' >= 1; Lemma 4.2(c) for S; i_0 does not depend on P |
| Propositions 6.3, 6.4 | VALID | Carleson condition with ancestors above P_0; global matrices in Step 2; (n+1)(1-gamma) >= 1 |
| Section 7, Theorems 1.1, 1.5 | VALID | near and far pairs; only the finiteness of the norm is used; components of k_{a,b} |
| Proposition 8.1, Theorem 1.2(a) | VALID | Lambda; truncations; pairs of cubes |
| Proposition 8.2, Theorem 1.2(b) | VALID | 9/2 lambda <= s/20; J inside I; overlap 27 |
| Lemmas 8.3, 8.4, Prop. 8.5, Theorem 1.2(c) | VALID | C_d^-3, C_d^-2; order of the choices j, delta |
| Lemma 9.1 | VALID | compactness; faces in the boundary of U; density; induction over H_Z |
| Lemmas 9.2, 9.3, Prop. 9.4 | VALID | 15/8; 7S; (p'-1)(p-1) = 1; i_*, j_* |
| Lemma 9.5, Theorem 1.3(i) | VALID, credit missing (change 4) | every x lies in all R_l; h >= 4l |
| Lemma 9.6, Theorem 1.3(iii) | VALID | limit measure charges a cube in the direction e |
| Theorem 1.3(ii) | VALID | Schur's test; n = 1 included |
| Theorem 1.4 | VALID | lambda_j^(-2j-1) u_j^2 = 1; integration by parts uniformly in a, b |

## 2. Necessary changes

**1 (minor, credit; abstract, line 55, and Section 1.3, line 107).** "Independent" is not right. The proof does not use a result of [LSVW], but Section 1.8 itself says that two observations, the coefficients a_{P,Q} and the rearrangement of the sum are taken from there (and see change 2).
OLD (line 55):
```latex
Our proof is independent of theirs.
```
NEW:
```latex
We give another complete proof; it takes several ideas from theirs, but it treats the large cubes and the common point masses in a different way.
```
OLD (line 107):
```latex
We give a different proof, which does not use that paper; see Section~\ref{ss:ideas}.
```
NEW:
```latex
We give a different and complete proof. It does not rely on results of that paper, but it takes several ideas from it; see Section~\ref{ss:ideas}.
```

**2 (minor, credit; Section 2, line 204).** Three preliminary results are already in Section 2 of [LSVW], partly with the same notation: Lemma 2.1(a) with M(Q) is (2.1) there, Lemma 2.2 is (2.2) there, and Lemma 2.3 with the kernel L_z is Lemma 2.2 there. The paper does not say so. (The proofs of 2.1(a) and 2.3 are different.)
OLD:
```latex
In this section $\sigma$ and $w$ are positive locally finite measures, $\cA$ is defined by \eqref{eq:A2}, and $C$ depends only on $n$. For a cube $Q$ let
```
NEW:
```latex
In this section $\sigma$ and $w$ are positive locally finite measures, $\cA$ is defined by \eqref{eq:A2}, and $C$ depends only on $n$. Lemma~\ref{lem:pairs}(a), Lemma~\ref{lem:onescale} and Lemma~\ref{lem:hardy} are in \cite[(2.1), (2.2) and Lemma~2.2]{LSVW}. We give complete proofs; those of Lemma~\ref{lem:pairs}(a) and Lemma~\ref{lem:hardy} are different from the ones there. For a cube $Q$ let
```

**3 (minor, credit; Section 1.7, line 179, and bibliography).** Two earlier T1 theorems of Sawyer for doubling measures and general smooth kernels are missing. Theorem 6 of [S19] has the conclusion of Theorem 1.2(c) if one of the two measures is an A_infinity weight and the operator is bounded on L^2(dx). The paper cites [S19] only for the passage from polynomials to indicators. The published paper J. Anal. Math. 146 (2022) treats comparable doubling measures.
OLD:
```latex
The passage from polynomials to indicators for doubling measures is due to Sawyer \cite{S19}.
```
NEW:
```latex
Under additional assumptions such $T1$ theorems are due to Sawyer: for doubling measures of which one is an $A_\infty$ weight, if the operator is bounded on $L^2(dx)$ \cite[Theorem~6]{S19}, and for comparable doubling measures with a bilinear test in addition to the tests on cubes \cite{S22}. The passage from polynomials to indicators for doubling measures is also due to him \cite[Theorem~3]{S19}.
```
Add to the bibliography, before \bibitem[Sa26]{S26}:
```latex
\bibitem[Sa22]{S22} E.~T. Sawyer, \emph{A $T1$ theorem for general Calder\'on--Zygmund operators with comparable doubling weights, and optimal cancellation conditions}, J. Anal. Math. \textbf{146} (2022), no.~1, 205--297, \doi{10.1007/s11854-022-0198-3}; arXiv:1906.05602.
```

**4 (minor, credit; Section 9.3, line 1095).** The grouping of the cubes Q_i by the growth of sigma(Q_i) is the device in Step 2 of the proof of [LSVW, Lemma 2.1]. The sheet says this, the paper does not. (Lemma 9.5 itself is different from the argument there.)
OLD:
```latex
Let $i_0=0$ and, as long as it exists, let $i_{q+1}$ be the least $i>i_q$ with $\sigma(Q_i)>2\sigma(Q_{i_q})$.
```
NEW:
```latex
We group the cubes $Q_i$ by the growth of $\sigma(Q_i)$, as in the proof of \cite[Lemma~2.1]{LSVW}. Let $i_0=0$ and, as long as it exists, let $i_{q+1}$ be the least $i>i_q$ with $\sigma(Q_i)>2\sigma(Q_{i_q})$.
```

**5 (cosmetic; Section 1.7, line 179).** Section 11.1 of [LSVW] does discuss other kernels, namely the fractional Riesz transforms, and the same theorem is printed again in the second preprint.
OLD:
```latex
Its consequences for kernels other than the Riesz transforms are not stated there.
```
NEW:
```latex
The same theorem is \cite[Theorem~5.1]{LSSW2}. Consequences for kernels other than the Riesz transforms and their fractional versions are not stated in these papers, except for \cite[Corollary~5.5]{LSSW2}; see below.
```

**6 (cosmetic; Section 1.7, line 181).** The restriction to n >= 2 in the claim of novelty needs a reason. For n = 1 and real kernels the proof of [S26, Lemma 3] uses only the size and the constant sign of the kernel on each side of the diagonal.
OLD:
```latex
New, as far as we know, are Theorem~\ref{thm:local}(i) for general non-degenerate kernels in dimension $n\ge2$, the converse in (ii), and (iii), where only the local tests are used.
```
NEW:
```latex
For $n=1$ and real-valued non-degenerate kernels the proof of \cite[Lemma~3]{S26} applies as well, since it uses only the size and the constant sign of the kernel on each side of the diagonal. New, as far as we know, are Theorem~\ref{thm:local}(i) for general non-degenerate kernels in dimension $n\ge2$, the converse in (ii), and (iii), where only the local tests are used.
```

## 3. Optional improvements

1. Section 1.7, line 179: give Theorem 1.2(c) its place: under the assumptions named in change 3 it was known; without them it was open (announced in [AST23], weakened in [AST24], conjectured in [ALS]).
2. Formula (9.13): |E| <= 1 holds in place of |E| <= 2^n, because the intervals of the two parts of u_i are disjoint.
3. Section 9.2: the passage to a subcube of half the side and the iteration also occur in [LSVW, Section 11.1] (fractional Riesz transforms); a short remark would be fair.
4. Lemma 5.1 is sharp: for P_0 = X_0 and a polynomial phi of degree at most n all g_P are equal, so only the term with P = X_0 is not zero, and it equals the square of the norm of phi.

## 4. Comparison with the sheet N017 (package n017v2)

| Sheet | Paper | Result |
|---|---|---|
| Theorem 1 (H), (a), (b), (c) | Theorem 1.1, Theorem 1.2 | agrees |
| Theorem 2 (i), first claim; (ii); (iii); (iv) | Prop. 8.1; Prop. 8.2; Theorem 1.3(ii) for p = 2; Theorem 1.4 | agrees; in (iii) the sheet has N with both truncations, the proof is the same |
| Theorem 2 (i), second claim (n = 1) | Theorem 1.3(i) for n = 1, p = 2 | agrees; the constant is not explicit in the paper, as the sheet says |
| Theorem 3 (i), (ii), (iii) | Theorem 1.3 | agrees |
| last sentence after Theorem 1 (matrix measures) | Theorem 1.5 | agrees |

Changes of the sheet that follow from changes 1 to 3:

(a) Header, line 44. OLD:
```latex
\cite{LSVW}; here it has a new proof that does not use the preprint.
```
NEW:
```latex
\cite{LSVW}; here it has a new proof that does not rely on results of the preprint but takes several ideas from it.
```
(b) Previous results, "General kernels", line 82. OLD:
```latex
or by the weak-type $(2,2)$ inequality.
```
NEW:
```latex
or by the weak-type $(2,2)$ inequality. Under additional assumptions $T1$ theorems for doubling measures are due to Sawyer: if one of the measures is an $A_\infty$ weight and the operator is bounded on $L^2(dx)$ \cite[Theorem~6]{S19}, and for comparable doubling measures with one more bilinear test (J.\ Anal.\ Math.\ \textbf{146} (2022), 205--297).
```
(c) Outline of the proofs, line 216. OLD:
```latex
Hardy inequality.
```
NEW:
```latex
Hardy inequality. (1), (2) and (3) are contained in \cite[(2.1), (2.2) and Lemma~2.2]{LSVW}.
```

## 5. Quotations, sources, formal points

- Verbatim quotations (NTV08, NRTV13, SSU21): compared with the arXiv sources; exact.
- Opened, and the cited statements compared: LSVW, LSSW2, SSU21 (Theorem 5), S26 v14 (Theorem 2, Lemma 3), Hy (Lemma 2.1), LT (Theorem 5.1), LSU v8 (Lemma 2.19), SSU14 (Remark 1), SSU16, SW25 (Theorem 2(1)), SW23 (Lemma 37), ALS (Theorem 4, Section 5), ASU23/24 v5, S19 (Theorems 3, 6), LW, CT; only the abstracts: ALSU25, ALSU26, CLZ, BCTW, Sawyer 2022. All numbers are correct. The versions and dates of the preprints are the newest ones on arXiv.
- Not opened: LSSUT, L, NTV03, RSW (downloaded, not read), Mu, and the printed versions of the journal papers.
- Companion papers: [QL] (package) and [MC]: titles and cited statements correct.
- PDF: 27 pages, 30 references, first page and pdfauthor correct, the sentence in the acknowledgments correct, no undefined references, no line beyond the margin, no e-mail address, no forbidden names.
