Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** All theorems, lemmas and proofs of the paper are correct as printed. No fatal issue, no gap in a proof. One major issue (M1): the discussion of sharpness misses a lower bound c/log(1/x) for the function B of Corollary 1.2; the paper and the sheet give the impression of a much larger gap than there is, the sheet lists as "still not proved" a bound that is false, and the entry for problems.yaml says "not even known" where the answer is known (no). No theorem is affected. 4 minor issues, 8 cosmetic ones.
Read: `main.tex` md5 b05abce96bbc80cb1209eb3828df458e, `main.pdf` 4828b443aedf1e15c85131d49089c45b (15 pages), sheet `problem.tex` 4cff5c91150d7a71c2ab309f8d927a11, `INTEGRATION.md` 32655daef9f7d68ccbeaa3f1ffa2157d. Audit 29 December 2026, 18:00 PT – 18:39 PT.

# N234 — hostile audit 1 of the paper "Turán's lemma with a small exceptional set"

I read the whole paper in the PDF and in main.tex, derived every step of Sections 2–8 again, and rebuilt the PDF (15 pages, no warning, same text). The report n234_AUDIT_paper_2.md was not read. Equation numbers are those of the PDF: (1.3) Nazarov, (1.4) lower bound, (1.5) Halász.

## 1. Table of all statements

| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1.1 | VALID | all n ≥ 1, all x ≤ 1/10; for β ≥ 1 by (1.3) |
| Corollary 1.2 | VALID | |
| Theorem 1.3 | VALID | both cases, uniform in n and x for fixed q; ψ(2x) ≤ 2ψ(x) holds (even ≤ 1.013ψ(x)) |
| Remarks after Theorem 1.3 (scaling, n − 1, \|E\| = 0) | VALID | |
| (1.4) lower bound | VALID | but not the best one for B of Corollary 1.2, see M1 |
| Section 1.2, literature | VALID WITH FIX | m1, m2; c1, c3, c4 |
| Section 1.3, idea of the proof | VALID WITH FIX | m3 |
| (2.1), Lemma 2.1, Corollary 2.2 | VALID | case a = 0 included; c2 |
| Sentence before Lemma 2.1 ("It contains …") | VALID WITH FIX | m2 |
| Lemma 2.3, (2.3), Lemma 2.4 | VALID | |
| (2.5), (2.6), Lemma 2.5, Lemma 2.6 | VALID | |
| Section 2.5, (2.9), (2.10) | VALID | (2.10) uses C_* from the proof of Lemma 2.1, c2 |
| (3.1)–(3.7), existence of the smallest zero, Lemma 3.1, Remark 3.2 | VALID | |
| Lemma 4.1 (step lemma), all four steps, Remark 4.2 | VALID | |
| Lemma 5.1 (i), (ii), (iii) | VALID | |
| Proposition 6.1 | VALID | |
| Lemma 7.1, Proposition 7.2 | VALID | |
| **Proposition 8.1** (one reader only) | VALID | for A = 316 already C_5 = 10, C_6 = 3 are enough on my test grid |
| Rate, choice β = C_7(log y)²/y | VALID | e/β ≤ y needs (log y)^{−2} < 1.44, true for y ≥ log 10 |
| Section 9.1 | VALID WITH FIX | statements on B_∞ correct; M1, c5 |
| Section 9.2 (with O(x^{1/3})), 9.3, 9.4 | VALID | derived again; c6 |
| Sheet, new text | VALID WITH FIX | M1, m1, m4 |

## 2. Issues

All LaTeX texts below were compiled in a private copy (paper: 16 pages, no warning; sheet: 12 pages, no new warning).

### M1 (major, completeness; no theorem is affected). The rate of Theorem 1.1 is nearly sharp, and the texts do not say so

**Place.** Section 1.2, "A lower bound" (main.tex, lines 102–106); Section 9.1 (line 735); sheet, lines 42, 89, 134–135, 295; INTEGRATION.md, lines 29 and 76.

**What is wrong.** Corollary 1.2 holds for all n ≥ 1 without an additional factor. For such a function B the bound B(x) ≥ 2√x is far from the truth: **B(x) ≥ c/log(1/x) for 0 < x ≤ 1/10** (c = 0.025). *Proof.* Let P(t) = Σ_{k≤n} e^{2πiq^kt} with a large integer q. Then P(0) = n. The numbers e^{2πiq^kt}, t ∈ I, are asymptotically independent as q → ∞, so by Hoeffding |P| ≥ n/2 only on a set of measure ≤ 5e^{−n/16}. With n = ⌈16 log(5/x)⌉ this is ≤ x, hence e^{B(x)n} ≥ 2. (Numerical test: n = 5, q = 23: measure 0.3053; exact exponent of the torus 0.268, so liminf B(x)log(1/x) ≥ 0.18.)

So the rate C(log log(1/x))²/log(1/x) is optimal up to (log log(1/x))² as a bound for all n. The large gap in Section 9.1 concerns only B_∞ (n → ∞, x fixed), where the statements of the paper are correct. The example is in essence Nazarov's: the **second** closing remark of the preprint [Na95] (the paper cites the first one) says that on the circle, for q = ∞, a bounded factor needs μ ≤ e^{−const n}. An expert will notice this at once.

**Text, line 106.** Replace the last sentence ("By the inequality of Remez … all measurable sets $E$.") by

```latex
By the inequality of Remez \cite{Re} the logarithm in \eqref{eq:lower} is the exact rate for polynomials and all measurable sets $E$.

\emph{A second lower bound.} The inequality in Corollary~\ref{cor:B} holds for all $n$ and contains no additional factor. For such an inequality $B(x)$ must be much larger than $\sqrt x$ if $x$ is small: there is an absolute constant $c>0$ such that
\begin{equation}\label{eq:lower2}
B(x)\ \ge\ \frac c{\log\frac1x}\qquad\Bigl(0<x\le\frac1{10}\Bigr).
\end{equation}
To see this, let $n=\lceil16\log\frac5x\rceil$ and $P(t)=\sum_{k=1}^ne^{2\pi iq^kt}$ with an integer $q\ge2$. If $q\to\infty$, then the distribution of $(e^{2\pi iq^kt})_{1\le k\le n}$, $t\in I$, tends to the uniform distribution on $\T^n$. By Hoeffding's inequality for the real and the imaginary part, the set of all $z\in\T^n$ with $|z_1+\dots+z_n|\ge\frac n2$ has measure at most $4e^{-n/16}$. So for large $q$ the set $\{t\in I:|P(t)|\ge\frac n2\}$ has measure at most $5e^{-n/16}\le x$, and it is contained in a measurable set $E\subset I$ with $|E|=x$. Since $P(0)=n$, we get $e^{B(x)n}\ge2$, and \eqref{eq:lower2} follows. Hence, as a bound for all $n\ge1$, the exponent in Theorem~\ref{thm:main} is optimal up to the factor $(\log\log\frac1x)^2$. This example is in essence known: in the second closing remark of \cite{Na95} Nazarov states that on the circle the inequality for the sup norm holds with a bounded factor if and only if the measure of the exceptional set is at most $e^{-\mathrm{const}\,n}$.
```

**Text, line 735.** Replace "The gap is large." by

```latex
The gap is large. It concerns the limit $n\to\infty$ for fixed $x$; as a bound for all $n\ge1$ the rate in Theorem~\ref{thm:main} is optimal up to the factor $(\log\log\frac1x)^2$, by \eqref{eq:lower2}.
```

**Bibliography, line 788.** The archived file has no labels (i), (ii): write "1995, Section~3, first and second remark;".

**Sheet, line 42.** Replace "The best order of $B$ remains open; it lies between $2\sqrt x$ and this function." by

```latex
As a bound for all $n$ without an error term this $B$ is optimal up to the factor $(\log\log\frac1x)^2$. If an error term $o(n)$ is admitted, the best order of $B$ remains open; it lies between $2\sqrt x$ and this function.
```

**Sheet, line 89.** Replace "suggests that the right order is $B(x)\asymp\sqrt x$ (catalog assessment)." by

```latex
suggests that the right order is $B(x)\asymp\sqrt x$ (catalog assessment), if a term $o(n)$ is admitted as in the question.
\item \emph{Lower bound for an inequality without the term $o(n)$.} If $\sup_I|P|\le e^{B(|E|)n}\sup_{I\setminus E}|P|$ for all $n\ge1$, then
$B(x)\ge c/\log\frac1x$ for $0<x\le\frac1{10}$, with an absolute constant $c>0$. Take $P(t)=\sum_{k\le n}e^{2\pi iq^kt}$ with a large integer $q$ and
$n=\lceil16\log\frac5x\rceil$. Then $P(0)=n$, but $|P|\ge\frac n2$ only on a set of measure at most $5e^{-n/16}\le x$ (Hoeffding's inequality), so $e^{B(x)n}\ge2$. In
particular, the bound $\sup_I|P|\le e^{A(n-1)\sqrt\varepsilon}\sup_{I\setminus E}|P|$, $\varepsilon=|E|$, without a further factor is false for every $A$. In essence this is
the second closing remark of \cite{Naz95}: on the circle the inequality for the sup norm holds with a bounded factor if and only if the exceptional set has measure at most
$e^{-\mathrm{const}\,n}$.
```

**Sheet, line 135** (the bound $e^{A(n-1)\sqrt\varepsilon}$). For the sup norm and without a further factor it is false for every A: at ε = 5e^{−n/16} the factor tends to 1, the quotient is ≥ 2. Replace "That expected bound is still not proved." by

```latex
For the sup norm this bound is false without a further factor (see the second lower bound above); with a power of $n$ as a factor it is still not proved.
```

**Sheet, line 295.** Before "Is $B_\infty(x)=O(\sqrt x)$?" insert

```latex
(As a bound for all $n$ without an error term the theorem is optimal up to the factor $(\log\log\frac1x)^2$, see Section~\ref{sec:prev}; so the gap concerns the limit $n\to\infty$.)
```

**INTEGRATION.md, line 29 (problems.yaml).** "it is not even known whether B(x) = O(x^c) for some c > 0" is wrong for the B defined there (all n ≥ 1): it is *not* O(x^c). Replace "Open: the best order of B, between 2√x (Chebyshev polynomials) and the function above; it is not even known whether B(x) = O(x^c) for some c > 0;" by: "As a bound for all n this B is optimal up to the factor (log log(1/x))² (sums of independent exponentials give B(x) ≥ c/log(1/x)). Open: the best order of B if a term o(n) is admitted, between 2√x (Chebyshev polynomials) and the function above; it is not even known whether this order is O(x^c) for some c > 0;".

**INTEGRATION.md, line 76 (catalog).** Replace "Still open: the best order of B, between 2√x and this function; the expected bound e^(A(n−1)√ε) is not proved." by: "Optimal up to (log log(1/x))² as a bound for all n (B(x) ≥ c/log(1/x)). Still open: the best order of B with a term o(n), between 2√x and this function; the expected bound e^(A(n−1)√ε) is false without a further factor and not proved with a power of n as a factor." Line 84 ("The Remez-type rate √ε is not proved") needs the same addition; the last section of AUDIT.md ("between 2√x and …") too.

### Minor

**m1. Section 1.2, "The circle" (line 116); sheet, line 92: the norms in Nazarov's theorem of 2000 are normalized.** I opened pages 239–240: there ‖f‖_{L^q(H)} = ((1/μ(H))∫_H|f|^q dμ)^{1/q}. With ordinary norms the printed inequality is false for n = 1 (|p| constant, 0 < q ≤ 2, μ(E) > 0), and for small q no absolute A is possible. (The preprint of 1995 has the definition without 1/μ(H); [Iv1], (1.2), follows it. The published version corrects this.) Replace "with an absolute constant $A$." after the inequality by

```latex
with an absolute constant $A$; here the norm over a set $H\subset\T$ is taken with respect to the probability measure $\mu/\mu(H)$, and for $q=0$ it is the geometric mean.
```

In the same paragraph the comparison of the rates makes sense for q ≤ 2 only (for q = ∞ and all n a linear rate is false on the circle, too). Replace "but with a weaker rate than on the circle" by "but for $q\le2$ with a weaker rate than on the circle". In the sheet, line 92, add after the formula: ", where the norm over $E$ is taken with respect to $\mu/\mu(E)$".

**m2. Section 2.1 (line 155): Lemma 2.1 does not contain Zhang's Theorem 1.1.** His inequality holds for all x ≥ 1 with the exponent 4k·arcosh x, which grows like log x; the exponent of Lemma 2.1 grows like √a. The claim is true for bounded distance only. Replace "the inequality of Zhang \cite[Theorem~1.1]{Zh} and the Nikolskii-type inequality" by

```latex
the inequality of Zhang \cite[Theorem~1.1]{Zh} for points at a bounded distance from the interval, and the Nikolskii-type inequality
```

**m3. Section 1.3, "The step lemma" (line 137): the growth condition (4.1) is not mentioned.** The sentence "A higher peak is not changed much by some further filters" is not true for every critical step; it needs (4.1), and this is the reason for Lemma 5.1(iii). Replace "A higher peak is not changed much by some further filters. It is still present" by

```latex
A higher peak is not changed much by some further filters, if the numbers $\lambda_{j-i}+Cz_{j-i}$, $i\ge0$, are at most $\mu+C(\beta)2^iM_j$; for most levels $\mu$ this is true at all critical steps. Then the peak is still present
```

**m4. Sheet, outline of the proof, items (2) and (3) (lines 177–181): the same condition is missing.** As printed, item (2) states the step lemma without its hypothesis. Replace the first sentence of (2) by

```latex
(2)~Consider a critical step, that is, $\mu-\lambda_j\le\Gamma M_j$ with $\Gamma\approx C\log\frac e\beta$, and suppose that the coarser levels do not grow too fast:
$\lambda_{j-i}+Cz_{j-i}\le\mu+2^iDM_j$ for $0\le i\le j$, and $n\le2^jDM_j$, with $D=D(\beta)$. Then $|\{|P_{j+1}|>e^{\mu-\kappa M_j}\}|\ge\vartheta\,|\{|P_j|>e^\mu\}|$, where $\vartheta$ is at least a power of $\beta$.
```

and in (3) replace "steps are critical, and for which all losses" by "steps are critical, the growth condition in (2) holds at all of them, and all losses".

### Cosmetic

- **c1.** Lines 106 and 118: "the right side of \eqref{eq:lower}" is ambiguous, because (1.4) is a chain B ≥ log(…) ≥ 2√x, and 2√x is not the exact rate. Write "the logarithm in \eqref{eq:lower}" (line 106: contained in the text of M1).
- **c2.** Line 158: the statement of Lemma 2.1 gives only C_* ≥ 1; then r ≤ 1/16 and 4r + 2ϱ ≤ 1/2 in (2.10) do not follow. The proof has C_* = 2√γ > 5. Write "There is an absolute constant $C_*\ge4$ such that".
- **c3.** Line 100: "by a larger geometric quantity" → "by a geometric quantity that is at least $|G|$"; after "of positive Hausdorff content" add ", with a constant that depends also on the spread of the frequencies" (Yu–Huang, Theorem 1.2).
- **c4.** Line 118: "$Cn|E|$ \cite{Iv3}." → "$Cn|E|$, with the additional factor $Cn$ \cite{Iv3}."
- **c5.** Line 737: "Here $\vt$ is a power of $\beta$" → "Here $\vt$ is bounded from below by a power of $\beta$ only".
- **c6.** Line 744: \cite{Iv3} proves the inequality for X ⊂ [−1/5, 1/5], not for all sets "that keep away from the ends". Write "and for all measurable $X\subset[-\frac15,\frac15]$ \cite{Iv3};".
- **c7.** `code/check_tools.py`, lines 2, 19, 35: old numbers ("Lemma 2.2, Lemma 2.4, kernels of Section 2.4"); now Lemma 2.1, Lemma 2.3, Section 2.3.
- **c8.** STATUS.md, Section 5 and INTEGRATION.md, Section 7: the Internet Archive answered today; both quotations were compared by me with the archived files (verbatim correct). The notes can be updated.

## 3. Optional improvements (short)

1. **Sharp bound for n ≤ c·x^{−1/3}** (new; proof checked, compiled, tested in 346 cases with the constants of the paper, where 12.5 is enough in place of 144). The power trick of Proposition 8.1, with the number of terms estimated by the binomial coefficient itself, gives the exponent 144n/log(1/x) for all n ≤ c_1x^{−1/3}. By the example of M1 this has the right order for n ≈ 16 log(5/x). So **the factor (log log(1/x))² comes from Proposition 7.2 (large n) only.** It also contains the analogue on I, for all real frequencies, of Nazarov's second remark for q = ∞: |E| ≤ e^{−cn} implies a bounded factor. Text after Proposition 8.1:

```latex
\begin{proposition}\label{prop:small}
Let $c_1=(8C_*^2)^{-2/3}$. If $0<x\le\frac1{10}$, $1\le n\le c_1x^{-1/3}$, $P\in\cE_n$, and $E\subset I$ is measurable with $|E|\le x$, then
\begin{equation}\label{eq:small}
\sup_I|P|\ \le\ \exp\Bigl\{\frac{144\,n}{\log\frac1x}\Bigr\}\ \sup_{I\setminus E}|P| .
\end{equation}
\end{proposition}

\begin{proof}
Let $\ell=\log\frac1x$, $C'=8C_*^2$, $\sup_I|P|=1$ and $m=\sup_{I\setminus E}|P|$. If $n=1$, then $m=1$. Let $n\ge2$. The sum $P^k$ has at most $N_k=\binom{n+k-1}k$ terms, so $1\le\frac12C'N_k^3(x+m^{2k})$ by Corollary~\ref{cor:nik}. If $C'N_k^3\le\frac1x$, it follows that $m^{-2k}\le C'N_k^3\le\frac1x$, that is, $\log\frac1m\le\frac\ell{2k}$. Let $k$ be the largest integer with $C'N_k^3\le\frac1x$. Since $n\ge1$, we have $x\le c_1^3=C'^{-2}$. Hence $\log C'\le\frac\ell2$, and $C'n^3\le C'c_1^3/x\le\frac1x$, so $k\ge1$. Let $K=k+1$. Then $N_K$ is at most $(e(1+\frac nK))^K$ and at most $(e(1+\frac Kn))^n$. Since $1+\log(1+v)\le2\sqrt v$ for $v\ge1$, one of these two bounds gives $\log N_K\le2\sqrt{nK}$. Therefore $\ell<\log C'+6\sqrt{nK}\le\frac\ell2+6\sqrt{nK}$. So $2k\ge K>\frac{\ell^2}{144\,n}$, and $\log\frac1m\le\frac\ell{2k}<\frac{144\,n}\ell$.
\end{proof}
```

2. Abstract, after the formula for B: "As a bound for all $n$ this rate is optimal up to the factor $(\log\log\frac1x)^2$."
3. With item 1 the case n ≤ c_1x^{−1/3} of Theorem 1.1 is contained in (8.2), and for n > c_1x^{−1/3} the factor 6C_*n^{5/2} of Proposition 7.2 is at most e^{βn} if C_7 is a large absolute constant; so Proposition 8.1 could be replaced by item 1. This is a matter of taste; Proposition 8.1 is correct.
4. L^q norms: Nazarov's second remark (2 < q < ∞: μ ≤ Const/n^{q/2}) gives B(x) ≥ c_q x^{2/q} for a bound for all n; for q > 4 this is larger than √x. (His remark is stated without proof.)
5. Line 118, "The rates in these papers are better": true for small |E| if the other parameters (Λ/n, m) are fixed, not for every pair of these classes.
6. Abstract, "The only result that we quote is Nazarov's theorem": better "The proof uses only one theorem from the literature, Nazarov's."

## 4. The twelve points of STATUS.md, Section 3

1. *Step lemma, Steps 2, 3.* Correct. (4.6) in all three cases: l = −1 (X < 8DM), l < j (X < 2^l·16DM), l = j (by (4.5)). In (4.8) the exponents add up: −1 + 1/16 + 1/16 + 1/8 = −3/4. If R = 2^{−15}X/W, then |t−s|/R ≤ 2^{15}H(X/M)Q^{1−l} ≤ 2^{14}(C_3+16)HDQ², because 2^lQ^{1−l} is largest at l = −1. For small X only l = −1 occurs, and R > 0.
2. *Step 1.* The same M in the decay (3.3), the penalty and the loss; κ/16 + κM/16 − κM/4 ≤ −κ/8 uses M ≥ 1. No constant depends on n, J, P or the centre.
3. *Proposition 8.1.* Correct for every n ≥ 1, also n = 1 and |E| = 0.
4. *Rate.* (2.6) and (2.9) correct: only N carries the factor β^{−1}log(e/β).
5. *Section 3.3.* e^{L} is Lipschitz for the sup norm, so Δ is continuous into [−∞,∞), positive at z_j, and → −∞; the smallest zero exists. Also correct if P_{j+1} = 0.
6. *Lemma 5.1.* The three sets have measure ≤ βn/16 each; Σ(i+1)2^{1−i} = 8, Σ2^{1−i} = 4.
7. *Proposition 6.1.* Correct; the shifts of the sets add up to at most r/2; N need not be an integer.
8. *Lemma 3.1(iv).* Correct; the good set has measure ≥ 1 − 4r − 2ϱ ≥ 1/2, and 2(2A)^{z−1} ≤ (2A)^z.
9. *(3.4), Remark 3.2.* Correct; 2K/H = 16C_3²DL²/r ≥ L²/r with L = C_1 + 2 + log(32/κ).
10. *Lemma 2.1.* Correct, also for a = 0 (V_0 = δ_0). The factor e^{αa/2} cancels.
11. *Theorem 1.3.* Correct in both cases and for 1/20 < x ≤ 1/10.
12. *Sections 1.2 and 9.* M1, m1, m2, c1, c3–c6. The two implications in Section 9 are correct: x(β) ≥ β^C/C if the number of critical steps is bounded; (9.1) with r = |E|^{2/3} gives |X| ≤ |E|^{1/3} and the loss √(2r) ≍ |E|^{1/3} at the ends.

## 5. Quoted results: what I opened, and what I found

| Source | Opened | Result |
|---|---|---|
| Nazarov's problem page (archive, 28 Aug 2008) | yes | problem 6 quoted verbatim, also the missing space in "ρ_kbelong" |
| Nazarov 1995, `turan2.tex` (archive, 22 Mar 2023) | yes | quotation correct; its second closing remark is not used in the paper (M1) |
| Nazarov 1993, TeX source of the English text (archive) | yes | Theorem 1.5: real frequencies, complex coefficients, measurable E, (316/μ(E))^{n−1} on a unit interval, other intervals by a linear substitution; Theorem I for complex exponents with the factor e^{\|I\|max\|Re λ\|}. Agrees with (1.3) and Section 9.3 |
| Nazarov 2000, pp. 239–240 | yes | μ(E) ≥ 1/3, 0 ≤ q ≤ 2, normalized norms (m1) |
| Halász 1983, pp. 259–260 | yes | Theorem 1 and the remark on p. 260 as quoted |
| Lorch–Russell 1988, pp. 297–303 | yes | Corollary 2.1: exponent (γ_0 log 2)n√a, below 3.3n√a for a ≤ 1. Correct |
| Borwein–Erdélyi 2000 | yes | Theorem 2.1, s ∈ (0, 1/2]. Correct |
| Erdélyi, arXiv:1602.02315 | yes | Theorem 2.3. Correct |
| Zhang, arXiv:2607.10501v2 | yes | Theorem 1.1 for all x ≥ 1 (m2); Section 3: elimination operators, Lemma 2.1 is a dual version |
| Friedland, arXiv:2606.24823; Yu–Huang, arXiv:2607.17505 | yes | as described; c3 |
| Friedland–Yomdin, arXiv:1107.0039 | abstract, introduction | ω ≥ μ; c3 |
| [Iv1], [Iv2] (repository), [Iv3] | statements quoted here | Theorems A, B; Corollary 1.4, Theorems 1.5, 1.7, Section 12: numbers and statements agree |
| Turán 1953, Remez 1936 | not opened | standard |

Journal data of [BE00], [Er], [FY], [Hal], [Na00], [YH]: agree with Crossref. My own search (arXiv interface, web) found no earlier result with B(0+) = 0 for general measurable sets and real frequencies.

## 6. Tests by program (evidence only)

- All inequalities between the constants, written from Section 2.5: 7 values of A, 14 values of β from 0.9999999 to 10^{−40}: 5194 checks, no failure.
- Lemma 5.1 and the bookkeeping of Section 6: 2977 artificial sequences (z_j, λ_j), exceptional sets computed exactly: largest measure 0.34, 0, 0.006 of the allowed βn/16; no failure at good levels.
- Lemma 4.1: all inequalities of its proof ((4.5), (4.6), (4.8), the five conditions (2.4), |t−s| + 8R ≤ 2^{−j−2}r and ≤ C_βR) for 60000 random admissible (β, A, n, j, M, X), up to n = 10^{40}, j = 140; l = −1, 0 ≤ l < j and l = j all occur: no failure.
- Lemma 2.1 against the exact best constant (Gram matrix; n ≤ 8, a ≤ 3): quotient ≤ 0.20. Corollary 2.2, k_R, (2.3), Lemma 2.5, (3.2): no contradiction. Lemma 2.4: 1135 random cases with all hypotheses verified, no violation.
- Section 8: constants C_4–C_7, ψ(2x) ≤ 2ψ(x), √x ≤ 1.05ψ(x).

## 7. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili"; acknowledgments sentence present, word for word; no other name of a company or product; no e-mail address; no undefined reference; all 17 references are cited.

## 8. Not checked

The proofs in [Iv1], [Iv2], [Iv3]; items (i)–(viii) of the sheet and their proofs (read for agreement with the new text only); the published pages of Nazarov 2000 after p. 240 and of Halász 1983 after p. 260.

Finished: 29 December 2026, 18:39 PT.
