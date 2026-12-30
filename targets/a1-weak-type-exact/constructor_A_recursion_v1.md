Curated by Paata Ivanisvili

# N027 (b): 𝐁_Q for dyadic intervals by an exact recursion in the slope p (constructor A, supplement)

**Status: complete version, 29 December 2026, 8:38 PM PT.** Supplement to `constructor_A.md` (called [A]; frozen). Notation of [A], Sections 1–3. Marks: PROVED / NUMERICAL.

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

We do not claim a rate for C_K → C(Q): it depends on how fast U(0,−c,Q) tends to 0 for c ↑ C(Q).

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

The minimum is 0 up to rounding. For Q = 2 and Q = 4 the largest value is Q(Q−1)/K, so in these computations the order 1/K and the constant in (c) are sharp; it is attained on the diagonal behind C(Q), where g = 0. The lower recursion is much more accurate than the bound: for Q = 2 and K = 80 it is below the independent grid iteration of (2.4) of [A] by 0.0002–0.0031 at the six points of the log (diagonal, 0.675 ≤ b ≤ 3.975), and the upper recursion is above it by 0.0009–0.013.

**6.2. The pieces for fixed Q** (`grid_levels.c`, `pieces.py`; Q = 2 with mesh 0.015 and 160 levels, Q = 1.2 with mesh 0.01). On a line a = const the function b ↦ g(a,b), b ≥ a, consists of curved pieces, where the best move is a jump, and affine pieces between them. For Q = 2, a = 1.5:

| piece | b | best jump |
|---|---|---|
| S | 1.57–1.65 | b fixed, a₊ = 1.22–1.25, a₋ > b |
| J₁ | 1.84–2.37 | a fixed, b₊ = 0.70–1.26 < a |
| two small pieces | 2.43–2.48, 2.55–2.60 | a fixed, b₊ ≈ 1.41 and b₊ = 1.60–1.64 (in S) |
| J₂ | 2.69–3.31 | a fixed, b₊ = 1.88–2.31 (in J₁) |
| small piece | 3.44–3.46 | a fixed, b₊ ≈ 2.55 |
| J₃ | 3.51–4.49 | a fixed, b₊ = 2.70–3.29 (in J₂) |

In all computed cases the targets b₊ of a curved piece lie in an earlier curved piece or in {b₊ < a}, as they must by Lemma 14 (applied on the line a = const); b₊ increases with b on J₁, J₂, …; and J_{k+1} is mapped into J_k. The other lines and Q = 1.2 show the same pattern. The number of pieces depends on a and tends to ∞ for a → 0 (Theorem 9 of [A]).

**6.3. Below the top** (`lines.py`, Q = 2). At the points of {0 < a < b} where W_p > g−pQ, W_p is affine in a or affine in b; at 2–22 % of them (depending on p) it is affine only in b. The contact sets {W_p = g−pQ} are, up to a few grid points, of the form {a ≤ α_p(b)} for a < b, where α_p(b) = b for b ≤ b₀(p) and α_p decreases for b ≥ b₀(p). The mixed difference of g is ≥ 0 except in 54 of 93 025 cells, all near the corner a = b = C(Q), where the grid is too coarse; so we make no claim about |ε_J| ≤ 1 versus ±1 for d = 1.

## 7. What is and what is not proved

PROVED, for every Q > 1 (and every d): an exact recursion that generates 𝐁_Q in the order of decreasing slope p = ∂U/∂s, from below and from above; K+⌈Q−1⌉ steps give all values U(z,s) with error ≤ Q(Q−1)/K, uniformly; each step is one supremum over jumps and one least concave majorant of a function of two variables. At every point the optimal move is given as a maximizer over data that belong to higher levels (Proposition 13); curved pieces are mapped into curved pieces (Lemma 14); N nested jumps give the value up to Q(Q−1)/(N−⌈Q−1⌉) (Corollary 12).

NOT proved:
1. A list or a labelling of the pieces, their number for given a, and their end points; Section 6.2 is numerical. By Theorem 9 of [A] such a list is infinite for every Q > 1.
2. A rate for the constant C(Q). The recursion from below gives C_K ≤ C(Q) with C_K → C(Q); the recursion from above gives no upper bound for C(Q), because W^+_K > 0 on the whole diagonal.
3. The steps are operations with functions, not with numbers. The z-discretization in `level_recursion.c` is not covered by the error bound (5), which holds on the lattice only relative to the lattice problem.

*Remark (lattice; this is what 6.1 tests).* Let d = 1, and let 𝔉_η be defined like 𝔉, but for functions on the points of a lattice of mesh η in a square [0,B]², with P, P₊, P₋ and all segments on lattice points of coordinate lines. Let W be its least element, and W_p := W₀−pQ for p < 0. Then W satisfies (3) for all p < q ≤ 1, and 3.1, 3.2 and 3.4 remain valid word for word with W₀ in place of U(·,Q): they use only (i)–(iii), the minimality of W and the formula for p ≤ 0. So the lower and the upper recursion on the lattice enclose W₀, with the same bounds.

*Known and new.* Iterating the main inequality from the obstacle (value iteration) is a standard procedure and converges pointwise (see for example A. Osękowski, *Survey article: Bellman function method and sharp inequalities for martingales*, Rocky Mountain J. Math. 43 (2013)). For the class \* Theorem 3 of [A] gives more: there the recursion becomes (2.1). The reduction to one ordering parameter p, the two-sided error bound Q(Q−1)/K and Corollary 12 are new as far as I can tell; one web query on 29 December 2026 found nothing of this kind.

## 8. Proposed text for the sheet (LaTeX)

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
This describes $\mathbf B_Q$ completely by a recursion in one parameter; it is not a closed formula; by the theorem above $\mathbf B_Q$ is not given by finitely many formulas of the kind named there.
Not proved: a list of the pieces of $\mathbf B_Q$ in their order, and a rate of convergence for the constant $C(Q)$.
```
