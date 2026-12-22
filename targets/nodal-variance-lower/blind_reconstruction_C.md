Curated by Paata Ivanisvili

# Blind reconstruction C — the variance of the number of small nodal components

Level 1 (statements only). Written on 22 December 2026, Pacific time, after `blind_reconstruction_B.md`, which is quoted as [B]. Reading record: see [B], Section 0. For this part only `blind_statements_C.md` was read. No constructor file, no audit file and no other file about nodal counts was opened.

## 0. Verdicts

| Claim | Verdict | What is proved here |
|---|---|---|
| Theorem C, lower bound c n² ≤ Var N_ρ(f_n) | **VALID** | complete proof |
| Theorem C, upper bound Var N_ρ(f_n) ≤ C n²(log n)⁵ | **VALID** | complete proof of the better bound **C(ρ) n² log n** |
| Theorem C′: Var N_ρ(R;F) ≥ cR² | **VALID** | complete proof |

**Route for the upper bound.** N_ρ is an integral of bounded local functionals ψ_x. Its chaos components of odd order vanish because N_ρ(−f) = N_ρ(f). The second one vanishes because N_ρ is invariant under rotations and under multiplication of f by constants. For orders q ≥ 4 the functional ψ_x is written as a telescopic sum over the first 2^i angular modes around x. The i-th term has norm at most Ce^{-c2^i}, and the correlation of the first K modes around x and around y is at most CK d^{-1/2}, where d is the distance in units of 1/n. The integral of d^{-2} gives one logarithm. If one cuts at K ~ log n modes instead, one gets the bound (log n)⁵ of the statement.

**Route for the lower bound.** f = h+αg with a small constant α. We choose a place x at which the local count of small components jumps by a fixed nonzero number when one linear functional ℓ_x(g) crosses a value in [−1/10,1/10], and test N_ρ against the integral of H₅(ℓ_x(g)) over all such places. The variance of this integral is at most C n² times the probability of such a place, because the fifth powers of the correlations are integrable. The contribution of all other places to the covariance is smaller by a power of α.

## 1. Conventions

𝕏, κ, d, d_±, K(x,y), f, D(x,r), exp_x, |u|_{C²(Ω)}, 𝓔 and L = log κ are as in [B], Section 1. So 𝕏 is the sphere of radius κ = (n(n+1))^{1/2} with f(x) = f_n(x/κ), or the plane with f = F and κ = R; Δf = −f. Constants C, c > 0 may depend on ρ, and κ ≥ κ₀(ρ) always. Put ρ_κ = ρκ/n on the sphere and ρ_κ = ρ in the plane; so ρ_κ → ρ. Then
N(f) := N_ρ(f_n) = number of the components of {f = 0} with diameter ≤ ρ_κ in the metric d,
and in the plane N(f) := N_ρ(R;F), where only components contained in D(0,R) are counted. Almost surely 0 is a regular value of f; we always assume this, and call the components *nodal curves*.

**Interior.** On the sphere let γ be a nodal curve of diameter at most ρ+1. For z ∈ γ we have γ ⊂ D̄(z,ρ+1), and the complement of this disc is connected. So exactly one component int γ of 𝕏∖γ is contained in D̄(z,ρ+1). If γ is contained in a disc D̄(x,r), r ≤ ρ+10, then so is int γ. In the plane int γ is the usual interior.

**(1.1)** |int γ| ≥ c₀ > 0, *and every disc D(x,ρ+3) contains at most C nodal curves γ of diameter ≤ ρ+1.* Indeed, let Ω_γ ⊂ int γ be the nodal domain that touches γ. Its first Dirichlet eigenvalue is 1, and it lies in a disc of radius ρ+3, whose metric is close to the Euclidean one. By the Faber–Krahn inequality its area is at least c₀. The curve γ is the outer boundary of Ω_γ, so different curves have different, hence disjoint, domains Ω_γ.

**Local functionals.** Let χ(x,y) = c_κ^{-1}(1−d(x,y))₊ with c_κ = ∫(1−d(x,y))₊dx, so ∫χ(x,y)dx = 1. Put
ψ_x(f) = Σ_γ |int γ|^{-1}∫_{int γ}χ(x,y)dy,
where γ runs over the nodal curves with diameter ≤ ρ_κ (in the plane: contained in D(0,R)). Then
(1.2) N(f) = ∫_𝕏ψ_x(f)dx, 0 ≤ ψ_x ≤ C, and ψ_x(f) depends only on the restriction of f to D(x,ρ+3).
For the last two statements note that only curves γ with int γ∩D(x,1) ≠ ∅ contribute; they lie in D̄(x,ρ_κ+1).

## 2. Stability

Put ϱ = ρ+5. For δ ∈ (0,1) let Λ_δ = A(log(e/δ))^{1/2} with a large constant A = A(ρ). Let 𝓢_x(δ) be the set of the smooth functions u on D(x,ϱ) with the following properties.
(S0) |u|_{C²(D(x,ϱ))} ≤ Λ_δ.
(S1) max(|u(z)|,|∇u(z)|) > δ^{1/4} for all z ∈ D(x,ϱ).
(S2) There are no z,z' ∈ D(x,ϱ) with |d(z,z')−ρ_κ| ≤ δ^{1/2}, u(z) = u(z') = 0, such that the derivatives of u at z and at z' in the direction orthogonal to the geodesic from z to z' vanish.
(S3) (Plane only.) There is no z ∈ D(x,ϱ) with |z| = R, |u(z)| ≤ δ^{1/4}, |∂_τu(z)| ≤ δ^{1/4}.

**Lemma 1.** Let 0 < δ ≤ δ₀(ρ), u ∈ 𝓢_x(δ) and |u−ũ|_{C²(D(x,ϱ))} ≤ δ. Then |ψ_x(u)−ψ_x(ũ)| ≤ CΛ_δδ^{1/2}.

*Proof.* Let u_t = u+t(ũ−u). If u_t(z) = 0, then |u(z)| ≤ δ, so |∇u(z)| > δ^{1/4} and |∇u_t(z)| ≥ ½δ^{1/4}. Hence the zero sets of u_t are carried into each other by the flow of the field −(ũ−u)∇u_t/|∇u_t|², whose speed is at most 2δ^{3/4}. So every nodal curve γ of u in D(x,ϱ−1) moves to a nodal curve γ̃ of ũ, every point moves by at most 2δ^{3/4}, and every nodal curve of ũ in D(x,ϱ−2) arises in this way.
Let z,z' ∈ γ with d(z,z') = diam γ. The geodesic from z to z' is orthogonal to γ at both ends. So |diam γ−ρ_κ| > δ^{1/2} by (S2), while |diam γ−diam γ̃| ≤ 4δ^{3/4}. So diam γ ≤ ρ_κ if and only if diam γ̃ ≤ ρ_κ. In the plane, u_t = 0 on |z| = R implies ∂_τu_t ≠ 0 by (S3). So the zero sets of u_t are transversal to the circle |z| = R in D(x,ϱ), and γ ⊂ D(0,R) if and only if γ̃ ⊂ D(0,R).
The symmetric difference of int γ and int γ̃ is contained in the 2δ^{3/4}-neighbourhood of γ. In a disc of radius cδ^{1/4}/Λ_δ around a point of {u = 0} this set is one arc of length at most Cδ^{1/4}/Λ_δ. So the length of γ is at most CΛ_δδ^{-1/4}, and |int γ △ int γ̃| ≤ CΛ_δδ^{1/2}. With (1.1) the averages of χ over int γ and int γ̃ differ by at most CΛ_δδ^{1/2}. ∎

**Lemma 2.** ℙ(f ∉ 𝓢_x(δ)) ≤ Cδ^{1/5} for all x ∈ 𝕏 and δ ∈ (0,1). The same bound holds for every Gaussian field f̂ with smooth paths on D(x,ϱ+1) that satisfies, with constants C, c > 0,
(a) ℙ(|f̂|_{C²(D(x,ϱ))} > t) ≤ Ce^{-ct²} for t > 0;
(b) the covariance matrices of (f̂(z),∇f̂(z)) for z ∈ D(x,ϱ), and of (f̂(z),∇f̂(z),f̂(z'),∇f̂(z')) for z,z' ∈ D(x,ϱ) with |d(z,z')−ρ| ≤ 1, are at least c·I.

*Proof.* The field f satisfies (a) by [B], Lemma 7(d), and (b) by [B], Lemma 7(a), Lemma 4 and compactness; note ρ−1 > 3. We use (a) and (b) only. (S0) fails with probability ≤ Cδ if A is large. Assume (S0).
If (S1) fails, take a δ^{1/4}-net of D(x,ϱ) with Cδ^{-1/2} points. At some point y of the net |f̂(y)|, |∇f̂(y)| ≤ CΛ_δδ^{1/4}. This has probability at most Cδ^{-1/2}(Λ_δδ^{1/4})³ = CΛ_δ³δ^{1/4}.
If (S2) fails, take a δ^{1/2}-net with Cδ^{-1} points. There are points y,y' of the net close to z,z' such that f̂(y), f̂(y') and the derivatives of f̂ at y, y' orthogonal to the geodesic from y to y' are at most CΛ_δδ^{1/2}. The number of the pairs (y,y') with |d(y,y')−ρ_κ| ≤ 5δ^{1/2} is at most Cδ^{-2}·δ^{1/2}. So the probability is at most Cδ^{-3/2}(Λ_δδ^{1/2})⁴ = CΛ_δ⁴δ^{1/2}.
If (S3) fails, take Cδ^{-1/4} points on the arc {|z| = R}∩D(x,ϱ). The probability is at most Cδ^{-1/4}(Λ_δδ^{1/4})² = CΛ_δ²δ^{1/4}. ∎

## 3. Angular modes

Let 𝖧 be the Gaussian Hilbert space of f: 𝖧 = ℝ^{2n+1} on the sphere, 𝖧 = ℓ² in the plane. Let ξ be the standard Gaussian vector and v_z ∈ 𝖧 the vectors with f(z) = ⟨ξ,v_z⟩, ⟨v_z,v_{z'}⟩ = K(z,z'), |v_z| = 1. Elements a ∈ 𝖧 are identified with the functions a(z) = ⟨a,v_z⟩. In polar coordinates (r,θ) around x there is an orthonormal basis of 𝖧 of the form
Λ₀(r), √2Λ_k(r)cos kθ, √2Λ_k(r)sin kθ, 1 ≤ k ≤ n (k < ∞ in the plane),
where Λ_k is a normalized associated Legendre function on the sphere and Λ_k = J_k in the plane (addition theorems). So
(3.1) Λ₀(r)²+2Σ_{k≥1}Λ_k(r)² = |v_z|² = 1.
Let W_K(x) be the span of the basis functions with k ≤ K and P_{W_K(x)} the orthogonal projection. On the sphere W_K(Ox) = O W_K(x) for O ∈ SO(3), and W_K(x) = 𝖧 for K ≥ n.

**Lemma 3.** Let K ≥ 1 be an integer.
(a) |P_{W_K(x)}v_z|² ≤ CK/d_±(x,z) for all x ≠ ±z.
(b) Σ_{k>K}2Λ_k(r)² ≤ C e^{-K} for 0 ≤ r ≤ ϱ+1.
(c) (Sphere.) τ_K(x,y) := ‖P_{W_K(x)}P_{W_K(y)}‖ satisfies τ_K(x,y)² ≤ min(1, CK²/d_±(x,y)).

*Proof.* Let m(r) = κ sin(r/κ) on the sphere and m(r) = r in the plane. Then Λ_k''+(m'/m)Λ_k'+(1−k²/m²)Λ_k = 0. The function y = m^{1/2}Λ_k satisfies y''+Qy = 0 with Q = 1+1/(4κ²)−(k²−¼)/m² (sphere) and Q = 1−(k²−¼)/r² (plane).
*Energy.* Let 0 ≤ k ≤ K and let I be the set {m ≥ 2K}, an interval. There ¾ ≤ Q ≤ 1.1, and |Q'|/Q ≤ (4/3)·2K²|m'|/m³ if k ≥ 1 (≤ |m'|/m³ if k = 0). The integral of the right side over I is at most 2/3. Let e = y²+y'²/Q. Then e' = −y'²Q'/Q², |e'| ≤ e|Q'|/Q. So e changes on I at most by a factor 2; let e_\* be one of its values. As (yy')' = y'²−Qy², for [a,b] ⊂ I we have |∫_a^b(y'²−Qy²)| ≤ 2 max|yy'| ≤ 2.2e_\*, and therefore ½(b−a)e_\* ≤ ∫_a^be ≤ 2.5∫_a^by²+3e_\*. So
(3.2) ∫_a^by²dr ≥ (b−a)e_\*/10 if [a,b] ⊂ I and b−a ≥ 12.
*Proof of (a).* On the sphere every basis function has the same norm in L²(𝕏), namely 4πκ²/(2n+1). So ∫_0^{πκ}y²dr = 2κ²/(2n+1) ≤ 2κ. If 4K ≤ πκ/2, then I has length at least κ, and (3.2) gives e_\* ≤ C. In the plane e → 2/π as r → ∞, so e_\* ≤ C. Hence Λ_k² ≤ e/m ≤ C/m(r) ≤ C/d_± if d_± ≥ 4K (then m ≥ 2d_±/π ≥ 2K). Summation over k ≤ K gives (a) for d_±(x,z) ≥ 4K; otherwise (a) is trivial for C ≥ 4.
*Proof of (b).* Let t = log tan(r/2κ) on the sphere and t = log r in the plane; dt = dr/m. The equation becomes ∂_t²Λ_k = (k²−m²)Λ_k. We may assume Λ_k > 0 for small r; then G = ∂_tΛ_k/Λ_k → k as r → 0, and ∂_tG = k²−m²−G². As long as m < k/2 we have G ≥ ν := (√3/2)k, because ∂_tG > 0 where G = ν. So Λ_k(r) ≤ Λ_k(k/2)e^{−ν(t(k/2)−t(r))} ≤ (2r/k)^ν for r ≤ k/2, since tan(r/2κ)/tan(k/4κ) ≤ 2r/k and Λ_k ≤ 1. For r ≤ ϱ+1 and k ≥ C the right side is at most e^{-k}. Together with (3.1) this gives (b).
*Proof of (c).* Let K' = max(K,6), and use the energy estimates with K' in place of K. We may assume K'² ≤ cκ, since otherwise CK²/d_± ≥ 1. The part of ∫y²dr over {m < 2K'} is at most CK'² ≤ ¼·2κ²/(2n+1), because Λ_k² ≤ 1. So ∫_Iy²dr ≥ cκ and hence e_\* ≥ c, for all k ≤ K'. By (3.2), ∫_{4K'}^{8K'}Λ_k²m dr ≥ cK' for k ≤ K. So for a ∈ 𝖧 the orthogonality of the angular functions gives
|P_{W_K(y)}a|² ≤ (C/K')∫_{D(y,8K')}a(z)²dz.
We sum this over an orthonormal basis of W_K(x) and use (a). If d_±(x,y) ≥ 20K', then
τ_K(x,y)² ≤ ‖P_{W_K(y)}P_{W_K(x)}‖²_{HS} ≤ (C/K')∫_{D(y,8K')}|P_{W_K(x)}v_z|²dz ≤ (C/K')·CK'²·CK/d_±(x,y) ≤ CK²/d_±(x,y).
For d_±(x,y) < 20K' the bound is trivial. ∎

**Lemma 4.** Let ψ_x^K = 𝔼[ψ_x(f) | P_{W_K(x)}ξ]. Then ‖ψ_x−ψ_x^K‖_{L²} ≤ Ce^{-cK} for all K ≥ 1.

*Proof.* Let f' arise from f if the coefficients of ξ in W_K(x)^⊥ are replaced by an independent copy. Then ‖ψ_x−ψ_x^K‖² = ½𝔼|ψ_x(f)−ψ_x(f')|². By Lemma 3(b) the variance of f(z)−f'(z) is at most Ce^{-K} on D(x,ϱ+1). By interior elliptic estimates 𝔼|f−f'|²_{C²(D(x,ϱ))} ≤ Ce^{-K}. Let δ = e^{-K/4}. Then ℙ(|f−f'|_{C²(D(x,ϱ))} > δ) ≤ Ce^{-K/2}. By Lemmas 1 and 2 (and ψ_x ≤ C) 𝔼|ψ_x(f)−ψ_x(f')|² ≤ CΛ_δ²δ+Cδ^{1/5}+Ce^{-K/2} ≤ Ce^{-K/20}. For small K the bound is trivial. ∎

## 4. The upper bound in Theorem C

Here 𝕏 is the sphere, and N = N(f). For F ∈ L²(ξ) let F^{(q)} be its projection to the q-th Wiener chaos. If F ∈ 𝒞_q is a function of P_Wξ and F' ∈ 𝒞_q a function of P_{W'}ξ for subspaces W, W' of 𝖧, then |𝔼FF'| ≤ ‖P_WP_{W'}‖^q‖F‖‖F'‖.

**(4.1)** *N^{(q)} = 0 for odd q*, because N(−f) = N(f).

**(4.2)** *N^{(2)} = 0.* N^{(2)} = ⟨Aξ,ξ⟩−tr A with a symmetric matrix A that commutes with the action of SO(3) on ℝ^{2n+1}, because N is rotation invariant. The action is irreducible, so A = a·I and N^{(2)} = a(|ξ|²−2n−1). But N(λf) = N(f) for λ > 0, so N is a function of ξ/|ξ|, which is independent of |ξ|. Hence 2(2n+1)a = 𝔼N(|ξ|²−2n−1) = 0.

**Orders q ≥ 4.** Let K_i = 2^i for 0 ≤ i ≤ i₀, where i₀ is the first i with 2^i ≥ n. So ψ_x^{K_{i₀}} = ψ_x. Let Δ_{0,x} = ψ_x^{K_0} and Δ_{i,x} = ψ_x^{K_i}−ψ_x^{K_{i−1}} for i ≥ 1. These are functions of P_{W_{K_i}(x)}ξ. By rotation invariance ‖Δ_{i,x}^{(q)}‖ does not depend on x, and by Lemma 4
Σ_q‖Δ_{i,x}^{(q)}‖² = ‖Δ_{i,x}‖² ≤ Ce^{-cK_i}.
From (1.2) N^{(q)} = Σ_i∫Δ_{i,x}^{(q)}dx, and
Σ_{q≥4}‖∫Δ_{i,x}^{(q)}dx‖² ≤ Σ_{q≥4}∫∫τ_{K_i}(x,y)^q‖Δ_{i,x}^{(q)}‖‖Δ_{i,y}^{(q)}‖dxdy ≤ Ce^{-cK_i}∫∫τ_{K_i}(x,y)⁴dxdy.
By Lemma 3(c) ∫τ_K(x,y)⁴dy ≤ C∫min(1,K⁴/d_±(x,y)²)dy ≤ CK⁴ log κ. So by the triangle inequality in ℓ²(L²)
(Σ_{q≥4}‖N^{(q)}‖²)^{1/2} ≤ Σ_i(Ce^{-cK_i}K_i⁴κ² log κ)^{1/2} ≤ C(κ² log κ)^{1/2}.
With (4.1) and (4.2) we get
**(4.3) Var N_ρ(f_n) = Σ_{q≥4}‖N^{(q)}‖² ≤ C(ρ) n² log n.** ∎

*Remark.* Only q = 4 gives the logarithm. For q ≥ 6 the same argument with ∫min(1,(CK²/d)³) gives Cκ².

## 5. A local jump

**Lemma 5.** Let ϱ₁ = ρ+30 and ϱ₂ = 2ρ+40. There are a solution u\* of Δu\* = −u\* on ℝ², numbers δ_\*, α_\* ∈ (0,1), C_\* ≥ 1 and m_\* ∈ {1,−1,−2} such that the following holds for κ ≥ κ₀. Let x ∈ 𝕏 (in the plane |x| ≤ R/2) and let h be a function near x with ‖h∘exp_x−u\*‖_{C²(D̄(0,ϱ₂))} < δ_\*, where exp_x includes the choice of a frame at x. There are β(h) ∈ ℝ and a linear functional ℓ_h of one of the forms
(S) ℓ_h(g) = g(p), (D) ℓ_h(g) = −g(z)/|∇h(z)|−g(z')/|∇h(z')|,
with points p ∈ D(x,1) and z, z' ∈ D(x,6), and a number ν(h), such that for all g with G := 1+‖g‖_{C²(D(x,ϱ₂))} and α ≤ α_\*, αG² ≤ α_\*:
(i) ∫_{D(x,ϱ₁)}ψ_y(h+αg)dy = ν(h)+m_\*1{β(h)+αℓ_h(g) > 0}+O(αG) unless |β(h)+αℓ_h(g)| ≤ C_\*α²G²;
(ii) |β(h+αg)−β(h)−αℓ_h(g)| ≤ C_\*α²G² if h+αg satisfies the same hypothesis as h;
(iii) β(u\*) = O(κ^{-1}) if h∘exp_x = u\*, and c ≤ |ℓ_h(K(x,·))| ≤ C, with a sign of ℓ_h(K(x,·)) that does not depend on h;
(iv) in case (S), ∇h(p) = 0 and β(h) = h(p); in case (D), h(z) = h(z') = 0, the geodesic from z to z' is orthogonal to {h = 0} at z and z', and β(h) = ρ_κ−d(z,z').

*Proof in the case 2j < ρ < 10 (type D).* Let c(r) = −J₀(r)/J₂(r). By J₀+J₂ = 2J₁/r and the formulas for the derivatives, c' = 2(J₁²−J₀J₂)/(rJ₂²). Moreover
r²(J₁²−J₀J₂) = r²(J₀²+J₁²)−2rJ₀J₁ = 2∫_0^r sJ₁(s)²ds > 0,
as one sees by differentiation. So c is strictly increasing between consecutive zeros 0 = j_{2,0} < j_{2,1} = 5.13… < j_{2,2} < … of J₂, from −∞ to ∞. For a > 0 let u_a(r,θ) = J₀(r)+aJ₂(r)cos2θ = J₂(r)(a cos2θ−c(r)). Its zero set is the union of the closed curves Γ_k = {r = r_k(a cos2θ)}, k ≥ 1, where r_k: ℝ → (j_{2,k−1},j_{2,k}) is the inverse function of c, and ∂_ru_a = −J₂c' ≠ 0 on it. The number r₁(a) increases from r₁(0) = j to j_{2,1} > 5. Choose a > 0 with r₁(a) = ρ/2 and u\* = u_a. The curve Γ₁ lies in the disc |z| ≤ ρ/2 and touches its boundary only for θ = 0 and θ = π. So diam Γ₁ = ρ, and it is attained only at the pair z\* = (ρ/2,0), −z\*. This maximum of the distance on Γ₁×Γ₁ is nondegenerate: near θ = 0, π we have r = ρ/2−κ₁θ²+O(θ⁴) with κ₁ = 2a r₁'(a) > 0, and the distance of the points with the angles θ and π+θ' is ρ−κ₁(θ²+θ'²)−(ρ/8)(θ−θ')²+O(|θ|³+|θ'|³). For k ≥ 2 the curve Γ_k surrounds the disc |z| < j_{2,1}, so diam Γ_k > 10.2.
Let h be as in the lemma with a small δ_\*. By the implicit function theorem the zero set of h in D(x,ϱ₂−1) is C¹-close to that of u\*, and |∇h| ≥ c on it. So the only nodal curve of diameter ≤ ρ_κ that is contained in this disc is the curve γ(h) close to Γ₁, and only if diam γ(h) ≤ ρ_κ. The diameter is attained at a unique pair (z,z') near (z\*,−z\*). Let β(h) = ρ_κ−diam γ(h). For y ∈ D(x,ϱ₁) the sum that defines ψ_y contains only curves in D(x,ϱ₁+ρ+3). So ∫_{D(x,ϱ₁)}ψ_y(h)dy = 1{β(h) ≥ 0}, and the same is true for h+αg if αG is small. The point of γ(h+αg) next to z is displaced in the direction of the outer normal by αg(z)/|∇h(z)|+O(α²G²), because h > 0 inside. Since the pair (z,z') is a nondegenerate maximum of the distance and the geodesic is orthogonal to γ at both ends, diam γ(h+αg) = diam γ(h)+α(g(z)/|∇h(z)|+g(z')/|∇h(z')|)+O(α²G²): the pairs of points of γ(h+αg) at a distance s from (z,z') give at most this value plus CαGs−cs²+Cα²G². This proves (ii), (iv) and (i) with m_\* = 1, ν = 0. (iii): K(x,z) is close to J₀(ρ/2) < 0, because j < ρ/2 < 5 is less than the second zero 5.52 of J₀. So ℓ_h(K(x,·)) ≥ c.
*Proof in the case ρ ≥ 7 (type S).* Let u₀(z) = cos z₂−cos z₁ and u\* = u₀+s₀v as in [B], Lemma 5, but with the disc |z| ≤ ϱ₂+10 in place of D̄₁₀: v ∈ 𝓔, v(0) = 0, ∇v(0) = 0, v(c) = −1 at all other critical points c of u₀ in this disc with u₀(c) = 0. The set {u₀ > 0} is the union of open squares with diagonals of length 2π. Two of them, 𝒮 = {0 < z₁±z₂ < 2π} and −𝒮, have the corner 0.
As in the proof of [B], Lemma 5 we get for small s₀ and then small δ_\*: near every corner c ≠ 0 the critical value of h is negative, so the parts of {h > 0} in the squares that meet at c are separated from each other there. So the zero set of h in D(x,ϱ₂−1) near the squares that do not have 0 as a corner consists of closed curves γ_i(h), each close to the boundary of one square, with |∇h| ≥ c. Near 0 there is a unique critical point p of h; it is a saddle. If h(p) < 0, there are two closed curves close to ∂𝒮 and to −∂𝒮. If h(p) > 0, there is one closed curve γ₀(h) close to ∂𝒮∪(−∂𝒮). The curves γ_i and the two curves near ∂𝒮, −∂𝒮 have diameters less than 6.5 < ρ_κ.
The diameter of γ₀. Let d₈(s₀) be the diameter of the figure eight of u\*, that is, of the component of {u\* = 0} that contains 0. Then d₈(s₀) → 4π as s₀ → 0. Moreover d₈(s₀) < 4π for small s₀: two of its points with a distance close to 4π lie close to the corners (2π,0) of 𝒮 and (−2π,0) of −𝒮; near (2π,0) we have ½(ζ₁²−ζ₂²) = s₀(1+o(1)) with ζ = z−(2π,0), ζ₁ < 0, on the curve, so ζ₁ ≤ −max(|ζ₂|,√s₀)(1−o(1)), and in the same way at the other corner; hence the square of the distance is at most (4π−½(|ζ₂|+|ζ₂'|)−½√s₀)²+(|ζ₂|+|ζ₂'|)² < 16π². So we can choose s₀ with d₈(s₀) ≠ ρ: if ρ ≠ 4π, use d₈ → 4π, and if ρ = 4π, use d₈ < 4π. Let m' = 1 if d₈ < ρ and m' = 0 if d₈ > ρ. For small δ_\* the curve γ₀(h) has diameter ≤ ρ_κ if and only if m' = 1.
So the curves near ∂𝒮∪(−∂𝒮) are counted twice if h(p) < 0 and m' times if h(p) > 0. They and their interiors lie in D(x,ϱ₁−1). The other curves γ_i contribute Σ_i|int γ_i|^{-1}∫_{int γ_i}∫_{D(x,ϱ₁)}χ(y,y')dy dy', which changes by O(αG) if h is replaced by h+αg. This gives (i) with β(h) = h(p), ν(h) = 2+Σ_i…, m_\* = m'−2, because by [B], Lemma 2(ii) (proof) the critical value of h+αg near p is h(p)+αg(p)+O(α²G²). This is also (ii), and (iv) is clear. (iii) holds because K(x,p) is close to J₀(0) = 1. ∎

(For 7 ≤ ρ < 10 either type can be used.)

## 6. Probabilities

Let f₁, g be independent copies of f, 0 < α ≤ α₀ < 1, h = (1−α²)^{1/2}f₁; so h+αg has the law of f. In contrast to [B], α is now a constant that depends only on ρ; it is chosen at the end, and κ ≥ κ₀(ρ,α). Choose a frame at every x (measurably; it enters in exp_x). For x ∈ 𝕏 (|x| ≤ R/2 in the plane) let
𝓤_x = {‖h∘exp_x−u\*‖_{C²(D̄(0,ϱ₂))} < δ_\*}, 𝓤_x^α = 𝓤_x ∩ {|β(h)| ≤ αn_h/10},
where n_h² = Var(ℓ_h(g) | f₁). We have c ≤ n_h ≤ C: in case (S) n_h = 1, in case (D) v_z and v_{z'} are uniformly linearly independent and |∇h(z)|, |∇h(z')| ∈ [c,C].

**Lemma 6.** For α ≤ α₀(ρ), κ ≥ κ₀(ρ,α):
(a) cα ≤ ℙ(𝓤_x^α) ≤ Cα;
(b) ℙ(𝓤_x^α ∩ {h+αg ∉ 𝓢_y(δ)}) ≤ Cαδ^{1/5} for all δ ∈ (0,1) and all y with d_±(x,y) ≥ ϱ₁.

*Proof.* (a) Write h = ζK(x,·)+h^⊥ with ζ = h(x); h^⊥ is independent of ζ. Fix h^⊥. The set of the ζ with h ∈ 𝓤_x is an interval, since 𝓤_x is a ball. By Lemma 5(ii), (iii) β(ζK(x,·)+h^⊥) is differentiable in ζ on this interval with the derivative ℓ_h(K(x,·)), which has a constant sign and absolute value in [c,C]. So the set of the ζ with |β(h)| ≤ αn_h/10 has length at most Cα. This gives the upper bound. Now let u\* = u\*(0)J₀(|·|)+u^⊥. With a probability at least c (uniformly in κ ≥ κ₀, by the argument in [B], Lemma 8(6)) h^⊥∘exp_x is so close to u^⊥ in C²(D̄(0,ϱ₂)) that h ∈ 𝓤_x for |ζ−u\*(0)| ≤ c and that β(h) has a zero ζ₀ in the middle half of this interval. Then |β(h)| ≤ αn_h/10 on an interval of length at least cα. This gives the lower bound.
(b) On 𝓤_x the C²-norm of h on D(x,ϱ₂) is bounded. Take an α-net of D(x,7). By Lemma 5(iv), on 𝓤_x^α there is a point p' of the net with |h(p')|, |∇h(p')| ≤ Cα (case (S); there are Cα^{-2} points), or a pair (z₁,z₂) of points of the net with |d(z₁,z₂)−ρ_κ| ≤ Cα such that h(z₁), h(z₂) and the derivatives of h at z₁, z₂ orthogonal to the geodesic from z₁ to z₂ are at most Cα (case (D); there are Cα^{-3} such pairs). So 𝓤_x^α is contained in the union of N_α events {|X_i| ≤ Cα}, where X_i is a Gaussian vector of dimension m = 3 or 4 and N_αα^m ≤ Cα. The densities of the X_i are bounded. Hence, with E = {h+αg ∉ 𝓢_y(δ)},
ℙ(𝓤_x^α∩E) ≤ Σ_iCα^m sup_{|a|≤Cα}ℙ(E | X_i = a) ≤ Cα sup_{i,a}ℙ(E | X_i = a).
*Claim: Let z₁,z₂ ∈ D(x,8), z₃,z₄ ∈ D(y,ϱ), |d(z₁,z₂)−ρ| ≤ 1, |d(z₃,z₄)−ρ| ≤ 1, d_±(x,y) ≥ ϱ₁. Then the covariance matrix of the values and gradients of h at z₁, z₂ and of h+αg at z₃, z₄ is at least c·I.* The points z₁, z₂ have d_±-distance at least 17 from z₃, z₄. In the plane with h = h+αg = f the claim follows for |x−y| ≤ R₁ from [B], Lemma 4 and compactness; for |x−y| ≥ R₁, R₁ large, the matrix consists of two diagonal blocks, which are ≥ c·I by the same lemma, and of off-diagonal blocks of size CR₁^{-1/2}. On the sphere the matrix for d_±(x,y) ≤ R₁ differs from the one in the plane by O(κ^{-2}) (replace y by −y if necessary), and for d_±(x,y) ≥ R₁ the block argument applies. The passage from f to h and h+αg changes the matrix by O(α). This proves the claim.
By the claim the conditional law of the field h+αg on D(y,ϱ+1), given X_i = a, satisfies the condition (b) of Lemma 2 with constants that do not depend on α, κ, x, y: conditional covariance matrices are Schur complements. It satisfies (a) too, since the conditional field is h+αg−𝔼[h+αg|X_i]+𝔼[h+αg|X_i = a] in law. So Lemma 2 gives ℙ(E | X_i = a) ≤ Cδ^{1/5}. ∎

## 7. The lower bounds in Theorems C and C′

On 𝓤_x^α let ℓ̂_x(g) = ℓ_h(g)/n_h = ⟨ξ_g,b̂_x⟩, where ξ_g is the Gaussian vector of g and b̂_x ∈ 𝖧 is a unit vector that depends on f₁; it is a combination of at most two vectors v_z, z ∈ D(x,7), with bounded coefficients. Let Ω₀ = 𝕏 on the sphere and Ω₀ = D(0,R/2) in the plane, and
Z = ∫_{Ω₀}1_{𝓤_x^α}(f₁)H₅(ℓ̂_x(g))dx.
Then 𝔼Z = 0, and by the Cauchy–Schwarz inequality on the product space of f₁ and g
(7.1) Var N(f) ≥ (𝔼[N(h+αg)Z])²/𝔼Z².

**The variance of Z.** We have |⟨b̂_x,b̂_y⟩| ≤ C min(1,d_±(x,y)^{-1/2}). So
𝔼Z² = ∫∫𝔼[1_{𝓤_x^α}1_{𝓤_y^α}·120⟨b̂_x,b̂_y⟩⁵]dxdy ≤ C∫_{Ω₀}ℙ(𝓤_x^α)∫min(1,d_±(x,y)^{-5/2})dy dx ≤ Cα|Ω₀|.

**The contribution of the neighbourhood of x.** Fix x and f₁ ∈ 𝓤_x^α, and let θ = −β(h)/(αn_h) ∈ [−1/10,1/10]. By Lemma 5(i)
∫_{D(x,ϱ₁)}ψ_y(h+αg)dy = ν(h)+m_\*1{ℓ̂_x(g) > θ}+𝖾, 𝔼[𝖾² | f₁] ≤ Cα^{3/4}.
Indeed, |𝖾| ≤ C always; outside the events {G > α^{-1/8}} and {|ℓ̂_x(g)−θ| ≤ Cα^{3/4}} we have |𝖾| ≤ CαG ≤ Cα^{7/8}; the two events have probability at most Cα^{3/4}. Since 𝔼1{ζ > θ}H₅(ζ) = H₄(θ)ϕ(θ) with H₄(θ) = θ⁴−6θ²+3 ≥ 2.9 and ϕ(θ) ≥ 0.39, we get
(7.2) 𝔼[∫_{D(x,ϱ₁)}ψ_y(h+αg)dy·H₅(ℓ̂_x(g)) | f₁] = m_\*H₄(θ)ϕ(θ)+O(α^{3/8}), H₄(θ)ϕ(θ) ≥ 1.1.
On the sphere the nodal set is invariant under y ↦ −y. So ψ_{−y} = ψ_y, and D(−x,ϱ₁) gives the same contribution.

**The contribution of the other points.** Let r = d_±(x,y) ≥ ϱ₁ and Y = ψ_y(h+αg). For an integer K ≥ 1 let Y^K = 𝔼[Y | f₁, P_{W_K(y)}ξ_g]. The conditional expectation of H₅(ℓ̂_x(g)), given P_{W_K(y)}ξ_g, has mean 0 and norm (120)^{1/2}|P_{W_K(y)}b̂_x|⁵. By Lemma 3(a) |P_{W_K(y)}b̂_x|² ≤ C min(1,K/r). So
(7.3) |𝔼[Y H₅(ℓ̂_x(g)) | f₁]| ≤ C min(1,K/r)^{5/2}Var(Y | f₁)^{1/2}+C‖Y−Y^K‖_{L²(·|f₁)}.
*First term.* Let g' be an independent copy of g and δ = α^{1/2}. If h+αg ∈ 𝓢_y(δ) and α|g−g'|_{C²(D(y,ϱ))} ≤ δ, then Lemma 1 applies to h+αg and h+αg'. As (g,g') is independent of f₁, Lemma 6 gives
𝔼[1_{𝓤_x^α}Var(Y|f₁)] = ½𝔼[1_{𝓤_x^α}|ψ_y(h+αg)−ψ_y(h+αg')|²] ≤ Cα(Λ_δ²δ+δ^{1/5}+ℙ(|g−g'|_{C²(D(y,ϱ))} > α^{-1/2})) ≤ Cα^{1+1/10}.
*Second term.* Let g'' arise from g if the coefficients of ξ_g in W_K(y)^⊥ are replaced by an independent copy. As in the proof of Lemma 4, ℙ(|g−g''|_{C²(D(y,ϱ))} > δ_K) ≤ Ce^{-K/2} for δ_K = e^{-K/4}, and this event is independent of f₁. By Lemmas 1 and 6
𝔼[1_{𝓤_x^α}‖Y−Y^K‖²_{L²(·|f₁)}] = ½𝔼[1_{𝓤_x^α}|ψ_y(h+αg)−ψ_y(h+αg'')|²] ≤ Cαe^{-K/20}.
Since also ‖Y−Y^K‖² ≤ Var(Y|f₁), the left side is at most C(α^{1+1/10})^{1/2}(αe^{-K/20})^{1/2} = Cα^{1+1/20}e^{-K/40}.
Now take K = K(r) = ⌈320 log(2+r)⌉. By the Cauchy–Schwarz inequality with ℙ(𝓤_x^α) ≤ Cα,
𝔼[1_{𝓤_x^α}|𝔼[Y H₅(ℓ̂_x(g)) | f₁]|] ≤ Cα^{1+1/40}(min(1,K(r)/r)^{5/2}+(2+r)^{-4}),
and the integral of the bracket over all y is at most C, because ∫^∞(log r)^{5/2}r^{-5/2}r dr < ∞. So
(7.4) 𝔼[1_{𝓤_x^α}|∫_{d_±(x,y)≥ϱ₁}𝔼[ψ_y(h+αg)H₅(ℓ̂_x(g)) | f₁]dy|] ≤ Cα^{1+1/40}.

**Conclusion.** By (1.2), (7.2), (7.4) and Lemma 6(a), for every x ∈ Ω₀ the number m_\*^{-1}𝔼[1_{𝓤_x^α}N(h+αg)H₅(ℓ̂_x(g))] is at least
ℙ(𝓤_x^α)(1.1−Cα^{3/8})−Cα^{1+1/40} ≥ cα,
if α = α(ρ) is chosen small enough. (On the sphere the first term is doubled.) So |𝔼[N(h+αg)Z]| ≥ cα|Ω₀|, and (7.1) gives
Var N(f) ≥ (cα|Ω₀|)²/(Cα|Ω₀|) = c(ρ)|Ω₀|.
On the sphere |Ω₀| = 4πκ² ≥ 4πn², in the plane |Ω₀| = πR²/4. This proves the lower bound in Theorem C and Theorem C′. ∎

## 8. Remarks

**On the condition ρ > 2j.** It is used in Lemma 5 only. For ρ < 2j there are no such curves: |Ω_γ| ≥ πj²(1−O(κ^{-2})) and the isodiametric inequality give diam γ ≥ 2j−O(κ^{-2}).

**On the size of the upper bound.** The proof gives n² log n. The only possible source of the logarithm is the fourth chaos. It is a multiple of an integral of type n²∫:f⁴: plus similar terms with derivatives, whose variance has the order n² log n; whether the coefficients combine to a nonzero main term I did not decide.

**On the lower bound for the number of all components.** Section 7 uses that N_ρ is a sum of local terms. For N(f_n) itself the changes at the low saddles are not local, and the argument does not apply.

**Points to check first.** Lemma 3(c); Lemma 4 (the exponent 1/5 in Lemma 2 for the condition (S2)); Lemma 5, both types; Lemma 6(b); the balance in (7.4) (a power of α is gained in both terms of (7.3)).

**Numerical checks** (`code_blind_B/check_C.py`, output `check_C.out`; illustration only): monotonicity of c(r) and the diameters of the loops Γ₁ for four values of ρ; the bounds in Lemma 3(a), (b) for n = 60 and n = 200; sample variances of N_ρ(f_n) for ρ = 7 (300 samples each): Var/n² ≈ 0.13, 0.10, 0.11 for n = 16, 24, 36.

**External results used.** The Cauchy–Schwarz type bound for chaos of two subspaces (S. Janson, *Gaussian Hilbert Spaces*, Chapter IV); the addition theorems; interior elliptic estimates; the Faber–Krahn inequality. The Kac–Rice formula is not used in this part.

## 9. Literature

The searches of [B], Section 8, cover this part too. For local functionals (nodal length, number of critical points) of random spherical harmonics variances of the order n² log n in the present scaling are known (I. Wigman; V. Cammarota, D. Marinucci, M. Rossi, I. Wigman), and they come from the fourth chaos. No paper on the variance of the number of nodal components of bounded size was found. **Verdict: new as far as I can tell**; the upper bound is an application of the standard method (chaos decomposition of a local functional), with the truncation in angular modes as the additional point.
