Curated by Paata Ivanisvili

# Second hostile audit of paper/reflectionless-growth, version 3: Theorem 3 and Section 14 (growth along a sequence of radii; problem N055)

Written 29 December 2026, 17:21 Pacific time. Audited: commit df0008d9b, `main.tex` md5 8cbb27892ded559bc9a118406006597e (31 pages, compiles without errors). Read: Theorem 3 and the text around it, the new sentences of the abstract and of Sections 1.1, 1.3, 1.6, 1.7, 1.8 and 13, all of Section 14, Section 2 as far as it is used. Numbers are those of the PDF.

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 1, cosmetic 1, one optional simplification. Theorem 3, Propositions 14.3 and 14.9 and all lemmas of Section 14 are correct. The minor point: one sentence of Remark 14.22(b) is false for s = 8, and for the same reason the range of s that is called open is too large; the method of the paper gives exponents above s/2 also for s = 8 (every d) and for all s > 2 if d = 22.

## 1. Table "place – what was checked – result"

| Place | What was checked | Result |
|---|---|---|
| Section 14, letters | σ+τ = d/2, σ > 1 ⇔ s < d−1, β = κ+γ = (s−1+κ)/2, s−β = 1+γ | correct |
| Deduction of Theorem 3 | choice of κ in (i)–(iii); d ≤ 19 ⇔ s−1 ≤ s+18−d; (s+1)/2 < s−1 ⇔ s > 3; larger g implies smaller g | correct |
| Lemma 14.6 | θ' = Im ψ, θ'' = −m, double integral, monotone in σ and b, concavity for a fixed sum, telescoping for integer n | correct |
| Lemma 14.7 | expansion of 4⁵Re W and formula for p₀ recomputed in exact arithmetic with a program of my own (`n055_poly.py`); the argument starts at 0 and Re W > 0 | correct |
| Lemma 14.4(a), (b) | b ≤ 2 or σ ≤ 2; strict inequality | correct |
| (c) | σ+b ≤ 19/2 ⇒ Θ ≤ Θ(x;19/4,19/4) ≤ Θ(x;5,19/4) = arctan(η/x)+Ψ | correct |
| (d) | b ≤ (τ+1)/2 ⇔ b ≤ 1+2x₀; x+b+k ≤ 3x+k+1; shift of the index; π/6 for u ≤ 3v | correct |
| (14.8), definition of Q_p | both cases of the Lipschitz bound, κ > 1 included; absolute convergence by (M1) and κ < s | correct |
| (14.10), (14.11) | exponents of \|x\|\|y\|, formula for q, O(Δ), decay exp((\|1−b\|−1−τ)\|v\|), integrability 2τ < d | correct |
| Lemma 14.12(i) | Gaussian computation redone (powers of m, u, π); value of C_τ compared with the classical integral for l = 0 | correct |
| Lemma 14.12(ii) | integration by parts (no jump at v = 0 since s < d; bounded derivative since s < d−1; decay since b < τ); substitution z = ξ+ib | correct; confirmed without Gamma functions by a series (11 parameter sets, d = 3,…,30) and by direct quadrature (5 of them, d ≤ 8), at least 8 digits (`n055_multiplier.py`) |
| Prop. 14.9 | Step 1: −π/2 < Φ < π/2, limit τ^{-1}(τ−b+2bσ) of the quotient; Step 2: Plancherel, positivity of the dropped terms, lower bound of h₀; Step 3: mollification, open ball, no atoms | correct |
| (14.17) for χ²X_p | [JN2, Lemma 10.1] applies because g < s; majorants independent of δ, near p and at infinity | correct |
| (14.18) | algebra and symmetry; each half converges absolutely | correct |
| (14.19) | ranges (a), (b), (c) cover everything; (6ρ)^{-γ}A ≤ CA^{1/(1+γ)}; exponents g−κ and g−β | correct |
| Step 3 | A(6ρ) ≥ (C^{-1}ρ^{κ−g})^{1+γ}a₀^{1+2γ}A(ρ); contradiction with A(ρ) ≤ Λρ^{1+γ} | correct |
| Remark 14.21 | comparison with (2/3)⌈s⌉ of the companion (Theorem 3(b) there, hypotheses compared) | correct; see issue 1 for s = 8 |
| Remark 14.22(a) | product −17520300−8100i; Θ(0;5,5;3) = π + small | correct |
| Remark 14.22(b) | limit πκ/4 | the consequence is **false for s = 8**, issue 1; the numerical statement (d ≤ 37 yes, d = 38 no) confirmed |
| Remark 14.23 | s+18−d > s/2 ⇔ s > 2(d−18); empty for d ≥ 29 | correct; d = 22 can be added, issue 1 |
| Quotation of [Eil] | full text of the article read (introduction, Section 5, remark at its end): the quoted sentence, inequality (6) and (41), the exact condition with Im[…] ≥ 0 are there; translation λ = σ, n = d, "λ ≤ 2 ⇔ s ≥ d−3", "λ ≥ n/2−2 ⇔ s ≤ 5" | correct; credit sufficient |
| Abstract, Sections 1.1–1.8, 13 | "does not answer Question 10.4", "along a sequence of radii" said everywhere | no overclaim; open range too large (issue 1) |

## 2. Issues with fixes (complete replacement text)

**1 (minor) s = 8 is covered; Remark 14.22(b) says the opposite.** The remark says "So for s ≥ 8 and large d the fields X_p do not give an exponent above s/2". This is right for s > 8 and false for s = 8, in every dimension d ≥ 10. Reason: κ = 4 satisfies (14.2) by Lemma 14.4(a) when s > 5, and the set of the pairs (s,κ) that satisfy (14.2) is open. So for s = 8 some κ > 4 = s/2 is admissible (it depends on d; numerically the largest admissible κ is 6.35 for d = 30, 4.91 for d = 100, 4.23 for d = 1000, `n055_s8.py`). Proposition 14.3 then gives limsup R^{-g}μ(B(0,R)) = ∞ for some g > s/2. Therefore "It is open … for 8 ≤ s < d−7" (Sections 1.7 and 13) is not correct at s = 8, and with Remark 14.23 the case d = 22 is covered completely. The theorems are not affected; the fix makes Theorem 3(ii) slightly stronger.

(1a) Add at the end of Section 14.4 (no number changes):
```latex
\begin{lemma}\label{lem:open}
The set of all pairs $(s,\kappa)$ with $1<s<d-1$ and $0<\kappa<s-1$ that satisfy \eqref{eq:phase} is open. Consequently, if $5<s<d-1$, there is $\eps=\eps(d,s)>0$ such that \eqref{eq:phase} holds for all $\kappa\in(0,4+\eps)$.
\end{lemma}

\begin{proof}
Let $(s_0,\kappa_0)$ satisfy \eqref{eq:phase} and let $I$ be a compact neighbourhood of $(s_0,\kappa_0)$ in the set of all pairs considered. On $I$ we have $x_0\ge c_1>0$ and $\sigma b\le C$. By Lemma~\ref{lem:Theta}(i), $\Theta(x;\sigma,b;\eta)\le C\sup_{y\ge x}m(y)$. Here $m(y)\le\sum_{n\ge0}((n+y)^2+\eta^2)^{-1}$, which tends to $0$ as $y+\eta\to\infty$, $y\ge c_1$, and $m(y)\le2\eta\sum_{n\ge0}(n+c_1)^{-3}$ for $y\ge c_1$. So there are $l_1$ and $0<\eta_1<\eta_2$ such that $\Theta(x_0+\frac l2;\sigma,b;\eta)<\frac\pi4$ on $I$ if $l>l_1$ or $\eta\notin[\eta_1,\eta_2]$. For the finitely many $l\le l_1$ and for $\eta\in[\eta_1,\eta_2]$ the difference of the two sides of the second inequality in \eqref{eq:phase} is a continuous function of $(s,\kappa,\eta)$. It is positive for $(s,\kappa)=(s_0,\kappa_0)$, and so it is positive for all $(s,\kappa)$ near $(s_0,\kappa_0)$. For the last statement use this for $\kappa_0=4$ and Lemma~\ref{lem:phase}(a).
\end{proof}
```
(1b) Theorem 3(ii) (the case s = 5 is contained in (i)):
```latex
\item[(ii)] for every $g<4+\eps$ with some $\eps=\eps(d,s)>0$, if $s>5$;
```
and in its proof: `(ii) Choose $\kappa$ with $g<\kappa<\min\{4+\eps,s-1\}$ and use Lemma~\ref{lem:open}.`

(1c) Paragraph after Theorem 3: replace "If $2<s<8$," by "If $2<s\le8$,". Abstract: replace "for every $g<4$ if $s\ge5$" by "for every $g\le4$ if $s>5$" and "if $2<s<8$, if $s>2$ and $s\ge d-7$" by "if $2<s\le8$, if $s>2$ and $s\ge d-7$".

(1d) Section 1.7:
```latex
Theorem~\ref{thm:3} proves the analogue of (Q$_{\rm JN}$) along a sequence of radii, that is, (P$'$) with some $a>\frac s2$, for $2<s\le8$, for $s>2$ with $s\ge d-7$, and for $s>2$ with $d\le19$. For $1<s<2$ this analogue is proved in \cite[Theorem~3(b)]{RM}. What remains is the case $s=2$ (and $d\ge4$) and the range $8<s<d-7$ (and $d\ge20$). Remark~\ref{rem:seqmore} covers a part of this range for $20\le d\le28$, and all of it for $d=20$, $21$ and $22$. For every $d$ the $s$ close to $8$ and to $d-7$ are covered as well, by Lemma~\ref{lem:open}.
```
(1e) Section 13, after Problem 2, second and third sentence:
```latex
The answer to the second question is yes for $1<s<2$ \cite[Theorem~3(b)]{RM}, and by Theorem~\ref{thm:3} for $2<s\le8$, for $s>2$ with $s\ge d-7$, and for $s>2$ with $d\le19$. It is open for $s=2$ and, if $d\ge23$, for a part of the range $8<s<d-7$; see Remark~\ref{rem:seqmore} and Lemma~\ref{lem:open}.
```
(1f) Remark 14.21, first two sentences:
```latex
An exponent above $\frac s2$ is obtained for a sequence of radii if $2<s\le8$, or if $s>2$ and $s\ge d-7$, or if $s>2$ and $d\le19$. Indeed $s-1>\frac s2$ for $s>2$, $4+\eps>\frac s2$ for $s\le8$, and $\frac{s+1}2>\frac s2$; for $2<s<3$ with $s\ge d-7$ use part (i) of Theorem~\ref{thm:3}.
```
(1g) Remark 14.22(b): replace "So for $s\ge8$ and large $d$" by "So for $s>8$ and large $d$". Remark 14.23, last sentence: "For $d=20$, $21$ and $22$ this and part~(ii) of Theorem~\ref{thm:3} cover all $s>2$."

**2 (cosmetic) End points in Theorem 3(iii) and Remark 14.23.** By the same lemma one may write g ≤ (s+1)/2 for s > 3 in (iii), and "g < s−1 and g ≤ s+18−d" in Remark 14.23. This is optional.

**3 (optional simplification) (14.2) for l = 0 implies (14.2) for all l.** Text for a remark after Lemma 14.4:
```latex
\begin{remark}
It is enough to require \eqref{eq:phase} for $l=0$. As $\theta(y;\eta)=\operatorname{Im}\log\Gamma(y+i\eta)$, the function $(x,\eta)\mapsto\Theta(x;\sigma,b;\eta)$ is harmonic, and it tends to $0$ at infinity in $\{x\ge x_0,\eta\ge0\}$. The function $\frac\pi2+\arctan\frac\eta{x_0}$ is concave in $\eta>0$ and does not depend on $x$, so it is superharmonic. The difference is $\frac\pi2$ on $\{\eta=0\}$, it is positive on $\{x=x_0\}$ by \eqref{eq:phase} for $l=0$, and its lower limit at infinity is at least $\frac\pi2$. By the minimum principle it is positive for all $x\ge x_0$, $\eta>0$. Eilertsen uses the maximum principle in the same way \cite[Section~5]{Eil}.
\end{remark}
```

## 3. Own derivation of the decisive steps; the positivity by independent methods

**(i) The multiplier without Gamma functions.** For v ≠ 0, h(v,c) = (2cosh v − 2c)^{-τ} = Σ_n C_n^{(τ)}(c)e^{-(τ+n)|v|}. The projection to degree l is h_l(v) = Σ_m a_m e^{-A_m|v|}, A_m = τ+l+2m, a_m = |S^{d−1}|(τ)_{l+m}(τ+1−d/2)_m/((d/2)_{l+m}m!). With q_l = cosh(bv)h_l + τ^{-1}sinh(bv)h_l' the Fourier transform is a sum of partial fractions, q̂_l(ξ) = Σ_m a_m[(1−A_m/τ)(A_m−b)/((A_m−b)²+ξ²) + (1+A_m/τ)(A_m+b)/((A_m+b)²+ξ²)]. This series agrees with the formula of Lemma 14.12(ii) for 11 parameter sets (d from 3 to 30), and a direct two-dimensional quadrature of the kernel q agrees with both for 5 of them (d ≤ 8), to at least 8 digits.

**(ii) σ = 2, that is s = d−3, by algebra only.** With u = |x|^{1−s}∗ν the form is −(2/((s−1)c))∫(Δ²u)(x·∇u)|x|^{-κ}. On r^λY_l with λ = −γ+iξ the operator Δ² is the number p(λ) = 16(x−iη)(x+1−iη)(x+b+iη)(x+b+1+iη), x = (γ+l)/2, η = ξ/2 (checked symbolically). So the sign of the multiplier is that of N = Re[(x₀−iη)(x+iη)(x+1+iη)(x+b−iη)(x+b+1−iη)]. Expanded in η², l/2, x₀, b all coefficients of N are positive (`n055_sigma2.py`; the coefficient of η⁴ is 2b+x₀). So the form is positive for all κ < s−1 when s = d−3. Because (14.2) is symmetric in σ and b, the same computation with b = 2 gives κ = 4 for every s > 5. For σ = 1 integration by parts gives the form as a positive multiple of ∫|x|^{-κ}[½(d−2−κ)|∇u|² + κ|x|^{-2}(x·∇u)²]. These are the end points of the ranges (a) and (b); the rest follows by monotonicity in σ and b.

**(iii) Only l = 0 matters** (minimum principle, issue 3). So the whole condition is one inequality for one function of η: Θ(x₀;σ,b;η) < π/2 + arctan(η/x₀).

**(iv) The ranges, compared with the text** (numerical scan, evidence only; s in steps of 0.25, `n055_ranges.py`, `n055_lemma_scan.py`):

| Claim of the text | Scan |
|---|---|
| all κ < s−1 admissible if d ≤ 19 | no failure for d = 3,…,19 |
| fails for d = 20, s = 11, κ near 10 | for d = 20 failures only for s ∈ [10.75, 11.25], κ > 9.7; so d ≤ 19 is sharp for "all s" |
| s ≤ 5 or s ≥ d−3 suffices | failures for d ≤ 40 only for 6.5 ≤ s ≤ d−4.5; no contradiction |
| κ ≤ 4 suffices | smallest κ_max found where it fails: 5.5 (d ≤ 40); for s = 8 it decreases towards 4 (4.23 for d = 1000) |
| s ≥ d−7, κ ≤ (s+1)/2 suffices | no failure in 6000 random real parameters (σ ≤ 4, b ≤ 1+2x₀); smallest margin 0.59 |
| σ+b ≤ 19/2 suffices | smallest margin 0.13; in the limit x₀ → 0 with σ = b, max Θ/π = 0.958 for σ+b = 9.5 and 1.001 for σ+b = 10 |
| some κ > s/2 for d ≤ 37, not for d = 38, s near 19 | at κ = s/2: smallest margin +0.060 (d = 37, s = 18.8), −0.005 (d = 38, s = 19.3) |

**(v) The iteration.** The lower bound of Q_p sees only the mass of a ball with its own density exponent β = κ+γ; the upper bound uses the slow growth once (factor ρ^{g−κ}) and the local density with the power 1/(1+γ) < 1. For the best constant A(ρ) in μ(B(x,t)) ≤ At^β the inequality A(ρ)² ≤ Cρ^{-(κ−g)}A(6ρ)^{1/(1+γ)} and A(ρ) ≥ a₀ > 0 give A(6ρ)/A(ρ) ≥ cρ^{(κ−g)(1+γ)} → ∞. So A grows faster than every power, against A(ρ) ≤ Λρ^{1+γ}. No step needs a normalization of μ or the boundedness of the Riesz transform. The singular field X_p is admissible at p because κ < s; this was checked for κ > 1 separately.

**(vi) Attempts at a counterexample.** s-planes for integer s: μ(B(0,R)) ≍ R^s, no contradiction. Finite measures: excluded by [JN2] already. Radial or low-degree densities ν for d = 20, s = 11, κ near 10: the form is negative for a density concentrated at the frequency ξ = 6, l = 0, as Remark 14.22(a) says; so the range d ≤ 19 cannot be extended with κ close to s−1.

## 4. Does the text claim more than it proves?

No, except for the sentence in issue 1, which claims too little. The paper says at every place that the bound holds for a sequence of radii only and does not answer Question 10.4. The credit to Eilertsen is given in the abstract, in Section 1.3, 1.6 and 14 and is correct. Not checked: whether the monotonicity formula for stationary biharmonic maps in [CWY], [Ang] is obtained literally from the field |x|^{4−d}x (the articles were not opened); the sentence is only a comment.
