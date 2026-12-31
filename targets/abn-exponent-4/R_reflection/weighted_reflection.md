Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/weighted_reflection.md` (md5 0d27366179c889d2b504cb741b2d4ad6). The corrections of the hostile audit O2 are carried out and marked [FIX O2-...]. "[L]" is `limit_theorem.md`, "one_set.md" is `../O_one_set/one_set.md`. (F3), (F4), E_x and X_τ are explained in `../E_two_intervals/constructor_A.md`, Section 0; the determinant D in [L], end of 7c [FIX O2-5]. See `../AUDIT.md`.

# N131: the reflection theorem with weights, better reach conditions, and the test (W) (fourth round, constructor A)

**Status.** Complete proofs, relative to the text limit_theorem.md (md5 2024e8a9…, "[L]" below), whose proof is followed line by line. All places where the weight changes something are written out; what is not mentioned is unchanged. No computer.

**Setting.** S, Σ are finite unions of intervals, F = ΣF_j ∈ PW_{tΣ}, 𝐅 = (F_1,…,F_N), e = (1,…,1), as in [L], Section 1. Let ℓ ≥ 0 be a step function on ℝ∖S (finitely many steps, upper semicontinuous, 0 outside a bounded set). [FIX O2-2: ℓ is constant on finitely many intervals of positive length, and at a jump it takes the larger value.] For 0 ≤ s ≤ 3s_0 let
  S_s = S+[−s,s], ℓ_s(x) = max{ℓ(x′) : |x′−x| ≤ s} (x ∉ S_s), ‖F‖_s² = ∫_{ℝ∖S_s}|F|²e^{−2πtℓ_s}dx,
and let p_{s,w}(v) = sup{|v·𝐅(w)| : ‖F‖_s ≤ 1}, |V|_{s,w} = min{‖F‖_s : 𝐅(w) = V}. s_0 is so small that the intervals of constancy of ℓ_s in ℝ∖S_s keep their number and have lengths ≥ c for all s ≤ 3s_0. For ℓ = 0 this is [L].

**Theorem Rw.** Let c ∈ ℝ, S^r = 2c−S, and suppose that
 (i) S^r∩(−∞,c) ⊂ S; (ii) ℓ(2c−x) ≤ ℓ(x) for all x < c, x ∉ S (then 2c−x ∉ S by (i)).
Then for every sequence t → ∞ there are a subsequence and numbers s = s(t) ∈ [s_0,2s_0] (independent of c) with p_{s,2c−x}(v) ≤ e^{o(t)}p_{s,x}(v) for x ≤ c, v ∈ ℂ^N, uniformly for x and c in compact sets (c admissible).

**Theorem W.** Let [a,b] be a component of S, l = b−a; let S reach at most e_R beyond b and at most e_L below a; let g_R be the distance from b to the next component to the right, if there is one, and g_L in the same way on the left. Suppose
 (W1) e_R+½e_L ≤ ½l, e_L+½e_R ≤ ½l; (W2) 3e_R ≤ l+2g_R if e_R > 0, 3e_L ≤ l+2g_L if e_L > 0.
Let L : [0,∞) → [0,∞) be a nonincreasing step function with bounded support, ℓ(x) = L(dist(x,[a,b])). Then for all F ∈ PW_{tΣ} with ∫_{ℝ∖S}|F|²e^{−2πtℓ} ≤ 1
 sup_S|F| ≤ exp(πt(max_{x∈[a,b]}[|Σ|u_S(x)+E_xℓ(X_τ)]+o(1))), t → ∞, exit from S.

**Corollary W1 (reach conditions).** If S has a component [a,b] with (W1), (W2), then A(S,Σ) ≤ |Σ|m(S) ≤ |S||Σ|/2 for every finite union Σ. (ℓ = 0. If all of S reaches at most l/3 beyond [a,b], this is the Corollary of [L]; on one side alone it is enough that e_R ≤ min{½l, (l+2g_R)/3}, e_L = 0.)

**Corollary W2 (the test (W) of one_set.md).** Let T = T_0∪K, |T| = 1, where T_0 consists of consecutive components of T, one of them [a,b], and satisfies (W1), (W2). Let β_i be universal bounds for the components K_i of K (one_set.md 25.1), D_i = max_{K_i}dist(·,[a,b]), e_* = max(e_R,e_L) (reaches of T_0), and
  L(s) = max{β_i : D_i ≥ s} for s > e_*, L(s) = max_iβ_i for s ≤ e_*.
If β_i ≤ ½ for all i and
 (W) max_{x∈[a,b]}[u_{T_0}(x)+E_xL(dist(X_τ,[a,b]))] ≤ ½, exit from [a,b],
then T is good: A(T,T′) ≤ ½ for every finite union T′ with |T′| = 1.
*Proof from Theorem W.* Let F ∈ PW_{tT′}, ∫_{ℝ∖T}|F|² ≤ 1. By the definition of β_i |F| ≤ Ce^{πt(β_i+ε)} on K_i. So ∫_{ℝ∖T_0}|F|²e^{−2πt(ℓ+ε1_J)} ≤ C with ℓ = L(dist(·,[a,b])), J a bounded interval around [a,b] that contains K: if x ∈ K_i, then dist(x,[a,b]) ≤ D_i, so ℓ(x) ≥ β_i. Theorem W for S = T_0, Σ = T′ (with L+ε on a bounded interval; then ε → 0) gives A_x(T,T′) ≤ max_{[a,b]}[u_{T_0}+E^{T_0}ℓ] on T_0. For x ∈ [a,b] put w(x) = E_xℓ(X), exit from T_0; then w(x) is the expectation of w at the exit from [a,b], and w ≤ max L = L(dist(·,[a,b])) on T_0∖[a,b], w = ℓ off T_0. So w(x) ≤ E_xL(dist(X_τ,[a,b])), exit from [a,b]. ∎

## 1. The simple bounds with a weight
Let A_s be the finite set of the end points of S_s and of the jumps of ℓ_s in ℝ∖S_s.
(1.1) p_{s,w} ≤ p_{s′,w} for s ≤ s′, p_{s,w+σ} ≤ p_{s+|σ|,w} for real σ. [If x ∉ S_{s+|σ|}, then x+σ ∉ S_s and ℓ_s(x+σ) ≤ ℓ_{s+|σ|}(x). So ‖F(·+σ)‖_{s+|σ|} ≤ ‖F‖_s.]
(1.2) ‖F‖_2, ‖F‖_∞ ≤ e^{Ct}‖F‖_s, and |F(x)| ≤ Cte^{πtℓ_s(x)}‖F‖_s on ℝ∖S_s. [The weight is ≥ e^{−Ct}; the second claim is the polynomial argument of [L] on each interval of constancy of ℓ_s.]
(1.3), (1.4): unchanged; R_1 is chosen such that also ℓ_{3s_0} = 0 for |x| ≥ R_1−R−1, where R is the number in (1.4). [CORRECTION of the constructor, 30 December 2026, 17:45 PT, after the audit; entered on 31 December: the audited text has R_1−1 here. That is not enough, because the kernel in the proof of (1.4) sees a window of half-length R/2, and the weight must be 1 on it. R is chosen before R_1, and R_1 may be any larger number, so nothing else changes.] In particular p_{s,y}(e_j) ≤ t^C for real |y| ≥ R_1, and |e_j|_{s,w} ≤ C(1+|w|)^{1/2}e^{−tg_j(w)}, because the weight is ≤ 1.
(1.5) p_{s′,w} ≲ e^{C√(s′−s)t}p_{s,w} for s ≤ s′, p_{s,w+ς} ≲ e^{C√|ς|t}p_{s,w} for complex |ς| ≤ s_0.
*Proof.* Let ‖F‖_{s′} ≤ 1, δ = s′−s, x ∈ ℝ∖S_s. If x ∉ S_{s′} and ℓ_{s′}(x) = ℓ_s(x), then |F(x)| ≤ Cte^{πtℓ_s(x)}. The other x lie in finitely many intervals of length ≤ δ, each adjacent to a point of A_s; next to such an interval, on the side away from this point, there is an interval J of length c on which ℓ_{s′} = ℓ_s = ℓ_s(x), so |F| ≤ Cte^{πtℓ_s(x)} on J. In a disc of radius c around x, cut along J, the harmonic measure of the circle is ≤ C√δ at x, and |F(z)| ≤ e^{Ct} there; so |F(x)| ≤ Cte^{πtℓ_s(x)+C√δt}. This gives ‖F‖_s ≤ t^Ce^{C√δt}. For ς = iτ and x ∈ ℝ∖S_s, |x| ≤ R′, take an interval J ∋ x of length c in ℝ∖S_s on which ℓ_s is constant; the harmonic measure of the circle at x+iτ is ≤ C√|τ|, so |F(x+iτ)| ≤ Cte^{πtℓ_s(x)+C√|τ|t}. For |x| > R′ the kernel argument of [L] is unchanged. Real shifts: (1.1). ∎

## 2. Gluing
Lemma 1 of [L] is unchanged; in (b) one uses that F/(z−w_0) has at most the norm 1/d, d = dist(w_0,ℝ∖S_s), if F(w_0) = 0-vector; this is true for every weight on ℝ∖S_s.
**Lemma 2w.** [FIX O2-1: also here 𝐆 is, in the second case, the vector of an element G of PW_{tΣ} with ‖G‖_2 ≤ e^{Kt}.] *As Lemma 2 of [L], with the hypothesis |𝐆·e(x)| ≤ e^{πtℓ_s(x)} for x ∈ Ω∩(ℝ∖S_s) instead of |𝐆·e| ≤ 1.*
*Proof.* Only the step "Constraint" changes. Let x ∈ ℝ∖S_s, ϱ = ηt^{−2}. By (1.5) and (1.2) p_{s,w}(e) ≤ t^Cp_{s,x}(e) ≤ t^Ce^{πtℓ_s(x)} for w ∈ D(x,ϱ), because √ϱ·t ≤ 1. If D(x,ϱ) does not meet supp∇χ, then |𝐮·e(x)|² ≤ (πϱ²)^{−1}∫_{D(x,ϱ)}|𝐮|²_{s,w}p_{s,w}(e)² ≤ t^C(1+|x|)^6e^{2πtℓ_s(x)}, and |χ𝐆·e(x)| ≤ e^{πtℓ_s(x)}. Otherwise D(x,ϱ) ⊂ Z, |χ𝐆·e| ≤ p_{s,w}(e) ≤ t^Ce^{πtℓ_s(x)} there, and the same estimate holds for the entire function 𝐕·e. So |𝐕·e(x)| ≤ t^C(1+|x|)³e^{πtℓ_s(x)} on ℝ∖S_s. In the step "Decay" one gets |V′·e(x)| ≤ t^C(1+|x|)^{−1}e^{πtℓ_s(x)}, since |h·e| ≤ t^C(1+|x|)^{−2} and ℓ_s ≥ 0. Hence ‖V′·e‖_s+‖h·e‖_s ≤ t^C. ∎
**Lemma 3w.** *As Lemma 3 of [L]; the third case of the hypothesis is now |𝐆·e(x)| ≤ e^{tb(x)+πtℓ_s(x)} on D∩(ℝ∖S_s).*

## 3. The good enlargement
s ↦ ‖F‖_s² is differentiable with derivative −Σ_{p∈A_s}ω_p|F(p)|², where ω_p > 0 is the difference of the weights on the two sides of p (the weight is 0 inside S_s). So ∂_slog det 𝒦_s(w) = Σ_p|𝐤_p(w)|_w², 𝐤_p the vector of the function that represents F ↦ ω_p^{1/2}F(p), and Section 3 of [L] holds with this change. Let Y be the finite set of the end points of S_{s_∞} and of the jumps of ℓ_{s_∞}; U = ℂ∖(ℝ∖int S_{s_∞}) as before. *Lemma 4:* in (a) the sets S_s, S_{s+σ} and the functions ℓ_s, ℓ_{s+σ} coincide in D(w_0,2r), so ‖F‖_{s+σ} ≤ 1 implies |F| ≤ Cte^{πtℓ_s} on D∩(ℝ∖S_s), and Lemma 3w (third case) applies. (b), (c) are unchanged.

## 4, 5. The local form off the slits, complex conjugation
These sections of [L] concern only points of U; they use Lemma 1, Lemma 3 (first case), Lemma 4 and (1.3), (1.5). Nothing changes: Proposition 7 and Proposition 8 (ψ is subharmonic in U) hold.

## 6. Crossing ℝ∖S
**Proposition 9w.** *ψ is subharmonic in ℂ∖Y. Hence ψ ≡ 0.*
Let x_* ∈ ℝ∖(S_{s_∞}∪Y), and let D = D(x_*,ϱ) be so small that D̄∩ℝ does not meet S_{s_∞}∪Y. Then ℓ_{s(t)} is equal to a constant a on D̄∩ℝ for large t. By (1.2), (1.5) the functions χ_t(x) = t^{−1}log p_x(e) are equicontinuous on D̄∩ℝ, χ_t ≤ πa+o(1), and we may assume that χ_t → χ uniformly, χ ≤ πa. Let 𝒞 = {x ∈ D∩ℝ : χ(x) = πa} (contact set) and 𝒩 = (D∩ℝ)∖𝒞. As in 6a of [L] it is enough to prove (6.1) for almost every x_0 ∈ D∩ℝ. 6b, 6c, 6d are unchanged (6c uses only Lemma 3, first case, and Lemma 4(a)). In 6e we fix x_0 (one of almost all points) and use the spaces 𝕍 = ⊕_b𝕍_b, the numbers γ^±, and the map Ĵ ≠ 0; (β) does not involve the set ℝ∖S and is unchanged.
*Case x_0 ∈ 𝒞.* Let e_n = e^{−πt_na}e. We may choose t_n (for given r_n) so large that |log p_{x_0}(e_n)| ≤ T_n/n, because x_0 ∈ 𝒞. So the class ê of (e_n) is defined and ≠ 0. For real |ζ| ≤ 1 we have p_{x_0+r_nζ}(e_n) ≤ Ct_n, so ⟦e_n⟧_ζ ≤ 0: this gives (γ), ê = 0 on 𝕍_b for b ≠ 0. (α) If V̂ ∈ 𝕍_b, V̂ ≠ 0, ê(V̂) = 0: let E_n be a vector with e·E_n = 1 and |E_n|_{x_0} = 1/p_{x_0}(e), and replace V_n by V_n−(e·V_n)E_n; the change has the norm |e_n·V_n|/p_{x_0}(e_n) and does not change the class. Now e·V_n = 0, and Lemma 3 (second case) gives γ^+(V̂)+γ^−(V̂) ≥ 0. (δ) e_n·J_nV = e^{−tψ_t(x_0)}conj(e_n·V), so ê∘Ĵ = 0, if ψ(x_0) > 0. The conclusion of [L] is unchanged.
*Case x_0 ∈ 𝒩.* Then p_x(e) ≤ e^{t(πa−4ε)} for |x−x_0| ≤ r_0 and large t, with some ε, r_0 > 0. *Now (α) holds for every V̂ ∈ 𝕍_b, V̂ ≠ 0, without the condition ê(V̂) = 0:* let |V_n|_{x_0} = 1 (up to e^{o(T_n)}). The constant section V_n satisfies |V_n·e| ≤ |V_n|_{x_0}p_{x_0}(e) ≤ e^{t_n(πa−3ε)}, while the exponents of |V_n|_w on D(x_0,ϱr_n) are O(r_nt_n) by 6c. So the hypothesis of the third case of Lemma 3w is satisfied for large n, and 0 = [V]_0 ≤ mean of [V]_ζ over |ζ| = ϱ, that is γ^+(V̂)+γ^−(V̂) ≥ 0. Choose b, b′ with Ĵ_{b′} : 𝕍_b → 𝕍_{b′} different from 0, a basis X_1,…,X_m of 𝕍_b adapted to the two filtrations γ^±, and X = X_i with W = Ĵ_{b′}X ≠ 0. (β) gives γ^+(X)+γ^−(X) ≤ 0, and (α) for W gives γ^+(W)+γ^−(W) ≥ 0; (γ) and (δ) are not needed. The last lines of 6e give (6.1). ∎
*Remark.* So where the weight is not felt (𝒩), ℝ∖S behaves like the free region for all vectors, and where it is felt (𝒞), as in [L].

## 7. Proof of Theorem Rw
7a of [L] is unchanged. *(i) for S_s, ℓ_s:* let x < c, x ∉ S_s, y = 2c−x. By [L], 7b(i), y ∉ S_s. We claim ℓ_s(y) ≤ ℓ_s(x). Let ℓ_s(y) = ℓ(y′), |y′−y| ≤ s. If y′ > c, let x′ = 2c−y′; then x′ < c, |x′−x| ≤ s, x′ ∉ S (since x ∉ S_s), and ℓ(y′) = ℓ(2c−x′) ≤ ℓ(x′) ≤ ℓ_s(x) by (ii). If y′ ≤ c, then (c−x)+(c−y′) = y−y′ ≤ s, so |y′−x| = |(c−x)−(c−y′)| ≤ s and ℓ(y′) ≤ ℓ_s(x).
*(ii)* Let ‖F‖_s ≤ 1, 𝐆(w) = conj 𝐅(2c−w̄) (so ‖G‖_2 = ‖F‖_2 ≤ e^{Ct} by (1.2) [FIX O2-1]), η = t^{−4}, Ω = {Re w < c+3η}. For x ∈ Ω∩(ℝ∖S_s), x < c: |𝐆·e(x)| = |F(2c−x)| ≤ Cte^{πtℓ_s(2c−x)} ≤ Cte^{πtℓ_s(x)}. For c ≤ x < c+3η: |F(2c−x)| ≤ p_{2c−x}(e) ≤ t^Cp_x(e) ≤ t^Ce^{πtℓ_s(x)} by (1.5), (1.2). On the strip |Re w−c| ≤ 2η |𝐆(w)|_w ≤ e^{o(t)} as in [L]. Lemma 2w (second case) gives |𝐆(w)|_w ≤ e^{o(t)} for Re w ≤ c−4η, |w| ≤ R, and (1.5) for Re w ≤ c. ∎

## 8. A criterion
**Lemma 8w.** *Let s = s(t), let x_0 = x_0(t) ∈ S be bounded, and suppose that p_x(e) ≤ e^{o(t)}p_{x_0}(e) for all x ∈ S_s and p_y(v) ≤ e^{o(t)}p_{x_0}(v) for all y ∈ ℝ∖S_s, |y| ≤ R_1, v ∈ ℂ^N. Then, uniformly for x ∈ S_s,*
  p_x(e) ≤ exp(πt[|Σ|u_{S_s}(x_0)+E_{x_0}ℓ_s(X_τ)]+o(t)), exit from S_s.
*Proof.* Let 𝒦(x) be the matrix of the form p_x(v)² and 𝒦̄(x) its quotient form on ℂ^N/ℂe; det 𝒦(x) = p_x(e)²det 𝒦̄(x) with suitable fixed bases. As in Theorem 2 of the main report of the author of [L] (constructor_A.md of abn-exponent-4, Section 1) let F^{(1)},…,F^{(N)} be an orthonormal basis of the orthogonal complement of {F : 𝐅(x_0) = 0} for ‖·‖_s and D(z) = det(F_j^{(i)}(z)). Then |D(x_0)|² = det 𝒦(x_0), and |D(y)|² ≤ det 𝒦(y) for every real y (Cauchy–Binet; the F^{(i)} are part of an orthonormal basis). For y ∈ ℝ∖S_s, |y| ≤ R_1,
  |D(y)|² ≤ p_y(e)²det 𝒦̄(y) ≤ Ct²e^{2πtℓ_s(y)}·e^{o(t)}det 𝒦̄(x_0),
by (1.2) and the assumption for all v (det of the quotient form is monotone). For |y| ≥ R_1 |D(y)|² ≤ det 𝒦(y) ≤ t^C by (1.4), and det 𝒦̄(x_0) ≥ c, because p_{x_0}(v) ≥ c max|v_j| by (1.3). D is bounded on ℝ, and its spectrum lies in tΣ_1+…+tΣ_N, an interval of length t|Σ|. So by the Phragmén–Lindelöf principle (F3) [FIX O2-3: ℓ_s is bounded and upper semicontinuous, so it is the limit of a decreasing sequence of continuous functions; (F3) for these and monotone convergence give (F3) for ℓ_s]
  log|D(x_0)|² ≤ 2πt|Σ|u_{S_s}(x_0)+2πtE_{x_0}ℓ_s(X_τ)+log det 𝒦̄(x_0)+o(t).
As |D(x_0)|² = p_{x_0}(e)²det 𝒦̄(x_0), the claim follows for x_0, and then for all x ∈ S_s. ∎

## 9. Proof of Theorem W
Let b_* = b+e_R, a_* = a−e_L, c_R = (a+b_*)/2, c_L = (a_*+b)/2. (So c_R = (a+b+e_R)/2, c_L = (a+b−e_L)/2; both lie in [a,b], since e_R, e_L ≤ ½l.)
**Admissible mirrors.** *(i), (ii) of Theorem Rw hold for*
 – all c ∈ [c_R,b+½g_R] and all c ≥ b_*, if e_R > 0; – all c ≥ c_R = ½(a+b), if e_R = 0.
Condition (ii) holds for every c ≥ ½(a+b) that satisfies (i): let x < c, x ∉ S, y = 2c−x > c. If x < a, then y−b = 2c−x−b ≥ a−x > 0, so dist(y,[a,b]) ≥ dist(x,[a,b]). If x > b, then y > x > b. So ℓ(y) ≤ ℓ(x), as L is nonincreasing. Condition (i): for c ≥ b_* S∩(c,∞) = ∅. Let c ∈ [c_R,b+½g_R] (respectively [½(a+b),b], if e_R = 0). The points of S∩(c,∞) lie in (c,b] or in [b+g_R,b_*]. Their images 2c−x are ≥ 2c_R−b_* = a, and they are < c ≤ b in the first case, ≤ 2c−b−g_R ≤ b in the second case. So the images lie in [a,b] ⊂ S. In the same way reflections to the right are admissible for c ∈ [a−½g_L,c_L], c ≤ a_* (all c ≤ ½(a+b), if e_L = 0).
**The point x_0.** For t in the subsequence let x_0 = x_0(t) be a point of [c_L,c_R] at which p_x(e), x ∈ [c_L,c_R], is maximal. We check the assumptions of Lemma 8w. By symmetry we consider points to the right.
*(A) x ∈ S_s, x > c_R.* If x ≤ 2c_R−c_L, the mirror c_R maps x to 2c_R−x ∈ [c_L,c_R]. If x > 2c_R−c_L, the mirror c = ½(x+c_L) maps x to c_L; c > c_R, and c ≤ b+½g_R, because x ≤ b_*+s and b_*+s ≤ 2b+g_R−c_L, that is e_R+s ≤ ½(l+e_L)+g_R (true for small s_0 by (W1)). [If e_R = 0, every c ≥ c_R is admissible.] So p_x(e) ≤ e^{o(t)}p_{x_0}(e).
*(B) y ∈ ℝ∖S_s, y > b, |y| ≤ R_1, v ∈ ℂ^N.* Let first e_R > 0, y ≤ b_*. The mirror c = ½(x_0+y) maps y to x_0. We have 2c = x_0+y ≥ c_L+b ≥ a+b+e_R = 2c_R, because c_L ≥ a+e_R is e_R+½e_L ≤ ½l; and 2c ≤ c_R+b_* = ½(a+b+e_R)+b+e_R ≤ 2b+g_R, because this is 3e_R ≤ l+2g_R. So c is admissible, and p_y(v) ≤ e^{o(t)}p_{x_0}(v). If y > b_*, the mirror ½(y+b_*) ≥ b_* maps y to b_*, and p_{b_*}(v) ≤ e^{o(t)}p_{x_0}(v) by what was just said. If e_R = 0, the mirror ½(x_0+y) ≥ ½(c_L+b) ≥ ½(a+b) is admissible.
*(C) x ∈ S_s∪(ℝ∖S_s) between c_R and b:* contained in (A).
So Lemma 8w applies: sup_{S_s}p_x(e) ≤ exp(πt·max_{x∈[a,b]}[|Σ|u_{S_s}(x)+E_xℓ_s(X_τ)]+o(t)). If ∫_{ℝ∖S}|F|²e^{−2πtℓ} ≤ 1, then ‖F‖_s ≤ 1. Every sequence t → ∞ has a subsequence for which this holds, with s ∈ [s_0,2s_0]; so it holds for the limsup. Now let s_0 → 0: u_{S_s} → u_S by (F4), and |E^{S_s}_xℓ_s(X_τ)−E^S_xℓ(X_τ)| ≤ C√s for all x ∈ S. [FIX O2-4: For y ∈ S_s∖S near an end point p of S E^{S_s}_yℓ_s(X) = ℓ(p±)+O(√s), ℓ(p±) the value of ℓ next to p; outside S_s ℓ_s differs from ℓ only within s of a jump of ℓ, and the jumps have a positive distance from S, so for x ∈ S this set is hit with probability ≤ Cs. Now use the strong Markov property.] ∎

*Remarks.* (1) At the end of the proof of Corollary W2 one may replace L by any larger nonincreasing function. (2) (W1), (W2) are used only through the list of mirrors; for other shapes of S more mirrors may be admissible, for instance centres of later components.
