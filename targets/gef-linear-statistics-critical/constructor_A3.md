Curated by Paata Ivanisvili

# N078, t ≍ r: two exact inequalities, all bounded h, the Gaussian part of the pressure, and one formula for all t

Second addition to `constructor_A.md` (md5 91471e32b6acddfadcff3301fc7eecf7, unchanged) and `constructor_A2.md`. Constructor A, 22 December 2026 (Pacific time). Notation and the numbers of lemmas, formulas and sections continue those files; "Section n" without a file name means a section of `constructor_A.md`.

**Status: PROVED (awaiting audit).** Lemmas 18, 20, 21, Proposition 19, Theorems 6, 7, Corollaries 8, 9. Corollary 9 uses the project's verified results for the ranges t ≪ r and t ≫ r.

*What this adds.*
1. Two exact inequalities (Lemma 18): the exponential moments of −∫wŪ have increasing differences in w ≥ 0, and the positive and the negative part of a linear statistic are negatively correlated in the exponential sense. They give a **second, much shorter proof of the upper bound in Theorem 2**: Sections 8 and 9 (deep wells, corridors) are no longer needed.
2. **All bounded h with compact support** (Theorem 6): the speed r² at t ≍ r occurs for upper deviations exactly when Δh is an integrable function, bounded below, with (Δh)_+ ∈ L log L; then the formula of Theorem 2 holds. Otherwise r^{−2}log P{r n̄ > κr} → 0 for every κ.
3. The pressure is a Gaussian term plus a convex function (Theorem 7). So p is strictly convex, J_+ ∈ C¹(0,∞) also at κ_c, there is an explicit upper bound for J_+, and Theorem 4(b) holds without the term γ/2, with a new proof.
4. One formula for log P{r n̄(r,h) > t}, uniform in t from bounded t to t ≫ r³ (Corollary 9).

---

## 1. Claims
For a bounded Borel function w ≥ 0 with bounded support, 𝖥(w) := log E exp(−∫wŪ dA) ∈ [0,∞]. We put p(s) = +∞ for s < −2/π and p(−2/π) = lim_{s↓−2/π}p(s) (finite by Theorem 4(a)). χ(x) := x log(2+x), x ≥ 0.

> **Lemma 18.** Let b, w, w', a ≥ 0 be bounded Borel functions with bounded supports.
> (a) If w ≤ w', then 𝖥(w)+𝖥(w'+a) ≥ 𝖥(w')+𝖥(w+a).
> (b) E exp(∫bŪ dA−∫wŪ dA) ≤ E exp(∫bŪ dA)·E exp(−∫wŪ dA). This also holds for unbounded b ≥ 0 with bounded support and ∫χ(b)dA < ∞.
>
> **Theorem 6 (all bounded h).** Let h : ℂ → ℝ be a bounded Borel function with compact support, not almost everywhere 0. Condition (A): the distribution Δh is a function g ∈ L¹(ℂ), A_+ := ess sup(−g) < ∞, and ∫χ(g_+)dA < ∞.
> (a) If (A) holds, then for every κ > 0, r^{−2}log P{r n̄(r,h) > κr} → −J_+(κ), and the same with ≥, where J_+(κ) = sup_{0≤θ<4/A_+}(θκ−∫p(θΔh/2π)dA). J_+ is finite, convex, continuous and strictly increasing on (0,∞), J_+(0+) = 0, J_+(κ) ≤ 4κ/A_+, J_+(κ)/κ → 4/A_+ as κ → ∞. If Δh ∈ L^∞, then Theorem 3 and Corollary 5 hold too, with ess sup in place of max.
> (b) If (A) does not hold, then r^{−2}log P{r n̄(r,h) > κr} → 0 for every κ > 0.
> For lower deviations apply this to −h.
>
> **Theorem 7 (Gaussian part).** Let φ(τ) = τ log τ−τ+1 (φ(0) = 1) and p_G(s) = π^{−1}φ(1+πs/2), s ≥ −2/π. Then p−p_G is convex on (−2/π,∞). As (p−p_G)(0) = 0 and (p−p_G)'(0) = 0, p−p_G is ≥ 0, non-increasing on (−2/π,0] and non-decreasing on [0,∞). In particular p is strictly convex, p ≥ p_G, and p'_±(s) ≤ ½log(1+πs/2) for −2/π < s < 0, p'_±(s) ≥ ½log(1+πs/2) for s > 0.
>
> **Corollary 8.** Let h satisfy (A).
> (a) J_+ ∈ C¹(0,∞). J_+'(κ) < 4/A_+ for κ < κ_c, and J_+'(κ) = 4/A_+ for κ ≥ κ_c if κ_c < ∞.
> (b) J_+(κ) ≤ sup_{0≤θ≤4/A_+}(θκ−π^{−1}∫(1+θΔh/4)log(1+θΔh/4)dA) for κ > 0.
> (c) κ_c ≥ (1/4π)∫Δh·log(1+Δh/A_+)dA (the integrand is ≥ 0).
>
> **Corollary 9 (one formula for all t).** Let h ∈ C²_0 be real, h ≢ 0, M_+ = max h, and let J_h(c), c > 0, be the value of the obstacle problem for t = cr³ (`gef-linear-statistics-2`). Put 𝓡(r,t) = r²J_+(t/r) for 0 < t ≤ r², 𝓡(r,t) = r⁴J_h(t/r³) for t > r².
> (a) If M_+ > 0, then for every ϵ > 0 there are r_0, t_0 such that |log P{r n̄(r,h) > t}+𝓡(r,t)| ≤ ϵ𝓡(r,t) for all r ≥ r_0 and all t ≥ t_0.
> (b) If M_+ = 0, the same holds for t_0 ≤ t ≤ (1−ϵ)r³‖h‖_{L¹}/π, and P{r n̄(r,h) > t} = 0 for t ≥ r³‖h‖_{L¹}/π.

*Examples for Theorem 6.* If h has compact support and Δh ∈ L^∞ (for instance h ∈ C^{1,1}), then h and −h satisfy (A). For h = 1_𝔻 and for the Lipschitz function h(x) = (1−|x|)_+, neither h nor −h does.

## 2. Proof of Lemma 18
*Finite systems.* Let V = (V_1,…,V_N) be a centred circular complex Gaussian vector with covariance matrix Γ. For u ∈ (0,∞)^N let P_u be the probability with density exp(−Σu_i|V_i|²)/E exp(−Σu_i|V_i|²). Under P_u the vector V is again centred, circular and complex Gaussian; its covariance matrix is Γ_u = Γ−Γ(diag(u)^{−1}+Γ)^{−1}Γ, so Γ_u ≤ Γ.

(a) Let 0 < ε ≤ 1, Φ(w) = log E Π_i(|V_i|²+ε²)^{−w_i/2}, w ∈ [0,∞)^N. *Claim: ∂_i∂_jΦ ≥ 0 on (0,∞)^N for all i, j.* Let f(u) = E exp(−Σu_i(|V_i|²+ε²)). By Wick's formula ∂_i∂_jlog f(u) = Cov_{P_u}(|V_i|²,|V_j|²) = |(Γ_u)_{ij}|² ≥ 0. From x^{−β/2} = Γ(β/2)^{−1}∫_0^∞u^{β/2−1}e^{−ux}du,
 Φ(w) = log∫_{(0,∞)^N}f(u)Πu_i^{w_i/2−1}du−Σlog Γ(w_i/2).
Let ϱ_w be the probability density proportional to f(u)Πu_i^{w_i/2−1}. It is positive and smooth, and ∂_i∂_jlog ϱ_w ≥ 0 for i ≠ j. By the FKG inequality for densities on ℝ^N (C. J. Preston, Comm. Math. Phys. 36 (1974) 233–241; S. Karlin, Y. Rinott, J. Multivariate Anal. 10 (1980) 467–498) non-decreasing functions are non-negatively correlated under ϱ_w. So for i ≠ j, ∂_i∂_jΦ = ¼Cov_{ϱ_w}(log u_i,log u_j) ≥ 0. (Differentiation under the integral is allowed as f(u) ≤ e^{−ε²Σu_i}.) And ∂_i²Φ is the variance of ψ_ε(V_i) under the law with density proportional to Π(|V_k|²+ε²)^{−w_k/2}. This proves the claim. Φ is continuous on [0,∞)^N. So for w ≤ w' and a ≥ 0 in [0,∞)^N
 Φ(w'+a)−Φ(w')−Φ(w+a)+Φ(w) = ∫_0^1∫_0^1Σ_{i,j}(w'_i−w_i)a_j∂_i∂_jΦ(w+s(w'−w)+ta)ds dt ≥ 0
(first for positive entries, then by continuity).
Now pass to F̂ as in the proof of Lemma 4: divide ℂ into squares of side δ with centres z_j, put V_j = F̂(z_j), w_j = ∫_{square_j}w dA etc., and let δ → 0; Σw_jψ_ε(F̂(z_j)) → ∫wψ_ε(F̂)dA, and the exponentials are bounded. The terms with γ/2 cancel. Finally let ε ↓ 0: E exp(−∫wψ_ε(F̂)dA) increases to E exp(−∫wψ_0(F̂)dA).

(b) Let b_i, w_i ≥ 0, ε_1, ε_2 ∈ (0,1], Ψ(v) = Σb_iψ_{ε_1}(v_i) for v ∈ ℂ^N. Fix u ∈ (0,∞)^N. Let V' have the law of V under P_u and let Y be independent of V', centred circular Gaussian with covariance Γ−Γ_u. Then V'+Y has the law of V under P. The law of Y is invariant under Y ↦ e^{iφ}Y, and ψ_{ε_1} is subharmonic on ℂ. By Jensen's inequality for the mean over φ,
 E e^{Ψ(V)} = E(1/2π)∫_0^{2π}e^{Ψ(V'+e^{iφ}Y)}dφ ≥ E exp((1/2π)∫_0^{2π}Ψ(V'+e^{iφ}Y)dφ) ≥ E e^{Ψ(V')}.
So E[e^{Ψ(V)}e^{−Σu_i|V_i|²}] ≤ E e^{Ψ(V)}·E e^{−Σu_i|V_i|²}. Multiply by Πe^{−ε_2²u_i}u_i^{w_i/2−1}/Γ(w_i/2) (over the i with w_i > 0) and integrate:
 E[e^{Ψ(V)}Π(|V_i|²+ε_2²)^{−w_i/2}] ≤ E e^{Ψ(V)}·E Π(|V_i|²+ε_2²)^{−w_i/2}.
Pass to integrals as in (a); here exp(Σb_jψ_{ε_1}(F̂(z_j))) ≤ (1+max_K|F̂|)^{‖b‖_1}, K a compact neighbourhood of supp b, which is integrable, since ψ_{ε_1}(v) ≤ log(1+|v|). Let ε_2 ↓ 0 (monotone convergence), then ε_1 ↓ 0 (Fatou's lemma on the left, dominated convergence on the right).
If b is unbounded and ∫χ(b) < ∞, apply the result to min(b,M) and let M → ∞: ∫min(b,M)Ū → ∫bŪ in L¹(P), because E|Ū(z)| is a finite constant; use Fatou's lemma on the left; on the right exp(∫min(b,M)Ū) ≤ exp(∫b(1+log(1+|F̂|))dA), which is integrable by Lemma 20 below. ∎

*Remarks.* 1. (a) with w = 0 is Lemma 4, for weights: 𝖥(w'+a) ≥ 𝖥(w')+𝖥(a). As 𝖥 ≥ 0, 𝖥 is non-decreasing. 2. For N = 2 and ε = 0, E|V_1|^{α}|V_2|^{β} = Γ(1+α/2)Γ(1+β/2)₂F₁(−α/2,−β/2;1;ρ²), ρ² = |E V_1V̄_2|²; this shows both inequalities to first order in ρ². `code_A/check_inequalities.py` tests both for 40 random covariance matrices of size 3 to 5 (evidence only).

## 3. Negative weights
For a function w on ℂ let w_r(z) = w(z/r).

**Proposition 19.** Let w be a Borel function with bounded support and 0 ≤ w ≤ β < 2/π. Then lim_{r→∞}r^{−2}𝖥(w_r) = ∫p(−w)dA.
*Proof.* (i) *For a bounded Borel set A and 0 < β' < 2/π, liminf_rr^{−2}𝖥(β'1_{rA}) ≥ |A|p(−β').* Let ℓ > 0, δ > 0, τ > 0. By Lebesgue's density theorem and Egorov's theorem there are A' ⊂ A, |A∖A'| < τ, and ϱ_0 > 0 with |D(x,ϱ)∖A| ≤ δϱ² for x ∈ A', ϱ ≤ ϱ_0. Let r ≥ √2ℓ/ϱ_0. Each square q of the grid ℓℤ²+[0,ℓ)² that meets rA' satisfies |q∖rA| ≤ 2δℓ², and there are at least r²|A'|/ℓ² of them. By Lemma 4 and 𝖥 ≥ 0, 𝖥(β'1_{rA}) ≥ (r²|A'|/ℓ²)·c(δ), c(δ) = inf{𝖥(β'1_E) : E ⊂ Q_ℓ Borel, |Q_ℓ∖E| ≤ 2δℓ²}. As δ → 0, liminf c(δ) ≥ 𝖥(β'1_{Q_ℓ}): if |Q_ℓ∖E_k| ≤ 2^{−k}, then 1_{E_k} → 1 almost everywhere on Q_ℓ, ∫_{E_k}Ū → ∫_{Q_ℓ}Ū a.s., and Fatou's lemma applies. So the lower limit is ≥ (|A|−τ)a_ℓ(−β'); let τ → 0 and take the supremum over ℓ.
(ii) *Upper bound.* Let Q be a square containing the support of w, let m ≥ 1, β_j = jβ/m, E_j = {β_{j−1} < w ≤ β_j}, w̄ = Σ_{j≤m}β_j1_{E_j} ≥ w, w^{(j)} = Σ_{i≤j}β_i1_{E_i}. Since w^{(j−1)} ≤ β_j1_{Q∖E_j}, Lemma 18(a) with a = β_j1_{rE_j} gives
 𝖥(w^{(j)}_r)−𝖥(w^{(j−1)}_r) ≤ 𝖥(β_j1_{rQ})−𝖥(β_j1_{r(Q∖E_j)}) ≤ r²|Q|p(−β_j)−r²|Q∖E_j|p(−β_j)+o(r²) = r²|E_j|p(−β_j)+o(r²),
by Theorem 1(c) and (i). Sum over j: limsup r^{−2}𝖥(w_r) ≤ limsup r^{−2}𝖥(w̄_r) ≤ ∫p(−w̄)dA, and this tends to ∫p(−w)dA as m → ∞.
(iii) *Lower bound.* w ≥ Σ_jβ_{j−1}1_{E_j}; by superadditivity and (i) liminf r^{−2}𝖥(w_r) ≥ Σ_j|E_j|p(−β_{j−1}) → ∫p(−w)dA. ∎

Step (ii) is the point: the levels are added in increasing order, and each increment is compared with the increment on top of a constant weight. No decoupling is needed.

## 4. Positive weights
**Lemma 20.** For every Borel function k ≥ 0 with bounded support, log E exp(∫k log(1+|F̂|)dA) ≤ C∫χ(k)dA, C absolute.
*Proof.* By subharmonicity of log|F|, log|F̂(z)| ≤ π^{−1}∫_{D(z,1)}log|F̂|dA+¼. So log(1+|F̂(z)|) ≤ log 2+log_+|F̂(z)| ≤ 1+π^{−1}∫_{D(z,1)}log(1+|F̂|)dA, and with k_1 = k*(π^{−1}1_{D(0,1)}),
 ∫k log(1+|F̂|)dA ≤ ∫k dA+∫k_1log(1+|F̂|)dA.
By Lemma 2 with L_1 = 3 (second form) and 1+∫((1+|v|)^{9x}−1)φ(v)dA(v) ≤ e^{Cχ(x)}, x ≥ 0, the logarithm of the exponential moment of the last integral is ≤ C sup_yΣ_{z∈y+3ℤ²}χ(k_1(z)). For z' ∈ z+[0,3)², D(z,1) ⊂ D(z',6), so k_1(z) ≤ 36k_6(z'), k_6 = k*(|D(0,6)|^{−1}1_{D(0,6)}). As χ(36x) ≤ Cχ(x) and χ is convex, Σ_zχ(k_1(z)) ≤ C∫χ(k_6)dA ≤ C∫χ(k)dA. ∎

In particular, with k = s1_{Q_L} and |ψ̄_ε(v)| ≤ C_ε+log(1+|v|): p_1(s) ≤ C(s+χ(s)) for s ≥ 0, and p_1(s) ≤ Cs for 0 ≤ s ≤ 1 by convexity; p ≤ p_ε ≤ p_1 on [0,∞) for ε ≤ 1.

**Lemma 21.** Let b ≥ 0 be a Borel function with bounded support and ∫χ(b)dA < ∞. Then limsup_{r→∞}r^{−2}log E exp(∫b_rŪ dA) ≤ ∫p(b)dA < ∞.
*Proof.* Let ε ∈ (0,1], P > 1, 1/P+1/P' = 1. Choose continuous b_n ≥ 0 with supports in a fixed disc and ∫χ(P'|b−b_n|)dA → 0. Since Ū ≤ ψ̄_ε and |ψ̄_ε(v)| ≤ C_ε+log(1+|v|), Hölder's inequality and Lemma 20 give
 log E exp(∫b_rŪ) ≤ P^{−1}log E exp(P∫(b_n)_rψ̄_ε(F̂)dA)+C_εr²‖b−b_n‖_{L¹}+C r²∫χ(P'|b−b_n|)dA.
By the computation of Λ in the proof of Proposition 7(b), which uses only that the weight is continuous with compact support, r^{−2} times the first logarithm tends to ∫p_ε(Pb_n)dA. Let n → ∞ (p_ε(s) ≤ C(s+χ(s)), and χ(b_n) is uniformly integrable), then P ↓ 1, then ε ↓ 0 (p_ε(b) ↓ p(b) by (6.2), p_1(b) ∈ L¹). ∎

## 5. Proof of Theorem 6
**5.1. The identity (2.1).** Let Δh = g ∈ L¹. Then X_r := 2πr²n̄(r,h) = ∫g_rŪ dA a.s. For h ∈ C^∞_0 this is (2.1). In general let h_δ = h*φ_δ with a smooth mollifier φ_δ ≥ 0, supp φ_δ ⊂ D(0,δ), ∫φ_δ = 1. E|n(r,h_δ)−n(r,h)| ≤ (r²/π)‖h_δ−h‖_{L¹} → 0 and E∫|(g*φ_δ)_r−g_r||Ū|dA ≤ Cr²‖g*φ_δ−g‖_{L¹} → 0. If g_− = 0 a.e., then h is a.e. equal to a subharmonic function with compact support, so h = 0 a.e.; hence g_−, and likewise g_+, does not vanish a.e.

**5.2. Upper bound under (A).** Let 0 < θ < θ_c = 2/(πA_+). By Lemma 18(b), for every r > 0
 (5.1) log E exp(θ∫g_rŪ dA) ≤ log E exp(θ∫(g_r)_+Ū dA)+log E exp(−θ∫(g_r)_−Ū dA).
As θg_− ≤ θA_+ < 2/π, Lemma 21 and Proposition 19 give limsup r^{−2}log E e^{θX_r} ≤ ∫p(θg)dA. By Markov's inequality limsup r^{−2}log P{X_r ≥ xr²} ≤ −sup_{0<θ<θ_c}(θx−∫p(θg)dA) for x > 0; with x = 2πκ, 2πθ → θ this is −J_+(κ) (as in Section 10; θ = 0 contributes the value 0, which is ≤ the supremum by continuity).
*For h ∈ C²_0 this is a second proof of Proposition 13; it does not use Sections 8 and 9.*

**5.3. A smoothing inequality.** *Let h be bounded Borel with support in D(0,R_0), 0 < δ ≤ 1, κ' > κ > 0. For every K there are C' and r_1 with*
 (5.2) P{n̄(r,h) > κ} ≥ ((κ'−κ)/(C'r²))·(P{n̄(r,h*φ_δ) > κ'}−e^{−Kr²}) for r ≥ r_1.
*Proof.* Let Z_y = n̄(r,h(·−y)), |y| ≤ 1. Since the law of 𝒵 is invariant under translations, Z_y has the law of n̄(r,h). Also n̄(r,h*φ_δ) = ∫φ_δ(y)Z_ydy. Let N be the number of zeros in D(0,R), R = (R_0+1)r. By Jensen's formula N ≤ max_{|z|=eR}log|F|−log|F(0)|. Since P{max_{|z|≤eR}|F̂| > e^{R²}} is less than exp(−e^{R²}) for large R (subharmonicity) and P{log|F(0)| < −xR²} ≤ e^{−2xR²}, there is K' with P{N > K'r²} ≤ e^{−Kr²} for r ≥ r_1. If N ≤ K'r², then |Z_y| ≤ C'r² for |y| ≤ 1, C' = C'(h,K'). So if in addition n̄(r,h*φ_δ) > κ', then κ' < ∫φ_δ(y)Z_ydy ≤ κ+C'r²∫φ_δ(y)1{Z_y > κ}dy. Take expectations: E∫φ_δ(y)1{Z_y > κ}dy = P{n̄(r,h) > κ}. ∎
As h*φ_δ ∈ C^∞_0 is ≢ 0 for small δ, Theorem 2 gives, with J_+^δ the function J_+ of h*φ_δ,
 (5.3) liminf_{r→∞}r^{−2}log P{r n̄(r,h) > κr} ≥ −J_+^δ(κ') for all κ' > κ and all small δ > 0.

**5.4. Lower bound under (A).** Let g_δ = Δ(h*φ_δ) = g*φ_δ, P_+^δ(θ) = ∫p(θg_δ/2π)dA, P_+(θ) = ∫p(θg/2π)dA, θ ≥ 0 (values in [0,∞]). Choose δ_i ↓ 0 with g_{δ_i} → g a.e., and θ_i with P_+^{δ_i}(θ_i) < ∞ and θ_iκ'−P_+^{δ_i}(θ_i) ≥ J_+^{δ_i}(κ')−1/i; let θ_i → θ_* ∈ [0,∞] along a subsequence. If θ_* > 4/A_+, there would be θ' ∈ (4/A_+,θ_*) with |{g < −4/θ'}| > 0; then for large i the set {θ_ig_{δ_i}/2π < −2/π} has positive measure and P_+^{δ_i}(θ_i) = ∞, a contradiction. So θ_* ≤ 4/A_+. Since p ≥ 0 is lower semicontinuous on ℝ, Fatou's lemma gives liminf P_+^{δ_i}(θ_i) ≥ P_+(θ_*), so limsup_iJ_+^{δ_i}(κ') ≤ θ_*κ'−P_+(θ_*) ≤ J_+(κ'); for θ_* = 4/A_+ note that P_+(4/A_+) = lim_{θ↑4/A_+}P_+(θ). By (5.3) the lower limit is ≥ −J_+(κ') for every κ' > κ. J_+ is convex and 0 ≤ J_+(κ) ≤ 4κ/A_+, hence continuous; let κ' ↓ κ. With 5.2 this proves the limit in (a), for > and for ≥.

**5.5. The other statements in (a).** P_+(θ) < ∞ for θ < 4/A_+, since p is bounded on compact subsets of (−2/π,∞) and p(s) ≤ C(s+χ(s)) for s ≥ 0. P_+(θ) = o(θ) as θ → 0: for ϵ > 0 let s_1 > 0 be such that p(s) ≤ ϵ|s| for |s| ≤ s_1 (Lemma 10); since g_− is bounded and p(s) ≤ Cχ(s) for s ≥ 0, for small θ one has P_+(θ) ≤ ϵθ‖g‖_{L¹}+C∫_{θg>2πs_1}χ(θg)dA, and χ(θg) ≤ θχ(g) for θ ≤ 1, so the last term is o(θ). The rest is as in Section 10. If g ∈ L^∞, Section 11 and Section 5 of `constructor_A2.md` apply word for word with ess sup in place of max: continuity of Δh is not used there, except for the example "h ∈ C⁴".

**5.6. Proof of (b).** We show: if there are κ' > 0 and c_0 > 0 with J_+^δ(κ') ≥ c_0 for all small δ, then (A) holds. This proves (b): if (A) fails, then for κ' > κ there are arbitrarily small values J_+^δ(κ'), and (5.3) gives the claim.
The function θ ↦ θκ'−P_+^δ(θ) attains its maximum J_+^δ(κ') on [0,4/max(−g_δ)], at θ_δ say. θ_δκ' ≥ c_0, so θ_δ ≥ θ_0 := c_0/κ'; and P_+^δ(θ_δ) ≤ θ_δκ'. By convexity and P_+^δ(0) = 0, P_+^δ(θ_0) ≤ (θ_0/θ_δ)P_+^δ(θ_δ) ≤ θ_0κ' for all small δ. First, −g_δ ≤ 4/θ_δ ≤ 4/θ_0. Second, ∫p(θ_0(g_δ)_+/2π)dA ≤ θ_0κ'. By Lemma 8 with e^{2M} = s, p(s) ≥ ½s log s−Cs for s ≥ e², so p is superlinear at +∞, and the functions g_δ, whose supports lie in a fixed disc, are uniformly integrable. By the Dunford–Pettis theorem g_{δ_i} → g weakly in L¹ for a sequence δ_i → 0; since g_δ → Δh in the sense of distributions, Δh = g ∈ L¹, −g ≤ 4/θ_0. The functional u ↦ ∫p(θ_0u_+/2π)dA is convex and lower semicontinuous on L¹, hence weakly lower semicontinuous, so ∫p(θ_0g_+/2π)dA ≤ θ_0κ', and ∫χ(g_+)dA < ∞. So (A) holds. ∎

## 6. Proof of Theorem 7
Fix s ∈ (−2/π,∞) and put τ = 1+πs/2. For ϱ ≥ 1, ε ∈ (0,1] let D = D(0,ϱ), X = ∫_Dψ̄_ε(F̂)dA, b_ϱ^ε(s') = |D|^{−1}log E e^{s'X}, s' ∈ ℝ.

(6.4) *b_ϱ^ε(s') → p_ε(s') as ϱ → ∞, for every s' ∈ ℝ and ε ∈ (0,1].* This is the proof of Proposition 7(a), with the squares Q_{(k)} contained in D; they leave an area O(ℓϱ).
Since ∂ψ_ε(v)/∂log(1/ε) = −ε²/(|v|²+ε²), |∂b_ϱ^ε(s')/∂log(1/ε)| ≤ |s'|; so (6.4) holds locally uniformly in ε.

*The measure.* Let 𝖰 be the law with density e^{sX}/E e^{sX}. Put n = ⌈ϱ²+ϱ^{1.6}⌉, F = F_<+F_≥, F_< = Σ_{k<n}ζ_kz^k/√k!, and
 e = |D|^{−1}E_𝖰X = (b_ϱ^ε)'(s), y = |D|^{−1}E_𝖰Σ_{k<n}|ζ_k|², ν = E_𝖰|D|^{−1}∫_Dε²/(|F̂|²+ε²)dA, ω = |D|^{−1}E_𝖰∫_D|F̂_≥|dA.
(6.5) *ω → 0 as ϱ → ∞, locally uniformly in ε ∈ (0,1].* For |z| ≤ ϱ+1, Var F̂_≥(z) ≤ P{Poisson((ϱ+1)²) ≥ n} ≤ v := exp(−cϱ^{1.2}). By subharmonicity of log|F_≥| and Jensen's inequality |F̂_≥(z)|² ≤ (√e/π)∫_{D(z,1)}|F̂_≥|²dA; and E exp((2vπ(ϱ+1)²)^{−1}∫_{D(0,ϱ+1)}|F̂_≥|²dA) ≤ 2 by Jensen's inequality. So the event 𝓑 = {max_D|F̂_≥| > e^{−ϱ}} has P(𝓑) ≤ 2exp(−ce^{−2ϱ}ϱ^{−2}e^{cϱ^{1.2}}) ≤ exp(−e^ϱ) for large ϱ. The density of 𝖰 has L²(P) norm ≤ e^{C(s,ε)ϱ²} by (6.4). By Hölder's inequality |D|ω ≤ |D|e^{−ϱ}+e^{Cϱ²}(E(∫_D|F̂_≥|dA)⁴)^{1/4}P(𝓑)^{1/4} → 0.

*Scaling.* For a ∈ ℝ let 𝖰_a be the image of 𝖰 under ζ_k ↦ e^aζ_k (k < n), ζ_k ↦ ζ_k (k ≥ n). A change of variables gives
 H(𝖰_a|P) = H(𝖰|P)−2an+(e^{2a}−1)|D|y.
F becomes e^aF+(1−e^a)F_≥. By Lemma 1(a), and since |ψ_ε(e^av)−a−ψ_ε(v)| = ½|log((|v|²+e^{−2a}ε²)/(|v|²+ε²))| ≤ C_aε²/(|v|²+ε²), C_a = ½(e^{2|a|}−1), we get |E_{𝖰_a}X−E_𝖰X−a|D|| ≤ |D|η_a, η_a = C_aν+|e^a−1|ω/(2ε).
(For a > 0 put x = (1−e^{−2a})ε²/(|v|²+ε²) and use −log(1−x) ≤ x/(1−x) ≤ e^{2a}x.)
The Gibbs inequality log E e^{s'X} ≥ s'E_{𝖰_a}X−H(𝖰_a|P) and log E e^{sX} = sE_𝖰X−H(𝖰|P) give, for all s', a ∈ ℝ,
 (6.6) b_ϱ^ε(s') ≥ b_ϱ^ε(s)+(s'−s)e+a(s'+2n/|D|)−(e^{2a}−1)y−|s'|η_a.

*ν can be made small.* Let T ≥ 1. If s ≠ 0, then ∂b_ϱ^ε(s)/∂log(1/ε) = −sν, so the mean of ν over log(1/ε) ∈ [T,T+1] is |s|^{−1}|b_ϱ^{e^{−T−1}}(s)−b_ϱ^{e^{−T}}(s)|, which tends to η_T := |s|^{−1}|p_{e^{−T−1}}(s)−p_{e^{−T}}(s)| as ϱ → ∞. By (6.2), (6.3) and p(s) < ∞, η_T → 0 as T → ∞. If s = 0, then 𝖰 = P, ν = E ε²/(|ξ|²+ε²) → 0 as ε → 0; put η_T = E e^{−2T}/(|ξ|²+e^{−2T}). In both cases there are ϱ_j → ∞ and ε_j ∈ [e^{−T−1},e^{−T}], ε_j → ε_*, with limsup ν ≤ η_T along (ϱ_j,ε_j). Along a further subsequence e → e_T and y → y_T; e is bounded, uniformly in T, by the convexity of b_ϱ^ε and (6.4) at two points s±δ_0 ∈ (−2/π,∞), and y by (6.6) with s' = s, a = −1. As 2n/|D| → 2/π, (6.6) becomes
 p_{ε_*}(s') ≥ p_{ε_*}(s)+(s'−s)e_T+a(s'+2/π)−(e^{2a}−1)y_T−|s'|C_aη_T.
Let T → ∞ along a sequence with e_T → e_∞, y_T → y_∞ (ε_* → 0): for all s' ∈ (−2/π,∞), τ' := 1+πs'/2, and a ∈ ℝ,
 (6.7) p(s') ≥ p(s)+(s'−s)e_∞+2aτ'/π−(e^{2a}−1)y_∞.
With s' = s: (e^{2a}−1)y_∞ ≥ 2aτ/π for all a ∈ ℝ, with equality at a = 0; so y_∞ = τ/π. In (6.7) choose e^{2a} = τ'/τ:
 (6.8) p(s') ≥ p(s)+(s'−s)e_∞+π^{−1}(τ'log(τ'/τ)−τ'+τ).
Now φ(τ')−φ(τ)−(τ'−τ)log τ = τ'log(τ'/τ)−τ'+τ and τ'−τ = π(s'−s)/2. So (6.8) says (p−p_G)(s') ≥ (p−p_G)(s)+(s'−s)(e_∞−½log τ) for all s' ∈ (−2/π,∞): p−p_G has a supporting line at every point s, so it is convex.
p(0) = p_G(0) = 0, p'(0) = 0 by Lemma 10, p_G'(s) = ½log(1+πs/2), p_G''(s) = (π/4)/(1+πs/2) > 0. The other statements follow. ∎

*Remarks.* 1. By-product: under the tilted law the mean of |ζ_k|² over k < n tends to πy_∞ = 1+πs/2. 2. In finite dimension Theorem 7 is the formula for polar coordinates: if (ζ_k)_{k<n} = ρG with G on the sphere of radius √n of ℂ^n, then ρ and G are independent, E ρ^{s|D|} = n^{−s|D|/2}Γ(n+s|D|/2)/Γ(n), whose logarithm is |D|(p_G(s)+o(1)) for n = |D|/π, and the remaining factor is the moment generating function of ∫_Dlog|Ĝ|dA, so its logarithm is convex in s. 3. Theorem 7 implies Theorem 4(b) without the term γ/2.

## 7. Proof of Corollary 8
Let g = Δh, θ_1 = 4/A_+. By Theorem 4(a) and (A), P_+ is finite, convex and continuous on [0,θ_1]. p is strictly convex on [−2/π,∞) and |{g ≠ 0}| > 0; so P_+ is strictly convex on [0,θ_1].
(a) J_+(κ) = max_{0≤θ≤θ_1}(θκ−P_+(θ)), the maximum point θ(κ) is unique, hence continuous in κ, and J_+'(κ) = θ(κ). θ(κ) = θ_1 if and only if κ ≥ D^−P_+(θ_1) = κ_c.
(b) p ≥ p_G, p_G(θg/2π) = π^{−1}φ(1+θg/4), and ∫φ(1+θg/4)dA = ∫(1+θg/4)log(1+θg/4)dA because ∫g dA = 0.
(c) For θ < θ_1, D^−P_+(θ) = ∫(g/2π)m_θ^−dA (Section 11), and by Theorem 7 m_θ^− ≥ ½log(1+θg/4) where g > 0, m_θ^− ≤ ½log(1+θg/4) where g < 0. So D^−P_+(θ) ≥ (1/4π)∫g log(1+θg/4)dA; let θ ↑ θ_1 (monotone convergence). ∎

For κ → 0 the bound (b) is (8π/‖Δh‖²_{L²})κ²(1+o(1)); the true constant is 8π/(ζ(3)‖Δh‖²_{L²}).

## 8. Proof of Corollary 9
*Facts used.* (i) t/r → 0: log P{r n̄(r,h) > t} = −(1+o(1))t²/(2σ²‖Δh‖²_{L²}) as r → ∞, t → ∞, σ² = ζ(3)/16π (`paper/tsirelson-moderate`, Theorem 2). (ii) t/r → ∞, t/r³ → 0: log P = −(1+o(1))4rt/A_+ (`paper/gef-deviations`, Theorem on huge deviations, (a)). (iii) t = cr³: r^{−4}log P → −J_h(c), J_h continuous and positive (`gef-linear-statistics-2`). (iv) t/r³ → ∞, M_+ > 0: log P = −(1+o(1))(t²/(2M_+²r²))log(t/r³) (`paper/gef-deviations`, Section 6). (v) J_h(c) ~ 4c/A_+ as c → 0; J_h(c) ~ (c²/2M_+²)log c as c → ∞ if M_+ > 0 (the same paper and target). (vi) J_+(κ) ~ κ²/(2σ²‖Δh‖²_{L²}) as κ → 0: Theorem 2 and Corollary 3 of `paper/tsirelson-moderate`. (vii) J_+(κ) ~ 4κ/A_+ as κ → ∞: Theorem 2.
Suppose that (a) is false. Then there are ϵ > 0, r_j → ∞, t_j → ∞ that violate the inequality. Pass to a subsequence with t_j/r_j → κ ∈ [0,∞] and t_j/r_j³ → c ∈ [0,∞].
κ = 0: (i) and (vi). 0 < κ < ∞: Theorem 2, monotonicity of the probability in t, and continuity of J_+ > 0. κ = ∞, c = 0: 𝓡(r_j,t_j) ~ 4r_jt_j/A_+ by (vii) if t_j ≤ r_j² and by (v) if t_j > r_j²; use (ii). 0 < c < ∞: (iii), monotonicity and continuity. c = ∞: (iv) and (v). In each case log P/𝓡 → −1, a contradiction. For (b) the same proof applies with c ≤ (1−ϵ)‖h‖_{L¹}/π; the last statement holds because −n(r,h) ≥ 0. ∎

For bounded t replace 𝓡(r,t) by −log Φ̄(t/(σ‖Δh‖_{L²})), Φ̄ the Gaussian tail: Theorem 2 of `paper/tsirelson-moderate` covers all 0 < t ≤ κ_ϵr. The two expressions agree to first order as t → ∞, t/r → 0. For lower deviations replace h by −h.

## 9. Consequences for the proof of Theorem 2
The shortest complete proof of Theorems 1 and 2 is now: Sections 2–7 for Theorem 1 and the lower bound; Section 3 of `constructor_A2.md` for the finiteness of p (no interpolation theorem); Lemma 18(b), Proposition 19 and Lemma 21 for the upper bound. Sections 8 and 9 remain valid as an independent proof.

## 10. Edge cases
1. *Meaning of (A).* If −g is unbounded above, a well near a point where −Δh is very large produces the deviation at a cost o(r²). If g_+ ∉ L log L, one raises log|F̂| where g_+ is large: raising it by M costs about π^{−1}e^{2M} per unit area, and the total cost is again o(r²). If Δh has a singular part, both can happen on a set of measure o(r²).
2. *What replaces the speed r² if (A) fails* depends on h: for h = 1_𝔻 the scale r n̄ ≍ r is far below the typical size r^{3/2} of r n̄(r), and the large deviations of n(r) are the subject of N076; for (1−|x|)_+ the standard deviation of r n̄ is of order r^{1/2}. Nothing is claimed about these cases beyond (b).
3. *h ≤ 0 and t/r³ → ‖h‖_{L¹}/π* (excluded in Corollary 9(b)). With G = {h < 0} the event becomes, in the limit, "no zeros in rG". For every c < ‖h‖_{L¹}/π, P{no zero in rG} ≤ P{r n̄ ≥ t} ≤ P{r n̄ > cr³} if t is close to the end point, so the rates lie between lim_{c↑}J_h(c) and the constant of the hole probability of G. If G is a Jordan domain with piecewise C² boundary without cusps, the hole constant is the minimum of the same functional over ν(G) = 0 (A. Nishry, A. Wennman, Comm. Pure Appl. Math. 77 (2024), arXiv:2009.08774, Theorem 9.1), and by lower semicontinuity it equals lim_{c↑}J_h(c); then the formula holds up to and including the end point. For irregular G (a disc without a slit) the two numbers differ and the answer depends on how fast t/r³ tends to the end point.
4. *Differentiability of p* is not claimed; so J_+ may have affine pieces on (0,κ_c).

## 11. Literature
*Lemma 18, finite systems.* For negative exponents the inequality E Π|X_j|^{−a_j} ≥ E Π_{j∈I}|X_j|^{−a_j}·E Π_{j∉I}|X_j|^{−a_j} (Lemma 4 for finite systems) is due to A. Wei, J. Theoret. Probab. 27 (2014) 1059–1070, for real Gaussian and for permanental vectors. The opposite inequality for mixed signs: O. Russell, W. Sun, Statist. Probab. Lett. 191 (2022) 109656 (two real variables); Q.-Q. Zhou, H. Zhao, Z.-C. Hu, R. Song, J. Math. Anal. Appl. 531 (2024) 127907 (one positive exponent); G. Lan, F. Ouimet, W. Sun, arXiv:2505.09976, Theorem 2 (products of negative powers and a convex function of the other components of a real Gaussian vector, by the same argument: Laplace transform and the smaller covariance matrix). Lemma 18(b) for finite systems is the complex version of the last theorem, with "plurisubharmonic" in place of "convex"; this is why all positive exponents are allowed. We found (a), the increasing differences, in none of these papers; its ingredients are the FKG inequality (C. M. Fortuin, P. W. Kasteleyn, J. Ginibre, Comm. Math. Phys. 22 (1971) 89–103; Preston; Karlin–Rinott) and the Hadamard–Fischer inequality for principal minors in infinitesimal form.
*Searched on 22 December 2026:* arXiv: "opposite Gaussian product inequality" (2 items), "Gaussian product inequality" with "negative" (6 items), both with "complex" (0); the searches listed in `constructor_A.md`, Section 14. *Verdict:* Theorems 6, 7 and Corollaries 8, 9: NEW AS FAR AS WE CAN TELL; Lemma 18: known tools, (b) known in the real case.

## 12. Steps an auditor should attack hardest
1. Lemma 18(a): the FKG inequality is applied to the density ϱ_w on (0,∞)^N, for points listed once each; the increments then only use ∂_i∂_jΦ ≥ 0, including i = j.
2. Lemma 18(b): V'+Y has the law of V because Γ_u ≤ Γ; Jensen's inequality for the mean over the common phase φ.
3. Proposition 19(ii): the order of the levels, and that E_j may be any Borel sets.
4. (5.2): stationarity is used for each fixed y; the event N ≤ K'r² is used only for the pointwise bound.
5. Section 5.6: that a lower bound for J_+^δ for all small δ gives uniform integrability of Δ(h*φ_δ).
6. Section 6: the choice of ε_j depends on ϱ_j; the order of limits is ϱ → ∞, then T → ∞.

## Errata and notes (22 December 2026, 03:07 PT; nothing above was changed)
1. *Positive weights.* For b_1, b_2 ≥ 0 the function exp(∫b_iŪ dA) is plurisubharmonic and invariant under F ↦ e^{iφ}F. By F. Barthe, D. Cordero-Erausquin, *A Gaussian correlation inequality for plurisubharmonic functions*, Ann. Inst. H. Poincaré Probab. Stat. (2025), DOI 10.1214/24-AIHP1492, arXiv:2207.03847, Theorem 1, E exp(∫(b_1+b_2)Ū) ≥ E exp(∫b_1Ū)·E exp(∫b_2Ū). So supermultiplicativity holds for s > 0 as well as for s < 0, and p(s) = sup_LL^{−2}log Z_L(s) for all s > −2/π. This is not used. Lemma 18(b) concerns a plurisubharmonic function and a mixture of Gaussian weights e^{−Σu_i|V_i|²} and is not contained in that theorem.
2. *Section 10, item 4, and the question whether κ_c is finite.* `constructor_A4.md` proves that p is C^{1,1} locally on (−2/π,0), that J_+ is strictly convex on (0,κ_c) if Δh has no positive level sets of positive area, and that κ_c < ∞ if and only if log(A_+/(A_++Δh)) is integrable over {Δh < −A_+/2}.
3. *Credit (also for `constructor_A.md`, Sections 3.1 and 5).* The splitting of F into independent parts by cutting the white noise that generates it is due to B. Tsirelson (arXiv:0801.1050, 2008; arXiv:1909.03238, 2019).

## Errata after the audit (22 December 2026; nothing above was changed)
From `audit_hostile_A3.md`, Section 4. No statement changes.
- **G1 (Lemma 18(b), proof).** Read "Fix u ∈ [0,∞)^N with u_i = 0 where w_i = 0".
- **G2 (Section 5.2).** For h ∈ C²_0 the positive part of the upper bound follows from Ū ≤ ψ̄_ε(F̂), Proposition 7(b) with w_2 = 0, and (6.2). Lemmas 20 and 21 are needed only for unbounded (Δh)_+.
- **G3 (Section 10, item 3).** "By lower semicontinuity" hides a step: weak limits of minimizing sequences need not have compact support. Let v* be the extremal function of Nishry and Wennman for the hole G = {h < 0}, with the measures ν and Bal(ν,G^c) and the region Ω of their theorem, and let v ≤ 0, v ∈ L¹, ∇v ∈ L², Δv ≥ −2, without zeros in G. The energy is convex and its derivative at v* in the direction v−v* is −2∫(v−v*)dν*, ν* = Bal(ν,G^c)+π^{−1}1_{ℂ∖Ω}dA. Off Ω, v* = 0 ≥ v; and v−v* is harmonic in G, so ∫(v−v*)dBal(ν,G^c) = ∫(v−v*)dν = ∫v dν ≤ 0, since v* = 0 on the support of ν. So the derivative is ≥ 0, and v* is minimal in the larger class too.
