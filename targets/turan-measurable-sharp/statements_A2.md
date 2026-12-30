Curated by Paata Ivanisvili

# Statements A2: frequencies in an arithmetic progression, all measurable sets, constant 4

Statements only. Prove or refute each of them from this file alone.

## Setting and notation

I ⊂ ℝ is a bounded interval, E ⊂ I is Lebesgue measurable, |·| is Lebesgue measure, |E| > 0. sup_E|p| is the supremum over the points of E.

## Claims

**Theorem P.** Let N ≥ 1, a ∈ ℝ, h > 0, let P be an algebraic polynomial with complex coefficients of degree ≤ N and p(t) = e^{iat}P(e^{iht}), t ∈ ℝ. Then for every bounded interval I and every measurable E ⊂ I with |E| > 0

  sup_I|p| ≤ (4|I|/|E|)^N sup_E|p|.

No relation between |I| and the period 2π/h is assumed. No smaller absolute constant than 4 is possible (for all N, h, I, E).

**Theorem P′.** Let N ≥ 1, let I be a bounded interval and p(t) = Π_{k=1}^N(a_k + b_ke^{ih_kt}) with a_k, b_k ∈ ℂ and 0 < h_k ≤ 2/|I| (the h_k may be different). Then for every measurable E ⊂ I with |E| > 0

  sup_I|p| ≤ (4|I|/|E|)^N sup_E|p|.

**Example (a natural stronger statement is false).** For δ ∈ (0, 1) let E_δ = [0, δ/2] ∪ [1 − δ/2, 1], let χ: [0, δ] → E_δ be the monotone measure preserving map and μ_δ the image under χ of the arcsine law dx/(π(x(δ − x))^{1/2}) of [0, δ]. Then for p(t) = sin πt

  lim_{δ→0} [ log sup_{[0,1]}|p| − ∫log|p| dμ_δ − log(4/δ) ] = 4G/π − log π > 0.02,  G = Σ_{k≥0}(−1)^k/(2k+1)².

**Proposition 2.** For N ≥ 1 let A_N be the smallest number such that sup_I|p| ≤ (A_N|I|/|E|)^N sup_E|p| for all p(t) = Σ_{j=0}^Nc_je^{iλ_jt} (c_j ∈ ℂ, λ_j ∈ ℝ), all bounded intervals I and all measurable E ⊂ I, |E| > 0 (it is finite by Nazarov's theorem). Let p be such a sum, I = [0, T], E ⊂ I, s = sup_E|p|^{1/N}, sup_I|p| = 1.
(i) If 0 ≤ ε < 1 and |E| ≥ (1 − ε)A_NTs > 0, then sup_J|p|^{1/N} ≤ |J|/((1 − ε)T) for every bounded interval J ⊃ E.
(ii) If |E| = A_NTs > 0, |p(0)| = 1 and inf E > 0, then |p(t)| ≤ (1 − t/T)^N for all t < inf E, (log|p|)′(0) = −N/T, and |p| < 1 on (0, T).

## Black boxes that may be used

1. Pólya: |{t ∈ ℝ : |q(t)| ≤ c}| ≤ 4(c/2)^{1/m} for q(t) = Π_{k=1}^m(t − x_k), x_k real.
2. S. Tikhonov, P. Yuditskii, *Sharp Remez inequality*, Constr. Approx. 52 (2020), 233–246, Theorem 1.2: if P is a polynomial of degree N with |P| ≤ 1 on a subset of the unit circle of measure ≥ 2π − s, 0 < s < 2π, then |P| ≤ T_N(1/cos(s/4)) on the unit circle, T_N the Chebyshev polynomial.

## Not claimed

* Nothing for real frequencies that do not lie in one arithmetic progression with n terms (except the products of Theorem P′).
* No sharp constant for a given N or a given ratio |E|/|I|.
