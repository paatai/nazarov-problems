Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/many_intervals.md` (md5 57ec6d13522443bf7c173bf44345cae7). One addition of the hostile audit E2 is marked [FIX E2-6]. See `../AUDIT.md`.

# N131: many components of different lengths; clusters (fourth round, constructor A, second addendum to constructor_A.md)

**Status.** Proved here, for every number N of components of Σ and for EVERY measurable S: the exponent π if for m = 2,…,N the m longest components of Σ have mutual distances ≥ s̄/(m−1), s̄ the mean of the two longest lengths (Theorem 15, Corollary 16; short components may lie close to long ones), and if Σ consists of clusters of the kinds treated before (two intervals, or sets that almost fill one interval), whose distance is comparable to the lengths of their hulls (Theorem 17, Corollary 18). Theorem 15 contains the bound (1.1) of constructor_A.md. No computer is used, except through the Main Theorem in Theorem 17. κ* = π for all pairs is not proved; Section 21 contains numerical evidence that the inequalities of this round, taken together, are sufficient for all finite unions.

Setting and notation: constructor_A.md, Sections 0, 2 and 3; F ∈ 𝓕(t), K_r, λ = 4r/3, P[b], (F1)–(F4).

**Theorem 15 (multi-level balance).** Let Σ have N ≥ 2 components, of lengths σ_1 ≥ σ_2 ≥ … ≥ σ_N > 0 (numbered by length, not by position), σ_{N+1} := 0, s̄ = (σ_1+σ_2)/2, and for 2 ≤ m ≤ N let g_m be the smallest distance between two of the m longest components. Then for every finite union S
 (15.1) 2A(S,Σ) ≤ |S|·Σ_{m=2}^N(σ_m−σ_{m+1})(g_m+s̄)/(g_m+σ_{m+1})+2(σ_1−σ_2)m(S) ≤ |S|·Ψ(Σ),
  Ψ(Σ) := σ_1+Σ_{m=2}^N(σ_m−σ_{m+1})(s̄−σ_{m+1})/(g_m+σ_{m+1}).
(If the components have equal lengths where the numbering is ambiguous, any choice is allowed.) *Integral form:* for 0 < τ < σ_2 let g(τ) be the smallest distance between two components of length > τ. Then
 (15.2) 2A(S,Σ) ≤ |S|·∫_0^{σ_2}(g(τ)+s̄)/(g(τ)+τ)dτ+2(σ_1−σ_2)m(S);
for two components the integral is (g+s̄)log(1+σ_2/g).

For N equal intervals only m = N counts, and this is (1.1). In general (1.1) uses the smallest gap g_N for all components; in (15.1) a short component only pays for its own length: if σ_N is small, the term with g_N is at most σ_Ns̄/g_N.

**Corollary 16.** For all N and ε > 0 there is C(N,ε) with C(S,Σ) ≤ C(N,ε)e^{(π+ε)|S||Σ|} for every measurable S of finite measure and every Σ with at most N components and Ψ(Σ) ≤ |Σ|. The condition Ψ(Σ) ≤ |Σ| is
 (16.1) Σ_{m=2}^N(σ_m−σ_{m+1})(s̄−σ_{m+1})/(g_m+σ_{m+1}) ≤ σ_2+…+σ_N;
it is satisfied if g_m ≥ (s̄−mσ_{m+1})/(m−1) for m = 2,…,N; in particular if the m longest components have mutual distances ≥ s̄/(m−1) for m = 2,…,N.

*The worst set S.* For a finite union K let A*(K) = sup A(S,K) over all finite unions S with |S| = 1, and A*_+(K) = lim_{h→0}A*(K+[−h,h]) (a decreasing limit). "Exponent π for K and all S" is implied by A*_+(K) ≤ |K|/2. By the reduction (R) (Lemma 23): for every ε > 0 there is C(K,ε) with C(S,TK) ≤ C(K,ε)exp((2πA*_+(K)+ε)|S|T) for every measurable S of finite measure and all T > 0. We have A*_+(K) ≤ |K|/2 if K has at most two components (Main Theorem), if |hull K| ≤ (1+κ_1/2)|K| (Theorem 12), and if Ψ(K) ≤ |K| (Theorem 15).

**Theorem 17 (clusters).** Let Σ = K_1∪…∪K_P, P ≥ 2, where the K_i are finite unions whose hulls are disjoint and have mutual distances ≥ g > 0; let s̄ be the mean of the two longest hulls. Then
 (17.5) A*_+(Σ) ≤ (1+s̄/g)·max_iA*_+(K_i).
In particular, if A*_+(K_i) ≤ |K_i|/2 for all i and (1+s̄/g)max|K_i| ≤ |Σ|, then A*_+(Σ) ≤ |Σ|/2: the exponent is π for Σ and every measurable S. For P clusters of equal measure the condition is g ≥ s̄/(P−1).

**Corollary 18 (hierarchical sets).** Since the conclusion for Σ is of the same kind as the assumption on the K_i, one can go on with clusters of clusters. (The constants C(K,ε) depend on the shape of the set, not only on the number of components.) Example [FIX E2-6: it uses the Main Theorem, whose proof is computer-assisted]: Σ = K_1∪K_2, two pairs of intervals, |K_1| = |K_2|, lengths and distances inside each pair arbitrary; the exponent is π for every measurable S if the distance of the two hulls is at least their mean length. (Theorem 1 gives this only with |hull K_i| in the place of |K_i|.)

## 19. Proof of Theorem 15

The proof is the one of (1.1) (Section 3 of constructor_A.md), done level by level, beginning with the shortest component. Before the m-th step one has functions W_{m+1} ≥ 0 that control all components shorter than the m-th one, and only the part of the F_j above this level enters the balance.

**19.1. Notation.** Let F ∈ 𝓕(t), F = ΣF_j, F_(j) the part that belongs to the j-th longest component Σ_(j); E_m = {the m longest components}. Terms with σ_m = σ_{m+1} are 0 in (15.1); so we treat only the levels m with σ_m > σ_{m+1}, but for simplicity we write the proof as if all of them occurred. Let 0 = ε_{N+1} < ε_N < … < ε_2 =: η be small numbers, and let r > 0 be small compared with all differences ε_m−ε_{m+1} (r(2π diam Σ+πσ_1) ≤ ¼min(ε_m−ε_{m+1})). t is large, depending on all this. For a finite union U of open intervals u_U(z) is harmonic in D_U, u_U = 0 on ℝ∖U, u_U is subharmonic in ℂ, and
 (19.1) u_U(z) = |Im z|+P[u_U](z).
We define for m = N, N−1, …, 2
  b_j^m = (log|F_j|−W_{m+1}−ε_mt)^+ (j ∈ E_m), α^m = max_{j∈E_m}b_j^m, y^m = max_{i≠j∈E_m}(b_i^m+b_j^m),
  U_m = {α^m > 0}∪S_{2r} (S_{2r} = S+(−2r,2r)), W_{N+1} = 0, W_m = W_{m+1}+π(σ_m−σ_{m+1})t·u_{U_m} (on ℝ, and also in ℂ).
By induction U_m is a finite union of bounded open intervals: F_j → 0 at ∞, and on each component of U_{m+1} the function W_{m+1} is real analytic, near its end points in the variable (dist)^{1/2}. From (19.1)
 (19.2) W_{m+1}(z) = πσ_{m+1}t|Im z|+P[W_{m+1}](z).
Since W_{m+1} ≥ W_{m+2} and ε_m > ε_{m+1}, we have U_m ⊂ U_{m+1} (U_{N+1} := ℝ), so all terms of W_{m+1} are harmonic in D_{U_{m+1}}.
*Induction hypothesis H(m+1):* log|F_(i)| ≤ W_{m+1}+ε_{m+1}t on ℝ for all i ≥ m+1. (Empty for m = N.) We shall use: *for x ∈ ℝ∖U_{m+1} we have log|F_j(x)| ≤ W_{m+1}(x)+ε_{m+1}t for ALL j*; for j ∈ E_m this follows from α^{m+1}(x) = 0, for the others from H(m+1).

**19.2. Three inequalities at level m.** For large t
 (a) K_r∗y^m−y^m ≥ −(σ_1+σ_2−2σ_{m+1})λt on ℝ;
 (b) K_r∗y^m−y^m ≥ 2(g_m+σ_{m+1})λt−C_N at all x_0 ∈ ℝ∖S_{2r} with α^m(x_0) > 0;
 (c) K_r∗y^m−y^m ≥ 0 where y^m = 0.
*Proof.* (c) is clear. *(a)* Let c_j be the centre of tΣ_j and v_j(z) = (log|e(−c_jz)F_j(z)|−W_{m+1}(z)−ε_mt)^+. In D_{U_{m+1}} it is subharmonic, and it vanishes on ℝ∖U_{m+1}; as v_j ≥ 0, it is subharmonic in ℂ. By (19.2) v_j ≤ P[b_j^m]+π(σ_j−σ_{m+1})t|Im z|. So v = max_{i≠j∈E_m}(v_i+v_j) is subharmonic, equal to y^m on ℝ, and ≤ P[y^m]+π(σ_1+σ_2−2σ_{m+1})t|Im z|. Take the mean value over the disc |z−x| < r.
*(b)* Let M_0 = α^m(x_0)+W_{m+1}(x_0)+ε_mt = max_{j∈E_m}log|F_j(x_0)|. Let Σ^1 < … < Σ^m be the components in E_m ordered by position, and L_k = F^1+…+F^k. As in 3.2 there is k with |L_k(x_0)| ≥ ½e^{M_0}. By H(m+1) and |F(x_0)| ≤ 1 we have |L_m(x_0)| ≤ 1+N exp(W_{m+1}(x_0)+ε_{m+1}t) < ½e^{M_0}; so we may take 1 ≤ k ≤ m−1. The gap between Σ^k and Σ^{k+1} has a length ≥ g_m, but it may contain shorter components. Choose a point ζ/t in this gap that is not an interior point of a component of Σ, and let d_−, d_+ be its distances from Σ^k and Σ^{k+1}; d_−+d_+ ≥ g_m. Let L be the sum of ALL F_j whose components lie to the left of ζ/t, R = F−L. By H(m+1) |L(x_0)| ≥ ½e^{M_0}−N exp(W_{m+1}(x_0)+ε_{m+1}t) ≥ ¼e^{M_0}. Put
  H(z) = e(−ζz)R(z) for Im z > 0, H(z) = −e(−ζz)L(z) for Im z < 0,
  Φ(z) = (1/2πi)∫_{x_0−2r}^{x_0+2r}e(−ζs)F(s)ds/(s−z).
The segment does not meet S. As in 3.2 H−Φ is holomorphic in D = {|z−x_0| < r}, and |Φ| ≤ C″t in D∖ℝ and for the boundary values on D∩ℝ (|F| ≤ 1 on the segment, |F′| ≤ e^{Ct}). Consider
  q(z) = (log|H−Φ|−W_{m+1}(z)−½(ε_m+ε_{m+1})t)^+, z ∈ D.
*q is subharmonic in D.* This is clear in D∩D_{U_{m+1}}. At x ∈ D∩ℝ∖U_{m+1} we have |(H−Φ)(x)| ≤ |L(x)|+C″t ≤ N exp(W_{m+1}(x)+ε_{m+1}t)+C″t, so q(x) = 0 for large t.
*Upper bound.* Let β_+ (β_−) be the maximum of the b_j^m over all j ∈ E_m to the right (left) of ζ/t; β_++β_− ≤ y^m. In the half-plane ±Im z > 0 we have, for the parts in H that belong to E_m, log|e(−ζz)F_j| ≤ P[log|F_j|]−2πd_±t|Im z|, and log|e(−ζz)F_j| ≤ P[log|F_j|] for the shorter ones. With (19.2) and H(m+1)
  q ≤ ½(ε_m−ε_{m+1})t+P[β_±]−(2πd_±+πσ_{m+1})t|Im z|+C_N in D∖ℝ,
because the right side is positive in D by the choice of r (the shorter components and Φ contribute nothing to q for large t).
*Mean value.* As the mean value of π|Im z| over D is λ and that of P[β] is K_r∗β(x_0),
  q(x_0) ≤ ½(ε_m−ε_{m+1})t+½K_r∗y^m(x_0)−(g_m+σ_{m+1})λt+C_N,
while q(x_0) ≥ M_0−log 8−W_{m+1}(x_0)−½(ε_m+ε_{m+1})t = α^m(x_0)+½(ε_m−ε_{m+1})t−log 8. Since y^m ≤ 2α^m, this is (b). ∎

**19.3. The balance.** ∫(K_r∗y^m−y^m) = 0. With Z_m = {α^m > 0}∖S_{2r}, (a), (b), (c) give |Z_m|(g_m+σ_{m+1}−o(1)) ≤ (s̄−σ_{m+1})|S_{2r}|, that is
 (19.3) |U_m| ≤ |S_{2r}|·(g_m+s̄)/(g_m+σ_{m+1})·(1+o(1)), t → ∞.
*H(m) holds:* let v be the function v_j of (a) for the m-th longest component. It is subharmonic, v ≤ C+π(σ_m−σ_{m+1})t|Im z| by (19.2), and v = 0 on ℝ∖U_m. By (F3) v ≤ π(σ_m−σ_{m+1})t u_{U_m}, that is log|F_(m)| ≤ W_m+ε_mt on ℝ. For i ≥ m+1 log|F_(i)| ≤ W_{m+1}+ε_{m+1}t ≤ W_m+ε_mt.

**19.4. End of the proof.** By H(2) log|F_(j)| ≤ W_2+ηt for all j ≥ 2. On ℝ∖S_{2r} |F_(1)| ≤ 1+Σ_{j≥2}|F_(j)| ≤ N exp(W_2+ηt). The function (log|e(−cz)F_(1)|−W_2(z)−ηt−log N)^+, c the centre of tΣ_(1), is subharmonic in D_{U_2} and vanishes on ℝ∖U_2 ⊂ ℝ∖S_{2r}; so it is subharmonic in ℂ, it vanishes on ℝ∖S_{2r}, and by (19.2) it is ≤ C+π(σ_1−σ_2)t|Im z|. By (F3) it is ≤ π(σ_1−σ_2)t u_{S_{2r}}. So on ℝ, by (F1),
  log|F| ≤ 2log N+ηt+π(σ_1−σ_2)t m(S_{2r})+πtΣ_{m=2}^N(σ_m−σ_{m+1})·½|U_m|.
Insert (19.3) and let t → ∞, then r → 0 and η → 0. This is the first inequality in (15.1). The second one follows from 2m(S) ≤ |S| and (g+s̄)/(g+σ) = 1+(s̄−σ)/(g+σ), since Σ_{m≥2}(σ_m−σ_{m+1}) = σ_2. ∎

*Remarks.* (1) For x ∈ ℝ the proof gives more: log|F_(j)| ≤ πt[Σ_{m=j}^N(σ_m−σ_{m+1})·½|U_m|+o(1)] for j ≥ 2; so a component of rank j contributes at most e^{πt·½|S|·σ_j(1+s̄/g_N)}, and it is better if only the g_m with large m are small. (2) *Proof of (15.2).* Nothing in the proof requires that the levels are the lengths σ_m: insert further levels τ between σ_{m+1} and σ_m, with the same set E_m and the same g_m, the step from τ to τ′ > τ being W ↦ W+π(τ′−τ)t·u_U, U the set at level τ. Then (15.1) becomes a Riemann sum with the terms (τ′−τ)(g_m+s̄)/(g_m+τ). (3) Holes of Σ may be filled before the theorem is applied. (4) *Test* [numerical, no part of the proof] (code/testT1plus.py): for random S (≤ 3 components) and Σ (3 to 5 components of very different lengths), |S||Σ| = 9 and 16, the exact value of ½log(1/δ) was at most .83 times the bound.

## 20. Proofs of Corollary 16 and Theorem 17

**20.1. The condition (16.1).** g_m ≥ (s̄−mσ_{m+1})/(m−1) means (s̄−σ_{m+1})/(g_m+σ_{m+1}) ≤ m−1, and Σ_{m=2}^N(m−1)(σ_m−σ_{m+1}) = σ_2+…+σ_N.

**20.2. The uniform statement.** Assume that it fails for some N, ε. By (R) of round 3 (with m = N) there are pairs with |S_n| = 1, S_n a union of at most Q(N,ε) intervals, |Σ_n| = T_n, Ψ(Σ_n) ≤ |Σ_n| and log C(S_n,Σ_n) ≥ (π+ε)T_n+log n; by (N) T_n → ∞. Let Σ̂_n = T_n^{-1}Σ_n. We pass to a subsequence such that the number of components is always the same and the length of the j-th longest component of Σ̂_n converges to s_j, for every j. Let N′ be the number of the j with s_j > 0. The components with j > N′ are called short; let Σ_n′ be the union of the others. If N′ ≥ 2, the term m = N′ in (16.1) is ≤ 1, so liminf g_{N′}(Σ̂_n) ≥ s_{N′}(s_1+s_2)/2 > 0. So there is c > 0, independent of n, such that all components and all gaps of Σ_n′ have a length ≥ c. The terms with m < N′ in Ψ(Σ̂_n) and Ψ(Σ_n′) are the same, and the difference of the terms with m = N′ tends to 0. So Ψ(Σ_n′) ≤ 1+o(1). (For N′ = 1 this is trivial, Ψ(Σ_n′) = |Σ_n′|.)
Let ε′ > 0 be small. For large n Theorem 1 of round 3 removes the short components: δ(S_n,Σ_n) ≥ C^{-1}e^{−ε′T_n}δ(S_n^♯,T_n(Σ_n′+[0,ε′])), |S_n^♯| ≤ 1+ε′. By Lemma 4 of round 3, applied to S_n^♯ and then with exchanged roles, we may pass (up to a factor Ce^{3Nε′T_n} and after enlarging the sets by intervals [0,3Nε′]) to unions of components with hulls ≤ L resp. ≤ LT_n, L = L(N,Q,ε′). In Σ_n′ we shorten all gaps that are longer than L_1 = max(L,1/ε′) to L_1. The part of Σ_n′ that was selected is still contained in the new set (up to a translation), the hull of the new set is bounded, each distance of two components is ≥ min(old distance, L_1), so Ψ grows at most by Cε′. Now cover both sets by the intervals of a fixed fine grid that meet them. For infinitely many n the pair (S°,Σ°) of coverings is the same (up to translations); |S°| ≤ 1+Cε′, and Ψ(Σ°) ≤ 1+C(N,c)ε′, because Ψ is a Lipschitz function of the lengths and gaps as long as these are ≥ c/2. By Theorem 15 (by the theorem for one interval, if N′ = 1)
  log C(S_n,Σ_n) ≤ C+C_Nε′T_n+π|S°|Ψ(Σ°)T_n+o(T_n) ≤ (π+C(N,Q,c)ε′)T_n+o(T_n),
a contradiction if ε′ is small. ∎

**20.3. Lemma 23.** *For a finite union K and ε > 0 there is C(K,ε) with C(S,TK) ≤ C(K,ε)exp((2πA*_+(K)+ε)|S|T) for every measurable S with 0 < |S| < ∞ and all T > 0.*
*Proof.* Otherwise, by (R) and (N), there are unions S_n of at most Q(K,ε) intervals, |S_n| = 1, and T_n → ∞ with log C(S_n,T_nK) ≥ (2πA*_+(K)+ε)T_n+log n. Let ε′ > 0 be small. Localize S_n (Lemma 4 of round 3; this replaces K by a set contained in a translate of K+[−h,h], h = |K|ε′) and cover it by the intervals of a fine grid. So S_n is replaced by one of finitely many sets S°, |S°| ≤ 1+Cε′, and log C(S_n,T_nK) ≤ C+ε′|K|T_n+(2πA*(K+[−h,h])|S°|+ε′)T_n for large n. For ε′ → 0 we have A*(K+[−h,h]) → A*_+(K), a contradiction. ∎

**20.4. Proof of (17.5).** Let S be a finite union, η > 0, F ∈ 𝓕(t) for S and Σ, and F = ΣF_i, F_i the part with frequencies in tK_i. The hulls Q_i of the K_i are intervals with mutual distances ≥ g, and F ∈ PW_{t∪Q_i}. So Sections 3.1 to 3.3 of constructor_A.md (which use only that the spectrum of F_i lies in tQ_i) give, for b_i = (log|F_i|−ηt)^+, α = max b_i and U = {α > 0}∪S_r,
  |U| ≤ (1+s̄/g)|S_r|(1+o(1)), |F_i| ≤ e^{ηt} on ℝ∖U.
Fix i and x_0 ∈ ℝ, and let G(x) = F_i(x)φ(x−x_0), φ(x) = sin(πηtx)/(πηtx). Then G has its spectrum in tK_i+[−ηt/2,ηt/2] ⊂ t(K_i+[−η,η]), |φ| ≤ 1, φ(0) = 1, and ∫_{ℝ∖U}|G|² ≤ e^{2ηt}∫φ² = e^{2ηt}/(ηt). By Lemma 23, applied to the set K_i+[−η,η] and the measurable set U,
  |F_i(x_0)|² = |G(x_0)|² ≤ t|K_i+[−η,η]|·‖G‖_2² ≤ C(η)·t·exp{(2πA*_+(K_i+[−η,η])+η)|U|t+2ηt}.
C(η) does not depend on t, F, x_0. So sup_ℝlog|F| ≤ πt(1+s̄/g)|S_r|max_iA*_+(K_i+[−η,η])+C′ηt+o(t). Let t → ∞, r → 0, η → 0: A(S,Σ) ≤ (1+s̄/g)|S|max_iA*_+(K_i), because A*_+(K+[−η,η]) ≤ A*(K+[−2η,2η]) → A*_+(K). We apply this to Σ+[−h,h] (hulls longer by 2h, distances ≥ g−2h) and let h → 0. This is (17.5). ∎

*The three examples of sets K with A*_+(K) ≤ |K|/2.* K+[−h,h] has at most two components, if K has; so A*(K+[−h,h]) ≤ ½|K+[−h,h]|. For K with |hull K| ≤ (1+κ_1/2)|K| the set K+[−h,h] satisfies the assumption of Theorem 12 for small h. And Ψ(K+[−h,h]) → Ψ(K), so Theorem 15 gives A*_+(K) ≤ ½Ψ(K). ∎

## 21. Numerical evidence for the general case, and what is missing

[numerical, no part of any proof] For a pair of finite unions with |S| = |Σ| = 1 one can start with the bounds A_y(S,Σ) ≤ |hull Σ|u_S(y), A_η(Σ,S) ≤ |hull S|u_Σ(η) and with the bounds for the parts F_j that Theorem 15 gives (Remark (1) in Section 19), together with the bounds of Theorems 1 and 5, for all possible fillings of gaps, in both roles, and then iterate (S1) and (S2) of Lemma 13 for all hulls of consecutive components. Let 𝔅(S,Σ) be the bound for A(S,Σ) that comes out (code/closed_system.py). In adversarial searches (local minimization, components are added one by one; up to 6+6 components, all lengths and gaps between e^{−11} and e^{3.5}; a shorter search with lower limit e^{−23}) the smallest value of
  (1−2𝔅(S,Σ))/min{d(S),d(Σ)}
was .37. In these tests it did not go to 0 when more components were allowed; the critical pairs have two or three relevant components in each set. With Theorem 1 in the place of Theorem 15 the same system failed (𝔅 up to .511) for pairs with 4+4 and more components, some of them short and far away; Theorem 15 alone repairs all these cases.

*Conjecture.* A(S,Σ) ≤ ½−c·min{d(S),d(Σ)} for all finite unions with |S| = |Σ| = 1, c > 0 absolute; and this follows from Lemma 13 and the bounds that do not depend on S (Theorem 15, or the sharper Theorem 19 of the third addendum). By Proposition 13(b) this would give the exponent π, with a constant C(ε,K), for all measurable S and all measurable Σ contained in K intervals of length ≤ K|Σ|.

*What is missing* is a purely potential-theoretic statement about pairs of finite unions: that the closed system always closes. For Σ with two components this is Section 9; for S or Σ close to an interval it is Theorem 12. In general several scales of gaps occur in both sets, and one has to decide at each scale which set gains and which one loses. In the limit of well separated scales the balance is favourable [heuristic]: let 𝒢 be the largest one of the numbers min(gap, mass behind the gap) in both sets, and use the set T to which it belongs; the gaps of the other set are filled up to the last one that is shorter than the defect d(T); then the loss that comes from the other set is smaller than the gain of T by a factor that tends to 0 with the ratio of the scales. For comparable scales there is, at the moment, only the numerical evidence.
