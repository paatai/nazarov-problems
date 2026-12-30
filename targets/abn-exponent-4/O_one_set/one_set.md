Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/one_set.md` (md5 91d220d210439676c6b9f249668d505b). The additions of the hostile audit O1 are carried out and marked [FIX O1-...]. No statement is changed. Theorem 21 is an implication; its hypothesis is NOT proved. constructor_A.md, near_intervals.md, many_intervals.md are in `../E_two_intervals/`, limit_theorem.md, weighted_reflection.md in `../R_reflection/`. See `../AUDIT.md`.

# N131: reduction to one set (fourth round, constructor A, third addendum to constructor_A.md)

**Status.** Proved here, without a computer: Theorem 19 (a bound for the parts F_j, and for A(S,Σ), that does not depend on S; for short components with the sharp constant of Lemma 24) and Theorem 21 (reduction to ONE set: if every finite union T satisfies (F), (H) or (N) of Section 25, or if every T is good or satisfies (H′), then A(S,Σ) ≤ |S||Σ|/2 for all pairs of finite unions). Not proved: that every T satisfies these conditions; Section 26 contains the numerical evidence.

Notation: constructor_A.md, Sections 0, 2, 3; many_intervals.md, Section 19. Ω = {w : Re w > 0}; arccos is holomorphic in ℂ∖((−∞,−1]∪[1,∞)), Re arccos is continuous on ℂ, 0 on [1,∞), π on (−∞,−1], π/2 on iℝ.

**The function 𝓡.** For Δ ≥ 0, q ≥ 0, γ > 0 let H = Δ+2q. For c ∈ (Δ,H+2γ] and Λ ≥ max{4/c, (4/π)(c²−Δ²)^{−1/2}} put
  Ψ_∞ = (2/π)arccos(Δ/c)−Λq, Ψ_Z = sup_{p≥0}[(2/π)arccos(max{−1,min{1,(H+2γ−2p)/c}})−Λp]^+,
  𝓡(Δ,q,γ) = min{1+H/(2γ), inf (1−Ψ_Z)/(Ψ_∞−Ψ_Z)}, the infimum over all such (c,Λ) with Ψ_∞ > Ψ_Z.
For q = 0 one takes c = H+2γ and Λ → ∞ and gets
 (22.1) 𝓡(H,0,γ) ≤ R(2γ/H), R(h) := π/(2arccos(1/(1+h))).
R(h) ~ π/(2(2h)^{1/2}) for h → 0, much smaller than 1+1/h.

**Theorem 19.** Let Σ have N ≥ 2 components of lengths σ_1 ≥ … ≥ σ_N, Δ = σ_1−σ_2, and for 0 < τ < σ_2 let g(τ) be the smallest distance between two components of length > τ. Put
  B_j = ½∫_0^{σ_j}𝓡(Δ, σ_2−τ, g(τ)+τ)dτ, j ≥ 2.
Then for every finite union S with |S| = 1 (in general multiply by |S|)
 (22.2) sup_ℝ|F_(j)| ≤ exp(πt(B_j+o(1))), F ∈ 𝓕(t), t → ∞, j ≥ 2; A_η(Σ,S) ≤ B_j for η ∈ Σ_(j);
 (22.3) A(S,Σ) ≤ B_2+(σ_1−σ_2)m(S).

*What is new.* The first term in the definition of 𝓡 gives (15.2). If the component Σ_(j) and all other short components are short in comparison with the smallest gap g, then q = σ_2−τ is small in comparison with γ, and B_j ≈ ½σ_jR(g/s̄), s̄ = (σ_1+σ_2)/2. (The constant R(h) is sharp in Lemma 24 for q = 0: for the periodic set S with components of length s and period L the function X = H sin(πz/L)(sin²(πz/L)−sin²(πs/(2L)))^{−1/2} is real and ≥ H/cos(πs/(2L)) =: H(1+h) on the gaps, imaginary on S, X → H at i∞, and L/s = R(h).) Put into the transplantation bound (Theorem 3) this has a simple meaning. Let σ_1 ≈ 1 and let the short component have the distance g from Σ_1. The exit probability from the centre of Σ_1 to the region up to the short component is ω = (2/π)arctan((g/(1+g))^{1/2}), and
 (22.4) ω·R(2g) = ½ for all g > 0.
So the short component of length σ costs ω·½σR(2g) = ¼σ, for the worst set S, while the main interval is shorter by σ, which gains ½σ. (With (15.2) the cost is about σ/(2πg^{1/2}).)

## 22. An inequality for boundary values

**Lemma 24.** Let X, Y be holomorphic in ℂ_+, Re X ≥ 0, Re Y ≥ 0, X(iy) = H+O(y^{−2}), Y(iy) = q+O(y^{−2}) for y → ∞, H = Δ+2q, Δ, q ≥ 0, and let γ > 0. Let S, Z ⊂ ℝ be disjoint measurable sets of finite measure such that the boundary values (they exist a.e.) satisfy for almost all x
  X−2Y is real on ℝ∖S; Re X ≥ H+2γ on Z; Re X ≥ H and Re Y ≥ q on ℝ∖(S∪Z).
Then |S∪Z| ≤ 𝓡(Δ,q,γ)|S|.
*Proof.* *First bound.* Re X(iy) is at least the Poisson integral of its boundary values. So H+O(y^{−2}) ≥ (1/π)∫y(x²+y²)^{−1}[H+2γ1_Z−H1_S]dx; multiply by πy and let y → ∞: 2γ|Z| ≤ H|S|.
*Second bound.* Let (c,Λ) be admissible, first with Λ > 4/c. For (X,Y) ∈ Ω̄² let a = X−2Y, p = Re Y and
  Ψ(X,Y) = max{(2/π)Re arccos(a/c)−Λp, 0}.
[FIX O1-1: If q = 0, then Re Y is the Poisson integral of a positive measure of total mass lim πy·Re Y(iy) = 0; so Y ≡ 0, and ψ = max{(2/π)Re arccos(X/c),0} is subharmonic, because Re X > 0 or X ≡ 0. If H = 0, the first bound gives |Z| = 0.]
*Ψ is plurisubharmonic in Ω².* The function Re arccos(a/c) is harmonic in a off the two slits, and it is subharmonic near [c,∞), because it is ≥ 0 and vanishes there. If a ∈ (−∞,−c], then 2p = Re X−a ≥ c, so (2/π)Re arccos(a/c)−Λp ≤ 2−Λc/2 < 0; therefore Ψ = 0 in a neighbourhood of such points.
*Ψ ≤ 1.* If Re a ≥ 0, then Re arccos(a/c) ≤ π/2. If Re a < 0, then |Re a| ≤ 2p, and Re arccos(a/c) ≤ π/2+arcsin(min{1,|Re a|/c}) (for fixed Re a it is largest for real a). As arcsin s ≤ πs/2 on [0,1], Ψ ≤ max{1+2p/c−Λp,0} ≤ 1.
*On ℝ∖(S∪Z)* a is real and a ≥ H−2p = Δ−2(p−q), p ≥ q. Let z = p−q ≥ 0 and h(z) = arccos(max{−1,(Δ−2z)/c})−arccos(Δ/c). We have (2/π)h(z) ≤ Λz: h is concave for z ≤ Δ/2 with h′(0) = 2(c²−Δ²)^{−1/2}, it is convex between Δ/2 and z_1 = (Δ+c)/2, constant for z ≥ z_1, and (2/π)h(z_1) = 1+(2/π)arcsin(Δ/c) ≤ 1+Δ/c = 2z_1/c ≤ Λz_1. Hence Ψ ≤ Ψ_∞ there (Ψ_∞ > 0). *On Z* a is real and a ≥ H+2γ−2p, so Ψ ≤ Ψ_Z.
*Conclusion.* ψ(z) = Ψ(X(z),Y(z)) is subharmonic in ℂ_+, 0 ≤ ψ ≤ 1, so it is at most the Poisson integral of its boundary values. Near the point (H,q) Ψ is a Lipschitz function (Δ < c), so ψ(iy) = Ψ_∞+O(y^{−2}). Hence
  Ψ_∞+O(y^{−2}) ≤ (1/π)∫y(x²+y²)^{−1}[Ψ_∞+(1−Ψ_∞)1_S−(Ψ_∞−Ψ_Z)1_Z]dx,
and y → ∞ gives (Ψ_∞−Ψ_Z)|Z| ≤ (1−Ψ_∞)|S|, that is |S∪Z| ≤ |S|(1−Ψ_Z)/(Ψ_∞−Ψ_Z). The case Λ = 4/c follows by continuity. ∎

## 23. The size of the ghost set

We repeat the scheme of Section 19 with a partition 0 = τ_0 < τ_1 < … < τ_K = σ_2 that contains all lengths σ_j, j ≥ 2. For k = 1,…,K let E_k = {j : σ_(j) ≥ τ_k} [FIX O1-2: E_k contains Σ_(1) and at least one more component, because τ_k ≤ σ_2], g_k = g(τ) for τ ∈ (τ_{k−1},τ_k) (the smallest distance of two components in E_k), H_k = σ_1+σ_2−2τ_{k−1}, q_k = σ_2−τ_{k−1}, γ_k = g_k+τ_{k−1}; so H_k = Δ+2q_k. Let 0 = ε_0 = ε_0′ < ε_1 < ε_1′ < ε_2 < … < ε_K′ be small numbers. For F ∈ 𝓕(t) let W_0 = 0, U_0 = ℝ and
  b_j^k = (log|F_j|−W_{k−1}−ε_kt)^+ (j ∈ E_k), α^k = max_jb_j^k, y^k = max_{i≠j}(b_i^k+b_j^k), w^k = max over all j ∈ E_k except the longest component Σ_(1),
  U_k = {α^k > (ε_k′−ε_k)t}∪S_{2r}, W_k = W_{k−1}+π(τ_k−τ_{k−1})t·u_{U_k}.
Exactly as in Section 19 (with τ_{k−1} for σ_{m+1}, ε′_{k−1} for ε_{m+1}) one gets for large t: U_k ⊂ U_{k−1}; log|F_j(x)| ≤ W_{k−1}(x)+ε′_{k−1}t for all j if x ∉ U_{k−1}; log|F_j| ≤ W_{k−1}+ε′_{k−1}t on ℝ if σ_j ≤ τ_{k−1}; and for all 0 < ϱ ≤ r
 (a) K_ϱ∗y^k−y^k ≥ −H_kλ(ϱ)t and K_ϱ∗w^k−w^k ≥ −q_kλ(ϱ)t on ℝ;
 (b) K_ϱ∗y^k−y^k ≥ 2γ_kλ(ϱ)t−C on {α^k > 0}∖S_{2r};
 (d) |y^k−2w^k| ≤ C on ℝ∖S_{2r}.
Here (d) is new: at x ∉ S_{2r} each F_j satisfies |F_j| ≤ 1+Σ_{i≠j}|F_i|; so, if α^k(x) > 0 is attained by j, there is another i ∈ E_k with b_i^k(x) ≥ α^k(x)−C (the components not in E_k are too small); hence y^k and 2w^k both lie between 2α^k−2C and 2α^k. By (19.3) |{α^k > 0}| ≤ C.

**Lemma 25.** limsup_{t→∞}sup_{F∈𝓕(t)}|U_k| ≤ 𝓡(Δ,q_k,γ_k)·|S_{2r}|.
*Proof.* We drop k and write H, q, γ. Take t_n → ∞ and F_n ∈ 𝓕(t_n) for which |U| tends to the left side. Let ŷ_n = y/(πt_n), ŵ_n = w/(πt_n); 0 ≤ ŵ_n ≤ ŷ_n ≤ C_1. By (a), for all radii, the functions
  V_n = P[ŷ_n]+H|Im z|, Y_n = P[ŵ_n]+q|Im z|
are subharmonic in ℂ. For ξ_n ∈ ℝ consider the translates V_n(·+ξ_n), Y_n(·+ξ_n), S_{2r}−ξ_n. After passing to a subsequence, V_n(·+ξ_n) → V and Y_n(·+ξ_n) → 𝒴 in L¹_loc(ℂ), where V, 𝒴 are subharmonic; and S_{2r}−ξ_n → S′ in measure on bounded sets, |S′| ≤ |S_{2r}|. The Riesz masses are bounded on compact sets, and ζ ↦ log|·−ζ| is continuous from ℂ to L¹(I) for bounded intervals I ⊂ ℝ; so the restrictions to ℝ converge in L¹_loc(ℝ), and, for a further subsequence, almost everywhere on ℝ. Let ŷ, ŵ be the restrictions of V, 𝒴 to ℝ. By (19.3) ∫ŷ_n ≤ C, so P[ŷ_n](x+iy) ≤ C/y, and V = P[ŷ]+H|Im z|, ∫ŷ < ∞, similarly for 𝒴.
Let X = ∂_yV+i∂_xV, Y = ∂_y𝒴+i∂_x𝒴 in ℂ_+. They are holomorphic, their real parts are ≥ 0, because the Riesz measures are, and X = H+O(y^{−2}), Y = q+O(y^{−2}) at iy, y → ∞. We check the assumptions of Lemma 24 for S′ and Z = {ŷ > 0}∖S′.
– By (d) ŷ = 2ŵ almost everywhere on ℝ∖S′. So V−2𝒴 is harmonic in ℂ_+ with boundary values 0 on ℝ∖S′, extends by reflection, and X−2Y is real on ℝ∖S′.
– Let 2m be the measure ΔV on ℝ and m_a its density. Almost everywhere the boundary value of Re X is m_a. Let M_ϱ be the mean value over the disc of radius ϱ. By Riesz' formula M_ϱ[V](x)−V(x) = (λ(ϱ)/π)(m_a(x)+o(1)), ϱ → 0, for almost all x. If ŷ(x) = 0, then M_ϱ[V](x) ≥ M_ϱ[H|Im z|] = Hλ(ϱ)/π; so m_a ≥ H almost everywhere on {ŷ = 0}. In the same way Re Y ≥ q almost everywhere on {ŵ = 0}. For almost all x ∈ Z we have ŷ_n(x+ξ_n) → ŷ(x) > 0, so α > 0 at x+ξ_n for large n, and (b), divided by πt_n, gives M_ϱ[V](x)−V(x) ≥ (H+2γ)λ(ϱ)/π for 0 < ϱ ≤ r. So Re X ≥ H+2γ almost everywhere on Z.
Lemma 24 gives |S′∪Z| ≤ 𝓡|S′|. (If |S′| = 0, then ŷ = 0 almost everywhere.)
*Nothing escapes.* Let κ = (ε_k′−ε_k)/π. For large n U ⊂ {dist(·,S) ≤ L_0} with some L_0: otherwise there are ξ_n with ŷ_n(ξ_n) > κ and dist(ξ_n,S) → ∞. Then S′ = ∅, ŷ = 0 almost everywhere, V = H|Im z|. But V_n is subharmonic, so M_ϱ[V](0) = lim M_ϱ[V_n](ξ_n) ≥ κ for every ϱ > 0, while M_ϱ[H|Im z|] = Hλ(ϱ)/π < κ for small ϱ.
Now let ξ_n = 0. As ŷ_n → ŷ almost everywhere on the bounded set {dist(x,S) ≤ L_0}, limsup|U∖S_{2r}| ≤ limsup|{ŷ_n > κ}∖S_{2r}| ≤ |{ŷ ≥ κ}∖S′| ≤ |Z|. So limsup|U| ≤ |S_{2r}∪Z| ≤ 𝓡|S_{2r}|. ∎

## 24. Proof of Theorem 19

As in 19.3 and 19.4 one has log|F_(j)| ≤ πtΣ_{k: τ_k≤σ_j}(τ_k−τ_{k−1})u_{U_k}+ε_K′t for j ≥ 2, and log|F_(1)| ≤ W_K+ε_K′t+C+π(σ_1−σ_2)t u_{S_{2r}}. With u_U ≤ ½|U| and Lemma 25
  limsup_{t→∞}sup_F(1/(πt))sup_ℝlog|F_(j)| ≤ ½|S_{2r}|Σ_{τ_k≤σ_j}(τ_k−τ_{k−1})𝓡(Δ,σ_2−τ_{k−1},g_k+τ_{k−1})+ε_K′/π.
On (0,σ_2) the function τ ↦ 𝓡(Δ,σ_2−τ,g(τ)+τ) is nonincreasing: g(τ) is nondecreasing, H+2γ = Δ+2σ_2+2g(τ); so with growing τ the first term decreases, the range of c grows, Ψ_∞ increases and Ψ_Z decreases, and (1−Ψ_Z)/(Ψ_∞−Ψ_Z) decreases in Ψ_∞ and increases in Ψ_Z. So the sums converge to the integral when the partition is refined. Let r, ε → 0 and refine the partition: this is the first part of (22.2), and (22.3) follows as in 19.4.
*The bound for A_η(Σ,S).* Let f ∈ L²(S), ∫_{ℝ∖tΣ}|f^|² ≤ 1, and let F be the function with F^ = f^1_{tΣ}. Then ∫_{ℝ∖S}|F|² ≤ 1, and by Section 2 (2.1) hFe^{−C_1ht} is in 𝓕(t) for the set S_h. So |F_(j)| ≤ h^{−1}exp(πt(B_j(1+C h)+C h+o(1))) on ℝ. To pass to f^ on tΣ_(j) we need ∫|F_(j)|². We have F_(j) = F∗k, where k^ = 1 on tΣ_(j), k^ = 0 on the other components, |k^| ≤ 1; we take for k^ a convolution of ⌈t⌉+1 normalized indicator functions, so that |k(x)| ≤ Ct(C/|x|)^{t}. As ‖F‖_2 ≤ e^{C_0t}, the contribution of S to F_(j)(x) is ≤ e^{−t} for |x| ≥ L, L large, and that of ℝ∖S has an L²-norm ≤ 1. So ∫_{tΣ_(j)}|f^|² = ∫|F_(j)|² ≤ 2L sup|F_(j)|²+C. The pointwise bound follows, applied to Σ+[−h,h], by means over small discs as at the end of 6.1. [FIX O1-4: For Σ_h = Σ+[−h,h] we have g_h(τ) = g(τ−2h)−2h for τ > 2h, so the integrand for Σ_h at τ is the one for Σ at τ−2h, and B_j(Σ_h) = B_j(Σ)+O(h).] ∎

## 25. Reduction to one set

T, T′ denote finite unions of intervals with measure 1, d(T) = 1−2m(T). In a pair (S,Σ) each of the two sets can play the role of T. We write A_y(T,T′) for y ∈ T and A_η(T′,T) for η ∈ T′.

**25.1. Bounds that do not depend on the partner.** Let K_1,…,K_n be the components of T. We call β_i a *universal bound* for K_i if A_y(T,T′) ≤ β_i uniformly for y ∈ K_i, for every finite union T′ with |T′| = 1. Sources:
(B1) Theorem 19 for T, or for a set T^♯ that arises from T by filling some gaps (A_y(T,T′) ≤ A_y(T^♯,T′)): β_i = B_j, if K_i lies in the j-th longest component of T^♯, j ≥ 2, and β_i = B_2+½(σ_1−σ_2), if it lies in the longest one.
(B2) *Clusters.* Let T = C_1∪…∪C_P, P ≥ 2, where the hulls of the C_i are disjoint, h_(1) ≥ h_(2) ≥ … their lengths, g their smallest distance. Then for y ∈ C_i
 (25.1) A_y(T,T′) ≤ A*_+(C_i)·𝓡(h_(1)−h_(2),h_(2),g).
*Proof.* As for Theorem 17 (Section 20.4): the parts belonging to the C_i have their spectra in the hulls, Lemma 25 (first step, τ_0 = 0) for the union of the hulls gives |U| ≤ 𝓡|S_{2r}|(1+o(1)) instead of (1+s̄/g)|S_r|(1+o(1)), and each part is ≤ exp(πtA*_+(C_i)|U|+o(t)) by Lemma 23. Then use the last part of Section 24. ∎ [FIX O1-3: If one uses that C_i is good, this is needed for C_i+[−h,h] and small h (normalized to measure 1), since (25.1) contains A*_+.] Here A*_+(C) ≤ ½|C|, if C has at most two components (Main Theorem), and always A*_+(C) ≤ min{½|hull C|, (4log2/π)|C|} (the second bound is the inequality with exponent 8log2 of the sheet).

**25.2. Admissible pairs.** We call (κ,β), κ, β ≥ 0, an *admissible pair* of T if for every T′
 (25.2) A_x(T′,T) ≤ κu_{T′}(x)+β uniformly for x ∈ T′.
Then A(T′,T) ≤ ½κ(1−d(T′))+β. Sources:
(P1) (|J|,β_J), J the hull of some consecutive components of T, β_J the largest universal bound of the components outside J (0 if there are none): this is (S1) of Lemma 13.
(P2) (σ_1−σ_2,B_2) for T or for T^♯: this is what the proof of Theorem 19 gives (log|F| ≤ W_K+π(σ_1−σ_2)t u_{S_{2r}}+…).
(P3) If (κ,β) is admissible and κ′ ≥ κ, then (κ′,β) is admissible.
We define
  e(T) = inf{κ−1+2β : (κ,β) admissible, κ ≥ 1}, h(T) = inf{1−(1−2β)/κ : (κ,β) admissible, κ > 0},
where only finitely many admissible pairs are considered (for instance all pairs from (P1), (P2)). Since (|hull T|,0) is admissible, h(T) < 1. If h(T) ≤ 0, then A(T′,T) ≤ ½ for all T′.

**25.3. The conditions.** T is *good* if A(T,T′) ≤ ½ for every T′. For an interval B and a function ℓ ≥ 0 on T∖B let ℓ̃ be the outward majorant.
(F) There are a hull B of some consecutive components of T and universal bounds β_i ≤ ½ such that max_{x∈B}(u_B(x)+E_xℓ̃(X_τ)) ≤ ½ for ℓ = β_i on K_i.
(H) d(T) ≥ e(T).  (H′) d(T) ≥ h(T).
(N) There are B and universal bounds β_i such that max_{x∈B}(u_B(x)+E_xℓ̃(X_τ)) ≤ ½ and sup ℓ ≤ ½ for ℓ(y) = min{u_T(y)+½e(T), β_i}, y ∈ K_i, K_i outside B.
(F) implies that T is good, by (S2) of Lemma 13; it concerns only T. (H) and (N) also concern only T.

**Theorem 21.** (a) Suppose that every finite union T with |T| = 1 that is not an interval satisfies (F), (H) or (N). Then A(S,Σ) ≤ |S||Σ|/2 for all finite unions S and Σ.
(b) Suppose that every finite union T with |T| = 1 is good or satisfies (H′). Then the same conclusion holds.
*Proof.* Let |S| = |Σ| = 1. If one of the sets is an interval, the claim is the one-interval theorem.
(a) Let T be the one of the two sets for which e is larger, T′ the other one: e(T′) ≤ e(T). If T satisfies (F), it is good. Let (κ,β) be an admissible pair of T′ with κ ≥ 1, κ−1+2β = e(T′). If T satisfies (H), then
  A(T,T′) ≤ ½κ(1−d(T))+β ≤ ½[κ−d(T)+2β] = ½[1+e(T′)−d(T)] ≤ ½.
Let T satisfy (N). For y ∈ T we have u_T(y) ≤ ½ by (F1), so by (25.2)
  A_y(T,T′) ≤ κu_T(y)+β ≤ u_T(y)+½(κ−1)+β ≤ u_T(y)+½e(T),
uniformly, and A_y(T,T′) ≤ β_i on K_i. So ℓ in (N) is a bound for A_y(T,T′) on T∖B; it is ≤ ½ there, and (S2) with the profile ℓ̃ gives A_x(T,T′) ≤ u_B(x)+E_xℓ̃(X_τ) ≤ ½ on T∩B. Hence A(T,T′) ≤ ½.
(b) If S or Σ is good, we are done. Otherwise d(S) ≥ h(S) and d(Σ) ≥ h(Σ). Let T be the one with the larger h, T′ the other one, and let (κ,β) be an admissible pair of T′ with 1−(1−2β)/κ = h(T′). As h(T′) ≤ h(T) ≤ d(T),
  A(T,T′) ≤ ½κ(1−d(T))+β ≤ ½κ(1−h(T′))+β = ½(1−2β)+β = ½. ∎

*Remarks.* (1) By Theorem 5 of round 3 and Proposition 13(b) the conclusion gives the exponent π with a constant C(ε,M,N) for all S, Σ with at most M, N components, and with a constant C(ε,K) for all measurable S and all measurable Σ contained in K intervals of length ≤ K|Σ|. [FIX O1-5: This does not give a constant that depends on ε only for all pairs of measurable sets; for this one needs in addition uniformity for sets Σ that are spread over many distant intervals.] (2) In the hypothesis every T occurs, with any number of components; the universal bounds of T may use the theorem for sets that are already known to be good. (3) Any improvement of the universal bounds or of the list of good sets makes the hypothesis weaker.

## 26. What is known about the remaining statement

(D) *Every finite union T with |T| = 1 is good or satisfies d(T) ≥ h(T).*

*Sets known to be good.* One or two intervals (one-interval theorem, Main Theorem); sets that almost fill one interval (Theorem 12) or two intervals (Corollary 14 of near_intervals.md); sets with Ψ(T) ≤ |T| (Corollary 16); (F), by (S2); sets with a component [a,b] that satisfies the reach conditions (W1), (W2) of weighted_reflection.md, and sets that satisfy condition (W) there (these two use the reflection theorem of limit_theorem.md).

*Numerical evidence* [no part of a proof]. The program code/one_set_test.py computes the conditions (F), the reach conditions, (W) and (H′) with the universal bounds (B1), (B2). Among random sets and in adversarial searches (up to 8 components, lengths and gaps between e^{−10} and e) nearly all sets satisfy one of them with room. The only exceptions that were found violate all conditions by very little ((F): value ≤ .51 instead of .5) [FIX O1-6: the hostile auditor found worse ones: T = (0,.037)∪(.088,.2484)∪(.269,.2984)∪(.3176,.3292)∪(.5819,1.3435), d−h = −.023, value of (F) .519; T = (0,.8125)∪(1.0014,1.1194)∪(1.16,1.2203)∪(1.243,1.2524), d−h = −.021, value of (F) .517. With the better universal bounds of `../D_bound/BOUND_FINAL_D.md` (F) holds for them.]; they have one component of length ≈ .8, a second one of length ≈ .1–.15 at distance ≈ .2, and a tail of short components behind the second one. The bounds 𝓡 used there are not optimal. For pairs of sets the same bounds, used together, have a margin ≥ .41·min{d(S),d(Σ)} in all tests.
