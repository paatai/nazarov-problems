Curated by Paata Ivanisvili

# N233 (Nazarov's list, problem 5), polynomials with few terms: statements for a blind reconstruction (constructor A)

22 December 2026, 12:00 PT. This file contains definitions, hypotheses and conclusions only.

## 0. Notation

* T = R/Z with Lebesgue measure μ, e(y) = e^{2πiy}, ‖f‖ = the norm of L²(T, μ). T^t carries Haar (= normalized Lebesgue) measure, written Haar.
* For a trigonometric polynomial P(x) = Σ_{a∈S} c_a e(ax) with S ⊂ Z finite and all c_a ≠ 0, S = spec P is the spectrum of P and |S| is the number of terms of P.
* For Λ ⊂ Z: R(Λ) = sup_{r≠0} #{(λ, λ') ∈ Λ² : λ − λ' = r}. For E ⊂ T measurable with μ(E) > 0, C(E, Λ) ∈ [1, ∞] is the smallest constant with ‖f‖² ≤ C(E,Λ) ∫_E |f|² dμ for all f ∈ L²(T) with Fourier coefficients supported in Λ.
* n ∈ N, 0 < p < 1, N = ⌊n^p⌋, and A_n is a uniformly random subset of {1, …, n} with N elements. (Nazarov's question N233 is about 1/2 < p < 1.)
* log is the natural logarithm.

**Short relations and ranks.** For a finite set S ⊂ Z∖{0} let
 Λ(S) = {κ ∈ Z^S : Σ_{a∈S} κ_a a = 0}, ‖κ‖₁ = Σ|κ_a|,
 W_L(S) = the Q-linear span in Q^S of {κ ∈ Λ(S) : ‖κ‖₁ ≤ L} (L ∈ N).
For S' ⊂ S identify Q^{S'} with the subspace of Q^S of vectors supported in S', and put
 r_L^S(S') = |S'| − dim_Q ( W_L(S) ∩ Q^{S'} ).

**Exponent sets.** For β ∈ (0, 1] let 𝒞_β be the class of all pairs (t, M), t ∈ N, M ⊂ Z^t finite and nonempty, such that rank_Q(Y) ≥ β|Y| for every Y ⊂ M (rank_Q = dimension of the Q-span; so 0 ∉ M). For (t, M) ∈ 𝒞_β and c ∈ C^M, c ≠ 0, let
 Q_c(y) = Σ_{v∈M} c_v e(⟨v, y⟩), y ∈ T^t, ‖c‖₂ = (Σ|c_v|²)^{1/2}.
 ω_β(η) = sup { Haar{ y ∈ T^t : |Q_c(y)| ≤ η ‖c‖₂ } : (t, M) ∈ 𝒞_β, c ∈ C^M, c ≠ 0 }, η > 0.
**(D_β)** is the statement: ω_β(η) → 0 as η → 0+.
 β* = inf { β ∈ (0, 1] : (D_β) holds }.
(𝒞_β is decreasing in β, so (D_β) for one β implies (D_{β'}) for all β' ≥ β. By a theorem of Horn, for k ∈ N the class 𝒞_{1/k} consists exactly of the (t, M) such that M is a union of k linearly independent sets.)

## 1. Statements

**Theorem 1 (hereditary rank of small subsets).** Let 0 < p < 1, 0 < α < 1 − p, γ = 1 − p − α, and let s ≥ 2 and L ≥ 1 be integers with
 s² log(3sL) ≤ (γ/2) log n.
With probability at least 1 − 6n^{−γ}, every S ⊂ A_n with 1 ≤ |S| ≤ s satisfies
 r_L^S(S') ≥ α |S'| for every S' ⊂ S. (1.1)
Whenever (1.1) holds, S is a union of k = ⌈1/α⌉ sets X_1, …, X_k with W_L(S) ∩ Q^{X_j} = {0} for every j; if L ≥ 4, then R(X_j) ≤ 1 for every j.

**Proposition 2 (relations supported in the subset itself).** Let 0 < p < 1, 0 < ε < 1 − p and L ∈ N. With probability at least 1 − 6n^{−ε}, every S' ⊂ A_n with 2 ≤ |S'| ≤ (n^{ε/(2L)} − 1)/2 satisfies dim_Q W_L(S') ≤ (p + ε)|S'|.

**Theorem 3 (sets E of large measure).** Let 0 < p < 1, k = k(p) = ⌊1/(1−p)⌋ + 1, γ = 1 − p − 1/k (> 0) and
 s_n = ⌊ (γ^{1/2}/2) (log n / log log n)^{1/2} ⌋.
There is n₀ = n₀(p) such that for n ≥ n₀, with probability at least 1 − 6n^{−γ}: every S ⊂ A_n with |S| ≤ s_n is a union of k sets X_j with R(X_j) ≤ 1, and hence, for every measurable E ⊂ T with μ(E) > 1 − 1/k,
 C(E, S) ≤ M_k(μ(E)),
where M_k(m) = exp{ A k² σ^{−5} log(2k/σ) }, σ = m − 1 + 1/k, with an absolute constant A. Also: for 0 < ε < 1/k there is δ = δ(k, ε) > 0 such that μ{x : |P(x)| < δ‖P‖} < 1 − 1/k + ε for every P ≠ 0 with spectrum in such a set S.

**Theorem 4 (the regime of few terms, reduced to a deterministic statement).** Let 0 < p < 1.
(a) Suppose that (D_α) holds for some α ∈ (0, 1 − p). Then there are a function F : (0, 1] → (0, ∞), γ > 0 and n₀ such that, with s_n = ⌊(log n)^{1/3}⌋, for all n ≥ n₀, with probability at least 1 − 6n^{−γ}:
 ∫_E |P|² dμ ≥ F(μ(E)) ‖P‖² for every P with spec P ⊂ A_n and at most s_n terms, and every measurable E ⊂ T with μ(E) > 0.
(b) Suppose that (D_β) fails for some β ∈ (1 − p, 1]. Then there is m₁ > 0 such that for every η > 0 there is K(η) ∈ N with the following property: with probability tending to 1 as n → ∞, there is P ≠ 0 with spec P ⊂ A_n and at most K(η) terms such that μ{x : |P(x)| < η‖P‖} ≥ m₁. Consequently, for every F : (0, 1] → (0, ∞) and every sequence s_n → ∞, with probability tending to 1 there are P with spec P ⊂ A_n and at most s_n terms and a measurable E with μ(E) > 0 such that ∫_E |P|² dμ < F(μ(E)) ‖P‖². In particular Nazarov's question N233 has a negative answer for this p.
(c) (D_β) holds for every β ∈ (1/2, 1]. Hence 0 ≤ β* ≤ 1/2.

**Corollary 5.** Let 𝒮(p) denote the statement: there are F : (0, 1] → (0, ∞) and s_n → ∞ such that, with probability tending to 1 as n → ∞, ∫_E |P|² dμ ≥ F(μ(E)) ‖P‖² for all P with spec P ⊂ A_n and at most s_n terms and all measurable E with μ(E) > 0.
(i) 𝒮(p) holds for every p ∈ (0, 1) with p < 1 − β*, and fails for every p ∈ (0, 1) with p > 1 − β*. For p > 1 − β* the question N233 has a negative answer.
(ii) If 𝒮(p₀) holds for some p₀ ∈ (1/2, 1) (for instance, if N233 has a positive answer for one p₀), then (D_{1/2}) holds: the Laurent polynomials Q_c whose exponent set M is a union of two linearly independent subsets of Z^t, t ∈ N, satisfy a small-ball bound ω_{1/2}(η) → 0 that does not depend on t, M and c.

Not claimed: (D_β) for any β ≤ 1/2; 𝒮(p) for any p > 1/2; anything about polynomials with more than (log n)^{1/2} terms (except Theorem 4(b), which concerns polynomials with boundedly many terms for each η); the value of β*.
