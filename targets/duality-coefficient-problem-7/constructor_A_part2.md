Curated by Paata Ivanisvili

# N141 / N142, constructor A, part 2: spaces without a martingale property between Z and ℓ²

Supplement to constructor_A.md (which is frozen). Written 29 December 2026, 22:10 PT. Question of the coordinator: is there a body K for which NO norm N between the dual norm and the ℓ²-norm has a non-trivial martingale property (so that Theorem E of the report says nothing)?
**Answer: yes (Theorem H). But in this example the coefficient problem is solvable, for another reason.** Status of the general question FD-Q3: open.

## 1. Theorem H

Let n ≥ 1 and let T_n be the set of all finite sequences v = (σ_0,…,σ_{k−1}) of signs with 0 ≤ k < n (the nodes of a binary tree; |T_n| = 2^n − 1). A branch β = (σ_0,…,σ_{n−1}) ∈ {±1}^n visits the nodes v_k(β) = (σ_0,…,σ_{k−1}), 0 ≤ k < n. For f ∈ R^{T_n} let
  S_k(f,β) = Σ_{j<k}σ_jf(v_j(β)), 0 ≤ k ≤ n,   K_n = {f ∈ R^{T_n}: |f| ≤ 1, |S_k(f,β)| ≤ 1 for all β and all k ≤ n}.
(|·| is the Euclidean norm. S_n(f,·) = Σ_vf(v)h_v, where h_v is the Haar function with the values ±1 on its support. So K_n is the unit ball of L^∞ ∩ ℓ² for the coefficients of dyadic martingales.) Let ‖y‖ = max_{f∈K_n}Σ_vy_vf(v) be the dual norm.

**Theorem H.** (i) d(K_n) ≥ ¼. (ii) L(K_n) ≤ 1 + 2^{1/2}. (iii) Let 0 ≤ θ < 1, A ≥ 1, and let N be a seminorm on R^{T_n} with ‖y‖ ≤ N(y) ≤ A‖y‖^{1−θ}|y|^θ for all y. Then β_+(N) ≥ cA^{-1}n^{(1−θ)/2} and γ(N) ≤ 16A²n^{−(1−θ)}, with an absolute constant c > 0
(β_+, γ as in Section 4.2 of the report). In particular the complex interpolation spaces between ‖·‖ and ℓ² have unbounded constants β_+ and 1/γ for every θ < 1, and so has the norm ‖·‖ itself.

*Proof.* (i) Let b ≥ 0, |b| = 1, and let ε_v be independent random signs. Let f(v) = ε_vb_v if |Σ_{i<j}σ_iε_{v_i}b_{v_i}| ≤ 2 for all j ≤ |v|, where v = (σ_0,σ_1,…) and v_i = (σ_0,…,σ_{i−1}); otherwise f(v) = 0. Then |S_k(f,β)| ≤ 2 + 1 for all β, k, because the sum is
stopped as soon as its modulus exceeds 2; and |f| ≤ 1. So f/3 ∈ K_n. For fixed v Kolmogorov's inequality gives P(f(v) = 0, b_v ≠ 0) ≤ ¼Σ_{i<|v|}b_{v_i}² ≤ ¼. So E Σb_v|f(v)| ≥ ¾, and some f/3 ∈ K_n has Σb_v|f(v)|/3 ≥ ¼.

(ii) Let a ≥ 0, |a| = 1. For a node v let A(v) = (Σa_w²)^{1/2}, the sum over all nodes w that begin with v (A = 0 beyond the last level), and B(v) = 2^{1/2}A(v); let L = 1 + 2^{1/2}. We define f(v) = ±a_v and the partial sums M(v) = S_{|v|} at the node v, starting with M = 0 at the root, such that
|M(v)| ≤ L − B(v) for all v. At the root this holds. Suppose it holds at v, let a = a_v, and let B_1 ≤ B_2 be the values of B at the two successors of v. By definition B(v)² = 2a² + B_1² + B_2² ≥ 2(a² + B_1²) ≥ (a + B_1)², so |M(v)| + a ≤ L − B_1. Choose the sign of f(v) such that the
successor with B_1 gets a value of modulus |M(v)| + a; then the other one gets a value of modulus ||M(v)| − a| ≤ max(|M(v)|,a). We have |M(v)| ≤ L − B(v) ≤ L − B_2, and a ≤ L − B_2, because a ≤ 1 and B_2 ≤ 2^{1/2}. So the induction works, all partial sums are bounded by L, and f ∈ LK_n, |f(v)| = a_v.

(iii) Let σ_0,…,σ_{n−1} be independent random signs, v_k = (σ_0,…,σ_{k−1}), d_k = σ_ke_{v_k}. This is a martingale difference sequence, since v_k depends on σ_0,…,σ_{k−1} only. For f ∈ K_n we have ⟨Σd_k,f⟩ = S_n(f,β); so ‖Σd_k‖ ≤ 1, |Σd_k| = n^{1/2} and N(Σd_k) ≤ An^{θ/2}. If ε_k are independent
random signs, then for every fixed branch Lemma 1 of the report (with c = ¼, y the indicator function of the branch) gives E_εN(Σε_kd_k) ≥ E‖Σε_ke_{v_k}‖ ≥ n^{1/2}/512. Hence n^{1/2}/512 ≤ β_+(N)An^{θ/2}. Moreover N(d_k) ≥ ‖e_{v_k}‖ ≥ ¼ by (i), so γ(N)n/16 ≤ A²n^θ. ∎

*What this example shows.* 1. The space Z of Theorem H is not covered by Theorems A, E, F of the report; it is covered by an elementary "steering" argument: the signs are chosen one after another, from the root to the leaves, and the choice looks at the ℓ²-mass of a in the two subtrees. 2. The following statement, which would
give FD-Q3 at once, is FALSE under (B) and (D): "a martingale W with increments along the coordinate vectors and ‖W‖ ≤ 1 has E|W|² ≤ C". (Here ‖W‖ ≤ 1 and |W|² = n.) So a proof of FD-Q3 must use the freedom to choose the process, or the certificates for all sign vectors at the same time, and not
only one bounded martingale.

**Proposition H' (trees with vector-valued jumps).** (a) Let H be a real Hilbert space, u_v ∈ H for v ∈ T_n and Σ|u_v|² ≤ 1. There are signs ς_v with |Σ_{j<k}σ_jς_{v_j(β)}u_{v_j(β)}| ≤ 1 + 2^{1/2} for all branches β and all k ≤ n.
(b) Let ‖·‖_Y be a norm on R^d with ‖·‖_Y ≤ |·|, and let K_{n,Y} be the set of all f: T_n → R^d with Σ_v|f(v)|² ≤ 1 and ‖Σ_{j<k}σ_jf(v_j(β))‖_Y ≤ 1 for all β, k ≤ n (coordinates f(v)_i). Then d(K_{n,Y}) ≥ ¼ and L(K_{n,Y}) ≤ 1 + 2^{1/2}, for all n, d and Y.
*Proof.* (a) Let A(v)² be the sum of |u_w|² over the nodes w that begin with v, B = 2^{1/2}A, L = 1 + 2^{1/2}. We keep |M(v)| ≤ L − B(v) for the partial sums M(v). Let a = |u_v|, B_1 ≤ B_2 the values of B at the successors, and θ = ±1 with θ⟨M(v),u_v⟩ ≥ 0. Choose ς_v such that the successor with B_1 gets M(v) + θu_v
and the other one M(v) − θu_v. As in (ii) |M(v)| + a ≤ L − B_1. Moreover |M(v) − θu_v|² ≤ |M(v)|² + a² ≤ (L−B)² + a², B = B(v), and since B² − B_2² ≥ 2a² and B + B_2 ≤ 2·2^{1/2},
  (L−B_2)² − (L−B)² = (B−B_2)(2L−B−B_2) ≥ 2a²(2L/(B+B_2) − 1) ≥ 2a²((1+2^{1/2})/2^{1/2} − 1) = 2^{1/2}a² ≥ a².
(b) L: apply (a) to u_v = (a_{v,i})_i ∈ R^d; f(v) = ς_vu_v has |f(v)_i| = a_{v,i}. d: as in (i), with independent signs ε_{v,i} and Kolmogorov's inequality in R^d (Euclidean norm). ∎

So all spaces "L^∞(dyadic martingales with values in Y) ∩ ℓ²" are large, whatever Y is; a tree structure alone, scalar or vector-valued, does not lead to a counterexample. The reason is visible in the proof: to force growth by a at a node, the mass must be prepared in both subtrees.

## 2. A convex function with uniform curvature at one point

Let ‖y‖ = ‖Σy_jx_j‖ on R^m, assume (B) and (D_c), let c_1 = c²/41 (Lemma 1), T = 4/c_1, Δ = {p ∈ [0,1]^m: Σp_j = 1}, G_p = Σp_j^{1/2}g_je_j, and W_p(y) = E‖y + TG_p‖.

**Lemma I.** For every y with ‖y‖ ≤ 1 there is p ∈ Δ such that V = W_p, a convex function with the Lipschitz constant 1 for ‖·‖ and ‖·‖ ≤ V ≤ ‖·‖ + T, satisfies
  liminf_{s↓0}s^{-1}(E V(y + s^{1/2}ge_j) − V(y)) ≥ T^{-2} for ALL j ≤ m   (g a standard normal variable).
(If the second derivative of V in the direction e_j exists at y, this says ∂_j²V(y) ≥ 2T^{-2}.)

*Proof.* The bounds for V follow from Jensen's inequality and from E‖G_p‖ ≤ (E|G_p|²)^{1/2} = 1. Let p minimize the continuous function p ↦ W_p(y) on Δ. Fix j and let R = T s^{1/2}ge_j with g independent of G_p, φ_s(t) = E‖y + tG_p + R‖; φ_s is convex in t ≥ 0, φ_s(0) ≤ 1 + Ts^{1/2}, and by Lemma 1
φ_s(t) ≥ tc_1 − 1. With t = T(1−s)^{1/2} convexity gives
  φ_s(T) − φ_s(t) ≥ (T−t)(φ_s(t) − φ_s(0))/t ≥ (T−t)(tc_1 − 2 − Ts^{1/2})/t = s(1 + o(1)) (s ↓ 0),
since T − t = Ts/2 + O(s²) and Tc_1 − 2 = 2. But φ_s(t) = W_q(y) with q = (1−s)p + se_j ∈ Δ, so φ_s(t) ≥ W_p(y) = V(y); and φ_s(T) = E V(y+R). So E V(y + Ts^{1/2}ge_j) − V(y) ≥ s(1+o(1)); replace s by s/T². ∎

*Meaning.* Bang's method in the form of the sheet (item (ix), Step 1) needs one convex Lipschitz function V with quadratic gain in all directions x_j at the sign vector s that maximizes V(Σs_ja_jx_j). Lemma I gives such a function for every single point y, for EVERY body with (B), (D), but the function depends on y.
Solving FD-Q3 in this way means to find a pure equilibrium: s maximizes W_p(y_s), y_s = Σs_ja_je_j, for the p that minimizes W_p(y_s). The minimax theorem gives only a mixture of maximizers s, and this is the dual condition again.

## 3. Bodies with d(K) close to 1: the role of continuity

**Proposition J.** Let K ⊂ B_2^m, 0 < δ < 1, and suppose that for every b ∈ [0,∞)^m there is v(b) ∈ |b|K such that e_j(b) = ||v_j(b)| − b_j| satisfies |e(b)| ≤ δ|b| and b ↦ e(b) is continuous. Then L(K) ≤ 1/(1−δ).
*Proof.* Let a ≥ 0, |a| = 1. The map b ↦ a + e(b) sends the compact convex set {b ∈ [0,∞)^m: |b| ≤ 1/(1−δ)} continuously into itself, since |a + e(b)| ≤ 1 + δ|b|. For a fixed point b (Brouwer) |v_j(b)| ≥ b_j − e_j(b) = a_j for all j, and v(b) ∈ (1−δ)^{-1}K. ∎

If d(K) ≥ 1−ε, vectors v(b) with |e(b)| ≤ (2ε)^{1/2}|b| always exist (sheet of N141, proof of (x), Step 1). So for d(K) close to 1 the only obstacle to FD-Q3 is that e(b) may be discontinuous. It has to be discontinuous where the signs of v(b) change: near such points b the body contains v(b) for
several sign patterns, and convex combinations of these lose the main term.

## 4. Where a counterexample could be (assessment, NOT proved)

1. *The smallest open case is d(K) ≥ 1−ε with a small fixed ε.* There one can compare with a game: every correction of a set B of failing indices costs μ(B)^{1/2} (μ(B) = Σ_Ba_j²) and allows an opponent to add a vector h with |h|² ≤ 2εμ(B); the solver may choose the sign of h. If the opponent knows the whole present state,
   he can keep a failing index forever once ln ln m ≥ Cε^{−1/2}: his profile is Σ{a_j²: |F_j| < (1−zε^{1/2})a_j} ≈ exp(−e^{cz}). This agrees with the upper bound in the paper (ln ln m times ε^{1/2}), so that bound seems to be the limit of all methods that treat K as an opponent who sees the state. (Heuristic.)
2. *In a body the vector h depends on b only*, not on the state. A proof of FD-Q3 has to use this; a counterexample has to encode the state in the failing set itself. A count of information does not exclude it: a failing index in a set of mass τ carries ln(1/τ) units of information, and a new target near the edge costs at most as much.
   Rules in which h is a linear function of b are excluded, since then K contains the linear image of a cube and Bang's lemma applies.
3. *What a counterexample cannot be:* a space as in Theorems A, E, F, G and Corollaries 1–3; L^∞(Y) ∩ ℓ² for dyadic martingales with values in any normed space Y with ‖·‖_Y ≤ |·| (Theorem H, Proposition H'); a body for which the functions v(b) can be chosen as in Proposition J.
4. *Projective tensor products.* For the threefold product ℓ²⊗̂ℓ²⊗̂ℓ² with a generic system (a random orthonormal basis of R^{n³}, normalized) (B) and (D) hold, but there the slabs {|v_j| < a_j/Λ} are in general position and should not cover K; one needs a special system. By Proposition H' a tree with
   vector-valued jumps is not enough; the certificates would have to overlap in a way that is not tree-like, and still leave (D) intact.

## 5. Literature

Theorem H: the example (bounded dyadic martingales whose jumps along a branch add up) is the standard one for the failure of the UMD property of L^∞ and L¹; its use for (B), (D) and the statement (ii) are new as far as we can tell (no separate search was made). Lemma I and Proposition J: new as far as we can tell, elementary.
