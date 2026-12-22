Curated by Paata Ivanisvili

# Statements for a blind check: Jacobi matrices and a weight with one zero of multiplicity 4 at an edge

Problem N149 (Jacobi counterpart of Simon's higher-order Szegő conjecture; source: F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, *On generalized sum rules for Jacobi matrices*, IMRN 2005, no. 3, 155–186, arXiv:math/0311469v3, quoted as [NPVY]).

## Definitions

- J is a half-line Jacobi matrix, Je_n = p_ne_{n−1} + q_ne_n + p_{n+1}e_{n+1} (n ≥ 1), Je_0 = q_0e_0 + p_1e_1, bounded, p_n > 0, q_n ∈ ℝ. J_0 is the free matrix (p ≡ 1, q ≡ 0). The perturbation is coded in one real sequence x = dj on ℤ: x_{2n} = 2(p_n − 1) (n ≥ 1), x_{2n+1} = q_n (n ≥ 0), x_j = 0 for j ≤ 0. (Sx)_j = x_{j+1}.
- 𝒥 is the class of J whose spectrum is [−2,2] ∪ X, X ⊂ ℝ∖[−2,2] discrete with ±2 as only possible accumulation points. (If x_j → 0, then J ∈ 𝒥.)
- For a polynomial A ≥ 0 on ℝ, A ≢ 0, and J ∈ 𝒥 with spectral measure σ of e_0,
  Λ_A(J) = Σ_{y∈X}F_A(y) + (1/2π)∫_{−2}^2 log(√(4−y²)/(2πσ'_{ac}(y))) A(y)√(4−y²)dy ∈ (−∞,∞], F_A(y) = |∫_{±2}^y A(t)√(t²−4)dt|.
- For finitely supported real sequences x on ℤ with x_{2n} > −2, J = J_0 + x denotes the two-sided matrix with p_n = 1 + x_{2n}/2, q_n = x_{2n+1} (n ∈ ℤ), and for A(x) = (2−x)^4
  H(x) := −s_0Σ_n log p_n − ½Σ_{k=1}^6(s_k/k) tr(T_k(J) − T_k(J_0)), T_k(2cos φ) = 2cos kφ, 4sin²φ (2−2cos φ)^4 = Σ_{k=0}^6s_kcos kφ, i.e. (s_0,…,s_6) = (84, −96, −30, 80, −52, 16, −2);
  Q(x) := ½Σ_{j∈ℤ}|((S−1)^4x)_j|².
- For real V ∈ C_c^∞(ℝ): 𝓗(V) := ∫[V''''² − 18VV'''² + 20V''³ + 126V²V''² − 35V'⁴ − 420V³V'² + 42V⁶]dt.

## Theorem 1 (a priori class ℓ⁶)

Let A ≥ 0 on ℝ be a polynomial whose only zero in [−2,2] is the point 2, with multiplicity exactly 4. Let J be a half-line Jacobi matrix with dj ∈ ℓ⁶. Then

  Λ_A(J) < ∞ ⟺ (S−1)⁴dj ∈ ℓ²(ℤ).

In particular, (S−1)⁴dj ∈ ℓ² and dj ∈ ℓ⁶ together imply Λ_A(J) < ∞. If instead the only zero of A in [−2,2] is −2, with multiplicity exactly 4, the same holds with (S+1)⁴ in place of (S−1)⁴.

## Proposition 1 (two-sided estimate)

There are constants C, δ > 0 such that for all finitely supported real x on ℤ with ‖x‖_∞ ≤ δ

  ½Q(x) − C‖x‖_6⁶ ≤ H(x) ≤ 2Q(x) + C‖x‖_6⁶.

## Theorem 2 (slow waves and the KdV energy)

Let U ∈ C_c^∞(ℝ) be real, and for ε > 0 let x^ε_j := ε²U(εj) − (−1)^jε⁶U'(εj)²/32, y^ε_j := ε²U(εj), j ∈ ℤ. Then as ε ↓ 0

  ε^{−11}H(x^ε) → 2𝓗(U/2), ε^{−11}H(y^ε) → 2𝓗(U/2) + ⅛∫U'⁴dt.

𝓗 is a conserved quantity of the KdV equation V_t + V_{xxx} + 6VV_x = 0 (for Schwartz solutions), and 𝓗(V) ≥ 0 for every V ∈ C_c^∞(ℝ).

## Theorem 3 (what the remaining implication requires)

If inf{𝓗(V)/∫V⁶ : V ∈ C_c^∞(ℝ), V ≢ 0} = 0, then for A(x) = (2−x)⁴ there is a half-line Jacobi matrix J with dj_j → 0, Λ_A(J) < ∞ and dj ∉ ℓ⁶.

So, for this weight, the implication "Λ_A(J) < ∞ ⟹ dj ∈ ℓ⁶" can hold only if there is c > 0 with 𝓗(V) ≥ c∫V⁶ for all V ∈ C_c^∞(ℝ).

## What may be used without proof

[NPVY, Theorem 1.4 and Corollary 2.3] (the general sum rule Λ_A(J) = Σ_kh_k(J), and lower semicontinuity under truncation); the comparison Λ_A(J) < ∞ ⟹ Λ_B(J) < ∞ for polynomials A, B ≥ 0 with B ≤ CA on a neighbourhood of [−2,2] and J ∈ 𝒥 (a consequence of the definition of Λ); the two-sided sum rule for finite perturbations, which gives H(x) ≥ 0 for finitely supported x (this is standard; it is contained in the case A = (2−x)⁴ of the source's finite-perturbation sum rule); the quadratic part of H is Q; the Gagliardo–Nirenberg inequality ‖∂^af‖_{L^p(ℝ)} ≤ C‖∂⁴f‖_{L²}^{a/4}‖f‖_{L⁶}^{1−a/4}, 1/p = a/8 + (1−a/4)/6, 0 ≤ a ≤ 4 (L. Nirenberg 1959); Poisson summation; exact computer algebra for finitely many Taylor coefficients (state what is computed).

## Not claimed

The implication Λ_A(J) < ∞ ⟹ dj ∈ ℓ⁶ (the full characterization "Λ_A(J) < ∞ ⟺ (S−1)⁴dj ∈ ℓ² and dj ∈ ℓ⁶"); zeros at both edges; interior zeros; the coercivity of 𝓗.
