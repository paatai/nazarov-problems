Curated by Paata Ivanisvili

# Hints (level 2) for Theorem 1 and Proposition 3. No proofs.

Notation: E = mean over the sphere, R = mean over great subspheres, p = ρ^{n−1}/Eρ^{n−1}, b = Rp; after a dilation (1) reads b = 1/h. θ = E|p−1|, ε = ‖Δb‖₂.

1. *One pointwise inequality.* For the same direction v take the boundary point X of K with normal v and the vector ξ ∈ K° with ⟨ξ,v⟩ = ‖v‖_K. Write ⟨X,ξ⟩ ≤ 1 with spherical gradients of h and ρ. Proposition 3 follows by integration.
2. Multiply by g′(log ρ^{n−1}), g nondecreasing, and integrate by parts: (n−1)E[g′ b (1−ρ/h)] ≤ E[g(log ρ^{n−1})Δb].
3. *Position.* A linear map makes the part of degree 2 of ρ^{n−1} vanish (maximize ∫_K|x|^{−1}dx at fixed volume). With the known bound for the central sections of isotropic bodies K then lies between two balls with bounded ratio, and it is almost isotropic.
4. *First estimate, θ ≤ Cε if ε(log n)² ≤ 1.* Use step 2 for cut-off functions at the levels −1,−2,…,−Cn of log ρ^{n−1}, then for g(t) = −(1−e^t)₊. Urysohn's inequality bounds the mean of ρ^{n−1} from above.
5. *Second estimate, ε ≤ n^{−1/10}θ if θ ≥ exp(−n^{1/10}).* R² has the kernel const·(1−⟨v,w⟩²)^{−1/2}. Expand Δ² of it in powers of ⟨v,w⟩; only the fourth power needs care. It leads to quartic forms without trace on K; use a Poincaré inequality on K (logarithmic bound for isotropic convex bodies) for all moments, and an integration by parts for the mean.
6. The two estimates exclude θ ≥ exp(−n^{1/10}). Then b is uniformly close to 1, so ρ and h are 1+O(n^{−2}), and the L² form of step 2 with g(t) = e^t and the covariance of p and b give Var p ≤ (C/n²)Var p.
