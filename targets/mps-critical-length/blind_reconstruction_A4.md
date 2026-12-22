Curated by Paata Ivanisvili

# Blind reconstruction A4 (level 1): R8 and R9, McGehee–Pigno–Smith inequality on an interval of length exactly 1

Read: `blind_statements_A4.md` (md5 f7ba5d03184b732ab1615db27615fe4c) and the rules. Nothing else in `targets/mps-critical-length/` or `targets/mps-*`, not the sheet N138, not `paper/mps-inequality`, no git history. Times: 22 December 2026, PT; task received 03:34, proof found before 03:57, first version 04:02, final version 04:07. The proofs were written before any search in the literature.

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| **R9** (Theorem 13) | **VALID** | Sections 1–6, complete |
| **R8** (Corollary 14) | **VALID** | Section 7, from R9 with K₁ = 1, K₂ = K₃ = max(1,K₀) |

No correction of the statements is needed. Attempts to refute R8 numerically: Section 8.

**What the proof uses.** R9 enters only through Lemma 1: for every λ ∈ S there is an entire function Φ_λ of exponential type π with Φ_λ(λ) = 1, Φ_λ = 0 on Λ∖{λ} and |Φ_λ(x)| ≤ C₀(1+|x−λ|)^{−2} on ℝ. So the proof gives more: *the inequality holds, with a constant that depends only on C₀, for every finite 1-separated Λ = R∪S with R ⊂ θ+ℤ for which such functions exist.*

**Idea.** By duality one needs F ∈ L^∞(−½,½) with a bound for ‖F‖_∞ and with F̂(λ_j) close to w_j, |w_j| ≈ 1/j. For integers this is the function of McGehee, Pigno and Smith: blocks f_k, multiplied by factors with one-sided spectrum. A frequency μ ∉ ℤ also sees the lower blocks, because e(μt) is not periodic. For a bounded function with spectrum ≤ p this *leak* at μ > p is an average of the function near t = ±½ at the scale 1/(μ−p). Two devices remove it. (1) The terms with the exceptional frequencies are the functions φ_λ with the transforms Φ_λ; they vanish at t = ±½, so they leak nothing. (2) The factors get additional terms that make the sum of all much lower blocks small near t = ±½ on the scale of the block in question; the cost is small in L². What is left of the leaks is bounded by constants and is corrected through the coefficients of the φ_λ; this is a fixed point problem in finite dimension.

## 1. Notation and three facts

e(x) = e^{2πix}. All functions F live on (−½,½) and are identified with 1-periodic functions; F̂(ξ) = ∫_{−1/2}^{1/2}F(t)e(−ξt)dt for *real* ξ; norms are those of L^p(−½,½). Multiplying Σa_je(λ_jt) by e(−θt) we may assume θ = 0. So R = Λ∩ℤ, S = Λ∖ℤ, and |λ−n| > 1 for λ ∈ S, n ∈ R.

**(F1)** *If A is a finite 1-separated set and f ∈ L², then Σ_{μ∈A}|f̂(μ)|² ≤ (π²/4)‖f‖₂².*
Proof. (sin πt/πt)² ≥ 4/π² for |t| ≤ ½, and the Fourier transform (1−|ξ|)₊ of this function vanishes for |ξ| ≥ 1. So ∫_{−1/2}^{1/2}|Σb_μe(μt)|²dt ≤ (π²/4)∫_ℝ(sin πt/πt)²|Σb_μe(μt)|²dt = (π²/4)Σ|b_μ|². Now use duality. ∎

**(F2)** *Let Φ ∈ L^∞, p ∈ ℤ, and Φ̂(n) = 0 for all integers n > p ("spectrum ≤ p"). Then Φ(t) = e(pt)u(e(−t)) with u ∈ H^∞(𝔻), |u| ≤ ‖Φ‖_∞, and for real s > 0*
  Φ̂(p+s) = (sin πs/π)∫₀¹u(−x)x^{s−1}dx, *hence* |Φ̂(p+s)| ≤ ‖Φ‖_∞/(πs).
*Moreover u(−x) = (P_x∗(e(−p·)Φ))(½), P_x(t) = Σ_n x^{|n|}e(nt).*
Proof. u(z) = Σ_{n≥0}Φ̂(p−n)zⁿ. For Φ = e((p−n)t): Φ̂(p+s) = sin π(n+s)/(π(n+s)) = (−1)ⁿ(sin πs/π)∫₀¹x^{n+s−1}dx. By absolute convergence the formula holds for e(pt)u(ρe(−t)), ρ < 1; let ρ → 1 (L¹-convergence on the left, dominated convergence on the right). ∎

**(F3)** *For real ρ ∈ L², ρ ≥ 0, let v_ρ(z) = ρ̂(0)+2Σ_{n≥1}ρ̂(−n)zⁿ and M_ρ(t) = exp(−v_ρ(e(−t))).* Then Re v_ρ(xe(−t)) = (P_x∗ρ)(t) ≥ 0, so exp(−v_ρ) ∈ H^∞(𝔻), and:
 (a) |M_ρ| = e^{−ρ} ≤ 1, M_ρ has spectrum ≤ 0, M_ρM_ρ′ = M_{ρ+ρ′}; |exp(−v_ρ(−x))| = exp(−(P_x∗ρ)(½));
 (b) ‖M_ρ−1‖₂ ≤ √2‖ρ‖₂, since |e^{−z}−1| ≤ |z| for Re z ≥ 0 and ‖v_ρ(e(−t))‖₂² = ρ̂(0)²+4Σ_{n≥1}|ρ̂(n)|² ≤ 2‖ρ‖₂²;
 (c) ρ ↦ M_ρ is continuous from L² to L², since |e^{−z}−e^{−z′}| ≤ |z−z′| for Re z, Re z′ ≥ 0;
 (d) if Φ is as in (F2), then ΦM_ρ is bounded, has spectrum ≤ p, and its function u is that of Φ times exp(−v_ρ).

Trivially |F̂(ξ)| ≤ ‖F‖₁ ≤ ‖F‖₂.

## 2. The local functions

**Lemma 1.** *Under the hypotheses of R9 (θ = 0) there is C₀ = C₀(K₁,K₂,K₃) ≥ 1, and for every λ ∈ S a continuous φ_λ on ℝ with φ_λ(t) = 0 for |t| ≥ ½, such that Φ_λ(ξ) = ∫φ_λ(t)e(−ξt)dt satisfies*
 (a) Φ_λ(λ) = 1 *and* Φ_λ(μ) = 0 *for* μ ∈ Λ∖{λ};
 (b) |Φ_λ(ξ)| ≤ C₀(1+|ξ−λ|)^{−2} *for* ξ ∈ ℝ;
 (c) |φ_λ(t)| ≤ 20C₀ s log(e/s), s = ½−|t|, *for* |t| < ½, *and* ‖φ_λ‖_∞ ≤ 2C₀;
 (d) ‖Σ_λy_λφ_λ‖₂ ≤ 3C₀(Σ|y_λ|²)^{1/2} *for all numbers* y_λ.

*Proof.* Let n₀ be an integer with |λ−n₀| ≤ ½. As |λ−n| > 1 for n ∈ R, n₀ ∉ R. If n₀ ∉ m(S), then n₀ is one of the integers allowed as σ in the hypothesis, and we take σ = n₀. Otherwise take the given σ. Put D_μ = m(μ)−μ and

 P_λ(ξ) = sin πξ/((ξ−m(λ))(ξ−σ)) · Q_λ(ξ), Q_λ(ξ) = ∏_{μ∈S∖{λ}}(ξ−μ)/(ξ−m(μ)) = ∏_{μ∈S∖{λ}}(1+D_μ/(ξ−m(μ))).

The integers m(μ) (μ ∈ S) and σ are different, so P_λ is entire. It vanishes on S∖{λ}, and on R, because R does not meet m(S)∪{σ}.

*Estimate of Q_λ.* Let ξ = x+iη with η ∈ {−1,1}, or ξ = x = λ, η = 0. Call μ ∈ S∖{λ} near if |m(μ)−x| < 2K₁; there are at most 4K₁+1 near μ. For the other ones z_μ = D_μ/(ξ−m(μ)) satisfies |z_μ| ≤ ½, so |log|1+z_μ|−Re z_μ| ≤ |z_μ|², and Σ|z_μ|² ≤ 2K₁²Σ_{i≥0}(2K₁+i)^{−2} ≤ 1+K₁. Let μ₁ < … < μ_r be the elements with m(μ) ≥ x+2K₁. As m is increasing, they form an end segment of S, from which at most λ is missing; so all sums D_{μ₁}+…+D_{μ_i} are bounded by 2K₂+K₁. With b_i = 1/(ξ−m(μ_i)) we have |b_r|+Σ_i|b_{i+1}−b_i| ≤ 1/(m(μ₁)−x) ≤ 1/(2K₁), because |b_{i+1}−b_i| ≤ 1/(m(μ_i)−x)−1/(m(μ_{i+1})−x). Summation by parts gives |ΣD_{μ_i}b_i| ≤ (2K₂+K₁)/(2K₁). The same holds for the μ with m(μ) ≤ x−2K₁. So the product over all μ that are not near lies between two positive constants that depend on K₁, K₂.

*Upper bound of P_λ.* Let η = ±1. The near factors are at most 1+K₁ in modulus, since |ξ−m(μ)| ≥ 1. Moreover 1+|x−λ| ≤ 1+K₁+|ξ−m(λ)| ≤ (2+K₁)|ξ−m(λ)|, the same with σ, K₃, and |sin πξ| ≤ cosh π. So |P_λ(ξ)| ≤ C(1+|x−λ|)^{−2} for |Im ξ| = 1. The function P_λ(ξ)(ξ−λ+2i)² is analytic and bounded for |Im ξ| ≤ 1 (P_λ is sin πξ times a rational function that is O(|ξ|^{−2}) at infinity), so it is bounded there by its supremum on |Im ξ| = 1. Hence |P_λ(ξ)| ≤ C(1+|ξ−λ|)^{−2} on ℝ, C = C(K₁,K₂,K₃).

*Lower bound of |P_λ(λ)|.* Each near factor of Q_λ(λ) is |λ−μ|/|λ−m(μ)| with |λ−μ| ≥ 1 and 0 < |λ−m(μ)| ≤ 2K₁. Also |λ−m(λ)| ≤ K₁, |λ−σ| ≤ K₃ and |sin πλ| ≥ 2|λ−n₀|. By the choice of σ the integer n₀ is σ or one of the numbers m(μ), μ ∈ S. So exactly one of the denominators |λ−σ|, |λ−m(λ)|, |λ−m(μ)| (μ near) is |λ−n₀|, and with |sin πλ| it gives a factor ≥ 2. All other factors are bounded from below. So |P_λ(λ)| ≥ c(K₁,K₂,K₃) > 0.

Let Φ_λ = P_λ/P_λ(λ). (a) and (b) hold. Φ_λ is entire of exponential type π and in L¹∩L²(ℝ), so by the Paley–Wiener theorem it is the Fourier transform of φ_λ(t) = ∫Φ_λ(ξ)e(ξt)dξ, which is continuous on ℝ and vanishes for |t| > ½, hence also at t = ±½.
(c) ‖φ_λ‖_∞ ≤ ∫|Φ_λ| ≤ 2C₀. As φ_λ(±½) = 0, for t = ±(½−s)
 |φ_λ(t)| = |∫Φ_λ(ξ)[e((ξ−λ)t)−e(±(ξ−λ)/2)]dξ| ≤ C₀∫_ℝmin(2,2π|u|s)(1+|u|)^{−2}du ≤ C₀(4πs log(1+1/s)+4s) ≤ 20C₀s log(e/s).
(d) By Plancherel and Cauchy–Schwarz the square of the left side is ≤ ∫(Σ_λ|Φ_λ|)(Σ_λ|y_λ|²|Φ_λ|)dξ, and Σ_λ|Φ_λ(ξ)| ≤ C₀·2Σ_{i≥0}(1+i)^{−2} ≤ 4C₀, ∫|Φ_λ| ≤ 2C₀. ∎

For integers n, Φ_λ(n) is the n-th Fourier coefficient of φ_λ as a periodic function.

## 3. Blocks and the function F

*Constants.* C, C₁, C₂, … ≥ 1 depend only on C₀, that is, on K₁, K₂, K₃. The parameters q, A₁, A, η, ε, τ, ℓ, T, k₀ are fixed in Section 5; they depend only on C₀, too. It is important that C, C_i do not depend on these parameters.

*Blocks.* For k ≥ k₀ let Λ_k = {λ_j : 4^k ≤ j+4^{k₀}−1 < 4^{k+1}}. Let k₁ be the last k with Λ_k ≠ ∅. Then |Λ_k| ≤ 3·4^k, with equality for k₀ ≤ k < k₁. R_k = R∩Λ_k, S_k = S∩Λ_k. As Λ is 1-separated,

(3.1) μ−λ ≥ 3·4^{j−1}+1 for μ ∈ Λ_j, λ ∈ Λ_k, k ≤ j−2 (all of Λ_{j−1} lies between them).

*Targets.* Let w_λ (λ ∈ Λ) be given with |w_λ| ≤ 4^{−k} for λ ∈ Λ_k.

*Unknowns.* y = (y_λ)_{λ∈S}; Y is the set of all y with ‖y‖_{(k)} := (Σ_{λ∈S_k}|y_λ|²)^{1/2} ≤ A₁2^{−k} for all k. It is convex and compact. Then Σ_{S_k}|y_λ| ≤ 2A₁. Let

 f_k = f_k^R+g_k, f_k^R = Σ_{n∈R_k}w_ne(nt), g_k = Σ_{λ∈S_k}y_λφ_λ.

By Lemma 1, ‖f_k^R‖_∞ ≤ 3, ‖f_k^R‖₂ ≤ 2·2^{−k}, ‖g_k‖_∞ ≤ 4C₀A₁, ‖g_k‖₂ ≤ 3C₀A₁2^{−k}. So with A := 3+4C₀A₁

(3.2) ‖f_k‖_∞ ≤ A, ‖f_k‖₂ ≤ A2^{−k}.

*Multipliers.* Let ζ_j = ℓ on {|t| ≥ ½−T4^{−j}} and 0 elsewhere, for k₀ ≤ j ≤ k₁, and ζ_j = 0 for j > k₁. We shall have T4^{−k₀} ≤ ½. Let

 ρ_k = εΣ_{i≥k}|f_i|+Σ_{i≥k+q}ζ_i, E_k = M_{ρ_k}, F = F_y = Σ_{k=k₀}^{k₁}f_kE_{k+1}.

*(3.3)* ‖E_{k+1}−1‖₂ ≤ ε₁2^{−k} with ε₁ = √2(εA+ℓ√(2T)2^{−q}). This follows from (F3)(b), (3.2), ‖ζ_i‖₂ = ℓ(2T)^{1/2}2^{−i} and Σ_{i>k}2^{−i} ≤ 2^{−k}.

*(3.4)* Let εA ≤ 1 and B = 2/ε. For every l the partial sum F_{≤l} := Σ_{k≤l}f_kE_{k+1} is S_lE_{l+1} with |S_l| ≤ B; in particular ‖F‖_∞ ≤ B.
Proof. S_l = Σ_{k≤l}f_kM_{ρ_{k+1}−ρ_{l+1}}, and ρ_{k+1}−ρ_{l+1} = εΣ_{k<i≤l}|f_i|+Σ_{k+q<i≤l+q}ζ_i ≥ 0. So S_l = S_{l−1}M_{ε|f_l|+ζ_{l+q}}+f_l and |S_l| ≤ |S_{l−1}|e^{−ε|f_l|}+|f_l|. If |S_{l−1}| ≤ 2/ε, then, as e^{−r} ≤ 1−r/2 for 0 ≤ r ≤ 1, |S_l| ≤ (2/ε)(1−ε|f_l|/2)+|f_l| = 2/ε. ∎

## 4. The leak of the lower blocks

**Lemma 2.** *Let y ∈ Y, j ≥ k₀+2, μ ∈ Λ_j, p = ⌈max Λ_{j−2}⌉+4^{j−1}, s = μ−p. Then s ≥ 4^j/2 by (3.1). For k ≤ j−2 let g_k⁺ be the part Σ_{n>p}ĝ_k(n)e(nt) of the Fourier series of g_k, and g_k⁻ = g_k−g_k⁺.*
 (a) ‖g_k⁺‖_∞ ≤ CA₁4^{−j}, ‖g_k⁺‖₂ ≤ CA₁8^{−j}.
 (b) |(g_kE_{k+1})^(μ)| ≤ CA₁8^{−j} *for* k ≤ j−2.
 (c) |(f_k^RE_{k+1})^(μ)| ≤ 2·4^{−j} *for* k ≤ j−2.
 (d) *Let l = j−q−1 ≥ k₀ and suppose that Σ_{k≤l}‖g_k⁺‖_∞ ≤ B. Then* |(F_{≤l})^(μ)| ≤ 3Bτ4^{−j}+CA₁j8^{−j}, *if* ℓ = 25 log(1/τ) *and* T = 2 log(1/τ), 0 < τ < 1.

*Proof.* (a) For n > p and λ ∈ S_k, k ≤ j−2, we have n−λ ≥ (n−p)+4^{j−1}. So |ĝ_k(n)| ≤ Σ_{S_k}|y_λ|C₀(n−λ)^{−2} ≤ 2A₁C₀(n−p+4^{j−1})^{−2}. Sum over n > p, respectively sum the squares.

(b) By (a), |(g_k⁺E_{k+1})^(μ)| ≤ ‖g_k⁺‖₂ ≤ CA₁8^{−j}. The function g_k⁻E_{k+1} is bounded and has spectrum ≤ p. By (F2) and (F3)(d) its transform at μ = p+s is at most (1/π)∫₀¹|u(−x)|x^{s−1}dx, where u belongs to g_k⁻, and |u(−x)| ≤ (P_x∗|g_k|)(½)+‖g_k⁺‖_∞. By Lemma 1(c), |g_k(t)| ≤ 40C₀A₁r log(e/r), r = ½−|t|. With d = 1−x and P_x(r) ≤ 2d/(d²+r²) for d ≤ ½, |r| ≤ ½,
 (P_x∗|g_k|)(½) ≤ CA₁∫₀^{1/2}d r log(e/r)/(d²+r²)dr ≤ CA₁d log²(e/d);
for d > ½ this holds trivially. As x^{s−1} ≤ e^{−(s−1)d}, ∫₀¹d log²(e/d)x^{s−1}dx ≤ C s^{−2}log²(es) ≤ Cj²16^{−j}, and ‖g_k⁺‖_∞/s ≤ CA₁16^{−j}. So the total is ≤ CA₁8^{−j}.

(c) f_k^RE_{k+1} is bounded by 3 and has spectrum ≤ max R_k ≤ p. By (F2) its transform at μ is ≤ 3/(πs) ≤ 2·4^{−j}.

(d) F_{≤l} = Σ_{k≤l}g_k⁺E_{k+1}+S_l⁻E_{l+1}, S_l⁻ = Σ_{k≤l}(f_k^R+g_k⁻)M_{ρ_{k+1}−ρ_{l+1}} = S_l−Σ_{k≤l}g_k⁺M_{ρ_{k+1}−ρ_{l+1}}. By (a) the first sum contributes at most CA₁j8^{−j}. S_l⁻ has spectrum ≤ p and |S_l⁻| ≤ 2B. As ρ_{l+1} ≥ Σ_{i≥l+1+q}ζ_i ≥ ζ_j, (F2) and (F3) give
 |(S_l⁻E_{l+1})^(μ)| ≤ (2B/π)∫₀¹exp(−(P_x∗ζ_j)(½))x^{s−1}dx.
Let d = 1−x. P_x(r) = (1−x²)/((1−x)²+4x sin²πr) ≥ d/(d²+4π²r²), so ∫_{|r|≤d}P_x(r)dr ≥ 2/(1+4π²) ≥ 1/25 for d ≤ ½. If d ≤ T4^{−j}, then (P_x∗ζ_j)(½) ≥ ℓ/25 = log(1/τ), and these x contribute at most τ/s to the integral. The x with d > T4^{−j} contribute at most (1−T4^{−j})^s/s ≤ e^{−sT4^{−j}}/s ≤ e^{−T/2}/s = τ/s. The total is ≤ (2B/π)(2τ/s) ≤ 3Bτ4^{−j}. ∎

**Corollary.** For μ ∈ Λ_j: |Σ_{k≤j−2}(f_kE_{k+1})^(μ)| ≤ (3Bτ+2q)4^{−j}+C₁A₁j8^{−j}. (Use (d) for the sum over k ≤ j−q−1, and (b), (c) for the at most q−1 other values of k. If j < k₀+2, the sum is empty.)

## 5. The fixed point

For y ∈ Y and μ ∈ S let Ψ(y)_μ = y_μ+w_μ−F̂_y(μ). By (3.2), (F3)(c), Ψ is continuous on Y. A fixed point of Ψ satisfies F̂_y(μ) = w_μ for all μ ∈ S.

**Lemma 3.** *The parameters can be chosen, depending only on C₀, such that Ψ(Y) ⊂ Y, and for all y ∈ Y, n ∈ R_j: |F̂_y(n)−w_n| ≤ ½4^{−j}.*

*Proof.* Let μ ∈ S_j. By Lemma 1(a), Σ_kĝ_k(μ) = y_μ, and ĝ_k(μ) = 0 for k ≠ j. So

(5.1) Ψ(y)_μ = w_μ−Σ_{k≤j−2}(f_kE_{k+1})^(μ)−Σ_{k≥j−1}(f_k^R)^(μ)−Σ_{k≥j−1}(f_k(E_{k+1}−1))^(μ).

We estimate the norms ‖·‖_{(j)} of the four terms; |S_j|^{1/2} ≤ 2·2^j.
 1. ≤ 2·2^{−j}.
 2. ≤ 2^{−j}(6Bτ+4q+2C₁A₁j2^{−j}), by the Corollary.
 3. For k = j−1, j, j+1: by (F1) at most (π/2)·2·(2+1+½)2^{−j} ≤ 11·2^{−j}. For k ≥ j+2 and n ∈ R_k: n−μ ≥ 3·4^{k−1}, |sin π(μ−n)/(π(μ−n))| ≤ 1/(3π4^{k−1}); so |(f_k^R)^(μ)| ≤ 3·4^k4^{−k}/(3π4^{k−1}) = 4^{1−k}/π, the sum over k ≥ j+2 is ≤ 4^{−j}, and its norm is ≤ 2·2^{−j}.
 4. |(f_k(E_{k+1}−1))^(μ)| ≤ ‖f_k‖₂‖E_{k+1}−1‖₂ ≤ Aε₁4^{−k}; the sum over k ≥ j−1 is ≤ 6Aε₁4^{−j}, its norm ≤ 12Aε₁2^{−j}.
Together

(5.2) ‖Ψ(y)‖_{(j)} ≤ 2^{−j}(15+4q+6Bτ+2C₁A₁j2^{−j}+12Aε₁).

Let n ∈ R_j. By Lemma 1(a), ĝ_k(n) = 0 for all k, so F̂_y(n)−w_n = Σ_k(f_k(E_{k+1}−1))^(n). The terms with k ≥ j−1 give at most 6Aε₁4^{−j}. If k ≤ j−2, then (f_k^R+g_k⁻)(E_{k+1}−1) has spectrum ≤ p < n (p, g_k^± as in Lemma 2 for μ = n), and |(g_k⁺(E_{k+1}−1))^(n)| ≤ 2‖g_k⁺‖₂. So

(5.3) |F̂_y(n)−w_n| ≤ 6Aε₁4^{−j}+C₂A₁j8^{−j}.

*Choice of the parameters.* Let A₁ = 32q with an integer q ≥ 2; then A = 3+4C₀A₁ ≤ 131C₀q. Let ε = η/A with η = 1/(C₃q), where C₃ = 48·√2·131·C₀; then √2ηA ≤ 1/48. B = 2/ε = 2A/η ≤ 262C₀C₃q². Let τ = 1/(262C₀C₃q); then Bτ ≤ q. Now ℓ = 25log(1/τ) and T = 2log(1/τ) are at most C log(2+q), so √2Aℓ√(2T)2^{−q} ≤ Cq(log(2+q))^{3/2}2^{−q} ≤ 1/48 if q is large. We fix such a q. Then Aε₁ ≤ 1/24. Finally let k₀ be so large that T4^{−k₀} ≤ ½ and, for all j ≥ k₀, 2(C₁+C₂)A₁j2^{−j} ≤ ¼ and the hypothesis Σ_{k≤l}‖g_k⁺‖_∞ ≤ CA₁j4^{−j} ≤ B of Lemma 2(d) holds. All parameters depend only on C₀. By (5.2), ‖Ψ(y)‖_{(j)} ≤ 2^{−j}(15+4q+6q+1+1) ≤ 32q2^{−j} = A₁2^{−j}, and by (5.3) |F̂_y(n)−w_n| ≤ (¼+¼)4^{−j}. ∎

By Brouwer's theorem Ψ has a fixed point y ∈ Y (if S = ∅ nothing is needed). So we have proved:

**Proposition 4.** *There are B and k₀, depending only on K₁, K₂, K₃, such that for all w with |w_λ| ≤ 4^{−k} on Λ_k there is F with ‖F‖_∞ ≤ B, F̂(λ) = w_λ for λ ∈ S, and |F̂(λ)−w_λ| ≤ ½4^{−k} for λ ∈ R_k.*

## 6. Proof of R9

Let f(t) = Σ_ja_je(λ_jt), and for λ_j ∈ Λ_k let w_{λ_j} = 4^{−k}a_j/|a_j| (0 if a_j = 0). Take F from Proposition 4. Then ∫fF̄ = Σ_ja_j·conj(F̂(λ_j)), so
 B‖f‖₁ ≥ Re∫fF̄ ≥ Σ_k Σ_{λ_j∈Λ_k}|a_j|(4^{−k}−½4^{−k}).
For λ_j ∈ Λ_k, 4^k ≤ j+4^{k₀}−1 ≤ 4^{k₀}j. Hence ‖f‖₁ ≥ (2B)^{−1}4^{−k₀}Σ_j|a_j|/j. **R9 is valid.** ∎

## 7. R8 from R9

Let θ = 0, let every K₀+1 consecutive λ_j contain an integer, and K₀ ≥ 1 (for K₀ = 0, S = ∅ and R9 applies). A *run* is a maximal set of consecutive elements of Λ that lie in S; it has at most K₀ elements. On each run let m(λ) = ⌊λ⌋ for all its elements, or m(λ) = ⌈λ⌉ for all of them.

*m is strictly increasing and avoids R.* If λ < λ′ are neighbours in a run, then λ′ ≥ λ+1, so ⌊λ′⌋ ≥ ⌊λ⌋+1 and ⌈λ′⌉ ≥ ⌈λ⌉+1. If n ∈ R and λ ∈ S, then |λ−n| > 1; so m(λ) < n if λ < n, and m(λ) > n if λ > n. Two different runs are separated by an element of R.

*K₂.* |m(λ)−λ| < 1. Go through the runs from left to right and choose ⌊·⌋ if the sum of m(μ)−μ over all previous runs is ≥ 0, and ⌈·⌉ otherwise. Within a run all terms have the same sign, opposite to that sum, and their total is < K₀ in modulus. So all partial sums are ≤ K₀ in modulus.

*σ.* Let λ be in a run with the choice ⌊·⌋ (the other case is symmetric), and let λ = ν₀ < ν₁ < … < ν_u be the elements of the run from λ on; u ≤ K₀−1. Let i be the least index such that i = u or ⌊ν_{i+1}⌋ ≠ ⌊ν_i⌋+1. Then ⌊ν_i⌋ = ⌊λ⌋+i, and σ = ⌊ν_i⌋+1 = ⌈ν_i⌉ satisfies 0 < σ−λ < i+1 ≤ K₀. If i < u, then ⌊ν_i⌋ < σ < ⌊ν_{i+1}⌋ are values between two consecutive values of m, so σ ∉ m(S), and σ lies between two neighbours of Λ, so σ ∉ R. If i = u and Λ has a next element n, it is in R and n > ν_u+1, so σ < n; the later values of m are > n; so σ ∉ m(S)∪R. If ν_u is the last element of Λ, this is clear.

So the hypotheses of R9 hold with K₁ = 1, K₂ = K₃ = max(1,K₀), whatever θ, N, the runs in θ+ℤ and the positions of the other elements are. **R8 is valid.** ∎

## 8. Tests

*Special cases.* S = ∅: the construction is that of McGehee, Pigno and Smith (with the additional bumps ζ_j, which do no harm). Λ = S is allowed in R9; then f_k^R = 0. For K₀ = 0, R8 is the theorem of McGehee, Pigno and Smith. The statements are not trivially true: for one exceptional frequency a perturbation of rank one suffices, but its constant gets worse with the number of the exceptions.

*Attempts to refute R8* (`code_blind_A4/refute_R8.py`, `refute_R8_extremal.py`, outputs in the `.txt` files). The quotient ∫|f|/Σ|a_j|/j was minimised over the coefficients (for fixed signs of the a_j this is a convex problem; the signs are updated; several starts, among them the least eigenvectors of the Gram matrix on the length 1).
- One exceptional frequency between two runs of length L ≤ 80: 0.456–0.466 for L = 80, against 0.456 for 160 consecutive integers.
- Periodic exceptions after runs of length 1, 2, 4, 8, groups of up to three exceptions, random sets with up to three neighbouring exceptions, N ≤ 179: the quotients are between 0.33 and 0.63. The smallest value 0.330 (N = 95) belongs to Λ = {0, 1.5, 3, 4.5, …}. In all families they decrease slowly with N, like those of the integers.
- Exceptions pushed to the right on one side and to the left on the other side (the pattern of j+sgn(j)/4, for which the lower bound in L² is lost on the length 1): the least eigenvalue of the Gram matrix stays ≥ 0.6, and the quotients are of the size of those for integers.
So there is no sign of a counterexample.

*Tests of the proof* (`check_proof.py`, `check_proof.txt`).
- Lemma 1 for random sets with K₀ = 1, 2, 4 and the choice of m in Section 7: Φ_λ vanishes on the rest of Λ (≤ 10^{−7}); sup|Φ_λ(x)|(1+|x−λ|)² ≤ 4.1, 9.0, 21.6; |φ_λ(½−s)|/(s log(e/s)) ≤ 5.2.
- (F2) for a function M_ρ: both sides agree up to the truncation of the series (10^{−5}).
- The whole construction for four random sets with 250 frequencies, 28–64 of them exceptional, with small blocks and parameters far from those of Section 5: the iteration y → Ψ(y) converges; F̂ has the prescribed values on S up to 10^{−15} and relative errors ≤ 0.45 on R; ‖F‖_∞ ≤ 2.7; the numbers 2^k‖y‖_{(k)} are ≤ 1.04.

## 9. Literature

Searched 22 December 2026, 04:02–04:06 PT, after the first version with all proofs was saved: three web searches; two queries of the arXiv listing gave no answer. No result came from a copy of this repository.
- *Integers:* O. C. McGehee, L. Pigno, B. Smith, Ann. of Math. 113 (1981). *Real 1-separated frequencies, interval of length T > 1:* F. Nazarov, *On a proof of the Littlewood conjecture by McGehee, Pigno and Smith*, Algebra i Analiz 7 (1995), no. 2, 106–120 (as quoted in the next papers).
- *Length exactly 1:* open in general. P. Jaming, K. Kellay, C. Saba, *The Littlewood problem and non-harmonic Fourier series*, Math. Ann. 389 (2024), 1939–1961, arXiv:2303.10919, Section 1: "the question of the validity of this result when T = 1 is open"; P. Jaming, C. Saba, arXiv:2311.17714, Question 2, the same. arXiv:2409.07093 (gaps that tend to infinity: every T > 0, the constant depends on the sequence) does not contain R8 or R9.
- arXiv:2610.31956 (October 2026) studies the frequencies n±δ on the length 1 in L² only.
R8 and R9 were not found: **new as far as I can tell**. The local functions of Lemma 1 are canonical products as in the theory of sine-type functions (Levin, Golovin); the device with the bumps ζ_j near t = ±½ was not found in the papers above, but I did not read them completely.
