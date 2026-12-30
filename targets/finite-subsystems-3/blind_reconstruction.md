Curated by Paata Ivanisvili

# N142, finite subsystems versus the whole system (F3): blind reconstruction

Started: 30 December 2026, 04:58 PT. Read: only blind_inputs/n142_F3_blind_statements.md (md5 4810e63a86a26b2b4a7bea5db95336f8) and briefs/CHECK_BRIEF.md. No other file on N141/N142 was opened, not even the sheet.

| statement | verdict | level | section |
|---|---|---|---|
| Theorem A | PROVED | 1 | 2 |
| Theorem C (a), (b), (c) | PROVED | 1 | 3 |
| Theorem D | PROVED (with norms <= 1 and norm of x_j = 1) | 1 | 4 |
| Theorem B | PROVED | 1 | 5 |
| Theorem F | PROVED | 1 | 6 |
| Theorem G | PROVED | 1 | 7 |
| Theorem A' | PROVED (same h as in Theorem A) | 1 | 8 |
| Theorem E | PROVED | 1 | 9 |
| Corollaries 1, 2 | PROVED | 1 | 3 |
| Corollary 3 | PROVED (C'(C) = 3600 C^7) | 1 | 10 |
| Corollary 4 | PROVED | 1 | 6 |
| Corollary 5 | PROVED | 1 | 7 |

## 1. Preliminaries

N = {1,2,..}. 1_S = indicator; v1_{>q} = v1_{(q,oo)}. **K** = closure of {x(f) : ||f|| <= 1} in l^2 (the calligraphic K of the statements); it is absolutely convex and closed, contained in the unit ball of l^2, hence weakly compact, and {x(f): ||f|| <= r} is dense in r**K**. If X is finitely C-large, then C >= 1 and all x_j != 0 (a solution of b = e_j has 1 <= |x_j(f)| <= |x(f)| <= ||f|| <= C).

**Lemma 1 (finite sets of solutions).** Let S be a finite subset of (0,q], q >= 1, D >= 1.
(a) If X is D-large for S and eta > 0, there is a finite set G in X with ||g|| <= D(1+eta) on G such that every b >= 0 supported in S with |b| <= 1 has some g in G with |x_j(g)| >= b_j for j in S.
(b) If every b >= 0 supported in S has some v in D|b|**K** with |v_j| >= b_j (j in S) and v_j = 0 (j > q), then for every eta > 0, zeta > 0 there is a finite set G as in (a) with in addition ( sum_{j>q} max_{g in G} |x_j(g)|^2 )^{1/2} <= zeta.

Proof. Put d = eta/(2 q^{1/2}) and for b as in the lemma let b'_j = d([b_j/d]^+ + 1) for j in S ([.]^+ = rounding up), b'_j = 0 otherwise. Then b_j + d <= b'_j <= b_j + 2d on S, |b'| <= 1+eta, and only finitely many b' occur, say N_0 of them. (a) For each b' take one solution g on S with ||g|| <= D(1+eta). (b) For each b' take v in D(1+eta)**K** with |v_j| >= b'_j on S, v = 0 beyond q, and g in X with ||g|| <= D(1+eta), |x(g)-v| <= min(d, zeta N_0^{-1/2}). Then |x_j(g)| >= b'_j - d >= b_j on S, and sum_{j>q} max_g |x_j(g)|^2 <= sum_g sum_{j>q} |x_j(g)-v_j|^2 <= zeta^2. []

For a finite set G in X the sequence tau_j = max_{g in G}|x_j(g)| is in l^2, since tau_j^2 <= sum_{g in G}|x_j(g)|^2; so |tau 1_{>r}| -> 0 as r -> oo.

**Lemma 2 (gluing from the far end).** Let I_1, I_2, .. be disjoint finite subsets of N, J = union of the I_k, M_0 >= 1, G_k finite subsets of X with ||g|| <= M_0 on G_k, such that
 (i) for every beta >= 0 supported in I_k, |beta| <= 1, some g in G_k has |x_j(g)| >= beta_j on I_k;
 (ii) |x_j(g)| <= tau^k_j for g in G_k and j in I_l, l > k, with some tau^k in l^2.
Let b >= 0 be in l^2 and R_k > 0, sum R_k < oo, with
  R_k >= |b 1_{I_k}| + sum_{i<k} R_i |tau^i 1_{I_k}| + M_0 sum_{l>k} R_l   for all k.          (1.1)
Then there are g_k in G_k such that F = sum_k R_k g_k (norm convergent, ||F|| <= M_0 sum R_k) satisfies |x_j(F)| >= b_j for all j in J.

Proof. Fix n. For k = n, n-1, .., 1 choose g_k^n in G_k with
  R_k|x_j(g_k^n)| >= b_j + sum_{i<k} R_i tau^i_j + | sum_{k<l<=n} R_l x_j(g_l^n) |   for j in I_k.          (1.2)
This is possible by (i): the right side, as a function on I_k, has norm <= R_k by (1.1) and |x(g)| <= ||g|| <= M_0. The sets G_k are finite, so by a diagonal argument there is a subsequence of n along which, for every k, g_k^n is finally constant, = g_k. In (1.2) let n -> oo along it; |sum_{l>L} R_l x_j(g_l^n)| <= M_0 sum_{l>L} R_l -> 0 as L -> oo uniformly in n, so
  R_k|x_j(g_k)| >= b_j + sum_{i<k} R_i tau^i_j + | sum_{l>k} R_l x_j(g_l) |,   j in I_k, all k.
Hence for j in I_k: |x_j(F)| >= R_k|x_j(g_k)| - |sum_{l>k} R_l x_j(g_l)| - sum_{i<k} R_i|x_j(g_i)| >= b_j. []

**Choice of the R_k.** Let |b| <= B_0 and 0 < e_0 <= 1. Put R_k := e_0 (4M_0)^{-(k-1)} for k >= 2 and R_1 := B_0 + e_0. Then sum_{l>k} R_l <= R_k/(3M_0) for k >= 2 and M_0 sum_{l>=2} R_l <= e_0/3. So (1.1) holds as soon as
  |b 1_{I_k}| <= R_k/3  and  sum_{i<k} R_i|tau^i 1_{I_k}| <= R_k/3   for k >= 2,          (1.3)
and then ||F|| <= M_0 (B_0 + 2 e_0). The numbers R_k do not depend on the I_k and G_k.

## 2. Theorem A

**Definition of h.** Let C_* >= 1 be the infimum of the constants C for which X is finitely C-large; then for every q and every C > C_* X is C-large for (0,q]. For q >= 1 let G_q be a finite set from Lemma 1(a) for S = (0,q], with ||g|| <= C_*(1+1/q) on G_q (take D = C_*(1+eta), eta small). Fix such sets once and for all (they depend on X and (x_j) only). Let h(q) > q be the least integer with
  sum_{j>h(q)} max_{g in G_q}|x_j(g)|^2 <= 1/q^2.          (2.1)

**Proof of Theorem A.** Let A n (q,h(q)] be empty for all q in an infinite set Q. Let C' > C (>= C_*), b in l^2_+ supported in A, |b| = 1. Choose e_0 in (0,1] with C_*(1+e_0)(1+2e_0) <= C', put M_0 := C_*(1+e_0), and use only q in Q with q >= 1/e_0. Let R_k be as in Section 1 with this M_0 and B_0 = 1. We choose q_1 < q_2 < .. in Q with q_k > h(q_{k-1}) and put
  I_1 = A n (0,q_1],  I_k = A n (q_{k-1},q_k] = A n (h(q_{k-1}),q_k] (k >= 2),  G_k := G_{q_k},
  tau^k_j := max_{g in G_{q_k}}|x_j(g)| for j > h(q_k), tau^k_j := 0 otherwise.
Then the union of the I_k is A; (i) of Lemma 2 holds by the choice of G_q, and (ii) holds because I_l lies in (h(q_k),oo) for l > k. ||g|| <= M_0 on all G_k. Condition (1.3) for k >= 2:
  |b1_{I_k}| <= |b1_{>q_{k-1}}|,   R_{k-1}|tau^{k-1}| <= R_{k-1}/q_{k-1},   R_i|tau^i 1_{I_k}| <= R_i|tau^i 1_{>q_{k-1}}| (i <= k-2).
For fixed q_1..q_{k-2} all three tend to 0 as q_{k-1} -> oo; so (1.3) for k holds if q_{k-1} is chosen large enough (depending on q_1..q_{k-2}); for k = 2 this is a further condition "q_1 large". Lemma 2 gives F with ||F|| <= M_0(1+2e_0) <= C' and |x_j(F)| >= b_j for j in A. By homogeneity X is C'-large for A.

*The decomposition.* t_0 = 0, t_1 = 1, t_{k+1} = h(t_k), A = union of (t_{2k},t_{2k+1}], B = union of (t_{2k+1},t_{2k+2}]. Then A u B = N, A n (q,h(q)] is empty for q = t_{2k+1}, B n (q,h(q)] is empty for q = t_{2k}, k >= 1. []

## 3. Theorem C and Corollaries 1, 2

It is convenient to prove (a), (b) in the following slightly more general form. Let p_0 >= 0 be an integer.

**(a')** Let Q be an infinite set of integers q > p_0 such that every b >= 0 supported in (p_0,q] has some v in M|b|**K** with |v_j| >= b_j for p_0 < j <= q and v_j = 0 for j > q. Then X is M'-large for (p_0,oo) for every M' > M.

Proof. For q in Q let G_q be the set of Lemma 1(b) for S = (p_0,q], D = M, eta = zeta = 1/q. Repeat the proof of Theorem A with C_* replaced by M, A by (p_0,oo) and h(q) by q: choose e_0 with M(1+e_0)(1+2e_0) <= M', M_0 = M(1+e_0), q_1 < q_2 < .. in Q (all >= 1/e_0), I_1 = (p_0,q_1], I_k = (q_{k-1},q_k], G_k = G_{q_k}, tau^k_j = max_{g in G_k}|x_j(g)| for j > q_k and 0 otherwise. Then |tau^k| <= 1/q_k, and (1.3) holds if each q_{k-1} is chosen large enough after q_1..q_{k-2}. Lemma 2 gives, for |b| = 1, F with ||F|| <= M_0(1+2e_0) <= M' and |x_j(F)| >= b_j for all j > p_0. []

(a) of Theorem C is the case p_0 = 0.

**(b')** Let P be an infinite set of integers p > p_0 such that for every p in {p_0} u P every finitely supported b >= 0 vanishing on (0,p] has some v in M|b|**K** with |v_j| >= b_j (j > p), v_j = 0 (j <= p). Then X is M'-large for (p_0,oo) for every M' > M.

Proof. *Step 1.* For p in {p_0} u P the property holds for all b in l^2_+ vanishing on (0,p]: let v^n in M|b|**K** belong to b1_{(0,n]}; M|b|**K** is weakly compact, a weak limit point v has |v_j| >= b_j for j > p and v_j = 0 for j <= p.
*Step 2.* Let b be in l^2_+, supported in (p_0,oo), |b| = 1, 0 < e_0 <= 1. Put w_j = 2^{-j} (so |w| < 1), b^ = b + e_0 w 1_{(p_0,oo)}, e_k = e_0 4^{-k}/M. We construct inductively p_k in P, v^k in n_k **K**, f_k in X, k >= 1. Start: n_1 = M(1+e_0) and v^1 in n_1**K** with |v^1_j| >= b^_j for j > p_0, v^1 = 0 on (0,p_0]. Given v^k and f_i (i < k), with U_{k-1} := sum_{i<k} x(f_i), choose p_k in P, p_k > p_{k-1}, with
  |v^k 1_{>p_k}| <= e_k, |b^ 1_{>p_k}| <= e_k, |U_{k-1} 1_{>p_k}| <= e_k;
then f_k in X with ||f_k|| <= n_k, |x(f_k)-v^k| <= d_k := min(e_k, e_0 2^{-k-1} w_{p_k}); then n_{k+1} := 4M e_k and v^{k+1} in n_{k+1}**K** with v^{k+1} = 0 on (0,p_k] and |v^{k+1}_j| >= b^_j + |U_{k,j}| for j > p_k; this is possible by Step 1, since |(b^+|U_k|)1_{>p_k}| <= e_k + e_k + (e_k + d_k) <= 4e_k.
Let F = sum_k f_k; ||F|| <= sum n_k <= M(1+e_0) + 4M sum_k e_k <= M(1+e_0) + 2e_0. Let j be in (p_{k-1},p_k], k >= 1. Then
  x_j(F) = [U_{k-1,j} + v^k_j] + [x_j(f_k)-v^k_j] + sum_{l>k} x_j(f_l).
The first bracket has modulus >= b^_j (for k = 1 because U_0 = 0, for k >= 2 because |v^k_j| >= b^_j + |U_{k-1,j}| for j > p_{k-1}). The second one has modulus <= d_k. For l > k we have j <= p_k <= p_{l-1}, so v^l_j = 0 and |x_j(f_l)| <= d_l. Since w is decreasing, sum_{l>=k} d_l <= e_0 w_{p_k} sum_l 2^{-l-1} <= e_0 w_j. So |x_j(F)| >= b^_j - e_0 w_j = b_j. As p_k -> oo all j > p_0 are covered; e_0 -> 0 gives every M' > M. []

(b) of Theorem C is the case p_0 = 0.

**Lemma 3 (finitely many further coordinates).** If x_j != 0 for j <= p and X is C_2-large for (p,oo), then X is C_3-large for N for some C_3 < oo.
Proof. The kernels of x_1..x_p are proper subspaces, and X is not a finite union of proper subspaces; so there is y in X with |x_j(y)| >= 1 for j <= p. Let H = ||y||, s_0 = 2p+1, |b| = 1. Let f solve b_j + s_0|x_j(y)| on (p,oo), ||f|| <= C_2(1+s_0H). For j <= p the set {s in R : |x_j(f)+s x_j(y)| < b_j} is contained in an interval of length <= 2b_j/|x_j(y)| <= 2 (intersection of R with a disc). So some s in [0,s_0] lies in none of these p sets. F = f+sy satisfies |x_j(F)| >= b_j for j <= p, and for j > p |x_j(F)| >= b_j + s_0|x_j(y)| - s|x_j(y)| >= b_j. C_3 = C_2(1+s_0H)+s_0H. []

**Proof of (c).** Colour the pairs p < q of N: colour 1 if the first property holds (solutions vanishing on (q,oo)), colour 2 otherwise (then the second one holds). By Ramsey's theorem there is an infinite P_0 in N all of whose pairs have the same colour. Let p_0 = min P_0, P = P_0 \ {p_0}.
Colour 1: (a') holds with this p_0 and Q = P, so X is 2M-large for (p_0,oo).
Colour 2: let p be in P_0 and b >= 0 finitely supported, vanishing on (0,p]. Take q in P_0, q > p, with b = 0 on (q,oo). The second property for (p,q) gives v in M|b|**K**, |v_j| >= b_j on (p,q], v = 0 on (0,p]; for j > q nothing is required (b_j = 0). So (b') applies and X is 2M-large for (p_0,oo).
In both cases Lemma 3 gives the assertion. [] (If p = 0 is admitted in "each pair", nothing changes.)

**Corollary 1.** Let X be finitely C-large for every C > 1, b >= 0 supported in (0,q], |b| = 1. For n >= 1 let f_n solve b on (0,q], ||f_n|| <= 1+1/n. A weak limit point v of x(f_n) lies in every (1+1/n)**K**, hence in **K** (closed), and |v_j| >= b_j for j <= q. But |v| <= 1 = |b|, so |v_j| = b_j for j <= q and v_j = 0 for j > q. So the hypothesis of (a) holds for all q with M = 1, and X is C-large for N for every C > 1. []

**Corollary 2.** Let b >= 0 be supported in (0,q] and f a solution of b on (0,q], ||f|| <= C|b|. Then x(f) is in C|b|**K** and v := x(f)1_{(0,q]} is in M_1C|b|**K**, solves b on (0,q] and vanishes beyond q. This holds for infinitely many q; use (a) with M = M_1C. []

## 4. Theorem D (even with ||f|| <= 1 and ||x_j|| = 1)

Let a_j = 1/(2j): a is in l^2_+, |a|^2 = pi^2/24 < 1, and a is not in l^1. Let e_j be the unit vectors of l^2 and g_n = a1_{(0,n]}, n >= 1. Define T: l^1(N) x l^1(N) -> l^2 (norm of the product: |alpha|_1 + |gamma|_1) by
  T(alpha,gamma) = sum_j alpha_j e_j + sum_n gamma_n g_n.
|e_j| = 1, |g_n| <= 1, so ||T|| <= 1. Let X = (l^1 x l^1)/ker T with the quotient norm: a separable Banach space over K (= R or C). T induces an injective linear map x: X -> l^2 of norm <= 1; let x_j be its coordinates. Then sum_j|x_j(f)|^2 <= ||f||^2, and ||x_j|| = 1, because the class of (e_j,0) has norm <= 1 and x_j = 1 there.
*Finite J:* let n = max J and f = class of (0,e_n). Then ||f|| <= 1 and x_j(f) = a_j for j <= n; so f solves a on J.
*No solution on N:* let f be the class of (alpha,gamma). For all j
  x_j(f) = alpha_j + a_j sum_{n>=j} gamma_n.
Since gamma is in l^1 there is j_0 with |sum_{n>=j} gamma_n| <= 1/2 for j >= j_0. If |x_j(f)| >= a_j for all j, then |alpha_j| >= a_j/2 for j >= j_0, so a would be in l^1, a contradiction. **Theorem D is proved.** []

## 5. Theorem B

**5.1. (FD-U) implies N142 with C' = psi(128C^2)/C.** Let X be finitely C-large (so C >= 1), b in l^2_+, |b| = 1. Put kappa = 4C, s_k = kappa^{-(k-1)} (k >= 1), e_0 = 1/(8C).

*Blocks.* t_0 = 0 < t_1 < t_2 < .., I_k = (t_{k-1},t_k], G_k a finite subset of the unit ball of X such that for every beta >= 0 supported in (0,t_k] some g in G_k has (1+e_0)C|beta||x_j(g)| >= beta_j for j <= t_k (Lemma 1(a), divided by (1+e_0)C); tau^k_j = max_{G_k}|x_j(g)|, tau^k in l^2. For k = 2,3,.. choose t_{k-1} (after t_i, G_i, i <= k-2) so large that
  |b1_{>t_{k-1}}| <= e_0 2^{-k} s_k,   s_i|tau^i 1_{>t_{k-1}}| <= e_0 2^{-k-i} s_k for i <= k-2.          (5.1)
*Coordinates.* Gamma_k = absolutely convex hull of G_k (compact), E_k = span G_k with the norm |.|_k = gauge of Gamma_k. For u in E_k: ||u|| <= |u|_k and |x_j(u)| <= tau^k_j|u|_k. Let Z be the l^2-sum of the finite-dimensional spaces E_k; for u = (u_k) in Z let
  Tu = sum_k s_k u_k in X,   z_j(u) = s_k^{-1} x_j(Tu) = sum_l (s_l/s_k) x_j(u_l)  for j in I_k.
T is compact (norm limit of its restrictions to finitely many E_k, because sum s_k^2 < oo), Z is reflexive, so T maps balls of Z onto norm compact sets.

*Size:* |z(u)| <= (kappa+2)|u|_Z.          (5.2)
For fixed k the l^2-norm of z(u) on I_k is at most sum_{l>=k} kappa^{-(l-k)}|u_l|_l + kappa|u_{k-1}|_{k-1} + sum_{l<=k-2} (s_l/s_k)|tau^l 1_{I_k}||u_l|_l. The third sum is <= e_0 2^{-k}|u|_Z by (5.1). Taking l^2-norms in k (convolution with an l^1-sequence for the first sum): |z(u)| <= (1/(1-1/kappa) + kappa + e_0)|u|_Z <= (4/3 + kappa + 1/8)|u|_Z.

*Bodies.* For n >= 1 let K_n = {(kappa+2)^{-1}(z_j(u))_{j<=t_n} : |u|_Z <= 1}. It is absolutely convex, compact (the ball of Z is weakly compact) and contained in the unit ball by (5.2). Let A_n (B_n) be the union of the I_k, k <= n, k odd (even).

*K_n is 128C^2-large on A_n and on B_n.* Take A_n (B_n is the same with even k). Let beta >= 0 be supported in A_n, |beta| = 1, beta(k) := |beta 1_{I_k}|. On sequences indexed by the odd k let
  (Lr)_k = sum_{i<=k-2} e_0 2^{-k-i} r_i + sum_{l>=k+2} kappa^{-(l-k)} r_l  (i, l odd),
  ||L|| <= e_0/3 + 1/(kappa^2-1) <= e_0/3 + 1/(15C^2).
So (1+e_0)C||L|| <= (9/8)(1/24+1/15) < 1/8, and the equation r = (1+e_0)C(beta(.) + Lr) has a solution r >= 0 in l^2 (Neumann series) with |r| <= (9/8)C/(1-1/8) <= 2C. For odd k <= n, from the largest one downwards, choose u_k in E_k, |u_k|_k <= r_k, with
  |x_j(u_k)| >= c^k_j := beta_j + sum_{i<k, i odd} (s_i/s_k) r_i tau^i_j + |sum_{l>k, l odd, l<=n} (s_l/s_k) x_j(u_l)|,  j in I_k.
This is possible: by (5.1) and |x(u_l)| <= |u_l|_l <= r_l, |c^k| <= beta(k) + (Lr)_k, so (1+e_0)C|c^k| <= r_k and a multiple of an element of G_k will do. Put u_k = 0 for the other k. Then |u|_Z <= |r| <= 2C, and for j in I_k, k odd, k <= n: z_j(u) = x_j(u_k) + (sum over l > k) + (sum over i < k), so |z_j(u)| >= beta_j. The vector v = (z_j(u))_{j<=t_n} lies in (kappa+2)2C K_n, and (kappa+2)2C = 8C^2+4C <= 12C^2 <= 128C^2.

*Conclusion.* By (FD-U), K_n is psi(128C^2)-large on (0,t_n]. Apply this to b~_j = b_j/s_k (j in I_k, k <= n); by (5.1) |b~|^2 <= 1 + sum_{k>=2} e_0^2 4^{-k} <= (1+e_0)^2. We get u^n in Z with |u^n|_Z <= psi(128C^2)(1+e_0) and (kappa+2)^{-1}|z_j(u^n)| >= b~_j, i.e. f_n := (kappa+2)^{-1}Tu^n satisfies |x_j(f_n)| >= b_j for j <= t_n. All f_n lie in one norm compact set, so a subsequence converges to some F in X, |x_j(F)| >= b_j for all j, and
  ||F|| <= (kappa+2)^{-1}(sum_k s_k^2)^{1/2}(1+e_0)psi(128C^2) <= (16/15)^{1/2}(9/8) psi(128C^2)/(4C+2) <= psi(128C^2)/C.
So X is C'-large for N with C' = psi(128C^2)/C. []

**5.2. Equivalence.** Let (IU) be the statement: for C >= 1 there is C'(C) < oo such that for all X, (x_j) as in the setting and all A, B in N: if X is C-large for A and for B, then X is C'(C)-large for A u B.

*(IU) => (FD-U).* Let K in B_2^m be a body, C-large on A and on B, A u B = {1,..,m}. Let X = span K with the gauge of K as norm (a finite-dimensional Banach space with closed unit ball K), x_j = j-th coordinate for j <= m, x_j = 0 for j > m. Then sum|x_j(v)|^2 <= ||v||^2 because K lies in B_2^m, and X is C-large for A and B. By (IU) every b >= 0 on {1,..,m} has some v in X, ||v|| <= C'(C)|b|, i.e. v in C'(C)|b|K, with |v_j| >= b_j. So psi(C) = C'(C) works.

*(FD-U) => (IU).* Let X be C-large for A and B, D := A u B (if D is empty nothing is to prove). For a finite S in D let K_S be the closure of {(x_j(f))_{j in S} : ||f|| <= 1} in K^S (K = R or C); it is a body in the unit ball of l^2(S), and it is C-large on A n S and on B n S. By (FD-U) it is psi(C)-large on S. Then X is C_1-large for S with C_1 := 2psi(C)+1: let b >= 0 on S, |b| = 1, d = |S|^{-1/2}; the function b_j+d on S has norm <= 2, so there is v in 2psi(C)K_S with |v_j| >= b_j+d, and a function f with ||f|| <= 2psi(C) and |x_j(f)-v_j| <= d on S solves b. So the system (x_j)_{j in D} (numbered by N; if D is finite we are done) is finitely C_1-large, and by 5.1 X is psi(128C_1^2)/C_1-large for D. The bound depends only on C. **Theorem B is proved.** []

## 6. Theorem F and Corollary 4

**6.1. (FD-S) implies N142.** Let X be finitely C-large, C_1 > C, e_1 := epsilon(C_1), C_1' := C'(C_1) the numbers of (FD-S). Let b in l^2_+, |b| = 1, 0 < q_0 <= min(1, (C_1-C)/(2C)). We construct F with ||F|| <= C_1'(1+q_0) and |x_j(F)| >= b_j for all j; this proves the claim.

*Slowly decreasing weights.* Choose d_i > 0 (i >= 1) with sum d_i = oo, sum d_i^2 <= (e_1/2)^2, d_1 <= q_0/2 (e.g. d_i = const/i). Let S_0 = 1, S_i = S_{i-1}/(1+d_i), c_i = S_{i-1}-S_i = d_i S_i > 0. As sum d_i = oo, S_i -> 0; so sum_{l>i} c_l = S_i, in particular sum_l c_l = 1. Let w_j = 2^{-j}, |w| < 1.

*Subspaces and blocks.* r_0 = 0. Given r_{l-1} (l >= 1) let E_l be a finite-dimensional subspace of X such that for every f in X there is f' in E_l with
  ||f'|| <= ||f||,  |x_j(f')-x_j(f)| <= (q_0 w_{r_{l-1}}/(2C)) ||f||  for j <= r_{l-1}          (6.1)
(E_1 = {0}; in general {(x_j(f))_{j<=r_{l-1}} : ||f|| <= 1} is totally bounded, take the span of finitely many f' in the unit ball whose images form a sufficiently fine net, and use homogeneity). Then choose r_l > r_{l-1} so large that
  |x(e)1_{>r_l}| <= (e_1/2) 2^{-(l+1)-i} S_{l+1} ||e||  for e in E_i, i <= l;   |b1_{>r_l}| <= q_0 2^{-(l+1)} S_{l+1}.          (6.2)
(The first condition is possible because the unit ball of E_i is compact and |x(e)1_{>r}| decreases to 0 as r -> oo, uniformly on it by Dini's theorem.) Let J_i = (r_{i-1},r_i].

*The normed space Z.* Fix n. Z = Z_n is the space of all bounded sequences f = (f_l)_{l>=1}, f_l in E_l. For i >= 1 put F_i(f) = S_i^{-1} sum_{l>i} c_l f_l (an average of the later terms), and
  ||f||_Z = max{ sup_l ||f_l||, ( sum_{i<=n} |x(F_i(f))1_{J_i}|^2 )^{1/2} }.
On Z consider for j in J_i, i <= n, the functionals
  y_j(f) = x_j(F_i(f)),    y'_j(f) = S_i^{-1} x_j( sum_{l>=1} c_l f_l ).
|y(f)| <= ||f||_Z by definition of the norm.

*y' is close to y.* For j in J_i: y'_j(f)-y_j(f) = S_i^{-1} sum_{l<=i} c_l x_j(f_l) = d_i x_j(f_i) + S_i^{-1} sum_{l<i} c_l x_j(f_l), since c_i = d_iS_i. The first terms have together l^2-norm <= ( sum_i d_i^2 ||f_i||^2 )^{1/2} <= (e_1/2)||f||_Z. For l < i, (6.2) (with i-1 in place of l) gives |x(f_l)1_{J_i}| <= (e_1/2)2^{-i-l}S_i||f_l||; as c_l <= 1, the second terms have on J_i norm <= (e_1/2)2^{-i}||f||_Z, together <= (e_1/2)||f||_Z. So |y'(f)-y(f)| <= e_1||f||_Z.

*Z is C_1-large for (y_j)_{j<=r_n}.* Let beta >= 0 on (0,r_n], |beta| = 1. X is C-large for (0,r_n], so there is f in X, ||f|| <= C(1+q_0), with |x_j(f)| >= beta_j + q_0w_j for j <= r_n. Let f_l in E_l belong to f by (6.1), f~ = (f_l). For j in J_i, i <= n, and l > i we have j <= r_i <= r_{l-1}, so |x_j(f_l)-x_j(f)| <= q_0w_{r_{l-1}}(1+q_0)/2 <= q_0w_j. Averaging, |x_j(F_i(f~))-x_j(f)| <= q_0w_j. Therefore |y_j(f~)| >= beta_j, sup||f_l|| <= C(1+q_0), and the second part of the norm is <= |x(f)| + q_0|w| <= C(1+q_0)+q_0. So ||f~||_Z <= C(1+2q_0) <= C_1.

*Conclusion.* By (FD-S) (applied to Z and the r_n functionals y_j, y'_j) Z is C_1'-large for (y'_j)_{j<=r_n}. Let b~_j = b_j/S_i for j in J_i, i <= n. By (6.2) |b~| <= 1/S_1 + sum_{i>=2} q_02^{-i} <= 1+d_1+q_0/2 <= 1+q_0. So there is f^n in Z_n with ||f^n||_Z <= C_1'(1+q_0) and |x_j(sum_l c_lf^n_l)| = S_i|y'_j(f^n)| >= b_j for j <= r_n. The elements g_n := sum_l c_l f^n_l lie in the set { sum_l c_l e_l : e_l in E_l, ||e_l|| <= C_1'(1+q_0) }, which does not depend on n and is norm compact (continuous image of a product of compact sets, since sum c_l < oo). A limit point F of (g_n) satisfies |x_j(F)| >= b_j for all j and ||F|| <= C_1'(1+q_0) sum c_l = C_1'(1+q_0). Since q_0 is arbitrarily small, X is C''-large for N for every C'' > C'(C_1). []

**6.2. (FD-Q3) implies (FD-S).** More precisely:

**Lemma 4.** Let C >= 1, 0 < e < 1/C and c = (1/C-e)/(1+e). If every body with "for every b >= 0 some v in the body has sum b_j|v_j| >= c|b|" is L-large on all its coordinates, then the assertion of (FD-S) holds for this C with epsilon(C) = e, C'(C) = 2L.
Proof. Let Z, x_j, x'_j (j <= m) be as in (FD-S) with this e. Let b >= 0, |b| = 1, and f in Z with ||f|| <= C, |x_j(f)| >= b_j. Then g = f/C has ||g|| <= 1 and
  sum b_j|x'_j(g)| >= sum b_j|x_j(g)| - |b||x'(g)-x(g)| >= 1/C - e.
Also |x'(g)| <= (1+e)||g||. So the closure K' of {x'(g)/(1+e) : ||g|| <= 1} in K^m is a body in B_2^m with the property in the lemma, hence L-large. Given b >= 0, |b| = 1, put d = m^{-1/2}; b_j+d has norm <= 2; there is v in 2LK' with |v_j| >= b_j+d, and g in Z with ||g|| <= 2L/(1+e), |x'_j(g)-v_j| <= d for all j. So |x'_j(g)| >= b_j and ||g|| <= 2L. []
If (FD-Q3) holds, take e = 1/(2C); then c = 1/(2C+1) and (FD-S) holds with C'(C) = 2L(1/(2C+1)). **Theorem F is proved.** []

**Corollary 4.** Let L(c_0) < oo for one c_0 < 1, and let X be finitely C-large with C < 1/c_0. Choose C_1 with C < C_1 < 1/c_0 and then e in (0,1/C_1) with (1/C_1-e)/(1+e) >= c_0 (possible, since the left side tends to 1/C_1 > c_0 as e -> 0). A body with the property for a c >= c_0 has it for c_0, so it is L(c_0)-large, and Lemma 4 gives the assertion of (FD-S) for the single constant C_1, with epsilon(C_1) = e, C'(C_1) = 2L(c_0). The proof in 6.1 uses (FD-S) only for the constant C_1. Hence X is C'-large for N for every C' > 2L(c_0). []

## 7. Theorem G and Corollary 5

**Proof of Theorem G.** Let r^i_j = ||x_j o S_i - d^i_jx_j||, B >= 1 with sum_j (r^i_j)^2 <= B^2 for all i. For fixed j, r^i_j <= ||x_j o S_i-x_j|| + (1-d^i_j)||x_j|| -> 0 as i -> oo. Let b in l^2_+, |b| = 1, and 0 < q < 1/(6C). Weights as in 6.1, now written A_k: numbers t_k > 0, sum t_k = oo, B^2 sum t_k^2 <= q^2, t_1 <= q; A_0 = 1, A_k = A_{k-1}/(1+t_k), c_k = A_{k-1}-A_k = t_kA_k; then A_k -> 0 and sum_{l>k} c_l = A_k.

*Choice of i_k and T_k.* T_0 = 0. For k = 1,2,.. choose first i_k such that
  d^{i_k}_j >= 1-q  and  r^{i_k}_j <= q 2^{-k} T_{k-1}^{-1/2}  for all j <= T_{k-1}          (7.1)
(finitely many j; no condition for k = 1), then T_k > T_{k-1} such that
  |r^{i_l} 1_{>T_k}| <= q 2^{-(k+1)-l} A_{k+1} for l <= k,   |b1_{>T_k}| <= q 2^{-(k+1)} A_{k+1}.          (7.2)
Let W = sum_k c_k S_{i_k} (convergent in operator norm). ||W|| <= lambda, and W is weakly compact, because finite linear combinations and norm limits of weakly compact operators are weakly compact. For f in X
  x_j(Wf) = D_jx_j(f) + e_j(f),  D_j = sum_k c_kd^{i_k}_j,  |e_j(f)| <= e_j||f||,  e_j := sum_k c_k r^{i_k}_j.
*Estimates.* Let T_{k-1} < j <= T_k. By (7.1), D_j >= sum_{l>k} c_l(1-q) = (1-q)A_k > 0. Further
  e_j/A_k = t_kr^{i_k}_j + A_k^{-1}sum_{l>k} c_l r^{i_l}_j + A_k^{-1}sum_{l<k} c_l r^{i_l}_j   (k = k(j)).
The l^2-norm over all j of each of the three terms is <= q: for the first one it is <= (sum_k t_k^2B^2)^{1/2}; the second one is <= sup_{l>k} r^{i_l}_j <= q2^{-k-1}T_k^{-1/2} on (T_{k-1},T_k], so its norm there is <= q2^{-k-1}; the third one has there norm <= sum_{l<k} q2^{-k-l} <= q2^{-k} by (7.2) with k-1 in place of k. So
  |(e_j/D_j)_j| <= 3q/(1-q),   |(b_j/D_j)_j| <= (1-q)^{-1}(1/A_1 + sum_{k>=2} q2^{-k}) <= (1+2q)/(1-q).
*Conclusion.* Let R = C(1+2q)/(1-q-3qC) and beta_j = (b_j+Re_j)/D_j. Then C|beta| <= C(1+2q+3qR)/(1-q) = R. For n >= 1 let f_n solve beta on (0,n], ||f_n|| <= C|beta| <= R. For j <= n: |x_j(Wf_n)| >= D_jbeta_j - e_jR = b_j. The sequence Wf_n lies in W(R ball of X), which is relatively weakly compact; by the Eberlein-Smulian theorem a subsequence converges weakly to some F in X, ||F|| <= lambda R, and |x_j(F)| >= b_j for all j. As q -> 0, R -> C. So X is C'-large for N for every C' > lambda C. **Theorem G is proved.** [] (The hypothesis d^i_j = 0 for j >= j(i) was not used.)

**Proof of Corollary 5.** Let Q be the infinite set of the q in the hypothesis, r^q_j = max_{y in G_q}|x_j(y)| for j > q and 0 for j <= q (G_q the given finite set), so |r^q| <= B; let B >= 1. Let |b| = 1, 0 < z < 1/(6C). Weights as above with z instead of q: t_k > 0, sum t_k = oo, B^2 sum t_k^2 <= z^2, A_0 = 1, A_k = A_{k-1}/(1+t_k), c_k = t_kA_k, sum_{l>k}c_l = A_k. Choose q_0 = 0 < q_1 < q_2 < .. in Q with q_k >= 4^k/z^2 and
  |r^{q_l}1_{>q_k}| <= z 2^{-(k+1)-l}A_k for l < k,   |b1_{>q_k}| <= z 2^{-(k+1)}A_k.          (7.3)
Let R > 0 and f in X, ||f|| <= R. By (i) (applied to f/R) choose y_k in G_{q_k} with |R x_j(y_k)-x_j(f)| <= R/q_k for j <= q_k, and put F = R sum_k c_ky_k, ||F|| <= RM. For q_{k-1} < j <= q_k:
  |x_j(F) - A_{k-1}x_j(f)| <= R e_j,  e_j := A_{k-1}/q_k + sum_{l<k} c_lr^{q_l}_j
(split the sum into l >= k, where sum c_l = A_{k-1} and j <= q_k <= q_l, and l < k, where j > q_l). With D_j := A_{k-1} (j in (q_{k-1},q_k]) we get
  e_j/D_j <= 1/q_k + t_{k-1}r^{q_{k-1}}_j + A_{k-1}^{-1}sum_{l<k-1} c_lr^{q_l}_j   (c_{k-1} = t_{k-1}A_{k-1}; the last two terms are absent for k = 1),
and the l^2-norms of the three terms are <= (sum 1/q_k)^{1/2} <= z, <= (B^2 sum t_k^2)^{1/2} <= z, <= (sum_k z^2 4^{-k})^{1/2} <= z. So |(e_j/D_j)| <= 3z, and |(b_j/D_j)| <= 1 + sum_{k>=2} z2^{-k} <= 1+z by (7.3).
Let R = C(1+z)/(1-3zC) and beta_j = (b_j+Re_j)/D_j; then C|beta| <= C(1+z+3zR) = R. For n >= 1 let f_n solve beta on (0,n], ||f_n|| <= R, and let F_n = R sum_k c_ky^n_k belong to f_n as above. For j <= n: |x_j(F_n)| >= D_jbeta_j - Re_j = b_j. The sets G_{q_k} are finite; along a subsequence y^n_k is finally constant (= y_k) for every k, and F_n -> F = R sum_k c_ky_k in norm (sum c_k < oo). So |x_j(F)| >= b_j for all j, ||F|| <= RM, and R -> C as z -> 0. []

## 8. Theorem A' (with the function h of Section 2)

Let a in l^2_+, |a| = 1 (a = 0 is trivial), s(q) := sum_{q<j<=h(q)} a_j^{2/3}, liminf s(q) = 0, C' > C >= C_*. Let e_0 in (0,1] with C_*(1+e_0)(1+3e_0) <= C', M_0 = C_*(1+e_0); take the R_k of Section 1 for this M_0, e_0 and B_0 = 1+e_0/2.

*Small functions for the gaps.* For a finite gap H = (q,h(q)] with s(q) > 0 and a number L > 0 let beta_j = L a_j^{1/3} (j in H); |beta|^2 = L^2 s(q). Let g* in X solve beta on H, ||g*|| <= 2C_* L s(q)^{1/2} (X is 2C_*-large for finite sets). If H = (q_k,h(q_k)], we take L = 4^{k+1}s(q_k); then
  sum_{j in H, a_j>0} 2a_j/beta_j = 2s(q_k)/L = 2*4^{-k-1},   ||g*_k|| <= 2C_* 4^{k+1} s(q_k)^{3/2}.          (8.1)
If s(q_k) = 0 put g*_k = 0.

*Choice of q_k.* We choose q_1 < q_2 < .., q_k > h(q_{k-1}), q_k >= 1/e_0, successively such that ||g*_k|| <= n_k := min(e_0 2^{-k-1}, R_{k+1} 2^{-k-4}) (possible by (8.1), since liminf s = 0; the R_k are fixed), and such that further "large enough" conditions named below hold. Put h_0 = 0, h_k = h(q_k),
  I_k = (h_{k-1},q_k],  H_k = (q_k,h_k],  G_k = G_{q_k},  tau^k_j = max_{G_k}|x_j(g)| for j > h_k, 0 otherwise.
N is the disjoint union of all I_k and H_k. Let a^_j = a_j + sum_k |x_j(g*_k)|; |a^| <= 1 + sum n_k <= 1+e_0/2 = B_0.
*(1.3) for b = a^.* For k >= 2: |a^ 1_{I_k}| <= |a1_{>q_{k-1}}| + sum_{i<=k-2}|x(g*_i)1_{>q_{k-1}}| + sum_{i>=k-1} n_i. The last sum is <= sum_{i>=k-1} R_{i+1}2^{-i-4} <= R_k/8; the other terms are <= R_k/8 if q_{k-1} is large, given q_1..q_{k-2}. The condition on the tau^i is satisfied for large q_{k-1} exactly as in Section 2 (|tau^{k-1}| <= 1/q_{k-1}).
*The blocks.* Lemma 2 with b = a^ on J = union of the I_k gives F_0 in X with ||F_0|| <= M_0(B_0+2e_0) and |x_j(F_0)| >= a^_j for j in J. For every t = (t_k) in [0,1]^N let F_t = F_0 + sum_k t_k g*_k. Then ||F_t|| <= M_0(1+5e_0/2) + e_0/2 <= M_0(1+3e_0) <= C', and for j in J: |x_j(F_t)| >= a^_j - sum_k|x_j(g*_k)| = a_j, whatever t is.

*The gaps.* Let the t_k be independent and uniformly distributed on [0,1]. Let j be in H_k, a_j > 0. Then x_j(F_t) = u + t_k x_j(g*_k), where u does not depend on t_k, and |x_j(g*_k)| >= beta_j > 0. For fixed t_i (i != k) the set of real t_k with |u + t_kx_j(g*_k)| < a_j lies in an interval of length <= 2a_j/beta_j. So the probability of |x_j(F_t)| < a_j is <= 2a_j/beta_j. By (8.1) the sum of these numbers over all j in all gaps is <= sum_k 2*4^{-k-1} = 1/6 < 1. Hence for some t all inequalities |x_j(F_t)| >= a_j, j in the gaps, hold; for j in J they hold for every t. **Theorem A' is proved**, with the same h as in Theorem A. []

## 9. Theorem E

Notation: (V1) V(y) in C|y|K, so |V(y)| <= C|y|; (V2) |V(sum y_i)-sum V(y_i)| <= e sum|y_i|; (V3) |<V(y),y'>-<V(y'),y>| <= e|y||y'|; (V4) <V(y),y> >= c_0|y|^2 if supp y in A or in B; (V5) eB_2^m in CK; here e is the epsilon of the statement. Q(y) := <V(y),y>. Let b >= 0, |b| = 1. We look for v in (72C/c_0)K with |v_j| >= b_j.

*Large e.* If e >= c_0/72, take v = b: b in B_2^m = e^{-1}(eB_2^m) in (C/e)K in (72C/c_0)K. From now on t := e/c_0 < 1/72.

*First choice of signs.* Among the vectors (s_jb_j), s_j = +-1, let y_0 be one with the largest Q(y_0).

*Second choice.* For S in {1,..,m} let n(S) = |b1_S|, w_S = -2y_01_S (so |w_S| = 2n(S), and y_0+w_S is y_0 with the signs on S reversed), and
  P(S) = 2<V(y_0),w_S> + Q(w_S) - c_0 n(S)^2.
Let S be a set with the largest P(S), n = n(S), w = w_S,
  v = V(y_0)+V(w) in C(1+2n)K,   y = y_0+w.

*Step 1: n^2 <= t(1+4n), hence n < 0.16 and n^2 <= 1.64 t.* By (V2) V(y_0+w) = V(y_0)+V(w)+r, |r| <= e(1+2n), and |y_0+w| = 1. By (V3) <V(w),y_0> >= <V(y_0),w> - 2en. So
  Q(y_0) >= Q(y_0+w) >= Q(y_0) + 2<V(y_0),w> + Q(w) - 2en - e(1+2n),
i.e. 2<V(y_0),w>+Q(w) <= e(1+4n). Since P(S) >= P(empty set) = 0, c_0n^2 <= e(1+4n). The function n^2-(1+4n)/72 is increasing for n >= 1/36 and positive at n = 0.16; so n < 0.16.

*Step 2.* Let R be contained in one of the four sets A\S, B\S, A n S, B n S, and let p = |b1_R|. Then
  <v, y1_R> >= (3c_0/4)p^2 - e[ np + (n+p)(n^2+p^2)^{1/2} ].          (9.1)
*Case R in A\S or B\S.* Let S' = S u R, z = w_R, so w_{S'} = w+z. By (V2) V(w+z) = V(w)+V(z)+r, |r| <= 2e(n+p); |w+z| = 2(n^2+p^2)^{1/2}; by (V3) <V(z),w> >= <V(w),z>-4enp; by (V4) Q(z) >= 4c_0p^2. Hence
  0 >= P(S')-P(S) = 2<V(y_0),z> + Q(w+z)-Q(w) - c_0p^2 >= 2<v,z> + 3c_0p^2 - 4e[ np+(n+p)(n^2+p^2)^{1/2} ],
and z = -2y_01_R = -2y1_R, so 2<v,z> = -4<v,y1_R>. This is (9.1).
*Case R in A n S or B n S.* Let S' = S\R, z = w_R, so w_{S'} = w-z. By (V2) V(w-z) = V(w)+V(-z)+r, |r| <= 2e(n+p); |w-z| <= 2n; <V(-z),w> >= -<V(w),z>-4enp; Q(-z) >= 4c_0p^2. Hence
  0 >= P(S')-P(S) = -2<V(y_0),z> + Q(w-z)-Q(w) + c_0p^2 >= -2<v,z> + 5c_0p^2 - 4e[ np+(n+p)n ].
Here z = -2y_01_R = +2y1_R (because y = -y_0 on S), so -2<v,z> = -4<v,y1_R> and (9.1) follows (even with 5c_0/4).

*Step 3: the bad set is small.* Let Bad = {j : b_j > 0, y_jv_j < (c_0/4)b_j^2} and let R be one of its four pieces, p = |b1_R|. Then <v,y1_R> <= (c_0/4)p^2, and (9.1) gives p^2 <= 2t[np+(n+p)(n^2+p^2)^{1/2}]. If n = 0, then p^2 <= 2tp^2, so p = 0. If n > 0, let x = p/n; as (1+x^2)^{1/2} <= 1+x,
  x^2 <= 2t(x+(1+x)^2) = 2t(1+3x+x^2) <= (1+3x+x^2)/36,
which forces x < 1/4 (x^2-(1+3x+x^2)/36 is increasing for x >= 1/20 and positive at 1/4), and then x^2 <= 2t*1.8125, x <= 1.91 t^{1/2}. With n <= 1.29 t^{1/2} we get p <= 2.5t, and |b1_Bad| <= 2*2.5t = 5t.

*Step 4: correction.* Let g_j = (c_0/4)b_j sgn(v_j) for j in Bad (sgn 0 := 1), g_j = 0 otherwise. |g| <= (5/4)c_0t = (5/4)e, so g is in (5/4)CK by (V5). For j in Bad |v_j+g_j| >= (c_0/4)b_j; for the other j with b_j > 0 |v_j+g_j| = |v_j| >= (c_0/4)b_j. So (4/c_0)(v+g) solves b and lies in (4/c_0)C(1+2n+5/4)K, contained in (4/c_0)(2.57)CK, contained in (11C/c_0)K. Hence K is (72C/c_0)-large (and even 11C/c_0-large if e < c_0/72). **Theorem E is proved.** []

## 10. Corollary 3 (with C'(C) = 3600 C^7)

Let K satisfy (T1)-(T3), C >= 1, 0 < e <= 1 (e = epsilon). For v in R^m write v = (v_A,v_B). By homogeneity (T2) gives: v in rK, v_B = 0 => |v_A| <= Cer; and v_B = 0 => v in (C/e)|v|K.

*Large e: e > 1/(48C^5).* Let |b| = 1. By (T1) take v in CK with v_B = b1_B, and g with g_j = b_j sgn(v_j) (sgn 0 := 1) on A, g_B = 0. Then |g| <= 1, g in (C/e)K in 48C^6K, and v+g solves b. So K is (C+48C^6)-large, and C+48C^6 <= 49C^7. From now on e <= 1/(48C^5). Put d := 2C^2e, so d <= 1/(24C^3).

*A selection.* For beta in R^B choose W(beta) in C|beta|K with W(beta)_B = beta, W(s beta) = sW(beta) for real s (choose W on one half of the unit sphere and extend), W(0) = 0. Let Om(beta) = W(beta)_A; |W(beta)| <= C|beta|. For beta = sum beta_i (finite sum) W(beta)-sum W(beta_i) lies in 2C(sum|beta_i|)K and vanishes on B, so by (T2)
  |W(sum beta_i) - sum W(beta_i)| <= d sum|beta_i|.          (10.1)
*An approximate adjoint.* Let y in R^A and f_y(beta) = <y,Om(beta)>, a homogeneous function on R^B with |f_y(sum beta_i)-sum f_y(beta_i)| <= d|y| sum|beta_i|. Put p(beta) = inf{ sum_i (f_y(beta_i)+d|y||beta_i|) : beta = sum beta_i }. Then f_y <= p <= f_y + d|y||.|, p is subadditive and positively homogeneous, p(0) = 0. By the Hahn-Banach theorem there is a linear functional l <= p; from l(beta) <= f_y(beta)+d|y||beta| and l(beta) = -l(-beta) >= f_y(beta)-d|y||beta| we get a vector Om*(y) in R^B with
  |<Om*(y),beta> - <y,Om(beta)>| <= d|y||beta|   for all beta;   Om*(0) = 0.          (10.2)
*Definition of V.* For y in R^m let W*(y) = Om*(y_A)+y_B in R^B and V(y) = W(W*(y)).
By (10.2) |Om*(y)| <= (C+d)|y|, so |W*(y)| <= (C+1+d)|y| <= 3C|y|. We check the hypotheses of Theorem E with
  C_E = 25C^5,  e_E = 6Cd = 12C^3e (<= 1/(4C^2)),  c_E = 1/(2C^2).
(V1) V(y) in C|W*(y)|K in 3C^2|y|K.
(V2) Let y = sum y_i, u_i = W*(y_i), g = W*(y)-sum u_i = Om*(y_A)-sum Om*((y_i)_A). Since f_y is linear in y, (10.2) gives |g| <= d|y|+d sum|y_i| <= 2d sum|y_i|. By (10.1) |W(g+sum u_i)-W(g)-sum W(u_i)| <= d(|g|+sum|u_i|), and |W(g)| <= C|g|. So |V(y)-sum V(y_i)| <= d(2d+3C+2C)sum|y_i| <= 6Cd sum|y_i|.
(V3) With u = W*(y): <V(y),y'> = <Om(u),y'_A>+<u,y'_B>, and by (10.2) |<Om(u),y'_A>-<Om*(y'_A),u>| <= d|y'||u|. So
  |<V(y),y'> - <W*(y),W*(y')>| <= 3Cd|y||y'|,          (10.3)
and (V3) holds with 6Cd.
(V4) By (10.3) <V(y),y> >= |W*(y)|^2-3Cd|y|^2, and 3Cd <= 1/(8C^2). If supp y in B, W*(y) = y and <V(y),y> >= (7/8)|y|^2 >= c_E|y|^2. If supp y in A, take v in K from (T3), <y,v_A> >= |y|/C, and beta = v_B, |beta| <= 1. v-W(beta) lies in (1+C)K and vanishes on B, so |v_A-Om(beta)| <= Ce(1+C) <= d. Hence <Om*(y),beta> >= <y,Om(beta)>-d|y| >= (1/C-2d)|y| >= (11/(12C))|y|, |W*(y)| = |Om*(y)| >= (11/(12C))|y| and <V(y),y> >= (0.84-0.125)C^{-2}|y|^2 >= c_E|y|^2.
(V5) Let |w| <= e_E. W(w_B) is in Ce_EK in CK, and w-W(w_B) vanishes on B and has norm <= (1+C)e_E <= 24C^4e, so it is in 24C^5K by (T2). So w is in (C+24C^5)K in 25C^5K.
Theorem E (A, B as here) shows that K is 72C_E/c_E = 3600C^7-large. Together with the case of large e: **Corollary 3 holds with C'(C) = 3600 C^7**, independent of e and m. [] (If A or B is empty the argument remains correct.)

## 11. Summary

**Main ideas.** (1) *Gluing from the far end* (Lemma 2: Theorems A, A', C(a)). The part that solves a block may spoil all earlier blocks, so the parts are chosen from the last block to the first one; since every block uses a finite set of functions, the number of blocks can tend to infinity. A gap (q,h(q)] is needed only because a finite set of solutions for (0,q] has small tails only beyond h(q). (2) *Theorem A'*: on the gaps a small random multiple of one fixed function; the exponent 2/3 is what the choice beta_j = L a_j^{1/3} gives. (3) *Theorem B*: coordinates of the k-th block divided by (4C)^{-(k-1)}; then the solutions stay in a multiple of the unit ball of l^2 although they are uncontrolled on the next block, and all solutions lie in one norm compact set. (4) *Theorems F, G, Corollary 5*: averages with slowly decreasing weights S_i, c_i = d_iS_i, sum d_i^2 small, sum d_i = oo; the uncontrolled part of the i-th function meets the coordinate block J_i with relative weight d_i only, so it is a small perturbation in l^2. (5) *Theorem E*: Bang's choice of signs twice; the second maximization P(S), relative to the fixed vector V(y_0), reduces the exceptional set from order (e/c_0)^{1/2} to order e/c_0, where eB_2^m in CK repairs it. (6) *Theorem D*: a quotient of l^1 with a not in l^1.

**Points that decide the validity.** The passage n -> oo in Lemma 2; the bound (5.2) together with |r| <= 2C in Section 5; the estimate |y'-y| <= e_1||.||_Z and the C_1-largeness of Z in 6.1; inequality (9.1).

**Remarks.** Theorem E holds with 11C/c_0 when epsilon < c_0/72. In Theorem B the bodies are even 12C^2-large. In Theorem G the condition d^i_j = 0 for j >= j(i) is superfluous.

**Tools quoted without proof (all classical).** Ramsey's theorem, Hahn-Banach, Eberlein-Smulian, Dini's theorem, weak compactness of bounded closed convex sets in reflexive spaces, closedness of the class of weakly compact operators.

**Not done / not checked.** No numerical experiments were made. Nothing is claimed about novelty, about N142 itself, or about the truth of (FD-Q3), (FD-U), (FD-S).

**Level.** All statements at level 1; no level 2 request was needed.

Finished: 30 December 2026, 05:05 PT.
