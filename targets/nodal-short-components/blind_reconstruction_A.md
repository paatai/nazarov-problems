Curated by Paata Ivanisvili

# Blind reconstruction A — nodal components of nearly minimal length of random spherical harmonics

**Input.** Only `blind_statements_A.md` (md5 80b337dc31c1cb8df4f7189b2fcbbf72, opened 22 December 2026, 03:44 PT). No other file of this folder was opened, none of the forbidden files, no git history; `blind_hints_A.md` was not opened. The results on "diameter" that the statements allow to quote are in a folder that I may not read; they are **not used**. **Level 1 for every claim.** First version with all proofs: 04:20 PT. The proof of Lemma 7.1 was completed at 04:23 PT (int γ need not be convex). Final version: 05:44 PT. Code: `code_blind_A/`.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| **(a)** the limit b_η exists | **VALID**, for every η > 0 (ν_η is an entire function of T) | Section 4 |
| **(a)** b_η < 0 and b_η ≤ −c(log(1/η)/loglog(1/η))²ν_η(0) | **VALID**; sharper: b_η = −(1/6+o(1))K(η)²ν_η(0), K(η) = (½+o(1))log(1/η)/loglog(1/η) | Sections 7–10 |
| **(b)** N_η(f_n) = E N_η(f_n)+b_ηh_n+R_n, E R_n² ≤ C_ηn² | **VALID**, for every η > 0 | Section 5 |
| **(b)** Var N_η(f_n) = 576b_η²n²log n+O_η(n²) | **VALID**; but "in particular" is not correct as a deduction, see the remark | Section 5.6 |
| **(c)** central limit theorem | **VALID**, for every η with b_η ≠ 0 | Section 6 |

*Remark on "in particular" in (b).* E R_n² ≤ C_ηn² alone gives only Cov(h_n,R_n) = O(n²√(log n)), so an error O(n²√(log n)) in the variance. One needs in addition Cov(h_n,R_n) = O_η(n²). This is true and is proved in 5.6. I recommend to add it to the statement.

## 1. Heuristic and numbers (done before the proofs were written)

**1.1 Sign and size.** Near a critical point write g = a₀J₀(r)+2ReΣ_{k≥2}a_kJ_k(r)e^{ikθ} (a₁ = 0). A nodal oval around this point has length ≤ 2πj+η if and only if, up to higher order, Σ_{k≥2}w_k|a_k/a₀|² ≤ η, where w_k ≈ k²J_k(j)² decays like k^{−2k}. So for small η the conditions are a_k ≈ 0 for 1 ≤ k ≤ K, where w_K ≈ η, and the modes k > K are free. By Kac–Rice the density of such points is proportional to ∫|a₀|^{2K}p(a₀,0,…,0)da₀, p = the density of (a₀,…,a_K) in ℝ^{2K+1}. If we add √x·(ξ₁cos y₁+ξ₂sin y₁) with independent standard Gaussians ξ₁, ξ₂, the covariance of the even modes gets a rank one perturbation x·ee^T with |e|² = K+1, e₀ = 1, and that of the odd modes one with |e′|² = K (K even). This gives
 ν(x)/ν(0) = (1+x(K+1))^K/(1+xK)^{K+1} = 1 − ½K(K+1)x² + O(x³).
It is < 1 for all x > 0 by Jensen's inequality, since 1+xK = 1/(K+1)·1+K/(K+1)·(1+x(K+1)). As E(ξ₁²+ξ₂²)² = 8, the coefficient of T⁴ is −K(K+1)/16, so **b_η ≈ −K(K+1)/6·ν_η(0)**. The term of order x vanishes; this is Berry's cancellation. The mechanism: the wave feeds the forbidden modes 1, …, K, which costs more than the gain from a larger a₀.

**1.2 Two tests of the definition of b on known cases.** (i) *All critical points:* the weight is |a₀²−|a₂|²| without an oval condition, and (10.2) below gives b = −1/(72√3π), 576b² = 1/(27π²). (ii) *Nodal length:* the density of the length of {g+T cos(y₁+φ) = 0} is E_φ[(2π)^{−1/2}e^{−T²cos²φ/2}·½√π·₁F₁(−½;1;−T²sin²φ)] = (1/(2√2))(1−T⁴/128+O(T⁶)), so b = −1/(96√2). For f_n this gives the fourth chaos terms −n(n+1)/(72√3π)·∫H₄(f_n) and −(n(n+1))^{1/2}/(96√2)·∫H₄(f_n), which are the known ones, including the sign (Section 12).

**1.3 Numbers.** Standard errors in brackets. (i) `model_b.py`: b_η/ν_η(0) in the quadratic model. (ii) `direct_b.py`: with the true length of the oval.

| η | 2 | 1 | 0.5 | 0.1 | 10⁻² | 10⁻⁴ | 10⁻⁸ | 10⁻¹⁶ | 10⁻²⁴ |
|---|---|---|---|---|---|---|---|---|---|
| K(η) | 3 | 3 | 4 | 4 | 5 | 7 | 9 | 13 | 17 |
| b_η/ν_η(0), model | −0.58 | −1.04 | −1.57 | −2.72 | −3.77 | −6.91 | −12.6 | −27.2 | −45.5 |
| b_η/ν_η(0), true length | −1.32(8) | −1.47(5) | −1.81(3) | −2.77(3) | −3.79(2) | −6.87(2) | | | |

(iii) ν_η(T) from the Kac–Rice formula (8.1) by Monte Carlo (`kacrice_T.py`, `kacrice_precise.py`, `density_check.py kacrice`). (iv) ν_η(T) straight from the definition (`grid_plane.py`, `density_check.py grid`): sums of plane waves on a grid, all nodal domains found and measured, no formula of this report used.

| | η = 0.5 | η = 1 | η = 2 |
|---|---|---|---|
| ν_η(0), Kac–Rice / grid | 3.08(2)·10⁻⁴ / 3.06(2)·10⁻⁴ | 1.082(6)·10⁻³ / 1.083(5)·10⁻³ | 2.34(1)·10⁻³ / 2.332(8)·10⁻³ |
| ν_η(0.7)/ν_η(0), Kac–Rice / grid | 0.894(38) / 0.904(19) | 0.909(12) / 0.909(11) | 0.909(7) / 0.919(8) |
| ν_η(1)/ν_η(0), Kac–Rice / grid | 0.679(25) / 0.687(17) | 0.720(9) / 0.723(11) | 0.750(9) / 0.747(9) |

So the decrease of ν_η(T) in T is also seen in a simulation that does not use the theory. (v) `sphere_slope.py`: 400 random spherical harmonics of degree n = 50; regression of N_η(f_n) on h_n. The slope divided by the density of short components is −1.01(19), −0.65(11), −0.58(8) for η = 0.5, 1, 2. It tends to b_η/ν_η(0) only at the rate 1/log n; the value predicted for n = 50 by the exact formula for Cov(N_η,h_n) (`slope_prediction.py`) is −0.70(1), −0.57(2), −0.54(3). This agrees and tests (b). (vi) `check_correlations.py`: test of (5.1) with all phases; the error times r^{3/2} is between 8 and 13 for |k|, |l| ≤ 3 and r from 42 to 1345.

## 2. Local coordinates

C, c > 0 are absolute constants, C_η depends on η; they may change from line to line. B(x,ϱ) is a disc. We write :…: for Wick products of jointly Gaussian variables. For X ~ N(0,V): :X²: = X²−V, :X⁴: = X⁴−6X²V+3V².

**Plane.** y = re^{iθ}. By the addition theorem for J₀,
 g(y) = Σ_{k∈ℤ}a_kJ_{|k|}(r)e^{ikθ}, a_{−k} = ā_k, a₀ ~ N(0,1), a_k (k ≥ 1) complex Gaussian, E|a_k|² = 1, E a_k² = 0, independent.
**(2.1)** cos(y₁+φ) = Σ_kτ_kJ_{|k|}(r)e^{ikθ}, τ_k = τ_k(φ) = cos(φ+|k|π/2) = ½Σ_{ε=±1}e^{iεφ}(iε)^{|k|}.

**Sphere.** λ = √(n(n+1)), u_x(y) = f_n(exp_x(y/λ)) for x ∈ 𝕊², y ∈ T_x𝕊² ≅ ℝ². By the addition theorem for P_n, u_x(y) = Σ_{|k|≤n}a_k(x)Θ_k(r)e^{ikθ}, where (a_k(x))_{|k|≤n} has the law of (a_k)_{|k|≤n} and Θ_k(r) = ((n−|k|)!/(n+|k|)!)^{1/2}P_n^{|k|}(cos(r/λ)) with the associated Legendre function P_n^k(cos t) = sin^kt·P_n^{(k)}(cos t), i.e.
 Θ_k(r) = Π_{i=1}^{|k|}(λ²−i(i−1))^{1/2}·sin^{|k|}(r/λ)/(2^{|k|}|k|!)·₂F₁(|k|−n, n+|k|+1; |k|+1; sin²(r/2λ)).
The last factor is a Gegenbauer polynomial divided by its value at 1, so it lies in [−1,1]. Hence
**(2.2)** |Θ_k(r)|, |J_{|k|}(r)| ≤ (r/2)^{|k|}/|k|!.
Write S = λ sin(r/λ), S′ = 2λ sin(r/2λ). Then Θ_k = Σ_{p≥0}(−1)^pπ_{k,p}(S/2)^{|k|}(S′/2)^{2p}/(p!(|k|+p)!), where π_{k,p} is a product of numbers of the form (1−i(i−1)/λ²)^{1/2} or 1−(|k|+i)(|k|+i+1)/λ² (and 0 for p > n−|k|), so 0 ≤ 1−π_{k,p} ≤ C(|k|+p)³/n². J_{|k|} is the same series with π = 1, S = S′ = r. So, for |k| ≤ n,
**(2.3)** ‖(Θ_k−J_{|k|})e^{ikθ}‖_{C³(B(0,R))} ≤ C_R^{1+|k|}/(n²|k|!), and |Θ_k(r)−J_{|k|}(r)| ≤ Cn^{−2}e^{C|k|} for r ≤ |k|.
In B(0,R) the metric of the sphere in the coordinates y (scaled by λ), G_n = dr²+S²dθ², differs from the flat one by O_R(n^{−2}) in C².

## 3. Small nodal components are stable

Let 0 < η ≤ 1 and R = 12 (for η > 1 take R = R(η); then nothing changes). B = B(0,R). Fix ψ ≥ 0 smooth and radial on ℝ² with support in B(0,1) and ∫ψ = 1. For u ∈ C²(B) with a regular zero set let
 F(u) = Σ_γχ_η(|γ|)|γ|^{−1}∫_γψ ds, F*(u) = Σ_{γ: 0∈int γ}χ_η(|γ|),
sums over the closed components γ of {u = 0}. Only components in B(0,1+(2πj+1)/2) ⊂ B(0,10) contribute. F_n(u) is defined as F(u), with the lengths in the metric G_n and a factor κ_n = 1+O(n^{−2}) such that κ_nλ²∫_{𝕊²}ψ(λexp_x^{−1}(p))dσ(x) = 1. These functionals are invariant under u → cu, c ≠ 0, and F, F_n under rotations.

**Lemma 3.1.** Let 0 < δ < ½ and let 𝓡_δ be the set of u ∈ C²(B) with ‖u‖_{C²} ≤ 1/δ and |u|+|∇u| ≥ δ on B. There is C₀ such that for u ∈ 𝓡_δ, ‖ũ‖_{C²} ≤ 1/δ, ‖u−ũ‖_{C¹} ≤ ε ≤ δ^{C₀}: |F(u)−F(ũ)| ≤ η^{−1}εδ^{−C₀}. The same holds for F_n (n ≥ n₀) and, if also |u(0)| ≥ δ, for F*. Moreover |F_n(u)−F(u)| ≤ η^{−1}n^{−2}δ^{−C₀}.
*Proof.* Let u_s = u+s(ũ−u), 0 ≤ s ≤ 1. Where |u_s| < δ/4 we have |∇u_s| ≥ δ/2. The flow of the vector fields −(ũ−u)∇u_s/|∇u_s|² moves {u = 0} into {u_s = 0}; its speed is ≤ 2ε/δ and it changes lengths by factors 1+O(εδ^{−3}). The inverse flow has the same properties. So the closed components in B(0,10) of {u = 0} and {ũ = 0} correspond to each other (up to components that do not contribute), with lengths and integrals of ψ that differ by O(εδ^{−C}). A closed component has length ≥ cδ² (its curvature is ≤ Cδ^{−2}), and there are ≤ Cδ^{−4} components in B(0,10), because they have disjoint neighbourhoods of width cδ². χ_η has the Lipschitz constant 2/η. The point 0 is not crossed if |u(0)| ≥ δ. For the last claim compare the two metrics. ∎

**Lemma 3.2.** If Δu+u = 0 (or the same equation in the metric G_n, n ≥ n₀), then F(u), F*(u), F_n(u) ≤ C.
*Proof.* For a small closed component γ let Ω_γ be the nodal domain inside γ that is adjacent to γ. Then λ₁(Ω_γ) = 1, so |Ω_γ| ≥ c by the Faber–Krahn inequality. Different γ have disjoint Ω_γ. ∎

**Lemma 3.3.** Let u be one of the following random functions on B:
 (i) g+w, w a deterministic function with ‖w‖_{C³} ≤ C; (ii) u_x, n ≥ n₀; (iii) g°+w, where g° = Σ_{k≠±1}a_kJ_{|k|}(r)e^{ikθ}, ‖w‖_{C³} ≤ C, ∇w(0) = 0.
Then P(u ∉ 𝓡_δ) ≤ Cδ^c, and P(|u(0)| < δ) ≤ Cδ.
*Proof.* ‖u‖_{C³} has Gaussian tails, so assume ‖u‖_{C³} ≤ δ^{−1/10}. If |u|+|∇u| < δ at some point, then |u|+|∇u| ≤ Cδ at a point of a net with ≤ Cδ^{−2.2} points and mesh δ^{1.1}. In (i), (ii) the vector (u,∇u)(y) has the covariance matrix diag(1,½,½) [for (ii) with respect to G_n], so its density is bounded and the probability is ≤ Cδ^{−2.2}δ³. In (iii) the density of (u,∇u)(y) is ≤ C|y|^{−2}: the modes 0 and 2 alone contribute to (u,∂_ru,r^{−1}∂_θu) a Gaussian vector MZ, Z standard, |det M| = 4(J₀J₂′+J₁J₂)J₂/r = r²/8·(1+O(r²)); this settles |y| ≤ r₁. For r₁ ≤ |y| ≤ R the vector (∇g(0),g(y),∇g(y)) is nondegenerate: otherwise i(α·ω)+(β+iγ·ω)e^{iω·y} = 0 for all unit vectors ω, hence for ω = (cos z,sin z), z ∈ ℂ, which is impossible for (α,β,γ) ≠ 0 by the growth for Im z → ±∞. So for |y| ≥ δ^{1/5} the probability is ≤ Cδ^{−2.2}δ³δ^{−2/5}. For |y| ≤ δ^{1/5}: |u(y)| ≥ |u(0)|−δ^{0.3} ≥ δ unless |u(0)| ≤ 2δ^{0.3}. ∎

For a random function u with coefficients (a_k) as in Lemma 3.3 let u^{[m]} arise when the a_k with |k| > m are replaced by independent copies. Let Ψ(u) = ¼(A₀²−|A₂|²)F*(u) for u = Σ_{k≠±1}A_kJ_{|k|}e^{ikθ}. Put **ϖ_m = min{1, (C/m)^{cm}}**, ϖ₀ = 1; this decays faster than every exponential.

**Lemma 3.4.** Let w = 0. Then ‖F(u)−F(u^{[m]})‖_{L²} ≤ Cη^{−1}ϖ_m in case (i), and the same holds for F_n in case (ii) and for Ψ in case (iii), m ≥ 2. So the conditional expectation of these functionals given a_k, |k| ≤ m, differs from them by ≤ Cη^{−1}ϖ_m in L².
*Proof.* By (2.2) and interior regularity E‖u−u^{[m]}‖_{C²(B)} ≤ CΣ_{k>m}(CR)^k/k! ≤ ε², ε = (C/m)^{m/2}. So ‖u−u^{[m]}‖_{C²} ≤ ε outside an event of probability ε. Take δ = ε^{1/(2C₀)} in Lemmas 3.1 and 3.3. The functionals are bounded (Lemma 3.2), and for Ψ use Hölder's inequality for the factor A₀²−|A₂|². For the last claim: E|H−E[H|·]|² ≤ E|H(u)−H(u^{[m]})|². ∎

## 4. The plane: ν_η(T) is an entire function

Distribute the weight of each component uniformly along it. By stationarity ν_η(T) = E_φE F(g+T cos(y₁+φ)). Let F^m = E[F(g)|a_k, |k| ≤ m], F^{−1} = 0, X_m = Σ_{|k|≤m}τ_ka_k ~ N(0,V_m), V_m = Σ_{|k|≤m}τ_k² ≤ 2m+1.

**Lemma 4.1.** ν_η extends to an entire even function of T, and for p ≤ 4 its coefficient of T^p is (1/p!)lim_mE_φE[F(g):X_m^p:].
*Proof.* If only the modes |k| ≤ m are shifted by Tτ_k, the mean is E[F e^{TX_m−T²V_m/2}] = E[F^me^{TX_m−T²V_m/2}] (Cameron–Martin in finite dimension), and by Lemmas 3.1–3.3 it tends to E F(g+T cos(y₁+φ)) as m → ∞. As the conditional mean of e^{TX_m−T²V_m/2} given the modes |k| ≤ m−1 is the same expression with m−1,
**(4.1)** ν_η(T) = Σ_{m≥0}E_φE[(F^m−F^{m−1})e^{TX_m−T²V_m/2}].
For complex T, ‖e^{TX_m−T²V_m/2}‖_{L²} = e^{|T|²V_m/2}, and ‖F^m−F^{m−1}‖_{L²} ≤ Cη^{−1}ϖ_{m−1}. So (4.1) converges locally uniformly in ℂ. Differentiate term by term. The function is even because φ → φ+π changes the sign of T. ∎

**Lemma 4.2.** The coefficient of T² is 0. *Hence the limit b_η exists for every η > 0, and* **(4.2)** b_η = (1/9)lim_mE_φE[F(g):X_m⁴:].
*Proof.* F is rotation invariant and rotations multiply a_k by e^{ikα}, so E[F:a_ka_l:] = 0 for k+l ≠ 0. As E_φτ_k² = ½, the coefficient is ¼Σ_kE[F(|a_k|²−1)]; the sum converges by Lemma 3.4. Since F(√(1+v)g) = F(g), the function v ↦ E F(√(1+v)g) is constant. On the other hand it is lim_mE[Fϱ_m(v)] = Σ_mE[(F^m−F^{m−1})ϱ_m(v)], where ϱ_m(v) is the density of the law of (√(1+v)a_k)_{|k|≤m} with respect to that of (a_k)_{|k|≤m}. For complex |v| ≤ ¼ the L² norm of ϱ_m(v) is ≤ C^{2m+1}, so we can differentiate term by term at v = 0. As ϱ_m′(0) = ½Σ_{|k|≤m}(|a_k|²−1), this gives Σ_kE[F(|a_k|²−1)] = 0. ∎

**Fourth chaos coefficients.** For k ∈ ℤ⁴ let c_k = (1/24)E[F(g)·conj(:a_{k₁}a_{k₂}a_{k₃}a_{k₄}:)], |k|_∞ = max|k_i|. Then c_k = 0 unless Σk_i = 0, and by Lemma 3.4 |c_k| ≤ Cη^{−1}ϖ_{|k|_∞−1}, since the conditional mean of the Wick product given the a_l, |l| < |k|_∞, is 0. For ε ∈ {±1}⁴ put
 ĉ(ε) = Σ_kc_kΠ_i(−iε_i)^{|k_i|}.
c_k is symmetric in k₁, …, k₄, so ĉ(ε) has the same value ĉ_res for the six ε with Σε_i = 0. By (2.1) E_φΠτ_{k_i} = 2^{−4}Σ_{Σε=0}Π(iε_i)^{|k_i|}. So (4.2) says b_η = (1/9)·24·Σ_kc_kE_φΠτ_{k_i} = (1/9)·24·(6/16)·ĉ_res:
**(4.3)** b_η = ĉ_res.

## 5. Proof of (b)

For n < n₀ there is nothing to prove, since N_η(f_n) ≤ C n² and h_n ∈ L². Let n ≥ n₀ and Φ_x = F_n(u_x). By the choice of κ_n
 N_η(f_n) = λ²∫_{𝕊²}Φ_xdσ(x), and h_n = λ²∫:a₀(x)⁴:dσ(x), as f_n(x) = a₀(x).
Let P_q be the projection to the chaos of order q, and c_k^{(n)} = (1/24)E[Φ_x·conj(:a_{k₁}(x)…a_{k₄}(x):)] for |k_i| ≤ n. This does not depend on x or on the frame in T_x𝕊².

**5.1.** |c_k^{(n)}| ≤ C_ηϖ_{|k|_∞−1}, and |c_k^{(n)}−c_k| ≤ C_ηn^{−c}. The first bound is Lemma 3.4. For the second use the same coefficients a_k for u_x and g. By (2.3) and (2.2) E‖u_x−g‖_{C²(B)} ≤ Cn^{−2}. Lemmas 3.1–3.3 with δ = n^{−c} give E|F_n(u_x)−F(g)|² ≤ C_ηn^{−c}.

**5.2 Orders 1, 2, 3, 5, ….** P_qN_η = 0 for odd q since N_η(−f) = N_η(f). P₂N_η = Σβ_{ij}:ξ_iξ_j:, where ξ_i are the coefficients of f_n in an orthonormal basis. N_η is invariant under rotations and the space of spherical harmonics of degree n is absolutely irreducible, so β = β₀·Id. And β₀ is a multiple of E[N_η(|ξ|²−E|ξ|²)] = 0, because N_η depends on ξ/|ξ| only, which is independent of |ξ|. So P₂N_η = 0 exactly.

**5.3 Lemma.** *Let ϑ = ∠(x,x′) ≤ π/2, r = λϑ ≥ r₀, and let the first axes of the frames at x and x′ be tangent to the geodesic from x to x′. Put α = (n+½)ϑ−π/4. There are absolute constants A, c₄ > 0 such that for |k|, |l| ≤ c₄log r*
**(5.1)** C_{kl} := E[a_k(x)·conj(a_l(x′))] = (2/(πn sin ϑ))^{1/2}·½Σ_{ε=±1}e^{iεα}(−iε)^{|k|}(iε)^{|l|}+O((1+|k|+|l|)^Ar^{−3/2}).
*Proof.* Let y = (τ,φ), y′ = (τ′,φ′) in polar coordinates in the two tangent planes, τ, τ′ ≤ r^{1/4}, and D = ∠(exp_x(y/λ),exp_{x′}(y′/λ)). Since the second derivatives of the distance are O(1/D), λD = λϑ+τ′cos φ′−τcos φ+O((τ+τ′)²/r). The classical formula P_n(cos D) = (2/(πn sin D))^{1/2}cos((n+½)D−π/4)+O((nD)^{−3/2}), C/n ≤ D ≤ 3π/4, gives
 E u_x(y)u_{x′}(y′) = P_n(cos D) = (2/(πn sin ϑ))^{1/2}cos(α+τ′cos φ′−τcos φ)+O((1+τ+τ′)²r^{−3/2}).
Take the Fourier coefficient with e^{−ikφ+ilφ′}. The left side becomes Θ_k(τ)Θ_l(τ′)C_{kl}. By (2.1) the main term on the right becomes the main term in (5.1) times J_{|k|}(τ)J_{|l|}(τ′). Choose τ = |k|, τ′ = |l|. We have J_k(k) ≥ c(1+k)^{−1/3}, and by (2.3) Θ_k(k)/J_k(k) = 1+O(n^{−1}) if c₄ is small, as r ≤ 2n. Divide. ∎

**5.4 Orders ≥ 6.** Let P_{≥6} = Σ_{q≥6}P_q, m(r) = ⌊c₄log r⌋, Φ_x^m = E[Φ_x|a_k(x), |k| ≤ m(r)]. By Lemma 3.4 ‖Φ_x−Φ_x^m‖_{L²} ≤ C_ηϖ_{m(r)} ≤ C_ηr^{−10}, because ϖ_m decays faster than exponentially. The maximal correlation ρ of the Gaussian vectors (a_k(x))_{|k|≤m(r)} and (a_l(x′))_{|l|≤m(r)} is at most the Hilbert–Schmidt norm of (C_{kl}), so ρ ≤ C(log r)^{C}r^{−1/2} by (5.1). For variables U, U′ in the L² spaces of these vectors without components of order < 6, |E UU′| ≤ ρ⁶‖U‖‖U′‖. Hence
 |E[P_{≥6}Φ_x·P_{≥6}Φ_{x′}]| ≤ C_η(r^{−10}+(log r)^Cr^{−3}) for r ≥ r₀, ϑ ≤ π/2.
For r ≤ r₀ use the bound C. The case ϑ > π/2 reduces to ϑ < π/2, since f_n(−p) = (−1)^nf_n(p) implies Φ_{−x} = Φ_x. So
 Var(P_{≥6}N_η) = λ⁴∬E[P_{≥6}Φ_xP_{≥6}Φ_{x′}]dσdσ ≤ C_ηλ⁴(n^{−2}+∫_{r₀/λ}^{π/2}(log λϑ)^C(λϑ)^{−3}ϑdϑ) ≤ C_ηn².

**5.5 Order 4.** Let G_x = P₄Φ_x−b_η:a₀(x)⁴:, so P₄N_η−b_ηh_n = λ²∫G_xdσ. G_x = Σ_kc_k^G:a_{k₁}(x)…a_{k₄}(x):, where c_k^G = c_k^{(n)}−b_η1_{k=0}. Let ĉ^G(ε) be defined as in Section 4. By 5.1 and (4.3) ĉ^G is bounded by C_η, and
**(5.2)** |ĉ^G_res| = |ĉ^{(n)}_res−b_η| ≤ Σ_{|k|_∞≤log n}C_ηn^{−c}+Σ_{|k|_∞>log n}C_ηϖ_{|k|_∞−1} ≤ C_ηn^{−c}.
Let r ≥ r₀, ϑ ≤ π/2. Then E[G_xG_{x′}] = 24Σ_{k,l}c_k^G·conj(c_l^G)Π_{i=1}^4C_{k_il_i}. The terms with |k|_∞ or |l|_∞ > c₄log r contribute O(C_ηr^{−10}). For the others insert (5.1); the sums converge since c^G decays faster than exponentially:
**(5.3)** E[G_xG_{x′}] = (6/(π²n²sin²ϑ))Σ_{ε∈{±1}⁴}|ĉ^G(ε)|²e^{iαΣε_i}+O_η(r^{−3}).
Integrate over x, x′ with the weight 8π²sin ϑdϑ, r₀/λ ≤ ϑ ≤ π/2. The six terms with Σε_i = 0 give ≤ C_ηn^{−2c}n^{−2}log n by (5.2). The others contain e^{±2iα} or e^{±4iα}, α = (n+½)ϑ−π/4, and by the second mean value theorem |∫e^{2iα}dϑ/sin ϑ| ≤ C/(n sin(r₀/λ)) ≤ C; they give O_η(n^{−2}). The error gives O_η(n^{−2}), and so does the region ϑ ≤ r₀/λ. So Var(P₄N_η−b_ηh_n) ≤ C_ηλ⁴n^{−2} ≤ C_ηn².

With 5.2 and 5.4: R_n = (P₄N_η−b_ηh_n)+P_{≥6}N_η satisfies E R_n² ≤ C_ηn². ∎

**5.6 The variance.** (5.3) with :a₀⁴: in place of G (all ĉ = 1; now the six resonant terms give the main part), or directly the formula for P_n, gives
 Var h_n = 24λ⁴∬P_n⁴ = 24λ⁴·8π²·∫₀^πP_n(cos ϑ)⁴sin ϑdϑ = 24λ⁴·8π²·(3log n/(π²n²)+O(n^{−2})) = 576n²log n+O(n²).
Cov(h_n,R_n) = Cov(h_n,P₄N_η−b_ηh_n) = λ⁴∬E[:a₀(x)⁴:G_{x′}]. As in (5.3) the integrand is (6/(π²n²sin²ϑ))Σ_ε conj(ĉ^G(ε))e^{iαΣε_i}+O_η(r^{−3}), and by (5.2) the resonant terms are O_η(n^{−c}r^{−2}). So **Cov(h_n,R_n) = O_η(n²)**, and
 Var N_η(f_n) = b_η²Var h_n+2b_ηCov(h_n,R_n)+Var R_n = 576b_η²n²log n+O_η(n²). ∎ **(b) is proved.**

## 6. Proof of (c)

Let b_η ≠ 0. By (b) it suffices to show h_n/√(Var h_n) → N(0,1). h_n is in the fourth chaos, so by the fourth moment theorem of Nualart and Peccati it suffices that the fourth cumulant κ₄(h_n) is o((Var h_n)²). κ₄(h_n) is λ⁸ times a sum over connected diagrams with four vertices of degree 4. In such a diagram the multiplicities of the edges are n₁₂ = n₃₄ = a, n₁₃ = n₂₄ = b, n₁₄ = n₂₃ = c, a+b+c = 4, at least two of them positive. Let P_{ij} = P_n(cos∠(x_i,x_j)); we use |P_n(cos ϑ)| ≤ min{1,(n sin ϑ)^{−1/2}}, ∫P_n²dσ = 4π/(2n+1), ∫|P_n|³dσ ≤ Cn^{−3/2}, ∬P_n⁴ ≤ Cn^{−2}log n.
- (3,1,0): ∫|P₁₂|³|P₃₄|³|P₁₃P₂₄| ≤ ½∫|P₁₂|³|P₃₄|³(P₁₃²+P₂₄²) ≤ C(n^{−3/2})²n^{−1} = Cn^{−4}.
- (2,2,0): ∫P₁₂²P₂₄²P₄₃²P₃₁² = tr 𝖪⁴ ≤ ‖𝖪‖²‖𝖪‖²_{HS} ≤ (C/n)²·Cn^{−2}log n, where 𝖪 has the kernel P_n(cos∠(x,x′))².
- (2,1,1): |P₁₃P₂₄P₁₄P₂₃| ≤ ½(P₁₃²P₂₄²+P₁₄²P₂₃²) reduces it to (2,2,0).
So κ₄(h_n) ≤ Cλ⁸n^{−4}log n ≤ Cn⁴log n, and κ₄(h_n)/(Var h_n)² ≤ C/log n → 0. ∎ **(c) is proved** once b_η ≠ 0, which is (a).

## 7. The geometry of nearly minimal ovals

Facts on J_k. For 0 < r ≤ j and k ≥ 1: 0.27(r/2)^k/k! ≤ J_k(r) ≤ (r/2)^k/k!, and r^{−k}J_k(r) is decreasing. J_{k+1}(j)/J_k(j) < 0.78 for k ≥ 2. Let
**(7.1)** w_k = (4π/J₁(j)²)·J_k(j)²·[(k+1)²/(2j)−J_{k+1}(j)/J_k(j)], k ≥ 2.
So ck²J_k(j)² ≤ w_k ≤ Ck²J_k(j)², c/k² ≤ w_{k+1}/w_k ≤ C/k², log w_k = −2k log k+O(k). The sequence is decreasing: w₂, w₃, … = 12.3, 5.54, 0.967, 0.0911, 0.00541, ….

**Lemma 7.1.** *There are absolute η₀, C with the following property. Let Δu+u = 0 in ℝ², let γ be a closed component of {u = 0} with ∇u ≠ 0 on γ, D = int γ, |γ| ≤ 2πj+η, η ≤ η₀. Put ε₁ = C√η. Then u has no zeros in D, say u > 0 there, and there is x₀ with B(x₀,j−ε₁) ⊂ D ⊂ B(x₀,j+ε₁). Let b_k be the coefficients of u in polar coordinates at x₀, so b₀ = u(x₀). Then*
 *(i) max_Du ≤ Cb₀, and u ≤ Cε₁b₀ on D∖B(x₀,j−Cε₁); (ii) |b_k|J_{|k|}(j−ε₁) ≤ Cε₁b₀ for k ≠ 0;*
 *(iii) u has exactly one critical point p₀ in B(x₀,j−¼), and |p₀−x₀| ≤ Cε₁. The coefficients a_k of u at p₀ satisfy a₀ = b₀(1+O(ε₁)), a₁ = 0, |a_k|J_k(j) ≤ C√η e^{C√ηk}|a₀| for k ≥ 2.*
*Proof.* u|_D ∈ H₀¹(D) and ∫_D|∇u|² = ∫_Du², so λ₁(D) ≤ 1 and |D| ≥ πj² by the Faber–Krahn inequality. Let D̂ be the convex hull of D. Then |∂D̂| ≤ |γ| ≤ 2πj+η and |D̂| ≥ |D| ≥ πj², so |∂D̂|²−4π|D̂| ≤ Cη. By Bonnesen's inequality for convex sets the left side is ≥ π²(R_out−R_in)², R_out and R_in the circumradius and the inradius of D̂. Since R_in ≤ |∂D̂|/(2π) and R_out ≥ (|D̂|/π)^{1/2} ≥ j, both are j+O(√η), and the centres of the two circles have distance ≤ R_out−R_in. This gives x₀ with B(x₀,j−C√η) ⊂ D̂ ⊂ B(x₀,j+C√η).
*D itself contains a disc B(x₀,j−C√η).* Let q ∈ D̂∖D, |q−x₀| < j−C√η. The component of D̂∖D that contains q is bounded by a chord [P₁,P₂] ⊂ ∂D̂ and an arc of γ from P₁ to P₂, and the arc has a point whose distance from the line P₁P₂ is ≥ t := dist(q,P₁P₂). So the arc is longer than the chord by at least (|P₁−P₂|²+4t²)^{1/2}−|P₁−P₂| ≥ ct². If we replace the arc by the chord, we get a closed curve with the same convex hull D̂, so its length is ≥ |∂D̂| ≥ (4π|D̂|)^{1/2} ≥ 2πj. Hence ct² ≤ |γ|−2πj ≤ η. The line P₁P₂ supports D̂, so t ≥ j−C√η−|q−x₀|, and |q−x₀| ≥ j−C√η with a larger C.
Next λ₂(D) ≥ λ₂(B(x₀,j+ε₁)) = (j_{1,1}/(j+ε₁))² > 1, so 1 = λ₁(D) and u has no zeros in D.
(i) Let M = max_Du = u(p) and W(y) = ((j+ε₁)²−|y−x₀|²)/4. As −Δu = u ≤ M = −Δ(MW) in D and u = 0 ≤ W on γ, we have u ≤ MW in D. So W(p) ≥ 1, |p−x₀| ≤ 1.4, and M ≤ Cb₀ by Harnack's inequality in B(x₀,j−ε₁). The second claim is u ≤ MW again. (ii) Take Fourier coefficients of u on the circle |y−x₀| = j−ε₁ and use (i). (iii) By (ii) and the facts on J_k, in B(x₀,j−⅛) u/b₀−J₀(|y−x₀|) is ≤ CΣ_{k≥1}ε₁((j−⅛)/(j−ε₁))^k ≤ Cε₁, so it is O(ε₁) in C³(B(x₀,j−¼)). There J₀(|y|) has exactly one critical point, and it is nondegenerate. This gives p₀ and a₀. The circle |y−p₀| = j−Cε₁ lies in B(x₀,j−ε₁) where 0 < u ≤ Cε₁b₀ by (i). So |a_k|J_k(j−Cε₁) ≤ Cε₁|a₀|, and J_k(j−Cε₁) ≥ (1−Cε₁)^kJ_k(j). ∎

**Lemma 7.2.** *Let 𝒮 be the event that for u = g° (see Lemma 3.3) there is γ as in Lemma 7.1 with 0 ∈ int γ but 0 ≠ p₀. Then P(𝒮) ≤ exp(−η^{−1/5}) for η ≤ η₀.*
*Proof.* On 𝒮 ∇u(0) = 0 and r′ = |x₀| ∈ [j−¼,j+ε₁]. The radial derivative at 0 with respect to x₀ gives b₀J₁(r′) ≤ Σ_{k≠0}|b_k||J′_{|k|}(r′)|. By Lemma 7.1 (ii) the k-th term is ≤ Cε₁b₀|k|((j+ε₁)/(j−ε₁))^{|k|}, so the terms with |k| ≤ k₂ := cη^{−1/4} give less than half of the left side. Hence for some k > k₂ |b_k| ≥ cb₀k^{−3}k!/1.3^k ≥ b₀k^{k/2}. So b₀ ≤ k^{−k/4} or |b_k| ≥ k^{k/4}. In the first case |u| ≤ Ck^{−k/4} on B(x₀,1), which contains a point p of the net ½ℤ²∩B(0,4). As Var g°(p) = 1−2J₁(|p|)² ≥ 0.3, this has probability ≤ Ck^{−k/4}. In the second case sup_{|y|≤k+3}|g°| ≥ J_k(k)k^{k/4} ≥ ck^{k/4−1/3}, which has probability ≤ Ck²exp(−ck^{k/2−1}). Sum over k > k₂. ∎

**Lemma 7.3.** *There are absolute c₀, C: let v = 2ReΣ_{k≥2}z_kJ_k(r)e^{ikθ} and ε′ = ‖v‖_{C³(B(0,j+1))} ≤ c₀. Then {J₀(r)+v = 0}∩B(0,j+½) is one closed curve γ₀ around 0, and | |γ₀|−2πj−Q | ≤ Cε′Q, where Q = Σ_{k≥2}w_k|z_k|².*
*Proof.* γ₀ is a graph r = j+ρ(θ), ‖ρ‖_{C²} ≤ Cε′. Let v₀(θ) = v(j,θ), v₁(θ) = ∂_rv(j,θ), J₁ = J₁(j). We have J₀(j) = 0, J₀′(j) = −J₁, J₀″(j) = J₁/j. The equation J₀(j+ρ)+v(j+ρ,θ) = 0 and its derivative give ‖ρ−v₀/J₁‖_{H¹} ≤ Cε′‖v₀‖_{H¹} and
 ρ = v₀/J₁+ρ²/(2j)+v₁ρ/J₁+O(ε′ρ²).
∫v₀dθ = 0, and ‖v₁‖_{L²} ≤ C‖v₀‖_{H¹} since |J_k′(j)| ≤ CkJ_k(j) for k ≥ 2. So ∫ρ = ∫(v₀²/(2jJ₁²)+v₀v₁/J₁²)+O(ε′‖v₀‖²_{H¹}). Moreover |γ₀| = ∫((j+ρ)²+ρ′²)^{1/2}dθ = 2πj+∫ρ+∫ρ′²/(2j)+O(ε′‖ρ′‖²_{L²}). Together
 |γ₀| = 2πj+(4π/J₁²)Σ_{k≥2}|z_k|²J_k(j)²[(1+k²)/(2j)+J_k′(j)/J_k(j)]+O(ε′‖v₀‖²_{H¹}).
As J_k′(j) = (k/j)J_k(j)−J_{k+1}(j), the sum is Q. The bracket in (7.1) is ≥ ck², so Q ≥ c‖v₀‖²_{H¹}. ∎

## 8. The Kac–Rice formula at the critical point

If γ is a closed nodal component on which ∇u ≠ 0, then ∇u is normal to γ, so it has index 1 along γ, and Σsgn det∇²u(p) = 1, sum over the critical points p in int γ (if they are nondegenerate). So the number of components weighted by χ_η(|γ|) equals Σ_{p: ∇u(p)=0}sgn(det∇²u(p))·Σ_{γ: p∈int γ}χ_η(|γ|), up to boundary terms. Apply the Kac–Rice formula with marks (for bounded continuous marks: Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Theorem 6.4; both sides are finite measures in the mark, so it holds for bounded Borel marks) to u = g+T cos(y₁+φ). In the coordinates of Section 2 at the critical point let A_k = a_k+Tτ_k. Then ∇u = (Re A₁,−Im A₁), det∇²u = ¼(A₀²−|A₂|²) if A₁ = 0, and the density of A₁ at 0 is π^{−1}e^{−T²τ₁²}. Hence, for a = (a_k)_{k≠±1},
**(8.1)** ν_η(T) = E_φ[π^{−1}e^{−T²τ₁²}E Ψ(a+Tτ)], Ψ(A) = ¼(A₀²−|A₂|²)F*(Σ_{k≠±1}A_kJ_{|k|}e^{ikθ}).
The proof of Lemma 4.1 applies to Ψ (Lemma 3.4 (iii)), with **X_m = Σ_{|k|≤m,k≠±1}τ_ka_k** and, as before, **V_m = Σ_{|k|≤m}τ_k²**, including k = ±1; now :X_m⁴: := X_m⁴−6X_m²V_m+3V_m². Cauchy's estimate on |T| = 1 for the terms with index > M gives for M ≥ 2
**(8.2)** b_η = (1/9π)E_φE[Ψ(a):X_M⁴:]+O(η^{−1}(C/M)^{cM}), ν_η(0) = π^{−1}E Ψ(a).

## 9. Reduction to the quadratic model

Let η be small, K = K(η) = max{k ≥ 2: w_k ≥ η}, m = 3K, M = K³. By Section 7 w_{K+1} < η ≤ w_K,
**(9.1)** log(1/η) = 2K log K+O(K), so K = (½+o(1))log(1/η)/loglog(1/η).
In particular C^K and every power of K are η^{−o(1)}. Let h(t) = χ_η(2πj+t), p_k = |a_k|², s = a₀²,
 Q_m = Σ_{k=2}^mw_kp_k/s, Ψ⁰ = ¼s·h(Q_m).
s, p₂, …, p_m are independent, p_k is exponential with mean 1, and s ~ χ²₁.

**9.1 Size of E Ψ⁰.** Restrict to 1 ≤ s ≤ 4, p_k ≤ η/(4Kw_k) for 2 ≤ k ≤ K, p_{K+1} ≤ ⅛, Σ_{K+2≤k≤m}w_kp_k ≤ η/8; the last event has probability ≥ ½, as w_{K+2} ≤ Cη/K². So
**(9.2)** E Ψ⁰ ≥ (CK)^{−K}Π_{k=2}^K(η/w_k) ≥ exp(−CK²log K).
For fixed s, P(Q_m ≤ t|s) is nondecreasing in s, and P(Q_m ≤ 4t|s) ≤ 4^mP(Q_m ≤ t|s) (substitute p_k → 4p_k). By monotonicity the part s < 1 is bounded by the part 1 ≤ s ≤ 2. So
**(9.3)** P(Q_m ≤ 2η) ≤ 4^mP(Q_m ≤ η/2) ≤ C4^mE[s1{Q_m ≤ η/2}] ≤ C4^mE Ψ⁰.

**9.2 Lemma.** *For small η, uniformly in φ: E[|Ψ−Ψ⁰|(1+|:X_M⁴:|)] ≤ η^{1/4}E Ψ⁰.*
*Proof.* Exceptional events: 𝓑₁ = {p_k > K³+k for some k ≠ 1 (p₀ := s)}, 𝓑₂ = 𝒮, 𝓑₃ = {|a₀| < η^{1/100}}∖𝒮.
*Off these events,* |Ψ−Ψ⁰| ≤ Csη^{2/5}1{Q_m ≤ 2η}. Let z_k = a_k/a₀. Suppose Ψ ≠ 0 or Q_m ≤ 2η. Then |z_k|J_k(j) ≤ C√η for 2 ≤ k ≤ 3K (Lemma 7.1 (iii), as off 𝒮 the point 0 is p₀; or w_k ≥ cJ_k(j)²), and |z_k| ≤ η^{−1/100}(K³+k)^{1/2} for k > 3K. With (2.2) and the facts on J_k the function v of Lemma 7.3 satisfies
 ‖v‖_{C³(B(0,j+1))} ≤ C√ηΣ_{k≤3K}((j+2)/j)^k+Cη^{−1/100}Σ_{k>3K}(K³+k)^{1/2}2.3^k/k! ≤ η^{1/2−o(1)}+η^{3/2−1/100−o(1)} ≤ η^{2/5},
because (C/K)^{3K} = η^{3/2−o(1)}. In the same way Σ_{k>3K}w_k|z_k|² ≤ η². So Lemma 7.3 gives a component γ₀ around 0 with |γ₀| = 2πj+Q_m(1+O(η^{2/5}))+O(η²). J₀+v has no zeros inside γ₀, and by Lemma 7.1 u has no zeros inside any component γ with |γ| ≤ 2πj+η; so there is no second such component around 0. If Q_m ≤ 2η, then F* = χ_η(|γ₀|) = h(Q_m)+O(η^{2/5}) and |a₂|²/s = O(η). If Q_m > 2η and Ψ ≠ 0, then |γ₀| > 2πj+η, so F* = 0, a contradiction; so Ψ = 0 = Ψ⁰ in this case.
*Main part.* Let q = K³. By Hölder's inequality and Gaussian moment bounds, for every event 𝒜 and P̄ ≥ max{P(𝒜), e^{−K³}},
**(9.4)** E[1_𝒜(1+s+|a₂|²)(1+|:X_M⁴:|)] ≤ P(𝒜)^{1−1/q}·(qM)^C ≤ e·K^CP̄.
With 𝒜 = {Q_m ≤ 2η} and (9.3), (9.2) the main part is ≤ η^{2/5}K^C4^{3K}E Ψ⁰ = η^{2/5−o(1)}E Ψ⁰.
*Exceptional part.* |Ψ|+Ψ⁰ ≤ C(s+|a₂|²). P(𝓑₁) ≤ Ce^{−K³/2} and P(𝓑₂) ≤ exp(−η^{−1/5}); with Hölder's inequality both contributions are ≤ e^{−K³/4} ≤ ηE Ψ⁰ by (9.2). On 𝓑₃∩{Ψ ≠ 0 or Ψ⁰ ≠ 0} we have p_k ≤ Cηs/J_k(j)² for 2 ≤ k ≤ K, by Lemma 7.1 (iii) or by the definition of Ψ⁰. By independence and (9.2) this event has probability at most
 E[1{s < η^{1/50}}Π_{k=2}^K(Cηs/J_k(j)²)] ≤ C^K(K!)²η^{(K−1)/50}Π_{k=2}^K(η/w_k) ≤ (CK)^{CK}η^{(K−1)/50}E Ψ⁰ ≤ e^{−cK²log K}E Ψ⁰.
Use (9.4) with P̄ = this bound + e^{−K³}. ∎

Since Ψ⁰ depends only on modes ≤ m, E[Ψ⁰:X_M⁴:] = E[Ψ⁰:X_m⁴:]. The error in (8.2) is ≤ e^{−K³} for M = K³. So with the probability measure dμ = Ψ⁰dP/E Ψ⁰
**(9.5)** 9b_η/ν_η(0) = (1+O(η^{1/4}))·(𝖬+O(η^{1/5})), 𝖬 = E_φE_μ:X_m⁴:.

## 10. The model

**10.1 An exact formula.** Under μ the phases of the a_k, 2 ≤ k ≤ m, are independent, uniform and independent of (s,p). Put p₁ = 0 and
 q₀ = s−1, q_k = 2(p_k−1), L_k = p_k²−4p_k+2 (1 ≤ k ≤ m).
Averaging over the phases,
 E e^{TX_m−T²V_m/2} = cosh(Tτ₀a₀)e^{−T²τ₀²/2}Π_{k=1}^mI₀(2Tτ_k√p_k)e^{−T²τ_k²},
 I₀(2Tτ√p)e^{−T²τ²} = 1+½T²τ²q+¼T⁴τ⁴L+O(T⁶).
Take the coefficient of T⁴ times 24. As E_φτ_k⁴ = ⅜ and E_φτ_k²τ_l² = ⅜ if k ≡ l mod 2, = ⅛ otherwise:
 𝖬 = E_μ[⅜(s²−6s+3)+(9/4)ΣL_k+(9/4)Σ_{k<l, k≡l}q_kq_l+¾Σ_{k<l, k≢l}q_kq_l], indices 0 ≤ k < l ≤ m.
*Scaling.* Ψ⁰ is homogeneous of degree 2 in (a₀,a₂,…,a_m). If the variances of a₀, a₂, …, a_m are multiplied by 1+t, E Ψ⁰ is multiplied by 1+t. Written with the density of the new law, and with p₁ = 0:
 E_μ[(1+t)^{−1/2}e^{st/(2(1+t))}Π_{k=1}^m(1+t)^{−1}e^{p_kt/(1+t)}] = 1 for |t| small
(the factor k = 1 is (1+t)^{−1}). Here (1+t)^{−1}e^{pt/(1+t)} = 1+½tq+½t²L+O(t³) and (1+t)^{−1/2}e^{st/(2(1+t))} = 1+½tq₀+⅛t²(s²−6s+3)+O(t³). The coefficients of t and t² give
**(10.1)** E_μ[q₀+Σ_{k=1}^mq_k] = 0, E_μ[⅜(s²−6s+3)+(3/2)ΣL_k+¾Σ_{0≤k<l≤m}q_kq_l] = 0.
Subtract the second identity from 𝖬:
**(10.2)** 𝖬 = ¾Σ_{k=1}^mE_μL_k+(3/2)Σ_{0≤k<l≤m, k≡l mod 2}E_μ[q_kq_l].
(The coefficient of T² is ¼E_μ[q₀+Σq_k] = 0, in agreement with Lemma 4.2. (10.2) holds for every weight that is homogeneous of degree 2 and depends only on s and the p_k, e.g. |s−p₂|; this gives 1.2.)

**10.2 Estimates.** Fix 0 < δ₀ < 1/10, K₋ = ⌊(1−δ₀)K⌋, K₊ = ⌈(1+δ₀)K⌉, and let K ≥ K(δ₀). The density of μ is proportional to s·h(Σw_kp_k/s), and h is nonincreasing, h = 1 on [0,η/2], h = 0 on [η,∞).
(A) *Given s and the other p_l, E_μ[p_k|·] ≤ 1, E_μ[p_k²|·] ≤ 2, and E_μ[p_kp_l|·] ≤ 1* for k ≠ l (Chebyshev's association inequality for product measures). So the conditional means of q_k, q_kq_l, L_k are bounded by 16 in modulus.
(B) *For 2 ≤ k ≤ K₋: p_k ≤ ηs/w_k ≤ e^{−K}s μ-almost surely,* since w_k ≥ (cK²)^{δ₀K−1}w_K ≥ e^Kη.
(C) *E_μs² ≤ CK².* The density of s is proportional to s^{1/2}e^{−s/2}H(s), H(s) = E[h(Σw_kp_k/s)] is nondecreasing, and H(ts) ≤ t^mH(s) for t ≥ 1. So for s ≥ s₁ := 12m the quotient of the densities at s and at s₁ is ≤ (s/s₁)^{m+1/2}e^{−(s−s₁)/2} ≤ e^{−(s−s₁)/4}, and on [s₁,s₁+1] the density is ≥ c times its value at s₁. Hence E_μs² ≤ s₁²+Cs₁².
(D) *For K₊ ≤ k ≤ m and 𝖦 ∈ {1, q₀}∪{q_l: l ≠ k}: |E_μ[𝖦q_k]|+|E_μL_k| ≤ e^{−K}.* Let y′ = Σ_{l≠k}w_lp_l/s. Since E q_k = 0 and p_k is independent of 𝖦, s, y′ under P,
 |E[s𝖦q_kh(y′+w_kp_k/s)]| = |E[s𝖦q_k(h(y′+w_kp_k/s)−h(y′))]| ≤ E[s|𝖦q_k|(2w_kp_k/(ηs))1{y′ ≤ η}] ≤ C(w_k/η)E[|𝖦|1{y′ ≤ η}],
and E[|𝖦|1{y′ ≤ η}] ≤ CE[(1+s)1{y′ ≤ η}] by association. As in (9.3), P(y′ ≤ η|s) ≤ 4^mP(y′ ≤ η/4|s) ≤ 2·4^mP(y′ ≤ η/4, p_k ≤ 1|s) ≤ 2·4^mP(Q_m ≤ η/2|s) if s ≥ 4w_k/η, and by monotonicity in s the smaller s do not matter. So E[(1+s)1{y′ ≤ η}] ≤ C4^mE[s1{Q_m ≤ η/2}] ≤ C4^mE Ψ⁰. Hence |E_μ[𝖦q_k]| ≤ C4^{3K}w_k/η ≤ C4^{3K}(C/K²)^{δ₀K−1} ≤ e^{−K}. The same for L_k, because E L_k = 0.

**10.3 Conclusion.** By (10.1), (A), (B), (C), (D), and q₁ = −2:
 E_μs = 1−Σ_{k=1}^mE_μq_k = 2K+O(δ₀K+1).
Now sum in (10.2). O(·) means a bound with an absolute constant.
- k = 0, l even, 2 ≤ l ≤ K₋: E_μ[q₀q_l] = −2E_μq₀+O(e^{−K}K²) = −4K+O(δ₀K+1). There are K/2+O(δ₀K+1) such l. Sum: −2K²+O(δ₀K²+K).
- 1 ≤ k < l ≤ K₋, k ≡ l: E_μ[q_kq_l] = 4+O(e^{−K}K²); there are K²/4+O(δ₀K²+K) such pairs. Sum: K²+O(δ₀K²+K).
- Pairs with an index in (K₋,K₊) and none ≥ K₊: there are O(δ₀K+1) such indices. By (A) and (C) each pair (0,l) contributes O(K) and every other pair O(1). Sum: O(δ₀K²+K).
- Pairs with an index ≥ K₊: ≤ 9K²e^{−K} by (D). And ΣE_μL_k = O(K).
So 𝖬 = (3/2)(−2K²+K²)+O(δ₀K²+K) = −(3/2)K²+O(δ₀K²+K). Since δ₀ is arbitrary, 𝖬 = −(3/2+o(1))K² as η → 0, and by (9.5)
**(10.3)** b_η = −(1/6+o(1))·K(η)²·ν_η(0), K(η) = (½+o(1))·log(1/η)/loglog(1/η) (η → 0).
In particular b_η < 0 and b_η ≤ −c(log(1/η)/loglog(1/η))²ν_η(0) for 0 < η ≤ η₀. ∎ **(a) is proved, and with it (c).**

## 11. Remarks

- *What is used.* Faber–Krahn, Bonnesen's inequality for convex sets, Harnack's inequality, the Kac–Rice formula with marks, the asymptotic formula for P_n, the fourth moment theorem. All other steps are proved here. The allowed results on "diameter" are not used.
- *All η.* Existence of b_η, (b), and (c) under the assumption b_η ≠ 0 hold for every η > 0. The sign for η that are not small is not proved. The numbers suggest b_η < 0 at least for η ≤ 2.
- *The cut-off* χ_η enters only through 0 ≤ χ_η ≤ 1, monotonicity, the Lipschitz constant C/η and the two intervals where it is 1 or 0.
- *Slow convergence.* In (10.3) K(η) is not close to its leading term for realistic η: for η = 10⁻²⁴ K = 17, but ½log(1/η)/loglog(1/η) = 6.9. So the constant c in (a) should not be read off from numbers.
- *Rate in (c).* The proof gives a distance O_η((log n)^{−1/2}) in total variation for h_n and O_η((log n)^{−1/2}) in L² for the remainder R_n/√(Var N_η).

## 12. Literature

Searched after the proofs were written (from 04:24 PT; arXiv, journal pages). No text from a copy of this repository appeared.

- *The statistic h_n.* Var h_n ~ 576n²log n and the central limit theorem are known: D. Marinucci, I. Wigman, *On nonlinear functionals of random spherical eigenfunctions*, Comm. Math. Phys. 327 (2014), 849–872, Theorem 1.1 (stated for even degrees). Section 6 gives a short direct proof for all degrees.
- *Local functionals dominated by the fourth chaos.* Nodal length: D. Marinucci, M. Rossi, I. Wigman, Ann. Inst. H. Poincaré Probab. Stat. 56 (2020), 374–390; the coefficient of ∫H₄(f_n) is −(1/4)(n(n+1)/2)^{1/2}/4!, in agreement with 1.2 (ii). Critical points: V. Cammarota, D. Marinucci, J. Theoret. Probab. 35 (2022), 2269–2303; the coefficient is −n(n+1)/(2³3²√3π) and the variance n²log n/(3³π²)+O(n²), in agreement with 1.2 (i).
- *Number of all nodal components.* F. Nazarov, M. Sodin, J. Math. Phys. 61 (2020), 123302: n^σ ≲ Var N(f_n) ≲ n^{4−2/15}. D. Beliaev, M. McAuley, S. Muirhead, arXiv:1908.10708: lower bounds for the plane wave at nonzero levels; arXiv:2205.09085: a central limit theorem for fields with fast decay of correlations, which does not cover f_n. So for the number of all components neither the order of the variance nor a limit law is known.
- *Size of components.* D. Beliaev, I. Wigman, Probab. Theory Related Fields 172 (2018), 453–492: law of large numbers for the areas of nodal domains; the limit law starts at the Faber–Krahn value πj². Fluctuations are not treated.
- I found no result on the fluctuations of the number of nodal components selected by length, area or diameter, and nothing on the sign of b_η. So Theorem 1 seems to be new. The tools for (b), (c) are standard in this field; the new point is (a).
- *Tools.* Bonnesen's inequality: R. Osserman, Amer. Math. Monthly 86 (1979), 1–29. Fourth moment theorem: D. Nualart, G. Peccati, Ann. Probab. 33 (2005), 177–193. Asymptotics of P_n: Szegő, *Orthogonal Polynomials*, Section 8.21.
