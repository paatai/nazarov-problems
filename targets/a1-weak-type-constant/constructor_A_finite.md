Curated by Paata Ivanisvili

# N027: C(Q) from finite tables, for the class of the source (constructor A)

**Status: 29 December 2026, 22:08 PT.** PROVED by hand; not yet checked by a second reader. d = 1, |ε_J| ≤ 1 (this is differential subordination for dyadic intervals, the class of the source). [A], [R] = `constructor_A.md`, `constructor_A_recursion.md` in `targets/a1-weak-type-exact/`; [N] = `constructor_A.md` in this folder. For ε_J = ±1 a finite table was known ([R], Theorem 15); its interpolation argument does not work for |ε_J| ≤ 1. Here the table is smoothed.

## 1. Result

A vector v = (v_a,v_b) is *admissible* if v_av_b ≤ 0. Notation of [R]: U(z,s), z = (a,b), x = (b−a)/2, 1 ≤ s ≤ Q.

**The scheme.** Let K ≥ 10Q be an integer, h = 1/K, p_k = 1−kh, N = K+⌈2Q⌉, B = 32KQ², and let η > 0 satisfy η ≤ 10^{−9}h⁷B^{−6}, B/η ∈ ℕ. Let Λ = ηℤ²∩[−4B,4B]². For k = 0, 1, …, N let w_k be the least function on Λ such that

(L1) 2w_k(z) ≥ w_k(z+H)+w_k(z−H) if z, z±H ∈ Λ and H is admissible;
(L2) w_k ≥ Q(1−p_k)−|x| if min(a,b) ≤ 0, and w_k ≥ −p_k if a = b > 0;
(L3) w_k(P)+p_kQ ≥ p_jQ+½[w_j(P+H)+w_j(P−H)] if j < k, P, P±H ∈ Λ, H is admissible (H = 0 is allowed) and w_j(P+H) ≥ 0.

So w_k is the least solution of finitely many linear inequalities whose coefficients are known from w₀, …, w_{k−1}: N+1 finite linear programs. If Q and η are rational, all w_k(z) are rational.

**Theorem 5.** For all z ∈ Λ∩[−B,B]²

0 ≤ U(z,Q)−[w_N(z)+p_NQ] ≤ 2Q²/K.  (1)

**Corollary 6.** Let C^#_K be the largest multiple c ≤ B of η such that w_N(c′,c′)+p_NQ > 0 for all multiples c′ of η with 0 ≤ c′ ≤ c. Then

**C^#_K < C(Q) ≤ (C^#_K+η)/(1−2(Q/K)^{1/2})².**  (2)

So for every given Q > 1 and ε > 0 finitely many arithmetic operations, whose number is bounded explicitly, give an interval of length < ε that contains C(Q). (The table is far too large for a real computation; the point is that nothing but finitely many operations is needed.)

*Proof of Corollary 6.* w_N(0,0)+p_NQ = Q > 0. At c = C^#_K U(c,c,Q) > 0 by (1), so c < C(Q) ≤ C\*(Q) ≤ 8Q² ≤ B/4. At c = C^#_K+η the value is ≤ 0, so U(c,c,Q) ≤ 2Q²/K < Q/2 by (1), and [N], Corollary 2, gives C(Q) ≤ c/(1−(4Q/K)^{1/2})². ∎

## 2. Facts from [A] and [R]

For p ≤ 1 let W_p(z) = max_{1≤s≤Q}(U(z,s)−ps). 𝔉 is the set of families (F_p)_{0≤p≤1} of functions on ℝ² with (i) F_p concave on admissible segments; (ii) F_p ≥ Q(1−p)−|x| if min(a,b) ≤ 0, F_p ≥ −p if a = b > 0; (iii) for 0 ≤ p < q ≤ 1, P = ½(P₊+P₋), P₊−P₋ admissible, F_q(P₊) ≥ 0:

F_p(P)+pQ ≥ qQ+½[F_q(P₊)+F_q(P₋)].  (3)

(W1) (W_p) ∈ 𝔉, and W_p ≤ F_p for all F ∈ 𝔉 ([R], Theorem 10(a)). (3) holds for W also if p < 0. W_p+pQ = U(·,Q) for p ≤ 0.
(W2) W_p is continuous; −|x|−p ≤ W_p ≤ Q(1−p)−|x|, with equality on the right if min(a,b) ≤ 0.
(W3) For 0 ≤ a ≤ b, b > 0 let ℓ_p(a,b) = ℓ_p(b,a) = (1−a/b)(Q(1−p)−b/2)−(a/b)p. If a,b ≥ 0, max(a,b) ≥ B/4, 0 ≤ p ≤ 1, then W_p ≤ ℓ_p+(Q−1)h. ([R], proof of Theorem 15, Step 1: W_p ≤ ℓ_p+(Q−1)C\*/max(a,b) if max(a,b) ≥ C\*; it uses only U ≤ U\*, which holds for |ε_J| ≤ 1 by [A], 5.6; and C\* ≤ 8Q² by [A], 5.1.)

## 3. Proof of Theorem 5

**Step 1: w_k exists, and w_k ≤ W_{p_k} on Λ.** By induction let this be true for j < k. W_{p_k} restricted to Λ satisfies (L1), (L2) by (W1), (W2); for (L2) with p_k < 0 see the formula in (W2), and W_{p_k}(b,b) ≥ −p_k. It satisfies (L3): if w_j(P+H) ≥ 0, then W_{p_j}(P+H) ≥ 0, and (3) for W gives W_{p_k}(P)+p_kQ ≥ p_jQ+½[W_{p_j}(P+H)+W_{p_j}(P−H)], where W_{p_j} ≥ w_j. The minimum of two solutions of (L1)–(L3) is a solution. Every solution is ≥ ℓ_{p_k} at the points of Λ with a,b ≥ 0, by (L1) on the segments between (0,b) and (b,b) and between (a,0) and (a,a), and ℓ_{p_k} ≥ −|x|−p_k, because Q(1−p_k) ≥ −p_k. So the least solution w_k exists, w_k ≤ W_{p_k}, and

w_k ≥ ℓ_{p_k} ≥ −|x|−p_k on Λ∩{a,b ≥ 0}; w_k = Q(1−p_k)−|x| on Λ∩{min(a,b) ≤ 0}.  (4)

For k = N: p_N ≤ 0, so w_N+p_NQ ≤ U(·,Q) on Λ. This is the left inequality in (1).

**Step 2: Lipschitz bounds.** Let k ≤ N. As −1 ≤ p_k ≤ 1, −|x|−1 ≤ w_k ≤ 2Q−|x| on Λ. On a line b = const w_k is concave in a. At a₀ ∈ [−2B,2B] its slope to the right is at most the mean slope on [−4B,a₀], which is ≤ ½+(2Q+1)/(2B) ≤ 1; in the same way its slope to the left is ≥ −1. The same holds in b. So the bilinear interpolation Î_k of w_k on the cells of Λ has the Lipschitz constant 1 in a and in b on [−2B,2B]².

**Step 3: smoothing.** Let r = h/8, τ = h³/(6000B²), ρ(ζ) = (4/π)(1−|ζ|²)³ for |ζ| < 1, ρ = 0 otherwise (ρ ∈ C², ∫ρ = 1), ρ_r(ζ) = r^{−2}ρ(ζ/r), and J_k = Î_k∗ρ_r on [−B,B]². For a unit vector e we have |∂_e²ρ| = (4/π)|24(ζ·e)²(1−|ζ|²)−6(1−|ζ|²)²| ≤ 48/π, so ∫|∂_e²ρ_r| ≤ 48/r² and |∂_e³J_k| ≤ 48√2/r².
Let e be admissible, z ∈ [−B,B]², |ζ| ≤ r. Round the coordinates of z−ζ and of τe to the nearest multiples of η: this gives z\* ∈ Λ and an admissible lattice vector H. By (L1) and Step 2

Î_k(z−ζ+τe)+Î_k(z−ζ−τe)−2Î_k(z−ζ) ≤ w_k(z\*+H)+w_k(z\*−H)−2w_k(z\*)+6η ≤ 6η.

Average over ζ and use Taylor's formula: ∂_e²J_k(z) ≤ 6η/τ²+(τ/3)·48√2/r² ≤ κ₀ := 6η/τ²+23τ/r². The choice of η, τ, r gives κ₀B² ≤ h/2. Put

Ĵ_k(z) = J_k(z)+κ₀(B²−½|z|²).

*Ĵ_k is concave on admissible segments in [−B,B]², and* since |J_k−Î_k| ≤ √2r ≤ h/4 *and 0 ≤ κ₀(B²−½|z|²) ≤ h/2,*

Î_k−h/4 ≤ Ĵ_k ≤ Î_k+3h/4 on [−B,B]².  (5)

**Step 4: an admissible family.** Let c_k = (2Q²−2)h+h/2+3ηk. For p ∈ [0,1] let k(p) be the least k with p_k ≤ p−2Qh. Then k(p) does not increase in p, k(0) = N, and for k = k(p)

2Qh ≤ p−p_k < (2Q+1)h.  (6)

Let F_p = W_p outside [−B,B]², and on [−B,B]²

F_p = min{W_p, Y_p}, Y_p = Ĵ_k+c_k−(p−p_k)Q, k = k(p).

*(a) Y_p > W_p on [−B,B]² ∖ (0,B/4)².* If min(a,b) ≤ 0, then by (4), (5) Y_p ≥ Q(1−p_k)−|x|−η−h/4+c_k−(p−p_k)Q > Q(1−p)−|x| = W_p. (The interpolation of a function with the Lipschitz constant ½ in a and in b changes it by at most η.) Let a,b ≥ 0, max(a,b) ≥ B/4. There ℓ_{p_k} has the Lipschitz constant ½ in a and in b, so Î_k ≥ ℓ_{p_k}−η by (4). As p ↦ ℓ_p+pQ has slopes in [0,Q−1], (5), (6) and (W3) give

Y_p ≥ ℓ_p−(p−p_k)(Q−1)+c_k−η−h/4 > ℓ_p−(2Q+1)(Q−1)h+(2Q²−2)h+h/4−η > ℓ_p+(Q−1)h ≥ W_p.

*(b) Y_p(b,b) ≥ −p for 0 < b ≤ B/4:* by (4) Î_k(b,b) ≥ −p_k−η, and −p_k−η−h/4+c_k−(p−p_k)Q = −p−(p−p_k)(Q−1)+c_k−η−h/4 > −p as in (a).
*(c) If F_q(P₊) ≥ 0, P₊ ∈ [−B,B]², i = k(q), then w_i(P\*) ≥ 0 for every lattice point P\* whose distance in both coordinates from P₊−ζ, for some |ζ| ≤ r, is ≤ η.* Indeed Ĵ_i(P₊) ≥ (q−p_i)Q−c_i ≥ 2Q²h−c_i = 3h/2−3ηi, so w_i(P\*) ≥ Î_i(P₊)−√2r−2η ≥ 3h/2−3ηi−3h/4−h/4−2η > 0.

**Step 5: F ∈ 𝔉.** (i) By (a), F_p = W_p near every point outside (0,B/4)², and in (0,B/4)² F_p is the minimum of two functions that are concave on admissible segments. A continuous function on a segment that is concave near every point is concave. (ii) F_p = W_p if min(a,b) ≤ 0 or a = b ≥ B/4; for 0 < a = b < B/4 use (b).
(iii) Let 0 ≤ p < q ≤ 1, P = ½(P₊+P₋), v = P₊−P admissible, F_q(P₊) ≥ 0. As F_q ≤ W_q, we have W_q(P₊) ≥ 0 and the right side of (3) for F is ≤ W_p(P)+pQ. So we may assume F_p(P) < W_p(P). Then P ∈ (0,B/4)² and, with k = k(p),

F_p(P)+pQ = Ĵ_k(P)+p_kQ+c_k.  (7)

*Case 1: P₊ and P₋ are in [−B,B]².* Let i = k(q) ≤ k. Then F_q(P_±)+qQ ≤ Ĵ_i(P_±)+p_iQ+c_i. If i = k, (3) follows from the concavity of Ĵ_k. Let i < k and |ζ| ≤ r. Round the coordinates of P−ζ and of v to the nearest multiples of η: P\* ∈ Λ and an admissible lattice vector H. The points P\*±H differ from P_±−ζ by at most η in each coordinate. So w_i(P\*+H) ≥ 0 by (c), and (L3) and Step 2 give

Î_k(P−ζ)+p_kQ ≥ w_k(P\*)+p_kQ−η ≥ p_iQ+½[w_i(P\*+H)+w_i(P\*−H)]−η ≥ p_iQ+½[Î_i(P₊−ζ)+Î_i(P₋−ζ)]−3η.

Average over ζ: the same holds for J_k, J_i at P, P_±; and it remains true for Ĵ_k, Ĵ_i, since B²−½|z|² is concave. As c_k ≥ c_i+3η, (7) gives (3).

*Case 2: P₊ or P₋ is not in [−B,B]².* Then |v_a| or |v_b| is > 3B/4, and |x₊−x₋| = |v_a|+|v_b| > 3B/4, because v is admissible. By (W2) F_q ≤ W_q ≤ Q(1−q)−|x|, so the right side of (3) is ≤ Q−½(|x₊|+|x₋|) ≤ Q−3B/8. By (7), (5), (4) the left side is ≥ −|x_P|−p_k−η−h/4+p_kQ+c_k ≥ −B/8−(Q−1), as |x_P| < B/8, p_k ≥ −1 and c_k > η+h/4. And B/4 ≥ 2Q−1. So (3) is true.

**Step 6: end.** By (W1) W_p ≤ F_p. For p = 0, k(0) = N and z ∈ Λ∩[−B,B]² this gives with (5)

U(z,Q) = W₀(z) ≤ Y₀(z) = Ĵ_N(z)+p_NQ+c_N ≤ w_N(z)+p_NQ+3h/4+c_N,

and 3h/4+c_N = (2Q²−2)h+5h/4+3ηN ≤ 2Q²h. This is (1). ∎

## 4. Remarks

1. The same proof works for every d with (L3), (3) written for P = λP₊+(1−λ)P₋, λ = 2^{−d}, P₊ = P+(2^d−1)H, P₋ = P−H, and other constants (a larger square, because P₊ is farther away). This is not written out and not claimed.
2. Only the values with error 2Q²/K are used for C(Q); so any other proved upper bound for U(c,c,Q) near C(Q), for example from a certified function on a coarse grid, can replace the table ([N], Corollary 2).
3. What is still missing: an equation for C(Q); a practical certified computation of C(2).
