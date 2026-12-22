Curated by Paata Ivanisvili

# N078 (P067-Q8): existence and value of the limit of r^{−4} log P{±r n̄(r,h) > c r³}

Target `gef-linear-statistics-2`. Constructor A, Monday 21 December 2026, 21:42–21:47 PT.

**Status: PROVED (awaiting hostile audit and blind reconstruction), for the regime t = cr³.** For every real continuous compactly supported h ≢ 0 and every c in the natural range, lim r^{−4}log P{n̄(r,h) > cr²} exists and equals −J_h(c), J_h(c) the minimum energy of an explicit obstacle-type variational problem. The proof uses as a black box the large deviation principle for zeros of Weyl polynomials. Not claimed: the regimes t ≍ r and r ≪ t ≪ r³.

---

## 1. Claims

> **Notation.** ζ_k independent standard complex Gaussian; F(z) = Σζ_kz^k/√k!; 𝒵 its zero set; n(r,h) = Σ_{a∈𝒵}h(a/r); E n(r,h) = (r²/π)∫h dA; n̄ = n−E n; h real, continuous, compactly supported, h ≢ 0. c_*(h) = ∞ if max h > 0, c_*(h) = (1/π)∫|h|dA if h ≤ 0.
> 𝒰: subharmonic u on ℂ with u ≤ ½|w|², u = ½|w|² outside some disc, u ∈ W^{1,2}_loc(ℂ). ν_u = (1/2π)Δu.
>  ℰ(u) = (1/2π)∫_ℂ|∇(u−½|w|²)|²dA+(2/π)∫_ℂ(½|w|²−u)dA, ℓ_h(u) = ∫h dν_u−(1/π)∫h dA,
>  J_h(c) = inf{ℰ(u) : u ∈ 𝒰, ℓ_h(u) ≥ c}, c > 0.
>
> **Theorem 1.** (a) On (0,c_*(h)) J_h is finite, positive, convex, continuous, strictly increasing, and J_h(c) → 0 as c ↓ 0. (b) For 0 < c < c_*(h): lim_{r→∞}r^{−4}log P{n̄(r,h) > cr²} = lim_{r→∞}r^{−4}log P{n̄(r,h) ≥ cr²} = −J_h(c). (c) If h ≤ 0 and c ≥ c_*(h), then P{n̄(r,h) > cr²} = 0.
>
> **Corollary 2.** For every c > 0 the limits of r^{−4}log P{r n̄(r,h) > cr³} and r^{−4}log P{r n̄(r,h) < −cr³} exist in [−∞,0); they are −J_h(c) for c < c_*(h), −J_{−h}(c) for c < c_*(−h), and −∞ for c ≥ c_*(h), c ≥ c_*(−h), respectively.

With v = u−½|w|²: v ≤ 0, Δv ≥ −2, compact support, ℰ = (1/2π)∫|∇v|²+(2/π)∫|v|, and for h ∈ C², ℓ_h(u) = (1/2π)∫vΔh.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1, Corollary 2 | [proved], §§3–8, from the published LDP (§3) |
| t ≍ r; error terms; minimizers | not claimed |

## 3. The black box and an exact form of its rate function
**(LDP)** (R. Butez, thesis, Univ. Paris-Dauphine 2017, Theorem 5.2, after O. Zeitouni, S. Zelditch, Int. Math. Res. Not. IMRN 2010, no. 20, 3935–3992; also S. Ghosh, A. Nishry, Constr. Approx. 48 (2018), Theorem 2.3.) Let P_N(z) = Σ_{k≤N}ζ_kz^k/√k! and let μ_N be the empirical measure of the zeros of z ↦ P_N(√N z). (μ_N) satisfies an LDP in M₁(ℂ) (weak topology) with speed N² and good rate function I_W−min I_W,
 I_W(μ) = ∬[−log|z−w|+½log(1+|z|²)+½log(1+|w|²)]dμ(z)dμ(w)+sup_{z∈ℂ}{∫(log|z−w|²−log(1+|w|²))dμ(w)−|z|²}.

Let σ be the uniform distribution on 𝔻, and u_σ(z) = ½|z|² for |z| ≤ 1, u_σ(z) = ½+log|z| for |z| ≥ 1.

**Lemma 1.** Let μ ∈ M₁(ℂ), I_W(μ) < ∞. There is a unique subharmonic function u_μ on ℂ with (1/2π)Δu_μ = μ, sup_z(u_μ−½|z|²) = 0 and u_μ(z) = ∫(log|z−w|−½log(1+|w|²))dμ(w)+const. With φ = u_μ−u_σ one has φ ≤ 0 on 𝔻, ∇φ ∈ L²(ℂ), and
 I_W(μ)−I_W(σ) = (1/2π)∫_ℂ|∇φ|²dA−2∫φ dσ.
In particular min I_W = I_W(σ).

*Proof.* Let k(z,w) = log(|z−w|/√((1+|z|²)(1+|w|²))) ≤ 0, the logarithm of the chordal distance on the sphere S² = ℂ∪{∞}, and ω = π^{−1}(1+|z|²)^{−2}dA, the rotation invariant probability measure. Put K_μ(z) = ∫k(z,w)dμ(w) ≤ 0. Then (1/2π)ΔK_μ = μ−ω, and ∫k(z,w)dω(z) = −½ for every w (rotation invariance; for w → ∞ it is −½∫_0^∞log(1+t)(1+t)^{−2}dt). Let V(z) = ½|z|²−½log(1+|z|²) ≥ 0 and S_μ = sup_ℂ(K_μ−V) ∈ (−∞,0]. By definition I_W(μ) = −∫K_μdμ+2S_μ.
*Energy identity:* −∫K_μdμ = ½+(1/2π)∫_ℂ|∇K_μ|²dA, for every μ ∈ M₁(ℂ), both sides in [0,∞]. Expand in spherical harmonics: k(z,w) = −½−Σ_{l≥1}c_lΣ_mY_{lm}(z)Y_{lm}(w)‾ with c_l > 0. Let P_t be the heat semigroup of S². For μ_t = P_tμ (smooth density) both sides are ½+Σc_le^{−2tl(l+1)}|μ̂_{lm}|² by Green's formula on S². As t ↓ 0 the right side increases to ½+(1/2π)∫|∇K_μ|² (∞ if ∇K_μ ∉ L²). On the left, −∫K_{μ_t}dμ_t = −∬(P_{2t}k)(z,w)dμdμ, where P_{2t} acts in z; since Δ_{S²}(−k(·,w)) ≤ const, −P_{2t}k ≤ −k+Ct, and −P_{2t}k → −k pointwise (to +∞ on the diagonal); dominated convergence if −∬k dμdμ < ∞, and Fatou's lemma otherwise, give −∫K_μdμ. (The Dirichlet integral is conformally invariant, so it may be computed in ℂ.)
*The formula.* u_μ := K_μ+½log(1+|z|²)−S_μ has the stated properties; uniqueness of the constant is clear. For σ this gives the function u_σ above (radial, right Laplacian, right supremum), and K_σ is C^{1,1} on S². If I_W(μ) < ∞, then ∇K_μ ∈ L², φ = (K_μ−S_μ)−(K_σ−S_σ) ∈ W^{1,2}(S²), and by Green's formula on S²
 (1/2π)∫|∇K_μ|² = (1/2π)∫|∇K_σ|²+(1/2π)∫|∇φ|²−2∫φ d(σ−ω), ∫φ dω = (−½−S_μ)−(−½−S_σ) = S_σ−S_μ.
So I_W(μ) = ½+(1/2π)∫|∇K_μ|²+2S_μ = [½+(1/2π)∫|∇K_σ|²+2S_σ]+(1/2π)∫|∇φ|²−2∫φdσ. On 𝔻, φ = u_μ−½|z|² ≤ 0. ∎

**Rescaling.** Let a ≥ 1. For μ with I_W(μ) < ∞ put u(w) = a·u_μ(w/√a) and u^{(a)}(w) = a·u_σ(w/√a) (= ½|w|² for |w| ≤ √a). Then sup(u−½|w|²) = 0, (1/2π)Δu = a(√a)_*μ =: ν_u has mass a, ∫h dν_u = a∫h(√a z)dμ(z), and by Lemma 1
 (3.1) a²(I_W(μ)−I_W(σ)) = ℰ_a(u) := (1/2π)∫_ℂ|∇(u−u^{(a)})|²dA+(2/π)∫_{|w|<√a}(½|w|²−u)dA.
Let 𝒰_a be the set of these u, and J_{h,a}(c) = inf{ℰ_a(u) : u ∈ 𝒰_a, ∫h dν_u−(1/π)∫h dA ≥ c}.

## 4. A lemma on subharmonic functions
**Lemma 2.** Let R_0 ≥ 1, let v be subharmonic in a neighbourhood of D̄(0,6R_0), v ≤ C_0 there, C_0 ≥ 0, and v(w_0) ≥ −B for some |w_0| ≤ 1, B ≥ 0. Put T = C_0+B, ν = (1/2π)Δv. Then ν(D(0,3R_0)) ≤ 5T and ∫_{D(0,2R_0)}|v|²dA ≤ C(R_0)T²+C(R_0)C_0².
*Proof.* Jensen's formula in D(w_0,5R_0): ∫log(5R_0/|ξ−w_0|)dν(ξ) = (mean of v over the boundary circle)−v(w_0) ≤ T. So ν(D(w_0,4R_0)) ≤ T/log(5/4) ≤ 5T, and D(0,3R_0) ⊂ D(w_0,4R_0). Let G = C_0−v ≥ 0; G(w) = ∫g(w,ξ)dν(ξ)+(Poisson integral of G) in D(w_0,5R_0), g the Green function, and both terms at w_0 are ≤ G(w_0) ≤ T. For w ∈ D(w_0,3R_0) ⊃ D(0,2R_0): the Poisson integral is ≤ 4T by Harnack's inequality; the part of the potential from ξ ∉ D(w_0,4R_0) is ≤ 7T, since g(·,ξ) is positive and harmonic in D(w_0,4R_0); the part from ξ ∈ D(w_0,4R_0) is ≤ ∫log(10R_0/|w−ξ|)dν(ξ), whose L²-norm over D(w_0,3R_0) is ≤ C(R_0)·5T by Minkowski's inequality. ∎

**Lemma 3.** Let h have support in D(0,R_0), R_0 ≥ 1, u ∈ 𝒰, ℰ(u) ≤ E, E ≥ 1. Then ν_u(D(0,3R_0)) ≤ C(R_0)E.
*Proof.* ∫_𝔻(½|w|²−u)dA ≤ (π/2)E, so u(w_0) ≥ −E/2 for some w_0 ∈ 𝔻; and u ≤ 18R_0² on D(0,6R_0). Apply Lemma 2. ∎

## 5. J_{h,a} → J_h
In this section h ∈ C²(ℂ), supp h ⊂ D(0,R_0), R_0 ≥ 1. We also write J_h(c) = 0 for c ≤ 0 (consistent with the definition: u = ½|w|² has ℓ_h(u) = 0 and ℰ(u) = 0); J_h and J_{h,a} are non-decreasing in c.
**Lemma 4.** (i) If u ∈ 𝒰, u = ½|w|² for |w| ≥ ρ, and a > max(ρ²,R_0²), then J_{h,a}(ℓ_h(u)) ≤ ℰ(u). (ii) For all ε ∈ (0,1), E ≥ 1 there is a_0 = a_0(ε,E,h) such that J_{h,a}(c) ≥ min{E, J_h(c−ε)−ε} for all a ≥ a_0, c ∈ ℝ.
*Proof.* (i) Let u_a = u for |w| ≤ √a, u_a = u^{(a)} for |w| ≥ √a. As u = ½|w|² = u^{(a)} for ρ < |w| ≤ √a, u_a is subharmonic; (1/2π)Δu_a has mass a, sup(u_a−½|w|²) = 0, and u_a−u^{(a)} = u−½|w|² for |w| ≤ √a, 0 otherwise. Let μ be the image of a^{−1}(1/2π)Δu_a under w ↦ w/√a. u_a(√a z)/a and u_μ have the same Laplacian and both are log|z|+O(1) at ∞, so their difference is a bounded harmonic function, hence constant, and it is 0 by the normalization of the supremum. (I_W(μ) < ∞, because ∇(u−½|w|²) ∈ L².) So u_a ∈ 𝒰_a, ℰ_a(u_a) = ℰ(u), and ℓ_h is unchanged.
(ii) Let u ∈ 𝒰_a, ℰ_a(u) ≤ E, ℓ_h(u) := ∫h dν_u−(1/π)∫h ≥ c, a ≥ 8. On D(0,√a) let v = u−½|w|² ≤ 0; there ∫|v| ≤ (π/2)E, ∫|∇v|² ≤ 2πE. By Poincaré's inequality on unit squares Q, ∫_Q|v|² ≤ C[∫_Q|∇v|²+(∫_Q|v|)²]; summing over the squares of a grid that meet D(0,√a/2),
 (5.1) ∫_{|w|<√a/2}|v|² ≤ CE².
For b > 0 let g_b(w) = ½|w|² for |w| ≥ √b, b log(|w|/√b)+b/2 for √b/2 ≤ |w| ≤ √b, and b/2−b log 2 for |w| ≤ √b/2. g_b is subharmonic (harmonic off the circle |w| = √b/2, where the radial derivative jumps from 0 to 2√b, and C¹ at |w| = √b, with Δg_b = 2 outside). Let ψ_b = ½|w|²−g_b. With τ = |w|/√b: ψ_b = b(½τ²−½−log τ) for ½ ≤ τ ≤ 1; ψ_b ≥ b(log 2−½) ≥ 0.19b for τ ≤ ½; ψ_b ≥ 0. Moreover
 (5.2) |∇ψ_b|² ≤ 8ψ_b.
For τ < ½: |∇ψ_b|² = |w|² ≤ b/4. For ½ ≤ τ ≤ 1 let d(τ) = ½τ²−½−log τ; we need e := 8d−d'² ≥ 0. e' = 2d'(4−d''), d' = τ−1/τ ≤ 0, d'' = 1+τ^{−2}: e increases on [½,1/√3] and decreases on [1/√3,1]; e(1) = 0 and e(½) = 8(0.318…)−2.25 > 0. So e ≥ 0.
Let 4 ≤ b ≤ a and ũ = max(u,g_b). ũ is subharmonic, ũ ≤ ½|w|², ũ = ½|w|² for |w| ≥ √b, ũ ∈ W^{1,2}_loc: so ũ ∈ 𝒰. For |w| < √b, ṽ = ũ−½|w|² = max(v,−ψ_b), so |ṽ| ≤ |v|, ∇ṽ = ∇v a.e. off A := {|w| < √b : v < −ψ_b} and ∇ṽ = −∇ψ_b a.e. on A. By (5.2) ∫_A|∇ψ_b|² ≤ 8∫_A|v|. Hence
 ℰ(ũ) ≤ ℰ_a(u)+(4/π)∫_A|v|dA, |ℓ_h(ũ)−ℓ_h(u)| = |(1/2π)∫(ũ−u)Δh| ≤ ‖Δh‖_∞∫_{A∩D(0,R_0)}|v|dA.
A is contained in {|w| < √b/2, |v| > 0.19b}∪{√b/2 ≤ |w| < √b}. By (5.1) the first set contributes at most CE²/b to ∫|v|. Let b run through b_j = 4^jb_0, 1 ≤ j ≤ 𝒥, with b_0 ≥ R_0² and b_𝒥 ≤ a: the annuli {√b_j/2 ≤ |w| < √b_j} are disjoint, so for some j the second set contributes at most (π/2)E/𝒥; and D(0,R_0) ⊂ D(0,√b_j/2). Choose b_0, then 𝒥, so large (depending on ε, E, h) that ℰ(ũ) ≤ ℰ_a(u)+ε and |ℓ_h(ũ)−ℓ_h(u)| ≤ ε; let a_0 = max(8,4^𝒥b_0) (b_0 ≥ 1). So J_h(c−ε) ≤ ℰ_a(u)+ε for every admissible u with ℰ_a(u) ≤ E. ∎

## 6. Truncation of the Taylor series
Let h ∈ C², supp h ⊂ D(0,R_0), R_0 ≥ 1, N = ⌊ar²⌋, F = P_N+T_N, and let n(r,h;P_N) be the linear statistic of the zeros of P_N.
**Lemma 5.** For all ε, B > 0 there are a_1 = a_1(ε,B,h) and, for a ≥ a_1, r_1 = r_1(a,ε,B,h) such that for r ≥ r_1: P{|n(r,h)−n(r,h;P_N)| > εr²} ≤ 3e^{−Br⁴}. Moreover P{n(3R_0r) > 5(36R_0²+2+B)r²} ≤ 2e^{−Br⁴} for r ≥ r_1(B,R_0).
*Proof.* *Event E_1:* |ζ_k| > e^k for some k > N. P(E_1) ≤ Σ_{k>N}exp(−e^{2k}) ≤ e^{−Br⁴} for large r. Off E_1, for |z| ≤ 2R_0r and a ≥ 4e⁷R_0²: |z|^k/√k! ≤ (4eR_0²r²/k)^{k/2} ≤ (4eR_0²/a)^{k/2} ≤ e^{−3k} for k > N (note k > ar²), so |T_N(z)| ≤ Σ_{k>N}e^{−2k} ≤ e^{−ar²} for large r.
*Event E_2:* sup_{|z|≤r}|P_N| < e^{−Br²}. Then by Cauchy's estimates |ζ_k| ≤ √k! r^{−k}e^{−Br²} ≤ e^{−Br²} for 0 ≤ k ≤ r² (≤ N if a ≥ 1), and P(E_2) ≤ Π_{0≤k≤r²}e^{−2Br²} ≤ e^{−2Br⁴}.
*Event E_3:* X := Σ_k2^{−k}|ζ_k|² > e^{2r²}. As E e^{X/2} = Π_k(1−2^{−k−1})^{−1} < ∞, P(E_3) ≤ C exp(−½e^{2r²}) ≤ e^{−Br⁴} for large r. Off E_3, by Cauchy–Schwarz |F(z)|, |P_N(z)| ≤ X^{1/2}(Σ2^k|z|^{2k}/k!)^{1/2} ≤ e^{r²+|z|²}.
Assume that none of the three events occurs, and let v_P(w) = r^{−2}log|P_N(rw)|, v_F(w) = r^{−2}log|F(rw)|. Both are subharmonic, ≤ C_0 := 36R_0²+1 on D̄(0,6R_0); v_P(w_0) ≥ −B for some |w_0| ≤ 1, and if a ≥ B+1, |F(rw_0)| ≥ e^{−Br²}−e^{−ar²} ≥ e^{−(B+1)r²}, so v_F(w_0) ≥ −B−1. By Lemma 2 the L²(D(0,2R_0)) norms of v_P and v_F are ≤ C(R_0,B). Let 𝒟 = {w ∈ D(0,R_0) : v_P(w) ≤ −a/2}; |𝒟| ≤ C(R_0,B)a^{−2}. Off 𝒟, |T_N/P_N| ≤ e^{−ar²/2} ≤ ½, so |v_F−v_P| ≤ 2r^{−2}e^{−ar²/2}; and ∫_𝒟|v_F−v_P| ≤ |𝒟|^{1/2}(‖v_F‖+‖v_P‖) ≤ C(R_0,B)/a. As n(r,h) = (r²/2π)∫v_FΔh dA, and similarly for P_N,
 |n(r,h)−n(r,h;P_N)| ≤ (r²/2π)‖Δh‖_∞(C(R_0,B)/a+2πR_0²r^{−2}e^{−ar²/2}) ≤ εr²
if a ≥ a_1 and r ≥ r_1. For the last statement apply the argument to F alone (E_2 with F in place of P_N: Cauchy's estimates hold in the same way): off E_2∪E_3, Lemma 2 for v_F gives n(3R_0r) = r²ν(D(0,3R_0)) ≤ 5r²(C_0+B+1). ∎

## 7. Proof of Theorem 1(b) for h ∈ C²
We use part (a), proved in §8 (independently of this section). Let 0 < c < c_*(h). For fixed a ≥ 1 and N = ⌊ar²⌋, n(r,h;P_N) = N∫h(√N z/r)dμ_N(z), and since N/r² → a and h is uniformly continuous with compact support, |r^{−2}n(r,h;P_N)−a∫h(√a z)dμ_N(z)| ≤ ε_r, a deterministic sequence, ε_r → 0. The map μ ↦ a∫h(√a z)dμ is weakly continuous. By (LDP), (3.1) and N² = a²r⁴(1+o(1)), for c' ∈ ℝ and ε > 0,
 (7.1) limsup r^{−4}log P{n(r,h;P_N)−(r²/π)∫h ≥ c'r²} ≤ −J_{h,a}(c'−ε), liminf r^{−4}log P{n(r,h;P_N)−(r²/π)∫h > c'r²} ≥ −J_{h,a}(c'+ε)
(for the lower bound, the open set {a∫h(√a z)dμ−(1/π)∫h > c'+ε/2} contains all μ admissible for J_{h,a}(c'+ε)).
*Upper bound.* Let ε be small and B > 0. For a ≥ a_1(ε,B,h), {n̄(r,h) > cr²} is contained in {n(r,h;P_N)−(r²/π)∫h ≥ (c−ε)r²} up to an event of probability ≤ 3e^{−Br⁴}. So by (7.1) and Lemma 4(ii) with E = B ≥ 1 and a ≥ a_0, limsup r^{−4}log P{n̄(r,h) > cr²} ≤ −min{B, J_h(c−3ε)−ε}. Let B → ∞, then ε → 0, and use the continuity of J_h: limsup ≤ −J_h(c).
*Lower bound.* Let ε > 0 with c+3ε < c_*(h). Choose u ∈ 𝒰 with ℓ_h(u) ≥ c+2ε, ℰ(u) ≤ J_h(c+2ε)+ε, and B = ℰ(u)+1. For a large, Lemma 4(i) gives J_{h,a}(c+2ε) ≤ J_{h,a}(ℓ_h(u)) ≤ ℰ(u), and by Lemma 5 and (7.1)
 liminf r^{−4}log(P{n̄(r,h) > cr²}+3e^{−Br⁴}) ≥ liminf r^{−4}log P{n(r,h;P_N)−(r²/π)∫h > (c+ε)r²} ≥ −ℰ(u) > −B.
So liminf r^{−4}log P{n̄(r,h) > cr²} ≥ −J_h(c+2ε)−ε; let ε → 0. ∎

## 8. Part (a), and the general case
**Part (a).** *Convexity:* 𝒰 is convex; ℓ_h is affine; ℰ is the sum of a quadratic form and an affine function of u. So J_h is convex.
*Finiteness.* For x_0 ∈ ℂ, 0 < κ < √m let g_{m,κ}(y) = ½|y|² for |y| ≥ √m, m log(|y|/√m)+m/2 for κ ≤ |y| ≤ √m, constant for |y| ≤ κ, continuous. As in §5 it is subharmonic, ≤ ½|y|², and u(w) = g_{m,κ}(w−x_0)+Re(x̄_0w)−½|x_0|² belongs to 𝒰, because ½|w|² = ½|w−x_0|²+Re(x̄_0w)−½|x_0|². ν_u is dA/π outside D(x_0,√m) and the uniform measure of mass m on |w−x_0| = κ inside. If max h = h(x_0) > 0, choose κ with h ≥ ½h(x_0) on D̄(x_0,κ); then ℓ_h(u) ≥ ½mh(x_0)−(1/π)∫|h| → ∞ as m → ∞. So J_h < ∞ on (0,∞). If h ≤ 0, take x_0 = 0, supp h ⊂ D(0,κ), m = 2κ²: ν_u(supp h) = 0 and ℓ_h(u) = (1/π)∫|h| = c_*(h); so J_h < ∞ on (0,c_*(h)].
*Positivity.* Let supp h ⊂ D(0,R_0), R_0 ≥ 2, and suppose ℓ_h(u_j) ≥ c > 0, ℰ(u_j) → 0. Let h̃ ∈ C_c^∞(D(0,R_0+1)) with |h−h̃| ≤ η. By Lemma 3, |ℓ_h(u_j)−ℓ_{h̃}(u_j)| ≤ η(C(R_0)+2R_0²+2) =: ηC'; choose η with ηC' < c/2. But |ℓ_{h̃}(u_j)| = |(1/2π)∫(u_j−½|w|²)Δh̃| ≤ ‖Δh̃‖_∞ℰ(u_j) → 0, a contradiction.
*Limit at 0, monotonicity, continuity.* If ℓ_h(u) ≥ c_1 > 0 and u_t = (1−t)½|w|²+tu, 0 < t < 1, then u_t ∈ 𝒰, ℓ_h(u_t) = tℓ_h(u) ≥ tc_1 and ℰ(u_t) ≤ tℰ(u). So J_h(tc_1) ≤ tJ_h(c_1): J_h(c) → 0 as c ↓ 0, and J_h(tc_1) < J_h(c_1). A finite convex function on an open interval is continuous. ∎

**Part (b) for continuous h.** Let supp h ⊂ D(0,R_0), R_0 ≥ 2, 0 < c < c_*(h), and h_η ∈ C_c^∞(D(0,R_0+1)), |h−h_η| ≤ η. *Comparison of the functionals:* by Lemma 3, for ℰ(u) ≤ E: |ℓ_h(u)−ℓ_{h_η}(u)| ≤ ηC(R_0)E. *Comparison of the statistics:* |n̄(r,h)−n̄(r,h_η)| ≤ η(n((R_0+1)r)+(R_0+1)²r²) ≤ ηC(R_0)(1+B)r² off an event of probability ≤ 2e^{−Br⁴} (Lemma 5; R_0+1 ≤ 3R_0). Let ε > 0 be small, c+3ε < c_*(h).
Upper bound: for B ≥ 1 and η ≤ η(ε,B,R_0), P{n̄(r,h) > cr²} ≤ P{n̄(r,h_η) > (c−ε)r²}+2e^{−Br⁴}. If c−ε < c_*(h_η), §7 gives limsup r^{−4}log P{n̄(r,h) > cr²} ≤ −min{B,J_{h_η}(c−ε)}, and J_{h_η}(c−ε) ≥ min{B,J_h(c−2ε)} by the comparison with E = B+1. If c−ε ≥ c_*(h_η), the first probability is 0. Let B → ∞, ε → 0.
Lower bound: choose u ∈ 𝒰, ℓ_h(u) ≥ c+2ε, ℰ(u) ≤ J_h(c+2ε)+ε =: E−1, B = E+1. For small η, ℓ_{h_η}(u) ≥ c+ε, so J_{h_η}(c+ε) ≤ ℰ(u) < B. Also c+ε < c_*(h_η) for small η: this is clear if max h_η > 0; if h_η ≤ 0, then h ≤ η, so either h ≤ 0 and c_*(h_η) → c_*(h), or max h > 0, which is impossible for η < max h /2 since then max h_η > 0. By §7, P{n̄(r,h_η) > (c+ε)r²} ≥ exp(−(ℰ(u)+o(1))r⁴), and P{n̄(r,h) > cr²} ≥ P{n̄(r,h_η) > (c+ε)r²}−2e^{−Br⁴}. So liminf ≥ −J_h(c+2ε)−ε; let ε → 0.
*Non-strict inequality:* P{n̄ > cr²} ≤ P{n̄ ≥ cr²} ≤ P{n̄ > (c−ε)r²}, and J_h is continuous. ∎
**Part (c).** If h ≤ 0, n̄(r,h) ≤ −E n(r,h) = c_*(h)r². ∎ **Corollary 2** is Theorem 1 for h and −h (r n̄ > cr³ means n̄ > cr²). ∎

## 9. Edge cases and sanity checks
1. *Hole probability.* With the constraint ν_u(𝔻) = 0 in place of ℓ_h(u) ≥ c, the minimizer is u = 0 on 𝔻, e log|w| for 1 ≤ |w| ≤ √e, ½|w|² beyond, and ℰ(u) = [e−e²/4]+[e²/2−e] = e²/4, the known constant (Nishry 2010).
2. *Small c, h ∈ C²:* ℰ(u) ≥ (2/π)∫|v| and c ≤ (1/2π)∫|v|·max(−Δh)_+ give J_h(c) ≥ 4c/max(−Δh), and flat wells of small amplitude near a maximum of −Δh show J_h(c) ~ 4c/max(−Δh) as c → 0: the constant found earlier by the project.
3. *Large c, max h = M > 0:* a point-like mass m = c/M(1+o(1)) gives (1/2π)∫|∇v|² ~ ½m²log m, i.e. J_h(c) ~ (c²/2M²)log c, again as found earlier.
4. *h ≤ 0, c = c_*(h):* J_h(c_*) < ∞ although the probability in (b) with ">" is 0; this is why the range is open at c_*.
5. *Heavy tails of μ in the LDP* (∫log(1+|z|²)dμ = ∞) are covered by Lemma 1, which works on the sphere.
6. Lemma 4(ii) loses nothing at infinity because the cut-off is made by a maximum with g_b, which keeps subharmonicity and the obstacle condition.

## 10. Match with the sheet
The sheet lists as open "the exact rate function for t ≍ r, and the existence and value of the limit of r^{−4}log P{±r n̄(r,h) > cr³} for fixed c". **The second item is settled**: existence for every c > 0 and every real continuous compactly supported h (in particular h ∈ C²_0), both signs, with the value −J_{±h}(c). In the normalization of the source (t is the threshold in units of σ‖Δh‖_{L²}) t = c'r³ corresponds to c = c'σ‖Δh‖_{L²}. *Stays open:* the rate function for t ≍ r; explicit solution of the variational problem for special h; error terms.

## 11. Literature and novelty
*Read:* R. Butez, thesis (Chapter 5; Theorem 5.2 and its proof for the cases used), R. Butez, Electron. J. Probab. 21 (2016) (arXiv:1509.09136); Ghosh–Nishry 2018 (Theorem 2.3 and §2) and 2019 (obstacle problems for hole and overcrowding events; §8.5: an upper bound of order e^{−c'r⁴} stated without proof). *Searched (21 December 2026):* large deviations of linear statistics of zeros of Gaussian entire functions; level-3 large deviations for stationary Gaussian fields; Coulomb gases and empirical fields. No statement of the limit at t = cr³ was found.
*Verdict:* Theorem 1: NEW AS FAR AS WE CAN TELL; it is a corollary of the LDP for Weyl polynomials. *Credit:* the LDP (Zeitouni–Zelditch, Butez); obstacle formulation for hole events (Ghosh–Nishry); bounds of the right order and the asymptotics for small and large c: the project's earlier paper.

## 12. Steps an auditor should attack hardest
1. Lemma 1: the energy identity for measures with heavy tails, and the cancellation of S_μ.
2. Lemma 4(ii): choice of the annulus; (5.2); that ũ ∈ 𝒰.
3. Lemma 5: order of choice ε, B → a → r; v_F(w_0) at the same point w_0.
4. §7: the additive term 3e^{−Br⁴} in the lower bound; continuity of J_h.
5. §8: the comparison for continuous h, in particular c_*(h_η).
6. The black box: that the version for complex Gaussian coefficients with speed N² and this rate function is what is quoted.

## 13. Proposed sheet text
```latex
\textbf{Theorem.} Let $h\not\equiv0$ be real, continuous and compactly supported, and $c>0$. Then
\[
\lim_{r\to\infty}r^{-4}\log\mathbb P\{r\,\bar n(r,h)>cr^3\}=-J_h(c),\quad
J_h(c)=\inf\Bigl\{\frac1{2\pi}\int|\nabla v|^2+\frac2\pi\int|v|:\ v\le0,\ \Delta v\ge-2,\ \frac1{2\pi}\int h\,\Delta v\ge c\Bigr\},
\]
the infimum over compactly supported $v\in W^{1,2}(\C)$ (if $h\le0$, for $c<\frac1\pi\|h\|_{L^1}$; for larger $c$ the probability is $0$).
$J_h$ is convex, continuous and strictly increasing. For the other sign replace $h$ by $-h$.

\emph{Proof in brief.} For $N=\lfloor ar^2\rfloor$ with large $a$, the statistic changes by at most $\varepsilon r^2$, off an event of probability
$e^{-Br^4}$, if $F$ is replaced by its Taylor polynomial of degree $N$. The large deviation principle for zeros of Weyl polynomials
(Zeitouni--Zelditch, Butez) gives the limit for the polynomial. Its rate function, written for the potential normalised by
$\sup(u-\frac12|w|^2)=0$, is a Dirichlet integral plus an integral over a disc, and it tends to the functional above as $a\to\infty$.
```

## Errata after the audit
Added 21 December 2026, 22:50 PT, by the recorder. The text above is unchanged. Numbering as in `audit_hostile_A.md`.

**F1 (Section 8, "Finiteness"; correction of a wrong step).** The inequality g_{m,κ} ≤ ½|y|² holds for 0 < κ ≤ √(m/e), not for all κ < √m: for |y| ≤ κ, g_{m,κ} = m(½+log(κ/√m)), and at y = 0 this must be ≤ 0. Read "0 < κ ≤ √(m/e)" in place of "0 < κ < √m", and "m = 4κ²" in place of "m = 2κ²" in the case h ≤ 0. Then g_{m,κ}(0) = 4κ²(½−log 2) < 0, u ∈ 𝒰, ν_u(supp h) = 0, ℓ_h(u) = c_*(h), as claimed. In the case max h > 0 only large m is used.

**F2 (Section 3).** The large deviation principle is not published in a journal: Theorem 5.2 is in a chapter of the thesis that is described there as not submitted, and its lower bound is a sketch that refers to Chapter 1. The result does not depend on it: the two bounds that are used have complete proofs from the joint density of the zeros in `blind_reconstruction_A.md`, Section 9, and in `audit_hostile_A.md`, Section 3.2.

**F3 (Section 11, credit).** Add: S. Ghosh, A. Nishry, Comm. Pure Appl. Math. 72 (2019), §§2.1–2.4, 8.3 (truncation at degree αr², the functional I_α, the principle for fixed α); A. Nishry, A. Wennman, Comm. Pure Appl. Math. 77 (2024), 1766–1849, §§1.5, 9 (obstacle problem behind I_α; holes of general shape); T.-C. Dinh, S. Ghosh, H. Wu, arXiv:2402.11672 (the functional in the form −∫U_μω−∫U_μdμ, max U_μ = 0, of which ℰ is the planar form).

**F4 (wording).** "Infimum" in place of "minimum" (existence of a minimizer is not proved). For h ≤ 0 the probability is 0 for all c ≥ (1/π)‖h‖_{L¹}. Δv ≥ −2 is meant in the sense of distributions.
