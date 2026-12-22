Curated by Paata Ivanisvili

# Hints for a blind check (laguerre-gaps, part A)

Main idea: remove the derivative in a. Statement 1 is a monotonicity in a, and by an exact identity it is equivalent to Statement 2. The matrix of Statement 2 is a matrix of divided differences of an explicit function of the index, and this function
extends to a function with nonnegative imaginary part in the upper half plane.

1. (Derivative) For fixed f, (d/da)‖f‖_a² = ‖f‖_a² − f(a)². So Statement 1 says that dist_a(L_k, span{L_j : j ∈ J}) is nondecreasing in a.
2. (Duality) This distance is the inverse of dist(1, span{L_{k−i}(u−a) : 0 ≤ i < k, i ∉ J}) in L²((0,∞),e^{−u}du).
3. (Normalization) Normalize X_m(u) = L_m(u−a) by ⟨1,X_m⟩ = E_m(a). It is enough that the Gram matrix of X_m/E_m is decreasing in a in the sense of quadratic forms. Compute its derivative exactly; compare with the Gram matrix of X_m/L_m(−a) and its shift.
4. (Divided differences) By the Lagrange identity the Gram matrix of L_m(s)/L_m(−a) on (−a,∞) has entries (h(m+1)−h(n+1))/(m−n), with h a logarithmic derivative; the diagonal has an extra term.
5. (Second solution) Let Λ(z;t) = L_{z−1}(−t) and let U(z;t) be the solution of the same equation in t with U = −log t + iπ − 2γ − ψ(1−z) + o(1) as t → 0. Put W = tU′/U + Λ/U and N(z) = W(z) − W(z+1) at t = a. Then N interpolates the matrix of
   Statement 2 at z = 1,2,3,…, including the diagonal.
6. (Closed form) N(z) = −∫_0^ae^tU(z;t)U(z+1;t)dt / (e^aU(z;a)U(z+1;a)).
7. (Real z) The argument of U(x;t)U(x+1;t) increases with t. Im N(x) ≥ 0 follows from an alternating-sum argument if √t e^t|U(x;t)|² is nondecreasing in t. For x < 1 use an integral formula of Nicholson type for |U|²; for x > 1 use the equation.
8. (Upper half plane) tU′/U and −Λ/U have positive imaginary part there (Lagrange identity); this controls the growth of N. Then Phragmén–Lindelöf, and the Pick matrix at the points 1,2,3,….
9. (Statement 3) Statement 1 for the sets {0,k_1,…,k_{i−1}} controls the flow of the cost in the mass (Corollary 5.1 of targets/semi-one-sided-5/constructor_A2.md).
