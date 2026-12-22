Curated by Paata Ivanisvili

# Statement for a blind reconstruction: norms of exponential sums over dilated superlevel sets (N223)

Allowed files: this one, the rules, and the published literature. Forbidden: every other file of this folder (in particular every file whose name starts with `lead`, `constructor`, `audit`, `AUDIT`, `blind_reconstruction`), the sheet N223, `paper/lattice-lebesgue`, `catalog/recheck/*`, PROGRESS.md.

## Definitions

For a finite set S ⊂ ℤ^n let ‖S‖ = ∫_{𝕋^n} |Σ_{k∈S} e^{2πi k·t}| dt, where 𝕋^n = ℝ^n/ℤ^n has total mass 1. For a bounded set W ⊂ ℝ^n and N > 0 let L_N(W) = ‖ℤ^n ∩ NW‖ (the Lebesgue constant of the partial sums over NW).

Background: it is conjectured (Nazarov) that L_N(W) ≥ c(W) (log N)^n for every bounded open non-empty set W and all large N.

You may use the theorem of McGehee, Pigno and Smith in the following form: there is an absolute constant c_1 > 0 such that for all integers k_1 < k_2 < … < k_m and complex a_1, …, a_m: ∫_0^1 |Σ_j a_j e^{2πi k_j t}| dt ≥ c_1 Σ_j |a_j|/(j+1).

## Claim

**Theorem L.** Let n ≥ 1, let F: ℝ^n → [0,∞) be Hölder continuous with exponent a ∈ (0,1], with compact support, F ≢ 0, and let W_u = {x : F(x) > u}. For almost every u ∈ (0, max F) there is N_0 = N_0(F,u) such that L_N(W_u) ≥ c(n,a) (log N)^n for all real N ≥ N_0. The constant c(n,a) > 0 depends only on n and a.

**Corollary.** Every bounded open non-empty set W ⊂ ℝ^n is an increasing union of open sets W_j for which L_N(W_j) ≥ c(n)(log N)^n for all large N; and for every bounded non-empty set W and almost every t > 0 the neighbourhood {x : dist(x,W) < t} has this property.

## Task

Prove or refute both statements. Look for counterexamples first (fractal superlevel sets, thin sections, sections with few lattice points, N in a whole dyadic range for a fixed level u). Say whether the statement or a stronger one is in the literature (search only after your proofs are on file).
