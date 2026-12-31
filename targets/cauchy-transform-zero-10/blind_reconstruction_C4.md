Curated by Paata Ivanisvili

# N054, point charges only (part C4): blind reconstruction

Input: `blind_inputs/n054_C4.md`, md5 5a4c53617e62f303f753e9a133bc516b, opened at 4:29 PM PT, 30 December 2026. Skeleton: 4:39 PM PT. Level 1.
Not opened: `targets/cauchy-transform-zero-*`, the folders `n054_*_audit_version`, `n054_NB_*`, `n054_C2P_*`, `n054_C4_audit_*`, `briefs/N054_ATOMS_BRIEF.md`, `blind_inputs/n054_NB*`, `blind_inputs/n054_C2P*`, `panels`. Prior knowledge: my own part 1c of N054 (measures without atoms); its proofs are not used here.

| question | verdict |
|---|---|
| Question 1 (is EQ Borel?) | ANSWERED WITH PROOF, level 1: NO, EQ is not a Borel set |
| Question 2 (exact complexity) | ANSWERED WITH PROOF, level 1: EQ is complete analytic (Σ¹₁-complete) |
| Question 3 (bounded, real, isolated, real charges) | ANSWERED WITH PROOF, level 1: no change, this set EQ_0 is complete analytic, too |

## 0. Results and conventions

EQ_0 := set of the bounded sequences X = (x_j) of pairwise different *real* numbers, each x_j isolated in {x_l : l ≥ 1}, for which there are *real* m_j ≠ 0, Σ|m_j| < ∞, with the equations of the statement. So EQ_0 ⊂ EQ.

**Theorem.** *EQ and EQ_0 are analytic (Σ¹₁), and there is one continuous map f from the space Tr of trees on ℕ = {1,2,…} to ℝ^ℕ with: T has an infinite branch ⟹ f(T) ∈ EQ_0; T has no infinite branch ⟹ f(T) ∉ EQ. Hence EQ and EQ_0 are complete analytic. In particular they are not Borel (and not coanalytic).*

If x_j is isolated in {x_l}, the limit in the statement is the absolutely convergent sum Σ_{l≠j}m_l/(x_j−x_l), because |x_j−x_l| ≥ δ_j > 0 for l ≠ j. For a set X of isolated points and m ∈ ℓ¹(X) we call Σ_{y∈X,y≠x}m_y/(x−y) the *field* of m at x ∈ X; m is an *equilibrium* on X if its field is 0 at every x ∈ X.

## 1. EQ and EQ_0 are analytic

For j ≥ 1, r > 0 put S_{j,r}(X,m) = Σ_{l:|x_l−x_j|>r}m_l/(x_j−x_l) on ℂ^ℕ×ℓ¹. The sum converges absolutely (terms ≤ |m_l|/r), and it is a pointwise limit of finite sums of Borel functions, so S_{j,r} is Borel. For fixed (X,m) the function r ↦ S_{j,r} is right-continuous (dominated convergence: for r ↓ r_0 the sets {|x_l−x_j| > r} increase to {|x_l−x_j| > r_0}). So lim_{r→0}S_{j,r} = 0 is equivalent to: for every rational ε > 0 there is a rational δ > 0 with |S_{j,r}| ≤ ε for all rational r ∈ (0,δ). Hence
 𝓑 = {(X,m) : x_i ≠ x_j (i ≠ j), m_j ≠ 0 and lim_{r→0}S_{j,r}(X,m) = 0 for all j}
is a Borel set in the Polish space ℂ^ℕ×ℓ¹, and EQ is its projection to ℂ^ℕ. The conditions "bounded", "x_j ∈ ℝ", "x_j isolated in {x_l}", "m_j ∈ ℝ" are Borel, too. So EQ and EQ_0 are analytic. ∎

## 2. The points

*Notation.* ℕ^{<ℕ} = finite sequences of positive integers, ∅ = the empty one; s^n = s followed by n; t ⊇ s: t extends s (t = s allowed); |s| = length, ‖s‖ = sum of the entries, so ‖s‖ ≥ |s|. A *tree* is a subset of ℕ^{<ℕ} closed under initial segments.

*Definition of the points.* d_∅ = 1, p_∅ = 0. If p_s, d_s are defined, put q_s = p_s+4d_s and for n ≥ 1
 r_{s^n} = 2^{−n}d_s/100, σ_{s^n} = 8^{−‖s^n‖}/1000, d_{s^n} = σ_{s^n}r_{s^n}, p_{s^n} = q_s+r_{s^n}.
 P_s = {p_s, p_s+3d_s} (the pair of the node s), J_s = [p_s, p_s+5d_s].
So the pairs of the children of s converge to q_s for n → ∞, and q_s is not one of our points. (Model: charges 12, −3, 4 at 0, 3, 4 are in equilibrium.)

*Sums.* There are 2^{N−1} sequences t with ‖t‖ = N ≥ 1. So Σ_{t≠∅}8^{−‖t‖} = Σ_{N≥1}2^{N−1}8^{−N} = 1/6, and for every u
 (2.1) Σ_{t⊋u}σ_t = 8^{−‖u‖}/6000, Σ_{n≥1}σ_{u^n} = 8^{−‖u‖}/7000.

*Distances.* 5d_{s^n} ≤ r_{s^n}/1000 and r_{s^n} ≤ d_s/200. Hence:
 (G1) J_{s^n} ⊂ [q_s, q_s+d_s/100] ⊂ J_s. By induction J_t ⊂ J_s for t ⊇ s.
 (G2) For n ≠ n′: dist(J_{s^n},J_{s^n′}) ≥ ⅓max(r_{s^n},r_{s^n′}). *Proof:* let n < n′. Then J_{s^n} lies to the right of q_s+r_{s^n}, and J_{s^n′} ⊂ [q_s, q_s+1.001·r_{s^n′}] ⊂ [q_s, q_s+0.501·r_{s^n}].
 (G3) Let s ≠ ∅ and let u not extend s. Then dist(J_s,P_u) ≥ r_s/3. *Proof:* let w be the longest common initial segment of s and u; w ≠ s, so s ⊇ w^k for some k, and J_s ⊂ J_{w^k} ⊂ [q_w,∞). Since d_t ≤ r_t and r_{t^n} ≤ d_t, r does not increase when a sequence is extended, so r_s ≤ r_{w^k} ≤ d_w. If u = w, then P_u ⊂ (−∞,q_w−d_w], and the distance is ≥ d_w ≥ r_s. If u ≠ w, then u ⊇ w^k′ with k′ ≠ k, P_u ⊂ J_{w^k′}, and (G2) gives ≥ r_{w^k}/3 ≥ r_s/3.
So the pairs P_t, t ∈ ℕ^{<ℕ}, are pairwise disjoint, and J_s∩P_u ≠ ∅ only if u ⊇ s. The point set X* = ∪_tP_t lies in J_∅ = [0,5], and *each point of X* is isolated in X**: a point x ∈ P_t has distance 3d_t from the other point of P_t, ≥ d_t from the P_u with u ⊋ t, and (for t ≠ ∅) ≥ r_t/3 from all others.

For a tree S and s ∈ S put X(S) = ∪_{t∈S}P_t and X_s(S) = ∪_{t∈S,t⊇s}P_t = X(S)∩J_s.

## 3. Trees without infinite branches carry only the zero solution

**Lemma 1.** *Let S be a tree without infinite branches, s ∈ S, m ∈ ℓ¹(X_s(S)) complex, e ≥ 0, and suppose that the field of m is bounded by e:* |Σ_{y∈X_s(S),y≠x}m_y/(x−y)| ≤ e *for all x ∈ X_s(S). Then* ‖m‖₁ ≤ 8d_se.

*Proof.* We show: if the statement (for all m, e) holds for all children s^n ∈ S of s, then it holds for s. This suffices: if the statement failed for some s ∈ S, it would fail for a child of s in S, for a child of that child, and so on, and S would have an infinite branch.
Let p = p_s, d = d_s, p′ = p+3d, A = |m_p|+|m_{p′}|. For s^n ∈ S let a_n be the ℓ¹-norm of m on X_{s^n}(S) (a_n = 0 if s^n ∉ S), and a = Σ_na_n. *Here a < ∞, since m ∈ ℓ¹.*
(i) *The children.* Let s^n ∈ S, x ∈ X_{s^n}(S). By (G1) |x−p| ≥ 4d ≥ d, |x−p′| ≥ d, and by (G2) the points of X_{s^n′}(S), n′ ≠ n, have distance ≥ r_{s^n}/3 from x. So the field at x of the restriction of m to X_{s^n}(S) is at most e+A/d+3a/r_{s^n}. By assumption, and as r_{s^n} ≤ d,
 a_n ≤ 8d_{s^n}(e+A/d+3a/r_{s^n}) = 8σ_{s^n}(r_{s^n}e+r_{s^n}A/d+3a) ≤ 8σ_{s^n}(de+A+3a).
Sum over n; by (2.1) 8Σ_nσ_{s^n} ≤ 8/7000 ≤ 1/100. So a ≤ (de+A+3a)/100, and since a < ∞, a ≤ (de+A)/97.
(ii) *The pair.* All points of the children have distance ≥ 4d from p and ≥ d from p′. The bound for the field at p and at p′ gives
 |m_{p′}|/(3d) ≤ e+a/(4d), |m_p|/(3d) ≤ e+a/d,
so A ≤ 6de+(15/4)a ≤ 6de+(de+A)/25, i.e. A ≤ (151/24)de ≤ 6.3de, and a ≤ 7.3de/97 ≤ 0.1de. Together ‖m‖₁ = A+a ≤ 8de. (If s has no children in S, then a = 0, and only (ii) is needed.) ∎

**Corollary 2.** *If T has no infinite branch, then m = 0 is the only (complex) equilibrium in ℓ¹(X(T)).* (Lemma 1 with s = ∅, e = 0.)

*Remark.* The absorption of 3a/100 uses Σ|m_j| < ∞. This is where the condition of the statement enters.

## 4. Trees with an infinite branch: finite equilibria and their decay

Let T be a tree with an infinite branch, β_0 = ∅ ⊂ β_1 ⊂ β_2 ⊂ … in T, |β_k| = k. Let t_1, t_2, … be an enumeration of T, and let T_n consist of β_0,…,β_n and of all initial segments t of t_1,…,t_n with t ⊉ β_{n+1}. T_n is a finite tree, T_n ⊂ T_{n+1}, and ∪T_n = T (t ⊉ β_{n+1} as soon as n ≥ |t|). Put
 z_n = p_{β_{n+1}}, X_n = X(T_n)∪{z_n} ⊂ X(T).
|X_n| = 2|T_n|+1 is odd, so the real antisymmetric matrix (1/(x−y))_{x,y∈X_n} (zero diagonal) is singular: *there is a real equilibrium m = m^{(n)} ≠ 0 on X_n.* Notation for fixed n: 𝒯 = Σ_{X_n}|m_x|; N_k = |m_{p}|+|m_{p′}| for P_{β_k} = {p,p′}, 0 ≤ k ≤ n; N_{n+1} = |m_{z_n}|.

**4.1. Off the branch.** *Let t ∈ T_n be no initial segment of the branch, a_t = ℓ¹-norm of m on X_n∩J_t. Then a_t ≤ 24σ_t𝒯.*
Proof: z_n ∉ J_t, since β_{n+1} ⊉ t; so X_n∩J_t = X_t(T_n). As m is an equilibrium on X_n, its restriction to X_t(T_n) has at x the field −Σ_{y∈X_n∖J_t}m_y/(x−y), which is at most 3𝒯/r_t by (G3). Lemma 1 for the finite tree T_n gives a_t ≤ 8d_t·3𝒯/r_t. ∎
For 0 ≤ i ≤ n+1 let O_i be the sum of the a_t over all t ∈ T_n off the branch whose parent is some β_k with k ≥ i. By (2.1) and ‖β_i‖ ≥ i,
 (4.1) O_i ≤ 24𝒯·8^{−i}/6000 = 8^{−i}𝒯/250,
and the ℓ¹-norm of m on X_n∩J_{β_i} is Σ_{k≥i}N_k+O_i. In particular 𝒯 = Σ_{k=0}^{n+1}N_k+O_0 ≤ Σ_kN_k+𝒯/250.

**4.2. The pair equations.** Let 0 ≤ i ≤ n, P_{β_i} = {p,p′}, d = d_{β_i}, R = X_n∩J_{β_i}∖P_{β_i}, M* = Σ_{y∈R}m_y, B* = Σ_{y∈R}|m_y| = Σ_{k>i}N_k+O_i, and let D be the field on J_{β_i} of the charges in X_n∖J_{β_i}: D = 0 for i = 0, |D| ≤ 3𝒯/r_{β_i} for i ≥ 1. By (G1) y−p′ ∈ [d,1.01d] and y−p ∈ [4d,4.01d] for y ∈ R, so |1/(p′−y)+1/d| ≤ 0.01/d, |1/(p−y)+1/(4d)| ≤ 0.001/d. The equations at p′ and p are
 m_p/(3d)+Σ_Rm_y/(p′−y)+D(p′) = 0, −m_{p′}/(3d)+Σ_Rm_y/(p−y)+D(p) = 0;
 (4.2) |m_p−3M*| ≤ 0.03B*+E_i, |m_{p′}+¾M*| ≤ 0.003B*+E_i, E_i := 3d·sup|D| ≤ 9σ_{β_i}𝒯 ≤ 0.009·8^{−i}𝒯 (E_0 = 0).

**4.3. Lemma 3 (decay along the branch).** *For every n: N_k ≤ 2^{−k}N_0 for 0 ≤ k ≤ n+1, N_0 > 0, and a_t ≤ 49σ_tN_0 for all t ∈ T_n off the branch.*
*Proof.* Choose j ∈ {0,…,n+1} such that 2^jN_j is the maximum of the numbers 2^kN_k. Then
 (4.3) N_k ≤ 2^{j−k}N_j for all k, Σ_kN_k ≤ 2^{j+1}N_j, 𝒯 ≤ (250/249)·2^{j+1}N_j ≤ 2.01·2^jN_j;
in particular N_j > 0. We show j = 0. *Suppose j ≥ 1.*
*Errors.* By (4.1), (4.2), (4.3) and 2^j8^{−j} = 4^{−j} ≤ 1/4, 2^j8^{−(j−1)} = 8·4^{−j} (≤ 2, and ≤ 1/2 if j ≥ 2):
 O_j ≤ 0.0021N_j, O_{j−1} ≤ 0.017N_j, E_j ≤ 0.0046N_j (if j ≤ n), E_{j−1} ≤ 0.0091N_j (E_0 = 0 if j = 1).
*The net charge M_j := Σ_{X_n∩J_{β_j}}m_y satisfies |M_j| ≥ 0.78N_j.* If j = n+1, then X_n∩J_{β_j} = {z_n} and |M_j| = N_j. If j ≤ n, use (4.2) with i = j. By (4.3) B* = Σ_{k>j}N_k+O_j ≤ 1.0021N_j, so |m_p−3M*| ≤ 0.035N_j, |m_{p′}+¾M*| ≤ 0.008N_j. Hence N_j = |m_p|+|m_{p′}| ≤ (15/4)|M*|+0.043N_j, |M*| ≥ 0.255N_j, and M_j = m_p+m_{p′}+M* gives |M_j| ≥ (13/4)|M*|−0.043N_j ≥ 0.78N_j.
*One level higher.* Use (4.2) with i = j−1 ≤ n. Here R consists of X_n∩J_{β_j} and of the off-branch children of β_{j−1}, so |M*| ≥ |M_j|−O_{j−1} ≥ 0.763N_j, and B* = Σ_{k≥j}N_k+O_{j−1} ≤ 2.017N_j. So
 N_{j−1} ≥ |m_p| ≥ 3·0.763N_j−0.03·2.017N_j−0.0091N_j ≥ 2.2N_j.
This contradicts N_{j−1} ≤ 2N_j in (4.3). So j = 0; the last assertion is 4.1 with 𝒯 ≤ 2.01N_0. ∎

**4.4. The limit.** Normalize m^{(n)} by N_0 = 1, and put m^{(n)}_x = 0 for x ∈ X(T)∖X_n. By Lemma 3 |m^{(n)}_x| ≤ G(x) for all n and x ∈ X(T), where
 G = 2^{−k} on P_{β_k}, G = 49σ_t on P_t for t ∈ T off the branch; Σ_{X(T)}G ≤ 4+98/6000 < ∞.
(The point z_n ∈ P_{β_{n+1}} carries |m_{z_n}| = N_{n+1} ≤ 2^{−(n+1)}.) Pass to a subsequence with m^{(n)}_x → m_x for every x ∈ X(T). Then m is real, |m| ≤ G, m ∈ ℓ¹(X(T)), and |m_x|+|m_{x′}| = 1 for P_∅ = {x,x′}, so m ≠ 0. *m is an equilibrium on X(T):* let x ∈ X(T) and δ_x = dist(x,X(T)∖{x}) > 0. For large n x ∈ X(T_n), so 0 = Σ_{y≠x}m^{(n)}_y/(x−y), with terms ≤ G(y)/δ_x; dominated convergence gives Σ_{y≠x}m_y/(x−y) = 0.

**4.5. Lemma 4 (no charge vanishes).** *m_x ≠ 0 for every x ∈ X(T).*
*Proof.* Let x ≠ y, z ∉ {x,y}. From 1/((z−x)(z−y)) = (1/(x−y))·(1/(z−x)−1/(z−y)) we get for the finite equilibrium m^{(n)} and z ∈ ℂ∖X_n
 (Σ_xm^{(n)}_x/(z−x))² = Σ_x(m^{(n)}_x)²/(z−x)²+2Σ_x[m^{(n)}_x/(z−x)]·[Σ_{y≠x}m^{(n)}_y/(x−y)] = Σ_x(m^{(n)}_x)²/(z−x)².
Suppose m_{x_0} = 0 for some x_0 ∈ X(T). Let δ = δ_{x_0} and 0 < |z−x_0| < δ/2. Then |z−x| ≥ min(|z−x_0|,δ/2) > 0 for all x ∈ X(T), so by dominated convergence (majorants G and G²) the identity passes to the limit:
 (Σ_xm_x/(z−x))² = Σ_xm_x²/(z−x)².
Since m_{x_0} = 0, on both sides only x ≠ x_0 occur, |z−x| ≥ δ/2 for them, and we may let z → x_0:
 0 = (Σ_{x≠x_0}m_x/(x_0−x))² = Σ_{x≠x_0}m_x²/(x_0−x)²;
the first equality is the equation of m at x_0. All m_x and all points are real, so m_x = 0 for all x ≠ x_0, and m = 0: a contradiction. ∎

**Corollary 5.** *If T has an infinite branch, there are real numbers m_x ≠ 0 (x ∈ X(T)), Σ|m_x| < ∞, which form an equilibrium on X(T).*

## 5. Conclusion

*The map f.* For T ∈ Tr let T⁺ = {∅}∪{(1)^s : s ∈ T}∪{(n) : n ≥ 2}. This is an infinite tree, and it has an infinite branch if and only if T has one. Let u_1, u_2, … be a fixed enumeration of ℕ^{<ℕ}, let i_1 < i_2 < … be the indices i with u_i ∈ T⁺, and let f(T) ∈ ℝ^ℕ be the sequence
 p_{u_{i_1}}, p_{u_{i_1}}+3d_{u_{i_1}}, p_{u_{i_2}}, p_{u_{i_2}}+3d_{u_{i_2}}, …
that is, an enumeration of X(T⁺) without repetition. The first 2k terms of f(T) are determined by the finite set T⁺∩{u_1,…,u_{i_k}}, so they are locally constant functions of T: f is continuous on Tr (a closed subset of the power set of ℕ^{<ℕ}). f(T) is a bounded sequence of different real numbers, all isolated in their set (Section 2).
*Reduction.* If T has an infinite branch, f(T) ∈ EQ_0 ⊂ EQ by Corollary 5. If not, f(T) ∉ EQ by Corollary 2, since an equilibrium with charges ≠ 0 is not 0. So f^{-1}(EQ) = f^{-1}(EQ_0) = IF, the set of the trees with an infinite branch.
IF is complete analytic (Kechris, *Classical Descriptive Set Theory*, 27.1). EQ and EQ_0 are analytic by Section 1. So both are complete analytic. A complete analytic set is not Borel, and by Suslin's theorem not coanalytic. ∎ (Theorem)

## 6. Two remarks (not needed for the answers)

**6.1. Complex charges in Question 3 give the same set.** If all x_j are real and (m_j) are complex charges ≠ 0 as in the statement, then Re(e^{iθ}m_j) are real charges that satisfy the same equations, because the coefficients are real, and they are all ≠ 0 for all θ outside of a countable set.

**6.2. The accumulation at finite points is essential.** *EQ ∩ {X : |x_j| → ∞} is a Borel set.* Proof: for such X all points are isolated and L_X = {m ∈ ℓ¹ : Σ_{l≠j}m_l/(x_j−x_l) = 0 for all j} is a closed subspace of ℓ¹. By Baire's theorem in L_X, X ∈ EQ if and only if for every i there is m ∈ L_X with m_i ≠ 0 (otherwise L_X would be the union of the proper closed subspaces {m_i = 0}). The rows (1/(x_j−x_l))_{l≠j} lie in c_0, so L_X is weak* closed in ℓ¹ = (c_0)*. Let B be the closed unit ball of ℓ¹ with the weak* topology, a compact metrizable space. The sets {(X,m) : |x_j| → ∞, m ∈ L_X∩B, |m_i| ≥ 1/k} are Borel and have compact sections, so their projections π_{i,k} are Borel (Arsenin–Kunugui; Kechris, 18.18), and the set in question is ∩_i∪_kπ_{i,k} (intersected with the Borel set of the X with different points). ∎
In Sections 2–5 the rows do not lie in c_0: 1/(x−y) does not tend to 0 when y runs to a point q_s.

## 7. Self-check (4:42 PM PT)

**Used.** Definition of the sum at isolated points; dominated convergence; a real antisymmetric matrix of odd order is singular; IF is complete analytic (Kechris 27.1); Suslin's theorem. No result of the N054 project. (Remark 6.2 alone uses in addition Baire's theorem and the theorem of Arsenin and Kunugui.)
**Where the hypotheses enter.** Σ|m_j| < ∞: proof of Lemma 1 (absorption). Real points and charges: only in Lemma 4. "All m_j ≠ 0": in case (A) even the solutions with some zero charges are excluded, in case (B) Lemma 4 is needed.
**Points that a hostile reader should check first.** (G3); the induction in Lemma 1 (the constant 8 must not grow with the rank of the tree: it does not, because the external field acts on a child with the factor σ_{s^n}); the choice of j and the numbers in Lemma 3; the double limit in Lemma 4.
**Exact numerical test** (rational arithmetic, no rounding in the linear algebra; a check, not part of the proof). 25 random finite trees with up to 9 nodes: Σ|entries of the inverse matrix| ≤ 6.0001, Lemma 1 claims a norm ≤ 8; for chains of depth 2, 5, 8, 12 the same number is 6.00003 each time, so there is no growth with the depth. 25 random finite approximations X_n (branch length up to 6): min N_k/N_{k+1} = 3.236 (Lemma 3 needs ≥ 2; the model value is 13/4), max a_t/(24σ_t𝒯) = 0.096 (4.1 claims ≤ 1), no zero charge, (Σm)² = Σm² exactly.
**Gaps.** None known.
