Curated by Paata Ivanisvili

# Hints (level 2) for Theorems 1 and 2: main idea and order of the lemmas, no proofs

Read this only after an attempt at level 1 with `blind_statements_A.md`. Notation: σ the uniform probability on S, ρ the radial function of K, r = ρ^{n−1}/∫ρ^{n−1}dσ, R the mean over great subspheres, G = Rr (a multiple of A_K).

1. *Position.* Use a linear image of K for which r has no harmonic part of degree 2. It exists (maximize a negative moment of |TX| over SL(n), X uniform in K), and it is equivalent to the isotropic position up to absolute constants.
2. *One quantity.* S = ∫|∇G|²dσ. Write it as a double integral of r(w)r(w′) against an explicit kernel in t = ⟨w,w′⟩. Look at the signs of its Taylor coefficients in t. This controls all high degrees by moments of ⟨w,w′⟩, for every K, although r may vary exponentially.
3. *Degree 4* needs more than moments: use the Poincaré inequality on K for the mean of a harmonic quartic form. Result: S ≤ C(log n)²/n² for every K.
4. *Energy.* Let M be the body with support function 1/G, ψ and φ the logarithms of its support and radial functions. Find a pointwise inequality between ψ−φ and ⟨∇ψ,∇φ⟩ (use a boundary point of M and one of M°), integrate it, and integrate by parts. Together with Jensen's inequality this gives Theorem 2.
5. *Solutions.* For a solution K is a multiple of M. The equality-free form of Blaschke–Santaló shows that r is close to 1 in L¹. Improve the bound for the low degrees of r (reverse Hölder for polynomials), then S, then the L¹ distance: a self-improving inequality.
6. *End.* L¹ closeness of order n^{−20} gives uniform closeness of all central sections, hence of h_K. Then compare S with a multiple of ∫(r−1)²dσ in both directions.
