Curated by Paata Ivanisvili

# Statements only: complements to the negative answer to Bonnesen's question (problem N109)

## Definitions

* K a convex body in R^d, u in S^{d-1}: M_K(u) = max_t vol_{d-1}(K ∩ (u^⊥+tu)), P_K(u) = vol_{d-1}(K|u^⊥), and, if the origin is an interior point of K, A_K(u) = vol_{d-1}(K ∩ u^⊥).
* For 1 ≤ k ≤ d-1 and a k-dimensional linear subspace H: M_{k,K}(H) = max_x vol_k(K ∩ (H+x)), P_{k,K}(H) = vol_k(K|H).
* Isometries: x -> Rx+z, R in O(d). "Congruent" means equal up to an isometry.
* e is a fixed unit vector. A body of revolution about R e has a support function h_K(v) = H(<v,e>), v in S^{d-1}, with a function H on [-1,1]; H_o denotes the odd part of H.
  "Smooth body of revolution" means: H in C^∞[-1,1] and the boundary has positive Gauss curvature. (Then H-yH' > 0 and H-yH'+(1-y^2)H'' > 0.)
* ‖·‖_k is the C^k norm on [-1,1].

## Fact that may be used (N109, Theorem 1 of `targets/constant-sections-projections`)

For n ≥ 3, n ≠ 4, and every neighbourhood W of 1 in C^∞[-1,1] there are H_1 in W, a number y_0 in (0,1) and functions H^{(c)} in W, |c| < c_0, with H^{(0)} = H_1, pairwise different, all equal to H_1 on [-y_0,y_0], such that the
odd part of H_1 is not linear on [-y_0,y_0] and the bodies of revolution in R^n with these functions are smooth and have equal M and equal P. (For n = 4: Nazarov, Ryabogin and Zvavitch, two non-congruent convex
bodies of revolution in R^4 with equal M and equal P.)

## Theorem 1

Let d ≥ 3 and 1 ≤ k ≤ d-1. There are two non-congruent convex bodies K_1, K_2 in R^d with M_{k,K_1} = M_{k,K_2} and P_{k,K_1} = P_{k,K_2} on the Grassmannian of k-dimensional subspaces.

## Theorem 2

Let d ≥ 3, d ≠ 4. In every C^∞-neighbourhood of the unit ball of R^d there is a family of smooth convex bodies of revolution K(c), |c| < c_0, pairwise non-congruent, all with the same functions M and P.

## Theorem 3

Let d ≥ 3 and let K_1, K_2 in R^d be smooth bodies of revolution about R e with functions H_1, H_2. Suppose P_{K_1} = P_{K_2} on S^{d-1} and M_{K_1}(u) = M_{K_2}(u) for all u in a neighbourhood of e. Then there are σ in {1,-1} and b in R
such that H_2(y) - H_1(σy) - b y vanishes to infinite order at y = 0. In particular, if the support functions of K_1 and K_2 are real-analytic on S^{d-1}, then K_2 = σK_1 + be.

## Theorem 4

Let d ≥ 3 be odd and let (C_k), k = 0,1,2,..., be positive numbers. There are an integer r_1 depending only on d and a number δ > 0 with the following property. Let K_1, K_2 be smooth bodies of revolution about R e with
‖H_i - 1‖_{r_1} < δ and A_{K_1} = A_{K_2}, M_{K_1} = M_{K_2}, P_{K_1} = P_{K_2} on S^{d-1}. Put a = H_{1,o} - H_{2,o}, b = H_{1,o} + H_{2,o}, and suppose ‖a‖_k ≤ C_k‖a‖_0 and ‖b‖_k ≤ C_k‖b‖_0 for all k. Then K_2 = K_1 or K_2 = -K_1.

Corollary. Let d ≥ 3 be odd and let H_i(ε,y), i = 1,2, be C^∞ on (-ε_0,ε_0) x [-1,1] with H_i(0,·) = 1. If for all ε the bodies of revolution K_i(ε) with functions H_i(ε,·) have equal A, equal M and equal P, then for one of the signs σ the function
H_2(ε,y) - H_1(ε,σy) vanishes to infinite order at ε = 0, uniformly in y.
