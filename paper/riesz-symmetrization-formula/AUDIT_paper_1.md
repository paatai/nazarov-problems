Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Read: paper/riesz-symmetrization-formula/main.tex, md5 d0051a2b2f09796137b5931abc5628b3 (commit 5251227ed), and main.pdf, 3 pages. Auditor 1. Started 2026-12-30 11:04 PT, finished 2026-12-30 11:11 PT. The report of auditor 2 was not opened.

The formula and all three corollaries are true as printed, and the proofs are complete. Fatal 0, major 0, minor 1 (credits to Prat, and what follows from the formula), cosmetic 1 (one sentence of the abstract). I found no earlier exact formula. The note compiles with the new texts (3 pages, no number changes).

# Paper audit 1 of 2: "An exact symmetrization formula for Riesz kernels" (N041, N045, N050)

## 1. Statements

| statement | verdict | what I derived |
|---|---|---|
| factor 1/3 for the integral over triples; p_1 = c^2/2 | VALID | six permutations, each vertex twice; c = 2A/(product of the sides), A = twice the area |
| Theorem 1.1 | VALID | v^2 Laplace N = 2N, v^2 abs(grad N)^2 = N^2-4A^2, (2.1); (2.2) for gamma and gamma^2; decay v^(-s) at the ends; flux through the cuts O(V^(-s-1)); the three fluxes with outer normals; c_s = B((s+1)/2,(s+1)/2)/2, c_1 = 1/2 |
| Corollary 1.2(a), (c) | VALID | the constant 1/4; equality only for collinear points; sign for s > 1 |
| Corollary 1.2(b) | VALID | 4A^2 <= N^2 gives the factor 2; I_s: compact part, the case abs(x) < L/4 (abs(y) >= 3L/4, abs(ux-y) >= L/2), convergence for s < 1 only; constants depend on s only |
| Corollary 1.3 | VALID | Fubini for s < d; factors (s-1)/(6c_s), 2(s+1)/(3c_s); I_s <= C L^(-s-1) l^(1-s), integrable because s-1 < d and 2s < 2d; the three ends are the three choices of the origin |

**Numerically** (`n045S_AUDIT_paper_1_code/check_formula.py`, own quadrature): 240 random triples, d = 1 to 4, s = 0.15, 0.5, 0.9, 1, 1.3, 2, 2.7, 4, with short sides and collinear points: largest relative error 1.3e-14. Also the integral in 1.2(a), the bounds in 1.2(b), and the bound for I_s in the proof of 1.3. Evidence only.

## 2. Issues

**Issue 1 (minor, credits; Section 1 and abstract).** I opened Prat 2004. Lemma 4.2 there has explicit constants: (2-2^s) L^(-2s) <= p_s <= 2^(1+s) L^(-2s). Corollary 1.2(b) gives the same with constants that are not computed; so "the two-sided bounds of Prat follow" says too much. The change of sign for s > 1 is stated already in Prat's Section 4.2 ("For alpha > 1, the phenomenon of change of signs appears again"), before [MPV05], which says that one can easily check it. Farag's Theorem 2 is stronger than the text says: any constant coefficients, any number of points.

Old (1a):

```latex
For $0<s<1$ Prat \cite{Pra04} proved that $p_s$ is positive and comparable to $L^{-2s}$, where $L$ is the largest side. This is the basis of the results for $0<s<1$ in \cite{Pra04,MPV05}. For $s>1$ the sum changes its sign \cite{MPV05}, and for integers $s\ge2$ Farag \cite{Far99} showed that there are no non-negative analogues of Melnikov's formula.
```

New (1a):

```latex
For $0<s<1$ Prat \cite[Lemma~4.2]{Pra04} proved that $(2-2^s)L^{-2s}\le p_s\le2^{1+s}L^{-2s}$, where $L$ is the largest side. This is the basis of the results for $0<s<1$ in \cite{Pra04,MPV05}. For $s>1$ the sum changes its sign \cite[Section~4.2]{Pra04}, and for integers $s\ge2$ Farag \cite[Theorem~2]{Far99} showed that there are no non-negative analogues of Melnikov's formula, even if one admits other constant coefficients and more than three points.
```

Old (1b):

```latex
the known positivity and the two-sided bounds of Prat follow.
```

New (1b):

```latex
the known positivity and the two-sided bounds of Prat follow, the latter with other constants.
```

**Issue 2 (cosmetic; abstract).** For s < 1 the integrand is a sum of two positive functions, not a difference; for s = 1 there is one function; for collinear points the first one is zero.

Old (2):

```latex
The integrand is the difference of two explicit positive functions.
```

New (2):

```latex
The integrand is a combination of two explicit functions without negative values, with the coefficients $4(s+1)$ and $1-s$.
```

## 3. Is the formula known?

Ten searches and a look into later papers (between 11:05 and 11:12 PT, so less than the 20 minutes of the task): symmetrization of Riesz kernels with exact formula, hyperbolic plane, ideal triangle, Gaussian or star-triangle form, later papers of Prat, Tolsa, Mateu, Verdera, Eiderman, Nazarov and Volberg, cyclic sums over the sides of a triangle. Nothing of this kind was found. The later papers have two-sided bounds only: Mateu, Prat and Verdera on scalar kernels (arXiv:1004.2170), Chousionis and Prat (arXiv:1401.6863, Corollary 3.2), Prat and Tolsa (arXiv:1502.01483, Section 1). Prat writes in her introduction that positivity and homogeneity seem more relevant "than having exact expressions for the symmetrized quantity"; so she had no exact expression for 0 < s < 1. Related, but different: integrals over ideal hyperbolic simplices for one-loop integrals in physics (Nandan, Paulos, Spradlin, Volovich, arXiv:1301.2500); geodesic and area integrals of Epstein zeta functions. The careful wording of the note ("We give an exact formula for all s") claims no novelty beyond that; it can stay.

| source | opened | result |
|---|---|---|
| Prat 2004 | yes (repository of the University of Barcelona) | issue 1 |
| Mateu, Prat, Verdera 2005 | yes (arXiv math/0411441) | Lemma 2.1 repeats Prat's bounds; change of signs for 1 < s < n |
| Farag 1999 | theorem and definitions (text of the journal in a search result) | as quoted, for integers m >= 2 |
| Melnikov 1995; Melnikov and Verdera 1995 | no; formula as quoted in the three papers above | right |

## 4. Optional

**O1.** A symmetric form of N_w. It shows at once that the formula is symmetric and that N_w depends only on the sides; I checked it by hand and with a program. Insert after Theorem 1.1:

Old (O1):

```latex
\begin{corollary}\label{cor:signs}
```

New (O1):

```latex
The formula is symmetric in the three points. For $w\in\cD$ let $A=(u^2+v^2-u)/v$, $B=(1-u)/v$ and $C=u/v$. Then
\[
N_w=A|x|^2+B|y|^2+C|x-y|^2,\qquad A,B,C>0,\qquad AB+BC+CA=1,
\]
and $w\mapsto(A,B,C)$ is a bijection of $\cD$ onto the set of all such triples; the inverse map is $v=\frac1{B+C}$, $u=\frac C{B+C}$. So $N_w$ depends only on the sides of the triangle.

\begin{corollary}\label{cor:signs}
```

**O2.** Sheet N041 (md5 4d168d48) has the formula correctly. In "Novelty and credit" the symmetrization for 0 < s < 1 is credited to [MPV05] only; it is Prat's (2004), who is not in the references of that sheet. The sheet N045 credits her.

## 5. Formal points

Three runs, 3 pages, same text as main.pdf, no undefined references, no overfull boxes, all entries cited. First line, author line, pdfauthor and acknowledgment in order; no other names of products, no e-mail address. No date or version in the paper (STATUS.md has them).

## Log
- 11:04 PT: STATUS.md read; note opened.
- 11:06 PT: note read line by line; formula, symmetry (2.2), convergence, fluxes, c_s and all three corollaries derived by hand: correct. One sentence of the abstract ("difference of two explicit positive functions") is wrong for s < 1.
- 11:08 PT: program: Theorem 1.1 on 240 random triples (d = 1..4, eight values of s, short sides, collinear points): relative error 1.3e-14; Corollary 1.2 and the bound in the proof of Corollary 1.3 confirmed. [MPV05] opened (arXiv): Lemma 2.1 = the bounds of Prat, 2-2^s and 2^(1+s); "change of signs ... for 1 < alpha < n" stated there. Searches 1-4 done.
- 11:08 PT: [Pra04] opened (repository of the University of Barcelona): Lemma 4.2 has the bounds (2-2^s)L^(-2s) and 2^(1+s)L^(-2s); Section 4.2 says already that for s > 1 "the phenomenon of change of signs appears again", so this credit belongs to Prat, too. Farag, Theorem 2 (publisher text in a search result): integers m >= 2, sums over permutations with constant coefficients: as quoted. Seven searches: no exact formula of this kind found. Symmetric form found: N_w = A|x|^2+B|y|^2+C|x-y|^2 with AB+BC+CA = 1.
- 11:10 PT: replacement texts compiled; report final.
- 11:11 PT: later papers (Prat-Tolsa, Chousionis-Prat, scalar kernels) have bounds only; Section 3 completed.
