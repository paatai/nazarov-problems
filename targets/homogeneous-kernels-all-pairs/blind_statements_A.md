Curated by Paata Ivanisvili

# Statements only: homogeneous Calderón–Zygmund operators of non-integer dimension and the Wolff energy (problem N056)

Level 1: definitions, statements, and the results that may be used without proof. No hint of the proof. (Level 2: `blind_hints_A.md`; open it only when you are stuck, and say so in your report.)

## 1. Definitions

d ≥ 2 is an integer, S = S^{d−1}, 1 < s < d is real. "Measure" means non-negative Borel measure on ℝ^d, finite on bounded sets. B(x,r) is the open ball, θ_μ(x,r) = μ(B(x,r))r^{−s}. μ has *growth* Λ if θ_μ(x,r) ≤ Λ for all x ∈ ℝ^d and r > 0. Cubes have sides parallel to the axes.

*Wolff energy* of a cube Q: W₂(μ,Q) = ∫_Q∫_0^∞θ_{μ|Q}(x,r)²(dr/r)dμ(x), where μ|_Q is the restriction of μ to Q.

A *homogeneous kernel* is K(u) = Ω(u/|u|)|u|^{−s}, u ≠ 0, with Ω ∈ C¹(S) real and odd. It is *normalized* if |K(u)| ≤ |u|^{−s} and |∇K(u)| ≤ |u|^{−s−1} for u ≠ 0. For a finite measure ν and ε > 0, T_{K,ε}ν(x) = ∫_{|x−y|>ε}K(x−y)dν(y). T_K is *bounded on L²(μ)* with constant A if ‖T_{K,ε}(fμ)‖_{L²(μ)} ≤ A‖f‖_{L²(μ)} for all ε > 0 and all f ∈ L²(μ) with bounded support.

(Y_{lm})_m is a real orthonormal basis of the spherical harmonics of degree l on S, and K_{lm}(u) = Y_{lm}(u/|u|)|u|^{−s}. For odd l these are homogeneous kernels.

## 2. Statements to be proved

**Theorem 1.** Let s ∈ (1,d) not be an integer, and let μ be a non-atomic measure. Suppose that T_K is bounded on L²(μ) with one constant A for every normalized homogeneous kernel K. Then W₂(μ,Q) ≤ CA²μ(Q) for every cube Q, where C depends only on d and s.

**Theorem 2.** Let s ∈ (1,d) not be an integer. There is an integer D = D(d,s) ≥ 1 such that the following holds. If μ is non-atomic and the operators T_{K_{lm}} with odd l ≤ D are bounded on L²(μ), then W₂(μ,Q) ≤ C'μ(Q) for every cube Q, where C' depends only on d, s and the norms of these operators.
(No value of D is claimed. The converse, that the Wolff energy condition for all cubes gives the boundedness of all s-dimensional operators with smooth odd kernels, is known: Jaye–Nazarov, arXiv:1604.02014, Theorem 1.1. It need not be proved.)

**Proposition 4.** Let 1 < s < d be real (integers are allowed) and δ₀ = d−s. For a = (a₁,a₂,a₃) with a_j ∈ (0,δ₀/2) and a₁+a₂+a₃ = δ₀ let S_a(P,Q,R) = Σ_πP^{−a_{π(1)}}Q^{−a_{π(2)}}R^{−a_{π(3)}}, sum over the distinct permutations of a. Let Φ = Σ_aκ_aS_a be a finite real linear combination, and for l = 0,1,2,… and τ ∈ ℝ

  ψ̂_l(τ) = ∫_ℝ∫_SΦ(e^t,e^{−t},2cosh t−2ω·e)P_l(ω·e)e^{−iτt}dσ(ω)dt,

where e ∈ S is fixed, σ is the surface measure and P_l is the Gegenbauer polynomial of degree l for ℝ^d with P_l(1) = 1. (The integrals converge absolutely; this is part of the import (N1).) If ψ̂_l(τ) ≥ 0 for all l ≥ 0 and all real τ, and ψ̂_l(0) = 0 for every odd l, then Φ = 0.

## 3. Results that may be used without proof

Notation for distinct points x,y,z: p = |x−y|, q = |x−z|, r = |y−z|; for each vertex v of the triangle ℓ_v, ℓ'_v are the two sides at v and θ_v is the angle at v. For a real number σ ∈ (1,d) let K_σ(u) = u|u|^{−σ−1} and

  B^(σ)_x(y,z) = p^{−σ−1}(r^{1−σ}−q^{1−σ})+q^{−σ−1}(r^{1−σ}−p^{1−σ})+(σ−1)[K_σ(y−x)·K_σ(y−z)+K_σ(z−x)·K_σ(z−y)].

- **(I1)** B^(σ)_x(y,z) = B^(σ)_x(z,y), and B^(σ)_x(y,z)+B^(σ)_y(x,z)+B^(σ)_z(x,y) = 2(σ−1)Σ_v(ℓ_vℓ'_v)^{−σ}cos θ_v.
- **(I2)** |B^(σ)_x(y,z)| ≤ Cp^{−σ−1}r^{1−σ} if 1/e ≤ p/q ≤ e, and |B^(σ)_x(y,z)| ≤ C(pq)^{−σ}min(p/q,q/p) otherwise; C = C(d,σ).
- **(I3)** Let 1 < σ ≤ 3 and d > σ. There are continuous, bounded, even functions b_l^(σ) on ℝ, l = 0,1,2,…, such that for every x ∈ ℝ^d and every real ρ ∈ L¹∩L^∞(ℝ^d), with dλ = ρdy, the integral on the left converges absolutely and
  ∬B^(σ)_x(y,z)dλ(y)dλ(z) = Σ_{l,m}∫_ℝb_l^(σ)(τ)|∫|y−x|^{−σ−iτ}Y_{lm}((y−x)/|y−x|)dλ(y)|²dτ.
  Moreover b_l^(σ)(τ) > 0 for τ ≠ 0, and with numbers c_l > 0: b_l^(σ)(τ) ≥ c_l|τ|^{−(d+1−σ)} for |τ| ≥ 1; for |τ| ≤ 1, b_1^(σ)(τ) ≥ c_1 and b_l^(σ)(τ) ≥ c_lτ² for l ≠ 1. (For σ > 3 this is false in general, if d is large.)
- **(I4)** If μ is non-atomic and the d operators with the kernels u_j|u|^{−s−1}, j = 1,…,d, are bounded on L²(μ) with constant A, then μ has growth C(d,s)A.
- **(I5)** Let s ∈ (1,d) not be an integer. There are N ≥ 2, functions φ_1,…,φ_N ∈ C_c^∞(0,∞) and real spherical harmonics Y_1,…,Y_N of degrees l_1,…,l_N, with ∫_0^∞φ_j(t)t^{s−1}dt = 0 whenever l_j ≠ 1, and a constant C, all depending only on d and s, such that for every finite measure ν with growth 1 and every δ > 0
  W_δ(ν) ≤ 2(log N)ν(ℝ^d)+CΣ_{j≤N}∫∫_δ^∞|V_t^jν(x)|²(dt/t)dν(x),
  where W_δ(ν) = ∫∫_δ^∞θ_ν(x,r)²(dr/r)dν(x) and V_t^jν(x) = t^{−s}∫φ_j(|y−x|/t)Y_j((y−x)/|y−x|)dν(y).
- **(N1)** (for Proposition 4) The function ψ(t,c) = Φ(e^t,e^{−t},2cosh t−2c), c = ω·e, is in L¹(ℝ×S).
- **(N2)** (for Proposition 4) Let β(t,c) be even in t, continuous except at (t,c) = (0,1), with |β(t,c)| ≤ C(1+(2cosh t−2c)^{(1−s)/2}) for |t| ≤ 1 and |β(t,c)| ≤ Ce^{−|t|} for |t| ≥ 1, and let its transforms β̂_l(τ) = ∫_ℝ∫_Sβ(t,ω·e)P_l(ω·e)e^{−iτt}dσ(ω)dt be ≥ 0 for all l and τ. If ψ̂_l ≥ 0 for all l, then βψ ∈ L¹(ℝ×S) and ∫∫βψdσdt = (2π|S|)^{−1}Σ_lN(l)∫_ℝβ̂_l(τ)ψ̂_l(τ)dτ, where N(l) is the dimension of the space of spherical harmonics of degree l; all terms are ≥ 0. For β(t,c) = B^(σ)_0(y,z)(|y||z|)^σ, t = log(|y|/|z|), c = ω·ω' (y = |y|ω, z = |z|ω'), one has β̂_l = 2πb_l^(σ).

Textbook facts (Funk–Hecke formula, expansion of smooth functions into spherical harmonics, Schur product theorem, Plancherel, Weierstrass approximation) may be used.

## 4. Not claimed

Integer s in Theorems 1 and 2; the Riesz kernel alone; a value of D(d,s); uniformity of C as s approaches an integer.
