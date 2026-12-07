# Blind reconstruction B — statements only (target centers-mean-width, problem N121)

Setting and notation: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md`, any audit file, `code_A/`, or
`blind_statements_A.md`). A convex body K ⊂ ℝ^d (d ≥ 2) is compact convex with nonempty interior; c(K) the centroid; c(∂K) the boundary centroid;
w̄(K) = ∫_{S^{d−1}} w_K dσ the mean width; diam K the diameter. γ_d := ∫_{S^{d−1}}|u₁| dσ(u) = Γ(d/2)/(√π Γ((d+1)/2)) (the mean width of a unit
segment). D_d := max over affine ℓ ≥ 0, ℓ ≢ 0 on [0,1] of I₂/I₁ − I₁/I₀ with I_j = ∫₀¹ t^j ℓ(t)^{d−2} dt (the constant of the diameter bound
|c(K) − c(∂K)| ≤ D_d diam K, which is the subject of a preprint "MRTY", see `NOTE.md` §3 for its exact status and reference). M_d := sup_K |c(K) − c(∂K)|/w̄(K).

Tools you may use without proof (with precise references): standard convex geometry; the known results listed in `NOTE.md` §3 with their exact
status (refereed or not).

## Claims to reconstruct (prove or refute each, with your own proof)

**B1.** For every convex body K ⊂ ℝ^d: w̄(K) ≥ γ_d diam K.

**B2.** M_d ≥ D_d/γ_d for every d ≥ 2 (unconditionally), and M_d ≤ D_d/γ_d if the diameter bound |c(K) − c(∂K)| ≤ D_d diam K holds; in particular, under
that bound, M_3 = 2 − (2/3)√6 ≈ 0.3670 and the supremum is not attained.

**B3.** Unconditionally (1/6)/γ_d ≤ M_d ≤ (d/(d+1))/γ_d, so M_d ≍ √d.

**B4.** Explicit limits in ℝ³ of |c − c(∂K)|/w̄ (where w̄ → 1/2): thin cones give 1/6, thin double cones (apex position β) give |2β − 1|/6, thin
tetrahedra give 1/3. (So thin cones are not extremal for the mean-width normalization.)
