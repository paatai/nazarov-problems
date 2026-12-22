Curated by Paata Ivanisvili

# Blind reconstruction A3: constant projections, and constant maximal sections on almost all directions, in every dimension

**State of this file: FINAL, 22 December 2026, 12:33 PT** (work began at 12:08 PT). Statements: `blind_statements_A3.md`, md5 fadb015d61549e5ea2d67001f5ef7c96.

| claim | verdict | level | where |
|---|---|---|---|
| **Claim 1** (all d ≥ 3) | **VALID**, from Claims 2, 3 and Claims 3, 4 of A2 | 1 | Section 4 |
| **Claim 2** (several intervals) | **VALID**; the proof of the other reader for one interval, with a new right inverse for several intervals and both signs | 1, with `blind_reconstruction_A2.md` | Section 3 |
| **Claim 3** (existence of g₀, d ≥ 7) | **VALID**, own complete proof | 1 | Sections 1, 2 |
| **Claim 4** (k-dimensional sections and projections) | **VALID**, from Claim 1 | 1 | Section 5 |

*Corrections to the statements:* none is needed.

## 0. What was read

`RULES_BLIND2.md`, `blind_statements_A3.md`, `blind_statements_A2.md`. The proofs of Claims 1, 3 and 4 were found with these files only. After that (12:18 PT) I read `blind_reconstruction_A2.md` (md5 b2004c7a6914167b9579592e8e1c7c31), written by another reader; the task allows this. It is used in Section 3 only: I checked its Sections 1–4 line by line and quote the formulas that I need. The hints (level 2) and all other files of the folder were not opened. I had not worked on this target before.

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

*G ∈ C¹[0,β).* Let v = V[G] = 𝒜φ, φ ∈ C^∞ by 1.1, β′ < β, h ≠ 0, |h| small (for h > 0 the function D_hG vanishes only on [0,e^{−h}σ′]; so the results above are used with σ′/2 in place of σ′, which changes neither 𝒜 nor N, only the constants), Δ_h = (D_hG−G)/h and H_h = D_hG+G on [0,β′]. V[D_hG]−V[G] = h{𝒜(H_hΔ_h)−𝒜H_h𝒜Δ_h}, so by (1.2)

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

**2.3. Smoothing and correction.** Let η > 0 be small compared with S₀, T−S₁ and all c_{i+1}−c_i, and 3η(J+1) < δ₁. (So σ+2η < S₀, because σ < S₀/2.) Put

B_i = [c_i+η/4, c_{i+1}−η/4], I_i = [c_i+2η, c_{i+1}−η], i = 0, …, J.

For smooth g with g = 0 on [0,σ/2] let e[g] = g²−2g𝒜g−𝒩(g,g)−Ŵ; so V[g]−ŵ = 𝒜e[g], and e[g_*] = 0. Choose g^ε ∈ C^∞[0,1], ε → 0, uniformly bounded, g^ε = 0 on [0,σ/2], g^ε → g_* uniformly on every B_i and in L¹(0,T). Then e[g^ε] → 0 uniformly on every B_i and in L¹.

*Claim.* For i = 0, …, J+1 there are g_i^ε ∈ C^∞[0,1] with the same properties and with V[g_i^ε] = ŵ on I_l for all l < i.

For i = 0 take g^ε. *Step from i to i+1.* Let g = g_i^ε, e = e[g], E = V[g]−ŵ = 𝒜e. Let χ_i ∈ C^∞ with χ_i = 0 on [0,c_i+η], χ_i = 1 on [c_i+2η,T]. ŵ is smooth on (σ,T], since ŵ(S) = 𝔼Ŵ(St)1_{St≥σ}. So χ_iE is smooth, χ_iE = 𝒜ϱ with ϱ ∈ C^∞, ϱ = 0 on [0,c_i+η], and by 1.3 |ϱ| ≤ |e|+C_η‖e‖_{L¹} on [c_i+η,β_i], β_i = c_{i+1}−η/4. So ϱ → 0 uniformly on [0,β_i].

We look for γ ∈ C⁰[0,β_i], γ = 0 on [0,c_i+η], with V[g+γ] = V[g]−χ_iE on [0,β_i]. By (b) this means

2(g−𝒜g)γ = −ϱ − γ² + 2g𝒜γ + 2γ𝒜γ + 2𝒩(g,γ) + 𝒩(γ,γ). (2.2)

On [c_i+η/4,β_i] we have |g−𝒜g| ≥ ¼ for small ε. After division by 2(g−𝒜g), the right side is, on a small ball of C⁰, a contraction in a norm ‖·‖_λ: the terms γ² and γ𝒜γ have small Lipschitz constants, because γ is small, and the other terms are of Volterra type, by (a). So there is a solution γ with ‖γ‖_∞ ≤ C‖ϱ‖_∞ → 0. Let G = g+γ. V[G] is smooth on [0,β_i], G = g is smooth on [0,c_i+η], and |G−𝒜G| ≥ 1/8 on [c_i+η/2,β_i]. By 1.4 (α = c_i+η/2, α₁ = c_i+η, β = β_i) G is smooth on [0,β_i). Let θ_i ∈ C^∞, θ_i = 1 on [0,c_{i+1}−η], θ_i = 0 on [c_{i+1}−η/2,1], and g_{i+1}^ε = g+θ_iγ. It is smooth, tends to g_* in the same sense, and is equal to G on [0,c_{i+1}−η]. So V[g_{i+1}^ε] = ŵ on I_i, and nothing has changed on [0,c_i+η], which contains I_l for l < i. This proves the claim.

Let g₀ = g_{J+1}^ε with a small ε. It is smooth on [0,1], 0 near 0, V[g₀] = ŵ = w on every I_i∩[S₀,S₁], and |g₀−𝒜g₀| ≥ 1/8 there. The sets I_i∩[S₀,S₁] that have interior points, numbered again from left to right, are the intervals of the claim (their number need not be the J used here). They cover [S₀,S₁] except for the gaps (c_i−η,c_i+2η), whose total length is ≤ 3η(J+1) < δ₁. **This proves Claim 3.** ∎

*Remark.* The proof works for every d ≥ 7 in the same way. The switching of the sign is used to make 𝒜g_* and 𝒩(g_*,g_*) small, so that the bracket in (2.1) stays positive; for d ≤ 6 this is not necessary, because (𝒜g)²+𝒩(g,g) ≥ 0 (d = 4, 5, 6) or by a maximum principle (d = 3), see `blind_reconstruction_A2.md`, Section 5.

## 3. Proof of Claim 2

**3.1. What is used from `blind_reconstruction_A2.md`.** Write [R] for that report; its α is our k = (d−2)/2, and I write 𝓕_ε(g) for its 𝒩_ε(g). I checked the following facts, which hold for every d ≥ 3.

* (R1) ([R], Section 1.) For g ∈ C^∞[0,1] that is constant near 0 and small ε > 0 there is a body of revolution K(ε,g) with C^∞ boundary of positive curvature, P_K ≡ κ_{d−1} and h_K → 1 in C^∞ as ε → 0, uniformly for g in bounded sets of C^∞. With b(ξ) = −(d−1)ε∫_0^ξη(d/dη)g(|η|)dη and p = (1+b)^{1/(d−1)} its support function is h(⟨v,e⟩), h(ξ) = 1+εg(0)ξ−ξ∫_0^ξ(p(η)−1)η^{−2}dη.
* (R2) ([R], Section 2.) M_K(u) = κ_{d−1}−½|S^{d−2}|ε²𝓕_ε(g)(S), S = √(1−⟨u,e⟩²), where 𝓕_ε(g)(S) is smooth in (ε,S), S ∈ (0,1), also at ε = 0, and 𝓕_0(g)(S) = (1−S²)Var g(St).
* (R3) ([R], 3.1, 3.2.) The maximal section in the direction u cuts the meridian at the normals ξ₊(S) and −ξ₋(S), ξ_±(S) = S+O(ε). If f ∈ C^∞[0,1] vanishes near 0, then 𝓕_ε′(g)f at S depends only on f on [0,max ξ_±(S)].
* (R4) ([R], 3.3–3.6.) *The right inverse for one interval.* Let I = [S₀,S₁] ⊂ [S₀″,S₁″] ⊂ (0,1), S₀″ < S₀, S₁ < S₁″, and let 𝔼g₀(St)−g₀(S) > 0 on [S₀″,S₁″]. Let g = g₀+χu, χ a fixed cut-off function that vanishes near 0, |u|_{r₀} ≤ δ₀, 0 < ε ≤ ε_*. For φ ∈ C^∞(I) there is f = Ψφ ∈ C^∞[0,1], linear in φ, with 𝓕_ε′(g)f = φ on I, f = 0 on [0,S₀″], f constant on [S₁″,1], and

|Ψφ|_s ≤ C_s(|φ|_{s+r}+|u|_{s+r}|φ|_r) for all s ≥ 0, (3.1)

with r and C_s independent of ε, u and φ. Only the sign of 𝔼g₀(St)−g₀(S) on [S₀″,S₁″] is used, nothing about the size of Var g₀(St).
* (R5) ([R], 3.4.) 𝓕_ε is tame, uniformly in ε: |𝓕_ε(g₀+χu)|_s ≤ C_s(1+|u|_{s+r}), |𝓕_ε′(g₀+χu)f|_s ≤ C_s(|f|_{s+r}+|u|_{s+r}|f|_r) on compact subsets of (0,1), for f that vanish near 0, and in the same way for the second derivative.

(The points that decide (R4) are these. The two ends satisfy ξ₊−ξ₋ = 2ε(1−S²)(𝔼g(St)−g(S))+O(ε²) ≥ a₀ε. In the variable z = ξ₊(S) the linearized equation becomes, after a derivative of order k, β(z) = (1+εm)β(z−εe)+ε∫K₁β−∫_{z−εe}^zK₂β+εΘ with e ≥ a₀; in the norm sup e^{−γz}|β(z)| with large γ the right side has the factor 1−cε, which cancels the ε in front of Θ. I derived these formulas again.)

**3.2. The other sign.** *𝓕_ε(−g) = 𝓕_ε(g).* Indeed, b is odd in ξ and changes its sign with g; so p_{−g}(ξ) = p_g(−ξ) and h_{−g}(ξ) = h_g(−ξ): K(ε,−g) is the mirror image of K(ε,g) in e^⊥, and M depends on S only. Differentiation gives 𝓕_ε′(g)f = 𝓕_ε′(−g)(−f). Hence, if 𝔼g₀(St)−g₀(S) < 0 on [S₀″,S₁″], then (R4) for −g₀, −u yields an operator Ψ⁻, and Ψφ := −Ψ⁻φ has all the properties in (R4). So (R4) holds if 𝔼g₀(St)−g₀(S) ≠ 0 on [S₀″,S₁″].

**3.3. The right inverse for several intervals.** Let I_j = [p_j,q_j], q_j < p_{j+1}, j = 1, …, J, and g₀ as in Claim 2. By continuity there is ϑ > 0 such that the intervals [p_j−2ϑ,q_j+2ϑ] ⊂ (0,1) are disjoint and 𝔼g₀(St)−g₀(S) has no zero on them. Let Ψ_j be the operator of (R4) for I_j and [S₀″,S₁″] = [p_j−ϑ,q_j+ϑ], with a common cut-off function χ, χ = 0 near 0 and χ = 1 on [p₁−2ϑ,∞), and common r, r₀, δ₀, ε_*. For φ ∈ C^∞(I₁∪…∪I_J) define successively

f₁ = Ψ₁(φ|_{I₁}), f_j = Ψ_j((φ−𝓕_ε′(g)(f₁+…+f_{j−1}))|_{I_j}), Ψφ = f₁+…+f_J. (3.2)

*Then 𝓕_ε′(g)Ψφ = φ on I₁∪…∪I_J.* On I_j we have 𝓕_ε′(g)(f₁+…+f_j) = φ by construction. For i > j, f_i = 0 on [0,p_i−ϑ] ⊃ [0,q_j+ϑ]; for small ε max ξ_±(S) ≤ q_j+ϑ for S ≤ q_j, so 𝓕_ε′(g)f_i = 0 on I_j by (R3).

*Estimates.* Ψ is composed of at most 2J tame linear operators. By induction, from (3.1) and (R5), |f_j|_s ≤ C_s(|φ|_{s+r_j}+|u|_{s+r_j}|φ|_{r_j}), if |u|_{r₀} ≤ δ₀ with an r₀ that is larger than all the r_j; for in |u|_{s+r}|f_{j−1}|_r the second factor is ≤ C|φ|_{r_j}, and |u|_{s+r}|u|_{r₀} ≤ δ₀|u|_{s+r}. So (3.1) holds for Ψ with a larger r, uniformly in ε ∈ (0,ε_*]. As in [R], 3.6, f_j is extended by a constant and cut off outside [0,2], so that Ψφ ∈ C_c^∞(ℝ).

**3.4. Conclusion.** Now Section 4 of [R] applies word for word with Ω = the union of the interiors of I₁, …, I_J in place of (S₀,S₁). The theorem of Saint Raymond (L'Enseignement Math. 35 (1989), 217–226), quoted there, is stated for open sets Ω ⊂ ℝⁿ (see also Remark 1 in Section 6, which needs only an interval); on finitely many disjoint intervals the norms of C^s and H^s are compared interval by interval. The map is Φ_ε(u) = 𝓕_ε(g₀+χũ)−1 on Ω, ũ = θ(|u|²_{3D₀}/δ²)u; as in [R], D₀ is the integer and δ the radius in the hypotheses of that theorem, |·|_s is here the norm of H^s, and θ is a cut-off function, θ = 1 on [0,1], θ = 0 on [2,∞). By (R5) and 3.3 its hypotheses hold with constants that do not depend on ε, and

Φ_ε(0) = 𝓕_ε(g₀)−𝓕_0(g₀) = O(ε) in every C^s(Ω),

because 𝓕_0(g₀)(S) = (1−S²)Var g₀(St) = 1 on I₁∪…∪I_J. So for all sufficiently small ε > 0 there is u with 𝓕_ε(g₀+χũ) = 1 on I₁∪…∪I_J, and |χũ|_s is bounded independently of ε for any prescribed s. The body K = K(ε,g₀+χũ) has all the properties in Claim 2, by (R1) and (R2). ∎

## 4. Proof of Claim 1

We may assume δ < |S^{d−1}|, so that 𝒟 below is not empty. Let S(u) = √(1−⟨u,e⟩²). The image of the surface measure under S is absolutely continuous on [0,1]. So there are 0 < S₀ < S₁ < 1 and δ₁ > 0 such that the complement of {u : S(u) ∈ Z} has measure < δ for every Z ⊂ [S₀,S₁] with |[S₀,S₁]∖Z| < δ₁.

*d ≥ 7.* Take g₀, I₁, …, I_J from Claim 3 and ε₀ > 0 from Claim 2 (all ε ∈ (0,ε₀) are admissible). *3 ≤ d ≤ 6.* Take g₀ from Claim 4 of A2, J = 1, I₁ = [S₀,S₁], and ε₀ from Claim 3 of A2. In both cases let 𝒟 = {u : S(u) ∈ I₁∪…∪I_J}, a closed set, and δ′ = ½|S^{d−2}|ε₀². For c₁ ∈ (κ_{d−1}−δ′,κ_{d−1}) let ε be given by ½|S^{d−2}|ε² = κ_{d−1}−c₁. The body K of Claim 2 (or of Claim 3 of A2) has h_K ∈ 𝒲, P_K ≡ κ_{d−1}, M_K = c₁ on 𝒟, and a C^∞ boundary of positive curvature. For a ball M = P; so K is not a ball. ∎

## 5. Proof of Claim 4

In this section k is the dimension of the subspaces, 2 ≤ k < n. We may assume δ < 1. Let d = k+1 ≥ 3 and let e be a unit vector.

*The body.* Let K′ ⊂ ℝ^d be the body of Claim 1 with a number τ > 0 in place of δ; τ is chosen below. K′ = {ze+y : |y| ≤ R(z)}, y ⊥ e, with a concave function R on an interval. Let K ⊂ ℝⁿ be given by the same formula with y ∈ e^⊥ ⊂ ℝⁿ. It is a convex body of revolution. For a (k+1)-dimensional subspace E that contains e, K∩E is a copy of K′, and K|E = K∩E, because (ze+y)|E = ze+y|E and |y|E| ≤ |y|.

*Projections.* Let H be a k-dimensional subspace and E ⊃ H a (k+1)-dimensional subspace with e ∈ E. Then K|H = (K|E)|H = (K∩E)|H, and vol_k(K|H) = P_{K′}(u) = κ_k =: c₂, where u ∈ E is a unit vector orthogonal to H.

*Sections.* Let x = x_E+y, y ⊥ E. If ze+y′ ∈ K∩(H+x), then its projection to E lies in K∩(H+x_E), and this projection is an isometry on H+x. So max_x vol_k(K∩(H+x)) is attained for x ∈ E and is equal to M_{K′}(u).

*The exceptional set.* M_{K′}(u) depends only on S(u) = √(1−⟨u,e⟩²), and S(u) = |e|H|, the length of the projection of e to H. Let Z be the set of all s ∈ (0,1) for which M_{K′} ≠ c₁ on {S(u) = s}. The set {u ∈ S^{d−1} : S(u) ∈ Z} is disjoint from 𝒟, so its measure is < τ. For a random k-dimensional subspace H of ℝⁿ, |e|H|² has a beta distribution with the parameters k/2, (n−k)/2. So the law of |e|H| is absolutely continuous on (0,1) with respect to the image of the surface measure of S^{d−1} under S, which has a positive density on (0,1). Hence τ can be chosen so small that P(|e|H| ∈ Z) < δ. (|e|H| ∈ {0,1} has probability 0.) Then max_x vol_k(K∩(H+x)) = c₁ for all H outside a set of measure < δ, and c₁ < κ_k = c₂. K is not a ball, since c₁ ≠ c₂. ∎

## 6. Remarks

1. *Claim 2 with the implicit function theorem for one interval only.* Instead of one application with a union of intervals one can apply Section 4 of [R] J times. Suppose that g^{(j−1)} is as close to g₀ as we like in a prescribed norm C^s, for small ε, and 𝓕_ε(g^{(j−1)}) = 1 on I₁, …, I_{j−1}. Let χ_j ∈ C^∞, χ_j = 0 on (−∞,p_j−2ϑ], χ_j = 1 on [p_j−ϑ,∞), and consider Φ(u) = 𝓕_ε(g^{(j−1)}+χ_jũ)−1 on the interior of I_j, with the right inverse Ψ_j of 3.2, whose values vanish on [0,p_j−ϑ]. Φ(0) = 𝓕_ε(g^{(j−1)})−𝓕_0(g₀) is small in C^{2D₀}(I_j). The solution g^{(j)} = g^{(j−1)}+χ_jũ coincides with g^{(j−1)} on [0,p_j−2ϑ]; so by (R3), applied along the segment g^{(j−1)}+λχ_jũ, 0 ≤ λ ≤ 1, the equations on I₁, …, I_{j−1} are preserved. The number of derivatives that must be controlled is finite in each of the J steps, so one chooses these numbers and the radii δ from the last step to the first.
2. *Where d ≥ 7 is used.* Only in Lemma N. Its proof for integer k works for every k ≥ 1, the one for k = p+½ needs p ≥ 2. So Sections 1 and 2 also cover d = 4 (there N(S;x,y) = −c_d/S²) and d = 6, but not d = 3 and d = 5. This is not needed, since Claim 4 of A2 gives more for 3 ≤ d ≤ 6 (one interval).
3. *What the claims do not say.* M_K = c₁ is not obtained for all directions. The equation is not solved near S = 0 (g₀ is constant near 0, so Var g₀(St) = 0 there), near S = 1, and in the gaps between the intervals, where g₀(S)−𝔼g₀(St) changes its sign.

## 7. Tests (evidence only; programs in `code_blind_A3/`)

* `check_kernel.py`: identity (1.3) at one point (x,y,S) = (0.3,0.42,0.8) for d = 4, 6, 7, 8, 9, 10; relative error ≤ 2·10^(−7) (d = 7, 9 with a numerical half-integral), otherwise ≤ 10^(−9). On the test points, which include pairs with y−x = 0.001, the largest |N| is 11.1 = 1/0.3² for d = 4 and between 39 and 55 for the other d.
* `check_jump_solution.py`: the solution of (2.1) for d = 8, 10, 12, 16 with 1, 4, 12, 40 sign intervals on [0.1,0.95], computed by an ordinary differential equation for the target W1_{[σ,T]} (without the correction φ_σ of 2.1). Var, recomputed by an independent quadrature, agrees with the target up to 2·10^(−7) for one interval and up to 4.3·10^(−4) with jumps; in the two cases that I refined, the second error is halved when the grid is halved, as expected for the trapezoidal rule at jumps. The bracket in (2.1) stays above 1.02, and sup|𝒜g_*| decreases about like the length of the sign intervals (2.66, 0.82, 0.28, 0.07 for d = 8). In these cases one sign interval is already enough; so Claim 4 of A2 may be true for all d (the same is said in [R], Section 7), but this is not proved here.
* `check_body.py`: the bodies K(ε,g) for d = 7, 8 and one function g for which 𝔼g(St)−g(S) changes its sign, at S = 0.45, 0.6, 0.75, 0.9 and ε = 0.02, 0.01, 0.005: 𝓕_ε(g)(S) agrees with (1−S²)Var g(St) up to 10^(−4), and (ξ₊−ξ₋)/(2ε(1−S²)) with 𝔼g(St)−g(S) up to 0.001 at ε = 0.005, for both signs. At ε = 0.01: |P_K/κ_{d−1}−1| ≤ 2·10^(−9), and the bodies for g and −g have the same M.

The construction in 2.3 and the exact solution in Section 3 were not tested numerically.

## 8. Sources and literature (searched 12:23–12:27 PT, after the proofs were on file)

* *Imported theorem.* Saint Raymond, L'Enseignement Math. 35 (1989), 217–226. I could not open the article, because the publisher's site asks for a human verification, and I did not read the proof of the theorem. The statement is taken from [R]. What a search index shows of the article (Ω an open subset of ℝⁿ, smallness of ‖Φ(u₀)‖_{2D₀}, D = 16D₀²+43D₀+24) and a later paper that quotes it (Bull. Korean Math. Soc. 40 (2003), no. 2, 289 ff.) agree with it. By Remark 1 it is needed only for an interval.
* *Neighbours* (I read the abstracts and introductions, not the whole papers). F. Nazarov, D. Ryabogin, A. Zvavitch, *Non-uniqueness of convex bodies with prescribed volumes of sections and projections* (arXiv:1112.3976): for even d ≥ 4 two essentially different convex bodies with the same central sections, maximal sections and projections. They write on p. 2: "in any dimension d ≥ 3, it is not even known whether the conditions M_K ≡ c₁, P_K ≡ c₂ are incompatible for c₁ < c₂." The same authors, *An asymmetric convex body with maximal sections of constant volume* (arXiv:1201.0393): for every d ≥ 3 a convex body of revolution with M_K ≡ const that is not a ball. R. Gardner, D. Ryabogin, V. Yaskin, A. Zvavitch (arXiv:1101.3364): two convex bodies of revolution, one origin-symmetric and one not centrally symmetric, with the same maximal sections. *Simultaneous Busemann–Petty and Shephard volume comparisons* (arXiv:2608.29505, abstract only): uses a body of constant brightness, but compares central sections.
* *Verdict.* Six arXiv queries (titles and abstracts) and the papers above show no result of the form P_K ≡ c₂ and M_K = c₁ on almost all directions. Claims 1–4 are new as far as I can tell; I did not follow the citations of these papers. I found no answer to the question for all directions. No search result came from a copy of this repository.
