Curated by Paata Ivanisvili

# Paper audit 2 of `paper/beurling-constructive-sharp/main.tex` (N148)

21 December 2026, Pacific time. Started 17:42, first complete version 18:02.
Audited version: md5 `13ba01800c40783684f36121be6c239a` (14 pages, compiles without warnings, no overfull lines).
The file did not change during the audit (last change 17:34; checked again at the end). So the version that I read is the version on disk after the
announced freeze, `diff` is empty, and all replacements refer to it. With all fixes: md5 `d09fe6652abd7de846bca3325ebf7d82`.
Judged on its own; the other audit was not opened.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 1 (credit and novelty, no theorem affected), MINOR 7.
All seven numbered results are correct as printed. I re-derived every inequality and found no gap. All fixes are changes of
wording, references and quantifiers. They are in `code_audit2/fixes.diff` and compile together without warnings (15 pages).

## Issues

**MAJOR**

- **M1 (Section 1.7; novelty of the first bound in (1.2)).** The question itself says that a quantitative estimate can be extracted
  from Beurling's proof. The paper calls the first bound in (1.2) new, but it does not compare it with that estimate, and it does not
  say that the lectures [Beu] were not seen (STATUS.md says so). I read the proof in Koosis (VII.B.2-3, pp. 265-280): it is
  qualitative; at a density point of E the exponent contains the factor theta = min over 0 < tau <= 1 of
  tau + omega(E, i tau), and omega(E, i tau) <= |E|/(pi tau), so theta <= 2(|E|/pi)^{1/2}. A direct quantitative version
  therefore gives at best a power of 1/|E| instead of loglog(1/|E|). So the claim "new as far as we know" is reasonable, but the
  paper has to say this. *Before the paper is sent anywhere, somebody should look at Beurling's Collected Works, Vol. 1,
  Chapter III, Section 7 "Two remarks on the Bernstein class", pp. 416-420* (seen by me only in the table of contents).

**MINOR**

- **m1 (Theorem 1, first sentence).** "There is C such that the following holds for all n_0, lambda and Lambda" does not fit part (c),
  which chooses n_0 and lambda. New first sentence.
- **m2 (Section 1.2).** The equivalence of the first bound in (1.2) with (1.3) is proved in Remark 3.5, but nothing points to the remark (its label is
  not used). Pointer added.
- **m3 (Section 1.6, last item).** "Theorem 3 implies the first of these theorems": the proof of Corollary 7 also uses Theorem 1(a)
  (the measures tend to 0). Added.
- **m4 (Section 1.7, credit).** Mandelbrojt says himself (p. 226) that his Theorem II was proved before by de la Vallee Poussin for
  cosine series under stronger conditions on p. Added.
- **m5 (Section 1.7, missing literature).** Plesniak's memoir (1977; the source names it among the works on these functions) and
  A. Brudnyi, J. Approx. Theory 200 (2015), 259-293 (classes of Bernstein and of Beurling, with results on level sets) are not
  cited. One sentence and two references added. Neither changes the novelty: Brudnyi's results on level sets concern Hausdorff
  measures of f^{-1}(c) for almost every c; Plesniak's memoir (seen in its table of contents and as quoted by Brudnyi) concerns
  uniqueness.
- **m6 (reference [Beu]).** Title "Quasi-analyticity", Chapter III of the lectures, pp. 396-431 of Volume 1 (Complex Analysis), checked
  in the table of contents of the volume.
- **m7 (Section 1.7, derivation of Theorem 4 from [NSV, Theorem B]).** The recalled theorem is for real functions, while admissible
  functions are complex-valued. One sentence: replace f by Re(e^{-i alpha} f), which increases neither |f| nor E_n(f).

## What was checked, step by step

**Lemma 2.1 (Remez on the circle).** Nodes, spacing, the two arcs, the product (n!)^2, 3 sqrt3 pi e = 44.38 < 45: correct.
**Lemma 2.2.** (i) correct; (ii) 2|B| <= |B~| <= sqrt2 pi |B|^{1/2} = 4.443 |B|^{1/2}: correct.

**Theorem 1(a).** Lemma 3.1: the bracket is < e^{-2a}, the remainder <= 2e^{-2a(m+1)} <= 2e^{-mu}, the Remez factor e^{am} <= e^{mu/2}:
correct for every R >= 3 and kappa <= 1, also if m = 0. Second bound: 0.99 <= 2(45/|E|)^{2n}e^{-M}, correct; it also excludes
min(lambda_n, Lambda) = infinity. Facts (alpha), (beta), (gamma): correct. Lemma 3.2: (i) 16e*27 = 1174.3, l has the factor 2400 >= 2*1175;
(ii) R >= 3 because 74*81 = 5994 <= 6000, log(4R) <= 0.83R from R = 3 on, 36.2/74 < 1/2; (iii) 2918.0 <= 2920: correct, and the circle is
never k-good, so no arc wraps around. Lemma 3.3: the telescoping over type (b) uses G_k >= G_{k+1} for all k, which holds; in type (a) the
chain D(G_{k'+1}) <= D(G_k) <= (3/4)D(G_{k+1}) for consecutive k' < k in one class A_i is correct whatever lies in between; s <= 1 +
3.476 loglog(12/kappa); 1 + 6000 pi + 4 = 18854.6 < 19000. Lemma 3.4: 8 + 6.4 < 15 and 25/12 < 3: correct. K = infinity is covered.
Remark 3.5: correct.

**Theorem 1(b).** n_0 >= 50, m_n < n, the count of the a_j, partial summation, sigma <= 1.4133 < pi/2, (4.1), both cases (also N = n_0 and
Lambda = infinity): correct. **Theorem 1(c).** The function max(v - delta^2/4, 0)/(1 - delta^2/4) with lambda_n = 2 log(1/delta) and n_0 = 1:
E_n <= delta^2 for n >= 1, zero set of measure 2 delta, 2 log 13 = 5.13 >= 5, S(infinity) >= log(2 log(1/delta)): correct and complete.
**Corollary 2.** Both directions correct, including e_n = 0 and lambda_n > n infinitely often.

**Theorem 3.** Lemma 5.1: boundary values on the circle (|z - w| >= 3h/4) and at K, value at y, monotonicity in x = Nh
(Lambda - log 2 > s + 1.01): correct, all inequalities in the right direction. The components, the case p <= 1, the sum with exponent
p >= 1, and the two cases of (b) (factor 8^{-p} <= 1/64): correct. The example cos^{2n}(x/2) shows that Lambda/s cannot be replaced by
(1 + eta)Lambda/s: correct.

**Theorem 4.** Lemma 6.1 (C_0 = 2048 works, also for Lambda = infinity); Step 1 (also if no k is admissible); Step 2: g_0 >= h_k/A_1,
theta_0 <= e^{-Delta-1}, g_{j+1} >= g_j/A_1, the induction for (6.1), prod p_i/16 >= 0.204; Steps 3 and 4: correct. The constants c, C' are
absolute, only C(A) depends on A.

**Theorem 5.** S' <= 9B S(Lambda_1) <= 0.09; Hoeffding with t = m/4 gives e^{-m/8}; admissibility in both cases (n - m >= n_0', n <= 2l, (R')
used once, for l >= n_0). The new Step 4 (not in the target reports) is correct: for Lambda <= Lambda_1 the measure is >= pi; for
Lambda > Lambda_1, 2k >= 11 Lambda_1 and (2/2.1)e^{-Lambda/(11 Lambda_1)} >= e^{-Lambda/Lambda_1}.

**Theorem 6, Corollary 7.** h >= 2m^{1/2}, 2|L_s|/h <= m^{1/2}, p >= Lambda/(3s), beta/48 >= c beta: correct. In the corollary all hypotheses of
Theorem 6 hold for large j with beta/2; the passage to Lebesgue measure on [-1,1] is correct.

**Section 1.6.** The two-sided bound, the case S(5) > c(A) (n_0 <= 10/c(A)), the bounds for M*(s) (e^{-e} = 0.066 < 1/13), and the
sharpness of the second bound: correct. **Section 9.** All items and both examples: correct.

**Section 1.7, derivation of Theorem 4 from part I (not used in the proofs).** I checked it: the sum for f^{(j)} is at most 1.2 N(2bj)^j,
the class is regular with gamma <= C(A), and the Bang degree is < Lambda_0 if S(Lambda_0) >= C(A).

## Numerical checks (`code_audit2/`, evidence only)

`check_constants.py`: all 36 numerical inequalities of the proofs hold. `check_theorems.py`: Lemma 2.1 on the extremal (Chebyshev) polynomials of
arcs; Theorem 3 on 700 trigonometric polynomials (Chebyshev type, multiple zero, random and clustered zeros): 2550 tests of (a), 573
non-trivial tests of (b), no violation; Theorem 1(c); Theorem 6 on a two-frequency example. `check_constructions.py`: the convolution of
Theorem 1(b) and the function of Theorem 5 computed for lambda_n = 5(n/n_0)^{1/2}: all claimed bounds hold. Results: `output.txt`.

## Citations

Opened: [BNS] (arXiv and journal text; the quotation, Theorem A, Sections 2, 3, 6.1, 6.2 are rendered correctly), [NSV] (arXiv: (1.1), Theorem B
for regular classes, Section 2, Corollary 5.5.1: correct), [Ber] (Section 7 and p. 410: correct), [Man] (Theorem II: correct), [Koo] (text of VII.B.2-3:
correct, the truncation min(r, M(r)) is on p. 266), [JM] (log W(e^t) convex: correct), [Rai1], [Rai2] (abstracts: correct). [Ran, Theorems 3.3.4 and
5.3.2(c)]: confirmed by a later work that quotes both with these numbers; the book was not opened. [Nad]: data confirmed (zbMATH, Cherry-Eremenko),
except the issue number of the translation.
[Hoe]: the inequality is the standard one. DOI registry: [BNS], [NSV], [JM], [Hoe], [Koo], [Ran] agree; the registry entry of [Ber]
has misprints in title and volume, the title page confirms the paper (52, 399-410). [Man]: Numdam. [Re]: as in the source.
Not seen: [Beu] (table of contents only), [Ran], [Re], [Nad].

Searches for earlier quantitative versions: works that cite [BNS] and [NSV] (4 and 39 titles), nine arXiv searches, Coman-Levenberg-Poletsky (J. Amer. Math.
Soc. 18 (2005): pluripolar graphs, not quantitative), Plesniak (1977, 2013), Brudnyi (2015). Nothing contains the first bound in (1.2), Theorem 3, Theorem 5 or Theorem 6.

## Claims, sheet, form

The abstract and the introduction claim nothing beyond the theorems. Compared with the sheet: the same statements; "real even" in Theorems 1(b) and 5 and the
remark on S(5) > c(A) are additions, proved in the paper. The statements with one check only (refinement with beta, S1, S2) are not in the paper.
Author line, Acknowledgments sentence, names: as required. No undefined symbols, no repeated parts.

## Replacements (every old text occurs exactly once; all tested together)

The same replacements are in `code_audit2/fixes.diff` (`patch -p1` inside the paper folder); `code_audit2/make_fixes.py` applies them and
stops if an old text does not occur exactly once.

**M1.** Old:

```latex
The truncated sequence $\min(\lambda_n,n)$ occurs there.
```

New:

```latex
The truncated sequence $\min(\lambda_n,n)$ occurs there. We have not seen the lectures \cite{Beu}, which we cite after \cite{BNS}. The proof in \cite{Koo} is qualitative. The harmonic measure of the set $E$ enters its estimates as a factor in the exponent, so that a direct quantitative version gives, as far as we see, at best a bound of $S(\Lambda)$ by a power of $1/|E|$. This is much weaker than \eqref{eq:main}.
```

**m1.** Old:

```latex
There is an absolute constant $C$ such that the following holds for all $n_0$, $\lambda$ and $\Lambda\in[5,\infty]$.
```

New:

```latex
There is an absolute constant $C$ with the following properties. In \textup{(a)} and \textup{(b)} the number $n_0$, the sequence $\lambda$ and $\Lambda\in[5,\infty]$ are arbitrary.
```

**m2.** Old:

```latex
The first bound in \eqref{eq:main} is equivalent, up to the values of the constants, to
```

New:

```latex
The first bound in \eqref{eq:main} is equivalent, up to the values of the constants (see Remark~\ref{rem:double}), to
```

**m3.** Old:

```latex
Theorem~\ref{thm:two} implies the first of these theorems, with a rate (Theorem~\ref{thm:degrees}), and
```

New:

```latex
Theorem~\ref{thm:two}, together with Theorem~\ref{thm:all}(a), implies the first of these theorems, with a rate (Theorem~\ref{thm:degrees} and Corollary~\ref{cor:thmA}), and
```

**m4.** Old:

```latex
where $tp'(t)$ increases to $\infty$ and $\int^\infty t^{-2}p(t)\,dt=\infty$.
```

New:

```latex
where $tp'(t)$ increases to $\infty$ and $\int^\infty t^{-2}p(t)\,dt=\infty$; for cosine series and under stronger conditions on $p$ this is due to de la Vall\'ee Poussin, see \cite{Man}.
```

**m5 (text).** Old:

```latex
so these theorems contain the ``if'' part for such sequences.
```

New:

```latex
so these theorems contain the ``if'' part for such sequences. Quasianalytic functions in the sense of Bernstein on compact sets in $\C^n$ are the subject of Ple\'sniak's memoir \cite{Ple}. Brudnyi \cite{Bru} studies the classes of Bernstein and Beurling for maps with values in Banach spaces; his results on level sets concern the Hausdorff measure of $f^{-1}(c)$ for almost every $c$.
```

**m5 (reference 1; inserted before the entry Hoe).** Old:

```latex
\bibitem{Hoe}
```

New:

```latex
\bibitem{Bru}
A.~Brudnyi, \emph{On Bernstein classes of well approximable maps}, J. Approx. Theory \textbf{200} (2015), 259--293; arXiv:1505.03322.

\bibitem{Hoe}
```

**m5 (reference 2; inserted before the entry Rai1).** Old:

```latex
\bibitem{Rai1}
```

New:

```latex
\bibitem{Ple}
W.~Ple\'sniak, \emph{Quasianalytic functions in the sense of Bernstein}, Dissertationes Math. (Rozprawy Mat.) \textbf{147} (1977), 66~pp.

\bibitem{Rai1}
```

**m6.** Old:

```latex
A.~Beurling, \emph{Quasianalyticity}, Mittag-Leffler Lectures on Complex Analysis (1977--1978), in: Collected Works, Vol.~I, Birkh\"auser, Boston, 1989.
```

New:

```latex
A.~Beurling, \emph{Quasi-analyticity}, Chapter~III of the Mittag-Leffler Lectures on Complex Analysis (1977--1978), in: The Collected Works of Arne Beurling, Vol.~1: Complex Analysis, Birkh\"auser, Boston, 1989, pp.~396--431.
```

**m7.** Old:

```latex
Indeed, let \Ro\ hold, let $f$ be admissible, and let $b=4\log A$.
```

New:

```latex
Indeed, let \Ro\ hold, let $f$ be admissible, and let $b=4\log A$. We may assume that $f$ is real-valued; otherwise we replace $f$ by $\mathrm{Re}(e^{-i\alpha}f)$, where $\alpha$ is the argument of $f$ at a point with $|f|=1$. This does not increase $|f|$ and $E_n(f)$.
```
