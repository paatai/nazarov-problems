Curated by Paata Ivanisvili

# N134 — hostile audit no. 2 of the paper `semi-one-sided-sharp` and of the new sheet

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 2 (both concern claims about the literature or about what is new; no theorem and no proof is affected), minor 6, cosmetic 3.
main.tex read: md5 `1c8a8db3cb182b5216c5d73ffab73f48`; main.pdf md5 `30ae1bc3407d2ddc62c7040f78f17630`; sheet problem.tex md5 `cf9af5a596db0f4473c27eb3ad9c71c2`.
Started 29 December 2026, 17:56 PT; finished 29 December 2026, 18:27 PT. I did not read the report of the other auditor.

**Answer to the question.** Theorem C answers the question of Nazarov as he asks it: yes. Compared point by point: lower limit over pairs a, b -> infinity (existence of sequences a_k, b_k -> infinity, both needed in the proof: b_k to absorb |xi_0|, a_k for the Lebesgue points); Phi on the whole line, Psi on the left half-line; f^(xi) = int f e^{-2 pi i xi x} dx. The sign convention does not matter (replace f(x) by f(-x)), another normalization changes C only by an absolute factor. The constant is absolute.

## 1. Statements

| Statement | Verdict | What was checked |
|---|---|---|
| Lemma 6.1 | VALID | f* <= Phi; the sets E, also f*(a) = 0; equimeasurability |
| Lemma 6.2 | VALID | both maps bounded on L^2(R); tested numerically (error 7e-13) |
| Prop. 6.3 | VALID | three expectations, failure probability <= 3/4, sigma, X/sigma, constant 4(C_A a)^{1/2}, exponent 8 C_A^2 |
| Theorem C | VALID | C/4 > 8 C_A^2; Sigma_j' for both signs of xi_0; Lebesgue points |
| Cor. C.1 | VALID | 2 B^{1/p}B'^{1/p'} > C > 32 C_A^2 |
| Cor. B | VALID | constant 1/e + beta log(1/rho) |
| Prop. 5.1, Cor. D | VALID | f^(0) = -1, no other negative frequency, weak limits; confirmed numerically |
| Prop. 5.2 | VALID WITH FIX | identity confirmed from the covariances with complex non-symmetric weights; wording (M2, m2) |
| Cor. E, Remark 5.3 | VALID | tau_l > 0; c(1 - C_A beta) = C_A; the infinite convolution |
| Lemma 3.1, 3.2, constants (3.1), (3.2) | VALID | interval arithmetic; C_A = 1.728e16 |
| Prop. 4.1, Lemma 4.2, Theorem A (main proof) | VALID | every line derived again, see 2 |
| Remark 4.3 | VALID WITH FIX | only linear bounds are excluded (m4) |
| Remarks 4.4, 4.5 | VALID | in 4.4 the constant C = 1.15 works |
| Lemmas A.1-A.4, Prop. A.5, Lemmas A.7-A.10, Theorem A (appendix) | VALID | every line and constant; C_A' = 7.991e11; random tests of A.4, A.7, A.8 without violation |
| Section 7 | VALID WITH FIX | n >= 1 is missing (m3) |
| Sections 1.1, 1.2 | VALID WITH FIX | M2, m2 |
| Section 1.3 | WITH FIXES | M1, M2, m1, m6 |
| Section 1.4 | VALID WITH FIX | compared with the texts of SOS (Theorems A-I, Cor. H.1, Prop. 8.1(c)), EXT, SOU (Cor. 4), OSM; only n >= 1 (m3) |
| Section 2 | VALID WITH FIX | m5 |
| Sheet | VALID WITH FIX | S1, S2 |

## 2. The points that decide the validity (own derivation)

1. *Lemma 4.2.* The set E, the numbers A_0, alpha, y_0 do not depend on x_0, so Turan's lemma applies to one polynomial in x_0/N with integer frequencies and one set E. The quotient of the Poisson kernels is at most max(3, 83 Y/y_0) with Y/y_0 = 1024 q. On the four sides: bottom A_0 (bound for g), top and sides A_0 + D (bound for F, omega >= 1/2). alpha = 2D/Y = 1/(4q), kappa_i > 2 alpha, alpha(Y - y_0) >= D. Last inequality: D_0 <= 50 m + (2/5) D_0, so D_0 <= 84 m < 256 m.
2. *Prop. 4.1.* 0 <= theta <= D_0 <= D <= theta' <= 8 D_0 from the choice of j. Case 2: 3/4 + 3/4 - 1 = 1/2 of the circle, gain c_1 D_0/4, losses m + c_1 D_0/8, t <= 9 D_0, c_1/8 = 9 c_2. Case 0 contains D_0 = 0.
3. *Induction.* The coefficients of e^{-t} f_1 at -k are e^{-t} rho^{-k} c_k with rho <= 1; the removed ones are at most e^t, and c_2 t <= int log^+|f| + 2m. F = 0 and coefficients c_k = 0 with k in K are harmless.
4. *Appendix.* The chain (A.13) gives exactly (29/4) B l for every r because gamma - 1 = 1/29. In Case 2 of Lemma A.10 the factor 2^{eps_2} comes from kappa_{j+1} y' <= kappa_j y*/2 and 2S <= kappa_j y*.
5. *Search for counterexamples to Theorem A:* largest quotient log|f^(0)|/(n + int log^+|f|) found is 1.19; no growth with the number of scales.

## 3. Major issues (claims, not proofs)

**M1 (major, literature; Section 1.3, "Results on the circle", main.tex line 173; also the sheet, S1).** The paper says "We did not find an inequality like Theorem A in the literature". There is one. If f has only finitely many frequencies, N+1 in all, then |c_n| <= binom(N,n) exp(int log|f|), wherever the frequencies lie: E. Dobrowolski, C. Smyth, Int. J. Number Theory 13 (2017), Theorem 1 (height at most 2^{k-2} times the Mahler measure for k monomials), and S. Akhtari, J. D. Vaaler, Int. J. Number Theory 15 (2019), Corollary 1.1 (binomial coefficients); for the frequencies 0, ..., N it is Mahler's inequality. I read both statements (arXiv:1606.04376, arXiv:1810.12413) and tested the second one. Theorem A is not contained in it, because the number of the nonnegative frequencies is not bounded in Theorem A; but the reader must see the comparison. Replace the first two sentences of the paragraph ("We did not find ... decrease fast.") by:

```latex
If $f$ has only finitely many frequencies, $N+1$ in all, then $|\hat f(j)|\le2^N\exp\int_\T\log|f|$ for all $j$, wherever the frequencies lie. This is an inequality of Dobrowolski and Smyth \cite[Theorem~1]{DS}; Akhtari and Vaaler \cite[Corollary~1.1]{AV} proved it with binomial coefficients in place of $2^N$, and for the frequencies $0,1,\dots,N$ it is due to Mahler. In Theorem~A only the negative frequencies are counted. Then $\log^+|f|$ cannot be replaced by $\log|f|$: the function $f=z^{-1}e^{-tz}$, $t>0$, has one negative frequency, $\int_\T\log|f|=0$ and $\hat f(0)=-t$. For functions with few negative frequencies in arbitrary positions and infinitely many positive ones we found only \eqref{eq:lemma25} and the special cases in \cite{SOS,EXT}. There are also theorems on functions whose negative coefficients decrease fast.
```

New items of the bibliography:

```latex
\bibitem[AV]{AV}
S.~Akhtari and J.~D.~Vaaler, \emph{Lower bounds for Mahler measure that depend on the number of monomials}, Int. J. Number Theory \textbf{15} (2019), no.~7, 1425--1436, \href{https://doi.org/10.1142/S1793042119500805}{doi:10.1142/S1793042119500805}; \href{https://arxiv.org/abs/1810.12413}{arXiv:1810.12413}.

\bibitem[DS]{DS}
E.~Dobrowolski and C.~Smyth, \emph{Mahler measures of polynomials that are sums of a bounded number of monomials}, Int. J. Number Theory \textbf{13} (2017), no.~6, 1603--1610, \href{https://doi.org/10.1142/S1793042117500907}{doi:10.1142/S1793042117500907}; \href{https://arxiv.org/abs/1606.04376}{arXiv:1606.04376}.
```

**M2 (major, claim without content; lines 152, 177, 534).** The propositions are correct, but the consequence that the text draws from them is trivial. If one predicts X_0 by 0, one gets sigma_K <= (int w)^{1/2} for every K. So "n missing observations increase the error at most by a factor that depends on n and on w, but not on the times" holds for trivial reasons, even with a factor that does not depend on n, and "We have not found bounds that are uniform in the times of the missing observations" cannot stay. What is new is that the bound of Proposition 5.2 contains, besides sigma and n, only int lambda^+. Example: for w = e^{2M/l - 2M} on an arc of measure l and w = e^{-2M} elsewhere, half the integral of lambda^+ is less than M, but log (int w)^{1/2} is about M/l. Also: the formula for the *variance* sigma_K^2 is due to Pourahmadi (1994), see the introduction and Remark 3.1(a) of [Bo]; and P. Bondon, J. Time Ser. Anal. 26 (2005), 519-525, announces "simple bounds for the prediction error variance" in the abstract. I could not open its full text; the integrator should.

Fix of M2 (it contains m2 as well). Line 152, the whole paragraph:

```latex
If a stationary sequence has a spectral density $w$ with $\int_\T\log w=0$, then the least root mean square error of the linear prediction of one term from the past is $1$. Suppose that the observations at the times $-k$, $k\in K$, are missing. Then this error is the number $\cost_\mu(K)$ if $w=e^{2\varphi-2\mu(\T)}$ and $\mu$ has the density $\varphi$. It is at most $(\int_\T w)^{1/2}$ for every $K$, because one can predict $0$; this trivial bound is very large if $w$ has high peaks. Corollary~D gives a bound that contains only the number of the missing observations and $\int_\T\varphi$. The precise statement, for all $w$ with $\log w\in L^1(\T)$, is Proposition~\ref{prop:prediction}.
```

Line 177, the whole paragraph:

```latex
\emph{Prediction theory.} There is an explicit formula for the prediction error in the case of finitely many missing observations \cite[Theorem~3.1]{Bo}; for the variance of the error it is due to Pourahmadi, see \cite[Remark~3.1(a)]{Bo}. It was known that the error is positive if and only if the logarithm of the spectral density is integrable (Cheng, Miamee and Pourahmadi, see \cite[Section~1]{PIK}). Simple bounds for the variance are given in \cite{Bo2}. We have not found a bound which, like the one in Proposition~\ref{prop:prediction}, contains only the number of the missing observations and a logarithmic integral of the density.
```

Line 525: replace "the least mean square error of the prediction of $X_0$" by

```latex
the least root mean square error of the prediction of $X_0$
```

and "let $\sigma_K$ be the error of the prediction" by "let $\sigma_K$ be the least root mean square error of the prediction". Line 534, both sentences:

```latex
The times of the missing observations do not enter. This alone is not surprising, because $\sigma_K\le(\int_\T w)^{1/2}$ for every $K$. The point is that the bound contains only $\sigma$, $\#K$ and the integral of $\lambda^+=\bigl(\log(w/\sigma^2)\bigr)^+$. So it is the same for all densities with the same $\sigma$ and the same $\int_\T\lambda^+$, however high their peaks are.
```

New item of the bibliography:

```latex
\bibitem[Bo2]{Bo2}
P.~Bondon, \emph{Influence of missing values on the prediction of a stationary time series}, J. Time Ser. Anal. \textbf{26} (2005), no.~4, 519--525, \href{https://doi.org/10.1111/j.1467-9892.2005.00433.x}{doi:10.1111/j.1467-9892.2005.00433.x}.
```

## 4. Minor issues

**m1 (wrong credit; line 173).** "Shamoyan [Sh] proved the following: ... O(e^{-delta sqrt q}) ..." In the introduction of [Sh] this theorem is quoted from his reference [1], which is H. S. Shapiro, 1966 (reference list on the page of the journal; also A. Bourhim, O. El-Fallah, K. Kellay, Indiana Univ. Math. J. 53 (2004), p. 348: "Shapiro proved ... Shamoyan extended this result"). Shamoyan found the exact condition for regular sequences. Replace the sentence by:

```latex
H.~S.~Shapiro \cite{HSS} proved the following (we quote it from the introduction of \cite{Sh}): if $f$ is analytic and of bounded characteristic in $\D$ with boundary values in $L^1(\T)$, and if $\hat f(-q)=O(e^{-\delta\sqrt q})$ for some $\delta>0$, then $\hat f(-q)=0$ for all $q\ge1$. Shamoyan \cite{Sh} found the exact condition on the rate of decrease for regular sequences.
```

```latex
\bibitem[HSS]{HSS}
H.~S.~Shapiro, \emph{Weighted polynomial approximation and boundary behavior of analytic functions}, in: Contemporary Problems in Theory Anal. Functions (Internat. Conf., Erevan, 1965), Izdat. ``Nauka'', Moscow, 1966, 326--335.
```

**m2 (terminology; lines 152, 525).** sigma = exp((1/2) int log w), sigma_K and cost are roots of mean square errors (norms), not mean square errors. Text: see the fix of M2.

**m3 (n >= 1 is missing; lines 182 and 665).** For n = 0 the inequality |h^(N)| <= C^n rho^theta is false (h = 1, N = 0, rho^2 = |F| < 1), so the open question of Section 7 has the trivial answer "no" as it is printed. The paper [SOS] says this explicitly. Line 182: replace "is the inequality $|\hat h(N)|\le C^n\rho^{\vartheta}$ in the situation of Corollary~B for all sets $F$ with $|F|\ge\frac12$" by

```latex
is the inequality $|\hat h(N)|\le C^n\rho^{\vartheta}$ in the situation of Corollary~B for all $n\ge1$ and all sets $F$ with $|F|\ge\frac12$
```

Line 665: replace "for all sets $F$ with $|F|\ge\frac12$?" by

```latex
for all $n\ge1$ and all sets $F$ with $|F|\ge\frac12$? (For $n=0$ the function $h=1$ is a counterexample.)
```

**m4 (Remark 4.3, line 468).** The argument excludes only bounds that are linear in the integral, because it needs that the integral is large (n -> infinity for fixed phi). Replace "there is no bound that contains only $1+\int_\T\log^+|f|$" by

```latex
there is no bound of the form $\log|\hat f(0)|\le C\bigl(1+\int_\T\log^+|f|\bigr)$ with an absolute constant $C$
```

**m5 (Section 2.3, line 216).** "By Harnack's inequality v is small in a large rectangle around the segment x = x_0, 0 < y <= Y" is false near y = 0; there v can be very large. The proof uses only y >= y_0/2. Replace the sentence by

```latex
By Harnack's inequality $v$ is small in a large rectangle around the segment $x=x_0$, $y_0\le y\le Y$, where $y_0$ is a small multiple of $D_0$.
```

**m6 (Section 1.3, line 169).** "no analogue of (1.2) is known" for two half-lines: an inequality like (1.2) for fixed a and b is false already in the situation of Theorem 2.4 (outer functions, [SOS], after Problem Q). What is unknown is an analogue of Theorem C. Replace "no analogue of \eqref{eq:twosided} is known" by

```latex
no uniqueness theorem with a condition on the rate of decrease is known
```

## 5. Cosmetic

**c1 (line 327).** "all coefficients $c_k$ with $k>N$ are at most $e^\theta$": add "in absolute value".
**c2 (line 165).** "for sets of measure close to 1 this factor is close to 1 [Na2]": that theorem is for the norms of L^q, 0 <= q <= 2 (abstract). Replace by "in the norm of $L^q(\T)$, $0\le q\le2$, this factor is close to $1$ for sets of measure close to $1$ \cite{Na2}".
**c3 (abstract).** In view of M2 replace "It also gives a bound for the error of the linear prediction of a stationary sequence when finitely many observations are missing" by "It also gives a bound, in terms of the number of the missing observations and of a logarithmic integral of the spectral density, for the error of the linear prediction of a stationary sequence".

## 6. The sheet

Read completely in its new parts, compared with the old version by diff. The statements agree with the paper, the outline of the proof is correct, and the new notes in items (4), (8), (9), (11), (13) are correct (for (11)(b) I derived the bound for the mean value of U_K from (a) and (ii)). Two changes:

**S1 (minor, as M1).** "Novelty and credit": after "(searches up to 29 December 2026)." add

```latex
For functions with $N+1$ frequencies in all, wherever they lie, $|c_n|\le\binom Nn\exp\int_{\mathbb T}\log|f|$ is due to Dobrowolski and Smyth \cite{DSm} (with a slightly larger constant) and to Akhtari and Vaaler \cite{AkV}; in Theorem~A only the negative frequencies are counted.
```

with `\bibitem{DSm}` and `\bibitem{AkV}` (data in M1).
**S2 (cosmetic).** "End of the proof", case D_0 <= C'm: (A.1) also needs c_2 t <= m, that is c_1 C' <= 9. After "on $\mathbb T$" add "(in the first case we also need $c_2t\le m$; for this we take $c_1\le9/C'$)".

## 7. Quoted results and sources

*Not opened: Nazarov's paper itself.* The web archive refuses this machine (HTTP 429 on all six requests), the author's page asks for a bot check, and Math-Net.Ru drops the connection; I did not try to get around these blocks. I compared the quotation of Theorem 2.4 and of the remark on the constant 97, the definition of the majorants, Corollary 2.3 (130, 66, 33), Lemma 2.5 and the remark on 1/p + 1/q < 1 with the transcriptions of the project (`catalog/papers/P005.md`, `targets/semi-one-sided/NOTE.md`, with line numbers of the author's file): they agree word for word, except that the formula is displayed. Not confirmed by me: that Nazarov *calls* Lemma 2.5 "the Turan lemma for H^2(D)" (line 85), and the constant 130 in Theorem 2.2. The statement of Lemma 2.5 with "G(h) <= G <= 1" is correct also for G > G(h) (I checked the monotonicity).

*Opened, statement agrees with the use in the paper:* Jaming, Section 3 (constant 14/|E|, exponent m-1), and Marx's summary of Theorem 1.4 of [Na1] (sum of the |c_k|, constant 16e/pi < 14); Kulikov-Nazarov-Sodin (introduction); Malman (Theorem A; accepted by Amer. J. Math.); Kozma-Olevskii (end of Section 4); Olevskii-Ulanovskii (introduction, Section 6); Pourahmadi-Inoue-Kasahara (preprint, Section 1); Bondon 2002 (introduction, Theorem 3.1, Remark 3.1); Beauzamy 1992 (Lemma 3.2) and 1995; Shamoyan (first pages); Dobrowolski-Smyth; Akhtari-Vaaler; the four companion papers. (Bondon 2002, Shamoyan and Beauzamy were read as text extracted by a web search service, not as typeset pages.)
*Only abstracts, reviews or quotations:* Nazarov 2000, Volberg-Joricke, Bondon 2005, H. S. Shapiro 1966.
*Not opened:* Aleksandrov, Amrein-Berthier, Benedicks, Beauzamy-Enflo, Demange, Douglas-Shapiro-Shields, Joricke, Morgan, Volberg 1982. All DOIs of the bibliography agree with Crossref.

## 8. Formal points

First page, pdfauthor, acknowledgments sentence: correct. No names of companies or products elsewhere, no e-mail addresses. Three runs of pdflatex: no warnings, no undefined references, 23 pages, 27 references as in STATUS.md. The sheet builds with one underfull box (lines 749-750). I applied all LaTeX fixes of Sections 3-5 to a copy of main.tex: three runs without warnings, 23 pages.

## 9. Optional improvements

1. After Theorem C: say that for fixed a and b an inequality like (1.2) does not hold in the semi-one-sided case ([SOS], after Problem Q).
2. State Theorem A once in the form in which it is always used: |f^(-k)| <= s exp(C_A(n + int log^+(|f|/s))) for all s > 0.
3. Kozma and Olevskii report that their question "was considered by F. Nazarov in the early 90s in an unpublished work"; in this paper that is worth half a sentence.
4. Prediction theory: for infinitely many missing observations one can cite [OU], which is already in the bibliography.
5. Section 7: (7.1) is known for K = {1, ..., n}, for K = {2} and for all point masses ([EXT], Theorem 2 and the note in version 1.1).
6. Section 6.1: for the decreasing rearrangements there is equality in Lemma 6.1, so the two statements of Theorem C are equivalent.
7. The companion papers are cited by paths "in the same repository"; give the address of the repository once.

## 10. Files

`n134_code_audit2/`: `constants.py` (interval arithmetic for all numerical facts), `prediction.py` (Propositions 5.1, 5.2 from the covariances), `cuts_and_typical.py` (Lemmas A.4, A.7, A.8, 6.2), `lemma42_steps.py` (Steps 1, 3, 4 of Lemma 4.2 with small parameters), `explore_A.py` (search for large quotients in Theorem A), `mahler.py` (inequality in M1), `trivial_bound.py` (example in M2). They are evidence only.
