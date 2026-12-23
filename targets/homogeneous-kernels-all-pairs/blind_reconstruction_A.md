Curated by Paata Ivanisvili

# Blind reconstruction A — target `homogeneous-kernels-all-pairs` (N056)

Final version, 22 December 2026, 08:29 PT. **Level 1:** of the target folder only `blind_statements_A.md` (md5 08162e0979b84ae3813785b5e02f1840) was opened; the hints were not opened. The proofs in Sections 1–5 were saved at 08:21 PT, before any search in the literature; Section 7 was added afterwards. Earlier exposure of the author to related texts: Section 9.

## 0. Verdicts

| Statement | Verdict | Remarks |
|---|---|---|
| Theorem 1 | **VALID** | complete proof |
| Theorem 2 | **VALID** | complete proof; for 1 < s ≤ 3 one can take D = 1 |
| Proposition 4 | **VALID** | complete proof; a quantitative form is in Section 5, Remark |
| Proposition 3 | no verdict | it is named in the task, but the statements file does not contain it. Proposition A in Section 3 is the intermediate result of my proof; it holds for all real 1 < s < d |

No correction of a statement is needed. The non-integrality of s is used only in (I5).

**Imports.** Sections 1–5 use (I1)–(I5), (N1), (N2) as stated. Section 7 proves (I1)–(I4), (N1), (N2) in the cases that are used, and replaces (I5) by a published theorem (Jaye–Nazarov–Tolsa 2018, Theorem 3.1). So the results do not depend on any unpublished import.

**Idea.** Take σ with 1 < σ ≤ min(s,3) and multiply the positive form B^(σ) by the power (2Δ)^{−(s−σ)} of the area Δ of the triangle x, y, z. This factor is *symmetric* in the three points, and at each vertex v it is (ℓ_vℓ'_v)^{−(s−σ)}(1−cos²θ_v)^{−(s−σ)/2}, a *positive definite* kernel. So positivity is preserved, the order becomes s, and the sum over the vertices is 2(σ−1)Σ_v(ℓ_vℓ'_v)^{−s}g(cos θ_v) with the *odd* function g(c) = c(1−c²)^{−(s−σ)/2}. Odd functions of the angle are exactly what homogeneous kernels control. The singularity on collinear triples is integrable for measures of growth s, because s−σ < s−1.

## 1. Notation and the form B_x

For three points that are not collinear: p = |x−y|, q = |x−z|, r = |y−z|; the sides at x are p, q, at y they are p, r, at z they are q, r; θ_x, θ_y, θ_z are the angles, Δ is the area. So
 2Δ = pq sin θ_x = pr sin θ_y = qr sin θ_z, sin θ_z/p = sin θ_y/q = sin θ_x/r. (1.1)
Fix σ with 1 < σ ≤ min(s,3), for instance σ = min(s,3), and put
 γ = s−σ ∈ [0,s−1), h(c) = (1−c²)^{−γ/2} = Σ_{j≥0}η_jc^{2j}, η_j = (γ/2)_j/j! ≥ 0, η_0 = 1, g(c) = c·h(c),
 B_x(y,z) = B^(σ)_x(y,z)(2Δ)^{−γ}.
Then d > σ, so (I3) can be used. By (1.1)
 B_x(y,z) = B^(σ)_x(y,z)p^{−γ}q^{−γ}h(cos θ_x), (1.2)
and by (I1), since 2Δ = ℓ_vℓ'_v sin θ_v for every vertex and σ+γ = s,
 B_x(y,z)+B_y(x,z)+B_z(x,y) = 2(σ−1)Σ_v(ℓ_vℓ'_v)^{−s}g(cos θ_v). (1.3)
For b ≥ 0 let G_v^{(b)} = (ℓ_vℓ'_v)^{−s}min(ℓ_v/ℓ'_v,ℓ'_v/ℓ_v)(sin θ_v)^{−b}.

**(1.4)** |B_x(y,z)| ≤ C(G_x^{(γ)}+G_y^{(γ)}).
*Proof.* If p/q ∉ [1/e,e], (I2) gives |B_x| ≤ C(pq)^{−σ}min(p/q,q/p)(pq sin θ_x)^{−γ} = CG_x^{(γ)}. If p/q ∈ [1/e,e], (I2) and 2Δ = pr sin θ_y give
 |B_x| ≤ Cp^{−σ−1}r^{1−σ}(pr sin θ_y)^{−γ} = Cp^{−s−1}r^{1−s}(sin θ_y)^{−γ} = C(pr)^{−s}(r/p)(sin θ_y)^{−γ}, (1.5)
and r ≤ (1+e)p, so r/p ≤ (1+e)²min(r/p,p/r). ∎

C denotes constants that depend on d and s only (σ is fixed as a function of s); other dependence is indicated. **In Sections 2 and 3 ν is a finite measure with compact support and growth 1**, M = ν(ℝ^d), θ = θ_ν ≤ 1, and W_ε = W_ε(ν) = ∫∫_ε^∞θ(x,r)²(dr/r)dν(x). W_ε < ∞, because θ(x,r) ≤ Mr^{−s}.

## 2. Five lemmas

**Lemma 1.** (i) ν(L) = 0 for every line L; so ν³-almost all triples are not collinear. (ii) Let 0 ≤ b < s−1 and ε > 0. Then ∭_{p>ε,q>ε}G_x^{(b)}dν³ ≤ C_b(W_ε+M).

*Proof.* (i) L∩B(w,ρ) is covered by Cρ/u balls of radius u < ρ, so its measure is at most C(ρ/u)u^s → 0 as u → 0, since s > 1. The set {x = y} is null for the same reason.

(ii) For integers i, k and n ≥ 0 let Z(i,k,n) be the ν³-measure of the set of triples with 2^i ≤ p < 2^{i+1}, 2^k ≤ q < 2^{k+1}, sin θ_x ≤ 2^{−n}. With a constant C_0 = C_0(d) ≥ 2 let E_{i,n} = ∫θ(y,C_02^{i−n})θ(y,C_02^i)dν(y). *Claim:*
 Z(i,k,n) ≤ C2^{−n(s−1)}2^{(i+k)s}(E_{i,n}E_{k,n})^{1/2}. (2.1)
Fix x. Let S run through the dyadic cubes of side 2^{i−n} that meet {2^i ≤ |y−x| < 2^{i+1}}, and T through the dyadic cubes of side 2^{k−n} that meet {2^k ≤ |z−x| < 2^{k+1}}. Write S ~ T if there are y ∈ S, z ∈ T in these shells with sin θ_x ≤ 2^{−n}. The directions from x to the points of S in the shell differ by at most C2^{−n}; so all T with T ~ S lie in the C2^{k−n}-neighbourhood of one segment of length C2^k, and their number is at most C2^n. In the same way each T has at most C2^n partners S. By the Cauchy–Schwarz inequality Σ_{S~T}ν(S)ν(T) ≤ C2^n(Σ_Sν(S)²)^{1/2}(Σ_Tν(T)²)^{1/2}. Integrate over x and use the Cauchy–Schwarz inequality again. If S meets the shell around x and y ∈ S, then |x−y| < C_02^i and ν(S) ≤ ν(B(y,C_02^{i−n})). So
 ∫Σ_Sν(S)²dν(x) ≤ ∫ν(B(y,C_02^{i−n}))ν(B(y,C_02^i))dν(y) = C2^{(2i−n)s}E_{i,n},
and the same holds for T. This gives (2.1), as 2^n·2^{(2i−n)s/2}·2^{(2k−n)s/2} = 2^{−n(s−1)}2^{(i+k)s}.

Let i_0 be the integer with 2^{i_0} ≤ ε < 2^{i_0+1}. *Claim:* Σ_{i≥i_0}E_{i,n} ≤ C(W_ε+nM). (2.2) Indeed θ(y,ϱ)² ≤ C∫_ϱ^{2ϱ}θ(y,r)²dr/r. If C_02^{i−n} ≥ ε, then E_{i,n} ≤ ½∫(θ(y,C_02^{i−n})²+θ(y,C_02^i)²)dν, and the sum over these i is at most CW_ε. The other i satisfy i_0 ≤ i < i_0+n, and E_{i,n} ≤ M for them.
On the set with 2^{−n−1} < sin θ_x ≤ 2^{−n} we have G_x^{(b)} ≤ 2·2^{−(i+k)s}2^{−|i−k|}2^{(n+1)b}. So the integral in (ii) is at most
 C_bΣ_{n≥0}2^{nb}2^{−n(s−1)}Σ_{i,k≥i_0}2^{−|i−k|}(E_{i,n}E_{k,n})^{1/2} ≤ C_bΣ_{n≥0}2^{−n(s−1−b)}(W_ε+nM) ≤ C_b(W_ε+M). ∎

**Lemma 2.** ∭_{p>ε,q>ε,r≤ε}|B_x|dν³ ≤ CM and ∭_{p>ε,q>ε,r≤ε}(pq)^{−s}dν³ ≤ CM.

*Proof.* On this set p < 2q and q < 2p, so (1.5) holds: |B_x| ≤ Cp^{−s−1}r^{1−s}(sin θ_y)^{−γ}. Fix x ≠ y and let L be the line through them; sin θ_y = dist(z,L)/r. For ϱ > 0 the set {z : |z−y| ≤ ϱ, dist(z,L) ≤ 2^{−n}ϱ} is covered by C2^n balls of radius 2^{−n}ϱ, so its measure is ≤ C2^{−n(s−1)}ϱ^s. As γ < s−1, ∫_{ϱ/2<r≤ϱ}(sin θ_y)^{−γ}dν(z) ≤ CΣ_n2^{nγ}2^{−n(s−1)}ϱ^s ≤ Cϱ^s. Summation over ϱ = 2^{−i}ε gives ∫_{r≤ε}r^{1−s}(sin θ_y)^{−γ}dν(z) ≤ Cε. Finally ∬_{p>ε}εp^{−s−1}dν(y)dν(x) ≤ CΣ_{i≥0}ε(2^iε)^{−s−1}(2^{i+1}ε)^sM ≤ CM. For the second integral use (pq)^{−s} ≤ 2^sp^{−2s} and ν({z : |z−y| ≤ ε}) ≤ Cε^s. ∎

**Lemma 3 (cancellation).** For an odd function f ∈ C¹((−1,1)) let F(θ) = f(cos θ) and, for 0 ≤ b ≤ s−1, ‖f‖_b = sup_{0<θ<π}(|F(θ)|(sin θ)^b+|F′(θ)|(sin θ)^{b+1}). Then for every triangle
 |Σ_v(ℓ_vℓ'_v)^{−s}f(cos θ_v)| ≤ C‖f‖_bΣ_vG_v^{(b)}.

*Proof.* Let ‖f‖_b = 1. Both sides are symmetric in the vertices, so let p be the shortest side. If 4p ≥ max(q,r), each term on the left is at most 4G_v^{(b)}. Let 4p < max(q,r). As |q−r| ≤ p, we have 3/4 ≤ q/r ≤ 4/3. By (1.1) sin θ_z = (p/r)sin θ_x, and θ_z ≤ π/3, so θ_z ≤ (π/2)(p/r)sin θ_x. Since θ_y = π−θ_x−θ_z and f is odd, f(cos θ_y) = −F(θ_x+θ_z). So the terms with the vertices x and y add up to
 (pq)^{−s}[F(θ_x)−F(θ_x+θ_z)]+[(pq)^{−s}−(pr)^{−s}]F(θ_x+θ_z).
By (1.1) sin(θ_x+θ_z) = sin θ_y = (q/r)sin θ_x ≥ (3/4)sin θ_x; since the sine is concave on [0,π], sin θ ≥ (3/4)sin θ_x on [θ_x,θ_x+θ_z]. Hence |F(θ_x)−F(θ_x+θ_z)| ≤ θ_zsup|F′| ≤ C(p/q)(sin θ_x)^{−b}, and |(pq)^{−s}−(pr)^{−s}| ≤ C(pq)^{−s}(p/q). So these two terms are at most CG_x^{(b)}. The term with the vertex z is at most (qr)^{−s}((p/r)sin θ_x)^{−b} ≤ C(pq)^{−s}(p/q)^{s−b}(sin θ_x)^{−b} ≤ CG_x^{(b)}, because s−b ≥ 1. ∎

**Lemma 4.** Let γ < b. For every κ > 0 there is an odd polynomial P with ‖g−P‖_b ≤ κ. (If γ = 0, then P = g = c works.)

*Proof.* For 0 < η ≤ 1 let g_η(c) = c(1+η−c²)^{−γ/2}, G(θ) = g(cos θ) = cos θ(sin θ)^{−γ}, G_η(θ) = g_η(cos θ) = cos θ(η+sin²θ)^{−γ/2}. By differentiation |G|, |G_η| ≤ (sin θ)^{−γ} and |G′|, |G_η′| ≤ (1+γ)(sin θ)^{−γ−1}. So (sin θ)^b|G−G_η| and (sin θ)^{b+1}|G′−G_η′| are at most C(sin θ)^{b−γ}, small near 0 and π uniformly in η; on compact subsets of (0,π) they tend to 0 uniformly as η → 0. So ‖g−g_η‖_b → 0. Now g_η is odd and smooth on [−1,1]. Approximate the even function g_η′ uniformly on [−1,1] by even polynomials and integrate from 0: this gives odd polynomials P_n → g_η in C¹([−1,1]). Since |(f(cos θ))′| ≤ |f′(cos θ)|sin θ, we have ‖f‖_b ≤ ‖f‖_∞+‖f′‖_∞ for f ∈ C¹([−1,1]). ∎

**Lemma 5 ((I3) for singular measures).** Let x ∈ ℝ^d, ε > 0, let λ_0 be a finite measure with compact support in {|y−x| ≥ ε} and λ_0(B(w,ϱ)) ≤ C_1ϱ^s for all w, ϱ. Let λ = fλ_0 with f bounded, real and continuous on ℝ^d∖{x}. Then ∬|B^(σ)_x|d|λ|d|λ| < ∞ and
 ∬B^(σ)_x(y,z)dλ(y)dλ(z) ≥ Σ_{l,m}∫_ℝb_l^(σ)(τ)|∫|y−x|^{−σ−iτ}Y_{lm}((y−x)/|y−x|)dλ(y)|²dτ ≥ 0.

*Proof.* Let χ_u ≥ 0 be smooth, supported in B(0,u), ∫χ_u = 1, u ≤ ε/2. Then λ_u = λ∗χ_u has a bounded density with compact support, the measures |λ_u| ≤ |λ|∗χ_u live on a fixed compact subset H of {|y−x| ≥ ε/2}, and |λ|∗χ_u(B(w,ϱ)) ≤ C_2ϱ^s. By (I2) |B^(σ)_x(y,z)| ≤ C(H)(1+|y−z|^{1−σ}) for y, z ∈ H. As s+1−σ > 0, the integral of |B^(σ)_x| over {|y−z| < ϱ} with respect to |λ_u|⊗|λ_u| is at most C(ϱ^s+ϱ^{s+1−σ}), uniformly in u; the same is true for |λ|⊗|λ|. Away from the diagonal B^(σ)_x is continuous on H×H, and λ_u⊗λ_u → λ⊗λ weakly. So ∬B^(σ)_xdλ_udλ_u → ∬B^(σ)_xdλdλ as u → 0. By (I3) the left side is at least the sum over finitely many (l,m) of the integrals over |τ| ≤ T for λ_u; these converge to those for λ, because the functions |y−x|^{−σ−iτ}Y_{lm}, |τ| ≤ T, are uniformly bounded and equicontinuous on H. Let T and the set of the (l,m) increase. ∎

## 3. Proof of Theorem 2

**Proposition A.** Let 1 < s < d be real (integers are allowed). Let φ_1,…,φ_N ∈ C_c^∞(0,∞), Y_1,…,Y_N real spherical harmonics of degrees l_1,…,l_N, ∫_0^∞φ_jt^{s−1}dt = 0 if l_j ≠ 1, and let 0 < ϱ_0 ≤ 1 be such that supp φ_j ⊂ (ϱ_0,∞) for all j. For every κ > 0 there are an integer D and a constant C_κ, depending on d, s, κ and the φ_j, Y_j only, such that for ν as above, every δ > 0 and ε = ϱ_0δ
 Σ_j∫∫_δ^∞|V_t^jν|²(dt/t)dν ≤ κW_δ(ν)+C_κ(M+Σ_{l≤D odd}Σ_m∫|T_{K_{lm},ε}ν|²dν).

*Proof.* Let 𝔄 = ∭_{p>ε,q>ε}B_x(y,z)dν³. By (1.4), Lemma 1 (with b = γ < s−1), Lemma 2 and the symmetry of ν³ on {p,q,r > ε}, the integral converges absolutely.

*Upper bound.* By Lemma 2, |𝔄−𝔖| ≤ CM with 𝔖 = ∭_{p,q,r>ε}B_xdν³. The domain of 𝔖 is symmetric, so by (1.3)
 𝔖 = (2(σ−1)/3)∭_{p,q,r>ε}Σ_v(ℓ_vℓ'_v)^{−s}g(cos θ_v)dν³.
Put b = (γ+s−1)/2, so γ < b < s−1. Let P be an odd polynomial of degree at most D and f = g−P. By Lemma 3, Lemma 1 and symmetry the part of 𝔖 with f is at most C‖f‖_b(W_ε+M) in modulus. In the part with P the integrand is bounded, so by symmetry and Lemma 2 it is 2(σ−1)∭_{p>ε,q>ε}(pq)^{−s}P(cos θ_x)dν³+O(‖P‖_∞M). Write P = Σ_{l≤D odd}π_lP_l with the Gegenbauer polynomials. By the addition theorem (N(l)/|S|)P_l(ω·ω′) = Σ_mY_{lm}(ω)Y_{lm}(ω′), and cos θ_x is the product of the unit vectors (x−y)/p and (x−z)/q; so
 ∭_{p>ε,q>ε}(pq)^{−s}P(cos θ_x)dν³ = Σ_{l≤D odd}π_l(|S|/N(l))Σ_m∫|T_{K_{lm},ε}ν|²dν.
Together: 𝔄 ≤ C‖g−P‖_bW_ε+C_P(M+Σ_{l≤D odd}Σ_m∫|T_{K_{lm},ε}ν|²dν). (3.1)

*Lower bound.* For ν-almost every x the integral ∬_{p,q>ε}|B_x|dνdν is finite. Fix such an x and let dλ(y) = 1_{|y−x|>ε}|y−x|^{−γ}dν(y). By (1.2), with ω = (y−x)/p, ω′ = (z−x)/q,
 ∬_{p,q>ε}B_xdνdν = ∬B^(σ)_xh(cos θ_x)dλdλ = Σ_{j≥0}η_j∬B^(σ)_x(ω·ω′)^{2j}dλdλ;
sum and integral can be exchanged, since all terms of h are non-negative and |B^(σ)_x|h is integrable. (ω·ω′)^{2j} is the sum of ω_{i_1}⋯ω_{i_{2j}}ω′_{i_1}⋯ω′_{i_{2j}} over all indices. So by Lemma 5, applied to the measures ω_{i_1}⋯ω_{i_{2j}}dλ, every term of the series is ≥ 0. We keep the term with j = 0 (η_0 = 1). By Lemma 5 and σ+γ = s
 ∬_{p,q>ε}B_xdνdν ≥ Σ_{l,m}∫_ℝb_l^(σ)(τ)|I_{lm}(τ,x)|²dτ, I_{lm}(τ,x) = ∫_{|y−x|>ε}|y−x|^{−s−iτ}Y_{lm}((y−x)/|y−x|)dν(y). (3.2)
For t ≥ δ = ε/ϱ_0 only points with |y−x| > ϱ_0t ≥ ε contribute to V_t^jν(x). So V_t^jν(x) = t^{−s}∫_{|y−x|>ε}φ_j(|y−x|/t)Y_jdν for these t. The right side is a convolution in the variable log t, and by Plancherel's theorem
 ∫_δ^∞|V_t^jν(x)|²(dt/t) ≤ (1/2π)∫_ℝ|m_j(τ)|²|∫_{|y−x|>ε}|y−x|^{−s−iτ}Y_jdν|²dτ, m_j(τ) = ∫_0^∞u^{s−1+iτ}φ_j(u)du.
m_j decays faster than every power of |τ|, it is bounded, and |m_j(τ)| ≤ C_j|τ| if l_j ≠ 1, because then m_j(0) = 0. By the lower bounds in (I3), |m_j(τ)|² ≤ C_jb_{l_j}^(σ)(τ) for all τ. As Y_j is a combination of the Y_{l_jm}, (3.2) gives, after integration in x,
 Σ_j∫∫_δ^∞|V_t^jν|²(dt/t)dν ≤ C_3𝔄, C_3 = C_3(d,s,φ_j,Y_j). (3.3)

*End.* W_ε ≤ W_δ+log(1/ϱ_0)M, since θ ≤ 1. Choose P by Lemma 4 with C_3C‖g−P‖_b ≤ κ, where C is the constant in (3.1); C_3C does not depend on P. Then D = max(1,deg P). ∎

**Proof of Theorem 2.** Let s ∉ ℤ, and let N, φ_j, Y_j be as in (I5), with the constant C_4 there. Let D be the integer of Proposition A for these functions and κ = 1/(2C_4). It depends on d and s only. Let the operators T_{K_{lm}}, l ≤ D odd, be bounded on L²(μ) with constant A > 0.

*Normalization.* The kernels u_j|u|^{−s−1} are combinations of the K_{1m} with coefficients that depend on d only. So by (I4) μ has growth C_5A, C_5 = C_5(d,s) ≥ 1. Let μ′ = μ/(C_5A). Then μ′ has growth 1, and the operators f ↦ T_{K_{lm},ε}(fμ′) = (C_5A)^{−1}T_{K_{lm},ε}(fμ) have norm at most 1/C_5 ≤ 1 on L²(μ′). As W₂(μ,Q) = (C_5A)³W₂(μ′,Q) and μ(Q) = C_5Aμ′(Q), it is enough to prove W₂(μ′,Q) ≤ Cμ′(Q); then W₂(μ,Q) ≤ CC_5²A²μ(Q). (3.4)

*The estimate.* Let ν = μ′|_Q; it is finite, has growth 1 and compact support, and M = μ′(Q). With f = 1_Q we get ∫|T_{K_{lm},ε}ν|²dν ≤ M for all ε > 0 and odd l ≤ D. So (I5) and Proposition A give, for every δ > 0,
 W_δ(ν) ≤ 2(log N)M+C_4(κW_δ(ν)+C_κ(1+Σ_{l≤D}N(l))M) = ½W_δ(ν)+CM, C = C(d,s).
Since W_δ(ν) < ∞, W_δ(ν) ≤ 2CM. Let δ → 0: W₂(μ′,Q) = W_0(ν) ≤ 2Cμ′(Q). ∎

## 4. Theorem 1

Let D = D(d,s) be as in Theorem 2. There is C_6 = C_6(d,s) ≥ 1 such that |K_{lm}(u)| ≤ C_6|u|^{−s} and |∇K_{lm}(u)| ≤ C_6|u|^{−s−1} for all odd l ≤ D and all m. So K_{lm}/C_6 is a normalized homogeneous kernel, and T_{K_{lm}} is bounded with the constant C_6A. If A > 0, (3.4) gives W₂(μ,Q) ≤ CA²μ(Q) with C = C(d,s). If A = 0, apply this with every A′ > 0 in place of A. ∎

## 5. Proposition 4

Let Φ satisfy the hypotheses. Let σ, γ, h, η_j, g be as in Section 1 (for the given s, integer or not), and
 β(t,c) = B^(σ)_0(y,z)(|y||z|)^σ, t = log(|y|/|z|), c the cosine of the angle at 0.
This is a function of (t,c), because B^(σ) is invariant under isometries and homogeneous of degree −2σ. By (I2) and |y−z|² = |y||z|(2cosh t−2c)
 |β| ≤ C(2cosh t−2c)^{(1−σ)/2} for |t| ≤ 1, |β| ≤ Ce^{−|t|} for |t| ≥ 1. (5.1)
β is even in t by (I1), and continuous except at (0,1).

**Step 1 (integrability).** Let a* < δ_0/2 be the largest exponent that occurs in Φ. A monomial with the exponents (a_1,a_2,a_3) contributes e^{(a_2−a_1)t}(2cosh t−2c)^{−a_3} to ψ. So |ψ| ≤ C(1+(2cosh t−2c)^{−a*}) for |t| ≤ 1 and |ψ| ≤ Ce^{−(δ_0−2a*)|t|} for |t| ≥ 1. Let ϑ be the angle with c = cos ϑ; then dσ has the density C(sin ϑ)^{d−2}dϑ, h = (sin ϑ)^{−γ}, and 2cosh t−2c is comparable to t²+ϑ² for |t| ≤ 1. We claim
 ∫_ℝ∫_S(|β|+1)h|ψ|dσdt < ∞. (5.2)
Since γ = s−σ < d−1, (sin ϑ)^{d−2−γ} is integrable; so only the neighbourhood of (t,ϑ) = (0,0) matters. There the integrand is at most C(t²+ϑ²)^{(1−σ)/2−a*}ϑ^{d−2−γ}, and in polar coordinates of the (t,ϑ)-plane the radial exponent is 1−σ−2a*+(d−2−γ)+1 = d−s−2a* > 0.

**Step 2 (permutations of the vertices).** Fix e ∈ S. For a function H of three points that is invariant under isometries and homogeneous of degree −2s let
 J(H) = ∫_{ℝ^d}H(0,e,z)Φ(1,|z|²,|e−z|²)dz, if this converges absolutely.
With z = e^{−t}ω we have dz = e^{−dt}dσ(ω)dt, H(0,e,z) = e^{st}·[H(0,y,z)(|y||z|)^s] and, as Φ is homogeneous of degree −δ_0, Φ(1,e^{−2t},|e−z|²) = e^{δ_0t}Φ(e^t,e^{−t},2cosh t−2ω·e). Since s+δ_0 = d,
 J(H) = ∫_ℝ∫_S[H(0,y,z)(|y||z|)^s]ψ(t,ω·e)dσ(ω)dt, the bracket as a function of (t,ω·e). (5.3)
*J does not change if the three points in H are permuted.* For x ↔ y substitute z → e−z; the isometry w → e−w exchanges 0 and e, and Φ is symmetric. For y ↔ z substitute z = z′/|z′|², dz = |z′|^{−2d}dz′. The triangle 0, z, e is |z′|^{−1} times a triangle congruent to 0, e, z′ (0 and 0, z and e, e and z′ correspond), because ||z′|e−z′/|z′|| = |z′−e|. So H(0,z,e) = |z′|^{2s}H(0,e,z′) and Φ(1,|z|²,|e−z|²) = |z′|^{2δ_0}Φ(1,|z′|²,|e−z′|²), and 2s+2δ_0−2d = 0.

**Step 3 (the integral is zero).** For H = B_x of Section 1 the bracket in (5.3) is β(t,c)h(c), and for H = (pq)^{−s}g(cos θ_x) it is g(c). Both integrals converge absolutely by (5.2). By Step 2 and (1.3)
 3∫∫βhψdσdt = 3J(B_x) = 2(σ−1)·3J((pq)^{−s}g(cos θ_x)), that is, ∫∫βhψdσdt = 2(σ−1)∫∫g(ω·e)ψ(t,ω·e)dσdt. (5.4)
Let Ψ(c) = ∫_ℝψ(t,c)dt. By (N1) it is integrable on [−1,1] with the weight w(c) = (1−c²)^{(d−3)/2}, and ∫ΨP_lw dc is a multiple of ψ̂_l(0), so it is 0 for odd l. The odd part of Ψ is then orthogonal, with the weight w, to all odd polynomials, and by parity to all even ones. By Weierstrass' theorem it vanishes almost everywhere. So Ψ is even, g is odd, gΨw is integrable by (5.2), and the right side of (5.4) is 0.

**Step 4 (positivity).** Let h_J = Σ_{j≤J}η_jc^{2j} and β_J = βh_J. This function is even in t, continuous except at (0,1), and by (5.1) and σ ≤ s it has the bounds required in (N2), with constants that depend on J. For all l, j the polynomial c^{2j}P_l(c) is a combination of Gegenbauer polynomials with non-negative coefficients, because it is a product of positive definite functions on S. As β̂_l = 2πb_l^(σ) ≥ 0 by (N2) and (I3), this gives (β_J)^∧_l(τ) ≥ β̂_l(τ) ≥ 0; the lower bound is the term j = 0. So (N2) holds for β_J and
 ∫∫βh_Jψdσdt = (2π|S|)^{−1}Σ_lN(l)∫(β_J)^∧_lψ̂_ldτ ≥ |S|^{−1}Σ_lN(l)∫_ℝb_l^(σ)(τ)ψ̂_l(τ)dτ.
Let J → ∞. By (5.2) and dominated convergence the left side tends to ∫∫βhψdσdt, which is 0 by Step 3. So ∫b_l^(σ)ψ̂_ldτ = 0 for every l. Since b_l^(σ) > 0 for τ ≠ 0 and ψ̂_l ≥ 0 is continuous, ψ̂_l = 0 for all l. By the uniqueness of the Fourier transform all functions t ↦ ∫_Sψ(t,ω·e)P_l(ω·e)dσ(ω) vanish almost everywhere; so ψ = 0 almost everywhere, and everywhere outside (0,1) by continuity. By homogeneity Φ = 0 for all (P,Q,R) that are the squares of the sides of a triangle. This set has interior points and Φ is real analytic on (0,∞)³; so Φ = 0. ∎

**Remark (a quantitative form, without the condition on odd l).** (5.4) and Step 4 give for every Φ with ψ̂_l ≥ 0 for all l
 Σ_lN(l)∫_ℝb_l^(σ)(τ)ψ̂_l(τ)dτ ≤ 2(σ−1)Σ_{l odd}N(l)ĝ_lψ̂_l(0), ĝ_l = ∫_Sg(ω·e)P_l(ω·e)dσ(ω) ≥ 0;
here ∫∫c^{2j+1}ψdσdt is a non-negative combination of the numbers ψ̂_l(0), l odd, and one sums over j. For s ≤ 3 one can take σ = s, g = c; then only ψ̂_1(0) occurs, and the hypothesis ψ̂_1(0) = 0 alone is enough in Proposition 4.

## 6. Remarks on the theorems

1. *s ≤ 3.* Take σ = s. Then γ = 0, g(c) = c, P = g, D = 1: the s-Riesz transform alone suffices, as it must be, since then (I3) holds for the exponent s itself.
2. *Where s ∉ ℤ is used.* Only in (I5). For integers s Proposition A still holds, but W_δ is not controlled by the square functions (s-planes).
3. *Where growth is used.* γ < s−1, that is σ > 1, is exactly what makes the singularity of (2Δ)^{−γ} on collinear triples integrable for measures of growth s; the gain 2^{−n(s−1−b)} in Lemma 1 is what allows one to absorb the error of the approximation by polynomials.
4. *D(d,s)* depends on the constant in (I5) and is not computed. The proof needs l = 1 (growth) and all odd l up to the degree of P.
5. *Only finitely many kernels, arbitrary signs.* The coefficients π_l of P may have any sign; only upper bounds for the operators are used.

## 7. The imports: independent proofs, and a published theorem in place of (I5)

Sections 1–5 use the imports as black boxes, as the statements file allows. This section was written afterwards. It shows that nothing unpublished is needed: (I1)–(I4), (N1) and (N2) are proved here in the cases that are used, and (I5) is replaced by Theorem 3.1 of [JNT] = B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112 (numbers from arXiv:1612.04754).

### 7.1. (I1) and (I2)
(I1): in the sum over the three vertices the six differences of powers cancel, and each of the three products K_σ·K_σ occurs twice.
(I2): Let 1/e ≤ p/q ≤ e. Then r ≤ Cp, and K_σ(y−x)·K_σ(y−z)+K_σ(z−x)·K_σ(z−y) = K_σ(y−z)·(K_σ(y−x)−K_σ(z−x)) = O(r^{−σ}·rp^{−σ−1}) (mean value theorem if r ≤ p/4, trivial otherwise); the other terms are O(p^{−σ−1}r^{1−σ}). Let p < q/e and w = y−x. By Taylor's formula p^{−σ−1}(r^{1−σ}−q^{1−σ}) = (σ−1)p^{−σ−1}q^{−σ−1}w·(z−x)+O(p^{1−σ}q^{−σ−1}) and (σ−1)K_σ(y−x)·K_σ(y−z) = −(σ−1)p^{−σ−1}q^{−σ−1}w·(z−x)+O(p^{1−σ}q^{−σ−1}). The main terms cancel, and p^{1−σ}q^{−σ−1} = (pq)^{−σ}p/q. The remaining terms are O(q^{−σ−1}p^{1−σ})+O(q^{−2σ}). The case q < p/e is symmetric.

### 7.2. (I3), for bounded ρ with compact support (the only case that is used, in Lemma 5)
Let 1 < σ < d, a = σ−1, k = (σ+1)/2 = a/2+1, w(t,c) = (2cosh t−2c)^{−a/2}, and β as in Section 5.

**(i)** β = 2∂_t[sinh(kt)w−sinh t] for (t,c) ≠ (0,1). (7.1)
*Proof.* Take x = 0. Since ∇_yr^{1−σ} = −(σ−1)K_σ(y−z), we have (σ−1)K_σ(y)·K_σ(y−z) = −p^{−σ−1}(y·∇_y)r^{1−σ}, so
 B^(σ)_0 = p^{−σ−1}(r^{1−σ}−(y·∇_y)r^{1−σ}−q^{1−σ})+q^{−σ−1}(r^{1−σ}−(z·∇_z)r^{1−σ}−p^{1−σ}).
Here r^{1−σ} = (pq)^{(1−σ)/2}w and y·∇_y = ∂/∂log p, z·∇_z = ∂/∂log q, t = log p−log q; so the brackets contain (pq)^{(1−σ)/2}(kw∓w_t). Multiplication by (pq)^σ gives β = e^{−kt}(kw−w_t)+e^{kt}(kw+w_t)−e^{−t}−e^t, which is (7.1).

**(ii)** β ∈ L¹(ℝ×S) by (5.1), as σ−1 < d. For ρ as above and x = 0 let f(u,ω) = e^{(d−σ)u}ρ(e^uω) ∈ L²(ℝ×S). Then ∬B^(σ)_0dλdλ = ∬f(u,ω)f(u′,ω′)β(u−u′,ω·ω′), absolutely convergent by Young's inequality. By the Funk–Hecke formula and Plancherel's theorem it is Σ_{l,m}∫b_l(τ)|∫|y|^{−σ−iτ}Y_{lm}dλ|²dτ with b_l = β̂_l/(2π). The functions β̂_l are continuous, bounded and even (β is even in t).

**(iii)** For τ ≠ 0, β̂_l(τ) = 2C_στ·Im Λ_l(τ), C_σ = π^{d/2}Γ((d+1−σ)/2)/Γ((σ−1)/2) > 0, (7.2)
 Λ_l(τ) = Γ((l+σ+iτ)/2)Γ((l−1−iτ)/2)/[Γ((l+d+1+iτ)/2)Γ((l+d−σ−iτ)/2)].
*Proof.* Let u_l(t) = ∫_Sw(t,ω·e)P_l(ω·e)dσ(ω). It is even and continuous on ℝ, because a < d−1. For |t| > 0 the generating function of the Gegenbauer polynomials gives w = e^{−a|t|/2}Σ_ne^{−n|t|}C_n^{(a/2)}(c), so u_l(t) = g_le^{−(l+a/2)|t|}+O(e^{−(l+2+a/2)|t|}) as |t| → ∞, with g_0 = |S|. The Riesz potential of |y|^{−α}Y_l(y/|y|) (a classical formula, by the Fourier transform) gives, first for |Re ζ| < a/2 and then by analytic continuation for |Re ζ| < l+a/2,
 U_l(ζ) := ∫_ℝu_l(t)e^{−ζt}dt = C_σΓ((l+a/2+ζ)/2)Γ((l+a/2−ζ)/2)/[Γ((l+d−a/2+ζ)/2)Γ((l+d−a/2−ζ)/2)]. (7.3)
Let F_l(t) = sinh(kt)u_l(t)−δ_{l0}|S|sinh t. By (7.1) ∫_Sβ(t,ω·e)P_l(ω·e)dσ = 2F_l′(t) for t ≠ 0; F_l is continuous at 0, and F_l′ ∈ L¹ by (ii). We claim that for τ ≠ 0
 ∫F_l′(t)e^{−iτt}dt = iτ·½[U_l(iτ−k)−U_l(iτ+k)], (7.4)
where U_l is given by the right side of (7.3). For l ≥ 2 this is clear, since k = a/2+1 < l+a/2. For l ∈ {0,1} write u_l = g_le^{−(l+a/2)|t|}+v_l. The transform of v_l is U_l(ζ)−g_lE_l(ζ), E_l(ζ) = (2l+a)/((l+a/2)²−ζ²), and it is analytic for |Re ζ| < l+2+a/2; so (7.4) holds for the part with v_l. For the main part, by direct computation: if l = 1, then sinh(kt)e^{−k|t|} has the derivative ke^{−2k|t|} with the transform 4k²/(4k²+τ²), and this is iτ·½[E_1(iτ−k)−E_1(iτ+k)]. If l = 0, then sinh(kt)e^{−a|t|/2}−sinh t = ½sgn(t)(e^{−|t|}−e^{−(a+1)|t|}) has the transform −iτ/(1+τ²)+iτ/((a+1)²+τ²), and this is ½[E_0(iτ−k)−E_0(iτ+k)]. This proves (7.4). U_l is even and real on the real axis, so U_l(iτ−k) is the complex conjugate of U_l(k+iτ), and the right side of (7.4) is τ·Im U_l(k+iτ). Finally a/2+k = σ, a/2−k = −1. ∎

**(iv) Positivity.** Let 1 < σ ≤ 3 and τ > 0. Let A(u) be a continuous branch of arg Γ((u+iτ)/2), u ∈ ℝ; A′(u) = Σ_{n≥0}τ/((2n+u)²+τ²). With D(u) = arctan((u+σ+1)/τ)−arctan(u/τ) the argument of Λ_l(τ) is, modulo 2π,
 𝒮 = A(l+σ)−A(l−1)−A(l+d+1)+A(l+d−σ) = Σ_{n≥0}[D(2n+l−1)−D(2n+l+d−σ)].
D is strictly decreasing for u > −(σ+1)/2, and −1 > −(σ+1)/2 because σ > 1; also l−1 < l+d−σ. So every term is positive and 𝒮 > 0. On the other hand D > 0, and D(u) ≤ arctan((u+4)/τ)−arctan(u/τ) because σ ≤ 3; the sum over u = 2n+l−1 telescopes, so
 𝒮 < Σ_nD(2n+l−1) ≤ π−arctan((l−1)/τ)−arctan((l+1)/τ) ≤ π for all l ≥ 0.
Hence Im Λ_l(τ) > 0 and b_l(τ) = β̂_l(τ)/(2π) > 0 for all τ ≠ 0.

**(v) Lower bounds** (the constants depend on l). *Large τ.* By Stirling's formula |Λ_l(τ)| ≥ cτ^{σ−1−d}. As −D′(u) = τ(σ+1)(2u+σ+1)/[((u+σ+1)²+τ²)(u²+τ²)], we get c/τ ≤ 𝒮 ≤ C/τ for τ ≥ τ_l; so b_l(τ) ≥ cτ·τ^{σ−1−d}·τ^{−1}. On [1,τ_l] use positivity and continuity. *Small τ.* For l ≥ 2, Λ_l(0) > 0, 𝒮 → 0 and 𝒮 ≥ cτ. For l = 0, Λ_0(0) ≠ 0 is finite, 𝒮 → π and π−𝒮 ≥ Σ_nD(2n+d−σ) ≥ cτ. So b_l(τ) ≥ cτ² for these l and small τ, and for |τ| ≤ 1 by positivity and continuity. For l = 1, Γ(−iτ/2) = 2i/τ+O(1), so β̂_1(0) = 4C_σΓ((σ+1)/2)/[Γ((d+2)/2)Γ((d+1−σ)/2)] > 0. ∎

### 7.3. (I4)
Let r > 0, and let E_1, E_2 be Borel sets of diameter at most r/40 in a ball of radius r, at distance at least r/10. For x ∈ E_1 the unit vectors (x−y)/|x−y|, y ∈ E_2, differ by at most 1/2, so |∫_{E_2}(x−y)|x−y|^{−s−1}dμ(y)| ≥ c r^{−s}μ(E_2). The d operators, applied to 1_{E_2}, give c r^{−2s}μ(E_2)²μ(E_1) ≤ dA²μ(E_2), that is μ(E_1)μ(E_2) ≤ CA²r^{2s}. Let B be a ball of radius r with μ(B) = ΘAr^s. Cover it by C_d sets of diameter ≤ r/40, and let E_1 be one of largest measure. The sets at distance ≥ r/10 from E_1 have together the measure ≤ CΘ^{−2}μ(B); the others lie in a ball B′ of radius r/2 with centre in B. So μ(B′) ≥ (1−CΘ^{−2})μ(B), and the number Θ′ of B′ is at least 2^s(1−CΘ^{−2})Θ. If Θ ≥ Θ_0(d,s), this can be iterated: Θ_i ≥ 2^{is/2}Θ, the balls shrink to a point, and μ(B_i) ≥ ½μ(B) > 0 for all i. So μ would have an atom. Hence Θ < Θ_0. ∎

### 7.4. (N1) and (N2)
(N1) is contained in (5.2), since h ≥ 1. (N2): by Step 1 of Section 5, |ψ| ≤ Ψ := C(1+D_*^{−2a*})e^{−κ|t|}, κ = δ_0−2a* > 0, where D_* is the distance from (0,e) in ℝ×S. The bounds for β give |β|Ψ ∈ L¹, as s−1+2a* < d−1. Let H_u, 0 < u ≤ 1, be the heat kernel of ℝ×S. It is positive with integral 1, has the multipliers e^{−u(τ²+l(l+d−2))} and a Gaussian upper bound. Let ψ_u be the image of ψ. As |ψ̂_l| ≤ ‖ψ‖_1, the expansion of ψ_u converges absolutely and uniformly, so
 ∫∫βψ_udσdt = (2π|S|)^{−1}Σ_lN(l)∫β̂_lψ̂_le^{−u(τ²+l(l+d−2))}dτ.
As u → 0 the right side increases to the sum in (N2). On the left ψ_u → ψ outside (0,1), and |ψ_u| ≤ CΨ, because 2a* < d (split the integral at D_*(X′) = D_*(X)/2). Dominated convergence gives (N2); the sum is finite. β̂_l = 2πb_l^(σ) is 7.2 (ii). ∎

### 7.5. A published theorem in place of (I5)
Fix φ as in [JNT]: φ ∈ C^∞([0,∞)) non-increasing, φ = 1 on [0,1), supp φ ⊂ [0,2). Let R_tν(x) = t^{−s}∫((y−x)/t)φ(|y−x|/t)dν(y).

**Lemma 6.** Let s ∈ (0,d) not be an integer. There is C = C(d,s) such that W_δ(ν) ≤ C(M+∫∫_δ^∞|R_tν|²(dt/t)dν) for every finite ν with growth 1 and every δ > 0.
*Proof.* By [JNT], Theorem 3.1, (2.3) and the bounded overlap in (3.1), W_0(ϖ) ≤ C∫∫_0^∞|R_tϖ|²(dt/t)dϖ for every finite ϖ with bounded densities θ_ϖ. Let χ ≥ 0 be smooth with support in B(0,1), ∫χ = 1, χ_δ = δ^{−d}χ(·/δ), ϖ = ν∗χ_δ. Then ϖ has growth 1 and a density ≤ Cδ^{s−d}.
(a) If |v|, |v′| ≤ δ ≤ r, then B(x,r) ⊂ B(x+v−v′,3r); so θ_ν(x,r) ≤ 3^sθ_ϖ(x+v,3r). As ϖ is the image of χ_δ(v)dv⊗ν under (v,x) ↦ x+v, W_δ(ν) ≤ CW_{3δ}(ϖ) ≤ CW_0(ϖ).
(b) For t ≥ δ, |v| ≤ δ: R_tϖ(x+v) = ∫R_tν(x+v−v′)χ_δ(v′)dv′, and |R_tν(x+w)−R_tν(x)| ≤ C(|w|/t)t^{−s}ν(B(x,4t)) ≤ Cδ/t for |w| ≤ 2δ. So ∫∫_δ^∞|R_tϖ|²(dt/t)dϖ ≤ 2∫∫_δ^∞|R_tν|²(dt/t)dν+CM.
(c) For t < δ: |R_tϖ| ≤ Ct^{−s}ϖ(B(x,2t)) ≤ C(t/δ)^{d−s}, so these t contribute at most CM. ∎

**Proposition A′.** Proposition A holds for ∫∫_δ^∞|R_tν|²(dt/t)dν in place of the sum over j, with ε = δ.
*Proof.* Only the last part of the lower bound changes. For t ≥ δ the points with |y−x| ≤ δ contribute at most C(δ/t)^{s+1} to R_tν(x), and the square integral of this over t ≥ δ is bounded. The rest is ∫_{|y−x|>δ}|y−x|^{−s}Φ_1(|y−x|/t)((y−x)/|y−x|)dν(y) with Φ_1(u) = u^{s+1}φ(u). Its multiplier is m(τ) = ∫_0^∞u^{s+iτ}φ(u)du = −(s+1+iτ)^{−1}∫_0^∞u^{s+1+iτ}φ′(u)du; it is bounded and decays faster than every power, since φ′ ∈ C_c^∞(0,∞). So |m|² ≤ Cb_1^(σ), and (3.2) with l = 1 finishes the proof. ∎

With Lemma 6 and Proposition A′ the proof of Theorem 2 in Section 3 works without change. **So Theorems 1 and 2 follow from the present text and [JNT], Theorem 3.1, and Proposition 4 is proved completely.** From (I3) one then needs only b_l^(σ) ≥ 0 for all l and the lower bound for l = 1.

## 8. Numerical checks (`code_blind_A/`, evidence only)

- `check_identities`: (I1), (1.3) for four pairs (σ,s): relative errors at most 3·10^{−15}; the constants in (I2), (1.4) and Lemma 3 on 4·10⁵ random triangles, also nearly degenerate ones: at most 30, 2 and 0.5.
- `check_multipliers`: the multipliers of β and of βh by quadrature (positive for τ ≠ 0; the second ones are larger, as used in (3.2) and Step 4); identity (5.4) for five choices of (d,s,σ,Φ), also with exponents close to δ_0/2: agreement to 8 digits.
- `check_import_I3`: (7.1) against difference quotients; (7.2) against quadrature for six pairs (d,σ), l ≤ 5, four values of τ: relative errors at most 10^{−7}; 0 < 𝒮 < π and the agreement of 𝒮 with arg Λ_l in 400 random cases.

## 9. Literature and earlier exposure

**The question.** B. Jaye, F. Nazarov, *On the boundedness of non-integer dimension Calderón–Zygmund operators with antisymmetric kernels*, arXiv:1604.02014, p. 3: "An interesting intermediate problem would be to show that the L²(μ) boundedness of all homogeneous CZOs is enough to conclude that (1.2) holds"; (1.2) is the Wolff energy condition, and the kernels have the normalization of Section 1 of the statements file. For s ∈ (1,d)∖ℤ Theorem 1 gives exactly this. (For 0 < s < 1 the Riesz transform alone suffices, by Mateu–Prat–Verdera.) Their footnote on constants that depend on the kernel is covered too: by Theorem 2 finitely many kernels suffice, so one may assume that each T_K is bounded with its own constant.

**Search** (08:22–08:23 PT, after the proofs of Sections 1–5 had been saved at 08:21 PT): two web searches (homogeneous kernels and the Wolff energy; symmetrization over three points with powers of the area). Found: the paper above; Jaye–Nazarov–Reguera–Tolsa (d−1 < s < d, Riesz transform); [JNT] (all odd kernels, or the square function); Chousionis–Mateu–Prat–Tolsa and Chousionis–Prat–Tolsa (single homogeneous kernels for s ≤ 1, positive symmetrizations). No result on homogeneous kernels for non-integer s > 1 beyond these, and no use of a power of the area as a factor. Verdict: new as far as this short search can tell. No text from a copy of this repository appeared.

**Earlier exposure.** On the same day, in other tasks, I had (1) read the sheet N058 and two of its proofs, on the square function and the Wolff energy; so I knew that a positive form with a prescribed sum over the vertices is used for the Riesz transform, and I knew [JNT], Theorem 3.1; (2) written a blind reconstruction for the target `riesz-forms-higher-degree`, where the power V_3^{−(d−s)} of the area occurs as a density, and where the invariance of the integral J under permutations (Section 5, Step 2) is used. In the present task none of these files, no sheet and no other target was opened. The use of the area as a *factor* that changes the order from σ to s, the oddness of g and the absorption argument were found for this task.
