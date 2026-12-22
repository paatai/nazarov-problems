Curated by Paata Ivanisvili

# SKETCH, Problem 8 of Busemann and Petty (N113) in small dimensions, 4 ≤ n ≤ 8. Started 22 December 2026, 10:26 PT

Notation: E = mean over S^{n−1}, ρ radial function, z = ρ^{n−1}, normalised by E z = 1, a = A_K/κ_{n−1} = R z (R = mean over great subspheres), V = S(K)/(nκ_n), D = V−1, v = (Eρⁿ)^{(n−1)/n},
J = log E a^{n+1} − ((n+1)/n) log E aⁿ. A solution satisfies log V ≤ log v + J in every position.

## 1. General form of the lemmas (all proved, isotropic position), λ = Eρ^{n+2}/Eρⁿ ≥ 1
1. r² = 3λ/(n+2) ≤ h², ρ² ≤ (n+1)λ/2; a ≤ M_n·Eρⁿ/√λ, M_n = (κ_n/κ_{n−1})·n/√(2(n+1)) (1.490, 1.540, 1.574, 1.600, 1.620 for n = 4…8, < √π always). (ρ^{n+2})_2 = 0.
2. *New constraints from convexity.* The 1-D marginals f have f^{1/(n−1)} concave. For p > 2 the p-th moment is at most, for 0 < p < 2 at least, the one of the cone with the same second moment.
   Averaging over directions: Eρ^{n+p}/Eρⁿ ≤ c_p λ^{p/2} (p > 2), ≥ (p < 2); for example Eρ^{n+4}/Eρⁿ ≤ (2(n+1)/(n+3))·λ².
3. D ≥ E|∇ω(ρ)|², ω'(x)² = r x^{n−3}/(r+x); eigenvalues 2n and 4(n+2) on even functions.
4. J ≤ E G(a), G(a) = a^{n+1} − ((n+1)/n)aⁿ + 1/n = (a−1)²·(1/n)Σ_{j=1}^n j a^{j−1}.
5. Far points in L¹–L^∞: ‖(g₁+g₂)_2‖ ≤ ‖g₁‖₂ + √d₂·E|g₂|, d₂ = (n−1)(n+2)/2.

## 2. Status of the distribution method (10:58 PT)
After 1.1–1.5 everything is a linear program for the law of ρ on [r, ρ_max], for each λ.
* **n = 4: it closes** (floating point): with parameters that depend on λ the minimum is positive for all λ in [1.01, 1.7], at least 0.2·sup E(ρ−1)². Rigorous version (dual certificates in ball arithmetic) is being written.
* **n ≥ 5: it does not close**, not even with the ideal constant (n+1)/2 in J ≤ C·Var a. The volume term and the degree-2 part at far points are too large in L². So n ≥ 5 needs another idea.

## 3. Ideas for n ≥ 5 (and perhaps all n); each line is elementary and checked on paper
* (a) P(u) = |K|u^⊥|/κ_{n−1} ≥ a(u), and E P = V by Cauchy's formula. So **D = E(P − a), P − a ≥ 0.**
* (b) For a solution dS_K = const·a^{n+1}du, so P = V·T b with b = a^{n+1}/E a^{n+1} and T the normalised cosine transform. In the position of minimal surface area S_K is isotropic and P ≤ V/(√n γ_n) ≤ 1.2534·V
  (γ_n = E|⟨u,e⟩|). Hence a ≤ Γ_n V with Γ_n = 1/(√n γ_n) = 1.178, 1.193, 1.202, 1.210, 1.215 for n = 4…8.
* (c) One-sided bound: if x = a/(Γ_nV) ≤ 1 and η = E(1−x) = 1−1/(Γ_nV), then to first order J ≤ j_n·η with j_n = max_α (1+α+…+α^{n−1}−nαⁿ)/n = 0.414 (n = 4), 0.352 (n = 8), → 0.298. No bound of the form C·Var a is
  needed. So for D ≥ about 0.4–0.5 there is a contradiction as soon as log v ≤ θ log V with θ ≈ 1/2.
* (d) log v against log V: isoperimetric inequality on RP^{n−1} (even functions). Level sets of even functions have at least 2^{1/(n−1)} times the perimeter of a cap of the same measure; this gives
  v ≤ E z(1+T²/μ²)^{1/2}, T = |∇log ρ|, μ = 2^{1/(n−1)}. Second order at the ball: log v = ((n−1)/(2n))·log V for degree 2, ((n−1)/(4(n+2))) for degree 4.
* (e) Identity for solutions: (isoperimetric deficit) + (Urysohn deficit) = −log(1+Cov(h/Eh, b)). For degree 4 the right side is negative.
