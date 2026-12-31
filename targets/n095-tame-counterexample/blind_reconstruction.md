Curated by Paata Ivanisvili

# N095, tame ensembles in general: blind reconstruction (31 December 2026)

**Verdict: the claim is PROVED (complete proof below, no computer).** The construction works for all integers L, so "for all large L" has its full meaning. Two stronger forms are true as well (Remarks 1 and 2): the factor log L can be dropped, and for tame ensembles there is no rate at all. The claim says nothing about the trigonometric ensemble or Kostlan's ensemble themselves.

Read: `blind_statement.md` and [NS] = arXiv:1507.02017 (TeX file, June 2015: Section 1.2 with the definitions, Theorems 1 to 3, Section 2.1, the section on the manifold case, the remarks on (ρ4)). Not opened: the other file of this folder and `strict_old2_N095.md`. Begun 06:07 PT, finished 06:10 PT.

## Construction

Let 0 < ε < m. For L ∈ ℕ put n = ⌈L^{ε/m}⌉ and N = ⌊L/n⌋. Then n → ∞, n = o(L), and L − n < nN ≤ L, so **nN/L → 1**. Let g_n be the normalized trigonometric ensemble of degree n on 𝕋^m = ℝ^m/ℤ^m ([NS], Section 2.1), and

  f_L(x) = g_n(Nx), x ∈ 𝕋^m.

(f_L is a random trigonometric polynomial of degree ≤ L with frequencies in Nℤ^m only; it has the period 1/N.) Its covariance kernel is

  K_L(x,y) = (2n+1)^{−m} Σ_{|ν|_∞ ≤ n} e^{2πi Nν·(x−y)} = ∏_j D_n(N(x_j−y_j)), D_n(t) = (2n+1)^{−1} Σ_{|k| ≤ n} e^{2πikt}. (1)

## f_L is tame

First in the charts x ↦ a + x mod ℤ^m, |x|_∞ < 1/4, in which K_L has the form (1).

| Condition in [NS] | Check |
|---|---|
| Def. 1: continuous Gaussian functions, indexed by a countable set of L ≥ 1 that accumulates only at ∞ | trigonometric polynomials with independent centred Gaussian coefficients; L ∈ ℕ (always n ≤ L, so N ≥ 1) |
| Normalization K_L(x,x) = 1 | (1) with x = y |
| Def. 4, smoothness: limsup max_{\|α\|,\|β\| ≤ 2} sup L^{−\|α\|−\|β\|} \|∂_x^α ∂_y^β K_L\| < ∞ | K_L is C^∞, and by (1) the quantity is at most (2πnN/L)^{\|α\|+\|β\|} ≤ (2π)⁴, for all x, y |
| Def. 3, non-degeneracy: liminf inf_x det C_{x,L} > 0 | C_{x,L}(i,j) = L^{−2} ∂_{x_i}∂_{y_j}K_L\|_{y=x} = −(N/L)² D_n''(0) δ_ij = (4π²/3) · n(n+1)N²/L² · δ_ij ≥ (4π²/3)(nN/L)² δ_ij, and (nN/L)² → 1. It does not depend on x |
| Def. 5 (ii): translation-invariant limits of the scaled kernels | K_{x,L}(u,v) = ∏_j D_n(N(u_j−v_j)/L). With λ_k = kN/L the number D_n(Ns/L) is the mean of e^{2πiλ_k s} over 2n+1 equidistant points that fill [−1,1] (mesh N/L → 0, end points ±nN/L → ±1). So it tends to ½∫_{−1}^{1} e^{2πiλs}dλ = sin(2πs)/(2πs), locally uniformly in s. Hence K_{x,L}(u,v) → k(u−v) = ∏_j sin 2π(u_j−v_j)/(2π(u_j−v_j)) for **every** x (U' = U) |
| Def. 5 (iii): the limiting spectral measure has no atoms | ρ = normalized Lebesgue measure on [−1,1]^m |

The limit kernel is the one of the trigonometric ensemble ([NS], Section 2.1). So the local limiting function F is the same at every point.

*Every chart (definition of tame on manifolds).* Let π: U → 𝕋^m be a C² chart. Near each point it is ψ mod ℤ^m with a C² diffeomorphism ψ, and the kernel is K_L(ψ(x),ψ(y)). (a) By the chain rule a derivative of order (α,β), |α|, |β| ≤ 2, is a sum of terms ∂^{α'}∂^{β'}K_L times products of derivatives of ψ of order ≤ 2, with |α'| ≤ |α|, |β'| ≤ |β|; as L ≥ 1, the bound of Def. 4 stays true on compact sets with another constant (the bound for K_L is global, so x and y may lie in different small balls). (b) C_{x,L} becomes Dψ(x)^T C_L Dψ(x), with determinant det(Dψ(x))² det C_L, bounded below on compact sets. (c) L(ψ(x+u/L) − ψ(x+v/L)) → Dψ(x)(u−v), so by the locally uniform convergence above the scaled kernels tend to k(Dψ(x)(u−v)). (d) Its spectral measure is the image of ρ under the invertible linear map Dψ(x)^T, without atoms. So (f_L) is tame on 𝕋^m. ([NS] prove this independence of the chart, too, in the section on the manifold case.) ∎

*n_∞ > 0.* By Theorem 3 with φ ≡ 1, L^{−m}N(f_L) → n_∞ = ν(F) in mean. By Theorem 1 ν(F) > 0 if (ρ4) holds, and [NS] show that the support of a measure without (ρ4) lies in a quadratic hypersurface. The cube [−1,1]^m does not. (For m = 1, Kac-Rice gives n_∞ = 2/√3.)

## The probability of an empty zero set

x ↦ Nx maps 𝕋^m onto itself, so Z(f_L) = ∅ if and only if g_n has no zero. Let D = (2n+1)^m − 1 and let S contain one of ±ν for each 0 < |ν|_∞ ≤ n. With D+1 independent standard Gaussian variables

  (2n+1)^{m/2} g_n(t) = ξ₀ + √2 Σ_{ν∈S} (ξ_ν cos 2πν·t + η_ν sin 2πν·t). (2)

(Its covariance is 1 + 2Σ_{ν∈S} cos 2πν·(t−t'), as in (1).) If ξ₀ ≥ 1 and the other D variables are at most 1/(2D) in absolute value, the sum in (2) is at most √2/2 < 1, so g_n > 0 everywhere. For 0 < a ≤ 1, P{|ξ| ≤ a} ≥ 2a(2π)^{−1/2}e^{−1/2} ≥ 0.48a. Hence

  P{Z(f_L) = ∅} ≥ 0.15 · (0.24/D)^D ≥ 0.15 · exp(−D log(5D)).

As n ≤ 2L^{ε/m}, we have D ≤ (3n)^m ≤ 6^m L^ε, and so P{Z(f_L) = ∅} ≥ exp(−C L^ε log L) for all L ≥ 2, with C = C(m). ∎

**Consequence.** On this event N(f_L) = 0, so |L^{−m}N(f_L) − n_∞| = n_∞ > δ for every δ < n_∞. Since ε < m, exp(−C L^ε log L) is larger than C'e^{−cL^m} for all C', c > 0 and large L. So the exponential bound with L^m is false for tame ensembles in general. ∎

## Remarks (not needed for the claim)

1. *Without the logarithm: P{Z(f_L) = ∅} ≥ exp(−C L^ε).* Let R(t) be the sum in (2), of variance D. By Bernstein's inequality sup|R| ≤ 2 max|R| over a grid of at most C_m n^m points. By Šidák's inequality the probability that |R| ≤ A√D at all grid points is at least the product of the single probabilities, that is, at least e^{−C D}. Independently P{ξ₀ > 2A√D} ≥ e^{−C D}.
2. *No rate at all.* The proof uses only n → ∞ and n = o(L). For every function h(L) → ∞ one can let n = n(L) → ∞ so slowly that D log(5D) ≤ h(L) for large L. This gives a tame ensemble with the same local limits and P{|L^{−m}N(f_L) − n_∞| > δ} ≥ 0.15 e^{−h(L)}. So the convergence in Theorem 3 can be arbitrarily slow, and a concentration bound needs an assumption on the correlations at distances much larger than 1/L; here f_L has the period 1/N ≈ n/L.
3. *Numbers.* m = 2, ε = 0.7, L = 10⁶: n = 126, N = 7936, nN/L = 0.99994, sup_{0≤s≤5} |D_n(Ns/L) − sin(2πs)/(2πs)| = 4·10⁻³, C_L = 13.26 (limit 4π²/3 = 13.16).
