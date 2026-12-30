Curated by Paata Ivanisvili

# N142: splitting into two large systems, finite-dimensional reductions, stability (constructor A)

Target finite-subsystems-3. Started 30 December 2026, 02:22 Pacific; complete text 30 December 2026, 04:31 Pacific. Status: PARTIAL. N142 remains open in general. All statements marked "proved" have complete proofs below; the remarks marked heuristic or numerical are not used.

## 0. Claims

| | claim | status |
|---|---|---|
| Lemma 1 | gluing of finite sets of solutions whose spill to later coordinates of A is small | proved |
| Theorem A | X finitely C-large ⟹ N = A∪B, two unions of finite intervals, X is C'-large for A and for B (all C' > C); more: X is C'-large for every A which misses infinitely many of the intervals (q,h(q)], h depends only on the system | proved |
| Theorem A′ | every single right side a with liminf_q Σ_{q<j≤h(q)}a_j^{2/3} = 0 is solvable in X, ‖F‖ ≤ C'|a|, for a finitely C-large X | proved |
| Theorem B | N142 follows from the finite-dimensional statement (FD-U): *a body which is large on A and on B is large on A∪B, with a bound independent of the dimension*; (FD-Q3) ⟹ (FD-U) ⟹ N142, and (FD-U) is equivalent to the infinite union problem (UP) | proved |
| Theorem C | one-sided sections suffice for N142, with every constant M' > M: solutions without spill to the right of q, for infinitely many q; or without spill to the left of p, for p = 0 and infinitely many p; version with a choice for each pair p < q (Ramsey). **[Note of 30 December 2026, audit issue 3: here the constant is only finite]** This settles the case of initial segments in item (iv) of the sheet | proved |
| Corollary 1 | finitely C-large for every C > 1 ⟹ C-large for every C > 1 | proved |
| Corollary 2 | N142 is true if infinitely many coordinate projections P_q are bounded on the closed coefficient body, uniformly | proved |
| Theorem D | solvability of all finite subsystems for ONE right side a, with one bound, does not imply solvability of the system, even with Bessel's inequality and ‖x_j‖ ≥ 1/2 (real and complex scalars) | proved |
| Theorem F | N142 follows from the finite-dimensional statement (FD-S): *largeness is stable under small perturbations of the system* (perturbation of size ε(C) in the norm of operators X → ℓ²); (FD-Q3) ⟹ (FD-S) ⟹ N142. This is the analogue for all Banach spaces of item (vi) of the sheet (homogeneous spaces on the circle) | proved |
| Corollary 4 | if (FD-Q3) holds for one c_0 < 1, then N142 holds for all X which are finitely C-large with C < 1/c_0 **[Note of 30 December 2026, audit issue 1: known, it is the Reduction on the sheet N142; new is only the proof]** | proved |
| Theorem G, Corollary 5 | N142 is true for X if the spill of approximating operators (or of finite nets of approximants) has a BOUNDED maximal function in ℓ², uniformly for infinitely many cuts q; no stability is needed | proved |
| Theorem E | Bang's sign argument is stable: if K has an approximate Riesz map V (additive and symmetric up to ε in ℓ², positive on A and on B) and contains a multiple of the ball of radius ε, then K is large with a constant independent of ε and of the dimension (real scalars) | proved |
| Corollary 3 | (FD-U) and the bound of (FD-Q3) hold for twisted sums of two Hilbert spaces with one scale ε of nonlinearity (Kalton–Peck type) | proved |
| N142, (FD-U), (FD-S), (FD-Q3) | in general | open |

## 1. Setting

X is a real or complex Banach space, x_1, x_2, … ∈ X* with Σ_j|x_j(f)|² ≤ ‖f‖² for all f ∈ X (Bessel); x(f) = (x_j(f))_j ∈ ℓ². |·| is the norm of ℓ², and |v| for a sequence v also denotes (|v_j|)_j; ℓ²_+ is the set of b ∈ ℓ² with all b_j ≥ 0; b1_S is the restriction of b to S ⊂ N, extended by 0. For numbers p < q let (p,q] = {j ∈ N : p < j ≤ q}.
Let A ⊂ N. *f solves b on A* if |x_j(f)| ≥ b_j for all j ∈ A. X is *C-large for A* if for every b ∈ ℓ²_+ some f ∈ X with ‖f‖ ≤ C|b1_A| solves b on A. X is *finitely C-large* if it is C-large for all finite A ⊂ N.
N142: does finitely C-large imply C'-large for N, for some C'?

## 2. The gluing lemma

**Lemma 1.** Let A ⊂ N be infinite and M ≥ 1. Suppose that there are q_1 < q_2 < … in N, finite sets 𝒢_1, 𝒢_2, … ⊂ X, and numbers M_i → M, ε_i → 0 such that for every i
(G1) ‖y‖ ≤ M_i for y ∈ 𝒢_i, and every b ∈ ℓ²_+ with |b| ≤ 1 is solved on A∩(0,q_i] by some y ∈ 𝒢_i;
(G2) the sequence E_i = (max_{y∈𝒢_i}|x_j(y)|)_{j∈A, j>q_i} has the norm |E_i| ≤ ε_i.
Then X is M'-large for A, for every M' > M.

(E_i is in ℓ², because 𝒢_i is finite and Bessel's inequality holds. (G2) says that the vectors which serve the coordinates up to q_i are small on the later coordinates of A.)

*Proof.* Let a ∈ ℓ²_+, a = a1_A, |a| = 1, 0 < ε ≤ 1. Let η > 0 be so small that 2Mη/(1−η) ≤ ε/8, and β_1 = 1+2ε, β_k = β_1η^{k−1}.

*Choice of the blocks.* We choose i_1 < i_2 < … and put q(k) = q_{i_k}, q(0) = 0, J_k = A∩(q(k−1),q(k)]. Let i_1 be so large that M_i ≤ (1+ε)M for all i ≥ i_1, and choose i_k (k ≥ 1) so large that
(2.1) 2|a1_{(q(k),∞)}| ≤ β_{k+1}/4, β_kε_{i_k} ≤ β_{k+1}/8, Σ_{l<k}β_l|E_{i_l}1_{(q(k),∞)}| ≤ β_{k+1}/8.

*Finite systems.* Fix K. We choose y_K, y_{K−1}, …, y_1 in this order, y_k ∈ β_k𝒢_{i_k}. If y_{k+1}, …, y_K are chosen, let
(2.2) b^{(k)} = 1_{J_k}((1+ε)a+Σ_{l<k}β_lE_{i_l}+Σ_{k<l≤K}|x(y_l)|).
We claim |b^{(k)}| ≤ β_k. For l > k we have |x(y_l)| ≤ ‖y_l‖ ≤ (1+ε)Mβ_l ≤ 2Mβ_l, so the last sum has the norm ≤ 2Mβ_kη/(1−η) ≤ εβ_k/8. If k ≥ 2, then by (2.1) for k−1 the other terms have norms ≤ β_k/4 and ≤ β_k/8+β_k/8. If k = 1, the first term has the norm ≤ 1+ε, there is no second term, and 1+ε+εβ_1/8 ≤ β_1. So the claim holds, and by (G1) for b^{(k)}/β_k there is y_k ∈ β_k𝒢_{i_k} with |x_j(y_k)| ≥ b^{(k)}_j for j ∈ J_k.
Let F_K = y_1+…+y_K and j ∈ J_k, k ≤ K. For l < k we have |x_j(y_l)| ≤ β_lE_{i_l}(j), because y_l ∈ β_l𝒢_{i_l} and j > q(l). So (2.2) gives
(2.3) |x_j(F_K)| ≥ |x_j(y_k)|−Σ_{l<k}|x_j(y_l)|−Σ_{k<l≤K}|x_j(y_l)| ≥ (1+ε)a_j.

*Limit.* The y_k depend on K, but for each k they belong to the finite set β_k𝒢_{i_k}. So there are K_1 < K_2 < … and z_k ∈ β_k𝒢_{i_k} such that for every k y_k = z_k for all K = K_r with r large. Let F = Σ_kz_k; the series converges in X, because ‖z_k‖ ≤ (1+ε)Mβ_k. Since Σ_{k>k_0}(1+ε)Mβ_k → 0 for k_0 → ∞, F_{K_r} → F in X, and by (2.3) |x_j(F)| ≥ (1+ε)a_j for all j ∈ A. Moreover ‖F‖ ≤ (1+ε)Mβ_1/(1−η) ≤ (1+ε)(1+2ε)(1+ε)M. As ε is arbitrary, the lemma is proved. ∎

## 3. Splitting

**Theorem A.** Let X be finitely C-large. There is a function h: N → N, h(q) > q, which depends only on X and (x_j), with the following property. If A ⊂ N and A∩(q,h(q)] = ∅ for infinitely many q, then X is C'-large for A, for every C' > C.
In particular there are disjoint sets A, B with A∪B = N, both of them unions of finite intervals (p,q], such that for every C' > C the space X is C'-large for A and C'-large for B.

*Proof.* By Bessel's inequality C ≥ 1. Let q ∈ N and κ_q = 1/q. The set of all b ≥ 0 supported in (0,q] with |b| ≤ 1 is compact, so there are finitely many vectors b^1,…,b^r ≥ 0 supported in (0,q] with |b^i| ≤ 1+κ_q such that every such b satisfies b ≤ b^i for some i (round the coordinates up to multiples of κ_qq^{−1/2}). By hypothesis some y^i ∈ X with ‖y^i‖ ≤ (1+κ_q)C solves b^i on (0,q]. Let 𝒢(q) = {y^1,…,y^r} and E^q = (max_i|x_j(y^i)|)_{j∈N}. By Bessel's inequality E^q ∈ ℓ². Let h(q) > q be so large that |E^q1_{(h(q),∞)}| ≤ 1/q.
Let A∩(q_i,h(q_i)] = ∅ for q_1 < q_2 < …. If A is finite, there is nothing to prove. Otherwise the sets 𝒢_i = 𝒢(q_i) satisfy (G1) with M_i = (1+1/q_i)C, and (G2) with ε_i = 1/q_i, because the elements of A beyond q_i are beyond h(q_i). Lemma 1 gives the first statement.
For the second one let h_0 = 0, h_1 = 1, h_{i+1} = h(h_i) for i ≥ 1, A = ∪_{i≥0}(h_{2i},h_{2i+1}], B = ∪_{i≥0}(h_{2i+1},h_{2i+2}]. Then A∩(h_{2i+1},h(h_{2i+1})] = ∅ and B∩(h_{2i},h(h_{2i})] = ∅ for i ≥ 1. ∎

The right side need not vanish on the deleted intervals. It is enough that it is small there in ℓ^{2/3}.

**Theorem A′.** Let X be finitely C-large, let h be the function from the proof of Theorem A, and let a ∈ ℓ²_+ satisfy
(3.1) liminf_{q→∞}Σ_{q<j≤h(q)}a_j^{2/3} = 0.
Then for every C' > C some F ∈ X with ‖F‖ ≤ C'|a| satisfies |x_j(F)| ≥ a_j for all j ∈ N.

*Proof.* Let |a| = 1, 0 < ε ≤ 1, β_1 = 1+3ε, β_k = β_1η^{k−1} with η > 0 so small that 8Cη/(1−η) ≤ ε/8. We use 𝒢(q), E^q from the proof of Theorem A and choose q(1) < q(2) < … with q(k+1) > h(q(k)), 1/q(k) ≤ ε, such that for all k ≥ 1
4|a1_{(q(k),∞)}| ≤ β_{k+1}/8, 4β_k/q(k) ≤ β_{k+1}/8, 4Σ_{l<k}β_l|E^{q(l)}1_{(q(k),∞)}| ≤ β_{k+1}/8, (Σ_{G_k}a_j^{2/3})^{3/2} ≤ 2^{−k−4}β_{k+1},
where G_k = (q(k),h(q(k))]; the last condition can be satisfied by (3.1). Let J_1 = (0,q(1)], J_k = (h(q(k−1)),q(k)] for k ≥ 2. For k ≥ 2 let g^{(k)} be the vector supported on G_{k−1} with g^{(k)}_j = ½β_ka_j^{1/3}(Σ_{i∈G_{k−1}}a_i^{2/3})^{−1/2} (g^{(k)} = 0 if a = 0 on G_{k−1}); |g^{(k)}| ≤ β_k/2. Let g^{(1)} = 0.
Fix K. For k = K, K−1, …, 1 choose y_k ∈ β_k𝒢(q(k)) which solves on (0,q(k)] the right side
b^{(k)} = g^{(k)}+1_{J_k}((1+ε)a+2Σ_{l<k}β_lE^{q(l)}+2Σ_{k<l≤K}|x(y_l)|).
This is possible, because |b^{(k)}| ≤ β_k: the last sum has the norm ≤ 2Σ_{l>k}(1+ε)Cβ_l ≤ εβ_k/8. For k = 1 the bound is 1+ε+εβ_1/8 ≤ β_1. For k ≥ 2 the term with a has the norm ≤ β_k/16, the term l = k−1 is on J_k at most 2β_{k−1}/q(k−1) ≤ β_k/16 (J_k is beyond h(q(k−1))), and the terms l < k−1 give at most β_k/16; together with g^{(k)} we get ≤ β_k.
*Multipliers.* For λ_2,…,λ_K ∈ [1,2] and λ_1 = 1 let F_K = Σ_{k≤K}λ_ky_k. If j ∈ J_k, then |x_j(y_l)| ≤ β_lE^{q(l)}_j for l < k, so |x_j(F_K)| ≥ |x_j(y_k)|−2Σ_{l<k}β_lE^{q(l)}_j−2Σ_{l>k}|x_j(y_l)| ≥ (1+ε)a_j for every choice of the λ's. Let now λ_2,…,λ_K be independent and uniformly distributed in [1,2]. For j ∈ G_{k−1}, a_j > 0, we have |x_j(y_k)| ≥ g^{(k)}_j, and for fixed λ_l, l ≠ k, the set of λ_k with |x_j(F_K)| < a_j is contained in an interval of length ≤ 2a_j/g^{(k)}_j. So the probability that |x_j(F_K)| < a_j for some j ∈ G_{k−1} is at most
Σ_{j∈G_{k−1}}2a_j/g^{(k)}_j = 4β_k^{−1}(Σ_{j∈G_{k−1}}a_j^{2/3})^{3/2} ≤ 2^{−k−1},
and Σ_{k≥2}2^{−k−1} < 1. So for some choice of the λ's |x_j(F_K)| ≥ a_j for all j ≤ q(K).
*Limit.* The y_k = y_k^{(K)} belong to finite sets and λ_k^{(K)} ∈ [1,2]. For a subsequence of K, y_k^{(K)} is eventually constant and λ_k^{(K)} converges, for every k. As Σ_{k>k_0}2(1+ε)Cβ_k → 0, F_K converges in X along this subsequence to some F with |x_j(F)| ≥ a_j for all j and ‖F‖ ≤ (1+ε)Cβ_1(1+2η/(1−η)) ≤ (1+ε)²(1+3ε)C. ∎

So if a has no solution with ‖F‖ ≤ C'|a| for some C' > C, then for every enumeration of the indices, with its function h, Σ_{q<j≤h(q)}a_j^{2/3} ≥ c(a) > 0 for all large q.

**Remarks.** 1. The sets A and B do not depend on the right side a. So this contains item (x) of the sheet up to the size of the second function (*two functions are enough*: take F solving a on A and F' solving a on B); there the decomposition depends on a, and ‖F'‖ is as small as one wishes.
2. h may be replaced by any larger function. So A and B can both have the upper density 1, and in the first statement the deleted intervals (q,h(q)] can be taken as sparse as one likes: *a finitely large system becomes large after the deletion of a suitable sequence of finite intervals of indices, and these may begin as late and be as far from each other as we want.*
3. The theorem holds for every enumeration of the index set, with its own function h.
4. *N142 is a question about unions of two large systems.* By Theorem A it is equivalent to the following question. *Let N = A∪B, let X be C-large for A and for B, and finitely C-large (for N). Must X be C'-large for N?* Consider the same question without the last hypothesis:
(UP) *if X is C-large for A and for B, is X then C'-large for A∪B, with some C' = C'(C)?*
If X is C-large for A and for B, then it satisfies the dual condition (D) of N141 for A∪B with the constant 1/(√2C): for |b| = 1 one of the numbers |b1_A|, |b1_B|, say the first one, is ≥ 1/√2; if f solves b on A, ‖f‖ ≤ C|b1_A|, then Σ_jb_j|x_j(f)| ≥ |b1_A|² ≥ ‖f‖/(√2C). So
N141 ⟹ (UP) ⟹ N142.
In Section 4 we show that (UP) is again a finite-dimensional question.

## 4. The union of two large systems is a finite-dimensional problem

Let 𝕂 be the scalar field and B_2^m the unit ball of 𝕂^m with |·|. A *body* is a compact absolutely convex set K ⊂ B_2^m. K is *C-large on S* ⊂ {1,…,m} if for every b ≥ 0 supported on S some v ∈ C|b|K has |v_j| ≥ b_j for j ∈ S. We recall the question behind N141 and state a second one.
**(FD-Q3)** *For c > 0 there is L(c) < ∞ such that every body K (any m) with the property (D): for every b ≥ 0 some v ∈ K has Σb_j|v_j| ≥ c|b|, is L(c)-large on {1,…,m}.*
**(FD-U)** *For C ≥ 1 there is ψ(C) < ∞ such that every body K (any m) which is C-large on A and C-large on B, A∪B = {1,…,m}, is ψ(C)-large on {1,…,m}.*
The computation in Remark 4 shows that K in (FD-U) has the property (D) with c = 1/(√2C). So (FD-Q3) ⟹ (FD-U) with ψ(C) = L(1/(√2C)).

**Theorem B.** (UP) ⟺ (FD-U), and (FD-U) ⟹ N142. If (FD-U) holds with ψ, then every finitely C-large X is C'-large for N with C' = ψ(128C²)/C.

*Proof of (UP) ⟹ (FD-U).* If (FD-U) fails for C, there are bodies K_n which are C-large on A_n and on B_n, A_n∪B_n = {1,…,m_n}, and b^n ≥ 0, |b^n| = 1, such that no v ∈ nK_n has |v_j| ≥ b^n_j for all j. Let X_n be the span of K_n with the unit ball K_n, X the ℓ²-sum of the X_n and x_{n,j}(f) = (f_n)_j for f = (f_n). Then Σ|x_{n,j}(f)|² = Σ|f_n|² ≤ Σ‖f_n‖² = ‖f‖². If b = (b_n) is supported on A = ∪A_n, take f_n ∈ C|b_n|K_n which solves b_n on A_n; then ‖f‖ ≤ C|b|. So X is C-large for A, and in the same way for B = ∪B_n. But X is not C'-large for A∪B for any C': for n ≥ C' the right side b^n on the n-th block has no solution with norm ≤ C'. So (UP) fails.

*(FD-U) and N142 imply (UP).* Let X be C-large for A and for B, J ⊂ N finite. The closure K_J of {(x_j(f))_{j∈J} : ‖f‖ ≤ 1} is a body which is C-large on A∩J and on B∩J, so ψ(C)-large on J. Applying this to b+δ1_J and approximating v ∈ K_J by elements of X we see that X is finitely C_1-large for every C_1 > ψ(C), and N142 gives the claim. It remains to show that (FD-U) implies N142.

*Proof of (FD-U) ⟹ N142.* Let X be finitely C-large; C ≥ 1 by Bessel's inequality. Put M = 2C, η = 1/(8M), s_i = η^{i−1}. We use the finite sets 𝒢(q), the sequences E^q and the numbers h(q) from the proof of Theorem A: ‖y‖ ≤ M for y ∈ 𝒢(q), |x_j(y)| ≤ E^q_j, and every b ≥ 0 supported in (0,q] with |b| ≤ 1 is solved on (0,q] by some y ∈ 𝒢(q). Let a ∈ ℓ²_+, |a| = 1. Choose 0 = h_0 < h_1 < … such that for all i ≥ 1
(4.1) |a1_{(h_i,∞)}| ≤ 2^{−i−1}s_{i+1}, |E^{h_k}1_{(h_i,∞)}| ≤ 4^{−i−3}s_{i+1} for all k < i.
Let I_i = (h_{i−1},h_i], τ_j = s_i for j ∈ I_i, and let D_i be the absolutely convex hull of 𝒢(h_i),
W = {Σ_is_it_iy_i : y_i ∈ D_i, t_i ≥ 0, Σ_it_i² ≤ 1}.

(a) *W is absolutely convex, compact in the norm of X, and ‖w‖ ≤ 2M on W.* The norm is at most MΣs_it_i ≤ M(1−η²)^{−1/2}. W is the image of the compact set {(t,(y_i)) : t ∈ [0,1]^N, Σt_i² ≤ 1, y_i ∈ D_i} (product topology) under a map which is continuous because Σ_{i>n}‖s_it_iy_i‖ ≤ M(Σ_{i>n}s_i²)^{1/2} → 0 uniformly. W consists of all sums Σs_iz_i, where the gauges p_i of the compact sets D_i satisfy Σp_i(z_i)² ≤ 1; so it is absolutely convex.

(b) *Let (Tw)_j = x_j(w)/τ_j. Then |Tw| ≤ Q = 2M/η for w ∈ W.* On I_l the vector s_it_ix(y_i)/s_l has the norm at most Mη^{i−l}t_i for i ≥ l, at most Mη^{−1}t_{l−1} for i = l−1, and by (4.1) at most 4^{−l−2}t_i for i ≤ l−2. By Minkowski's inequality |Tw| ≤ M/(1−η)+M/η+Σ_ll4^{−l−2} ≤ 2M/η, since M ≥ 2 and M/η = 8M².

(c) *Let A be the union of the I_i with odd i, B the union of the I_i with even i. For all n ∈ N and all b ≥ 0 supported on A∩(0,h_n], or on B∩(0,h_n], |b| ≤ 1, some w ∈ 2W has |x_j(w)| ≥ τ_jb_j on A∩(0,h_n] (on B∩(0,h_n]).* We treat A; i, k are odd and ≤ n in this step. Define t_i for i = n, n−1, … by
t_i = |b1_{I_i}|+2^{−i−1}+MΣ_{k≥i+2}η^{k−i}t_k.
Then |t| ≤ 1+(Σ_i4^{−i−1})^{1/2}+Mη²(1−η²)^{−1}|t| and Mη² = η/8 ≤ 1/128; so |t| ≤ 2. Choose y_i ∈ 𝒢(h_i) for i = n, n−1, … such that s_it_iy_i solves on I_i the right side
b^{(i)} = 1_{I_i}(s_ib+Σ_{k<i}s_kt_kE^{h_k}+Σ_{k>i}s_kt_k|x(y_k)|).
This is possible, because |b^{(i)}| ≤ s_it_i: the middle sum has by (4.1) the norm ≤ 4^{−i−2}s_iΣ_{k<i}t_k ≤ 4^{−i−2}s_i·2√i ≤ 2^{−i−1}s_i (here k < i means k ≤ i−2), and the last sum has the norm ≤ MΣ_{k≥i+2}s_kt_k. Then w = Σ_is_it_iy_i ∈ 2W and |x_j(w)| ≥ s_ib_j for j ∈ I_i.

(d) *Use of (FD-U).* Let m = h_n and K = {Q^{−1}((Tw)_j)_{j≤m} : w ∈ W}. By (a), (b) this is a body, and by (c) it is 2Q-large on A∩(0,m] and on B∩(0,m]. By (FD-U) it is ψ(2Q)-large on {1,…,m}. The sequence c_j = a_j/τ_j has by (4.1) |c|² ≤ 1+Σ_{i≥2}4^{−i} ≤ 2. So there is w_n ∈ √2ψ(2Q)Q^{−1}W with |x_j(w_n)| ≥ τ_jc_j = a_j for all j ≤ h_n. Here ‖w_n‖ ≤ √2ψ(2Q)·2M/Q = √2ηψ(2Q), and √2η = √2/(16C) ≤ 1/C, 2Q = 32M² = 128C².

(e) W is norm compact. So a subsequence of (w_n) converges in X to some w with ‖w‖ ≤ ψ(128C²)/C and |x_j(w)| ≥ a_j for all j ∈ N. ∎

**Remark 5.** The whole infinite problem is thus the passage from *two* fixed sets on which K is large to their union, in finite dimensions, with a bound that does not depend on the dimension. In (FD-U) the partition is fixed, while under (D) alone the part of the coordinates which one vector can serve depends on b. We do not know whether (FD-U) implies (FD-Q3).

## 5. One-sided sections

Let 𝒦 be the closure of {x(f) : f ∈ X, ‖f‖ ≤ 1} in ℓ². It is absolutely convex and weakly compact, 𝒦 ⊂ the unit ball of ℓ², and
(5.1) for v ∈ t𝒦 and δ > 0 there is f ∈ X with ‖f‖ ≤ t and |x(f)−v| ≤ δ.
Consider for M ≥ 1 and p, q ∈ N∪{0}
**(R_q)** for every b ≥ 0 supported in (0,q] there is v ∈ M|b|𝒦 with |v_j| ≥ b_j for j ≤ q and v_j = 0 for j > q;
**(L_p)** for every finitely supported b ≥ 0 with b_j = 0 for j ≤ p there is v ∈ M|b|𝒦 with |v_j| ≥ b_j for j > p and v_j = 0 for j ≤ p.

**Theorem C.** (a) If (R_q) holds for infinitely many q, then X is M'-large for N, for every M' > M.
(b) If (L_0) and (L_p) for infinitely many p hold, then X is M'-large for N, for every M' > M.

(The sheet, item (iv), proves this for solutions which vanish outside of an interval (p,q], for all p < q, with the loss of a factor.)

*Proof of (a).* Let (R_q) hold, κ = 1/q. As in Theorem A choose finitely many b^1,…,b^r ≥ 0 supported in (0,q], |b^i| ≤ 1+κ, such that every b ≥ 0 supported in (0,q] with |b| ≤ 1 satisfies b ≤ b^i for some i. Let θ = κq^{−1/2} and let v^i ∈ (1+2κ)M𝒦 be a solution of (R_q) for b^i+θ1_{(0,q]}, whose norm is ≤ 1+2κ. By (5.1) there is y^i ∈ X with ‖y^i‖ ≤ (1+2κ)M and |x(y^i)−v^i| ≤ min(θ,1/(qr)). Then |x_j(y^i)| ≥ b^i_j for j ≤ q, and the norm of (max_i|x_j(y^i)|)_{j>q} is ≤ Σ_i|(x(y^i)−v^i)| ≤ 1/q. So 𝒢_q = {y^1,…,y^r} satisfies (G1), (G2) of Lemma 1 with A = N, M_q = (1+2/q)M, ε_q = 1/q, for infinitely many q. ∎

*Proof of (b).* First, if (L_p) holds, it holds for all b ∈ ℓ²_+ vanishing on (0,p]: take the solutions v^n for b1_{(0,n]}, a weak limit point v of (v^n) lies in M|b|𝒦, v_j = lim v^{n_i}_j along a subsequence, so |v_j| ≥ b_j for j > p and v_j = 0 for j ≤ p.
Let a ∈ ℓ²_+, |a| = 1, 0 < ε ≤ 1. Increasing a slightly we may assume that a_j > 0 for all j. Let P = {p : (L_p) holds}, n_0 = 0, S_0 = 0. If n_{k−1} ∈ P and S_{k−1} ∈ X are chosen, let
b^{(k)} = 1_{(n_{k−1},∞)}((1+ε)a+|x(S_{k−1})|),
and let v^{(k)} ∈ M|b^{(k)}|𝒦 be a solution of (L_{n_{k−1}}) for b^{(k)}. Choose n_k ∈ P, n_k > n_{k−1}, with
|a1_{(n_k,∞)}|+|x(S_{k−1})1_{(n_k,∞)}|+|v^{(k)}1_{(n_k,∞)}| ≤ ε_k = ε2^{−k−4}/M,
then δ_k > 0 with δ_k ≤ ε_k and δ_k ≤ ε2^{−k−2}a_j for all j ≤ n_k, and by (5.1) F_k ∈ X with ‖F_k‖ ≤ M|b^{(k)}| and |x(F_k)−v^{(k)}| ≤ δ_k. Put S_k = S_{k−1}+F_k.
*Lower bounds.* Let n_{k−1} < j ≤ n_k. Then |x_j(S_k)| ≥ |v^{(k)}_j|−δ_k−|x_j(S_{k−1})| ≥ (1+ε)a_j−δ_k. For i > k we have v^{(i)}_j = 0, so |x_j(F_i)| ≤ δ_i ≤ ε2^{−i−2}a_j. Hence |x_j(S_l)| ≥ (1+ε)a_j−Σ_{i≥k}δ_i ≥ a_j for all l ≥ k.
*Norms.* ‖F_1‖ ≤ M(1+ε). For k ≥ 2 we have |b^{(k)}| ≤ (1+ε)|a1_{(n_{k−1},∞)}|+|x(S_{k−2})1_{(n_{k−1},∞)}|+|v^{(k−1)}1_{(n_{k−1},∞)}|+δ_{k−1} ≤ 4ε_{k−1}, so ‖F_k‖ ≤ 4Mε_{k−1} ≤ ε2^{−k−1}. So F = ΣF_k converges, ‖F‖ ≤ M(1+ε)+ε, and |x_j(F)| ≥ a_j for all j. ∎

**Lemma 2.** Let S ⊂ N, let F ⊂ N be finite and x_j ≠ 0 for j ∈ F. If X is C-large for S, then it is C'-large for S∪F with some C' < ∞.

*Proof.* A Banach space is not a finite union of proper closed subspaces, so some G_0 ∈ X has x_j(G_0) ≠ 0 for all j ∈ F. Let G = γG_0, γ = 4|F|/min_F|x_j(G_0)|, and c_0 = ‖G‖. Let a ∈ ℓ²_+, |a| = 1, and let Y ∈ X, ‖Y‖ ≤ C(1+2c_0), solve a+2|x(G)| on S. For λ ∈ [1,2] and j ∈ S we have |x_j(λG+Y)| ≥ a_j. For j ∈ F with a_j > 0 the set of λ ∈ [1,2] with |x_j(λG+Y)| < a_j is an interval of length ≤ 2a_j/|x_j(G)| ≤ 1/(2|F|). These intervals do not cover [1,2]. So some λ ∈ [1,2] gives a solution on S∪F with norm ≤ 2c_0+C(1+2c_0). ∎

**Theorem C** (continued). (c) Let x_j ≠ 0 for all j and M ≥ 1. Suppose that for each pair p < q in N at least one of the following two properties holds:
(R_{p,q}) for every b ≥ 0 supported in (p,q] some v ∈ M|b|𝒦 has |v_j| ≥ b_j on (p,q] and v_j = 0 for j > q;
(L_{p,q}) for every b ≥ 0 supported in (p,q] some v ∈ M|b|𝒦 has |v_j| ≥ b_j on (p,q] and v_j = 0 for j ≤ p.
Then X is C'-large for N with some C' < ∞.

*Proof.* By Ramsey's theorem there is an infinite set H ⊂ N such that (R_{p,q}) holds for all p < q in H, or (L_{p,q}) holds for all p < q in H. Let p_0 = min H. In the first case the proof of (a), applied to b supported in (p_0,q], q ∈ H, gives finite sets with (G1), (G2) for A = (p_0,∞). In the second case (L_p) holds for all p ∈ H, and the proof of (b) with n_0 = p_0 and n_k ∈ H gives solutions on (p_0,∞). In both cases X is M'-large for (p_0,∞), and Lemma 2 with F = (0,p_0] finishes the proof. ∎

**Corollary 1** (isometric case). If X is finitely C-large for every C > 1, then X is C-large for N, for every C > 1.

*Proof.* Let b ≥ 0 be finitely supported, |b| = 1, S = supp b, b_0 = min_Sb_j. **[Note of 30 December 2026, audit issue 5: b_0 is not used]** For 0 < κ ≤ 1 some f ∈ X with ‖f‖ ≤ 1+κ solves b on S. Let v = x(f). Then |v| ≤ 1+κ, |v_j| ≥ b_j, so Σ_{j∈S}(|v_j|²−b_j²)+Σ_{j∉S}|v_j|² ≤ (1+κ)²−1 ≤ 3κ. For κ → 0 a weak limit point v^0 of these v lies in 𝒦 (as v ∈ (1+κ)𝒦), and |v^0_j| = b_j on S, v^0_j = 0 outside of S. So (R_q) and (L_p) hold with M = 1 for all p, q. Theorem C gives the claim. ∎

**Corollary 2.** Let X be finitely C-large, and suppose that for infinitely many q the coordinate projection P_q (restriction to (0,q]) maps 𝒦 into M_1𝒦. Then X is M'-large for every M' > M_1C. (This holds for example if the restriction of the coordinates to (0,q] is induced by operators T_q on X, x_j(T_qf) = x_j(f) for j ≤ q and = 0 for j > q, with ‖T_q‖ ≤ M_1.)

*Proof.* If f ∈ X, ‖f‖ ≤ C|b|, solves b on (0,q], then v = P_qx(f) ∈ M_1C|b|𝒦 satisfies (R_q) with M = M_1C. ∎

## 6. One right side is not enough

By a compactness argument one might hope to treat each a separately. The following example shows that the finite subsystems for one a contain too little information, even if Bessel's inequality holds and the norms ‖x_j‖ do not tend to 0.

**Theorem D** (real or complex scalars). There are a separable Banach space X, functionals x_j with Bessel's inequality and ‖x_j‖ ≥ 1/2 for all j, and one a ∈ ℓ²_+ with |a| < 1, such that every finite subsystem |x_j(f)| ≥ a_j (j ∈ J, J finite) has a solution f with ‖f‖ ≤ 3, but no f ∈ X satisfies |x_j(f)| ≥ a_j for all j.

*Proof.* Let X = 𝕂⊕c_0⊕ℓ¹ with ‖(t,u,y)‖ = max(|t|,‖u‖_∞,‖y‖_1). Put r_n = 2^nn², σ_n = 2^{−n−10}r_n^{−3}, α_n = nσ_n/r_n, R_n = ⌈1/α_n⌉ ≤ 2/α_n. Let Λ_n be the set of all l ∈ Z with |l| ≤ r_n (𝕂 = R), or of all l ∈ Z+iZ with |Re l|, |Im l| ≤ r_n (𝕂 = C); it has at most (2r_n+1)² ≤ 9r_n² elements. The indices are 0 and (n,l,i), n ≥ 1, l ∈ Λ_n, 1 ≤ i ≤ R_n; y ∈ ℓ¹ is indexed by the triples (n,l,i), and
x_0(f) = t/2, x_{n,l,i}(f) = σ_n((l/r_n)t+u_n)+½y_{n,l,i}, a_0 = 1/4, a_{n,l,i} = α_n.
*Bessel.* |x_{n,l,i}(f)|² ≤ 2σ_n²(1+√2)²‖f‖²+½|y_{n,l,i}|². The sum of the first terms over l, i is at most 12σ_n²·9r_n²·(2/α_n)‖f‖² = 216σ_nr_n³n^{−1}‖f‖² = 216·2^{−n−10}n^{−1}‖f‖², and the sum over n is ≤ 0.2‖f‖². So Σ_j|x_j(f)|² ≤ (1/4+1/5+1/2)‖f‖².
*Norms and right side.* ‖x_0‖ = 1/2, and ‖x_{n,l,i}‖ ≥ 1/2 (unit vectors of ℓ¹). Σa_j² ≤ 1/16+Σ_n9r_n²(2/α_n)α_n² = 1/16+Σ_n18n2^{−n−10}r_n^{−2} < 1/8.
*Finite subsystems.* If n ≤ N for all (n,l,i) ∈ J, take t = 1, u_n = 3 for n ≤ N, u_n = 0 for n > N, y = 0. Then |x_0(f)| = 1/2, |x_{n,l,i}(f)| ≥ σ_n(3−√2) ≥ σ_n ≥ α_n for n ≤ N, since r_n ≥ n.
*No solution.* Let f = (t,u,y) satisfy all inequalities. Then |t| ≥ 1/2. Let n be so large that |u_n| ≤ |t| and n ≥ |t|. Let l be an element of Z (of Z+iZ) nearest to −u_nr_n/t. As |u_nr_n/t| ≤ r_n and r_n is an integer, l ∈ Λ_n, and |(l/r_n)t+u_n| ≤ |t|/(√2r_n) ≤ n/(√2r_n). So σ_n|(l/r_n)t+u_n| ≤ α_n/√2, and ½|y_{n,l,i}| ≥ (1−1/√2)α_n for all i ≤ R_n. Hence Σ_i|y_{n,l,i}| ≥ (2−√2)α_nR_n > 1/2. This holds for all large n and contradicts y ∈ ℓ¹. ∎

**Remark 6.** This is item (ix) of the sheet, multiplied by small numbers σ_n so that Bessel's inequality holds, with a part in ℓ¹ that keeps the norms of the functionals from below; the lattice Z+iZ gives the complex case. **[Note of 30 December 2026, audit issue 2: of Theorem D. It does not give the complex case of item (ix), where the finite subsystems are solvable with one bound for all right sides]** X is not finitely large for these functionals: if b = R_n^{−1/2} on the indices (n,0,i), i ≤ R_n, and f solves b, then |σ_nu_n| ≥ ½R_n^{−1/2} or |y_{n,0,i}| ≥ R_n^{−1/2} for all i ≤ R_n; so ‖f‖ ≥ min(1/(2σ_nR_n^{1/2}), R_n^{1/2}), and this tends to ∞. So a proof of N142 for one a must use the hypothesis for other right sides. As X is separable, it is realized in L² by f ↦ Σ_jx_j(f)ψ_j+Tf with an orthonormal system (ψ_j) and an injective operator T of small norm into the orthogonal complement of all ψ_j.

## 7. Bang's theorem with phases: bodies with an approximate Riesz map

In this section the scalars are real, ⟨v,y⟩ = Σv_jy_j on R^m. If K is the coefficient body of a system of vectors x_j in a Hilbert space, then V(y) = (⟨Σ_iy_ix_i,x_j⟩)_j is linear, symmetric and positive, and Bang's choice of signs solves all right sides. We show that this is stable: V may be nonlinear and non-symmetric with an error ε in ℓ², if K contains a multiple of the ball of radius ε. No relation between ε and m is needed.

**Theorem E.** Let K ⊂ B_2^m be a body, {1,…,m} = A∪B, 0 < ε ≤ 1, 0 < c_0 ≤ 1 ≤ C, and let V: R^m → R^m satisfy
(V1) V(y) ∈ C|y|K for all y;
(V2) |V(Σ_iy_i)−Σ_iV(y_i)| ≤ εΣ_i|y_i| for all finite families (y_i) in R^m;
(V3) |⟨V(y),y'⟩−⟨V(y'),y⟩| ≤ ε|y||y'| for all y, y';
(V4) ⟨V(y),y⟩ ≥ c_0|y|² if supp y ⊂ A or supp y ⊂ B;
(V5) εB_2^m ⊂ CK.
Then K is (72C/c_0)-large on {1,…,m}.

*Proof.* Let a_j ≥ 0, |a| = 1; we may assume a_j > 0. **[Note of 30 December 2026, audit issue 6: because K is compact]** Put δ = c_0/4 and ρ = 32ε/c_0. A *vertex* is a vector y with |y_j| = a_j for all j. A *phase* starts with a vertex y_0 and v_0 = V(y_0). If the vertex y_{t−1} and v_{t−1} are defined, let
S = {j : sgn(y_{t−1,j})v_{t−1,j} < δa_j}.
If |a1_S| < 2ρ, the whole process stops. Otherwise one of the sets S∩A, S∩B, say S∩A, has |a1_{S∩A}| ≥ ρ. Let h_t = −2y_{t−1}1_{S∩A}, y_t = y_{t−1}+h_t (the signs on S∩A are changed; y_t is a vertex), v_t = v_{t−1}+V(h_t). Then |h_t| = 2|a1_{S∩A}| ∈ [2ρ,2]. The phase ends at the first T with H = Σ_{t≤T}|h_t| ≥ 1; so H ≤ 3. The next phase starts with the vertex y_T, with V(y_T) in place of v_T.

*Gain.* w_t = ⟨v_{t−1},h_t⟩+½⟨V(h_t),h_t⟩ ≥ −2δ|a1_{S∩A}|²+½c_0|h_t|² = ½(c_0−δ)|h_t|² ≥ (3c_0/8)|h_t|². So Σ_{t≤T}w_t ≥ (3c_0/8)·2ρ·H ≥ (3c_0/4)ρ = 24ε for a complete phase.

*Potential.* Let P(y) = ½⟨V(y),y⟩. By (V1) |P(y)| ≤ C/2 on vertices. For a complete phase we have by (V2) V(y_T) = V(y_0)+Σ_tV(h_t)+e, |e| ≤ ε(1+H), and by (V3)
2P(y_T) = ⟨V(y_0)+Σ_iV(h_i),y_0+Σ_th_t⟩+⟨e,y_T⟩
 = 2P(y_0)+2Σ_t⟨V(y_0),h_t⟩+Σ_t⟨V(h_t),h_t⟩+2Σ_{i<t}⟨V(h_i),h_t⟩+R = 2P(y_0)+2Σ_tw_t+R,
|R| ≤ ε(1+H)+εH+εΣ_{i<t}|h_i||h_t| ≤ ε(1+H)² ≤ 16ε. Hence P(y_T) ≥ P(y_0)+24ε−8ε = P(y_0)+16ε. So there are at most C/(16ε)+1 complete phases, and the process stops.

*End.* The process stops inside a phase with H < 1. So the last v = v_{t−1} is in 2CK by (V1), |v_j| ≥ δa_j for j ∉ S, and |a1_S| < 2ρ. Let u_j = δa_j sgn(v_j) for j ∈ S (sgn 0 = 1) and u_j = 0 for j ∉ S. Then |u| ≤ 2δρ = 16ε, so u ∈ 16CK by (V5), v+u ∈ 18CK and |v_j+u_j| ≥ δa_j for all j. Dividing by δ = c_0/4 we get the claim. ∎

**Remark 7.** (a) Complex scalars: the same proof works for K ⊂ C^m with the real pairing Re Σv_jȳ_j and sgn(y_j)v_j replaced by Re(ȳ_jv_j)/a_j; the changes of sign y_j → −y_j suffice.
(b) Without phases, i.e. with the maximum of P over all vertices, one gets only a bad set S with |a1_S|² ≤ C'ε, because P is quadratic only up to an error of order ε. The path sums V(y_0)+ΣV(h_t) make the error proportional to the length H of the path, and H ≤ 3 is long enough to gain cρ.

**Corollary 3** (twisted sums of two Hilbert spaces). For C ≥ 1 there is C' = C'(C) with the following property. Let 0 < ε ≤ 1, let K ⊂ B_2^m be a body and {1,…,m} = A∪B (disjoint), and suppose
(T1) for every β ∈ R^B there is v ∈ C|β|K with v_j = β_j for all j ∈ B;
(T2) if v ∈ K and v_j = 0 for all j ∈ B, then |v| ≤ Cε; conversely every v with |v| ≤ ε, v_j = 0 on B, is in CK;
(T3) for every y ∈ R^A some v ∈ K has Σ_{j∈A}y_jv_j ≥ |y|/C.
Then K is C'-large on {1,…,m}.

(If N(y) = sup_{v∈K}⟨v,y⟩ is the norm of Σy_jx_j, then (T1) says that the x_j, j ∈ B, are equivalent to an orthonormal basis, (T2) that the images of x_j/ε, j ∈ A, in the quotient by their span Y_B are equivalent to an orthonormal basis, and (T3) with K ⊂ B_2^m the same for the x_j, j ∈ A. The nontrivial case is ε → 0. The Kalton–Peck spaces are of this type.)

*Proof.* We write v = (v_A,v_B). For a ≥ 0, |a| = 1, take v ∈ CK with v_B = a_B by (T1), and u with u_B = 0, u_j = a_j sgn(v_j) on A. By (T2) u ∈ (C/ε)K, and v+u solves a. So K is (C+C/ε)-large, and we may assume ε ≤ 1/(48C⁶).
*The maps θ and z.* For β ∈ R^B choose θ(β) ∈ R^A with (θ(β),β) ∈ C|β|K, odd and homogeneous in β. For β = Σβ_i the vector (Σθ(β_i)−θ(β),0) is in 2C(Σ|β_i|)K, so by (T2)
(7.1) |Σθ(β_i)−θ(Σβ_i)| ≤ 2C²εΣ|β_i|, |θ(β)| ≤ C|β|.
Let y ∈ R^A. By the Hahn–Banach theorem inf{N(y−z) : z ∈ R^B} = max{⟨v,y⟩ : v ∈ K, v_B = 0} ≤ Cε|y|. Choose z(y) ∈ R^B, odd and homogeneous in y, with N(y−z(y)) ≤ 2Cε|y|. Since (θ(β),β) ∈ C|β|K,
(7.2) |⟨θ(β),y⟩−⟨β,z(y)⟩| ≤ 2C²ε|β||y|.
This implies |z(y)| ≤ (C+2C²ε)|y| ≤ 3C²|y| (β = z(y)) and |z(Σy_i)−Σz(y_i)| ≤ 4C²εΣ|y_i|. As K ⊂ B_2^m, (T3) gives |z(y)| ≥ N(z(y)) ≥ N(y)−2Cε|y| ≥ |y|/(2C).
*The map V.* Let β(y) = y_B+z(y_A), |β(y)| ≤ 4C²|y|, and V(y) = (θ(β(y)),β(y)) ∈ 4C³|y|K. For a family (y_i) let d = β(Σy_i)−Σβ(y_i), |d| ≤ 4C²εΣ|y_i|. By (7.1), applied to the vectors β(y_i) and d,
|V(Σy_i)−ΣV(y_i)| ≤ |d|+|θ(d)|+2C²ε(Σ|β(y_i)|+|d|) ≤ (4C²+4C³+16C⁴)εΣ|y_i| ≤ ε'Σ|y_i|, ε' = 24C⁴ε ≤ 1.
By (7.2) ⟨V(y),y'⟩ = ⟨θ(β(y)),y'_A⟩+⟨β(y),y'_B⟩ differs from ⟨β(y),β(y')⟩ by at most 8C⁴ε|y||y'|; so (V3) holds with ε'. If supp y ⊂ B, then ⟨V(y),y⟩ = |y|². If supp y ⊂ A, then by (7.2) ⟨V(y),y⟩ ≥ |z(y)|²−2C²ε|z(y)||y| ≥ |y|²/(4C²)−6C⁴ε|y|² ≥ |y|²/(8C²). So (V4) holds with c_0 = 1/(8C²). Finally let |v| ≤ ε. Then (θ(v_B),v_B) ∈ CK and |v_A−θ(v_B)| ≤ 2Cε, so v ∈ (C+2C²)K ⊂ 3C²K, and ε'B_2^m ⊂ 72C⁶K. Theorem E with 72C⁶, c_0 and ε' shows that K is C'-large with C' = 72·72C⁶·8C². ∎

**Remark 8.** So a body with one scale ε of nonlinearity is no counterexample to (FD-U). If the images of the x_j in the quotient have very different sizes ε_j, then the precision ε_j which is needed for a coordinate j is much finer than the errors which other coordinates cause, and the proof does not apply; see Section 9.

## 8. N142 follows from the stability of largeness under small perturbations

Item (vi) of the sheet proves N142 for homogeneous Banach spaces on the circle if finite largeness is stable under small perturbations of the system; the proof uses convolution operators. We show that no structure of X is needed: N142 follows from the following finite-dimensional statement.
**(FD-S)** *For every C ≥ 1 there are ε = ε(C) ∈ (0,1] and C' = C'(C) < ∞ such that: if Z is a normed space, x_j, x'_j ∈ Z* (j ≤ m, any m), |x(f)| ≤ ‖f‖ and |x'(f)−x(f)| ≤ ε‖f‖ for all f ∈ Z, and Z is C-large for {x_j : j ≤ m}, then Z is C'-large for {x'_j : j ≤ m}.*
(One may take dim Z < ∞, passing to the quotient by the common kernel of all x_j, x'_j.) So (FD-S) says that largeness is an open property, with a radius which depends on the constant only.
(FD-Q3) implies (FD-S): if f solves b with ‖f‖ ≤ C|b|, then Σb_j|x_j(f)| ≥ |b|² ≥ |b|‖f‖/C, so Σb_j|x'_j(f)| ≥ (1/C−ε)|b|‖f‖, i.e. the dual condition is stable; take ε = 1/(2C). **[Note of 30 December 2026, audit issue 4: the system (1+ε)^(−1)x' satisfies Bessel's inequality, and for ε = 1/(2C) the dual condition with the constant 1/(2C+1)]**

**Theorem F.** (FD-S) implies N142. More precisely, if X is finitely C-large and C_1 > C, then X is C''-large for N for every C'' > C'(C_1).

*Step 1: reduction to ℓ¹.* By rational approximation there is a countable set {y_1,y_2,…} in the unit ball of X such that for every finitely supported b ≥ 0, |b| = 1, some C_1y_i solves b on the support of b. Let Qz = Σz_iy_i for z ∈ Z = ℓ¹. Then ‖Q‖ ≤ 1, the functionals x_j∘Q ∈ ℓ^∞ satisfy Bessel's inequality on Z, and Z is finitely C_1-large for them. If Z is C''-large for them, then so is X (take f = Qz). So we may assume X = Z = ℓ¹, x_j ∈ ℓ^∞, with C_1 in place of C.

*Step 2: finite rank operators.* For every i there is S_i: ℓ¹ → ℓ¹ of finite rank with ‖S_i‖ ≤ 1 and ‖x_j∘S_i−x_j‖ ≤ 2^{−i} for j ≤ i. Indeed, the points (x_j(e_n))_{j≤i}, n ∈ N, form a bounded set in 𝕂^i. So N is the union of finitely many disjoint sets Ω_1,…,Ω_r such that |x_j(e_n)−x_j(e_{n'})| ≤ 2^{−i} for n, n' in the same Ω_ρ and j ≤ i. Choose n_ρ ∈ Ω_ρ and put S_ie_n = e_{n_ρ} for n ∈ Ω_ρ.

*Step 3: almost commuting pairs.* We write x: Z → ℓ², f ↦ x(f), and P_i for the projection of ℓ² onto the first i coordinates. **Claim.** For every N_0 and η > 0 there are an operator S on Z of finite rank with ‖S‖ ≤ 1 and a diagonal operator D = diag(d_j) with 0 ≤ d_j ≤ 1, d_j = 1 for j ≤ N_0, d_j = 0 for all large j, such that ‖xS−Dx‖_{Z→ℓ²} ≤ η.
*Proof.* Let V_i = xS_i−P_ix, an operator of finite rank with ‖V_i‖ ≤ 2. For h ∈ ℓ² put x*h = Σh_jx_j; the series converges in Z* and ‖x*h‖ ≤ |h|. The transposed operator is V_i*h = (x*h)∘S_i−x*(P_ih). By Step 2, ‖S_i‖ ≤ 1 and P_ih → h we have ‖V_i*h‖ → 0 for every h ∈ ℓ². Let Ω be the product of the unit ball of Z** with the weak* topology and of the unit ball of ℓ² with the weak topology; Ω is compact. The functions φ_i(F,h) = F(V_i*h) are continuous on Ω, because V_i has finite rank, sup_Ω|φ_i| = ‖V_i‖ ≤ 2, and φ_i → 0 at every point of Ω. By the dominated convergence theorem φ_i → 0 weakly in C(Ω), and by Mazur's theorem some convex combination Σ_{i≥N_0}c_iφ_i has norm ≤ η in C(Ω). This means ‖Σc_iV_i‖ ≤ η. Put S = Σc_iS_i, D = Σc_iP_i; then d_j = Σ_{i≥max(j,N_0)}c_i. ∎

*Step 4: a slowly decreasing diagonal operator.* Let a ∈ ℓ²_+, |a| = 1, 0 < δ ≤ 1, ε = ε(C_1), t_k = 1/k, μ_k = t_k−t_{k+1}; so Σ_{l≥k}μ_l = t_k and Σμ_k = 1. Choose N_0 with |a1_{(N_0,∞)}| ≤ δt_2/2. If N_{k−1} is chosen (k ≥ 1), let (S^k,D^k), D^k = diag(d^k_j), be a pair as in Step 3 with N_{k−1} in place of N_0 and
(8.1) ‖E^k‖ ≤ ε2^{−k−1}t_{k+2}, E^k = xS^k−D^kx.
Then choose N_k > N_{k−1} so large that d^k_j = 0 for j > N_k, |a1_{(N_k,∞)}| ≤ δ2^{−k−1}t_{k+2}, and
(8.2) |x(S^if)1_{(N_k,∞)}| ≤ ε2^{−i−k−1}t_{k+2}‖f‖ for all f ∈ Z and all i ≤ k.
The last condition can be satisfied, because xS^i has finite rank. Put S = Σμ_kS^k, ‖S‖ ≤ 1, D = Σμ_kD^k = diag(D_j). If N_{k−1} < j ≤ N_k, then d^l_j = 1 for l > k and d^l_j = 0 for l < k. Hence
(8.3) D_j = 1 for j ≤ N_0, t_{k+1} ≤ D_j ≤ t_k for N_{k−1} < j ≤ N_k, k ≥ 1.

*Step 5: the perturbed system.* Let x'_j = D_j^{−1}x_j∘S ∈ Z*. We claim |x'(f)−x(f)| ≤ ε‖f‖. We have x'_j(f)−x_j(f) = D_j^{−1}Σ_kμ_k(E^kf)_j. Fix k. For j ≤ N_{k+1} we have D_j^{−1} ≤ 1/t_{k+2}, so by (8.1) this part of (D_j^{−1}(E^kf)_j)_j has norm ≤ ε2^{−k−1}‖f‖. For N_l < j ≤ N_{l+1}, l ≥ k+1, we have d^k_j = 0, so (E^kf)_j = x_j(S^kf), and D_j^{−1} ≤ 1/t_{l+2}; by (8.2) this part has norm ≤ ε2^{−k−l−1}‖f‖. The sum over l ≥ k+1 is ≤ ε2^{−k−1}‖f‖. So the k-th term contributes at most μ_kε2^{−k}‖f‖, and Σ_kμ_kε2^{−k} ≤ ε.

*Step 6: solution in the bidual and return to Z.* Let b_j = a_j/D_j. By (8.3) and the choice of N_k, |b|² ≤ 1+Σ_{k≥1}t_{k+1}^{−2}|a1_{(N_{k−1},∞)}|² ≤ 1+Σ_{k≥1}δ²4^{−k} ≤ 1+δ². For every n the space Z is C_1-large for x_1,…,x_n. By (FD-S) it is C'(C_1)-large for x'_1,…,x'_n, and there is f_n ∈ Z with ‖f_n‖ ≤ (1+δ)C'(C_1) and |x'_j(f_n)| ≥ b_j for j ≤ n. Let F ∈ Z** be a weak* cluster point of (f_n). Then ‖F‖ ≤ (1+δ)C'(C_1) and |F(x'_j)| ≥ b_j for all j. As S^k has finite rank, S^k = Σ_νu_ν(·)w_ν (finite sum, u_ν ∈ Z*, w_ν ∈ Z), its bitransposed operator maps F to S^k**F = Σ_νF(u_ν)w_ν ∈ Z, and ‖S^k**F‖ ≤ ‖F‖. Let f = Σ_kμ_kS^k**F ∈ Z. Then ‖f‖ ≤ ‖F‖ and
x_j(f) = Σ_kμ_kF(x_j∘S^k) = F(x_j∘S) = D_jF(x'_j), |x_j(f)| ≥ D_jb_j = a_j for all j ∈ N. ∎

**Corollary 4** (no loss in the constant). **[Note of 30 December 2026, audit issue 1b: this is Theorem 2(c) of `paper/coefficient-problem-reduction`, with a second proof]** Let 0 < c_0 < 1 and suppose that (FD-Q3) holds for this one number, L(c_0) < ∞. Then every X which is finitely C-large with some C < 1/c_0 is large.

*Proof.* Let C < C_1 < 1/c_0 and let ε > 0 be so small that (1/C_1−ε)/(1+ε) ≥ c_0. In the proof of Theorem F use this ε. For every n the system (1+ε)^{−1}x'_j, j ≤ n, on Z satisfies Bessel's inequality, and by the computation before Theorem F it satisfies the dual condition with the constant c_0. (FD-Q3), applied to the closure of its coefficient body in 𝕂^n, shows that Z is C'-large for x'_1,…,x'_n with every C' > L(c_0). Step 6 remains unchanged. ∎

So N142 for spaces with C close to 1 needs (FD-Q3) only for nearly isometric bodies (c close to 1): for every unit vector b ≥ 0 some v ∈ K has ||v|−b| ≤ (2−2c)^{1/2}. In the same way (FD-S) for C = 1 is equivalent to (FD-Q3) for all c in some interval (1−ε_0,1): if K has the property (D) with such a c and v^b ∈ K satisfies ||v^b|−b| ≤ (2−2c)^{1/2} for the unit vectors b ≥ 0, apply (FD-S) to Z = ℓ¹(I), I the set of these b, x(e_b) = (sgn(v^b_j)b_j)_j, x'(e_b) = v^b.

**Theorem G** (bounded maximal spill; no hypothesis on stability). Let X be finitely C-large, λ ≥ 1. Suppose that there are weakly compact operators S_i on X (for example of finite rank), i ∈ N, with ‖S_i‖ ≤ λ, and numbers d^i_j ∈ [0,1], such that d^i_j = 0 for all j ≥ j(i), such that d^i_j → 1 and ‖x_j∘S_i−x_j‖ → 0 for i → ∞ and every fixed j, and
(8.4) sup_iΣ_j‖x_j∘S_i−d^i_jx_j‖²_{X*} < ∞.
Then X is C'-large for N, for every C' > λC.

*Proof.* Let Λ = ℓ²(X*) be the space of all sequences V = (V_j) in X* with the norm |||V||| = (Σ‖V_j‖²)^{1/2}. The sequence V^i = (x_j∘S_i−d^i_jx_j)_j is bounded in Λ and V^i_j → 0 in X* for every j. As Λ* = ℓ²(X**), V^i → 0 weakly in Λ. By Mazur's theorem, for every N_0 and η > 0 there is a finite convex combination S = Σc_iS_i, D = diag(Σ_ic_id^i_j) with |||xS−Dx||| ≤ η, where all i are so large that d_j ≥ 1−η for j ≤ N_0. Replacing these d_j by 1 we change the norm by at most ηN_0^{1/2}. So we find pairs as in Step 3, with |||·||| in place of the operator norm, d_j = 1 for j ≤ N_0 and ‖S‖ ≤ λ. Moreover Σ_j‖x_j∘S‖² < ∞, by (8.4) and since d^i_j = 0 for large j. So Steps 4 and 5 can be repeated for X, with any ε ∈ (0,1/C), with |||E^k||| in (8.1) and with (Σ_{j>N_k}‖x_j∘S^i‖²)^{1/2} ≤ ε2^{−i−k−1}t_{k+2} in (8.2). They give D, S with ‖S‖ ≤ λ and x'_j = D_j^{−1}x_j∘S such that the numbers τ_j = ‖x'_j−x_j‖ satisfy |τ| ≤ ε. Let b_j = a_j/D_j, |b| ≤ 1+δ, and θ = C(1+δ)/(1−Cε). For every n some f_n ∈ X with ‖f_n‖ ≤ C|b+θτ| ≤ C(1+δ+θε) = θ solves b+θτ on (0,n]. Then |x'_j(f_n)| ≥ b_j+θτ_j−‖f_n‖τ_j ≥ b_j for j ≤ n. Now Step 6 applies: S^k is weakly compact, so S^k**F ∈ X for F ∈ X**, and f = Σμ_kS^k**F satisfies |x_j(f)| ≥ a_j for all j, ‖f‖ ≤ λθ. Let δ, ε → 0. ∎

**Corollary 5.** Let X be finitely C-large, M ≥ 1, B < ∞. Suppose that for infinitely many q there is a finite set 𝒢_q in the ball of radius M of X such that
(i) for every f ∈ X, ‖f‖ ≤ 1, some y ∈ 𝒢_q satisfies |x_j(y)−x_j(f)| ≤ 1/q for all j ≤ q,
(ii) Σ_{j>q}max_{y∈𝒢_q}|x_j(y)|² ≤ B².
Then X is C'-large for N, for every C' > MC.

*Proof.* Let C_1 > C, let y_1, y_2, … be as in Step 1, and let Z = ℓ¹(I), where I is the disjoint union of N and of the sets 𝒢_q. Let Qe_n = y_n for n ∈ N and Qe_y = y/M for y ∈ 𝒢_q; so ‖Q‖ ≤ 1, and Z is finitely C_1-large for the functionals x_j∘Q. For ι ∈ I choose y(ι) ∈ 𝒢_q as in (i) for f = Qe_ι, and let S_qe_ι = Me_{y(ι)}, where y(ι) is taken in the copy of 𝒢_q in I. Then S_q has finite rank, ‖S_q‖ ≤ M and (x_jQ)(S_qe_ι) = x_j(y(ι)). So ‖x_jQS_q−x_jQ‖ ≤ 1/q for j ≤ q, ‖x_jQS_q‖ ≤ max_{𝒢_q}|x_j(y)| for j > q, and (8.4) holds with d^q_j = 1 for j ≤ q, d^q_j = 0 for j > q, and the bound 1+B². By Theorem G Z is C'-large for the x_jQ, C' > MC_1, and so is X. ∎

In Lemma 1 the maximal spill has to tend to 0; here it is enough that it stays bounded. (Corollary 2 is the case x_j∘S_q = x_j for j ≤ q, x_j∘S_q = 0 for j > q, if such operators exist.)

**Remark 9.** (a) *N142 is thus reduced to a question about solutions which are stable:* how can one solve |x_j(f)+T_j(f)| ≥ a_j if T: Z → ℓ² is linear with a norm as small as we like, depending on C only? If f solves a right side Ra, R > 2, then this holds for all j outside of a set S with |a1_S| ≤ 2εC, but coordinates with a_j ≪ ε may be destroyed. (b) The set of all systems with the dual condition (D) is open, and (FD-Q3) says that L is bounded on it by a function of c. (FD-S) says only that L is locally bounded, with a radius and a bound depending on L. Already for C = 1 (nearly isometric bodies) successive corrections alone cannot prove it: this is the situation of the correction game in target duality-coefficient-problem-9, Theorem B, where every strategy costs at least c(η)(ln m)^{η²/24}. **[Note of 30 December 2026, audit issue 7: this is about strategies in the correction game, in which the full answer ±u is added and each sign is chosen at once; see `paper/coefficient-problem-corrections`, Theorem 1(b)]** (c) If X itself has operators S_i of finite rank with sup‖S_i‖ < ∞ and x_j∘S_i → x_j in X* for every j, Step 1 is not needed, and it is enough to know (FD-S) for the space X and the systems x∘S, S in the closed convex hull of such operators. For convolution operators this is item (vi) of the sheet. (d) (FD-S) holds in the exact case, where for every b ∈ 𝕂^m some f ∈ Z has x(f) = b, ‖f‖ ≤ C|b|: then for ε < 1/C the operator x' = x+T is onto, too (iteration), with the constant C/(1−εC).

## 9. What remains

1. *Three descriptions of the difficulty.* (a) By Lemma 1 only the spill of a solution on (0,q] into the next interval (q,h(q)] matters, and by Theorem A one can avoid it by leaving out every second block. By Theorem B the question is then finite-dimensional: K is large on A (the blocks with odd numbers) and on B (even numbers); is it large on A∪B? (b) By Corollary 5 the spill does no harm as long as its maximal function over a net of approximants stays bounded in ℓ². (c) By Theorem F it is enough that largeness is stable under perturbations of the system which are small in the operator norm. Both (FD-U) and (FD-S) are formally weaker than (FD-Q3), and each of them implies N142. We do not know whether N142 implies one of them, whether they imply each other, or whether one of them implies (FD-Q3).
2. *Small A.* If |A| = n, then (FD-U) holds with a constant depending on C and n: as in Lemma 2 take G ∈ 4nCK with |G_j| ≥ 4nb_j on A, Y ∈ C(1+8nC)K which solves b+2|G| on B, and λG+Y with a suitable λ ∈ [1,2]; the constant is at most 8nC+C(1+8nC). In the same way (FD-S) holds for perturbations T of rank n if ε ≤ 1/(2Cn^{1/2}): then τ_j = sup_{‖f‖≤1}|T_jf| satisfies |τ| ≤ εn^{1/2}, and a solution f of b+2C|b|τ for the system x has ‖f‖ ≤ 2C|b| and |x_j(f)+T_jf| ≥ b_j. So in a counterexample to N142 the obstruction cannot be controlled by a bounded number of functionals.
3. *A counterexample to N142* must have the following properties: the bad right sides a satisfy Σ_{q<j≤h(q)}a_j^{2/3} ≥ c(a) > 0 for all large q (Theorem A′); for every enumeration of the indices and every infinite set H of boundaries both one-sided section properties fail with every constant (Theorem C, also in the Ramsey form); the two halves A and B of Theorem A are large; (FD-U), (FD-S) and (FD-Q3) fail; for every M the maximal spill of nets in Corollary 5 tends to infinity with q; the coordinate projections are not uniformly bounded on the closed coefficient body along any infinite subsequence. Moreover X is not reflexive: solutions v ∈ t𝒦 always exist, because t𝒦 is weakly compact, but they must not be images of elements of X.
4. *The exact case.* Suppose that right sides on A, and right sides on B, can even be interpolated: for every b ∈ R^A some v ∈ C|b|K has v_j = b_j on A, and similarly for B. By the Hahn–Banach theorem this means N(y) ≥ |y|/C for y ∈ R^A and for y ∈ R^B, where N is the support function of K. By Farkas' lemma v ∈ LK with |v_j| ≥ a_j for all j exists if and only if there is a sign vector s with N((s_jλ_j)) ≥ L^{−1}Σλ_ja_j for all λ ≥ 0. So the exact case of (FD-U) is the following question. *Let N be a norm on ℓ²_n⊕ℓ²_m with N(y) ≤ |y| for all y and N(y) ≥ |y|/C on each of the two summands. Is there for every a ∈ R^{n+m}_+, |a| = 1, a sign vector s with N((s_jλ_j)) ≥ c(C)Σλ_ja_j for all λ ≥ 0?* For C < √2 it is easy (alternating corrections on A and on B converge, and all values on A∪B can be interpolated). For C ≥ √2 the two spaces can be glued by arbitrary odd maps: K = absconv{(b,φ(b)), (θ(β),β)} with |φ(b)| ≤ |b|, |θ(β)| ≤ |β|. Corollary 3 is the case in which the distance of y ∈ R^n to R^m in the norm N is comparable to ε|y|. (Numerical, no proof: for n = m ≤ 4, C ∈ {1.5, 2, 3, 6} and flat a a minimization over K found no body worse than the direct sum K = conv(B_2^n∪B_2^m)/C, for which the best constant is √2C.)
5. *Twisted sums.* Corollary 3 excludes the simplest non-Hilbertian candidates for (FD-U). The natural next case is a twisted sum in which the images of the x_j, j ∈ A, in the quotient have norms ε_j of many different orders. Then K∩R^A is an ellipsoid with half-axes ε_j. More generally K∩R^A may be any body which is not large; the errors in the approximate additivity are then elements of K∩R^A.
