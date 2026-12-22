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

## 3. Proof of Theorem 1

The construction is Nazarov's (§1 of his paper; quantitative version in Jaming–Saba, arXiv:2311.17714, §4.2), with one change. Nazarov
multiplies the McGehee–Pigno–Smith function by a window φ whose transform must satisfy a weighted *diagonal dominance* condition;
this is the only place where he needs an interval longer than 1. For coefficients in a common half-plane we use targets equal to 1
and a window of positive type, φ = ψ*ψ. Then φ̂ = ψ̂² ≥ 0, so the off-diagonal terms of the main part have a favourable sign and
no dominance is needed. The rest of the argument uses only 1-separation and the smoothness of φ, for any length L.

Constants: κ := 2 + √2 = 1/(1 - 2^{-1/2}). Throughout L > 0 and 0 ≤ α < π/2 are fixed; A_L, B_L, D_L depend only on L.

### 3.1 The window
Fix an even function ψ ∈ C_c^∞(R), ψ ≥ 0, supp ψ ⊂ [-1/4, 1/4], ∫ψ = 1. Let ψ̂(x) = ∫ψ(t)e(xt)dt = ∫ψ(t)cos(2πxt)dt, which is real,
and K := sup_{x∈R} |x|^{3/4}|ψ̂(x)| < ∞ (ψ̂ is bounded and decays faster than any power). Put ψ_L(t) = L^{-1}ψ(t/L) and
φ := φ_L := ψ_L * ψ_L. Then φ ∈ C_c^∞(R), φ ≥ 0, supp φ ⊂ [-L/2, L/2] = I_L, ∫φ = 1, A_L := ‖φ‖_∞ < ∞, and
  φ̂(y) := ∫ φ(t)e(yt)dt = ψ̂(Ly)²  satisfies  φ̂(y) ≥ 0 for all y ∈ R,  φ̂(0) = 1,  φ̂(y) ≤ B_L|y|^{-3/2} (y ≠ 0),  B_L := K²L^{-3/2}. (3.1)

### 3.2 The blocks
Let N, (λ_j), (a_j), θ be as in Theorem 1 and f = Σ a_j e(λ_j·). For m ≥ 0 let J_m = {1 ≤ j ≤ N : 2^m ≤ j < 2^{m+1}}, and let m_1 be
the largest m with J_m ≠ ∅. Put f_m(t) = Σ_{j∈J_m} e(-λ_j t)/j, 0 ≤ m ≤ m_1.

(a) |f_m(t)| ≤ |J_m| 2^{-m} ≤ 1 for all real t.

(b) ‖f_m‖²_{L²(I_L)} ≤ (L+1) Σ_{j∈J_m} j^{-2} ≤ (L+1)2^{-m}. This is the large sieve inequality in the form of Montgomery and Vaughan
(also Selberg): if |μ_r - μ_s| ≥ δ for r ≠ s, then ∫_a^{a+X} |Σ_r c_r e(μ_r t)|² dt ≤ (X + δ^{-1}) Σ_r |c_r|². The frequencies -λ_j,
j ∈ J_m, are 1-separated, and Σ_{j∈J_m} j^{-2} ≤ 2^m 4^{-m}.

### 3.3 Analytic completion on the circle of length L
Identify I_L with the circle R/LZ; e_s(t) := e(st/L), s ∈ Z, is an orthogonal basis of L²(I_L), ‖e_s‖² = L. Let |f_m| = Σ_{s∈Z} β_{m,s} e_s
in L²(I_L) (β_{m,-s} = \bar β_{m,s}, β_{m,0} ∈ R) and h_m := β_{m,0} + 2 Σ_{s≥1} β_{m,s} e_s. Then Re h_m = |f_m| a.e. and
  ‖h_m‖² = L(β_{m,0}² + 4Σ_{s≥1}|β_{m,s}|²) ≤ 2L(β_{m,0}² + 2Σ_{s≥1}|β_{m,s}|²) = 2‖f_m‖².                                      (3.2)
In the variable z = e(t/L), h_m is the boundary function of h_m(z) = β_{m,0} + 2Σ_{s≥1}β_{m,s}z^s ∈ H²(D), and
Re h_m(z) = Σ_s β_{m,s} r^{|s|} e(sθ) (z = re(θ)) is the Poisson integral of |f_m| ≥ 0; hence Re h_m ≥ 0 in D.

Let H_m := Σ_{m<l≤m_1} h_l (H_{m_1} = 0), S_m(t) := Σ_{m<l≤m_1} |f_l(t)| and, for 0 < ε ≤ 1 to be chosen, G_m := exp(-εH_m). As a function of z,
G_m is analytic in D with |G_m(z)| = exp(-εRe H_m(z)) ≤ 1, so G_m ∈ H^∞(D). Its boundary function (radial limits, a.e.) is
G_m(t) = exp(-εH_m(t)), with |G_m(t)| = e^{-εS_m(t)}, and its Fourier series on the circle has no negative frequencies:
  G_m = Σ_{s≥0} g_{m,s} e_s in L²(I_L),  g_{m,s} = L^{-1}∫_{I_L} G_m(t) e(-st/L)dt  (g_{m,s} = 0 for s < 0 by Cauchy's theorem).      (3.3)
Since |e^{-w} - 1| = |w∫_0^1 e^{-uw}du| ≤ |w| for Re w ≥ 0, and by (3.2) and (b),
  ‖G_m - 1‖_{L²(I_L)} ≤ ε‖H_m‖ ≤ ε√2 Σ_{l>m} ‖f_l‖ ≤ ε√2(L+1)^{1/2} Σ_{l>m} 2^{-l/2} = εκ(L+1)^{1/2} 2^{-m/2}.                    (3.4)
(The last equality is √2 · 2^{-(m+1)/2}/(1 - 2^{-1/2}) = 2^{-m/2}κ.) Writing G_m - 1 = Σ_{s≥0} g'_{m,s}e_s, (3.4) gives
Σ_{s≥0}|g'_{m,s}|² = L^{-1}‖G_m - 1‖² ≤ L^{-1}ε²κ²(L+1)2^{-m}.

### 3.4 The dual function and its sup norm
Let F := Σ_{m=0}^{m_1} f_m G_m on I_L. For 0 ≤ x ≤ 1, concavity of 1 - e^{-εx} gives x ≤ (1 - e^{-εx})/(1 - e^{-ε}). With x = |f_m(t)| ≤ 1 and
S_{m-1} = S_m + |f_m| (where S_{-1} := S_0 + |f_0|), a.e. on I_L,
  |F| ≤ Σ_m |f_m| e^{-εS_m} ≤ (1 - e^{-ε})^{-1} Σ_m (e^{-εS_m} - e^{-εS_{m-1}}) ≤ (1 - e^{-ε})^{-1} ≤ 2/ε,                        (3.5)
because the sum telescopes and 1 - e^{-ε} ≥ ε(1 - e^{-1}) ≥ ε/2 for 0 < ε ≤ 1.

### 3.5 The pairings
For 1 ≤ k ≤ N let P_k := ∫_{I_L} e(λ_k t)F(t)φ(t)dt = M_k + E_k, where M_k := Σ_m ∫ e(λ_k t)f_m φ dt and
E_k := Σ_m ∫ e(λ_k t)f_m(G_m - 1)φ dt.

**Main part.** Since supp φ ⊂ I_L, ∫_{I_L} e(λ_k t)e(-λ_j t)φ(t)dt = φ̂(λ_k - λ_j), and by (3.1)
  M_k = Σ_{j=1}^N j^{-1} φ̂(λ_k - λ_j) is real and ≥ k^{-1}φ̂(0) = 1/k,                                                      (3.6)
because every term is ≥ 0. (This is the only place where the sign of φ̂ and the targets 1/j are used.)

**Error part.** Let 2^{m(k)} ≤ k < 2^{m(k)+1}.

*Blocks m ≥ m(k) - 1.* By Cauchy–Schwarz on I_L, (b) and (3.4), each term is at most A_L‖f_m‖‖G_m - 1‖ ≤ A_L(L+1)κε2^{-m}. Summing over
m ≥ max(0, m(k)-1), their total is at most A_L(L+1)κε · 2 · 2^{-(m(k)-1)} ≤ 8A_L(L+1)κε/k, since 2^{-m(k)} < 2/k.

*Blocks m ≤ m(k) - 2.* For j ∈ J_m, j < 2^{m+1} ≤ 2^{m(k)-1} ≤ k/2, so by 1-separation λ_k - λ_j ≥ k - j ≥ k/2. The partial sums of
G_m - 1 = Σ_{s≥0} g'_{m,s}e_s converge in L²(I_L) and e(λ_k·)f_mφ is bounded, so
  ∫_{I_L} e(λ_k t)f_m(G_m - 1)φ dt = Σ_{s≥0} g'_{m,s} Σ_{j∈J_m} j^{-1} φ̂(λ_k - λ_j + s/L).                                (3.7)
With y_j := λ_k - λ_j ≥ k/2 and (3.1), Σ_{s≥0} φ̂(y_j + s/L)² ≤ B_L² Σ_{s≥0}(y_j + s/L)^{-3} ≤ B_L²(y_j^{-3} + (L/2)y_j^{-2}) ≤ B_L²(8+2L)k^{-2}
(k ≥ 1; the sum over s ≥ 1 is at most L∫_{y_j}^∞ x^{-3}dx). By Cauchy–Schwarz in s and Σ_{j∈J_m} j^{-1} ≤ 1, the modulus of (3.7) is at most
L^{-1/2}εκ(L+1)^{1/2}2^{-m/2} · B_L(8+2L)^{1/2}/k. Summing over 0 ≤ m ≤ m(k)-2 and using Σ_{m≥0}2^{-m/2} = κ,
the total is at most κ²L^{-1/2}(L+1)^{1/2}(8+2L)^{1/2}B_L ε/k.

Hence, with D_L := 8A_L(L+1)κ + κ²L^{-1/2}(L+1)^{1/2}(8+2L)^{1/2}B_L,
  |E_k| ≤ D_L ε/k  for every k.                                                                                          (3.8)

### 3.6 Conclusion, and the corollaries
Choose ε := min{1, cos α/(2D_L)}. For a_k = |a_k|e^{iθ_k} with |θ_k - θ| ≤ α, (3.6) and (3.8) give
Re(e^{-iθ}a_kP_k) = |a_k| Re(e^{i(θ_k-θ)}(M_k + E_k)) ≥ |a_k|(M_k cos α - |E_k|) ≥ |a_k|(cos α)/(2k).
Summing, and using (3.5) and supp φ ⊂ I_L,
  (cos α/2) Σ_k |a_k|/k ≤ Re e^{-iθ}∫_{I_L} fFφ dt ≤ ‖F‖_∞‖φ‖_∞ ∫_{I_L}|f| ≤ (2A_L/ε) ∫_{I_L}|f|,
that is, ∫_{I_L}|f| ≥ c(L, α) Σ|a_k|/k with c(L, α) = (cos α/(4A_L)) min{1, cos α/(2D_L)}. ∎

*Corollary 1:* L = 1, α = 0, θ = 0, a_j ≥ 0 (a_j = 1 for the first statement); H_N ≥ log N. *Corollary 2:* f(t) = g(t - τ) with
g = Σ|a_j|e^{iθ_j}e(λ_j·), and [-L/2 - τ, L/2 - τ] ⊃ I_{L-2|τ|}; apply Theorem 1 with length L - 2|τ| > 0. *Corollary 3:* the elements of A,
in increasing order, are 1-separated; apply Theorem 1 with a_j = 1 and use H_{|A|} ≥ log |A|. ∎

### 3.7 Numerical check of the dual function [numerical, not used in the proof]
`code_A/dual_positive_check.py` computes F and φ on a grid (L = 1, ε = 0.1; analytic completions by FFT on the circle) for N = 64: integers,
the dilation by 1.97, the dyadic chain with junction gaps 3/2, random gaps in [1, 1.5], and clusters separated by large random gaps
(N = 128 for the integers). In all cases sup|F| ≤ 4.4, min_k k·Re P_k ≥ 0.88 and max_k k|P_k - M_k| ≤ 0.54, so already ε = 0.1 works there.
