Curated by Paata Ivanisvili

# N149, `targets/jacobi-higher-order-general/`: statements of the second result for a blind reconstruction (constructor A, 22 December 2026)

Definitions and statements only; hints are in `blind_hints_A2.md`. The result is independent of `constructor_A.md`.

## 1. Definitions

*Circle.* θ_1,…,θ_K ∈ ℝ/2πℤ distinct, m_k ∈ {1,2}, W(θ) = ∏_k(1−cos(θ−θ_k))^{m_k}. μ is a probability measure on the unit circle with infinite support, w the density of its absolutely continuous part with respect to dθ/2π, α = (α_n)_{n≥0} (complex, |α_n| < 1) its Verblunsky coefficients, that is, the Schur parameters of its Schur function f_0, w = (1−|f_0|²)/|1−zf_0|² a.e. (Sα)_n = α_{n+1}.

*Line.* Half-line Jacobi matrices Je_n = p_ne_{n−1}+q_ne_n+p_{n+1}e_{n+1}, p_n > 0; J_0 is the free one. 𝒥: spectrum [−2,2] ∪ X, X accumulating only at ±2 (eigenvalues outside [−2,2] are allowed). For a polynomial A ≥ 0,
Λ_A(J) = Σ_{x∈X}F_A(x)+(1/2π)∫_{−2}^2log[√(4−x²)/(2πσ'_ac(x))]A(x)√(4−x²)dx, F_A(x) = |∫_{±2}^xA(t)√(t²−4)dt| for ±x > 2.
dj is the sequence x_{2n} = 2(p_n−1) (n ≥ 1), x_{2n+1} = q_n (n ≥ 0), x_j = 0 for j ≤ 0.
Let A(±2) ≠ 0, and let the zeros of A in [−2,2] be 2cos θ_k, 0 < θ_k < π, 1 ≤ k ≤ K (K ≥ 1), with multiplicities 2m_k, m_k ∈ {1,2}. Ω = {±θ_1,…,±θ_K}, m_{±θ_k} = m_k. For sequences ξ^{(ω)}, ω ∈ Ω, with ξ^{(−ω)} the complex conjugate of ξ^{(ω)}, put
B(ξ)_j = ⅛(Σ_{ω∈Ω}cot(ω/2)ξ^{(ω)}_j)²+⅛(−1)^j(Σ_{ω∈Ω}tan(ω/2)ξ^{(ω)}_j)² (a real sequence).
Let ℓ_ω, ω ∈ Ω, be polynomials with ℓ_ω(e^{iω'}) = 1 for ω' = ω and 0 for ω' ∈ Ω∖{ω}, the coefficients of ℓ_{−ω} being conjugate to those of ℓ_ω. For a real sequence x put B(x) = B((ℓ_ω(S)x)_{ω∈Ω}). b_A(z) = ∏_{ω∈Ω}(z−e^{iω})^{m_ω}, b_2(z) = ∏_{ω∈Ω,m_ω=2}(z−e^{iω})².

## 2. Statements

**Theorem C.** ∫W log w dθ/2π > −∞ if and only if there are sequences β^{(1)},…,β^{(K)} with α = Σ_kβ^{(k)}, (S−e^{−iθ_k})^{m_k}β^{(k)} ∈ ℓ² and β^{(k)} ∈ ℓ^{2m_k+2} for all k.

**Theorem D.** Let J ∈ 𝒥. Then Λ_A(J) < ∞ if and only if there are ξ^{(ω)}, ω ∈ Ω, as above with (S−e^{iω})^{m_ω}ξ^{(ω)} ∈ ℓ², ξ^{(ω)} ∈ ℓ^{2m_ω+2}, and ρ ∈ ℓ² such that dj = Σ_{ω∈Ω}ξ^{(ω)}+B(ξ)+ρ.

**Theorem D′.** Let J ∈ 𝒥. Then Λ_A(J) < ∞ if and only if dj ∈ ℓ⁶, b_A(S)(dj−B(dj)) ∈ ℓ² and b_2(S)(dj−B(dj)) ∈ ℓ⁴.

**Corollary 1.** For J with spectrum [−2,2] given by real Verblunsky coefficients through the Geronimus relations, and A as above, Λ_A(J) < ∞ if and only if α = Σβ^{(k)} as in Theorem C for the critical points ±θ_k (multiplicity m_k) and 0, π (multiplicity 1).

**Corollary 2.** Let 2c, |c| < 1, be the only zero of A in [−2,2], of multiplicity 4, and J ∈ 𝒥. Then Λ_A(J) < ∞ if and only if dj ∈ ℓ⁶ and y_{j+4}−4cy_{j+3}+(4c²+2)y_{j+2}−4cy_{j+1}+y_j ∈ ℓ², where
y_{2n} = 2(p_n−1)+(1+c²)(q_n−2c(p_n−1))²/(4(1−c²)²), y_{2n+1} = q_n+c(2(p_{n+1}−1)−cq_n)²/(2(1−c²)²).

## 3. Facts that may be used without proof

1. Rakhmanov: w > 0 a.e. ⟹ α_n → 0. Denisov: σ_ess(J) = [−2,2] and σ'_ac > 0 a.e. on [−2,2] ⟹ p_n → 1, q_n → 0. Szegő's and Geronimus' theorems, the step-by-step formula 1−|f_n|² = (1−|α_n|²)(1−|f_{n+1}|²)/|1+\bar α_nzf_{n+1}|².
2. (Finite perturbations.) For a finitely supported real x on ℤ with x_{2n} > −2, let J_0+x be the two-sided matrix with p_n = 1+x_{2n}/2, q_n = x_{2n+1}, and H_A(x) = Σ_n[Φ_A(J_0+x)−Φ_A(J_0)]_{nn}−a_0Σlog p_n, where Φ_A'(z) = zA(z)−(1/π)∫_{−2}^2(A(t)−A(z))/(t−z)√(4−t²)dt, a_0 = (1/π)∫_{−2}^2A√(4−x²)dx. Then H_A(x) = (1/2π)∫_{−π}^πA(2cos φ)4sin²φ log|𝔞(e^{iφ})|dφ+(sum of nonnegative terms over the zeros of 𝔞 in the open unit disc), where 𝔞 is analytic in the disc and u_n = 𝔞(ζ)ζ^{−n}+𝔟ζ^n near +∞ for the solution of (J_0+x)u = (ζ+ζ^{−1})u with u_n = ζ^{−n} near −∞. The quadratic part of H_A at 0 is ½⟨A(J_0)x,x⟩, A(J_0) being the convolution operator with the symbol A(2cos φ).
3. (Truncation; Nazarov–Peherstorfer–Volberg–Yuditskii.) If p_n → 1, q_n → 0, n_0 ≥ 1 and x^{(n)} = dj on [2n_0,2n), 0 elsewhere, then Λ_A(J) < ∞ if and only if sup_nH_A(x^{(n)}) < ∞.

## 4. Not claimed

Zeros at ±2; multiplicities larger than 4 (on the circle: m_k ≥ 3, where Theorem C is false in general).
