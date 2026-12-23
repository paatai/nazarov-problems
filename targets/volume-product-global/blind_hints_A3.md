Curated by Paata Ivanisvili

# Hints (level 2) for Theorem 4: main idea and order of the steps, no proofs

Read this only after an attempt at level 1 with `blind_statements_A3.md`. It continues `blind_hints_A.md` (items 1–4: position, r, G, S = ∫|∇G|²dσ, the body M with support function 1/G, b = ∫(log h_M − log ρ_M)dσ). M′ is the dilate of M with |M′| = |K|.

1. *Three ranges* for δ = δ(K,M): δ ≥ c/log n (nothing to do), n^{−Q} ≤ δ ≤ c/log n, δ ≤ n^{−Q}.
2. *Transport.* Prove Minkowski's inequality with the Brenier map T from K to a smooth body close to M′, and keep the remainder: split DT−Id into a part that is small in L² (order δ^{1/2}) and a part that is small in L¹ (order δ). With Klartag's theorem: E|T−x| is at most C(δ log n)^{1/2}. By duality (a Neumann problem in K): for even test functions g the difference of the means of g over K and M′ is at most C(δ log n)^{1/2}‖∇g‖_{L²(K)} plus an error that is linear in δ, with a constant that is polynomial in n.
3. *Middle range.* M′ is always close to a ball in volume. Show by induction, with Lipschitz test functions, that all derivatives of a harmonic polynomial of bounded degree have the usual size on K. So the harmonics of r of bounded degree are at most n^ε δ^{1/2} plus those of M. Insert this in the estimates for S and b.
4. *Small range.* Now no additive errors are allowed. All central sections of K are almost equal, so M is uniformly close to a ball. Compare r with the same function of M′. For the difference use the duality of item 2 for all degrees up to a power of n (or a small negative power of S), and trivial bounds for the higher degrees, where the multipliers of the Radon transform are tiny. Result: S ≤ Cn^{−3}(log n)δ.
5. *Corollary (b).* Keep the deficit δ(K,M) in the chain of inequalities for the eighth problem.
