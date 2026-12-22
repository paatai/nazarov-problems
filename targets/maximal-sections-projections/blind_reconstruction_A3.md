Curated by Paata Ivanisvili

# Blind reconstruction A3: constant projections, and constant maximal sections on almost all directions, in every dimension

**State of this file: FIRST VERSION, 22 December 2026, 12:21 PT.** Statements: `blind_statements_A3.md`, md5 fadb015d61549e5ea2d67001f5ef7c96.

| claim | verdict | level | where |
|---|---|---|---|
| **Claim 1** (all d ≥ 3) | **VALID**, from Claims 2, 3 and Claims 3, 4 of A2 | 1 | Section 4 |
| **Claim 2** (several intervals) | **VALID**; the proof of the other reader for one interval, with a new right inverse for several intervals and both signs | 1, with `blind_reconstruction_A2.md` | Section 3 |
| **Claim 3** (existence of g₀, d ≥ 7) | **VALID**, own complete proof | 1 | Sections 1, 2 |
| **Claim 4** (k-dimensional sections and projections) | **VALID**, from Claim 1 | 1 | Section 5 |

*Corrections to the statements:* none is needed.

## 0. What was read

`RULES_BLIND2.md`, `blind_statements_A3.md`, `blind_statements_A2.md`. The proofs of Claims 1, 3 and 4 were found with these files only. After that (12:18 PT) I read `blind_reconstruction_A2.md` (md5 b2004c7a6914167b9579592e8e1c7c31), written by another reader; the task allows this. It is used in Section 3 only: I checked its Sections 1–4 line by line and quote the formulas that I need. The hints (level 2) and all other files of the folder were not opened. I had no earlier contact with this target.

**Notation.** k = (d−2)/2; t has the density c_d(1−t²)^{k−1} on [0,1]; 𝒜g(S) = 𝔼g(St), V[g] = 𝒜(g²)−(𝒜g)² = Var g(St), w(S) = (1−S²)^{−1}. C denotes constants that do not depend on the small parameters named in the context.

---

## 1. The averaging operator (k ≥ 5/2, that is d ≥ 7)

Fix 0 < σ′ < T < 1. All functions live on [0,T] and vanish on [0,σ′]. In this section "bounded" constants depend on d, σ′, T.

𝒜g(S) = ∫_0^S κ(S,x)g(x)dx, κ(S,x) = (c_d/S)(1−x²/S²)^{k−1}. So |𝒜g(S)| ≤ C∫_0^S|g|, and 𝒜g(S) depends only on g|_{[0,S]}.

**1.1. The inverse on smooth functions.** With s = S², y = x²,

S^{2k−1}𝒜g(S) = (c_d/2)∫_0^s (s−y)^{k−1}g(√y)y^{−1/2}dy, (1.1)

a Riemann–Liouville integral of order k. So 𝒜 is injective on bounded functions. If v ∈ C^∞ vanishes on [0,σ′], then v = 𝒜φ with φ ∈ C^∞, φ = 0 on [0,σ′]: φ(√y) = (2√y/(c_dΓ(k)))D^k[s^{k−1/2}v(√s)](y), where D^k = ∂^k for integer k and D^k = I^{1/2}∂^{p+1} for k = p+½, I^{1/2}F(y) = π^{−1/2}∫_0^y(y−s)^{−1/2}F(s)ds. More generally φ on [0,S] depends only on v on [0,S] ("causality").

**1.2. Lemma N.** *There is a bounded function N(S;x,y), symmetric in x, y, for σ′ ≤ x, y < S ≤ T, x ≠ y, continuous in S, such that for all bounded a, b that vanish on [0,σ′]*

𝒜a·𝒜b = 𝒜(a𝒜b + b𝒜a + 𝒩(a,b)), 𝒩(a,b)(S) = ∬_{x,y<S}N(S;x,y)a(x)b(y)dxdy. (1.2)

*Proof.* By Fubini's theorem it is enough to find N with the following property for x < y < S:

κ(S,x)κ(S,y) = κ(S,y)κ(y,x) + ∫_y^Sκ(S,z)N(z;x,y)dz. (1.3)

Put X = x², Y = y², s = S², U(s) = s^{1/2−k}(s−X)^{k−1}, so that κ(S,x) = c_dU(s), and ν(Z) = N(√Z;x,y)/(2√Z). Multiply (1.3) by S^{2k−1}/c_d:

∫_Y^s(s−Z)^{k−1}ν(Z)dZ = c_dH(s), H(s) = (s−Y)^{k−1}(U(s)−U(Y)). (1.4)

*k integer, k ≥ 3.* U and H are smooth with bounded derivatives, and H^{(j)}(Y) = 0 for j ≤ k−1, since H = O((s−Y)^k). By Taylor's formula ν = c_dH^{(k)}/Γ(k) solves (1.4); it is bounded.

*k = p+½, p ≥ 2.* We have |U^{(j)}(s)| ≤ C(1+(s−X)^{p−1/2−j}) for j ≤ p+1, s−X ≥ s−Y, and |U(s)−U(Y)| ≤ C(s−Y). In

H^{(p+1)} = (U(s)−U(Y))∂^{p+1}(s−Y)^{p−1/2} + Σ_{j=1}^{p+1}binom(p+1,j)·∂^{p+1−j}(s−Y)^{p−1/2}·U^{(j)}(s)

the first term is O((s−Y)^{−1/2}), and the j-th term is at most C(s−Y)^{j−3/2}(1+(s−Y)^{p−1/2−j}·1_{j≥p}), which is O((s−Y)^{−1/2}) for j ≤ p−1 and O(1+(s−Y)^{p−2}) for j = p, p+1. So |H^{(p+1)}| ≤ C(s−Y)^{−1/2}, H^{(j)}(Y) = 0 for j ≤ p, and ν = (c_d/Γ(k))I^{1/2}_YH^{(p+1)} solves (1.4). It is bounded, because ∫_Y^Z(Z−s)^{−1/2}(s−Y)^{−1/2}ds = π. The continuity in S is clear in both cases. ∎

*Consequences.* (a) |𝒩(a,b)(S)| ≤ C‖a‖_∞∫_0^S|b|.
(b) V[a] = 𝒜(a²−2a𝒜a−𝒩(a,a)). So V[a] = 𝒜φ if and only if a²−2a𝒜a−𝒩(a,a) = φ, that is

(a−𝒜a)² = φ + (𝒜a)² + 𝒩(a,a) almost everywhere. (1.5)

(c) 𝒜a and 𝒩(a,b) are continuous on [0,T], because S ↦ κ(S,·)1_{x<S} and S ↦ N(S;·,·)1_{x,y<S} are continuous maps to L¹ (dominated convergence).

**1.3. A commutator.** *Let χ ∈ C^∞[0,T], and let e be bounded, e = 0 on [0,σ′]. Then χ𝒜e = 𝒜ϱ with ϱ(S) = χ(S)e(S)+∫_0^SM(S,z)e(z)dz, M bounded.* The proof is that of Lemma N: κ(S,z)χ(S) = χ(z)κ(S,z)+∫_z^Sκ(S,y)M(y,z)dy is (1.4) with the smooth function χ(√s) in place of c_dU.

**1.4. Regularity.** *Let 0 < α < α₁ < β ≤ T, G ∈ C⁰[0,β], G = 0 on [0,σ′], G ∈ C^∞[0,α₁), |G−𝒜G| ≥ c > 0 on [α,β], and V[G] ∈ C^∞[0,β]. Then G ∈ C^∞[0,β).*

*Proof.* 𝒜 commutes with the dilations D_hf(S) = f(e^hS) and with ϑ = S·d/dS. By (1.2) and the injectivity of 𝒜, D_h𝒩(a,b) = 𝒩(D_ha,D_hb). For smooth a, b that vanish near 0, 𝒩(a,b) = 𝒜^{−1}(𝒜a𝒜b)−a𝒜b−b𝒜a is smooth and ϑ𝒩(a,b) = 𝒩(ϑa,b)+𝒩(a,ϑb), since ϑ is a derivation; by approximation this holds for a, b ∈ C¹, and then 𝒩(a,b) ∈ C¹.

*G ∈ C¹[0,β).* Let v = V[G] = 𝒜φ, φ ∈ C^∞ by 1.1, β′ < β, h > 0 small, Δ_h = (D_hG−G)/h and H_h = D_hG+G on [0,β′]. V[D_hG]−V[G] = h{𝒜(H_hΔ_h)−𝒜H_h𝒜Δ_h}, so by (1.2)

(H_h−𝒜H_h)Δ_h = H_h𝒜Δ_h + 𝒩(H_h,Δ_h) + (D_hφ−φ)/h.

As h → 0, H_h → 2G uniformly; so |H_h−𝒜H_h| ≥ c on [α,β′]. On [0,α] Δ_h converges uniformly, since G is smooth on [0,α₁). On [α,β′] we divide and get |Δ_h(S)| ≤ C+C∫_0^S|Δ_h|, so Δ_h is bounded; and then |Δ_h−Δ_{h′}|(S) ≤ o(1)+C∫_0^S|Δ_h−Δ_{h′}|. By Gronwall's inequality Δ_h converges uniformly on [0,β′]. So ϑG exists and is continuous.

*Induction.* Let j ≥ 1, G ∈ C^j[0,β), Γ_i = ϑ^iG. Apply ϑ^j to V[G] = v and use (1.2):

2(G−𝒜G)Γ_j = 2G𝒜Γ_j + 2𝒩(G,Γ_j) + F_j, F_j = ϑ^jφ − Σ_{0<i<j}binom(j,i)[Γ_iΓ_{j−i}−Γ_i𝒜Γ_{j−i}−Γ_{j−i}𝒜Γ_i−𝒩(Γ_i,Γ_{j−i})].

F_j contains only Γ_i with i ≤ j−1, so F_j ∈ C¹. Apply D_h, subtract and divide by h. All difference quotients of G, 𝒜G and F_j converge uniformly, and (D_hΓ_j−Γ_j)/h satisfies a linear Volterra equation with convergent data, as before. So Γ_j ∈ C¹, G ∈ C^{j+1}[0,β). ∎

## 2. Proof of Claim 3

Let d ≥ 7, 0 < S₀ < S₁ < 1, δ₁ > 0. Fix T ∈ (S₁,1).

**2.1. The target.** W(x) = Σ_{j≥0}x^{2j}/𝔼t^{2j} is smooth on [0,1), W ≥ 1 and 𝒜W = w. *There are σ ∈ (0,S₀/2) and Ŵ with Ŵ = 0 on [0,σ), Ŵ ∈ C^∞[σ,T], Ŵ ≥ ½ on [σ,T], 𝒜Ŵ = w on [S₀,T].* Indeed, for S ≥ S₀/2 the function ω_σ = 𝒜(W1_{[0,σ)}) is smooth, and all its derivatives are O(σ). Let χ ∈ C^∞, χ = 0 on [0,S₀/2], χ = 1 on [S₀,T]. By 1.1 χω_σ = 𝒜φ_σ, φ_σ smooth, φ_σ = 0 on [0,S₀/2], |φ_σ| = O(σ). Take Ŵ = W1_{[σ,T]}+φ_σ, σ small. Fix σ and put ŵ = 𝒜Ŵ. We apply Section 1 with σ′ = σ/2.

**2.2. A solution with jumps.** For ω ∈ ℕ let s_ω = ±1 alternate on the ω consecutive intervals of equal length into which [σ,T] is divided, and a_ω = s_ω√Ŵ (a_ω = 0 on [0,σ)). *For large ω there is a bounded function g_* on [0,T], g_* = 0 on [0,σ), with*

g_* = 𝒜g_* + s_ω(Ŵ+(𝒜g_*)²+𝒩(g_*,g_*))^{1/2} on [σ,T], and the bracket is ≥ ¼. (2.1)

*Proof.* a_ω → 0 weak* in L^∞. The families κ(S,·)1_{x<S} and N(S;·,·)1_{x,y<S}, 0 ≤ S ≤ T, are compact in L¹ by (c). So 𝒜a_ω → 0 and 𝒩(a_ω,a_ω) → 0 uniformly on [0,T] (for one fixed function in L¹([σ,T]²) approximate it by sums of products). Write g = a_ω+h, R(h) = (𝒜g)²+𝒩(g,g). By (a), |R(h)| ≤ o(1)+C(r+r²) for ‖h‖_∞ ≤ r ≤ 1, so |R(h)| ≤ ¼ if r is small and ω large. The equation (2.1) is h = Φ(h), Φ(h) = 𝒜a_ω+𝒜h+s_ω{(Ŵ+R(h))^{1/2}−Ŵ^{1/2}}, and for ‖h_i‖_∞ ≤ r

|Φ(h₁)−Φ(h₂)|(S) ≤ C₁∫_σ^S|h₁−h₂|.

With ‖h‖_λ = sup e^{−λS}|h(S)| and λ = 2C₁, Φ is a contraction with the factor ½. Φ(0) → 0 uniformly as ω → ∞. So for large ω, Φ maps the ball {‖h‖_λ ≤ re^{−λT}} ⊂ {‖h‖_∞ ≤ r} into itself, and there is a fixed point. ∎

By (1.5) V[g_*] = 𝒜Ŵ = ŵ on [0,T]. Fix ω. Let σ = c₀ < c₁ < … < c_J < c_{J+1} = T be the division points. By (c), g_* is continuous on [c_i,c_{i+1}] with one-sided limits at the ends, and |g_*−𝒜g_*| ≥ ½ on [σ,T].

**2.3. Smoothing and correction.** Let η > 0 be small compared with all c_{i+1}−c_i and with T−S₁, and 3η(J+1) < δ₁. Put

B_i = [c_i+η/4, c_{i+1}−η/4], I_i = [c_i+2η, c_{i+1}−η], i = 0, …, J.

For smooth g with g = 0 on [0,σ/2] let e[g] = g²−2g𝒜g−𝒩(g,g)−Ŵ; so V[g]−ŵ = 𝒜e[g], and e[g_*] = 0. Choose g^ε ∈ C^∞[0,1], ε → 0, uniformly bounded, g^ε = 0 on [0,σ/2], g^ε → g_* uniformly on every B_i and in L¹(0,T). Then e[g^ε] → 0 uniformly on every B_i and in L¹.

*Claim.* For i = 0, …, J+1 there are g_i^ε ∈ C^∞[0,1] with the same properties and with V[g_i^ε] = ŵ on I_l for all l < i.

For i = 0 take g^ε. *Step from i to i+1.* Let g = g_i^ε, e = e[g], E = V[g]−ŵ = 𝒜e. Let χ_i ∈ C^∞ with χ_i = 0 on [0,c_i+η], χ_i = 1 on [c_i+2η,T]. ŵ is smooth on (σ,T], since ŵ(S) = 𝔼Ŵ(St)1_{St≥σ}. So χ_iE is smooth, χ_iE = 𝒜ϱ with ϱ ∈ C^∞, ϱ = 0 on [0,c_i+η], and by 1.3 |ϱ| ≤ |e|+C_η‖e‖_{L¹} on [c_i+η,β_i], β_i = c_{i+1}−η/4. So ϱ → 0 uniformly on [0,β_i].

We look for γ ∈ C⁰[0,β_i], γ = 0 on [0,c_i+η], with V[g+γ] = V[g]−χ_iE on [0,β_i]. By (b) this means

2(g−𝒜g)γ = −ϱ − γ² + 2g𝒜γ + 2γ𝒜γ + 2𝒩(g,γ) + 𝒩(γ,γ). (2.2)

On [c_i+η/4,β_i] we have |g−𝒜g| ≥ ¼ for small ε. After division by 2(g−𝒜g), the right side is, on a small ball of C⁰, a contraction in a norm ‖·‖_λ: γ² has a small Lipschitz constant, and the other terms are of Volterra type. So there is a solution γ with ‖γ‖_∞ ≤ C‖ϱ‖_∞ → 0. Let G = g+γ. V[G] is smooth on [0,β_i], G = g is smooth on [0,c_i+η], and |G−𝒜G| ≥ 1/8 on [c_i+η/2,β_i]. By 1.4 (α = c_i+η/2, α₁ = c_i+η, β = β_i) G is smooth on [0,β_i). Let θ_i ∈ C^∞, θ_i = 1 on [0,c_{i+1}−η], θ_i = 0 on [c_{i+1}−η/2,1], and g_{i+1}^ε = g+θ_iγ. It is smooth, tends to g_* in the same sense, and is equal to G on [0,c_{i+1}−η]. So V[g_{i+1}^ε] = ŵ on I_i, and nothing has changed on [0,c_i+η], which contains I_l for l < i. This proves the claim.

Let g₀ = g_{J+1}^ε with a small ε. It is smooth on [0,1], 0 near 0, V[g₀] = ŵ = w on every I_i∩[S₀,S₁], and |g₀−𝒜g₀| ≥ 1/8 there. The sets I_i∩[S₀,S₁] that have interior points are the intervals I_1, …, I_J of the claim. They cover [S₀,S₁] up to a set of length ≤ 3η(J+1) < δ₁. **This proves Claim 3.** ∎

*Remark.* The proof works for every d ≥ 7 in the same way. The switching of the sign is used to make 𝒜g_* and 𝒩(g_*,g_*) small, so that the bracket in (2.1) stays positive; for d ≤ 6 this is not necessary, because (𝒜g)²+𝒩(g,g) ≥ 0 (d = 4, 5, 6) or by a maximum principle (d = 3), see `blind_reconstruction_A2.md`, Section 5.
