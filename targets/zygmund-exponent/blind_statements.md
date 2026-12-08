# Blind reconstruction — statements only (target zygmund-exponent, problem N133)

Allowed reading: `NOTE.md` §§1–5 (source, precise statement, known results, case split, false routes — NOT §6, the claim ledger); Nazarov's paper N93
(*Local estimates of exponential polynomials and their applications to inequalities of the uncertainty principle type*, St. Petersburg Math. J. 5 (1994);
source under `data/pdf/arch_paper.tex` or `data/src/P005/` if present) — you may cite its NUMBERED results; the published literature (download to /tmp only).
Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, NOTE §6, every audit file, `AUDIT.md`.

Notation (NOTE §2). 𝕋 = ℝ/ℤ, μ normalized Lebesgue measure; for Λ ⊂ ℤ, L²_Λ = {f ∈ L²(𝕋): spec f ⊂ Λ}; C(E, Λ) = sup{‖f‖²_2 / ∫_E|f|² : 0 ≠ f ∈ L²_Λ};
N_Λ(r) = #{(λ, λ′) ∈ Λ²: λ − λ′ = r}, R(Λ) = sup_{r≠0} N_Λ(r); 𝒵_R = {Λ: R(Λ) ≤ R}. β* = inf{β: ∀R ∃B: C(E, Λ) ≤ exp(B μ(E)^{−β}) ∀Λ ∈ 𝒵_R ∀E}; known
1 ≤ β* ≤ 2 (Nazarov). For E with μ = μ(E) ≤ 4R/(4R+1) put n = [8R/μ], E_t = ⋂_{k=0}^n (E − kt), and (C_τ): μ(E_t) ≥ μ/2 for all t ∈ (0, τ).

Periodic Swiss cheese: integers M ≥ 1, L ≥ 1, Q, ρ ∈ (0, 1/9] with ρQ ∈ ℕ and (1−ρ)Q/2 ∈ ℕ; 1/d_1 ∈ ℕ, M d_1 ≤ 1, d_{j+1} = d_j/Q, I = [0, M d_1);
H_j = {x ∈ I: x mod d_j ∈ [(1−ρ)d_j/2, (1+ρ)d_j/2)}; E_SC = I ∖ ⋃_{j≤L} H_j (so μ(E_SC) = M d_1 (1 − ρ)^L).

## Claims to reconstruct (prove or refute each, with your own proof)

**Z1 (one-step bound).** There is an absolute constant A″ such that for Λ ∈ 𝒵_R, E with 0 < μ ≤ 4R/(4R+1), n = [8R/μ], and τ ∈ (0, 1] satisfying (C_τ):
‖f‖²_2 ≤ (A″ n²/(τμ))^{2n} (1 + 4(n+1)/μ) ∫_E |f|² for every f ∈ L²_Λ. (Nazarov's own proof of his Theorem 3.6 has a "shift step" and a periodic
"Corollary 3.5"; the claim needs the periodic estimate in the regime where the whole period is a single "white interval". State precisely which numbered
results of N93 you use, and give your own proof of anything that N93 states only inside a proof.)

**Z2 (consequences).** (a) Arcs: log C(E, Λ) ≲ (R/μ) log(R/μ) when E is an arc; with the known lower bound, the exponent on arcs is exactly 1.
(b) Unions of at most K arcs: log C(E, Λ) ≤ (32R/μ) log(A_1 R³ K / μ⁵) + log(A_1 R/μ²) with A_1 absolute. (c) Spectra of bounded span: if Λ ∈ 𝒵_R and
Λ ⊂ [a, a+N], then for EVERY measurable E, log C(E, Λ) ≤ (32R/μ) log(A_1 R³ N/μ⁵) + log(A_1 R/μ²).

**Z3 (Swiss cheese).** Assume Λ ∈ 𝒵_R, μ = μ(E_SC), n = [8R/μ], ρ ≤ 1/(n+1), 4 | ρQ, M ≥ 8, (1−ρ)^{−L} ≤ e, d_1 < μ/2, Q ≥ 16n², and L ≤ n. Then
log C(E_SC, Λ) = O((R/μ) log(R/μ)), uniformly in Q and in Λ ∈ 𝒵_R (so the exponent on this family is 1).

**Z4 (lower bound on arcs for Sidon spectra).** For every prime p ≥ 3 the Erdős–Turán Sidon set S_p = {2pk + (k² mod p): 0 ≤ k < p} and the arc J_p of
length 2/(3πe²p) centred at 0 satisfy C(J_p, S_p) ≥ (3π/2) e^{2p}; hence β* ≥ 1 already for R = 1 and arcs.

**Z5 (the dimension route fails).** For a prime p ≥ 3 and an arc J of length μ = 1/(12πep), the compression T_J on L²_{S_p} has at least ⌈p/2⌉ ≥ 1/(24πeμ)
eigenvalues ≤ μ/4 (so a bad subspace of dimension ≍ 1/μ is unavoidable for some Zygmund spectra — unlike the Rademacher setting).

**Z6 (implications).** (a) A doubling inequality D_R(μ) ≤ exp{A (R/μ) log(AR/μ)} D_R((1+c)μ) for all small μ implies β* = 1. (b) A gain μ(E_1 ∖ E) ≥ cμ(μ/R)^α
per step at cost exp{A (R/μ) log(AR/μ)} implies β* ≤ 1 + α. (Here D_R(m) = sup{C(E, Λ): Λ ∈ 𝒵_R, μ(E) ≥ m}.)

## Output
Write `targets/zygmund-exponent/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim, with the
key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
