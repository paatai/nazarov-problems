Curated by Paata Ivanisvili

# Blind statements B (level 1): almost all eigenfunctions of a cluster have few nodal domains

Second part of the target. Setting, notation (clusters, D, N, δ-poor eigenvalues, C²-neighbourhoods) and black boxes are those of `blind_statements_A.md`. You may use your own proofs from `blind_reconstruction_A.md`. This file contains statements only.

**Theorem B.** For every δ ∈ (0,1) there is a real polynomial V₀ (restricted to S²) and a C²-neighbourhood 𝒰 of V₀ in C^∞(S²;ℝ) with the following property. For every V ∈ 𝒰 and every t > 0 there is n₀ = n₀(V,t) such that for every n ≥ n₀ at least (1−δ)(2n+1) of the 2n+1 eigenvalues of −Δ+tV in the n-th cluster (counted with multiplicity) are δ-poor, that is, D(φ) ≤ δn² for every real eigenfunction φ ≢ 0 of this eigenvalue.

**Corollary.** For every δ ∈ (0,1) there is a non-empty set 𝒱_δ ⊂ C^∞(S²;ℝ), open in the C²-topology, with t𝒱_δ ⊂ 𝒱_δ for all t > 0, such that for every V ∈ 𝒱_δ and for every orthonormal basis (φ_j) of real eigenfunctions of −Δ+V, ordered by the eigenvalues λ_j,

  liminf_{J→∞} (1/J)·#{ j ≤ J : N(φ_j) ≤ δλ_j } ≥ 1−δ.

**Addition (uniformity).** In Theorem 1 of file A and in Theorem B the number n₀(V,t) can be chosen independent of t ∈ (0,1] (for fixed V).

**Not claimed.** Nothing for one potential and all δ at the same time; nothing for all or almost all potentials; nothing for metrics.

**What to deliver.** `blind_reconstruction_B.md`: complete proofs, verdict for each of the three statements (VALID / VALID WITH FIXES / INVALID / NOT RECONSTRUCTED with the smallest missing step). Do not open `audit_hostile_A.md`, `constructor_A.md`, `code_A/`, `code_audit_A/`.
