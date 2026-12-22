Curated by Paata Ivanisvili

# N138 at the critical length, second report: phases with interior centres, one centre at an end point, real phases

- Problem N138, target mps-critical-length. Continues `constructor_A.md` (md5 5a90e1890826f518d6e17c2c7e096356), which is under audit and
  is not changed. Notation of that file: I = I_1 = [-1/2, 1/2], windows φ_L (§3.1), blocks J_m, κ = 2+√2, estimates (3.1)–(3.8).
- Started 01:46 PT, 22 December 2026. **Status: PARTIAL for N138 (first report); Theorems 2–5 and Propositions 5, 6 proved below.** Not
  covered by the audit of constructor_A.md. "Centred at τ, direction ϑ, sector α" for coefficients a_j, j ∈ Q, means
  a_j = |a_j| e^{iθ_j} e(-λ_j τ) with |θ_j - ϑ| ≤ α for all j ∈ Q with a_j ≠ 0.

## 1. Claims

> **Theorem 2 (interior centres and directions that change with the scale; weights 1/j).** Let 0 < ρ ≤ 1/2, K ∈ N, 0 ≤ α < π/2. There
> is c(ρ, K, α) > 0 with the following property. Let λ_1 < … < λ_N be 1-separated and let {1, …, N} be the disjoint union of integer intervals
> Q_1 < … < Q_r such that every dyadic block {2^m ≤ j < 2^{m+1}} meets at most K of them. Suppose that on each Q_i the coefficients are centred
> at some τ_i ∈ [-1/2 + ρ, 1/2 - ρ] with some direction ϑ_i ∈ R and sector α (τ_i, ϑ_i arbitrary, depending on i). Then
> ∫_I |Σ a_j e(λ_j t)| dt ≥ c(ρ, K, α) Σ |a_j|/j.
>
> **Theorem 5 (superposed centres).** Let 0 < ρ ≤ 1/2, K ∈ N, M ≥ 1 ≥ c₀ > 0 and 0 ≤ α < π/2. There is c(ρ, K, M, c₀, α) > 0 with the
> following property. Let λ_1 < … < λ_N be 1-separated and {1, …, N} = Q_1 ∪ … ∪ Q_r as in Theorem 2 (integer intervals, at most K of them meet
> any dyadic block). For each i let μ_i be a complex Borel measure on [-1/2 + ρ, 1/2 - ρ] with total variation ‖μ_i‖ ≤ M, put
> μ̌_i(λ) = ∫ e(λτ) dμ_i(τ), and let ϑ_i ∈ R. Suppose that for every k ∈ Q_i with a_k ≠ 0
>   |μ̌_i(λ_k)| ≥ c₀  and  |arg(a_k μ̌_i(λ_k)) - ϑ_i| ≤ α.
> Then ∫_I |Σ a_j e(λ_j t)| dt ≥ c(ρ, K, M, c₀, α) Σ |a_j|/j. If r = 1, Ingham's inequality is not needed.
> (μ_i = δ_{τ_i} is Theorem 2. Example: μ = δ_τ + δ_{-τ}, 0 < τ ≤ 1/2 - ρ, gives real coefficients whose signs are those of cos(2πλ_kτ) wherever
> |cos(2πλ_kτ)| ≥ c₀/2; the sign changes then have density 2τ ≤ 1 - 2ρ in λ. Alternating signs on Z, density 1, are the excluded limit;
> compare Proposition 4 of constructor_A.md.)
>
> **Theorem 3 (one centre anywhere in the closed interval; weights by frequency).** Let 0 ≤ α < π/2. There is c(α) > 0 such that for every
> 1-separated λ_1 < … < λ_N, every τ ∈ [-1/2, 1/2] (end points included) and all coefficients centred at τ with one direction and sector α,
> ∫_I |Σ a_j e(λ_j t)| dt ≥ c(α) Σ_j |a_j|/(1 + λ_j - λ_1).
> In particular, if all gaps λ_{j+1} - λ_j are ≤ G, then ∫_I |Σ a_j e(λ_j t)| dt ≥ (c(α)/G) Σ |a_j|/j, uniformly in τ ∈ [-1/2, 1/2].
>
> **Theorem 4 (bounded gaps: a special centre plus interior centres).** Let G ≥ 1, 0 < ρ ≤ 1/2, K ∈ N, 0 ≤ α < π/2. There is
> c(G, ρ, K, α) > 0 such that the following holds. Let 1 ≤ λ_{j+1} - λ_j ≤ G for all j, let {1, …, N} be the disjoint union of integer intervals,
> at most K of which meet any dyadic block, each called *interior* or *special*. On each interior interval the coefficients are centred as in
> Theorem 2 (τ_i ∈ [-1/2+ρ, 1/2-ρ], any ϑ_i, sector α); on all special intervals together they are centred at one common τ_0 ∈ [-1/2, 1/2]
> with one common direction and sector α. Then ∫_I |Σ a_j e(λ_j t)| dt ≥ c(G, ρ, K, α) Σ |a_j|/j.
>
> **Proposition 5 (real coefficients, centre different from the midpoint; weights 1/j).** Let c_N(Δ) > 0, Δ > 1, be Nazarov's constants:
> ∫_{-Δ/2}^{Δ/2} |Σ b_j e(λ_j t)| dt ≥ c_N(Δ) Σ |b_j|/j for all 1-separated λ_j and all b_j ∈ C. Let 0 < |τ| ≤ 1/2, v_j ∈ R, |ω| = 1 and
> a_j = ω v_j e(-λ_j τ). Then ∫_I |Σ a_j e(λ_j t)| dt ≥ (1/2) c_N(1 + 2|τ|) Σ |a_j|/j. Consequently, for v_j ≥ 0 the constant can be taken
> absolute for all |τ| ≤ 1/2.
>
> **Proposition 6 (reduction to real coefficients).** Let C_R be the best constant in ∫_I |Σ v_j e(λ_j t)| dt ≥ C_R Σ |v_j|/j over all 1-separated
> finite sets and all real v_j. Then C_R/2 ≤ C(1) ≤ C_R. So N138 is the question whether C_R > 0.

What this says about the coordinator's cases: (b) coefficients u_j = e(λ_j/2)v_j. With v_j real (any signs): yes, by Proposition 5 with
|τ| = 1/2, constant c_N(2)/2. With v_j in a common sector of half-width α < π/2: yes with weights 1/(1 + λ_j - λ_1) for every 1-separated set,
and with weights 1/j when the gaps are bounded (Theorem 3 at τ = 1/2); with weights 1/j and unbounded gaps it stays open. (c): Theorem 4 for
bounded gaps. (a) and (d): §7.

## 2. Proof of Theorem 2

Let φ = φ_{2ρ} (window of constructor_A.md, §3.1, for the length 2ρ): supp φ ⊂ [-ρ, ρ], φ̂ ≥ 0, φ̂ ≤ φ̂(0) = 1, ‖φ‖_∞ ≤ A, φ̂(y) ≤ B|y|^{-3/2} and
φ̂(y) ≤ B'|y|^{-3} for y ≠ 0, with A, B, B' depending on ρ only (ψ̂ decays faster than any power). Put φ_i(t) = φ(t - τ_i), so supp φ_i ⊂ I and
φ̂_i(y) = e(yτ_i)φ̂(y). For j ∈ Q_i write i(j) = i and u_j = e^{-iϑ_i}e(λ_jτ_i), so that a_ju_j = |a_j|e^{i(θ_j-ϑ_{i(j)})}.

*Pieces.* f_{m,i}(t) = Σ_{j∈J_m∩Q_i}(u_j/j)e(-λ_jt), A_m := Σ_i|f_{m,i}| ≤ Σ_{j∈J_m}1/j ≤ 1. At most K intervals Q_i meet J_m, so by
Selberg's inequality ((b) of §3.2 with L = 1) and Cauchy–Schwarz, ‖A_m‖_{L²(I)} ≤ Σ_i(2Σ_{J_m∩Q_i}j^{-2})^{1/2} ≤ (2K)^{1/2}2^{-m/2}. Define h_m,
H_m, S_m and G_m = exp(-εH_m) as in §3.3 (L = 1) with A_m in place of |f_m|. Then |G_m| = e^{-εS_m} ≤ 1 a.e., S_m = Σ_{l>m}A_l, G_m has only
frequencies s ≥ 0, and as in (3.4) ‖G_m - 1‖ ≤ ε√2 Σ_{l>m}‖A_l‖ ≤ ε√(2K) κ 2^{-m/2}. Put F := Σ_m G_m Σ_i φ_i f_{m,i}. As in (3.5),
|F| ≤ A Σ_m A_m e^{-εS_m} ≤ 2A/ε a.e. on I.

*Pairings.* P_k := ∫_I e(λ_kt)F dt = M_k + E_k, M_k = Σ_mΣ_i∫ e(λ_kt)φ_if_{m,i}dt. For E_k the estimates of §3.5 apply: in the blocks
m ≥ m(k)-1 use |Σ_iφ_if_{m,i}| ≤ A·A_m, in the blocks m ≤ m(k)-2 use |φ̂_i(y)| = φ̂(y) ≤ B|y|^{-3/2}. Hence |E_k| ≤ Dε/k, D = D(ρ, K).
For the main part ∫_I e((λ_k-λ_j)t)φ_{i(j)}dt = e((λ_k-λ_j)τ_{i(j)})φ̂(λ_k-λ_j), so
  a_kM_k = |a_k| e^{i(θ_k-ϑ_{i(k)})} [ X_k + R_k ],   X_k := Σ_{j∈Q_{i(k)}} j^{-1}φ̂(λ_k-λ_j) ≥ 1/k (real),
  |R_k| ≤ Σ_{j∉Q_{i(k)}} j^{-1}φ̂(λ_k-λ_j).                                                                                  (2.1)
(In the same interval all factors e^{-iϑ_i}, e(λ_kτ_i) cancel; terms from other intervals keep unimodular factors, bounded by modulus.)

*The mismatch terms are summable.* Let 𝓑 = {min Q_i : i ≥ 2}. If i(j) ≠ i(k), some b ∈ 𝓑 satisfies min(j,k) < b ≤ max(j,k). Since
|λ_k-λ_j| ≥ |k-j| and φ̂(y) ≤ μ(|y|) := min{1, B'|y|^{-3}}, non-increasing,
  Σ_k|R_k| ≤ Σ_{b∈𝓑}[ Σ_{k<b≤j} j^{-1}μ(j-k) + Σ_{j<b≤k} j^{-1}μ(k-j) ].
For fixed b exactly d pairs with j-k = d (resp. k-j = d) straddle b. With C_1 := Σ_{d≥1} dμ(d) < ∞: the first sum is ≤ C_1/b; the terms of
the second with j ≥ b/2 are ≤ 2C_1/b; for j < b/2 one has k-j > b/2, so these terms are at most
Σ_{j<b/2} j^{-1}·B'Σ_{e>b/2} e^{-3} ≤ (1+log b)·6B'b^{-2} ≤ 6B'/b. A block J_m contains at most K elements of 𝓑, so Σ_{b∈𝓑}1/b ≤ KΣ_m2^{-m} = 2K and
  Σ_k|R_k| ≤ C_R := 2K(3C_1 + 6B').                                                                                          (2.2)

*Conclusion.* By (2.1), Re(a_kP_k) ≥ |a_k|((cos α)/k - |R_k| - |E_k|). With ε = min{1, cos α/(2D)}, summation over k, (2.2) and Ingham's inequality
max_k|a_k| ≤ 2∫_I|f| (1-separated frequencies, |I| = 1; Ingham, Proc. Cambridge Philos. Soc. 46 (1950), 535–537) give
  (cos α/2) Σ|a_k|/k ≤ |∫_I fF| + max|a_k| Σ_k|R_k| ≤ (2A/ε + 2C_R) ∫_I|f|. ∎

*Remarks.* (i) Only the local coherence on each Q_i is used; the directions ϑ_i of different intervals may be opposite. (ii) Near a change of centre
or direction the mismatch terms are as large as the main term; they are absorbed only because they are summable over all changes.

## 2a. Proof of Theorem 5

The proof of §2 goes through with the translated windows replaced by convolutions. Let φ = φ_{2ρ} with A, B, B', C_1 as in §2. For
j ∈ Q_i put f^0_{m,i}(t) = Σ_{j∈J_m∩Q_i} e(-λ_j t)/j (targets 1/j), and
  Φ_{m,i}(t) := ((φ f^0_{m,i}) * μ_i)(t) = ∫ φ(t - τ) f^0_{m,i}(t - τ) dμ_i(τ).
Since supp φ ⊂ [-ρ, ρ] and supp μ_i ⊂ [-1/2+ρ, 1/2-ρ], supp Φ_{m,i} ⊂ I. Let |μ_i| denote the variation measure and
  A_m(t) := M^{-1} Σ_i ∫ |f^0_{m,i}(t - τ)| d|μ_i|(τ)   (t ∈ I).
Then 0 ≤ A_m ≤ Σ_{j∈J_m}1/j ≤ 1 and |Σ_iΦ_{m,i}| ≤ A·M·A_m. By Minkowski's integral inequality and Selberg's inequality on intervals of length 1
(t - τ ranges over I - τ ⊂ [-1, 1] as t ∈ I, but for fixed τ over an interval of length 1), ‖A_m‖_{L²(I)} ≤ M^{-1}Σ_i‖μ_i‖(2Σ_{J_m∩Q_i}j^{-2})^{1/2}
≤ (2K)^{1/2}2^{-m/2}. Define h_m, H_m, S_m, G_m from these A_m as in §2, and F := Σ_m G_m Σ_i Φ_{m,i}. As in (3.5), |F| ≤ AM·2/ε a.e. on I.

*Pairings.* By Fubini, for real y, ∫_I e(yt)Φ_{m,i}(t)dt = μ̌_i(y) Σ_{j∈J_m∩Q_i} j^{-1} φ̂(y - λ_j). Hence, for k ∈ Q_{i_0},
  ∫_I e(λ_k t) Σ_mΣ_iΦ_{m,i} dt = μ̌_{i_0}(λ_k) X_k + R_k,  X_k = Σ_{j∈Q_{i_0}} j^{-1}φ̂(λ_k - λ_j) ≥ 1/k,  |R_k| ≤ M Σ_{j∉Q_{i_0}} j^{-1}φ̂(λ_k - λ_j),
so by (2.2) Σ_k|R_k| ≤ M C_R. In the error terms of §2: for the blocks m ≥ m(k)-1, |∫e(λ_kt)(G_m-1)Σ_iΦ_{m,i}| ≤ AM‖A_m‖‖G_m - 1‖; for the blocks
m ≤ m(k)-2, with G_m - 1 = Σ_{s≥0}g'_{m,s}e(st), the s-th term equals g'_{m,s}Σ_iμ̌_i(λ_k + s)Σ_{j∈J_m∩Q_i}j^{-1}φ̂(λ_k - λ_j + s), bounded by
M|g'_{m,s}|Σ_{j∈J_m}j^{-1}φ̂(λ_k - λ_j + s). So |E_k| ≤ MDε/k with D = D(ρ, K) as in §2.

*Conclusion.* For k ∈ Q_{i_0}: Re(e^{-iϑ_{i_0}}a_k μ̌_{i_0}(λ_k)X_k) ≥ |a_k|c₀(cos α)/k, and |a_kR_k| + |a_kE_k| ≤ |a_k|(|R_k| + MDε/k). Take
ε = min{1, c₀cos α/(2MD)}; the main inequality reads Re(e^{-iϑ_{i_0}}a_kP_k) ≥ |a_k|(c₀cos α/(2k) - |R_k|) only after the factor e^{-iϑ_{i_0}}, which
depends on the interval. To use one test function we multiply the pieces of Q_i by e^{-iϑ_i}: replace μ_i by e^{-iϑ_i}μ_i (same variation, same
modulus of μ̌_i, and now |arg(a_kμ̌_i(λ_k))| ≤ α). Then summation over k, Σ|R_k| ≤ MC_R and Ingham's inequality give
  (c₀cos α/2) Σ|a_k|/k ≤ (2AM/ε) ∫_I|f| + 2MC_R ∫_I|f|. ∎
(If r = 1 there are no terms R_k and Ingham's inequality is not used.)

## 3. Proof of Theorem 3

By multiplying f by e(-λ_1t) and changing the common direction we may assume λ_1 = 0 (this changes the phases by the constant e(-λ_1τ)); so
λ_j ≥ j - 1. Fix χ ∈ C^∞(R), non-decreasing, χ = 0 on (-∞, -1/2], χ = 1 on [-1/4, ∞). For τ ∈ [0, 1/2] put
  T(t) = 2πi χ(t - τ) 1_{t<τ}   (supported in [τ - 1/2, τ] ⊂ I, |T| ≤ 2π),
and for τ ∈ [-1/2, 0) put T(t) = -2πi χ(τ - t) 1_{t>τ} (supported in [τ, τ + 1/2] ⊂ I). For λ > 0, integration by parts gives in both cases
  T̂(λ) := ∫_I T(t)e(λt)dt = e(λτ) (1 + r(λ))/λ,   |r(λ)| ≤ 1,  |r(λ)| ≤ C_1/λ  (λ > 0),                                    (3.1')
where r(λ) = -∫ χ'(±s)e(λs)ds up to the sign convention, χ' ∈ C_c^∞ and ∫|χ'| = 1; C_1 depends on χ only. (For τ ≥ 0:
2πi∫_{-1/2}^0 χ(s)e(λs)ds = 2πi[χ(0)/(2πiλ) - (2πiλ)^{-1}∫χ'(s)e(λs)ds] = (1 - ∫χ'(s)e(λs)ds)/λ.) Also |T̂(0)| ≤ π.

Let a_j = |a_j|e^{iθ_j}e(-λ_jτ), |θ_j - ϑ| ≤ α. Then e^{-iϑ}∫_I fT = e^{-iϑ}a_1T̂(0) + Σ_{j≥2}|a_j|e^{i(θ_j-ϑ)}(1+r(λ_j))/λ_j, so
  Re e^{-iϑ}∫_I fT ≥ Σ_{j≥2}|a_j|(cos α - |r(λ_j)|)/λ_j - π|a_1|.
Let R = 2C_1/cos α. For λ_j ≥ R the bracket is ≥ (cos α)/2; for the at most R + 1 indices j ≥ 2 with λ_j < R (as λ_j ≥ j - 1) it is ≥ -1 and
λ_j ≥ 1. Hence
  (cos α/2) Σ_{j≥2}|a_j|/λ_j ≤ 2π∫_I|f| + (2R + 2 + π) max_j|a_j| ≤ (2π + 2(2R + 2 + π)) ∫_I|f|,
by Ingham's inequality. Since 1/(1+λ_j) ≤ 1/λ_j (j ≥ 2) and |a_1| ≤ 2∫|f|, this is the claim, with a constant depending on α only. If all gaps are
≤ G (G ≥ 1), then 1 + λ_j - λ_1 ≤ 1 + G(j-1) ≤ Gj. ∎

*Remark.* Here the one-sided jump of T at t = τ is what produces the weight 1/λ_j with the right phase; for τ = ±1/2 the jump sits at the
end point of I. No MPS construction is used, so the weights are by frequency. Proposition 2 of constructor_A.md is the case τ = 0, α = 0 with an
explicit constant.

## 4. Proof of Theorem 4

As in §3 assume λ_1 = 0, so j - 1 ≤ λ_j ≤ G(j-1). Let S and U be the sets of special and interior indices, ϑ_0 the direction and τ_0 the
centre of the special coefficients. Let T_0 be the function T of §3 for τ = τ_0, and let F be the function of §2 built from the interior indices
only (pieces f_{m,i} with i interior; the intervals Q_i include the special ones, so the counting (2.2) is unchanged). Test f against
  T := e^{-iϑ_0}T_0 + C_0F,  C_0 := 16/cos α.
*Interior k.* By §2, Re(C_0a_kP_k) ≥ C_0|a_k|((cos α)/k - |R_k| - Dε/k), and by (3.1') |a_kT̂_0(λ_k)| ≤ 2|a_k|/λ_k ≤ 4|a_k|/k for k ≥ 2.
*Special k ≥ 2.* By (3.1'), Re(e^{-iϑ_0}a_kT̂_0(λ_k)) ≥ |a_k|(cos α - |r(λ_k)|)/λ_k ≥ |a_k|(cos α)/(2Gk) when λ_k ≥ R = 2C_1/cos α, and
C_0|a_kP_k| ≤ C_0|a_k|(|R'_k| + Dε/k), where R'_k := Σ_{j∈U} j^{-1}φ̂(λ_k-λ_j) is again a sum over pairs (j, k) from different intervals, so
Σ_{k∈S}|R'_k| ≤ C_R by (2.2). The estimate of E_k in §2 does not use that k is interior.
Choose ε ≤ min{1, cos α/(2D), cos α/(8GC_0D)}. For interior k ≥ 2 the total is ≥ |a_k|(C_0(cos α)/2 - 4)/k - C_0|a_k||R_k| = 4|a_k|/k - C_0|a_k||R_k|.
For special k with λ_k ≥ R it is ≥ |a_k|(cos α)/(4Gk) - C_0|a_k||R'_k|. The remaining indices (k = 1 and special k with λ_k < R, at most
R + 2 of them) contribute at least -C max|a_k|, C = C(G, ρ, K, α). Hence
  c_1 Σ_k|a_k|/k ≤ |∫_I fT| + (C + C_0C_R + 4) max_k|a_k| ≤ (2π + 2AC_0/ε + 2(C + C_0C_R + 4)) ∫_I|f|,  c_1 := min{4, cos α/(4G)}. ∎

## 5. Proof of Propositions 5 and 6

*Proposition 5.* Let g(s) = Σ v_je(λ_js). Since the v_j are real, g(-s) = \bar{g(s)}, so |g| is even. With f(t) = ωg(t - τ),
∫_I|f| = ∫_{-1/2-τ}^{1/2-τ}|g| = ∫_{-1/2+τ}^{1/2+τ}|g| (reflect s → -s). For |τ| ≤ 1/2 the union of these two intervals is
[-1/2-|τ|, 1/2+|τ|], so 2∫_I|f| ≥ ∫_{-(1+2|τ|)/2}^{(1+2|τ|)/2}|g| ≥ c_N(1+2|τ|)Σ|v_j|/j. For v_j ≥ 0: if |τ| ≤ 1/4 use Corollary 2 of
constructor_A.md (α = 0) and the monotonicity in L of the best constant for nonnegative coefficients on I_L; if 1/4 ≤ |τ| ≤ 1/2, use the first
part and c_N(1+2|τ|) ≥ c_N(3/2). ∎

*Proposition 6.* C(1) ≤ C_R is clear. Given f = Σa_je(λ_j·), put f̃(t) = \bar{f(-t)} = Σ\bar{a_j}e(λ_jt). Then (f + f̃)/2 = Σ Re(a_j)e(λ_j·) and
(f - f̃)/(2i) = Σ Im(a_j)e(λ_j·), and ∫_I|f̃| = ∫_I|f| because I is symmetric. Hence C_RΣ|Re a_j|/j ≤ ∫_I|f| and C_RΣ|Im a_j|/j ≤ ∫_I|f|, so
C_RΣ|a_j|/j ≤ 2∫_I|f|. ∎

## 6. What is now known about N138, by the phases of the coefficients

| phases of a_j | weights 1/j | weights 1/(1+λ_j-λ_1) |
|---|---|---|
| one centre τ, \|τ\| ≤ 1/2 - ρ, sector α | yes (constructor_A.md, Cor. 2) | yes |
| centres and directions changing ≤ K times per dyadic block, \|τ_i\| ≤ 1/2 - ρ | yes (Theorem 2) | yes |
| on each such interval: phases of a band-limited μ̌_i, band [-1/2+ρ, 1/2-ρ], \|μ̌_i\| ≥ c₀ on the frequencies | yes (Theorem 5) | yes |
| one centre τ ∈ [-1/2, 1/2] (end points included), one direction, sector α | gaps ≤ G: yes (Theorem 3) | yes (Theorem 3) |
| as above plus interior centres as in Theorem 2 | gaps ≤ G: yes (Theorem 4) | — |
| real up to one linear phase e(-λ_jτ), 0 < \|τ\| ≤ 1/2 | yes, constant c_N(1+2\|τ\|)/2 (Prop. 5) | yes |
| real (τ = 0) | **open**, equivalent to N138 (Prop. 6) | open |
| one centre at an end point, directions changing with the scale (the "worst" phases of constructor_D.md) | open | open |
| not centred on the blocks (e.g. random signs), non-lattice blocks | open | open |

For lattice runs all phases are covered by McGehee–Pigno–Smith and Theorem D of the paper, at a cost per run.

## 7. Cases (a) and (d), and where the methods stop

**(a) Bounded perturbations of integers and unions of two cosets, arbitrary coefficients.** Unions of runs in Z and Z + 1/2 contain the dyadic
chains of the paper's Question 9.2, so arbitrary coefficients there are the hard core of the problem. For |λ_j - n_j| ≤ δ_0 with n_j ∈ Z and a
small fixed δ_0 the off-lattice pairings of any MPS-type dual are sin(π(δ_k - δ_j))/(π(λ_k - λ_j)); for adversarial phases their sum near rank k
is of size δ_0(log k)/k, i.e. relative error δ_0 log k, unbounded for every fixed δ_0 > 0 [heuristic]. A small constant in front of the
logarithm does not help without a new cancellation, so I have no argument for (a) even for small δ_0.

**(b) with weights 1/j, sector α > 0, unbounded gaps.** The dual for the end point from Theorem 1 with L = 2, folded onto [-1, 0] by
T(s) = D(s) + \bar{D(-s)}, has the right real parts but imaginary parts given by a discrete Hilbert transform of the targets within each dyadic
block, of size (log k)/k [heuristic]; this is enough for real coefficients (it is the dual behind Proposition 5) but not for a sector.
Theorem 3 avoids this by a single jump, which gives only the weights 1/λ_j.

**(c) Several special centres.** Two jumps at different points of I harm each other by a relative amount of order 1, so Theorem 4 allows only
one special centre and direction. Dyadic pieces of a jump, with different directions on different scales, form a bounded function
(their supports are disjoint), but at a given frequency all coarser pieces contribute oscillating terms of order 1/λ. More precisely, for an
end-point centre the dual lives on one side of the jump; one-sidedness turns a step of the direction profile at frequency b into its Hilbert
transform, i.e. an error (1/π)|ϑ-step| log(b/d)/b at distance d from b [heuristic]. This is the near-field logarithm at a junction of
constructor_D.md in another form. For interior centres the window is two-sided and smooth and the error decays rapidly in d, which is why
Theorem 2 allows arbitrary direction changes. So among phases that are centred on ≤ K intervals per dyadic block, the case that stays
open is an end-point centre whose direction changes at unboundedly many scales (the "worst" phases of constructor_D.md).

**(d) N132 and N133.** There the set E is an arbitrary measurable set, and a window adapted to the centre of the phases only helps when E contains
an arc around that centre. For nonnegative coefficients and E ⊃ (-a, a), Wiener's inequality (p = 2; Bonami–Révész, Theorem 2) gives
‖f‖² ≤ (1/a)∫_E|f|² for every spectrum, without any Zygmund condition; for E avoiding a neighbourhood of 0 it gives nothing, and I found no
use of nonnegative coefficients for the questions N132, N133 themselves.

## 8. Numerics [numerical]
`code_A/sector_endpoint_socp.py` minimizes ∫_{-1}^0|Σv_je(λ_js)|ds over v in the sector |arg v| ≤ α with Σ Re v_j/j = 1 (a convex program; so
the infimum of the ratio lies in [cos α · m(α), m(α)]) for four sets (dilation 1.5, random gaps in [1, 2], dyadic chain, Z ∪ (Z+½) with runs
of 4): m(α) ∈ [0.546, 0.699] for N = 16 and [0.485, 0.690] for N = 48, α ∈ {0, π/8, π/4, 3π/8}, decreasing slowly in N; for these bounded-gap
sets Theorem 3 gives a positive lower bound for every N.
