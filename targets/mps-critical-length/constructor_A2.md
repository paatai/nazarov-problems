Curated by Paata Ivanisvili

# N138 at the critical length, second report: beyond a common half-plane

- Problem N138, target mps-critical-length. Continues `constructor_A.md` (md5 5a90e1890826f518d6e17c2c7e096356), which is under audit and
  is not changed. Section, equation and constant names of that file are used here (§3.1–§3.6, (3.1)–(3.8), κ = 2+√2).
- Started 01:46 PT, 22 December 2026. **Status: in progress.** Not covered by the audit of constructor_A.md.

## 1. Claims

> **Theorem 2 (centres that move from scale to scale, length 1).** Let 0 < ρ ≤ 1/2, K ∈ N, 0 ≤ α < π/2. There is c(ρ, K, α) > 0 with the
> following property. Let λ_1 < … < λ_N be 1-separated. Let {1, …, N} be the disjoint union of integer intervals Q_1 < … < Q_r such that
> every dyadic block {j : 2^m ≤ j < 2^{m+1}} meets at most K of them. Let τ_1, …, τ_r ∈ [-1/2 + ρ, 1/2 - ρ], θ ∈ R, and let
> a_j = |a_j| e^{iθ_j} e(-λ_j τ_i) for j ∈ Q_i, with |θ_j - θ| ≤ α. Then ∫_{-1/2}^{1/2} |Σ a_j e(λ_j t)| dt ≥ c(ρ, K, α) Σ |a_j|/j.
> (K = 1, ρ = 1/2 is Corollary 1. The centres τ_i are arbitrary; for instance they may depend arbitrarily on ⌊log_2 j⌋.)
>

## 2. Proof of Theorem 2
Let φ = φ_{2ρ} be the window of §3.1 for the length 2ρ, so supp φ ⊂ [-ρ, ρ], φ̂ ≥ 0, φ̂(0) = 1 = ‖φ‖_1, φ̂ ≤ 1, and with constants
depending on ρ only, ‖φ‖_∞ ≤ A, φ̂(y) ≤ B|y|^{-3/2} and φ̂(y) ≤ B'|y|^{-3} (y ≠ 0; as in (3.1), since ψ̂ decays faster than any power).
Put φ_i(t) = φ(t - τ_i); then supp φ_i ⊂ I := [-1/2, 1/2] and φ̂_i(y) = e(yτ_i)φ̂(y). For j ∈ Q_i write i(j) = i and u_j = e(λ_jτ_{i(j)}).

*Pieces.* f_{m,i}(t) = Σ_{j∈J_m∩Q_i}(u_j/j)e(-λ_jt) and A_m := Σ_i|f_{m,i}|. Then 0 ≤ A_m ≤ Σ_{j∈J_m}1/j ≤ 1. Since at most K intervals Q_i
meet J_m, (b) of §3.2 (with L = 1) and Cauchy–Schwarz give ‖A_m‖_{L²(I)} ≤ Σ_i(2Σ_{J_m∩Q_i}j^{-2})^{1/2} ≤ (2K)^{1/2}2^{-m/2}.
Define h_m, H_m, S_m, G_m as in §3.3 (L = 1) with A_m in place of |f_m|. As in (3.4), ‖G_m - 1‖ ≤ ε√2Σ_{l>m}‖A_l‖ ≤ ε√(2K) κ 2^{-m/2}.
Put F := Σ_m G_m Σ_i φ_i f_{m,i}. As in (3.5), |F| ≤ A Σ_m A_m e^{-εS_m} ≤ 2A/ε a.e. on I.

*Pairings.* P_k := ∫_I e(λ_kt)F dt = M_k + E_k with M_k = Σ_mΣ_i∫e(λ_kt)φ_if_{m,i}dt. The estimates of §3.5 for the error part apply:
in the blocks m ≥ m(k)-1 use |Σ_iφ_if_{m,i}| ≤ A·A_m, and in the blocks m ≤ m(k)-2 use |φ̂_i(y)| = φ̂(y) ≤ B|y|^{-3/2}; so
|E_k| ≤ Dε/k with D = D(ρ, K). For the main part, ∫_I e((λ_k-λ_j)t)φ_{i(j)}(t)dt = e((λ_k-λ_j)τ_{i(j)})φ̂(λ_k-λ_j), so
  ū_kM_k = Σ_j j^{-1} e(λ_k(τ_{i(j)} - τ_{i(k)})) φ̂(λ_k - λ_j) = X_k + R_k,
  X_k := Σ_{j∈Q_{i(k)}} j^{-1}φ̂(λ_k - λ_j) ≥ 1/k (real),   |R_k| ≤ Σ_{j∉Q_{i(k)}} j^{-1}φ̂(λ_k - λ_j).                      (4.1)

*The mismatch terms are summable.* Let 𝓑 = {min Q_i : i ≥ 2}. If i(j) ≠ i(k), some b ∈ 𝓑 satisfies min(j,k) < b ≤ max(j,k). Since
|λ_k - λ_j| ≥ |k - j| and φ̂(y) ≤ μ(|y|) := min{1, B'|y|^{-3}}, which is non-increasing in |y|,
  Σ_k|R_k| ≤ Σ_{b∈𝓑} [ Σ_{k<b≤j} j^{-1}μ(j-k) + Σ_{j<b≤k} j^{-1}μ(k-j) ].
For fixed b there are exactly d pairs with j - k = d (resp. k - j = d) straddling b. With C_1 := Σ_{d≥1} d μ(d) < ∞, the first sum is ≤ C_1/b,
the part of the second with j ≥ b/2 is ≤ 2C_1/b, and the part with j < b/2 (where k - j > b/2) is at most
Σ_{j<b/2}j^{-1}·B'Σ_{e≥b/2}e^{-3} ≤ 6B'(1+log b)b^{-2} ≤ 6B'/b. A block J_m contains at most K elements of 𝓑, so
Σ_{b∈𝓑}1/b ≤ KΣ_m2^{-m} = 2K, and Σ_k|R_k| ≤ C_R := 2K(3C_1 + 6B').                                                        (4.2)

*Conclusion.* For a_k = |a_k|e^{iθ_k}ū_k, |θ_k - θ| ≤ α, (4.1) gives Re(e^{-iθ}a_kP_k) ≥ |a_k|((cos α)/k - |R_k| - |E_k|). Let
ε = min{1, cos α/(2D)}. Summing over k, using (4.2) and Ingham's inequality max_k|a_k| ≤ 2∫_I|f| (1-separated frequencies, interval of
length 1; Ingham, Proc. Cambridge Philos. Soc. 46 (1950), 535–537),
  (cos α/2) Σ|a_k|/k ≤ |∫_I fF| + max|a_k| Σ_k|R_k| ≤ (2A/ε + 2C_R) ∫_I|f|. ∎

*Remark.* For L > 1 the same proof works on I_L (Ingham's inequality holds for L ≥ 1). The mismatch terms cannot be made small by the
choice of ε: near a change of centre they are of the same size as the main term. They are absorbed because they are summable over all
changes of centre with weights 1/b.

