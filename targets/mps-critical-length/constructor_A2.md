Curated by Paata Ivanisvili

# N138 at the critical length, second report: phases with interior centres, one centre at an end point, real phases

- Problem N138, target mps-critical-length. Continues `constructor_A.md` (md5 5a90e1890826f518d6e17c2c7e096356), which is under audit and
  is not changed. Notation of that file: I = [-1/2, 1/2], blocks J_m = {j : 2^m ≤ j < 2^{m+1}}, windows φ_L (§3.1), κ = 2+√2.
- Started 01:46 PT, first complete version 02:22 PT, 22 December 2026. **Status: PARTIAL for N138; Theorems 2–5 and Propositions 5, 6 proved.**
  Not covered by the audit of constructor_A.md.

Terms. Coefficients a_j, j ∈ Q, are *centred at τ with direction ϑ and sector α* if a_j = |a_j| e^{iθ_j} e(-λ_j τ) with |θ_j - ϑ| ≤ α for all
j ∈ Q with a_j ≠ 0. A *K-partition* of {1, …, N} is a partition into integer intervals Q_1 < … < Q_r such that every dyadic block J_m meets at
most K of them. For a complex Borel measure μ on R let ‖μ‖ be its total variation and μ̌(λ) = ∫ e(λτ) dμ(τ).

## 1. Claims

> **Theorem 2 (interior centres and directions that change with the scale; weights 1/j).** Let 0 < ρ ≤ 1/2, K ∈ N, 0 ≤ α < π/2. There
> is c(ρ, K, α) > 0 such that the following holds. Let λ_1 < … < λ_N be 1-separated, Q_1, …, Q_r a K-partition, and on each Q_i let the
> coefficients be centred at some τ_i ∈ [-1/2 + ρ, 1/2 - ρ] with some direction ϑ_i ∈ R and sector α (τ_i and ϑ_i arbitrary, depending on i).
> Then ∫_I |Σ a_j e(λ_j t)| dt ≥ c(ρ, K, α) Σ |a_j|/j.
>
> **Theorem 5 (superposed centres).** Let 0 < ρ ≤ 1/2, K ∈ N, M ≥ 1 ≥ c₀ > 0, 0 ≤ α < π/2. There is c(ρ, K, M, c₀, α) > 0 such that the
> following holds. Let λ_1 < … < λ_N be 1-separated and Q_1, …, Q_r a K-partition. For each i let μ_i be a complex Borel measure on
> [-1/2 + ρ, 1/2 - ρ] with ‖μ_i‖ ≤ M and let ϑ_i ∈ R be such that for every k ∈ Q_i with a_k ≠ 0
>   |μ̌_i(λ_k)| ≥ c₀  and  |arg(a_k μ̌_i(λ_k)) - ϑ_i| ≤ α.
> Then ∫_I |Σ a_j e(λ_j t)| dt ≥ c(ρ, K, M, c₀, α) Σ |a_j|/j.
> (Theorem 2 is the case μ_i = δ_{τ_i}. Example: μ = δ_τ + δ_{-τ}, 0 < τ ≤ 1/2 - ρ, gives real coefficients with the signs of cos(2πλ_kτ) at
> frequencies where 2|cos(2πλ_kτ)| ≥ c₀; these signs change with density 2τ ≤ 1 - 2ρ in λ. Alternating signs on Z, of density 1, are the
> excluded limit; compare Proposition 4 of constructor_A.md.)
>
> **Theorem 3 (one centre anywhere in the closed interval; weights by frequency).** Let 0 ≤ α < π/2. There is c(α) > 0 such that for all
> 1-separated λ_1 < … < λ_N, all τ ∈ [-1/2, 1/2] (end points included) and all coefficients centred at τ with one direction and sector α,
> ∫_I |Σ a_j e(λ_j t)| dt ≥ c(α) Σ_j |a_j|/(1 + λ_j - λ_1).
> In particular, if λ_{j+1} - λ_j ≤ G for all j, then ∫_I |Σ a_j e(λ_j t)| dt ≥ (c(α)/G) Σ |a_j|/j, uniformly in τ ∈ [-1/2, 1/2].
>
> **Theorem 4 (bounded gaps: one special centre and interior intervals).** Let G ≥ 1, 0 < ρ ≤ 1/2, K ∈ N, M ≥ 1 ≥ c₀ > 0, 0 ≤ α < π/2. There
> is c > 0 depending only on these numbers such that the following holds. Let 1 ≤ λ_{j+1} - λ_j ≤ G for all j, and let the intervals of a
> K-partition be labelled *interior* or *special*. On every interior interval let the condition of Theorem 5 hold (for instance, let the
> coefficients be centred as in Theorem 2). On the union of all special intervals let the coefficients be centred at one τ_0 ∈ [-1/2, 1/2]
> with one direction ϑ_0 and sector α. Then ∫_I |Σ a_j e(λ_j t)| dt ≥ c Σ |a_j|/j.
>
> **Proposition 5 (real coefficients, centre different from the midpoint; weights 1/j).** Let c_N(Δ), Δ > 1, be the best constant in
> Nazarov's inequality ∫_{-Δ/2}^{Δ/2} |Σ b_j e(λ_j t)| dt ≥ c_N(Δ) Σ |b_j|/j (all 1-separated λ_j, all b_j ∈ C). Let 0 < |τ| ≤ 1/2, v_j ∈ R,
> |ω| = 1, a_j = ω v_j e(-λ_j τ). Then ∫_I |Σ a_j e(λ_j t)| dt ≥ (1/2) c_N(1 + 2|τ|) Σ |a_j|/j. For v_j ≥ 0 one absolute constant serves all
> |τ| ≤ 1/2.
>
> **Proposition 6 (reduction to real coefficients).** Let C_R be the best constant in ∫_I |Σ v_j e(λ_j t)| dt ≥ C_R Σ |v_j|/j over all
> 1-separated finite sets and all real v_j. Then C_R/2 ≤ C(1) ≤ C_R. So N138 asks whether C_R > 0.

The coordinator's cases. **(b)** a_j = e(-λ_j/2)v_j: if the v_j are real (any signs), yes, with constant c_N(2)/2 (Proposition 5); if the v_j
lie in a common sector of half-width α < π/2, yes with weights 1/(1 + λ_j - λ_1) for all sets, and with weights 1/j for bounded gaps
(Theorem 3, τ = 1/2); weights 1/j with unbounded gaps stay open. **(c)** Theorem 4 (bounded gaps). **(a), (d)** §7.

## 2. Proof of Theorem 5 (and of Theorem 2)

Replacing μ_i by e^{-iϑ_i}μ_i we may assume ϑ_i = 0 for all i. Let φ = φ_{2ρ} be the window of constructor_A.md, §3.1, for the length 2ρ:
supp φ ⊂ [-ρ, ρ], φ ≥ 0, 0 ≤ φ̂ ≤ φ̂(0) = 1, ‖φ‖_∞ ≤ A, φ̂(y) ≤ B|y|^{-3/2} and φ̂(y) ≤ B'|y|^{-3} for y ≠ 0, with A, B, B' depending on ρ only
(φ̂(y) = ψ̂(2ρy)², and ψ̂ decays faster than any power). The constants D, C_1, C_R below depend on ρ and K only.

**Pieces.** For j ∈ Q_i put i(j) = i. Let f_{m,i}(t) = Σ_{j∈J_m∩Q_i} e(-λ_j t)/j for t ∈ R, and
  Φ_{m,i} := (φ f_{m,i}) * μ_i,  that is  Φ_{m,i}(t) = ∫ φ(t - τ) f_{m,i}(t - τ) dμ_i(τ),
  A_m(t) := M^{-1} Σ_i ∫ |f_{m,i}(t - τ)| d|μ_i|(τ),  t ∈ I.
Since supp φ ⊂ [-ρ, ρ] and supp μ_i ⊂ [-1/2+ρ, 1/2-ρ], Φ_{m,i} vanishes outside I. Moreover |Σ_iΦ_{m,i}| ≤ AM·A_m on I and
0 ≤ A_m ≤ Σ_iΣ_{j∈J_m∩Q_i}1/j ≤ 1. For fixed τ, Selberg's inequality on the interval I - τ of length 1 gives
‖f_{m,i}(· - τ)‖_{L²(I)} ≤ (2Σ_{j∈J_m∩Q_i}j^{-2})^{1/2}. By Minkowski's inequality, ‖μ_i‖ ≤ M, and Cauchy–Schwarz over the at most K intervals
Q_i that meet J_m,
  ‖A_m‖_{L²(I)} ≤ Σ_i (2Σ_{j∈J_m∩Q_i} j^{-2})^{1/2} ≤ (2K)^{1/2} 2^{-m/2}.                                                          (2.1)

**Damping and the dual function.** Define h_m, H_m = Σ_{l>m}h_l, S_m = Σ_{l>m}A_l and G_m = exp(-εH_m), 0 < ε ≤ 1, from the functions A_m exactly
as in constructor_A.md, §3.3, with L = 1 and A_m in place of |f_m| (only 0 ≤ A_m ∈ L²(I) is used there). Then |G_m| = e^{-εS_m} a.e.,
G_m - 1 = Σ_{s≥0} g'_{m,s} e(st) in L²(I), and by (2.1)
  (Σ_s|g'_{m,s}|²)^{1/2} = ‖G_m - 1‖ ≤ ε√2 Σ_{l>m}‖A_l‖ ≤ ε√(2K) κ 2^{-m/2}.                                                        (2.2)
Let F := Σ_m G_m Σ_i Φ_{m,i}. As in (3.5) of that file, using A_m ≤ 1,
  |F| ≤ AM Σ_m A_m e^{-εS_m} ≤ 2AM/ε  a.e. on I.                                                                                    (2.3)

**Pairings.** Let P_k := ∫_I e(λ_k t)F(t)dt. By Fubini, for real y,
  ∫_I e(yt)Φ_{m,i}(t)dt = μ̌_i(y) Σ_{j∈J_m∩Q_i} j^{-1} φ̂(y - λ_j).                                                                 (2.4)
*Main part.* For k ∈ Q_{i_0}, summing (2.4) at y = λ_k over m and i,
  Σ_{m,i}∫_I e(λ_k t)Φ_{m,i}dt = μ̌_{i_0}(λ_k)X_k + R_k,  X_k := Σ_{j∈Q_{i_0}} j^{-1}φ̂(λ_k - λ_j) ≥ 1/k (real),
  |R_k| ≤ M Σ_{j: i(j)≠i(k)} j^{-1} φ̂(λ_k - λ_j).                                                                                 (2.5)
*Error part.* E_k := P_k - (main part) = Σ_m ∫_I e(λ_k t)(G_m - 1)Σ_iΦ_{m,i} dt. Let 2^{m(k)} ≤ k < 2^{m(k)+1}. For m ≥ m(k) - 1, Cauchy–Schwarz,
(2.1) and (2.2) bound the m-th term by AM‖A_m‖‖G_m - 1‖ ≤ 2KAMκε2^{-m}; the sum over m ≥ max(0, m(k)-1) is ≤ 16KAMκε/k. For m ≤ m(k) - 2 insert
G_m - 1 = Σ_{s≥0}g'_{m,s}e(st) (L²-convergence, tested against a bounded function) and use (2.4) at y = λ_k + s: the m-th term is at most
Σ_{s≥0}|g'_{m,s}| M Σ_{j∈J_m}j^{-1}φ̂(λ_k - λ_j + s). For j ∈ J_m, j < 2^{m(k)-1} ≤ k/2, so λ_k - λ_j ≥ k - j ≥ k/2 and
Σ_{s≥0}φ̂(λ_k - λ_j + s)² ≤ B²Σ_{s≥0}(k/2 + s)^{-3} ≤ 10B²k^{-2}. By Cauchy–Schwarz in s, Σ_{j∈J_m}1/j ≤ 1 and (2.2), the m-th term is at most
Mε√(2K)κ2^{-m/2}·√10·B/k, and Σ_m2^{-m/2} = κ. Hence
  |E_k| ≤ M D ε/k,  D := 16KAκ + √(20K)κ²B.                                                                                         (2.6)

**The mismatch terms are summable.** Let 𝓑 = {min Q_i : i ≥ 2}. If i(j) ≠ i(k), some b ∈ 𝓑 satisfies min(j, k) < b ≤ max(j, k). Since
|λ_k - λ_j| ≥ |k - j| and φ̂(y) ≤ m_0(|y|), m_0(y) := min{1, B'y^{-3}} non-increasing in y > 0,
  M^{-1}Σ_k|R_k| ≤ Σ_{b∈𝓑} [ Σ_{k<b≤j} j^{-1}m_0(j - k) + Σ_{j<b≤k} j^{-1}m_0(k - j) ].
For fixed b and d ≥ 1 exactly d pairs with j - k = d (resp. k - j = d) straddle b. Let C_1 := Σ_{d≥1}d·m_0(d) < ∞. The first sum is ≤ C_1/b. In
the second, the terms with j ≥ b/2 are ≤ 2C_1/b; for j < b/2 one has k - j > b/2, and these terms are at most
Σ_{j<b/2}j^{-1}·B'Σ_{e≥b/2}e^{-3} ≤ (1 + log b)·6B'b^{-2} ≤ 6B'/b. Every b ∈ 𝓑 ∩ J_m is the minimum of an interval that meets J_m, so J_m contains
at most K of them, and Σ_{b∈𝓑}1/b ≤ KΣ_m2^{-m} = 2K. Therefore
  Σ_k|R_k| ≤ M C_R,  C_R := 2K(3C_1 + 6B').                                                                                          (2.7)

**Conclusion.** For k ∈ Q_{i_0} with a_k ≠ 0, Re(a_kμ̌_{i_0}(λ_k)X_k) ≥ c₀(cos α)|a_k|/k, so by (2.5), (2.6)
Re(a_kP_k) ≥ |a_k|(c₀(cos α)/k - |R_k| - MDε/k). Let ε := min{1, c₀cos α/(2MD)}. Summing over k, using (2.3), (2.7) and Ingham's inequality
max_k|a_k| ≤ 2∫_I|f| (1-separated frequencies, interval of length 1; Ingham, Proc. Cambridge Philos. Soc. 46 (1950), 535–537),
  (c₀cos α/2) Σ|a_k|/k ≤ |∫_I fF dt| + max_k|a_k| Σ_k|R_k| ≤ (2AM/ε + 2MC_R) ∫_I|f| dt. ∎
If there is only one interval (r = 1), all R_k vanish and Ingham's inequality is not used.

*Theorem 2* is the case μ_i = δ_{τ_i}, M = c₀ = 1: μ̌_i(λ_k) = e(λ_kτ_i), so a_kμ̌_i(λ_k) = |a_k|e^{iθ_k}. ∎

*Remarks.* (i) Only coherence on each Q_i is used; the directions of different intervals may be opposite. (ii) Near a change of interval the
mismatch terms R_k are as large as the main term. They are absorbed only because they are summable over all changes, with weights 1/b.

## 3. Proof of Theorem 3

Multiplying f by e(-λ_1t) and changing ϑ by the constant -2πλ_1τ, we may assume λ_1 = 0, so λ_j ≥ j - 1. Fix χ ∈ C^∞(R), non-decreasing, χ = 0 on
(-∞, -1/2], χ = 1 on [-1/4, ∞). For τ ∈ [0, 1/2] put T(t) = 2πi χ(t - τ)1_{t<τ}, supported in [τ - 1/2, τ] ⊂ I; for τ ∈ [-1/2, 0) put
T(t) = -2πi χ(τ - t)1_{t>τ}, supported in [τ, τ + 1/2] ⊂ I. So |T| ≤ 2π. For λ > 0 integration by parts gives in both cases
  T̂(λ) := ∫_I T(t)e(λt)dt = e(λτ)(1 + r(λ))/λ,  |r(λ)| ≤ 1,  |r(λ)| ≤ C_χ/λ,                                                      (3.1)
where -r(λ) is ∫χ'(s)e(λs)ds or ∫χ'(-s)e(λs)ds (χ' ≥ 0, χ' ∈ C_c^∞, ∫χ' = 1); for instance for τ ≥ 0
T̂(λ) = 2πi e(λτ)∫_{-1/2}^0 χ(s)e(λs)ds = 2πi e(λτ)(2πiλ)^{-1}(1 - ∫χ'(s)e(λs)ds). Also |T̂(0)| ≤ π. Now
  Re e^{-iϑ}∫_I fT = Re e^{-iϑ}a_1T̂(0) + Σ_{j≥2}|a_j|Re(e^{i(θ_j-ϑ)}(1 + r(λ_j)))/λ_j ≥ Σ_{j≥2}|a_j|(cos α - |r(λ_j)|)/λ_j - π|a_1|.
Let R = 2C_χ/cos α. If λ_j ≥ R the bracket is ≥ (cos α)/2. The indices j ≥ 2 with λ_j < R satisfy j ≤ R + 1 and λ_j ≥ 1; for them the bracket is
≥ -1. Hence (cos α/2)Σ_{j≥2}|a_j|/λ_j ≤ 2π∫_I|f| + (2R + 2 + π)max_j|a_j|, and max_j|a_j| ≤ 2∫_I|f| by Ingham. Since 1/(1+λ_j) ≤ 1/λ_j for j ≥ 2
and |a_1| ≤ 2∫_I|f|, this is the first claim, with a constant depending on α only. If the gaps are ≤ G (G ≥ 1), then
1 + λ_j - λ_1 ≤ 1 + G(j - 1) ≤ Gj. ∎

*Remark.* The jump of T at τ produces the factor 1/λ_j with the correct phase; at τ = ±1/2 the jump sits at the end point. No McGehee–Pigno–Smith
construction is used, which is why the weights are by frequency. (Proposition 2 of constructor_A.md is the case τ = 0, α = 0, with an
explicit constant.)

## 4. Proof of Theorem 4

As in §3 assume λ_1 = 0; then j - 1 ≤ λ_j ≤ G(j - 1). Let U be the set of interior indices. Let T_0 be the function of §3 for τ = τ_0, and let F be
the function of §2 built with the interior pieces only (f_{m,i} with i interior, μ_i rotated so that ϑ_i = 0); the special intervals still
count in the K-partition, so (2.7) is unchanged. For special k all terms of (2.5) belong to other intervals, so the main part is some R_k with
|R_k| ≤ MΣ_{j∈U}j^{-1}φ̂(λ_k - λ_j), and (2.7) covers these too; (2.6) holds for every k. Test f against T := e^{-iϑ_0}T_0 + C_0F, C_0 := 16/(c₀cos α).

*Interior k ≥ 2:* Re(C_0a_kP_k) ≥ C_0|a_k|(c₀(cos α)/k - |R_k| - MDε/k) and |a_kT̂_0(λ_k)| ≤ 2|a_k|/λ_k ≤ 4|a_k|/k.
*Special k with λ_k ≥ R (R as in §3):* Re(e^{-iϑ_0}a_kT̂_0(λ_k)) ≥ |a_k|(cos α)/(2λ_k) ≥ |a_k|(cos α)/(2Gk), and C_0|a_kP_k| ≤ C_0|a_k|(|R_k| + MDε/k).
Choose ε := min{1, c₀cos α/(2MD), cos α/(8GC_0MD)}. The totals are ≥ 4|a_k|/k - C_0|a_k||R_k| (interior) and ≥ |a_k|(cos α)/(4Gk) - C_0|a_k||R_k|
(special). The remaining indices, k = 1 and special k with λ_k < R (at most R + 2 of them), contribute at least -C max|a_k| to
Re∫_I fT and at most (R + 2)max|a_k| to Σ|a_k|/k; here C depends only on the parameters, since |T̂_0| ≤ π and |P_k| is bounded by
MΣ_jφ̂(λ_k - λ_j) + MD. With c_1 := min{4, (cos α)/(4G)}, (2.7) and Ingham's inequality,
  c_1 Σ|a_k|/k ≤ |∫_I fT| + (C_0MC_R + C + c_1(R + 2)) max_k|a_k| ≤ (2π + 2AMC_0/ε + 2(C_0MC_R + C + c_1(R + 2))) ∫_I|f| dt. ∎

## 5. Proof of Propositions 5 and 6

*Proposition 5.* Let g(s) = Σ v_je(λ_js). As the v_j are real, g(-s) = \bar{g(s)}, so |g| is even. With f(t) = ωg(t - τ),
∫_I|f| = ∫_{-1/2-τ}^{1/2-τ}|g| = ∫_{-1/2+τ}^{1/2+τ}|g| (second equality by s → -s). For |τ| ≤ 1/2 these two intervals overlap or touch and their union
is [-(1+2|τ|)/2, (1+2|τ|)/2], so 2∫_I|f| ≥ ∫_{-(1+2|τ|)/2}^{(1+2|τ|)/2}|g| ≥ c_N(1+2|τ|)Σ|v_j|/j. Let now v_j ≥ 0. If |τ| ≤ 1/4, then
[-1/2-τ, 1/2-τ] ⊃ [-1/4, 1/4], and Theorem 1 of constructor_A.md with L = 1/2 and α = 0 gives ∫_I|f| ≥ c(1/2, 0)Σ|v_j|/j. If |τ| ≥ 1/4, use the
first part; c_N is non-decreasing (longer intervals), so the constant is at least c_N(3/2)/2. ∎

*Proposition 6.* C(1) ≤ C_R is clear. For f = Σa_je(λ_j·) let f̃(t) = \bar{f(-t)} = Σ\bar{a_j}e(λ_jt). Then (f + f̃)/2 = ΣRe(a_j)e(λ_j·),
(f - f̃)/(2i) = ΣIm(a_j)e(λ_j·), and ∫_I|f̃| = ∫_I|f| because I is symmetric. So C_RΣ|Re a_j|/j ≤ ∫_I|f| and C_RΣ|Im a_j|/j ≤ ∫_I|f|, hence
C_RΣ|a_j|/j ≤ 2∫_I|f|. ∎

## 6. What is now known about N138, by the phases of the coefficients

| phases of a_j | weights 1/j | weights 1/(1+λ_j-λ_1) |
|---|---|---|
| one centre τ, \|τ\| ≤ 1/2 - ρ, sector α | yes (constructor_A.md, Cor. 2) | yes |
| centres and directions changing on a K-partition, \|τ_i\| ≤ 1/2 - ρ | yes (Theorem 2) | yes |
| conjugate phases of μ̌_i on a K-partition, band [-1/2+ρ, 1/2-ρ], \|μ̌_i\| ≥ c₀ on the frequencies | yes (Theorem 5) | yes |
| one centre τ ∈ [-1/2, 1/2], end points included, one direction, sector α | gaps ≤ G: yes (Theorem 3) | yes (Theorem 3) |
| special centre as in the last row plus interior intervals as in Theorem 5 | gaps ≤ G: yes (Theorem 4) | not studied |
| real coefficients times e(-λ_jτ), 0 < \|τ\| ≤ 1/2 | yes, constant c_N(1+2\|τ\|)/2 (Proposition 5) | yes |
| real coefficients (τ = 0) | **open**, equivalent to N138 (Proposition 6) | open |
| one end-point centre whose direction changes with the scale ("worst" phases of constructor_D.md) | open | open |
| phases not centred on the blocks, frequencies not in lattice runs | open | open |

For lattice runs every phase is covered by McGehee–Pigno–Smith and Theorem D of the paper, at a bounded cost per run.

## 7. Cases (a), (d), and where the methods stop

**(a)** Unions of runs in Z and Z + 1/2 with arbitrary coefficients contain the dyadic chains of Question 9.2 of the paper: this is the hard
core of the problem. For |λ_j - n_j| ≤ δ_0 (n_j ∈ Z, δ_0 small and fixed) the off-lattice pairings of a McGehee–Pigno–Smith type dual are
± sin(π(δ_k - δ_j))/(π(λ_k - λ_j)), δ_j = λ_j - n_j; for adversarial phases their weighted sum near rank k can reach ≈ δ_0(log k)/k, a relative
error δ_0 log k, unbounded for fixed δ_0 [heuristic]. A small factor in front of the logarithm does not help without a new cancellation, so
I have no argument for (a), even for small δ_0.

**(b), weights 1/j, sector α > 0, unbounded gaps.** The dual behind Proposition 5 at τ = 1/2 is the dual for length 2 folded onto [-1, 0],
T(s) = D(s) + \bar{D(-s)}. Its pairings have the right real parts, but their imaginary parts are a discrete Hilbert transform of the targets
inside each dyadic block, of size up to (log k)/k [heuristic]. That is enough for real coefficients but not for a sector.

**(c), several special centres.** Two jumps at different points harm each other by a relative amount of order 1, so Theorem 4 allows one
special centre and one direction. For an end-point centre the dual lives on one side of the jump; one-sidedness turns a step of the
direction profile at frequency b into its Hilbert transform, i.e. a relative error of order |step| log(b/d) at distance d from b [heuristic].
This is the near-field logarithm at a junction of constructor_D.md in another form. For interior centres the window is two-sided and
smooth and the error decays rapidly in d; that is why Theorems 2 and 5 allow arbitrary changes. So among phases that are centred (or band-
limited) on a K-partition, the open case is an end-point centre whose direction changes at unboundedly many scales.

**(d) N132 and N133.** There E is an arbitrary measurable set, and a window adapted to the centre of the phases helps only if E contains an
arc around that centre. For nonnegative coefficients and E ⊃ (-a, a), Wiener's inequality for p = 2 (Bonami–Révész, arXiv:0711.0676, Theorem 2)
gives ‖f‖² ≤ (1/a)∫_E|f|² for every spectrum, without any Zygmund condition. For E avoiding a neighbourhood of the centre it gives nothing,
and I found no use of nonnegative coefficients for the questions N132, N133 themselves.

## 8. Numerics [numerical]
`code_A/sector_endpoint_socp.py` minimizes ∫_{-1}^0|Σv_je(λ_js)|ds over v with |arg v_j| ≤ α, Σ Re v_j/j = 1 (a convex program), so the infimum of
the ratio over the sector lies in [m(α)cos α, m(α)]. For four bounded-gap sets (dilation by 1.5, random gaps in [1, 2], dyadic chain,
Z ∪ (Z+½) with runs of 4) and α ∈ {0, π/8, π/4, 3π/8}: m(α) ∈ [0.546, 0.699] for N = 16 and [0.485, 0.690] for N = 48. (The line for the
integers was cut off in the saved terminal output and is not quoted.) For these sets Theorem 3 gives a positive lower bound for every N.

## 9. Literature and credit
Theorems 2 and 5 extend the method of constructor_A.md (Nazarov's construction with windows of positive type). Theorem 3 is an elementary
jump (Hilbert transform) test and may be folklore. Proposition 5 uses only Nazarov's theorem and the evenness of |g|; Proposition 6 is the
standard passage to real and imaginary parts. I found none of these statements for the critical length in the works read for
constructor_A.md; no separate literature search was made for them.

## 10. Steps an auditor should attack hardest
1. (2.1): Minkowski and Selberg for the translates f_{m,i}(· - τ), and the bound by K.
2. (2.4)–(2.6): the Fubini step and the values μ̌_i(λ_k + s) in the low blocks (only |μ̌_i| ≤ M is used there).
3. (2.7): the counting of straddling pairs, in particular the case j < b/2.
4. §4: the order of the choices C_0, then ε, and that special k only see terms from other intervals.
5. Proposition 5 at |τ| = 1/2 and |τ| = 1/4 (the union of the two intervals; L = 1/2 in Theorem 1).
