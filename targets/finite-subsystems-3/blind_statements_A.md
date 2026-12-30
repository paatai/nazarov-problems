Curated by Paata Ivanisvili

# Statements for a blind reconstruction (finite-subsystems-3, constructor A)

**Setting.** 𝕂 = R or C. X is a Banach space over 𝕂, x_1, x_2, … ∈ X* with Σ_j|x_j(f)|² ≤ ‖f‖² for f ∈ X; x(f) = (x_j(f))_j ∈ ℓ². |·| is the norm of ℓ². ℓ²_+ = {b ∈ ℓ² : b_j ≥ 0}. (p,q] = {j ∈ N : p < j ≤ q}. f solves b on A ⊂ N if |x_j(f)| ≥ b_j for j ∈ A. X is C-large for A if every b ∈ ℓ²_+ has a solution on A with ‖f‖ ≤ C|b1_A|; X is finitely C-large if this holds for all finite A. N142: does "finitely C-large" imply "C'-large for N" with some C'?
A body is a compact absolutely convex K ⊂ B_2^m = unit ball of 𝕂^m. K is C-large on S ⊂ {1,…,m} if for every b ≥ 0 supported on S some v ∈ C|b|K has |v_j| ≥ b_j on S.
(FD-Q3): for c > 0 there is L(c) < ∞ such that every body K (any m) with "for every b ≥ 0 some v ∈ K has Σb_j|v_j| ≥ c|b|" is L(c)-large on {1,…,m}.
(FD-U): for C ≥ 1 there is ψ(C) < ∞ such that every body K (any m) which is C-large on A and on B, A∪B = {1,…,m}, is ψ(C)-large on {1,…,m}.
(FD-S): for C ≥ 1 there are ε(C) > 0 and C'(C) < ∞ such that: if Z is a normed space, x_j, x'_j ∈ Z* (j ≤ m, any m), |x(f)| ≤ ‖f‖, |x'(f)−x(f)| ≤ ε(C)‖f‖ on Z, and Z is C-large for (x_j)_{j≤m}, then Z is C'(C)-large for (x'_j)_{j≤m}.

**Theorem A.** If X is finitely C-large, there is h: N → N, h(q) > q, depending only on X and (x_j), such that X is C'-large for A, for every C' > C, whenever A∩(q,h(q)] = ∅ for infinitely many q. In particular N = A∪B, A, B unions of finite intervals, such that X is C'-large for A and for B for every C' > C.

**Theorem A′.** (Same h as in Theorem A, i.e. there is one h for which both statements hold.) If X is finitely C-large and a ∈ ℓ²_+ satisfies liminf_{q→∞}Σ_{q<j≤h(q)}a_j^{2/3} = 0, then for every C' > C some F ∈ X with ‖F‖ ≤ C'|a| satisfies |x_j(F)| ≥ a_j for all j ∈ N.

**Theorem B.** (FD-U) implies N142; if (FD-U) holds with ψ, a finitely C-large X is C'-large for N with C' = ψ(128C²)/C. Moreover (FD-U) is equivalent to: if X is C-large for A and for B, then it is C'(C)-large for A∪B.

**Theorem C.** Let 𝒦 be the closure of {x(f) : ‖f‖ ≤ 1} in ℓ², M ≥ 1.
(a) If for infinitely many q every b ≥ 0 supported in (0,q] has some v ∈ M|b|𝒦 with |v_j| ≥ b_j (j ≤ q), v_j = 0 (j > q), then X is M'-large for N for every M' > M.
(b) The same conclusion holds if for p = 0 and for infinitely many p every finitely supported b ≥ 0 vanishing on (0,p] has some v ∈ M|b|𝒦 with |v_j| ≥ b_j (j > p), v_j = 0 (j ≤ p).
(c) If x_j ≠ 0 for all j and for each pair p < q at least one of the two properties holds for all b ≥ 0 supported in (p,q] (solution on (p,q] in M|b|𝒦 vanishing on (q,∞), or vanishing on (0,p]), then X is C'-large for some C' < ∞.
**Corollary 1.** If X is finitely C-large for every C > 1, it is C-large for N for every C > 1.
**Corollary 2.** If X is finitely C-large and for infinitely many q the projection v ↦ v1_{(0,q]} maps 𝒦 into M_1𝒦, then X is M'-large for every M' > M_1C.

**Theorem D.** (𝕂 = R or C) There are a separable X, (x_j) with Bessel's inequality and ‖x_j‖ ≥ 1/2 for all j, and one a ∈ ℓ²_+, |a| < 1, such that for every finite J some f with ‖f‖ ≤ 3 solves a on J, but no f ∈ X solves a on N.

**Theorem E.** (𝕂 = R, ⟨v,y⟩ = Σv_jy_j.) Let K ⊂ B_2^m be a body, {1,…,m} = A∪B, 0 < ε ≤ 1, 0 < c_0 ≤ 1 ≤ C, V: R^m → R^m a map with
V(y) ∈ C|y|K; |V(Σ_iy_i)−Σ_iV(y_i)| ≤ εΣ_i|y_i| for finite families; |⟨V(y),y'⟩−⟨V(y'),y⟩| ≤ ε|y||y'|; ⟨V(y),y⟩ ≥ c_0|y|² if supp y ⊂ A or supp y ⊂ B; εB_2^m ⊂ CK.
Then K is (72C/c_0)-large on {1,…,m}.
**Corollary 3.** For C ≥ 1 there is C'(C) such that: if 0 < ε ≤ 1, K ⊂ B_2^m is a body, {1,…,m} = A∪B (disjoint), and
(T1) for every β ∈ R^B some v ∈ C|β|K has v_j = β_j on B; (T2) v ∈ K, v = 0 on B imply |v| ≤ Cε, and every v with |v| ≤ ε, v = 0 on B, is in CK; (T3) for every y ∈ R^A some v ∈ K has Σ_{j∈A}y_jv_j ≥ |y|/C,
then K is C'(C)-large on {1,…,m}. (No dependence on ε and m.)

**Theorem F.** (FD-S) implies N142: if X is finitely C-large and C_1 > C, then X is C''-large for N for every C'' > C'(C_1). Also (FD-Q3) implies (FD-S).
**Corollary 4.** If (FD-Q3) holds for one number c_0 < 1 (that is, L(c_0) < ∞), then every X which is finitely C-large with C < 1/c_0 is C'-large for N for some C'.

**Theorem G.** Let X be finitely C-large, λ ≥ 1. Suppose there are weakly compact operators S_i on X (i ∈ N), ‖S_i‖ ≤ λ, and numbers d^i_j ∈ [0,1] with d^i_j = 0 for j ≥ j(i), and for every fixed j d^i_j → 1, ‖x_j∘S_i−x_j‖ → 0 as i → ∞, and sup_iΣ_j‖x_j∘S_i−d^i_jx_j‖²_{X*} < ∞. Then X is C'-large for N for every C' > λC.
**Corollary 5.** Let X be finitely C-large, M ≥ 1, B < ∞. Suppose that for infinitely many q there is a finite set 𝒢_q ⊂ X, ‖y‖ ≤ M on 𝒢_q, such that (i) for every f ∈ X with ‖f‖ ≤ 1 some y ∈ 𝒢_q has |x_j(y)−x_j(f)| ≤ 1/q for j ≤ q, and (ii) Σ_{j>q}max_{y∈𝒢_q}|x_j(y)|² ≤ B². Then X is C'-large for N for every C' > MC.
