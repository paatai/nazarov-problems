Curated by Paata Ivanisvili

# N032: scalar pointwise sparse domination implies pointwise convex body domination (coordinator's sketch, unverified)

Status of the literature: Laukkarinen–Lorist, version 2 (10 December 2026, unrefereed, AI assistance disclosed) claims this with the sharp dependence on d. The purpose here is an independent short proof of the qualitative statement, so that the status of N032 no longer rests on an unrefereed claim. Credit for the
theorem goes to Laukkarinen and Lorist if their proof is correct.

## Step 1. The scalar bound for all functions controls the grand maximal truncation (Proposition 2)
Fix P, g = g1_{3P}. Let 𝒲 be the maximal dyadic W ⊂ P with ess sup_W |T(g1_{(3W)^c})| > λ. By Vitali choose finitely many W_1, …, W_m ∈ 𝒲 with disjoint triples and Σ|W_k| ≥ c(N)|∪𝒲| (up to an arbitrarily small loss).
For G ⊂ {1,…,m} put g_G = g 1_{(∪_{k∈G}3W_k)^c}. For fixed k the average of g_G over all G ∋ k is ½ g1_{(3W_k)^c} + ½ g1_{(∪_i 3W_i)^c}. By linearity T(g1_{(3W_k)^c}) = 2 avg_{G∋k} T g_G − T g_{{1..m}}.
Apply the scalar sparse bound to each g_G. For y ∈ W_k and k ∈ G every cube R ∋ y with ⟨|g_G|⟩_R ≠ 0 satisfies R ⊄ 3W_k, so ℓ(R) ≥ ℓ(W_k) and W_k ⊂ 3R ⊂ R̃. So the bound is constant on W_k:
ess sup_{W_k}|T(g1_{(3W_k)^c})| ≤ C Σ_{Q ⊃ W_k} p_Q ⟨|g|⟩_Q, where p_Q is the average over G of the number of cubes R in the sparse families of g_G with R̃ = Q (conditioning on k ∈ G costs a factor 2). (p_Q) is a Carleson sequence, with a constant that does not depend on m, g, λ.
The positive dyadic operator Σ_Q p_Q⟨|g|⟩_Q 1_Q is of weak type (1,1), and it exceeds λ/C on ∪W_k. Hence Σ|W_k| ≤ C‖g‖_1/λ.

## Step 2. Stopping time with convex bodies
For a cube P let h_P(θ) = sup{|θ·v| : v ∈ ⟨⟨f⟩⟩_{3P}} (a seminorm in θ), θ_1,…,θ_d an Auerbach basis for it (on the quotient by its kernel). Stop at the maximal dyadic W ⊂ P with ⟨⟨f⟩⟩_{3W} ⊄ K⟨⟨f⟩⟩_{3P} or M_{T,P}(θ_i·f) > K h_P(θ_i) on W for some i. Their total measure is ≤ ½|P| if K = K(d) is large.
For a stopping cube W with dyadic parent Ŵ (not stopping): |θ_i·T(f1_{3P∖3W})| ≤ C K h_P(θ_i) on W, so T(f1_{3P∖3W}) ∈ C(d)⟨⟨f⟩⟩_{3P} on W. (Use the parent: T(f1_{3P∖3Ŵ}) is controlled on Ŵ; the piece f1_{3Ŵ∖3W} must be controlled as well: put it into the definition of the stopping cubes or estimate it on a large part of W; check.)
Off the stopping cubes: |θ_i·T(f1_{3P})(x)| ≤ C K h_P(θ_i) for a.e. x, by the bound at small W ∋ x, the weak type of T on f1_{3W}, and approximate continuity of Tf.
Iterate; the stopping cubes form a sparse family 𝒮 and T f(x) ∈ C Σ_{P∈𝒮} ⟨⟨f⟩⟩_{3P}1_P(x) ⊂ C′ Σ ⟨⟨f⟩⟩_{P̃}1_{P̃}(x).
Start with a cube containing supp f and treat the outside by the chain of its dilates (for x far away the cubes R ∋ x that meet supp f contain it, and the dilates 3^kP_0 form a sparse chain).

## Remarks
- Only linearity of T and the scalar bound for all g ∈ L^∞_c are used.
- The dependence on d obtained in this way is polynomial and not optimal; no claim about it.
