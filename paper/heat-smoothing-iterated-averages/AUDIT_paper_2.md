Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 3 minor and 2 cosmetic ones, and 1 minor addition on the sheet. All theorems and all proofs are correct as printed. Read: `paper/heat-smoothing-iterated-averages/main.tex`, version 1.0, md5 eba2e29a6738fb0f2503783c354eb42b, 11 pages (commit babe29bbb). Audit from 06:02 to 06:20 PT, December 30, 2026. The report of auditor 1 was not opened; I made my own derivations before I looked at the audit and the blind reconstruction of the target.

# Paper audit 2 of `paper/heat-smoothing-iterated-averages` (N213)

## 1. Table of the statements

"VALID" means: true as printed, with a complete proof. Everything was derived again, line by line.

| Statement | Result | Remark |
|---|---|---|
| Theorem 1.1(a), (b), (c) | VALID | all p in [2, ∞), all n, d ≥ 1; the integration over the segment (Section 5.1), which only the integrator had read, is correct |
| Theorem 1.2 | VALID | for every n; identities also tested for n = 1 and n = 2 |
| Lemma 2.1 | VALID | also at an end point with R = 0 |
| Examples (A), (B), the chain (3.1), (3.2) | VALID | |
| Proposition 3.1 | VALID | weights r^(m−j), all four steps |
| Lemmas 3.2, 3.3, (3.9) | VALID | |
| Proposition 3.4 | VALID | the telescoping sum (3.10) and the covariance |
| Proposition 3.5 | VALID | (a) for every r > 1; in (b) the constants depend on r and m only |
| Theorem 4.1, Lemma 4.2 | VALID | also at s = 0, where the chain degenerates |
| (5.3), (5.4), Remarks 5.1, 5.2 | VALID | |
| Proposition 6.1 | VALID | also numerically |
| Theorem 7.1, Corollary 7.2, star graph | VALID | −0.455 confirmed |
| Section 1.3, reason for the failure of one average | INCOMPLETE | issue 2 |
| Comparison with [Cort26] in Section 1.2 | correct for fixed p; the dependence on p is not mentioned | issue 1 |
| Sheet N213, item (x) and the sentences that quote it | VALID | |

## 2. Own derivations and tests

**Section 3.** (1) K_j″ = 2ρ_jLK_j′ − ρ_j²L²K_j + P((K^r_{j−1})″). (2) M[L(K_jφ)/K_j] = M[χ_jφ]. (4) Both sides of the identity are r²κ² − 2rκ(ρη + δ) + r(ρ²νη + 2ρνδ + δ²), with Y = rν − η. The induction gives the weight r^(m+1−j) to the square of index j before, and r^(m−j) after the step; correct. In Lemma 3.2 the contraction of the Hessians has the factor e_il² and the quadratic form ∇²ψ[·,·] uses ∂^l; both follow from X = AG with AAᵀ = (e_il). In Proposition 3.4: ∇v_j − 2∇w_j = −∇ψ_j, ∇v_j − 2∇log H_j = ∇ψ_j, log H_j − aw_j = φ_j; the sum over j < l telescopes with a_j = r^(m+1−j)A_l(Ψ̂_j); r²ε²Cov = S_{j+1} − rε²M_{j+1}S_j. In Proposition 3.5: τ_j ≤ 2ρ_j, |ω_j| ≤ 4ρ_j, |ω̂_j| ≤ 6ρ_{j−1}; every product except (1−a)w_j · 2aw_j has a factor 1/λ, also those in the last sum (ρ_i²x_lx_i ≤ λ^{-1}y_ly_i for l > i). Only full contractions occur, so no constant depends on n.

**Section 4.** M ν_j = −aΣ_{l≥j} r^(j−l) M|ξ_l|². From b″ ≥ 2c(T+ℓs)b′ with 2c(τ) = (log(1−e^(−2τ)))′ one gets the factor (1−e^(−2T))^(−1/ℓ). At s = 0: K_j = g^(r^j), aΣ_{l≥j} r^l = q − r^j, so y(0) = 2qMθ + q(1+ℓ)Λ M|∇log g|². Correct for all q > 1.

**Section 5.** 1 − e^(−2T) ≥ e^(−h(T)), 1 + 2(1+ℓ)Λ ≤ (1+4Λ)ℓ for ℓ ≥ 1, h(t/2) ≤ 2h(t); the exponent is c_*dt/(4h(t)). *Low degrees:* for d = 1 all formulas make sense, log(ed) = 1, and in (5.4) t = κ log(ed)/d ≥ 1/d because κ ≥ 1. *Near p = 2:* Λ = q − 1 → 0, c_* → 1/e. *Range:* p > 2 is used for the C¹ property of φ and ψ, p = 2 is orthogonality; p = ∞ is not claimed.

**Hypercontractivity.** It is used nowhere: not for the long times (Step 3 of Theorem 4.1 uses that f is a finite sum), not in Section 5.2 (only (5.3), the spectral theorem and Hölder), not in Remark 5.1. The sentence in Section 1.3 is right.

**The constant 2/p.** I derived it independently of [Cort26]: for the d-tails f_t(x) = ∂_y^d of the Mehler kernel at y = 0 (so P_uf_t = f_{t+u}) Laplace's method gives −(1/d)(log‖f_t‖_p)′ → a/(1+p(a−1)) with a = 1/(1−e^(−2t)), for a < 2 − 2/p; this tends to 2/p at the end of the range.

**Programs (own, not those of the target).**
1. Propositions 3.1 and 3.4 with m = 1: n = 1, examples (A) and (B) (values in R²), and n = 2 with a function that is not a product; first and second derivative against finite differences, and the sum of r^(m−j) M Q_j against the quadratic form: agreement in at least 6 digits. For λ = 1.2 the form can be negative; so λ must be large.
2. (4.1) for q = 1.5, 2, 3, 4.5 and 1500 random d-tails on the line each, with λ = 1 and 2 (smaller than allowed, so a sharper inequality): the smallest quotient of the two sides is 1.015.
3. Star graph: (log F)″(0) = −0.4552, M UY = −2.178.
4. (6.1)/n: q = 3: −0.81 for n = 2000, −1.03 for n = 20000, limit −1.06.
5. (5.3): largest quotient found 1.61 (p = 20), so 2 is safe.

## 3. Issues (old and new text)

Fatal: none. Major: none. Every old text occurs exactly once in main.tex; with all new texts the paper compiles without warnings, 11 pages, and no number changes.

**1.** Minor. Section 1.2, first lines after Theorem 1.1, line 66. The comparison with [Cort26] is right for fixed p, but it says nothing about the dependence on p, and there the older bound is better. The constant of [Cort26] is explicit, (p−1)/(256p²), and its order 1/p is the best possible ([Cort26, Section 1], for d = 1 from [HMO17, Remark 3.4]). Here c_p is not explicit for p > 4, and c_p ≤ 1/(p²κ) ≤ p^(−2) by the last lines of Section 5.2. So for fixed d and p → ∞ the bound of [Cort26] is stronger, also in Gauss space.

Old:

```latex
on the cube the best rate for $p>4$ is still that of \cite{Cort26}.
```

New:

```latex
on the cube the best rate for $p>4$ is still that of \cite{Cort26}. Here $p$ is fixed. The constant in \cite{Cort26} is $\frac{p-1}{256p^2}$, which has the best possible order $\frac1p$ as $p\to\infty$. Our constant is not explicit for $p>4$, and the proof gives only a number $c_p\le p^{-2}$. So for fixed $d$ and large $p$ the bound of \cite{Cort26} is better.
```

**2.** Minor. Section 1.3, first paragraph, line 81. By Proposition 3.5(a) the term is 2(q−1)(2−q)·E(|∇²log g|² + |∇log g|²): the gradient has the same coefficient. It is not a small addition: in the example of Section 6 it is four times as large as the Hessian term (16nw₁² against 4nw₁²).

Old:

```latex
The reason is one term in the second derivative, $\E|\nabla^2\log g|^2$ with respect to the density $g^q/\E g^q$.
```

New:

```latex
The reason is one term in the second derivative, $\E(|\nabla^2\log g|^2+|\nabla\log g|^2)$ with respect to the density $g^q/\E g^q$.
```

**3.** Minor. Section 1.4, first sentence, line 90. "Dimension n ≥ 2" says that (1.1) is known for n = 1, but no reason is given; Section 1.1 quotes only ‖Nf‖_p ≥ c_pd‖f‖_p from [EI23]. The statement is true for p > 2: this bound and the analyticity of P_t give ‖P_tf‖_p ≤ ½‖f‖_p at a time t ≤ C_p/d, and then the argument after (5.4) works with this t and gives the quadratic form without a logarithm.

Old:

```latex
Inequality \eqref{eq:HS} is open for every $p>2$, on the cube and in Gauss space of dimension $n\ge2$.
```

New:

```latex
Inequality \eqref{eq:HS} is open for every $p>2$, on the cube and in Gauss space of dimension $n\ge2$. (For $n=1$ it follows from \cite[Corollary~2]{EI23}: since $P_t$ is an analytic semigroup on $L^p(\gamma)$, with bounds that depend only on $p$, the lower bound for $\|Nf\|_p$ gives \eqref{eq:half} with some $t\le C_p/d$, and the rest of Section~\ref{sec:main} applies with this $t$.)
```

**4.** Cosmetic. Section 1.1, the conjecture, line 52. Mendel and Naor ask for p ≥ 2 (Remark 5.5, after Lemma 5.4), but Conjecture 1.1 of [HMO17] is stated for all 1 < p < ∞. Without this remark the next sentences (false for 1 < p < 2) are hard to understand.

Old:

```latex
This is the \emph{heat smoothing conjecture} \cite[Conjecture~1.1]{HMO17}.
```

New:

```latex
This is the \emph{heat smoothing conjecture}; in \cite[Conjecture~1.1]{HMO17} it is stated for all $1<p<\infty$.
```

**5.** Cosmetic. Section 1.1, the rate of [Cort26], line 54. For d = 1 the quotient d/(log d)² is not defined; the theorem of [Cort26] has 1 + ⌊log₂d⌋.

Old:

```latex
proved the rate $c_pd/(\log d)^2$ in place of $c_pd$ on the cube
```

New:

```latex
proved the rate $c_pd/(\log(ed))^2$ in place of $c_pd$ on the cube
```

## 4. Introduction, literature, comparison with the conjecture and with the older paper

**The conjecture.** (1.1) is the question (107) in [MN14, Remark 5.5(3)], for real functions and as an improvement of Lemma 5.4, that is, for 2 ≤ p < ∞; correct. [HMO17, Conjecture 1.1] has 1 < p < ∞ (issue 4). The paper says clearly that (1.1) is not proved for any p > 2, that the result is for Gauss space only, and that the cube implies Gauss space and not conversely ([EI23, Section 1.1], "a standard limiting argument"); correct.

**The older paper [HSG]** (`heat-smoothing-one-logarithm`, final). It has the same three statements for 2 ≤ p ≤ 4 on the cube and in Gauss space, with the absolute constants 1/27, 1/28, 1/75. "For 2 < p ≤ 4 the theorem is contained in [HSG]" is correct. The constants compare as follows: in (a) here 1/(4e(2p−3)), which is better than 1/27 for p < 2.74 and worse after that (1/54 at p = 4); in (c) here about 1/30 near p = 2 and 1/603 at p = 4, against 1/75. The paper makes no claim on this, and none is needed. The description of its method in Section 1.3 is correct (lines with slope ℓ ≥ log(1/T₁), error only from the kernel of P_T, restriction q ≤ 2). [HSG, Lemma 3.1] is exactly the inequality that Corollary 7.2 needs, for 0 < β ≤ 1.

**[Cort26]** (opened, version 2). Theorem 1: rate (p−1)/(256p²)·d/(1+⌊log₂d⌋)², on the cube, 2 ≤ p < ∞, Hilbert space values, quadratic form; correct up to issues 1 and 5. (7) is (5.3) for real numbers with the same constant 2; (8) is the comparison at one time; Section 5 is the passage to the quadratic form; the credit in Section 5.2 is right. Theorem 5 gives the bound (2/p + o(1))d, as quoted; I also derived it myself (Section 2).

**Other sources.** [MN14, Lemma 5.4]: min{t, t²}, constant 1 in front; correct. [HMO17, Theorem 1.2, Proposition 5.5]: d = 1, all 1 < p < ∞, cube and symmetric Markov semigroups with a spectral gap; correct. [EI23, Corollary 2]: correct. [HI26]: abstract says cube and Gauss space, 1 < p < 2; correct. [WY26, Theorem 4]: orders in [1, 2], Ric(L) ≥ 0; correct for m = 0. Not opened: [Mey84], [CGR10] (its abstract gives exponential convergence in L^p from a Poincaré inequality).

**Other sentences.** "If λ is large in terms of r and m", "a single average has this property only for exponents up to 2" (Proposition 6.1 and r = 2 by orthogonality), "only full contractions occur": correct. "The only place where a logarithm is lost" is the factor ℓ = log(e/T) in (4.2): correct.

**Source text** (`targets/heat-smoothing-7Q`). I compared the statements and formulas with `constructor_Q.md` and with the list of issues in `audit_hostile_Q.md`: Theorems Q1, Q2 and Q3 are Theorems 1.1, 1.2 and 7.1; all seven issues are carried out (regularity: Lemma 2.1; vectors: (5.3); exponents above 2: Proposition 6.1; the false last sentence of Q3: Corollary 7.2 and the star graph; credits; endpoint and all of L^p: Section 5.1, Remark 5.1). The blind reconstruction proves (a) with Nelson's hypercontractivity theorem; the printed proof does not use it.

**Formal points.** First page, author field and acknowledgment sentence as prescribed; no other names of companies or products, no e-mail address; 9 references, all cited; my build gives the same 11 pages.

## 5. The sheet N213

I compared the header, "What remains open", (viii) (G), (ix), item (x) with its outline, "Still open", the credits and the entry of the paper. They agree with the paper: the four bounds, the range p ≥ 2, "nothing new on the cube", "false for 1 < p < 2", the main tool with k = m, the outline (1) to (3), the credits. The outline (3) treats T ≤ 1 only, which is enough for 0 < t ≤ 1. No statement is wrong.

**S1.** Minor, goes with issue 1. Item (x), line 215.

Old:

```latex
This is new for $p>4$; there the best rate before was $c_p\,d/(\log d)^2$, which follows from \cite[Theorem~1]{Cort26} by the central limit theorem.
```

New:

```latex
This is new for $p>4$; there the best rate before was $c_p\,d/(\log d)^2$, which follows from \cite[Theorem~1]{Cort26} by the central limit theorem. (Here $p$ is fixed. The constant in \cite{Cort26} is $\frac{p-1}{256p^2}$, while $c_p\le p^{-2}$ here; so for fixed $d$ and large $p$ the older bound is better.)
```

After the merge: "draft, two paper audits pending" in the entry of the paper and the last sentence of "How it was checked" in (x).

## 6. Optional

**O1. Constants that do not degenerate.** With the least m such that q < 2^(m+1) the number r tends to 2 as p tends to 8, 16, 32, … from below, so λ₀(r, m) → ∞ and the constant of the proof tends to 0 there. Another choice of m avoids this, and c_p is then bounded from below on bounded sets of p. (For r ≤ 3/2 and r > (3/2)^(1/2) one has a(1−a) ≥ 0.17.)

O1a, Section 4, first paragraph. Old:

```latex
For $q>2$ let $m$ be the least integer with $q<2^{m+1}$, let $r=q^{1/(m+1)}\in(1,2)$, and let $\lambda=\lambda_0(r,m)$ be the number from Proposition~\ref{prop:positive}.
```

New:

```latex
For $q>2$ let $m$ be the least integer with $q\le(3/2)^{m+1}$, let $r=q^{1/(m+1)}$, and let $\lambda=\lambda_0(r,m)$ be the number from Proposition~\ref{prop:positive}. Then $m\ge1$ and $q>(3/2)^m$, so $(3/2)^{1/2}<r\le3/2$, and by the proof of that proposition $\lambda$ is bounded by a number that depends only on $m$.
```

O1b, end of the proof of Theorem 1.1. Old:

```latex
It depends only on $p$.\qed
```

New:

```latex
It depends only on $p$, and it is bounded from below on every bounded interval $2<p\le p_0$.\qed
```

**O2. A factor p − 1 in (b) and (c).** The sharp comparison is |∂ψ(f)|² ≤ p²/(4(p−1))·⟨∂φ(f), ∂f⟩, also for vectors: with S = ⟨f, ∂f⟩²/(|f|²|∂f|²) the quotient is (1+(p²/4−1)S)/(1+(p−2)S), which is largest for S = 1. This is the lower bound in [Cort26, (7)].

O2a, Section 5.2, estimate of the energy of ψ(f). Old:

```latex
\E|\nabla\psi(f)|^2\le\frac{p^2}4\,\E|f|^{p-2}|\nabla f|^2\le\frac{p^2}4A,
```

New:

```latex
\E|\nabla\psi(f)|^2\le\frac{p^2}{4(p-1)}\,A,
```

O2b, the reason after it. Old:

```latex
and $|\partial_i\psi(f)|\le\frac p2|f|^{p/2-1}|\partial_if|$.
```

New:

```latex
and $|\partial_i\psi(f)|^2=|f|^{p-2}|\partial_if|^2+(\frac{p^2}4-1)|f|^{p-4}\ip f{\partial_if}^2$; the quotient of the second number and the first one is largest if $\partial_if$ is a multiple of $f$.
```

O2c, next display. Old:

```latex
\le2t\,\E|\nabla\psi(f)|^2\le\frac{p^2t}2A,
```

New:

```latex
\le2t\,\E|\nabla\psi(f)|^2\le\frac{p^2t}{2(p-1)}A,
```

O2d, the result. Old:

```latex
A\ \ge\ \frac1{p^2t}\,\|f\|_p^p=\frac1{p^2\kappa}\,\frac d{\log(ed)}\,\|f\|_p^p .
```

New:

```latex
A\ \ge\ \frac{p-1}{p^2t}\,\|f\|_p^p=\frac{p-1}{p^2\kappa}\,\frac d{\log(ed)}\,\|f\|_p^p .
```

O2e, the constant. Old:

```latex
we take the minimum of $c_*/4$ and $1/(p^2\kappa)$.
```

New:

```latex
we take the minimum of $c_*/4$ and $(p-1)/(p^2\kappa)$.
```

**O3.** The reason for "not convex".

O3, Section 1.2, end of the paragraph. Old:

```latex
So $\log\|P_tf\|_p^p$ is not a convex function of $t$ in general, although it is convex for $p=2$.
```

New:

```latex
So $\log\|P_tf\|_p^p$ is not a convex function of $t$ in general, although it is convex for $p=2$: otherwise its derivative would be at most $-pd$ for all $t$, because this function is at most $C_f-pdt$.
```

All optional texts were compiled together with Section 3: 11 pages, no warning. Issue 1 stays true with O2 (c_p ≤ p^(−2)).
