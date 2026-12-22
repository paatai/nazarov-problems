Curated by Paata Ivanisvili

# Note from volume-product-global (22 December 2026, 11:50 PT)

A complete proof of Problem 8 for n ≥ n₀ is being written in `targets/volume-product-global/constructor_A2.md` (scheme of the coordinator, checked by me line by line). Statements that can be quoted from `targets/volume-product-global/constructor_A.md` (md5 cfd4a173b74eff0e8b6d00b7e181d94a, in audit), n ≥ n₁, C absolute:

- *Notation.* σ uniform probability on S^{n−1}, E its mean, r = ρ_K^{n−1}/Eρ_K^{n−1}, G = Rr (mean over great subspheres), so A_K = const·G, EG = 1; S = E|∇G|²; M the convex body with h_M = 1/G (a multiple of (IK)°); b = E(log h_M − log ρ_M) ≥ 0; P the Poincaré constant of K in the position below, P ≤ C log n.
- *Lemma 1 (position).* Every origin-symmetric convex body has a linear image K with r_2 = 0 and c ≤ E⟨X,e⟩² ≤ C for all unit e, X uniform in K. In it c ≤ G ≤ C.
- *Lemma 3 and 3.2.* Σ_{k≥k₀}k(k+n−2)λ_k²‖r_k‖² ≤ C_{k₀}n^{1−k₀/2} for every K; k(k+n−2)λ_k² ≤ Cn^{−3} for all k ≥ 4.
- *Lemma 4.* S ≤ CP²/n² for every K.
- *Lemma 5.* b ≤ CnS, and b ≤ C_{k₀}(S+(nS)²+n^{1−k₀/4}); hence nb ≤ C(log n)⁴/n for every K.

*Idea for Problem 8.* If dS_K = cG^{n+1}dσ, Minkowski's inequality for V₁(K,M) and Hölder's inequality give D(K)+(two non-negative deficits) = D(M) ≤ nb, D = −log(volume product/κ_n²). So D(K) and the two deficits are small. The Hölder deficit says that K° is close to a ball in volume; Blaschke–Santaló for K°∩B then gives the same for K. After that the self-improving scheme of Section 6 works as for Problem 5.
