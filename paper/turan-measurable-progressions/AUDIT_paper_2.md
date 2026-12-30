Curated by Paata Ivanisvili

# N129, paper audit no. 2: `paper/turan-measurable-progressions`

**Verdict: ACCEPT WITH FIXES.** All theorems and all proofs are correct as printed; I found no gap. One major issue concerns the literature: an important reference is missing, and one sentence on it is wrong (M1). Two sentences of the introduction say more than is true (m1, m2). The rest is cosmetic.

Text read: `main.tex`, md5 43e3da86c8f1ebd6ee07ebca3364da80 (569 lines, 12 pages; the same file is in the repository at commit d82074ea1), and the sheet, md5 4baeae9570c17ea0d6da45152a4bb147. Started 29 December 2026, 22:05 PT; finished 22:32 PT. I did not open the report of the other auditor. I took no part in the work on N129 before.

## 1. Statements

| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1.1 (progressions, ½·4^N, strict, best for every N) | VALID | all cases, also \|I\| > 2π/h and N = 1 |
| Theorem 1.2(a) (products, arbitrary steps, constant 4) | VALID | short proof of Section 6 recomputed completely |
| Theorem 1.2(b) (steps ≤ 2π/\|I\|, factor ½, strict) | VALID | |
| Theorem 1.3(a) (logarithmic form) | VALID | |
| Theorem 1.3(b) (polynomials; the example for every δ) | VALID | 0 < r(δ) ≤ 0.75 δ² recomputed; numerically r(δ) ≈ 0.09 δ² |
| Proposition 1.4 (geometric mean, 2e best) | VALID | |
| Lemma 2.1, Lemma 2.2 | VALID | wording: c2 |
| Lemma 3.1, Lemma 3.2 with (3.4), (3.5), (3.6) | VALID | wording: c1 |
| Remark 4.1 (long intervals, 2√2) | VALID | the quoted theorem was compared with the source |
| Section 5.1, Section 5.2 | VALID | |
| Lemma 6.1(a), (b) | VALID | |
| Lemma 6.2 and (6.3)–(6.9) | VALID | constants: 16/(πe) = 1.8736, (log 4)² = 1.9218, G(½) = 0.0271, G′(½) = −0.3817 |
| Remark 7.1 | VALID | |
| Proposition 9.1 | VALID | (9.1) for \|I\| a multiple of the period: valid, too |
| Section 1.1, second paragraph | VALID WITH FIX | m1, m2 |
| Section 1.3, "One period" | VALID WITH FIX | M1 |
| Sheet (new items) | VALID WITH FIX | M1 applies there, too |

## 2. Major issue

**M1 (major; literature). Section 1.3, "One period", line 120 of `main.tex`; the same gap on the sheet.**
The text says: "We did not find in the literature an inequality with an explicit good constant for intervals I that are shorter or longer than the period." There is one for intervals of half the period: M. I. Ganzburg, *Polynomial inequalities on measurable sets and their applications*, Constr. Approx. 17 (2001), no. 2, 275–306. STATUS.md lists this paper as "not opened, possibly relevant". I opened it (publisher's PDF). Theorem 3.4, p. 283: for measurable E ⊂ [a, a+π], |E| = λ > 0, and real trigonometric polynomials Q of degree n,

  |Q(a)| ≤ T_{2n}(cot(λ/4)) ‖Q‖_{C(E)},

with equality exactly for E = [a+π−λ, a+π] and Q(x) = A·T_n(−[cos(x−a+λ/2)+cos²(λ/4)]/sin²(λ/4)). I checked the extremal polynomial numerically for n = 1, 2, 3.
*What this means for the paper.* Theorem 1.1 is not contained in it: it concerns only the value at an end point, and only intervals of half the period (for shorter I the bound does not use |I|). But it is the closest earlier result on short intervals, with a sharp constant. It gives 8/π = 2.55 in place of 4 in this case. The paper must quote it. Ganzburg also states the conjecture on the circle there (Conjecture 3.1), and [TY] say so.

*Replacement 1* (line 120): instead of `for trigonometric polynomials this had been conjectured by Erd\'elyi, see \cite{TY}.` write
```latex
for trigonometric polynomials this had been conjectured by Erd\'elyi and, in \cite[Conjecture~3.1]{Ga1}, by Ganzburg, see \cite{TY}.
```
*Replacement 2* (line 120): instead of the three sentences from `We did not find in the literature` to `and so do the results on products.` write
```latex
For intervals that are shorter than the period we know one sharp result. Let $N$ be even, let $|I|=\pi/h$, and let $t_0$ be an end point of $I$. Then
\[
|p(t_0)|\le T_N\Bigl(\cot\frac{h|E|}4\Bigr)\sup_E|p|\le\frac12\Bigl(\frac{8\,|I|}{\pi\,|E|}\Bigr)^N\sup_E|p|
\]
for all measurable sets $E\subset I$ with $|E|>0$. This is a theorem of Ganzburg \cite[Theorem~3.4]{Ga1} for real trigonometric polynomials; if the coefficients are complex, one applies it to the real part of $\gamma e^{-i(a+Nh/2)t}p(t)$ with a suitable constant $\gamma$, $|\gamma|=1$. It concerns only the value at an end point and intervals of half the period. If $h|I|\to0$, then the inequality of Remez and the substitution $x=\tan\frac{ht}2$ (with the origin in the middle of $I$) give \eqref{eq:main} with $4+o(1)$ in place of $4$. We did not find in the literature an inequality with an explicit good constant for the supremum over all intervals $I$ that are shorter or longer than the period. For long intervals such an inequality follows from the results on the circle, see Remark~\ref{rem:long}. Inequality \eqref{eq:main} for all intervals that are shorter than the period, with the best constant, seems to be new, and so do the results on products.
```
*Replacement 3* (bibliography; change the label of the paper of 2012 to `\bibitem[Ga2]{Ga}`, and insert before it):
```latex
\bibitem[Ga1]{Ga1}
M.~I.~Ganzburg, \emph{Polynomial inequalities on measurable sets and their applications}, Constr. Approx. \textbf{17} (2001), no.~2, 275--306.
```
*Replacement 4* (sheet N129, line 72, end of the item "Measurable sets", after `So if $I$ is one period, the constant is $4/\pi$ for these frequencies.`) add
```latex
For half a period Ganzburg \cite[Theorem~3.4]{Gan1} proved a sharp inequality for the value at an end point: $|Q(a)|\le T_{2n}(\cot\frac{|E|}4)\sup_E|Q|$ for measurable sets $E\subset[a,a+\pi]$, $|E|>0$, and real trigonometric polynomials $Q$ of degree $n$.
```
*Replacement 5* (sheet, line 119): instead of `For intervals of other lengths we found no statement of this kind (searches of 29 December 2026).` write
```latex
For half a period and the value at an end point there is a sharp inequality of Ganzburg \cite[Theorem~3.4]{Gan1}. For the supremum over intervals of other lengths than the period we found no statement of this kind (searches of 29 December 2026).
```
*Replacement 6* (sheet, bibliography, before `\bibitem{Gan}`):
```latex
\bibitem{Gan1} M.~I.~Ganzburg, \emph{Polynomial inequalities on measurable sets and their applications}, Constr.\ Approx.\ \textbf{17} (2001), no.~2, 275--306, DOI 10.1007/s003650010020.
```
*Catalogue texts* (INTEGRATION.md): in `our_status`, after "new as far as we can tell for intervals I whose length is not the period", add "; for the value at an end point of an interval of half the period a sharp inequality is in Ganzburg 2001". In the openness line add "M. I. Ganzburg 2001 (half a period, value at an end point)" to the literature.

## 3. Minor issues

**m1. Section 1.1, line 49: "For intervals E they are the extremal case."** (they = algebraic polynomials) As printed this is false for (1.1): by [L1, Proposition H], which the paper itself quotes in Section 9, for every n ≥ 3 and ratios |I|/|E| near 1 there are exponential sums that are worse than all polynomials, also for intervals E. True is: polynomials are extremal in the L² inequality of [L2], and they give the best absolute constant 4. Replace the sentence by
```latex
For intervals $E$ they are extremal in the $L^2$ form of the inequality \cite[Theorem~1.1]{L2}, and they show that no absolute constant smaller than $4$ is possible; for a fixed ratio $|I|/|E|$ they are not always extremal in \eqref{eq:nazarov}, see Section~\ref{s:open}.
```
**m2. Section 1.1, line 49, last sentence: "the inequality with A = 4 is true for all sums of this type".** "This type" refers to sums with frequencies in (2π/d)ℤ. For n frequencies in (2π/d)ℤ with gaps, Theorem 1.1 gives as exponent the length of the progression, not n−1. For example, for the frequencies 0, 1, 5 it gives the exponent 5, and (1.1) with A = 4 and the exponent 2 is not proved. The abstract is correct. Replace the sentence by
```latex
In this paper we show that the inequality with $A=4$ is true if the $n$ frequencies belong to an arithmetic progression with $n$ terms, and for these sums we determine the best constant for every $n$.
```

## 4. Cosmetic issues

**c1. Lemma 3.2 (line 203 and its proof), Section 5.2 (line 315): "f is a constant".** If a_k = 0 and b_kh_k ≠ 0, the factor is b_k e^{ih_kt}: its modulus is constant, but not f_k. In Lemma 3.2 write `or let $|f|$ be constant, let $L\le d$ (no condition if $|f|$ is constant)`, `If $|f|$ is not constant, then this inequality is strict`, and in the proof `If $|f|$ is constant or $\rho(t_0)=0$` and `Let $|f|$ be not constant`; in Section 5.2 `This is clear if $|f_k|$ is constant or if $t^*=t_0$.`
**c2. Proof of Lemma 2.2 (line 173): "the maximum of the monic polynomial ∏|v−τ_k|".** Write `the maximum over $[0,\beta]$ of $\prod_k|v-\tau_k|$, the modulus of a monic polynomial,`.
**c3. STATUS.md of the paper.** The second blind reconstruction (Theorems U and Q) is still called "in progress"; it is finished (PROVED). In point 8, Ganzburg 2001 is now opened (see M1).

## 5. Optional improvements

1. *Theorem 1.2(a) is strict, too.* After the proof of Theorem 1.2(a) one can add: `If $p\not\equiv0$, the inequality is strict: otherwise \eqref{eq:logmean} would give $|p|=\sup_E|p|$ almost everywhere on $E$; then $|p|$ is constant on $\R$, since $|p|^2$ is real-analytic, and there is no equality because $4|I|/|E|>1$.`
2. *Section 9, "The bound of Remez".* Ganzburg's theorem gives a second case: `If $N$ is even, $|I|=\pi/h$ and $|p|$ takes its maximum over $I$ at an end point, then \eqref{eq:remez} follows from \cite[Theorem~3.4]{Ga1}, because $\cot\frac\pi{4r}\le2r-1$ for $r\ge1$.` Proof of the last inequality: with 1/r = 2s/(1+s), 0 < s ≤ 1, it says arctan s ≤ πs/(2(1+s)). The difference of the two sides is 0 at s = 0 and at s = 1, and its derivative has the sign of (π−2)(1+s²)−4s, which changes once, from + to −.
3. *Lemma 6.1(a), credit.* That maps like g preserve the Cauchy law is classical: G. Boole (1857); G. Letac, *Which functions preserve Cauchy laws?*, Proc. Amer. Math. Soc. 67 (1977), 277–286.
4. The references could have DOIs, as on the sheet.

## 6. How the proofs were checked

*By hand,* line by line, with all constants: Lemma 3.2 in all cases (t < x, x ≤ t < t_0, t > t_0, no minimum point in I, L = d); the step |I| > 2π/h (2K ≤ 4(K−1), K−1 < L/d); strict inequality (limit points t*, η; the case t* = t_0); Lemma 6.1(b): W log(4eA/W²) with A = 2κ/π, maximum (32κ/(πe))^{1/2}; Lemma 6.2: (6.4), the case x_1 < 0, the measure λ (density −Q′ and an atom at r_0), κ(K) ≤ mK/(1+q) in its three cases, ∫√K dλ = √r_0(1−π²ζ²/15), convexity of G; Section 7: ∫_0^{π/4} log(2 sin θ)dθ = −G/2; (8.2) at the ends of I; Proposition 9.1. The estimate |p(t)| ≤ (1−t/T)^N is used on both sides of t = 0; this is correct, because J = [t,T] is allowed for t < 0.
*Statements that only the integrator had read* (list in STATUS.md, items 1 to 6): all correct.

## 7. Own numerical tests (floating point; evidence only; no code of other readers used)

For a given p the worst set E of measure β is the sublevel set {|p| ≤ τ}; so Theorems 1.1, 1.2 and Proposition 1.4 were tested with exact worst sets and with local optimisation of p.

| Statement | Test | Result |
|---|---|---|
| Lemma 3.2 | 4000 random f, I, t_0 (1000 with L = d), χ as in the proof | (3.4) and (3.5) hold, margins ≥ 0 |
| Lemma 6.1 | (a) 60 cases, error 2e−6; (b) 4000 random configurations | largest quotient of the two sides in (b): 0.988 |
| Lemma 6.2 | 60,000 cases; F random or around the minimum points; up to 10 periods in J | smallest margin +3.5e−4, at the known limit case (F = [0,β], zero at 0, h → 0) |
| (6.8), m = 2, 3, 4, 6 | optimisation over F | ∫log(1/g)dμ_F − log(1/β) ≤ 1.14; the paper needs 1.386 and proves 1.369 |
| Theorems 1.1, 1.2(b), N = 1, 2, 3, 5 | optimisation | log(left/right) ≤ −0.004; near 0 only for Chebyshev-like p and h → 0 |
| Theorem 1.2(a), Proposition 1.4 | optimisation, steps up to 10 periods | log(left/right) ≤ −0.73 and ≤ −0.096 |
| Theorem 1.3(a) | 6000 random p (N ≤ 4) with random E and sublevel sets | smallest margin +0.032 |
| Theorem 1.3(b), example | δ = 0.05, 0.3, 0.7, 0.99 | r(δ)/δ² between 0.090 and 0.098 |
| Section 5.1 | ε^N T_N(2/ε−1)/(½·4^N), N = 1, 3, 6 | tends to 1 |
| Remark 4.1 | 200,000 pairs (L/d, β/L), L ≥ d/2 | 2/sin(b/4) ≤ 2√2·L/β |
| Section 9: factor ½ for arbitrary steps (open) | optimisation over p and steps, N = 1 to 5 | no counterexample found (not an exhaustive search) |
| Section 9: (9.1) for progressions (open) | optimisation over p and the step, N = 2, 3, 4 | no counterexample; the quotient of the two sides comes close to 1 (h → 0) and does not exceed it |

## 8. Quotations

| Source | Opened | Result |
|---|---|---|
| Tikhonov, Yuditskii (arXiv:1809.09726v2) | yes | Theorem 1.2 is quoted correctly, for all degrees; sec(s/4) = 1/sin(b/4); the conjecture of Erdélyi is "also stated in" Ganzburg 2001 |
| Friedland (arXiv:2606.24823) | yes | Theorem 1.2 and the quotation "No sharpness is claimed …" are exact |
| Ganzburg 2001 | yes (publisher's PDF) | see M1; p. 282 confirms Nazarov's constant 32e for the circle |
| Ganzburg 2012, Andrievskii 2002 | extracts | Theorem 1 and (1.8) are quoted correctly; ((1+sin(s/4))/cos(s/4))^N = cot^N(b/8) |
| [L1], [L2] (repository) | yes | Proposition H; Theorems 1.1, 1.3 and Corollary 1.7: correct; the version numbers are right |
| Nazarov 1992 | no | the remark on two intervals agrees with the verbatim quotation on the sheet |
| Nazarov 1993, Remez 1936, Turán 1953 | no | the statements agree with the quotations in the papers above and on the sheet |

Search for earlier inequalities for products with different steps, or for the supremum over intervals shorter than the period: nothing found except Ganzburg 2001 (three searches; an overlooked paper cannot be excluded).

## 9. Sheet and formal points

The new items of the sheet (progressions; products with arbitrary steps) agree with Theorems 1.1, 1.2, 1.3 and Proposition 1.4, also in the numbering; the two proofs in brief are correct. Only M1 has to be repaired. The two CHECKS places are already settled in the repository version of the sheet (md5 4c3ffbe5d9c727f98c2742c93cc35ff5), which does not differ otherwise. I did not check the older items of the sheet.
First page and pdfauthor: "Curated by Paata Ivanisvili". Acknowledgments sentence: exact. No names of companies or products elsewhere, no e-mail addresses. Three runs of pdflatex: 12 pages, no warnings, no undefined references, no overfull boxes.
All replacement texts of this report (Sections 2 to 5) were inserted into copies of `main.tex` and of the sheet and compiled: 12 pages, no warnings; for the sheet without the Russian quotation, because the Cyrillic fonts are missing on my machine.
