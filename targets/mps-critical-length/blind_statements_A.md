Curated by Paata Ivanisvili

# Blind statements A — target mps-critical-length (N138)

Self-contained statements for an independent reconstruction. Do not read any other file of this target before finishing.

Notation: e(x) = e^{2πix}; for L > 0, I_L = [-L/2, L/2]; sinc x = sin(πx)/(πx) for x ≠ 0, sinc 0 = 1; H_N = 1 + 1/2 + … + 1/N.
A finite set of real numbers λ_1 < λ_2 < … < λ_N is *1-separated* if λ_{j+1} - λ_j ≥ 1 for all 1 ≤ j < N.

**R1.** Let L > 0 and 0 ≤ α < π/2. There is a constant c > 0, depending only on L and α (in particular not on N, not on the frequencies and
not on the coefficients), such that the following holds. Let N ≥ 1, let λ_1 < … < λ_N be 1-separated real numbers, let θ ∈ R, and let
a_1, …, a_N be complex numbers such that every nonzero a_j can be written a_j = |a_j| e^{iθ_j} with |θ_j - θ| ≤ α. Then

    ∫_{-L/2}^{L/2} | Σ_{j=1}^N a_j e(λ_j t) | dt  ≥  c Σ_{j=1}^N |a_j| / j.

Special case to keep in mind: L = 1 and a_j = 1 for all j, where the right side is c H_N ≥ c log N.
(For comparison: for general complex a_j the inequality with L > 1 is a theorem of Nazarov (1995) with c depending on L, and for L = 1 and
integer λ_j it is the McGehee–Pigno–Smith inequality.)

**R2.** Let λ_1 < … < λ_N be real numbers (no separation assumed) and a_1, …, a_N ≥ 0. Then

    ∫_{-1/2}^{1/2} | Σ_{j=1}^N a_j e(λ_j t) | dt  ≥  (1/π) Σ_{j=2}^N a_j (1 - sinc(λ_j - λ_1)) / (λ_j - λ_1).

Consequently, if 1 ≤ λ_{j+1} - λ_j ≤ G for all j, then ∫_{-1/2}^{1/2} | Σ_{j=1}^N e(λ_j t) | dt ≥ (0.87/(πG)) H_{N-1}.

Task: prove or refute R1 and R2 completely, with explicit reasoning for every estimate, then compare with the written proof
(constructor_A.md, §3 and §4.1). Report the verdict VALID / INVALID / INCONCLUSIVE and the level (1) of the reconstruction.
