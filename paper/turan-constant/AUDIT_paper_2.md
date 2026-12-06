# Paper audit 2 — `paper/turan-constant/` ("On the sharp constant in Turán's lemma for exponential sums")

Independent audit by paper auditor 2. No other paper audit was read. Inputs: `main.tex`, `main.pdf`, the five scripts in `code/` with their outputs, `STATUS.md`, the verification record `targets/turan-constant/AUDIT.md`, `targets/turan-constant/NOTE.md`, and the copies of Nazarov's papers under `data/` (page scans of the 1992 note, source of the 1993 paper). All computations ran in `/tmp/aud2`, outside the repository, on at most 2 cores. No git write command was used. This file is the only file written in the repository.

## 1. Summary

**I found no mathematical error.** The following were verified independently, with my own code wherever numerics are involved (details in Section 5):

- **Proposition H.** The explicit 3-term sum satisfies sup_[−1,1] |p_h| < 1. I checked this in 50-digit precision for eight values of h and certified it with rigorous ball-arithmetic bisection for six values. p_h(1+h) = 1 + (3/4)h^{2/3} holds exactly. The inequality 1 + (3/4)h^{2/3} > T_2(1+h) holds exactly on 0 < h < h_1 = 0.0065276722…, so the stated range h ≤ 0.0065 is correct. The analytic proof (Lemma 7.1 and parts (a) and (b)) is correct line by line.
- **Table 1.** I re-certified all eight examples with a different interval library and a different covering argument (second order instead of Lipschitz). My own convex-optimisation search reproduces the paper's optimisers and finds better examples for r = 1.025. I certified those as well.
- **Theorem B and Remark 5.1.** For n = 3, 4, 5 I computed the exact extremal value V(λ;x), certified by a duality sandwich to about 10⁻²⁹. (T − V)/(γ_nσ²) → 1, and (T − V − γ_nσ²)/σ⁴ converges, with no σ³ term even for asymmetric frequency sets. This confirms the O(σ⁴) claim. For n = 2, M_2(r) = 2r − 1 and the formula g_r are confirmed by brute force.
- **Theorem A and related results.** I re-derived Theorem A, A(κ), Corollary A1, Theorem A′, Remarks 4.2 and 4.3, Section 6 and Appendix A, and recomputed every constant.
- **Citations.** I checked the Nazarov quotation and its location (p. 119 of the Russian original) against the page scans. Formula (1.2), Lemma 1.3, Theorem 1.5 and Case 1 of Nazarov 1993 match the source. Bibliographic data agree with DOI metadata and MathSciNet. The Friedland quotation is verbatim.
- **Build and writing rule.** Compilation, PDF metadata, the author line and the writing rule are all correct.

**One substantive issue (R1).** The paper misses the sharp form of Turán's first main theorem, due to Makai (1959) and de Bruijn (1960). The paper's own source [Ge, p. 1] states it. Fed into the paper's Appendix A derivation, it gives:

- A_n ≤ 2^{n/(n−1)}(n−1)/((n−1)!)^{1/(n−1)} < 2e for every n ≥ 2;
- for n = 3, M_3(1 + k/2) = T_2(k+1) for k = 1, 2, …, and A_3 = 2√2. So the lower bound 4·2^{−1/(n−1)} in (1.3) is the sharp constant for n = 3.

As a result, several statements are inaccurate:

- "We are not aware of any improvement of (1.3)" (line 100);
- "the best known bounds are A_n ≤ 4e and A_n ≤ 2e n^{1/(n−1)}" (line 582);
- the comparisons on lines 130, 324 and 328, which overstate what Theorem A improves for fixed n.

**No theorem is affected.** As far as my literature search shows, these all remain new:

- the asymptotic part of Theorem A: A_∞(κ) ≤ A(κ) → 4, which beats the classical 2e for κ < 0.0573;
- Theorem A′, Theorem B and Proposition H;
- the exact n = 2 computation.

A small quotation slip (R2) also needs fixing.

## 2. FINAL VERDICT

**PASS WITH MINOR REVISIONS.**

R1 is mandatory before release. It is a text-only change and no proof changes. I test-compiled the exact wording below in a scratch copy: three passes, no warnings, 15 pages. I also checked the mathematics of the inserted appendix paragraph. R2 is a one-word correction.

## 3. Required changes

### R1. The sharp power-sum constant of Makai and de Bruijn (background, comparisons, Appendix A)

**Source.** After stating Satz VII (factor (n/(2e(m+n)))^n, right-hand side with min_j |z_j|^ν), [Ge, p. 1] says:

> "In 1958 I. Dancs [2] proved that the factor (n/(2e(m+n)))^n in (1.1) may be replaced by (1/2e)(n/(2e(m+n)))^{n−1}. In 1959 E. Makai [3] and in 1960 N.G. de Bruijn [4] found independently the best possible value for this constant, viz. {Σ_{j=0}^{n−1} 2^j C(m+j, j)}^{−1}."

This is confirmed in three further ways:

- The opening paragraph of de Bruijn's paper says that Makai determined the best-possible constant in Turán's first main theorem and that de Bruijn obtained it independently with a shorter proof.
- A later survey quotes the same constant: D. Batenkov and Y. Yomdin, *Taylor domination, Turán lemma, and Poincaré–Perron sequences*, Contemp. Math. 659 (2016), Theorem 3.2 and the remark after (3.7).
- My 60-digit check (Section 5.7) agrees.

**Consequences.** Write P_{m,n} = Σ_{j=0}^{n−1} 2^j C(m+j, j). The derivation of Appendix A uses z_j = e^{−iλ_jδ}, so |z_j| = 1. It gives:

1. M_n(r) ≤ P_{m,n} with m = ⌈(n−1)(r−1)⌉ − 1, for r > 1.
2. A_n ≤ 2^{n/(n−1)}(n−1)/((n−1)!)^{1/(n−1)} < 2e for all n ≥ 2. The proof is in edit (g) below.
   - Values: 4.000 (n = 3), 4.160 (n = 4), 4.298 (n = 5), 4.688 (n = 10), 5.300 (n = 100), 5.417 (n = 1000).
   - The bound is below 5.431 exactly for 2 ≤ n ≤ 4307 (checked up to n = 6000; increasing for n ≥ 3).
   - Numerically, the sharper bound 2(n−1)/((n−1)!)^{1/(n−1)} also holds for 3 ≤ n ≤ 40, because P_{m,n}((n−1)/(m+n−1))^{n−1} is nondecreasing in m (exact rational check for m ≤ 3000). Its values are 3.302 (n = 4), 3.614 (n = 5) and 4.340 (n = 10).
3. For n = 3, P_{m,3} = 2m² + 8m + 7 = T_2(m+2). (The equally spaced nodes −1, 0, 1 are the Chebyshev nodes of degree 2.) Hence M_3(1 + k/2) = T_2(k+1) for k = 1, 2, …, and A_3 = 2√2.

**Comparison with Theorem A.**

- With θ = κ, A(κ) < 2e only for κ < 0.0304.
- With the best θ, 4·exp(min_θ{6.4θ + κ(2.3 + (2/π)log(1 + 1/(4θ)))}) < 2e only for κ < 0.0573. The paper's κ = 0.057 example sits at that edge.
- For fixed n, Theorem A (with the best θ) gives a smaller constant than item 2 only when κ is below the threshold for that n:

| n | κ must be below |
|---|---|
| 3 | never |
| 5 | 0.011 |
| 10 | 0.027 |
| 20 | 0.039 |
| 100 | 0.052 |
| 1000 | 0.0565 |

**Exact edits.** Line numbers refer to the current `main.tex`.

(a) Line 96. Replace "So the classical statements give" by

```
So Tur\'an's lemma and Lemma~\ref{lem:poly} give
```

(b) Line 100. Replace the last sentence "We are not aware of any improvement of~\eqref{eq:range} or of $A_\infty\le2e$." by

```
Makai \cite{Ma} and de Bruijn \cite{dB} found the best constant in Tur\'an's first main theorem (see \cite[p.~1]{Ge}). The same derivation then gives $A_n\le2^{n/(n-1)}(n-1)/((n-1)!)^{1/(n-1)}<2e$ for every $n\ge2$; for $n=3$ it gives $M_3(1+\frac k2)=T_2(k+1)$ for $k=1,2,\dots$, and hence $A_3=2\sqrt2$, the lower bound in~\eqref{eq:range} (Appendix~\ref{app:turan}). We are not aware of any further improvement of~\eqref{eq:range}, or of any improvement of $A_\infty\le2e$.
```

(c) Line 130. Replace "Theorem~A gives a constant below $5.431<2e$ when $\Lambda(p)|I|\le0.057(n-1)$ (Remark~\ref{rem:compare})." by

```
Theorem~A gives a constant below $5.431<2e$ when $\Lambda(p)|I|\le0.057(n-1)$ (Remark~\ref{rem:compare}); this improves the classical bound $A_\infty\le2e$ in that regime, although for each $n<4308$ the classical bound for $A_n$ is below $5.431$ (Appendix~\ref{app:turan}).
```

(d) Line 324. Replace "so Corollary~A1 improves Tur\'an's constant $4e$ when $\kappa\le0.105$." by

```
so Corollary~A1 improves Tur\'an's constant $4e$ when $\kappa\le0.105$; it improves the classical bound $A_n<2e$ of Appendix~\ref{app:turan} only when $A(\kappa)$ is below that bound, which requires $\kappa<0.0304$ and $n$ large.
```

(e) Line 328. Replace "As $5.431<2e$, in this regime Theorem~A also improves the bound $A_n\le2e\,n^{1/(n-1)}$ of Appendix~\ref{app:turan}, for every $n$." by

```
As $5.431<2e$, in this regime Theorem~A improves the asymptotic bound $A_\infty\le2e$; for a fixed $n$ it improves the bound $A_n\le2^{n/(n-1)}(n-1)/((n-1)!)^{1/(n-1)}$ of Appendix~\ref{app:turan} only when $n\ge4308$.
```

(f) Line 582. Replace "there the best known bounds are $A_n\le4e$ and $A_n\le2e\,n^{1/(n-1)}$ (Appendix~\ref{app:turan})." by

```
there the best known bounds are $A_n\le2^{n/(n-1)}(n-1)/((n-1)!)^{1/(n-1)}<2e$ and $A_\infty\le2e$, from the sharp form of Tur\'an's first main theorem (Appendix~\ref{app:turan}).
```

In the same paragraph, replace "Between these two ranges we know nothing better than Tur\'an's bounds." by

```
Between these two ranges we know nothing better than the bounds of Appendix~\ref{app:turan}.
```

(g) Appendix A, line 633. Insert a new paragraph between "…uniformly in $r$." and "We did not check the page numbers…":

```
Dancs \cite{Da} replaced the factor $(n/(2e(m+n)))^n$ by $(2e)^{-1}(n/(2e(m+n)))^{n-1}$, and Makai \cite{Ma} and de Bruijn \cite{dB} found the best possible factor, $1/P_{m,n}$ with $P_{m,n}=\sum_{j=0}^{n-1}2^j\binom{m+j}j$ \cite[p.~1]{Ge}. With the same choices as above ($|z_j|=1$) this gives $|p(x_0)|\le P_{m,n}\sup_J|p|$, where $m+1=\lceil(n-1)(x_0-\beta)/|J|\rceil\le\lceil(n-1)(r-1)\rceil$. For $j\le n-1$ we have $\binom{m+j}j\le\binom{m+n-1}{n-1}\le(m+n-1)^{n-1}/(n-1)!$, and $m+n-1<(n-1)r$, so $M_n(r)<2^n((n-1)r)^{n-1}/(n-1)!$. Hence $A_n\le2^{n/(n-1)}(n-1)/((n-1)!)^{1/(n-1)}$, which is less than $2e$ because $(n-1)!\ge\sqrt{2\pi(n-1)}\,((n-1)/e)^{n-1}$ and $2\pi(n-1)>4$. For $n=3$ we have $P_{m,3}=2m^2+8m+7=T_2(m+2)$. If $k\ge1$ is an integer and $1+\frac{k-1}2<r\le1+\frac k2$, then $m\le k-1$ and therefore $M_3(r)\le T_2(k+1)$; by Lemma~\ref{lem:poly} equality holds at $r=1+\frac k2$. Moreover $M_3(r)^{1/2}/r<2T_2(k+1)^{1/2}/(k+1)<2\sqrt2$, so $A_3=2\sqrt2$ by~\eqref{eq:range}.
```

(h) Bibliography, in alphabetical order. Put [Da] and [dB] after [BE], and [Ma] after [Le]:

```
\bibitem[Da]{Da} I.~Dancs, \emph{On an extremal problem}, Acta Math. Acad. Sci. Hungar. \textbf{9} (1958), 309--313.

\bibitem[dB]{dB} N.~G.~de Bruijn, \emph{On Tur\'an's first main theorem}, Acta Math. Acad. Sci. Hungar. \textbf{11} (1960), 213--216.

\bibitem[Ma]{Ma} E.~Makai, \emph{The first main theorem of P.~Tur\'an}, Acta Math. Acad. Sci. Hungar. \textbf{10} (1959), 405--411.
```

The data come from the reference list of [Ge] (p. 20) and match the DOI metadata: 10.1007/BF02020259, 10.1007/BF02020939 and 10.1007/BF02024505. I could see only the opening paragraph of de Bruijn's paper. The statement used is the one in [Ge, p. 1], which the paper already cites for Satz VII.

### R2. Hypothesis of Satz VII as quoted (line 629)

[Ge, p. 1] states Satz VII for "m ≥ −1 an integer", but the paper's quotation says "an integer $m\ge0$". The case actually used, m ≥ 0, is unaffected. Replace

```
for $b_j,z_j\in\CC$ and an integer $m\ge0$ there is
```

by

```
for $b_j,z_j\in\CC$ and an integer $m\ge-1$ there is
```

## 4. Optional suggestions

- **O1 (abstract).** After "Nazarov remarked that the sharp constant is unknown even for two intervals." consider adding: "For $n=3$ it is $2\sqrt2$, by the sharp form of Tur\'an's power-sum theorem." Without this, a reader of the abstract may think that n = 3 is open.
- **O2 (Question 8.4).** Add: "For $n=3$, $M_3(r)=T_2(2r-1)$ at least for $r\in\{\frac32,2,\frac52,\dots\}$ (Appendix~\ref{app:turan})." This complements Proposition H, which shows that equality fails for r close to 1.
- **O3 (line 633).** "limsup_n M_n(r)^{1/(n−1)} ≤ 2er" can be sharpened. With the sharp constant, P_{m,n} < 2^n C(m+n−1, n−1) and m + n − 1 ≈ (n−1)r give limsup_n M_n(r)^{1/(n−1)} ≤ 2r^r/(r−1)^{r−1}, which is less than 2er. For example, at r = 2 this is 8, against 2er = 10.87 and ρ(2) = 5.83.
- **O4 (Theorem B(a)).** The remainder could be stated as O(σ⁴) in the theorem itself, citing Remark 5.1. The remark's proof is correct, and the exact-V numerics in Section 5.3 confirm it, including the absence of a σ³ term for asymmetric directions.
- **O5 (Table 1).** Optimised examples for r = 1.025 give larger certified ratios than the hand-made n = 3 example (ratio 1.0175). Both use the paper's family with ε = 10⁻⁵ and φ = 0, and I certified both with my own interval code. They could be added or substituted.

| n | r | ratio ≥ | Λ | a₀ | a₁ | a₂ | b |
|---|---|---|---|---|---|---|---|
| 3 | 1.025 | 1.034822 | 12.54 | 0.002616 − 0.008863i | 0.876561 + 0.258700i | — | 0.118303 − 0.400849i |
| 4 | 1.025 | 1.079678 | 23.10 | −0.575630 − 0.135626i | 0.006424 − 0.027264i | 1.648083 + 0.388310i | 0.427544 + 0.100735i |

- **O6 (Proposition 6.1 and §8).** The cluster condition |Ω − λ_c||J| ≥ (2n−1)π + δ|J| (lines 446, 454, 582, 585) can be weakened to 2(n−1)π + δ|J|. The proof only uses |Ω − λ||J| ≥ 2(n−1)π.
- **O7 (scope of "B+1 cannot be lowered", lines 169 and 446).** Example 6.2 has q ∈ ℰ_2, so it is an n = 3 statement. The same example also satisfies the hypothesis for n ≤ 8, since 15π − 2ε ≥ 2(n−1)π. Larger n need a larger Ω, for example Ω + 5πj, together with a smaller c. Consider writing "(already for $n=3$)".
- **O8 (build).** A fresh build needs three pdflatex passes. After two passes, rerunfilecheck reports that `main.out` has changed. This is cosmetic.
- **O9 ([Tu1], [Tu2]).** The publishers are omitted. The reference list of [Ge] gives the Budapest academy press for [Tu1]. For [Tu2], the series "Pure and Applied Mathematics" and "with the assistance of G. Halász and J. Pintz" could be added. Whether to add publisher names is the coordinator's decision under the writing rule.
- **O10 (for the coordinator, not the paper).** `catalog/papers/P004.md` gives the English pages of Nazarov 1992 as 117–123. They are 195–198; the paper is correct.

## 5. Verification record

### 5.1 Proposition H and Lemma 7.1

**Analytic check.** I verified the expansion 1 − |p|² = (4/9 + 2δ/3)(1 − cos ϑ) − 2δ − δ², and every numerical bound used in the proof:

- 15/(4s) = 5.68038 < 5.681;
- 50/π² = 5.066 > 27/8;
- 1 − cos 5.681 = 0.1759 > 0.175;
- (9/2)h^{2/3}(3/4 − πs/5) = 0.05254 < 0.0526 at h = 0.0065;
- a(2+h) > −2/3;
- in part (b): arccosh(1+h) ≤ √(2h), cosh 0.1415 = 1.010028, and (0.75/1.0101)³ = 0.40935;
- (3/4)·2^{2/3} = 1.19055 ≥ 1.19.

All are correct.

**High precision.** I used a grid of 400 points per period of cos(Ωu), followed by 50-digit golden-section refinement. Here G = (3/4)h^{2/3}, so p_h(1+h) = 1 + G.

| h | max_J \|p_h\| | 1 − max | (1+G) − T₂(1+h) |
|---|---|---|---|
| 0.0065 | 0.997275601 | 0.0782 h^{2/3} | 3.73e−5 |
| 0.006 | 0.997394138 | 0.0789 h^{2/3} | 6.92e−4 |
| 0.005 | 0.997651389 | 0.0803 h^{2/3} | 1.88e−3 |
| 0.003 | 0.998270143 | 0.0832 h^{2/3} | 3.58e−3 |
| 0.001 | 0.999138976 | 0.0861 h^{2/3} | 3.50e−3 |
| 1e−4 | 0.999811387 | 0.0875 h^{2/3} | 1.22e−3 |
| 1e−5 | 0.999959281 | 0.0877 h^{2/3} | 3.08e−4 |
| 1e−6 | 0.999991225 | 0.0878 h^{2/3} | 7.1e−5 |

- At h = 0.0065 the maximum is attained at t = 0.96288, where Ωu ≈ 2π.
- p_h(1+h) = 1 + G exactly; for example 1.02612182412956 at h = 0.0065.

**Rigorous.** I ran an adaptive bisection in Arb ball arithmetic (python-flint 0.9.0) on exact rational cells of u ∈ [h, 2+h]. Each cell is bounded by the mean-value form F(m) + F′(U)(U − m), where F = |p_h|². This certifies sup_J |p_h|² < 1 for h ∈ {0.0065, 0.005, 0.003, 0.001, 10⁻⁴, 10⁻⁵}. The runs used 384, 454, 641, 1324, 6154 and 28566 cells; the largest cell bound at h = 0.0065 is 0.99590.

**Range.** Since T_2(1+h) = 1 + 4h + 2h², the excess is (3/4)h^{2/3} − 4h − 2h²:

- +3.73e−5 at h = 0.0065;
- +9.76e−8 at h = 0.0065276;
- −3.74e−8 at h = 0.0065277;
- negative at h = 0.007 and h = 0.01.

The root is h_1 = 0.0065276722794010909066 (h_1 = x³ with 4x + 2x⁴ = 3/4). The stated range is correct.

### 5.2 Certified counterexamples (Tables 1 and 2) and my own search

**Own certifier.** I used mpmath 1.3.0 interval arithmetic (`iv`, 50 digits), which is independent of the paper's Arb code.

- The sum is expanded exactly as q(t) = Σ_j C_j e^{ijεt} + b e^{iφ}e^{iΛt}, with rational C_j = Σ_{k≥j} a_k (iε)^{−k} C(k,j)(−1)^{k−j}.
- Each cell of half-width d is covered by max_± |q(m) ± d·q′(m)| + M₂d²/2, a second-order bound with M₂ ≥ sup|q″|. The cushion is at most 10⁻⁶.
- Before certifying, the expansion was checked against the u_ε form to 10⁻¹².

Results for the paper's eight examples (25.8 s in total). Every bound is at least as good as the paper's:

| n | r | sup_J \|q\| ≤ | \|q(x₀)\| ≥ | ratio ≥ |
|---|---|---|---|---|
| 3 | 1.015 | 1.00000209 | 1.16784415 | 1.041043 |
| 3 | 1.025 | 1.08923923 | 1.33560589 | 1.017579 |
| 3 | 1.05 | 1.00000225 | 1.43990106 | 1.014013 |
| 3 | 1.06 | 1.00000235 | 1.52072151 | 1.007899 |
| 4 | 1.015 | 1.00000305 | 1.40966215 | 1.100515 |
| 4 | 1.05 | 1.00000323 | 2.03577656 | 1.005815 |
| 5 | 1.005 | 1.00000530 | 1.32113938 | 1.134962 |
| 5 | 1.025 | 1.00000888 | 2.03680502 | 1.069713 |

Table consistency:

- The rounded Table 1 entries agree with the script output.
- The T_{n−1}(x₀) values are exact.
- The Table 2 coefficients match `find_examples.txt`.
- The remark on line 574 is correct: for n = 3, Λ|J| = 11.38 < 4π at r = 1.06, while Λ|J| = 44.52 ≥ 4π at r = 1.015.

**Own search.** I used a second-order cone program (cvxpy 1.9.4 with the CLARABEL solver). The polynomial part is in a Chebyshev basis; there are 1500 constraints with exchange refinement on a grid of about 60k points; Λ is scanned and then refined with 25 golden-section steps. It reproduces the paper's optimisers:

| n | r | my Λ | my ratio | paper's Λ | paper's ratio |
|---|---|---|---|---|---|
| 3 | 1.06 | 5.685 | 1.007907 | 5.69 | 1.007911 |
| 4 | 1.05 | 16.48 | 1.005821 | 16.48 | 1.005822 |
| 5 | 1.025 | 30.63 | 1.069727 | 30.63 | 1.069727 |
| 5 | 1.005 | 94.17 | 1.134728 | 100.46 | 1.134973 |

For (5, 1.005) my search found a different local optimum; the paper's is slightly better. For r = 1.025 the search found new optima: n = 3 at Λ = 12.54 (ratio 1.035690) and n = 4 at Λ = 23.10 (ratio 1.080240).

I rounded my own candidates (coefficients to 6 decimals, Λ to 2 decimals, ε = 10⁻⁵) and certified them with my interval code:

| n | r | certified ratio ≥ |
|---|---|---|
| 3 | 1.025 | 1.034822 |
| 4 | 1.025 | 1.079678 |
| 5 | 1.025 | 1.068558 |
| 5 | 1.005 | 1.134576 |

### 5.3 Theorem B and Remark 5.1 (exact extremal values)

**Method.** I computed V(λ;x) exactly by solving the stationarity equations (|f|²)′(t_j) = 0 at the interior nodes with 40-digit root finding, keeping the endpoints ±1 fixed. The duality sandwich S/sup_J|f| ≤ V ≤ S certifies the value, since sup_J |f| − 1 ≤ 5e−29 in every run.

**Cases.**

- Frequency directions μ: [−3, 1, 2] and [−1, 0, 1] (n = 3); [−3, −1, 0, 4] and [0, 0.1, 0.2, 5] (n = 4); [−4, −1, 0, 2, 3] and [0, 1, 2, 3, 10] (n = 5).
- Points x ∈ {1.2, 1.5, 3}.
- Spreads σ ∈ {0.4, 0.2, 0.1, 0.05, 0.025, 0.0125}.

**Findings.**

- (T − V)/(γ_nσ²) → 1. At σ = 0.0125 every value lies within 1.5e−5 of 1; for example 0.99999805 for n = 3, x = 1.5.
- (T − V − γ_nσ²)/σ⁴ converges as σ → 0, so there is no σ³ term even when Σμ_k³ ≠ 0. The limit depends on the direction. At σ = 0.0125:

| n | μ | x = 1.2 | x = 1.5 | x = 3 |
|---|---|---|---|---|
| 3 | [−3, 1, 2] | 5.28e−5 | −0.00293 | −0.74999 |
| 4 | [−3, −1, 0, 4] | 3.39e−5 | −0.00361 | −1.90249 |
| 4 | [0, 0.1, 0.2, 5] | — | −0.00297 | −2.00573 |
| 5 | [−4, −1, 0, 2, 3] | −1.42e−4 | −0.00575 | −5.14664 |
| 5 | [0, 1, 2, 3, 10] | — | −0.00477 | −5.91957 |

- V(−λ) = V(λ) holds exactly.
- The value S at Chebyshev nodes differs from V by O(σ⁴) in relative terms: about 1–2.4e−10 at σ = 0.05 for n = 4, 5, and below 10⁻²⁵ for n = 3. The interior optimal nodes move by O(σ²).
- The numerical claims in Remark 5.1 are confirmed: the quotient lies within 4·10⁻⁴ of 1, the Step 5 bound lies within 10⁻⁹S, and (T − S − γσ²)/σ⁴ is nearly constant.
- γ_n checks against these values: γ_3(1.5) = 0.234375, γ_4(3) = 21, γ_5(3) = 81.6.

**Analytic check.**

- Remark 5.1: w_j(−λ;x) = conj(w_j(λ;x)), so S is even in λ. Also w_j(0;x) = ℓ_j(x) ≠ 0 on K, so |w_j| is real-analytic near λ = 0. An even real-analytic function has no odd Taylor terms, so the remainder is O(σ⁴). The argument is correct.
- Steps 1–5 of the proof: the coefficients a_k = (−i)^k e_k(λ) with |a_k| ≤ 2^nσ^k; R_P; Grönwall along segments in the convex set U; the weight expansion; g = −2γ_n via ω(t)(t + c) with c = 0; and the lower bound near interior nodes and endpoints. All are correct.
- Sanity check for n = 2: sin(xa)/sin a = x − x(x²−1)σ²/12 + … = T_1 − γ_2σ².

### 5.4 n = 2 (Proposition 1.1)

I maximised sup_I|p|/sup_J|p| by brute force over z = β/α (|z| ≤ 1, polar grid plus Nelder–Mead) and over the position of J inside I. The cases were r ∈ {1.05, 1.5, 2, 4} and Λ|J| ∈ {0.1, 0.6, 1.6, 2.4, 4, 5.6, 7}.

- The maximum equals g_r(Λ|J|/4) to within 9.5e−8 in every case.
- It is attained with J at an end of I.

So M_2(r) = 2r − 1 and A_2 = 2. I also checked the proof by hand: the monotonicity of g_r, the junctions of its three pieces, and the use of Jordan's inequality.

### 5.5 Theorem A, Corollary A1, Theorem A′, Remarks 4.2 and 4.3

**Theorem A, steps re-derived:**

- Lemma 4.1, by Stieltjes integration by parts;
- the oscillation bound θ²W²Σ_W/(1−θ);
- |Re β| ≤ √(π(n−1+N)Σ_W), turned into 3√π·θ(u+v) by AM–GM, using n − 1 + N ≤ 2u + v;
- the window zeros: ∫_0^M log(1 + b/x)dx ≤ b(1 + log(1 + 1/(4θ))) with M/b = 1/(4θ);
- the argument increment along a zero-free vertical line, via (4.6) with W′ = η → 0;
- Lemma 2.3(a) for open strips, extended to closed strips by a limit;
- d_(i) ≥ π(i − n + 1)/Λ and the factor bounds for 𝒩_2.

**Constants:**

- 3√π + 1 = 6.3174 ≤ 6.4.
- (log 4 + 3)/π + 3/(2√π) = 2.2425 ≤ 2.3.
- A(0.105) = 10.818 < 4e = 10.873; A(κ) = 4e at κ ≈ 0.10556.
- Remark 4.2 (θ = 0.00555, κ = 0.057): the exponent is 0.305587 < 1 − log 2 = 0.306853, and 4e^{0.3056} = 5.42968 < 5.431. The best θ for κ = 0.057 is about 0.00555.
- Remark 4.3 (θ ∈ (1/2, 1]) is correct.

**Theorem A′.** With s = max{1, 1/2 + r/(ρ − 1)}, each factor is at most 1 + r/(s − 1/2) ≤ ρ. The quantity c(r, θ), the limit statements and the monotonicity in n are all correct.

**Section 2 lemmas:**

- Lemma 2.1: the sign pattern of the Lagrange basis at x > 1 and T_m(y_j) = (−1)^{m−j}.
- Inequality (2.2), including ρ(r) ≤ 4r − 2.
- Lemma 2.2: |u_ε(t) − t| ≤ εt²/2.
- The Hadamard-genus remark.

All are correct.

### 5.6 Section 6

- **Proposition 6.1.** The kernel K = χ_1 * … * χ_{n′} with a_k = π/ξ_k ≤ 1/(n−1) satisfies K̂(±ξ_k) = 0 and supp K ⊂ J. Parts (i)–(iii) follow, and the cluster corollary holds with slack (see O6).
- **Example 6.2.** −2 + 4c + 2c²Ω² = −0.06347 < −0.063; p(1.4) = 1.44; sup_J|p| = 0.96; and 1.44 > 1.384.
- **Corollary 6.3** is correct.

### 5.7 Appendix A, and the Makai–de Bruijn consequences

**Appendix A as written.**

- (A.1) matches formula (1.2) of Nazarov 1993, §1.1, verbatim, including "for all m ∈ Z₊" and "(with the constant A = 4e)".
- The step m + n − 1 < (n − 1)r and both consequences are correct.
- The Satz VII formula matches [Ge, p. 1], apart from the hypothesis on m (R2).
- The (2er)^n consequence is correct.

**Consequences in R1.**

- P_{m,3} = T_2(m+2) holds symbolically and was also checked for m ≤ 10⁴.
- The bounds in items 2 and 3 of R1 were derived above and test-compiled as edit (g).

**Sharp-constant check in 60-digit arithmetic.** For given z, the best constant equals Σ_k |c_k|, where Q(x) = Σ_{k=m+1}^{m+n} c_k x^k is the unique polynomial with Q(z_j) = 1. I tested n = 4, 5 and m = 0, 1, 3, with 6000 random configurations each, both unimodular and with |z_j| ≥ 1.

- The maximum never exceeded P_{m,n}.
- It tends to P_{m,n} as the z_j coalesce; for example 48.99993 against 49, and 768.9945 against 769.
- Caveat: double-precision solves of these near-coalescent Vandermonde systems give spurious values up to 1% above P_{m,n}, so this check needs high precision.

### 5.8 Scripts in `code/`

All five scripts were rerun on copies in `/tmp`. Every output is identical to the committed `.txt` file.

| script | run time |
|---|---|
| `check_constants.py` | — |
| `check_prop_H.py` | about 10 s |
| `certify_counterexamples.py` | 6.4 s |
| `check_theorem_B.py` | 0.36 s |
| `find_examples.py` | 5 min 50 s |

`STATUS.md` notes that `find_examples.py` had not been rerun before; it now has.

### 5.9 Citations

- **[Na1]** Zap. Nauchn. Sem. POMI 201 (1992), 117–123, checked against the page scans:
  - p. 117: Havin's first question, Turán's lemma with (4e|I|/|J|)^{n−1}, and "лемма Турана ([7], 1953 г.)";
  - p. 118: the constant 315;
  - p. 119: the quoted sentence, verbatim, including (∗). The English rendering in the paper is faithful.
  - English translation: J. Math. Sci. 78 (1996), no. 2, 195–198, DOI 10.1007/BF02366034.
- **[Na2]** Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5 (1994), no. 4, 663–717 (MR1246419). Everything the paper attributes to it matches the source:
  - §1.1, formula (1.2);
  - Lemma 1.3 (open strip, (n−1) + λΔ/(2π)), with the argument increment π(n−1) from its proof;
  - Theorem 1.5 (constant 316, I = [−1/2, 1/2]);
  - Case 1 (λ ≤ n−1), which gives 154 via Hadamard factorization, Langer's lemma, the argument increment and Cartan's lemma.
- **[La]** Bull. Amer. Math. Soc. 37 (1931), no. 4, 213–239. Correct.
- **[BE]** Math. Ann. 316 (2000), no. 1, 39–60, DOI 10.1007/s002080050003. Correct; it concerns real exponents, as the paper says.
- **[Ge]** Report ZW 1968-013, Mathematisch Centrum, Amsterdam (22-page scan). p. 1 is as described, apart from R2. Its reference list (p. 20) supplies the data for R1(h).
- **[Fr]** arXiv:2606.24823v1, O. Friedland, June 2026. The title is correct, and the quoted sentence appears verbatim right after Theorem 1.1.
- **[Le]** Translations of Mathematical Monographs 150 (1996). Correct.
- **[Iv]** Matches the companion paper `paper/abn-constant/`, which has the same title.
- **[Tu1], [Tu2]** Titles and years are correct; publishers are omitted (see O9). Later surveys also state the exponent-n form (2e(a+d)/d)^n of Turán's lemma, which is consistent with Appendix A.

### 5.10 Novelty search

I ran web and bibliographic searches such as "sharp/optimal constant Turán lemma exponential sums", "Remez inequality exponential sums Chebyshev extremal small frequencies", "Turán–Nazarov inequality constant" and "two exponentials Remez sharp". I also looked at works citing Nazarov 1993. Relevant works found:

- Friedland–Yomdin, Studia Math. 218 (2013): the metric-span version, with an absolute constant.
- Friedland 2026 [Fr]: a modular proof; no sharpness is claimed.
- A 2026 fractal Turán–Nazarov preprint (arXiv:2607.17505): uses Turán's 4e.
- Erdélyi's sharp Remez-type inequality for even trigonometric polynomials (arXiv:1809.07466): integer frequencies on the period, a different problem.
- Borwein–Erdélyi [BE]: real exponentials.
- Erdélyi's survey on Lorentz's inequalities: states Turán's lemma with exponent n.
- Batenkov–Yomdin (2016): Taylor domination; quotes de Bruijn's sharp constant.

None of these determines or improves the interval constant beyond the classical results. The only relevant item the paper missed is the Makai–de Bruijn constant and its consequences (R1). Theorems A, A′ and B and Proposition H appear new.

### 5.11 Compilation, metadata, writing rule

- **Build.** pdflatex in `/tmp` gives no errors, no overfull or underfull boxes and no undefined references; 14 pages. A fresh build needs three passes (O8).
- **Metadata.** Title "On the sharp constant in Turán's lemma for exponential sums"; Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- **Committed PDF.** The rebuilt PDF has the same text as the committed `main.pdf` (compared with pdftotext) and the same size, 508 783 bytes.
- **Rendering.** The Cyrillic quotation renders correctly (T2A encoding).
- **Author line.** "Curated by Paata Ivanisvili", exactly, on the title page and in the running heads, with no affiliation or e-mail.
- **Writing rule.** In `main.tex` and in the PDF text, company and product names appear only in the required acknowledgment line. That line is exact and is the last line before the bibliography. The keyword scan's other hits ("Mathematical", an array operator) are false positives.
- **Patched copy.** The patched copy with edits R1(a)–(h) and R2 builds cleanly (three passes, no warnings, 15 pages), and its metadata are unchanged.

### 5.12 Scratch files

All scratch files are in `/tmp/aud2` and are not committed:

- `orig/`: copies and reruns of the five scripts;
- `propH_check.py`, `certify_iv.py`, `certify_new.py`, `certify_new5.py`: Proposition H and certification code;
- `search.py`: the convex-optimisation search;
- `thmB_exact.py`, `n2_check.py`: Theorem B and n = 2 checks;
- `mdb.py`, `mdb_check.py`, `mdb_check2.py`, `thresholds.py`, `thresholds2.py`: Makai–de Bruijn checks and thresholds;
- `build/`: rebuild of the committed paper;
- `patch/`: the test build with the proposed edits;
- `*.txt`: all outputs.

## Re-review

**Version reviewed.** `main.tex` (726 lines) and `main.pdf` (16 pages) as committed in `0b097f2`. I compared them line by line with the version I audited (`864bbac`, 662 lines). I read `REVISIONS.md`; I did not read the other audit. Scratch work for the re-review is in `/tmp/aud2/rev`, `/tmp/aud2/rle2` and `/tmp/aud2/rebuild2`.

### Summary

Both of my required changes are applied correctly. The new material survives independent checking, and I found no mathematical error in any changed passage. The new material is:

- the Makai–de Bruijn range (1.4) and A_3 = 2√2;
- the new bound (1.5) for |I| ≤ 2|J|;
- the fixed-ratio bound (A.4);
- the n = 2 discussion;
- the Zhang and Tikhonov–Yuditskii citations;
- the two new certified examples.

The paper builds cleanly in two passes, and all five scripts reproduce their committed outputs byte for byte. One sentence in §1.2 is imprecise; I list it as an optional suggestion (O-R1).

**FINAL VERDICT (re-review): PASS.**

### R.1 My required changes

- **R1(a).** Done. The misattributed lead-in "So the classical statements give" is gone. (1.4) is now introduced by "Applied to the values of p at equally spaced points, the sharp factor gives (Appendix A)" (l. 103).
- **R1(b)** (§1.2, l. 99–111). Done, in expanded form, and correct:
  - Dancs, Makai and de Bruijn are credited; the word "independently" matches [Ge, p. 1].
  - (1.4) reads 4·2^{−1/(n−1)} ≤ A_n ≤ c_n < 2e and 4 ≤ A_∞ ≤ 2e.
  - M_3(1 + k/2) = T_2(k + 1) and A_3 = 2√2 are stated.
  - The paragraph ends "We are not aware of any improvement of A_∞ ≤ 2e."
- **R1(c)** (l. 141). Done, reworded: "for each fixed n ≤ 4307, however, the classical bound for A_n in (1.4) is itself below 5.431". This is correct, since c_4307 < 5.431 < c_4308. The added "smaller than 2e for κ ≤ 0.0303" is also correct: A(κ) = 2e at κ ≈ 0.030335.
- **R1(d), R1(e)** (Remark 4.2, l. 335–339). Done, reworded. "A(0.105) < 4e and A(0.0303) < 2e" is correct. So is "for a fixed n Theorem A improves c_n only if c_n > 5.431, i.e. only for n ≥ 4308".
- **R1(f)** (§8, l. 597). Done; the statement is now also restricted to r > 2.
- **R1(g)** (Appendix A). Done, and split into subsections. I re-derived every step (see R.4).
- **R1(h)** (bibliography). Done; [Da], [dB] and [Ma] now carry "no. 3–4". Volumes, issues, pages and years agree with the DOI metadata of 10.1007/BF02020259, 10.1007/BF02024505 and 10.1007/BF02020939.
- **R2** (l. 636). Done: Satz VII is quoted with m ≥ −1, as in [Ge, p. 1].

A text search finds no stale statement: no "4 ≤ A_∞ ≤ 4e", no "A_n ≤ 2e n^{1/(n−1)}" given as the best bound, and no "Turán's bounds" as the best known bounds.

### R.2 The new bound (1.5): sup_I|p| ≤ e(4r)^{n−1} sup_J|p| for r ≤ 2

**The proof** (Appendix A, "Ratios at most 2", l. 669–674) is correct. Write K = n − 1 and s = m + 1.

- By (A.2), 1 ≤ s ≤ ⌈K(r − 1)⌉ ≤ K, using r ≤ 2, and s < K(r − 1) + 1.
- The hockey-stick identity Σ_{j=0}^{K} C(m+j, j) = C(m+K+1, K) = C(K+s, K) is right, so P_{m,n} ≤ 2^K C(K+s, K).
- C(K+s, K) ≤ (1 + s/K)^K (1 + K/s)^s is the standard entropy bound.
- (1 + s/K)^K < (r + 1/K)^K = r^K (1 + 1/(rK))^K ≤ e^{1/r} r^K ≤ e r^K.
- The map x ↦ (1 + K/x)^x is increasing, because its logarithmic derivative log(1 + K/x) − K/(x + K) is positive. Hence (1 + K/s)^s ≤ 2^K for s ≤ K.
- So P_{m,n} ≤ e(4r)^K, and (A.3) gives (1.5).

The consequence drawn from it is also right. By (1.5), sup_{r≤2} M_n(r)^{1/(n−1)}/r ≤ 4e^{1/(n−1)} → 4, so the question whether A_∞ = 4 concerns only r > 2.

**Exact check** (`rle2/exact_rle2.py`). On the range 1 + m/K < r ≤ 1 + (m+1)/K the bound (A.3) is the constant P_{m,n}, so the worst r is r ↓ 1 + m/K.

- In exact integer arithmetic, using e > 2.71828, P_{m,n} ≤ e(4(1 + m/K))^K holds for all 2 ≤ n ≤ 400 and 0 ≤ m ≤ K − 1.
- Each link of the proof's chain also holds at these worst points for n ≤ 200.
- The factor e is far from tight. The maximum of P_{m,n}/(4(1 + m/K))^K is 3/4, at n = 2, m = 0, and it decreases with n: 0.472 at n = 3, 0.209 at n = 10, 0.062 at n = 100 and 0.031 at n = 400.

**Direct test on exponential sums** (`rle2/socp_rle2.py`). I tested n = 2, 3, 4, 5 and r ∈ {1.01, 1.1, 1.5, 1.75, 2}, with J = [−1, 1] and I = [−1, 2r − 1].

- Each case uses 38 frequency sets: 28 random sets with spreads up to 80, 6 sets with a cluster and one far frequency, and 4 equally spaced sets. For each set I took three points x_0 ∈ I \ J.
- For each set and point, a convex programme maximises |p(x_0)| subject to |p| ≤ 1 on a 1201-point grid of J, in an orthonormalized basis. sup_J|p| and sup_I|p| are then re-evaluated on fine grids.

Results:

- In every case the largest ratio sup_I|p|/sup_J|p| found is at most the sharp classical bound P_{m(r),n}, and far below e(4r)^{n−1}.
- For n = 5, r = 2 the largest ratio is 571.7, against T_4(3) = 577, P_{3,5} = 769 and e·8^4 = 11134.
- For n = 3, r = 1.5 it is 6.9993, against T_2(2) = P_{0,3} = 7, consistent with M_3(3/2) = 7.
- Near r = 1 the polynomial value is exceeded, as Proposition H predicts, but the ratio stays far below the bound. For n = 3, r = 1.01 it is 1.1181, against T_2(1.02) = 1.0808 and P_{0,3} = 7.

### R.3 The n = 2 claim: the classical results give M_2(r) = 2r − 1 only at integer r

The claim is correct, and the paper states it carefully (§1.4, l. 185; Appendix A, l. 666–667).

- P_{m,2} = 2m + 3 and m(r) = ⌈r⌉ − 2, so (A.3) gives M_2(r) ≤ 2⌈r⌉ − 1. This equals 2r − 1 exactly when r is an integer, and there, with Lemma 2.2, it gives M_2(r) = 2r − 1.
- For non-integer r the bound is larger. Since sup_r (2⌈r⌉ − 1)/r = 3, approached as r ↓ 1, this route gives only A_2 ≤ 3.
- **The limitation does not depend on the particular discretization** (`rle2/n2_classical.py`). I minimised the sharp factor over all admissible equally spaced discretizations: every x_0 − β ∈ (0, r − 1] and every m that admits a valid step δ. The best bound obtainable is still 2⌈r⌉ − 1. I checked this at r = 1.01, 1.5, 2, 2.01, 2.5, 3, 3.5, 4 and 4.3.
- The paper calls Proposition 1.1 elementary and claims no novelty for it. Its statement is accurate in the intended sense: the identity for non-integer r, the value A_2 = 2 and the exact ratio for each frequency gap "do not follow from" the sharp factor.

### R.4 Other changed passages

I checked all of them and found no errors.

**Abstract** (l. 52). The new sentences are accurate: a constant below 2e for every n; 2√2 for n = 3; the bound e(4|I|/|J|)^{n−1} for |I| ≤ 2|J|; and the open question now concerns ratios above 2.

**§1.2** (l. 99–111). Accurate, including:

- the factor of Satz VII, (2e(m+n)/n)^n, for |z_j| ≥ 1;
- Dancs's factor, 2e(2e(m+n)/n)^{n−1};
- the Makai–de Bruijn factor P_{m,n}.

One sentence is imprecise (O-R1).

**Appendix A**, subsection by subsection:

- *Discretization.* Unchanged in substance; (A.2) is correct.
- *The bounds 4e and 2e.* Correct. Satz VII gives (2er)^n because m + n < nr, and Dancs's form gives A_n ≤ (2e)^{n/(n−1)}.
- *The sharp factor.* (A.3) holds because P_{m,n} increases with m. The bound M_n(r) < 2^n((n − 1)r)^{n−1}/(n − 1)! is correct, and so is c_n < 2e via Stirling's formula and 2π(n − 1) > 4. The values are right: c_2 = c_3 = 4 exactly, c_10 = 4.6878 and c_100 = 5.2997.
- *Two and three terms.* Correct. On the range 1 + (k−1)/2 < r ≤ 1 + k/2 we have m(r) = k − 1, and T_2(k+1) < 2(k+1)^2 gives M_3(r)^{1/2}/r < 2√2.
- *A fixed ratio.* (A.4), limsup M_n(r)^{1/(n−1)} ≤ 2r^r/(r−1)^{r−1}, follows from the same chain with s < s_* = K(r − 1) + 1.
  - Writing a = r − 1, the chain ρ(r)/r ≤ 2(1+2a)/(1+a) < 2(1 + a log(1 + 1/a)) ≤ 2(1 + 1/a)^a is correct at each step. The three steps use (1 + √x)^2 ≤ 2(1 + x), log(1 + u) > u/(1 + u) and e^y ≥ 1 + y.
  - Numerically (`rle2/fixedr.py`), the chain holds at 20 000 points r ∈ (1, 101]. On that grid the ratio (2r^r/(r−1)^{r−1})/ρ(r) is at least 1.359, and it tends to e/2.
  - P_{m(r),n}^{1/(n−1)} increases to the stated limit. At n = 3000 it is 5.1883, 7.9867 and 13.4778 for r = 1.5, 2 and 3, against the limits 5.1962, 8 and 13.5.
  - The claims "less than 4r for r < 2" and "less than 2er" are correct.

**After Theorem A′ (l. 150), novelty paragraph (l. 185), and §8 (l. 597–599).**

- The comparison with 2r^r/(r−1)^{r−1} is right: at r = 2 the values are 8 and 3 + 2√2.
- "For large n, (1.5) is stronger than Theorem A and Corollary A1" is right, because their extra factor is exponential in n.
- "Theorem A′ is new for every r > 1" is justified by (A.4) and the chain above.

**[Zh].** arXiv:2607.10501 exists, by Ruizhe Zhang, with the cited title.

- Its Theorem 1.1 gives |g(x)| ≲ k e^{4k arcosh x} ‖g‖_{L²[−1,1]} for x ≥ 1. Its Proposition 4.3 shows that the exponent is optimal up to a constant factor.
- The paper's consequence M_n(r) ≤ C′n ρ(r)^{4n} is right, because e^{arcosh(2r−1)} = ρ(r) and ‖g‖_{L²[−1,1]} ≤ √2 sup_J|g|.
- The rate ρ(r)^4 beats 2r^r/(r−1)^{r−1} exactly when r < 1.00865, so "for r very close to 1" is accurate. It does not improve A_∞ ≤ 2e.

**[TY].** The abstract of arXiv:1809.09726 matches the paper's description: the sharp Remez inequality for algebraic polynomials bounded on a subset of the unit circle of given measure. The reference Constr. Approx. 52 (2020), no. 2, 233–246 agrees with the DOI metadata (printed 2020, online 2019).

**[Ge] remark.** The title page of the report reads "J.M. Geysel", "Z.W. 1968-013", "July 1968", so the added remark about the spelling is accurate.

**Proposition 6.1, Corollary 6.3 and Question 8.2.**

- The cluster condition 2(n − 1)π + δ|J| (my O6) is used consistently: in the statement and proof, l. 180, l. 488, §8 and Question 8.2.
- Corollary 6.3 inherits the assumption of Proposition 6.1.
- The added "already for n = 3" (my O7) is correct, and Example 6.2 now uses τ.

**Questions 8.1 and 8.2, and the note after Question 8.4.**

- "By (1.5) … it suffices to consider r > 2" and "For r ≤ 2 the answer is positive by (1.5)" are correct, since e ≤ (1 + ε/4)^{n−1} for large n, uniformly in r ≤ 2.
- The note that the identity holds for n = 3 at r ∈ {3/2, 2, 5/2, …} is correct.

**§7.2 and Tables 1–2: the new rows at r = 1.025 for n = 3 and n = 4.** I certified both rows with my own interval code (`certify_rev.py`: mpmath interval arithmetic with a second-order covering), independently of the paper's script.

| n | Λ | certified sup_J\|q\| ≤ | certified \|q(1.05)\| ≥ | certified ratio ≥ |
|---|---|---|---|---|
| 3 | 15.77 | 1.00000170 | 1.24845650 | 1.036062 |
| 4 | 23.1 | 1.00000447 | 1.59929110 | 1.080232 |

- These agree with the table entries (1.000100, 1.248456, 1.0359 and 1.000103, 1.599291, 1.0801); the paper's script uses a cushion of 10^{−4}, hence its slightly weaker bounds. They also agree with the text's "M_3(1.025) ≥ 1.0359 T_2(1.05)".
- The writer's n = 3 optimum (Λ = 15.77, ratio 1.0361) is slightly better than the one I gave in O5.
- The statement that the polynomial value is exceeded by less than 14% still holds.

**Cosmetic changes** (l. 80, l. 318, l. 347, and the `bookmark` package). Fine.

### R.5 Scripts

All reruns are in `/tmp/aud2/rev/code`:

- **`check_constants.py`** (0.2 s). Output byte-identical to the committed `.txt`. The new checks are rigorous: Arb balls at 128 bits, log Γ for c_n, and exact integers for P_{m,2} and P_{m,3}. Its check of P_{m,n} ≤ e(4(1 + m/K))^K for n ≤ 80 agrees with my check up to n = 400.
- **`certify_counterexamples.py`** (7.4 s). Byte-identical; all 10 examples are certified.
- **`find_examples.py`** (7 min 10 s on one core). Byte-identical. The seven old cases are unchanged, and the two new cases give the Table 2 coefficients.
- **`check_prop_H.py` and `check_theorem_B.py`** (unchanged scripts). Byte-identical.

### R.6 Build, metadata, writing rule

- **Build.** A fresh build in an empty directory needs two pdflatex passes. After the second pass the log has no warnings or errors, no overfull or underfull boxes and no undefined references, and a third pass leaves the `.aux` file unchanged.
- **Output.** 16 pages and 525 463 bytes, the same size as the committed `main.pdf`; its pdftotext output is identical to the committed PDF's.
- **Metadata.** Title "On the sharp constant in Turán's lemma for exponential sums"; Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- **Author line.** Unchanged and exact.
- **Writing rule.** Company and product names appear only in the required acknowledgment line (l. 690). That line is unchanged and is still the last line before the bibliography. The changed scripts and `REVISIONS.md` contain no such names.

### R.7 Optional suggestions (not required)

- **O-R1** (§1.2, l. 99). The sentence "Turán's lemma is a consequence of his first main theorem on power sums [Satz VII]" is true for the exponent-n form of the lemma. In this paper, however, "Turán's lemma" means (1.1), with exponent n − 1. Appendix A (l. 653) says correctly that Satz VII as quoted gives only (2er)^n, which is not of the form (1.1), and it derives (1.1) from (A.1). For consistency the sentence could read:

```
Tur\'an's lemma is derived from power-sum inequalities of the type of his first main theorem \cite[Satz~VII]{Tu1} (Appendix~\ref{app:turan}).
```

- **O-R2** ((1.5)). The factor e is generous: the exact maximum of P_{m(r),n}/(4r)^{n−1} over 1 < r ≤ 2 is 3/4 for n ≤ 400. So (1.5) holds with the factor 1 at least for these n. No change is needed.
- **O-R3** (n = 2, §1.4 and Appendix A). "do not follow from it" could read "are not obtained from it". That is what was verified: no equally spaced discretization gives better than 2⌈r⌉ − 1. The present wording is clear enough.

### R.8 Final verdict

**PASS.**

- All of my required changes (R1(a)–(h) and R2) are made correctly.
- The new material is correct, as checked analytically and numerically: the bound for |I| ≤ 2|J|, the fixed-ratio bound and its comparison with ρ(r), the n = 2 discussion, the new citations and the new certified examples.
- The build, metadata, scripts and writing rule are in order.
