Curated by Paata Ivanisvili

# N027 (b): 𝐁_Q for dyadic intervals by an exact recursion in the slope p (constructor A, supplement)

**Status: complete version, 29 December 2026, 9:14 PM PT.** Supplement to `constructor_A.md` (called [A]; frozen). Notation of [A], Sections 1–3. Marks: PROVED / NUMERICAL.

## 1. Statement

Let d ≥ 1 (the source is d = 1), λ = 2^{−d}, U = U^{(d)} the function (1.1) of [A], z = (a,b), x = (b−a)/2, y = −(a+b)/2, G(z) = U(z,Q)/Q. "Admissible" means da·db ≤ 0 for |ε_J| ≤ 1, and da = 0 or db = 0 for multipliers ±1; everything below holds in both cases. For p ≤ 1 let

W_p(z) = sup_{1≤s≤Q}(U(z,s)−ps).  (1)

W_p(z) is the value at z if the weight may be bought at the price p. As U(z,·) is concave with slopes in [0,1], U(z,s) = inf_{0≤p≤1}(W_p(z)+ps), and by (1.2) of [A] the family (W_p)_{0≤p≤1} determines 𝐁_Q:

𝐁_Q(x) = inf_{θ>0} inf_{0≤p≤1}[ x₅W_p(θz)+px₄+θx₃ ], z = (−x₂−x₁, x₁−x₂), x₃ > |x₁|x₅.  (2)

**Admissible families.** Let 𝔉 be the set of all families F = (F_p)_{0≤p≤1} of functions on ℝ² such that
(i) F_p is concave on admissible segments;
(ii) F_p(z) ≥ Q(1−p)−|x| if min(a,b) ≤ 0, and F_p(z) ≥ −p if a = b > 0;
(iii) if 0 ≤ p < q ≤ 1, P = λP₊+(1−λ)P₋, P₊−P₋ is admissible and F_q(P₊) ≥ 0, then

F_p(P)+pQ ≥ qQ+λF_q(P₊)+(1−λ)F_q(P₋).  (3)

**Overview.** Theorem 10: the recursion and its error Q(Q−1)/K. Section 5: which move is optimal at which point. Theorem 15: the same with finitely many arithmetic operations (multipliers ±1). Theorem 16 and Corollary 17: the constant C(Q) for every fixed Q > 1, with an explicit error O(K^{−1/2}). Theorem 18: comparison of different Q. Section 9: what is not proved.

**Theorem 10. PROVED.** Let Q > 1.
(a) (W_p)_{0≤p≤1} is the least element of 𝔉. Moreover {W_p ≥ 0} = {G ≥ p}, and W_p = QG−pQ on this set.
(b) *(Recursion.)* Let K ≥ 1, h = 1/K, p_k = 1−kh for k = 0, 1, 2, …. Let W^h_k be the least function that is concave on admissible segments, satisfies (ii) with p = p_k, and

W^h_k(P)+p_kQ ≥ S_k(P) := max_{j<k} sup{ p_jQ+λW^h_j(P₊)+(1−λ)W^h_j(P₋) : P = λP₊+(1−λ)P₋, P₊−P₋ admissible, W^h_j(P₊) ≥ 0 }.  (4)

Then for n = K+⌈Q−1⌉ and all z

0 ≤ U(z,Q)−[W^h_n(z)+p_nQ] ≤ Q(Q−1)/K,  (5)

and |U(z,s)−U_h(z,s)| ≤ Q(Q−1)/K for all z and 1 ≤ s ≤ Q, where U_h(z,s) = min_{0≤k≤n}(W^h_k(z)+p_ks).
(c) *(Recursion from above.)* If W^h_j(P₊) ≥ 0 in (4) is replaced by W^+_j(P₊) ≥ −hQ, the functions W^+_k obtained in this way satisfy 0 ≤ W^+_K(z)−U(z,Q) ≤ Q(Q−1)/K for all z.

In (4) one has S_k = max(S_{k−1}, sup{…} with j = k−1): the step from k−1 to k uses only W^h_{k−1} and S_{k−1}. It consists of one supremum over the jumps to the set {W^h_{k−1} ≥ 0} = {points whose value per unit of weight is already known to be ≥ p_{k−1}} and of one least concave majorant. So 𝐁_Q is generated in the order of decreasing p, and p plays the role of the variable m in the recursion (2.1) of [A] for the class \*.

## 2. Proof of (a)

**2.1. Facts from [A].** By Lemma 1 of [A] (splitting, boundary values, concavity, monotonicity) and 4.1, 4.2 there: U is concave on segments in (z,s) with admissible z-direction; U(z,s)/s and U(z,s) do not decrease in s; U(z,s) = s−|x| if min(a,b) ≤ 0; −|x| ≤ U(z,s) ≤ s−|x|; U(z,1) = U₁(z), U(z,s) ≤ U₁(z)+s−1; and, for P = λP₊+(1−λ)P₋ with admissible P₊−P₋, w ≤ Q, min(m₊,m₋) = 1,

U(P,w) ≥ λm₊U(P₊,w₊/m₊)+(1−λ)m₋U(P₋,w₋/m₋) if w = λw₊+(1−λ)w₋, m_± ≤ w_± ≤ Qm_±.  (6)

**2.2.** *If G(z) ≥ p, then W_p(z) = QG(z)−pQ ≥ 0; if G(z) < p, then W_p(z) < 0.* Indeed U(z,s)−ps ≤ s(G(z)−p), with equality for s = Q. (This holds for all p ≤ 1.) Further W_p(z) = U(z,Q)−pQ for p ≤ 0, since then U(z,s)−ps does not decrease in s.

**2.3. (W_p) has the properties (i)–(iii), also for negative p.** (i): U is jointly concave on (admissible line)×[1,Q], so the supremum over s is concave on the line. (ii): sup_s(s−|x|−ps) = Q(1−p)−|x|; and U(z,1) ≥ 0 for x = 0. (iii): let p < q ≤ 1, W_q(P₊) ≥ 0, so G(P₊) ≥ q and W_q(P₊) = QG(P₊)−qQ. Let 1 ≤ s ≤ Q and D = (1−λ)(Q−s)/λ. By (6) with w = Q, (w₊,m₊) = (Q+D, 1+D/Q), (w₋,m₋) = (s,1)

U(P,Q) ≥ λ(Q+D)G(P₊)+(1−λ)U(P₋,s) ≥ λ[W_q(P₊)+qQ]+λDq+(1−λ)[U(P₋,s)−qs]+(1−λ)qs = qQ+λW_q(P₊)+(1−λ)[U(P₋,s)−qs],

because λQ+λD+(1−λ)s = Q. Take the supremum over s; and W_p(P)+pQ ≥ U(P,Q). ∎

**2.4. The least family.** Let F ∈ 𝔉. For 0 < a ≤ b concavity between (0,b) and (b,b) and (ii) give

F_p(a,b)+p ≥ (1−a/b)(Q−(Q−1)p)−(b−a)/2 ≥ −|x|,  (7)

and by symmetry of the argument the same holds for 0 < b ≤ a; for min(a,b) ≤ 0 (ii) gives F_p+p ≥ Q−(Q−1)p−|x| ≥ 1−|x|. So the infimum F° of all families in 𝔉 is finite. It is in 𝔉: (i), (ii) are clear, and if F°_q(P₊) ≥ 0, then F_q(P₊) ≥ 0 for every F ∈ 𝔉, so (3) for F gives F_p(P)+pQ ≥ qQ+λF°_q(P₊)+(1−λ)F°_q(P₋); take the infimum over F. By 2.3 F° ≤ W. We have to show W ≤ F°. From now on F = F°; note F₁ ≤ W₁ = sup_s(U−s) ≤ 0.

Let Û(z,s) = inf_{0≤p≤1}(F_p(z)+ps), 1 ≤ s ≤ Q, ĝ(z) = Û(z,Q), Ĝ = ĝ/Q; so Ĝ ≤ 1, and F_p(z)+pQ ≥ ĝ(z) for all p. We show U ≤ Û. Then W_p ≤ sup_s(Û(·,s)−ps) ≤ F_p, which is (a).

*Obstacle.* Û(z,1) ≥ 1_{y≥0}−|x| by (7) and the line after it (if a,b > 0, then y < 0).

*Monotonicity: Û(z,s)/s does not decrease in s.* Û(z,·) is concave, so it is enough to show Û(z,s) ≤ (s/Q)ĝ(z), i.e. Û(z,s) ≤ ps+(s/Q)F_p(z) for all p ∈ [0,1]. [If φ is concave on [1,Q] and φ(s) ≤ (s/Q)φ(Q), and s < s′ = θs+(1−θ)Q, then φ(s′) ≥ θφ(s)+(1−θ)(Q/s)φ(s) = (s′/s)φ(s).] If F_p(z) ≤ 0, use Û(z,s) ≤ F_p(z)+ps. Let F_p(z) > 0; then p < 1, since F₁ ≤ 0. Let q\* = sup{q ∈ [0,1] : F_q(z) ≥ 0} ≥ p. We have F_p(z)+pQ ≥ q\*Q: this is clear for q\* = p, and otherwise it follows from (3) with P = P₊ = P₋ = z and q ↑ q\*, F_q(z) ≥ 0. And Û(z,s) ≤ q\*s: for q\* = 1 because F₁(z) ≤ 0, for q\* < 1 because F_q(z) < 0 for q > q\*, q ↓ q\*. So ps+(s/Q)F_p(z) = (s/Q)(F_p(z)+pQ) ≥ q\*s ≥ Û(z,s).

Consequently V̂(z,w,m) := mÛ(z,w/m) does not increase in m, and V̂(z,w,m) ≤ wĜ(z).

*One step.* Let N = 2^d, let a root (z,w,1), 1 ≤ w ≤ Q, be split into children (z_i,w_i,m_i), i ≤ N, with probability λ each, all z_i on one admissible line, min m_i = 1, m_i ≤ w_i ≤ Qm_i. We show λΣV̂(z_i,w_i,m_i) ≤ F_p(z)+pw for every p ∈ [0,1]; so λΣV̂(z_i,w_i,m_i) ≤ Û(z,w). Let I = {i : w_i > Q} and q_i = Ĝ(z_i). For every p ∈ [0,1]

V̂(z_i,w_i,m_i) ≤ F_p(z_i)+pw_i if i ∉ I, or if i ∈ I and q_i ≤ p.  (8)

For i ∉ I the left side is ≤ V̂(z_i,w_i,1) = Û(z_i,w_i). For i ∈ I it is ≤ w_iq_i, and F_p(z_i) ≥ ĝ(z_i)−pQ = (q_i−p)Q ≥ (q_i−p)w_i if q_i ≤ p.
If q_i ≤ p for all i ∈ I, then (8) and the concavity of F_p give the claim. Otherwise let j ∈ I have the largest q_j, and q = q_j > p, q ≤ 1. For i ≠ j use (8) with q in place of p; for i = j use V̂ ≤ w_jq. With z₋ = the mean of the z_i, i ≠ j, so that z = λz_j+(1−λ)z₋, concavity gives λΣV̂(z_i,w_i,m_i) ≤ qw+(1−λ)F_q(z₋). As F_q(z_j) ≥ ĝ(z_j)−qQ = 0, (3) gives F_p(z)+pQ ≥ qQ+(1−λ)F_q(z₋), so

F_p(z)+pw ≥ qQ−p(Q−w)+(1−λ)F_q(z₋) ≥ qw+(1−λ)F_q(z₋),

because (q−p)(Q−w) ≥ 0. This proves the claim.

Now go down the tree of any admissible data, starting at (z,w,m). At a leaf ω = m_J, φ and ψ are constant and V̂(z_J,m_J,m_J) = m_JÛ(z_J,1) ≥ ω(1_{ψ≥0}−|φ|). So E[ω1_{ψ≥0}]−E[|φ|ω] ≤ V̂(z,w,m), i.e. U ≤ Û. ∎

## 3. Proof of (b) and (c)

**3.1. Lower bound.** By induction on k, W^h_k exists and W^h_k ≤ W_{p_k}. Indeed, let W^h_j ≤ W_{p_j} for j < k. If W^h_j(P₊) ≥ 0, then W_{p_j}(P₊) ≥ 0, and by 2.3 (p = p_k < q = p_j ≤ 1; p_k may be negative)

W_{p_k}(P)+p_kQ ≥ p_jQ+λW_{p_j}(P₊)+(1−λ)W_{p_j}(P₋) ≥ p_jQ+λW^h_j(P₊)+(1−λ)W^h_j(P₋).

So W_{p_k} is one of the functions over which the least function W^h_k is taken (the infimum of all of them is again one of them, and it is finite by (7), which holds for all p ≤ 1). For k = n we have p_n ≤ −(Q−1)h ≤ 0, so by 2.2 W^h_n+p_nQ ≤ W_{p_n}+p_nQ = U(·,Q).

**3.2. Upper bound.** Put c = Q(Q−1)h. For p ∈ [0,1] let k(p) be the least k ≥ 0 with p_k ≤ p−(Q−1)h; then k(p) ≥ 1, p−Qh < p_{k(p)} ≤ p−(Q−1)h, k(p) does not increase in p, and k(0) = n. Let

F̂_p = W^h_{k(p)}+c−(p−p_{k(p)})Q, i.e. F̂_p+pQ = W^h_{k(p)}+p_{k(p)}Q+c.  (9)

*(F̂_p) ∈ 𝔉.* (i) is clear. (ii): for min(a,b) ≤ 0 F̂_p ≥ Q(1−p_k)−|x|+c−(p−p_k)Q = Q(1−p)−|x|+c, k = k(p). For a = b > 0 F̂_p ≥ −p_k+c−(p−p_k)Q = −p+c−(p−p_k)(Q−1) ≥ −p, because (p−p_k)(Q−1) < Qh(Q−1) = c. (iii): let p < q, F̂_q(P₊) ≥ 0, i = k(q) ≤ k = k(p). Then W^h_i(P₊) ≥ (q−p_i)Q−c ≥ (Q−1)hQ−c = 0. So

W^h_k(P)+p_kQ ≥ p_iQ+λW^h_i(P₊)+(1−λ)W^h_i(P₋),

by (4) if i < k and by concavity of W^h_k if i = k. Add c and use (9) on both sides: F̂_p(P)+pQ ≥ qQ+λF̂_q(P₊)+(1−λ)F̂_q(P₋).

By (a) W_p ≤ F̂_p for 0 ≤ p ≤ 1. For p = 0 this is U(z,Q) ≤ W^h_n(z)+p_nQ+c, the upper bound in (5).

**3.3. All s.** Let U_h be as in (b). *Lower bound for U.* Let p ∈ [0,1] and let k be such that 0 ≤ p_k ≤ p < p_k+h, or k = 0 for p = 1. As p ↦ W_p(z)+ps = sup_{s′}(U(z,s′)+p(s−s′)) has the Lipschitz constant Q−1, U_h(z,s) ≤ W_{p_k}(z)+p_ks ≤ W_p(z)+ps+(Q−1)h; so U_h ≤ U+(Q−1)h. *Upper bound.* By (9), for all p ∈ [0,1]

U(z,s) ≤ F̂_p(z)+ps = W^h_{k(p)}(z)+p_{k(p)}s+c−(p−p_{k(p)})(Q−s) ≤ W^h_{k(p)}(z)+p_{k(p)}s+c,

and k(p) takes all values k with (Q−1)h ≤ kh, k ≤ n. For the remaining k, kh < (Q−1)h, we use W^h_k ≥ U₁−p_k: by [A], 4.1, U₁ is the least function that is concave on admissible segments with U₁ ≥ 1−|x| for min(a,b) ≤ 0 and U₁ ≥ 0 on the diagonal, and W^h_k+p_k is concave and has these properties, as Q−(Q−1)p_k ≥ 1. So by 2.1 W^h_k(z)+p_ks ≥ U₁(z)+s−1−kh(s−1) ≥ U(z,s)−(Q−1)²h ≥ U(z,s)−c. Hence U ≤ U_h+c. As (Q−1)h ≤ c, (b) is proved. ∎

**3.4. Proof of (c).** *Upper bound for W^+_k.* Let c = Q(Q−1)h, r_k = p_k−Qh and X_k = W_{r_k}−Q²h+c, i.e. X_k+p_kQ = W_{r_k}+r_kQ+c. X_k is concave on admissible segments; by (ii) for W_{r_k} it is ≥ Q(1−p_k)−|x| for min(a,b) ≤ 0, and on the diagonal X_k ≥ −r_k−Q²h+c = −p_k. If X_j(P₊) ≥ −hQ, then W_{r_j}(P₊) ≥ Q²h−c−Qh = 0, and by 2.3 (levels r_k < r_j) X_k(P)+p_kQ ≥ p_jQ+λX_j(P₊)+(1−λ)X_j(P₋). By induction W^+_k ≤ X_k; in particular the least functions W^+_k exist, and W^+_K ≤ W_{−Qh}−Q²h+c = U(·,Q)+c by 2.2.
*Lower bound.* For p ∈ [0,1] let p_{k+1} < p ≤ p_k and F^+_p = W^+_k+(p_k−p)Q. This family is in 𝔉: (i) and the first part of (ii) are clear; on the diagonal F^+_p ≥ −p_k+(p_k−p)Q ≥ −p; and if p < q, F^+_q(P₊) ≥ 0, q ∈ (p_{i+1},p_i], then W^+_i(P₊) ≥ −(p_i−q)Q > −hQ, so W^+_k(P)+p_kQ ≥ p_iQ+λW^+_i(P₊)+(1−λ)W^+_i(P₋) by the rule (i < k) or by concavity (i = k), and this is (3) for F^+. By (a) W₀ ≤ F^+₀ = W^+_K. ∎

## 4. Consequences

**Corollary 11 (𝐁_Q and C(Q)). PROVED.** Let 𝐁_h(x) = inf_{θ>0}min_{0≤k≤n}[x₅W^h_k(θz)+p_kx₄+θx₃], z as in (2). Then |𝐁_Q(x)−𝐁_h(x)| ≤ x₅Q(Q−1)/K for x₃ > |x₁|x₅. (For x₃ = |x₁|x₅ see Theorem 1(c) of [A].) Let C_K be the supremum of all c such that W^h_n(c′,c′)+p_nQ > 0 for 0 ≤ c′ ≤ c. Then C_K ≤ C^{(d)}(Q), and C_K ≥ c as soon as K > Q(Q−1)/U(0,−c,Q); so C_K → C^{(d)}(Q).

*Proof.* The first claim is (1.2) of [A] with (b). For the second one: the point a = b = c is (x,y) = (0,−c), W^h_n+p_nQ ≤ U(·,Q), U(0,−c,Q) = 0 for c ≥ C^{(d)}(Q); and for c′ ≤ c < C^{(d)}(Q) W^h_n(c′,c′)+p_nQ ≥ U(0,−c′,Q)−Q(Q−1)/K ≥ U(0,−c,Q)−Q(Q−1)/K > 0. ∎

The rate of C_K → C(Q) is given in Corollary 17: C(Q)−C_K = O(K^{−1/2}) for every Q > 1.

**Corollary 12 (few nested jumps are enough). PROVED.** Let U^{[N]} be the supremum in (1.1) of [A] over the strategies with at most N nested jumps over w = Qm. Precisely: U^{[0]} is the least function on ℝ²×[1,Q] that is concave on segments with admissible z-direction, ≥ s−|x| for min(a,b) ≤ 0 and ≥ 0 for a = b > 0; U^{[N+1]} is the least function ≥ U^{[N]} that is concave on these segments and satisfies

U^{[N+1]}(P,Q) ≥ λm₊U^{[N]}(P₊,w₊/m₊)+(1−λ)U^{[N]}(P₋,w₋)  (10)

for P = λP₊+(1−λ)P₋, P₊−P₋ admissible, λw₊+(1−λ)w₋ = Q, 1 ≤ w₋ ≤ Q ≤ w₊, w₊/Q ≤ m₊ ≤ w₊. Then for N > ⌈Q−1⌉ and all z

0 ≤ U(z,Q)−U^{[N]}(z,Q) ≤ Q(Q−1)/(N−⌈Q−1⌉).

*Proof.* U has all the properties required of U^{[N]} (by (6); U(z,s) ≥ −|x| = 0 for a = b), so U^{[N]} exists and U^{[N]} ≤ U. *U^{[N]}(z,s) does not decrease in s:* all lower bounds in the definition do not decrease in s (for U^{[N−1]} by induction; (10) concerns only s = Q). So u(z,s) = min(U^{[N]}(z,s),U^{[N]}(z,Q)) = inf_{s′≥s}U^{[N]}(z,s′) has all the properties, too, and therefore u = U^{[N]}. Put W^{[N]}_p = sup_s(U^{[N]}(·,s)−ps). *We show W^h_k ≤ W^{[k]}_{p_k} for 0 ≤ k ≤ n.* The right side is concave on admissible segments and satisfies (ii) with p = p_k. To check (4), let j < k, W^h_j(P₊) ≥ 0, W^h_j ≤ W^{[j]}_{p_j}, ϵ > 0. Choose s, s₋ ∈ [1,Q] with U^{[j]}(P₊,s)−p_js ≥ W^h_j(P₊)−ϵ, U^{[j]}(P₋,s₋)−p_js₋ ≥ W^h_j(P₋)−ϵ, and put v = U^{[j]}(P₊,s)/s, w₋ = s₋, w₊ = (Q−(1−λ)s₋)/λ ≥ Q, m₊ = w₊/s. By (10)

U^{[k]}(P,Q) ≥ U^{[j+1]}(P,Q) ≥ λw₊v+(1−λ)[W^h_j(P₋)+p_js₋−ϵ] = p_jQ+λw₊(v−p_j)+(1−λ)[W^h_j(P₋)−ϵ].

Here s(v−p_j) ≥ W^h_j(P₊)−ϵ ≥ −ϵ and w₊ ≥ s, so w₊(v−p_j) = s(v−p_j)+(w₊−s)(v−p_j) ≥ W^h_j(P₊)−ϵ−(w₊−s)ϵ/s. For ϵ → 0 we get U^{[k]}(P,Q) ≥ p_jQ+λW^h_j(P₊)+(1−λ)W^h_j(P₋), and W^{[k]}_{p_k}(P)+p_kQ ≥ U^{[k]}(P,Q). This is (4); as W^h_k is the least such function, the claim follows by induction on k.
Now let K = N−⌈Q−1⌉, so n = N. As p_n ≤ 0 and U^{[n]} does not decrease in s, W^{[n]}_{p_n}+p_nQ = U^{[n]}(·,Q). So U^{[N]}(z,Q) ≥ W^h_n(z)+p_nQ ≥ U(z,Q)−Q(Q−1)/K by (5). ∎

## 5. Which move is optimal at which point

For P = λP₊+(1−λ)P₋ with admissible P₊−P₋ and q = G(P₊) ≥ 0 let

𝒥(P₊,P₋) = λU(P₊,Q)+(1−λ)[W_q(P₋)+qQ],  J(P) = sup{𝒥(P₊,P₋) : G(P₊) ≥ 0}.  (11)

**Proposition 13. PROVED.** (a) *Top points.* U(·,Q) is the least function that is concave on admissible segments, ≥ Q−|x| for min(a,b) ≤ 0, ≥ 0 on the diagonal and ≥ J. The supremum in (11) is attained. So U(P,Q) is the supremum of the averages, over finite trees of splittings along admissible lines starting at P, of Q−|x| (end points with min(a,b) ≤ 0), 0 (end points on the diagonal) and J (any end point); at an end point P′ with the value J(P′) the jump to a maximizer (P₊,P₋) of (11) is optimal.
(b) *Points below the top.* U(z,s) = W_p(z)+ps for some p ∈ [0,1], and W_p(z) is the supremum of the averages, over the same kind of trees starting at z, of Q(1−p)−|x|, −p (diagonal, s = 1) and U(·,Q)−pQ (return to the top).
(c) *Order.* The function W_p depends only on (W_q)_{q>p}. The jump (P₊,P₋) uses only W_q, q = G(P₊); if q ≤ p(P) := max{p ≤ 1 : W_p(P) = U(P,Q)−pQ}, then the inequality U(P,Q) ≥ 𝒥(P₊,P₋) is just the concavity of W_q. So a jump that is not a consequence of concavity goes from P to a strictly higher level q > p(P) ≥ G(P).

*Proof.* U is continuous on ℝ²×[1,Q] ([A], Lemma 1(c); the slopes in s are in [0,1]), so W_q(z) is continuous in (q,z), and q ↦ W_q(z)+qQ = sup_s(U(z,s)+q(Q−s)) does not decrease.
(a) W₀ = U(·,Q) has the listed properties: J ≤ W₀ by 2.3 with p = 0 (for q = 0 by concavity). Let g′ be the least function with these properties, g′ ≤ W₀. Replace W₀ by g′ in the family (W_p). The new family is in 𝔉: we only have to check (3) for p = 0. Let W_q(P₊) ≥ 0, i.e. q ≤ q₀ := G(P₊). Then qQ+λW_q(P₊)+(1−λ)W_q(P₋) = λU(P₊,Q)+(1−λ)[W_q(P₋)+qQ] ≤ λU(P₊,Q)+(1−λ)[W_{q₀}(P₋)+q₀Q] ≤ J(P) ≤ g′(P). So g′ ≥ W₀ by Theorem 10(a). The supremum in (11) is over a compact set: 0 ≤ U(P₊,Q) ≤ Q−|x₊| gives |x₊| ≤ Q, and |y₊−y| ≤ |x₊−x| on admissible lines. The last statement holds because the least concave majorant of an obstacle is the supremum of its averages over finite trees.
(b) The infimum over p in U(z,s) = inf_p(W_p(z)+ps) is attained by continuity. Let w′ be the least function that is concave on admissible segments, satisfies (ii) and w′ ≥ U(·,Q)−pQ; w′ ≤ W_p. Replace W_p by w′ in the family. (3) with p as the lower level holds, since 2.3 shows that the right side of (3) is ≤ U(P,Q) ≤ w′(P)+pQ; with p as the higher level it holds because w′ ≤ W_p. So w′ ≥ W_p.
(c) Let w″ be the least function that satisfies (i), (ii) and (3) with the given W_q, q > p. The same replacement gives w″ = W_p. If q = G(P₊), then W_q(P₊) = 0 and 𝒥(P₊,P₋) = qQ+λW_q(P₊)+(1−λ)W_q(P₋) ≤ W_q(P)+qQ, which is U(P,Q) if q ≤ p(P). Finally p(P) ≥ G(P) by 2.2. ∎

**Lemma 14 (jumps go from curved to curved pieces). PROVED.** Let (P₊,P₋) be a maximizer of (11), 𝒥(P₊,P₋) = U(P,Q), and let ℓ be the line through P₊, P₋. If U(·,Q) is affine on a segment of ℓ that contains P₊ in its interior, then it is affine on a segment of ℓ that contains P in its interior.
*Proof.* Move P₊ to P₊+v along ℓ, keep P₋, and put P(v) = P+λv, q(v) = G(P₊+v), Φ(v) = λU(P₊+v,Q)+(1−λ)[W_{q(v)}(P₋)+q(v)Q]. For small v q(v) is affine, and W_q(P₋)+qQ is convex in q; so Φ is convex. By 2.3 (which holds for q of any sign) U(P(v),Q) ≥ Φ(v), with equality at v = 0. As U(P(v),Q) is concave in v, 2U(P,Q) ≥ U(P(v),Q)+U(P(−v),Q) ≥ Φ(v)+Φ(−v) ≥ 2Φ(0) = 2U(P,Q); so there is equality for all small v. ∎

## 6. Numerical results (NUMERICAL; not used in the proofs; `code_recursion/`)

**6.1. Test of Theorem 10** (`level_recursion.c`, d = 1, multipliers ±1, both recursions on the same lattice). The difference g_upper−g_lower of the two recursions must lie between 0 and 2Q(Q−1)/K. Largest value on the lattice:

| K | 10 | 20 | 40 | 80 | 160 | proved bound |
|---|---|---|---|---|---|---|
| Q = 1.2 | 0.020 | 0.010 | 0.005 | 0.0027 | | 0.48/K |
| Q = 2 | 0.200 | 0.100 | 0.050 | 0.025 | 0.0125 | 4/K |
| Q = 4 | | 0.600 | 0.300 | 0.150 | | 24/K |

The minimum is 0 up to rounding. For Q = 2 and Q = 4 the largest value is Q(Q−1)/K, attained on the diagonal behind C(Q). *In fact the constant in (c) cannot be improved for integers Q ≤ K (PROVED):* for P = P₊ = P₋ = (b,b), b ≥ C^{(d)}(Q), and j = K−Q we have W^+_j(P) ≥ −p_j = −hQ, so the rule gives W^+_K(P) ≥ p_jQ−p_j = Q(Q−1)h, while U(P,Q) = 0. The lower recursion is much more accurate than the bound: for Q = 2 and K = 80 it is below the independent grid iteration of (2.4) of [A] by 0.0002–0.0031 at the six points of the log (diagonal, 0.675 ≤ b ≤ 3.975), and the upper recursion is above it by 0.0009–0.013.

**6.2. The pieces for fixed Q** (`grid_levels.c`, `pieces.py`; Q = 2 with mesh 0.015 and 160 levels, Q = 1.2 with mesh 0.01). On a line a = const the function b ↦ g(a,b), b ≥ a, consists of curved pieces, where the best move is a jump, and affine pieces between them. For Q = 2, a = 1.5:

| piece | b | best jump |
|---|---|---|
| S | 1.57–1.65 | b fixed, a₊ = 1.22–1.25, a₋ > b |
| J₁ | 1.84–2.37 | a fixed, b₊ = 0.70–1.26 < a |
| two small pieces | 2.43–2.48, 2.55–2.60 | a fixed, b₊ ≈ 1.41 and b₊ = 1.60–1.64 (in S) |
| J₂ | 2.69–3.31 | a fixed, b₊ = 1.88–2.31 (in J₁) |
| small piece | 3.44–3.46 | a fixed, b₊ ≈ 2.55 |
| J₃ | 3.51–4.49 | a fixed, b₊ = 2.70–3.29 (in J₂) |

*Systematic check* (`check_order.py`, Q = 2, all lines a = 0.15, 0.30, …, 3.00; 2376 nodes in curved pieces). At 54 nodes the best jump keeps b fixed; at all others a is fixed, and the target b₊ is < a (656 nodes) or lies in an earlier curved piece (1666 nodes), in agreement with Lemma 14 on the line a = const; inside every piece b₊ does not decrease in b (tolerance: one node). For a ≥ 3.15, near the corner a = b = C(2) ≈ 4.56, the pieces are too close to each other for this grid, and there the picture is not resolved. For Q = 1.2 (lines a = 0.1, 0.3, …, 1.5; 715 nodes) the same holds except at one node next to the end of a piece (a = 0.3) and at 13 nodes on the line a = 1.5 near the corner C(1.2) ≈ 2.47. The number of pieces depends on a and tends to ∞ for a → 0 (Theorem 9 of [A]).

**6.3. Below the top** (`lines.py`, Q = 2). At the points of {0 < a < b} where W_p > g−pQ, W_p is affine in a or affine in b; at 2–22 % of them (depending on p) it is affine only in b. The contact sets {W_p = g−pQ} are, up to a few grid points, of the form {a ≤ α_p(b)} for a < b, where α_p(b) = b for b ≤ b₀(p) and α_p decreases for b ≥ b₀(p). The mixed difference of g is ≥ 0 except in 54 of 93 025 cells, all near the corner a = b = C(Q), where the grid is too coarse; so we make no claim about |ε_J| ≤ 1 versus ±1 for d = 1.

## 7. A finite computation with numbers (d = 1, multipliers ±1)

The steps in Theorem 10 are operations with functions. On a lattice they become finitely many arithmetic operations, still with an explicit error bound. Let C\* = C\*(Q) be the constant of the class \* ([A], Theorem 3), and let C̄ be any number ≥ C\*, for example C̄ = 8Q² ([A], 5.1). For 0 ≤ a ≤ b, b > 0 and p ≤ 1 put

ℓ_p(a,b) = ℓ_p(b,a) = (1−a/b)(Q(1−p)−b/2)−(a/b)p, ℓ_p(0,0) = Q(1−p).  (12)

**The scheme.** Let K ≥ 10Q, h = 1/K, η = h², p_k = 1−kh, and let B be a multiple of 4η, B ≥ 4KC̄. Let Λ = ηℤ²∩[0,B]². For k = 0, 1, 2, … let w_k be the least function on Λ such that
(L1) 2w_k(z) ≥ w_k(z+e)+w_k(z−e) for z, z±e ∈ Λ, e = (η,0) or (0,η);
(L2) w_k ≥ ℓ_{p_k} on Λ;
(L3) w_k(P)+p_kQ ≥ p_jQ+½[w_j(P₊)+w_j(P₋)] if j < k, P = ½(P₊+P₋), P, P₊, P₋ ∈ Λ lie on a coordinate line and w_j(P₊) ≥ 0.
Let Î_k be the bilinear interpolation of w_k on the cells of Λ. Put ε_B = 4(Q−1)C̄/B ≤ (Q−1)h, c_k = Q[(Q−1)h+2η+ε_B]+(5/2)ηk, and let k(p), 0 ≤ p ≤ 1, be the least k with p_k ≤ p−(c_k+η)/Q; N = k(0).

**Theorem 15. PROVED.** N ≤ 2K, and

0 ≤ U(z,Q)−[Î_N(z)+p_NQ] ≤ (2Q²+5)/K for z ∈ [0,B/4]²,  (13)

|U(z,s)−min_{k(1)≤k≤N}(Î_k(z)+p_ks)| ≤ (2Q²+5)/K for z ∈ [0,B/4]², 1 ≤ s ≤ Q.  (14)

For the other z: U(z,s) = s−|x| if min(a,b) ≤ 0, and 0 ≤ W_p(z)−ℓ_p(z) ≤ ε_B ≤ (Q−1)/K for 0 ≤ p ≤ 1 if a, b ≥ 0, max(a,b) ≥ B/4. So all values of U, and by (2) all values of 𝐁_Q for multipliers ±1 up to one minimization over θ, are obtained with an error O(1/K) from at most 2K+1 finite linear programs on Λ: w_k is the least solution of finitely many linear inequalities, whose coefficients are known from w₀, …, w_{k−1}. If Q and B are rational, all numbers w_k(z) are rational.

*Proof.* Everything is for d = 1, coordinate directions; W_p as in (1).
**Step 1 (bounds for W_p).** ℓ_p ≤ W_p by concavity on b = const between (0,b) and (b,b). *If b ≥ a ≥ 0, b ≥ C\* and 0 ≤ p ≤ 1, then W_p(a,b) ≤ ℓ_p(a,b)+(Q−1)C\*/b.* By U ≤ U\* and [A], 5.3, W_p(a,b) ≤ t−(a+b)/2+H_t(a,b), t = Q(1−p), while ℓ_p(a,b) = t−(a+b)/2+a(1−A_t/b), A_t = 1+κt = t+p. For a ≤ α = a(t) ≤ C\* we have H_t(a,b) = h(a,b) ≤ aS(0,b) = a(1−1/b), so the difference is ≤ aκt/b ≤ (Q−1)C\*/b. For α ≤ a ≤ b both functions are affine in a and equal to −p for a = b ([A], (W2), as M(b) = Q). By symmetry the same holds with a and b exchanged.
**Step 2 (w_k ≤ W_{p_k} on Λ).** By induction, from 2.3 and Step 1. As p_N < 0, w_N+p_NQ ≤ U(·,Q) on Λ, and U(·,Q) is not smaller than its bilinear interpolation, because it is concave in a and in b. This is the left inequality in (13).

**Step 3 (constants).** (α) *N ≤ 2K:* the condition p_k ≤ −(c_k+η)/Q reads kh ≥ 1+(c_k+η)/Q, and for k = 2K the right side is ≤ 1+2(Q−1)h+2h²+(5h+h²)/Q < 2, as h ≤ 1/(10Q). So p_N ≥ −1 and c_k ≤ c_N ≤ 2Q(Q−1)h+2Qh²+5h ≤ (2Q²+5)h for k ≤ N. (β) k ↦ p_k+(c_k+η)/Q is strictly decreasing (5η/(2Q) < h). So k(p) does not increase in p, it takes all values between k(1) ≥ 1 and N, and (c_k+η)/Q ≤ p−p_k < h+(c_k+η)/Q for k = k(p). Hence, with k = k(p),

(p−p_k)Q ≥ c_k+η,  c_k ≥ (p−p_k)(Q−1)+η/2+ε_B.  (15)

(The second one follows from c_k/Q ≥ (Q−1)h+2η+ε_B ≥ (Q−1)h+(Q−1)η/Q+η/2+ε_B.) (γ) *For k ≤ N the function Î_k has the Lipschitz constant 1 in a and in b on [0,B/2]².* Let b ∈ [0,B/2] be a lattice point. w_k(·,b) is concave; its first slope is ≤ ½, since w_k(0,b) ≥ Q(1−p_k)−b/2 and w_k(η,b) ≤ W_{p_k}(η,b) ≤ Q(1−p_k)−|b−η|/2; its slopes on [0,B/2] are not smaller than its mean slope on [B/2,B], and by w_k(B,b) ≥ ℓ_{p_k}(B,b), w_k(B/2,b) ≤ Q(1−p_k)−(B/2−b)/2 this is ≥ (2/B)[−(b/B)(Q−(Q−1)p_k)−B/4] ≥ −½−(2Q−1)/B ≥ −1.

**Step 4 (an admissible family).** For p ∈ [0,1], k = k(p), let F_p = W_p outside [0,B/2)², and

F_p = min{ W_p, Î_k+c_k−(p−p_k)Q } on [0,B/2)².  (16)

*F_p = W_p at the points of [0,B/2)² with max(a,b) ≥ B/4 and near the lines a = 0, b = 0.* First, Î_k is not smaller than the interpolation of ℓ_{p_k}, which is ≥ ℓ_{p_k}−η/2 for max(a,b) ≥ B/4 (there the slopes of ℓ_{p_k} are in [−½,½], also in the neighbouring cells), and ℓ_{p_k}+p_kQ ≥ ℓ_p+pQ−(p−p_k)(Q−1). So by (15) and Step 1 Î_k+c_k−(p−p_k)Q ≥ ℓ_p−(p−p_k)(Q−1)−η/2+c_k ≥ ℓ_p+ε_B ≥ W_p. For a = 0 Î_k(0,b) = Q(1−p_k)−b/2, so the second function in (16) is ≥ W_p(0,b)+c_k > W_p(0,b), and the claim follows by continuity.
Consequently F_p is concave on coordinate lines (locally it is W_p or a minimum of two concave functions), i.e. (i). (ii): F_p = W_p for min(a,b) ≤ 0. On the diagonal the interpolation of w_k ≥ ℓ_{p_k} is ≥ −p_k−η/4 (at the corners b₁ < b₂ = b₁+η of a cell ℓ_{p_k}(b₁,b₂) ≥ −p_k−η/2, with total weight ≤ ½), and −p_k−η/4+c_k−(p−p_k)Q ≥ −p by (15).

**Step 5 ((3) for the family (16)).** Let p < q ≤ 1, k = k(p) ≥ i = k(q), F_q(P₊) ≥ 0, P = ½(P₊+P₋); say P = (a,b), P_± = (a,b_±). As F_q ≤ W_q, the right side of (3) is ≤ qQ+½[W_q(P₊)+W_q(P₋)] ≤ W_p(P)+pQ. So we may assume F_p(P) < W_p(P). Then P ∈ (0,B/4)² and F_p(P)+pQ = Î_k(P)+p_kQ+c_k.

*Case 1: b₊ ≥ 0 and b₋ > 0* (including b₊ = b₋ = b). Then b_± ≤ 2b < B/2, so F_q(P_±)+qQ ≤ Î_i(P_±)+p_iQ+c_i by (16). If i = k, the concavity of Î_k gives (3). Let i < k. By (15) Î_i(P₊) ≥ (q−p_i)Q−c_i ≥ η. Choose lattice points: a\* with |a\*−a| ≤ η/2, b₊\* with |b₊\*−b₊| ≤ η/2, and b₋\* with |b₋\*−b₋| ≤ η such that b₊\*+b₋\* ∈ 2ηℤ (one of the two lattice points next to b₋), all in [0,B/2]; b\* = ½(b₊\*+b₋\*), so |b\*−b| ≤ 3η/4. By Step 3 (γ) w_i(a\*,b₊\*) ≥ Î_i(P₊)−η ≥ 0, so (L3) can be used:

Î_k(P)+p_kQ ≥ w_k(a\*,b\*)−5η/4+p_kQ ≥ p_iQ+½[w_i(a\*,b₊\*)+w_i(a\*,b₋\*)]−5η/4 ≥ p_iQ+½[Î_i(P₊)+Î_i(P₋)]−5η/2.

As c_k ≥ c_i+5η/2, this gives (3).

*Consequence:* if F_q(z) ≥ 0 and p < q, then F_p(z)+pQ ≥ F_q(z)+qQ, for all z ∈ ℝ² (z = P = P_±; if F_p(z) = W_p(z), use F_q ≤ W_q).

*Case 2: b₋ ≤ 0.* Then F_q(P₋)+qQ = Q−|x₋| = F_p(P₋)+pQ, and F_q(P₊)+qQ ≤ F_p(P₊)+pQ by the consequence. So (3) follows from the concavity of F_p.

*Case 3: b₊ < 0, b₋ > 0.* Let P₊′ = (a,0), b′ = ½b₋, P′ = (a,b′); b = b′+½b₊ = θb′ with 1−θ = |b₊|/(2b′). As F_q(P₊′) = F_q(P₊)+|b₊|/2 ≥ 0, (3) holds for P′, P₊′, P₋ (Case 1 or F_p(P′) = W_p(P′)): F_p(P′)+pQ ≥ R′ := qQ+½[F_q(P₊′)+F_q(P₋)], and the right side of (3) for P is R′−|b₊|/4. By concavity F_p(P)+pQ ≥ (1−θ)(Q−a/2)+θR′. Now R′ ≤ F_p(P′)+pQ ≤ Q−|a−b′|/2, hence R′−(Q−a/2) ≤ ½(a−|a−b′|) ≤ ½b′, and (1−θ)(Q−a/2)+θR′ ≥ R′−½(1−θ)b′ = R′−|b₊|/4.

The same proof works for moves with b fixed. So F ∈ 𝔉, and W_p ≤ F_p by Theorem 10(a).

**Step 6 (end).** For z ∈ [0,B/4]² and p ∈ [0,1], k = k(p): W_p(z)+pQ ≤ Î_k(z)+p_kQ+c_k. For p = 0 this is the right inequality in (13), by Step 3 (α). For (14): U(z,s) ≤ W_p(z)+ps ≤ Î_k(z)+p_ks+c_k−(p−p_k)(Q−s) ≤ Î_k(z)+p_ks+c_N, and k(p) takes all values k(1), …, N. In the other direction let U(z,s) = W_p(z)+ps, p ∈ [0,1]. If p ≤ p_{k(1)}, choose k ∈ [k(1),N] with p_k ≤ p ≤ p_k+h; otherwise k = k(1), where 0 ≤ p−p_k ≤ 1−p_{k(1)} < h+(c_{k(1)}+η)/Q. By Step 2 and the Lipschitz constant Q−1 in p, Î_k(z)+p_ks ≤ W_{p_k}(z)+p_ks ≤ U(z,s)+(Q−1)(p−p_k), and (Q−1)(p−p_k) ≤ c_N by (15). ∎

## 8. The constant C(Q) for every fixed Q

**8.1. A quadratic lower bound.** The recursions give U with an additive error; to locate the zero C(Q) of c ↦ U(0,−c,Q) we need to know that U(0,−c,Q) is not too small for c < C(Q).

**Theorem 16. PROVED.** Let M = 1+3·2^d and C = C^{(d)}(Q). For every Q > 1 and 0 ≤ c ≤ C

U(0,−c,Q) ≥ (C−c)²/(16MC²).  (17)

*Proof.* Let g = U(·,Q) and D(b) = g(b,b) = U(0,−b,Q); D ≥ 0, D does not increase, and D(b) > 0 if and only if b < C. For q > 1 (1) means W_q = U₁−q (2.1); as U₁ ≤ 1, W_q < 0, and 2.3 holds for all levels p < q. Fix 0 ≤ c₀ < c₁ < C and put δ = D(c₀) > 0, ϵ = 2δ, θ = 1−c₀/c₁, A = Mϵ, ν = θ/(2A), ℛ = {a > c₁, b > c₁}.

**Step 1: g ≤ ϵ on {a,b ≥ c₀}.** On the diagonal g ≤ δ. Let c₀ ≤ a₀ < b₀, γ = g(a₀,b₀) > 0, b′ = ½(a₀+b₀). By concavity on the lines a = a₀ and b = b₀ and D ≥ 0, g(b′,a₀) = g(a₀,b′) ≥ γ/2 and g(b′,b₀) ≥ γ/2. By concavity on the line a = b′, D(b′) ≥ γ/2. So γ ≤ 2δ.

**Step 2: bounds behind c₁.** *Let P = (a,b), min(a,b) ≥ c₁, p ≥ 0. Then*

W_p(P) ≤ ϵ−p−θ|x|,  (18)

*and if P = λP₊+(1−λ)P₋, P₊−P₋ admissible, p < q ≤ 1, W_q(P₊) ≥ 0, then*

(q−p)Q+λW_q(P₊)+(1−λ)W_q(P₋) ≤ ϵ−p−θ[λ|x₊|+(1−λ)|x₋|].  (19)

Take any admissible data that start at (P,s,1), with gain A′ = E[ω1_{ψ≥0}] and cost B′ = E[|φ|ω], and multiply φ and ψ by t = c₀/min(a,b) ≤ 1. The gain does not change, so A′−tB′ ≤ U(tP,s) ≤ (s/Q)g(tP)₊ ≤ ϵ by Step 1 (for c₀ = 0: U(0,0,s) = s ≤ Q = δ). Hence A′−B′ ≤ ϵ−(1−t)B′ ≤ ϵ−θB′. As ω ≥ 1, B′ ≥ |x|; so U(P,s) ≤ ϵ−θ|x|, and (18) follows since s ≥ 1. If s = Q and the first step of the data is the jump to (P₊,Q+D,1+D/Q) and (P₋,s′,1) as in 2.3, then B′ ≥ λ|x₊|+(1−λ)|x₋|, so λ(Q+D)G(P₊)+(1−λ)U(P₋,s′) ≤ ϵ−θ[λ|x₊|+(1−λ)|x₋|]. By 2.3 the left side is ≥ qQ+λW_q(P₊)+(1−λ)[U(P₋,s′)−qs′]. Take the supremum over s′ and subtract pQ ≥ p.

**Step 3: the barrier.** Let L_p(z) = A·W_{p/A}(ν(z−(c₁,c₁))), 0 ≤ p ≤ 1. By 2.3, multiplied by A, L_p is concave on admissible segments, and L_p(P)+pQ ≥ qQ+λL_q(P₊)+(1−λ)L_q(P₋) if p < q and L_q(P₊) ≥ 0. On the diagonal in ℛ L_p ≥ −p. On the boundary of ℛ

L_p(z) ≥ A−p−(θ/2)|x| for z = (c₁,b) or (b,c₁), b ≥ c₁:  (20)

with β = ν(b−c₁) the left side is A[Q(1−p/A)−β/2] ≥ A−p−Aβ/2 for p ≤ A, and A[1−β/2−p/A] for p > A; and Aβ/2 = (θ/2)|x|. Now let P = (a,b) ∈ ℛ, a ≤ b (the other case is symmetric), d₀ = a−c₁, y = b−a. Then

L_p(P) ≥ A−p−(θ/2)(d₀+y/2) if θ(d₀+y) ≤ 4A;  L_p(P) ≥ (y/(d₀+y))A−p−(θ/4)y.  (21)

The first bound follows from W_q ≥ U₁−q and U₁(α,β) = (2−α)(2−β)/4 ≥ 1−(α+β)/2 on [0,2]²; the second one from (20), L_p(b,b) ≥ −p and concavity in a.

**Step 4: jumps that leave ℛ.** *Let P ∈ ℛ be as in (21), P = λP₊+(1−λ)P₋, P₊−P₋ admissible, and let P₊ or P₋ be outside the closure of ℛ. Then*

λ|x₊|+(1−λ)|x₋| ≥ e₁ := max(y/2, λd₀−(½−λ)y),  L_p(P) ≥ ϵ−p−θe₁.  (22)

The mean of x_± is x = y/2 ≥ 0. Let Z be the point outside, with weight w_Z ≥ λ, and Z′ the other one, with weight w′. If a_Z < c₁, then b_Z ≥ b, x_Z ≥ ½(d₀+y), and w_Zx_Z−w′x_{Z′} = 2w_Zx_Z−y/2 ≥ λd₀−(½−λ)y. If b_Z < c₁, then a_Z ≥ a, x_Z ≤ −d₀/2, and w_Z|x_Z|+w′x_{Z′} = y/2+2w_Z|x_Z| ≥ y/2+λd₀. This is the first claim. Second claim: (α) if θ(d₀+y/2) ≤ 2(M−1)ϵ, then θ(d₀+y) ≤ 4A and L_p(P) ≥ A−p−(M−1)ϵ = ϵ−p by (21). (β) If y ≥ λd₀, then yA/(d₀+y) ≥ λMϵ/(1+λ) = (3+λ)ϵ/(1+λ) ≥ ϵ, and (21) gives L_p(P) ≥ ϵ−p−(θ/4)y ≥ ϵ−p−θe₁. (γ) Let y < λd₀ and θ(d₀+y/2) > 2(M−1)ϵ = 6ϵ/λ. Then θλd₀ > 6ϵ/(1+λ/2) > 4ϵ, e₁ ≥ λd₀−(½−λ)λd₀ ≥ ½λd₀, and L_p(P) ≥ −p−(θ/4)y ≥ −p−¼θλd₀ = (¼θλd₀−p)−½θλd₀ ≥ ϵ−p−θe₁.

**Step 5: an admissible family.** Let F_p = min(W_p,L_p) in ℛ and F_p = W_p outside ℛ, 0 ≤ p ≤ 1. By (18), (20) and A ≥ ϵ, L_p ≥ W_p on the boundary of ℛ. *F ∈ 𝔉:*
(i) Let ℓ be an admissible line; ℓ∩ℛ is an open interval I (perhaps empty or unbounded). Let t lie between t₁ and t₂ on ℓ and let χ be the affine function with χ = F_p at t₁, t₂. If F_p(t) = W_p(t), then F_p(t) ≥ χ(t), because W_p is concave and W_p ≥ F_p. This holds in particular at the end points of I between t₁ and t₂. If t ∈ I and F_p(t) = L_p(t), replace t_i ∉ I by the end point of I between t and t_i. At the two points obtained in this way L_p ≥ F_p ≥ χ, so L_p(t) ≥ χ(t) by concavity.
(ii) is clear, since L_p ≥ −p on the diagonal. (iii) Let p < q, F_q(P₊) ≥ 0; so W_q(P₊) ≥ 0. As F_q ≤ W_q, the right side of (3) for F is not larger than for W, so it is ≤ W_p(P)+pQ. So let P ∈ ℛ, F_p(P) = L_p(P); by symmetry a ≤ b. If P₊, P₋ are in the closure of ℛ, then F_q ≤ L_q at P₊, P₋, and (3) follows from the inequality for L in Step 3. Otherwise by (19) and (22) (q−p)Q+λF_q(P₊)+(1−λ)F_q(P₋) ≤ ϵ−p−θe₁ ≤ L_p(P).

**Step 6: end.** By Theorem 10(a) W₀ ≤ F₀ ≤ L₀ in ℛ, i.e. g(z) ≤ A·g(ν(z−(c₁,c₁))). At a = b = c₁+C/ν the right side is A·D(C) = 0. So D(c₁+C/ν) = 0 and

C ≤ c₁+C/ν = c₁+2AC/θ = c₁+4MδCc₁/(c₁−c₀) for every c₁ ∈ (c₀,C).

For c₁ = ½(c₀+C) this is ½(C−c₀) ≤ 8MδCc₁/(C−c₀), so δ ≥ (C−c₀)²/(16MCc₁) ≥ (C−c₀)²/(16MC²). ∎

*Check (NUMERICAL,* `check_barrier.py`*):* on the grid solutions for Q = 2 and Q = 1.2 (18) and (19) hold at all of about 685 000 random points and 172 000 random jumps, and max g over {a,b ≥ c₀} is D(c₀) itself. For d = 1 and Q = 2 the grid solution gives U(0,−c,Q)/(C−c)² = 0.11, 0.15, 0.21, 0.30 for c = 2.28, 3.65, 4.11, 4.33 (C ≈ 4.56), and for Q = 1.2 values between 0.20 and 0.29; the constant 1/(16MC²) in (17) is much smaller (0.0004 for Q = 2).

**8.2. Rates for C(Q).** Let again M = 1+3·2^d.

**Corollary 17. PROVED.** For every Q > 1:
(a) With C_K from Corollary 11 (recursion from below, K+⌈Q−1⌉ steps), C_K ≤ C(Q) ≤ C_K+4C(Q)(MQ(Q−1)/K)^{1/2}.
(b) *(Numbers; d = 1, multipliers ±1.)* In the scheme of Theorem 15 let C^#_K be the largest lattice point c such that Î_N(c′,c′)+p_NQ > 0 for all lattice points 0 ≤ c′ ≤ c. Then C^#_K ≤ C(Q) ≤ C^#_K+K^{−2}+4C(Q)(7(2Q²+5)/K)^{1/2}.
(c) If 1 < Q < Q′, then 0 ≤ C(Q′)−C(Q) ≤ 4C(Q′)(M(Q′−Q))^{1/2}. In particular Q ↦ C(Q) is continuous.

So for every fixed Q > 1 the constant C(Q) is obtained from finitely many explicit steps with an error O(K^{−1/2}), and all constants are explicit (C(Q) ≤ C\*(Q) ≤ 8Q²).

*Proof.* (a) Let C_K < C = C(Q). The function W^h_n+p_nQ is continuous, so by the definition of C_K it is ≤ 0 at a = b = C_K, and by (5) U(0,−C_K,Q) ≤ Q(Q−1)/K. Now use (17). (b) At c = C^#_K we have U(0,−c,Q) ≥ Î_N(c,c)+p_NQ > 0, so C^#_K < C; note C ≤ C̄ < B/4. If C > c := C^#_K+K^{−2}, then Î_N(c,c)+p_NQ ≤ 0, so U(0,−c,Q) ≤ (2Q²+5)/K by (13), and (17) with M = 7 gives the claim. (c) By Theorem 18(b) below U_{Q′}(0,−C(Q),Q′) ≤ U_Q(0,−C(Q),Q)+Q′−Q = Q′−Q; use (17) for Q′ and c = C(Q). ∎

**8.3. Comparison of different Q, and a second enclosure.** Now Q varies; we write W_{Q,p}, U_Q, C(Q) for W_p, U and C^{(d)}(Q) (d fixed; both kinds of multipliers), and κ(Q) = 1−1/Q.

**Recursions with geometric levels.** Let 0 < h < 1/Q and p_k = (1−h)^k, k = 0, 1, 2, …. Let W^−_k be defined by the rule of Theorem 10(b) with these levels (threshold W^−_j(P₊) ≥ 0), and W^+_k by the same rule with the threshold W^+_j(P₊) ≥ −hQp_j. Put g_±(z) = lim_{k→∞}(W^±_k(z)+p_kQ) and C^h_±(Q) = inf{c > 0 : g_±(z) = 0 at the point a = b = c}.

**Theorem 18. PROVED.** (a) *(Monotonicity in Q.)* If 1 < Q < Q′ and ρ = κ(Q)/κ(Q′), then

W_{Q,p}(z) ≤ (Q/Q′)W_{Q′,ρp}(Q′z/Q)−Q(1−ρ)p, 0 ≤ p ≤ 1.  (23)

In particular U_Q(Qz,Q)/Q ≤ U_{Q′}(Q′z,Q′)/Q′ for all z, and **C(Q)/Q does not decrease in Q.**
(b) If Q < Q′, then U_{Q′}(z,Q′) ≤ U_Q(z,Q)+Q′−Q.
(c) *(Enclosure.)* Let Q″ < Q < Q′ be given by κ(Q″) = (1−h)κ(Q), κ(Q′) = κ(Q)/(1−h). Then

C(Q″)/Q″ ≤ C^h_−(Q)/Q ≤ C(Q)/Q ≤ C^h_+(Q)/Q ≤ C(Q′)/Q′.  (24)

(d) For h → 0 C^h_+(Q)−C^h_−(Q) = O(h^{1/2}) for every Q > 1, and = O(h) for almost every Q > 1. So both recursions converge to C(Q).

*Proof of (a).* Let μ = Q/Q′, e = Q(1−ρ) ≥ 0 and X_p(z) = μW_{Q′,ρp}(z/μ)−ep. We show X ∈ 𝔉 for the parameter Q; then (23) is Theorem 10(a). (i) is clear. (ii): for min(a,b) ≤ 0 X_p ≥ μQ′(1−ρp)−|x|−ep = Q(1−p)−|x|; on the diagonal X_p ≥ −(μρ+e)p = −p, since μρ+e = Q−ρQκ(Q′) = Q−Qκ(Q) = 1. (iii): if p < q and X_q(P₊) ≥ 0, then W_{Q′,ρq}(P₊/μ) ≥ eq/μ ≥ 0, so (3) for Q′ and the levels ρp < ρq, multiplied by μ, gives

μW_{Q′,ρp}(P/μ) ≥ ρ(q−p)Q+λ[X_q(P₊)+eq]+(1−λ)[X_q(P₋)+eq],

i.e. X_p(P) ≥ (ρQ+e)(q−p)+λX_q(P₊)+(1−λ)X_q(P₋), and ρQ+e = Q. This is (3) for Q.
For p = 0 (23) is U_Q(z,Q) ≤ (Q/Q′)U_{Q′}(Q′z/Q,Q′). At a = b = c the right side is 0 for Q′c/Q ≥ C(Q′); so C(Q) ≤ (Q/Q′)C(Q′).

*Proof of (b).* Let a₀ = (Q′−Q)/Q, r(p) = (1+a₀)p−a₀ ≤ 1 for 0 ≤ p ≤ 1, F_p = W_{Q,r(p)} (r(p) may be negative). F ∈ 𝔉 for the parameter Q′: for min(a,b) ≤ 0 F_p ≥ Q(1−r(p))−|x| = Q′(1−p)−|x|; on the diagonal F_p ≥ −r(p) = −p+a₀(1−p) ≥ −p; and if p < q, F_q(P₊) ≥ 0, then 2.3 for the levels r(p) < r(q) gives F_p(P) ≥ (r(q)−r(p))Q+λF_q(P₊)+(1−λ)F_q(P₋), where (r(q)−r(p))Q = (q−p)Q′. So W_{Q′,p} ≤ F_p, and for p = 0 U_{Q′}(z,Q′) ≤ W_{Q,−a₀}(z) = U_Q(z,Q)+a₀Q by 2.2. ∎

*Proof of (c).* **The limits.** Y_k := W^±_k+p_kQ does not increase in k: Y_k is the least function that is concave on admissible segments, ≥ Q−|x| for min(a,b) ≤ 0, ≥ (Q−1)p_k on the diagonal, and ≥ p_jQ+λW^±_j(P₊)+(1−λ)W^±_j(P₋) = λY_j(P₊)+(1−λ)Y_j(P₋) at P for all jumps that are allowed at the levels j < k. The function Y_{k−1} has these properties (for j = k−1 by its concavity), so Y_k ≤ Y_{k−1}. As Y_k ≥ (Q−1)p_k > 0 on the diagonal, the limits g_± exist (the lower bound (7) holds for every k) and are ≥ 0 there. The existence of W^−_k and W^−_k ≤ W_{Q,p_k} follow as in 3.1; the existence of W^+_k is shown at the end.

**g_− ≤ U_Q(·,Q) ≤ g_+.** The first inequality follows from W^−_k+p_kQ ≤ W_{Q,p_k}+p_kQ for k → ∞. For the second one let F_p = W^+_k+(p_k−p)Q for p_{k+1} < p ≤ p_k and F₀ = lim_{p→0}F_p = g_+. As in 3.4 this family is in 𝔉: if q ∈ (p_{i+1},p_i] and F_q(P₊) ≥ 0, then W^+_i(P₊) ≥ −(p_i−q)Q > −(p_i−p_{i+1})Q = −hQp_i, so the rule can be used; on the diagonal F_p ≥ −p_k+(p_k−p)Q ≥ −p; for p = 0 all properties follow by passing to the limit. So U_Q(·,Q) = W_{Q,0} ≤ F₀ = g_+.
On the diagonal all three functions are ≥ 0. So C^h_−(Q) ≤ C(Q) ≤ C^h_+(Q).

**Left inequality in (24).** Let μ = Q″/Q. For p_k ≤ p < p_k/(1−h), 0 < p ≤ 1, put F_p(z) = μW^−_k(z/μ)+μp_kQ−Q″p, i.e. F_p(z)+pQ″ = μ[W^−_k(z/μ)+p_kQ], and F₀ = lim_{p→0}F_p = μg_−(·/μ). This family is in 𝔉 for the parameter Q″: for min(a,b) ≤ 0 F_p ≥ μQ−|x|−Q″p = Q″(1−p)−|x|; on the diagonal F_p ≥ μ(Q−1)p_k−Q″p ≥ −p, because p/p_k < 1/(1−h) = κ(Q)/κ(Q″) = μ(Q−1)/(Q″−1); and if p < q, F_q(P₊) ≥ 0, p_i ≤ q < p_i/(1−h), then μW^−_i(P₊/μ) ≥ Q″(q−p_i) ≥ 0 (as μQ = Q″), so the rule (i < k) or concavity (i = k) gives

μ[W^−_k(P/μ)+p_kQ] ≥ λμ[W^−_i(P₊/μ)+p_iQ]+(1−λ)μ[W^−_i(P₋/μ)+p_iQ],

which is (3) for F. So U_{Q″}(z,Q″) ≤ (Q″/Q)g_−(Qz/Q″). At a = b = c with c < C(Q″) the left side is positive, so g_− > 0 at a = b = Qc/Q″; hence C^h_−(Q) ≥ (Q/Q″)C(Q″).

**Right inequality in (24).** By h < 1/Q κ(Q)/(1−h) < 1, so Q′ exists. Let μ = Q/Q′ and X_k(z) = μW_{Q′,(1−h)p_k}(z/μ)−hQp_k. We show by induction that W^+_k exists and W^+_k ≤ X_k. For min(a,b) ≤ 0 X_k ≥ Q(1−(1−h)p_k)−|x|−hQp_k = Q(1−p_k)−|x|. On the diagonal X_k ≥ −[μ(1−h)+hQ]p_k = −p_k, since (1−h)Q/Q′ = (1−h)Q(1−κ(Q′)) = (1−h)Q−(Q−1) = 1−hQ. Let j < k and X_j(P₊) ≥ −hQp_j; then W_{Q′,(1−h)p_j}(P₊/μ) ≥ 0, and (3) for Q′, multiplied by μ, gives

X_k(P)+hQp_k ≥ (1−h)(p_j−p_k)Q+λ[X_j(P₊)+hQp_j]+(1−λ)[X_j(P₋)+hQp_j],

i.e. X_k(P)+p_kQ ≥ p_jQ+λX_j(P₊)+(1−λ)X_j(P₋). So X_k is one of the functions over which W^+_k is the least one. For k → ∞ we get g_+(z) ≤ (Q/Q′)U_{Q′}(Q′z/Q,Q′), which is 0 at a = b = c for c = (Q/Q′)C(Q′); there g_+ = 0, so C^h_+(Q) ≤ (Q/Q′)C(Q′).

*Proof of (d).* By (24) and (a) C(Q″) ≤ (Q/Q″)C(Q″) ≤ C^h_−(Q) ≤ C^h_+(Q) ≤ (Q/Q′)C(Q′) ≤ C(Q′), and Q′−Q″ = O(h). So the first claim is Corollary 17(c). For the second one let f(τ) = C(Q)/Q as a function of τ = log κ(Q), and δ₁ = −log(1−h). By (24) f(τ−δ₁) ≤ C^h_−(Q)/Q ≤ C^h_+(Q)/Q ≤ f(τ+δ₁); f does not decrease, so it is differentiable almost everywhere, and Q ↦ τ is a diffeomorphism. ∎

*Remarks.* 1. (23) for p = 0 says: in the variables u = 1−a/(2Q), v = 1−b/(2Q) of [A], 7.2, the function y = U_Q/Q does not decrease in Q.
2. *Test (NUMERICAL,* `level_recursion_geometric.c`*, d = 1, Q = 2, lattice of mesh 0.075 in [0,9]², levels down to p = 0.003):* the values of (C^h_−,C^h_+) are (4.425, 4.725), (4.425, 4.575), (4.425, 4.5) for h = 0.2, 0.1, 0.05, up to the mesh; the grid value of [A], 9.3, is C(2) ≈ 4.56 (a finer grid; coarse lattices give smaller values). The values of C(Q) in the table there satisfy (a): C(Q)/Q = 2.0006, 2.020, 2.06, 2.14, 2.28, 2.65 for Q = 1.01, 1.1, 1.25, 1.5, 2, 4.

## 9. What is and what is not proved

PROVED, for every Q > 1 (and every d): an exact recursion that generates 𝐁_Q in the order of decreasing slope p = ∂U/∂s, from below and from above; K+⌈Q−1⌉ steps give all values U(z,s) with error ≤ Q(Q−1)/K, uniformly; each step is one supremum over jumps and one least concave majorant of a function of two variables. At every point the optimal move is given as a maximizer over data that belong to higher levels (Proposition 13); curved pieces are mapped into curved pieces (Lemma 14); N nested jumps give the value up to Q(Q−1)/(N−⌈Q−1⌉) (Corollary 12). For d = 1 and multipliers ±1 finitely many arithmetic operations give all values with error (2Q²+5)/K (Theorem 15). For the constant: U(0,−c,Q) ≥ (C(Q)−c)²/(16MC(Q)²) (Theorem 16); so the recursion gives C(Q) for every fixed Q > 1 with an explicit error O(K^{−1/2}), for d = 1 and multipliers ±1 also with finitely many arithmetic operations (Corollary 17); C(Q) is locally Hölder continuous with exponent ½, and C(Q)/Q does not decrease (Corollary 17, Theorem 18).

NOT proved:
1. A list or a labelling of the pieces, their number for given a, and their end points; Section 6.2 is numerical. By Theorem 9 of [A] such a list is infinite for every Q > 1.
2. A closed formula or an equation for C(Q). (Theorem 9 of [A] excludes finite formulas of a certain kind for the function 𝐁_Q; it says nothing about the constant.)
3. Theorem 15 for |ε_J| ≤ 1: the interpolation used there keeps concavity only on coordinate lines. (Theorems 10, 16, 18 and Corollaries 11, 12, 17(a), (c) hold for |ε_J| ≤ 1.) Whether the two functions are equal for d = 1 is open; see 6.3.
4. An efficient algorithm: Λ has about (4C̄)²K⁶ points. The program `level_recursion.c` uses a coarser lattice in a smaller square and only illustrates the theorem.

*Remark (lattice; this is what 6.1 tests).* Let d = 1, and let 𝔉_η be defined like 𝔉, but for functions on the points of a lattice of mesh η in a square [0,B]², with P, P₊, P₋ and all segments on lattice points of coordinate lines. Let W be its least element, and W_p := W₀−pQ for p < 0. Then W satisfies (3) for all p < q ≤ 1, and 3.1, 3.2 and 3.4 remain valid word for word with W₀ in place of U(·,Q): they use only (i)–(iii), the minimality of W and the formula for p ≤ 0. So the lower and the upper recursion on the lattice enclose W₀, with the same bounds.

*Known and new.* Iterating the main inequality from the obstacle (value iteration) is a standard procedure and converges pointwise (see for example A. Osękowski, *Survey article: Bellman function method and sharp inequalities for martingales*, Rocky Mountain J. Math. 43 (2013)). For the class \* Theorem 3 of [A] gives more: there the recursion becomes (2.1). The reduction to one ordering parameter p, the error bounds and Theorems 15, 16, 18 with their corollaries are new as far as I can tell; one web query on 29 December 2026 found nothing of this kind.

## 10. Proposed text for the sheet (LaTeX)

```latex
\begin{theorem*}[recursive description, dyadic intervals]
Let $Q>1$, $U(x_1,x_2,s)=\sup_{x_3}\{\mathbf B_Q(x_1,x_2,x_3,s,1)-x_3\}$ and $W_p(z)=\max_{1\le s\le Q}(U(z,s)-ps)$, $z=(x_1,x_2)$, $0\le p\le1$; so
$U(z,s)=\min_p(W_p(z)+ps)$, and $\mathbf B_Q$ is determined by the family $(W_p)$. This family is the least one such that every $W_p$ is concave in the
directions $|dx_2|\le|dx_1|$, $W_p\ge Q(1-p)-|x_1|$ for $x_2\ge-|x_1|$, $W_p\ge-p$ for $x_1=0$, and
\[W_p\Bigl(\frac{z_++z_-}2\Bigr)+pQ\ \ge\ qQ+\frac{W_q(z_+)+W_q(z_-)}2\]
whenever $p<q\le1$, $W_q(z_+)\ge0$ and $z_\pm=(x_1^\pm,x_2^\pm)$, $|x_2^+-x_2^-|\le|x_1^+-x_1^-|$.
Thus $W_p$ is determined by the functions $W_q$, $q>p$. If this recursion is carried out only for $p=1,1-\frac1K,1-\frac2K,\dots$, then after $K+\lceil Q-1\rceil$ steps
all values of $U$ are known up to an error $Q(Q-1)/K$, uniformly on the whole domain. In particular strategies with at most $N$ nested jumps over $x_4=Qx_5$ give
$U(\cdot,Q)$ up to $Q(Q-1)/(N-\lceil Q-1\rceil)$, for every $N>\lceil Q-1\rceil$.
\end{theorem*}
For multipliers $\pm1$ the recursion can be carried out on a finite lattice of mesh $K^{-2}$: finitely many arithmetic operations give all values of $U$ with an error
$(2Q^2+5)/K$, $K\ge10Q$. This describes $\mathbf B_Q$ completely by a recursion in one parameter; it is not a closed formula; by the theorem above $\mathbf B_Q$ is not given by finitely many formulas of the kind named there.

\begin{theorem*}[the constant $C(Q)$ for every fixed $Q$]
Let $Q>1$, let $w_K(c)$ be the value at $x_1=0$, $x_2=-c$ of the approximation of $U(\cdot,Q)$ given by the recursion after $K+\lceil Q-1\rceil$ steps,
and let $C_K$ be the largest number such that $w_K>0$ on $[0,C_K)$. Then
\[C_K\le C(Q)\le C_K+4\,C(Q)\Bigl(\frac{7Q(Q-1)}K\Bigr)^{1/2}.\]
This follows from the bound $U(0,-c,Q)\ge\frac{(C(Q)-c)^2}{112\,C(Q)^2}$ for $0\le c\le C(Q)$. For multipliers $\pm1$ the same is true, with $7Q(Q-1)$ replaced by
$7(2Q^2+5)$ and an additional error $K^{-2}$, if the recursion is carried out on a finite lattice of mesh $K^{-2}$, $K\ge10Q$; then only finitely many arithmetic
operations are needed. Moreover $C(Q)/Q$ is nondecreasing, and $0\le C(Q')-C(Q)\le4C(Q')\bigl(7(Q'-Q)\bigr)^{1/2}$ for $Q<Q'$.
\end{theorem*}
Not proved: a list of the pieces of $\mathbf B_Q$ in their order, and a closed formula for $C(Q)$.
```
