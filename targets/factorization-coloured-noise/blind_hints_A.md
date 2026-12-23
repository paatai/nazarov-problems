Curated by Paata Ivanisvili

# Hints for level 2 (only if level 1 fails): statements of the key steps, without proofs

Notation of `blind_statements_A.md`. r₀ = 1 after scaling. Time is cut into blocks Δ_k = ((k−1)h,kh], h ∈ [1,2], T = Nh. For a path ω: E_k = exp(β∫_{Δ_k}ξ(r,ω_r)dr), φ_k = ⟨E_k⟩, η_k = E_k/φ_k−1. A prime belongs to a second path ω′. "ε" is a number that tends to 0 as β → 0; κ(u) = (1+|u|)^{−q̄}, 2 < q̄ < q.

**H1 (identity for two paths, class F).** For an interval I of blocks let D_I = Σ_{S∪S′=I}Cov(∏_{k∈S}η_k,∏_{k∈S′}η′_k), D_∅ = 0, and for J = [a,b] ⊂ [1,N] let 𝔇_J = ∏_{k∈J}φ_kφ′_k(D_{[a,b−1]}+1_{b=N}D_{[a,b]}). For G = [a,b] let A_G(ω) = φ_b⟨∏_{a≤k<b}E_k⟩ if b < N and A_G(ω) = ⟨∏_{a≤k≤N}E_k⟩ if b = N; A_∅ = 1. Then ⟨∏_{k=1}^NE_kE′_k⟩ = Σ_mΣ_{J₁<…<J_m}∏_i𝔇_{J_i}∏_{i=0}^mA_{G_i}(ω)A_{G_i}(ω′), J_i disjoint intervals, G_i the intervals between them. For Gaussian fields the same with A_G = ⟨∏_{k∈G}E_k⟩ and 𝔇_J a sum over sets of pairs of blocks.

**H2 (bounds).** |𝔇_J| ≤ εe^{−cn}, n = |J|, and |𝔇_J| ≤ εe^{−cn}(1+ρ)^{−q̄} if the two paths stay in the balls of radius ρ/4 around two points at distance ρ.

**H3 (one path).** The kernels K_g(z) = p_{gh}(z)E^{z,gh}_{0,0}[A_{[1,g]}] (both types) have transforms ∫e^{θ·z}K_g(z)dz = a(θ)Λ(θ)^g(1+O(e^{−cg})) for complex θ near 0, by a renewal equation whose generating function has one simple pole; and Λ(θ)^{−g}e^{θ·z}K_g(z) = a(θ)𝔤_{g∇²lnΛ(θ)}(z−g∇lnΛ(θ))+O(g^{−(d+1)/2}) uniformly in z, θ real and small.

**H4 (transience).** With the normalized tilted kernels k_g: sup_u∫∫k_g(z)k_g(z′)κ(u+z−z′)dzdz′ ≤ C(1+g)^{−1−γ}.

**H5 (three second moments).** Let X = Z^{y,t}_{x,s}/⟨Z^{y,t}_{x,s}⟩, θ = θ(v), and Y = Z^{Mh,(θ)}_{x,s}Ẑ^{Mh,(θ)}_{y,t} with M = 2L ≤ N/16. Then ⟨X²⟩, ⟨XY⟩, ⟨Y²⟩ all equal 𝒢𝒢̂+O(L^{−γ}+L/N+N^{−1/2}), 𝒢 = lim⟨(Z^{T,(θ)}_{x,s})²⟩, 𝒢̂ = lim⟨(Ẑ^{T,(θ)}_{y,t})²⟩.
