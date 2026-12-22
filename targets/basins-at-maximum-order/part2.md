## 5. The tree of crests

### 5.1 Parameters
Q is an even integer, large. Put
 q = Q²/4, K = 2q = Q²/2, n = ⌈8 log Q⌉, θ = 1/(8q) = 1/(2Q²), θ_1 = θ/n², τ = Q^{−4}, ϖ = n^{−4}, λ = Q^{−3/2}, ℋ = {1.4, 1.5, …, 2.6}.
For h ∈ ℋ let p_h be the polynomial of Lemma 3(c) with these n and τ. Choose R = R(Q) ≥ 10 with e^{−R²/20} ≤ τ and |p_h(z²)|e^{−|z|²/2} ≤ e^{−|z|²/4} for |z| ≥ R−1, h ∈ ℋ. Finally Δ is an integer, Δ ≥ Δ_0(Q) ≥ 10R, chosen last. Let
 ℓ_j = ΔQ^{j+1} (j ≥ −1), R_0 = Δ, R_j = ℓ_{j−2} = ΔQ^{j−1} (j ≥ 1), μ_j = 1/(2ℓ_j), ε_j = e^{−Δ}ℓ_j^{−2}, s_{j,i} = (4i−2)R_j (j ≥ 1, 1 ≤ i ≤ q).
Note 4qR_j = ℓ_j, so the points s_{j,i} divide [0,ℓ_j] evenly: s_{j,1} = 2R_j, the spacing is 4R_j, and s_{j,q} = ℓ_j−2R_j. Also R_{j−1} ≤ R_j.

### 5.2 The tree
Let J ≥ 1. The *root* is the bar [−ℓ_J,ℓ_J], of level J, with *centre* 0; its *junctions* are the points c = ±s_{J,i}, with direction u_c = ±1 (away from the centre). Every other bar B has a level j ∈ {0,…,J−1}, a *foot* c_B and a direction u_B, B = c_B+u_B[0,ℓ_j]; if j ≥ 1 its junctions are c = c_B+u_Bs_{j,i}, with direction u_c = u_B. At every junction c of a bar of level j ≥ 1 there start two bars of level j−1 with foot c and directions ±iu_c, the *children*. So a bar of level j ≥ 1 has K children (the root 2K), and there are n_j = 2K^{J−j} bars of level j < J. The bars of level 0 are the *leaves*. Let Γ be the union of all bars, and Γ_B the union of B and of its descendants. By the *position* s of a point of B we mean its distance to the foot (to the centre for the root).

**(5.1) Levels.** Let η_j(v) = e^{−|v|}1_{|v| ≤ R_j} and
 G_j(s) = ∫_0^s[μ_j+θ_1η_j(v)+θΣ_{i≤q}η_j(v−s_{j,i})]dv (no last sum if j = 0), G^{root}(s) = ∫_0^s[μ_J+θΣ_iη_J(v−s_{J,i})]dv.
These functions increase, G_j(ℓ_j) ≤ ½+θ_1+2qθ ≤ 1, and their slopes are ≤ μ_j+θ ≤ 1/10; the supports of the terms are disjoint. The *amplitude* on the root is A(s) = e^{2.5J−G^{root}(|s|)}; on a bar B of level j < J it is A(s) = a_Be^{−G_j(s)} with a_B = A(c_B)e^{−h}, where A(c_B) is the amplitude of the parent at the foot, and h = h_c ∈ ℋ is chosen for the junction c = c_B (the same h for both children) such that
 (5.2) e^{2.5j} ≤ a_B ≤ e^{2.5j+0.1}.
This is possible, successively from the root: if the parent has level j+1 and satisfies (5.2) (or is the root), then x := log A(c)−2.5j ∈ [1.5,2.6], and [x−0.1,x] contains an element of ℋ. So on all bars of level j the amplitude is between e^{2.5j−1} and e^{2.5j+0.1}. (This is where levels are kept from spreading.)

**(5.3) The function F.** F = Σ_BF_B+Σ_cP_c, F_B = κ_BM_{c_B,u_B}[(2π)^{−1/2}∫_0^{ℓ_j}A(s)k_sds] (for the root: F_B = (2π)^{−1/2}∫_{−ℓ_J}^{ℓ_J}A(s)k_sds), P_c = κ_cA(c)M_{c,u_c}[p_{h_c}(z²)], with unimodular κ_B, κ_c. By (F1) we can choose them successively, starting with κ = 1 for the root, such that at every junction c (on the bar B of level j, with children B_±)
 (5.4) F_B+F_{B_+}+F_{B_−}+P_c = κ_cA(c)M_{c,u_c}Λ_c, Λ_c = b+V+p_{h_c}(z²),
 b(z) = (2π)^{−1/2}∫_{I_c}e^{−g(s)}k_s(z)ds, V(z) = (2π)^{−1/2}e^{−h_c}∫_{−ℓ_{j−1}}^{ℓ_{j−1}}e^{−G_{j−1}(|v|)}k_{iv}(z)dv,
with g(s) = G_j(s_c+s)−G_j(s_c) on I_c = [−s_c,ℓ_j−s_c] if B is not the root (s_c = position of c), and g(s) = G^{root}(|s_c+s|)−G^{root}(s_c) on I_c = [−s_c−ℓ_J,ℓ_J−s_c] for the root. So in the frame of c (coordinates z = x+iy, the actual point is c+u_cz) the *main* bar lies on the real axis with the direction +x away from the foot, and the two children on the imaginary axis. We have
 (5.5) |g'| ≤ 1/10; g'(s) = μ_j+θη_j(s) for |s| ≤ R_j, so g is odd there; g' ≥ μ_j on [−2R_j,2R_j]∩I_c; |g(s)| ≤ θ+μ_j|s| for |s| ≤ R_j; |g| ≤ 1.
(Neighbouring junctions have distance 4R_j, and the foot term lives on positions ≤ R_j, that is at distance ≥ R_j from s_{j,1}.)

### 5.3 Separation
**(G1)** In the frame of a bar B of level j < J (foot 0, direction 1): Γ_B ⊂ [0,ℓ_j]×[−ℓ_{j−1},ℓ_{j−1}] if j ≥ 1, and Γ_B = [0,ℓ_0]×{0} if j = 0. **(G2)** If j ≥ 1 (B may be the root), then the junctions of the children of B, and all Γ_{B'} for grandchildren B' of B, have distance ≥ R_{j−1} to the axis of B.
*Proof.* (G1) by induction: the tree of a child with foot s_{j,i} occupies |y| ≤ ℓ_{j−1} and |x−s_{j,i}| ≤ ℓ_{j−2} = R_j (|x−s_{j,i}| = 0 if j = 1), and 2R_j ≤ s_{j,i} ≤ ℓ_j−2R_j. (G2): for j ≥ 2 the junctions of a child have height ≥ s_{j−1,1} = 2R_{j−1} over the axis of B, and the tree of a grandchild extends from there by at most ℓ_{j−3} = R_{j−1} (by 0 if j = 2) in the direction of the axis of the child. ∎

Call *elements* the bars and the junctions (a junction carries the function P_c). For z on a bar B of level j, with position s, define the set O(z) of its *own* elements:
 (i) B has level j ≥ 1 and R_j ≤ |s| ≤ ℓ_j−R_j: O(z) = {B, c, the two children at c}, c the nearest junction of B (so |s−s_c| ≤ 2R_j);
 (ii) B is not the root and s ≤ R_j: O(z) = {B, the foot c of B, the parent, the sibling at c};
 (iii) B is a leaf and Δ ≤ s ≤ ℓ_0−Δ, or B is the root and |s| ≤ R_J: O(z) = {B}.

**Lemma 4.** Let e ∉ O(z), and let a be the level of the lowest bar A such that Γ_A contains z and e. Then a ≥ max(j,1) and dist(z,e) ≥ R_{a−1}.
*Proof.* Case A = B. Then j ≥ 1 (for a leaf, e = B is own). If e is a junction of B or a child at a junction c', then dist(z,e) is the distance of the positions, which is ≥ R_j in (ii), (iii), and ≥ 2R_j in (i), as c' is not the nearest junction. All other e have distance ≥ R_{j−1} by (G2).
 Case A ≠ B. Then z ∈ Γ_C for a child C of A. If z ∈ C and s ≤ R_{a−1} (case (ii), j = a−1), the elements A, the foot c of C and the sibling C' at c are own. Every other junction of A, and every tree of a child at another junction, has horizontal distance ≥ 4R_a−R_a from z in the frame of A; the elements of Γ_{C'} other than C' have height ≥ R_{a−1} on the other side of A by (G2). If z ∈ C and s > R_{a−1}, or z ∈ Γ_C∖C, then z has height ≥ R_{a−1} over the axis of A (by (G2) in the second case). So the distance of z to A, to the junctions of A and to all children's trees on the other side is ≥ R_{a−1}. A tree of a child C'' on the same side has horizontal distance ≥ 4R_a−2R_a. ∎

**Lemma 5 (the rest).** Let z_0 ∈ Γ be on a bar of level j, with amplitude A(z_0), and let F^{rest} be the sum of F_B, P_c over the elements not in O(z_0). Then (F^{rest})♭(z) ≤ ε_jA(z_0) for |z−z_0| ≤ 1, if Δ ≥ Δ_0(Q).
*Proof.* If D is the distance of z to a segment, then |z−p|² ≥ D²+|p−p_0|² for its points p (p_0 the nearest one), so a bar B' contributes at most max_{B'}A·e^{−D²/2}. A junction at distance D ≥ R contributes at most A(c)e^{−D²/4}. Elements of Γ_A, A of level a, have amplitude ≤ e^{2.5a+0.1}, and A(z_0) ≥ e^{2.5j−1}. Γ_A has at most C_Q^{a+1} elements. By Lemma 4 the sum is at most A(z_0)Σ_{a≥max(j,1)}C_Q^{a+1}e^{2.5a+2}e^{−(R_{a−1}−1)²/4}. Here R_{a−1} ≥ ΔQ^{max(a−2,0)}, and the double exponential decay in a beats C_Q^{a+1}e^{2.5a}2^aℓ_a² ≤ C_Q'^{a+1}Δ² for Δ ≥ Δ_0(Q), so that the a-th term is ≤ 2^{−a}ε_a. ∎

**(5.6) Standing assumption on f.** From now on f is an entire function with (f−F)♭(z) ≤ ε_je^{2.5j−1} whenever dist(z,B) ≤ 1, B a bar of level j. By Lemma 5, in the frame of a junction c, f = κ_cA(c)M_{c,u_c}(Λ_c+r) with r holomorphic and r♭ ≤ 2ε at the distance ≤ 1 of a point z_0 for which c and the two arms are own: here ε = ε_j near the main bar (case (i)) and ε = ε_{j−1} near a child (case (ii)); note that A(z_0) ≤ A(c)·e^{1}, which we absorb by writing r♭ ≤ Cε.
