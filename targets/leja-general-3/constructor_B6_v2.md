Curated by Paata Ivanisvili

# Problem N162 (Andrievskii-Nazarov), constructor B, sixth report, version 2: a chain inequality for Leja points in the plane, and "no crowds among the last nodes" implies the polynomial bound for uniformly perfect sets with doubling equilibrium measure

Folder leja-general-3. 30 December 2026. Version 2 of constructor_B6.md, prepared by the integrator: all fixes of the hostile audit are carried out (list in Section 9). Self-contained (uses only standard facts, Section 7).

**STATUS.** Hostile audit (audit_hostile_B6.md): Theorem 2 and Proposition 3 VALID, Theorem 1 VALID WITH FIXES (one real gap in Lemma 5(i), closed below by another definition of a long step). Blind reconstruction (blind_reconstruction_B6.md): all three PROVED at level 1; the proof of Theorem 1 there is a different one.
Theorem 1 has a hypothesis on the sequence, (NC). It is a sufficient condition, not a necessary one. It is proved here only for the circle and tau = 1. For some tau < 1 it is false for some tau-Leja sequences of the circle (audit_hostile_B6.md, Section 7, Proposition X). So Theorem 1 settles the question of polynomial growth for no new set K.

## 1. Setting and claims

K is a compact set in the plane, diam K <= 1, uniformly perfect (UP). Omega = unbounded component of its complement, Gamma = boundary of Omega, mu = equilibrium measure; supp mu = Gamma. We assume that mu is **doubling**:
    (D)   mu(B(y,2r)) <= C_d mu(B(y,r))   for y in Gamma, 0 < r <= 1.
This holds if Omega is a uniform domain, for instance if K is a closed quasidisc or a quasicircle (snowflakes included), or a uniformly perfect, uniformly disconnected set. It also holds if K is a segment (explicit density; the complement of a segment is not a uniform domain).
(x_i) is a tau-Leja sequence of K with nodes on Gamma: w_0 = 1, w_k = prod_{i<k}(z-x_i), M_k = log max_K|w_k|, log|w_k(x_k)| >= M_k - ell for k >= 1, ell = log(1/tau). For n < N let E_n = {x_i : n < i <= N} (the *tail*; N is fixed).

> **Definition (NC).** The sequence has *no crowds* up to N, with the constant A_0 >= 1, if for all 0 <= n < N, y in Gamma, r > 0
>     #(E_n n B(y,r)) <= A_0 ( 1 + (N-n) mu(B(y,r)) ) .

So in no disc there are more of the last T nodes than A_0 times (1 + the expected number). Holes of any size are allowed.

> **Theorem 1.** Let K be UP with (D), and let (x_i) have no crowds up to N, with the constant A_0. Then for 0 <= j < N
>     log( ||w_N||_K / |w_N'(x_j)| ) <= C (1 + log(N-j)),     C = C(A_0, tau, C_d, UP constant).
> If (NC) holds for all N with the same A_0, then Lambda_N <= C N^C for the Lebesgue constants, and |w_N'(x_j)| >= N^{-C} ||w_N||_K.

> **Theorem 2 (chain inequality; every compact K with diam K <= 1, every tau-Leja sequence).** For 0 <= b < N let Phi_b = M_N - M_b - sum_{b<i<N} log|x_b-x_i|, Phi_N = 0. There are an explicit random index a = a(b) in (b,N], given by a stopped planar Brownian motion, radii d(x_a) > 0 and gamma_b >= 0 such that |x_a-x_i| >= Lam d(x_a) for all i > a and for i = b, and
>     Phi_b <= ell + 5/2 - (N-b-1) gamma_b + E[Phi_a] + E[ log^+( |x_a-x_b|/(4 d(x_a)) ) ; a < N ].                                       (1.1)
> Here a, d and gamma_b are those of the construction in 2.1 and 2.2; the theorem is meant with this construction and with Lemma 1. (As a mere statement of existence it would say little: with gamma_b = 0 and very small numbers d one can satisfy it trivially; remark of the blind reader.) Moreover log(||w_N||/|w_N'(x_j)|) <= ell + Phi_j. So this quantity is bounded by the expected sum of the "costs" ell + 5/2 + log^+(...) - (N-b-1) gamma_b along the Markov chain j -> a(j) -> a(a(j)) -> ... -> N. (Lam >= 400 is a free constant; gamma_b is the contribution of the point at infinity.)

> **Proposition 3.** Every Leja sequence (tau = 1) of the unit circle has no crowds, with A_0 = 4, for all N.

*Meaning.* By constructor_B5_v2.md, Theorem 2, the polynomial bound is false if one uses only the external field of the earlier nodes. The examples there violate (NC) (remark 2 in Section 8). Theorem 1 says that under (D) crowds are the only obstruction in this method: holes are harmless, because they produce a gain (the drift term gamma_b).
For quasicircles (NC) is a sufficient condition. It holds for tau = 1 on the circle, but not for all tau-Leja sequences, tau < 1, not even on the circle; so for tau < 1 one needs a version of (NC) on average over the dyadic values of T.

**Numerical test** (code_B/tails.py; 4096 nodes; tails ending at 26 values of N between 1500 and 4000; mu replaced by the distribution of the 4096 nodes; one run per case). Q = largest number of tail nodes in a disc with T mu(B) = 1; H = largest T mu(B) of a disc without tail nodes; T = 16 / 64 / 256 / 1024:

| set | tau | Q | H |
|---|---|---|---|
| circle | 1 | 2 / 2 / 3 / 2 | 2.0 / 2.0 / 2.1 / 1.8 |
| circle | 0.3 | 3 / 3 / 4 / 3 | 2.5 / 2.9 / 3.0 / 3.2 |
| Koch snowflake | 1 | 3 / 3 / 3 / 3 | 2.4 / 2.6 / 2.7 / 2.5 |
| Koch snowflake | 0.3 | 3 / 3 / 4 / 3 | 2.8 / 3.8 / 2.9 / 3.0 |
| square | 1 | 3 / 3 / 3 / 3 | 2.7 / 2.4 / 3.0 / 2.2 |
| square | 0.3 | 3 / 3 / 3 / 3 | 2.8 / 2.7 / 3.1 / 3.0 |
| segment | 1 | 3 / 3 / 3 / 3 | 2.5 / 2.3 / 2.9 / 2.5 |
| segment | 0.3 | 3 / 3 / 3 / 3 | 2.7 / 3.0 / 2.9 / 3.2 |

## 2. The neutral chain: proof of Theorem 2

**2.1 Isolated clusters.** Lam >= 400 is a constant. Let E in C be finite and not empty, X a point not in E; the points of E carry different indices. A non-empty subset C of E is *isolated* if diam C <= dist(C, (E u {X}) \ C)/(20 Lam); then put d(C) = dist(C, (E u {X}) \ C)/Lam, so diam C <= d(C)/20. Every set {Y}, Y in E, is isolated.
If two isolated sets C, C' intersect, one contains the other: otherwise there are v in C n C', u in C \ C', u' in C' \ C, and dist(C,.) <= |v-u'| <= diam C' <= |v-u|/(20 Lam) <= diam C/(20 Lam) < dist(C,.), impossible. So the maximal isolated sets C_1,...,C_m form a partition of E. Let d_i = d(C_i), and let Y_i be
the point of C_i with the largest index. For i != k: |Y_i-Y_k| >= Lam max(d_i,d_k); also |X-Y_i| >= Lam d_i. So the discs B(Y_i, Lam d_i/2) are pairwise disjoint and do not contain X. S_i, S_i' are the circles |w-Y_i| = d_i, |w-Y_i| = 4d_i. For Y in C_i we write d(Y) = d_i.

**2.2 The stopped motion.** Run a planar Brownian motion B from X until it hits one of the circles S_i, at w; then until it hits S_i', at v (an *excursion*). The law of v has the density p(w,v) with respect to the uniform measure of S_i' (Poisson kernel, ratio of the radii 1/4), 3/5 <= p <= 5/3. Stop at v with the probability (3/5)/p(w,v) (which is >= 9/25), otherwise continue
in the same way. So, given w, with probability exactly 3/5 the motion is stopped, and the stopping point is then uniformly distributed on S_i'. B is recurrent, so it is stopped at a finite time sigma, at v_end on some S_i'. Put Y = Y_i (landing at Y). Let P_i = P(Y = Y_i), H_i = mean number of hits of S_i, so P_i = (3/5)H_i. Let L(x) be the occupation density of B up to sigma, normalised by
    E log|v_end-x| = log|X-x| + L(x) - gamma      (x in C).                                                            (2.1)
Here gamma >= 0 does not depend on x: stop B also on the circle |w| = r; then E log|B-x| = log|X-x| + L_r(x), L_r increases to L as r -> infinity, and the part of the mean on |w| = r is P(r is reached)(log r + O(|x|/r)); so gamma = lim P(r is reached) log r exists.

**Lemma 1.** (i) For all x in E:  E[ log|Y-x| ; Y != x ] <= log|X-x| - gamma + P(Y=x)(5/2 - log 4d(x)).
(ii) |Y-x| >= Lam d(Y) for x = X and for all x in E with a larger index than Y.

*Proof.* (ii) Such an x is not in the cluster of Y, because Y has the largest index there. (i) Let x be in C_k. B can be in the disc B(Y_k,d_k), which contains x, only in an excursion from S_k to S_k'. So L(x) <= H_k max_{w in S_k} G(w,x), G = Green function of B(Y_k,4d_k). With |x-Y_k| <= d_k/20, G(w,x) <= log( (16+1/20)/(4*0.95) ) < 1.45. So L(x) <= 2.42 P_k. Given Y = Y_i,
v_end is uniform on S_i', and the conditional mean of log|v_end-x| is max(log|Y_i-x|, log 4d_i). For i != k this is log|Y_i-x|; for i = k and x != Y_k it is log 4d_k >= log|Y_k-x| + log 80. Hence for x != Y_k
    E log|Y-x| <= log|X-x| + 2.42 P_k - gamma - (log 80) P_k <= log|X-x| - gamma ,
and for x = Y_k   E[log|Y-x|; Y != x] + P_k log 4d_k <= log|X-x| + 2.42 P_k - gamma. QED

**2.3 The chain inequality.** Let b < N, X = x_b, E = E_b with the indices of the nodes, gamma_b = gamma, and let a be the index of Y. By the tau-Leja property and w_a = w_b prod_{b<=i<a}(z-x_i)
    M_a - ell <= log|w_a(x_a)| <= M_b + sum_{b<=i<a} log|x_a-x_i| .                                                  (2.2)
Also M_N - M_a = Phi_a + sum_{a<i<N} log|x_a-x_i|. So
    Phi_b <= ell + Phi_a + log|x_a-x_b| + sum_{b<i<N, i != a} log|x_a-x_i| - sum_{b<i<N} log|x_b-x_i| .
Take the mean and use Lemma 1(i) for x = x_i, b < i < N:
    Phi_b <= ell + E Phi_a + E log|x_a-x_b| - (N-b-1) gamma_b + sum_{b<i<N} P(a=i)( 5/2 - log 4d(x_i) ),
which is (1.1), because log|x_N-x_b| <= 0. Iterate; the index increases, so the chain ends at N. Finally
    log( ||w_N||/|w_N'(x_j)| ) = M_N - log|w_j(x_j)| - sum_{j<i<N} log|x_j-x_i| = Phi_j + (M_j - log|w_j(x_j)|) <= Phi_j + ell .                                     (2.3)
This proves Theorem 2.

**2.4 A Brownian motion with pauses.** After a landing at x_a the next motion starts at x_a at the "time" a. By Lemma 1(ii) no circle of the next step meets the disc B(x_a, 5d(x_a)), so this motion first hits the circle S' of the landing, with uniform law. Given that the last motion was stopped at x_a, v_end has the same law on S' and is independent of the past. Hence, in law, we may let
the motion continue from v_end. So the whole chain is one planar Brownian motion W with pauses at the landing points; the observer waits at v_end (we say: at x_a) until the time a. Let L_tot be the occupation density of W between two stopping times of the chain. For g(z) = int log|z-y| dmu(y) - log cap K (this is the Green function of Omega with pole at infinity, and 0 on K), (2.1) gives
    E g(end) = E g(start) + int L_tot dmu - E sum gamma_b     (sum over the departures between the two times).                          (2.4)

## 3. Two lemmas without hypotheses

C, c > 0 in this section depend only on Lam. X, E, C_i, Y_i, d_i as in 2.1, R = dist(X,E). Let F be the union of the discs of radius d_i/2 about the points Y_i.

**Lemma 2 (the targets are hit).** Let p in E, d(p) <= s <= |X-p|/2. (a) The capacity of F n B(p,s) is >= cs. (b) If the motion of 2.2 is at a point w with |w-p| <= s, then with probability >= c it is stopped at a point of B(p,5s) before it leaves B(p,5s).

*Proof.* (1) If a disc B(Y_i,4d_i) meets B(p,3s), it lies in B(p,5s): if p is in C_i, then d_i <= s and |Y_i-p| <= d_i/20; otherwise d_i <= |Y_i-p|/Lam, so |Y_i-p| <= 3.1s and d_i <= 0.02s. If it meets B(p,s) and p is not in C_i, then |Y_i-p| <= 1.1s.
(2) *For every z in F n B(p,s) and 0 < t <= s the annulus {t/C <= |.-z| <= t} meets F.* Let z be in the disc of Y_i. If t <= C_1 d_i, a point of the same disc will do. Let t > C_1 d_i, C_1 large, kappa = 80 Lam+2. Suppose that no point of E lies in {t/kappa <= |.-Y_i| < t/2}. Then C' = E n B(Y_i,t/kappa) is isolated: its diameter is <= 2t/kappa, its distance from the
other points of E and from X is >= t/2-t/kappa (|X-Y_i| >= 2s-1.1s > t/2). It contains C_i; so C' = C_i by maximality and d_i = d(C') >= t/(3 Lam), a contradiction. So there is q in E in this annulus. Let Y_k be the last point of its cluster; |Y_k-q| <= d_k/20 <= |Y_k-Y_i|/(20 Lam). Hence
    t/(2kappa) <= |Y_k-Y_i| <= 0.51t,  k != i,                                                                        (3.1)
and |z-Y_i| <= d_i/2 is small compared with t/kappa. (a) follows from (2) by Pommerenke's construction: start with the last point of the cluster of p, which is in F n B(p,s/10), and choose repeatedly, near each point found so far, a second point of F at a comparable distance; this gives a Cantor set in F n B(p,s) with capacity >= cs.
(b) By (a) a planar Brownian motion from w hits F n B(p,s) before it leaves B(p,3s), with probability >= c. On this event the motion of 2.2 has been stopped before, or it is in an excursion when it hits F. Every excursion ends with a stop with (conditional) probability >= 9/25, and all circles S_i' in question lie in B(p,5s) by (1). QED

**Lemma 3 (length and radius of the landing).** Let Y be the landing point, D = |X-Y|. Then D >= R, d(Y) <= D/Lam, and
(i) E log(D/R) <= C.
(ii) Let p_i = P(2^i R <= D < 2^{i+1}R) and m_i = the number of points of E in B(X,2^{i+1}R), i >= 0. Then E log(D/(4d(Y))) <= C ( 1 + sum_i p_i log^+ m_i ).

*Proof.* (i) Let p in E, |X-p| = R; then d(p) <= R/Lam. Let eta be the equilibrium measure of F_p = F n B(p,R/4), f(z) = int log|z-y| deta(y). By Lemma 2(a) f >= log(cR) everywhere. By (2.1) E f(v_end) <= f(X) + int L deta <= log(2R) + int L deta. B is in the disc B(Y_i,d_i/2) only in excursions, so for y in this disc L(y) <= H_i max_{w in S_i} G(w,y) <= C P_i <= C. So E f(v_end) <= log R + C.
Since f(v) >= log|v-X| - C for |v-X| >= 4R, we get E log^+(|v_end-X|/R) <= C, and |v_end-X| >= D - 4d(Y) >= 0.9D.
(ii) *Claim:* let Y_i be one of the points of 2.1, D_i = |X-Y_i|. If the motion is at w, |w-Y_i| >= D_i/100, the probability that it reaches S_i is <= C(d_i/D_i)^c. Indeed, let C_1d_i <= t <= D_i/100. By (3.1) (with p = Y_i, s = t) there is Y_k, k != i, with t/(2kappa) <= |Y_k-Y_i| <= 0.51t. Put s = |Y_k-Y_i|/8 >= d_k. From a point on |.-Y_i| = t a Brownian motion comes to
B(Y_k,s) before it enters B(Y_i,s), with probability >= c. If the motion was not stopped before, Lemma 2(b) for p = Y_k shows that it is stopped with probability >= c before it leaves B(Y_k,5s), hence before it enters B(Y_i,s). So from |.-Y_i| = t it is stopped with probability >= c at another point before it enters B(Y_i,t/(16kappa)). Apply this successively for t = D_i/100,
t/(16kappa), ..., >= C_1d_i.
Cover the points of E with 2^iR <= |X-.| < 2^{i+1}R by at most C discs B_l of radius 2^iR/64 with centres p_l among these points, and let h_l be the probability that the motion comes into 4B_l. Apply Lemma 2(b) with p = p_l, s = 2^iR/16 (d(p_l) <= 2^{i+1}R/Lam <= s): after it came into 4B_l, the motion is stopped in B(p_l,5s) with probability >= c, and then 2^{i-1}R <= D <= 2^{i+2}R. So
sum_l h_l <= C(p_{i-1}+p_i+p_{i+1}). By the claim P(Y = Y_k) <= C h_l (d_k/D_k)^c for Y_k in B_l. In the sum of P(Y=Y_k) log(D_k/4d_k) over the points Y_k in B_l the terms with (d_k/D_k)^c >= m_i^{-2} contribute at most C(1+log m_i)P(Y in B_l); the others at most m_i C h_l m_i^{-3/2}. Sum over l and i. QED

## 4. The equilibrium measure and the choice of Lam

K is UP, diam K <= 1, nodes on Gamma = supp mu, and (D) holds. From now on C, c > 0 may also depend on C_d and the UP constant. We use: there is alpha > 0 with
    (H)  mu(B(y,r)) <= C (r/s)^alpha mu(B(y,s))   for y in Gamma, 0 < r <= s <= diam K.
(Gamma is UP with the constant of K: an annulus centred on Gamma without points of Gamma lies in Omega or is disjoint from Omega; the first is excluded by UP of K, the second because Omega is connected and unbounded. So there is y' in Gamma with B(y',cs) in B(y,s)\B(y,cs), and (D) gives mu(B(y',cs)) >= c mu(B(y,s)); iterate.) Only radii s <= diam K are used below. Constants that depend on Lam are allowed after Lam has been fixed in

**Lemma 4.** If Lam is large enough (depending on C_d and the UP constant), then for every jump of the chain from a node x_b:  E g(v_end) <= (1/2) int L dmu.
*Proof.* Given the landing at Y_i, E g(v_end) = int_{B(Y_i,4d_i)} log(4d_i/|y-Y_i|) dmu(y) <= C mu(B(Y_i,4d_i)) by Jensen's formula (g(Y_i) = 0) and (H). Let 8d_i <= |y-Y_i| <= Lam d_i/8. No circle S_k, S_k', k != i, meets B(Y_i,Lam d_i/2), and the start is outside of this disc. Before B hits S_i it crosses the circle |.-Y_i| = 2|y-Y_i|, and from there the
Green function of B(Y_i,Lam d_i/2) \ B(Y_i,d_i) at y is >= c_1 (absolute). So L(y) >= c_1 P_i. The discs B(Y_i,Lam d_i/8) are disjoint, and by (H) mu(B(Y_i,8d_i)) <= C_2 Lam^{-alpha} mu(B(Y_i,Lam d_i/8)). Hence int L dmu >= c_1 sum_i P_i (1 - C_2 Lam^{-alpha}) mu(B(Y_i,Lam d_i/8)) >= c_1 (1-C_2Lam^{-alpha}) Lam^{alpha} C_2^{-1} sum_i P_i mu(B(Y_i,8d_i)),
and this is >= 2 E g(v_end) for large Lam. The same proof works if B starts on |w-x_b| = 4d(x_b), as W does: since |x_b-Y_i| >= Lam max(d_i,d(x_b)), this circle lies outside of B(Y_i,Lam d_i/2). QED

**Consequence.** Let W be followed from one stopping time of the chain to a later one, both at nodes, and let L_tot be its occupation density. Then by (2.4), g >= 0 and Lemma 4 for all jumps in between (g(end) is at most the sum of g(v_end) over these jumps)
    E sum gamma_b >= int L_tot dmu - E g(end) >= (1/2) int L_tot dmu .                                                   (4.1)

## 5. Proof of Theorem 1

**5.1 Blocks.** Let k >= 1, T = 2^k. The *block* k consists of the departures from nodes x_b with T/2 < N-b <= T. A node x_a is *late* if N-a <= T/2; x_N is late. The chain leaves the block when it lands at a late node. For a node Z = x_b in the block let R* = R*(Z) be the distance from Z to the late nodes and A* = A*(Z) = T mu(B(Z,R*)). By (NC) for n = b and T/2 < N-b <= T
    #(E_b n B(Z,r)) <= A_0 (1 + T mu(B(Z,r)))   for all r > 0,                                                       (5.1)
and there is no late node in B(Z,R*). We show that the contribution of each block to the right side of (1.1), iterated, is at most a constant C(A_0,ell).
*Cost of one jump.* From Z = x_b, with R = dist(Z,E_b), Lemma 3(ii), (5.1) and (D) (m_i <= A_0(1+C^{i+1}T mu(B(Z,R)))) and Lemma 3(i) (sum i p_i <= C) give
    xi_b := E log^+(|x_a-x_b|/(4d(x_a))) <= C ( 1 + log A_0 + log(1 + T mu(B(Z,R))) ) .                                    (5.2)

**Lemma 5 (large holes).** Let A*(Z) >= 1. Follow the chain from Z until it lands for the first time at a node outside B(Z,R*/4), or lands for the first time after W has left B* = B(Z,R*) (a *long step*). (i) The expected number of jumps is <= C A_0 (1+A*)^{1/2}(1+log A*)^{1/2}. (ii) T int L dmu >= c A* for the occupation density L of W during the long step.
*Proof.* (ii) In both cases W has been at a distance >= R*/5 from Z before the end. So L is at least the Green function of B(Z,R*/5) with pole at Z, which is >= log 2 in B(Z,R*/10). Use (D). (W starts at Z or uniformly on a circle about Z with a radius <= 4R*/Lam <= R*/100; this gives the same bound.)
(i) Let r = inf{t : T mu(B(Z,t)) >= 1} <= R*. By (5.1) at most 2A_0 later nodes lie in B(Z,r). Let theta be the first time when W is on the circle S = {|w-Z| = r/2} (theta = 0 if the starting circle is larger). Before theta all landings are in B(Z,r), because 4d(Y) <= 4|x_c-Y|/Lam for a jump from x_c. W is a planar Brownian motion with pauses that starts at Z, or uniformly on a circle about Z; so W(theta) is uniform on S (or on the larger
starting circle). Let J be the set of the indices c of Z and of the later nodes in B(Z,r), #J <= 2A_0+1; let q_c be the probability that theta occurs in the jump from x_c before the end of the long step, and nu_c the law of W(theta) on this event. Then sum_c nu_c <= nu, the uniform measure of S, and sum_c q_c <= 1; only these inequalities are used.
*Energy.* Let G* be the Green function of B* = B(Z,R*) and I(pi) the double integral of G* with respect to pi x pi. Fix c in J and follow W from theta on, with the initial mass nu_c; remove the mass when it leaves B* (the next landing is the end of the long step), and leave it for ever where it is when it lands outside B(Z,R*/4). So all landings of the long step after theta, except the last one, are counted. Let p_a^{(c)} be the probability of a visit (landing) at x_a in B(Z,R*/4) after theta. All this mass is in the
jump from x_c at the "time" c, and the later jumps take place in the order of the indices. At the time a > c the mass p_a^{(c)} is released from a measure alpha_a on circles about x_a (for the first landing after theta it need not be uniform on them) and moves to new positions with the law alpha_a'; let beta_a be the law of the other mass. L_a = G*alpha_a - G*alpha_a' >= 0 is the occupation density of this motion. By the symmetry of G*
    I(alpha_a+beta_a) - I(alpha_a'+beta_a) = int L_a dalpha_a + int L_a dalpha_a' + 2 int L_a dbeta_a >= int L_a dalpha_a >= (p_a^{(c)})^2 .                            (5.3)
For the last inequality: by Lemma 1(ii) the radii of the circles are <= 4dist(x_a,E_a)/Lam and <= 2R*/Lam; no circle S_i for (x_a,E_a) is closer to x_a than dist(x_a,E_a)/2; so with P = min(dist(x_a,E_a),R*)/2 the function L_a is at least the potential of alpha_a for the Green function G_P of the disc B(x_a,P). All radii are <= rho = 8P/Lam, so for every measure alpha_a of mass p on B(x_a,rho) int L_a dalpha_a >= p^2 log((P^2-rho^2)/(2 rho P)) >= p^2 log(24.9) >= p^2, because Lam >= 400. In the same way (first step, potentials decrease)
I does not increase from nu_c to the first landing. Hence sum_a (p_a^{(c)})^2 <= I(nu_c) <= int int G* dnu_c dnu <= q_c log(2R*/r) <= C q_c (1+log A*), since 1 <= T mu(B(Z,2r)) <= C(2r/R*)^alpha A* by (H).
By Minkowski's inequality ( sum_a ( sum_c p_a^{(c)} )^2 )^{1/2} <= sum_c (C q_c(1+log A*))^{1/2} <= (2A_0+1)^{1/2}(C(1+log A*))^{1/2}. The number of nodes x_a in question is at most A_0(1+A*) by (5.1). By the Cauchy-Schwarz inequality the expected number of visits after theta is <= C A_0 (1+A*)^{1/2}(1+log A*)^{1/2}. Together with the at most 2A_0 visits before theta and the last jump this is (i). QED

**Lemma 6 (small holes).** For every C_* >= 1 there are m_0 and c_* > 0, depending on A_0, C_*, C_d, Lam and the UP constant, such that: if A*(Z) <= C_*, then with probability >= c_* one of the first m_0 jumps from Z leads to a late node.
*Proof.* Let R* = R*(Z), let Y* be a late node with |Y*-Z| = R*, and let n_* = A_0(1+C(C_7)C_*) be a bound for the number of later nodes in B(Z,2C_7R*), C_7 a large absolute constant ((5.1) and (D)).
*A remark on radii.* Let Z' be a node, E_{Z'} the later nodes, Y in E_{Z'}, s <= |Z'-Y|, and suppose that B(Y,s) contains at most n points of E_{Z'}. Then the cluster of Y has a radius >= kappa_1^{-n}s, kappa_1 = 40 Lam+1. Indeed one of the annuli {kappa_1^{-k}s <= |.-Y| < kappa_1^{-k+1}s}, 1 <= k <= n, contains no point of E_{Z'}, hence C' = E_{Z'} n B(Y,kappa_1^{-k}s) is isolated with
d(C') >= kappa_1^{-k}s; if the maximal cluster C of Y is larger than C', then d(C) >= 20 diam C >= 20 dist(C',.) >= d(C').
*A free annulus.* In the same way there is s in [kappa_1^{-n_*-1}R*, R*] such that no later node lies in {s/1000 <= |w-Z| < s}. Let I = E_b n B(Z,s/1000); it contains no late node. S_0 = {|w-Z| = s/30}. Follow the chain as long as its position Z' is in {Z} u I. We claim
    P( the jump from Z' leads to a late node ) >= c_6 P( the jump from Z' leads to a node outside B(Z,s) ) .                                                         (5.4)
This implies the lemma with m_0 = n_*+1: the index increases with each jump, so after at most #I+1 jumps the chain has left I; if P_i is the probability that this happens at the i-th jump, then sum P_i = 1, and the probability of success is >= c_6 sum P_i.
*Proof of (5.4).* Consider the clusters for (Z',E_{Z'}). A cluster is contained in I or disjoint from I (its diameter is at most 1/(20Lam) of its distance from Z'). The discs B(Y_i,4d_i) with Y_i in I lie in B(Z,s/400); those with Y_i outside B(Z,s) do not meet B(Z,s/2), because 4d_i <= 4|Z'-Y_i|/Lam. So the motion has to cross S_0 before it is stopped at a node outside B(Z,s), and at the first
time on S_0 it is not in an excursion. By the strong Markov property it is enough to show: from every point w_0 of S_0 the motion is stopped at a late node before it hits any circle S_k that does not belong to the cluster C* of Y*, with probability >= c_6.
The last node Y** of C* is late. By the remark (with s replaced by R*/2) the radius d* of C* is >= cR*, and so is the radius d_k of every other cluster whose disc B(Y_k,4d_k) meets B(Z,C_7R*) and is not in B(Z,s/400) (|Z'-Y_k| >= s/2 >= cR*); there are at most n_* of them. Here c depends on n_*. The discs B(Y_k,8d_k) are pairwise disjoint. Hence w_0 can be joined with the circle |w-Y**| = d* by a curve of
length <= CR* in B(Z,C_7R*/2) that has a distance >= cR* from B(Z,s/100) and from all other discs B(Y_k,d_k): take the radial segment from w_0 to the circle |w-Z| = s/2, then the segment to Y**, and replace its parts in B(Z,s/2) and in the discs B(Y_k,2d_k) by arcs of the boundary circles. A Brownian motion follows this curve at a distance < cR*/2 with probability >= c. Then it hits |w-Y**| = d*
and is stopped in this excursion with probability 3/5. QED

**5.2 The sum over a block.** Follow the chain from its first departure in the block k until it lands at a late node. Decompose the way: at a departure Z with A*(Z) > C_* begins a long step (Lemma 5); a departure Z with A*(Z) <= C_*, which is not inside a long step, is a *short step* of one jump. C_* will be chosen depending on A_0, ell and the constants of K.
*Short steps.* By Lemma 6 and the strong Markov property the expected number of short steps in the block is <= m_0/c_*, because after each of them the chain leaves the block within m_0 jumps with probability >= c_*. By (5.2) and R <= R* the cost ell + 5/2 + xi_b is <= C(A_0,ell,C_*).
*Long steps.* If x_b in B(Z,R*/4) is a departure inside a long step from Z, then dist(x_b,E_b) <= 5R*/4, so T mu(B(x_b,dist(x_b,E_b))) <= C A*(Z). By Lemma 5(i) and (5.2) the expected cost of a long step is
    <= C (1+ell) A_0 (1+log A_0) (1+A*)^{1/2} (1+log A*)^{3/2} .
*Gain.* By (4.1), Lemma 5(ii) and N-b-1 >= T/2 for the departures in the block (N-b > T/2 = 2^{k-1}),
    E sum_b (N-b-1) gamma_b >= (T/2)(1/2) int L_tot dmu >= c_8 E sum_{long steps} A*(Z) .
Choose C_* so large that the cost of a long step is <= c_8 A*(Z) for A* > C_*. Then the long steps contribute at most 0 in total, and the contribution of the block is at most C(A_0,ell,C_*) m_0/c_*.
The blocks with 1 <= k <= 1+log_2(N-j) contain all departures except possibly the one with b = N-1, which leads to x_N and costs at most ell+5/2. With (2.3) this proves
    log( ||w_N||/|w_N'(x_j)| ) <= C (1+log(N-j)),   C = C(A_0,ell,C_d,UP constant).
*Blockwise form* (remark of the hostile auditor, R1). The block k uses (NC) only for the tails with T/2 < N-n <= T, T = 2^k. If A_0(k) is the constant for these tails, the proof gives log(||w_N||/|w_N'(x_j)|) <= C(1+ell) + sum_{1<=k<=1+log_2(N-j)} F(A_0(k)). In the proof above F is doubly exponential (Lemma 6). With another argument in place of Lemma 6 a power of
(1+ell)A_0(k) is enough (audit_hostile_B6.md, Section 5, R2; read by the integrator, not checked again).
*Lebesgue constants.* Let L_j = w_N/(w_N'(x_j)(z-x_j)). g_K is Hoelder continuous, g_K(z) <= C dist(z,K)^beta, so |w_N| <= e^C||w_N|| at distance <= N^{-1/beta} from K (Bernstein-Walsh). For z in K with |z-x_j| >= N^{-1/beta}, |w_N(z)/(z-x_j)| <= N^{1/beta}||w_N||; for the other z the maximum principle on the disc of radius N^{-1/beta} about x_j gives
|w_N(z)/(z-x_j)| <= e^C N^{1/beta}||w_N||. So ||L_j|| <= N^C and Lambda_N <= N^{C+1}. QED

## 6. Proof of Proposition 3

By the structure theorem for Leja sequences of the circle (Bialas-Ciez and Calvi), for all k, m >= 0 the points x_i, m2^k <= i < (m+1)2^k, are the vertices of a regular 2^k-gon. Let I be an interval of T consecutive indices, B a disc centred on the circle, J its arc, mu(B) = |J|/(2 pi). Let 2^k be the smallest power of 2 with 2^k >= T. I is covered by two of the index blocks of length 2^k < 2T
(one block if T = 1), and each has at most 1 + 2^k mu(B) points in J. So the number of points of I in J is <= 2 + 4T mu(B) <= 4(1+T mu(B)). (For the circle of diameter 1 the statement is the same.) QED

## 7. Facts that are used, and literature

UP sets: Pommerenke (capacity density, Hoelder continuity of the Green function, Cantor sets in UP sets). Doubling of harmonic measure on uniform domains with the capacity density condition: Jerison-Kenig (NTA domains, quasidiscs), Aikawa and Hirata (uniform and semi-uniform domains). Leja sequences of the circle: Bialas-Ciez and Calvi. The question: Andrievskii and Nazarov.
Random reference points and the expected cost of a node were introduced on the line by Pouchol (arXiv:2607.01836, Section 3.1). The hostile auditor searched for results of the type of Theorems 1, 2 (30 December 2026) and found none; names and credits: audit_hostile_B6.md, Section 8.

## 8. What remains, and remarks

1. **Which Leja sequences have no crowds?** For some tau < 1 there are tau-Leja sequences of the circle with crowds of size c log N/loglog N; for tau = 1 the constant A_0 cannot be bounded in terms of C_d and the constant of uniform perfectness (audit_hostile_B6.md, Section 7, Propositions X and Y, with proofs; found by the auditor). On the circle the bound for Lambda_n is polynomial for all tau, so (NC) is not necessary.
The natural question is whether the crowd constants A_0(k) of the tails with 2^{k-1} < N-n <= 2^k satisfy sum_{k <= log_2 N} F(A_0(k)) <= C log N with a function F for which Theorem 1 holds blockwise; F has to be almost linear for this. For one fixed set, for instance a square or a snowflake, and tau = 1 the question is open.
2. *The examples of constructor_B5_v2.md, Theorem 2(b), violate (NC).* The proof of Theorem 1 uses the sequence only through (2.2) and (NC); so Theorem 1 holds also for weighted Leja sequences with an arbitrary external field, if (NC) holds with respect to the equilibrium measure mu of a set K with (D) that contains the nodes. In the example p rings |z| = 2^{-s}, s = 2p, 2p-1, ..., p+1, get n = 2^p nodes each, one ring
after the other. For the tail that begins with the ring s = p+m, T <= mn, and (H) at the point 0 gives T mu(B(0,1.1*2^{-s})) <= C mn 2^{-alpha m}. (NC) would give n <= A_0(1+C mn 2^{-alpha m}), which is false for m >= C(A_0) and large n. (Here 0 is a node, so 0 is in Gamma.)
3. *The chain by linear algebra* (remark of the hostile auditor). By (2.1) at x = Y_k the numbers P_1,...,P_m, gamma are the solution of the linear system sum_{i != k} P_i log|Y_i-Y_k| + P_k log(4^{-2/3}d_k) + gamma = log|X-Y_k|, k = 1,...,m, sum_i P_i = 1. So P_i is the harmonic measure, seen from X, of points with the effective radii 4^{-2/3}d_i.
4. *Simulation of the chain* (code_B/chain_test.py, chain_jumps.py; walk on spheres; isolation constants 400 and 20). Lemma 1(i) was confirmed for random sets with clusters (10, 20, 40 points). The mean number of jumps from x_{N-T} to x_N for T = 10, 40, 160, 640, tau = 0.3: circle 2.7, 4.2, 5.0, 7.2; Koch snowflake 3.1, 4.3, 6.0, 7.0 (statistical error up to 0.4): about log T. The hostile auditor confirmed (1.1) and Lemma 1 with the exact chain.

## 9. Changes against constructor_B6.md

1. Lemma 5: a long step also ends at the first landing after W has left B(Z,R*) (Issue 1, a real gap in the audited text). In 5.2 nothing changes: all departures inside a long step are from nodes in B(Z,R*/4), the next step may start again at such a node, each long step has its own gain (the occupation densities of disjoint pieces of W add up) and its own cost.
2. Lemma 5(i): nu_c only before the end of the long step; (5.3) for every measure on the small circles (Issues 2a, 2b). 3. Lemma 4 for a start on a circle (Issue 3). 4. (H) for s <= diam K (Issue 4). 5. The example of a segment (Issue 5). 6. The dependence on A_0 is doubly exponential in this proof; blockwise form (Issue 6, R1). 7. Status, "Meaning" and Section 8 say what (NC) is: a sufficient condition that fails for some sequences (Issue 7).
8. Theorem 2 refers to the construction. 9. Left out, because they are heuristics or rest on a reduced model: the old remarks 2 and 3 of Section 8 (disconnected sets; how crowds could be controlled), the list for the auditor, the old text for the sheet.
