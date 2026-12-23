Curated by Paata Ivanisvili

# N112 / N113: the inequality (I) holds near ellipsoids, in every dimension n ≥ 3

**Target:** inequality (I) of `NOTE.md`, which contains Problems 5 and 8 of Busemann and Petty. **Constructor pass A3**, 22 December 2026.

**STATUS.** For arbitrary convex bodies (I) stays **OPEN**. **Proved here (Theorem G):** (I), with equality only for ellipsoids, for all origin-symmetric convex bodies in ℝⁿ, n ≥ 3, that are sufficiently close to an ellipsoid in the Banach–Mazur distance. No smoothness and no closeness of derivatives is assumed. The size of the neighbourhood is not explicit.

## Claims

**Notation.** S = S^{n−1}, σ the rotation invariant probability measure, 𝔼 the mean with respect to σ. For an origin-symmetric convex body K ⊂ ℝⁿ let h, ρ be the support and radial functions, A_K(u) = h(u)·vol_{n−1}(K∩u^⊥), w = log A_K. For almost every θ ∈ S let u(θ) be the outer normal at the boundary point ρ(θ)θ. Define two probability measures: 𝔼_ν g = 𝔼[g(u(θ))ρ(θ)ⁿ]/𝔼ρⁿ (cone measure of K, as a measure on normals), 𝔼_{ν°}g = 𝔼[g h^{−n}]/𝔼h^{−n} (cone measure of the polar body K°).

> **Theorem G.** Let n ≥ 3. There is ε_n > 0 with the following property. If K ⊂ ℝⁿ is an origin-symmetric convex body and 𝓔 ⊂ K ⊂ (1+ε_n)𝓔 for some ellipsoid 𝓔, then
>
> (I) 𝔼_{ν°}w ≥ 𝔼_νw,
>
> with equality only if K is an ellipsoid.
>
> **Corollary.** Let K be as in Theorem G, and suppose that dν = F(A_K)dν° with a nondecreasing function F ≥ 0 — or that A_K is constant. Then K is an ellipsoid. In particular Problems 5 and 8 have a positive answer in a neighbourhood of the ellipsoids.

For Problems 5 and 8 this is the theorem of Alfonseca, Nazarov, Ryabogin and Yaskin (arXiv:2101.08384). New are the inequality (I) near ellipsoids and the fact that one inequality gives both results.

*Proof of the Corollary.* If A_K is constant, there is equality in (I). If dν = F(A_K)dν°, then 𝔼_νw − 𝔼_{ν°}w = 𝔼_{ν°}[(w−𝔼_{ν°}w)(F(e^w)−F(e^{𝔼_{ν°}w}))] ≥ 0 because 𝔼_{ν°}F(A_K) = 1 and F is nondecreasing; so there is equality in (I). Problem 8 is the case F(A) = cA^{n+1}: the density of ν with respect to σ is a multiple of h·f_K, that of ν° a multiple of h^{−n}, and f_K = c(vol_{n−1}(K∩u^⊥))^{n+1} means hf_K = cA_K^{n+1}h^{−n}. ∎

## 1. Preparations

**1.1. Linear invariance.** For ξ ∈ ∂K° with direction u, ξ = u/h(u), one has A_K(u) = ∫_Kδ(⟨x,ξ⟩)dx. So for T ∈ GL(n) the function A_{TK} at T^{−t}ξ is |det T|·A_K at ξ, and the two measures, transported to ∂K°, are the normalized cone measure of K° and the image of the normalized cone measure of K under the normal map; both commute with linear maps. Hence 𝔼_{ν°}w − 𝔼_νw does not change if K is replaced by TK.

**1.2. Position.** Let 𝓔 = B, B ⊂ K ⊂ (1+ε)B. There is a symmetric matrix S with trace 0, |S| ≤ C_nε, such that log ρ_{e^SK} has no spherical harmonic part of degree 2. *Proof.* For bounded f put M[f] = 𝔼[f(θ)(θ⊗θ−n^{−1}Id)]. For |S| ≤ 1, log ρ_{e^SK} = log ρ_{e^SB}+O(ε) = −½log⟨θ,e^{−2S}θ⟩+O(ε) = ⟨θ,Sθ⟩+O(|S|²+ε), and M[⟨θ,Sθ⟩] = 2S/(n(n+2)). So the continuous map S ↦ S−½n(n+2)M[log ρ_{e^SK}] maps the ball {|S| ≤ C_nε} of the symmetric matrices with trace 0 into itself, if C_n is large and then ε is small. Brouwer's theorem gives a fixed point. ∎

**1.3. Setting.** By 1.1 and 1.2 it is enough to prove the following. *Let K_j be bodies with ρ_j → 1 uniformly, (log ρ_j)₂ = 0, not balls. Then 𝔼_{ν°}w − 𝔼_νw > 0 for all large j.* We omit the index j. Let

φ = log ρ, ψ = log h, δ = ψ−φ ≥ 0, e = 𝔼δ, D = 𝔼|∇φ|² > 0, ε = max(|φ|,|ψ|) → 0.

φ is even, φ−𝔼φ = Σ_{k≥4 even}φ_k. Put L_k = k(k+n−2), x_k = L_k‖φ_k‖², so D = Σx_k. N (even) and η ∈ (0,½) are parameters that are fixed later. C is a constant that depends on n only; o(1) is a quantity that tends to 0 as j → ∞ for fixed N and η. f_ℓ denotes the part of f of degrees 1,…,N, f_h = f−𝔼f−f_ℓ, D_ℓ = 𝔼|∇φ_ℓ|², D_h = D−D_ℓ.

𝖥f(u) is the mean of f over S∩u^⊥; it multiplies harmonics of degree k by λ_k, where λ_k = 0 for odd k, |λ_k| ≤ 1 decreases for even k and tends to 0 (n ≥ 3). Let m_k = (n−1)λ_k. Then m_k > 0 for k ≡ 0 mod 4, and for k ≡ 2 mod 4, k ≥ 6, m_k ≥ m₆ = −15/((n+1)(n+3)) ≥ −5/8. Let c_N = max_{k>N}|m_k|. We have

w = ψ+a+const, a = log 𝖥(ρ^{n−1}).

**1.4. Geometry.** Let α(θ) be the angle between θ and u(θ), t = tan α. Then t = |∇φ(θ)|, and u(θ) lies on the great circle through θ in the direction −∇φ(θ). As ρ(θ)cos α = h(u(θ)), cos α ≥ e^{−2ε}; so t² ≤ Cε, and

(1.1) ψ(u(θ)) = φ(θ) + log cos α(θ).

**1.5. Semiconcavity.** 1/ρ is the restriction of a norm, so along unit speed great circles g = 1/ρ satisfies g''+g ≥ 0. Together with |∇ρ| ≤ C this gives (ρ^{n−1})'' ≤ C along great circles and along all curves with |γ̇| ≤ 1, |∇_{γ̇}γ̇| ≤ 1. If u moves on a great circle with unit speed, S∩u^⊥ is moved by a rotation in a plane, and its points move on such curves. So 𝖥(ρ^{n−1})'' ≤ C and

(1.2) a'' ≤ C along unit speed great circles.

Moreover, with ‖·‖ the norm of L²(σ),

(1.3) ‖∇a−(n−1)∇𝖥φ‖ ≤ CεD^{1/2}, ‖(a−𝔼a)−(n−1)𝖥(φ−𝔼φ)‖ ≤ CεD^{1/2}.

[Let φ' = φ−𝔼φ and q = e^{(n−1)φ'}−1−(n−1)φ'. Then a = const+log(1+(n−1)𝖥φ'+𝖥q), ‖∇𝖥q‖ ≤ ‖∇q‖ ≤ Cε‖∇φ‖, ‖q‖ ≤ Cε‖φ'‖, and 𝖥φ', 𝖥q are O(ε) uniformly.]

## 2. The three parts

We split 𝔼_{ν°}w − 𝔼_νw = Z + T(ψ) + T(a), where with ω(θ) = ρ(θ)ⁿ/𝔼ρⁿ = 1+O(ε)

Z = 𝔼[w(h^{−n}/𝔼h^{−n} − ρⁿ/𝔼ρⁿ)], T(f) = 𝔼[ω(θ)(f(θ)−f(u(θ)))].

**Lemma 1.** Z ≥ −2nΣ_{4≤k≤N}(1+m_k)‖φ_k‖² − CN^{−2}D − o(1)(D+e).

*Proof.* With φ' = φ−𝔼φ, ψ' = ψ−𝔼ψ, w' = w−𝔼w, the bracket in Z has mean 0 and is −n(ψ'+φ') up to an error that is bounded in L² by Cε(‖ψ'‖+‖φ'‖). As 0 ≤ δ ≤ 2ε, ‖ψ'−φ'‖² ≤ 𝔼δ² ≤ 2εe. By (1.3), w' = φ'+(n−1)𝖥φ' up to an error O(ε^{1/2}(D+e)^{1/2}) in L². So Z = −2n𝔼[φ'(φ'+(n−1)𝖥φ')]+o(1)(D+e) = −2nΣ_{k≥4}(1+m_k)‖φ_k‖²+o(1)(D+e), and Σ_{k>N}‖φ_k‖² ≤ N^{−2}D. ∎

**Lemma 2.** T(ψ) ≥ (1−o(1))(e+½D), and e ≥ ½D_ℓ − o(1)D.

*Proof.* By (1.1) ψ(θ)−ψ(u(θ)) = δ(θ)+½log(1+t²), t² = |∇φ|² = O(ε); this gives the first claim. For the second let χ = φ_ℓ; its C³ norm is at most C(N)‖φ'‖ = o(1). For all u, with v = exp_u∇χ(u), h(u) ≥ ρ(v)⟨v,u⟩, so ψ(u) ≥ φ(v)+log cos|∇χ(u)|. The map u ↦ v is a diffeomorphism; the Jacobian of its inverse is 1−Δχ+r with max|r| ≤ C‖χ‖²_{C³} ≤ C(N)‖φ'‖². As this Jacobian has the mean 1, 𝔼φ(v)−𝔼φ = 𝔼[φ'(−Δχ+r)] = 𝔼⟨∇φ,∇χ⟩+o(1)D = D_ℓ+o(1)D, and e = 𝔼ψ−𝔼φ ≥ D_ℓ−½D_ℓ−o(1)D. ∎

**Lemma 3.** T(a) ≥ Σ_{4≤k≤N}m_kx_k − [C(n,η)c_N + Cη²]D − o(1)D.

*Proof.* T(a) = T(a_ℓ)+T(a_h).

*(i) Low degrees.* The C³ norm of a_ℓ is o(1). So a_ℓ(u(θ))−a_ℓ(θ) = −(α/t)⟨∇a_ℓ,∇φ⟩+o(1)α², α/t = 1+O(ε), and T(a_ℓ) = 𝔼⟨∇a_ℓ,∇φ⟩−o(1)D. [Here ‖∇a_ℓ‖ ≤ ‖∇a‖ ≤ CD^{1/2} by (1.3).] Again by (1.3), 𝔼⟨∇a_ℓ,∇φ⟩ = 𝔼⟨∇a,∇φ_ℓ⟩ = Σ_{k≤N}m_kx_k+o(1)D.

*(ii) The interpolation.* Put û(θ) = u(θ)/cos α(θ) = θ+p(θ), p ⊥ θ, |p| = t; y_s = θ+s p(θ) and θ_s = y_s/|y_s|, 0 ≤ s ≤ 1. The point θ_s runs on the great circle from θ to θ₁ = u(θ) with a speed ≤ t, and the distance from θ_{1−η} to θ₁ is ≤ ηt.

*Claim.* If j is large (depending on η), then |θ_s−θ'_s| ≥ ½(1−s)|θ−θ'| for 0 ≤ s ≤ 1−η and all θ, θ' where the normal is defined. Consequently 𝔼f(θ_s) ≤ (2/(1−s))^{n−1}𝔼f for f ≥ 0.

Proof of the claim. If |θ−θ'| ≥ η³, this is clear, because |θ_s−θ| ≤ t = o(1). Let |θ−θ'| ≤ η³. Put P = ⟨θ,û'⟩, Q = ⟨θ',û⟩. By the definition of the support function ρ⟨θ,u'⟩ ≤ h(u') = ρ'cos α' and ρ'⟨θ',u⟩ ≤ ρcos α, so PQ ≤ 1. Further P−Q = ⟨θ,p'⟩−⟨θ',p⟩ = ⟨θ−θ',p+p'⟩, so |P−Q| ≤ 2(Cε)^{1/2}|θ−θ'|, and P, Q are close to 1. So P+Q = 2(PQ)^{1/2}+(P^{1/2}−Q^{1/2})² ≤ 2+Cε|θ−θ'|², and

⟨θ−θ',û−û'⟩ = 2−P−Q ≥ −Cε|θ−θ'|².

With y_s = (1−s)θ+sû we get |y_s−y'_s|² ≥ (1−s)²|θ−θ'|²−2s(1−s)Cε|θ−θ'|² ≥ (1−s)²(1−o(1))|θ−θ'|², as 1−s ≥ η. The component of y_s−y'_s in the direction θ is (1−s)⟨θ−θ',θ⟩+s(1−P) = O(|θ−θ'|²)+O(ε^{1/2}|θ−θ'|), since 1−P = ½|θ−θ'|²−⟨θ−θ',p'⟩; this is at most (Cη³+o(1))|θ−θ'|, which is small compared with (1−s)|θ−θ'| ≥ η|θ−θ'| (we may assume that η is smaller than a constant depending on n). The segment between y_s and y'_s stays at the distance O(ε^{1/2}+η³) from θ, and there the derivative of y ↦ y/|y| is Id−θ⊗θ up to an error O(ε^{1/2}+η³). So |θ_s−θ'_s| ≥ (1−Cη³−o(1))|y_s−y'_s| − |⟨y_s−y'_s,θ⟩| ≥ ½(1−s)|θ−θ'|. This proves the first statement; the second one follows, because σ is a multiple of the (n−1)-dimensional Hausdorff measure.

*(iii) High degrees.* a_h is Lipschitz, and by (1.2) a_h'' ≤ C+o(1) along great circles. By the claim, for almost every s ∈ (0,1−η] the function a_h is differentiable at θ_s for almost every θ. So

𝔼[ω|a_h(θ_{1−η})−a_h(θ)|] ≤ 2∫₀^{1−η}𝔼[|∇a_h(θ_s)|t]ds ≤ 2∫₀^{1−η}(2/(1−s))^{(n−1)/2}ds·‖∇a_h‖D^{1/2},

and by the one-sided bound for the second derivative (for almost every η, which is no restriction)

𝔼[ω(a_h(u(θ))−a_h(θ_{1−η}))] ≤ 2𝔼[|∇a_h(θ_{1−η})|ηt]+Cη²𝔼t² ≤ 2η(2/η)^{(n−1)/2}‖∇a_h‖D^{1/2}+Cη²D.

By (1.3) ‖∇a_h‖ ≤ c_ND_h^{1/2}+CεD^{1/2} ≤ (c_N+o(1))D^{1/2}. So −T(a_h) ≤ C(n,η)(c_N+o(1))D+Cη²D. ∎

## 3. End of the proof

By Lemmas 1–3, for every κ ∈ (0,1), writing e = (1−κ)e+κe and using the lower bound for e in the first part,

𝔼_{ν°}w − 𝔼_νw ≥ ½D + ½(1−κ)D_ℓ + Σ_{4≤k≤N}m_kx_k − 2nΣ_{4≤k≤N}(1+m_k)‖φ_k‖² + κe − [C(n,η)c_N+Cη²+CN^{−2}]D − o(1)(D+e)

= ½D_h + Σ_{4≤k≤N}[(1+m_k)(1−2n/L_k) − κ/2]x_k + κe − [C(n,η)c_N+Cη²+CN^{−2}]D − o(1)(D+e),

because D = D_h+Σ_{k≤N}x_k. For k ≥ 4 we have 1+m_k ≥ 3/8 and 1−2n/L_k ≥ 1−2n/(4(n+2)) ≥ ½. Take κ = 1/8; then the sum is at least ⅛D_ℓ. Now choose first η such that Cη² ≤ 1/64, then N such that C(n,η)c_N+CN^{−2} ≤ 1/64. For all large j

𝔼_{ν°}w − 𝔼_νw ≥ (⅛−1/32)D + ⅛e − o(1)(D+e) ≥ (1/16)(D+e) > 0. ∎

## 4. Remarks

1. In the quadratic form at the ball the coefficient of ‖φ_k‖² is (L_k−2n)(1+m_k), as in the note of the coordinator; it vanishes for k = 2 (ellipsoids) and is positive for all even k ≥ 4. The content of Theorem G is that this survives when only ρ, and not its derivatives, is close to a constant. The point is Lemma 3 (iii): polytopes close to the ball have second derivatives of order one, and there the high degrees of a are controlled by the one-sided bound a'' ≤ C near the end of the segment and by the bounded density of the interpolated map before.
2. *Check with n = 2.* There (I) has equality for all Radon curves, so the theorem must fail; indeed m₆ = −1 for n = 2, so 1+m₆ = 0, and λ_k does not tend to 0.
3. The same proof gives 𝔼_{ν°}log h ≥ 𝔼_νlog h near the ball, if log ρ has no part of degree 2 (put a = 0).
4. An explicit ε_n is possible in principle but small. For Problem 5 in ℝ³ Theorem F of `constructor_A2.md` gives the explicit neighbourhood 1.001.

## 5. Steps that an auditor should attack

1. The sign and direction in 1.4: u(θ) lies in the direction −∇φ(θ).
2. Lemma 2: the lower bound for e (test points v = exp_u∇χ(u)), in particular the remainder r of the Jacobian.
3. The claim in Lemma 3 (ii): PQ ≤ 1, the size of P−Q, and the passage from y_s to θ_s.
4. Lemma 3 (iii): differentiability along the segments, the direction of the one-sided inequality, integrability in s.
5. Lemma 1: replacing ψ' by φ' at the price o(1)(D+e).
6. The order of the choices η, N, j.
