# Blind reconstruction, LEVEL 2 — Z3 (periodic Swiss cheese), key lemmas given (target zygmund-exponent, N133)

Level 1 (`blind_reconstruction.md`, which you MAY read, with its `code_blind/`) found Z1, Z2, Z4, Z5, Z6 VALID and Z3 INCONCLUSIVE: proved only when
nLρ ≤ 1/(4e); for ρ = 1/(n+1) no subset of E_SC satisfies (C_τ) beyond τ = d_L/(n+1), so Z1/Z2 cannot give bounds uniform in Q; the missing step was "a
one-period estimate for shifts restricted to a lattice". At level 2 you are given the statements (no proofs) of the key lemmas of the constructor's argument.
Reconstruct each with your own proof, or show where it fails, and decide Z3.

Allowed reading: this file, `blind_statements.md`, `blind_reconstruction.md`, `code_blind/`, `NOTE.md` §§1–5, Nazarov's N93 (numbered results), published
literature (download to /tmp only). Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, `audit_hostile.md`, `AUDIT.md`, NOTE §6.

Setting (as in `blind_statements.md`): Λ ∈ 𝒵_R; E = E_SC with parameters M, L, Q, ρ, d_j = d_1 Q^{1−j}, holes H_j; μ = μ(E); n = [8R/μ]. Standing assumptions (S):
ρ ≤ 1/9; (1−ρ)^{−L} ≤ e; d_1 < μ/2; Q ≥ 16n². EXP_n = exponential polynomials Σ_{i≤n} c_i e^{iλ_i x} with at most n+1 (real) frequencies (as in N93).

## Key lemmas (statements only)

**L-B0 (shift step).** If μ(E_t) > μ/2 for a single t (E_t = ⋂_{k=0}^n (E − kt)), then every f ∈ L²_Λ has a unit a(t) ∈ ℂ^{n+1} with
‖Σ_{k=0}^n a_k(t) f(· + kt)‖² ≤ κ² := (4(n+1)/μ) ∫_E |f|².

**L-B6 (lattice admissibility, one κ for all levels).** Assume (S). For 1 ≤ j ≤ L and t ∈ d_{j+1}ℤ ∩ (0, d_j/(4n)], μ(E_t) > μ/2. Hence (L-B0) the same κ works
at every level j.

**L-B7 (recursion).** If S_0, …, S_L ≥ 0, X > 1, Y ≥ 0 and S_j ≤ X S_{j−1} + Y, then S_L ≤ X^L (S_0 + Y/(X − 1)). (Applied to S_j = ∫_{A_j}|f|² for an increasing
chain E = A_0 ⊂ … ⊂ A_L ending at a set C_L of measure ≍ |I|; Y involves only the κ of the original set.)

**L-B8 (jump lemma).** (a) If p ∈ EXP_n is defined on a set of integers containing N_0 + js for all |j| ≤ n, then |p(N_0)| ≤ n max_{0<|j|≤n} |p(N_0 + js)| and
|p(N_0)|² ≤ n Σ_{0<|j|≤n} |p(N_0 + js)|². (b) If ρ ≤ 1/(n+1), s ∈ ℕ with ρQ ≤ s ≤ (1−ρ)Q/n, and 𝓑 is a block of ρQ consecutive residues mod Q, then for
N_0 mod Q ∈ 𝓑 and 0 < |j| ≤ n: (N_0 + js) mod Q ∉ 𝓑 and |js| < Q.

**L-B10 (root reflection: from a small step to the jump step).** Let f ∈ L²(𝕋), t_0 > 0, κ ≥ 0, and a ∈ ℂ^{n+1} a unit vector with ‖Σ_k a_k f(· + kt_0)‖ ≤ κ.
For K ∈ ℕ and T = K t_0 there are d ≤ n and B ∈ ℂ^{d+1}, B_d = 1, with G := Σ_{k=0}^d B_k f(· + kT), ‖G‖ ≤ (2K)^d κ. Consequently, if |B_{k_1}| = max_k |B_k|,
then for a.e. x: |f(x)|² ≤ (d+1)(|G(x − k_1T)|² + Σ_{k≠k_1} |f(x + (k − k_1)T)|²). (Hint given by the constructor: the reflection works on the polynomial
q(w) = Σ a_k w^k through the Fourier multiplier q(e^{2πimt_0}).)

**Assembly (Theorem B9).** Under (S), ρ ≤ 1/(n+1), 4 | ρQ and M ≥ 8: ∫_{C_L}|f|² ≤ (1 + n(n+1))^L (1 + 8·64^n/μ) ∫_E |f|², hence for L ≤ n,
log C(E_SC, Λ) = O((R/μ) log(R/μ)) uniformly in Q. (The jump step T = ρQ·(lattice unit) at level j makes a two-sided progression of n points avoid every
level-j hole; solving L-B8(a) for the largest coefficient costs 1 + n(n+1) per level; L-B10 is used once, at cost 64^n.)

## Tasks
1. Prove or refute L-B0, L-B6, L-B7, L-B8, L-B10 and the assembly, step by step (in particular: how the jump step fills the holes level by level; why one κ
   suffices; how the chain A_j and C_L are defined; that the final bound is uniform in Q).
2. Decide Z3 (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE), with the exact hypotheses under which it holds.

## Output
Write `targets/zygmund-exponent/blind_reconstruction_L2.md`: a status line, a verdict table (L-B0, L-B6, L-B7, L-B8, L-B10, assembly, Z3), then complete
proofs or the exact failure. Code (if any) in `code_blindL2/` (single-threaded, < 1 MB). Numerics are evidence only.
