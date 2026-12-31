Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/POINT_REFLECTION_FINAL_A.md` (md5 f6517e61ac3970ec4e94dd1fd7cb1903). The fixes I1 to I6 of the hostile audit PR are carried out with the texts of the auditor and marked [FIX PR-I...]. Theorems P and J⁺ are not changed; one sentence of Example (1) and the range in Remark 4(4) are corrected. "[W]" is `../R_reflection/weighted_reflection.md`, "[L]" is `../R_reflection/limit_theorem.md`, constructor_A.md is in `../E_two_intervals/`. Everything here rests on Theorem Rw of [W]. Letters with two meanings (I7): N is the near part of T and in Section 1 the number of components of Σ; F is a function and in Section 2 the far part of T; K, K_i are components, 𝒦, 𝒦̄ matrices, 𝒦_R, 𝒦_L finite sets of numbers. See `../AUDIT.md`.

# N131: reflection to one evaluation point; weights that depend on this point (fourth round, constructor A)

**Status.** 30 December 2026. Complete proofs, relative to limit_theorem.md ("[L]") and weighted_reflection.md ("[W]": Theorem Rw and the proof of Lemma 8w). No computer. The numbers in Section 4 are numerical illustrations and are not used.

## 0. Setting
S, Σ are finite unions of bounded intervals, PW_{tΣ} = {F ∈ L²(ℝ) : F^ = 0 off tΣ}, u_S and E_xφ(X_τ) (exit from S) as in constructor_A.md, Section 0. ℓ ≥ 0 is a step function on ℝ∖S with finitely many steps, upper semicontinuous, 0 outside a bounded set. For x ∈ S we write **A^ℓ_x(S,Σ) ≤ B** if for every ε > 0 there is C with |F(x)|² ≤ Ce^{2πt(B+ε)} for all t ≥ 1 and all F ∈ PW_{tΣ} with ∫_{ℝ∖S}|F|²e^{−2πtℓ}dx ≤ 1. (ℓ = 0: the pointwise exponent A_x(S,Σ).)
Put φ = +∞ on S, φ = ℓ on ℝ∖S. A number c (a *mirror*) is **right-admissible** if φ(2c−z) ≥ φ(z) for all z > c, and **left-admissible** if φ(2c−z) ≥ φ(z) for all z < c. An *admissible step* is y → 2c−y with y ≥ c and c right-admissible, or with y ≤ c and c left-admissible.

## 1. The theorem
**Theorem P.** *Let x_1 be an interior point of S. Suppose that for every R_1 there are a number m and a compact set of mirrors such that every y ∈ ℝ∖S with |y| ≤ R_1 is carried to x_1 by at most m admissible steps with mirrors from this set. Then*
 (1.1) A^ℓ_{x_1}(S,Σ) ≤ |Σ|u_S(x_1)+E_{x_1}ℓ(X_τ).
*If a point x ∈ S is carried to x_1 by finitely many admissible steps, then A^ℓ_x(S,Σ) is bounded by the same number.*
So only ONE point x_1 has to be reached; x_1 need not be a maximum point of anything, and the weight ℓ may be chosen anew (larger) for every x_1.

*Proof.* We use the notation of [W], Section 0: S_s = S+[−s,s], ℓ_s, ‖F‖_s, p_{s,w}(v), v ∈ ℂ^N. Take any sequence t → ∞. "c right-admissible" is the hypothesis (i), (ii) of Theorem Rw of [W] (put x = 2c−z). So there are a subsequence and s = s(t) ∈ [s_0,2s_0] with p_{s,y}(v) ≤ e^{o(t)}p_{s,2c−y}(v) for every admissible step y → 2c−y and all v ∈ ℂ^N, uniformly for mirrors and points in compact sets [FIX PR-I1; version 1 had only "(for left-admissible mirrors apply Theorem Rw to −S and to F(−x))":] (For left-admissible mirrors apply the proof of Theorem Rw to −S and F(−x), with the same subsequence and the same s(t): in [W] these are chosen in Section 3, before any mirror is fixed, and all that is used of them in Section 7 is ψ ≡ 0 (Proposition 9w), that is, V ↦ V̄ has a norm e^{o(t)} for |·|_{s,w}, locally uniformly in w. The substitution F(x) → F(−x) turns |V|_{s,w} into the corresponding norm at −w for (−S, ℓ(−·)), so this property holds for −S with the same s(t).) [Integrator: compared with [L], Section 3, which the auditor did not have. There s(t) is chosen by (3.1) from the functions 𝒟_R(s) = ∫_{|w|<R}log det 𝒦_s(w)dA(w), R ∈ ℕ. They do not change under x → −x, since the matrix for the reflected data at −w is 𝒦_s(w). So the choice is the same for both.]. As ℝ∖S_s ⊂ ℝ∖S, the hypothesis gives
 (1.2) p_{s,y}(v) ≤ e^{o(t)}p_{s,x_1}(v) for all v ∈ ℂ^N and all y ∈ ℝ∖S_s with |y| ≤ R_1.
Let 𝒦(x) be the matrix of the form p_{s,x}(v)² and 𝒦̄(x) its quotient form on ℂ^N/ℂe, e = (1,…,1). (1.2) implies det 𝒦̄(y) ≤ e^{o(t)}det 𝒦̄(x_1) for these y (a larger form has a larger quotient form). Now we repeat the first part of the proof of Lemma 8w of [W], where nothing else is used: let F^{(1)},…,F^{(N)} be an orthonormal basis of the orthogonal complement of {F : 𝐅(x_1) = 0} for ‖·‖_s and D(z) = det(F^{(i)}_j(z)). Then |D(x_1)|² = det 𝒦(x_1) = p_{s,x_1}(e)²det 𝒦̄(x_1); for y ∈ ℝ∖S_s, |y| ≤ R_1,
  |D(y)|² ≤ det 𝒦(y) = p_{s,y}(e)²det 𝒦̄(y) ≤ e^{2πtℓ_s(y)+o(t)}det 𝒦̄(x_1),
and |D(y)|² ≤ t^C ≤ t^{C′}det 𝒦̄(x_1) for |y| ≥ R_1 (R_1 as in [W]). The spectrum of D lies in tΣ_1+…+tΣ_N, an interval of length t|Σ|. The Phragmén–Lindelöf principle (F3) gives log|D(x_1)|² ≤ 2πt[|Σ|u_{S_s}(x_1)+E_{x_1}ℓ_s(X_τ)]+log det 𝒦̄(x_1)+o(t) (exit from S_s), that is
  p_{s,x_1}(e) ≤ exp(πt[|Σ|u_{S_s}(x_1)+E_{x_1}ℓ_s(X_τ)]+o(t)).
If ∫_{ℝ∖S}|F|²e^{−2πtℓ} ≤ 1, then ‖F‖_s ≤ 1 (ℓ_s ≥ ℓ), so |F(x_1)| ≤ p_{s,x_1}(e). Let s_0 → 0 as at the end of the proof of Theorem W in [W]; this is (1.1). For x ∈ S that is carried to x_1 we have p_{s,x}(e) ≤ e^{o(t)}p_{s,x_1}(e). ∎

*Remark (from points to the supremum).* By (1.5) of [W] the functions x ↦ t^{−1}log p_{s,x}(e) are equicontinuous on compact sets, uniformly in t. So if A^ℓ_x ≤ B for all x in a dense subset of S, then sup_S|F| ≤ Ce^{πt(B+ε)} for the same F.

## 2. One long component, near part, far part
We scale so that the long component is K = [−½,½] (A(λT,T′) = λA(T,T′)). Let T = K∪N∪F: N = the components whose points have distance ≤ 1/3 from K (on both sides; ANY such set, no condition on gaps or mass), F = K_1∪…∪K_n the other components. A component of F on the right is ½+[p_i,q_i], on the left −½−[p_i,q_i]; q_i > 1/3. T_0 = K∪N. Let T′ be a finite union, |T′| = 1, and β_i ≥ 0 numbers with A_y(T,T′) ≤ β_i uniformly for y ∈ K_i (they may depend on T′). Notation, for s > 0:
 b_R(s) = max{β_i : i right, p_i ≤ s ≤ q_i}, B_R(s) = max{β_i : i right, q_i ≥ s}, and b_L, B_L for the left components (max ∅ = 0).
*Far mirrors.* Let |x_1| ≤ 1/6. Let q_R be the largest q_i on the right (0 if there is none). Choose a finite set 𝒦_R ⊂ [2/3,∞) such that for every s ∈ [½−x_1,2q_R] there is k ∈ 𝒦_R with s ≤ k ≤ s+½−x_1. (This is possible, because s+½−x_1 ≥ 1−2x_1 ≥ 2/3.) Let e_R be the smallest function on (0,∞) with
  e_R(k−s) ≥ max{b_R(s),e_R(s)} for k ∈ 𝒦_R, k/2 ≤ s < k.
In the same way 𝒦_L (for u ∈ [½+x_1,2q_L], u ≤ k ≤ u+½+x_1) and e_L. *If no k ∈ 𝒦_R lies in an interval (p_i,2q_i), i right, then e_R = 0* (except at the points k/2 = q_i, k = p_i, which do not matter).
e_R is a step function and e_R ≤ B_R: the steps s → k−s do not increase s; s > 1/3 at each step; two successive steps change s by a difference of two elements of 𝒦_R; so the values along a chain become stationary after finitely many steps, and only finitely many values occur [FIX PR-I2; the stationary chains are s = k/2].

**Theorem J⁺.** *Let |x_1| ≤ 1/6, and let ℓ_{x_1} be the weight on ℝ∖T_0 with the values*
 (2.1) at ½+s: r(s) = max{b_R(s), e_R(s), B_R(s+1), B_L(s+½−x_1)}; at −½−u: λ(u) = max{b_L(u), e_L(u), B_L(u+1), B_R(u+½+x_1)}.
(a) *A_{x_1}(T,T′) ≤ u_{T_0}(x_1)+E_{x_1}ℓ_{x_1}(X_τ), exit from T_0.*
(b) *The same bound holds for A_x(T,T′), x ∈ N.*
(c) *For x ∈ (1/6,½]: A_x(T,T′) ≤ u_{T_0}(1/6)+E_{1/6}ℓ^+(X_τ), where ℓ^+ has the values (e_R, e_L for x_1 = 1/6)*
 (2.2) r^+(s) = max{b_R(s), e_R(s), B_R(s+2/3), B_L(s+1/3)}, λ^+(u) = max{b_L(u), e_L(u), B_L(u+2/3), B_R(u+1/3)}.
*For x ∈ [−½,−1/6) the mirror image of this statement holds (evaluation at −1/6).*

**Corollary.** *Let 𝔅 be the maximum of the numbers in (a), |x_1| ≤ 1/6, and of the two numbers in (c). If 𝔅 ≤ ½|T| and β_i ≤ ½|T| for all i, then A(T,T′) ≤ ½|T||T′|.*

*Examples.* (1) One far component on the right with q ≤ ½−|x_1| [FIX PR-I4; version 1 had "q ≤ ½+x_1", which is not enough for x_1 > 0: for x_1 = 1/6, [p,q] = [.5,.6] and s = 1/3 the only possible k is 2/3, and e_R ≥ β on [2/3−.6, 2/3−.5]]: B_R(u+½+x_1) = 0 for u > 0, B_R(s+1) = 0; with k ≥ 2q (possible for q ≤ ½−x_1, since then 2q ≤ s+½−x_1 for all s ≥ ½−x_1) e_R = 0. So ℓ_{x_1} = β on the component and 0 elsewhere: NO additional weight. (2) In general a component on the right with bound β costs at x_1 = 0: its own harmonic measure, the distances u < q−½ on the left, s < q−1 on the right, and e_R.

## 3. Proof of Theorem J⁺
T_0 takes the place of S in Theorem P, Σ = T′. If F ∈ PW_{tT′}, ∫_{ℝ∖T}|F|² ≤ 1, then |F| ≤ Ce^{πt(β_i+ε)} on K_i; if ℓ is the weight ℓ_{x_1} (or ℓ^+) for the numbers β_i+2ε in the place of β_i, then ℓ ≥ β_i+2ε on K_i and ∫_{ℝ∖T_0}|F|²e^{−2πtℓ} ≤ 1+C. So A_x(T,T′) ≤ A^ℓ_x(T_0,T′); at the end ε → 0. To simplify the notation we write β_i again. We have to find the steps. Let r, λ be as in (2.1); all functions B_R, B_L are nonincreasing.

**3.1. Two inequalities.**
 (3.1) λ(u) ≥ r(u+v) for u > 0, v ≥ ½+x_1; (3.2) r(s) ≥ λ(s+v) for s > 0, v ≥ ½−x_1.
*Proof of (3.1).* b_R(u+v) and e_R(u+v) are ≤ B_R(u+v) ≤ B_R(u+½+x_1); B_R(u+v+1) ≤ B_R(u+½+x_1); B_L(u+v+½−x_1) ≤ B_L(u+1), as v+½−x_1 ≥ 1. (3.2) is the same with left and right exchanged and −x_1 for x_1. ∎

**3.2. Near mirrors, from the right.** *Let 0 ≤ s_0 ≤ ½−x_1 and 2c = ½+s_0+x_1. Then c is right-admissible; it carries ½+s_0 to x_1.* We have 2c ∈ [½+x_1,1], c ≤ ½. Let z > c.
– z ∈ K: 2c−z ∈ [2c−½,c) ⊂ K, since 2c−½ = s_0+x_1 ≥ −½.
– z = ½+s ∈ N, s ≤ 1/3: 2c−z = s_0+x_1−s ≥ −1/6−1/3 = −½ and < c ≤ ½: in K.
– z = ½+s ∉ T_0: 2c−z = 2c−½−s < c ≤ ½. If it is ≥ −½, it lies in K. Otherwise it is −½−u with u = s−2c > 0, and φ(2c−z) ≥ λ(u) ≥ r(u+2c) = φ(z) by (3.1).
In all cases φ(2c−z) ≥ φ(z). ∎
In the same way (exchange left and right): for 0 ≤ u_0 ≤ ½+x_1 the mirror 2c = x_1−½−u_0 is left-admissible and carries −½−u_0 to x_1; here one uses (3.2) with v = ½+u_0−x_1 ≥ ½−x_1, and for the points of N on the left 2c+½+s = x_1−u_0+s ≤ 1/6+1/3 = ½.

**3.3. Far mirrors.** *Let k ∈ 𝒦_R, or k ≥ max{2/3,2q_R}. Then c = ½+k/2 is right-admissible.* Let z = ½+s > c, that is s > k/2 ≥ 1/3; so z ∉ T_0.
– k/2 < s < k: 2c−z = ½+(k−s), and k−s < s. If this point lies in N, nothing is to be shown. Otherwise r(k−s) ≥ r(s): for b_R(s) and e_R(s) by the definition of e_R (if k ≥ 2q_R, both vanish for s > q_R), for B_R(s+1) and B_L(s+½−x_1) by monotonicity.
– k ≤ s ≤ k+1: 2c−z ∈ K.
– s > k+1: 2c−z = −½−u, u = s−(k+1) > 0, and λ(u) ≥ r(u+1+k) by (3.1). ∎
On the left in the same way.

**3.4. Steps.** *(a)* Let y = ½+s ∈ ℝ∖T_0, s > 0. If s ≤ ½−x_1, 3.2 carries y to x_1. If ½−x_1 < s ≤ 2q_R, there is k ∈ 𝒦_R with s ≤ k ≤ s+½−x_1; the mirror ½+k/2 (it is ≤ y, because k ≤ s+½−x_1 < 2s) carries y to ½+s_0, s_0 = k−s ∈ [0,½−x_1], and 3.2 carries this point (it may lie in T_0 or not) to x_1. If s > max{½−x_1,2q_R}, take k = max{s,2/3}; as before 0 ≤ k−s ≤ ½−x_1 (for s < 2/3: 2/3−s < 2/3−½+x_1 ≤ ½−x_1, because 2x_1 ≤ 1/3). The points on the left are treated in the same way. For |y| ≤ R_1 the mirrors lie in a compact set, and there are at most two steps. Theorem P gives (a).
*(b)* A point ½+s ∈ N, s ≤ 1/3 ≤ ½−x_1, is carried to x_1 by 3.2.
*(c)* Let x_1 = 1/6. The functions (2.2) satisfy
 (3.3) λ^+(u) ≥ r^+(u+v), r^+(u) ≥ λ^+(u+v) for all u > 0, v ≥ 1/3:
b_R(u+v), e_R(u+v), B_R(u+v+2/3) are ≤ B_R(u+1/3), and B_L(u+v+1/3) ≤ B_L(u+2/3); b_L(u+v), e_L(u+v), B_L(u+v+2/3) are ≤ B_L(u+1/3), and B_R(u+v+1/3) ≤ B_R(u+2/3). As ½+x_1 = 2/3 and ½−x_1 = 1/3, the statements 3.2 and 3.3 hold for ℓ^+ with the same proof ((3.3) in the place of (3.1), (3.2)); so all y ∈ ℝ∖T_0 are carried to 1/6. Moreover, for x ∈ (1/6,½] the mirror c = ½(x+1/6) is right-admissible: 2c ≥ 1/3; z ∈ K has its image in [2c−½,c) ⊂ K; a point ½+s ∈ N has the image 2c−½−s ≥ 1/3−½−1/3 = −½; for the other points (3.3) with v = 2c ≥ 1/3 is used. It carries x to 1/6. ∎

*Proof of the Corollary.* [FIX PR-I3:] By Theorem J⁺ A_x(T,T′) ≤ 𝔅 for every x ∈ T_0. The Remark in Section 1, applied to S = T, ℓ = 0, Σ = T′ (a finite set of points x with spacing δ, then δ → 0), gives |F| ≤ Ce^{πt(𝔅+ε)} on T_0 for all F with ∫_{ℝ∖T}|F|² ≤ 1, and |F| ≤ Ce^{πt(β_i+ε)} on K_i. ∎

## 4. Remarks
(1) *Exit from K instead of T_0.* E^{T_0}_xℓ(X_τ) = E^K_x[ℓ̂(X_τ)] (exit from K) with ℓ̂ = ℓ off N and ℓ̂(z) = E^{T_0}_zℓ(X) ≤ max ℓ on N. For an exit from K = [−½,½] the probability to land on the right at a distance ≤ s is (2/π)arctan[(s(½+x)/((1+s)(½−x)))^{1/2}].
(2) *Comparison.* In the tests (W), (J), (J5) one weight serves all x_1 ∈ [−1/6,1/6], and a component on the right forces weights on the left up to q−1/3 and on the right up to q−2/3. Here these numbers are q−½−x_1 and q−1. [numerical, code/jq.py] Factor (exit weights at x_1 = 0)/β of a small component at distance q: .00, .33, .73, .81, .88, .93 for q = .5, 1, 1.5, 2, 3, 5 [FIX PR-I6: version 1 had .89, .94 at the end; the values are (2/π)[arctan((q−½)/(q+½))^{1/2}+arctan((q−1)/q)^{1/2}]] (before: .23, .65, .78, .84, .89, .94).
(3) *Partner-dependent bounds.* β_i may depend on T′, for instance β_i = |hull T′|·max_{K_i}u_T (the bound for one interval), or the universal bounds of one_set_D for partners of small defect.
(4) If N reaches only up to distances ϱ_R, ϱ_L ≤ 1/3, the same proof works for |x_1| ≤ ½−max(ϱ_R,ϱ_L), |x_1| < ½ [FIX PR-I5], with 𝒦_R ⊂ [2ϱ_R,∞), 𝒦_L ⊂ [2ϱ_L,∞).
