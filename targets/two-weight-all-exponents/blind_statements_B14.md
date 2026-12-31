Curated by Paata Ivanisvili

# Blind statements for Part B14 (N017)

n ≥ 2, 1 < p < ∞, σ, w arbitrary locally finite positive Borel measures on ℝⁿ (common point masses allowed). Ω: S^{n−1} → ℝ continuous, Ω ≢ 0, k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−n}, k(x,x) = 0; T_{a,b} the smooth truncations at 0 < a < |x−y| < b. "T is bounded": sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} < ∞. A zero θ₀ of Ω is *of power type* if near θ₀ |Ω(θ)| is comparable with a finite sum Σ_j|L_jθ|^{m_j}, L_j ≠ 0 linear maps with L_jθ₀ = 0, m_j > 0 real.

## Level 1

**S1.** Let Ω ≥ 0 and let all zeros of Ω be of power type. Then there are finitely many pairs (L_i,m_i) (depending only on Ω) such that for every p and all σ, w: T is bounded if and only if for all cubes R, all points c and all i
 ‖T1_R‖_{L^p(w)} ≤ Cσ(R)^{1/p}, ‖T(1_R|L_i(y−c)|^{m_i(p′−1)})‖_{L^p(w)} ≤ C(∫_R|L_i(y−c)|^{m_ip′}dσ)^{1/p},
and the dual inequalities for T*, (w,σ,p′) hold.

**S2.** Let n ≥ 3, Ω ∈ C^∞ real with finitely many zeros, all of power type. Then for p = 2 the operator T is bounded if and only if it and T* satisfy the tests on 1_Rq, q polynomials of a fixed degree D = D(Ω).

**S3.** Let Ω(θ) = θ_i (one Riesz transform R_i) and let w live on finitely many hyperplanes {x_i = ξ_j}, σ arbitrary. Then R_i is bounded from L^p(σ) to L^p(w) if and only if the positive operator with the kernel |x_i−y_i||x−y|^{−n−1} is, for every 1 < p < ∞.

**S4.** Let p = 2, let Ω ∈ C^∞(S^{n−1}), Ω ≥ 0, have finitely many zeros θ_i, and Ω ≥ c|θ−θ_i|^{N_i} near θ_i for some N_i. Let for every i either Ω(−θ_i) > 0 or Ω(−θ) be comparable with Ω(θ) near θ_i. Then T is bounded if and only if T and T* satisfy the tests on the functions 1_R|q|, R a cube, q a polynomial of degree ≤ D(Ω). (You may use the known criterion for kernels comparable with Ω_m Ω', Ω_m ≥ 0 a homogeneous polynomial of even degree, Ω' > 0, that was allowed for n017_B12.md.)

**S5 (local tests).** Let L ≠ 0 be a linear map from ℝⁿ to a Euclidean space, m > 0, k(x,y) ≥ 0 comparable with |L(x−y)|^m|x−y|^{−n−m} for all x ≠ y. Then in the criterion for this kernel (as in S1, with the one pair (L,m)) it is enough to integrate the tests over the same cube: ∫_R(T(1_R…))^p dw instead of the integral over ℝⁿ.

