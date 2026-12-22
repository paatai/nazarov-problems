Curated by Paata Ivanisvili

# Statements only (target `jacobi-simon-counterpart-3`, problem N149, constructor A)

Written 22 December 2026, 05:15 PT. Definitions, hypotheses and conclusions; no proofs and no hints.

## Definitions

**Jacobi matrices.** J is a bounded half-line Jacobi matrix: Je_0 = q_0e_0 + p_1e_1, Je_n = p_ne_{n−1} + q_ne_n + p_{n+1}e_{n+1} (n ≥ 1), p_n > 0, q_n ∈ ℝ; σ is the spectral measure of e_0, σ'_ac the density of its absolutely continuous part.

**The functional.** A is a real polynomial with A ≥ 0 on ℝ, A ≢ 0; μ(x) is the multiplicity of x ∈ ℝ as a zero of A (0 if A(x) ≠ 0). For J with spectrum [−2,2] ∪ X, X ⊂ ℝ∖[−2,2] discrete with ±2 as the only possible accumulation points,

  Λ_A(J) = Σ_{E∈X}F_A(E) + (1/2π)∫_{−2}^2 log(√(4−x²)/(2πσ'_ac(x))) A(x)√(4−x²)dx ∈ (−∞, +∞], F_A(E) = |∫_{±2}^E A(t)√(t²−4)dt| for ±E > 2.

**The Szegő map.** For a real sequence α = (α_n)_{n≥0}, |α_n| < 1, μ_α is the probability measure on the unit circle with Verblunsky coefficients α (invariant under conjugation), σ_α its image under e^{iθ} ↦ 2cos θ, and J(α) the Jacobi matrix of σ_α. (Its coefficients are given by the Geronimus relations; if α_n → 0, then the spectrum of J(α) is [−2,2], X = ∅.)

**Critical points.** W_A(θ) = A(2cos θ)sin²θ on 𝕋 = ℝ/2πℤ. The zeros θ_k of W_A are the *critical points*; 2m_k is the order of the zero at θ_k. (So 0 and π are always critical, with m = μ(2)+1 and μ(−2)+1; the critical set is symmetric under θ ↦ −θ.) P_A(z) = ∏_k(z − e^{−iθ_k})^{m_k}. S is the shift, (Sx)_n = x_{n+1}. All sequences are indexed by n ≥ 0.

**(1.2) Natural condition.** α = Σ_kβ^{(k)} with (S − e^{−iθ_k})^{m_k}β^{(k)} ∈ ℓ² and β^{(k)} ∈ ℓ^{2m_k+2} for every k.

**The cubic form.** For w_1, w_2, w_3 on the unit circle, c(w_1,w_2,w_3) = w_1w_2/((1−w_2w_3)(1−w_1w_2)). For β = (β^{(k)}) with β^{(k')} = \overline{β^{(k)}} whenever θ_{k'} = −θ_k,

  𝒩_3(β)_n = Σ c(e^{−iθ_{k_1}}, e^{−iθ_{k_2}}, e^{−iθ_{k_3}}) β^{(k_1)}_nβ^{(k_2)}_nβ^{(k_3)}_n,

summed over the ordered triples (k_1,k_2,k_3) for which θ_{k_1}+θ_{k_2}+θ_{k_3} is not critical.

**(C) Corrected condition.** α = Σ_kβ^{(k)} + 𝒩_3(β) + ρ with β as in (1.2), β^{(k')} = \overline{β^{(k)}} if θ_{k'} = −θ_k, and ρ ∈ ℓ².

## Statements

**Theorem 1.** Let A have a zero of multiplicity at least 6 at √2 and A(−√2) ≠ 0 (other zeros arbitrary). Let 1/8 < s ≤ 1/6, 0 < c_0 ≤ 1/4, r_n = (n+1)^{−s}, α_n = 2c_0r_ncos(πn/4), α'_n = α_n − c_0³r_n³cos(3πn/4).
(a) α satisfies (1.2), but Λ_A(J(α)) = ∞. (b) Λ_A(J(α')) < ∞, but P_A(S)α' ∉ ℓ².

**Theorem 2.** Let A have a zero of multiplicity at least 2 at 2 and one of multiplicity at least 4 at 1, and let A(−1) ≠ 0 (other zeros arbitrary). Let s_0 > 1/8, s_1 > 1/6, 2s_0 + 4s_1 ≤ 1, b_n = b_0(n+1)^{−s_0}, c_n = c_0(n+1)^{−s_1} with small b_0, c_0 > 0, α_n = b_n + 2c_ncos(πn/3), α''_n = α_n − 4b_nc_n²cos(2πn/3).
(a) α satisfies (1.2), but Λ_A(J(α)) = ∞. (b) Λ_A(J(α'')) < ∞, but P_A(S)α'' ∉ ℓ².

**Theorem 3.** Let all m_k ≤ 3 (interior zeros of A of multiplicity at most 6, μ(±2) ≤ 2). Let α be real, |α_n| < 1, α_n → 0 and Σ_n|α_{n+P} − α_n| < ∞ for some P ≥ 1. Then Λ_A(J(α)) < ∞ if and only if (C) holds.
Equivalently, for even P = 2N, a_h(k) = P^{−1}Σ_{n=Pk}^{Pk+P−1}α_ne^{iπhn/N} (h mod P): Σ_k|a_h(k)|^{2m_h+2} < ∞ for every h with πh/N critical, and Σ_k|a_h(k) − T_h(a(k))|² < ∞ for every other h, where T_h(a) = Σc(w_{j_1},w_{j_2},w_{j_3})a_{j_1}a_{j_2}a_{j_3}, w_j = e^{−iπj/N}, over the ordered triples of indices j_i with πj_i/N critical and j_1+j_2+j_3 ≡ h mod P.

**Corollary 1.** If, in addition, Σ_{i=1}^3 1/(m_{k_i}+1) ≥ 1 for every triple in the definition of 𝒩_3 (for example, if all interior zeros of A have multiplicity at most 4 and A(±2) ≠ 0), then for the α of Theorem 3: Λ_A(J(α)) < ∞ if and only if (1.2) holds.

**Corollary 2.** Let all m_k ≤ 3 and x_0 = 2cos θ_0, θ_0 = πl/N ∈ (0, π).
(a) Let x_0 be a zero of A of multiplicity 6 and 3θ_0 noncritical. Let 1/8 < s ≤ 1/6, r_n = (n+1)^{−s}, c_0 > 0 small, α_n = 2c_0r_ncos(θ_0n), α'_n = α_n − c_0³r_n³cos(3θ_0n)/(2sin²θ_0). Then α satisfies (1.2) but Λ_A(J(α)) = ∞; Λ_A(J(α')) < ∞ but P_A(S)α' ∉ ℓ².
(b) Let μ(2) = 2, let x_0 be a zero of multiplicity 4 or 6, and 2θ_0 noncritical. With b_n, c_n as in Theorem 2 (b_0, c_0 small), α_n = b_n + 2c_ncos(θ_0n), α''_n = α_n − b_nc_n²cos(2θ_0n)/sin²(θ_0/2): α satisfies (1.2) but Λ_A(J(α)) = ∞; Λ_A(J(α'')) < ∞ but P_A(S)α'' ∉ ℓ².

(Not claimed: the statement of Theorem 3 for general real α → 0.)
