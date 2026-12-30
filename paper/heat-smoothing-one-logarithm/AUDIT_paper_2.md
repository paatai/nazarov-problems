Curated by Paata Ivanisvili

# Paper audit 2: paper/heat-smoothing-one-logarithm (N213)

**Verdict: ACCEPT WITH FIXES.** All statements are true as printed, with the printed constants; no gap in a proof. The fixes concern credit and wording. The most important one is change 1: a part of Section 6 is in the preprint of Cortooms, and the paper does not say so.

- Text read: main.tex, md5 26d4e72d5eb3bd6fe191150226564202 (405 lines), and main.pdf, md5 2445d928b44bd4fcaaa3a6bfdc9e4dd5, 8 pages; commit 4a882a8ac.
- Report finished: 01:31 AM PT, December 30, 2026. The report of the other auditor was not opened.
- Method: every step was derived again by hand. A separate program tested 10,000 random cases (n <= 7): Lemma 3.1, Lemma 3.2, the differential inequality of Section 4, Lemma 5.1 and Theorem 1.1. No violation. These tests prove nothing.

## 1. Statements

| Statement | Result | What was computed again |
|---|---|---|
| Section 1.5, formulas (2.1)-(2.3) | VALID | commutation of the derivatives with Delta; factor 1/4 |
| Lemma 3.1 (four points) | VALID | expansion of R_jk; signs for j = k; sum over the four points; lambda = bc/(ad) |
| Lemma 3.2 (noise) | VALID | Taylor formula; u, sigma g, sigma^2 k; Cauchy-Schwarz |
| Theorem 1.2 (Section 4) | VALID | D^2 u; coefficients of alpha^2, alpha, 1 in F'' - 4 E Y^2; sign in the last step; integral of chi |
| Lemma 5.1 | VALID | limit r to infinity |
| Theorem 1.1 (a) | VALID | 1 - e^(-2) >= 6/7; factor 1/e; 4e(1 + log 4) = 25.95 < 27 |
| Theorem 1.1 (b) | VALID | log(e/s) <= log(ed); 1 - e^(-1/27) = 0.03636 >= 1/28 |
| Lemma 6.1 (two points) | VALID, credit missing (change 1) | (p-4)(3p-4) <= 0; the cases b = v, b = -v |
| Theorem 1.1 (c) | VALID, credit missing (change 1) | 8/3; 3/224 >= 1/75; p = 2 |
| Theorem 1.3 (i), Hilbert space | VALID | both sides affine in the cosine c; complex case |
| Theorem 1.3 (ii), Theorem 1.1 in Gauss space | VALID | generating function of the elementary symmetric polynomials; levels; limits |
| Theorem 1.3 (ii), Theorem 1.2 in Gauss space (new, not checked before) | VALID | conditional law depends on S only; uniform limit; convexity in the variable z; F is C^1 because q > 1 |
| Theorem 1.3, all f in L^p (new, not checked before) | VALID | the projections pi_k are bounded in L^p |
| Remarks 8.1, 8.2 | VALID | |

## 2. Necessary changes

**1 (minor, but the most important one: credit; Section 6, line 304, and Section 1.3, line 114).** Lemma 6.1 is formula (7) in Section 4 of [Cort26], with the same constants 4(p-1)/p^2 and 2 and with the same proof. The first estimate in the proof of Theorem 1.1(c), E phi(f)(f - P_s f) <= 2 E psi(f)(psi(f) - P_s psi(f)) <= 2s E psi(f) Delta psi(f), is his formula (8), and E psi(f) Delta psi(f) <= p^2/(4(p-1)) A is in his Section 5. The paper only says that the left inequality is well known.
OLD (line 304):
```latex
The left inequality in \eqref{eq:two} is well known and is often called the Stroock--Varopoulos inequality; the proof gives it with the constant $4(p-1)/p^2$ in place of $\frac34$, which is best possible because of the points $a$ near $b\ne0$.
```
NEW:
```latex
Both inequalities in \eqref{eq:two}, the left one with the constant $4(p-1)/p^2$ in place of $\frac34$, and their proofs are in \cite[Section~4, (7)]{Cort26}. The left inequality is well known and is often called the Stroock--Varopoulos inequality; the constant $4(p-1)/p^2$ is best possible because of the points $a$ near $b\ne0$. Also the two displayed estimates before \eqref{eq:short} in the following proof are those of \cite[Section~4, (8), and Section~5]{Cort26}; there they are combined with other bounds for $P_sf$.
```
OLD (line 114):
```latex
It tests $P_tf$ with powers of polynomials of low degree and uses random restrictions, hypercontractivity and an inequality for repeated random deletion of coordinates.
```
NEW:
```latex
It tests $P_tf$ with powers of polynomials of low degree and uses random restrictions, hypercontractivity and an inequality for repeated random deletion of coordinates. Only the passage from a bound for $\|P_sf\|_p$ at one small time $s$ to part~(c) of Theorem~\ref{thm:main} follows his argument; see Section~\ref{sec:c}.
```

**2 (minor, attribution; Section 1.1, line 54).** Mendel and Naor do not use this name: the word "smoothing" does not occur in the arXiv source of [MN14]. The name is that of Conjecture 1.1 in [HMO17].
OLD:
```latex
They call this heat smoothing; the first statement implies the second by integration in $t$.
```
NEW:
```latex
The name \emph{heat smoothing} for \eqref{eq:HS} is used in \cite[Conjecture~1.1]{HMO17}; the first statement implies the second by integration in $t$.
```

**3 (minor, literature; Section 1.2, line 105).** The paper cites [EI23] only for the approximation by cubes. But [EI23] contains the main known result on this question in Gauss space: for one variable the weak form holds with the full rate, for all 1 < p < infinity. Without this the sentence on "all dimensions" is misleading.
OLD:
```latex
Theorem~\ref{thm:ext} gives the Gaussian form of the conjecture with the additional factor $\log(ed)$ in all dimensions.
```
NEW:
```latex
Theorem~\ref{thm:ext} gives the Gaussian form of the conjecture with the additional factor $\log(ed)$ in all dimensions. For polynomials of one variable the second statement is known without this factor: Eskenazis and Ivanisvili proved $\|Nf\|_p\ge c_pd\,\|f\|_p$ for all $1<p<\infty$ and all $d$-tails $f$ on $\R$ \cite[Corollary~2]{EI23}, and with $c_p=1$ for analytic polynomials on $\C^m$ in all dimensions \cite[Theorem~3]{EI23}.
```

**4 (cosmetic; Section 3, line 143).** Lemma 6.1 also uses p <= 4, for the constant 3/4.
OLD:
```latex
It is the only place where $p\le4$ is used.
```
NEW:
```latex
It is the only place where $p\le4$ is essential; in Lemma~\ref{lem:two} this condition only gives the constant $\frac34$.
```

**5 (cosmetic; Section 1.3, line 108).** Poon's theorem is about the heat equation on R^m; the statement on the cube is not a case of it.
OLD:
```latex
This is the simplest case of the monotonicity of the parabolic frequency function of Poon \cite{Poon96}.
```
NEW:
```latex
In Gauss space this is, after a change of variables, the monotonicity of the parabolic frequency function of Poon \cite{Poon96} for the heat equation on $\R^m$.
```

**6 (cosmetic; Section 1.3, line 112).** For T_1 near 1 the condition does not bound the loss, since log(1/T_1) tends to 0.
OLD:
```latex
So the loss is bounded if $L\ge\log\frac1{T_1}$.
```
NEW:
```latex
So for $0<T_1\le1$ the loss is bounded if $L\ge\log\frac e{T_1}$.
```

## 3. Optional improvements

1. The constant 2 in (6.1) can be replaced by 9/8, and then 1/75 in Theorem 1.1(c) by 1/42. (This also makes (6.1) different from [Cort26, (7)].) Proof for b = -v, 0 <= v <= 1: the middle term minus $(1+v^{p/2})^2$ is $v+v^{p-1}-2v^{p/2}=v(1-v^{p/2-1})^2\le v(1-v)^2\le\frac18(1+v^2)^2\le\frac18(1+v^{p/2})^2$, because $p\le4$ and $(1+v^2)^2-8v(1-v)^2=(v^2-4v+1)^2$. For b = v the quotient is at most 1, and the vector case follows as before. Then (6.2) holds with 3/2 in place of 8/3, and (2/3)(1/28) = 1/42.
2. Section 7.1: for Theorem 1.1 the case of Hilbert space values follows at once from real functions. Apply the theorem to $\langle G,f\rangle$ with a Gaussian vector $G$ and take the mean over $G$, as in [Cort26, Section 5]. Then the vector form of (6.1) is not needed.
3. Section 1.1: "as a weaker statement": for each fixed p the two statements are equivalent, with other constants (companion paper "The heat smoothing conjecture on the Hamming cube: equivalent forms, ...", Theorem A and the remark after it). One sentence and the reference would help.
4. Section 1.2: in Gauss space the case d = 1 is known with the full rate: P. Cattiaux for p = 4 (in [MN14, Remark 5.5]).
5. Remove the comment lines with "PLACE" (28-31, 73, 118, 376) from main.tex when the text is final.

## 4. Comparison with the sheet N213, item (ix)

All statements of item (ix) agree with Theorems 1.1, 1.2, 1.3 (with c = 1/75). Its other sentences are correct. Three small changes of the sheet:

(a) "Main ideas" of (ix); credit as in change 1. OLD:
```latex
by a comparison of the quadratic forms $\E|f|^{p-2}f\,\Delta f$ and $\E h\Delta h$, $h=|f|^{p/2-1}f$.
```
NEW:
```latex
by a comparison of the quadratic forms $\E|f|^{p-2}f\,\Delta f$ and $\E h\Delta h$, $h=|f|^{p/2-1}f$, which is due to Cortooms \cite[Section~4, (7) and (8)]{Cort26}.
```
(b) "Credits"; the frequency function is the logarithmic derivative, not B. OLD:
```latex
The function $B$ in (ix) is a version, with a second time, of the parabolic frequency functions of Poon \cite{Poo96}
```
NEW:
```latex
The logarithmic derivative of $B$ along the lines in (ix) is a version, with a second time, of the parabolic frequency function of Poon \cite{Poo96}
```
(c) Reference EI2, year of the volume. OLD:
```latex
Israel J.\ Math.\ \textbf{253} (2022), 469--485
```
NEW:
```latex
Israel J.\ Math.\ \textbf{253} (2023), no.~1, 469--485
```

## 5. Sources and formal points

- Opened, and the use in the paper compared: Mendel-Naor (arXiv source; Lemma 5.4, Remark 5.5), Heilman-Mossel-Oleszkiewicz (arXiv source; Conjecture 1.1, Theorems 1.2, 1.3), Cortooms version 2 (PDF; Theorems 1, 5, Sections 4, 5), Heilman-Ivanisvili (arXiv source; Theorems 1.1, 1.2), Eskenazis-Ivanisvili EI23 (arXiv source; Section 1.1, Corollary 2, Theorem 3). All numbers and constants in the paper agree, except for changes 1-3.
- Only abstract and bibliographic data: Eskenazis-Ivanisvili EI20, Ivanisvili-Nazarov IN22, Poon 1996. For the content of Poon's theorem: Colding-Minicozzi, arXiv:2002.11015 (introduction).
- Not opened: Meyer 1984 (cited through Mendel-Naor).
- Companion paper [HSL4]: the constants there are between 0.81 d and 0.92 d; "close to d" is correct.
- Search on 30 December 2026: no better rate for p > 2 found.
- PDF: 8 pages, 10 references, first page and pdfauthor correct, the sentence in the acknowledgments correct, no undefined references, no line beyond the margin, no e-mail address, no forbidden names. The program code/check_formulas.py runs and gives the printed output.
