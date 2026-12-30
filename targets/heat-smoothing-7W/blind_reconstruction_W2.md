Curated by Paata Ivanisvili

# Blind reconstruction, N213, statements W2: Gauss space, constant 2/p

| statement | verdict | level |
|---|---|---|
| 1 (tau -> log N*_tau(f) is convex) | PROVED, using Statement 1 of [W] (torus) | 1 |
| 2 (two-sided bound for N*, decay e^{-d tau}) | PROVED | 1 |
| 3 (decay e^{-2dt/p} on tail spaces, all n) | PROVED, using Statements 1 and 2 | 1 |
| 4 (2/p is optimal, n = 1) | PROVED | 1 |

Input: only blind_inputs/n213_W2_blind_statements.md (md5 385e1d1b072c260d060df781639a7b2b) and my own report n213_W_blind_reconstruction_2.md (md5 84383f0f0e665e4aeaeddb1c25c3edec), called [W] below. Started: 30 December 2026, 08:10 Pacific.

## 0. Plan

- Statement 1: central limit theorem. If y is uniform on the circle and eta ~ N(0,sigma), then sqrt2 cos(y+i eta) has real and imaginary parts with variances (e^{2 sigma}+1)/2 and (e^{2 sigma}-1)/2, exactly A and B for tau = sigma. So N*_tau(f) is the limit (Section 3) of the torus quantities N*_sigma(F_L) of [W] on the torus of dimension nL, which are log-convex by [W, Statement 1].
- Statement 2: sub-mean value property; contraction by differentiation in tau; orthogonality of the Hermite polynomials in L^2(w_tau).
- Statement 3: convexity between tau = 0 and infinity. Statement 4: f = (d-th derivative of a Gauss density)/gamma, d -> infinity.

## 1. Preliminaries

E = e^{2τ}, A = (E+1)/2, B = (E−1)/2, so A−B = 1, A+B = E, 4AB = E²−1; θ = E/(E²−1). ζ = y+iη, ∂_j = (∂_{y_j}−i∂_{η_j})/2, ∂̄_j = (∂_{y_j}+i∂_{η_j})/2. 1 < r < 2, p = r/(r−1) > 2. w_τ = c_τe^{−Q}, Q = |y|²/(2A)+|η|²/(2B). 𝓗_τ = {K entire : N_τ(K) < ∞}.
∂̄_jQ = ½(y_j/A+iη_j/B) = ¼[(1/A+1/B)ζ_j+(1/A−1/B)ζ̄_j] = θζ_j−(θ/E)ζ̄_j. Hence
(1.1) ∂̄_jw_τ = −(θζ_j−(θ/E)ζ̄_j)w_τ, and with ∂_jQ = \overline{∂̄_jQ} and θ(E−1/E) = 1: **(∂_j+E∂̄_j)w_τ = −ζ_jw_τ**.
(1.2) ∂_τw_τ = (E/2)Δ_{ℝ^{2n}}w_τ, because dA/dτ = dB/dτ = E.

**1.1.** ‖K‖_{L^r(γ)} ≤ N_τ(K) for K entire. Proof: as A = 1+B, w_τ is the law of X+√B Z, X ~ γ on ℝⁿ, Z = Y′+iY″ independent of X, (Y′,Y″) standard Gaussian. Z and e^{iφ}Z have the same law, so E|K(x+√BZ)|^r is the mean over Z of the circular means of |K(x+√Be^{iφ}Z)|^r, which are ≥ |K(x)|^r (subharmonicity in one complex variable). Integrate in x. ∎
In particular ∫fK dγ converges absolutely for K ∈ 𝓗_τ and a polynomial f, and |∫fK dγ| ≤ ‖f‖_{L^p(γ)}N_τ(K).

**1.2. Polynomials are dense in 𝓗_τ** (for the norm N_τ).
Proof. Let K ∈ 𝓗_τ and g ∈ L^p(w_τ) with ∫Pḡw_τ = 0 for all polynomials P(ζ). By Hahn–Banach it is enough to show ∫Kḡw_τ = 0.
(a) For ρ ∈ ℂ∖{0}: ∫|K(ρζ)|^rw_τ(ζ)dζ = ∫|K(u)|^r|ρ|^{−2n}w_τ(u/ρ)du. If Q(u/ρ) ≥ Q(u) for all u, this is ≤ |ρ|^{−2n}N_τ(K)^r. This condition holds for |ρ|² ≤ B/A, since Q(u/ρ) ≥ |u|²/(2A|ρ|²) ≥ |u|²/(2B) ≥ Q(u), and in a neighbourhood of every ρ₀ ∈ (0,1), since Q(u/ρ₀) = ρ₀^{−2}Q(u) > Q(u) on the unit sphere (compactness, homogeneity). So it holds on a connected open set Ω that contains (0,1) and the punctured disc 0 < |ρ| < ρ₁ = (B/A)^{1/2}.
(b) Let D(ρ) = ∫K(ρζ)ḡ(ζ)w_τ(ζ)dζ, ρ ∈ Ω. By Hölder and (a), ∫|K(ρζ)||g|w_τ is bounded for ρ in compact subsets of Ω. So by Fubini Cauchy's formula for ρ ↦ K(ρζ) on small circles passes to D, and D is holomorphic in Ω. For |ρ| < ρ₁ write K(ρζ) = Σ_kρ^kK_k(ζ), K_k homogeneous of degree k. As K_k(ζ)ρ₂^k = (1/2π)∫K(ρ₂e^{iφ}ζ)e^{−ikφ}dφ, (a) and Minkowski give N_τ(K_k) ≤ ρ₂^{−k−2n/r}N_τ(K) for ρ₂ < ρ₁. So the series converges in L^r(w_τ) for |ρ| < ρ₂ and D = 0 there; hence D = 0 on Ω.
(c) For real ρ ↑ 1: K(ρ·) → K pointwise, and by the formula in (a) with |ρ|^{−2n}w_τ(u/ρ) ≤ 4ⁿw_τ(u) (ρ ≥ ½) and dominated convergence N_τ(K(ρ·)) → N_τ(K). So K(ρ·) → K in L^r(w_τ) and ∫Kḡw_τ = lim D(ρ) = 0. ∎

**1.3.** For K ∈ 𝓗_τ and every α: **∫KH_αdγ = e^{−2|α|τ}∫K\overline{H_α}w_τ.**
Proof. Both sides are continuous in K for N_τ (1.1, Hölder), so by 1.2 we may take K = H_β, and by the product structure n = 1. For real s,t: ∫e^{sζ−s²/2}e^{tζ̄−t²/2}w_τ = exp(−(s²+t²)/2+(s+t)²A/2−(s−t)²B/2) = e^{stE}. So ∫H_k\overline{H_l}w_τ = δ_{kl}k!E^k, and ∫H_kH_ldγ = δ_{kl}k!. ∎

## 2. Statement 2

**2.1. Upper bound.** By 1.1, |∫fK dγ| ≤ ‖f‖_{L^p(γ)} if N_τ(K) ≤ 1. So N*_τ(f) ≤ ‖f‖_{L^p(γ)}.

**2.2. Decay.** Let f = Σ_{|α|≥d}c_αH_α and N_τ(K) ≤ 1. By 1.3 and Hölder |∫fK dγ| ≤ Σ|c_α|e^{−2|α|τ}‖H_α‖_{L^p(w_τ)}. Under w_τ, ζ_j = √A Y_j+i√B Y_j′ with standard Gaussian Y_j, Y_j′, and A, B ≤ e^{2τ}; so |H_α(ζ)| ≤ C_αΠ_j(1+|ζ_j|)^{α_j} ≤ C_αe^{|α|τ}Π_j(1+|Y_j|+|Y_j′|)^{α_j} and ‖H_α‖_{L^p(w_τ)} ≤ C_{α,p}e^{|α|τ}. Hence N*_τ(f) ≤ Σ|c_α|C_{α,p}e^{−|α|τ} ≤ C_fe^{−dτ} for all τ > 0.

**2.3. Contraction.** Let G = Σg_αH_α be a polynomial and H_τ(ζ) = Σg_αe^{−(p/2)τ|α|}H_α(ζ), i.e. H_τ = e^{−(p/2)τN}G extended to ℂⁿ. Then **N_τ(H_τ) ≤ ‖G‖_{L^r(γ)}** for all τ > 0.
Proof. For ε > 0 let S = (|H|²+ε)^{r/2}, H = H_τ, and a(τ) = ∫S w_τ. All functions are polynomially bounded together with their derivatives and w_τ is a Gauss density, locally uniformly in τ > 0; so one may differentiate under the integral and integrate by parts. With a(τ) = E S(√A Y+i√B Y′) and dominated convergence, a(τ) → a(0) := ∫(|G|²+ε)^{r/2}dγ for τ → 0.
Since NH_α = Σ_j(ζ_j∂_j−∂_j²)H_α, ∂_τH = (p/2)Σ_j(∂_j²H−ζ_j∂_jH). With u = (|H|²+ε)^{r/2−1} and (1.2)
a′ = ∫[(rp/2)u Re(H̄Σ_j(∂_j²H−ζ_j∂_jH)) + 2EΣ_j∂_j∂̄_jS]w_τ.
0 = ∫(∂_j+E∂̄_j)[uH̄∂_jH w_τ] and (1.1) (H is holomorphic) give
∫uH̄(∂_j²H−ζ_j∂_jH)w_τ = −∫∂_jH(∂_j+E∂̄_j)(uH̄)w_τ.
Here ∂_j(uH̄) = −(1−r/2)(|H|²+ε)^{r/2−2}H̄²∂_jH, ∂̄_j(uH̄) = (|H|²+ε)^{r/2−2}((r/2)|H|²+ε)\overline{∂_jH}, and ∂_j∂̄_jS = (r/2)(|H|²+ε)^{r/2−2}((r/2)|H|²+ε)|∂_jH|². So
a′ = r∫(|H|²+ε)^{r/2−2}Σ_j{(p/2)(1−r/2)Re(H̄²(∂_jH)²) − (p/2−1)E((r/2)|H|²+ε)|∂_jH|²}w_τ.
As Re(H̄²(∂_jH)²) ≤ |H|²|∂_jH|² and (p/2)(1−r/2) − (p/2−1)(r/2) = (p+r−pr)/2 = 0, the bracket is ≤ −(p/2−1)[(r/2)(E−1)|H|²+Eε]|∂_jH|² ≤ 0. So a(τ) ≤ a(0). Let ε → 0. ∎

**2.4. Lower bound.** For a polynomial G with ‖G‖_{L^r(γ)} ≤ 1: ∫fH_τdγ = ∫(e^{−(p/2)τN}f)G dγ (N is symmetric on polynomials for the bilinear pairing) and N_τ(H_τ) ≤ 1 by 2.3, so |∫(e^{−(p/2)τN}f)G dγ| ≤ N*_τ(f). Polynomials are dense in L^r(γ), so **‖e^{−(p/2)τN}f‖_{L^p(γ)} ≤ N*_τ(f)**. Statement 2 is proved. ∎

## 3. Statement 1

Let f = Σc_αH_α ≠ 0 be a finite sum on ℝⁿ. Used from [W]: Statement 1 (torus), 1.4 (polynomials suffice in N* on the torus), and the construction of Section 6, which is repeated in 3.1. The torus quantities N_σ, N*_σ of [W] are taken on 𝕋^{nL}; the letters A, B, E, θ, w_σ, 𝓗_σ are those of Section 1 with τ = σ.

**3.1. Functions on the torus.** Coordinates y_{jl} (j ≤ n, l ≤ L) on 𝕋^{nL}, z_{jl} = y_{jl}+iη_{jl}, ξ_{jl} = √2cos z_{jl}. Define P_k^{(j)}(z) by Π_{l≤L}(1+sξ_{jl}/√L) = Σ_kP_k^{(j)}(z)s^k/k!, and F_L = Σc_αΠ_jP^{(j)}_{α_j}. Put X_j = L^{−1/2}Σ_lξ_{jl}, R_{j,i} = L^{−i/2}Σ_lξ_{jl}^i. As formal power series Π_l(1+sξ_{jl}/√L) = exp(sX_j−s²R_{j,2}/2+s³R_{j,3}/3−…), so
P_k^{(j)} = Q_k(X_j,R_{j,2},…,R_{j,k}) with polynomials Q_k independent of L, and Q_k(x,1,0,…,0) = H_k(x). Moreover P_k^{(j)} is a linear combination of products of k different ξ_{jl}. So Π_jP^{(j)}_{α_j} is real and even on 𝕋^{nL} and has only frequencies m with |m|² = |α|.

Fix σ > 0. Let 𝔼 be the expectation for the probability measure dy⊗γ_σ(η)dη on 𝕋^{nL}×ℝ^{nL} (so N_σ(K)^r = 𝔼|K(z)|^r), and ζ_L := (X_1(z),…,X_n(z)) ∈ ℂⁿ.
(3.1) 𝔼ψ(ζ_L) → ∫ψw_σ for every continuous ψ on ℂⁿ of polynomial growth.
(3.2) Π_jP^{(j)}_{α_j}(z) − H_α(ζ_L) → 0 in L^s for every s < ∞.
Proof. The ξ_{jl}(z) are independent, identically distributed, with finite moments of all orders (|cos z| ≤ e^{|η|}). Re ξ = √2cos y cosh η, Im ξ = −√2sin y sinh η have mean 0, covariance 0 and variances 𝔼cosh²η = (e^{2σ}+1)/2 = **A**, 𝔼sinh²η = (e^{2σ}−1)/2 = **B**. Also 𝔼ξ² = 𝔼(1+cos 2z) = 1. The central limit theorem gives ζ_L → w_σ in law.
Moment bound: if V_l are independent copies of a centred variable with all moments, then sup_L𝔼|L^{−1/2}Σ_{l≤L}V_l|^{2m} < ∞ (expand; only the O(L^m) products in which every index occurs at least twice have non-zero mean). With V = ξ this gives uniform integrability and (3.1). With V = ξ²−1: R_{j,2}−1 = O(L^{−1/2}) in every L^s; for i ≥ 3 ‖R_{j,i}‖_s ≤ L^{1−i/2}‖ξ^i‖_s → 0. Every term of Q_k(X,R_2,…,R_k)−Q_k(X,1,0,…,0) contains a factor R_2−1 or R_i, i ≥ 3; Hölder gives (3.2). ∎
The same proof with η = 0 (variances 1 and 0) gives (3.1), (3.2) for the measure dy on 𝕋^{nL} with γ in place of w_σ. In particular ∫F_L(y)K(X(y))dy → ∫fK dγ for every polynomial K, and ‖F_L‖_{L²} → ‖f‖_{L²(γ)} > 0.

**3.2. Proposition.** N*_σ(F_L) → N*_σ(f) for L → ∞ and every σ > 0 (left: torus 𝕋^{nL}, right: Gauss space with τ = σ).

**3.3. Proof of liminf ≥.** Let K ≠ 0 be a polynomial on ℂⁿ. K(ζ_L(z)) is a trigonometric polynomial in z, N_σ(K∘ζ_L)^r = 𝔼|K(ζ_L)|^r → N_σ(K)^r by (3.1), and ∫F_LK(X(y))dy → ∫fK dγ. So liminf_LN*_σ(F_L) ≥ |∫fK dγ|/N_σ(K). By 1.2 and the continuity of K ↦ ∫fK dγ on 𝓗_σ (1.1) the supremum over polynomials K is N*_σ(f). ∎

**3.4. Proof of limsup ≤.** By [W, 1.4] choose trigonometric polynomials K_L(z) on ℂ^{nL} with N_σ(K_L) ≤ 1 and |∫F_LK_Ldy| ≥ N*_σ(F_L)−1/L. Pass to a subsequence along which |∫F_LK_Ldy| → limsup N*_σ(F_L). For continuous ψ on ℂⁿ of polynomial growth put ℓ_L(ψ) = 𝔼[K_L(z)ψ(ζ_L)]; by Hölder |ℓ_L(ψ)| ≤ ‖ψ(ζ_L)‖_{L^p}.

(i) *Lifting the pairing.* 𝔼[e^{im·z}\overline{e^{im′·z}}] = δ_{mm′}e^{2σ|m|²}. Since Π_jP^{(j)}_{α_j} is real and even with frequencies |m|² = |α|, this gives ∫F_LK_Ldy = 𝔼[K_L(z)\overline{G_L(z)}] with G_L = Σc̄_αe^{−2σ|α|}Π_jP^{(j)}_{α_j}(z). Let G = Σc̄_αe^{−2σ|α|}H_α. By (3.2) ‖G_L(z)−G(ζ_L)‖_{L^p} → 0, so ∫F_LK_Ldy = ℓ_L(Ḡ)+o(1).

(ii) *Weak limit.* |ℓ_L(ψ)| ≤ sup|ψ| and C_0(ℂⁿ) is separable, so for a further subsequence ℓ_L(ψ) → ℓ(ψ) for all ψ ∈ C_0(ℂⁿ). By (3.1) |ℓ(ψ)| ≤ ‖ψ‖_{L^p(w_σ)} for ψ ∈ C_c(ℂⁿ). So ℓ(ψ) = ∫kψw_σ with ‖k‖_{L^r(w_σ)} ≤ 1. If ψ is continuous of polynomial growth and 0 ≤ χ_R ≤ 1 is a continuous cut-off (1 on |ζ| ≤ R, compact support), then |ℓ_L((1−χ_R)ψ)| ≤ R^{−1}‖|ζ_L|ψ(ζ_L)‖_{L^p} ≤ C_ψ/R uniformly in L, by (3.1); the same bound holds for ∫k(1−χ_R)ψw_σ. So ℓ_L(ψ) → ∫kψw_σ for all such ψ.

(iii) *k is holomorphic.* For z = y+iη ∈ ℂ put
h(z) = −2√2σθ∫_{−1}^1e^{−σ(1−u)²/2}sin(y+iuη)du.
It is smooth, 2π-periodic in y, |h|+|∇h| ≤ C(1+|η|)e^{|η|}. As ∂̄sin(y+iuη) = ½(1−u)cos(y+iuη), ∂̄γ_σ = −(iη/2σ)γ_σ (one variable), and (d/du)cos(y+iuη) = −iη sin(y+iuη),
γ_σ^{−1}∂̄(hγ_σ) = −2√2σθ·(1/2σ)∫_{−1}^1(d/du)[e^{−σ(1−u)²/2}cos(y+iuη)]du = −√2(θcos z−(θ/E)\overline{cos z}).
Let ψ ∈ C_c^∞(ℂⁿ), j ≤ n. K_L is holomorphic and periodic, all functions below are O(e^{C|η|}) times the Gauss density Γ(η) of γ_σ on ℝ^{nL}, and ∂̄_{jl}[ψ(ζ_L)] = −√2L^{−1/2}\overline{sin z_{jl}}(∂̄_jψ)(ζ_L). So
0 = Σ_l∫∫K_L∂̄_{jl}[L^{−1/2}ψ(ζ_L)h(z_{jl})Γ]dydη = 𝔼[K_L{(∂̄_jψ)(ζ_L)S_L−ψ(ζ_L)(θζ_{L,j}−(θ/E)\overline{ζ_{L,j}})}], S_L = −L^{−1}Σ_l√2\overline{sin z_{jl}}h(z_{jl}).
S_L is a mean of independent identically distributed variables with all moments, and with ξ = √2cos z
𝔼S_L = ∫∫h∂̄(ξ̄)γ_σ = −∫∫ξ̄∂̄(hγ_σ) = θ𝔼|ξ|²−(θ/E)\overline{𝔼ξ²} = θ(A+B)−θ/E = θ(E−1/E) = 1.
So ‖S_L−1‖_{L^p} → 0 (moment bound in 3.1). Let L → ∞ and use (ii) and (1.1):
0 = ∫k[∂̄_jψ−(θζ_j−(θ/E)ζ̄_j)ψ]w_σdζ = ∫k∂̄_j(ψw_σ)dζ for all ψ ∈ C_c^∞(ℂⁿ), j ≤ n.
As w_σ is smooth and positive, ∂̄_jk = 0 in the sense of distributions, so k is (after a change on a null set) entire, and N_σ(k) ≤ 1.

(iv) *End.* By (i), (ii) and 1.3, ∫F_LK_Ldy → ∫kḠw_σ = Σc_αe^{−2σ|α|}∫k\overline{H_α}w_σ = Σc_α∫kH_αdγ = ∫fk dγ. So limsup N*_σ(F_L) ≤ |∫fk dγ| ≤ N*_σ(f). ∎ (3.2)

**3.5. Statement 1.** For L ≥ L₀ (independent of σ) F_L ≠ 0, and σ ↦ log N*_σ(F_L) is convex on (0,∞) by [W, Statement 1] on 𝕋^{nL}. By 3.2 it converges for every σ > 0 to log N*_σ(f), which is finite by 2.1 and 2.4. A pointwise limit of convex functions is convex. **Statement 1 is proved.** ∎

## 4. Statement 3

p = 2: Parseval, ‖e^{−tN}f‖₂² = Σ_{|α|≥d}e^{−2t|α|}α!|c_α|² ≤ e^{−2dt}‖f‖₂². Let p > 2, r = p/(p−1), ‖f‖_{L^p(γ)} = 1, v(τ) = log N*_τ(f). By Statements 1 and 2, v is convex on (0,∞), v ≤ 0 and v(τ) ≤ log C_f−dτ. For 0 < s < τ < T
(v(τ)−v(s))/(τ−s) ≤ (v(T)−v(τ))/(T−τ) ≤ (log C_f−dT−v(τ))/(T−τ) → −d (T → ∞).
So v(τ) ≤ v(s)−d(τ−s) ≤ −d(τ−s), and s → 0 gives N*_τ(f) ≤ e^{−dτ} for all τ > 0. By 2.4 ‖e^{−(p/2)τN}f‖_{L^p(γ)} ≤ e^{−dτ}. With t = (p/2)τ this is **‖e^{−tN}f‖_{L^p(γ)} ≤ e^{−2dt/p}‖f‖_{L^p(γ)}**, in every dimension n. ∎

## 5. Statement 4

n = 1, p > 2, r = p/(p−1) ∈ (1,2), γ(x) = (2π)^{−1/2}e^{−x²/2}. Let λ be as in the statement. M_tf(x) = ∫f(e^{−t}x+(1−e^{−2t})^{1/2}u)dγ(u) is a contraction of L^p(γ), equal to e^{−tN} on polynomials.

**5.1. Extension to L^p.** If f ∈ L^p(γ) and ∫fH_kdγ = 0 for k < d, then ‖M_tf‖_p ≤ e^{−λdt}‖f‖_p. Proof: choose polynomials P_i → f in L^p(γ). ΠP = Σ_{k<d}(1/k!)(∫PH_kdγ)H_k is continuous on L^p(γ) and Πf = 0. So f_i = P_i−ΠP_i → f, and f_i is a finite sum with degrees ≥ d. ∎

**5.2. The family.** For 0 < a < r let g_a(x) = (2πa)^{−1/2}e^{−x²/2a} and f_{a,d} = g_a^{(d)}/γ, i.e. f_{a,d}(x) = (−1)^da^{−(d+1)/2}H_d(x/√a)e^{(1−1/a)x²/2}. It is in L^p(γ) because p(1−1/a) < 1 ⇔ a < r. ∫f_{a,d}H_kdγ = (−1)^d∫g_aH_k^{(d)}dx = 0 for k < d. And
(5.1) M_tf_{a,d} = e^{−dt}f_{a_t,d}, a_t = 1−(1−a)e^{−2t}.
Proof: for ψ ∈ C_c^∞(ℝ), as M_t is symmetric and (M_tψ)′ = e^{−t}M_tψ′, ∫(M_tf_{a,d})ψdγ = ∫g_a^{(d)}M_tψdx = (−1)^de^{−dt}∫g_aM_t(ψ^{(d)})dx = (−1)^de^{−dt}∫g_{a_t}ψ^{(d)}dx = e^{−dt}∫f_{a_t,d}ψdγ. ∎

**5.3. Lower bound.** For 0 < a < r: ‖f_{a,d}‖_p ≥ (d/(e(r−a)))^{d/2}. Proof: for s > 0, ∫f_{a,d}e^{sx}dγ = ∫g_a^{(d)}e^{sx}dx = (−s)^de^{as²/2} and ‖e^{sx}‖_{L^r(γ)} = e^{rs²/2}. So ‖f_{a,d}‖_p ≥ s^de^{−(r−a)s²/2}; take s² = d/(r−a). ∎

**5.4. Upper bound.** For r/2 < a < r: limsup_{d→∞}(e/d)^{1/2}‖f_{a,d}‖_p^{1/d} ≤ (r−a)^{−1/2}.
Proof. Put x = √a u, κ = 1−a/r ∈ (0,½): ‖f_{a,d}‖_p^p = (2π)^{−1/2}a^{1/2−p(d+1)/2}∫|H_d(u)|^pe^{−pκu²/2}du. Let 0 < κ′ < κ. By Cauchy's formula for e^{su−s²/2} = ΣH_d(u)s^d/d! on |s| = ρ, with c = cos(arg s),
|H_d(u)|e^{−κ′u²/2} ≤ d!ρ^{−d}max_c exp(ρuc−κ′u²/2−ρ²c²+ρ²/2) ≤ d!ρ^{−d}max_c exp(ρ²c²(1/(2κ′)−1)+ρ²/2) = d!ρ^{−d}e^{ρ²(1−κ′)/(2κ′)},
since κ′ < ½. With ρ² = dκ′/(1−κ′) this is d!(e(1−κ′)/(dκ′))^{d/2}. The remaining factor e^{−p(κ−κ′)u²/2} is integrable. So ‖f_{a,d}‖_p ≤ C(a,κ′,p)a^{−d/2}d!(e(1−κ′)/(dκ′))^{d/2}; as (d!)^{1/d} ~ d/e, the limsup is ≤ ((1−κ′)/(aκ′))^{1/2}. For κ′ ↑ κ this tends to ((1−κ)/(aκ))^{1/2} = (r−a)^{−1/2}. ∎

**5.5. End.** Let r/2 < a < 1, t ≥ 0; then a ≤ a_t < 1. By 5.1 and (5.1), e^{−dt}‖f_{a_t,d}‖_p ≤ e^{−λdt}‖f_{a,d}‖_p for all d ≥ 1. Take d-th roots, multiply by (e/d)^{1/2}, let d → ∞ and use 5.3 for a_t and 5.4 for a: e^{−t}(r−a_t)^{−1/2} ≤ e^{−λt}(r−a)^{−1/2}, i.e. e^{2(λ−1)t}(r−a) ≤ r−1+(1−a)e^{−2t}. Let a ↓ r/2:
φ(t) := r−1+(1−r/2)e^{−2t}−(r/2)e^{2(λ−1)t} ≥ 0 for t ≥ 0, and φ(0) = 0.
So φ′(0) = −(2−r)−r(λ−1) ≥ 0, i.e. λ ≤ (2r−2)/r = 2/p. **Statement 4 is proved.** ∎

## 6. Remarks

**What is proved.** Statements 1–4 as given, constants as given; no gap known to me.
**What is used from [W].** (1) Statement 1 of [W] (σ ↦ log N*_σ(F) is convex on the torus), for the tori 𝕋^{nL}, L → ∞: Statement 1 here, and so Statement 3, depends on it. (2) [W, 1.4]: on the torus trigonometric polynomials K suffice in N*. (3) The construction of F_L from [W, Section 6], repeated in 3.1. Statements 2 and 4 use nothing from [W].
**Standard facts used without proof.** Hölder, Minkowski, Jensen, Hahn–Banach, Riesz representation, central limit theorem, density of polynomials in L^s(γ), 1 ≤ s < ∞, and: a distribution with ∂̄k = 0 is holomorphic. No paper was used.
**Interchange of limits.** L → ∞ at fixed σ: 3.1 (uniform moments), 3.4(ii) (cut-off uniform in L), 3.4(iii) (S_L → 1 in L^p). Convexity needs only pointwise convergence in σ. ρ → 1: 1.2(c). τ → 0: 2.3 and Section 4. d → ∞ at fixed a, t, κ′; then κ′ → κ, then a → r/2: 5.4, 5.5.
**A second route to Statement 1 (not needed; limits not worked out).** With φ = −log w_τ, ′ = ∂_τ, the scheme of [W, Sections 3, 4] works formally with the field B_j = K(ζ_j−∂_jφ)−(r/2)∂_jK = E K∂̄_jφ−(r/2)∂_jK (on the torus the term ζ_jK is absent). It solves the dual equation for F = −½Kφ′ and q_0(B,B) = ¼∫|K|^rφ″w_τ. The change is caused by (1.1): (∂_j+E∂̄_j)w_τ = −ζ_jw_τ instead of (∂_j+∂̄_j)g = 0.
**Numerical checks (n = 1, not part of the proof).** log N*_τ(f): positive second differences in 3 examples, stable from degree 10 to 14 of K. Second route: min ‖(r/2)K₁−½Kφ′‖² ≤ ¼∫|K|^rφ″w_τ for 8 random K, equality for q_0(B,B) up to 5·10^{−5} relative. Statement 3: the smallest value of p·rate/(2d) found by local minimisation was 1.41, 1.35, 1.28 (p = 3, d = 1, 3, 6) and 1.72, 1.52 (p = 4, d = 1, 3). Statement 4: (e/d)^{1/2}‖f_{a,d}‖_p^{1/d} at d = 800 is within 0.1% of (r−a)^{−1/2} in 4 cases.
Finished: 30 December 2026, 08:19 Pacific.
