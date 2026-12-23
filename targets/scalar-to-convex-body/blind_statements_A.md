Curated by Paata Ivanisvili

# Statements for the blind reconstruction (level 1): hypotheses and conclusions only

Allowed reading: this file, `targets/ROLES.md` (role "Blind reconstructor"), and published literature (keep downloads in /tmp), except the preprint of Laukkarinen and Lorist on convex body domination.
Forbidden: every other file of this folder, the folders `targets/convex-body-domination`, `targets/sparse-matrix-weights`, `paper/convex-body-domination`, the sheet `problems/N032*`, git history, and keyword searches of the repository.

## Setting
𝔽 = ℝ or ℂ. D_1, …, D_J are finitely many dyadic lattices of cubes in ℝ^N such that every cube Q ⊂ ℝ^N is contained in a cube Q̃ ∈ ∪D_j with ℓ(Q̃) ≤ 6ℓ(Q) (for instance J = 3^N). A family S ⊂ D_j is η-sparse if there are disjoint sets E_Q ⊂ Q, Q ∈ S, with |E_Q| ≥ η|Q|.
A_S f = Σ_{Q∈S} ⟨|f|⟩_Q 1_Q. For f ∈ L^1_loc(ℝ^N; 𝔽^d) and a cube Q the convex body average is ⟨⟨f⟩⟩_Q = {⟨φf⟩_Q : φ: Q → 𝔽 measurable, |φ| ≤ 1}, a compact convex symmetric subset of 𝔽^d, and L_S f(x) = Σ_{Q∈S} ⟨⟨f⟩⟩_Q 1_Q(x) (Minkowski sum).

T is a linear operator from L^∞_c(ℝ^N; 𝔽) (bounded functions with compact support) to measurable functions.

**Hypothesis (scalar pointwise sparse domination).** There are C and η > 0 such that for every g ∈ L^∞_c(ℝ^N; 𝔽) there are η-sparse families S_j = S_j(g) ⊂ D_j, j = 1, …, J, with |Tg| ≤ C Σ_j A_{S_j}|g| almost everywhere. (Nothing else is assumed about T: no kernel, no locality, no size or smoothness condition.)

## Claims
**Theorem 1.** Under this hypothesis, for every d ≥ 1 there are C′ and η′ > 0, depending only on C, η, N, J, d, such that for every f ∈ L^∞_c(ℝ^N; 𝔽^d) there are η′-sparse families S′_j ⊂ D_j with

    (T ⊗ I_d) f(x) ∈ C′ Σ_{j=1}^J L_{S′_j} f(x)   for almost every x.

So scalar pointwise sparse domination of a linear operator implies pointwise convex body domination of its vector extension.

**Proposition 2 (the key step).** Under the same hypothesis the localized grand maximal truncated operator

    M_{T,P} g(x) = sup_{W ∋ x, W ⊂ P dyadic} ess sup_{y∈W} |T(g 1_{3P∖3W})(y)|,   x ∈ P,

satisfies |{x ∈ P : M_{T,P} g(x) > λ}| ≤ (C″/λ) ∫_{3P}|g| for all g ∈ L^∞_c, all cubes P and λ > 0, with C″ = C″(C, η, N, J).

## What to deliver
Complete proofs or refutations of Theorem 1 and Proposition 2, and a statement on the literature. No optimal dependence on d is claimed.
