Curated by Paata Ivanisvili

# Hints (level 2) for Theorem 3: main idea and order of the steps, no proofs

Read this only after an attempt at level 1 with `blind_statements_A2.md`. It continues `blind_hints_A.md` (hints for the fifth problem), whose notation and items 1–4 are used: the position, r, G, S = ∫|∇G|²dσ, the body M with support function 1/G, the bound for b = ∫(log h_M − log ρ_M)dσ.

1. *Chain.* Write the hypothesis as dS_K = const·G^{n+1}dσ. Combine Minkowski's inequality for V₁(K,M) with Hölder's inequality for h_K, but keep all the deficits: Santaló deficit of K + two non-negative terms ≤ Santaló deficit of M ≤ nb.
2. *From the deficits to closeness in volume.* Blaschke–Santaló for M shows that G^n is close to a constant in L¹. The Hölder deficit then says that K° is close to a ball in volume. Apply the Blaschke–Santaló inequality to the intersection of K° with a ball to get the same for K.
3. *Self-improvement* as for the fifth problem: the L¹ distance is smaller than any fixed power of 1/n; all central sections are almost equal; hence the density of S_K is almost constant in the sup norm.
4. *Upper bound for h_K.* Compare the trace and the determinant of the Hessian of h_K; a function of the form h_K(x) − const·|x| is subharmonic. Use mean values over large balls and the symmetry of K.
5. *End.* Now every error can be bounded by a multiple of n²S, without additive terms. Only one-sided bounds for h_K are needed. The result is S ≤ (C/n)S.
