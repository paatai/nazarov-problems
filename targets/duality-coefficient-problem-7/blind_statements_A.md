Curated by Paata Ivanisvili

# N141 / N142: statements for a blind reconstruction (A)

**Setting.** X is a real or complex Banach space, J a finite or countable set, x_j ∈ X* (j ∈ J), 0 < c ≤ 1, |y| = (Σy_j²)^{1/2}.

(B)   Σ_j|x_j(f)|² ≤ ‖f‖² for all f ∈ X.
(D_c) sup_{‖f‖≤1}Σ_jb_j|x_j(f)| ≥ c(Σb_j²)^{1/2} for all finitely supported b_j ≥ 0.

Z is the closed linear span of the x_j in X*. *The coefficient problem is solvable with the bound L* means: for all a_j ≥ 0 with Σa_j² ≤ 1 and all scalars z_j there is F ∈ X with |z_j + x_j(F)| ≥ a_j for ALL j ∈ J and ‖F‖ ≤ L.

For a compact symmetric convex set K ⊂ B_2^m (the Euclidean unit ball of R^m): h_K(x) = max_{v∈K}Σx_jv_j, d(K) = inf_b max_{v∈K}Σb_j|v_j|, L(K) = sup_a inf{λ > 0: ∃v ∈ λK, |v_j| ≥ a_j for all j}, where a and b run through the vectors with positive entries and |a| = |b| = 1.

*Martingale constants.* β(E), the UMD constant of a Banach space E: the least β with E‖Σ±d_k‖² ≤ β²E‖Σd_k‖² for all finite E-valued square-integrable martingale difference sequences (d_k) and all signs. For a seminorm N on R^m: β_+(N) is the least constant with
E N(Σε_kd_k)² ≤ β_+(N)²E N(Σd_k)² for all finite martingale difference sequences (d_k) in R^m, where the ε_k are independent random signs that do not depend on (d_k); γ(N) ≥ 0 is the largest constant with γ(N)ΣE N(d_k)² ≤ E N(Σd_k)² for all these sequences.
κ(E): the least κ with E‖Σ_{j≤m}g_jE[g'_jf(g')]‖² ≤ κ²E‖f(g)‖² for all m and all bounded Borel functions f: R^m → E, where g, g' are independent standard Gaussian vectors in R^m.

C denotes absolute constants, C(·) constants that depend only on the listed quantities.

**Claims.**

**A.** If (B), (D_c) hold and Z is a UMD space, the coefficient problem is solvable with the bound Cβ(Z)²c^{-4}. In particular L(K) ≤ Cβ²d(K)^{-4} for all m and all K with d(K) > 0, where β is the UMD constant of h_K (modulo its null space).

**B.** If (B), (D_c) hold (X arbitrary), a_j ≥ 0, Σa_j² ≤ 1, z_j are scalars and 0 < V ≤ 1, there is F ∈ X with Σ{a_j²: |z_j + x_j(F)| < a_j} ≤ V and ‖F‖ ≤ Cc^{-6}ln(e/V). In particular L(K) ≤ Cd(K)^{-6}ln(em) for all m and all K with d(K) > 0.

**C.** If moreover κ = κ(Z) < ∞, B holds with ‖F‖ ≤ Cc^{-4}κ(ln(e/V))^{1/2}; and L(K) ≤ Cd(K)^{-4}κ(ln(em))^{1/2}, κ the constant of h_K.

**D.** Let Z be reflexive, a_j ≥ 0, z_j scalars. If for every finite J_0 ⊂ J some F ∈ X with ‖F‖ ≤ C_* has |z_j + x_j(F)| ≥ a_j for j ∈ J_0, then for every C' > C_* some F ∈ X with ‖F‖ ≤ C' has |z_j + x_j(F)| ≥ a_j for all j ∈ J.

**E.** Let x_1,…,x_m satisfy (B), 0 ≤ θ < 1, A ≥ 1, and let N be a seminorm on R^m with ‖Σy_jx_j‖ ≤ N(y) ≤ A‖Σy_jx_j‖^{1−θ}|y|^θ for all y ∈ R^m. (a) If (D_c) holds, the coefficient problem is solvable with the bound (CA²β_+(N)²c^{-4})^{1/(1−θ)}.
(b) If ‖x_j‖ ≥ c for all j and γ(N) > 0, it is solvable with the bound (CA²γ(N)^{-1}c^{-2})^{1/(1−θ)}.

**F.** Let x_1,x_2,… satisfy (B), 0 < b ≤ 1, 0 ≤ θ < 1, A ≥ 1. Suppose that for every k there are a finite-dimensional normed space V_k and a linear T_k: V_k → X with ‖T_k‖ ≤ 1, ‖T_k*x‖ ≥ b‖x‖ for x ∈ span{x_1,…,x_k}, and for every M a seminorm N_{k,M} on R^M with
‖Σ_{j≤M}y_jT_k*x_j‖ ≤ N_{k,M}(y) ≤ A‖Σ_{j≤M}y_jT_k*x_j‖^{1−θ}|y|^θ. (a) If (D_c) holds and β_+(N_{k,M}) ≤ β_+ for all k, M, the coefficient problem is solvable for the whole system with the bound (CA²β_+²b^{-2}c^{-4})^{1/(1−θ)}. (b) If ‖x_j‖ ≥ c for all j and
γ(N_{k,M}) ≥ γ > 0 for all k, M, it is solvable for the whole system with the bound (CA²γ^{-1}b^{-2}c^{-2})^{1/(1−θ)}.

**G** (real scalars). Let X be real, (B) hold, ‖x_j‖ ≥ c for all j, and let Z be C_0-isomorphic to a real subspace of the space of self-adjoint functionals on a C*-algebra. For all a_j ≥ 0 with Σa_j² ≤ 1 there is F ∈ X with |x_j(F)| ≥ a_j for all j ∈ J and ‖F‖ ≤ C·C_0^{15}c^{-6}.

**H1.** (a) If (B), (D_c) hold, J is finite and Z is C_0-isomorphic to a subspace of L¹(ν;E), E a UMD space, the coefficient problem is solvable with the bound C(E)C_0^8c^{-8}. (b) If X = C(T;Y), T a compact space, Y a UMD space, and (B), (D_c) hold (J finite or countable), it is solvable with the
bound C(Y)c^{-8}.

**H2** (real scalars). (a) If (B) holds, ‖x_j‖ ≥ c, J is finite and Z is C_0-isomorphic to a subspace of a real Banach lattice Y of cotype 2, the coefficient problem is solvable with the bound C(Y,C_0)c^{-4}. (b) If X is a real Banach lattice such that X* has cotype 2, it is solvable for all finite
and countable systems with (B) and ‖x_j‖ ≥ c, with the bound C(X)c^{-4}.

**H3.** Let μ be a probability measure, P an orthogonal projection in L²(μ), P' its transpose (∫(Pf)g dμ = ∫f(P'g)dμ), and μ(|P'g| > t) ≤ C_1‖g‖_1/t for g ∈ L²(μ), t > 0, C_1 ≥ 1. Let X = {f ∈ L^∞(μ): Pf = f} with the sup norm, x_j(f) = ∫fψ_jdμ, ‖Σy_jψ_j‖_2 ≤ |y| for all finitely supported
real (y_j), and ‖x_j‖ ≥ c. Then the coefficient problem is solvable with the bound C·C_1²c^{-4}.
