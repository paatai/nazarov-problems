Curated by Paata Ivanisvili

# Blind statements A (level 1): nodal domains of eigenfunctions of −Δ+V on the round sphere, V small

Written 21 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statements from this file alone, or refute them.

## 1. Setting and notation

- S² = {x ∈ ℝ³ : |x| = 1} with the round metric, σ = area measure (σ(S²) = 4π), Δ = Laplace–Beltrami operator with non-positive spectrum, so that the eigenvalues of −Δ are n(n+1), n = 0,1,2,…, with multiplicity 2n+1.
- V : S² → ℝ is a C^∞ function ("potential"), ‖V‖_∞ = max|V|. The operator −Δ+V is self-adjoint on L²(S²,σ) with discrete spectrum.
- For n > ‖V‖_∞ put I_n(V) = [n(n+1)−‖V‖_∞, n(n+1)+‖V‖_∞]. For these n the intervals are pairwise disjoint and each I_n(V) contains exactly 2n+1 eigenvalues of −Δ+V, counted with multiplicity (min–max principle). We call them the n-th cluster.
- For a real function φ ∈ C^∞(S²), φ ≢ 0: Z(φ) = {φ = 0} is the nodal set, D(φ) is the number of connected components of S² \ Z(φ) (nodal domains), N(φ) is the number of connected components of Z(φ).
- "C²-neighbourhood of V₀ in C^∞(S²;ℝ)" means a set that contains {V ∈ C^∞(S²;ℝ) : ‖V−V₀‖_{C²(S²)} < η} for some η > 0.
- For real numbers d₁ < d₂ < d₃ and ε let V_ε be the restriction to S² of the polynomial
  d₁x₁² + d₂x₂² + d₃x₃² + εx₁⁴.

## 2. Claims

**Theorem 1.** Let d₁ < d₂ < d₃ and δ > 0. There is ε₀ > 0, depending on d₁, d₂, d₃, δ, such that for every real ε with 0 < |ε| < ε₀ there are a number c > 0 and a C²-neighbourhood 𝒰 of V_ε in C^∞(S²;ℝ) with the following property.

For every V ∈ 𝒰 and every t > 0 there is n₀ = n₀(V,t) such that for every integer n ≥ n₀ at least c(2n+1) of the 2n+1 eigenvalues of −Δ+tV in the n-th cluster (counted with multiplicity) are *δ-poor*, where an eigenvalue λ of −Δ+tV is called δ-poor if

  D(φ) ≤ δ n² for every real eigenfunction φ ≢ 0 with −Δφ + tVφ = λφ.

(So c does not depend on V ∈ 𝒰, on t or on n. The potentials tV, t > 0 small, are arbitrarily small in every C^k-norm.)

**Corollary 2.** Let f_n be the Gaussian random spherical harmonic of degree n, and let a > 0 be the constant for which N(f_n)/n² → a in probability as n → ∞ (F. Nazarov, M. Sodin, Amer. J. Math. 131 (2009) 1337–1357, Theorem 1.1). There is a non-empty set 𝒱 ⊂ C^∞(S²;ℝ), open in the C²-topology, with t𝒱 ⊂ 𝒱 for all t > 0, such that for every V ∈ 𝒱, for every orthonormal basis (φ_j)_{j≥1} of L²(S²,σ) that consists of real eigenfunctions of −Δ+V, ordered such that the eigenvalues λ₁ ≤ λ₂ ≤ … are non-decreasing:

  liminf_{J→∞} (1/J)·#{ j ≤ J : N(φ_j) ≤ (2a/3) λ_j } > 0.

In particular N(φ_j) = (a+o(1))λ_j does not hold along any subsequence of j of density one.

## 3. Published results that may be used as black boxes

1. The standard semiclassical pseudodifferential calculus on compact manifolds (composition, commutators, L²-bounds, elliptic parametrices, functional calculus of −h²Δ, wave front sets, semiclassical measures, Egorov's theorem); for instance M. Zworski, *Semiclassical Analysis*, Graduate Studies in Mathematics 138, AMS 2012.
2. The averaging theorem for −Δ+V on S²: A. Weinstein, Duke Math. J. 44 (1977) 883–892; V. Guillemin, Adv. Math. 42 (1981) 248–282; Y. Colin de Verdière, Comment. Math. Helv. 54 (1979) 508–522; in the form of Y. Colin de Verdière, S. Vũ Ngọc, Ann. Sci. École Norm. Sup. (4) 36 (2003) 1–55, Theorem 3.2.
3. F. Macià, G. Rivière, Comm. Math. Phys. 345 (2016) 1019–1054, on semiclassical measures of eigenfunctions of Schrödinger operators on Zoll manifolds.
4. The Faber–Krahn inequality on S²: among all domains of given area the geodesic disc has the smallest first Dirichlet eigenvalue (E. Sperner, Math. Z. 134 (1973) 317–327; P. Bérard, D. Meyer, Ann. Sci. École Norm. Sup. (4) 15 (1982) 513–541).
5. The theorem of Nazarov and Sodin quoted in Corollary 2 (only for the existence of a > 0).

None of these has to be used.

## 4. Not claimed

- Nothing is claimed for all eigenvalues of a cluster, or for a proportion close to one.
- Nothing is claimed for all or for "almost all" potentials V; the statement concerns the open set in Theorem 1.
- Nothing is claimed about perturbations of the round metric.
- No value of ε₀, c, n₀ or of the size of 𝒰 is claimed, and no better bound than δn² (for instance o(n²) for one fixed V) is claimed.
- Nothing is claimed about Gaussian random combinations of the eigenfunctions of a cluster.
