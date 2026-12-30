Curated by Paata Ivanisvili

# N162, blind reconstruction of the B8 theorems (bound with log^2 n)

Started Wed Dec 30 11:42:45 AM PST 2026. Rules: EX/briefs/CHECK_BRIEF.md (blind reconstructor), EX/briefs/OWN_VM_RULES.md.
Input: EX/blind_inputs/n162_B8_blind_statements.md (md5 e79ebf47b4612a89b0e4f5a08c790c6e), level 1 (statements only).
Allowed in addition: paper/leja-all-compact-sets, version 0.9 (bound exp(C log^3 n loglog n)). Nothing else on the target was opened.

## Table of verdicts

| claim | verdict | place |
|---|---|---|
| Theorem 1 | level 1: NOT DONE; level 2: PROVED, exponent 7 as claimed; precisely C(ell)[(log N)^2 (log L)^7 + L log N (log L)^4] | L2.8 |
| Theorem 2 | level 1: NOT DONE; level 2: PROVED, exponent 7 | L2.8 |
| K1 (cost and depth) | PROVED, with (2ell+1)V and the error 2HV/(M+1) | L2.6 |
| K2 (supermartingale) | PROVED, 1/22 instead of 1/4 | L2.2 |
| K3 (energy) | PROVED, 1/2 instead of 2, no exceptional indices | L2.3 |
| K4 (level sets) | PROVED (for the regular indices, at most 1+L/20 exceptional ones) | L2.4 |
| K5 | PROVED | L2.5 |
| K6 (cost) | PROVED WITH CHANGE: Cost <= C(a^3 V + a L) instead of C a^3 V + 2L; no effect on the theorems | L2.7 |

The proofs of the level 2 part use the published paper (version 0.9) for: the balayage lemma with finite diagonal, the identities of the exact chain, the bound for its number of visits.

## 1. What is used from the published paper (version 0.9), notation

eps = delta^2/100, lambda = log(10/delta), k(i,l) = log 1/|x_i-x_l|, k(i,i) = 2 lambda; chain from j with transition probabilities pi^s_i (balayage of the charge at x_s onto the later
nodes up to n), p_t = P(t visited), P_lt, nu_t = law of the first visited index >= t; h_t[i] = M_t + sum_{l<t} k(l,i) (depth, finite diagonal), H = max_{i<t<=N} h_t[i].
Identities (id1), (id2), change formula, lambda <= lambda_t <= 4 lambda, G_t(l) = lambda_t P_lt, sum p_t c_t <= 2 lambda, sum p_t^2 lambda_t <= 4 lambda, Lemma "old": h_t(z) <= H.
Published result: H <= C(1+ell)^2 lambda V, V = sum p_t <= C log^2 N loglog N.

## 2. Where the published proof loses a logarithm (first ideas)

Put Phi(a,b) := sum_i nu_b(i) h_a[i] (a <= b): mean depth at the time a of the position of the chain at the time b. (id2) for one dyadic block B_k = [a_k,b_k) (n-t ~ 2^k) gives
 lambda E(sum over visited pairs l<t in B_k of p_t/p_l) + E(sum over visited t in B_k of h_t[next(t)]) <= Phi(a_k,b_k) + ell V_k + 2 Gamma_k.            (2.1)
The paper bounds every Phi(a_k,b_k) by H and sums over the log N blocks. One logarithm would be saved if  sum_k Phi(a_k,b_k) <= H * polylog(log N).       (2.2)
Phi(a,b) is almost nondecreasing in b, and Phi(a,n) = h_a[n] = depth of the single point x_n at the earlier time a. So (2.2) asks that x_n is not deep at most of the dyadic
times n - 2^k. There is freedom in the choice of the end time n.

## 3. Plan (idea, not yet a proof)

(3.1) Growth in one block. If H_k = max{h_t[i] : t-i <= 2^k}, then (id1) stopped at the middle gives H_{k+1} - H_k <= C lambda * (number of visits in one block with a
      shallow landing). So it is enough to show: the expected number V_k of visits in ONE block is <= polylog(L), uniformly. (The paper has V_k <= C(H/lambda)^{1/2}.)
(3.2) Pairs: lambda V_k^2 <= polylog * Phi(a,b) for every admissible start a of the block. So a may be CHOSEN in a window W of length 2^{k-s'}, s' = C loglog.
(3.3) Hoped for: for most a in W the depth Phi(a,b) contains no contribution of the small time scales 2^u, u < k-s', except O(L), by an averaging over the end time a
      (energy estimate: the mean of h_a(x_t) over t is <= C log). The large time scales u > k+s should not contribute because the places visited in the block k have been
      filled at the natural rate, i.e. their old nodes have age <= 2^{k+s}. Then lambda V_k^2 <= polylog*(lambda (s+s') max V + L), so max V <= polylog.

## 4. Sharper form of the plan (12:13)

(4.1) "V_k <= polylog for every single block" is false as such: in the superpolynomial example (theorem [PX] of the paper) one block has about (log n)^{1/2} visits. True should be:
      the visits of ONE block satisfy lambda V_k^2 <= polylog * Phi(a,b) for all a in the longer window n-a ~ 2^{k+s}, s = C loglog L, and the target of the averaging is
      KEY LEMMA (wanted): there is a time a with n-a in [2^{k+s}, 2^{k+s+1}] and Phi(a,b) = E h_a[X_b] <= C L polylog(L).
      Then V_k <= (L/lambda)^{1/2} polylog (up to the number of cells), H <= C lambda sum V_k <= (lambda L)^{1/2} log N polylog <= L log N polylog. This is Theorem 1.
(4.2) Reason to believe the Key Lemma: the chain reaches the place X_b only while (n-t)c_t <= C lambda, i.e. the place collects harmonic measure ~ 2^{-k} per unit of time. During the window
      n-a ~ 2^{k+s} it collects ~ 2^s >> 1, so about 2^s nodes are chosen there. A chosen node has depth <= ell. Energy: the mean over m consecutive choices in one place of
      (depth of the place) - (depth of the chosen point) is <= C(L + log m) and not of the order H.
(4.3) Exact formula for the average with weights omega = balayage of rho = nu_b onto the nodes of a time window W = [a_0,a_1), g_W >= 0 its Green function, c_W its constant:
      sum_a omega_a h_a[rho] <= ell + sum_{l<a_0} (g_W(l,rho) - c_W) - |W| c_W + sum_{a<=l in W} omega_a (k(l,a) - U^rho(l)).     (to be controlled)

## 5. Tools found for the Key Lemma (proved, but not yet enough)

(5.1) Backward chain. For z outside the small discs let kappa^{(a)}(z) = balayage of z onto the OLD nodes {0,...,a-1}, constant c^{(a)}(z). Exactly:
      h_a(z) + a c^{(a)}(z) = sum_{i<a} kappa^{(a)}_i(z) h_a[i].
(5.2) Exact comparison with a set R of nodes (Green function G_R >= 0, constant c_R, balayage nu_R^{(z)} of z onto R):
      h_a(z) = h_a[nu_R^{(z)}] - I_a(z),   I_a(z) := sum_{l<a} (c_R(z) - G_R(l,z)).   For a chosen node: h_a[nu_R^{(a)}] <= ell + I_a(x_a).
(5.3) Screening. If W = [a_0,a_1) is a window of times, then |W| c_W(rho) <= 2H for every probability measure rho on later nodes: the nodes of W screen rho as soon as |W| is large.
      (h_{a_1}[rho] = h_{a_1}[omega] + (h_{a_0}[rho]-h_{a_0}[omega]) - |W| c_W, omega = balayage of rho onto W.)
(5.4) Energy identity (corrected; the first version of this item was wrong). For omega = balayage of rho onto a window, tau = omega - rho, constant c:
      <rho,tau> = c - <tau,tau>. If r_0 omega^{(i')} is chosen in every earlier subwindow, the pair sum of tau_i with them is r_0 sum_{i'<i}(<tau_i',tau_i> - <tau_i,tau_i> + c_i').
      So positive definiteness alone gives no contradiction: the self-energy of rho enters with the wrong sign. What it does show: each unit of charge put next to rho, but not on
      rho, lowers the depth of rho relative to the chosen points by about <tau,tau>.

## 6. State at the end of level 1: exact point where I am stuck

Everything reduces to one statement (K), the other steps are routine modifications of the published proof (cells, bad pairs, Cauchy-Schwarz, (id1)):
 (K) For the chain j -> n and a dyadic block with end b (n-b ~ 2^k) there is a time a with n-a <= 2^{k+s}, s <= C loglog-scale (s <= C log L), such that
     Phi(a,b) = E h_a[X_b] <= C L (log L)^C.   [published: only Phi(a,b) <= H]
 With (K): lambda V_k^2 <= (cells) * Phi, so V_k <= (L/lambda)^{1/2} polylog(L), H <= C lambda sum_k V_k <= C L log N polylog(L), i.e. Theorem 1 (and Theorem 2 with log(1/delta_n) <= C log n).
What I can show towards (K): (5.1)-(5.3); for a chosen point x_a: h_a[nu_R^{(a)}] <= ell + I_a(x_a) with the local deficit I_a. Not shown: that the later nodes X_b cannot be much deeper
(by D >> L) than the points chosen near them during the whole window. The bad picture that I cannot exclude: X_b lies in a "cage" of nodes of the window, inside of which there are D/lambda
old nodes, so that X_b is protected from the growth of the harmonic measure. When X_b is chosen later, the nodes of the cage would have depth about -D; I have no lower bound for the depth of
old nodes that excludes this.
Heuristic check with the known superpolynomial example: there Phi(a,b) = O(L) (places ahead of the front stay active until their depth is about log(number of nodes)), consistent with (K).

LEVEL 2 REQUESTED at the end of this section.

# LEVEL 2

Input: EX/blind_inputs/n162_B8_level2.md (md5 d481460e8541d1b629a69397d05a2574), opened Wed Dec 30 12:38 PM PST 2026 (this header written 12:53 PM). It contains the statements K1-K6 and the definition of the
chain with fat targets, no proofs. All proofs below are my own.

## L2.0 Setting, facts from the published paper, block inequality (S)

**Normalization.** Scaling K to diameter 1 increases log(||w_N||/|w_N'(x_j)|) (by log(1/diam K)) and does not increase L. So let diam K = 1.
A = L^30, M = L^20, a = log A = 30 log L, eta := 2/(M+1), beta := 1+ell, kap := 1+[log_2 N].
The paper allows every delta <= delta_N; I take delta := delta_N/A, eps := delta^2/100, lam := log(10/delta) <= 8L. As in the paper k(i,l) = log 1/|x_i-x_l| (i != l), k(i,i) = 2 lam,
h_t[i] = M_t + sum_{l<t} k(l,i), so h_t[i] = D(i,t) + 2 lam for i < t, and H := max{h_t[i] : 0 <= i < t <= N}. Choose 0 <= j < n <= N with h_n[j] = H.
**From now on only x_0,...,x_n are used**; S(k) = {s <= n : n-s < 2^k}, B_k = S(k+1)\S(k), E_b = {x_{b+1},...,x_n}.
Hats denote the exact chain of the paper from j to n: p^_t, V^ = sum_{t<n} p^_t, Gam^ = sum (n-t) p^_t c_t, P^_{lt}, lam <= lam_t <= 4 lam.

**Used from the paper** (main.tex, version 0.9): (F1) Lemma pos: if u = b + sum_{i in S} a_i log 1/|z-x_i|, sum a_i <= 0, and u[l] >= 0 for l in S (finite diagonal), then u >= 0 outside
the discs D(x_i,2eps), i in S; and the balayage Lemma bal (pi_i >= 0, 0 <= c <= 2 lam). (F2) H + Gam^ <= 4 beta lam V^, V^ <= C(ell) kap^2 log(2+kap); so H <= C(ell) L^4.
(F3) sum_{a<=l<t<b} p^_t lam_t P^_{lt} <= H + ell sum_{a<=t<b} p^_t + sum_{a<=t<b} (t-a) p^_t c_t for j <= a < b <= n. (F4) the formulas for U_{t+1}(l)-U_t(l), and lam_t P^_{lt} = G_t(l).

**D_k, g_k, psi_k.** D_k := C minus the closed discs of radius 2eps about x_s, s in S(k); g_k its Green function; psi_k := g_k(x_j,.) (for j not in S(k)).
**Lemma S.** Let 0 <= k' <= k < kap and I := {l > j : l in B_k' u ... u B_k}. Then, with sums of p^_t, (n-t)p^_t c_t over I,
   sum_{l in I} psi_k'(x_l) <= H + (4 lam + ell) V^_I + 2^{k-k'+1} Gam^_I.   Also psi_k'(x_l) <= 3 lam.                                            (S)
Proof. Let b := min S(k') > j, (pi,c) the balayage data of x_j onto S(k'), u(z) := log 1/|z-x_j| + c - sum pi_i log 1/|z-x_i|. Lemma pos for S(k') u {j}: u[l] = 0 on S(k'),
u[j] = c + 2 lam - sum pi_i k(i,j) >= 2 lam - log(1/delta) > 0. So u >= 0 on the closure of D_k' (inside D(x_j,2eps) by superharmonicity), and u - psi_k' is harmonic in D_k' (also at infinity)
with boundary values >= 0: psi_k'(x_l) <= u(x_l) for j < l < b. By the paper pi = nu_b and c = sum_{r<b} p^_r c_r, hence, by (F4),
   u(x_l) = c + k(j,l) - U_b(l) = p^_l lam_l + sum_{l<t<b} p^_t G_t(l) = p^_l lam_l + sum_{l<t<b} p^_t lam_t P^_{lt}.
Sum over l in I = [a,b) and use (F3); t-a < 2^{k+1} <= 2^{k-k'+1}(n-t) on I. Finally u(x_l) <= k(j,l) + c <= 3 lam. QED

## L2.1 Clusters and the chain (all claims proved)

Fix b in [j,n), E+ := E_b u {x_b}. C in E_b is isolated if 20A diam C <= dist(C, E+ \ C).
(P1) Two isolated sets are nested or disjoint: for x in C n C', y in C\C', y' in C'\C we would get |x-y| <= diam C <= |x-y'|/(20A) and |x-y'| <= diam C' <= |x-y|/(20A). Singletons are
isolated, so the maximal isolated sets C_i form a partition of E_b. T_i := dist(C_i, E+ \ C_i), d_i := T_i/A, Y_i := point of C_i with the largest index.
(P2) diam C_i <= d_i/20, and d_i >= delta_N/A = delta, so 2eps <= delta/50 <= d_i/50.
(P3) |x-Y_i| >= A d_i for x in E+ \ C_i. If Y_i = x_s with s < n, then E_s does not meet C_i, so A d_i <= R_s := dist(x_s,E_s), and M d_i <= r_s := L^{-10} R_s (= (M/A) R_s).

**Chain.** W is a planar Brownian motion, at first at x_j; the chain is "at node j". At the index time t in [j,n), if the chain is at node t:
 phase 1: run until W leaves D(x_t,r_t). Phase 2: run until W hits one of the circles |z-Y_i| = d_i (clusters of E_t); this happens a.s.
 phase 3: from this point zeta run until W leaves D(Y_i,M d_i), at xi. The density of xi with respect to the uniform measure is q = (M^2-1)/|M xi^ - zeta^|^2 >= (M-1)/(M+1) = 1-eta
 (xi^, zeta^ unit vectors). Accept with probability (1-eta)/q, otherwise the chain is killed. The acceptance probability is exactly 1-eta for every zeta, and an accepted xi is uniform
 on the circle and independent of the past. Then the chain is at node s, Y_i = x_s, and W waits until the index time s.
So, given the visited nodes, at the index time t (t > j) W is uniform on a circle about x_t of radius <= r_t (P3), and after phase 1 it has the law sigma_t := uniform measure on |z-x_t| = r_t
(also for t = j). Transition probabilities: P(b->s) = (1-eta) om_b(s), om_b(s) := P_{x_b}(the first circle hit is the one about x_s), sum_s om_b(s) = 1.
p_s := P(node s is visited), p_j = 1, p_s = sum_{b<s} p_b P(b->s), V := sum_{j<=s<n} p_s.   (No jump back to a centre is needed; W is a stopped and killed Brownian motion.)

## L2.2 K2: PROVED, with gam := log(L^10/2) >= 22 in place of 4

Let j not in S(k). The k-chain is the chain that is killed, in addition, when W hits a circle |z-Y_i| = d_i with Y_i in S(k).
**(a) W of the k-chain stays in D_k.** Let t not in S(k) be the present node and s in S(k); then s > t, |x_s-x_t| >= R_t. Phase 1: distance of x_s from D(x_t,r_t) >= R_t/2 >= delta_N/2 > 2eps.
Phase 2: x_s lies in some C_i and the closed disc of radius 2eps about x_s is contained in D(Y_i,d_i) by (P2); W is outside. Phase 3 takes place only if Y_i is not in S(k); then C_i
contains no node of S(k) (Y_i has the largest index), so |x_s-Y_i| >= A d_i and dist(x_s,D(Y_i,M d_i)) >= (A-M) d_i > 2eps.
**(b) Supermartingale.** For z in D_k g_k(.,z) is positive and superharmonic in D_k. Hence for the law nu of W (alive part) at every stage: U^nu(z) := int g_k(y,z) dnu(y) <= g_k(x_j,z) = psi_k(z).
**(c)** p_s <= psi_k(x_s)/gam for j < s < n, s not in S(k). Indices increase along the chain and S(k) is a final segment, so p_s is also the probability for the k-chain. After phase 1 at the time s
the law nu contains p_s sigma_s. The disc B_s := D(x_s,R_s/2) lies in D_k, so g_k(y,x_s) >= log(R_s/(2|y-x_s|)) in B_s and int g_k(y,x_s) dsigma_s(y) >= log(R_s/(2r_s)) = gam. By (b)
p_s gam <= psi_k(x_s). QED

## L2.3 K3: PROVED (constant 1/2 instead of 2; no exceptional indices have to be removed)

**Statement.** Let j not in S(k), let T be a set of indices s in B_k, s > j, with v/2 < psi_k(x_s) <= v for all s in T (some v > 0), and th := P(T is visited). Then
   sum_{s in T} p_s <= (1/2) ( th * sum_{s in T} psi_k(x_s) )^{1/2}.
**Proof.** I(mu) := int int g_k dmu dmu for positive measures on D_k. Let mu_t (j < t <= min S(k)) be the law of W of the k-chain at the beginning of the index time t, restricted to the
paths that have visited T at an index time < t. mu_{j+1} = 0. These are finite sums of multiples of uniform measures on circles (W waits there), so all energies are finite. At the step t only
the mass at node t moves.
 (1) t not in T. By L2.2(b) (from the present position on) U^{mu_{t+1}} <= U^{mu_t} in D_k, hence I(mu_{t+1}) <= int U^{mu_t} dmu_{t+1} = int U^{mu_{t+1}} dmu_t <= I(mu_t).
 (2) t in T.
  (i) Phase 1 for the restricted mass at node t: the energy does not increase; the new measure is mu'.
  (ii) Let th_t := P(t is the first visited element of T). These paths join now: mu'' := mu' + th_t sigma_t. (Position after phase 1 and past are independent.) mu'' is at most the full law of W
   at this stage, so by L2.2(b) U^{mu''} <= psi_k, and since psi_k is superharmonic in D_k, which contains the closed disc of radius r_t about x_t,
      I(mu'') - I(mu') = 2 th_t int U^{mu'} dsigma_t + th_t^2 I(sigma_t) <= 2 th_t int U^{mu''} dsigma_t <= 2 th_t int psi_k dsigma_t <= 2 th_t psi_k(x_t) <= 2 v th_t.
   (The self-energy of the joining mass costs nothing extra. This is the point where the full law is used.)
  (iii) Now every path at node t belongs to the restricted class: mu'' >= p_t sigma_t. In the phases 2, 3 this mass moves; W leaves B_t = D(x_t,R_t/2) before it hits a circle |z-Y_i| = d_i,
   because the points of these circles have distance >= (1-1/A)|Y_i-x_t| >= (1-1/A)R_t from x_t. For y in B_t, z in D_k: g_k(y,z) - E_y g_k(W at the exit of B_t, z) = G_{B_t}(y,z)
   (Green function of B_t, 0 for z outside B_t). With L2.2(b) after the exit time: U^{mu''} - U^{mu_{t+1}} >= p_t int G_{B_t}(y,.) dsigma_t(y) >= 0. Therefore
      I(mu'') - I(mu_{t+1}) = int (U^{mu''}-U^{mu_{t+1}}) d(mu''+mu_{t+1}) >= int (U^{mu''}-U^{mu_{t+1}}) p_t dsigma_t >= p_t^2 int int G_{B_t} dsigma_t dsigma_t = p_t^2 log(R_t/(2r_t)) = gam p_t^2.
Sum over t: 0 <= I(last) <= 2 v sum_t th_t - gam sum_{t in T} p_t^2 = 2 v th - gam sum_T p_t^2. Moreover #T <= (2/v) sum_T psi_k(x_s). By Cauchy-Schwarz
   (sum_T p_s)^2 <= #T * 2 v th/gam <= (4/gam) th sum_T psi_k(x_s) <= (1/4) th sum_T psi_k(x_s).   QED

## L2.4 K4: PROVED

**Exceptional indices.** Exc := {s : j < s < n, |x_s-x_j| < r_s}. If s < s' are in Exc, then |x_s-x_s'| >= R_s = L^10 r_s > L^10|x_s-x_j|, so |x_s'-x_j| >= (L^10-1)|x_s-x_j|. All these
distances lie in [delta_N,1], so #Exc <= 1 + L/log(L^10-1) <= 1 + L/20. For s not in Exc psi_k is harmonic in D(x_s,r_s), and int psi_k dsigma_s = psi_k(x_s) (s not in S(k)).
**Regular indices.** s in B_k, s > j, s not in Exc, psi_k(x_s) >= 1/N. Let m(s) be the integer with 2^{-m(s)-1} < psi_k(x_s) <= 2^{-m(s)}, and A(k,m) := {regular s in B_k : m(s) = m}. As
1/N <= psi_k <= 3 lam there are at most MM := log_2(3 lam N)+2 values of m. Z := number of the pairs (k,m) for which A(k,m) is visited, Y' := H + (4 lam+ell)V^ + Gam^.
**Statement.** E Z <= C kap log(2+L+Y').
**Proof.** Let Lam > 0. A path is *bad* if it visits regular l in B_k and t in B_k', k' < k, with psi_k'(x_t) >= 2^{Lam+2(k-k')} psi_k(x_l). Fix k' < k. A bad pair implies (E1) or (E2):
 (E1) a regular l in B_k is visited with psi_k'(x_l) >= 2^{Lam/2+2(k-k')} psi_k(x_l). By K2 (p_l <= psi_k(x_l)/gam) and Lemma S
      P(E1) <= sum_{l in B_k, l>j} p_l 2^{-Lam/2-2(k-k')} psi_k'(x_l)/psi_k(x_l) <= 2^{-Lam/2-2(k-k')} gam^{-1} 2^{k-k'+1} Y' <= 2^{-Lam/2-(k-k')} Y'.
 (E2) regular l in B_k and later t in B_k' are visited with psi_k'(x_t) >= 2^{Lam/2} psi_k'(x_l). For an integer m let l_m be the first visited l in B_k, l > j, with psi_k'(x_l) <= 2^{-m}.
      Given the past up to l_m, W after phase 1 has the law sigma_{l_m}, and the mean of psi_k'(W) is <= 2^{-m} (superharmonic). Let t' > l_m be the first later visited index outside
      S(k') and Exc with psi_k'(x_t') >= 2^{Lam/2-m-1}; there the mean of psi_k'(W) after phase 1 is psi_k'(x_t'). psi_k' = g_k'(.,x_j) is positive and superharmonic in D_k', so
      psi_k'(W) is a supermartingale for the k'-chain, and P(t' exists | past) <= 2^{1-Lam/2}. If (E2) occurs, take m with 2^{-m-1} < psi_k'(x_l) <= 2^{-m}. Since D_k is contained in D_k',
      psi_k' >= psi_k, so psi_k'(x_l) lies in [1/N,3 lam], and there are at most MM values of m: P(E2) <= 2 MM 2^{-Lam/2}.
 Together P(bad) <= 2^{-Lam/2}(kap Y' + kap^2 MM). Choose 2^{Lam/2} := MM(kap Y' + kap^2 MM); then P(bad) <= 1/MM, Lam <= C log(2+L+Y'), and on bad paths Z <= kap MM: contribution <= kap.
 Path not bad: let k_1 > ... > k_r be the blocks with visited regular indices, m_i^+ and m_i^- the maximum and minimum of m(s) there. For l in B_{k_i} with m(l) = m_i^+ and t in B_{k_{i+1}} with
 m(t) = m_{i+1}^-: 2^{-m(t)-1} < psi_{k_{i+1}}(x_t) < 2^{Lam+2(k_i-k_{i+1})} 2^{-m(l)}, i.e. m_i^+ - m_{i+1}^- < 1 + Lam + 2(k_i-k_{i+1}). Hence
   Z <= sum_i (m_i^+ - m_i^- + 1) = r + m_r^+ - m_1^- + sum_{i<r}(m_i^+ - m_{i+1}^-) <= kap(Lam+4) + log_2 N + log_2(3 lam) + 1 <= C kap log(2+L+Y').   QED

## L2.5 K5: PROVED

V = p_j + (Exc) + (psi_k(x_s) < 1/N: p_s <= 1/(gam N)) + sum over the A(k,m). By K3 for T = A(k,m), Cauchy-Schwarz, sum_{k,m} th(k,m) = E Z, and Lemma S with k' = k, summed over k:
   V <= 3 + L/20 + (1/2)(E Z)^{1/2} ( sum_k sum_{s in B_k, s>j} psi_k(x_s) )^{1/2} <= L + C ( kap a_1 [ kap H + (4 lam+ell)V^ + 2Gam^ ] )^{1/2},   a_1 := log(2+L+Y').
With (F2): (4 lam+ell)V^ + 2Gam^ <= C(ell) L kap^2 log(2+kap), Y' <= C(ell)L^4, a_1 <= C(ell) log L, kap <= C log N <= C L. Since (kap^3 L)^{1/2} = kap (kap L)^{1/2} <= C kap L,
   V <= C(ell) [ kap (H log L)^{1/2} + kap L log L ].                                                                                             (K5')
In particular V <= C(ell) L^4.

## L2.6 K1: PROVED (with (2ell+1)V and eta H V, eta = 2/(M+1), as error terms)

**Statement.** Cost := sum_{j<=b<s<n} p_b P(b->s) log(|x_s-x_b|/d_b(s)), d_b(s) := d_i if x_s = Y_i. Then D(j,n) <= (2ell+1)V + Cost + eta H V.
**Proof.** For j <= b < n let D(b) := D(b,n) = M_n - log|w_n'(x_b)|, P_b(z) := prod_{b<t<n}(z-x_t), u := log|P_b|. So w_n = w_b(z)(z-x_b)P_b(z).
 (1) w_n'(x_b) = w_b(x_b)P_b(x_b) and log|w_b(x_b)| >= M_b - ell (b = 0: w_0 = 1, M_0 = 0): D(b) <= M_n - M_b + ell - u(x_b).
 (2) **Bound for the rejected part:** u(z) >= M_n - M_b - H for ALL z in C outside the discs D(x_l,2eps), b < l < n.
   For b = n-1: u = 0, M_n <= M_{n-1} (diam K = 1), H >= 0. For b < n-1 let T = {b+1,...,n-1} and (pi,c) the balayage data (F1) of z onto T. Put u[l] := -sum_{t in T}k(t,l) =
   log|P_b'(x_l)| - 2 lam. From h_n[l] <= H: log|w_n'(x_l)| >= M_n + 2 lam - H, and w_n'(x_l) = w_b(x_l)(x_l-x_b)P_b'(x_l) with |w_b(x_l)| <= exp(M_b), |x_l-x_b| <= 1. So u[l] >= M_n-M_b-H.
   And sum_l pi_l u[l] = -sum_{t in T}(log 1/|z-x_t| + c) = u(z) - c #T <= u(z).
   (No bound for |w_b| outside K is needed; this would not be available.)
 (3) Om := C minus the closed discs D(Y_i,d_i) contains no zero of P_b, u ~ deg(P_b) log|z| at infinity: u(x_b) = E u(zeta) + deg(P_b) g_Om(x_b,infinity) >= E u(zeta), zeta = first hitting point.
 (4) Let |zeta-Y_i| = d_i, Y_i = x_s, C' := {t < n : x_t in C_i}, f := u - sum_{t in C'} log|.-x_t|; f is harmonic in D(Y_i,A d_i) (P3). The exit law from D(Y_i,M d_i) started at zeta is
   (1-eta) sigma + eta rho with sigma uniform and rho a probability measure. So f(zeta) = (1-eta) f(Y_i) + eta int f drho, and on the circle, by (2), f >= M_n - M_b - H - #C' log((M+1)d_i).
   Also |zeta-x_t| >= 0.95 d_i for t in C'. Hence
     u(zeta) >= (1-eta)[ f(x_s) + #C' log(0.95 d_i) ] + eta(M_n-M_b-H) - eta #C' log((M+1)/0.95).
   For t in C', t != s: |x_s-x_t| <= d_i/20, so log(0.95 d_i) >= log|x_s-x_t| + log 19, and (1-eta)log 19 >= eta log((M+1)/0.95): every such t pays for its own error. Only t = s remains:
     u(zeta) >= (1-eta)[ log|P_b^{(s)}(x_s)| + 1_{s<n} log(0.95 d_i) ] + eta(M_n-M_b-H) - 0.1,   P_b^{(s)} := P_b without the factor z-x_s (P_b^{(n)} := P_b).
 (5) Insert this in (1), P(b->s) = (1-eta) om_b(s):
     D(b) <= ell + 0.1 + eta H + sum_s P(b->s)[ M_n - M_b - log|P_b^{(s)}(x_s)| - 1_{s<n} log(0.95 d_b(s)) ].
   Since x_s is in K, M_b >= log|w_b(x_s)|. For s < n: w_b(x_s)(x_s-x_b)P_b^{(s)}(x_s) = w_n'(x_s), so [...] <= D(s) + log(|x_s-x_b|/(0.95 d_b(s))). For s = n the product is w_n(x_n), and
   [...] <= M_n - log|w_n(x_n)| + log|x_n-x_b| <= ell.
 (6) D(b) <= 2ell + 0.2 + eta H + sum_{s<n} P(b->s)[ D(s) + log(|x_s-x_b|/d_b(s)) ]. This is linear in D with nonnegative weights (D may be negative). Iterating from b = j gives the claim. QED

## L2.7 K6: PROVED in the form Cost <= C(a^3 V + a L), C absolute (instead of C a^3 V + 2L)

Fix b in [j,n). F_b := union of the closed discs D(Y_i,d_i); for y in C_i write T(y) := T_i, d(y) := d_i = T_i/A.

**(N) No gaps.** Let y in E_b, 2T(y) <= q <= |y-x_b|/(50A). Then there is y' in E_b with q < |y'-y| <= 41Aq.
Proof. Let y in C_i and C := {x in E_b : |x-y| <= q}. Some x in E+ \ C_i has distance T_i from C_i, so |x-y| <= T_i + diam C_i <= q, and x != x_b since |x_b-y| > q. So C is not contained in C_i, and
C is not isolated (otherwise C, C_i would be nested by (P1) and C would be in C_i by maximality). So dist(C,E+ \ C) < 20A diam C <= 40Aq: there is y' in E+ \ C with |y'-y| < 41Aq, y' != x_b. QED

**Lemma C (capacity of the fat targets).** For y in E_b and 0 < r <= |y-x_b| there is a probability measure mu on F_b, supported in the closed disc about y of radius max(r,1.05 d(y)), a finite mixture of
uniform measures on circles |z-Y_i| = d_i, with U^mu(z) = int log 1/|z-x| dmu(x) <= log(1/r) + 4a for all z in C.
Proof. If r <= 200A^2 d(y): the uniform measure on |z-Y_i| = d_i (y in C_i) has U^mu <= log(1/d_i) <= log(1/r) + log(200A^2). Induction: let the claim be true for all radii <= r0 (all y), r0 >= 200A^2 min d_i, and let
r <= 400A r0, r > 200A^2 d(y). Put q := r/(100A) > 2T(y), r' := q/4 = r/(400A). By (N) there is y' in E_b with q < |y-y'| <= 41Aq = 0.41r. Then |y'-x_b| >= 0.59r > r'. Since |y-y'| > diam C_i, y' lies in another
cluster, so d(y') <= |y-y'|/A; and 1.05 d(y) < r'. Take mu := (mu_{y,r'} + mu_{y',r'})/2. The supports lie in the discs of radius |y-y'|/4 about y, y', hence in the disc of radius r about y. For z in C one of |z-y|, |z-y'| is
>= |y-y'|/2; the corresponding potential is <= log(4/|y-y'|) <= log(4/q) = log(1/r'), the other one <= log(1/r') + 4a. So U^mu(z) <= log(1/r') + 2a = log(1/r) + log(400A) + 2a <= log(1/r) + 4a. QED

**Lemma Hit.** Let y in E_b, 1.05 d(y) <= r <= |y-x_b|, let O be a disc or a disc minus a closed disc, containing the closed disc of radius r about y and contained in D(y,128r), and let w in O be such that its
Green function satisfies G_O(w,x) >= c_0 for |x-y| <= r. Then W started at w hits F_b before it leaves O with probability >= c_0/(5a).
Proof. v(z) := int G_O(z,x) dmu(x), mu from Lemma C, is continuous, 0 on the boundary of O, harmonic off supp mu, and v <= int log(256r/|z-x|) dmu(x) <= log 256 + 4a <= 5a. So
c_0 <= v(w) <= 5a P_w(W hits supp mu before it leaves O). QED

**Covered scales.** K := A^2, r_i := 2^{-i} for 0 <= i <= log_2(1/delta_N) (at most 2L scales), R_n := infinity, chi(t) := min(1,max(0,2-t)). For j <= b <= n
   chi_i(b) := max{ chi(K|x_b-x_c|/r_i) : b <= c <= n, R_c >= r_i } (0 if there is no such c),   Lam_b := sum_i chi_i(b) in [0,2L].
(The scale r_i is covered at x_b if x_b is very close to a present or future node x_c that will be alone in its r_i-neighbourhood at its own time.)
For a jump b -> s let rho := |x_s-x_b| and T := T(x_s) = A d_b(s). Then delta_N <= T <= rho <= 1 and T <= R_s (P3), and log(|x_s-x_b|/d_b(s)) = a + log(rho/T).

**Telescoping (deterministic).** For every jump b -> s (s = n allowed):
 (c1) chi_i(s) = 1 if r_i < T (take c = s, T <= R_s).
 (c2) sum over r_i >= rho of |chi_i(s)-chi_i(b)| <= log_2 K + 3. For r_i >= 4rho a node c with b <= c < s, R_c >= r_i, |x_b-x_c| < 2r_i/K does not exist: |x_s-x_c| <= rho + 2r_i/K < r_i <= R_c, but R_c <= |x_s-x_c|
      because s > c. So chi_i(b), chi_i(s) are maxima over the same set {c >= s, R_c >= r_i}, and |chi_i(s)-chi_i(b)| <= K rho/r_i (chi is 1-Lipschitz). The scales r_i >= K rho give <= 2, the scales
      rho <= r_i < K rho are at most log_2 K + 1.
 (c3) By (c1), sum_{T<=r_i<rho}(1-chi_i(s)) = sum_{r_i<rho}(1-chi_i(s)) = Lam_b - Lam_s + sum_{r_i>=rho}(chi_i(s)-chi_i(b)) + sum_{r_i<rho}(1-chi_i(b))
      <= Lam_b - Lam_s + log_2 K + 3 + sum_{r_i<rho}(1-chi_i(b)).

Let E_b, P_b refer to the landing index s with the law om_b (first circle hit; no killing).

**(e1)** E_b sum_{r_i<rho}(1-chi_i(b)) <= C a^2.
Proof. Let chi_i(b) < 1, and let c* be the largest c >= b with |x_c-x_b| <= r_i/K. Then R_{c*} < r_i (otherwise chi_i(b) = 1), so there is c' > c* with |x_c'-x_{c*}| < r_i, and |x_c'-x_b| > r_i/K by the choice of c*. So
y_i := x_c' in E_b satisfies r_i/K < |y_i-x_b| < 2r_i. Lemma Hit with y_i, r = |y_i-x_b|/2, O = D(y_i,32r) (d(y_i) <= |y_i-x_b|/A; for |w-x_b| = 2r: |w-y_i| <= 4r, G_O(w,.) >= log((1024-4)/(32*5)) > 1): from
the first hitting time of the circle |z-x_b| = |y_i-x_b| on, W hits F_b before it leaves D(x_b,34r_i) with probability >= 1/(5a). Choose i(1) > i(2) > ... : i(1) the largest i with chi_i(b) < 1, i(q+1) the largest
such i with r_i >= 34K r_{i(q)}. The annuli |y_{i(q)}-x_b| <= |z-x_b| <= 34r_{i(q)} are disjoint and ordered, so P_b(W leaves D(x_b,34r_{i(q)}) before it hits F_b) <= (1-1/(5a))^q. Let q0 be the number of q with
r_{i(q)} < rho. If q0 >= q+1, then 34r_{i(q)} <= rho/K < rho - rho/A <= |zeta-x_b| for the hitting point zeta; so P_b(q0 >= q+1) <= (1-1/(5a))^q and E_b q0 <= 5a. Every i with chi_i(b) < 1, r_i < rho lies in one of
q0 windows r_{i(q)} <= r_i < 34K r_{i(q)} with at most log_2(34K)+1 scales. QED

**(e2)** E_b #{i : KT <= r_i < rho/2, chi_i(s) > 0} <= C a E_b #{i : T <= r_i < rho, chi_i(s) = 0}.
(A landing near a node that will be lonely at the scale r_i is at most C a times as probable as a landing at an uncovered place of the same scale, because there are no gaps.)
Proof. Fix i and let NN := {c : b < c <= n, R_c >= r_i}; different elements c, c' satisfy |x_c-x_c'| >= r_i. Let s be a possible landing index with KT <= r_i < rho/2, chi_i(s) > 0. There is c in NN, c >= s, with
|x_s-x_c| < 2r_i/K. Then T(x_c) <= 2r_i/K: this is clear for c = s; if c > s, then x_c is not in the cluster of x_s (x_s is its last point), so T(x_c) <= |x_s-x_c|. Also |x_c-x_b| >= rho - 2r_i/K >= 1.9 r_i.
By (N) with y -> x_c, q := 16r_i/K (2T(x_c) <= q <= 1.9r_i/(50A), as K = A^2) there is y in E_b with vr := |y-x_c| in (16r_i/K, 656 r_i/A]. It is not in the cluster of x_c, so d(y) <= vr/A. Put r := vr/8,
O := D(y,16vr) minus the closed disc of radius vr/4 about x_c. For |w-x_c| = vr and |x-y| <= r we have G_O(w,x) >= c_1 with an absolute c_1 > 0 (up to similarity this is one fixed domain and a compact set of pairs
(w,x) in it). By Lemma Hit, from every such w, W hits F_b before it leaves O with probability >= c_1/(5a).
 *Claim.* If the first hitting point zeta of F_b, on the circle about x_s' say, lies in O, then |x_s'-x_c| < r_i/8, T(x_s') <= r_i < |x_s'-x_b| and chi_i(s') = 0.
 Let d' = d(x_s') = |zeta-x_s'|. x_s' is not in the cluster of x_c, otherwise |zeta-x_c| <= 1.05d' = 1.05T(x_c)/A < vr/4. So A d' = T(x_s') <= v' := |x_s'-x_c|, and with vr/4 < |zeta-x_c| < 17vr we get
 vr/5 < v' < 18vr, hence 3.2r_i/K < v' < r_i/8, T(x_s') <= v' < r_i, |x_s'-x_b| >= 1.9r_i - r_i/8 > r_i. Let c' >= s', c' in NN. If c' = c, then K|x_s'-x_c|/r_i > 3.2. If c' != c, then |x_c'-x_c| >= r_i and
 |x_s'-x_c'| >= 7r_i/8 (so c' = s' is impossible). In both cases chi(K|x_s'-x_c'|/r_i) = 0. So chi_i(s') = 0.
 A path that lands at s with |x_s-x_c| < 2r_i/K, KT <= r_i starts outside D(x_c,vr) and ends within 3r_i/K < vr of x_c, so it hits the circle |z-x_c| = vr before the landing. Let pi_c be the probability of this. Then
 P_b(landing of this type for c) <= pi_c <= (5a/c_1) P_b(|x_s-x_c| < r_i/8, T <= r_i < rho, chi_i(s) = 0). The discs D(x_c,r_i/8), c in NN, are disjoint: sum over c, then over i. QED

**Conclusion.** The scales T <= r_i < KT and rho/2 <= r_i < rho are at most log_2 K + 2. Put A_1 := 1 + 5a/c_1 (the same number for all b). By (e2), (c3), (e1)
   E_b #{i : T <= r_i < rho} <= log_2 K + 2 + A_1 E_b sum_{T<=r_i<rho}(1-chi_i(s)) <= C a^3 + A_1 (Lam_b - E_b Lam_s).
(Lam_b - E_b Lam_s may be negative; therefore the factor A_1 has to be the same for all b.) As log(rho/T) <= 1 + #{i : T <= r_i < rho}, P(b->s) = (1-eta) om_b(s) and Lam >= 0:
   Cost <= sum_{b<s} p_b P(b->s)[a + log(rho/T)] <= C a^3 V + A_1 sum_{b<n} p_b ( Lam_b - sum_{s>b} P(b->s) Lam_s ) = C a^3 V + A_1 ( Lam_j - p_n Lam_n ) <= C a^3 V + 2 A_1 L,
because p_s = sum_{b<s} p_b P(b->s) for s > j (the sum telescopes, also for the killed chain).   QED   (**K6'**: Cost <= C(a^3 V + a L).)

## L2.8 End: Theorems 1 and 2 PROVED (level 2)

**Theorem 1.** For N >= 2, 0 <= j' < N: log(||w_N||_K/|w_N'(x_j')|) <= C(ell) [ (log N)^2 (log L)^7 + L log N (log L)^4 ] <= C(ell) L log N (log L)^7.
Proof. For the extremal pair (j,n), H = h_n[j] = D(j,n) + 2 lam. By K1 and K6'
   H <= 2 lam + (2ell+1)V + C(a^3 V + a L) + eta H V,   eta = 2/(L^20+1), a = 30 log L, lam <= 8L.
By K5 V <= C(ell)L^4, so eta V <= 1/2 if L >= L_0(ell). (If L < L_0(ell), then H <= C(ell)L^4 is bounded by a constant C(ell), and L log N >= 10 log 2: nothing to prove.) Hence H <= C(ell)(a^3 V + a L), and (K5') gives
   H <= C(ell) [ (log L)^{7/2} kap H^{1/2} + kap L (log L)^4 ],   so   H <= C(ell) [ kap^2 (log L)^7 + kap L (log L)^4 ]
(x <= p x^{1/2} + q implies x <= p^2 + 2q). kap <= C log N <= C L. Finally log(||w_N||/|w_N'(x_j')|) = D(j',N) = h_N[j'] - 2 lam <= H for all j' < N (normalization diam K = 1: see L2.0). QED

**Theorem 2.** Let K be uniformly perfect, diam K <= 1. For n >= 3, k < n: |w_n'(x_k)| >= exp(-C log^2 n (loglog n + 1)^7)||w_n|| and Lambda_n <= exp(C log^2 n (loglog n + 1)^7), C = C(K,tau).
Proof. Let K_1 := K/diam K, with the points x_i/diam K and delta_n' := delta_n/diam K. By the paper (Corollary c:up and the separation argument in its Section 5) g_{K_1}(z) <= A_0 dist(z,K_1)^{b_0} for dist <= 1, and
delta_n' >= tau d/2 with d = (1/2)(A_0 n)^{-1/b_0}. So L' = log(1/delta_n') + log n + 10 <= C log n, log L' <= C(loglog n + 1). Theorem 1 for K_1 with N = n: D'(k,n) <= C log^2 n (loglog n+1)^7, and
D(k,n) = D'(k,n) + log diam K <= D'(k,n). This is the first claim. Lambda_n is invariant under scaling. For z in K_1: if |z-x_k| >= delta_n'/n, then |L_{k,n}(z)| = |w_n(z)|/(|z-x_k||w_n'(x_k)|) <= (n/delta_n') exp(D'(k,n));
otherwise |L_{k,n}(z)| = prod_{i != k}|z-x_i|/|x_k-x_i| <= (1+1/n)^{n-1} <= e. Sum over k < n. QED

## L2.9 Order of the constants, changes against the level 2 file

L (from N, delta_N) -> A = L^30, M = L^20, a = 30 log L, K = A^2, delta = delta_N/A, eps = delta^2/100, lam <= 8L; then the extremal pair (j,n); absolute constant c_1. Constants C(ell) come only from the paper's bound for V^
and from ell in K1, a_1. Nothing depends on the set K in Theorem 1.
Changes: (1) eps = delta_N^2/(100 L^60) instead of delta_N L^-30/1000 (then the paper applies literally). (2) K2 with gam >= 22 instead of 4, K3 with the constant 1/2, no exceptional indices in K3; they are needed only in K4.
(3) W is never moved back to the centre Y_i: M d_i <= r_s makes the circles of all arrivals smaller than the starting circle, so W is one stopped Brownian motion. (4) K1: (2ell+1)V and eta H V. (5) K6 with C(a^3 V + aL)
instead of C a^3 V + 2L, by one potential (covered scales Lam_b) instead of two telescoping sums; the power of log L in the theorem is not changed by this. (6) Slightly more: 7 is needed only in the term (log N)^2 (log L)^7.

## L2.10 Second reading and sanity checks

The level 2 part was read a second time line by line; one place was made more precise (the factor A_1 in the conclusion of K6 must not depend on b, because Lam_b - E_b Lam_s has no sign).
Points that decide the validity: (i) bound (2) in K1, which controls the rejected part by H without any bound for |w_b| outside K; (ii) in K3 the joining mass is charged with the full law (potential <= psi_k), so its
self-energy is free, and the departure gains gam p_t^2 because all arrival circles lie inside |z-x_t| = r_t; (iii) (e2): landings at covered scales are at most C a times as frequent as landings at uncovered scales;
the simpler statement "covered landings are rare" was my first attempt; it seems to be false (heuristic example, not proved: a Cantor-like set with random order, where a positive fraction of the scales is covered).
Numerics (sanity only, folder n162_B8_blind_reconstruction_code): Lemma S, bound (2), K1, K2, K3 on three exact Leja sequences (random cloud, two-scale Cantor set with true clusters of up to 8 nodes, square Cantor set)
with moderate A, M in place of L^30, L^20, harmonic measures of the small discs computed in the small-disc approximation: all inequalities hold with room; (c1)-(c3) on three greedy sequences for all pairs b < s: hold.
Not checked: novelty, sharpness of the exponent 2, best constants. No forbidden file was opened.
Finished: Wed Dec 30 01:00:49 PM PST 2026
