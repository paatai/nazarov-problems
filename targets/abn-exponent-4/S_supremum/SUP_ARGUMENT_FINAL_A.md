Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/SUP_ARGUMENT_FINAL_A.md` (md5 23279b9a9db921e2bf8660af07bf9c83). The corrections S1, S2 and the simplification S3 of the hostile audit A5 are carried out and marked [FIX A5-...]. [B] is `../D_bound/BOUND_FINAL_D.md`, [Nz] is `../N_noise/NOISE_FINAL_D.md` (only its Theorem 1 is used), near_intervals.md and constructor_A.md are in `../E_two_intervals/`. **Theorem R1 is an implication; its hypothesis on every finite union T is not proved here.** See `../AUDIT.md`.

# N131: the reduction to one set without induction on the number of components (sup argument), final form

**Status.** Complete proof, no computer. Quoted: BOUND_FINAL_D.md ([B]: Theorem 1, Corollary 2, Lemma 3), NOISE_FINAL_D.md ([Nz]: Theorems 1, 2), the transplantation bound (Theorem 3 of constructor_A.md in the form (S2) of near_intervals.md), CLOSING_GAPS_FINAL_A.md (Lemma E), the bound A*_+(C) ≤ (4log2/π)|C| for every finite union C (round 3; only its finiteness is used). Lemma E depends on the reflection theorem; if the tests (W) below are not used, nothing depends on it.

## 1. Definitions

Finite unions, PW, A(S,Σ), A_x(S,Σ), universal bounds, admissible pairs, u_G, m(G) = max u_G, A*(C), A*_+(C): as in [B], Section 0. T, T′ denote finite unions of measure 1, d(T) = 1−2m(T). E_xφ(X_τ): exit from the interval that is named. For an interval B and numbers β_i ≥ 0 on the components K_i of T outside of B let β̃ be the outward majorant: β̃(y) = max{β_i : K_i meets [y,∞)} to the right of B, similarly on the left (0 if there is no such i).
 θ := sup{2A(S,Σ)/(|S||Σ|) : S, Σ finite unions}. We have 1 ≤ θ < ∞.

**Formal bounds.** These are numbers that are computed with the convention "A*_+(C) = ½|C| for every finite union C". A *formal bound* of T (|T| arbitrary) for a component K_i is a number obtained by finitely many applications of the following rules.
 (B1) β is a universal bound for K_i by [B, Theorem 1(a), (b)], [B, Corollary 2] (the bound B⁺), [Nz, Theorem 1], or β = ½|hull C| for a cluster C ⊃ K_i that is all of T. (A*_+ does not occur.) [FIX A5-S1: All numbers that enter the quoted theorems here are true universal bounds, proved without A*_+ and without formal bounds. If a quoted theorem gives a bound R(b_1,…,b_k) from bounds b_j of other components, formal bounds b_j may be inserted if R is nondecreasing and R(θb) ≤ θR(b) for θ ≥ 1; then θR(b) is a universal bound by the same theorem.]
 (B2) β = ½|C_j|·V(0)(g(0)+M)/g(0), K_i ⊂ C_j, for a decomposition of T into clusters C_1, …, C_P as in [B, Theorem 1(d)].
 (B3) (removal) T_b is a union of components of T with formal bounds ≤ b (as components of T), K_i ⊂ T∖T_b, β₁ a formal bound of T∖T_b for K_i; β = b+β₁.
 (B4) (transplantation) K_i ⊂ B, B the hull of consecutive components of T, β_j formal bounds of T for the components outside of B; β = max_{x∈B}[u_B(x)+E_xβ̃(X_τ)], exit from B.
 (B5) T ⊂ T^♯, K_i ⊂ K^♯, β is a formal bound of T^♯ for its component K^♯. Every number larger than a formal bound is a formal bound.
A *formal pair* of T is: (|hull T|,0); (h_1−M,β(τ_*)) of [B, Theorem 1(c)], (h_1−h_2,B⁺); (|J|,β), J the hull of consecutive components, β ≥ all chosen formal bounds of the components outside of J; (κ,b+β₁), if T_b is as in (B3) and (κ,β₁) is a formal pair of T∖T_b.

**Conditions.** Let 0 < c_0 ≤ ¼.
 (G1) There are B as in (B4) and formal bounds β_j ≤ ½−c_0 for the components outside of B such that u_B(x)+E_xβ̃(X_τ) ≤ ½ for all x ∈ B, and ≤ ½−c_0 for all x ∈ B with u_B(x) ≤ c_0.
 (G2) T = T_0∪K, S′ ⊃ T_0, [a,b], L are as in Lemma E(b) with formal bounds β_j ≤ ½−c_0 for the components of K; u_{S′}(x)+E_xL(dist(X_τ,[a,b])) ≤ ½ on [a,b], and ≤ ½−c_0 where u_{S′}(x) ≤ c_0. (K = ∅ is allowed: T ⊂ S′ and m(S′) ≤ ½.)
 (G3) A formal pair (κ,β) with ½κ+β ≤ ½, β ≤ ½−c_0.
 (G4) As (G1), (G2) or (G3) for T∖T_b, with b added to all left sides and to the β_j, T_b as in (B3), and b ≤ ½−c_0 [FIX A5-S2].
 [FIX A5-S3, simplification: the second inequality in (G1) and in (G2), "≤ ½−c_0 where u ≤ c_0", is not needed. It is enough that (G1) β_j ≤ ½−c_0 outside of B and u_B+E β̃ ≤ ½ on B; (G2) β_j ≤ ½−c_0 on K, max L ≤ ½−c_0 and u_{S′}+E L ≤ ½ on [a,b]; (G4) the same for T∖T_b with b added to the left sides, b ≤ ½−c_0 and b+β_j ≤ ½−c_0 (b+max L ≤ ½−c_0, b+β ≤ ½−c_0). *Proof.* In each case the bound is X+θY, where X = u_B(x), u_{S′}(x) or κm(T′) is the part without θ, and Y = E β̃, E L or β (plus b) is the formal part. If X+Y ≤ ½ and Y ≤ ½−c_0, then X+θY = (X+Y)+(θ−1)Y ≤ ½+(θ−1)(½−c_0) = ½θ−(θ−1)c_0. With this the case distinction in (a) below is superfluous, and c_1 = (θ−1)c_0.]
 (H) A formal pair (κ,β) with κ > 0, β ≤ ½−c_0 and d(T) ≥ h, h := 1−(1−2β)/κ.

[FIX A5-S4, integrator: (S2) is used here for bounds of any size (θβ_j may be > ½) and for majorants that are different on the two sides of B. This was compared with the source: in Lemma 13 (S2) of near_intervals.md ℓ ≥ 0 is any bounded function that is nonincreasing to the right of B and nondecreasing to the left of B, without a condition on its size. So nothing has to be changed. The blind reconstruction (3.6) derives (S2) once more from the transplantation theorem.]

**Theorem R1.** Suppose that there is c_0 > 0 such that every finite union T of measure 1 satisfies one of the conditions (G1)–(G4), (H) with this c_0. Then A(S,Σ) ≤ ½|S||Σ| for all finite unions S and Σ.

So in every test one may use A*_+(C) = ½|C| for all clusters, with any number of components, and it does not matter how small the margins of the inequalities "≤ ½" are; only the bounds of the parts outside have to stay away from ½.

## 2. Proof

**Lemma 1.** *If β is a formal bound of T for K_i, then θβ is a universal bound of T for K_i. If (κ,β) is a formal pair of T, then (κ,θβ) is an admissible pair of T.*
*Proof.* (B1): universal bounds, and θ ≥ 1; β = ½|hull T|: one-interval bound. (B2): for h > 0 and |S| = 1 A(S,C_j+[−h,h]) ≤ ½θ|C_j+[−h,h]|, so A*_+(C_j) ≤ ½θ|C_j|, and [B, Theorem 1(d)] gives θβ. (B3): [B, Lemma 3] with θb, θβ₁. (B4): by (S2) and induction u_B(x)+θE_xβ̃ ≤ θ(u_B(x)+E_xβ̃) is an upper bound for A_x(T,T′), x ∈ T∩B. (B5): A_y(T,T′) ≤ A_y(T^♯,T′). Pairs: the first two kinds are admissible by the one-interval bound and by [B, Theorem 1(c), Corollary 2]; the pair (|J|,θβ) is admissible by (S1) of near_intervals.md (Lemma 13); the last kind by [B, Lemma 3]. Induction over the number of applications. ∎

*Proof of Theorem R1.* Suppose θ > 1, and put c_1 = min{c_0,(θ−1)c_0} > 0. We show 2A(T,T′) ≤ θ−2c_1 for all T, T′ of measure 1; this contradicts the definition of θ.
*(a) One of the two sets, say T, satisfies (G1).* For x ∈ T∩B, by (S2) and Lemma 1, A_x(T,T′) ≤ u_B(x)+θE_xβ̃. If u_B(x) > c_0, this is ≤ θ(u_B(x)+E_xβ̃)−(θ−1)u_B(x) ≤ ½θ−(θ−1)c_0. If u_B(x) ≤ c_0, it is ≤ θ(½−c_0) ≤ ½θ−c_0. On the other components A_x(T,T′) ≤ θβ_j ≤ θ(½−c_0).
*(b) (G2).* The same with Lemma E(b) and its proof: with the universal bounds θβ_j and θL instead of L one has A_x(T,T′) ≤ max_{[a,b]}[u_{S′}+θE_xL] for x ∈ T_0, and A_x ≤ θ(½−c_0) on K. (Lemma E(b) is stated for the threshold ½ and |T| = 1; its proof gives this bound for every size of the β_j and uses only |T′| = 1 [FIX A5-S5].)
*(c) (G3).* A(T,T′) ≤ κm(T′)+θβ ≤ ½κ+θβ ≤ ½−β+θβ = ½θ−(θ−1)(½−β) ≤ ½θ−(θ−1)c_0.
*(d) (G4).* By [B, Lemma 3] A_x(T,T′) ≤ θb+(the bound for T∖T_b), and on T_b A_x ≤ θb; the computation is the same, with b added to E_xβ̃ (respectively to β).
*(e) Neither T nor T′ satisfies one of (G1)–(G4).* Then both satisfy (H), with pairs (κ,β), h for T and (κ′,β′), h′ for T′. By symmetry (A(T,T′) = A(T′,T)) let h′ ≥ h. Then d(T′) ≥ h′ ≥ h = 1−(1−2β)/κ, so κ(1−d(T′)) ≤ 1−2β, and by Lemma 1
  A(T,T′) ≤ κm(T′)+θβ = ½κ(1−d(T′))+θβ ≤ ½−β+θβ ≤ ½θ−(θ−1)c_0. ∎

*Remarks.* (1) If every T satisfies one of the conditions with a constant c_0(T) > 0 that depends on T, then the argument does not work directly; one needs a bound from below, for instance for each number of components, but then in (B2) the partner sets have to be controlled too. So c_0 has to be uniform. In practice this is no restriction: β_j ≤ ½−c_0 for the parts outside of the base. (2) (G3) is the case h ≤ 0 of (H). (3) The value h may be negative.
