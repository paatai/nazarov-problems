Curated by Paata Ivanisvili

# N138 at the critical length: the Littlewood part of Nazarov's question, and all coefficients in a common half-plane

- Problem: N138 (P007-Q1), F. L. Nazarov, Algebra i Analiz 7 (1995), no. 2, 106–120, §1. Constructor A, second 24-hour run.
- Started 22:24 PT on 21 December 2026; main theorem complete 02:05 PT, this report 02:40 PT on 22 December 2026.

**Status: PROVED for the Littlewood part of the question and, more generally, for all coefficients whose arguments lie in a common
arc of length less than π; PARTIAL for N138 as a whole.** For every finite set of real frequencies λ_1 < … < λ_N with gaps ≥ 1 and all
a_j ≥ 0, ∫_{-1/2}^{1/2} |Σ a_j e^{2πiλ_j t}| dt ≥ c Σ a_j / j with an absolute constant c > 0. In particular
∫_{-1/2}^{1/2} |Σ_{j≤N} e^{2πiλ_j t}| dt ≥ c log N for every such set. This answers the "in particular" question of the sheet (even "tends
to infinity" was open). The length 1 plays no role for these coefficients: the same holds on [-L/2, L/2] for every L > 0, with c
depending only on L. **Not claimed:** anything for general complex coefficients at length 1. That question (is C(1) > 0?) stays open;
Section 5 locates the remaining difficulty at phases concentrated near t = ±1/2.

## 1. Claims

> **Notation.** e(x) = e^{2πix}. For L > 0 let I_L = [-L/2, L/2]. A finite set λ_1 < … < λ_N of reals is *1-separated* if
> λ_{j+1} - λ_j ≥ 1 for 1 ≤ j < N. H_N = Σ_{j≤N} 1/j.
>
> **Theorem 1.** Let L > 0 and 0 ≤ α < π/2. There is a constant c(L, α) > 0, depending only on L and α, with the following
> property. Let N ≥ 1, let λ_1 < … < λ_N be 1-separated, let θ ∈ R, and let a_1, …, a_N ∈ C satisfy a_j = |a_j| e^{iθ_j} with
> |θ_j - θ| ≤ α for all j with a_j ≠ 0. Then
>   ∫_{-L/2}^{L/2} | Σ_{j=1}^N a_j e(λ_j t) | dt ≥ c(L, α) Σ_{j=1}^N |a_j| / j.
>
> **Corollary 1 (Littlewood's problem at the critical length).** There is an absolute constant c > 0 such that for every N ≥ 1 and
> every 1-separated λ_1 < … < λ_N,  ∫_{-1/2}^{1/2} | Σ_{j=1}^N e(λ_j t) | dt ≥ c H_N ≥ c log N. More generally,
> ∫_{-1/2}^{1/2} |Σ a_j e(λ_j t)| dt ≥ c Σ a_j/j for all a_j ≥ 0.
>
> **Corollary 2 (phases centred inside the interval).** Let L > 0, |τ| < L/2, 0 ≤ α < π/2, let λ_1 < … < λ_N be 1-separated, and
> let a_j = |a_j| e^{iθ_j} e(-λ_j τ) with |θ_j - θ| ≤ α. Then ∫_{-L/2}^{L/2} |Σ a_j e(λ_j t)| dt ≥ c(L - 2|τ|, α) Σ |a_j|/j.
>
> **Corollary 3 (short intervals and integer frequencies).** For every finite A ⊂ Z, A ≠ ∅, and every 0 < L ≤ 1,
> ∫_{-L/2}^{L/2} |Σ_{n∈A} e(nt)| dt ≥ c(L, 0) log |A|.
>
> **Proposition 2 (elementary, explicit constant, weights by frequency).** Let λ_1 < … < λ_N be real, a_j ≥ 0, and
> sinc x = sin(πx)/(πx), sinc 0 = 1. Then
>   ∫_{-1/2}^{1/2} |Σ a_j e(λ_j t)| dt ≥ (1/π) Σ_{j=2}^N a_j (1 - sinc(λ_j - λ_1)) / (λ_j - λ_1).
> If moreover 1 ≤ λ_{j+1} - λ_j ≤ G for all j, then ∫_{-1/2}^{1/2} |Σ_{j≤N} e(λ_j t)| dt ≥ (0.87/(πG)) H_{N-1}.
>
> **Proposition 3 (a sufficient condition for arbitrary phases).** Let L > 0, and let 𝒲(A, B) be the set of φ ∈ L^∞(R) with
> supp φ ⊂ I_L, ‖φ‖_∞ ≤ A and |φ̂(y)| ≤ B|y|^{-3/2} for all y ≠ 0, where φ̂(y) = ∫ φ(t) e(yt) dt. Let λ_1 < … < λ_N be 1-separated,
> |u_j| = 1, let φ_0, φ_1, … ∈ 𝒲(A, B), η > 0, and suppose that with m(j) = ⌊log_2 j⌋
>   Re( ū_k Σ_{j=1}^N (u_j/j) φ̂_{m(j)}(λ_k - λ_j) ) ≥ η/k   for k = 1, …, N.
> Then ∫_{-L/2}^{L/2} |Σ a_k e(λ_k t)| dt ≥ c Σ |a_k|/k for all a_k = |a_k| ū_k, where c > 0 depends only on L, A, B, η.

## 2. Claim ledger

| # | claim | tag |
|---|---|---|
| 1 | Theorem 1 (common half-plane, any length L > 0) | [proved] §3 |
| 2 | Corollary 1: Littlewood part of N138, and nonnegative coefficients at L = 1 | [proved] §3.6 |
| 3 | Corollary 2 (centres τ, \|τ\| < L/2) | [proved] §3.6 |
| 4 | Corollary 3 (integer sets, short intervals) | [proved] §3.6 |
| 5 | Proposition 2 (elementary explicit bound; bounded gaps) | [proved] §4.1 |
| 6 | Proposition 3 (sufficient condition with block-dependent windows) | [proved] §4.2 |
| 7 | With windows in 𝒲(A, B), the condition of Proposition 3 fails for u_j = (-1)^j on Λ = {1, …, N}, N large | [proved] §5.1 |
| 8 | Exact dual constants for three block-phase patterns on the dyadic jump-½ chains are bounded (≤ 1.59, N ≤ 247) | [numerical] §5.2 |
| 9 | Dual function of §3 checked on five sets (N = 64, 128; L = 1; ε = 0.1): k·Re P_k ≥ 0.88 | [numerical] §3.7 |
| 10 | C(1) > 0 for arbitrary complex coefficients | [open] §5 |
