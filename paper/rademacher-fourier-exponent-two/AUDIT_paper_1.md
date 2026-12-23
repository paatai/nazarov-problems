Curated by Paata Ivanisvili

# Paper audit 1 — `paper/rademacher-fourier-exponent-two`, draft 1

"The sharp exponent in the distributional inequality for Rademacher Fourier series", 13 pages.
Audited file: `main.tex`, md5 0f90649b8bc54e2039f6afd7bd7e6bff (same at the start and at the end of the audit). Monday 21 December 2026, 23:24 to 23:51 PT.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL: 0. MAJOR: 0. MINOR: 10.**

The proof of Theorem 1 was checked as a whole, line by line, with every step derived again. It is complete and correct. So are Theorem 2, Theorem 4, Remark 3.2 and Section 8.1. In my opinion Theorem 3 and Section 7 are also complete and correct (their own two checks are separate from this audit).
The minor points concern credit, three small precisions and notation. `code_audit1/fixes.diff` applies with `patch -p1`; the result compiles without warnings, 13 pages.

## 2. Statement by statement

| Statement | Correct as printed | Proof complete and correct |
|---|---|---|
| Theorem 1 | yes | yes (3.1, 4.1–4.5, 5.1, 5.2, 6) |
| Remark after Theorem 1 (any number below 1 in place of 1/20) | yes | not proved in the text; one line, see M4 |
| Theorem 2(a), (b) | yes | yes |
| Theorem 4 (new) | yes | yes; only \|ζ_m\| = 1 and Definition 2.1 are used |
| Lemma 2.2 | yes, with Λ ⊂ ℤ (M5) | yes |
| Proposition 3.1 (new proof) | yes, D = 64 | yes |
| Remark 3.2 (new) | yes | yes |
| Lemmas 4.1, 4.2, Proposition 4.3 | yes | yes |
| Lemma 4.5(a), (b) | yes | yes |
| Lemma 5.1, Proposition 5.2 | yes | yes |
| Section 8.1, (1)–(3) (new) | yes | yes; (3) needs the word "measurably" (M8) |
| Theorem 3, Proposition 7.1 (separate checks) | yes, in my opinion | yes, in my opinion |

## 3. The main part: what was checked

**Proposition 3.1.** Every F_j-measurable function is α+βξ_{m_j} with F_{j−1}-measurable α, β, so ρ_j = ρ_{j−1}+βξ_{m_j}, and β = E[ρξ_{m_j}|F_{j−1}] = ρ_{j−1}y_j (where ρ_{j−1} = 0 also β = 0). The filtration starts with θ; this costs E_ν log ρ_0 ≥ 0, which has the right sign, and it is needed:
e(m_jθ) must be F_{j−1}-measurable in Step 2. ½(1+y)log(1+y)+½(1−y)log(1−y) ≥ y²/2: correct. E_ν log ρ_k = E ρ_k log ρ_k ≤ H by conditional Jensen; all functions are bounded or have bounded x log x. So Σ E_νy_j² ≤ 2H. The z_j are martingale differences for ν, E_ν|z_j|² = 1−E_νy_j².
The Hilbert–Schmidt norm of Y is computed in the orthonormal basis φ_{m_j}. Count: fewer than 16·2H indices with E_νy_j² > 1/16 and fewer than 16·2H singular values above 1/4. √(15/16)−1/4 = 0.718 > 1/√2.

**Lemma 4.1.** ⌈s⌉ ≤ 4s for s > 1/4: correct.

**Lemma 4.2.** Markov's inequality for each z: bad for at most a quarter of (τ/2,τ). The mean number of bad points is at most (2n+2)/4, so more than n+1 bad points occur on at most half of the interval, measure τ/4. With |𝒯| ≥ 3τ/8 there remains τ/8, and for these t at least n+1 points are not bad. Passing from Z_t to Z in the products uses ϑ ≤ 1 and W ≥ 0 in the right directions. Division by τ gives the factor 8.

**Proposition 4.3.** The measurable choice of c(t) uses the strict inequality and the continuity in t: correct. (4.6) and both sums over Z and Y are correct, also when infinitely many a_m ≠ 0 (all sums converge, D_r ≤ ‖f‖^{2r}). The average of F(Y) is (2n+2)D_{2n+2}/D_{2n+1} ≤ (n+1)e^{C_2n}ε².

**Lemma 4.5(a).** Only the λ with τ|m−λ| < 1 give a factor different from 1 in Θ_Λ(m), and only they are used in ψ; e_m−ψ lies in the span of these e_λ, a subspace of 𝓔(Λ). |ψ(s)| ≤ Π2π|m−λ_i|·s^r/r! and s ≤ nτ give (2πn)^r/r! ≤ e^{2πn}. The distance in the normalized norm is at most sup|ψ|. **(b)** Parseval in x for H_δ-valued functions, for each fixed ω: correct because |ζ_m(ω)| = 1.

**Lemma 5.1.** The set (τ/2,τ)∖𝒯 has measure at most c_0nτμ(E_1)/(8c_0nμ(E_1)) = τ/8. Chebyshev and the pigeonhole principle give (5.3). dim V′ ≤ n/2+(n+1)/8+1 < 7(n+1)/8 holds if and only if n > 1; here n ≥ 5. ∫_{E′}|g|² ≤ ∫_{E′}|g−zb|² because g is orthogonal to the projection of 1_{E′}b.
4(n+1)e^{(n+1)/8+n/2} < e^{3n} for n ≥ 5. V, J, E′ and c depend on t; this does no harm, since Proposition 4.3 only needs some unit vector for every t ∈ 𝒯. In fact C_4 is an absolute constant.

**Proposition 5.2.** δ(·,·) is measurable and the supremum is attained; μ(E_1) ≥ ½μ(E) and (for δ_* < 1) μ(E_2) ≥ ½μ(E) follow from the two one-sided limits. *Case δ_* = 1:* the distance in H_1 does not depend on x, so the bound of Lemma 5.1 holds for each ω separately; 8e^{(C_1+C_4)n}μ(E)^{−1} ≤ e^{C_5L}.
*The set U:* |J_x∖E_ω| = c_0|J_x| at the largest scale; the four quarters have holes of density at most 4c_0 ≤ 1/32; 0.75/1.4 > 1/2; 1.4·δ_*/4 < δ_*/2. Vitali on the circle, factor 5. The gain is c_0μ(E_2)/5 ≥ c_1μ(E). *The integral over U:* k_0δ_* ≤ 3; every arc of length ≤ δ_*/2 lies in some J*_k; the reduction to multiplicity 2 is correct for arcs of length ≤ 1/2.
The point x depends on ω, but only the resulting bound is used, and it is the same for all ω; no measurability is needed. *I → 0:* Λ changes with I, U does not, so the limit is legitimate and gives ∫_U|f−b|² = 0.

**Section 6.** Number of steps ≤ L/log(1+c_1), cost e^{C_5L} each, since μ(E_j) ≥ μ(E). A set with ∫_E|f−b|² = 0 is excluded by the same chain. Theorem 2(a): ∫_0^∞pλ^{p−1}2e^{−c√λ}dλ = 2Γ(2p+1)c^{−2p}, and (log u)^p ≤ p^pu² for u ≥ 1. Theorem 2(b): μ(E_N) = e^{−γN}, γ = 1+2log2 < 2.4; 4N log 2π+log(4N+1) ≤ 3N² for N ≥ 3 (24.7 ≤ 27 at N = 3); all three choices of N are correct.

**The five points of STATUS.md:** 1–4 are covered above (all in order), 5 in Section 5.

## 4. The new statements

* *Theorem 4.* Sections 4–6 use |ζ_m| = 1 (Parseval for every ω, Lemma 4.5(b), the case δ_* = 1), invariance of X under θ-shifts, and Definition 2.1. Nothing else about the signs enters. Correct.
* *Remark 3.2.* The conditional law of ξ_{m_j} under ν has relative entropy ≥ ½‖·‖_1² ≥ ½|y_j|² (Pinsker, |ξ| = 1), and E_ν|z_j|² = 1−E_ν|y_j|². Same constant. Correct.
* *Section 8.1.* The questions agree with the ones in the earlier paper. (1) and (2) are immediate. (3) is Theorem 1 for the twisted set. The bound with the infimum needs a measurable φ; the integral over G+t is continuous in t, so rational values suffice (M8).
* *Any number β < 1 in place of 1/20.* The condition enters only through ∫_𝕋|f−b|²dθ ≥ (1−β)²‖f‖² in the case δ_* = 1. Correct (M4).

## 5. Opinion on Theorem 3 and Section 7

Read after the main part, every estimate recomputed. I found no gap.
* (7.1)–(7.4): the averages over dyadic arcs, |K_i| ≤ 4B/κ, and both sums in (7.4) are correct. (7.5), (7.6): chain rule and Pinsker, conditional on atoms: correct.
* Step 2: the Cauchy–Schwarz estimate bounds the squared Hilbert–Schmidt norms of both maps by CBH/κ. (7.7) is correct.
* Step 3: a boundary frequency with |m| < 2^{l_{i−1}+G} has i ≥ 2, because |m| ≥ 2^G; so j ≥ 1 exists, and it is unique since B ≥ 4G. For fixed m at most 2G residues o occur. The offset o depends on g, but V contains the spaces for all o, so this is harmless.
* Steps 4, 5: the kernels k(r) and the three cases for s_i(m) are correct; (7.12) uses |m−l| ≥ κ2^{l_{i−1}+G} for interior m, l ∈ K_i. In the last display before (7.13) Pinsker is applied to |F′_i|², which is 𝓖_i-measurable. Blocks with h_i > η are removed by V_o^{(2)}.
* Step 6: the order κ → C_6 → G → B → η is consistent. 0.9701²−0.01 = 0.931 > 0.95², and 0.95−0.05−0.04 = 0.86 > 3/4 > 1/√2.
* Last statement of Theorem 3: N−1 linear conditions, Taylor's formula with integral remainder, √N/(N−1)! ≤ 2: correct; log of the ratio is about 2N²log2 against log²(2/|E|) ≈ 4N²log²2.

## 6. Minor points, with replacement texts

Old texts occur exactly once in `main.tex`. All replacements together are `code_audit1/fixes.diff`.

**M1 (abstract).** The bound itself is in the earlier paper (as Section 3 says); new is the proof by entropy.

Old:

```
The new ingredients are a bound, by relative entropy, for the number of directions in which $f$ can be small on $E$, linear relations
```

New:

```
The new ingredients are a short proof, by relative entropy, of a bound for the number of directions in which $f$ can be small on $E$, linear relations
```

**M2 (credit, Section 1.3).** The last statement of Theorem 3 is Nazarov's remark quoted three lines above; the paper supplies the proof.

Old:

```
As far as we know, Theorems~\ref{t:main}--\ref{t:hadamard} are new, apart from the example in Theorem~\ref{t:log}(b).
```

New:

```
As far as we know, Theorems~\ref{t:main}--\ref{t:hadamard} are new, apart from the example in Theorem~\ref{t:log}(b) and the last statement of Theorem~\ref{t:hadamard}, which is stated without proof in \cite{Na95}.
```

**M3 (credit, Section 1.3).** Zygmund's qualitative theorem is not mentioned; and in the note of 1995 the constant depends on the spectrum, not only on q.

Old:

```
The method of \cite{NNS} goes back to Nazarov's work \cite{Na} on exponential sums and lacunary series. For series with Hadamard gaps he proved in an unpublished note \cite{Na95} the inequality of Theorem~\ref{t:hadamard} with $\log^{10}\frac2{|E|}$ in the exponent, and he remarked:
```

New:

```
The method of \cite{NNS} goes back to Nazarov's work \cite{Na} on exponential sums and lacunary series. For lacunary series an inequality of this kind, with an unspecified constant that depends on $E$ and on the spectrum, is due to Zygmund; see \cite[p.~16]{Ni}. For series with Hadamard gaps Nazarov proved in an unpublished note \cite{Na95} the inequality of Theorem~\ref{t:hadamard} with $\log^{10}\frac2{|E|}$ in the exponent and with a constant that depends on $\Lambda_0$, and he remarked:
```

**M4 (after Theorem 1).** The claim about numbers below 1 has no reason given; the example f = b = ξ_0 is from the source.

Old:

```
The number $\frac1{20}$ may be replaced by any number less than $1$ if $C$ is allowed to depend on it; some condition is necessary, since $f=b=\xi_0$ is possible otherwise.
```

New:

```
The number $\frac1{20}$ may be replaced by any number $\beta<1$ if $C$ is allowed to depend on $\beta$: the condition enters only through the bound $\int_\T|f-b|^2\,d\theta\ge(1-\beta)^2\|f\|^2$, for almost every $\omega$, in the proof of Proposition~\ref{p:step}. Some condition is necessary, since $f=b=\xi_0$ is possible otherwise, as is noted in \cite{NNS}.
```

**M5 (Lemma 2.2).** p must be a function on 𝕋.

Old:

```
let $p(\theta)=\sum_{\lambda\in\Lambda}c_\lambda e(\lambda\theta)$ with $|\Lambda|=2n+1$.
```

New:

```
let $p(\theta)=\sum_{\lambda\in\Lambda}c_\lambda e(\lambda\theta)$ with $\Lambda\subset\Z$, $|\Lambda|=2n+1$.
```

**M6 (Remark 3.2).** The thesis names this extension as a natural problem.

Old:

```
So Theorem~\ref{t:main} and Theorem~\ref{t:log}(a) hold for such coefficients as well.
```

New:

```
So Theorem~\ref{t:main} and Theorem~\ref{t:log}(a) hold for such coefficients as well. The extension to other random variables is suggested as a problem in \cite[p.~51]{Ni}.
```

**M7 (Section 8.1).** D(ν) clashes with the constant D of Definition 2.1; "since D ≥ 1" can be misread. Three replacements.

Old:

```
Let $D(\nu)$ be the best constant in $\|f\|^2\le D(\nu)\int_E|f-b|^2\,d\mu$
```

New:

```
Let $D_*(\nu)$ be the best constant in $\|f\|^2\le D_*(\nu)\int_E|f-b|^2\,d\mu$
```

Old:

```
\emph{Is $\log D(\nu)=O(\log^2\frac2\nu)$?} Yes. By Theorem~\ref{t:log}(b) this is the exact order of $\log D(\nu)$ as $\nu\to0$.
```

New:

```
\emph{Is $\log D_*(\nu)=O(\log^2\frac2\nu)$?} Yes. By Theorem~\ref{t:log}(b) this is the exact order of $\log D_*(\nu)$ as $\nu\to0$.
```

Old:

```
\emph{Is there a doubling inequality $D(\nu)\le\exp(A_0\log^2\frac2\nu)\,D(\min\{(1+c)\nu,\frac9{10}\})$?} Yes, since $D\ge1$.
```

New:

```
\emph{Is there a doubling inequality $D_*(\nu)\le\exp(A_0\log^2\frac2\nu)\,D_*(\min\{(1+c)\nu,\frac9{10}\})$?} Yes, by~(1), since $D_*\ge1$.
```

**M8 (8.1(3)).** φ has to be measurable.

Old:

```
If $\phi(\omega)$ is chosen such that $\int_{G+\phi(\omega)}|f(\omega,\theta)|^2\,d\theta$ is almost minimal, we find that
```

New:

```
The integral $\int_{G+t}|f(\omega,\theta)|^2\,d\theta$ is a continuous function of $t$. So we can choose $\phi(\omega)$ measurably, with rational values, such that this integral is almost minimal for $t=\phi(\omega)$, and we find that
```

**M9 (8.2(2)).** "p. 3" is the page of the preprint, not of the journal.

Old:

```
Nazarov, Nishry and Sodin \cite[p.~3]{NNS} note
```

New:

```
Nazarov, Nishry and Sodin \cite[Section~1.2]{NNS} note
```

**M10 (Theorem 2(b)).** Order of the conditions.

Old:

```
there are $f\in\RF$ and $E\subset Q$ with $\mu(E)=\nu$, $f\ne0$ and
```

New:

```
there are $f\in\RF$, $f\ne0$, and $E\subset Q$ with $\mu(E)=\nu$ and
```

## 7. Citations and literature

| Reference | Opened | Result |
|---|---|---|
| Nazarov–Nishry–Sodin (arXiv:1301.0529) | whole | Theorems 1.1, 2.1, Corollary 1.2, Section 4, the quotation, the dimension log² (2.11, optimized in p), n frequencies with loss (Cn)^{4n} (Lemma 2.1): as cited |
| Nishry's thesis (arXiv:1310.7542v3) | pp. 14–17, 49–53 | quotation on p. 50 verbatim; the problem on other random variables is on p. 51 (M6); Zygmund's theorem on p. 16 (M3) |
| Nazarov, note of 1995 | whole (archived copy) | quotation verbatim; the constant depends on the spectrum (M3); the lower bound 2 for arcs is stated there without proof (M2) |
| Nazarov 1993, Chapter III, Lemma 3.3 | no (server not reachable) | statement agrees with (2.1) of Nazarov–Nishry–Sodin, which quotes the same lemma. It also follows from the form with maximum norms: apply that to S′ = {x ∈ S : \|p(x)\|² ≤ (2/\|S\|)∫_S\|p\|²}, \|S′\| ≥ \|S\|/2 |
| Impagliazzo–Moore–Russell; Deshpande et al. | first page; data only | bibliographic data confirmed; "in a similar way" is fair |
| Earlier paper of the project | Sections on doubling, products, twisted products | Theorem for product sets and the three questions: as cited |

Theorem 3: I searched for later work on Hadamard gaps and quantitative forms of Zygmund's theorem. Found: a transfer of the qualitative theorem to the line by Kovrijkine (arXiv:math/0212129), no improvement of the power 10. "As far as we know" is justified after M2.

## 8. Numerical checks (`code_audit1/checks.py`; the audit does not depend on them)

Proposition 3.1 on 300 sets: Σ E_νy_j² ≤ 0.77·2H, bad directions ≤ 0.78 log(2/μ(E)). Lemma 4.2 on 400 configurations: the exceptional set never exceeds half of (τ/2,τ), loss at most e^{6.1n}. Identity in Proposition 4.3: exact to 10^{−15}. Lemma 4.5(a) on 120 configurations: no violation.
Section 7: (7.2) and the count 2G confirmed; for q = 1.3, 2, 3 and four kinds of sets the number of bad directions stays below 6.5, 3.3, 1.8 times log(2/|E|). Last part of Theorem 3 for N ≤ 10: confirmed.

## 9. Optional addition (needs a second check before use)

`code_audit1/optional_doubling.diff` (to be applied after `fixes.diff`) adds to 8.1(2) a stronger answer with a complete proof: D_*(ν) ≤ (2/ν)^{A_0}D_*(min{(1+c_1)ν,9/10}). It follows from one application of Proposition 5.2.

## 10. Style

Author line, pdfauthor and the acknowledgment sentence are exactly as prescribed; no other mention of tools or persons of the project. Abstract and introduction claim nothing beyond the theorems. Original and fixed versions compile without warnings, undefined references or overfull lines.
