Curated by Paata Ivanisvili

# N149, `targets/jacobi-higher-order-general/`: statements of the third result (A3) for a blind reconstruction (constructor A, 22 December 2026)

Definitions and statements only; hints are in `blind_hints_A3.md`. The result may use the audited `constructor_A2.md`, but a reader may also prove everything from the facts in Section 3.

## 1. Definitions

*Circle.* θ_1,…,θ_K ∈ ℝ/2πℤ distinct, K ≥ 1, m_k ∈ ℕ arbitrary, W(θ) = ∏_k(1−cos(θ−θ_k))^{m_k}, w_k = e^{−iθ_k}. μ is a probability measure on the unit circle with infinite support, w the density of its absolutely continuous part with respect to dθ/2π, α = (α_n)_{n≥0} (complex, |α_n| < 1) its Verblunsky coefficients (the Schur parameters of its Schur function f_0, w = (1−|f_0|²)/|1−zf_0|² a.e.). Sequences on ℕ_0 are extended by 0 to ℤ, (Sα)_n = α_{n+1}.

*Line.* Half-line Jacobi matrices Je_n = p_ne_{n−1}+q_ne_n+p_{n+1}e_{n+1}, p_n > 0. 𝒥 is the class of bounded J with spectrum [−2,2] ∪ X, X accumulating only at ±2 (eigenvalues outside [−2,2] allowed). For a polynomial A ≥ 0
Λ_A(J) = Σ_{x∈X}F_A(x)+(1/2π)∫_{−2}^2log[√(4−x²)/(2πσ'_ac(x))]A(x)√(4−x²)dx, F_A(x) = |∫_{±2}^xA(t)√(t²−4)dt| for ±x > 2,
σ the spectral measure of e_0. dj is the real sequence x_{2n} = 2(p_n−1) (n ≥ 1), x_{2n+1} = q_n (n ≥ 0), x_j = 0 for j ≤ 0.
Let A(±2) ≠ 0, and let the zeros of A in [−2,2] be 2cos θ_k, 0 < θ_k < π, 1 ≤ k ≤ K, K ≥ 1, with multiplicities 2m_k, m_k ∈ ℕ arbitrary. Ω = {±θ_1,…,±θ_K}, m_{±θ_k} = m_k, M = max m_k, b_A(z) = ∏_{ω∈Ω}(z−e^{iω})^{m_ω}, b_{≥2}(z) = ∏_{ω∈Ω, m_ω≥2}(z−e^{iω})^{m_ω} (empty product 1).
s(φ) = e^{−iφ}−e^{−3iφ}. R(z) = Σ_kρ_kz^k is a Laurent polynomial with real coefficients such that R(e^{i(ω+ξ)})s(ω+ξ) = 1+O(|ξ|^M) as ξ → 0 for every ω ∈ Ω (such R exist). For a real sequence x let u_j = Σ_kρ_kx_{j+k} and
Q(x)_j = −u_{j−2}²−¼(u_{j−1}+u_{j−3})² for even j, Q(x)_j = −u_{j−2}(u_{j−1}+u_{j−3}) for odd j.

## 2. Statements

**Theorem E.** Let α ∈ ℓ⁶. Then the following are equivalent: (i) ∫W log w dθ/2π > −∞; (ii) ∏_k(S−w_k)^{m_k}α ∈ ℓ² and ∏_{k: m_k≥2}(S−w_k)^{m_k}α ∈ ℓ⁴; (iii) α = Σ_kβ^{(k)} with (S−w_k)^{m_k}β^{(k)} ∈ ℓ² and β^{(k)} ∈ ℓ^{2m_k+2} for all k.

**Theorem F.** Let dj ∈ ℓ⁶ (then J ∈ 𝒥). Then Λ_A(J) < ∞ if and only if b_A(S)(dj−Q(dj)) ∈ ℓ² and b_{≥2}(S)(dj−Q(dj)) ∈ ℓ⁴.

**Sharpness.** In Theorem E the assumption α ∈ ℓ⁶ cannot be replaced by α ∈ ⋂_{p>6}ℓ^p. Example: a polynomial A ≥ 0 with a zero of multiplicity ≥ 6 at √2 and A(−√2) ≠ 0, the weight A(2cos θ)sin²θ (comparable with a product W as above) and α_n = 2c_0(n+1)^{−1/6}cos(πn/4), c_0 > 0 small: (iii) holds, (i) fails. (May be quoted from Theorem 10(a) of the sheet of N149.)

**Lemma (not used in the theorems).** For q ∈ H³(ℝ;ℂ), ρ = |q|²:
∫[|q'''|²+12ρ|q''|²−5|q'|⁴+6Re(q̄q̄''q'²)+2Re(q̄²q''²)+70ρ(Re q̄q')²+30ρ(Im q̄q')²+5ρ⁴]dt ≥ 0.16∫(|q'''|²+|q|⁸)dt.

## 3. Facts that may be used without proof

1. Szegő's and Geronimus' theorems; 1−|f_n|² = (1−|α_n|²)(1−|f_{n+1}|²)/|1+\bar α_nzf_{n+1}|² for the Schur functions f_n of α_n, α_{n+1}, ….
2. (Sum rule for finite perturbations.) For a finitely supported real x on ℤ with x_{2n} > −2 let J_0+x be the two-sided matrix with p_n = 1+x_{2n}/2, q_n = x_{2n+1}, and H_A(x) = Σ_n[Φ_A(J_0+x)−Φ_A(J_0)]_{nn}−a_0Σ_nlog p_n, Φ_A'(z) = zA(z)−(1/π)∫_{−2}^2(A(t)−A(z))/(t−z)√(4−t²)dt, a_0 = (1/π)∫_{−2}^2A√(4−t²)dt. Then H_A(x) = (1/2π)∫_{−π}^πA(2cos φ)4sin²φ log|𝔞(e^{iφ})|dφ+(nonnegative terms from the zeros of 𝔞 in the open disc), 𝔞 the transmission-type coefficient of J_0+x; the quadratic part of H_A at 0 is ½⟨A(J_0)x,x⟩.
3. (Geronimus relations.) For real α ∈ ℓ¹(ℤ), ‖α‖_∞ ≤ ½, let Γ(α)_{2m} = 2{[(1−α_{2m−3})(1−α_{2m−2}²)(1+α_{2m−1})]^{1/2}−1}, Γ(α)_{2m+1} = (1−α_{2m−1})α_{2m}−(1+α_{2m−1})α_{2m−2}. If ‖Γ(α)‖_∞ < 1, then H_A(Γ(α)) = ½∫4sin²θA(2cos θ)log(1+|φ_{−∞}|²)dθ/2π, where φ_{−∞} is the off-diagonal entry of the product of the normalized Szegő transfer matrices of α.
4. (Truncation; Nazarov–Peherstorfer–Volberg–Yuditskii.) If p_n → 1, q_n → 0, n_0 ≥ 1 and x^{(n)} = dj on [2n_0,2n), 0 elsewhere, then Λ_A(J) < ∞ if and only if sup_nH_A(x^{(n)}) < ∞.
5. (Gagliardo–Nirenberg.) If u ∈ L⁶(ℝ), u^{(m)} ∈ L²(ℝ), 0 ≤ j < m, j/m ≤ θ < 1, 1/p = j+θ(½−m)+(1−θ)/6 > 0, then ‖u^{(j)}‖_p ≤ C‖u^{(m)}‖_2^θ‖u‖_6^{1−θ}.

## 4. Not claimed

Zeros of A at ±2; dj ∉ ℓ⁶ (for multiplicities ≥ 6 the natural class ℓ^{μ+2} needs cubic corrections); any statement about the energy H_6 beyond the lemma.
