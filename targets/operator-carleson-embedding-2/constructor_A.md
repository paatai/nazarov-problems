Curated by Paata Ivanisvili

# N010 — Testing conditions for the embedding of H²(H) into L²(μ): which tests suffice, and what every small test loses

Target `operator-carleson-embedding-2`, constructor A. Work started 04:06 PT, Tuesday 22 December 2026. Times of the versions: see `MAIN_READY.txt`.

**Status: Theorems 1–5 PROVED. For the problem as posed: PARTIAL (negative answer for three classes of conditions; no packing condition is given).**

## 1. Claims (self-contained)

**Notation.** 𝔻 is the unit disc, 𝕋 the circle, m the normalized arc length, |I| = m(I). For an arc I ⊂ 𝕋 let Q_I = {z ∈ 𝔻 : z/|z| ∈ I, |z| ≥ 1−|I|} (Q_𝕋 = 𝔻). H is a separable Hilbert space, d = dim H ≤ ∞, and μ is a positive operator measure on 𝔻, that is, a countably additive function of Borel sets with values in the positive bounded operators on H; for d < ∞ it is a finite M_d-valued measure. H²(H) is the Hardy space of H-valued analytic functions with ‖f‖² = ∫_𝕋 ‖f‖² dm. Put

- C(μ) = sup { ∫_𝔻 (dμ f, f) : f ∈ H²(H), ‖f‖ ≤ 1 } ∈ [0,∞]; the embedding holds iff C(μ) < ∞;
- Int(μ) = sup_I ‖μ(Q_I)‖/|I| (Carleson intensity; up to absolute constants this is the test on the functions k_λ x, k_λ(z) = (1−λ̄z)^{-1}, x ∈ H);
- μ̄(E) = the matrix of μ(E) in a fixed orthonormal basis with complex conjugate entries (this is the transposed measure); μ^∨(E) = μ({z : z̄ ∈ E}) (mirror image). One has C(μ^∨) = C(μ̄).

Known: (★) c·Int(μ) ≤ C(μ) ≤ C·log²(d+1)·Int(μ), and the power log² is sharp (Nazarov–Treil–Volberg 1997, Katz 1997, Goldberg 2002, Nazarov–Pisier–Treil–Volberg 2002). So the reproducing kernels lose log² d. Letters c, C denote absolute positive constants.

**Theorem 1 (a class that suffices, in every dimension).** For every H and μ,

c·C(μ) ≤ sup_F sup_I |I|^{-1} ∫_{Q_I} (dμ F, F) ≤ C·C(μ),

where F runs over all analytic F : 𝔻 → H with ‖F(z)‖ ≤ 1; it is enough to take F with ‖F‖ = 1 a.e. on 𝕋 (inner columns). Equivalently, C(μ) is comparable to sup_Φ Int(Φ*μΦ), Φ analytic with values in the contractions of H.

**Theorem 2 (no small family of test functions is better than the kernels).** For every ε ∈ (0,1) there is c_ε > 0 such that for every d ≥ 2 the following holds.

(i) Let T be a subset of the unit ball of L²(𝕋;ℂ^d) (functions are extended harmonically to 𝔻) that can be covered by exp(exp(d^{1−ε})) balls of radius 1/d in the metric sup{|f(z)−g(z)| : |z| ≤ 1−e^{−d}}. Then there is an M_d-valued measure μ, a finite sum of rank-one point masses in {|z| ≤ 1−e^{−d}}, with

∫ (dμ f, f) ≤ 1 for all f ∈ T, but C(μ) ≥ c_ε log² d.

(ii) Let 1 ≤ N ≤ d and let 𝒯 be a family of analytic functions Θ on 𝔻 whose values are contractions ℂ^N → ℂ^d, with the same covering property in the metric sup{‖Θ(z)−Θ'(z)‖ : |z| ≤ 1−e^{−d}}. Then there is a measure μ as in (i) with ∫(dμ Θg, Θg) ≤ ‖g‖² for all Θ ∈ 𝒯 and all g ∈ H²(ℂ^N), but C(μ) ≥ c_ε (log d / log(N+1))².

Note that T may contain harmonic functions, while C(μ) refers to analytic ones. By (★) the loss in (i) is as large as possible if T contains the normalized kernels times unit vectors. The double exponent is sharp up to ε: the whole unit ball of H²(ℂ^d) can be covered by exp(exp(Cd)) such balls.

*Corollary 2A.* The following families satisfy the hypotheses for d ≥ d_0(ε), so none of them gives a sufficient test with a constant independent of d, and each of them loses at least c_ε log² d: (a) normalized reproducing kernels times unit vectors; (b) all functions hΘx with h in the unit ball of the scalar H², x a unit vector and Θ a rational inner d×d function of McMillan degree at most exp(d^{1−ε}); (c) all functions h(z) z^{N_1} z^{N_2} ⋯ z^{N_k} x, k ≤ exp(d^{1−ε}), N_i self-adjoint matrices with spectrum in {0,1,2,…}. Functions with values in N-dimensional subspaces lose at least c(log d/log(N+1))².

*Corollary 2B.* Let dim H = ∞ and let T be a subset of the unit ball of H²(H). Suppose that for some ε > 0 there are pairwise orthogonal subspaces H_i of finite dimension d_i → ∞ such that every projected family P_{H_i}T satisfies the covering hypothesis of (i) in H²(H_i). Then there is μ with sup_{f∈T} ∫(dμ f,f) < ∞ and C(μ) = ∞.

**Theorem 3 (conditions that do not see the complex structure).** For every d ≥ 2 there is an explicit M_d-valued measure μ (rank-one densities on d−1 circles) with

C(μ̄) = C(μ^∨) ≤ 11 and C(μ) ≥ c log² d.

Consequently: let S be any function on the set of M_d-valued measures with S(μ̄) = S(μ) for all μ, or with S(μ^∨) = S(μ) for all μ, and suppose S(μ) ≤ C(μ) ≤ L·S(μ) for all μ. Then L ≥ c log² d. By (★) the box condition S = c·Int already has L ≤ C log² d; so among all conditions with one of these symmetries it is optimal, up to a constant. If dim H = ∞, there is μ such that μ̄ and μ^∨ embed and μ does not; so no property of operator measures that is invariant under μ → μ̄, or under μ → μ^∨, is equivalent to the embedding.

*Which conditions are meant.* S(μ̄) = S(μ) holds for every quantity built from norms, traces, eigenvalues or order relations of real linear combinations and of real noncommutative polynomials of the operators μ(E), and for every quantity that depends only on the family of scalar measures {(μ(·)e,e) : ‖e‖ = 1}: this family is literally the same for μ and for μ̄. S(μ^∨) = S(μ) holds for every quantity defined as a supremum, a sum or a packing constant over a system of sets E ⊂ 𝔻 that is symmetric under z → z̄ (boxes, unions of boxes, tents over open sets, trees, hyperbolic discs) in terms of the operators μ(E) alone.

**Theorem 4 (testing the adjoint operator on boxes, "T(1) conditions").** For a finite M_d-valued measure μ let A(μ) be the least constant with

‖ ∫_{Q_I} (1−z̄ζ)^{-1} dμ(z)x ‖²_{H²(H)} ≤ A(μ)·(μ(Q_I)x,x) for all arcs I and x ∈ ℂ^d

(ζ is the variable of the Hardy space; the left side is ‖J_μ^*(1_{Q_I}x)‖² for the embedding J_μ : H²(H) → L²(μ)). Then

c·Int(μ) ≤ A(μ) ≤ C(μ) ≤ C·log(d+1)·A(μ),

and the factor log(d+1) is sharp: for every d ≥ 2 there is μ with A(μ) ≤ C and C(μ) ≥ c log d. So this test lowers the loss from log² d to log d, but it does not remove it.

**Theorem 5 (the bidisc).** For a finite positive measure ν on 𝔻² let C₂(ν) = sup{∫|f|²dν : f ∈ H²(𝔻²), ‖f‖ ≤ 1}. For every ε ∈ (0,1) there is c_ε > 0 such that for every D ≥ 2: if T is a subset of the unit ball of L²(𝕋²) (extended separately harmonically to 𝔻²) that can be covered by exp(exp(D^{1−ε})) balls of radius 1 in the metric sup{|f−g| : |z|,|w| ≤ 1−e^{−D}}, then there is a finite positive measure ν on {|z|,|w| ≤ 1−e^{−D}} with

∫|f|²dν ≤ 1 for all f ∈ T, but C₂(ν) ≥ c_ε log D.

*Corollary 5A.* For every family 𝒰 of at most exp(exp(D^{1−ε})) open subsets of 𝕋² there is ν on the same set with ν(S(U)) ≤ |U| for all U ∈ 𝒰 (S(U) = union of the products of boxes over the rectangles I×J ⊂ U), but C₂(ν) ≥ c_ε log D. So in the theorem of Chang the class of all open sets cannot be replaced by a family of this size, not even if one only wants the embedding of H²(𝔻²).

The measures ν on 𝔻² are the special case H = H²(𝔻) (second variable) of the problem: (μ(E)g,h) = ∫_{E×𝔻} g h̄ dν.

## 2. Claim ledger

| Claim | Status |
|---|---|
| Theorem 1 | [proved] (elementary) |
| Theorem 2, Corollaries 2A, 2B | [proved] |
| Sharpness of the double exponent in Theorem 2 | [proved] (elementary count) |
| Theorem 3 | [proved]; its qualitative part for dim H = ∞ is known (Rydhe 2017) |
| Upper bound in (★) for H² | known; proof included (Lemma 0) |
| Theorem 4 | [proved]; the dyadic analogue of the upper bound follows from Blasco–Pott 2010 with Nazarov–Treil–Volberg and Katz 1997 |
| Theorem 5, Corollary 5A | [proved] |
| Reflection (z,w) → (z,w̄) in the bidisc: no invariant condition characterizes the Carleson measures of H²(𝔻²) | [conditional on Theorem 1.1 of arXiv:2612.24626, unrefereed] |
| A condition on μ itself, or a small family of test functions for the adjoint operator beyond boxes, that characterizes the embedding | not found, not excluded |

## 3. Proofs

### 3.0 Conventions and standard facts

(u,v) and |u| are the inner product (linear in the first variable) and the norm of ℂ^d or H; for vectors u, v the matrix uv* is y ↦ (y,v)u. For analytic f : 𝔻 → H the positive measure (dμ f,f) on 𝔻 is defined by bilinearity for polynomials f and in general by the locally uniform convergence of the Taylor polynomials; the same for (dμ F,G), and (Φ*μΦ(E)x,x) = ∫_E(dμ Φx,Φx). ∂, ∂̄ are the Wirtinger derivatives, dA is the area measure. e(t) = e^{2πit}; the *normalized distance* on 𝕋 is |t| ≤ 1/2 for the points e(s), e(s+t). Functions on 𝕋 are extended to 𝔻 by the Poisson kernel P_z(ζ) = (1−|z|²)/|ζ−z|². ι always denotes Int(μ).

**(T1)** Carleson: if ν ≥ 0 is a measure on 𝔻 and ν(Q_I) ≤ K|I| for all arcs, then ∫|h|²dν ≤ C₀K‖h‖² for h ∈ L²(𝕋) (Garnett, *Bounded Analytic Functions*, Theorem I.5.6).

**(T2)** Hilbert: the matrix (1/(p+q+1))_{p,q≥0} has norm π on ℓ². So for every k the matrix (1/(l−j))_{l≥k+1, j≤k} has norm at most π, and so has every matrix whose entries are dominated in absolute value by its entries.

**(T3)** Gaussian concentration: if G is a standard Gaussian vector in ℝ^M and φ : ℝ^M → ℝ is λ-Lipschitz, then P(φ(G) ≥ Eφ(G)+t) ≤ exp(−t²/(2λ²)) (Boucheron–Lugosi–Massart, *Concentration Inequalities*, Theorem 5.6).

**(T4)** Hoeffding: if ξ_i are independent with P(ξ_i = 0) = P(ξ_i = 1) = 1/2, then P(±Σc_i(ξ_i−1/2) ≥ t) ≤ exp(−2t²/Σc_i²).

**(T5)** Let h = 1−|z| and let t be the normalized distance of ζ from z/|z| (any t if z = 0). Then P_z(ζ) ≤ 8h/(h+2t)². Indeed |ζ−z| ≥ h and |ζ−z| ≥ ½|ζ−z/|z|| ≥ 2t, so |ζ−z| ≥ (h+2t)/2. Hence ∫_{t≥τ}P_z dm ≤ 4h/τ, and ‖P_z‖²_{L²(𝕋)} = (1+|z|²)/(1−|z|²) ≤ 2/h.

**(T6)** If f ∈ H²(H), f ≠ 0, then log‖f‖ ∈ L¹(𝕋). Let h be the scalar outer function with |h| = ‖f‖ a.e. on 𝕋. Then f = hF, F is analytic, ‖F(z)‖ ≤ 1 in 𝔻 and ‖F‖ = 1 a.e. on 𝕋 (apply the theorem of Smirnov to (F,x), x ∈ H).

**(T7)** C(μ^∨) = C(μ̄). For f ∈ H²(H) let g(z) be the conjugate of f(z̄) in the fixed basis; g ∈ H²(H), ‖g‖ = ‖f‖, and (Aḡ,ḡ) = (Āg,g) for A ≥ 0. So ∫(dμ^∨ f,f) = ∫(dμ(z)f(z̄),f(z̄)) = ∫(dμ̄ g,g).

### 3.1 The known upper bound for H² (Lemma 0)

**Lemma 0.** Let d < ∞. Then C(μ) ≤ C·log²(d+1)·Int(μ).

This is the theorem of Nazarov–Treil–Volberg and Katz (there for dyadic averages); we transfer the proof of Nazarov–Treil–Volberg to the disc. It is used in Theorems 2(ii) and 4 and in comments. Steps 1 and 2 are used again in Section 3.6.

*Step 1 (regularization).* For w ∈ 𝔻 let D_w be the disc with centre w and radius (1−|w|)/4, |D_w| its area, and m_μ(z) = ∫|D_w|^{-1}1[z∈D_w]dμ(w), μ̂ = m_μ dA. If A ≥ 0 and f is analytic, z ↦ (Af(z),f(z)) is subharmonic, so

(1) ∫(dμ f,f) ≤ ∫(m_μ f,f)dA.

If f is analytic, z ↦ (y,f(z)) is antianalytic, so by the mean value property

(2) ∫(dμ(z)x,f(z)) = ∫(m_μ(z)x,f(z))dA(z) for vector polynomials f and x ∈ ℂ^d.

If z ∈ D_w, then ¾(1−|w|) ≤ 1−|z| ≤ (5/4)(1−|w|). Hence

(3) ‖m_μ(z)‖ ≤ Cι/(1−|z|), Int(μ̂) ≤ Cι.

*Step 2 (potential).* Let γ(z,w) = log|(1−w̄z)/(z−w)| (Green function), dv = (2/π)log(1/|z|)dA, ρ = (π/2)m_μ/log(1/|z|), so that ρdv = m_μ dA = dμ̂, and

M(z) = ∫ (γ(z,w)/log(1/|w|)) m_μ(w)dA(w) ≥ 0.

In the sense of distributions ∂∂̄log|z−w| = (π/2)δ_w; hence −∂∂̄M = ρ. M is continuously differentiable with second derivatives in all L^p_loc. Moreover

(4) ‖M(z)‖ ≤ Cι for all z.

Indeed let σ = (μ̂x,x), |x| = 1, and let δ = |z−w|/|1−w̄z|. Use log(1/|w|) ≥ (1−|w|²)/2. Where δ ≥ 1/2 one has γ(z,w) = log(1/δ) ≤ 2(1−δ²) = 2(1−|z|²)(1−|w|²)/|1−w̄z|², and ∫(1−|z|²)|1−w̄z|^{-2}dσ(w) ≤ CInt(σ) ≤ Cι. Where δ < 1/2 the density of σ is at most Cι/(1−|w|), and ∫_{δ<1/2} log(1/δ)(1−|w|²)^{-2}dA(w) ≤ C by Möbius invariance.

Green's formula: for u with the regularity of M and 0 < r < 1,

(5) ∫_𝕋 u(rζ)dm(ζ) − u(0) = (2/π)∫_{|z|<r} ∂∂̄u·log(r/|z|)dA.

*Step 3.* Let f be a vector polynomial, t > 0, X = 1+tM. Write (X^{-1}f,f) = f*X^{-1}f, and M_z = ∂M, M_{z̄} = ∂̄M = (M_z)*. Since ∂f* = 0 and ∂̄f = 0,

∂∂̄(f*X^{-1}f) = f*X^{-1}(−X_{zz̄})X^{-1}f + (f'−X_zX^{-1}f)*X^{-1}(f'−X_zX^{-1}f) + f*X^{-1}X_zX^{-1}X_{z̄}X^{-1}f ≥ t(ρX^{-1}f,X^{-1}f).

(Use ∂X^{-1} = −X^{-1}X_zX^{-1}, and the same for ∂̄; the last two terms are ≥ 0.) As 0 ≤ (X^{-1}f,f) ≤ |f|², (5) and r → 1 give

(6) ∫ (m_μ(1+tM)^{-1}f,(1+tM)^{-1}f)dA ≤ ‖f‖²/t, t > 0.

*Step 4.* By homogeneity let ι = 1 and ‖f‖ = 1. Let C₂ ≥ 1 be the constant in (4), t₀ = 1/(2C₂). The function Φ(t) = m_μ^{1/2}(1+tM)^{-1}f is analytic in |t| < 2t₀ with values in L²(𝔻,dA;ℂ^d). By (6), ‖Φ(t)‖² ≤ 1/t for 0 < t ≤ t₀. For |t| ≤ t₀ we have ‖(1+tM)^{-1}‖ ≤ 2 and ‖Φ(t)‖² ≤ 4∫(tr m_μ)|f|²dA ≤ Cd, by (T1) for the scalar measure tr μ̂, whose intensity is at most Cd. Let 0 < δ < 1. In the disc |t| < t₀ slit along [δt₀,t₀] the harmonic measure of the circle, seen from 0, is ω = (4/π)arctan√δ: the maps τ = t/t₀, τ' = (τ−δ)/(1−δτ), s = √τ' take the slit disc onto the upper half of the unit disc and 0 to i√δ, and the harmonic measure of the half circle at the point iy is (4/π)arctan y. The function log‖Φ(t)‖² is subharmonic, so

log‖Φ(0)‖² ≤ ω·log(Cd) + log(1/(δt₀)).

With δ = (1+log d)^{-2} the first term is at most C. So ∫(m_μ f,f)dA = ‖Φ(0)‖² ≤ C(1+log d)², and (1) finishes the proof. ∎

### 3.2 Proof of Theorem 1

*Right inequality.* Let F be analytic, ‖F‖ ≤ 1, and let I be an arc with centre ζ_I. Put λ = (1−|I|)ζ_I and k = (1−|λ|²)^{1/2}(1−λ̄z)^{-1}, so ‖k‖ = 1. On Q_I we have |1−λ̄z| ≤ C|I| and 1−|λ|² ≥ |I|, so |k|² ≥ c/|I|. Hence ∫_{Q_I}(dμF,F) ≤ C|I|∫(dμ kF,kF) ≤ C|I|C(μ)‖kF‖² ≤ C|I|C(μ).

*Left inequality.* Let K be the supremum in the middle, taken over inner columns F, and let f ∈ H²(H), f = hF as in (T6). The scalar measure ν_F(E) = ∫_E(dμF,F) satisfies ν_F(Q_I) ≤ K|I|. By (T1), ∫(dμ f,f) = ∫|h|²dν_F ≤ C₀K‖h‖² = C₀K‖f‖².

*Equivalent form.* Let Φ be contractive and analytic, ‖x‖ ≤ 1; then F = Φx is admissible and (Φ*μΦ(Q_I)x,x) = ∫_{Q_I}(dμF,F). Conversely, F = Φx for Φ(z) = F(z)x*, ‖x‖ = 1. ∎

*In the bidisc* (H = H²(𝔻) in the variable w) Theorem 1 reads: ν is a Carleson measure for H²(𝔻²) iff ∫_{Q_I×𝔻}|F|²dν ≤ C|I| for all arcs I and all analytic F on 𝔻² with sup_{|z|<1} ∫_𝕋|F(z,ω)|²dm(ω) ≤ 1.

### 3.3 Proof of Theorem 3

Let L = 4, N_l = L^{2l−2}, n_j = L^{2j−1}, r_l = 1−1/N_l. For 2 ≤ l ≤ d let

R_l(ζ) = Σ_{j<l} (l−j)^{-1} ζ^{−n_j} e_j*, ζ ∈ 𝕋 (a row vector),

and let μ be the measure Σ_{l=2}^d R_l(ζ)*R_l(ζ)dm(ζ) on the circles |z| = r_l, that is, ∫(dμ f,f) = Σ_l∫_𝕋|R_l(ζ)f(r_lζ)|²dm(ζ). The conjugate measure μ̄ has the rows R_l'(ζ) = Σ_{j<l}(l−j)^{-1}ζ^{n_j}e_j*; it is also the mirror image μ^∨.

*Lower bound.* Let f₀ = d^{-1/2}Σ_{j=1}^d z^{n_j}e_j, ‖f₀‖ = 1. Then R_l(ζ)f₀(r_lζ) = d^{-1/2}Σ_{j<l}(l−j)^{-1}r_l^{n_j}, and r_l^{n_j} ≥ 1−n_j/N_l ≥ 1−1/L = 3/4 for j < l. So C(μ) ≥ (9/16)d^{-1}Σ_{l=2}^d(1+1/2+…+1/(l−1))² ≥ c log² d.

*Upper bound.* Let f ∈ H²(ℂ^d) with coordinates f_j = Σ_{s≥0}f̂_j(s)z^s. The Fourier coefficient of R_l'(ζ)f(r_lζ) at ζ^p is Σ_{j<l, n_j≤p}(l−j)^{-1}r_l^{p−n_j}a_j^{(p)} with a_j^{(p)} = f̂_j(p−n_j), and Σ_pΣ_j|a_j^{(p)}|² = ‖f‖². So C(μ̄) = sup_p‖M_p‖² for the matrices M_p = ((l−j)^{-1}r_l^{p−n_j}), 2 ≤ l ≤ d, j < l, n_j ≤ p. For p < n_1 there are no entries. Let n_k ≤ p < n_{k+1} (n_{d+1} = ∞); then j ≤ k.

- Rows l ≥ k+1: the entries are nonnegative and at most 1/(l−j), l ≥ k+1, j ≤ k. By (T2) the norm of this part is at most π.
- Rows l ≤ k: here j ≤ l−1 ≤ k−1, p−n_j ≥ n_k−n_{k−1} ≥ (15/16)n_k and r_l^{p−n_j} ≤ exp(−(15/16)n_k/N_l) = exp(−(15/16)L^{2(k−l)+1}). By Cauchy–Schwarz in each row the norm of this part is at most ((π²/6)Σ_{s≥0}exp(−(15/8)4^{2s+1}))^{1/2} ≤ 0.04.

So C(μ̄) ≤ (π+0.04)² < 11. By (T7), C(μ^∨) = C(μ̄).

*Consequence.* Let S(μ̄) = S(μ) for all measures and S ≤ C(·) ≤ L·S. For the measure above C(μ) ≤ L·S(μ) = L·S(μ̄) ≤ L·C(μ̄) ≤ 11L, so L ≥ c log² d. The same with μ^∨. For dim H = ∞ identify H with ⊕_{d≥2} ℂ^d and let μ be the orthogonal sum of the measures μ_d just constructed. Since ‖μ_d(𝔻)‖ = ‖μ_d^∨(𝔻)‖ ≤ C(μ_d^∨) ≤ 11 (test on constants), μ is an operator measure, C(μ̄) = C(μ^∨) ≤ 11, and C(μ) ≥ sup_d C(μ_d) = ∞. So a property that holds for exactly the embedding measures holds for μ̄, not for μ. ∎

*Remark (invariances).* If J is the conjugation x ↦ x̄, then μ̄(E) = Jμ(E)J, so (μ̄(E)e,e) = (μ(E)Je,Je): the families {(μ(·)e,e)}_{‖e‖=1} coincide. If p is a noncommutative polynomial with real coefficients, then p(μ̄(E₁),…,μ̄(E_k)) = J p(μ(E₁),…,μ(E_k)) J has the same norm, singular values and trace up to conjugation as p(μ(E₁),…,μ(E_k)).

### 3.4 The random measure (Proposition 6)

**Proposition 6.** Let n ≥ 100, L ≥ 2000n², d ≥ 8n⁵ log L be integers and let 𝓕 be a set of at most exp(L²) harmonic functions F : 𝔻 → ℂ^d with |F| ≤ 1. There is a measure μ = Σ_J |J| R_J*R_J δ_{z_J} (finite sum over arcs J, row vectors R_J with |R_J| ≤ 2, |z_J| ≤ 1−L^{−2n}) such that

(i) ∫_{Q_I}(dμF,F) ≤ C|I| for all F ∈ 𝓕 and all arcs I;
(ii) C(μ) ≥ c log² n;
(iii) ∫_{Q_I}(dμG,G) ≤ 8n|I| sup|G|² for all arcs I and all bounded Borel functions G : 𝔻 → ℂ^d.

**Construction.** N_j = L^{2j−2}, n_j = L^{2j−1}, 1 ≤ j ≤ n, so that 1 = N_1 ≪ n_1 ≪ N_2 ≪ n_2 ≪ …, with ratio L at each step. 𝒜_j is the partition of 𝕋 into the N_j arcs from e(s/N_j) to e((s+1)/N_j); these partitions are nested and 𝒜_1 = {𝕋}; put 𝒜_0 = {𝕋}. For an arc J let ζ_J be its centre and z_J = (1−|J|)ζ_J. If J ∈ 𝒜_l and j ≤ l, J^{(j)} denotes the arc of 𝒜_j that contains J. Let u_K, K ∈ 𝒜_1 ∪ … ∪ 𝒜_n, be independent complex Gaussian vectors in ℂ^d with E u_K = 0 and E u_K u_K* = d^{-1}·1; so (u_K)_K is (2d)^{-1/2} times a standard real Gaussian vector. For J ∈ 𝒜_l, 2 ≤ l ≤ n, let

R_J = Σ_{j=1}^{l−1} (l−j)^{-1} ζ_J^{−n_j} u_{J^{(j)}}*, that is, R_J y = Σ_{j<l}(l−j)^{-1}ζ_J^{−n_j}(y,u_{J^{(j)}}),

and R_J = 0 for J ∈ 𝒜_1. Put μ = Σ_{l=2}^nΣ_{J∈𝒜_l}|J|R_J*R_J δ_{z_J}.

**The event Ω₀:** | |u_K|²−1 | ≤ n^{−2} for all K, and |(u_K,u_{K'})| ≤ n^{−2} for all K' ⊂ K, K ∈ 𝒜_i, K' ∈ 𝒜_j, i < j. On Ω₀, for every chain K_1 ⊃ K_2 ⊃ … ⊃ K_n, K_j ∈ 𝒜_j, the Gram matrix of u_{K_1},…,u_{K_n} differs from the unit matrix by a matrix of norm at most 1/n. Hence

(7) Σ_j|(y,u_{K_j})|² ≤ 2|y|², |Σ_j c_j u_{K_j}|² ≤ 2Σ_j|c_j|²; in particular |u_K|² ≤ 2 and |R_J|² ≤ 2·π²/6 < 4.

P(Ω₀) ≥ 0.9. The variable d|u_K|² is a sum of d independent exponential variables of mean 1, so P(| |u_K|²−1 | > n^{−2}) ≤ 2exp(−d/(4n⁴)) (Chernoff). Given u_{K'} with |u_{K'}|² ≤ 2, (u_{K'},u_K) is complex Gaussian with variance at most 2/d, so P(|(u_K,u_{K'})| > n^{−2}) ≤ exp(−d/(2n⁴)). There are at most 2L^{2n−2} arcs K and at most 2nL^{2n−2} pairs, and exp(−d/(4n⁴)) ≤ L^{−2n}. The sum of the probabilities is at most 2(n+2)L^{−2} ≤ 0.1.

**Proof of (iii) (on Ω₀).** If z_J ∈ Q_I and J ∈ 𝒜_l, then 1/N_l = |J| ≤ |I| and ζ_J ∈ I. For fixed l there are at most N_l|I|+1 ≤ 2N_l|I| such arcs. So Σ_{J∈𝒜_l, z_J∈Q_I}|J| ≤ 2|I|, and |R_JG(z_J)|² ≤ 4 sup|G|². ∎

**Proof of (ii) (on Ω₀).** Let u_j(ζ) = u_K for ζ ∈ K ∈ 𝒜_j. Let F_s be the Fejér kernel F_s(e(t)) = Σ_{|q|<s}(1−|q|/s)e(qt) = s^{-1}(sin πst/sin πt)² ≤ 1/(4st²), let s_j = ⌊n_j/2⌋, p_j = u_j ∗ F_{s_j} (|p_j| ≤ √2), g_j(z) = z^{n_j}p_j(z) and

f₀ = n^{−1/2}Σ_{j=1}^n g_j.

g_j is an analytic polynomial with frequencies in [n_j/2, 3n_j/2]. These intervals are disjoint, so ‖f₀‖² = n^{-1}Σ_j‖g_j‖² ≤ 2.

Let δ₀ = 1/(100n). Call J ∈ 𝒜_l good if for all j < l the normalized distance of ζ_J from the endpoints of J^{(j)} is at least δ₀|J^{(j)}|. For each j the proportion of the arcs J ∈ 𝒜_l that violate this is at most 2δ₀+L^{−2}, so at least 90% of the arcs of 𝒜_l are good. Let J ∈ 𝒜_l be good, l ≥ 2.

- Let i < l. By Bernstein's inequality |g_i(z_J)−g_i(ζ_J)| ≤ |J|·(3n_i/2)√2 ≤ 3n_{l−1}/N_l = 3/L. Further |p_i(ζ_J)−u_i(ζ_J)| ≤ 2√2·2∫_{δ₀/N_i}^∞ dt/(4s_it²) = √2N_i/(s_iδ₀) ≤ 430n/L, since s_i ≥ n_i/3. So g_i(z_J) = ζ_J^{n_i}u_{J^{(i)}}+O*(433n/L) (O*(a) = a vector of norm at most a).
- Let i ≥ l. The function z^{−⌈n_i/2⌉}g_i(z) is analytic and bounded by √2, so |g_i(z_J)| ≤ √2(1−1/N_l)^{n_i/2} ≤ √2e^{−L/2}.

Since |R_J| ≤ 2 and L ≥ 2000n², all errors together contribute at most 2n·433n/L+2√2ne^{−L/2} ≤ 1. By the definition of Ω₀,

n^{1/2}R_Jf₀(z_J) = Σ_{i,j<l}(l−j)^{-1}ζ_J^{n_i−n_j}(u_{J^{(i)}},u_{J^{(j)}}) + O*(1), so n^{1/2}|R_Jf₀(z_J)| ≥ (1−2/n)Σ_{j<l}(l−j)^{-1} − 1.

For l ≥ n/2+1 the right side is at least (1−2/n)log(n/2)−1 ≥ ½log n. Hence ∫(dμf₀,f₀) ≥ Σ_{l≥n/2+1}0.9·n^{-1}·¼log² n ≥ 0.1 log² n, and C(μ) ≥ 0.05 log² n. ∎

**Proof of (i).** *Step a (special arcs).* For 0 ≤ k ≤ n−1 let 𝓘_k be the set of arcs that are unions of consecutive arcs of 𝒜_{k+1} and are contained in an arc of 𝒜_k; 𝓘 = ∪𝓘_k. For I ∈ 𝓘_k put V_I = Σ_{l=k+1}^nΣ_{J∈𝒜_l, J⊂I}|J||R_JF(z_J)|². It is enough to show V_I ≤ C|I| for all I ∈ 𝓘. Indeed, let I be any arc. If |I| < 1/N_n, Q_I contains no point z_J. Otherwise let k be such that 1/N_{k+1} ≤ |I|, and |I| < 1/N_k if k ≥ 1. If z_J ∈ Q_I, then |J| ≤ |I|, so J ∈ 𝒜_l with l ≥ k+1. I meets at most two arcs K of 𝒜_k. For each of them the union I_K of the arcs of 𝒜_{k+1} in K that meet I belongs to 𝓘_k, |I_K| ≤ |I|+2/N_{k+1} ≤ 3|I|, and every J with z_J ∈ Q_I is contained in one of the I_K. So ∫_{Q_I}(dμF,F) ≤ ΣV_{I_K} ≤ 6C|I|. Note #𝓘 ≤ 1+Σ_{k=1}^{n−1}N_kL⁴ ≤ 3L^{2n}.

*Step b (decomposition).* Fix F ∈ 𝓕, I ∈ 𝓘_k and K ∈ 𝒜_k with I ⊂ K. For J ∈ 𝒜_l, J ⊂ I, l ≥ k+1 write

R_JF(z_J) = Σ_{j<l}(l−j)^{-1}ζ_J^{−n_j}(F(z_J),u_{J^{(j)}}) = a_J+b_J+c_J,

where a_J is the sum over j ≤ k−1, b_J over j ∈ {k,k+1}, c_J over j ≥ k+2 (j ≥ 1 and j < l always).

*Step c (old levels, deterministic).* Assume Ω₀. For j ≤ k−1, J^{(j)} = K^{(j)}, and |ζ_J^{−n_j}−ζ_I^{−n_j}| ≤ 2πn_j|I| ≤ 2πn_{k−1}/N_k = 2π/L. So a_J = β_lF(z_J)+e_J with

β_l = Σ_{j≤k−1}(l−j)^{-1}ζ_I^{−n_j}u_{K^{(j)}}*, |e_J| ≤ 9(1+log n)/L,

and Σ_{l,J}|J||e_J|² ≤ 81n(1+log n)²L^{−2}|I| ≤ |I|. For the main part we use the following domination, which does not depend on l. By (T5) with h = |J|, |J|P_{z_J}(ζ) ≤ 8(1+2t_J/h)^{−2}, where t_J is the normalized distance between ζ and ζ_J. The centres ζ_J, J ∈ 𝒜_l, are h-separated; so Σ_{J∈𝒜_l,J⊂I}|J|P_{z_J}(ζ) ≤ 16Σ_{s≥0}(1+2s)^{−2} = 2π² < 20, and at normalized distance t > 0 from I the sum is at most (|I|/h)·2h²/t² ≤ 2|I|²/t². With w_I = min(20, 2|I|²/t²) we get, for every l ≥ k+1,

(8) Σ_{J∈𝒜_l,J⊂I}|J|F(z_J)F(z_J)* ≤ Σ_J|J|∫FF*P_{z_J}dm ≤ G := ∫_𝕋FF*w_I dm, tr G ≤ ∫w_I dm ≤ C|I|.

(The first inequality is the Cauchy–Schwarz inequality for |(F(z),x)|² = |∫(F,x)P_zdm|².) Hence

Σ_{l≥k+1}Σ_J|J||β_lF(z_J)|² ≤ Σ_lβ_lGβ_l* = tr(GΣ_lβ_l*β_l) ≤ ‖Σ_lβ_l*β_l‖·tr G.

For y ∈ ℂ^d, Σ_{l≥k+1}|β_ly|² = Σ_{l≥k+1}|Σ_{j≤k−1}(l−j)^{-1}y_j|² with y_j = ζ_I^{−n_j}(y,u_{K^{(j)}}); by (T2) and (7) this is at most π²Σ|y_j|² ≤ 2π²|y|². So Σ_{l,J}|J||a_J|² ≤ C|I|.

*Step d (levels k and k+1).* By (7), |(F(z_J),u)|² ≤ 2, so |b_J|² ≤ 4(l−k)^{−2}+4·1[l≥k+2](l−k−1)^{−2}, and Σ_{l,J}|J||b_J|² ≤ C|I|.

*Step e (new levels, random).* Let X = Σ_lΣ_{J∈𝒜_l,J⊂I}|J||c_J|². For fixed J the vectors u_{J^{(j)}} are independent, so E|c_J|² = Σ_j(l−j)^{−2}|F(z_J)|²/d ≤ 2/d and EX ≤ 2n|I|/d ≤ |I|. X^{1/2} is a seminorm of the family (u_M), M ∈ 𝒜_j, j ≥ k+2, M ⊂ I. For arbitrary vectors v_M in the place of u_M let α_j(ζ) = |v_M| for ζ ∈ M ∈ 𝒜_j. Since |F| ≤ 1,

X(v) ≤ Σ_l∫_I(Σ_{k+2≤j<l}(l−j)^{-1}α_j)²dm ≤ (1+log n)²∫_IΣ_{j≥k+2}α_j²dm ≤ (1+log n)²N_{k+2}^{-1}Σ_M|v_M|²

(Schur test: the row and column sums of ((l−j)^{-1})_{j<l≤n} are at most 1+log n; and |M| ≤ 1/N_{k+2}). So X^{1/2} is a Lipschitz function of a standard Gaussian vector with λ² = (1+log n)²/(2dN_{k+2}). By (T3) with t = |I|^{1/2}, and since |I| ≥ 1/N_{k+1},

P(X^{1/2} ≥ 2|I|^{1/2}) ≤ exp(−|I|dN_{k+2}/(1+log n)²) ≤ exp(−dL²/(1+log n)²).

*Step f (union bound).* The function F is fixed before the vectors are chosen. The probability that X > 4|I| for some F ∈ 𝓕 and I ∈ 𝓘 is at most exp(L²)·3L^{2n}·exp(−dL²/(1+log n)²) ≤ 0.1, because d/(1+log n)² ≥ 8n⁵log L/(1+log n)² ≥ 2+2n log L. So with probability at least 0.8, Ω₀ holds and V_I ≤ 3Σ_{l,J}|J|(|a_J|²+|b_J|²+|c_J|²) ≤ C|I| for all F ∈ 𝓕, I ∈ 𝓘. Any outcome in this event gives the measure. (|z_J| ≤ 1−1/N_n ≤ 1−L^{−2n}.) ∎

*Remark.* The steps c and d say what a test function can do with the vectors of the past; there it gains only a constant (Hilbert's inequality). Step e says that a function that was fixed in advance does not correlate with the vectors of the future. The function f₀ is built from all vectors.

### 3.5 Proof of Theorem 2 and its corollaries

**Parameters.** Let ε ∈ (0,1), n = ⌊d^{ε/6}⌋, L = ⌈exp(d^{1−ε})⌉. For d ≥ d₀(ε) we have n ≥ 100, L ≥ 2000n², 8n⁵log L ≤ 16d^{1−ε/6} ≤ d and L^{2n} ≤ exp(4d^{1−5ε/6}) ≤ e^d. So Proposition 6 applies to every family 𝓕 of at most exp(L²) functions, the measure lives on {|z| ≤ 1−e^{−d}}, and C(μ) ≥ c log² n ≥ c(ε/7)²log² d. For d < d₀(ε) take μ = e₁e₁*δ₀: ∫(dμf,f) = |(f(0),e₁)|² ≤ ‖f‖² and C(μ) = 1 (in (ii) also ∫(dμΘg,Θg) ≤ |g(0)|²); so the statements hold if c_ε is small.

**(i).** Choose f₁,…,f_s ∈ T, s ≤ exp(exp(d^{1−ε})), such that every f ∈ T has distance at most 2/d from one of them in the metric of the theorem. Write f_i = p_i+q̄_i, p_i ∈ H²(ℂ^d), q_i ∈ H²(ℂ^d), q_i(0) = 0 (complex conjugation of the coordinates), and p_i = h_iF_i, q_i = h_i'F_i' as in (T6). Let 𝓕 consist of the harmonic functions F_i and F̄_i'; it has at most 2s ≤ exp(L²) elements. With μ from Proposition 6, (i) and (T1),

∫(dμf_i,f_i) ≤ 2∫|h_i|²(dμF_i,F_i)+2∫|h_i'|²(dμF̄_i',F̄_i') ≤ C(‖h_i‖²+‖h_i'‖²) = C‖f_i‖² ≤ C.

For f ∈ T and the corresponding f_i, (iii) with I = 𝕋 gives (∫(dμf,f))^{1/2} ≤ C^{1/2}+(8n·4/d²)^{1/2} ≤ C'. Divide μ by C'². ∎

**(ii).** Let Θ₁,…,Θ_s ∈ 𝒯 be chosen in the same way and let 𝒩 be a ½-net of the unit sphere of ℂ^N, #𝒩 ≤ 5^{2N} ≤ e^{4d}. Apply Proposition 6 to 𝓕 = {Θ_ix : x ∈ 𝒩}; it has at most exp(exp(d^{1−ε})+4d) ≤ exp(L²) elements. For the positive matrices G_{Θ,I} = ∫_{Q_I}Θ*dμΘ, (i) gives (G_{Θ_i,I}x,x) ≤ C|I| for x ∈ 𝒩, hence ‖G_{Θ_i,I}‖ ≤ 4C|I|. If ‖Θ−Θ_i‖ ≤ 2/d on the support of μ, then by (iii) ‖G_{Θ,I}‖^{1/2} ≤ ‖G_{Θ_i,I}‖^{1/2}+(8n|I|·4/d²)^{1/2} ≤ C'|I|^{1/2}. So the M_N-valued measure Θ*μΘ has intensity at most C for every Θ ∈ 𝒯, and Lemma 0 in dimension N gives ∫(dμΘg,Θg) ≤ C log²(N+1)‖g‖². Divide μ by C log²(N+1). ∎

**The double exponent is sharp.** Let f be in the unit ball of H²(ℂ^d), r = 1−e^{−d}, and let s be the partial sum of f of degree less than k = ⌈3de^d⌉. On |z| ≤ r, |f−s| ≤ (Σ_{q≥k}r^{2q})^{1/2} ≤ r^k(1−r)^{−1/2} ≤ e^{−3d+d/2} ≤ 1/(2d). The polynomials of degree less than k form a space of real dimension 2dk, and |s| ≤ k^{1/2}‖s‖ on 𝔻. So the unit ball is covered by (1+4dk^{1/2})^{2dk} ≤ exp(exp(Cd)) balls of radius 1/d.

**Corollary 2A.** Apply the theorem with ε/2 instead of ε; we must show that the logarithm of the covering number is at most exp(d^{1−ε/2}) for large d. Let r = 1−e^{−d}.

(a) On |z| ≤ r the function k̂_λ = (1−|λ|²)^{1/2}(1−λ̄z)^{−1} is bounded by 2e^{d} and depends on λ ∈ 𝔻 in a Hölder-½ way with constant at most Ce^{2d}. The family (λ,x) has 2+2d real parameters, so the logarithm of the covering number is at most Cd².

(b) By (ii) with N = 1 it is enough to cover the family {Θx}. By Potapov's theorem a rational inner function of degree at most k is Θ = UB₁⋯B_k with U unitary and B_i = 1−P_i+b_{λ_i}P_i, b_λ(z) = (z−λ)/(1−λ̄z), P_i orthogonal projections of rank ≤ 1, λ_i ∈ 𝔻. On |z| ≤ r, ‖B−B'‖ ≤ 4‖P−P'‖+2e^{2d}|λ−λ'|, and all factors are contractions. So there are at most C(k+1)d² parameters, the Lipschitz constant is at most C(k+1)e^{2d}, and the logarithm of the covering number is at most C(k+1)d²(d+log(k+1)) ≤ exp(d^{1−ε/2}) if k ≤ exp(d^{1−ε}) and d is large.

(c) On |z| ≤ r, |z^q| ≤ exp(−qe^{−d}) ≤ exp(−e^d) for q ≥ e^{2d}; so with an error of at most 2k exp(−e^d) we may assume that the spectra lie in {0,…,⌈e^{2d}⌉}. Then N_i = U_iΛ_iU_i*, there are at most (e^{2d}+2)^d matrices Λ_i, and ‖Uz^ΛU*−U'z^ΛU'*‖ ≤ 2‖U−U'‖. The logarithm of the covering number is at most Ckd³(1+log k).

For functions with values in N-dimensional subspaces take for 𝒯 the constant isometries ℂ^N → ℂ^d in (ii). (This last statement also follows directly from (★): apply the lower bound in dimension d and the upper bound in dimension N.) ∎

**Corollary 2B.** Let μ_i be the measure of (i) for T_i = P_{H_i}T; we may add all constants of norm ≤ 1 to T_i (this only requires a slightly smaller ε), so ‖μ_i(𝔻)‖ ≤ 1. Pass to a subsequence with c_εlog²d_i ≥ 4^i and put μ = Σ_i2^{−i}μ_i (μ_i acts on H_i). Then ∫(dμf,f) = Σ_i2^{−i}∫(dμ_iP_{H_i}f,P_{H_i}f) ≤ 1 for f ∈ T, and C(μ) ≥ 2^{−i}4^i for all i. ∎

### 3.6 Proof of Theorem 4

Notation: J_μ : H²(ℂ^d) → L²(μ) is the embedding (defined on polynomials). For a bounded Borel function g the vector J_μ^*g = ∫(1−z̄ζ)^{-1}dμ(z)g(z) satisfies (J_μ^*g,f) = ∫(dμ g,f) for polynomials f. In this section A = A(μ), ι = Int(μ).

**A ≤ C(μ):** ‖J_μ^*g‖² ≤ C(μ)∫(dμg,g) with g = 1_{Q_I}x.

**ι ≤ CA:** Let |x| = 1, Q = Q_I, κ₀ = (μ(Q)x,x), λ = (1−|I|)ζ_I, k_λ = (1−λ̄z)^{-1}. For z ∈ Q, Re(1−λ̄z) ≥ |I| and |1−λ̄z| ≤ C|I|, so Re k_λ(z) ≥ c/|I|. Hence cκ₀/|I| ≤ Re∫_Q \overline{k_λ(z)}(dμ(z)x,x) = Re(J_μ^*(1_Qx),k_λx) ≤ (Aκ₀)^{1/2}|I|^{−1/2}, that is, κ₀ ≤ CA|I|.

**Lemma 7.** Let g : 𝔻 → ℂ^d be measurable, g = 0 on |w| < 5/8 and ∫|g|²(1−|w|²)³dA < ∞. Then there is u with ∂̄u = g and ∫|u|²dv ≤ C∫|g|²(1−|w|²)²dv, dv = (2/π)log(1/|z|)dA.

*Proof.* Let u(z) = π^{-1}∫((1−|w|²)/(1−w̄z))²g(w)(z−w)^{-1}dA(w); by the Cauchy–Schwarz inequality ∫|g|(1−|w|²)²dA < ∞, so u is defined a.e. The square is analytic in z and equals 1 at z = w; so ∂̄u = g. With U = |u|(1−|z|²)^{1/2}, G = |g|(1−|w|²)^{3/2} we have U ≤ π^{-1}∫K(z,w)G(w)dA(w), K(z,w) = (1−|z|²)^{1/2}(1−|w|²)^{1/2}|1−w̄z|^{−2}|z−w|^{−1}. K is symmetric, and for p(w) = (1−|w|²)^{−1/2}

∫K(z,w)p(w)dA(w) = (1−|z|²)^{1/2}∫|1−w̄z|^{−2}|z−w|^{−1}dA(w) ≤ Cp(z):

on |w−z| ≤ (1−|z|)/2 use |1−w̄z| ≥ 1−|z|; elsewhere |1−w̄z| ≤ 5|w−z| and ∫|1−w̄z|^{−3}dA(w) ≤ C/(1−|z|). By Schur's test ∫|u|²(1−|z|²)dA ≤ C∫|g|²(1−|w|²)³dA. For |z| ≥ 1/4 we have log(1/|z|) ≤ C(1−|z|²). For |z| < 1/4, |u(z)| ≤ C∫|g|(1−|w|²)²dA ≤ C(∫|g|²(1−|w|²)³dA)^{1/2}, and log(1/|z|) is integrable. Finally log(1/|w|) ≥ (1−|w|²)/2. ∎

**The upper bound C(μ) ≤ C log(d+1)·A.** Let μ' be the restriction of μ to |z| < 3/4. Since |f(z)|² ≤ (1−|z|²)^{−1}‖f‖², C(μ') ≤ C‖μ(𝔻)‖ ≤ Cι. So we may study μ'' = μ−μ' instead of μ; we write m, ρ, M for the functions of Section 3.1 (Steps 1, 2) that belong to μ''. They satisfy (1)–(5), and m, ρ vanish on |z| < 5/8. By (3), ‖ρ(z)‖ ≤ Cι(1−|z|)^{−2}.

*The identity.* Let f be a polynomial. Since −∂∂̄M = ρ, ∂f* = 0 and M_{z̄} = (M_z)*,

∂∂̄(Mf,f) = −(ρf,f)+2Re(∂M f,f')+(Mf',f').

By (5), M ≥ 0 and r → 1, and by ∫|f'|²dv ≤ ‖f‖²,

(9) ∫(mf,f)dA = ∫(ρf,f)dv ≤ (M(0)f(0),f(0))+2∫|∂M f||f'|dv+∫(Mf',f')dv ≤ Cι‖f‖²+2(∫|∂M f|²dv)^{1/2}‖f‖.

Let κ be the operator measure (∂M)*(∂M)dv. By Lemma 0, ∫|∂M f|²dv = ∫(dκ f,f) ≤ C log²(d+1)Int(κ)‖f‖². With (1), (9) and C(μ) ≤ C(μ')+C(μ''),

(10) C(μ) ≤ Cι+C log(d+1)·Int(κ)^{1/2}.

*Claim:* Int(κ) ≤ C(Aι+ι²). By (10) and ι ≤ CA the claim gives C(μ) ≤ C log(d+1)·A.

*Proof of the claim.* Let |x| = 1 and let I be an arc. If |I| ≤ 1/32, let μ₁ be the restriction of μ to Q_{8I} (8I is the concentric arc of length 8|I|; Q_{8I} ⊂ {|z| ≥ 3/4}). If |I| > 1/32, let μ₁ = μ''; {|z| ≥ 3/4} is the union of four disjoint boxes over arcs of length 1/4. In both cases

(11) ‖J_μ^*(1_{E}x)‖² ≤ CAι|I|, where E is the set on which μ₁ lives.

Let μ₂ = μ''−μ₁ and let m_i, ρ_i, M_i belong to μ_i, so m = m₁+m₂, M = M₁+M₂.

(α) *Near part.* By (3) and Step 2, |ρ₁x|² ≤ ‖ρ₁‖(ρ₁x,x) ≤ Cι(1−|z|)^{−2}(ρ₁x,x). So by Lemma 7 with g = −ρ₁x there is u₁ with ∂̄u₁ = −ρ₁x and

‖u₁‖²_{L²(dv)} ≤ Cι∫(ρ₁x,x)dv = Cι(μ₁(𝔻)x,x) ≤ Cι²|I|.

Since ∂̄(∂M₁x) = −ρ₁x, the function h = ∂M₁x−u₁ is analytic. Let g be a vector polynomial with g(0) = 0. By (5) for u = (M₁x,g), ∂∂̄u = −(ρ₁x,g)+(∂M₁x,g'), and r → 1,

(12) ∫(∂M₁x,g')dv = ∫(ρ₁x,g)dv = ∫(m₁x,g)dA = ∫(dμ₁x,g) = (J_μ^*(1_Ex),g).

(The boundary term tends to 0: |M₁x| ≤ ‖M₁‖^{1/2}(M₁x,x)^{1/2}, and ∫_𝕋(M₁(rζ)x,x)dm = ∫min(log(1/r),log(1/|w|))(log(1/|w|))^{−1}(m₁x,x)dA → 0. The third equality is (2). Absolute convergence: ∂_zγ(z,w) = −½(1−|w|²)/((1−w̄z)(z−w)), so ∫|∂_zγ(z,w)|dv(z) ≤ C(1−|w|) for |w| ≥ 5/8 and ∫|∂M₁x|dv ≤ C∫‖m₁‖dA < ∞.) Since ‖g'‖_{L²(dv)} = ‖g‖, (12) gives |∫(h,g')dv| ≤ (‖J_μ^*(1_Ex)‖+‖u₁‖)‖g'‖ for all such g. The monomials are orthogonal in L²(dv), so h ∈ L²(dv). Let Π be the orthogonal projection of L²(dv;ℂ^d) onto the analytic functions; the functions g' are dense in its range. By (12), ‖h+Πu₁‖ ≤ ‖J_μ^*(1_Ex)‖, hence

∫_𝔻|∂M₁x|²dv = ‖(h+Πu₁)+(1−Π)u₁‖² ≤ 2‖J_μ^*(1_Ex)‖²+2‖u₁‖² ≤ C(Aι+ι²)|I|.

(β) *Far part* (only for |I| ≤ 1/32). Let z ∈ Q_I and let w be in the support of m₂, w ∈ D_{w'}, w' ∉ Q_{8I}. If 1−|w'| > 8|I|, then 1−|w| ≥ 6|I| and |z−w| ≥ (1−|w|)−(1−|z|) ≥ (5/6)(1−|w|). Otherwise the normalized distance of w'/|w'| from z/|z| is at least 3.5|I|, so |z−w'| ≥ 14|I|−9|I| = 5|I| and |z−w| ≥ 3|I|, while 1−|w| ≤ 10|I|. In both cases |z−w| ≥ 3|I| and |1−w̄z| ≤ 2(1−|w|)+|z−w| ≤ C|z−w|; also |1−w̄z| ≥ |z−w|. So |∂_zγ(z,w)| ≤ C(1−|w|²)|1−w̄z|^{−2}, and for unit vectors y

|(∂M₂(z)x,y)| ≤ C∫_{|1−w̄z|≥3|I|}|1−w̄z|^{−2}(m₂x,x)^{1/2}(m₂y,y)^{1/2}dA(w) ≤ Cι/|I|

by Cauchy–Schwarz and Int(μ̂) ≤ Cι. Hence ∫_{Q_I}|∂M₂x|²dv ≤ C(ι/|I|)²∫_{Q_I}(1−|z|)dA ≤ Cι²|I|.

(α) and (β) give (κ(Q_I)x,x) = ∫_{Q_I}|∂Mx|²dv ≤ C(Aι+ι²)|I|. This proves the claim and the upper bound. ∎

**Sharpness.** Let b_q = q^{−1}(1+log q)^{−1/2} (q ≥ 1), let L ≥ C₃d² be an integer (C₃ absolute, large), N_l = L^{2l−2}, n_j = L^{2j−1}, r_l = 1−1/N_l, and let μ be the sum of the measures

R_l(ζ)*R_l(ζ)dm(ζ) on |z| = r_l, 2 ≤ l ≤ d+1, R_l(ζ) = Σ_{j<l}b_{l−j}ζ^{−n_j}e_j*, and 1·dm on |z| = r_{d+2}.

*Lower bound for C(μ).* For f₀ = d^{−1/2}Σ_{j≤d}z^{n_j}e_j we get, as in Section 3.3, |R_l(ζ)f₀(r_lζ)| ≥ ¾d^{−1/2}Σ_{q<l}b_q ≥ (3/2)d^{−1/2}((1+log l)^{1/2}−1), and |R_2f₀| ≥ ¾d^{−1/2}. So C(μ) ≥ c log d.

*Upper bound for A(μ).* Let S_{ij} = Σ_{l>max(i,j)}b_{l−i}b_{l−j} (sum over all integers l; the finite sums are smaller). For s = |i−j| ≥ 1,

(13) S_{ij} ≤ b_sΣ_{q≤s}b_q+Σ_{q>s}b_q² ≤ s^{−1}(1+log s)^{−1/2}·2(1+log s)^{1/2}+1/s = 3/|i−j|, and S_{ii} ≤ π²/6.

So by (T2), for every k: the corner (S_{ij})_{i>k≥j} has norm at most 3π, and the matrix (Σ_{l>k}b_{l−i}b_{l−j})_{i,j≤k} = B*B, B = (b_{l−i})_{l>k≥i}, has norm at most π².

Let I be an arc and |x| = 1. If |I| < 1/N_{d+2}, then μ(Q_I) = 0. Otherwise let k ∈ {0,…,d+1} be such that 1/N_{k+1} ≤ |I|, and |I| < 1/N_k if k ≥ 1. The last circle gives (μ(Q_I)x,x) ≥ |I|. So it is enough to show |∫_{Q_I}(dμf,x)| ≤ C|I|^{1/2} for polynomials f with ‖f‖ ≤ 1. The last circle contributes at most |I|^{1/2}. The other circles in Q_I have l ≥ k+1 and contribute

Σ_{l=max(2,k+1)}^{d+1}Σ_{i,j<l}b_{l−i}b_{l−j}x̄_i∫_Iζ^{n_i−n_j}f_j(r_lζ)dm(ζ).

*Replacing f_j(r_lζ) by f_j(ζ).* Let q_{l,j}(ζ) = Σ_{i<l}b_{l−i}x̄_iζ^{n_i−n_j}, a trigonometric polynomial of degree at most 2n_{l−1}, |q_{l,j}| ≤ 2. Since f_j(r_l·) = P_{r_l}∗f_j, the replacement changes the sum by Σ_{l,j}b_{l−j}∫(P_{r_l}∗(1_Iq_{l,j})−1_Iq_{l,j})f_jdm. With h = 1/N_l: at distance t from the endpoints of I, |P_{r_l}∗1_I−1_I| ≤ min(1,8h/t), so ‖P_{r_l}∗1_I−1_I‖ ≤ Ch^{1/2}; and |q_{l,j}(ζ')−q_{l,j}(ζ)| ≤ C min(1,n_{l−1}t) for points at distance t, so by (T5) and Schur's test ‖P_{r_l}∗(1_Iq_{l,j})−q_{l,j}·P_{r_l}∗1_I‖ ≤ Cn_{l−1}h(1+log(1/(n_{l−1}h)))|I|^{1/2} = CL^{−1}(1+log L)|I|^{1/2}. So the change is at most CΣ_{l≥k+1}(N_l^{−1/2}+L^{−1}(1+log L)|I|^{1/2}) ≤ C|I|^{1/2}, because Σ_{l≥k+1}N_l^{−1/2} ≤ 2N_{k+1}^{−1/2} ≤ 2|I|^{1/2} and dL^{−1}(1+log L) ≤ 1.

*Main term.* It is Σ_{i,j}S^{(k)}_{ij}x̄_ic_{ij} with c_{ij} = ∫_Iζ^{n_i−n_j}f_jdm and S^{(k)}_{ij} = Σ_{max(i,j,k)<l≤d+1}b_{l−i}b_{l−j} ≤ S_{ij}. By (13), Σ_j(S^{(k)}_{ij})² ≤ C for all i.

- i > k. For fixed j the frequencies n_i−n_j, i > k, have gaps at least n_{k+2}−n_{k+1} ≥ n_{k+1} = LN_{k+1} ≥ 1/|I|. By the large sieve inequality in its dual form (Montgomery–Vaughan) Σ_{i>k}|c_{ij}|² ≤ C|I|∫_I|f_j|²dm. By Cauchy–Schwarz, first in j and then in i, this part is at most C(Σ_{i>k}Σ_j|c_{ij}|²)^{1/2} ≤ C|I|^{1/2}.
- i = k. At most |x_k|(Σ_jS_{kj}²)^{1/2}(Σ_j|c_{kj}|²)^{1/2} ≤ C|I|^{1/2}, since |c_{kj}|² ≤ |I|∫_I|f_j|².
- i ≤ k−1. On I we have |ζ^{n_i}−ζ_I^{n_i}| ≤ 2πn_{k−1}/N_k = 2π/L. With c_j' = ∫_Iζ^{−n_j}f_jdm, |c_{ij}−ζ_I^{n_i}c_j'| ≤ (2π/L)|I|^{1/2}(∫_I|f_j|²)^{1/2}; the error is at most C‖S‖L^{−1}|I|^{1/2} ≤ C(1+log d)L^{−1}|I|^{1/2}. The main part is Σ_jv_jc_j' with v_j = Σ_{i≤k−1}S^{(k)}_{ij}x̄_iζ_I^{n_i}. For j > k the matrix is dominated by the corner of S, for j ≤ k it is dominated by B*B; so |v| ≤ C, and the main part is at most C(Σ_j|c_j'|²)^{1/2} ≤ C|I|^{1/2}.

So ‖J_μ^*(1_{Q_I}x)‖² ≤ C|I| ≤ C(μ(Q_I)x,x), that is, A(μ) ≤ C. ∎

### 3.7 Proof of Theorem 5

**Construction.** Let n ≥ 1 and let 𝒱 be the full binary tree of depth n: the root has depth 0, there are 2^k vertices of depth k, the vertices of depth n are the leaves. v ≤ v' means that v = v' or v is an ancestor of v'. Number 𝒱 by 0,1,…,2^{n+1}−2 in two ways, a(·) and b(·): both orders visit a vertex before its descendants; after a vertex, a visits first the left and then the right subtree, b first the right and then the left subtree. Hence

(14) if v < v', then a(v) < a(v') and b(v) < b(v'); if v, v' are incomparable, exactly one of a(v) < a(v'), b(v) < b(v') holds.

Let q ≥ 2^{40n+40} be an integer and let 𝒟_i be the partition of 𝕋 into q^i equal arcs. For v ∈ 𝒱 of depth ≥ 1 a *v-cell* is a rectangle X×Y with X ∈ 𝒟_{a(v)+1}, Y ∈ 𝒟_{b(v)+1}. The v-cells form a partition of 𝕋²; for v < v' the partition into v'-cells is finer. For the root let 𝕋² be the only cell. Let ε_v(Q), depth(v) ≥ 1, Q a v-cell, be independent with P(ε = 0) = P(ε = 1) = ½. For a leaf u let

E^u = {p ∈ 𝕋² : ε_v(Q) = 1 for all v ≤ u of depth ≥ 1, Q the v-cell that contains p}.

Let θ = 1/(1000n), h_u = q^{−a(u)−3/2}, h_u' = q^{−b(u)−3/2}, and let I_u be the set of all p = (x,y) such that for every v ≤ u of depth ≥ 1 and the v-cell X×Y ∋ p the normalized distances of x from the endpoints of X and of y from the endpoints of Y are at least θ|X|, θ|Y|. For f ∈ L²(𝕋²) let 𝒫_uf(x,y) = f((1−h_u)x,(1−h_u')y) (harmonic extension in both variables); 𝒫_u is a self-adjoint contraction of L²(𝕋²). Let ν be the sum over the leaves u of the images of the measures 1_{E^u∩I_u}dm₂ under (x,y) ↦ ((1−h_u)x,(1−h_u')y), so

∫|f|²dν = Σ_u∫_{E^u∩I_u}|𝒫_uf|²dm₂.

ν lives on {|z|,|w| ≤ 1−q^{−2^{n+1}}}.

**Lemma 8 (a fixed function).** Let f ∈ L²(𝕋²), ‖f‖ ≤ 1. Then P(∫|f|²dν > 4) ≤ n·exp(−q^{1/16}/(4n²)).

*Step 1 (influential cells).* Let δ = q^{−1/16}. For a leaf u, v ≤ u and a v-cell Q let A_u(Q) = ∫_{Q∩I_u}|𝒫_uf|²dm₂, and let m(v,Q) = max_{u≥v}A_u(Q). Call (v,Q), depth(v) ≥ 1, influential if m(v,Q) > δ; let 𝒜 be the set of these pairs. If v < v' and Q' ⊂ Q, then m(v',Q') ≤ m(v,Q). So for a leaf u and a u-cell R the influential pairs among (v,Q_v(R)), v ≤ u (Q_v(R) is the v-cell that contains R), form an initial segment of the path; let i(u,R) be their number. Since Σ_QA_u(Q) ≤ ‖𝒫_uf‖² ≤ 1, for each v at most 2^n/δ cells are influential, and #𝒜 ≤ 2^{2n+1}/δ. Let ε_v*(Q) = 1 for influential pairs and ε_v*(Q) = ε_v(Q) for the others, and

Y* = Σ_uΣ_{R u-cell}A_u(R)Π_{v≤u, depth(v)≥1}ε_v*(Q_v(R)) ≥ ∫|f|²dν.

*Step 2 (EY* ≤ 3).* We have EY* = Σ_{u,R}A_u(R)2^{−n+i(u,R)}. The terms with i(u,R) = 0 give at most 2^{−n}Σ_u‖𝒫_uf‖² ≤ 1. For α = (v,Q) ∈ 𝒜 and a leaf u ≥ v let S_{α,u} be the intersection of I_u with the union of the u-cells R ⊂ Q for which i(u,R) = depth(v), and φ_{α,u} = 1_{S_{α,u}}𝒫_uf. There are 2^{n−depth(v)} leaves u ≥ v, so the terms with i(u,R) = depth(v), Q_v(R) = Q give

Σ_{u≥v}2^{−n+depth(v)}‖φ_{α,u}‖² ≤ ‖φ_α‖², φ_α = φ_{α,u(α)}, S_α = S_{α,u(α)},

where u(α) is a leaf for which ‖φ_{α,u}‖ is maximal. So EY* ≤ 1+X, X = Σ_{α∈𝒜}‖φ_α‖². Let ψ_α = 𝒫_{u(α)}φ_α. Then ‖φ_α‖² = (𝒫_{u(α)}f,φ_α) = (f,ψ_α), hence

X = (f,Σ_αψ_α) ≤ ‖Σ_αψ_α‖ and X² ≤ Σ_α‖ψ_α‖²+Σ_{α≠β}|(ψ_α,ψ_β)| ≤ X+Σ_{α≠β}|(ψ_α,ψ_β)|.

*Claim.* |(ψ_α,ψ_β)| ≤ 2q^{−1/4} for α ≠ β in 𝒜.

The claim gives X² ≤ X+(2^{2n+1}q^{1/16})²·2q^{−1/4} = X+2^{4n+3}q^{−1/8} ≤ X+1, so X < 2 and EY* ≤ 3.

*Step 3 (proof of the claim).* Let η = 8000nq^{−1/2}.

(a) Let v ≤ u, depth(v) ≥ 1, u a leaf, let W be a union of v-cells and let φ ∈ L²(𝕋²) vanish outside I_u∖W. Then ‖1_W𝒫_uφ‖ ≤ η‖φ‖. Indeed, let p' = (x',y') ∈ I_u∖W lie in the v-cell X×Y and let p = (x,y) ∈ W. Then p ∉ X×Y, so |x−x'| ≥ θ|X| or |y−y'| ≥ θ|Y| (normalized distances). By (T5) and Schur's test the norm is at most 4h_u/(θ|X|)+4h_u'/(θ|Y|) ≤ 8q^{−1/2}/θ = η, because h_u ≤ q^{−1/2}|X| and h_u' ≤ q^{−1/2}|Y|. In particular ‖1_{𝕋²∖Q}ψ_α‖ ≤ η for α = (v,Q) (note ‖φ_α‖ ≤ 1).

(b) Let u be a leaf, v' a vertex incomparable with u, Q' = X'×Y' a v'-cell. Then ‖1_{Q'}𝒫_uφ‖ ≤ 2^{1/2}q^{−1/4}‖φ‖ for all φ ∈ L²(𝕋²). By (14) and symmetry let a(u) < a(v'). For fixed y the function 𝒫_uφ(·,y) is the convolution of a Poisson kernel P with 1−|z| = h_u and a function φ^y with ∫‖φ^y‖²dm(y) ≤ ‖φ‖². By (T5), |𝒫_uφ(x,y)|² ≤ (2/h_u)‖φ^y‖², so ‖1_{Q'}𝒫_uφ‖² ≤ (2|X'|/h_u)‖φ‖², and |X'|/h_u = q^{a(u)−a(v')+1/2} ≤ q^{−1/2}.

Now let α = (v,Q), β = (v',Q'), u = u(α).

- Q∩Q' = ∅. Then |(ψ_α,ψ_β)| ≤ ‖1_{𝕋²∖Q}ψ_α‖+‖1_{𝕋²∖Q'}ψ_β‖ ≤ 2η by (a).
- Q∩Q' ≠ ∅ and v' is incomparable with u. By (b) and (a), |(ψ_α,ψ_β)| ≤ ‖1_{Q'}ψ_α‖+‖1_{𝕋²∖Q'}ψ_β‖ ≤ 2^{1/2}q^{−1/4}+η. This covers the case that v and v' are incomparable: if v' ≤ u, then v and v' are both ≤ u and hence comparable.
- Q∩Q' ≠ ∅ and v, v' are comparable. Then v ≠ v'; by symmetry let v < v', so Q' ⊂ Q. If v' is incomparable with u, see the previous case. Otherwise v' ≤ u. Let v⁺ ≤ v' be the child of v and Q⁺ the v⁺-cell with Q' ⊂ Q⁺ ⊂ Q. Since m(v⁺,Q⁺) ≥ m(v',Q') > δ, the pair (v⁺,Q⁺) is influential, and v⁺ ≤ u. So i(u,R) > depth(v) for every u-cell R ⊂ Q⁺, that is, S_α∩Q⁺ = ∅. By (a) with W = Q⁺, ‖1_{Q'}ψ_α‖ ≤ ‖1_{Q⁺}ψ_α‖ ≤ η, and |(ψ_α,ψ_β)| ≤ 2η.

Since q^{1/4} ≥ 2^{10n+10} ≥ 28000n, all bounds are at most 2q^{−1/4}.

*Step 4 (upper tail).* Let ℱ_k be generated by the ε_v(Q) with depth(v) ≤ k and Y_k = E(Y*|ℱ_k); Y_0 ≤ 3, Y_n = Y*. For v of depth k and a v-cell Q let s_v(Q) = Π_{w≤v, depth(w)≥1}ε_w*(Q_w(Q)) and W_v(Q) = Σ_{u≥v}Σ_{R⊂Q}A_u(R)Π_{v<w≤u}Eε_w*(Q_w(R)). Then Y_k = Σ_{depth(v)=k}Σ_Qs_v(Q)W_v(Q), and

Y_{k+1}−Y_k = Σ s_v(Q)(ε_{v'}(Q')−½)W_{v'}(Q'),

the sum over all v' of depth k+1 and all v'-cells Q' for which (v',Q') is not influential (v is the parent of v', Q ⊃ Q' the v-cell). For such a pair no (w,Q'') with w ≥ v', Q'' ⊂ Q' is influential, so W_{v'}(Q') = 2^{−(n−k−1)}Σ_{u≥v'}A_u(Q') ≤ m(v',Q') ≤ δ. Hence Σ(s_vW_{v'})² ≤ δΣs_vW_{v'} ≤ 2δY_k. Given ℱ_k, the variables ε_{v'}(Q') are independent; by (T4), on the event Y_k ≤ 4,

P(Y_{k+1}−Y_k ≥ 1/n | ℱ_k) ≤ exp(−2n^{−2}/(2δY_k)) ≤ exp(−1/(4n²δ)).

So with probability at least 1−n·exp(−q^{1/16}/(4n²)) we have Y_k ≤ 3+k/n for all k ≤ n, and ∫|f|²dν ≤ Y_n ≤ 4. ∎

**Lemma 9 (mass and support).** Let G = ∪_uE^u. With probability at least 0.4: ½ ≤ ν(𝔻²) ≤ 2 and |G| ≤ 8/(n+4). In this case ∫|1_G|²dν ≥ 1/8 (1_G extended harmonically).

*Proof.* Mass: ν(𝔻²) = Σ_u|E^u∩I_u| has expectation 2^{−n}Σ_u|I_u| ∈ [1−4nθ,1] ⊂ [0.99,1]. Consider the martingale Z_k = E(ν(𝔻²)|ℱ_k). As in Step 4 (with 1 in the place of f, and all pairs treated as not influential) its increments are sums of independent centred variables c(ε−½) with coefficients c ≤ |Q'| ≤ q^{−4} and with sum of coefficients at most 2^n. By (T4), P(|Z_{k+1}−Z_k| ≥ 1/(4n) | ℱ_k) ≤ 2exp(−q⁴2^{−n}/(8n²)), and the sum over k is less than 0.01.

Support: for a fixed point p the variables ε_v(Q), Q ∋ p the v-cell, depth(v) ≥ 1, are independent, and p ∈ G iff they are all equal to 1 on some path from the root to a leaf. Let η_i be the probability that below a vertex at distance i from the leaves there is a path to a leaf with all variables equal to 1. Then η_0 = 1, η_{i+1} = 1−(1−η_i/2)² = η_i−η_i²/4, so 1/η_{i+1} ≥ 1/η_i+1/4 and η_n ≤ 4/(n+4). So E|G| ≤ 4/(n+4), and |G| ≤ 8/(n+4) with probability at least ½.

Last statement: let p ∈ E^u∩I_u and let R = X×Y be the u-cell of p. Then R ⊂ E^u ⊂ G and, by (T5), 𝒫_u1_G(p) ≥ 𝒫_u1_R(p) ≥ (1−4h_u/(θ|X|))(1−4h_u'/(θ|Y|)) = (1−4000nq^{−1/2})² ≥ ½. So ∫|1_G|²dν ≥ ¼ν(𝔻²) ≥ 1/8. ∎

**Symmetrization.** Let ν_s be the sum of ν and of its image under (z,w) ↦ (z,w̄). Decompose g = 1_G = g₁+g₂+g₃+g₄ according to the signs of the frequencies (s,t): s,t ≥ 0; s,t < 0; s ≥ 0 > t; s < 0 ≤ t. The functions g₁(z,w), \overline{g₂(z,w)}, g₃(z,w̄), \overline{g₄(z,w̄)} belong to H²(𝔻²), so ∫|g_i|²dν ≤ C₂(ν_s)‖g_i‖² for each i, and on the event of Lemma 9

1/8 ≤ ∫|g|²dν ≤ 4Σ_i∫|g_i|²dν ≤ 4C₂(ν_s)|G|, so C₂(ν_s) ≥ (n+4)/256.

(This use of the reflection is due to Chalmoukis and Dayan.)

**Conclusion.** Let ε ∈ (0,1), n = ⌊(ε/4)log₂D⌋, q = ⌊exp(D^{1−ε/2})⌋. For D ≥ D₀(ε) we have n ≥ 1, q ≥ 2^{40n+40}, 2^{n+1}log q ≤ 2D^{1−ε/4} ≤ D, and exp(D^{1−ε})+log(200n) ≤ q^{1/16}/(4n²). Choose f₁,…,f_s ∈ T, s ≤ exp(exp(D^{1−ε})), such that every f ∈ T has distance at most 2 from one of them. By Lemma 8 for the 2s functions f_i(z,w), f_i(z,w̄) the probability that ∫|f_i|²dν_s > 8 for some i is at most 2sn·exp(−q^{1/16}/(4n²)) ≤ 0.01. So there is an outcome for which this does not happen and the event of Lemma 9 holds. For f ∈ T, ∫|f|²dν_s ≤ 2∫|f_i|²dν_s+2·4·ν_s(𝔻²) ≤ 48. The measure ν_s/48 has the properties stated in Theorem 5, with C₂ ≥ (n+4)/(48·256) ≥ c_εlog D. For D < D₀(ε) take the unit mass at 0: ∫|f|²dν = |f(0)|² ≤ ‖f‖², C₂ = 1. ∎

**Corollary 5A.** Apply Theorem 5 to T = {|U|^{−1/2}1_U : U ∈ 𝒰}. If (z,w) ∈ Q_I×Q_J, I×J ⊂ U, then ∫_IP_zdm ≥ c and ∫_JP_wdm ≥ c, because P_z(ζ) ≥ h/(h+2πt)² with h = 1−|z| ≤ |I|, z/|z| ∈ I and t the normalized distance of ζ from z/|z|. So the extension of 1_U is at least c² on S(U), and ν(S(U)) ≤ c^{−4}|U|∫||U|^{−1/2}1_U|²dν ≤ c^{−4}|U|. Multiply ν by c⁴. ∎

*Size.* As in Section 3.5 the whole unit ball of H²(𝔻²) can be covered by exp(exp(CD)) balls of radius 1 in the metric of Theorem 5 (polynomials of degree at most CDe^D in each variable). So here too the double exponent is sharp up to ε.

*Reflections in the bidisc.* By Theorem 1.1 of Limani, Perfekt and Rydhe (arXiv:2612.24626, unrefereed announcement) there is ν with C₂(ν) < ∞ and a separately harmonic u with boundary values in L²(𝕋²) and ∫|u|²dν = ∞. Decompose u = g₁+g₂+g₃+g₄ as above. Since C₂(ν) < ∞, g₁ and g₂ are square integrable, so g₃ or g₄ is not, and the image of ν under (z,w) ↦ (z,w̄) has C₂ = ∞. So, conditional on their theorem, no condition on ν that is invariant under this reflection (for instance a condition on the numbers ν(S(U)) and |U| for a symmetric family of sets U) characterizes the Carleson measures of H²(𝔻²). This is the analogue of Theorem 3.

## 4. Bearing on the question, and what remains open

The source starts from Carleson's condition and asks for its analogue for H²(H). Two ways to read this are "a packing condition on μ" and "a test on a natural family of functions". The theorems say the following.

1. *Tests with functions fixed in advance.* Testing on all inner columns times kernels suffices in every dimension (Theorem 1). No substantially smaller family does: below exp(exp(d^{1−ε})) test functions the loss is log² d, as for the reproducing kernels (Theorem 2). In particular unitarily covariant families with few parameters, inner functions of controlled degree, products of one-parameter groups, functions with values in subspaces of small dimension all fail if dim H = ∞.
2. *Packing conditions.* Every condition that treats μ and its mirror image (or its transpose) alike loses at least c log² d (Theorem 3). Carleson's box condition already achieves C log² d. A characterization must see the orientation of the disc together with the complex structure of H. For symmetric conditions the best one can hope for is a characterization of the embedding of all harmonic functions, L²(𝕋;H) → L²(μ), which is the simultaneous embedding for μ and μ̄.
3. *Tests of the adjoint on boxes* (the usual second half of a T(1) theorem): the loss is exactly log d (Theorem 4).
4. *Bidisc.* The same phenomenon occurs for the Carleson measures of H²(𝔻²): fewer than exp(exp(D^{1−ε})) test functions, or open sets, at the resolution e^{−D} lose at least c_εlog D (Theorem 5).

**Not excluded, and open.** (a) A condition on μ of another type: neither symmetric nor a test of the embedding on a family fixed in advance. In particular we do not know whether a small family of test functions for the *adjoint* operator can characterize the embedding. Boxes times vectors do not (Theorem 4), but the measure of Proposition 6 is detected by J_μ^* on functions ω(|z|)x with scalar ω: for x = u_𝕋 and ω = l−1 on the level l one has R_Jωx = ζ_J^{−n_1}+O((1+log n)/n), and the pairing of J_μ^*(ωx) with the analytic function z^{−n_1}f₀ gives ‖J_μ^*(ωx)‖² ≥ c log² n ∫(dμ ωx,ωx). (b) The sharp loss in Theorem 5, and the question whether testing on all functions with values in N-dimensional subspaces loses at most C(log d/log(N+1))². (c) A real-variable characterization of the harmonic embedding for dim H = ∞.

The existence criteria on the sheet (a bounded analytic function Ψ, or a bounded φ with a curvature inequality) are not affected: they ask for an auxiliary function and are not of the types 1–3.

## 5. Literature and credit

- *The sharp loss of the kernels.* F. Nazarov, S. Treil, A. Volberg, C. R. Acad. Sci. Paris 325 (1997), 383–388 (upper bound for dyadic averages; lower bound with (log n)^{1/2} for the norm); N. H. Katz, J. Fourier Anal. Appl. 3 (1997), 913–921 (upper bound); M. Goldberg, Proc. AMS 130 (2002), 529–531, and F. Nazarov, G. Pisier, S. Treil, A. Volberg, J. reine angew. Math. 542 (2002), 147–171 (sharp lower bound; the latter for harmonic extensions, see Rydhe, arXiv:1608.06728, Proposition 1.2). Verdict on (★): KNOWN. Lemma 0 is the proof of Nazarov–Treil–Volberg transferred to the disc.
- *Hilbert matrix and lacunary frequencies.* The use of triangular truncation with z^{n_j} is classical in this subject (Davidson–Paulsen 1997, Nazarov–Pisier–Treil–Volberg 2002). The measure in Theorem 3 is of this kind.
- *Analytic versus antianalytic embedding.* E. Rydhe, GAFA 27 (2017), 427–451, arXiv:1604.05505, Corollary 1.11: for dim H = ∞ there is a bounded analytic φ for which the analytic embedding of |φ'|²(1−|z|²)dA is bounded and the antianalytic one is not (answer to a question of Nazarov–Treil–Volberg 1997 and Nazarov–Pisier–Treil–Volberg 2002). This is the qualitative part of Theorem 3: KNOWN. The order log² d, the explicit measure and the conclusion on symmetric conditions: NEW AS FAR AS WE CAN TELL.
- *Theorem 1.* The factorization f = hF is standard; we did not find the statement in print. Elementary; probably known to experts.
- *Theorem 2.* NEW AS FAR AS WE CAN TELL. We found no statement on the size of a test family for this or a similar embedding.
- *Theorem 4.* O. Blasco and S. Pott, *Operator-valued dyadic BMO spaces*, J. Operator Theory 63 (2010), 333–347, arXiv:0805.0158, Theorem 2.4: the square of the norm of a dyadic paraproduct is comparable to the multiplier-BMO norm of its sweep plus the square of the strong BMO norm; with the theorem of Nazarov–Treil–Volberg and Katz this gives the dyadic analogue of the upper bound. For H² the upper bound, and the sharpness of log d: NEW AS FAR AS WE CAN TELL.
- *Theorem 5.* L. Carleson, Mittag-Leffler report 7 (1974) (rectangles do not suffice); S.-Y. A. Chang, Ann. of Math. 109 (1979), 613–620 (open sets); N. Chalmoukis and A. Dayan, J. Geom. Anal. 35 (2025), Paper 319 (reflection argument, failure of rectangles for H²(𝔻²)); A. Limani, K.-M. Perfekt, E. Rydhe, arXiv:2612.24626 (15 December 2026, unrefereed announcement; automated assistance disclosed by the authors): the open set condition is not necessary for H²(𝔻²), and a family of rectangles from a binary tree with two preorders. Our random family uses the same tree and the same two orders, with random instead of explicit digit conditions; credit for this combinatorial device belongs to them. The estimate for a fixed function (Lemma 8) and Theorem 5: NEW AS FAR AS WE CAN TELL.
- *Searched* (22 December 2026): arXiv API for "Carleson embedding" (57 records), "operator-valued" with "Carleson", "reproducing kernel thesis", "vector-valued" with "Carleson measure", "Carleson" with "bidisc", "matrix weights" with "Carleson", "operator-valued" with "dyadic BMO"; web searches for characterizations of operator Carleson measures, for tests on inner functions, and for the size of test families. From 2023–2026, besides the papers above: Čolović, arXiv:2406.03106 (two weights, scalar), Dyakonov, arXiv:2609.33242 (scalar Hankel operators), Paparizos–Psaromiligkos, arXiv:2611.29082 (products of trees; Dirichlet space), Domelevo et al., arXiv:2609.39919 (constant e). None of them treats the present question. The papers of Culiuc–Treil (2015), Petermichl–Pott–Reguera (2018), Pott–Stoica (2015), Bickel–Wick (2015) and Domelevo–Petermichl–Škreb (2019) concern matrix weights, with constants that depend on the dimension.
- Tools: J. B. Garnett, *Bounded Analytic Functions*, for (T1); S. Boucheron, G. Lugosi, P. Massart, *Concentration Inequalities* (2013), Theorem 5.6; H. L. Montgomery, R. C. Vaughan, J. London Math. Soc. 8 (1974), 73–82 (large sieve); V. P. Potapov, AMS Transl. 15 (1960), 131–243.

## 6. Steps an auditor should attack hardest

1. Proposition 6, Step c: the domination (8) by one matrix G for all levels l, and the use of (7) for the vectors of the past, which are *not* independent of the choice of the arc I (all of this is deterministic on Ω₀).
2. Proposition 6, Steps e–f: the functions F are fixed before the vectors u_K are drawn; the variance bound with N_{k+2}/N_{k+1} = L²; the union bound over F and I.
3. Proposition 6 (ii): the errors in g_i(z_J) = ζ_J^{n_i}u_{J^{(i)}}+O(n/L), and the proportion of good arcs.
4. Theorem 3: the block decomposition by the frequency p, and the rows l ≤ k.
5. Theorem 4: the identity (12) and the estimate of ∂M₁x by the adjoint test and Lemma 7; in the example the case i > k of the main term.
6. Lemma 8: the claim on (ψ_α,ψ_β), in particular the case v < v' ≤ u(α), where the definition of S_α is used; the bound EY* ≤ 3.
7. The interpretation: Theorem 2 concerns families that are fixed in advance and tests of J_μ; Theorem 3 concerns symmetric conditions. Neither excludes every "condition on μ".

## 7. Proposed text for the sheet (LaTeX)

```latex
\paragraph{Testing conditions: what suffices and what every small test loses.}
Let $C(\mu)$ be the best constant in $\int_{\mathbb D}(d\mu f,f)\le C\|f\|^2$, $f\in H^2(H)$, let
$d=\dim H$, and let $c,C$ be absolute constants. Recall $c\|\mu\|_C^2\le C(\mu)\le C\log^2(d+1)\|\mu\|_C^2$,
with a sharp power of the logarithm: testing on the functions $k_\lambda x$ loses $\log^2d$.

\begin{enumerate}
\item[(T1)] \emph{A sufficient class.} In every dimension $C(\mu)$ is comparable to
$\sup_F\sup_I|I|^{-1}\int_{Q_I}(d\mu F,F)$, where $F$ runs over the inner columns, i.e.\ the analytic
$F:\mathbb D\to H$ with $\|F\|=1$ a.e.\ on $\mathbb T$. Equivalently, $\mu$ embeds $H^2(H)$ if and only if
$\|\Phi^*\mu\Phi\|_C$ is bounded over all contractive analytic $\Phi:\mathbb D\to B(H)$. (Write $f=hF$ with
$h$ outer, $|h|=\|f\|$ on $\mathbb T$, and apply the scalar theorem of Carleson.)
\item[(T2)] \emph{No small family of test functions suffices.} Let $0<\varepsilon<1$, and let
$T_d$ be a subset of the unit ball of $H^2(\mathbb C^d)$ that can be covered by $\exp(\exp(d^{1-\varepsilon}))$ balls of radius
$1/d$ in the metric $\sup_{|z|\le1-e^{-d}}|f-g|$. Then there is an $M_d$-valued measure $\mu$ with
$\int(d\mu f,f)\le1$ for all $f\in T_d$ and $C(\mu)\ge c_\varepsilon\log^2d$. So such a test is not better than
the reproducing kernels. (The whole unit ball is covered by $\exp(\exp(Cd))$ such balls.) Examples: all functions
$h\Theta x$ with scalar $h\in H^2$ and $\Theta$ inner of McMillan degree at most $\exp(d^{1-\varepsilon})$.
\item[(T3)] \emph{Symmetric conditions.} There is an explicit $M_d$-valued $\mu$ with $C(\mu)\ge c\log^2d$ whose
transpose $\overline\mu$ (up to a unitary equivalence: whose mirror image under $z\mapsto\bar z$) has
$C(\overline\mu)\le11$. Hence a condition that does not distinguish $\mu$ from $\overline\mu$ --- for instance one that
depends only on the family of scalar measures $(\mu(\cdot)e,e)$, $\|e\|=1$, or on norms of real combinations and real
polynomials of the operators $\mu(E)$ --- or that does not distinguish $\mu$ from its mirror image loses at least
$c\log^2d$, as much as Carleson's condition. For $\dim H=\infty$ the existence of $\mu$ such that $\overline\mu$
embeds and $\mu$ does not is due to Rydhe \cite{Ry17}.
\item[(T4)] \emph{Testing the adjoint on boxes.} If
$\|\int_{Q_I}(1-\bar z\zeta)^{-1}d\mu(z)x\|^2_{H^2(H)}\le A\,(\mu(Q_I)x,x)$ for all arcs $I$ and $x\in H$, then
$C(\mu)\le C\log(d+1)\,A$, and the factor $\log(d+1)$ is sharp. (A dyadic analogue of the upper bound follows from
\cite{BP10} and \cite{NTV97}.)
\item[(T5)] \emph{Bidisc.} In the special case of the Carleson measures of $H^2(\mathbb D^2)$: for every family of at most
$\exp(\exp(D^{1-\varepsilon}))$ functions in the unit ball of $L^2(\mathbb T^2)$, or of as many open sets $U\subset\mathbb T^2$,
there is a measure $\nu$ on $\{|z|,|w|\le1-e^{-D}\}$ with $\int|f|^2d\nu\le1$ for these functions
(respectively $\nu(S(U))\le|U|$ for these sets) that embeds $H^2(\mathbb D^2)$ only with a constant $\ge c_\varepsilon\log D$.
\end{enumerate}

\noindent The measures in (T2) and (T5) are random: a function that is fixed in advance does not correlate with random
vectors (random digit conditions) of later generations, and Hilbert's inequality bounds what it can gain from the earlier ones.
Proofs: \texttt{targets/operator-carleson-embedding-2}.

\emph{Consequence for the problem.} A characterization by a condition on $\mu$ itself cannot be a packing condition that is
symmetric under $z\mapsto\bar z$ or under transposition, and it cannot be a test of the embedding on a family of functions
of the size of the reproducing kernels. Not excluded: tests of the adjoint operator on richer families that depend on $\mu$.
% \bibitem{BP10} O. Blasco and S. Pott, Operator-valued dyadic BMO spaces, J. Operator Theory 63 (2010), 333--347; arXiv:0805.0158.
```

## 8. Record

Computations (evidence only, no statement depends on them): the block matrices of Section 3.3 for L = 4 and d = 4, 8, …, 256 give C(μ) = 1.65, 3.46, 6.11, 9.66, 14.1, 19.6, 26.0 as lower bounds and C(μ̄) between 1.5 and 4.7; the matrices of Section 3.6 for d ≤ 1024 give corner norms below 3 and ‖(b_{l−j})‖² ≈ 2 log d.
