Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/BLOCKS_FINAL_A.md` (md5 440c733a9325fce2aaea88f63d8755b0). The fixes B1, B2, B3, B4, B6 of the hostile audit are carried out with the texts of the auditor and marked [FIX Q-B...]. Theorem Q and Corollaries 1 to 3 are not changed; the hypothesis of (2.1) is corrected. "[W]" is `../R_reflection/weighted_reflection.md`, "[L]" is `../R_reflection/limit_theorem.md`, "[P]" is `../P_point_reflection/POINT_REFLECTION_v2.md`; "one_set_D" is `../D_bound/`. Everything here rests on Theorem Rw of [W]. **The last paragraph of Section 2 is a guide to leading order, not a theorem; it is not used anywhere (B5).** See `../AUDIT.md`.

# N131: arbitrary blocks of the second set at a reflection point (fourth round, constructor A)

**Status.** 30 December 2026. Complete proofs, relative to limit_theorem.md ("[L]"), weighted_reflection.md ("[W]", Theorem Rw, (1.2)–(1.5)) and POINT_REFLECTION_FINAL_A.md ("[P]"). No computer.

*What is new.* At a point x_1 that is reached by reflections, a sum F_J = Σ_{j∈J}F_j of ANY components of F behaves as if these components formed ONE interval of length |Σ_J|: no gaps, no hulls, no numbers of components enter. So "removal of a part of the second set with exit weights", known before only for intervals, holds for every union of components.

## 0. Setting
As in [P], Section 0: S, Σ = Σ_1∪…∪Σ_N finite unions, ℓ ≥ 0 an upper semicontinuous step function on ℝ∖S with finitely many steps and bounded support, φ = +∞ on S, φ = ℓ off S; admissible mirrors and steps as there. 𝓕_ℓ(t) = {F ∈ PW_{tΣ} : ∫_{ℝ∖S}|F|²e^{−2πtℓ} ≤ 1}; F_j = the part of F with frequencies in tΣ_j. For v ∈ ℂ^N, v ≠ 0, let J = J(v) = {j : v_j ≠ 0}, F_v = Σ_jv_jF_j, Σ_J = ∪_{j∈J}Σ_j. (Main case: v_j = 1 for j ∈ J; then F_v = F_J.)
We say that x_1 ∈ int S is *reached* if for every R_1 all y ∈ ℝ∖S with |y| ≤ R_1 are carried to x_1 by a bounded number of admissible steps with mirrors in a compact set (the hypothesis of Theorem P of [P]).
We write |F_v| ⪯ g on a set M, if for every ε > 0 there is C with |F_v(y)| ≤ Ce^{πt(g(y)+ε)} for all y ∈ M, t ≥ 1, F ∈ 𝓕_ℓ(t).

## 1. The theorem
**Theorem Q.** *Let x_1 be reached.*
(a) *Let g ≥ 0 be a step function on ℝ∖S (finitely many steps, bounded support, upper semicontinuous), and |F_v| ⪯ g on ℝ∖S. Then |F_v| ⪯ |Σ_J|u_S(x_1)+E_{x_1}g(X_τ) at x_1 (exit from S).*
(b) *If |F_v| ⪯ Y at x_1 (Y ≥ 0 a number), then |F_v| ⪯ Y on ℝ∖S and at every point of S that is carried to x_1 by admissible steps (uniformly, if the steps are uniformly bounded).*

*Proof.* [FIX Q-B4: Left- and right-admissible mirrors are used with one s(t); this is justified in the proof of Theorem P of [P], version 2, [FIX PR-I1].] Notation of [W]: S_s, ℓ_s, ‖F‖_s, p_{s,w}(v) = sup{|F_v(w)| : ‖F‖_s ≤ 1}, s_0 small. Let t → ∞ along any sequence; as in the proof of Theorem P there are a subsequence and s = s(t) ∈ [s_0,2s_0] with
 (1.1) p_{s,y}(v′) ≤ e^{o(t)}p_{s,x_1}(v′) for all v′ ∈ ℂ^N and all y ∈ ℝ∖S, |y| ≤ R_1 (all these points are carried to x_1, and Theorem Rw holds for every real point) [FIX Q-B1; version 1 had ℝ∖S_s, which is enough for (a) but not for (b)],
and the same for the points y ∈ S that are carried to x_1. For |y| ≥ R_1 (real) p_{s,y}(v′) ≤ t^C|v′| by (1.3), (1.4) of [L], [W], and p_{s,x_1}(v′) ≥ c|v′|. As 𝓕_ℓ(t) ⊂ {‖F‖_s ≤ 1}, (b) follows from (1.1) and p_{s,x_1}(v) ≤ t^Ce^{C√s_0t}p_{0,x_1}(v) ((1.5) of [W]); then s_0 → 0.
(a) Let V_J = {v′ ∈ ℂ^N : v′_j = 0 for j ∉ J}, n = #J, 𝒦_J(x) the matrix of the form p_{s,x}(v′)² on V_J, and 𝒦̄_J(x) its quotient form on V_J/ℂv. With suitable fixed bases det 𝒦_J(x) = p_{s,x}(v)²det 𝒦̄_J(x). By (1.1) det 𝒦̄_J(y) ≤ e^{o(t)}det 𝒦̄_J(x_1) for y ∈ ℝ∖S_s, |y| ≤ R_1; and det 𝒦̄_J(x_1) ≥ c.
Let F^{(1)},…,F^{(n)} be an orthonormal basis (norm ‖·‖_s) of the orthogonal complement of {F : F_j(x_1) = 0 for all j ∈ J}, and D(z) = det(F^{(i)}_j(z))_{1≤i≤n, j∈J}. Then |D(x_1)|² = det 𝒦_J(x_1), and |D(y)|² ≤ det 𝒦_J(y) for all real y (Cauchy–Binet; the F^{(i)} are part of an orthonormal basis). D is a sum of products of n functions with one factor from each PW_{tΣ_j}, j ∈ J; so it is bounded on ℝ and has its spectrum in the sum Σ_{j∈J}tΣ_j, an interval of length t|Σ_J|. For y ∈ ℝ∖S_s, |y| ≤ R_1,
  |D(y)|² ≤ p_{s,y}(v)²det 𝒦̄_J(y) ≤ max{1,p_{s,y}(v)²}·e^{o(t)}det 𝒦̄_J(x_1),
and |D(y)|² ≤ det 𝒦_J(y) ≤ t^C ≤ t^{C′}det 𝒦̄_J(x_1) for |y| ≥ R_1. By (1.5) of [W] and the hypothesis p_{s,y}(v) ≤ t^Ce^{C√s_0t}p_{0,y}(v) ≤ C_εexp(πt(g(y)+ε+C√s_0)) for y ∈ ℝ∖S_s. The Phragmén–Lindelöf principle (F3) gives
  log p_{s,x_1}(v)²+log det 𝒦̄_J(x_1) = log|D(x_1)|² ≤ 2πt[|Σ_J|u_{S_s}(x_1)+E_{x_1}g_s(X_τ)+ε+C√s_0]+log det 𝒦̄_J(x_1)+o(t)
(exit from S_s; g_s(y) = max of g on [y−s,y+s]∖S). Every F ∈ 𝓕_ℓ(t) has |F_v(x_1)| ≤ p_{s,x_1}(v). Let s_0 → 0 as in [W], end of Section 9. ∎

**Corollary 1 (removal with exit weights, any block).** *Let x_1 be reached, Σ = Σ_B∪Σ_R a decomposition into two unions of components, and |F_R| ⪯ g on ℝ∖S, g a step function as above. Then at x_1*
 |F_B| ⪯ |Σ_B|u_S(x_1)+E_{x_1}[max{ℓ,g}(X_τ)], |F_R| ⪯ |Σ_R|u_S(x_1)+E_{x_1}g(X_τ),
*and A^ℓ_{x_1}(S,Σ) is at most the larger one of the two numbers.*
*Proof.* |F| ⪯ ℓ on ℝ∖S ((1.2) of [W]; at the finitely many jumps of ℓ use the upper semicontinuity), so |F_B| = |F−F_R| ⪯ max{ℓ,g}. Theorem Q(a) for F_B and F_R. ∎

**Corollary 2 (noise without structure).** *Let x_1 be reached, and let |F_R| ⪯ 0 on ℝ∖(S∪Z), Z a finite union of bounded intervals with P := P_{x_1}(X_τ ∈ Z) < 1. Then |F_R| ⪯ |Σ_R|u_S(x_1)/(1−P) on ℝ∖S and at x_1.* [By (b) the smallest number Y with |F_R| ⪯ Y at x_1 is a bound on Z; so Y ≤ |Σ_R|u_S(x_1)+PY.] *If |F_R| ⪯ 0 only outside S∪Z∪{ℓ > 0}, and ℓ ≤ L, then Y ≤ |Σ_R|u_S(x_1)+PY+L·P_{x_1}(X_τ ∈ {ℓ > 0}∖Z), if |F_R| ⪯ ℓ there.* [FIX Q-B6: version 1 had max{ℓ,0}, which is ℓ; P_{x_1}(X_τ ∈ Z) is meant for Z∖S.]

**Corollary 3 (S an interval).** *Let S = [c−h,c+h], ℓ = 0. Every x_1 ∈ int S is reached. For every v and all real x, x′ with |x′−c| ≤ |x−c|, x′ ∈ int S or not: p_x(v) ≤ e^{o(t)}p_{x′}(v) (norms of S_s).* So the exponents of all F_v are even and nonincreasing in |x−c|, and Theorem Q(a) holds at every point of S. [c_1 = ½(x+x′) ≥ c is right-admissible for S.]

## 2. Pairs with long components
Let T = K∪N∪F as in [P], Section 2 (K = [−½,½] a component, N arbitrary within the distance 1/3, F = ∪K_i far components with bounds β_i), T_0 = K∪N, |x_1| ≤ 1/6, ℓ_{x_1} the weight (2.1) of [P]. Let T′ be any finite union (|T′| not normalized; β_i = bounds of A_y(T,T′) on K_i) and T′ = B′∪R′ any decomposition into unions of components. By [P], 3.4, x_1 is reached for (T_0,ℓ_{x_1}). [FIX Q-B2; version 1 had the hypothesis only "for the functions F ∈ PW_{tT′} with |F| ⪯ 0 off T":] Let ℓ = ℓ_{x_1} be formed with β_i+ε in the place of β_i. If |F_{R′}| ⪯ g on ℝ∖T_0 for all F ∈ 𝓕_ℓ(t;T_0,T′), then (2.1) holds up to an error O(ε). (Every F ∈ PW_{tT′} with ∫_{ℝ∖T}|F|² ≤ 1 lies in C·𝓕_ℓ(t;T_0,T′).) The hypothesis is satisfied by every bound g that is derived from |F| ⪯ ℓ off T_0 alone.
 (2.1) A_{x_1}(T,T′) ≤ max{|B′|u_{T_0}(x_1)+E_{x_1}[max{ℓ_{x_1},g}(X_τ)], |R′|u_{T_0}(x_1)+E_{x_1}g(X_τ)}.
[Theorem Q is used for the class 𝓕_ℓ(t;T_0,T′), ℓ = ℓ_{x_1} with β_i+ε in the place of β_i; so the bound g has to hold for this class. This is the case for all bounds that are proved from |F| ⪯ ℓ off T_0.]
*Example.* Let R′ = F′ be the far part of T′. In the "removal" of one_set_D it costs its full level Y′ = sup|F_{F′}|, and one could multiply by the exit probability into the ghost zone only if the rest B′ was an interval. By (2.1) the rest may be K′∪N′ with an arbitrary near part, and F′ costs at most Y′·P_{x_1}(ghost zone of F′).
*Consequence for pairs* (a guide, to leading order in the masses of N, F, N′, F′; [FIX Q-B6: here the ghost zone of F′ is the set {g > 0}, and a level is the smallest Y with |F_{F′}| ⪯ Y at x_1] |K| = |K′| = 1, f = |F|, f′ = |F′|, c, c′ = the exit probabilities into the supports of the weights of [P], z, z′ = the exit probabilities into the ghost zones of F′ (in x) and of F (in ξ)): the pair is settled if **cY+zY′ ≤ ½(f+f′) or c′Y′+z′Y ≤ ½(f+f′)**, where Y, Y′ are the levels of F, F′. If Y = ½Cf, Y′ = ½C′f′, both fail only if (cC−1)(c′C′−1) > (1−zC′)(1−z′C), both factors on the left being positive (if zC′ < 1, z′C < 1) [FIX Q-B3: otherwise the inequalities may not be multiplied; and the guide treats x_1 only, the points of (1/6,½] need part (c) of Theorem J⁺ in addition]. For far components (c, c′ ≈ 1, z, z′ ≤ .2) it is therefore enough to have a CRUDE noise bound C, C′ ≤ 1.6, not the sharp one 1+O(1/distance).
