Curated by Paata Ivanisvili

# N113: the eighth Busemann–Petty problem has a positive answer in an explicit neighbourhood of the ellipsoids, in every dimension n ≥ 3

**Target:** volume-product-global. **Constructor pass A5** (companion of `constructor_A4.md`, quoted as [A4]; [A] = `constructor_A.md`, [A2] = `constructor_A2.md`). Tuesday 22 December 2026, 13:20 PT.

**STATUS: PROVED (to be audited).** Let n ≥ 3 and let K ⊂ ℝⁿ be an origin-symmetric convex body whose surface area measure is dS_K(u) = c·|K∩u^⊥|^{n+1}du. If the Banach–Mazur distance of K and the ball is at most 1+ε_n, then K is an ellipsoid; ε_3 = 0.009, ε_n = min{1/(4n(n+6)), 10/n³} for n ≥ 4 (for n = 4, 5, 6, 8, 10: 0.0062, 0.0045, 0.0034, 0.0022, 0.0015). In the position "no part of degree 2" it is enough that max ρ_K/min ρ_K ≤ 1.025 for n = 3 and ≤ 1+min{1/(11n), 4/n²} for n ≥ 4.
**Not claimed:** that solutions lie in this neighbourhood. For n = 3 and for n ≥ n₀ Problem 8 is solved elsewhere in this repository; here the point is that the neighbourhood is explicit for every n.

---

# 1. Claims

> **Notation.** S = S^{n−1}, σ the uniform probability measure on S, E the mean over S; h_K, ρ_K, S_K the support function, the radial function and the surface area measure of an origin-symmetric convex body K ⊂ ℝⁿ. K *solves Problem 8* if S_K has the density c·|K∩u^⊥|^{n+1} with respect to σ, with a constant c. (This is the equation |K∩u^⊥|^{n+1}·κ(u) = const of Busemann and Petty, κ(u) the Gauss curvature at the point with the outer normal u; ellipsoids are solutions, and the equation is invariant under GL(n).) B is the unit ball, d_BM(K,B) = min{λ ≥ 1: B ⊂ TK ⊂ λB for some T ∈ GL(n)}.
>
> **Theorem 10.** Let n ≥ 3 and let K ⊂ ℝⁿ solve Problem 8.
> (a) Assume that E[ρ_K(w)^{n−1}w⊗w] is a multiple of the identity and that max ρ_K/min ρ_K ≤ R_n, where R_3 = 1.025 and R_n = 1+min{1/(11n), 4/n²} for n ≥ 4. Then K is a ball.
> (b) Assume that d_BM(K,B) ≤ 1+ε_n, where ε_3 = 0.009 and ε_n = min{1/(4n(n+6)), 10/n³} for n ≥ 4. Then K is an ellipsoid.

| Item | Content | Tag |
|---|---|---|
| Lemma 11 | six inequalities for solutions | [proved] |
| Proposition 12 | the uniqueness criterion | [proved] |
| Section 4 | the numbers R_n | [proved]; n ≤ 45 with ball arithmetic (`code_A5/table8.py`), n ≥ 45 by hand |
| Theorem 10 | | [proved]; (b) uses Lemma 9 of [A4] |

**Black box.** Alexandrov's theorem: h_K is twice differentiable almost everywhere; the density of the absolutely continuous part of S_K is det(D²h_K(u)|u^⊥) for almost every u, and the density of the absolutely continuous part of the measure Δh_K+(n−1)h_K on S is tr(D²h_K(u)|u^⊥) (R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, second edition, Sections 2.5 and 4.2). (Alternatively: here S_K has a positive Lipschitz density, so h_K is of class C² by the regularity theory of the Minkowski problem.)

**Conventions** as in [A4]: f_k is the part of f of degree k, ‖f‖² = Ef², E_k = k(k+n−2), 𝓡 the spherical Radon transform with multipliers λ_k; |λ_k| ≤ λ_4 = 3/((n−1)(n+1)) for all k ≥ 4.

**Idea.** The inequality between the arithmetic and the geometric mean of the principal radii of curvature turns the equation into Δh+(n−1)h ≥ (n−1)b₁a^{(n+1)/(n−1)} with a = 𝓡(ρ^{n−1})/Eρ^{n−1}. Tested with h−min h this gives E|∇h|²−(n−1)Var h ≤ (max(1−h)₊)·(total mass of the defect)+(terms with a−1). The terms with a−1 are small because a has no part of degree 2 and λ_4 is small. The total mass is controlled by n·E log(h/ρ) (from E[h·density of S_K] = Eρⁿ), and E log(h/ρ) ≤ (1+small)·E|∇h|² by the inequality 1−ρ/h ≤ ⟨∇log h,∇log ρ⟩ and the same defect. So E|∇h|² ≤ C·n·max|1−h|·E|∇h|²+small, and h is constant if max|1−h| is less than c/n.

---

# 2. Six inequalities

Let K solve Problem 8, r_2 = 0 for r = ρ^{n−1}/Eρ^{n−1}, ρ = ρ_K, h = h_K. Multiply K by a constant so that Eh = 1. Put
 h = 1+η, a = 𝓡r = 1+α, d = log(h/ρ) ≥ 0, p = (n+1)/(n−1) ∈ (1,2], R = max ρ/min ρ, τ = log R, W = R^{n−1}, e = 1−1/R.
As max ρ = max h and min ρ = min h, and Eh = 1:
 1/R ≤ h ≤ R, −η ≤ e, 0 ≤ d ≤ τ, 1/W ≤ min r ≤ a ≤ max r ≤ W. (2.1)
Eη = Eα = 0, α_2 = λ_2r_2 = 0. All these functions are even Lipschitz functions. Let s be the density of S_K with respect to nκ_nσ. Then s = c₁aⁿ⁺¹ and
 E[hs] = |K|/κ_n = Eρⁿ, i.e. c₁E[haⁿ⁺¹] = Eρⁿ. (2.2)
Put b₁ = c₁^{1/(n−1)}. By Alexandrov's theorem and the inequality of the arithmetic and geometric means,
 D := Δh+(n−1)h−(n−1)b₁a^pσ is a **non-negative** measure on S (2.3)
[the singular part of the first two terms is ≥ 0, and almost everywhere tr(D²h|u^⊥) ≥ (n−1)det(D²h|u^⊥)^{1/(n−1)} = (n−1)s^{1/(n−1)}, since S_K is absolutely continuous]. Its total mass is D(S) = (n−1)(1−b₁E a^p). As E a^p ≥ (Ea)^p = 1,
 b₁ ≤ 1 and D(S) ≤ Λ := (n−1)(1−b₁).
*Quantities:* 𝒢 = E|∇η|², x = Ed, η′ = η−η_2, Y = ‖r−1‖/(n−1). Since the eigenvalues of −Δ on even functions of mean 0 are 2n, 4(n+2), …,
 ‖η‖² ≤ 𝒢/(2n), ‖η′‖² ≤ 𝒢/(4(n+2)), ‖d‖² ≤ τx. (2.4)

**Lemma 11.** *Assume Rτ < 1.*
(a) Y ≤ W(‖η‖+‖d‖) *and* ‖α‖ ≤ 3Y/(n+1).
(b) 𝒢−(n−1)‖η‖² ≤ eD(S)−(n−1)b₁E[η(a^p−1)].
(c) −(n−1)b₁E[η(a^p−1)] ≤ 3‖η′‖Y+e·9W^{2−p}Y²/((n−1)(n+1)).
(d) Λ ≤ nRx/(1−Rτ)+Z, Z := 3‖η′‖Y+(9n/(2(n+1)))·W^{n−1}R·Y².
(e) R^{−3/2}x ≤ R𝒢+∫d dΔη, *where* ∫d dΔη := −E⟨∇d,∇η⟩.
(f) ∫d dΔη ≤ τΛ+3W^{p−1}‖d‖Y+(n−1)‖d‖‖η‖.

*Proof.* (a) |ρ^{n−1}−1| ≤ |h^{n−1}−1|+h^{n−1}(1−e^{−(n−1)d}) ≤ (n−1)(max h)^{n−1}(|η|+d), as max h ≥ 1. The variance of ρ^{n−1} is at most E(ρ^{n−1}−1)², and Eρ^{n−1} ≥ (min h)^{n−1}. This is the first claim. α = 𝓡(r−1) has only parts of degree ≥ 4, so ‖α‖ ≤ λ_4‖r−1‖.

(b) ∫η dD = −𝒢+(n−1)E[η(1+η)]−(n−1)b₁E[ηa^p] = −𝒢+(n−1)‖η‖²−(n−1)b₁E[η(a^p−1)], and −∫η dD ≤ e·D(S) by (2.1).

(c) By Taylor's formula and 1 < p ≤ 2, a^p−1 = pα+β with 0 ≤ β ≤ ½p(p−1)·max(1,a^{p−2})α² ≤ (n+1)(n−1)^{−2}W^{2−p}α². As α_2 = 0, −E[ηα] = −E[η′α] ≤ ‖η′‖‖α‖; and −E[ηβ] ≤ eEβ. Use b₁ ≤ 1, (n−1)p = n+1 and (a).

(d) As 1−b₁ ≤ −log b₁, Λ ≤ −log c₁ = log E[haⁿ⁺¹]−log Eρⁿ. First, Eρⁿ ≥ (Eρ)ⁿ, Eρ = E[he^{−d}] ≥ 1−E[hd] ≥ 1−Rx, and −log(1−Rx) ≤ Rx/(1−Rx) ≤ Rx/(1−Rτ). Secondly, log E[haⁿ⁺¹] ≤ E[h(aⁿ⁺¹−1)] ≤ (n+1)E[hα]+½n(n+1)W^{n−1}E[hα²] by Taylor's formula; E[hα] = E[ηα] = E[η′α]. Use (a) and h ≤ R.

(e) 1−e^{−d} ≤ ⟨∇log h,∇log ρ⟩ almost everywhere [A, Lemma 5(a); [A4], Lemma 7(a)]. Multiply by h and use h∇log h = ∇η, log ρ = log h−d:
 E[h(1−e^{−d})] ≤ E⟨∇η,∇log h⟩−E⟨∇η,∇d⟩ ≤ R𝒢−E⟨∇η,∇d⟩.
Moreover h ≥ 1/R and d ≤ 2sinh(d/2) = e^{d/2}(1−e^{−d}) ≤ R^{1/2}(1−e^{−d}).

(f) By (2.3), ∫d dΔη = ∫d dD+(n−1)E[d(b₁a^p−1−η)] ≤ τD(S)+(n−1)E[d(a^p−1)₊]+(n−1)E[d|η|], since b₁ ≤ 1 and d ≥ 0. And (a^p−1)₊ ≤ pW^{p−1}|α|. Use (a). ∎

---

# 3. The criterion

**Proposition 12.** *Let n ≥ 3, let K solve Problem 8 with r_2 = 0, R ≥ max ρ_K/min ρ_K, τ = log R, Rτ < 1, W = R^{n−1}, and let ξ > 0. Put*
 g = (2n)^{−1/2}, g₁ = (4(n+2))^{−1/2}, δ = (τξ)^{1/2}, y = W(g+δ), z = 3g₁y+(9n/(2(n+1)))W^{n−1}R·y², L = nRξ/(1−Rτ)+z.
*If*
 (C1) R^{3/2}[R+τL+3R²δy+(n−1)δg] < ξ *and* (C2) (1−1/R)L+3g₁y+(1−1/R)·9W^{2−p}y²/((n−1)(n+1)) < (n+1)/(2n),
*then K is a ball.*

*Proof.* All left sides increase with R, so we may take R = max ρ/min ρ. Suppose 𝒢 > 0 and let ξ* = x/𝒢. By (2.4) and Lemma 11(a),(d) the quantities ‖η‖, ‖η′‖, ‖d‖, Y are at most 𝒢^{1/2} times g, g₁, (τξ*)^{1/2}, W(g+(τξ*)^{1/2}), and Λ ≤ 𝒢·L with ξ* in place of ξ. Note W^{p−1} = R². So by Lemma 11(e),(f), ξ* ≤ Φ(ξ*), where Φ(ξ) is the left side of (C1). Φ(ξ) = A₀+A₁ξ^{1/2}+A₂ξ with A₀, A₁, A₂ > 0, so ξ−Φ(ξ) is a quadratic polynomial in ξ^{1/2} with negative values at ξ = 0; since it is positive at the given ξ, it is positive for all larger numbers (A₂ < 1, and a quadratic polynomial with positive leading coefficient and negative value at 0 has exactly one positive zero). Hence ξ* < ξ. By (2.4), 𝒢−(n−1)‖η‖² ≥ 𝒢(n+1)/(2n). So Lemma 11(b),(c), D(S) ≤ Λ and the monotonicity in ξ show that (n+1)/(2n) is at most the left side of (C2). This is a contradiction. So 𝒢 = 0, h_K is constant, and K is a ball. ∎

---

# 4. The numbers

Take ξ = 2.

**3 ≤ n ≤ 45.** (C1), (C2) for the numbers R_n of Theorem 10 were checked with ball arithmetic (`code_A5/table8.py`, output `table8.out`). The values are, for n = 3: (C1) 1.950 < 2, (C2) 0.662 < 0.667; n = 4: 1.949, 0.607 < 0.625; n = 5: 1.849, 0.529 < 0.6; n = 10: 1.660, 0.366 < 0.55.

**n ≥ 45.** R = 1+4/n². Then τ ≤ 4/n², W ≤ e^{4/n} ≤ 1.093, W^{n−1} ≤ e⁴ ≤ 54.6, R ≤ 1.002, R^{3/2} ≤ 1.003, Rτ ≤ 0.002, δ ≤ 2.829/n, g = 0.7072n^{−1/2}, g₁ ≤ ½n^{−1/2}. So y ≤ 1.093(0.7072+2.829/45^{1/2})n^{−1/2} ≤ 1.235n^{−1/2}, z ≤ (1.86+4.5·54.6·1.002·1.526)/n ≤ 378/n ≤ 0.187n, L ≤ 2.009n+0.187n ≤ 2.2n. Hence
 (C1): ≤ 1.003·[1.002+8.8/n+10.6/n^{3/2}+2.01/n^{1/2}] ≤ 1.003·[1.002+0.196+0.036+0.300] < 1.55 < 2;
 (C2): ≤ 8.8/n+1.86/n+10^{−5} ≤ 0.24 < ½.
This proves Theorem 10(a). ∎

**Proof of Theorem 10(b).** The equation is invariant under linear maps [the density f_K of S_K, extended to ℝⁿ∖{0} as a homogeneous function of degree −(n+1), satisfies f_{TK}(u) = (det T)²f_K(Tᵗu), and A_{TK}(u) = |det T|·A_K(Tᵗu) for the extension of degree −1]. So we may assume B ⊂ K ⊂ (1+ε_n)B. By Lemma 9 of [A4] with e^{τ₀} = 1+ε_n and e^{x₀} = R_n/(1+ε_n) a linear image of K satisfies the assumptions of (a), provided that
 1−((1+ε_n)/R_n)² > (2(n+2)/(π(n−1)))((1+ε_n)^{n−1}−1). (4.1)
For n ≤ 45 this was checked with ball arithmetic. For n > 45: ε_n ≤ 10/n³, R_n = 1+4/n², so x₀ ≥ 4/n²−8/n⁴−10/n³ ≥ 3.77/n², and the left side is 1−e^{−2x₀} ≥ 7.5/n²; the right side is ≤ (2/π)(47/44)(e^{10/n²}−1) ≤ 6.9/n². ∎

---

# 5. Comments

1. *Comparison.* The local theorem for Problem 8 is due to Alfonseca, Nazarov, Ryabogin and Yaskin; their neighbourhood is not explicit. The equation is elliptic, so the high degrees make no difficulty; for n = 3 the neighbourhood is larger than the one for Problem 5 in [A4], for n ≥ 5 it is smaller (R_n−1 is of order 1/n and 1/n², there (log n)/n).
2. *Size.* max|1−h| ≤ c/n is the natural limit of this argument: the total mass of the defect D is about n·E log(h/ρ) ≈ n𝒢. For n > 45 the loss is larger only because aⁿ⁺¹ was estimated by its maximum.
3. *Use.* For 5 ≤ n < n₀ Problem 8 is reduced to bodies outside this neighbourhood; a computer-assisted proof can stop there.

# 6. Credit and literature

- Alfonseca, Nazarov, Ryabogin, Yaskin, Adv. Math. 390 (2021), 107920, arXiv:2101.08384 (local theorem). The pointwise inequality in (e): [A, Lemma 5(a)] and `targets/busemann-petty-5-linear` (Proposition 2). Lemma 9: [A4]. The rest is new here.
- Neighbouring folders (`busemann-petty-8-small-n`, `-large-n`, `-dim-n`, `-revolution`, `busemann-petty-5-8`): searched for "explicit" and "neighbourhood"; no explicit neighbourhood for Problem 8 found. Literature searches as in [A, Section 8].

*Verdict.* Theorem 10: NEW AS FAR AS WE CAN TELL.

# 7. What an auditor should attack hardest

1. (2.3): the a.e. inequality and the sign of the singular part; that S_K is absolutely continuous is used here.
2. Lemma 11(b),(c): the test function; that α has no part of degree 2; β ≥ 0.
3. Lemma 11(d): the direction of all inequalities; Eh = 1.
4. Lemma 11(f): b₁ ≤ 1 is used for positive d only.
5. Proposition 12: homogeneity in 𝒢, and the argument with the quadratic polynomial.

# 8. Proposed sheet text (LaTeX)

```latex
\item[] \emph{An explicit neighbourhood.} \emph{Let $n\ge4$ and let $K\subset\R^n$ be a solution of Problem 8 whose Banach--Mazur distance to the ball is at most
$1+\min\{\frac1{4n(n+6)},\frac{10}{n^3}\}$. Then $K$ is an ellipsoid.} The neighbourhood in the local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin is not explicit.
\emph{Idea of the proof.} In a linear position in which $\varrho_K^{n-1}$ has no part of degree $2$, normalize $\int h_K\,d\sigma=1$. The arithmetic--geometric mean inequality
for the radii of curvature gives $\Delta h_K+(n-1)h_K\ge(n-1)b\,a^{(n+1)/(n-1)}$ with $a$ the normalized section function. Tested with $h_K-\min h_K$, this bounds
$\int|\nabla h_K|^2$ by $\max|1-h_K|$ times the total mass of the defect; the latter is at most about $n\int\log(h_K/\varrho_K)$, which is bounded by $n\int|\nabla h_K|^2$.
```

---

# Errata after the audit (22 December 2026, 14:23 PT; appended by the recorder)

The text above is the audited version (md5 6d53bc5bcfbf4088607c143e0be0a1df); it was not changed. The hostile audit (`audit_hostile_A5.md`) and the blind reconstruction (`blind_reconstruction_A5.md`, level 1) confirm Theorem 10 with the stated numbers.

1. *(F1) Status.* Problem 8 is solved for n = 3, 4, 5 and for n ≥ n₀ (sheet N113), not only for n = 3 and n ≥ n₀. In these dimensions no closeness is needed.
2. *(F2) Section 8, idea of the proof.* What is proved is E log(h/ρ) < 2E|∇h|² (Proposition 12 with ξ = 2), so the bound is 2n∫|∇h_K|², not n∫|∇h_K|². The bound "by max|1−h_K| times the total mass" holds up to a constant factor and small terms with a−1.
3. *(F3) Black box.* The densities of the absolutely continuous parts of S_K and of Δh_K+(n−1)h_K: D. Hug, Adv. Math. 169 (2002), no. 1, 92–117; R. Howard, D. Hug, Mathematika 54 (2007), 15–24, Lemma 2.1. The one inequality that is needed has a short proof in `audit_hostile_A5.md`, Section 1.
4. *Stronger form.* The blind reconstruction proves (a) with max ρ_K/min ρ_K ≤ 1+min{1/(7n), 1.6(log n)/n²} and (b) with the factor 1+min{1/(4n(n+6)), 2.65(log n)/n³}, for all n ≥ 3, by the Alexandrov–Fenchel inequality in place of (2.3).
5. *Sheet.* The text of Section 8 was not used; the sheet outlines the proof of the blind reconstruction.
