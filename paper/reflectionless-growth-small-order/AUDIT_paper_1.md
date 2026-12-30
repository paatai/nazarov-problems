Curated by Paata Ivanisvili

# Paper audit 1: `paper/reflectionless-growth-small-order` (N055)

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue. Four minor issues, all in Section 1.3 (what is known), and five cosmetic ones. All theorems and proofs are correct.

Text read: `main.tex`, md5 9a40f4aea3ed7ae21f7f92042b357eea, 669 lines, 13 pages, commit 2fa3287e9. Work: 29 December 2026, 23:40 PT, to 23:52 PT. I did not open the report of the other paper auditor.

## 1. Statements

| Statement | Result | What I checked |
|---|---|---|
| Theorem 1.1 (Section 4) | VALID | 3g = 2s; iteration; end point; all 1 < s ≤ 3, d > s, s = 2 and s = 3 included |
| Theorem 1.2 (Section 5) | VALID | choice of R, renormalization, exponent ((s+3)g'−2s)/(s+1) |
| Theorem 1.3 (Section 3) | VALID | constant depends only on d, s, φ |
| (1.5), (1.6), (2.1) | VALID | s > 1 is used in the first half of (1.6) |
| Lemma 2.1, Lemma 2.2 | VALID | signs after the exchange of x and y; q = 0; ν_R ≤ ν_4R later |
| Lemma 3.1 | VALID | existence of j, geometric sums, far pairs, T_r = 0 for r ≥ diam |
| Lemma 3.2 | VALID | only weak convergence in L²(ν) is used, and it is proved |
| Section 3.2 (3.3 implies 1.3) | VALID | ε → 0 for fixed ϑ, then ϑ → 0 for fixed N, then N → ∞ |
| Lemma 3.4, (3.4) | VALID | factor 1−ϑ; the bracket is O(\|y−x\|²) |
| Lemma 3.6, (3.12) | VALID | derived again, also numerically (test 1); continuation for l = 0, 1 |
| Lemma 3.7 | VALID | all inequalities; also numerically at s → 1, s = 2, s → 3, s = 3 (test 2) |
| Propositions 3.3, 3.5 | VALID | \hat j(0) = 0 and decay against min(ξ², \|ξ\|^{−d}) |
| Lemma 4.1 | VALID | weight r_i/R; no smallness of the density at small scales |
| Lemma 4.2 (new proof, unchecked before) | VALID | derived again below |
| Lemma 5.1, Lemma 5.2, (5.3), (5.4) | VALID | signs of H, \|q\| ≤ C from (5.1), V as a test function |
| Remark 6.1 (unchecked before) | VALID | derived again, also numerically (test 3) |
| Remark 6.2 (no proof given) | plausible | I derived the estimate in outline; it is not used |
| Section 1.3, relation to earlier work | VALID WITH FIX | issues 1–4 |
| Open problems | VALID | |

## 2. The places that needed most care

**Lemma 3.7 for l = 0 (the only delicate sign).** Here p = −(1+ϑ)/2, so N_0 has the argument A = θ(p+a)−θ(p+1)+π/2+arctan(|p|/y)−[θ(q+a)−θ(q)], θ(x) = Im log Γ(x+iy). From a ≤ 2: A ≤ π+[arctan(|p|/y)−arctan((1−|p|)/y)]−[θ(q+a)−θ(q)]. The first bracket is positive, because |p| exceeds ½ by ϑ/2; it is at most ϑy/(y²+1/16). The second one is at least arctan(y/e_0), e_0 = q+a ≤ (d+2)/2. For y ≤ 1 one needs 32ϑ ≤ arctan(1/e_0), for y ≥ 1 the same is enough. So ϑ_0 in the lemma is right, and half of arctan(y/e_0) is left. For s = 3 we have a = 2, and the estimate θ(p+a)−θ(p+1) ≤ arg(p+1+iy) is an equality; the term −[θ(q+a)−θ(q)] is what saves the case, so s = 3 is included. As s → 1 only the constants degenerate (ϑ_0 ≤ (s−1)/4). For s = 2 nothing special happens: the numbers p, q are not poles of Γ for 0 < ϑ < ¼.

**l = 1.** L_1(τ) = O(e^{−ϑτ}) at +∞. For ϑ = 0 it would not be integrable; this is why the third term in (3.4) and ϑ > 0 are needed. The value of (3.12) at Re z = −1−ϑ < −1 is taken to the left of the pole z = −1, with P_1 in place of E_1. Correct.

**Lemma 4.2.** With r_i = 2^{1−i}R: R^{−s}M(R) ≤ Σ2^{(1−i)s}D_{r_i}μ(x) ≤ C∫min{1,(t/R)^s}|U_tμ(x)|dt/t. The parts t < R/T, R/T < t < TR, t > TR give CT^{−s}G_μ, (2 log T)^{1/2}(∫_{R/T}^∞|U_t|²dt/t)^{1/2} and Cω(1)(TR)^{g−s}. Squares, integrated over B(0,R): the left side is R^{−2s}M(R)³ = (R^{−g}M(R))³; the third part gives ω(1)³T^{2(g−s)}R^{3g−2s} = ω(1)³T^{−2s/3}. The second part tends to 0 for fixed T, because ∫G_μ²dμ < ∞. So first R → ∞, then T → ∞. Correct.

**Lemma 5.1.** With ψ_n ↓ 1_I the second integral in (1.2) tends to ∫_{I^c}∫(K(x−y)−K(x))f_1(y)dμ(y)dμ(x) = −∫f_1H dμ, since K is odd. So ½∬_{I×I}K(x−y)(f_1(y)−f_1(x)) = ∫f_1H dμ = ∫χHf dν, and V⁰ contains −χH. With f = 1: |q|∫χdν ≤ Cm ≤ C8^b M(R) ≤ C8^b∫χdν. Correct.

**Remark 6.1.** The bracket for l = 0 is 1/|p|+Ψ(p+1)−Ψ(p+a)+Ψ(q+a)−Ψ(q) → 2+Ψ(½)−Ψ(s/2)+Ψ((d+1)/2)−Ψ((d−s)/2), the difference of the two sides of (6.1). [SF, Prop. 4.3] is what is needed: π−A = E_l+(π−arg(c−½+iy)−arg(c+½+iy)) ≥ E_l > 0 with c = l/2. The remaining limits are uniform in ϑ. Correct; the rest of the paper does not use s ≤ 3.

## 3. Issues

**1 (minor) — Section 1.3, line 108: a known non-existence result is missing.** For d ≥ 3 and 1 < s < 4/3+η_d there is no nonzero nice reflectionless measure [RM, Theorem 1]; it is in the title of [RM], in [Gr, Section 1.7] and on the sheet. So Theorems 1.1 and 1.2 are empty at the end s → 1, and the reader should be told. Replace `For $d-1<s<d$ there is no nice reflectionless measure $\mu\ne0$ \cite[Proposition~3.3]{JN19}. Our theorems contain the case $s=d-1$, which is not part of the question.` by
```latex
For $d-1<s<d$ there is no nice reflectionless measure $\mu\ne0$ \cite[Proposition~3.3]{JN19}, and for $d\ge3$ there is a number $\eta_d>0$ such that there is none for $1<s<\frac43+\eta_d$ \cite[Theorem~1]{RM}. For these $s$ Theorems~\ref{thm:sequence} and~\ref{thm:large} are empty. They contain the case $s=d-1$, which is not part of the question.
```

**2 (minor) — Section 1.3, line 110: [RM, Corollary 4(a)] has a third range.** As printed, the reader must think that the answer is known only for the two ranges. Replace `The answer to the question is yes for $1<s<\frac{1+\sqrt{97}}6\approx1.81$ and for $2<s<\frac{1+\sqrt{17}}2\approx2.56$, if $s<d-1$ \cite[Corollary~4(a)]{RM}.` by
```latex
The answer to the question is yes for $1<s<\frac{1+\sqrt{97}}6\approx1.81$, for $2<s<\frac{1+\sqrt{17}}2\approx2.56$ and, if $d\le11$, for $3<s<\frac{5+\sqrt{217}}6\approx3.29$, always with $s<d-1$ \cite[Corollary~4(a)]{RM}.
```

**3 (minor) — Section 1.3, line 112: normalization of the density in the formula of Tolsa and Verdera.** After "sup r^{−1}ν(B(·,r))" the reader takes θ = lim r^{−1}ν(B(x,r)); this is also how θ is defined in the source, p. 481. With this θ the constant π²/3 is wrong by the factor 4. For ν = f dx on a line c²(ν) = 0 and ∫|PV∫f(t)dt/(x−t)|²f dx = π²∫(Hf)²f = (π²/3)∫f³, so θ must be f (I also checked it numerically: 4.285 against 4.296, with 2f it would be 17.19). In their proof θ is identified with this f.

**4 (minor, credit) — same place.** For s = 1 an inequality of the type (1.4), with an additional term, is known: Tolsa, Theorem 19.1 of his memoir: for finite ν in the plane with linear growth the square integral of the changes ν(B(x,r))/r−ν(B(x,2r))/(2r) is at most Cν(ℝ²)+Cc²(ν). It is the closest earlier result on changes of density and belongs next to [TV].

*Text for 3 and 4:* replace `where $\theta$ is the density of $\nu$. So the density enters there, too, but with a favourable sign.` by
```latex
where $\theta(x)=\lim_{r\to0}(2r)^{-1}\nu(B(x,r))$ is the density of $\nu$. So the density enters there, too, but with a favourable sign. For measures $\nu$ in the plane with $\nu(B(x,r))\le\Lambda r$ Tolsa \cite[Theorems~1.3 and~19.1]{Tol17} proved an inequality of the type of \eqref{eq:square} for $s=1$, with $c^2(\nu)+\nu(\R^d)$ on the right side and a constant that depends on $\Lambda$; it is one half of his characterization of the measures for which the Cauchy transform is bounded on $L^2(\nu)$ by the changes of their density.
```
and add before `\bibitem{Tol26}`
```latex
\bibitem{Tol17}
X.~Tolsa, \emph{Rectifiable measures, square functions involving densities, and the Cauchy transform}, Mem. Amer. Math. Soc. \textbf{245} (2017), no.~1158; arXiv:1408.6979.
```

**5 (cosmetic) — line 60.** That ⟨f⟩_μ does not depend on ψ is in Part I, Section 3.3, not in Part II, Section 2.3. Replace `\cite[Section~2.3]{JN19}. The measure $\mu$ is \emph{reflectionless}` by
```latex
\cite[Section~3.3]{JN18}, \cite[Section~2.3]{JN19}. The measure $\mu$ is \emph{reflectionless}
```

**6 (cosmetic, credit) — Section 1.3, "The method", last sentence.** Lemma 5.2 is a simple version of [RM, Lemma 5.1]. After `Here the second order is smaller than $s$ and tends to $s$.` add
```latex
The estimate for the oscillation of $V$ in Lemma~\ref{lem:modulus} is a simple version of \cite[Lemma~5.1]{RM}.
```

**7 (cosmetic) — line 575.** Two warnings "Token not allowed in a PDF string". Replace the heading by
```latex
\subsection{The function \texorpdfstring{$V$}{V} as a test function}\label{ss:test}
```

**8 (cosmetic) — line 1.** The first line of the file should be `% Curated by Paata Ivanisvili` (rule for all files of the project).

**9 (cosmetic) — Remark 6.1, line 614.** By [SF, Corollary 1.3(d)] the example holds for more dimensions ((6.1) is strict: the difference is 0.018 for d = 15). Replace `for $s=4$ and $6\le d\le11$ all` by
```latex
for $s=4$ and $6\le d\le15$ (see \cite[Corollary~1.3(d)]{SF}) all
```

I inserted all these texts in a copy: it compiles without warnings, 13 pages, 11 references.

## 4. Optional improvements

- O1. Open problem (3): for Ahlfors-David regular measures and s = d−1 the answer is yes (companion paper `flat-reflectionless-measures`); one sentence would help.
- O2. Section 3.2: "the pairs with |x−y| < δ" should be separated by a continuous cut-off, so that weak convergence can be used directly.
- O3. Open problem (2) is meant for those s and d for which nonzero measures exist or may exist; for the others g_* = ∞.

## 5. Quoted results

**Opened and compared; numbers, hypotheses and quotations agree, apart from issues 1–5:**
[RM] (`reflectionless-cubic-identity`): Theorem 3(a), (b) with hypothesis (H), which holds for s ≤ 3; Corollary 4(a); Theorem 7(a). [Gr] (`reflectionless-growth`): Theorem 1 with b_*(2) = 1/5, b_*(3) ≈ 0.0105, b_*(4) ≈ 0.0033; Theorem 3(i). [RAD] (`reflectionless-all-dimensions`): Theorem 1.2, g_s = s−1 for 2 < s ≤ 5; I checked g_s > 2s/3 for s > 3 (Remark 6.1) and that ε depends only on s. [SF] (`riesz-square-function`): Theorem 1.1, Corollary 1.3 (its inequality is not strict; strictness for s ≤ 3, s ≥ d−3 and d ≤ 11 is clear from its proof), Propositions 4.3, 5.3 (the condition with log t is needed there only for equality in (6.1)), 6.5. Jaye-Nazarov II (arXiv v1): Section 2.3, Lemma 10.1, Propositions 3.3, 10.2, Questions 1.2, 10.4 (the quotation is verbatim); I: Lemma 7.1. Tolsa 2026: Question 4.10 (his definition includes L²-boundedness, which nice reflectionless measures have). Chen-Liu-Liu: Theorems 1.1–1.3 with (1.3). Tolsa-Verdera: Theorem 2. Tolsa's memoir: Theorems 1.3, 19.1.
**Not opened:** Stein's book. The Fourier formula was checked through (3.12).

The claims of novelty are right as far as I can see: s = 2 (all d ≥ 3) and the end point for s = 3 in Theorem 1.1; s = 2, 3 in Theorem 1.2; no additional term in Theorem 1.3 for integers s.

## 6. Own tests (`n055_AUDIT_paper_1_code/`, evidence only)

1. Lemma 3.6 for radial densities in ℝ³ (l = 0): Q_0(ρ) by direct quadrature of (3.4) against the multiplier side, s = 1.3, 2 (two values of ϑ), 2.8: agreement to 8 digits.
2. Lemma 3.7: 0 < A < π, (3.14), (3.16) in 10350 cases, s = 1.0001, 1.05, 2, 2.999, 3, d ≤ 1000, l ≤ 100, 10^{−6} ≤ y ≤ 10^6: no violation. m_0(ξ)/min(ξ²,|ξ|^{−d}) ≥ 3.1 in five cases, with the same value for ϑ = ϑ_0 and ϑ = 10^{−4}ϑ_0 up to 2 per cent.
3. Remark 6.1: for eight pairs with s > 3 and (6.1), up to (4,15), (5,12), (20,22): A < π; for (6,12) and (4,16), where (6.1) fails, A > π. The slope at l = 0, y → 0 is the difference in (6.1).

## 7. Sheet and formal points

- Sheet N055: the header, the subsection "The orders 1 < s ≤ 3", both outlines (κ = −2ϑ there), "Novelty and credit" and "What remains open" agree with the paper and are correct. Nothing to change.
- STATUS.md: after the fixes 11 references. The printed PDF agrees with main.tex.
- First page and pdfauthor "Curated by Paata Ivanisvili", acknowledgments sentence, no undefined references, no overfull boxes: in order.
