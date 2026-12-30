Curated by Paata Ivanisvili

# N091, second round: statements for a blind reconstruction (level 1)

Fields: f_n = random spherical harmonic of degree n on S², covariance P_n(cos Θ); F = random plane wave, covariance J₀(|x−y|). N_R(f_n) = number of components of {f_n = 0} of diameter ≥ R/n; N(f_n) = number of all components; N_R(T;F) = number of components of {F = 0} in {|x| < T} of diameter ≥ R. For a zero saddle x (value 0, gradient 0; law: Gaussian conditioning, weight |det∇²|) let π₄^{(n)}(r), π₄^F(r) be the probability that no two of the four sectors at x are joined, in the set of their sign, within the distance r/n (for F: r).

**A.** Let n be even. Then f_n is a function on the projective plane, and exactly one of {f_n > 0}, {f_n < 0} contains a non-contractible loop; T(f_n) = ±1 is its sign. Let f′ be an independent copy, f_t = cos t f_n+sin t f′, L_n = mean number of sign changes of T(f_t), 0 ≤ t ≤ π. *Known (may be used):* sign changes occur only at zero saddles at which no two sectors are joined at all; 2L_n ≤ (n−1)(n+2)π₄^{(n)}(r) for every r; L_n ≥ 1. *Claim A1:* L_n ≥ c(log n)^{1/2}. *Claim A2:* L_n ≤ C_εn^{3/2+ε} for every ε > 0.

**B.** *Known (may be used):* π₄^{(n)}(r) ≥ 2/((n−1)(n+2)) for even n and all r; for 1 ≤ R ≤ cn there is a nodal component of diameter ≥ R/n with probability ≥ ½. *Claim B1:* for every δ > 0 there is c_δ > 0 with π₄^F(R) ≥ c_δR^{−5−δ} for R ≥ 1. *Claim B2:* for every δ > 0 there is c_δ > 0 with E N_R(f_n) ≥ c_δn²R^{−7−δ} for all n ≥ 1, 1 ≤ R ≤ cn, and E N_R(T;F) ≥ c_δT²R^{−7−δ} for R ≥ 1, T ≥ T₀(R).

**C.** *Claim C1:* for every ε > 0 there are c_ε > 0 and n₀(ε) with Var N(f_n) ≥ c_εn^{2−ε}/max{1, max_{1≤L≤κ₀n}L·π₄^{(n)}(L)²} for n ≥ n₀(ε), κ₀ = 1/10. *Claim C2:* let X_R be the number of components of {f_n > 0}∩{Θ(o,·) ≤ R/n} that meet both circles Θ(o,·) = R/(2n) and = R/n. If for every ε > 0 E X_R² ≤ R^ε for R₀(ε) ≤ R ≤ κ₀n/2, uniformly in n, then for every ε > 0 and large R ≤ cn: π₄^{(n)}(R) ≤ R^{−1/2+ε}, Var N(f_n) ≥ n^{2−ε}, E N_R(f_n) ≤ n²R^{−2+ε}.

Constants without a value are not claimed. Published theorems may be used with exact citation.
