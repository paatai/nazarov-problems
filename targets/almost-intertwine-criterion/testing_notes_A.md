Curated by Paata Ivanisvili

# Testing conditions on arcs for rank r ≥ 2 (notes to N013, version A)

*Note of 29 December 2026: the question of this file is answered. For every finite rank the tests on indicators of arcs times constant vectors suffice, and a matrix Poisson-A₂ condition follows from them: `paper/matrix-two-weight-cauchy`, Theorem 1.2 (two paper audits).*

- Start of the extra task: Tue Dec 29 2026, 09:52 PST (Pacific). End: Tue Dec 29 2026, 10:52 PST (Pacific).
- Question: for finite rank r ≥ 2 and singular U₁, U₂, can the condition sup_nρ(T_n(M_A)T_n(M_B)) < ∞ be replaced by a matrix Poisson-A₂ condition and testing conditions on arcs with constant vectors, as for r = 1 (Lacey, Sawyer, Shen, Uriarte-Tuero 2014; Lacey 2014; Hytönen 2018)?
- Marks: [proved], [sketch], [heuristic]. The proof of Theorem A uses one quoted theorem (Culiuc–Treil), the proof of Theorem B one quoted theorem (Hytönen, the scalar case).
- Programs in `code_blind_A/`: `check_testing_tree.py`, `check_monotonicity.py`, `check_positive_kernels.py`, `search_ratio.py`.

## 0. Outcome

1. **[proved] Special case: yes.** If the two matrix measures live on a set with a uniformly separated tree structure (Cantor type sets), the A₂ condition and the testing conditions with constant vectors are sufficient (a) if the ratios δ_k ≤ 1/8 of the tree satisfy Σδ_k² < ∞, for every r; (b) if no arc loses mass too fast in any direction (a doubling type condition). (c) For a tree with n generations and fixed ratio δ the testing theorem holds with a loss of at most 1 + log n/log(1/δ). This is Theorem A.
2. **[proved] A special case which uses the orthogonal densities: yes, without any loss.** Let r = 2, M_A = vvᵀν, M_B = wwᵀν with v = (1,F), w = (F,−1), where F is the Hilbert transform of a measure μ ≥ 0. So both matrix measures live on the same singular measure ν, their densities are orthogonal, and the solution is a nonnegative operator up to a diagonal. If μ and ν live on one separated tree (any number of generations, no doubling condition) and the diagonal is bounded, then the testing conditions with constant vectors are sufficient. This is Theorem B in Section 4.3.
3. **[proved] Where the scalar proof breaks.** The scalar proof needs that a positive measure dominates each of its parts ("monotonicity"), and that the arcs with large energy have a Carleson packing. For r = 2 the first statement is false, and the argument that gives the second one fails (Section 3, exact examples). On separated trees exactly one form remains to be estimated, see (7); Theorem A (b) shows that only the pairs (arc S, direction e) matter for which ⟨M_A(S)e,e⟩ is at most of the order δ²⟨M_A(S′)e,e⟩ (S′ = the parent of S), where e depends on S.
4. **[heuristic]** No counterexample was found. Two natural constructions were tried; Section 5 explains why they fail. By Theorem A (c), a counterexample on a separated tree with fixed δ needs at least exp(cN) generations to produce the ratio N between the norm and the constants of the conditions. So a numerical search with few points cannot decide the question.
5. The general case r ≥ 2 remains **open** in these notes.

The orthogonality of the densities follows from the A₂ condition (Lemma 0). Alone it is not an additional help: if M_A and M_B have disjoint supports, it is trivially true and says nothing. It helps if both measures live on the same scalar measure and the kernel is positive (Theorem B).

## 1. Setting and necessary conditions

Let K = BA*, M_A, M_B as in Theorem 1. We may replace H₁ by the closed span of U₁^kAℂʳ and H₂ by the closed span of U₂^kBℂʳ, since S_n lives there. The map Σ_kζ^kc_k ↦ Σ_kU₁^kAc_k extends to a unitary operator from L²(M_A) (ℂʳ-valued functions, ‖f‖² = ∫⟨dM_A f,f⟩) onto the first space. In this picture U₁ is the multiplication by ζ, A c is the constant function c, and A*f = ∫dM_A f. The same holds for U₂, B, L²(M_B). So

  R_tf(x) = ∫ dM_A(y)f(y)/(x − ty), R_t: L²(M_A) → L²(M_B), 0 < t < 1,  (1)

because Σ_kt^kx^{−k−1}y^k = 1/(x − ty) on 𝕋. By Theorem 1 (b), (1) of the main file is solvable if and only if sup_t‖R_t‖ < ∞.

**Conditions.** 1_Ie is the function equal to the constant vector e ∈ ℂʳ on the arc I and to 0 outside.

- (A₂) ‖M_A(I)^{1/2}M_B(I)^{1/2}‖ ≤ 𝒜₀|I| for all arcs I.
- (T) ‖1_IR_t(1_Ie)‖_{L²(M_B)} ≤ 𝒯‖1_Ie‖_{L²(M_A)} and ‖1_IR_t*(1_Ie)‖_{L²(M_A)} ≤ 𝒯‖1_Ie‖_{L²(M_B)} for all arcs I, all e ∈ ℂʳ, all 0 < t < 1.

**Lemma 0 [proved].** Let X be a bounded solution of XU₁ − U₂X = BA*.
(i) For |λ| < 1 let P_λ[M] = ∫(1−|λ|²)|ζ−λ|^{−2}dM(ζ). Then ‖P_λ[M_A]^{1/2}P_λ[M_B]^{1/2}‖ ≤ 4‖X‖ (matrix Poisson-A₂ condition). Hence (A₂) holds with 𝒜₀ ≤ 12‖X‖ for |I| ≤ π.
(ii) (T) holds with 𝒯 ≤ 2‖X‖.
(iii) (A₂) implies: if σ is the singular part of tr(M_A+M_B) and W_A, W_B are the densities of M_A, M_B with respect to tr(M_A+M_B), then W_AW_B = 0 σ-almost everywhere. In particular M_A({x})M_B({x}) = 0 for all x.

*Proof.* (i) From X(U₁−λ) − (U₂−λ)X = K we get (U₂−λ)^{−1}X − X(U₁−λ)^{−1} = (U₂−λ)^{−1}BA*(U₁−λ)^{−1}. The left side has norm ≤ 2‖X‖/(1−|λ|). The right side is CD* with C = (U₂−λ)^{−1}B, D = (U₁−λ)^{−1}*A, and ‖CD*‖ = ‖(C*C)^{1/2}(D*D)^{1/2}‖, C*C = ∫|ζ−λ|^{−2}dM_B, D*D = ∫|ζ−λ|^{−2}dM_A. Multiply by 1−|λ|² ≤ 2(1−|λ|). For an arc I with center c take λ = (1−|I|/2π)c. For ζ ∈ I we have |ζ−λ| ≤ |I|/2 + |I|/2π, so the Poisson kernel is ≥ 0.36/|I| on I and M(I) ≤ 2.8|I|P_λ[M]. The number ‖M^{1/2}N^{1/2}‖² = ‖M^{1/2}NM^{1/2}‖ = ‖N^{1/2}MN^{1/2}‖ is monotone in both nonnegative matrices.
(ii) ‖R_t‖ ≤ 2‖X‖ by the proof of Theorem 1 (b).
(iii) Let τ = tr(M_A+M_B) and let I_h(x) be the arc with center x and length h. For σ-almost all x we have τ(I_h(x))/h → ∞, M_A(I_h(x))/τ(I_h(x)) → W_A(x), M_B(I_h(x))/τ(I_h(x)) → W_B(x) as h → 0. Divide ρ(M_A(I_h)M_B(I_h)) ≤ 𝒜₀²h² by τ(I_h)² and let h → 0: ρ(W_AW_B) = 0, so W_A^{1/2}W_B^{1/2} = 0. ∎

(Check of (i): in 400 random examples the quotient ‖P_λ[M_A]^{1/2}P_λ[M_B]^{1/2}‖/‖X‖ was at most 1.97.)

## 2. A testing theorem on separated trees

**Trees.** Let Q₀ be an arc of length ≤ π, 𝒟₀ = {Q₀}. Every Q ∈ 𝒟_k has at least 2 and at most b *children*, which are disjoint closed subarcs of Q; 𝒟_{k+1} is the set of all children of the arcs of 𝒟_k, 𝒟 = ∪𝒟_k. Distances and diameters are measured by |x−y|. We assume

  diam Q′ ≤ δ_k dist(Q′,Q″) for all children Q′ ≠ Q″ of Q ∈ 𝒟_k, δ_k ≤ 1/8.  (S)

E = ∩_k∪_{Q∈𝒟_k}Q. "Finite tree with n generations" means that only 𝒟₀,…,𝒟_n are given, supp M_A ∪ supp M_B ⊂ ∪_{Q∈𝒟_n}Q, and every Q ∈ 𝒟_n contains at most one point of supp M_A ∪ supp M_B. S^{(i)} is the i-th ancestor of S. By (S) the gaps are at least 8 times as long as the neighbouring children, so E has Lebesgue measure 0 and all measures on E are singular.

**Theorem A [proved, with the theorem of Culiuc–Treil].** Let M_A, M_B be r×r matrix measures supported on E, or on a finite tree. Assume (A₂) and (T). There is an absolute constant C such that:

(a) if Σδ_k² < ∞, then sup_t‖R_t‖ ≤ Cr(𝒯 + b(1+Σδ_k²)^{1/2}𝒜₀);
(b) if δ_k ≤ δ for all k, and for some γ < 1
  M_A(S^{(1)}) ≤ γ²δ^{−2}M_A(S), M_B(S^{(1)}) ≤ γ²δ^{−2}M_B(S) for all S ∈ 𝒟∖{Q₀},  (G)
then sup_t‖R_t‖ ≤ Cr(𝒯 + b𝒜₀/(1−γ));
(c) if the tree is finite with n generations and δ_k ≤ δ, then sup_t‖R_t‖ ≤ C(r + 1 + log n/log(1/δ))(𝒯 + b𝒜₀).

So in the cases (a), (b) equation (1) of the main file has a bounded solution if and only if (A₂) and (T) hold. (A₂) and (T) are used only for the arcs of 𝒟 and for the smallest arcs which contain two children of the same Q ∈ 𝒟.

**Quoted theorem** (A. Culiuc, S. Treil, *The Carleson embedding theorem with matrix weights*, arXiv:1508.01716, Theorem 1.1). Let W be an r×r matrix measure, 𝒟 the atoms of an atomic filtration, Ã_S ≥ 0 r×r matrices. If Σ_{S⊂S₀}W(S)Ã_SW(S) ≤ 𝐁·W(S₀) for all S₀ ∈ 𝒟, then Σ_S|Ã_S^{1/2}∫_SdW f|² ≤ 4e²r²𝐁‖f‖²_{L²(W)}.

### Proof

**Notation.** T = R_t, t fixed. 𝒜 = sup‖M_A(Q″)^{1/2}M_B(Q′)^{1/2}‖/dist(Q′,Q″) over all pairs of different children of the same Q ∈ 𝒟. If I is the smallest arc containing Q′ and Q″ and d = dist(Q′,Q″), then its chord is ≤ (1+2/8)d and |I| ≤ (π/2)(5/4)d < 2d, so 𝒜 ≤ 2𝒜₀. For Q ∈ 𝒟_k and Q′ ≠ Q″ children of Q consider the blocks 1_{Q′}T1_{Q″}; let T_k be the sum of these blocks over all Q ∈ 𝒟_k and all pairs of children. So T_k collects the pairs (x,y) which are separated for the first time in generation k+1.

P_kf = Σ_{Q∈𝒟_k}1_Q⟨f⟩_Q with ⟨f⟩_Q = M_A(Q)^+∫_QdM_A f (Moore–Penrose inverse) is the orthogonal projection of L²(M_A) onto the functions which are a constant vector on each Q ∈ 𝒟_k. P_k ≤ P_{k+1}; Δ_k = P_{k+1} − P_k, Δ_Q = 1_QΔ_k for Q ∈ 𝒟_k. The same letters are used in L²(M_B). Put π_{k,i} = δ_{k−1}δ_{k−2}⋯δ_{k−i} for 1 ≤ i ≤ k; π_{k,i} ≤ 8^{−i}.

**Step 1 (separable kernels).** *If k(x,y) = Σ_ju_j(x)v_j(y) with Σ_j‖u_j‖_∞‖v_j‖_∞ ≤ κ, then f ↦ 1_I∫_Jk(·,y)dM_A(y)f(y) has the norm ≤ κ‖M_A(J)^{1/2}M_B(I)^{1/2}‖ from L²(M_A) to L²(M_B).* Let |v| ≤ 1, p = ∫_Jv dM_A f. For c ∈ ℂʳ, |⟨p,c⟩| ≤ ‖f‖‖1_Jc‖ = ‖f‖|M_A(J)^{1/2}c|. So p = M_A(J)^{1/2}p̃ with |p̃| ≤ ‖f‖. In the same way ∫_Iū dM_B g = M_B(I)^{1/2}q̃ with |q̃| ≤ ‖g‖ for |u| ≤ 1. Hence |⟨∫_Jv dM_A f, ∫_Iū dM_B g⟩| ≤ ‖M_A(J)^{1/2}M_B(I)^{1/2}‖‖f‖‖g‖. Sum over j.

**Step 2 (blocks).** Let Q′ ≠ Q″ be children of Q ∈ 𝒟_k, d = dist(Q′,Q″), z′ ∈ Q′, z″ ∈ Q″ fixed, w = z′ − tz″. Then |w| ≥ |z′−z″|/2 ≥ d/2, because |z′−z″| ≤ |w| + (1−t) ≤ 2|w|. For x ∈ Q′, y ∈ Q″ put h = (x−z′) − t(y−z″); both terms are ≤ δ_kd in modulus, and
  1/(x−ty) = Σ_{m≥0}(−1)^mh^mw^{−m−1}, h^m = Σ_p\binom{m}{p}(x−z′)^p(−t(y−z″))^{m−p}.
Step 1 applies with κ ≤ Σ_m(2δ_kd)^m(2/d)^{m+1} ≤ 4/d. So

  ‖1_{Q′}T1_{Q″}‖ ≤ 4𝒜 and ‖T_k‖ ≤ 4b𝒜.  (2)

(A block matrix with at most b×b blocks and zero diagonal; different Q ∈ 𝒟_k are orthogonal.)

**Step 3 (oscillation).** *For 1 ≤ i ≤ k, O_{k,i} := (1−P_k)T_{k−i} satisfies ‖O_{k,i}‖ ≤ 16bπ_{k,i}𝒜.* The same holds for T_{k−i}(1−P_k). Let S ∈ 𝒟_{k−i} with children S′ ≠ S″, d = dist(S′,S″), and R ∈ 𝒟_k, R ⊂ S′. By (S), diam R ≤ π_{k,i}d. Fix z_R ∈ R. The function x ↦ (T_{k−i}f)(z_R), x ∈ R, is constant on R, so (1−P_k)T_{k−i}f does not change if we replace the kernel by 1/(x−ty) − 1/(z_R−ty) for x ∈ R. In the expansion of Step 2 this replaces (x−z′)^p by (x−z′)^p − (z_R−z′)^p, which is ≤ p(δd)^{p−1}diam R in modulus, δ = δ_{k−i}. So κ ≤ Σ_{m≥1}(2/d)^{m+1}m2^{m−1}(δd)^{m−1}diam R = (4/d²)diam R·Σ_mm(4δ)^{m−1} ≤ 16 diam R/d² ≤ 16π_{k,i}/d. Use Step 1.

**Step 4 (reduction to finitely many levels).** Let T^{(n)} = Σ_{k<n}T_k. On an infinite tree T − T^{(n)} = Σ_{Q∈𝒟_n}1_QT1_Q, and for fixed t < 1 the kernel 1/(x−ty) on Q×Q has, for large n, an expansion as in Step 2 around w = z(1−t), z ∈ Q, |w| = 1−t, with κ ≤ 2/(1−t). So by (A₂) and Step 1 ‖T−T^{(n)}‖ ≤ 2𝒜₀max_{Q∈𝒟_n}|Q|/(1−t) → 0 as n → ∞. So it is enough to estimate ‖T^{(n)}‖ uniformly in n and t; the testing constants of T^{(n)} for the arcs of 𝒟 are ≤ 𝒯 + o(1). On a finite tree T = T^{(n)}, because M_A({x})M_B({x}) = 0. From now on T = T^{(n)}. By Step 3, ‖T(1−P_n)‖ ≤ Σ_{i≥1}16b8^{−i}𝒜 ≤ 3b𝒜, and the same for (1−P_n)T. So ‖T‖ ≤ ‖P_nTP_n‖ + 6b𝒜, and we may assume f = P_nf, g = P_ng, ‖f‖ = ‖g‖ = 1.

**Step 5 (decomposition).** With f = P₀f + Σ_{k<n}Δ_kf, g = P₀g + Σ_{k<n}Δ_kg,
  ⟨Tf,g⟩ = ⟨TP₀f,P₀g⟩ + Σ_{k<n}⟨TΔ_kf,Δ_kg⟩ + Σ_{k<n}⟨TP_kf,Δ_kg⟩ + Σ_{k<n}⟨TΔ_kf,P_kg⟩.
The first term is ≤ 𝒯 by (T) for Q₀.
*Second term.* Testing on the children R′ of R ∈ 𝒟_k and (2) give for the part inside R ∈ 𝒟_k
  ‖1_RT(Δ_Rf)‖ ≤ (𝒯+4b𝒜)‖Δ_Rf‖,  (3)
because Δ_Rf is a constant vector on each R′. The remaining part is Σ_{i=1}^{k}⟨T_{k−i}Δ_kf,Δ_kg⟩ = Σ_i⟨O_{k,i}Δ_kf,Δ_kg⟩, which is ≤ 3b𝒜‖Δ_kf‖‖Δ_kg‖. So the second term is ≤ 𝒯+7b𝒜.
The fourth term is the third one for the adjoint operator. So it remains to estimate

  𝐁 = Σ_{k<n}⟨TP_kf,Δ_kg⟩ = Σ_kΣ_{R∈𝒟_k}⟨TP_kf,Δ_Rg⟩.

**Step 6 (the form 𝐁 in the cases (a) and (c)).** Let J ≥ 0 be an integer and D_J² = Σ_k(Σ_{i>J}π_{k,i})². We show

  𝐁 ≤ (8r+J)𝒯 + (4J+1)b𝒜 + 16(1+8r)bD_J𝒜.  (4)

For R ∈ 𝒟_k let R^J = R^{(J)} if k ≥ J and R^J = Q₀ if k < J. On R^J we have P_kf = ⟨f⟩_{R^J} + Σ_{i=1}^{min(J,k)}Δ_{k−i}f. So 𝐁 is the sum of three parts, in which TP_kf is replaced by
(α) T(1_{Q₀∖R^J}P_kf), (β) T(1_{R^J}⟨f⟩_{R^J}), (γ) Σ_{i=1}^{min(J,k)}T(1_{R^J}Δ_{k−i}f).

(α) If y ∈ R^{(i)}∖R^{(i−1)} and x ∈ R, then the pair (x,y) belongs to T_{k−i}, and Δ_Rg is orthogonal to the constants on R. So this part is Σ_kΣ_{i>J}⟨O_{k,i}P_kf,Δ_kg⟩ ≤ Σ_kΣ_{i>J}16bπ_{k,i}𝒜‖Δ_kg‖ ≤ 16bD_J𝒜.

(γ) Fix i. The arc S = R^{(i)} contributes Σ_kΣ_{S∈𝒟_{k−i}}⟨1_STΔ_Sf,1_SΔ_kg⟩ ≤ (𝒯+4b𝒜)Σ_k‖Δ_{k−i}f‖‖Δ_kg‖ ≤ 𝒯+4b𝒜 by (3). The other arcs of 𝒟_{k−i} in R^J contribute Σ_kΣ_{l=i+1}^{min(J,k)}⟨O_{k,l}Δ_{k−i}f,Δ_kg⟩ ≤ Σ_{l>i}16b8^{−l}𝒜 ≤ 3b8^{−i}𝒜. The sum over i = 1,…,J is ≤ J(𝒯+4b𝒜)+b𝒜.

(β) This part is ≤ (Σ_R‖Δ_RT(1_{R^J}⟨f⟩_{R^J})‖²)^{1/2}. Define G_R ≥ 0 by ⟨G_Re,e⟩ = ‖Δ_RT(1_{R^J}e)‖², and Ã_S = Σ_{R: R^J=S}M_A(S)^+G_RM_A(S)^+. If M_A(S)e = 0, then 1_Se = 0 in L²(M_A), so G_R vanishes on ker M_A(R^J) and M_A(S)Ã_SM_A(S) = Σ_{R:R^J=S}G_R. Moreover Σ_R⟨G_R⟨f⟩_{R^J},⟨f⟩_{R^J}⟩ = Σ_S|Ã_S^{1/2}∫_SdM_A f|². The Carleson condition: let S₀ ∈ 𝒟, e ∈ ℂʳ. Since 1_{R^J} = 1_{S₀} − 1_{S₀∖R^J},
  Σ_{R:R^J⊂S₀}⟨G_Re,e⟩ ≤ 2Σ_{R⊂S₀}‖Δ_RT(1_{S₀}e)‖² + 2Σ_k(Σ_{i>J}‖O_{k,i}(1_{S₀}e)‖)² ≤ (2𝒯² + 2(16bD_J𝒜)²)⟨M_A(S₀)e,e⟩.
The first estimate uses (T): the Δ_R, R ⊂ S₀, are orthogonal projections onto mutually orthogonal subspaces of L²(1_{S₀}M_B). By the theorem of Culiuc–Treil this part is ≤ 2er·√2(𝒯+16bD_J𝒜) ≤ 8r(𝒯+16bD_J𝒜). This proves (4).

*Case (a).* J = 0: Σ_{i≥1}π_{k,i} ≤ δ_{k−1}Σ_{i≥0}8^{−i}, so D₀ ≤ (8/7)(Σδ_k²)^{1/2}.
*Case (c).* J = ⌈log n/(2log(1/δ))⌉: Σ_{i>J}π_{k,i} ≤ δ^J/7, so D_J ≤ √n δ^J/7 ≤ 1/7.
In both cases ‖T‖ ≤ 6b𝒜 + 𝒯 + (𝒯+7b𝒜) + 2𝐁, and 𝒜 ≤ 2𝒜₀.

**Step 7 (the form 𝐁 in the case (b)).** By (G), for all e ∈ ℂʳ and l ≥ 1,

  |M_A(S^{(l)})^{1/2}e| ≤ (γ/δ)^l|M_A(S)^{1/2}e|,  (5)

and ker M_A(S) = ker M_A(Q₀) for all S ∈ 𝒟. Put e_S = ⟨f⟩_S − ⟨f⟩_{S^{(1)}}, so 1_SΔ_jf = 1_Se_S for S ∈ 𝒟_{j+1}. For R ∈ 𝒟_k write P_kf = 1_{Q₀}⟨f⟩_R + h_R. Then h_R = 0 on R, and on R^{(i)}∖R^{(i−1)}
  h_R = (P_k−P_{k−i})f + ⟨f⟩_{R^{(i)}} − ⟨f⟩_R = (P_k−P_{k−i})f − Σ_{m=0}^{i−1}e_{R^{(m)}}.
So 𝐁 is the sum of three parts.

(β′) Σ_kΣ_i⟨O_{k,i}(P_k−P_{k−i})f,Δ_kg⟩. Since Σ_k‖(P_k−P_{k−i})f‖² = Σ_kΣ_{m=1}^i‖Δ_{k−m}f‖² ≤ i, this is ≤ Σ_i16b8^{−i}√i𝒜 ≤ 3b𝒜.

(γ′) Fix k, m < i and collect all R ⊂ S₁ = R^{(m)} ∈ 𝒟_{k−m}: by Step 3 and (5)
  |⟨O_{k,i}(1_{S₁^{(i−m)}}e_{S₁}),1_{S₁}Δ_kg⟩| ≤ 16bδ^i𝒜(γ/δ)^{i−m}‖1_{S₁}Δ_{k−m−1}f‖‖1_{S₁}Δ_kg‖.
The sum over S₁ and k is ≤ 16bδ^mγ^{i−m}𝒜, and the sum over m ≥ 0, i > m is ≤ 19b𝒜γ/(1−γ).

(α′) Σ_R⟨T(1_{Q₀}⟨f⟩_R),Δ_Rg⟩. Let ⟨G_Re,e⟩ = ‖Δ_RT(1_{Q₀}e)‖², Ã_R = M_A(R)^+G_RM_A(R)^+; then M_A(R)Ã_RM_A(R) = G_R because the kernels agree. For S₀ ∈ 𝒟_{k₀},
  (Σ_{R⊂S₀}⟨G_Re,e⟩)^{1/2} ≤ ‖1_{S₀}T(1_{S₀}e)‖ + Σ_{l≥1}‖O_{k₀,l}(1_{S₀^{(l)}}e)‖_{L²(1_{S₀}M_B)} ≤ (𝒯 + 16b𝒜Σ_lδ^l(γ/δ)^l)|M_A(S₀)^{1/2}e|,
because Σ_{R⊂S₀}Δ_R ≤ (1−P_{k₀})1_{S₀}. By the theorem of Culiuc–Treil this part is ≤ 2er(𝒯+16b𝒜γ/(1−γ)).

So 𝐁 ≤ 6r𝒯 + (96r+19)b𝒜γ/(1−γ) + 3b𝒜, uniformly in the number of generations. Necessity of the conditions is Lemma 0. ∎

**Remarks.** 1. The dyadic model (kernels constant on S′×S″) is the case D₀ = 0. For it the testing theorem with matrix measures is due to K. Bickel, A. Culiuc, S. Treil, B. D. Wick (*Two weight estimates with matrix measures for well localized operators*, arXiv:1611.06667). Theorem A treats the true kernel; the new part is the control of the oscillation blocks O_{k,i}.
2. The constant in (c) is far from sharp for small n. In random examples (r ≤ 3, up to 81 points) ‖T‖/(𝒯+𝒜) was at most 0.6, and all inequalities of Steps 2 and 3 and the identity of Step 5 were confirmed (`check_testing_tree.py`).

## 3. Where the scalar proof breaks

In the proof of the scalar theorem one splits the form as in Step 5. The dangerous part is, for a "stopping arc" S₀ and S ⊂ S₀,

  𝐁_stop = Σ_SΣ_{R⊂S}⟨T(1_{S₀∖S}e_S),Δ_Rg⟩, e_S = ⟨f⟩_S − ⟨f⟩_{S^{(1)}}.  (6)

On S the function T(1_{S₀∖S}e) is smooth. Up to a constant vector it is (x−x_S)P_Se + …, P_S = ∫_{S₀∖S}dM_A(y)/(y−x_S)² (line version, kernel 1/(y−x)). Its oscillation on S is measured by the *energy matrix* 𝔼_S of M_B: ⟨𝔼_Sc,c⟩ is the square of the distance of (x−x_S)c from the constant vectors in L²(1_SM_B).

**3.1. What survives [proved].** For disjoint arcs S_j ⊂ S₀ and a fixed vector e,
  Σ_j‖1_{S_j}T(1_{S₀∖S_j}e)‖² ≤ 4𝒯²⟨M_A(S₀)e,e⟩,
because 1_{S_j}T(1_{S₀∖S_j}e) = 1_{S_j}T(1_{S₀}e) − 1_{S_j}T(1_{S_j}e). So the energy inequality for partitions follows from (T) for every r, as long as the vector e is the same for all S_j and the whole measure M_A on S₀∖S_j is used.

**3.2. Monotonicity is false for r ≥ 2 [proved].** For a scalar measure σ ≥ 0 outside S and |φ| ≤ 1, the oscillation of T(φσ) on S is at most the one of T(σ), because 1/(y−x) − 1/(y−x′) has a constant sign for y ∉ S. The scalar proof uses this to compare S₀∖S with S₀∖S′ for S ⊂ S′, and to insert the values of f (stopping form, functional energy). Example for r = 2:
  M_A = v₁v₁ᵀδ₂ + v₂v₂ᵀδ_{−2}, v₁ = (1,1), v₂ = (1,−1); M_B = wwᵀ(δ_{1/2}+δ_{−1/2}), w = (0,1); e = (1,0); φ = 1_{{2}}.
Then ⟨T(M_Ae)(x),w⟩ = 1/(2−x) + 1/(2+x) = 16/15 at both points x = ±1/2: no oscillation. But ⟨T(φM_Ae)(x),w⟩ = 1/(2−x) is 2/3 at x = 1/2 and 2/5 at x = −1/2. In matrix form: P = ½·1 and P′ = ¼v₁v₁ᵀ satisfy 0 ≤ P′ ≤ P, but ⟨𝔼Pe,Pe⟩ = 0 and ⟨𝔼P′e,P′e⟩ = 1/32. So 0 ≤ P′ ≤ P does not give P′𝔼P′ ≤ C·P𝔼P with any constant C. A part of the measure can have a large energy although the energy of the whole measure, which is the only one seen by the testing condition, is 0. (Exact arithmetic: `check_monotonicity.py`. On the circle one takes the same configuration in a small arc.)

**3.3. There is no Carleson packing [proved].** For disjoint arcs S ⊂ S₀ let 𝔽_S ≥ 0 be the matrix with ⟨𝔽_Se,e⟩ = the square of the oscillation of T(1_{S₀∖S}e) on S, i.e. of its distance from the constant vectors in L²(1_SM_B). By 3.1, Σ_S𝔽_S ≤ 4𝒯²M_A(S₀).
*r = 1.* The stopping arcs are the maximal arcs with 𝔽_S > C₀σ(S). By 3.1 their total mass is ≤ (4𝒯²/C₀)σ(S₀). So for large C₀ they satisfy a Carleson condition, and one can iterate.
*r ≥ 2.* The arcs that must be stopped are those with 𝔽_S ≰ C₀M_A(S), i.e. ⟨𝔽_Se,e⟩ > C₀⟨M_A(S)e,e⟩ for some e = e(S). The inequality 3.1 gives no packing for them, because e(S) depends on S. Matrix example: u_j, v_j ∈ ℝ² orthogonal unit vectors, v_j equidistributed on the circle, M_A(S_j) = N^{−1}v_jv_jᵀ, 𝔽_{S_j} = N^{−1}u_ju_jᵀ, j = 1,…,N. Then ΣM_A(S_j) = Σ𝔽_{S_j} = ½·1, but 𝔽_{S_j} ≰ C₀M_A(S_j) for every j and every C₀. So all arcs would have to be stopped, and nothing is gained by one step of the iteration. (This is an example for the implication, not an example of measures M_A, M_B with these 𝔽_S.)
The same effect for the condition (G) of Theorem A (b) occurs for honest measures: let v(y) = (1,y) (y = the angle), M_A = vvᵀσ, where σ gives the same mass to all children of an arc. For S ∈ 𝒟∖{Q₀}, y_S ∈ S put e_S = (−y_S,1). Then
  ⟨M_A(S)e_S,e_S⟩ = ∫_S(y−y_S)²dσ ≤ |S|²σ(S), ⟨M_A(S^{(1)})e_S,e_S⟩ ≥ σ(S)·dist(S,S^{(1)}∖S)² ≥ σ(S)(diam S)²/δ².
So in the direction e_S every arc S keeps at most the part (π²/4)δ² of ⟨M_A(S^{(1)})e_S,e_S⟩, while Σ_{S∈𝒟_k}M_A(S) = M_A(Q₀) for every k: the arcs for which (G) fails (with γ² < 4/π²) have full mass in every generation. For r = 1 the children S of one arc with σ(S) ≤ ησ(S^{(1)}) have together at most the part bη of its mass. In (6) the vectors e_S are differences of averages of f, so they can point in the bad direction for every S.

**3.4. Precise location of the gap [proved].** On a separated tree with δ_k ≤ δ all parts of ⟨Tf,g⟩ are bounded by C(𝒯+b𝒜) without any loss, except the form

  𝐁₁ = Σ_{S∈𝒟∖{Q₀}}Σ_{R⊂S}⟨T(1_Se_S),Δ_Rg⟩ (R ∈ 𝒟, R = S included)  (7)

and the same form for the adjoint operator. Indeed P_kf = P₀f + Σ_{j<k}Δ_jf, and Δ_jf = Σ_{S∈𝒟_{j+1}}1_Se_S. For R ∈ 𝒟_k the arcs S which contain R give (7), and the arcs S disjoint from R give Σ_{i≥k−j}⟨O_{k,i}Δ_jf,Δ_kg⟩, which is ≤ Cb8^{−(k−j)}𝒜‖Δ_jf‖‖Δ_kg‖; the sum over j < k is ≤ Cb𝒜. So on separated trees the testing theorem without loss follows from the estimate |𝐁₁| ≤ C(r,b)(𝒯+𝒜)‖f‖‖g‖, and this estimate is the only missing step of the present proof. (Its necessity is not claimed: ‖T‖ controls the sum of 𝐁 and of the adjoint form, not each of them.)
Call (S,e) *bad* if |M_A(S^{(l)})^{1/2}e| > (γ/δ)^l|M_A(S)^{1/2}e| for some l ≥ 1. If there are no bad pairs, 𝐁₁ is bounded (Step 7: T(1_Se_S) = T(1_{Q₀}e_S) − T(1_{Q₀∖S}e_S), a paraproduct and a term which decays in the depth of R below S). For bad pairs T(1_Se_S) is still bounded by (T), but there is no decay in the depth of R. If one estimates the depths one by one, one loses the factor J in (4). For r = 1 this is avoided by the stopping arcs of 3.3 and by Lacey's recursion for the stopping form, and these arguments use 3.2 and the packing in 3.3. A second place where monotonicity is used, the choice of the center of mass (∫_S(x−x_S)dω = 0 decouples the constant and the linear part), also has no analogue: ∫_S(x−x_S)dM_B is a matrix, and no number x_S makes it 0. In the proof of Theorem A this is avoided by the projections P_k.

## 4. Rank two as a scalar problem

**4.1. Reformulation [proved].** Let r = 2, M_A = vv*σ, M_B = ww*ω with v = (1,a), w = (b,−1), a, b real functions, σ, ω scalar measures. The map f ↦ ⟨f,v⟩ identifies L²(M_A) with L²(σ), and g ↦ ⟨g,w⟩ identifies L²(M_B) with L²(ω). Then R_t becomes the operator from L²(σ) to L²(ω) with the kernel

  (b(x) − a(y))/(x − ty),  (8)

that is bH_σ − H_σa, a two-weight commutator. The constant vectors become the functions 1_I, a1_I in L²(σ) and 1_I, b1_I in L²(ω); (A₂) becomes ∬_{I×I}|b(x)−a(y)|²dσ(y)dω(x) ≤ C|I|² (up to a factor 2). If σ = ω is singular, (A₂) forces a = b σ-almost everywhere: this is the orthogonality of the densities, and (8) is then the kernel (a(x)−a(y))/(x−ty) of an "integrable operator". So already for r = 2 the question asks for a T1 theorem for commutators with arbitrary a, b, tested on the linear combinations of 1_I and a1_I (and of 1_I and b1_I for the adjoint).

**4.2. An example in which every arc is bad, and the testing theorem holds [sketch].** Take a(y) = y, b(x) = x + β(x) (line version), and assume σ(Q₀)ω(Q₀) ≤ C₀². Then (8) is a constant plus β(x)/(x−y), so the operator is bounded if and only if the scalar two-weight operator H_σ: L²(σ) → L²(ω̃), ω̃ = β²ω, is bounded. The conditions (T) on the side of σ contain the scalar testing condition for σ. On the side of ω they give only the weak form ‖1_IH(ω̃1_I)‖²_{L²(σ)} ≤ C(ω̃(I) + |I|²ω(I)): apply (T) to 1_I and (b−x_I)1_I. The additional term is removed as follows. Put η_S = ω̃(S)/(|S|²ω(S)) and go down the tree until η_S ≥ 1. By the Cauchy–Schwarz inequality Σ_{S′}(ω̃(S′)ω(S′))^{1/2} ≤ (ω̃(S)ω(S))^{1/2}, so along the tree the mean of η^{−1/2} with respect to ω̃ decreases by the factor δ in each generation. So the arcs with η_S < 1 contribute a geometric series, and the scalar testing condition for ω̃ follows. Then the scalar theorem applies. In this example the bad pairs have full mass in every generation, and still there is no loss. This is a hint that the factor log n in Theorem A (c) might be removable.

**4.3. A testing theorem which uses the orthogonal densities: positive kernels.** Line version, kernel 1/(x−y); |S| is the length and x_S the midpoint of an interval S. Let μ, ν ≥ 0 have finite disjoint supports (the estimates do not depend on the number of points), and put
  F(x) = ∫dμ(y)/(x−y), Jf(x) = ∫f(y)dμ(y)/(x−y), J: L²(μ) → L²(ν), D(x) = ν({x})∫dμ(y)/(x−y)².
Since 1/((x−y)(x′−y)) = (1/(x−y) − 1/(x′−y))/(x′−x), we have JJ* = X₀ + D, where X₀ has the kernel (F(x)−F(x′))/(x′−x) for x ≠ x′ and 0 for x = x′. By 4.1 with a = b = F, X₀ is up to the sign the operator of the rank two problem with M_A = vvᵀν, M_B = wwᵀν, v = (1,F), w = (F,−1): both matrix measures live on the same singular measure ν, and their densities are orthogonal. The constant vectors give the test functions 1_Iφ, φ ∈ span{1,F}. This is the case in which X₀ becomes ≥ 0 after adding a bounded diagonal.

**Theorem B [proved, with the scalar theorem of Hytönen].** Let 𝒟 be a finite tree of intervals with (S), δ_k ≤ 1/8, and with dist(Q′,Q″) ≥ c₀|Q| for different children of Q; every leaf contains at most one point of supp μ ∪ supp ν. If D ≤ 𝒟₀ and ‖1_IX₀(1_Iφ)‖ ≤ 𝒯‖1_Iφ‖ for all intervals I and all φ ∈ span{1,F}, then ‖J‖² ≤ C(c₀)𝒯′ and ‖X₀‖ ≤ C(c₀)𝒯′, 𝒯′ = 𝒯+𝒟₀. The constant does not depend on the number of generations.

*Quoted theorem* (T. Hytönen, *The two-weight inequality for the Hilbert transform with general measures*, arXiv:1312.0843, Theorem 1.1). ‖J‖² is comparable, with absolute constants, to the best constant 𝐀 in the following four conditions for all finite intervals I: ‖1_IJ1_I‖²_{L²(ν)} ≤ 𝐀μ(I), ‖1_IJ*1_I‖²_{L²(μ)} ≤ 𝐀ν(I), ν(I)∫_{I^c}dμ(y)/(y−x_I)² ≤ 𝐀, μ(I)∫_{I^c}dν(x)/(x−x_I)² ≤ 𝐀.

*Proof.* C denotes constants which depend only on c₀; b ≤ 1+1/c₀. For S ∈ 𝒟 let p_S = ∫_{S^c}dμ(y)/(y−x_S)². Points of the supports outside S have the distance ≥ 8|S| from S.

*Step 1.* For all I and φ ∈ span{1,F}: ‖J*(1_Iφ)‖² = ⟨(X₀+D)1_Iφ,1_Iφ⟩ ≤ 𝒯′‖1_Iφ‖². (9) For φ = 1 this is the second condition. For y ∉ I the function x ↦ 1/(x−y) has a constant sign on I, so |J*1_I(y)| ≥ ν(I)/(2|y−x_I|), and we get the third condition,
  ν(I)∫_{I^c}dμ(y)/(y−x_I)² ≤ 4𝒯′ for all I.  (11)

*Step 2.* Let S ∈ 𝒟, u = 1_SJ1_S, ℓ = 1_S(J1_{S^c}−c). Then u+ℓ = 1_S(F−c), so by (9) ⟨u+ℓ,u⟩ = ∫_SJ*(u+ℓ)dμ ≤ (𝒯′μ(S))^{1/2}‖u+ℓ‖, hence ‖u‖² ≤ 3(𝒯′μ(S)+‖ℓ‖²). (10) On S the function J1_{S^c} varies by at most 1.2|S|p_S; with a suitable c and (11), ‖ℓ‖² ≤ 1.5|S|²p_S²ν(S) ≤ 6𝒯′|S|²p_S. So
  ‖1_SJ1_S‖² ≤ C𝒯′(μ(S)+|S|²p_S), S ∈ 𝒟.  (12)

*Step 3: ‖1_SJ1_S‖² ≤ C𝒯′μ(S) for S ∈ 𝒟.* Fix S₀ ∈ 𝒟 with μ(S₀) > 0 and put η_S = μ(S)/(|S|²p_S) (= ∞ if p_S = 0), κ = c₀²/8. Go down the tree from S₀ and stop at S if η_S ≥ κ, or μ(S) = 0, or S is a leaf. Let 𝒰 be the set of the arcs ⊂ S₀ which are not contained in a stopped arc; so η_Q < κ for Q ∈ 𝒰. Then 1_{S₀}J1_{S₀} = Σ_{S stopped}1_SJ1_S + V with |V| ≤ Σ_{Q∈𝒰}a_Q1_Q, a_Q = μ(Q)/(c₀|Q|). By (12) the first sum has the square norm ≤ C𝒯′κ^{−1}μ(S₀) (for a leaf 1_SJ1_S = 0). For V we use three facts. (i) By (11), a_Q²ν(Q) = c₀^{−2}μ(Q)η_Qp_Qν(Q) ≤ C𝒯′η_Qμ(Q). (ii) If Q ∈ 𝒰 and Q′ ∈ 𝒰 is a child of Q, then p_{Q′} ≤ (16/15)²p_Q + μ(Q)/(c₀|Q|)² ≤ (1.14+κ/c₀²)p_Q ≤ 1.5p_Q. Since Σ_{Q′}|Q′|² ≤ |Q|²/8, the Cauchy–Schwarz inequality gives
  Σ_{Q′}μ(Q′)η_{Q′}^{−1/2} = Σ_{Q′}μ(Q′)^{1/2}|Q′|p_{Q′}^{1/2} ≤ (1.5/8)^{1/2}|Q|p_Q^{1/2}μ(Q)^{1/2} ≤ ½μ(Q)η_Q^{−1/2}  (Q′ ∈ 𝒰).
So for Q₁ ∈ 𝒰 the arcs Q ∈ 𝒰 at the depth j below Q₁ satisfy Σμ(Q)η_Q^{−1/2} ≤ 2^{−j}μ(Q₁)η_{Q₁}^{−1/2}.  (13)
(iii) Σ_{Q∈𝒰}η_Q^{1/4}μ(Q) ≤ 18μ(S₀). Indeed let 𝒰_m = {Q ∈ 𝒰: 2^{−m−1} < η_Q ≤ 2^{−m}}, m ≥ 0. The maximal arcs Q₁ of 𝒰_m are disjoint, and by (13) the arcs of 𝒰_m at the depth j below Q₁ have together the mass ≤ 2^{−m/2}2^{−j}μ(Q₁)2^{(m+1)/2}. So Σ_{𝒰_m}μ(Q) ≤ 2√2μ(S₀); multiply by 2^{−m/4} and sum over m.
Now ‖V‖² ≤ 2Σ_{Q₁∈𝒰}Σ_{Q∈𝒰,Q⊂Q₁}a_{Q₁}a_Qν(Q). For Q₁ and the depth j fixed, the Cauchy–Schwarz inequality, (i), (13) and η_Q ≤ 1 give the bound
  (a_{Q₁}²ν(Q₁))^{1/2}(Σ_Qa_Q²ν(Q))^{1/2} ≤ C𝒯′(η_{Q₁}μ(Q₁))^{1/2}(2^{−j}μ(Q₁)η_{Q₁}^{−1/2})^{1/2} = C𝒯′2^{−j/2}η_{Q₁}^{1/4}μ(Q₁).
Sum over j and use (iii): ‖V‖² ≤ C𝒯′μ(S₀).

*Step 4: μ(S)∫_{S^c}dν/(x−x_S)² ≤ C𝒯′ for S ∈ 𝒟.* Let S = S₀ ⊂ S₁ ⊂ … ⊂ S_K be the ancestors of S (new notation), E_l = S_l∖S_{l−1}. On E_l we have c₀|S_l| ≤ |x−y| ≤ |S_l| for y ∈ S_{l−1}, so we must bound Σ_lμ(S)ν(E_l)/|S_l|². By (11) for the children of S_l in E_l,
  μ(S_{l−1})ν(E_l)/|S_l|² ≤ 4b𝒯′.  (14)
Divide the indices l into blocks with 2^iμ(S) ≤ μ(S_{l−1}) < 2^{i+1}μ(S). If the block i begins with l₀ and S̃ = S_{l₀−1}, then the sum over this block is ≤ 2^{−i} times the same sum with S̃ in place of S. So it is enough to consider l = 1,…,L with μ(S_{L−1}) < 2μ(S). The term l = L is ≤ 4b𝒯′. Let l ≤ L−1, Q = S_{L−1}. For x ∈ E_l the numbers x−y, y ∈ S_{l−1}, have the same sign, so |J1_{S_{l−1}}(x)| ≥ μ(S)/|S_l|, and J1_{S_{l−1}} = J1_Q − J1_{E_l} − Σ_{l<l′<L}J1_{E_{l′}} on E_l. By Step 3 Σ_l‖1_{E_l}J1_Q‖² ≤ C𝒯′μ(Q) ≤ 2C𝒯′μ(S). By Step 3 for the children of S_l and (11) for the products of two different children, ‖1_{E_l}J1_{E_l}‖² ≤ C𝒯′μ(E_l). Finally |J1_{E_{l′}}| ≤ μ(E_{l′})/(c₀|S_{l′}|) ≤ 8^{−(l′−l)}μ(E_{l′})/(c₀|S_l|) on E_l, so by (14) the last sum has the square norm ≤ C𝒯′μ(S)^{−1}(Σ_{l′>l}8^{−(l′−l)}μ(E_{l′}))² ≤ C𝒯′Σ_{l′>l}8^{−(l′−l)}μ(E_{l′}) on E_l. Summing over l we get μ(S)²Σ_{l<L}ν(E_l)/|S_l|² ≤ C𝒯′μ(S).

*Step 5: arbitrary intervals I.* Let Q be the smallest arc of 𝒟 which contains I ∩ supp μ, μ(I) > 0. *Fourth condition:* for x ∈ supp ν∖(I∪Q) we have |x−x_Q| ≤ 3|x−x_I| (use |x−x_I| ≥ |I|/2, |x−x_Q| ≥ 8|Q|), so this part is bounded by Step 4. If ν(Q∖I) > 0, then Q is not a leaf and |I| ≥ c₀|Q|; Q∖I consists of at most two intervals I′, and ν(I′)μ(I∩Q)/|Q|² ≤ 4𝒯′ by (11). *First condition:* let now Q be the smallest arc of 𝒟 which contains I ∩ (supp μ ∪ supp ν). The products of different children of Q are bounded by (11), the full children by Step 3. At most two children are cut by an end point of I. Let Z₀ be one of them, Z_{j+1} the child of Z_j which contains the end point, and G_j the union of the children of Z_j in I. The products G_j×G_j are treated as E_l in Step 4. For the products with G_i, G_j, i ≠ j, the kernel is ≤ 1/(c₀|Z_{min(i,j)}|), and Muckenhoupt's discrete Hardy inequality gives
  Σ_iν(G_i)|Z_i|^{−2}(Σ_{j>i}μ(G_j))² ≤ 4B₁Σμ(G_j), Σ_iν(G_i)(Σ_{j<i}μ(G_j)/|Z_j|)² ≤ 4B₂Σμ(G_j),
with B₁ = sup_jμ(Z_{j+1})Σ_{i≤j}ν(G_i)/|Z_i|² ≤ C𝒯′ (Step 4) and B₂ = sup_jν(Z_{j+1})Σ_{k≤j}μ(G_k)/|Z_k|² ≤ 4𝒯′ (11). So the first condition holds. The quoted theorem gives ‖J‖² ≤ C𝒯′, and ‖X₀‖ ≤ ‖JJ*‖+𝒟₀. ∎

*Numerical check* (`check_positive_kernels.py`). Let 𝒯″ be the smallest constant in (9). A random search with local improvement on binary trees with 2–5 generations, δ = 1/8 and 1/20, found ‖J‖² ≤ 1.13𝒯″, sup_S‖1_SJ1_S‖²/μ(S) ≤ 1.00𝒯″ (Step 3) and sup_Sμ(S)∫_{S^c}dν/(x−x_S)² ≤ 1.12𝒯″ (Step 4), with no growth in the number of generations. (For 5 generations there were only about 100 evaluations.)

*Circle.* [sketch] On 𝕋 the kernel ∫dμ(ζ)/((x−ζ)·conj(x′−ζ)) of JJ* equals, up to unimodular factors, (Φ(x)−Φ(x′))/(x−x′) with Φ(x) = ∫ζdμ(ζ)/(x−ζ). For measures on an arc of length ≤ π the theorem follows from the line version by a Möbius map: the smooth factors commute with J up to operators of finite rank which are bounded by the A₂ condition.

*Comment.* In Theorem B the condition (G) is not assumed, and the number of generations is arbitrary. The proof does not use the matrix structure of the form (7): positivity (JJ* ≥ 0) turns the matrix conditions into the scalar conditions for the pair (μ,ν). The scalar pair is hidden in the matrix data: μ is not one of the measures σ, ω of 4.1. The step from (10) to the scalar condition is the only place where something new happens; it works because along the tree the mass μ(S) can be small compared with the tail |S|²p_S only for a part of the generations which decreases geometrically, see (13).

## 5. Attempts to construct a counterexample [heuristic]

The idea is to take a scalar pair for which one testing condition fails, and to hide the failure by a second component of the vectors v, w, so that the test functions with constant vectors do not see it.

1. *Hiding by a second positive measure.* In 4.3 take μ = δμ₁ + μ₂, where the scalar testing condition for (μ₁,ν) fails with the constant N, δN → ∞, and J_{μ₂} is bounded. Then JJ* ≥ δJ_{μ₁}J_{μ₁}*, so the rank two problem has a large constant. The hope is that the test function F = δF₁+F₂ is dominated by F₂ on each arc where the test for μ₁ fails, so that the matrix conditions do not see F₁. But by Theorem B the matrix conditions imply ‖J‖² ≤ C on separated trees, so δN ≤ C: a contradiction [proved in this case].
2. *Hiding by random signs.* In (8) take b = a + ε, ε(x) = ±1 with random signs, ω = ω̃. Then the operator is εH_σ + [a,H_σ], and H(ω̃1_I) is no longer the image of a test function: the test functions are 1_I and (a−c+ε)1_I. The first one is harmless because of the signs. But the second one has to hide ‖H(ω̃1_I)‖² = N_Iω̃(I), so ∫_I|a−c|²dω̃ ≥ cN_Iω̃(I) on all arcs where the scalar test fails. Then the main part of its image is H(|a−c|²ω̃1_I), i.e. the scalar test for the measure V = |a−c|²ω̃ ≥ cN_Iω̃. If (T) holds, then V satisfies the scalar conditions with bounded constants, and ω̃ ≤ V/(cN) contradicts the failure for ω̃. For the uniform Cantor measure with n generations and a = the sum of n differences of equal size this can be computed: the test on (a−c+ε)1_I fails at least as badly as the hidden scalar test.

3. *Numerical search* (`search_ratio.py`). For binary trees with N ≤ 16 points (δ = 1/8, 1/3) a random search with local improvement gave the largest quotients ‖T‖/max(𝒯,𝒜) between 1.10 and 1.22 for r = 1 and between 1.13 and 1.23 for r = 2 (rank one masses, ⟨v,w⟩ = 0 at every point). There is no visible difference. By Theorem A (c) this is what one has to expect for so few generations, and it is no evidence for the general case.

In both constructions the reason is the same: a function which is large enough to hide the failure on an arc is itself tested, and it is tested with a larger measure. A counterexample must use pairs (S,e_S) which are bad on most arcs of exponentially many generations, with directions e_S which do not come from one function a that is smooth on long blocks of scales.

## 6. Open points

1. Separated trees with a fixed ratio δ and infinitely many generations without the condition (G): remove the factor log n, i.e. estimate the form (7), or show that it is necessary. For r = 2 one may start with (8); Theorem B settles the kernels (a(x)−a(y))/(x−y) with a = F, the Hilbert transform of a positive measure on the same tree. For a = F₁ − F₂ (difference of two such functions) the question is open.
2. General matrix measures (no separation). For r = 1 the reduction to a tree uses random dyadic grids; for r ≥ 2 the boundary terms between neighbouring arcs have to be controlled by a matrix version of the two-weight Hardy inequality.
3. All constants depend on r. The factor r comes from the matrix Carleson embedding theorem.
