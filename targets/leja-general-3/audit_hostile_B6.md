Curated by Paata Ivanisvili

# N162, constructor B, sixth report, second version (B6b): hostile audit

Target: `n162_B6b_audit_version.md`, md5 b4b566b435a406bfebe606c769f2b6b5 (checked before reading).
It replaces `n162_B6_audit_version.md`, md5 d698b2ec52551a4292dade40ff495d97 (read first; the parts that are the same are Sections 2.1-2.3, the late nodes, the free annulus).
Auditor: hostile auditor, own machine. Started Wed Dec 30, 2026, 08:17 AM PST; new version since 08:29 AM. The other files on the same target were not read.

**STATE: complete (Wed Dec 30, 2026, 09:47 AM PST). No fatal error found. New in this report: two counterexamples to the hypothesis (NC) (Section 7).** Programs were run on the auditor's machine only and are not part of the shared folder; all constructions are described completely.

## 0. Verdicts

| claim | verdict |
|---|---|
| Theorem 2 (chain inequality with the drift gain; no hypothesis) | **VALID** |
| Theorem 1 ("no crowds" implies the polynomial bound; K uniformly perfect, mu doubling) | **VALID WITH FIXES**: one real gap in the proof of Lemma 5(i) (issue 1; one line repairs it), small fixes in issues 2-4 |
| Proposition 3 (circle, tau = 1, A_0 = 4) | **VALID** |
| Lemmas 1, 2, 3, 6, (2.4), (4.1), 5.2 | VALID (4: cosmetic addition, issue 3) |
| Lemma 5 | (ii) VALID; (i) VALID WITH FIXES (issues 1, 2) |
| "For quasicircles the question is reduced to (NC)", Section 8 item 1 | **TO BE REWORDED (issue 7)**: (NC) is false for some tau-Leja sequences, tau < 1, already on the unit circle (Proposition X in Section 7, with proof); and for tau = 1 the constant A_0 cannot be bounded in terms of C_d and the uniform perfectness constant (Proposition Y, with proof). For one fixed K and tau = 1: open |
| example "K a segment" for uniform domains (Section 1) | wrong reason, right conclusion (issue 5) |

## 1. Table: step - what I checked - result

**Section 1, setting.** Leja property for k = 0 is trivial (w_0 = 1). For infinite K all M_k are finite and the nodes are distinct, so all logarithms used later are finite. The case x_0 not on Gamma is excluded by "nodes on Gamma" (needed: Theorem 1 uses (NC) and (D) at the centre x_b, also for b = j = 0).

| step | what I checked | result |
|---|---|---|
| 2.1 partition | intersecting isolated sets are nested: with v in C n C', u in C\C', u' in C'\C one gets dist(C) <= diam C' <= dist(C')/(20Lam) <= diam C/(20Lam) <= dist(C)/(20Lam)^2, impossible because dist(C) > 0. Singletons are isolated, so the maximal isolated sets partition E. One-node clusters: diam = 0, d = dist/Lam > 0, no special case arises. | ok |
| 2.1 discs | Y_k and X lie in (E u {X}) \ C_i, so |Y_i-Y_k| >= Lam max(d_i,d_k), |X-Y_i| >= Lam d_i; the open discs B(Y_i,Lam d_i/2) are disjoint and do not contain X. | ok |
| 2.2 stop rule | Poisson kernel for ratio 1/4: (1-r)/(1+r) = 3/5, (1+r)/(1-r) = 5/3. The stopped part of v has the density (3/5)/p * p = 3/5, so it is uniform with mass exactly 3/5, given w and the whole past before w. The number of excursions is geometric with parameter 3/5, sum H_i = 5/3, P_i = (3/5)H_i. The rule uses one extra uniform variable per excursion, so sigma is a randomised stopping time; no measurability problem. If the walk is not stopped, v has another law, but only the start point v matters for the continuation. A return to the same S_i is a new excursion and is counted in H_i. | ok |
| 2.2 gamma | E log|B(sigma ^ tau_r)-x| = log|X-x| + L_r(x); L_r increases; P(tau_r < sigma) = O(1/log r); E[log|v_end-x|; sigma < tau_r] converges by dominated convergence (v_end lies on finitely many circles). So gamma = lim P(tau_r < sigma) log r exists, is >= 0, does not depend on x, and L(x) is finite for x != X. | ok |
| Lemma 1 (i) | for x in C_k: L(x) <= H_k max G(w,x), G(w,x) = log|(16-x' w)/(4(w-x))| (unit d_k, x' = conj x) <= log(16.05/3.8) = 1.441; times 5/3 gives 2.41 P_k. Conditional mean on S_i' = max(log|Y_i-x|, log 4d_i): for i != k |Y_i-x| >= Lam d_i > 4d_i; for i = k, x != Y_k it is >= log|Y_k-x| + log 80 = ... + 4.38. Signs: 2.42 - 4.38 < 0. x = Y_k: ok with 5/2. | ok |
| Lemma 1 (ii) | later nodes and X are outside the cluster of Y because Y has the largest index in it. | ok |
| 2.3 | recomputed: M_a - ell <= M_b + sum_{b<=i<a} log|x_a-x_i|; the term i = b gives log|x_a-x_b|; the N-b-1 indices b < i < N give the coefficient of gamma_b; a = N: Phi_N = 0 and log|x_N-x_b| <= 0 because diam K <= 1; the term P(a=i)(5/2 - log 4d(x_i)) occurs only for i < N. (1.1) and (2.3) follow. | ok |
| 2.4 | the nodes later than x_a have distance >= Lam d(x_a) from x_a (Lemma 1(ii)), and 4d' <= 4|x_a-Y'|/Lam for the next step, so its circles stay at distance >= (Lam-4)d(x_a) > 5d(x_a) from x_a. v_end is uniform on S' given the landing and everything before the last hit of S; so the index chain has the same law if W continues from v_end. (2.4): integrate (2.1) in x against mu (Fubini is harmless by (H)); telescoping over the jumps; the number of jumps is <= N. | ok |
| Lemma 2 (1) | p in C_i: |Y_i-p| <= d_i/20, disc in B(p,4.05s). p not in C_i: d_i <= |Y_i-p|/Lam, |Y_i-p| <= 3s/(1-4/Lam) < 3.04s. | ok |
| Lemma 2 (2) | C' = E n B(Y_i,t/kappa): diam <= 2t/kappa, dist to the rest >= t(1/2-1/kappa) = 40Lam t/kappa, so exactly the isolation condition; |X-Y_i| >= 2s-1.1s = 0.9s > t/2. C' contains C_i if C_1 >= kappa/20; maximality gives C' = C_i and d_i >= 40t/kappa >= t/(3Lam), contradiction if C_1 > 3Lam. (3.1): Y_k is in another cluster because q is not in C_i. | ok |
| Lemma 2 (a), (b) | Cantor construction with scales (4C)^{-n}s: 2^n points, separated, natural measure has nu(B(x,r)) <= C(r/s)^beta, so capacity >= cs (F closed). (b): F lies inside the circles S_i, so at the hitting time of F the motion is in an excursion (or was stopped before in B(p,3s)); the stop probability at the end is (3/5)/p >= 9/25 for every v, so conditioning on the path does no harm. | ok |
| Lemma 3 (i) | f >= log cap(F_p) everywhere (Frostman), L <= H_i log((16+1/2)/2) on B(Y_i,d_i/2); E f(v_end) <= log R + C; f >= log|v-X| - C for |v-X| >= 4R. gamma >= 0 is dropped with the right sign. | ok |
| Lemma 3 (ii), claim | (3.1) is applied with p = Y_i, s = t: d_i <= t <= D_i/2 ok. B(Y_k,5s) and B(Y_i,s) are disjoint (8s between the centres); S_i' lies in B(Y_i,s) if C_1 >= 64kappa, so a stop in B(Y_k,5s) is not a landing at Y_i. Geometric decay with ratio 1/(16kappa). | ok |
| Lemma 3 (ii), sum | S_k lies in 4B_l, X does not; at the entrance into 4B_l the distance to Y_k is >= 3*2^iR/64 > D_k/100. D is within a factor (1 +- 1/100) of |v_end-X|, so i-1, i, i+1 suffice. Terms with u = (d_k/D_k)^c < m_i^{-2}: P log <= C h_l u^{3/4}. | ok |
| (H) | Gamma is UP: ok. The proof gives (H) for s <= diam K only; it is used only there (Lemma 4: Lam d_i/8 <= diam K/8; Lemma 5: radii <= 2R*). See issue 4. | ok |
| Lemma 4 | Jensen: int_{B(Y,rho)} log(rho/|y-Y|) dmu = int_0^rho mu(B(Y,t)) dt/t <= (C/alpha) mu(B(Y,rho)); g(Y_i) = 0 by regularity. L >= c_1 P_i on the annulus: the Green function of {rho/8 < |.-Y_i| < 4rho} at (|u| = 2rho, |y| = rho). Lam depends on C_d, UP only; C_2, alpha, c_1 do not depend on Lam: no circle. | ok (issue 3) |
| (4.1) | g(start) >= 0, 0 <= g(end) <= sum of g(v_end) over the jumps. | ok |
| (5.1), (5.2) | (NC) with n = b, centre x_b; T/2 < N-b <= T. m_i <= A_0(1+C_d^{i+1}T mu(B(Z,R))); sum (i+1)p_i <= C by Lemma 3(i). | ok |
| Lemma 5 (ii) | |v_end-Z| >= 0.98 R*/4 at the end; L >= Green function of B(Z,R*/5); start on a circle of radius 4d(Z) <= 4R*/Lam harmless. | ok |
| Lemma 5 (i) | W(theta) uniform: ok. Order of the releases by index, for fixed c: ok. (5.3): <a+b,a+b>-<a'+b,a'+b> = <a-a',a+a'+2b>, ok. I >= 0, so sum_a (p_a^{(c)})^2 <= I(nu_c) <= q_c log(2R*/r). Minkowski, Cauchy-Schwarz ok. BUT the mass that leaves B* is removed and never counted again. | **GAP, issue 1**; also issues 2a, 2b |
| Lemma 6 | see Section 3 below; recomputed all distances. | ok |
| 5.2 | short steps: m_0/c_*; long steps: cost O(A*^{1/2} log^{3/2} A*) against gain c_8 A*; N-b-1 >= T/2 because N-b > T/2 are integers and T/2 >= 1 is an integer. | ok after issue 1 |
| Lebesgue constants | Bernstein-Walsh and maximum principle: ok. | ok |
| Prop. 3 | see below. | ok |

## 2. Issues, with the complete text of each fix

**Issue 1 (to be fixed; a real gap, not fatal). Lemma 5(i): the motion can leave B* = B(Z,R*) without landing, come back, and land again in B(Z,R*/4).**
The text removes the mass when it leaves B*, so sum_a (p_a^{(c)})^2 <= C q_c (1+log A*) is proved only for the landings *before* W leaves B*. But the long step, as defined, goes on until the first landing outside B(Z,R*/4), and the claim (i) counts all its jumps. The probability of a return is not small in general (if there is just one late node at the distance R*, it is bounded from below).
Repeating the argument at each return does not help: the returning mass sits in jumps from up to A_0(1+A*) different nodes x_c, and Minkowski's inequality then costs a further factor (A_0(1+A*))^{1/2}; the result is of the order A* and cannot be absorbed by the gain c_8 A*.
*Fix (one line, everything else unchanged).* Define: "Follow the chain from Z until it lands for the first time at a node outside B(Z,R*/4) **or lands for the first time after W has left B* = B(Z,R*)** (a *long step*)." Then
- (i) All landings of the long step except the last one are in B(Z,R*/4) and happen before W leaves B*; exactly these are counted by p_a^{(c)} (after theta) and by the 2A_0 landings before theta. So the proof in the text gives (i).
- (ii) In both cases W has been at the distance R*/5 from Z before the end, so L >= Green function of B(Z,R*/5) with the pole Z, as before.
- 5.2: all departures inside a long step are still from nodes in B(Z,R*/4) (not late); the next step may start again at a node in B(Z,R*/4), but each long step has its own gain (the occupation densities of disjoint pieces of W add up) and its own cost, and E(cost - c_8 A*) <= 0 for each of them. The number of long steps is not needed. The count of the short steps (Lemma 6, m_0/c_*) does not use the definition of the long steps.

*The claim (i) is true also with the original definition.* Keep the mass for ever and use the kernel log(2R*/|u-v|) on the whole plane. By (2.1) the potential of the released mass changes by L_a - gamma_a p_a, so with the total mass q_c
    I(alpha_a+beta_a) - I(alpha_a'+beta_a) = int L_a d(alpha_a+alpha_a'+2beta_a) - 2 q_c gamma_a p_a >= p_a^2 - 2 q_c gamma_a p_a .
Let m be the uniform measure of |w-Z| = 2R* and Y* a late node with |Y*-Z| = R*. From a point of this circle W hits B(Y*,R*/10) before it leaves {R*/2 < |w-Z| < 4R*} with probability >= c, and by Lemma 2(b) (p = Y*, s = R*/10) it is then stopped in B(Y*,R*/2) with probability >= c; every stop at a point with |v-Z| >= R*/2 is a landing outside B(Z,R*/4) and ends the long step.
So E int L dm <= log 2/c for the rest of the long step, and (2.1) integrated against m gives E sum gamma + E log^+(|W_end-Z|/2R*) <= C. Hence sum_a gamma_a p_a <= C q_c, I(final) >= -C q_c^2, I(nu_c) <= q_c log(4R*/r), and again sum_a (p_a^{(c)})^2 <= C q_c(1+log A*), now for all landings of the original long step.

**Issue 2 (to be fixed, small). Lemma 5(i), two details.**
(2a) If r/2 > R*/4 the long step can end before the time theta. *Fix:* let nu_c be the law of W(theta) on the event that theta is reached in the jump from x_c **before the end of the long step**. Then sum_c nu_c <= nu and sum_c q_c <= 1, and only these inequalities are used.
(2b) "the mass is released from a mixture alpha_a of uniform measures on circles about x_a" is not exact for the first landing after theta: if S cuts the ring between S_i and S_i', the event "theta occurs before v_end" depends on v_end. *Fix:* uniformity is not needed in (5.3). Let P = min(dist(x_a,E_a),R*)/2. All radii are <= rho := 8P/Lam, and for *every* measure alpha_a of mass p_a on B(x_a,rho)
    int L_a dalpha_a >= int int G_{B(x_a,P)} dalpha_a dalpha_a >= p_a^2 log( (P^2-rho^2)/(2 rho P) ) >= p_a^2 log(24.9) >= p_a^2     (Lam >= 400).

**Issue 3 (cosmetic). Lemma 4 / (4.1).** Lemma 4 is proved for the occupation density of the motion that starts at the node x_b, but (4.1) uses it for W, which starts on the circle |w-x_b| = 4d(x_b); there L is smaller by the Green function of B(x_b,4d(x_b)). *Fix:* add "The same proof works if B starts on |w-x_b| = 4d(x_b): since |x_b-Y_i| >= Lam max(d_i,d(x_b)), this circle lies outside B(Y_i,Lam d_i/2)."

**Issue 4 (cosmetic). (H)** with constants depending only on C_d and the UP constant is true for s <= diam K, not for all s <= 1 (take diam K very small, s = 1, r = diam K). *Fix:* "0 < r <= s <= diam K"; only such radii are used. Or normalise diam K = 1: for K' = K/diam K the left side of Theorem 1 is larger by log(1/diam K) >= 0.

**Issue 5 (to be fixed, a wrong example in Section 1).** The complement of a segment is not a uniform domain (the points +-i*eps near the middle of the segment can only be joined around an end point). (D) holds for a segment because of the density 1/(pi sqrt(1-x^2)). *Fix:* "This holds if Omega is a uniform domain, for instance if K is a closed quasidisc or a quasicircle, or a uniformly perfect, uniformly disconnected set; it also holds if K is a segment (explicit density)."

**Issue 6 (cosmetic, but it matters for the later use). Section 8, remark 2: "the dependence on A_0 in my proof is exponential (Lemma 6)".** As written it is doubly exponential: n_* is about A_0 C_*, the radii are only >= kappa_1^{-2n_*}R*, and a Brownian motion follows a curve of length C R* at the distance kappa_1^{-2n_*}R* with probability about exp(-C kappa_1^{2n_*}). The remark that only the tails with 2^{k-1} < N-n <= 2^k are used in the block k is correct.

**Issue 7 (to be fixed; the status claims, not the proofs).** Section 1 ("For quasicircles the question ... is reduced to (NC)"), Section 8 item 1 ("do tau-Leja sequences have no crowds, with a constant that depends only on K and tau?") and the last line of the proposed sheet text are too optimistic. By Proposition X (Section 7 of this report) the answer is NO for some tau < 1, already for K = the unit circle, where the polynomial bound is true. By Proposition Y the constant depends, also for tau = 1, on more than the doubling and the uniform perfectness constant. So (NC) is a sufficient condition that is not always satisfied and not necessary.
*Fix, Section 1:* "For quasicircles (NC) is a sufficient condition. It holds for tau = 1 on the circle, but not for all tau-Leja sequences, tau < 1, not even on the circle; so for tau < 1 one needs a version of (NC) on average over the dyadic values of T."
*Fix, Section 8, item 1:* "Which Leja sequences have no crowds? For tau < 1 there are tau-Leja sequences of the circle with crowds of size c log N/loglog N; for tau = 1 the constant A_0 cannot be bounded in terms of C_d and the constant of uniform perfectness. The natural question is whether the crowd constants A_0(k) of the tails with 2^{k-1} < N-n <= 2^k satisfy sum_{k <= log_2 N} F(A_0(k)) <= C log N with a function F for which Theorem 1 holds blockwise; F has to be almost linear for this."
*Fix, last line of the sheet text:* "\emph{Open:} whether crowds are rare enough, on average over the dyadic values of $N-n$, for all $\tau$-Leja sequences of a quasicircle. Without the average this is false for some $\tau<1$ even on the circle, although the polynomial bound is known there; so the theorem is only a sufficient criterion."
Also the sentence in STATUS "probably false with a uniform constant for some disconnected sets" rests on a reduced model (each component filled in van der Corput order). Exact Leja sequences (tau = 1) of two circles do not show this, see Section 4; the reason of Propositions X and Y is a different one.

## 3. The points that decide the validity (own derivation)

**(P1) Neutral landing (Theorem 2).** Put rho_k = d_k 4^{-2/3}. By (2.1) at x = Y_k (L(Y_k) = H_k log 4 = (5/3)P_k log 4) the unknowns P_1,...,P_m, gamma solve the *linear system*
    sum_{i != k} P_i log|Y_i-Y_k| + P_k log rho_k + gamma = log|X-Y_k|  (k = 1..m),   sum_i P_i = 1.
So the chain is explicit: P_i is exactly the "harmonic measure from X" of points with the effective radii rho_i, and gamma the corresponding value of the Green function at infinity; the Brownian motion is only needed to see P_i >= 0, gamma >= 0 and to treat the other points of the clusters. This gives a second check of Lemma 1: for x = Y_k the difference of the two sides is P_k((5/3) log 4 - 5/2) <= 0; for x in C_k, x != Y_k it is <= P_k(2.42-4.38) + 0 <= 0.
I solved this system numerically for 400 random sets (1-25 points, clusters with distances down to 1e-12): P_i > 0, gamma > 0, and Lemma 1(i) holds in all cases.

**(P2) Drift gain.** Integrating (2.1) against mu and using g = 0 at the nodes: gamma_b = int L_b dmu - E g(v_end), and (Lemma 4) the second term is at most half of the first if the stopping circles are small compared with the distances (Lam large): the time spent (measured by mu) in the ring 8d_i <= |y-Y_i| <= Lam d_i/8 is >= c_1 P_i times its mass, and by (H) this mass is >= c Lam^alpha times mu(B(Y_i,8d_i)).
So (N-b-1) gamma_b >= (T/4) int L_b dmu: the gain is the expected number of "missing" nodes seen by the motion. In a disc B(Z,R*) without late nodes the motion sees at least c A* of them before it leaves. This replaces the lower bound (RT)(b) of the first version. I checked that g >= 0 is used only at the ends and that no lower bound for the number of nodes enters.

**(P3) Number of jumps in a hole.** A hole for late nodes may contain up to A_0(1+A*) nodes of the block, so a priori the chain could make about A* jumps in it, and the gain c A* would not be enough. The energy argument gives (A* log A*)^{1/2} jumps: when the mass p_a sitting on small circles about x_a is released, the energy sum G*(pi,pi) drops by at least p_a^2. This is the decisive new step. It is correct for the mass that has not left B*; for the rest see issue 1.
The order (A*)^{1/2} is sharp for arbitrary orders of the nodes (rings of radii 1+i/m, i <= m, m nodes on each ring, ordered outwards: about m jumps for m^2 nodes), so the step cannot be improved without more information on the order.

**(P4) Lemma 6, distances.** |Z'-Z| < s/1000; discs of clusters in I: radius <= 4*(2s/1000)/400, inside B(Z,s/400). Clusters outside B(Z,s): 4d_i <= (|Y_i-Z|+s/1000)/100, so B(Y_i,4d_i) is outside B(Z,0.98s). S_0 = {|w-Z| = s/30} lies between, so at the first time on S_0 no excursion is running. No later node lies in {s/1000 <= |w-Z| < s}, so "outside I" means "outside B(Z,s)". Y* is late, so the last node Y** of its cluster is late.
Radius of C*: B(Y*,R*/2) has at most n_* later nodes and |Z'-Y*| >= 0.999R*. All other discs near the curve have radii >= c(n_*)R*; tube lemma. The number of trials is at most #I+1 <= n_*+1. ok.

**(P5) Order of the constants.** (C_d, UP) -> alpha, C_2, c_1 -> Lam -> constants of Lemmas 2, 3, 5 and c_8 -> (A_0, ell) -> C_* -> n_* -> m_0, c_* -> C. No circle.

**(P6) Proposition 3.** Bialas-Ciez and Calvi (Pseudo Leja sequences, Theorem 5; see also Calvi-Phung 2011): the first 2^{k+1} points are the 2^k-th roots x_0^{2^k} followed by a rotated Leja section of length 2^k; by induction every index block [m2^k,(m+1)2^k) is a regular 2^k-gon. T consecutive indices meet at most two blocks with T <= 2^k < 2T; an arc of measure mu(B) has at most 1+2^k mu(B) points of each. 2+4T mu(B) <= 4(1+T mu(B)). ok.

## 4. Tests

- Exact chain by linear algebra (P1): 400 random sets, no violation of Lemma 1, P_i > 0, gamma > 0.
- (1.1) on real sequences, exact chain: circle, Koch snowflake, triangle with unequal sides, tau = 1 and 0.3, N = 256, all b < N: Phi_b is smaller than the right side of (1.1) in all cases (smallest difference 0.19). Expected number of jumps from x_{N-T} to x_N: 1.9-2.1 for T = 4, 3.7-4.0 for T = 32, 5.2-6.3 for T = 256; the expected sum of the costs grows from 2.4-5.3 (T = 4) to 5-6 (tau = 1) and 10-14 (tau = 0.3) for T = 256.
- Ring example of (P3), exact chain: m^2 = 16, 64, 144, 256, 400, 576 nodes on m rings, ordered outwards: expected number of jumps 3.68, 5.47, 7.01, 8.51, 9.76, 11.13 (about m/3 for large m), while sum_a p_a^2 stays at 1.7-1.8. So the energy bound is confirmed, and the exponent 1/2 in Lemma 5(i) is sharp for general orders.
- (NC) for exact Leja sequences (tau = 1, on 8-16 N candidate points), sets that are less symmetric than those in the text:
  *triangle with sides of different harmonic measure (0.403, 0.339, 0.258), N = 16384 and 65536*: largest number of tail nodes in an arc with T mu = 1/4, 1, 4: 2, 3-4, 7 for all T = 4,...,4096; no growth with T or N (the imbalance of whole sides grows slowly, to about +-5.5; this is compatible with (NC));
  *circle plus a circle of radius rho at the distance rho*: rho = 0.01 (mass 0.0129, N = 32768), rho = 0.05 (mass 0.061, N = 8192): largest count/(1+T mu) for the small circle 1.53 and 1.40, never two nodes in a row; *two circles, radii 1 and 1 (0.3) at the distance 1 (2)*, N = 16384: largest quotient 1.20, imbalance within [-1.0, 1.2].
  So the reduced model of Section 8, remark 2 (crowds 4 -> 20 for a component of mass 0.013) does not describe exact Leja sequences in this range; there the components do not run through complete van der Corput cycles.
- tau < 1: see Section 7. A second example (seen only numerically): circle, 60 initial nodes, one arc of mass 2/15 whose gaps are 4/3 as long as the others; afterwards always the best midpoint of the current generation of gaps. From n = 128 to 131072 each node is within the factor exp(-0.03) of the maximum, and the imbalance of the arc grows from [-2.5,0.3] to [-5.6,4.1], about like log n.

## 5. Two recommendations (not needed for the validity)

**R1. State the theorem blockwise.** The block k uses (NC) only for the tails with 2^{k-1} < N-n <= 2^k. If A_0(k) is the constant for these tails, the proof gives without any change
    log(||w_N||/|w_N'(x_j)|) <= C(1+ell) + sum_{1 <= k <= 1+log_2(N-j)} F(A_0(k)) .
In view of Propositions X and Y only a form like this has a chance to be true in general, and even then only with an almost linear F (see 7.8(c)).

**R2. Lemma 6 can be replaced by an easier argument with polynomial constants, so F(A) <= C((1+ell)A)^c.** ("I expect that a power is enough" is correct.)
*Ignored nodes.* Let A be any non-empty subset of E_b ("active" nodes). Run 2.1-2.2 with A in place of E. For x in E_b \ A one has E log|Y-x| <= E log|v_end-x| = log|X-x| + L_b(x) - gamma_b (mean over S_i' >= value at Y_i). So (1.1) holds with the additional term sum_{b<i<N, x_i not in A} L_b(x_i) on the right, and Lemmas 2-4 hold for A.
*Small holes.* Let A*(Z) <= C_*, r = min(R*, inf{t: T mu(B(Z,t)) >= 1}); B(Z,r) contains at most 2A_0 later nodes. Choose s in [kappa_1^{-2A_0-1}r, r] such that no later node lies in {s/1000 <= |w-Z| < s}, I = E_b n B(Z,s/1000), and ignore, as long as the chain is in {Z} u I, the block nodes with s <= |x-Z| < 4R* (at most A_0(1+C C_*)). Then:
 (i) From S_0 = {|w-Z| = s/30} the motion reaches |w-Z| = R*/2 before B(Z,s/400) with probability >= c/(1+log(R*/s)), then B(Y*,R*/10) inside {R*/4 < |w-Z| < 3R*} with probability >= c, and by Lemma 2(b) (for the active nodes, p = Y*) it is stopped in B(Y*,R*/2) with probability >= c. All active nodes that can stop it there are late, or the last node of their cluster is late. So (5.4) holds with c_6 = c/(1+log(R*/s)) >= c/(A_0+log(2C_*)); no curve has to be followed.
 (ii) Each ignored node costs L(x) <= C(1+log(R*/s)) <= C(A_0+log(2C_*)): before the motion leaves B(Z,16R*) the density is at most log(64R*/s), and each time it is stopped before with probability >= c (Lemma 2(b) at Y*).
So a small hole costs at most a fixed power of (1+ell)A_0C_*, and C_* itself is a power of (1+ell)A_0.

## 6. Is Theorem 1 useful for the sheet? What is open?

**What the source asks.** Polynomial growth of Lambda_n for all uniformly perfect K in C and all tau in (0,1], and a substitute for the Key Lemma for complex points.
1. *No new set K is settled.* The only case in which the hypothesis is verified for all sequences is the circle (and the closed disc with x_0 on the circle), tau = 1; there Lambda_n <= n is known (Ounaies; before that Calvi-Phung, Chkifa). For tau < 1 on the circle the hypothesis fails for some sequences (Section 7), although the conclusion is known (result (e)). For the sets in (a), (b), (g) of the sheet (NC) was not proved, but it is not needed there. With the unconditional window estimate (eq. (window) of the sheet) (NC) holds for all K with (D) with A_0 = C log^4 N; inserted into Theorem 1 (even with R2) this gives a power of log N that is worse than the known exp(C log^4 N).
2. *Unconditional content.* Theorem 2 needs no hypothesis at all. The proof uses only (2.2), so it is a statement about arbitrary points: if x_0,...,x_q lie in a set of diameter <= 1, then for the functional of Andrievskii and Nazarov log( |x_0-x_q| I_tau(x_0,...,x_q) ) <= expected sum of the costs along the chain. This is an explicit planar substitute for the *method* of the Key Lemma (not for its bound, which is false in the plane, result (h)).
   The chain can be computed by linear algebra (P1), loses O(1) per jump and nothing for distant nodes, and it has the drift gain. I think that Theorem 2, Lemma 5 (energy) and (4.1) are the valuable parts.
3. *Conditional content.* Theorem 1 is a clean sufficient criterion for all quasicircles, valid with the fix of issue 1. For tau = 1 and one fixed simple set the hypothesis is plausible: exact Leja sequences show no growth of crowds (Section 4). But there is no hope for constants that depend only on the geometric constants (Proposition Y), and for tau < 1 only an averaged version can be true. For the sheet I recommend a short remark in "Still open" (Theorem 2, Theorem 1 as a criterion, Proposition X as its limit), not a new item in the list of results.

**Still open.** (i) polynomial growth for quasicircles, for every tau; (ii) (NC) with a constant A_0(K) for tau = 1 on a fixed set other than the circle; (iii) an averaged version for all tau; by 7.8 it can hold for all tau-Leja sequences of the circle only with an almost linear dependence on A_0.

## 7. (NC) and (RT) are not true in general: two counterexamples with proofs (Propositions X and Y)

(found between 09:05 and 09:38 AM PST, Dec 30, 2026; X: tau < 1 on the unit circle, 7.1-7.6; Y: tau = 1, 7.7. These proofs were written by the auditor and have not been read by anybody else.)

> **Proposition X.** There are an absolute constant tau_0 in (0,1) and a tau_0-Leja sequence (x_n) of the unit circle T (all nodes on T) with the following property. For every q >= 1 there are an index n and an arc B of T with mu(B) <= 1/(2q) such that the 2q *consecutive* nodes x_{n+1},...,x_{n+2q} all lie in B.
> So #(E_n n B) = 2q > A_0(1+(N-n)mu(B)) for N = n+2q as soon as q > A_0: neither (NC) nor (RT)(a) holds, for any A_0. By the maximum principle the same sequence is a tau_0-Leja sequence of the closed disc.

For the circle and the disc the polynomial bound is known for every tau (result (e) of the sheet). So (NC) is sufficient, but not necessary, and for tau < 1 it cannot be derived from the tau-Leja property, not even for the simplest quasicircle.

**7.1 A game on Z_m.** Let m = 2^p, and let x_0,...,x_{m-1} be the m-th roots of 1. Put zeta_k = e^{pi i(2k+1)/m}, k in Z_m; these are the other 2m-th roots of 1. Let |k| be the cyclic distance of k from 0, and G(k) = -log|zeta_k-zeta_0| = -log(2 sin(pi|k|/m)), k != 0. Then
 (G1) G is even, as a function of a real variable convex on (0,m), G >= -log 2, |G'(t)| <= 1/|t|, and log(m/(2 pi|k|)) <= G(k) <= log(m/(4|k|)) for 1 <= |k| <= m/2;   (G2) sum_{k != 0} G(k) = -log m.
For a non-empty S in Z_m let w_S be the product of z-x over all 2m-th roots x that are not in {zeta_k: k in S}, and U_S(k) = sum_{l in S, l != k} G(k-l). Since w_S prod_{l in S}(z-zeta_l) = z^{2m}-1 =: W, we have |w_S(zeta_k)| = 2m e^{U_S(k)} for k in S.

**Lemma A.** max_T |w_S| <= 2 max_{k in S} |w_S(zeta_k)|.
*Proof.* If S has one point, |w_S(zeta_k)| = 2m = max_T|w_S|. Otherwise let x in T be no zero of W, P and Q the neighbours of x in {zeta_k : k in S} on the two sides, x at the angle theta = alpha p + beta p', where p < p' are the angles of P, Q and alpha+beta = 1. For zeta in S other than P, Q the function log|e^{it}-zeta| is concave on [p,p'], so alpha log|P-zeta| + beta log|Q-zeta| <= log|x-zeta|. With |W'(P)| = |W'(Q)| = 2m this gives
    alpha log|w_S(P)| + beta log|w_S(Q)| >= log 2m - log|P-Q| - sum_{zeta != P,Q} log|x-zeta| = log 2m - log|P-Q| + log|w_S(x)| - log|W(x)| + log|x-P| + log|x-Q| .
So |w_S(x)|/max_S|w_S| <= (|W(x)|/2m) |P-Q|/(|x-P||x-Q|) <= (|W(x)|/2m)(1/|x-P|+1/|x-Q|) <= 2, because |W(x)| = |x^{2m}-P^{2m}| <= 2m|x-P|, and the same for Q. QED

*Consequence.* Remove the points of Z_m one after the other, S_1 = Z_m, S_{i+1} = S_i \ {k_i}, such that U_{S_i}(k_i) >= max_{S_i} U_{S_i} - C for all i. Then x_{m+i-1} := zeta_{k_i}, 1 <= i <= m, satisfies |w_n(x_n)| >= (1/2)e^{-C} max_T|w_n| for m <= n < 2m, and x_0,...,x_{2m-1} are the 2m-th roots of 1. (C = 0: "greedy order".)

**7.2 The pattern.** Let q >= 1, B_* an interval of at most m/(4q) positions in Z_m, lambda = 1/(16q^2). Choose s_1 < s_2 < ... < s_{2q} in B_* with odd differences s_{i+1}-s_i >= lambda m, and s_{2q+1} := s_1+m. Let D be the union of the sets {s_i+2, s_i+4, ..., s_{i+1}-1}, 1 <= i <= 2q, and F = Z_m \ D.
So D has the cyclic distances 2, except for the 2q distances 3 between s_i-1 and s_i+2; s_i and s_i+1 are two neighbouring points of F ("slip"). In B_* the set D has q points less than an unperturbed set with distances 2. Below C_1, C_2, ... are absolute constants, and "m large" means m >= m_0(q).

**Lemma B.** Put G^(k) = G(k) for k != 0, G^(0) = G(1), and psi(k) = (1/2) sum_{i=1}^{2q} G^(k-s_i). For m large and all k in Z_m
    P_D(k) := sum_{l in D, l != k} G(k-l) = -psi(k) - (log m) 1_D(k) + theta,   |theta| <= C_1 .
*Proof.* Let eps = 1 on D, -1 on F. By (G2) P_D(k) = -(1/2) log m + (1/2)E(k), E(k) = sum_{l != k} eps(l)G(k-l). The circle is the union of the intervals I_i = [s_i+1, s_{i+1}]; on each of them the signs alternate and are -1 at both ends. We use, for real g_0,...,g_r,
    sum_{j=0}^r (-1)^j g_j = (1/2)g_0 + (1/2)(-1)^r g_r + (1/2) sum_{j=0}^{r-1} (-1)^j (g_j-g_{j+1}) ,
where the last sum is at most 2(|g_0-g_1|+|g_{r-1}-g_r|) in absolute value if g_j-g_{j+1} is monotone, in particular if g is convex. By (G1) consecutive values of G^ at the distance t >= 1 from 0 differ by at most 1/t.
If k is not in I = [a,b], then sum_{l in I} eps(l)G(k-l) = -(1/2)G(k-a) - (1/2)G(k-b) + theta, |theta| <= 1/|k-a|+1/|k-b|. If k is in I, apply the formula to [a,k-1] and [k+1,b]: the sum over I \ {k} is -(1/2)G^(k-a) - (1/2)G^(k-b) - eps(k)G(1) + theta, |theta| <= 4 (also if k = a or k = b, by the definition of G^(0)).
At most two ends of intervals not containing k have a distance < lambda m/2 from k. Summation, G(1) = log m + O(1) and |G^(k-s_i-1)-G^(k-s_i)| <= 1/max(1,|k-s_i|-1) give E(k) = -eps(k) log m - sum_i G^(k-s_i) + O(1) for m large. QED

Hence for S = F u D', D' in D, and k in S (U_S(k) = -log m - P_{D\D'}(k) = -log m - P_D(k) + P_{D'}(k), P_{D'}(k) = sum_{l in D', l != k} G(k-l)):
    U_S(k) = psi(k) + P_{D'}(k) - (log m) 1_F(k) + theta,   |theta| <= C_1 .                                              (7.1)

**7.3 Step 1: remove D, in greedy order inside D.** *Claim:* there is an absolute C_2 such that for m large, every non-empty D' in D and S = F u D':   max_F U_S <= max_{D'} U_S + C_2.
*Proof.* Let x in F, let P, P' be the nearest points of D' on the two sides of x, at the distances j <= j' (number of steps along the circle), n = j+j' <= m, alpha = j'/n, beta = j/n <= 1/2 (P = P', n = m if D' has one point).
(a) For l in D' \ {P,P'} the function G(.-l) is convex on the arc from P through x to P', and G(j)+G(j')-G(n) = log( |zeta_P-zeta_{P'}|/(|zeta_x-zeta_P||zeta_x-zeta_{P'}|) ) <= log(1/|zeta_x-zeta_P|+1/|zeta_x-zeta_{P'}|) <= log(m/(2j)) (both cyclic distances from x are >= j). Hence P_{D'}(x) <= alpha P_{D'}(P) + beta P_{D'}(P') + log(m/(2j)); this is also true if D' has one point.
(b) Let Delta_s = G^(x-s)-alpha G^(P-s)-beta G^(P'-s) for a slip s = s_i. If s is not between P and P' on the arc through x, then Delta_s <= 0 by convexity (s is in F, so s != P, P'). If it is, let y = |x-s|; then |P-s| <= j+y, |P'-s| <= n, and by (G1)
    Delta_s <= log(pi/2) + alpha log( (j+y)/max(1,y) ) + beta log( n/max(1,y) ) .
Since beta log n = (j/n)log(n/j)+(j/n)log j <= 1/e+(1/2)log j, this is at most 1.6+(3/2)log j. If y >= lambda m/2, it is at most C(q) := log(pi/2)+2 log(1+2/lambda). At most one slip has y < lambda m/2.
(c) By (7.1), (a), (b): U_S(x) - alpha U_S(P) - beta U_S(P') <= -log m + log(m/(2j)) + (1/2) sum_s max(Delta_s,0) + 2C_1.
If j >= J(q), this is <= -log(2j) + 0.8 + (3/4)log j + q C(q) + 2C_1 <= 2C_1, when J(q) is chosen with (1/4) log J(q) >= q C(q)+1.
If j < J(q), the slips with y >= lambda m/2 between P and P' contribute at most 1 for m large: if there is one, then n >= lambda m/2, so beta <= 2J/(lambda m), and |G^(x-s)-G^(P-s)| <= 4J/(lambda m), |G^(x-s)-G^(P'-s)| <= log(1/lambda)+2; so Delta_s = alpha(G^(x-s)-G^(P-s)) + beta(G^(x-s)-G^(P'-s)) -> 0 as m -> infinity. So the left side is at most -log(2j)+0.8+(3/4)log j+1+2C_1 <= 2C_1+2. QED
So during Step 1 we remove at each time the point of D' with the largest U_S; by the claim this is within C_2 of max_S U_S.

**7.4 Step 2: the crowd.** Now S = F. We remove the 2q points s_1,...,s_{2q}, each time the one with the largest U_S. *Claim:* for R in Sigma = {s_1,...,s_{2q}}, R != Sigma, S = F \ R and m large:   max_S U_S <= max_{Sigma\R} U_S + 2C_1+1.
*Proof.* By (7.1) with D' empty, for k in S:  U_S(k) = -log m + (1/2) sum_{s in Sigma\R} G^(k-s) - (1/2) sum_{s in R} G^(k-s) + theta, |theta| <= C_1.
At s in Sigma\R the term G^(0) = G(1) gives U_S(s) >= -(1/2) log m - C'(q), because all other terms are bounded by a constant C(q). Let x in S and delta = lambda/(8q). If all s in Sigma\R have distance >= delta m from x, then U_S(x) <= -log m + q log(1/(4 delta)) + q log 2 + C_1, which is smaller for m large.
If |x-s| = y < delta m for one s in Sigma\R, then all other slips s' have |s-s'| >= lambda m, and U_S(x)-U_S(s) <= (1/2)(G^(y)-G^(0)) + (1/2) sum_{s' != s} |G^(x-s')-G^(s-s')| + 2C_1 <= q delta/(lambda-delta) + 2C_1 <= 1+2C_1. QED
These are 2q consecutive nodes in the arc that belongs to B_*, and its mu-measure is at most 1/(4q)+1/m <= 1/(2q).

**7.5 Step 3 and the whole sequence.** Remove the other points of F in greedy order (C = 0). By 7.1 the nodes x_m,...,x_{2m-1} satisfy |w_n(x_n)| >= tau_0 max_T|w_n| with tau_0 = (1/2)exp(-max(C_2, 2C_1+1)), and the first 2m nodes are the 2m-th roots of 1. So the construction can be repeated. Start with x_0 = 1, x_1 = -1, choose p_1 < p_2 < ... with 2^{p_q} >= m_0(q), use the steps 1-3 with the parameter q for m = 2^{p_q}, and the greedy order for all other p. QED

*What happens.* When D is used up, the rest of the circle is a complete lattice (distance 2) and its level max|w_n| has dropped by about log m, while the 2q slips in B carry half a missing charge each: their level is higher by (1/2)log m. They could wait so long because (q log(1/mu(B)) + (1/2) log m) < log m. So a crowd of 2q nodes costs log m > 2q log(1/mu(B)), i.e. log n >> crowd size.

**7.6 Numerical check** (exact potentials; true tau = min |w_n(x_n)|/max_T|w_n| over one generation, maximum on a grid with 4 points per 1/(2m) turn):

| m | q | mu(B) | nodes in B in a row | largest deficit on S, steps 1 / 2 | true tau |
|---|---|---|---|---|---|
| 2^12 | 1 | 1/16 | 2 | 0.121 / 0.000 | 0.886 |
| 2^14 | 2 | 1/16 | 4 | 0.140 / 0.010 | 0.870 |
| 2^16 | 3 | 1/8 | 6 | 0.730 / 0.753 | 0.471 |
| 2^12 | 3 | 1/16 | 6 | 3.82 / 3.92 (m too small) | |
| 2^14 | 3 | 1/16 | 6 | 3.18 / 3.19 (m too small) | |

For q = 3 the deficit falls by 0.64 when m is multiplied by 4, as predicted ((1/2) log 4 = 0.69); so for large m the values of the first two lines are to be expected, i.e. tau_0 is in fact about 0.87, not tiny. The error theta of Lemma B was computed for m up to 2^20 and q up to 5: |theta| <= 0.93 in all cases. The claims of 7.3 and 7.4 were also tested for about 1000 random subsets D' (single points, clusters at a slip, far clusters) and random R, m up to 2^20, q <= 3: max_F U_S - max_{D'} U_S <= 0.405 and max_S U_S - max_{Sigma\R} U_S <= 0.003.

**7.7 Exact Leja sequences (tau = 1): the constant in (NC) cannot be controlled by the constants of K.**

> **Proposition Y.** There are absolute constants u, C_d, C such that for every q >= 1 there is a compact set K_q in the closed unit disc, uniformly perfect with the constant u and with (D) with the constant C_d, equal to its outer boundary, and an *exact* Leja sequence (tau = 1) of K_q for which 2q consecutive nodes lie in a disc B(y,r), y in K_q, with mu(B(y,r)) <= C/q.
> So for tau = 1, too, (NC) is false with an A_0 that depends only on C_d and the uniform perfectness constant.

*Construction.* Let m, D, F, Sigma be as in 7.2, m large. For s in Sigma let xi_s be the m-th root of 1 between zeta_s and zeta_{s+1}, and eta_s = xi_s e^{-i eps_1/m} (a point of T close to xi_s, on the side of zeta_s). K_q is the union of the short radial segments J_x = {rx : 1-c_0/m <= r <= 1} over all *tips* x in V := X_0 u {zeta_k : k in D} u {eta_s : s in Sigma}, X_0 = the m-th roots of 1. The small absolute constants are chosen in the order eps_1, c_0. The points zeta_k, k in F, are not in K_q. x_0 = 1.
*Claim:* the nodes are first the m points of X_0, then the points zeta_k, k in D, then the 2q points eta_s.
(o) *Tips.* Let w be a product over n >= m nodes, all in V, and x in V not a node. For a node x_i = x e^{i phi} and d_i = |r-e^{i phi}|^2 >= |x-x_i|^2/2: (r-cos phi)/d_i >= 1/2 - (3/2)(1-r)/d_i, hence (d/dr) log|w(rx)| >= n/2 - 3(1-r) sum_i |x-x_i|^{-2} >= m/2 - 3(c_0/m)(2m^2/eps_1^2 + C m^2) > 0 if c_0 <= c eps_1^2. So on J_x the maximum of |w| is attained at the tip x only. If x is a node, then |w| <= (c_0/m)(2m) max_T|w| on J_x (Bernstein).
(i) *n < m.* All maximum points of |w_n| on T are m-th roots of 1, because each of them can be taken as x_n and Theorem 5 of Bialas-Ciez and Calvi applies. They are in K_q, and K_q lies in the closed disc. So the first m steps are steps of a Leja sequence of T, and they give X_0.
(ii) *The nodes are X_0 and zeta_k, k in D \ D', D' not empty.* Then w_n = w_S, S = F u D'. By Lemma A and 7.3 max_T|w_S| <= 2e^{C_2} mu_1, mu_1 = max_{k in D'}|w_S(zeta_k)|. On J_x, x a node, |w_S| <= 4c_0 e^{C_2} mu_1 < mu_1; on J_{eta_s} |w_S| <= ((c_0+eps_1)/m)(2m)max_T|w_S| <= 4(c_0+eps_1)e^{C_2} mu_1 < mu_1 (w_S(xi_s) = 0). So by (o) the next node is a zeta_k, k in D'.
(iii) *The nodes are X_0, zeta_k (k in D), eta_s (s in R), R in Sigma, R != Sigma.* Then w_n = w := w_F prod_{s in R}(z-eta_s); compare with w_{F\R} = w_F prod_{s in R}(z-zeta_s). Let mu_2 = max_{s in Sigma\R} |w_{F\R}(zeta_s)|; by 7.4 mu_2 = 2m exp(max U) >= 2 m^{1/2} e^{-C'(q)} and max_T|w_{F\R}| <= 2e^{2C_1+1} mu_2.
On T, at distance >= pi/m from all zeta_s, s in R, we have prod|z-eta_s|/|z-zeta_s| <= 3 for m large; at distance < pi/m from one of them |w| <= max_T|w_F| (2 pi/m) 2^{2q} <= C(q) m^{-1/2} by (7.1) and Lemma A. So max_T|w| <= C_5 mu_2, C_5 absolute.
Let s in Sigma\R be the index with |w_{F\R}(zeta_s)| = mu_2. All eta_{s'} are the points zeta_{s'} rotated by the same angle (pi-eps_1)/m, so |eta_s-eta_{s'}| = |zeta_s-zeta_{s'}| and |w(eta_s)|/mu_2 = |w_F(eta_s)|/|w_F(zeta_s)| = (|eta_s^m-1|/2) prod_{k in D} |eta_s-zeta_k|/|zeta_s-zeta_k| . The first factor is >= 0.4 eps_1. The second is >= c > 0: d/dtheta log|prod_{k in D}(e^{i theta}-zeta_k)| = (1/2) sum_k cot((theta-theta_k)/2) is at most C m in absolute value on the arc from zeta_s to eta_s (pair the j-th point of D on the left with the j-th on the right; the difference of the two terms is at most C m/j^2 before the next slip, and the rest is at most C(q) <= m), and the arc has the length < pi/m.
So |w(eta_s)| >= c_3 eps_1 mu_2, while |w| <= 2c_0 C_5 mu_2 on the segments J_x of nodes. With 2c_0C_5 < c_3 eps_1 and (o) the next node is one of the eta_{s'}, s' in Sigma\R. This proves the claim.
*The constants of K_q.* Every arc of T of length 4 pi/m contains a tip, two tips have a distance >= eps_1/(2m), the segments have the length c_0/m: K_q is uniformly perfect with an absolute constant. Its complement is connected. Its Green function satisfies c/m <= g <= C/m at the points z with ||z|-1| <= 2/m, dist(z,K_q) >= c_0/m (upper bound: M <= (1-c)(M+C/m) for M = max_{|z| <= 1+1/m} g, because a Brownian motion hits K_q before it leaves B(z,C/m) with probability >= c; lower bound: g >= log|z| outside the disc, and Harnack's inequality along chains of boundedly many discs through the gaps).
So mu restricted to J_x is comparable to 1/m times the equilibrium measure of the segment J_x, with absolute constants. This gives (D), and mu(B(y,r)) <= C r for r >= 1/m. The 2q nodes eta_s lie in an arc of length <= 2 pi/(4q)+2 pi/m. QED

*Numerical check (exact Leja sequences, tau = 1, computed on the tips and 5 further points of each segment):* (m,q) = (2^12,1), (2^14,2) with eps_1 = 0.2, c_0 = 0.02, mu(B) = 1/16, and (2^14,3) with eps_1 = 0.02, c_0 = 0.0002, mu(B) = 1/8: the order is X_0, D, {eta_s} in all three cases, 2, 4, 6 consecutive nodes in B.
*The same on a Jordan curve (only numerical):* r(t) = 1+a(t)/m with a = 0 at X_0 and zeta_k (k in D), a = -1/2 at zeta_s (s in Sigma), a = -1 at the other zeta_k, and dips of depth 0.3 in between; |dr/dt| <= 0.69. For (m,q) = (2^12,1), (2^14,2) and mu(B) = 1/16 the exact Leja sequence takes X_0, then D, then the 2q points zeta_s: 4 consecutive nodes in B for q = 2. So quasicircles with a fixed constant behave in the same way.

*Consequence.* For the sets of Theorem 1 there is no bound for the best A_0 in terms of C_d and the uniform perfectness constant, not even for tau = 1; by the last computation the same is most likely true for quasicircles with a fixed quasicircle constant. For one fixed K and tau = 1 (NC) with a constant A_0(K) remains open; I expect that it fails for sets with such details at infinitely many scales (not proved).

**7.8 How large are the crowds? (quantitative form, and what it means for R1)**
(a) *Lower bound.* In 7.3 and 7.4 it is enough to have m >= m_0(q) = exp(C q log(2q)): there C(q) <= C log(2q), C'(q) <= C q log(2q), J(q) = exp(4qC(q)+4), and the conditions on m are m >= J(q)^2 q^C and log m >= C q log(2q); C_1, C_2, tau_0 do not change. So one can use the pattern in *every* generation m = 2^p, p >= p_0, with q = floor(c p/log p). The resulting tau_0-Leja sequence of the circle has, for all large p, a crowd of 2q >= c log N/loglog N consecutive nodes in an arc of measure <= 1/(2q) at some N in (2^p, 2^{p+1}).
(b) *Upper bound.* Let K be as in Theorem 1 and suppose log(||w_n||/|w_n(z)|) <= H + C log(1/dist(z,{x_i: i<n})) for all n <= N, z in K (on the circle this is known for every tau with H = C log N; proof of (e), step (3) in the sheet). Then (NC) holds up to N with A_0 = C(H+log N+ell).
*Proof.* Let Q of the last T nodes lie in B(y,rho), x_{N'} the last one of them, nu the hitting law on K' = K \ B(y,10 rho) of a Brownian motion from x_{N'}, G and gamma = g_{K'}(x_{N'}) the Green functions of the complement of K' with poles x_{N'} and infinity, h_n = M_n-log|w_n| >= 0 on K. From h_{n+1}(z)-h_{N'}(z) = -(M_{N'}-M_{n+1}) - sum_{n<i<N'} log(1/|z-x_i|), h_{N'} >= 0, h_{N'}(x_{N'}) <= ell and h_{n+1}(x_{N'}) >= 0 we get
int h_{n+1} dnu >= -ell + sum_{n<i<N'} (log(1/|x_{N'}-x_i|) - int log(1/|z-x_i|) dnu(z)) = -ell + sum_{n<i<N'} (G(x_i,x_{N'}) - gamma) >= -ell + c(Q-1) - T gamma, since G >= c on B(y,rho). By (H), (D) and uniform perfectness gamma <= C mu(B(y,rho)) (the mean of g over |z-y| = t is int_0^t mu(B(y,s))ds/s <= C mu(B(y,t)), so max g on B(y,20 rho) is at most C mu(B(y,rho)), and max g_{K'} on B(y,10 rho) is at most C times this, since a Brownian motion from |z-y| = 20 rho hits K' before B(y,10 rho) with probability >= c). The nodes have mutual distances >= N^{-C}, so we may assume rho >= N^{-C}; then int h_{n+1} dnu <= H + C log N, because nu(B(z,s)) <= C(s/rho)^b with some b > 0. (If K' is empty, rho >= diam K/10 and the claim is trivial.) QED
So on the circle the best constant in (NC) up to N is between c log N/loglog N (for some tau_0-Leja sequences) and C_tau log N (for all of them).
(c) *Consequence for R1.* For the sequence in (a) the sum in R1 is at least F(c log N/loglog N). So the blockwise criterion covers all tau-Leja sequences of the circle only if F(A) <= C A log A. The F of the text (doubly exponential) and the F of R2 (a power with a large exponent) are too big. If one wants to use this route for all tau, the dependence on A_0 has to be made almost linear, or the crowds have to be paid by the height that they need (a crowd of Q nodes in B(y,rho) at the tail length T needs a wall of height about Q log(1/(T mu(B))) around it before it comes).

## 8. Novelty and credit (short search)

- *Known:* structure of Leja sequences of the circle (Bialas-Ciez-Calvi; Pausinger, doi 10.1007/s10231-020-00990-7, for general convex kernels); Lambda_n for the disc (Calvi-Phung, Chkifa, Ounaies); the line (Andrievskii-Nazarov; Pouchol, arXiv:2607.01836); subexponential growth (Taylor-Totik, Totik 2023, Andrievskii 2017).
- *Method:* changes of the reference point are due to Andrievskii and Nazarov; the probabilistic form with expected costs is in Pouchol, Section 3.1 ("A probabilistic view on the proof of [AN]", text checked), on the line. Harmonic measure of discs about the later nodes as law of the reference point occurs in this project before (leja-doubling, result (c)), with tiny discs and a loss log(1/radius).
  New as far as I can see: the exactly neutral stopping rule with discs of the natural size around isolated clusters, the drift gain gamma_b and (4.1), the energy bound for the number of visits, and criteria that use only the last T nodes.
- *Distribution of Leja points:* Andrievskii-Blatt, Goetz (discrepancy on quasiconformal curves), Pritsker, Steinerberger (Mathematika 67 (2021)), and for another kernel Denktas, arXiv:2612.03754 (2026) (arcs: error O(log n)). All these concern the first n points. I found nothing on the last T points, on (NC), or on examples like Proposition X.

*Quoted facts (sources looked up).*

- Bialas-Ciez and Calvi, *Pseudo Leja sequences*, Ann. Mat. Pura Appl. 191 (2012), 53-75, Theorem 5 (text checked): for Leja sequences of the disc with a_0 = 1 the first 2^n points are the 2^n-th roots of unity, and the 2^{n+1}-section is (a_{2^n}, rho b_{2^n}) with rho^{2^n} = -1 and b_{2^n} a section of a Leja sequence with b_0 = 1. By the maximum principle the same holds for the circle. Correctly used.
- Doubling: Jerison and Kenig, Adv. Math. 46 (1982), 80-147 (NTA domains; Theorem 2.7: bounded simply connected planar domains are NTA iff the harmonic measures of both sides are doubling). Aikawa and Hirata, *Doubling conditions for harmonic measure in John domains*, Ann. Inst. Fourier 58 (2008), 429-445 (text checked), Theorem 1.2: for a John domain with the capacity density condition the strong doubling condition holds iff the domain is semi-uniform; NTA, uniform, semi-uniform, John are strictly increasing classes. This is the exact reference for "Aikawa (uniform domains)". A complement of a segment is semi-uniform, not uniform (issue 5).
- In the plane the capacity density condition is uniform perfectness: Pommerenke, *Uniformly perfect sets and the Poincare metric*, Arch. Math. 32 (1979), 192-199. Hoelder continuity of g for uniformly perfect sets: Carleson-Totik (reference [CT] of the sheet). Correctly used.
