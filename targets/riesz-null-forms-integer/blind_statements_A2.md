Curated by Paata Ivanisvili

# Statements only: limits of three-point forms for the s-Riesz transform (Theorems 4, 5, 6)

Level 1. Prove or refute the statements below from this file alone. No proof and no method is indicated here. The numbering continues that of `blind_statements_A.md`.

## 1. Definitions

- d ≥ 2 is an integer, s is real, 1 < s < d. K(u) = u|u|^{−s−1} for u ∈ ℝ^d∖{0}. S^{d−1} is the unit sphere with surface measure σ, and (Y_{lm})_m is an orthonormal basis of the real spherical harmonics of degree l ≥ 0 in L²(S^{d−1}). P_l is the Gegenbauer polynomial of degree l for ℝ^d (zonal harmonics), normalized by P_l(1) = 1.
- For three distinct points x, y, z put P = |x−y|², Q = |x−z|², R = |y−z|². M and μ are the longest and the shortest of |x−y|, |x−z|, |y−z|. 𝒯 is the set of all triples (P,Q,R) that arise in this way (collinear points are allowed).
  p_s(P,Q,R) = K(x−y)·K(x−z)+K(y−x)·K(y−z)+K(z−x)·K(z−y), T_s(P,Q,R) = K(x−y)·K(x−z) (the first term).
- A **kernel of order s** is a continuous function B on 𝒯 with B(P,Q,R) = B(Q,P,R), homogeneous of degree −s in (P,Q,R). B_x(y,z) := B(P,Q,R).
- (A1) B(P,Q,R)+B(P,R,Q)+B(Q,R,P) = c_B p_s(P,Q,R) with a constant c_B > 0.
- (A2) |B(P,Q,R)| ≤ C M^{−s−1}μ^{1−s}.
- (A3) There are continuous, bounded, even functions b_l: ℝ → ℝ, l = 0,1,2,…, such that for every bounded real ρ with compact support in ℝ^d and every x ∈ ℝ^d
   ∬B_x(y,z)ρ(y)ρ(z)dydz = Σ_{l,m}∫_ℝb_l(τ)|∫|y−x|^{−s−iτ}Y_{lm}((y−x)/|y−x|)ρ(y)dy|²dτ (absolutely convergent),
  and there are constants c_l > 0, N_l > 0 with b_l(τ) ≥ c_lτ²(1+|τ|)^{−N_l} for all l and τ, and b_1(τ) ≥ c_1(1+|τ|)^{−N_1} for all τ.
- The pair (s,d) is **positive** if there is a kernel of order s with (A1), (A2), (A3).
- **Dual certificate.** Let δ := d−s. For a = (a₁,a₂,a₃) with a_j ∈ (0,δ/2) and a₁+a₂+a₃ = δ let S_a(P,Q,R) be the sum of P^{−a_{π(1)}}Q^{−a_{π(2)}}R^{−a_{π(3)}} over the distinct permutations of a. Let Φ be a finite real linear combination of functions S_a, and let e ∈ S^{d−1} be fixed. Put
   ψ̂_l(τ) = ∫_ℝ∫_{S^{d−1}} Φ(e^t, e^{−t}, 2cosh t−2ω·e)P_l(ω·e)e^{−iτt}dσ(ω)dt, l = 0,1,2,…, τ ∈ ℝ.
  Φ is a *dual certificate* for (s,d) if ψ̂_l(τ) ≥ 0 for all l and τ, ψ̂_l(τ) > 0 for some l and some τ ≠ 0, and ψ̂_1(0) = 0. It is *strict* if ψ̂_l(τ) > 0 for all (l,τ) ≠ (1,0).

## 2. Claims

**Theorem 4.** (i) If (s,d) has a dual certificate, then there is no kernel B of order s with (A1), (A2) and with a representation as in (A3) in which b_l ≥ 0 for all l and b_l(τ) > 0 for all l and all τ ≠ 0. In particular (s,d) is not positive.
(ii) If (s,d) has a strict dual certificate and B is a kernel of order s with (A1), with |B(P,Q,R)| ≤ C(Mμ)^{−s}, and with ∬B_x(y,z)ρ(y)ρ(z)dydz ≥ 0 for all x and all real ρ ∈ C_c^∞(ℝ^d∖{x}), then B = c_B T_s.

**Theorem 5.** Let (s₀,d₀) be a pair, and let (s,d) be a pair with s = s₀ and d ≥ d₀, or with s ≥ s₀+1 (s real) and d−s ≥ d₀−s₀.
(i) If (s₀,d₀) is not positive, then (s,d) is not positive.
(ii) If (s₀,d₀) has a strict dual certificate, then the conclusion of Theorem 4(ii) holds for (s,d): every kernel B of order s with (A1), |B| ≤ C(Mμ)^{−s} and with positive semi-definite forms as in Theorem 4(ii) is B = c_B T_s.

**Theorem 6.** The pairs (s,d) = (31,91), (61,97) and (101,202) have strict dual certificates. Consequently no pair (s,d) with s ≥ 62 and d−s ≥ 36, and no pair with s ≥ 32 and d−s ≥ 60, is positive; and there is no sequence of positive pairs (s_k,d_k) with s_k → ∞ and d_k−s_k → ∞.

## 3. What may be used as black boxes

- Theorem 3 of `blind_statements_A.md`: (i) if (s,d′) is positive and s < d < d′ (d an integer), then (s,d) is positive; (ii) if (s′,d′) is positive, d < d′ is an integer and 1 ≤ j ≤ d′−d is real with s′−j > 1, then (s′−j,d) is positive.
- Textbook facts: Funk–Hecke formula, Gegenbauer polynomials, Beta integrals, Gauss' formula for ₂F₁ at 1, Fourier and Mellin transform on ℝ, heat kernels, Bochner's theorem for the Gelfand pair (ℝ×SO(d), SO(d−1)), Sturm's theorem.
- A computer-assisted proof must use exact rational arithmetic and must say precisely what is verified and why it implies the claim.

## 4. Not claimed

- Nothing about the problems N037, N041, N045, N046, N050, N056 for the pairs of Theorem 6: only that kernels of this kind cannot prove them.
- Nothing about pairs not covered by Theorem 6.
