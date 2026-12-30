Curated by Paata Ivanisvili

# N027 (b): hostile audit 3: constructor_A_recursion.md (md5 84b318aac41d232d4d925b9244436b10), Theorem 10 and its consequences

Started 29 December 2026, 8:45 PM PT; interim verdict 8:50 PM; final version 8:58 PM PT. The only file with "blind" in its name that was opened is the statements file.

## Verdicts
**No fatal error: Theorem 10 and its corollaries are correct. The words "exact recursion" are not fair without a change, Proposition 13(a) is empty as stated, and the number of steps can be reduced.**

| claim | verdict |
|---|---|
| R1 = Theorem 10(a): (W_p) is the least element of 𝔉 | VALID |
| R2 = Theorem 10(b): recursion from below, error Q(Q−1)/K, all s | VALID; n = K is enough (Issue 4) |
| R3 = Theorem 10(c): recursion from above | VALID |
| R4 = Corollary 11 | VALID |
| R5 = Corollary 12 | VALID for the functions U^{[N]} of (10), even with the bound Q(Q−1)/N for every N ≥ 1 (Issue 4); first sentence to be corrected (Issue 3) |
| R6 = Lemma 14 | VALID |
| formula (2) for 𝐁_Q, x₃ > \|x₁\|x₅ | VALID |
| each step is a problem in the plane only | YES: an obstacle S_k (one supremum per point) and one least concave majorant on ℝ²; only S_{k−1} and W^h_{k−1} have to be kept |
| Proposition 13(a) | VALID WITH FIXES: true but without content (Issue 2; corrected statement with proof) |
| Proposition 13(b), (c) | VALID |
| "exact recursion", "𝐁_Q is generated in the order of decreasing p", "p plays the role of m in (2.1)", LaTeX "Thus W_p is determined by the functions W_q, q > p" | NOT FAIR as they stand (Issue 1: a second solution of the same recursion) |

## Issues and exact corrections

**Issue 1 (to be fixed): the order in p does not generate the family; only minimality does.** For p ∈ [0,1] let Φ_p((F_q)_{q>p}) be the least function with (i), (ii) and (3) for all q ∈ (p,1]. By Proposition 13(c) W_p = Φ_p((W_q)_{q>p}) for every p. But this relation has other solutions. *Example:* E₁ = W₁ = U₁−1 and E_p ≡ Q(1−p) for 0 ≤ p < 1. Indeed E₁ = Φ₁(∅). Let p < 1. For q ∈ (p,1) and P₊ = P₋ = P we have E_q(P) ≥ 0, and (3) gives F_p(P) ≥ qQ+Q(1−q)−pQ = Q(1−p); the constant Q(1−p) satisfies (i), (ii) and all conditions (3) (for q = 1 the right side is ≤ Q, since W₁ ≤ 0). So E_p = Φ_p((E_q)_{q>p}) for all p, but E₀ = Q ≠ U(·,Q). (E belongs to the trivial supersolution U₁+s−1 of [A], (4.2).) The reason: there is no first step after p = 1; for p → 1 the gap between the level of P and the level of the target P₊ tends to 0 (in Theorem 9 of [A]: from (a,b) to (a,0), gap about b/(2Q), b → 0), and the trivial jump P₊ = P₋ = P has gap 0. In (2.1) of [A] r on [0,m] determines r(1+κm) with 1+κm > m, so finitely many steps give exact values and the solution is unique; here every finite recursion is only an approximation. So: "exact" is fair for the characterization (least element), "recursion" is fair for the discrete scheme with the error Q(Q−1)/K, "exact recursion" is not.
*Corrections.* Title: "𝐁_Q for dyadic intervals as the least solution of a system ordered by the slope p; a convergent recursion with explicit error". Last sentence of Section 1: "So each level p uses only higher levels, and the recursion with step h generates 𝐁_Q in the order of decreasing p up to the error Q(Q−1)h. For the continuous parameter the order alone does not determine the family (it has other solutions, e.g. F₁ = W₁, F_p ≡ Q(1−p) for p < 1); (W_p) is the least one. This is different from (2.1) of [A], where finitely many steps give exact values." Section 7, first sentence: replace "an exact recursion that generates 𝐁_Q in the order of decreasing slope" by "an exact characterization of 𝐁_Q as the least solution of a system ordered by the slope p = ∂U/∂s, and a recursion that generates it up to an explicit error". LaTeX: replace "Thus W_p is determined by the functions W_q, q > p. If this recursion is carried out only for p = 1, 1−1/K, …" by "The condition for W_p contains only the functions W_q with q > p (this order alone does not determine the family; it is the least solution). If the recursion is carried out for p = 1, 1−1/K, …, 0"; last lines: "This characterizes 𝐁_Q (for x₃ > |x₁|x₅) as the least solution of a system of obstacle problems in the plane ordered by one parameter, and it gives a convergent recursion with an explicit error; it is not a closed formula …".

**Issue 2 (to be fixed): Proposition 13(a) has no content.** In (11) the pair P₊ = P₋ = P is allowed (it is admissible, G(P) ≥ 0), and with q = G(P) we have W_q(P)+qQ = U(P,Q), so 𝒥(P,P) = U(P,Q). Hence J = U(·,Q) on {G ≥ 0}; "the least function ≥ J", "the supremum over trees with end values J" and "the jump to a maximizer is optimal" are trivially true (the maximizer may be "no jump"). So the sentence of Section 7 "At every point the optimal move is given as a maximizer over data that belong to higher levels (Proposition 13)" is not proved by it. *Corrected statement (replaces (a)):*
"(a) The supremum in (11) is attained, and J = U(·,Q) on {G ≥ 0}. For q < 1 let S_q(P′) = sup{q′Q+λW_{q′}(P₊)+(1−λ)W_{q′}(P₋)} over q < q′ ≤ 1 and P′ = λP₊+(1−λ)P₋, P₊−P₋ admissible, W_{q′}(P₊) ≥ 0. If 0 ≤ q < p(P), p(P) as in (c), then U(P,Q) is the supremum of the averages, over finite trees of splittings along admissible lines starting at P, of Q−|x| (end points with min(a,b) ≤ 0), 0 (end points on the diagonal) and S_q (any end point). So for the value at P only jumps to levels > q are needed, for every q < p(P); if G(P) < p(P), one can take q ≥ max(G(P),0), and then all levels used are higher than the level of P."
*Proof.* By (c) W_q is the least function with (i), (ii) and W_q+qQ ≥ S_q, so W_q(P) is the supremum of tree averages of Q(1−q)−|x|, −q, S_q−qQ. Take a tree with average ≥ W_q(P)−ϵ; let β be the probability of the end points z_i where −q is used. There −q ≤ U(z_i,1)−q; at the others the value is ≤ U(z_i,Q)−qQ (2.3). By the concavity of U on (line)×[1,Q] the average is ≤ U(P,s̄)−qs̄, s̄ = Q−β(Q−1). Now U(P,s̄) ≤ U(P,Q)−p(P)(Q−s̄) and W_q(P) = U(P,Q)−qQ, so (p(P)−q)(Q−1)β ≤ ϵ. Replacing −q by 0−qQ at these end points changes the average by q(Q−1)β → 0. So the averages of Q−|x|, 0, S_q come arbitrarily close to U(P,Q); they are never larger. ∎
*Section 7:* "At points with G(P) < p(P) the value is generated from strictly higher levels (Proposition 13(a), (c)); at the other points the trivial jump (splitting of the weight only) may be optimal." In Lemma 14 add "P₊ ≠ P₋".

**Issue 3 (to be fixed, wording): first sentence of Corollary 12.** "The supremum over the strategies with at most N nested jumps over w = Qm. Precisely: … (10)" identifies two things that are not the same. (i) (10) contains steps with w₊ = Q, m₊ > 1, which are not "over w = Qm"; if they are not counted, the statement is false for N = 0: for 0 < a,b < 2Q the splitting (z,Q,1) → (z,Q,1+η), (z,Q,1) has no child with w > Qm and gives (1+η/2)M(z) > M(z) = U^{[0]}(z,Q), M(z) = (2Q−a)(2Q−b)/(4Q) ([A], 4.5; U^{[0]}(z,s) = M(z) for s near Q). (ii) For w = Qm there is no strategy without jumps at all (if all children have w_i = Qm and m_i = m, go on to the leaf with ω = m), so at s = Q the functions U^{[N]} are values only in the limit s ↑ Q. *Correction:* "Call a splitting a jump if one child has m₊ > m and w₊ ≥ Qm. Let U^{[N]} be defined as follows: … (10) …. For s < Q the number U^{[N]}(z,s) is approximated by values of strategies with at most N nested jumps (use end points with s slightly below Q), and U^{[N]}(z,Q) = lim_{s↑Q}U^{[N]}(z,s)." The estimate for all s follows in the same way: with p_k ≤ p < p_k+h, h = 1/N, W^{[N]}_p+ps ≥ W^h_k+p_ks−(Q−1)h ≥ U(z,s)−Q(Q−1)h−(Q−1)h, so 0 ≤ U(z,s)−U^{[N]}(z,s) ≤ (Q²−1)/N for 1 ≤ s ≤ Q (slopes of U^{[N]}(z,·) are in [0,1], since U₁ ≤ U^{[N]}(·,1) ≤ U(·,1) = U₁ and U^{[N]} ≤ U ≤ U₁+s−1).

**Issue 4 (improvement, proved): K steps are enough, and N nested jumps give the error Q(Q−1)/N for every N ≥ 1.** *Proof.* For every k the function Y = W^h_k+hQ has the properties required of W^h_{k+1}: for min(a,b) ≤ 0 Y ≥ Q(1−p_{k+1})−|x|; on the diagonal Y ≥ −p_k+hQ ≥ −p_{k+1}; and Y+p_{k+1}Q = W^h_k+p_kQ is ≥ S_k by (4) and ≥ p_kQ+λW^h_k(P₊)+(1−λ)W^h_k(P₋) by concavity. So W^h_{k+1}+p_{k+1}Q ≤ W^h_k+p_kQ: the lower bounds do not increase with k. Hence for n ≥ K, as p_K = 0, W^h_n+p_nQ ≤ W^h_K ≤ W₀ = U(·,Q), and (5) gives 0 ≤ U(z,Q)−W^h_K(z) ≤ Q(Q−1)/K. The steps K+1, …, n only make the bound worse. In 3.3 the minimum over 0 ≤ k ≤ K is enough as well (the lower estimate there uses only p_k ≥ 0, the upper one holds for each k). In the proof of Corollary 12 take K = N: U^{[N]}(z,Q) ≥ W^h_N(z) ≥ U(z,Q)−Q(Q−1)/N. ∎ *Corrections:* n = K in (5), in U_h, in 𝐁_h and C_K; Q(Q−1)/N in Corollary 12, for all N ≥ 1; the same in Section 7 and in the LaTeX text ("after K steps", "for every N ≥ 1").

**Issue 5 (cosmetic).** K must be an integer (Theorem 10(b), R2). In (1) the supremum is attained (U(z,·) is concave and nondecreasing, and U(z,s) ≤ U₁(z)+s−1 = U(z,1)+s−1, so it is continuous on [1,Q]). LaTeX: "𝐁_Q is determined by the family (W_p)" for x₃ > |x₁|x₅ (for x₃ = |x₁|x₅ by Theorem 1(c)). Section 7, item 3, is correct and important: (5) is an error bound for functions on ℝ², not for a computation on a grid.

## Table: step – what I checked – result

| step | my check | result |
|---|---|---|
| (1), (2) | slopes of U(z,·) in [0,1], so U = inf_{0≤p≤1}(W_p+ps); (1.2) of [A] with x₅·p·(x₄/x₅) = px₄; a = −x₂−x₁, b = x₁−x₂ | ok |
| 2.2 | U(z,s) ≤ sG(z) with equality at s = Q | ok, all real p ≤ 1 |
| 2.3, (iii) for W; role of F_q(P₊) ≥ 0 | W_q(P₊) ≥ 0 iff G(P₊) ≥ q: P₊ can absorb the extra weight D = (1−λ)(Q−s)/λ at a price ≥ q; w₊ = Q+D = Qm₊, mean Q. Without the condition W ∉ 𝔉: for q = 1, P₊ = (b,b), P₋ = (0,b), b > 2 the right side is Q−λ−(1−λ)b/2 = U₁(P)+Q−1 (P = (λb,b)), which is > U(P,Q) (U ≤ U*, and in (2.3) of [A] the bracket has the derivative −κλ < 0 at t = 0 for s = Q). Holds for all q ≤ 1, also q < 0 (needed for p_k < 0 and in Lemma 14) | ok |
| existence of F° | (7) for all p ≤ 1 (Q−(Q−1)p ≥ 1), needs only the segment (0,b)–(b,b), so both direction classes; (iii) for the infimum: F°_q(P₊) ≥ 0 ⇒ F_q(P₊) ≥ 0 for every F ∈ 𝔉 | ok |
| Û(z,s)/s nondecreasing | cases F_p(z) ≤ 0, F_p(z) > 0 (then p < 1 because F₁ ≤ W₁ ≤ 0); (3) with P = P₊ = P₋, q ↑ q* | ok |
| one step, N children | j = index with w_j > Q and largest q_j > p; others by (8) with q = q_j; (q−p)(Q−w) ≥ 0; for ±1 all z_i lie on one coordinate line | ok |
| 3.1 | W_{p_k} satisfies (4) for W^h_j ≤ W_{p_j}, p_k < 0 included | ok |
| 3.2 | k(p) = ⌈K(1−p)+Q−1⌉, k(0) = K+⌈Q−1⌉, p−Qh < p_{k(p)} ≤ p−(Q−1)h; diagonal: (p−p_k)(Q−1) < c; W^h_i(P₊) ≥ (Q−1)hQ−c = 0; case i = k by concavity | ok |
| 3.3 | Lipschitz constant Q−1 in p; U₁ is the least function with its boundary values also for coordinate directions; (Q−1)² ≤ Q(Q−1) | ok |
| 3.4 | X_k+p_kQ = W_{r_k}+r_kQ+c, diagonal value −p_k exactly, threshold Q²h−c−Qh = 0; lower bound: q ∈ (p_{i+1},p_i], −(p_i−q)Q > −hQ | ok; the constant is attained for integer Q (far diagonal, level p_j = hQ: p_j(Q−1) = c) |
| Corollary 11 | monotonicity of c ↦ U(0,−c,Q); no rate for C_K is claimed | ok |
| Corollary 12 | min(U^{[N]}(z,s),U^{[N]}(z,Q)) keeps all properties, so U^{[N]} is nondecreasing in s; w₊(v−p_j) ≥ W^h_j(P₊)−o(1) since w₊ ≥ s, v−p_j ≥ −ϵ/s; m₊ = w₊/s ∈ [w₊/Q,w₊] | ok |
| Proposition 13(b), (c) | replacement of one member of the least family: as lower level by 2.3 (right side ≤ U(P,Q)), as higher level by w′ ≤ W_p; {p: W_p(P) = U(P,Q)−pQ} is an interval (−∞,p(P)] | ok |
| Lemma 14 | W_q(P₋)+qQ = sup_s(U(P₋,s)+q(Q−s)) is convex in q; Φ convex ≤ concave with equality at 0 | ok |

## Numerical test (program n027_audit3_code/recursion_vs_value_iteration.cpp, output outputs.txt)

Both recursions were written from the statement; the comparison is my own value iteration in the original variables (a,b,s) (fixed-m segments, all jumps over w = Qm, no p, no W_p), on the same lattice, so that g_VI ≤ W₀(lattice) up to rounding. Predicted: g_low(K) ≤ W₀ ≤ g_up(K), g_up−W₀ ≤ c, W₀−g_low ≤ c, c = Q(Q−1)/K.

| case | K | c | max(g_up−g_low) | min(g_up−g_VI) | max(g_VI−g_low) | U_VI−U_h, all s |
|---|---|---|---|---|---|---|
| d = 1, Q = 1.5, mesh 0.1 | 5 / 40 / 160 | 0.150 / 0.0187 / 0.0047 | 0.100 / 0.0146 / 0.0045 | ≥ 0 | 0.025 / 0.0038 / 0.0015 | [−0.004, 0.025] / … |
| d = 1, Q = 2, mesh 0.2 | 10 / 80 | 0.200 / 0.025 | 0.200 / 0.025 | ≥ 0 | 0.035 / 0.0076 | [−0.005, 0.035] / … |
| d = 1, Q = 4, mesh 0.4 | 10 / 160 | 1.20 / 0.075 | 1.20 / 0.075 | ≥ 0 | 0.156 / 0.020 | [−0.019, 0.156] / … |
| d = 2, Q = 2, mesh 0.2 | 10 / 80 | 0.200 / 0.025 | 0.200 / 0.025 | ≥ 0 | 0.028 / 0.0062 | [−0.005, 0.028] / … |

No violation ("≥ 0" up to 10^{−14}); also Q = 2.3 (d = 1, 2). Stopping at k = K (Issue 4) gives the same numbers as n = K+⌈Q−1⌉ in all cases, also for small K (Q = 4, K = 3: 0.42 ≤ 4). With all admissible directions (|ε| ≤ 1, d = 1, Q = 2, mesh 0.25) both recursions enclose as predicted, and the values agree with those for multipliers ±1 to the four digits printed. Nested jumps (Corollary 12), d = 1: max(U−U^{[N]})(·,Q) = 0.186, 0.094, 0.058, 0.039, 0.027, 0.018 for N = 0, …, 5 (Q = 2) and 0.72, 0.44, 0.31, 0.23, 0.18, 0.14 (Q = 4); the corrected bound Q(Q−1)/N is 2, 1, 0.67, … resp. 12, 6, 4, …: true and far from sharp. On this evidence the plain value iteration converges faster in N than the level recursion in K; the value of Theorem 10 is the ordering and the two-sided bound, not speed.

## What Theorem 10 adds to the question of the source (my judgment)

It is a correct structural result: the main inequality, a condition coupling all levels, is equivalent to a system in which the condition at level p contains only higher levels, and every quantity can be enclosed from below and above with an explicit uniform error by K obstacle problems in the plane. This makes 𝐁_Q computable with a proved rate (apart from the discretization of the plane). It is not yet "𝐁_Q found": (W_p) has as many variables as U; the characterization as a least solution is of the same nature as the known one (least function satisfying the main inequality); each step is an operation on functions on ℝ² for which no formula is given; and the exact statement is not a recursion (Issue 1). Together with Theorem 9 a fair sentence for the sheet is: "no closed formula of the usual kind exists; 𝐁_Q is characterized as the least solution of a system ordered by one parameter and is the uniform limit, with explicit error Q(Q−1)/K, of functions obtained by K obstacle problems in the plane; an explicit description of its pieces and C(Q) for fixed Q remain open."

*Credit.* Approximation by the number of jumps is the standard cascade of obstacle problems for quasi-variational inequalities of impulse control (Bensoussan-Lions); uniform, even geometric, convergence is known there under a condition that excludes a second fixed point (B. Hanouzet, J.-L. Joly, C. R. Acad. Sci. Paris 1978; Numer. Funct. Anal. Optim. 1 (1979)). Here this condition fails (U₁+s−1 is a second fixed point), and the bound 1/N is proved by the ordering in p; this difference is worth a sentence.
