Curated by Paata Ivanisvili

# Problem N162 (Andrievskii-Nazarov), constructor B, eighth report, version 2: |w_n'(x_k)| >= exp( -C log^2 n (loglog n)^7 ) ||w_n|| for every uniformly perfect set

Folder leja-general-3. 30 December 2026. Version 2 of constructor_B8.md, prepared by the integrator: the five cosmetic remarks of the hostile audit are carried out (list in Section 9). Uses constructor_B7.md (Sections 2 and 3) and the definition (2.1) of the occupation density in constructor_B6.md; otherwise self-contained.

**STATUS.** Hostile audit (audit_hostile_B8.md): Theorems 1 and 2 and all lemmas VALID, five cosmetic remarks. Blind reconstruction (blind_reconstruction_B8.md): Theorems 1 and 2 PROVED at **level 2** (the reader had tried before from the statements alone and was stuck; then he received the statements of the key steps, `blind_level2_B8.md`, and proved all of them). In three steps his constants are different; this has no effect on the theorems, see Section 8.

## 1. Claims

K is an infinite compact set in the plane, diam K <= 1, (x_i) a tau-Leja sequence of K, ell = log(1/tau), w_t, M_t, h_t, D(l,t) as in B7, delta_N = min{ |x_i-x_l| : 0 <= i < l <= N }, and
    L = log(1/delta_N) + log N + 10 .

> **Theorem 1.** For N >= 2 and 0 <= j < N:   log( ||w_N||_K / |w_N'(x_j)| ) <= C(ell) L log N (log L)^7 .

> **Theorem 2.** If K is uniformly perfect, then for n >= 3 and 0 <= k < n
>     |w_n'(x_k)| >= exp( -C log^2 n (loglog n + 1)^7 ) ||w_n||_K ,   Lambda_n <= exp( C log^2 n (loglog n + 1)^7 ),   C = C(K,tau).

Theorem 2 follows from Theorem 1 as in B7, Section 4 (L <= C log n). If K is regular and n G_K(d) <= 1, then L <= C log(en/d), so the logarithm in Theorem 1 is <= C l^2 (log l)^7 with l = log(en/d).

> **Corollary (hostile auditor).** For every infinite compact K, diam K <= 1, every tau-Leja sequence and n >= 2:   log Lambda_n <= C(ell) L log n (log L)^7, L with N = n. No regularity of K is needed; K may have capacity zero.

*Proof.* Let z in K and k < n. If |z-x_k| <= delta_n/n, then |w_n(z)/((z-x_k)w_n'(x_k))| = prod_{i != k} |1+(z-x_k)/(x_k-x_i)| <= (1+1/n)^{n-1} < e. If |z-x_k| > delta_n/n, this quotient is <= (n/delta_n) ||w_n||_K/|w_n'(x_k)|. Sum over k and use Theorem 1. QED

*What is new.* B7 has the exponent 3 (one factor log n is the self-energy of the nodes). Here the chain is replaced by a chain with "fat" targets, whose cost per step is a power of log L, while the Green functions of the exact chain of B7 are kept for counting.

*Idea.* W is a planar Brownian motion that is stopped near clusters of later nodes and pauses there. (1) Its cost: D(j,N) <= (cost per landing) x (number V of landings). (2) V is estimated by an energy inequality on the level sets of the Green function psi_k of the complement of small discs about the nodes which come after a dyadic time block: V^2 <= C J sum psi_k(x_a), J = number of level sets that are met.
(3) sum psi_k(x_a) is at most log N times max D (exact identity of B7), and J <= C log N loglog. So max D <= (loglog)^C ( log N (max D)^{1/2} + L log N ).

## 2. Notation and facts from B7

kap = 1 + [log_2 N]; B_k = {s : 2^k <= N-s < 2^{k+1}}, 0 <= k < kap; S(k) = {s <= N : N-s < 2^k} (the nodes after the block k). Constants C, c > 0 are absolute or depend only on ell. We put
    M = L^20,   A = L^30,   a = log A = 30 log L,   eps = delta_N/(1000 A),   Lam = 2 log(1/eps)  (<= C L).
L >= 10, so A >= 100 M. B7 is applied with this eps (B7 only needs |x_i-x_l| >= 22 eps). Hmax = ell + max(0, Dmax + log 1/eps), Dmax = max_{0<=l<t<=N} D(l,t).
Fix j < N. From B7 we take for the exact record chain started at j: numbers Q, Gam >= 0 with
    D(j,N) <= (1+ell) Q - Gam ,                                                                                          (2.1)
    Q <= C ( E_1 + (E_1 kap Hmax)^{1/2} + (E_1 Gam)^{1/2} ),    E_1 <= C Lam kap ( log(2 + Lam kap + Hmax) + log(1+Gam) ) ,                  (2.2)
    Dmax <= C Lam kap^2 log(2+Lam kap) <= C L^4 .                                                                        (2.3)
((3.6), (3.7), the bound for E_1 in 3.4, and (3.10) of B7.)
Let D_k = C \ (union of the closed discs with radius 2eps about x_i, i in S(k)), g_k(z,w) the Green function of D_k (D_k contains infinity), psi_k = g_k(x_j,.) for k with j not in S(k). For k' <= k: D_k is a subset of D_{k'} and psi_k <= psi_{k'}.

**Lemma 1.** For 0 <= k_2 <= k_1 < kap:  sum of psi_{k_2}(x_t) over t > j in B_{k_2} u ... u B_{k_1}  is  <= Hmax + (1+ell) Q + 2^{k_1-k_2+1} Gam. For k_1 = k_2 = k the right side can be replaced by Hmax + (1+ell) Q_k + 2 Gam_k with sum_k Q_k = Q, sum_k Gam_k = Gam.
*Proof.* Let [t_0,t_1) be the union of the blocks (t_0 >= j), S* = S(k_2) = {t_1,...,N}, and let G^{S*} be the function of B7, Lemma 2. As a function of w, G^{S*}(x_j,w) is >= 0 on D_{k_2}, harmonic there except for the pole log 1/|w-x_j|, and bounded at infinity. So psi_{k_2} <= G^{S*}(x_j,.) on D_{k_2}. With the notation of B7: nu_{t+1} = pi^{x_j,S_t},
and by (2.1), (2.3) of B7 its potential at the nodes of S_t is log 1/|x_j-x| + sum_{r<=t} p_r c_r; so c^{S_t}(x_j) = sum_{r<=t} p_r c_r. Insert this and the definition of G^S into (2.5) of B7, summed from t+1 to t_1-1: for j < t < t_1
    G^{S*}(x_j,x_t) = G_t(j,t) + sum_{t<s<t_1} p_s G_s(s,t),   G_t(j,t) = lambda_t p_t .
Sum over t. The double sum is estimated in B7, 3.1 (second line, and (3.2)): it is <= Hmax + ell V + 2^{k_1-k_2+1} Gam (V <= Q), and sum lambda_t p_t <= Q. QED

## 3. The chain with fat targets

**3.1 Clusters.** Let b < N, X = x_b, E = E_b = {x_{b+1},...,x_N}. A non-empty set C in E is *isolated* if diam C <= dist(C, (E u {X}) \ C)/(20A); then d(C) = dist(C, (E u {X}) \ C)/A. One-point sets are isolated. If two isolated sets intersect, one contains the other (B6, 2.1: v in both, u in C \ C', u' in C' \ C give |v-u| <= diam C <= |v-u'|/(20A) <= diam C'/(20A) <= |v-u|/(20A)^2).
So the maximal isolated sets C_1,C_2,... form a partition of E. Let d_i = d(C_i), Y_i = the point of C_i with the largest index. Then
    |x-Y_i| <= d_i/20 (x in C_i),   |Y_i-Y_m| >= A max(d_i,d_m) (i != m),   |X-Y_i| >= A d_i,   d_i >= delta_N/A = 1000 eps .                           (3.1)
S_i, S_i' are the circles |z-Y_i| = d_i, |z-Y_i| = M d_i. The discs B(Y_i, A d_i/2) are disjoint and do not contain X. Let R_s = dist(x_s, {x_i : i > s}) for s < N. If Y_i = x_s, then all nodes with larger index are outside of C_i, so
    d_i <= R_s/A   and   M d_i <= R_s/100 .                                                                               (3.2)
**3.2 A jump.** W is a planar Brownian motion started at X, or uniformly on a circle |z-X| = r, r <= R_b/100 (this makes no difference for the first hit of the circles S_i, since these do not meet B(X, 0.9 R_b)). Run W until it hits one of the circles S_i, at w, then until it hits S_i', at v. The law of v has a density p(w,v) with respect to the uniform probability on S_i', and
kM := (M-1)/(M+1) <= p <= 1/kM. Accept v with the probability kM/p(w,v). An accepted v is uniformly distributed on S_i', and given w the probability of acceptance is kM. If v is accepted, the jump ends with the *landing* at Y_i, and W waits at v. If not, this is a *failure*, and W goes on until it hits a circle S_m again, and so on. A jump without failure is called *clean*. P(not clean) = 1-kM <= 2/M.
**Lemma 2 (neutrality).** Let Y be the landing point (failures allowed). There is gamma >= 0 such that for x in E: E[ log|Y-x| ; Y != x ] <= log|X-x| - gamma + P(Y=x)( 1 - log d(x) ), where d(Y_i) = d_i. (If x is not one of the points Y_i, then P(Y=x) = 0.)
*Proof.* Let x be in C_m. W is in the disc B(Y_m,d_m), which contains x, only between a hit of S_m and the next hit of S_m'. Let H_m be the mean number of hits of S_m; P(Y=Y_m) = kM H_m. Let Lo(x) be the occupation density of W up to the acceptance, normalised by E log|v_end-x| = log|X-x| + Lo(x) - gamma, gamma >= 0 independent of x (B6, (2.1)). With Y_m = 0, d_m = 1, |w| = 1, |x| <= 1/20 the
Green function of the disc of radius M is log( |M^2-conj(x)w|/(M|w-x|) ) <= log(1.06 M). So Lo(x) <= P(Y=Y_m) (1+2/(M-1)) log(1.06M) <= P(Y=Y_m)(log M + 0.2). Given the landing at Y_i the mean of log|v_end-x| is max( log|Y_i-x|, log(M d_i) ). For i != m this is log|Y_i-x|. For i = m and x != Y_m it is >= log|Y_m-x| + log(20M). Hence for x != Y_m
E log|Y-x| <= log|X-x| - gamma + P(Y=Y_m)( log M + 0.2 - log(20M) ) <= log|X-x| - gamma, and for x = Y_m  E[log|Y-x|; Y != x] + P(Y=x) log(M d_m) <= log|X-x| - gamma + P(Y=x)(log M + 0.2). QED

**3.3 The clean chain.** Start at j; from x_b, b < N, make a jump; if it is clean and lands at x_a, go on from x_a (at the "time" a, W waits at v until then); if it is not clean, the chain is killed. It ends at N. Let p_b be the probability that b is visited, V = sum_{j<=b<N} p_b, and let d_b(a) = d_i if the jump from b lands at x_a = Y_i. Let
    Cost = E sum log( |x_a-x_b| / d_b(a) ),   the sum over the jumps b -> a, a < N, of the clean chain.
All terms are positive, by (3.1).

**Lemma 3.** D(j,N) <= (ell+3) V + Cost + (2/M) V max(Dmax,0).
*Proof.* As in B6, 2.3: for a > b, M_a - ell <= log|w_a(x_a)| <= M_b + sum_{b<=i<a} log|x_a-x_i|, so (with D(N,N) = 0)
    D(b,N) <= ell + D(a,N) + log|x_a-x_b| + sum_{b<i<N, i != a} log|x_a-x_i| - sum_{b<i<N} log|x_b-x_i| .
Take the mean over the landing point of a jump from b (failures allowed) and use Lemma 2 for x = x_i, b < i < N: D(b,N) <= ell + 1 + E[ D(a,N) + log(|x_a-x_b|/d_b(a)) ; a < N ]. The logarithm is <= log(1/d_b(a)) <= log(A/delta_N) <= 8L; so the jumps that are not clean contribute at most (2/M)(8L + max(Dmax,0)) <= 1 + (2/M) max(Dmax,0) to the last mean.
So D(b,N) <= ell + 2 + (2/M) max(Dmax,0) + E[ D(a,N) + log(|x_a-x_b|/d_b(a)); clean, a < N ]. Iterate from j. QED

**3.4 W does not meet the small discs.** Let k be fixed, j not in S(k). Consider the clean chain up to its first landing in S(k). Before W hits the circle S_m of the jump that lands in S(k), W does not leave D_k, and all waiting positions before this landing are in D_k: a disc of radius 2eps about a node x_i lies in B(Y_m,d_m) for the cluster C_m of x_i (by (3.1)), so W can meet it only after a hit of S_m, m fixed by i; if i is in S(k), then Y_m has an index in S(k) (it is the largest index in C_m), and the clean jump lands at Y_m, in S(k).
If Y_m has an index not in S(k), then C_m contains no node of S(k), and the disc B(Y_m,M d_m) has a distance > 2eps from the nodes of S(k) (distance >= A d_m from C_m). Hence, for the successive waiting positions V_0 = x_j, V_1, V_2, ... of W:

**Lemma 4.** For every z in D_k the sequence g_k(V_n,z), set equal to 0 after the first landing in S(k) or after the chain is killed, is a non-negative supermartingale. More generally, if sigma >= tau are stopping times of W before the first landing in S(k), then E[ g_k(W_sigma,z); alive ] <= E_free[ g_k(W_tau,z) ], where E_free is the mean for the free Brownian motion started at x_j and stopped on the boundary of D_k.
*Proof.* g_k(.,z) is non-negative and superharmonic in D_k, and the path of the clean chain is a path of a Brownian motion that is killed at some random times (acceptance at v depends only on w and v). QED

**Lemma 5.** p_s <= psi_k(x_s)/4 for all s in B_k, s > j, and also for all s > j that are not in S(k).
*Proof.* On the event that s is visited, W waits on a circle about x_s with a radius <= R_s/100 ((3.2)), uniformly distributed. The disc B(x_s, 0.99 R_s) lies in D_k, because the nodes of S(k) have larger indices than s. So g_k(v,x_s) >= log 99 >= 4 for |v-x_s| <= R_s/100, and 4 p_s <= E g_k(W,x_s) <= g_k(x_j,x_s) by Lemma 4. QED

Let Exc = {s > j : |x_s-x_j| < R_s/10}. If s < s' are in Exc, then |x_s'-x_j| >= R_s - |x_s-x_j| >= 9|x_s-x_j|; so #Exc <= 1 + log(1/delta_N)/log 9 <= L.
If s > j is not in Exc and s is not in S(k), then psi_k is positive and harmonic in B(x_s,R_s/10), and by Harnack's inequality
    (9/11) psi_k(x_s) <= psi_k(z) <= (11/9) psi_k(x_s)     for |z-x_s| <= R_s/100 .                                                  (3.3)

## 4. The number of landings

**4.1 Level sets.** Let 0 <= k < kap, j not in S(k), m an integer, and
    A(k,m) = { s in B_k : s > j, s not in Exc, psi_k(x_s) >= N^{-3}, 2^{-m-1} < psi_k(x_s) <= 2^{-m} },   th(k,m) = P( the clean chain visits a node of A(k,m) ).

**Lemma 6 (energy).** sum_{s in A(k,m)} p_s <= 2 ( th(k,m) sum_{s in A(k,m)} psi_k(x_s) )^{1/2}.
*Proof.* Write A', th for A(k,m), th(k,m); c = 2^{1-m}. By (3.3) psi_k <= c on the circles about x_s, s in A', on which W can wait. Let F = {z in D_k : psi_k(z) <= c} and let tau be the first hit of F by the free Brownian motion from x_j. By the symmetry of g_k
E_free g_k(W_tau,z) = E_z[ psi_k(W_{tau'}) ] <= c for all z in D_k (tau' = first hit of F from z; psi_k <= c on F and = 0 on the boundary of D_k). Hence by Lemma 4: *for every stopping time sigma at which W is alive and has already waited at a node of A', the potential* z -> E[g_k(W_sigma,z); ...] *is <= c everywhere.*   (4.1)
Consider the index-times t from the first to the last index of B_k. Let bet_t be the law of the waiting position of W before the departure number t, restricted to the event that the chain is alive, has not landed in S(k), and has already landed at a node of A' (the present landing included). Let I(bet) be the double integral of g_k with respect to bet x bet. If W waits at x_t
it departs: the part alp_t of bet_t that belongs to x_t is replaced by alp_t' = the law of the new waiting position (killed parts and landings in S(k) are omitted), and new mass zet_t is added: the part of the chain that departs from x_t, t not in A', had not visited A' before, and lands at a node of A'. (Before the first index-time we add in the same way the mass that waits at nodes of A' already.)
*Departures.* The potential of alp_t' is <= that of alp_t (Lemma 4). For t in A' the total mass of alp_t is p_t. W is not stopped before it leaves B(x_t,0.9R_t) (the circles S_i of this jump do not meet this disc). So the difference Del of the two potentials is, in B(x_t,0.9R_t), at least the potential of alp_t with respect to the Green function of this disc. alp_t is a mixture of uniform measures on circles about x_t with radii <= R_t/100;
hence int Del d alp_t >= p_t^2 log 90 >= 4 p_t^2. For measures eta, alp, alp' with U^{alp'} <= U^{alp} one has I(eta+alp) - I(eta+alp') = int (U^{alp}-U^{alp'}) d(2eta+alp+alp') >= int (U^{alp}-U^{alp'}) d alp. So at every departure I decreases (before the new mass is added), for t in A' at least by 4p_t^2.
*New mass.* I(bet+zet) - I(bet) = int U^{zet} d zet + 2 int U^{bet} d zet <= 3c |zet| by (4.1). The total new mass is th.
As I >= 0, 4 sum_{A'} p_t^2 <= 3 c th. By the Cauchy-Schwarz inequality (sum_{A'} p_t)^2 <= #A' c th, and #A' c = 4 #A' 2^{-m-1} <= 4 sum_{A'} psi_k(x_t). QED

**4.2 The number of level sets that are visited.** Let us call s in B_k *rare* if psi_k(x_s) < N^{-3}; by Lemma 5 the expected number of visits at rare nodes is <= N N^{-3}. For s > j in B_k that is neither rare nor in Exc ("good" nodes) psi_k(x_s) lies in [N^{-3}, Lam]: indeed psi_k(x_s) <= G^{S(k)}(x_j,x_s) <= log 1/|x_j-x_s| + c^{S(k)}(x_j) <= Lam (B7, 2.2). So there are at most
n_0 := 5 log_2 N + log_2 Lam + 5 relevant values of m for every k. Let J be the number of pairs (k,m) such that the clean chain visits a good node of A(k,m); so E J is the sum of th(k,m) over the relevant pairs.

**Lemma 7.** E J <= C kap a_1,   a_1 := log( 2 + L + Hmax + Q + Gam ).
*Proof.* (i) *One function psi_{k'} along the path.* Fix k'. By Lemma 4 the numbers psi_{k'}(V_n), V_n the successive waiting positions before the first landing in S(k'), form a non-negative supermartingale. For such a process the probability that it is at some time <= x and later >= y is <= x/y. Let Wd(k') be the maximum of 0 and of all log_2( psi_{k'}(x_s)/psi_{k'}(x_t) ), t < s visited, not in Exc, not in S(k'),
N^{-3} <= psi_{k'}(x_t), psi_{k'}(x_s) <= Lam. If Wd(k') >= w+2 (w >= 1 an integer), then by (3.3) the process goes from <= 2^{-v-w} to >= 2^{-v} for one of at most n_0 integers v. So P(Wd(k') >= w+2) <= n_0 2^{-w}, and E Wd(k') <= C log n_0.
(ii) *Change of the function.* Let k(1) > k(2) > ... > k(r) be the blocks that contain visited good nodes, f_i, e_i the first and the last of these nodes in B_{k(i)}, h_i(s) = log_2( Lam/psi_{k(i)}(x_s) ). Put T_i = log_2( psi_{k(i)}(x_e)/psi_{k(i-1)}(x_e) ) >= 0 with e = e_{i-1}. By Lemma 5 T_i <= log_2( psi_{k(i)}(x_e)/(4p_e) ).
For k_1 > k_2 let th' = th'(k_1,k_2) be the probability that k_1 and k_2 are neighbours in the sequence k(1), k(2), ... . By Lemma 1
    E sum_{e in B_{k_1} visited} psi_{k_2}(x_e)/p_e = sum_{e in B_{k_1}} psi_{k_2}(x_e) <= Hmax + (1+ell)Q + 2^{k_1-k_2+1} Gam ,
and the logarithm is concave; so, as in B7, 3.3 (sum th' <= kap, sum th'(k_1-k_2) <= kap, sum th' log_2(1/th') <= kap(1+log_2 kap)),
    E sum_i T_i <= sum th' ( log_2(1/th') + log_2( 1 + Hmax + (1+ell)Q + 2^{k_1-k_2+1}Gam ) ) <= C kap a_1 .
(iii) *Counting.* On the visited good nodes of B_{k(i)} the difference of the largest and the smallest value of h_i is <= h_i(e_i) - h_i(f_i) + 2 Wd(k(i)); moreover h_i(f_i) >= h_i(e_{i-1}) - Wd(k(i)) and h_i(e_{i-1}) = h_{i-1}(e_{i-1}) - T_i. Since 0 <= h_i <= n_0,
    J <= sum_i ( 2 + h_i(e_i) - h_i(f_i) + 2Wd(k(i)) ) <= 2kap + n_0 + 3 sum_{k'} Wd(k') + sum_i T_i .
Take the mean; n_0 <= C kap a_1. QED

**Proposition 8.** V <= 3L + C ( kap a_1 ( kap Hmax + Q + Gam ) )^{1/2}.
*Proof.* The node j is visited once, the nodes of Exc at most L times in all, the rare nodes at most once on average. All other visits are at good nodes of the sets A(k,m). By Lemma 6 and the Cauchy-Schwarz inequality their expected number is <= 2 ( E J * sum_k sum_{s in B_k, s > j} psi_k(x_s) )^{1/2}, and by Lemma 1 (k_1 = k_2 = k) the double sum is <= kap Hmax + (1+ell) Q + 2 Gam. QED

## 5. The cost of the clean chain

**Proposition 9.** Cost <= C a^3 V + 2L.

In 5.1 and 5.2 b < N is fixed, X = x_b, E = E_b, R = R_b, and C_i, Y_i, d_i are as in 3.1; D_i = |X-Y_i|. "W hits a circle" means: the first hit of one of the circles S_m by W (it decides the landing point of a clean jump). C, c > 0 are absolute.

**5.1 Hitting estimates.** Let kapA = 80A+2.

**Lemma 10 (no large gaps).** Let 6A d_i < t and D_i >= t/2. Then there is m != i with t/(2 kapA) <= |Y_m-Y_i| <= 0.51 t.
*Proof.* Suppose that E has no point in {t/kapA <= |z-Y_i| < t/2}. Then C' = E n B(Y_i,t/kapA) is isolated: diam C' <= 2t/kapA, the distance to the rest of E u {X} is >= t/2 - t/kapA, and 40A <= kapA/2 - 1. So C' is contained in C_i. If C' != C_i, then d_i/20 >= diam C_i >= t/2, which contradicts 6A d_i < t. If C' = C_i, then A d_i >= t/2 - t/kapA >= t/3, a contradiction as well.
So there is q in E with t/kapA <= |q-Y_i| < t/2. As d_i/20 < t/(120A) < t/kapA, q is not in C_i; let q be in C_m. By (3.1) |Y_m-q| <= d_m/20 <= dist(C_m,C_i)/(20A) <= |q-Y_i|/(20A). QED

**Lemma 11 (a measure of large capacity).** Let d_i <= s <= D_i. There is a probability measure eta on a union of circles |z-Y_m| = d_m/2 with |Y_m-Y_i| <= 0.26 s such that int log|z-y| d eta(y) >= log s - C a for all z in C.
*Proof.* Let t_n = (s/2)(16 kapA)^{-n}. We construct a binary tree of pairs (m,n), with the root (i,0). A pair (m,n) is a leaf if t_n <= 6A d_m. Otherwise its children are (m,n+1) and (m',n+1), where m' is the index of Lemma 10 for Y_m and t = t_n. (All Y_m that occur satisfy |Y_m-Y_i| <= sum 0.51 t_n <= 0.26 s, so |X-Y_m| >= 0.74 s >= t_n/2.) The tree is finite, since t_n -> 0. Give the root the mass 1, divide the
mass of a pair equally between its children, and spread the mass of a leaf (m,n) uniformly on |z-Y_m| = d_m/2. Points of the subtree of (m,n) are within 0.52 t_n of Y_m, up to the radii of the circles, and by (3.1) these radii are at most 1/(2A) of the distances to the other centres. So the parts of eta that belong to the two children of (m,n) have a distance >= t_n/(4 kapA). Let z be given. Go down the tree; at each pair choose
the child whose part is nearer to z; the other part has the mass 2^{-n-1} and a distance >= t_n/(8 kapA) from z. With log(8 kapA/t_n) = log(1/s) + (n+1) log(16 kapA) and, for the leaf (m,n) that is reached, int log(1/|z-y|) <= log(2/d_m) <= log(12A/t_n), we get int log(1/|z-y|) d eta <= log(1/s) + C a. QED

**Lemma 12.** (a) Let 6A d_i < t <= D_i and rho = t/(16 kapA). From each point w with |w-Y_i| = t, W hits a circle S_m, m != i, before it enters the disc |z-Y_i| <= rho, with probability >= c/a.
(b) For 6A d_i <= r <= t <= D_i, starting at |w-Y_i| = t, the probability that W enters |z-Y_i| <= r before it hits a circle S_m, m != i, is <= C exp( -c log(t/r)/a^2 ).
(c) Let d_i <= s <= D_i/2. From each w with |w-Y_i| <= s, with probability >= c/a the first circle that W hits belongs to a Y_m with |Y_m-Y_i| <= 5s.
*Proof.* (a) Let m be as in Lemma 10, q0 = |Y_m-Y_i|, so q0/0.51 <= t <= 2 kapA q0 and rho <= q0/8. Apply Lemma 11 to m and s = q0/4 (d_m <= q0/A <= s, and |X-Y_m| >= t - 0.51t >= s). Let T1 be the union of the closed discs bounded by the circles that carry eta, T2 the disc |z-Y_i| <= rho, and u(z) = int log|z-y| d eta(y) - log|z-Y_i|. All points of T1 have a distance between 0.9 q0 and 1.1 q0
from Y_i. u is harmonic and bounded outside T1 u T2, so u(w) = E u(W at the first hit of T1 u T2). Here u(w) <= log(1+1.1 q0/t) <= 1/2, u >= log(0.75 q0/rho) >= log 6 on T2, u >= log(q0/4) - C a - log(1.1 q0) >= - C a on T1. So 1/2 >= (1-P1) log 6 - C a P1, P1 = P(T1 is hit first), and P1 >= c/a. To reach T1, W must cross a circle S_{m'}, m' != i.
(b) Apply (a) successively for t, t/(16 kapA), ..., as long as the radius is > r. This gives (1-c/a)^n with n >= log(t/r)/log(16 kapA) - 1.
(c) Let eta be as in Lemma 11 for i and s, f(z) = int log|z-y| d eta(y), T1 as before. (The mean of log|z-y| over a circle |y-Y_m| = d_m/2 is log max(|z-Y_m|, d_m/2). So the two bounds for f that follow are true also for m = i, when d_i/2 may be as large as s/2.) For |z-Y_i| = 4s f >= log(3.7s); f(w) <= log(1.3s); f >= log s - C a on T1. So the probability P1 that W hits T1 before |z-Y_i| = 4s satisfies log 1.3 >= (1-P1) log 3.7 - C a P1; hence P1 >= c/a. In this case W hits a circle S_m before it leaves B(Y_i,4s), and |Y_m-Y_i| <= 4s + d_m, d_m <= |Y_m-Y_i|/A. QED

**5.2 One jump.** Let the clean jump from X land at Y = x_a, a < N; D = |x_a-X| >= R. Write d = d_b(a). Put G_in = log( min(R_a,D)/d ) >= 0 and G_out = log^+(R_a/D). Then
    log(D/d) = log(D/R) + ( log R_b - log R_a ) + G_in + G_out .                                                              (5.1)
All means below are taken over clean jumps with a < N (sub-probabilities).

**Lemma 13.** E log(D/R) <= C a.
*Proof.* Let p be the point of E next to X and C_i its cluster; |Y_i-p| <= d_i/20 <= R/(20A). Take eta of Lemma 11 for i and s = R/2, f = int log|.-y| d eta(y). The circles that carry eta lie inside of the discs bounded by the circles S_m. So for the first point w on a circle S_m and all y on these circles E log|w-y| = log|X-y| - gamma' with one number gamma' >= 0 (B6, (2.1), without occupation density at y), and E f(w) <= f(X) <= log(2R).
If |w-X| >= 4R, then f(w) >= log|w-X| - 1; for the other w f(w) >= log R - C a. So E log^+(|w-X|/R) <= C a, and D <= |w-X| + d <= 2|w-X|. QED

**Lemma 14.** E G_in <= C a^3.
*Proof.* Let g >= C a and let I_g be the set of the clusters i with Y_i = x_s, s < N, min(R_s,D_i) >= e^g d_i. Let s_i = e^g d_i/16. If the first circle that W hits is S_i, i in I_g, then W has entered B(Y_i,s_i) and then B(Y_i,6A d_i) before hitting a circle S_m, m != i. By Lemma 12(b) and (c)
    P(first circle is S_i) <= C exp(-c g/a^2) P(W enters B(Y_i,s_i) before it hits a circle) <= C a exp(-c g/a^2) P( |Y_m-Y_i| <= 5 s_i for the first circle S_m ) .
For the i in I_g with 2^{-n} <= e^g d_i < 2^{1-n} the points Y_i are 2^{-n}-separated (if x_s, x_s' are two of them, s < s', then |x_s-x_s'| >= R_s >= 2^{-n}), and 5s_i < 2^{-n}; so for each n the sum over these i of the last probabilities is <= C. There are at most C L values of n. Hence P(G_in >= g) <= C a L exp(-c g/a^2), and log L <= a. QED

**Lemma 15.** For rho > 0 let U_rho be the event that D >= rho and that there is an index l, a < l < N, with R_l > rho and |x_a-x_l| < e^{-K} rho, K >= 10. Then P(U_rho) <= C a exp(-c K/a^2).
*Proof.* Let x_l be in the cluster C_i. The landing cluster C_m is different from C_i, because Y_m = x_a has the largest index in C_m and l > a. So A d_i <= |x_a-x_l| < e^{-K}rho, and the first point w on a circle satisfies |w-Y_i| <= 2e^{-K}rho; D_i >= rho/2. So W has entered B(Y_i,rho/16) and then B(Y_i,12 e^{-K}rho) before it hit a circle. By Lemma 12(b),(c) the probability is <= C exp(-cK/a^2) (C a) P( |Y_m-Y_i| <= 5rho/16 for the first circle S_m ).
Different clusters C_i that contain points x_l with R_l > rho have |Y_i-Y_i'| >= 0.9 rho. So the sum over i of the last probabilities is <= 1. QED

**5.3 The covered length.** Let K = C_1 a^3 with a large absolute constant C_1. For b < N and b < l < N with R_l > e^K |x_b-x_l| let I_l(b) be the interval ( log|x_b-x_l| + K, log R_l ), otherwise I_l(b) is empty. Let Pcov_b be the length of the union of the I_l(b), b < l < N. The union lies in (log delta_N, 0), so 0 <= Pcov_b <= L.
(So a scale s is covered at x_b if the last node of the disc of radius e^s about some point is much closer to x_b than e^s.)

**Lemma 16.** For a clean jump from b:  E[ Pcov_a + (G_out - K)^+ ; a < N ] <= Pcov_b + K + 5. Hence the mean of the sum of (G_out-K)^+ over the jumps with a < N is <= L + (K+5)V.
*Proof.* Let the jump land at x_a, a < N. If G_out > K, then I_a(b) = (log D + K, log R_a) has the length G_out-K. For l > a we have |x_a-x_l| >= R_a, so I_l(a) lies to the right of log R_a + K and does not meet I_a(b). It remains to show that
    | union over l > a of I_l(a) |  <=  | (union over l > b, l != a of I_l(b)) \ I_a(b) | + 1/2 + K + 3 + u ,   E u <= 1 .                             (5.2)
Consider the l > a with I_l(a) not empty. For two of them, l < l', |x_l-x_l'| >= R_l > e^K|x_a-x_l|, so |x_a-x_l'| >= (e^K-1)|x_a-x_l|. (i) Those with |x_a-x_l| >= 4D: log|x_b-x_l| <= log|x_a-x_l| + D/|x_a-x_l|, so I_l(a) is contained in I_l(b) up to a piece of length D/|x_a-x_l|; these numbers are <= 1/4 and decrease geometrically, sum <= 1/2.
(ii) Those with |x_a-x_l| < 4D: |x_b-x_l| <= 5D, so the part of I_l(a) to the right of log D + K + 3 is contained in I_l(b). The parts in (log D, log D+K+3] have together at most the length K+3. For a point s <= log D of I_l(a), the event U_{e^s} of Lemma 15 occurs. So these points form a set of length u with E u <= int_{-L}^{0} P(U_{e^s}) ds <= L C a exp(-cK/a^2) <= 1, if C_1 is large (log L <= a).
This proves (5.2). Since |I_a(b)| = (G_out-K)^+, the first claim follows: Pcov_a + (G_out-K)^+ <= Pcov_b + K + 4 + u. Multiply by p_b and sum over b; the terms Pcov telescope, because sum_b p_b E_b[Pcov_a ; a < N] = sum_{j<a<N} p_a Pcov_a, and Pcov_j <= L. QED

*Proof of Proposition 9.* Sum (5.1) over the jumps of the clean chain that land at nodes a < N and take the mean. The terms log R_b - log R_a telescope: their sum is log R_j - log R_{last} <= log(1/delta_N) <= L. With Lemmas 13, 14, 16 and G_out <= K + (G_out-K)^+ the mean of the sum is <= C a V + L + C a^3 V + K V + L + (K+5) V. QED

## 6. Proof of Theorem 1

Let D = D(j,N) and suppose D > 0. C depends only on ell; the proof gives a C(ell) that is at most a power of 1+ell (audit_hostile_B8.md, Section 3.4). By (2.3) Hmax <= C L^4.
*Case Gam > L^6.* (2.2) gives E_1 <= C L^2 (a + log(1+Gam)) and (1+ell)Q <= C( E_1 + E_1^{1/2} L^{5/2} + (E_1 Gam)^{1/2} ), which is < Gam if L >= C (for Gam >= L^6 each of the three terms is o(Gam)). This contradicts (2.1). For L <= C the theorem is trivial by (2.3).
*Case Gam <= L^6.* Then Q <= C L^7, a_1 <= C a, and by Proposition 8 and (2.3) (2/M) V max(Dmax,0) <= C L^{-20} L^{5} L^4 <= C. So Lemma 3 and Proposition 9 give
    D <= C a^3 V + 2L + C .                                                                                                (6.1)
Let th0 = 1/Lam. We add (2.1), multiplied by th0, and (6.1), multiplied by 1-th0:
    D <= C a^3 V + 2L + C + C th0 Q - th0 Gam .
By (2.2) with E_1 <= C Lam kap a and th0 = 1/Lam (use (xy)^{1/2} <= x+y)
    C th0 Q <= C kap a + C kap (a Hmax/Lam)^{1/2} + C (kap a Gam/Lam)^{1/2} ,     Q <= C ( Lam kap a + kap Hmax + Gam ) ,
and by Proposition 8
    C a^3 V <= C a^3 L + C a^{7/2} kap^{1/2} ( kap Hmax + Lam kap a + Gam )^{1/2} <= C a^3 L + C a^{7/2} kap Hmax^{1/2} + C a^4 kap Lam^{1/2} + C a^{7/2} (kap Gam)^{1/2} .
The terms with Gam are absorbed by th0 Gam: C a^{7/2}(kap Gam)^{1/2} <= th0 Gam/4 + C a^7 kap Lam, C(kap a Gam/Lam)^{1/2} <= th0 Gam/4 + C kap a. As Lam <= C L and kap <= C L,
    D(j,N) <= C a^7 kap L + C a^{7/2} kap Hmax^{1/2} .                                                                       (6.2)
The same holds for all D(l,t), 0 <= l < t <= N (use the nodes x_0,...,x_t with the same L, A, M, eps, Hmax; all facts were proved for an arbitrary last node t in place of N, with kap(t) <= kap; for the last node t the numbers kap, B_k, n_0 and the word "rare" are defined with t, while L, A, M and eps stay those of N). So Dmax <= C a^7 kap L + C a^{7/2} kap (Dmax + C L)^{1/2}, hence Dmax <= C a^7 kap L + C a^7 kap^2 + C L <= C a^7 kap L.
With a = 30 log L, kap <= C log N and log(||w_N||/|w_N'(x_j)|) <= D(j,N) + ell this is Theorem 1. QED

## 7. Remarks

1. *Where log^2 n comes from.* The bound for max D has the form (number of dyadic blocks) x ( (max D)^{1/2} + log(1/delta) ), up to powers of log L: in one dyadic block of N-s the number of landings is at most about (max D)^{1/2}, because the sum of psi_k over the block is at most about Hmax. If one could replace Hmax in this place by C log N (the mean level at the positions that W reaches later),
the bound would be (log n)^{3/2+o(1)}. In general levels as large as max D occur, and I do not know which of the two exponents is right.
2. For sets with additional structure (constructor_B3.md, constructor_B4.md: uniformly disconnected uniformly perfect sets, C^{1,a} curves) the growth is polynomial.
3. The powers of loglog were not optimised.
4. The proof uses the Leja property only through h_t >= 0 on K and h_t(x_t) <= ell, and h_0 = 0 (in B7, Lemma 4).

## 8. The proof of the blind reader, and where his constants differ

The blind reader proved the six key steps K1 to K6 of `blind_level2_B8.md` with own proofs. K1 is Lemma 3, K2 is Lemma 5 with Lemma 4, K3 is Lemma 6, K4 is Lemma 7, K5 is Proposition 8, K6 is Proposition 9 of this text. Differences:
1. K2: p_s <= psi_k(x_s)/22 in place of psi_k(x_s)/4 (W starts again from a larger circle about x_s).
2. K3: the factor 1/2 in place of 2, and no exceptional indices have to be removed there.
3. K6: Cost <= C(a^3 V + a L) in place of C a^3 V + 2L (one potential "covered scales" in place of two telescoping sums).
4. K1: (2ell+1)V in place of (ell+3)V, and the error term 2HV/(M+1), H = largest depth.
All of this has **no effect on the theorems**: the exponent 7 is the same. The end of his proof gives a little more: log( ||w_N||/|w_N'(x_j)| ) <= C(ell) [ (log N)^2 (log L)^7 + L log N (log L)^4 ].

## 9. Changes against constructor_B8.md

1. Section 4.1: the sets A(k,m) contain no rare nodes (remark 1 of the audit). 2. Section 3.4: what exactly stays in D_k (2). 3. Lemma 12(c): mean values over the circles (3). 4. Section 6: the dependence on ell (4). 5. Section 6: which numbers belong to the last node t (5). 6. The corollary for Lambda_n is from the audit (its Section 6). 7. Status lines, Section 8.
Left out: the list for the auditor and the old text for the sheet (Sections 8 and 9 of the audited text). Remark 1 of Section 7 on the exponent 3/2 is a comment of the author, not a result. Remark 2 of Section 7 was not checked in this audit.
