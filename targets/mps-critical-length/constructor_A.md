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

(b) ‖f_m‖²_{L²(I_L)} ≤ (L+1) Σ_{j∈J_m} j^{-2} ≤ (L+1)2^{-m}. This is Selberg's inequality: if |μ_r - μ_s| ≥ δ for r ≠ s, then
∫_a^{a+X} |Σ_r c_r e(μ_r t)|² dt ≤ (X + δ^{-1}) Σ_r |c_r|² (see H. L. Montgomery, The analytic principle of the large sieve, Bull. Amer. Math.
Soc. 84 (1978), 547–567). The frequencies -λ_j, j ∈ J_m, are 1-separated, and Σ_{j∈J_m} j^{-2} ≤ 2^m 4^{-m}.
(Any constant C_L in place of L+1 suffices below, with L+1 replaced by C_L in the constants. A direct proof: take 0 ≤ w ∈ C_c^∞(R) with
w ≥ 1 on I_L; then ∫_{I_L}|Σc_re(μ_rt)|²dt ≤ ∫w|Σc_re(μ_r·)|² = Σ_{r,s} c_r\bar c_s ŵ(μ_r - μ_s) ≤ C_LΣ|c_r|² by Schur's test, where
C_L = sup_r Σ_s |ŵ(μ_r - μ_s)| ≤ 2Σ_{n≥0} sup_{|y|≥n}|ŵ(y)| < ∞ for 1-separated μ_r.)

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

## 4. Two complements

### 4.1 Proof of Proposition 2
Let h(t) = sign(t)(1 - 2|t|) on [-1/2, 1/2]. For μ ≠ 0, integrating by parts,
  ∫_{-1/2}^{1/2} h(t)e(μt)dt = 2i∫_0^{1/2}(1-2t)sin(2πμt)dt = 2i[ (1-cos πμ)/(2πμ) + cos(πμ)/(2πμ) - sin(πμ)/(2π²μ²) ]
  = (i/(πμ))(1 - sinc μ),
and the integral is 0 for μ = 0. Put T(t) = -i h(t)e(-λ_1 t), so |T| ≤ 1. Then
  ∫_{-1/2}^{1/2} f T dt = Σ_{j=2}^N a_j (1 - sinc(λ_j - λ_1))/(π(λ_j - λ_1)) ≥ 0,
since a_j ≥ 0 and |sinc| ≤ 1; and |∫fT| ≤ ∫|f|. This is the first statement. If 1 ≤ λ_{j+1} - λ_j ≤ G, then for j ≥ 2
1 ≤ λ_j - λ_1 ≤ G(j-1), and 1 - sinc x ≥ κ_0 := 1 - max_{x≥1} sinc x for x ≥ 1. On [1, 2] sinc ≤ 0, and for x ≥ 2, |sinc x| ≤ 1/(πx) < 0.16;
the maximum over x ≥ 1 is attained at the root x ≈ 2.4590 of tan(πx) = πx in (2, 3) and is < 0.13, so κ_0 > 0.87. Hence the sum is at least
(κ_0/(πG)) Σ_{j=2}^N 1/(j-1). ∎

*Comment.* This is elementary (a windowed sign test, i.e. a discrete Hilbert transform of the coefficients) and probably folklore. It
gives explicit constants for bounded gaps but weights by frequency, 1/(λ_j - λ_1), and gives nothing when Σ 1/(λ_j - λ_1) is bounded;
Theorem 1 gives the rank weights 1/j for all 1-separated sets. (Example: for the numerical extremals of the project, tapered dilations with
gaps in [1, 2], it gives ∫|f| ≥ 0.138 H_{N-1}; the measured values are ≈ 0.203 log N + 0.9.)

### 4.2 Proof of Proposition 3
Let f_m(t) = Σ_{j∈J_m}(u_j/j)e(-λ_jt), and define h_m, H_m, G_m, S_m from these f_m as in §3.3. The proofs of (a), (b), (3.4) use only |u_j| = 1,
so they hold verbatim. Put F_* := Σ_m φ_m f_m G_m. As in (3.5), |F_*| ≤ Σ_m‖φ_m‖_∞|f_m|e^{-εS_m} ≤ 2A/ε a.e. on I_L. For 1 ≤ k ≤ N,
  ∫_{I_L} e(λ_k t)F_* dt = M_k + E_k,  M_k = Σ_j (u_j/j) φ̂_{m(j)}(λ_k - λ_j),  E_k = Σ_m ∫_{I_L} e(λ_k t)φ_m f_m(G_m - 1)dt.
The estimates of §3.5 for E_k use only ‖φ_m‖_∞ ≤ A and |φ̂_m(y)| ≤ B|y|^{-3/2}, so |E_k| ≤ Dε/k with D depending only on L, A, B. With
ε = min{1, η/(2D)} and a_k = |a_k|ū_k, the hypothesis gives Re a_k(M_k + E_k) = |a_k|Re(ū_kM_k) + Re(a_kE_k) ≥ |a_k|η/(2k). Summing and
using |∫fF_*| ≤ (2A/ε)∫_{I_L}|f| gives the claim. ∎

For φ_m = φ_L (all m) and u_j = 1 the hypothesis holds with η = 1 by (3.6); this is Theorem 1 with α = 0. For u_j = e(λ_jτ),
|τ| < L/2, one may take φ_m(t) = φ_{L-2|τ|}(t - τ); this is Corollary 2 with α = 0.

## 5. What this settles and what stays open

**Settled.** The "in particular" question of the sheet (is ∫_{-1/2}^{1/2}|Σe(λ_jt)|dt ≥ c log N for all 1-separated λ_j?) has the answer
yes, with an absolute c; previously not even divergence was known for general 1-separated sets. In the notation of the paper
(`paper/mps-inequality/`), L_N(1) ≥ c H_N; this answers both parts of its Question 9.6 and, with L_N(1) ≤ (2/π²)log N + O(log log N)
(Theorem 1.2(b) there), determines the order of L_N(1). The same holds
with coefficients in a common half-plane, with rank weights, and on intervals of any fixed length. The critical length matters only for
other phases: a sum with nonnegative coefficients is positive definite, its largest value is at t = 0 (inside every interval I_L), and
the dual function can be localized near t = 0 by a window of positive type. The general question is about phases for which the relevant
concentration is near the endpoints ±1/2.

**Not a consequence of the known cases.** For nonnegative coefficients one could hope to derive the case of length 1 from Nazarov's theorem
on a longer interval by comparing ∫_{I_1}|f| with ∫_{I_Δ}|f| for positive definite f. Such a Wiener-type comparison fails for p = 1, even for
1-separated frequencies: by Bonami and Révész (arXiv:0711.0676, Theorem 5) there are, for every ε > 0, nonnegative coefficients and integer
frequencies n_j with gaps ≥ 3 with ∫_{|s|≤1/4}|Σa_je(n_js)|ds ≤ ε∫_{T}|Σa_je(n_js)|ds; for λ_j = n_j/2 (gaps ≥ 3/2) this reads
∫_{I_1}|f| ≤ ε∫_{I_2}|f|.

**Open: C(1) > 0 for general phases.** By Corollary 2 the open cases have phases that are not "centred" at any τ in the open interval up to a
common sector. Two facts about this:

### 5.1 The method of §3 cannot reach the endpoint phases [proved]
**Proposition 4.** Let L = 1 and A, B, η > 0. There is N_0(A, B, η) such that for N ≥ N_0, λ_j = j (1 ≤ j ≤ N) and u_j = (-1)^j the
hypothesis of Proposition 3 fails for every choice of windows φ_0, φ_1, … ∈ 𝒲(A, B).

*Proof.* Let φ ∈ 𝒲(A, B). Since |φ̂| ≤ min(A, B|y|^{-3/2}), φ̂ ∈ L¹(R), so φ is a.e. equal to a continuous function φ_c, and φ_c(±1/2) = 0
because supp φ ⊂ [-1/2, 1/2]. The periodization Σ_nφ_c(t+n) is continuous with Fourier coefficients φ̂(-n) at e(nt), absolutely summable,
so at t = 1/2
  Σ_{n∈Z} (-1)^n φ̂(n) = φ_c(1/2) + φ_c(-1/2) = 0,  hence |Σ_{|n|≤R}(-1)^nφ̂(n)| ≤ 2BΣ_{n>R}n^{-3/2} ≤ 6BR^{-1/2} (R ≥ 4).
Let k = 3·2^{p-1} with p ≥ 4 and N ≥ 2k; then m(j) = p for all j with |k-j| ≤ k/4. With n = k - j, the left side of the hypothesis is
Re Q_k, Q_k = Σ_{1≤k-n≤N} (-1)^n (k-n)^{-1} φ̂_{m(k-n)}(n). Let R = √k ≤ k/4. For |n| ≤ R, |1/(k-n) - 1/k| ≤ (4/3)k^{-3/2}, so these terms
contribute at most k^{-1}·6BR^{-1/2} + (4/3)k^{-3/2}(A + 2ζ(3/2)B) in modulus (|φ̂(0)| ≤ A). For |n| > R: the terms with j ≤ k/2
contribute at most B(k/2)^{-3/2}(1 + log k), and those with j > k/2 at most (2/k)·2B·3R^{-1/2}. So k|Q_k| ≤ C(A, B)(k^{-1/4} + k^{-1/2}log k), which is < η
for large p, uniformly in the windows. ∎

The inequality itself holds for this set (McGehee–Pigno–Smith), so Proposition 4 concerns the method: windows with uniform decay annihilate
the alternating targets, which are concentrated at t = ±1/2. The project's own proofs for lattice runs avoid windows and use endpoint cutoffs
whose decay constants grow with the scale; constructor_D.md describes what then goes wrong for chains of half-integer junctions.

### 5.2 Exact dual constants for more phase patterns [numerical]
With Lawson's method (`code_A/parity_dual.py`; solver of `targets/mps-inequality/code_D`) the exact dual constant ν(Λ, u) of
constructor_D.md (Claim 1) was bracketed on the dyadic chains of constructor_D.md, §5 (blocks θ_i + {2^i, …, 2^{i+1}-2}, θ_i = 0 or ½
alternately, i ≤ m, N points) for u_λ = φ_i e(λ/2) on block i:
| m (N) | φ = 1 (odd i), i (even i) | φ = 1 (even i), i (odd i) | φ = ++-- pattern |
|---|---|---|---|
| 4 (26) | 1.491–1.497 | 1.483–1.488 | 1.520–1.525 |
| 5 (57) | 1.487–1.493 | 1.551–1.556 | 1.551–1.556 |
| 6 (120) | 1.512–1.519 | 1.553–1.557 | 1.564–1.569 |
| 7 (247) | 1.508–1.513 | 1.580–1.585 | 1.574–1.581 |
These phases were chosen because the far fields of all coarser blocks add up with one sign, which breaks every choice of the cutoff scale in
the project's global dual; the exact dual is not affected. As in constructor_D.md, nothing points to a counterexample.

## 6. Literature

*Read:* Nazarov's archived English draft (smith.tex, §1, lines 68–276: the statement of the question and the full proof for Δ > 1); Jaming–Saba,
arXiv:2311.17714 (§4.2, the quantitative proof, and §5, open problems); Jaming–Kellay–Saba, arXiv:2303.10919 (introduction and Theorems A–E,
1.1); Jaming–Kellay–Saba–Wang, arXiv:2409.07093 (abstract, Theorems 1.4, 1.5); Bonami–Révész, arXiv:0711.0676 (Theorems 2 and 5); the
project's papers, sheets and reports on N138. *Searched* (22 December 2026, web): Littlewood conjecture and L¹ norms with non-integer or
1-separated frequencies, nonnegative coefficients, critical length; L¹ norms of idempotents near 0. The survey and the two papers of 2023–2025
state the case T = 1 as open without singling out nonnegative coefficients or the Littlewood case; I found no statement of Theorem 1 or
Corollary 1.

Verdicts: Theorem 1, Corollaries 1–3: **NEW AS FAR AS WE CAN TELL** (for integer frequencies and L = 1 the statement is contained in
McGehee–Pigno–Smith; the localized form for L < 1 I did not find). Proposition 2: elementary, probably folklore. Propositions 3, 4: new as far
as I can tell; Proposition 3 is Nazarov's proof with block-dependent windows, stated as a criterion.

*Credit.* The construction is due to Nazarov (after McGehee–Pigno–Smith); the exposition of §3 follows the structure of the quantitative
version by Jaming and Saba. The new ingredient is the use of a window of positive type together with constant targets, which replaces the
diagonal-dominance lemma (Lemma 4.4 of the survey).

## 7. Steps an auditor should attack hardest

1. **§3.3, locality.** The analytic completion h_m is taken on the circle of length L from |f_m| restricted to I_L, so that ‖h_m‖ is controlled
   by the local norm ‖f_m‖_{L²(I_L)}; the frequencies of G_m - 1 are then s/L, s ≥ 0, not integers. Check (3.3), (3.4) and that Re H_m = S_m a.e.
2. **§3.5, (3.7).** One-sidedness enters as λ_k - λ_j + s/L ≥ λ_k - λ_j ≥ k - j for the low blocks. Check the interchange of the sum over s with
   the integral, and the bound of Σ_s φ̂(y_j + s/L)² with its dependence on L.
3. **§3.5, (3.6).** The main term must contain all j (all blocks) and the targets must be 1/j; positivity of φ̂ = ψ̂² uses that ψ is even and real.
4. **§3.6.** The order of choices: D_L depends on L only; ε is then fixed; the final constant does not depend on N, Λ or a.
5. The L² bound (b) for intervals of any length L (constant L + 1) and any 1-separated real frequencies.
6. Is the claim consistent with known examples? (Integer Dirichlet kernels; dilations λ_j = gj with 1 < g < 2; Bonami–Révész concentration: the
   theorem bounds the mass near 0 from below by c Σ a_j/j, not by a fraction of the total mass.)
7. Proposition 4: the uniformity in the windows, and the sign convention for φ̂ at t = 1/2.

## 8. Proposed sheet text (LaTeX)

For the paragraph "Our progress" (new first item; the summary line should read: "the Littlewood part of the question is answered
positively; the question for general coefficients remains open"):

```latex
\item[(0)] \emph{The Littlewood part of the question has a positive answer.} There is an absolute constant $c>0$ such that
\[
\int_{-1/2}^{1/2}\Bigl|\sum_{j=1}^Na_je^{2\pi i\lambda_jt}\Bigr|\,dt\ \ge\ c\sum_{j=1}^N\frac{a_j}j
\]
for all $N$, all real $\lambda_1<\dots<\lambda_N$ with $\lambda_{j+1}-\lambda_j\ge1$ and all $a_j\ge0$; in particular
$\int_{-1/2}^{1/2}|\sum_{j=1}^Ne^{2\pi i\lambda_jt}|\,dt\ge c\log N$ for all such $\lambda_j$. The same holds on $[-\frac L2,\frac L2]$ for
every $L>0$ with a constant $c(L)>0$, and more generally when the arguments of all $a_j$ (or of $a_je^{2\pi i\lambda_j\tau}$ for a fixed
$|\tau|<\frac L2$) lie in a common arc of length less than $\pi$. The proof is Nazarov's proof for intervals of length $\Delta>1$ with one
change. His window must make a weighted matrix diagonally dominant, which forces $\Delta>1$. For coefficients in a common half-plane one can
use targets equal to $1$ and a window $\varphi=\psi*\psi$ of positive type; then $\hat\varphi=\hat\psi^2\ge0$, all off-diagonal terms of the main
part are nonnegative, and no dominance is needed. (Constructor A of the second 24-hour run; audit pending.)
```

What remains for general coefficients (add to "Open"):

```latex
For general coefficients the question remains open. The method of item (0) cannot handle phases concentrated near $t=\pm\frac12$: for
$\lambda_j=j$ and $a_j=(-1)^j|a_j|$ no family of windows supported in $[-\frac12,\frac12]$ with uniformly bounded sup norms and uniform decay
$|\hat\varphi(y)|\le B|y|^{-3/2}$ satisfies the one-sided condition that replaces diagonal dominance, because
$\sum_n(-1)^n\hat\varphi(n)=\varphi(\frac12)=0$.
```

Bibliography additions (checked): A.~Bonami, Sz.~Gy.~R\'ev\'esz, \emph{Failure of Wiener's property for positive definite periodic functions},
C.~R.~Math.\ Acad.\ Sci.\ Paris \textbf{346} (2008), no.~1--2, 39--44, DOI 10.1016/j.crma.2007.11.013, arXiv:0711.0676.

## Errata after the audit (added by the recorder, 22 December 2026)

The text above is the audited version (md5 `5a90e1890826f518d6e17c2c7e096356`). No argument and no estimate changes. The numbers F1-F7 are those of `audit_hostile_A.md`, Section 8.

1. (F1) Title, status line, Corollary 1, §5, §8: the source has no "in particular" part. It asks (Russian original, p. 107) only whether Δ = 1 is allowed in the inequality for all a_j ∈ C. Read "the Littlewood case a_j = 1 of the
   question" instead of "the Littlewood part of Nazarov's question"; the sentence "In particular, is ∫|Σe(λ_jt)|dt ≥ c log N" belonged to the restatement on our sheet.
2. (F2) §8: the remark in brackets at the end of item (0) is deleted. (F3) §8: read "this is the step where he uses Δ > 1" instead of "which forces Δ > 1".
3. (F4) §5: "The critical length matters only for other phases" is a heuristic. What is proved: for coefficients in a common half-plane the length plays no role.
4. (F5) §5, "Open": the open case is exactly that of real coefficients of both signs (`constructor_A2.md`, Proposition 6).
5. (F7) Theorem 1 holds in a stronger form: for all real λ_1 < … < λ_N without separation, all L > 0 and all a_j with Re(e^{-iθ}a_j) ≥ 0, ∫_{-L/2}^{L/2}|Σa_je(λ_jt)|dt ≥ c_0 L Σ_j Re(e^{-iθ}a_j)/j with an absolute constant c_0. So
   c(L,α) = c_0 L cos α. Two proofs: `blind_reconstruction_A.md`, §§2, 3 (Theorem R1⁺), and `audit_hostile_A.md`, Section 4 (this one is on the sheet).
6. Proposition 4: N_0 = exp(240B/η) is admissible and does not depend on A (`blind_reconstruction_A.md`, §5).
7. The times in the header are corrected in `constructor_A_errata.md`.

For `constructor_A2.md` (md5 `3f5d3ff121896d91c6cd0200e65cef79`): (F6) in the proof of (2.7) read "at most d pairs"; the intervals Q_i are nonempty; C_R in (2.7) and C_R in Proposition 6 are different constants. In Proposition 6 the factor 1/2 can be replaced by 2/π.
