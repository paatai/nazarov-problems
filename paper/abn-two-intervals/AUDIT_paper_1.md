Curated by Paata Ivanisvili

# N131: paper audit 1 of "Two intervals of equal length against an arbitrary set in the uncertainty principle"

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 4. Cosmetic: 2. No theorem, constant or proof changes. **Theorem 1.2 (equality only for intervals), which had no reader before, is correct.**

- File read: `EX/integration/n131/paper/abn-two-intervals/main.tex`, md5 `8b5df6964de0cbac3d70254f1446f25d`; `main.pdf`, 9 pages. Equation numbers as in the PDF, line numbers as in main.tex.
- Audit: 29 December 2026, 22:53 PT to 23:33 PT. `n131_AUDIT_paper_2.md` was not opened. The project records were read only after my own derivation.
- All replacement texts were built together: no errors, no undefined references, no overfull boxes.
- *File name:* this file held until now the report of paper audit 1 on the other N131 paper (`paper/abn-constant`). That report is unchanged in the repository: `paper/abn-constant/AUDIT_paper_1_v2.md`, md5 `ead1b802d1e5fc1b08a5dbd3d77a33af`.

## 1. Statements

| Statement | Result | Remarks |
|---|---|---|
| Theorem 1.1 (three statements) | VALID | bounded and unbounded Sigma, subsets E_i, distance 0 included |
| Theorem 1.2 (equality) | VALID | first reading; Steps 1-3 below; issue 4 (dual statement) |
| Corollary 1.3 | VALID WITH FIX | constant 2 sqrt2 pi T^(1/2) e^(-pi T) recomputed; issues 4, 5 |
| Lemma 2.1 (a)-(c), (2.1)-(2.3) | VALID | signs at r_j, l_(j+1), mu_j; negative residues; N = 1 |
| Lemma 3.1 (a)-(d) | VALID | kernel identity, simplicity, psi(+-c) > 0, lambda = beta nu^2/c < 1, M in (0,c^2) |
| (4.1), Lemma 4.1 | VALID | branch of the logarithm from below gives +i pi |
| Lemma 4.2, (4.2) | VALID | Plemelj sign for the lower half-plane |
| Lemma 4.3, (4.3)-(4.5) | VALID | growth of b^sharp is compensated exactly |
| Proposition 5.1, (5.1)-(5.6) | VALID | (5.5) is used only after R'(0) > 0 is proved: no circle |
| Lemma 6.1, (6.1) | VALID | finitely many bad points (end points, poles) are harmless |
| Proposition 6.2, (6.2)-(6.5) | VALID | also checked numerically |
| Section 7, (7.1) | VALID | lambda = lambda_0(4c beta) is proved, not assumed |
| Lemma 8.1 | VALID | |

**Theorem 1.2, what was checked.** *Step 1:* exchange argument gives tau; tau > 0 because f^ has only countably many zeros; {|f^|^2 = tau} is finite; touching components are merged. *Step 2:* lambda = lambda_0 by (7.1), D(m) > 0 off a finite set, so f_1^ = theta(m) f_2^; by continuity this holds everywhere to the left of a pole mu of m; theta(y) -> -1 along cy in Z and to -(psi(0)-i psi(c))/(psi(0)+i psi(c)) along cy in 1/4+Z, and these differ because psi(c) > 0. *Step 3:* supports [0,c] and [-c,0] of g_+, g_-; Titchmarsh gives u_2 = u_1+c, v_2 = v_1+c; c' <= c-(x_2-x_1), v_1 <= u_2, so Theorem 1.1 applies with c' and forces c' = c, x_1 = x_2.

## 2. Issues of the paper, with replacement texts

**1. Minor. Section 1.2, line 89, and [BG], line 459: a wrong statement on the literature.** "for |E||Sigma| <= 1 [BG]" is not a theorem of the cited paper. Its title and content are those of version 2 (21 August 2026); Theorem 1.4 there assumes |interval| * diam(set) <= 1. Version 1 (2023) claimed the range |E||Sigma| <= 1. Version 2 says: "An earlier version of this manuscript used a geometric lemma asserting a pointwise estimate depending only on the total measure of a finite union of intervals. That lemma is false". The sentence was taken over from [AS], which appeared before version 2. *Old:* `It was known before for $\abs E\abs\Sigma\le0.8$ \cite{DS2} and for $\abs E\abs\Sigma\le1$ \cite{BG}.` *New:*

```latex
For an interval $E$ it was known before if $\abs E\abs\Sigma\le0.8$ \cite{DS2}, and if $\Sigma$ lies in an interval of length at most $1/\abs E$ \cite{BG}; the larger range $\abs E\abs\Sigma\le1$ in the first version of \cite{BG} was withdrawn in the second one.
```

*Line 459, old:* `preprint, arXiv:2307.04558 (2023).` *new:* `preprint, arXiv:2307.04558v2 (2026).`

**2. Minor. Section 1.2, line 91: credit.** If Sigma is an interval, the inequality for two intervals E is a special case of [AS, Theorem 1.1], also for x_1 < x_2, because one of the two sets is arbitrary there. *Old:* `\emph{Two intervals.} We found no statement like Theorem~\ref{t:main} for $x_1<x_2$ in the literature.` *New:*

```latex
\emph{Two intervals.} If $\Sigma$ is an interval, then the second statement of Theorem~\ref{t:main} is contained in \cite[Theorem~1.1]{AS} for all $x_1\le x_2$, because one of the two sets is arbitrary there. For $x_1<x_2$ and sets $\Sigma$ that are not intervals we found no statement like Theorem~\ref{t:main} in the literature.
```

**3. Minor. Section 1.4, line 106: an assertion without proof or reference.** "the true exponent is smaller than pi|E||Sigma|" is proved on the sheet N131 only (with Nazarov's Turan lemma). *Old:* `For two intervals of equal length $b$ that are far apart the true exponent is smaller than $\pi\abs E\abs\Sigma$; we do not study its dependence on the distance.` *New:*

```latex
For two intervals of equal length $b$ whose distance is large compared with $b$ the exponent $\pi\abs E\abs\Sigma=2\pi b\abs\Sigma$ can be lowered. This needs other tools; we do not prove it here, and we do not use it.
```

**4. Minor. Theorem 1.2, line 67, and its proof, line 449: the dual statement is missing.** Theorem 1.2 speaks about the first statement of Theorem 1.1 only, but the abstract ("Equality holds only if both sets are intervals") and the word "strict" in Corollary 1.3 also use the case in which Sigma is the union of two intervals. *Old:* `So the inequality is strict if $E$ is a union of two intervals of equal length at a positive distance.` *New:*

```latex
So the inequality in the second and in the third statement of Theorem~\textup{\ref{t:main}} is strict if the two intervals have a positive distance.
```

*Line 449, old:* `The last sentence of the theorem follows, since a union of two intervals at a positive distance is not an interval up to null sets.` *New:*

```latex
The last sentence of the theorem follows, since a union of two intervals at a positive distance is not an interval up to null sets; for the third statement of Theorem~\ref{t:main} we replace $(E,\Sigma)$ by $(\Sigma,-E)$, as in its proof.
```

**5. Cosmetic. Proof of Corollary 1.3, line 411.** "For two orthogonal projections P, Q with ||PQ|| = rho one has ||P+Q|| = 1+rho" is false for P = Q = 0. *Old:* `For two orthogonal projections $P,Q$ with $\norm{PQ}=\rho$ one has` *New:* `For two orthogonal projections $P,Q\ne0$ with $\norm{PQ}=\rho$ one has`

**6. Cosmetic. Lines 2-3.** The two comment lines "CHECKS" can be deleted: the blind reconstruction is finished and positive, and Theorem 1.2 now has a second reader. In STATUS.md the entries "still running" and "nobody yet" have to be changed.

## 3. Optional improvements

(a) *Shorter proof of (5.3).* The blind reconstruction (its Lemma 3) proves the key inequality by a maximum principle for one function instead of (5.5), (5.6), the function W and the Cauchy-Schwarz inequality. In the notation of the paper this replaces half a page by 12 lines; text in the appendix (built and tested numerically).

(b) *Related work.* K. Oganesyan (Anal. Math. 51 (2025), 1429-1454, Theorem 3) treats the indicator function of two intervals of any lengths against an interval. It is not contained in and does not contain Theorem 1.1, but a reader will look for it. After "... its value for one of the $n$ intervals." (line 91) add:

```latex
Oganesyan \cite[Theorem~3]{Og} proved, for an interval $\Sigma$ with centre $0$: among the indicator functions $f$ of unions of two disjoint intervals of given total length, $\int_\Sigma\abs{\hat f}^2$ is largest if the union is an interval.
```

and before `\bibitem{Sle}`:

```latex
\bibitem{Og} K.~Oganesyan, \emph{Quadratic spectral concentration of characteristic functions}, Anal.\ Math.\ \textbf{51} (2025), 1429--1454, doi:10.1007/s10476-025-00128-y; theorem number as in arXiv:2406.14921.
```

(c) *Page count.* With the fixes 1-6 the paper has 10 pages. With (a) as well it stays at 9 pages if `\enlargethispage{3\baselineskip}` (line 452) becomes `{4\baselineskip}`.

## 4. Sheet N131 (`problem.tex`, md5 `ec033a9c84c53f70b4ca9f19ee4b0fcc`)

New parts read line by line against the paper: header, theorem, five-step proof, remarks (a)-(c), "What remains open". The theorem and the proof agree with the paper; 0.134 and 2b pi/(a+b) are correct. The wrong range of [BG] does not occur on the sheet.

**Remarks on two general sets: all three are correct.**
- *(a)* 0 <= m_*(T')-m_*(T) <= T-T' (remove from Sigma a part of measure (T-T')/|E|, |F|^2 <= |E|); with an optimal pair the lower left Dini derivative of log m_*(T)+pi T is >= 0 everywhere, and the function is continuous, so it does not decrease; m_*(T) >= 1-T gives the limit 0 at T = 0. Correct as a conditional statement.
- *(b)* Along E_(t|E|), Sigma_(t|Sigma|) the derivative of log(1/delta) is pi|E||Sigma| t (R_1+R_2), and delta -> 1 as t -> 0: the implication is correct (see S2). R_1 = 1.0267354..., R_2 = 0.7222566..., 0.9799088... confirmed with 40 digits and own code.
- *(c)* (i) and (ii) are correct, with short proofs that I repeated; 3+2 log B < B for B = pi a b >= 7.

**S1. Minor, line 83 (as issue 2).** *Old:* `If $x_1<x_2$, we found the statement nowhere.` *New:*

```latex
If $\Sigma$ is an interval, the statement for two intervals of equal length is also contained in \cite[Theorem~1.1]{AS}, for all $x_1\le x_2$, since one of the two sets is arbitrary there. For $x_1<x_2$ and sets $\Sigma$ that are not intervals we found the statement nowhere.
```

**S2. Cosmetic, line 127.** The largest eigenvalue can be multiple; then d/dl need not exist. *Old:* `and $R_2$ the same with $E,\Sigma$ exchanged.` *New:* `and $R_2$ the same with $E,\Sigma$ exchanged (right derivatives; they exist also if the largest eigenvalue is multiple).` With right derivatives the implication holds in all cases: on the eigenspace the largest eigenvalue of a sum of two forms is at most the sum of the largest eigenvalues.

**S3. Status.** Delete the comment lines 28 and 79; line 123: `each was checked by one further reader only, not by the two audits` -> `each was checked by two further readers, not by the audits of the theorem`; line 141: `draft, paper audit pending` -> new status.

## 5. Sources and formal points

- **Opened:** [AS] v1 (Theorem 1.1; circle, two-sided variation, limit), [Zel] v1 (equality stated in (3), proof "not reproduced here"), [BG] v1 and v2, [DS1] (scan, pp. 920-922: Theorem 10, Conjecture 1, announcement of the range 0.8), Oganesyan (arXiv version); also Ramos, arXiv:2607.21590, cited by [Zel]: short-time Fourier transform only, no overlap. All descriptions in the paper are right except issues 1 and 2.
- **Bibliographic data** of [AB], [Boo], [DS1], [DS2], [Fuc], [Gar], [Let], [Sle], [SP], [Tit] agree with Crossref.
- **Not opened:** [N93] (Theorem 2.2 and section 2.2 agree with the project's notes on the source), and the texts of [AB], [Boo], [DS2], [Fuc], [Gar], [Let], [Sle], [SP], [Tit], which are quoted for classical facts only.
- **Novelty:** two searches of my own (29 December 2026) gave no statement of Theorem 1.1 for x_1 < x_2 and general Sigma. A search cannot exclude an overlooked paper.
- First page, pdfauthor and acknowledgment sentence as prescribed; no other product names, no e-mail addresses; all references are cited; `code/check_formulas.py` reproduces its stored output.
- *Outside this paper:* the wrong range of [BG] also stands in `targets/abn-constant/literature.md` (line 53) and in Section 8 of the blind reconstruction.

## 6. Own numerical tests (own programs; evidence, not proof)

- *Sections 3, 4* for (c, beta) = (0.7, 0.9), (0.2, 0.3): (4.1), Lemma 4.2(iii), 1_I - Phi = D theta, D(0) = 1-lambda, Lemma 3.1(c): errors at most 2e-13.
- *Identity (6.2)* with random smooth f_1, f_2: N = 1: 2e-11; N = 2, 3: 4e-8 to 3e-6 (truncation near the poles of m). min D on the grid = 1-lambda. For x_1 > x_2 it fails (7e-5, 6e-2), as it must.
- *Theorem 1.1:* maximization over Sigma (25 starts per case) for T = 2c|Sigma| = 1, 2 and gap/c = 0, 0.04, 0.2, 0.6, 2, 6: (1-norm^2)/(1-lambda_0) = 1.000 for gap 0 and between 1.05 and 5.9 otherwise (T = 2, gap/c = 6 was not finished).
- *Sheet, (b):* 23000 evaluations of R_1+R_2 with local improvement (at most 3 components, |E||Sigma| <= 6): maximum 1.94, at two intervals. The formulas for R_1, R_2 agree with finite differences for 2 and 3 components. (A first run with too few nodes showed "54"; this was a quadrature error.)
- *Sheet, (c):* delta(E_1) = 0.200000, delta(E_1 u E_2) = 0.0129021 for s = 1/2, eps = 0.2, N = 20 and 60; limit eps - sin(pi eps)/pi = 0.0129021.

## Appendix: text for the optional improvement (a)

1. Lines 289-292: replace `Since $S>0$ on $(0,\beta)$, it remains to show` and the display (5.3) by

```latex
Put $\delta=\lambda R-(1-\lambda)S$. Since $S>0$ on $(0,\beta)$, it remains to show
\begin{equation}\label{goal}
\delta\ge0\qquad\text{on }(0,\beta).
\end{equation}
```

2. Line 294: the title of Step 1 becomes `\emph{Step 1: the equation in $y$.}`
3. Replace everything from `We have $X=\frac12\Psi>0$ on $[0,\beta)$. Let $F=` (line 308) to `even with strict inequality.` (line 335) by

```latex
\emph{Step 2: $\delta'(0)>0$.} Let $Z=\lambda b_t-(1-\lambda)b$. By Step~1 $\mathcal QZ=-2\pi i(1-\lambda)c^2\psi(0)y$ in $\C_-$ and on $(-\beta,\beta)$, and by Lemma~\ref{l:b}(iii) $Z=-i\delta$ on $(-\beta,\beta)$. Hence
\begin{equation}\label{odedelta}
\mathcal Q\delta=2\pi(1-\lambda)c^2\psi(0)y\qquad\text{on }(-\beta,\beta).
\end{equation}
For $s\ge0$ let $Y(s)=Z(-is/2\pi)$, so $Y(s)=\lambda\int_c^\infty\psi(t)e^{-st}dt-(1-\lambda)\int_0^c\psi(t)e^{-st}dt$ for $s>0$. By Lemma~\ref{l:bt} $Y$ is smooth on $[0,\infty)$; it is real, $Y(0)=-i\delta(0)=0$, $Y'(0)=-\delta'(0)/2\pi$, and $Y(s)\to0$ as $s\to\infty$. The equation for $Z$ becomes
\begin{equation}\label{odeY}
\bigl((\omega^2+s^2)Y'\bigr)'=(c^2s^2+\omega^2M)Y+(1-\lambda)c^2\psi(0)s\qquad(s\ge0).
\end{equation}
If $Y$ had a positive value, it would have a positive maximum at some $s_0>0$; there the left side of \eqref{odeY} is $\le0$ and the right side is $>0$. So $Y\le0$ and $Y'(0)\le0$. If $Y'(0)=0$, then \eqref{odeY} and its derivative at $s=0$ give $Y''(0)=0$ and $\omega^2Y'''(0)=(1-\lambda)c^2\psi(0)>0$, so $Y>0$ for small $s>0$, which is impossible. Hence $Y'(0)<0$ and $\delta'(0)>0$.

\emph{Step 3: end of the proof.} We have $X=\frac12\Psi>0$ on $[0,\beta)$. Let $G=(\beta^2-y^2)(\delta'X-\delta X')$. By \eqref{odeXS} and \eqref{odedelta}, $G'=2\pi(1-\lambda)c^2\psi(0)yX\ge0$ on $[0,\beta)$, and $G(0)=\beta^2\delta'(0)X(0)>0$. So $(\delta/X)'=G/((\beta^2-y^2)X^2)>0$ on $[0,\beta)$, and $\delta(0)=0$ gives $\delta>0$ on $(0,\beta)$.
```
