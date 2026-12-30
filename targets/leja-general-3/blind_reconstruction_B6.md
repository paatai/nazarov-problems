Curated by Paata Ivanisvili

# Blind reconstruction, N162 constructor_B6 (Statements 1-4, stronger version B6b)

Only sources: `blind_inputs/n162_B6b_blind_statements.md` (md5 65cc4fffb18d84269b68cf589a2715d0), which replaced `blind_inputs/n162_B6_blind_statements.md` (md5 6b4c210757258c55e840344098414f2d) during the work. Nothing else on this subject was opened. Started 30 December 2026, 08:25 PT; this version 30 December 2026, 09:19 PT.

## Verdict table

| Statement | Verdict | Level | Where |
|---|---|---|---|
| 1 (only the upper count bound; C may depend on tau) | PROVED | 1 | Sections 1, 3, 5-9 |
| 2 (with the gain (N-b-1) gamma_b, Lam >= 400) | PROVED | 1 | Sections 1-3 |
| 3 (with gamma and (c), Lam >= 400) | PROVED, in a stronger form (Theorem 3+) | 1 | Sections 1-2 |
| 4 (A_0 = 4) | PROVED | 1 | Section 4 |
| first version of Statement 1 (with the lower bound (b); factor C(1+ell), C independent of tau) | PROVED | 1 | Appendix |

**Main idea for Statement 1.** From x_b run a planar Brownian motion that is stopped (after a random number of returns) at small discs around the later nodes; the discs have radius about rho_T, where mu(B(.,rho_T)) = 1/T, T = N-b. This gives a law P_b with exact identities for the logarithms (Lemma A). One step costs at most H = ell + C minus half of the gain T gamma_b (Lemma D). Follow the chain until it leaves B(x_b, lambda rho_T) or T is halved. If halving has probability > eta, the term log T pays. Otherwise the gain is at least cL, L = T mu(B(x_b,lambda rho_T)), because mu has constant potential on Gamma, while the expected number of steps is only O(L/log lambda), because in the plane a small disc is hit with probability O(1/log lambda) before the exit. For lambda large (depending on tau) the excursion costs nothing.

## 1. Lemma A (exact discrete balayage)

Notation: B(y,r) open disc; k0 := (2/3) log 4 = 0.9242...; E[Z; A] = E[Z 1_A].

**Lemma A.** Let Q be a finite non-empty set in the plane, X not in Q, and d(y) > 0 (y in Q) with |y-X| >= 20 d(y) and |y-y'| >= 20 d(y) for y' in Q, y' != y. There are P(y) > 0 (y in Q), sum P(y) = 1, and gamma > 0 such that for a random point Y in Q with the law P:

(A1) for y in Q: sum_{y' in Q, y' != y} P(y') log|y'-y| = log|X-y| - gamma + P(y)( k0 - log d(y) );
(A2) if 0 < |x-y| <= d(y)/5 for some y in Q, then sum_{y' in Q} P(y') log|y'-x| <= log|X-x| - gamma;
(A3) for EVERY x != X in the plane: E max( log|Y-x|, log 4d(Y) ) >= log|X-x| - gamma.

*Proof.* Let B_y be the closed disc (y,d(y)), W the union of the B_y, D = C \ W, V_y the circle |v-y| = 4d(y), m_y its normalized arc length. Since |y-y'| >= 20max(d(y),d(y')), the discs B(y,10d(y)) are disjoint. So D is an unbounded domain bounded by disjoint circles, and {X} and all V_y lie in D. Let omega(z,.) be the harmonic measure of D at z in D, and g > 0 the Green function of D with pole at infinity. Fix x != X and put h(z) = log|z-x|, A_y := int h dm_y = max( log|x-y|, log 4d(y) ).

(1) For x not in dW and z in D: int h(u) omega(z,du) >= h(z) - g(z), with equality if x is in the interior of W. Indeed v(z) := int h domega(z,.) - h(z) + g(z) has the boundary values 0 on dD, is bounded near infinity (removable singularity), and is harmonic in D if x is in W, superharmonic in D (value +infinity at x) if x is in D. Use the minimum principle.

(2) Let u be on dB_y, d = d(y), and pi_u the harmonic measure of B(y,4d) at u. Then int h dpi_u >= h(u) (h is subharmonic), with equality if |x-y| > 4d. The density of pi_u with respect to m_y is (16d^2-d^2)/|v-u|^2 >= 15d^2/(5d)^2 = 3/5 =: p, and it is <= 5/3. So s_u := (pi_u - p m_y)/(1-p) is a probability law on V_y with bounded density, and
int h dpi_u = p A_y + (1-p) int h ds_u.

*The chain.* Z_0 = X. Given Z_k in D choose U_k by omega(Z_k,.). If U_k is on dB_y, then with probability p (independent of everything) stop and put Y = y; with probability 1-p choose Z_{k+1} on V_y by s_{U_k}. Let K be the last round, P(K >= k) = (1-p)^k. Put P(y) := P(Y=y), gamma := E sum_{k<=K} g(Z_k), N_y := expected number of k <= K with U_k on dB_y. The set {X} u (union of the V_y) is compact in D, so g is bounded on it and 0 < gamma < infinity. Every visit is stopped with probability p independently, so P(y) = p N_y; and N_y > 0, because omega(X,dB_y) > 0.

*Bookkeeping.* Let x not be in dW. a_k := E[h(Z_k); K>=k] is finite and tends to 0 geometrically (h is integrable with bounded densities on the V_y; X != x), a_0 = log|X-x|. By the choice of Z_{k+1} and Y,
E[ int h dpi_{U_k}; K>=k ] = E[A_Y; K=k] + a_{k+1}.
Subtract (1), i.e. E[h(U_k); K>=k] = a_k - E[g(Z_k); K>=k] + (something >= 0, and = 0 for x in the interior of W), and sum over k >= 0:
(3) E A_Y = log|X-x| - gamma + S_1 + S_2, S_1 >= 0, S_1 = 0 for x in int W, S_2 := E sum_{k<=K} ( int h dpi_{U_k} - h(U_k) ) >= 0,
where only the visits to discs B_y with |x-y| <= 4d(y) contribute to S_2.

*(A3).* For x not in dW it is (3). Both sides of (A3) are continuous in x != X, so it holds for x in dW as well.

*(A1).* Let x = y0 in Q, d = d(y0). For y != y0 we have |x-y| >= 20d(y), so only visits to B_{y0} contribute to S_2, each with log 4d - log d = log 4. So S_2 = N_{y0} log 4 = (5/3) P(y0) log 4. Moreover A_y = log|y-y0| for y != y0 and A_{y0} = log 4d. With S_1 = 0, (3) reads
sum_{y != y0} P(y) log|y-y0| + P(y0) log 4d = log|X-y0| - gamma + (5/3) P(y0) log 4, which is (A1).

*(A2).* Let 0 < |x-y0| = s d, d = d(y0), s <= 1/5. Then S_1 = 0, and |x-y| >= 20max(d(y),d) - d/5 > 4d(y) for y != y0, so again only visits to B_{y0} contribute. Let R = 4d. For |v-y0| = R we have |v-x| = |R^2-(v-y0)conj(x-y0)|/R, whose logarithm is harmonic in v in the disc |v-y0| <= R; so for |u-y0| = d
int h dpi_u = log( |R^2-(u-y0)conj(x-y0)|/R ) <= log( 4d(1+s/16) ), h(u) >= log((1-s)d),
int h dpi_u - h(u) <= log 4 + e(s), e(s) := log(1+s/16) - log(1-s).
So S_2 <= (5/3)P(y0)(log 4 + e(s)). As A_y = log|y-x| for y != y0 and A_{y0} = log 4d, (3) gives
sum_y P(y) log|y-x| <= log|X-x| - gamma + P(y0)( log(sd) - log(4d) + (5/3)(log 4 + e(s)) ).
The last bracket is log s + (2/3) log 4 + (5/3) e(s), increasing in s, and at s = 1/5 it is -1.6094+0.9242+0.3926 = -0.2926 < 0. This proves (A2). QED

(Numerical check, only as a safeguard: for 400 random configurations with up to 39 points, among them points on a line, on a circle and tight clusters, I solved (A1) as a linear system for (P,gamma); P > 0, gamma > 0, (A2), and (A3) at about 250 test points per configuration were all confirmed.)

## 2. Statement 3: PROVED (level 1)

**2.0 Remark (the literal statement is weak).** Since gamma = 0 and arbitrarily small d(y) are allowed, there is a trivial solution: let x* be a point of E nearest to X, P(Y=x) = eps for x != x*, P(Y=x*) = 1-(|E|-1)eps, gamma = 0, with eps so small that sum_x eps log(|X-x|/R) <= 1, and then d(x) > 0 so small that (a) holds and P(Y=x)(5/2 - log 4d(x)) exceeds the finite number E[log|Y-x|; Y != x] - log|X-x| for every x in E. Then (a), (b), (c) hold with C(Lam) = 1. So Statement 3 (and Statement 2 deduced from it) carries no information about gamma or about lower bounds for d; a proof of Statement 1 must use further properties of the construction. I therefore prove the following strong form.

**2.1 Clusters.** Let Lam >= 400, F := E u {X}. For a non-empty C in E let R_C := dist(C, F\C) > 0 and y_C := the point of C with the largest index. C is *isolated* if diam C <= R_C/(5Lam). One-point sets are isolated.
(I1) Two isolated sets are disjoint or nested. Otherwise take u in the intersection, v in C\C', v' in C'\C: R_{C'} <= |u-v| <= diam C <= R_C/(5Lam) and R_C <= |u-v'| <= diam C' <= R_{C'}/(5Lam), a contradiction.
(I2) If C is a proper subset of C', both isolated, then R_{C'} >= 5Lam diam C' >= 5Lam R_C, because C' contains a point of F\C.
By (I1) the maximal isolated sets form a partition P* of E; for x in E let C(x) be the member that contains x.

**Theorem 3+.** Let E' := {y_C : C in P*} and d(y_C) := R_C/Lam. Let Y, P, gamma > 0 be given by Lemma A for Q = E', X, d(.). Then (a), (b), (c) of Statement 3 hold; moreover (A1), (A3) hold, and (A2) holds for all x in E\E'.

*Proof of (a), (b).* For C != C' in P*: |y_C-y_{C'}| >= max(R_C,R_{C'}) = Lam max(d(y_C),d(y_{C'})), and |y_C-X| >= R_C = Lam d(y_C); as Lam >= 20, Lemma A applies. A point of E with a larger index than y_C is not in C, so its distance to y_C is at least R_C = Lam d(y_C): this is (a). Let x in E. If x = y_C, then (A1) and k0 = 0.9242... < 5/2 - log 4 = 1.1137... give (b). If x is in C but x != y_C, then P(Y=x) = 0 and 0 < |x-y_C| <= diam C <= R_C/(5Lam) = d(y_C)/5, so (b) (without the last term) is (A2).

**2.2 Proof of (c).** Constants: theta := 1/(11Lam), v := 1/100, zeta := theta/8. Let x* in E with |X-x*| = R = dist(X,E), and s_k := zeta^k R/4.

*A finite binary tree.* The root (level 0) is x*. Let a node of level k carry the point x in E. If R_{C(x)} >= v s_k, the node is a leaf. Otherwise it has two children of level k+1, which carry x and a point x' in E with theta s_k < |x'-x| <= s_k.
- x' exists: every point carried by a node of level k has distance at most s_0+...+s_{k-1} <= 2s_0 = R/2 from x*, so |X-x| >= R/2 > s_k. If the annulus {theta s_k < |z-x| <= s_k} contained no point of E, then C_1 := F n {|z-x| <= theta s_k} would not contain X, and diam C_1 <= 2theta s_k, R_{C_1} >= (1-theta)s_k, 2theta/(1-theta) <= 1/(5Lam): C_1 would be isolated, contained in C(x), and R_{C(x)} >= (1-theta)s_k > v s_k by (I2), so the node would be a leaf.
- The tree is finite: if s_k is smaller than all distances in F, every node of level k is a leaf.

*Separation.* Let x be carried by a node of level k that is not a leaf, x' as above, and let x_1, x_2 be carried by leaves below the first and the second child. Put C_i := C(x_i), y_i := y_{C_i}. Then |y_1-y_2| >= theta s_k/4.
Proof. |x_1-x|, |x_2-x'| <= s_{k+1}+s_{k+2}+... <= (8/7) zeta s_k, hence |x_1-x_2| >= theta s_k - (16/7) zeta s_k >= theta s_k/2. If C_1 = C_2 =: C, then diam C >= theta s_k/2 = s_k/(22Lam). If x is in C, then diam C <= R_C/(5Lam) < v s_k/(5Lam), a contradiction. If x is not in C, then R_C <= |x-x_1| <= 2zeta s_k and diam C <= 2zeta s_k/(5Lam) < theta s_k/2, a contradiction. So C_1 != C_2 and |y_1-y_2| >= max(R_{C_1},R_{C_2}). If diam C_1 + diam C_2 <= theta s_k/4, then |y_1-y_2| >= |x_1-x_2| - theta s_k/4 >= theta s_k/4. Otherwise some diam C_i > theta s_k/8, so R_{C_i} >= 5Lam theta s_k/8 = (5/88)s_k > theta s_k/4.

*A measure with bounded potential.* For a leaf with point x let nu be the unit mass at y_{C(x)}; for a node that is not a leaf let nu be the mean of the measures of its two children. For a probability measure nu on E' and y' in E' let
w(nu,y') := sum_{y != y'} nu(y) log^+(R/|y-y'|) + nu(y') log^+(R/d(y')).
Claim: with A := max( log(100Lam), log(8/(theta zeta)) ), every node of level k has w(nu,y') <= log(R/s_k) + A for all y' in E'.
Leaf: |y_C-y'| >= R_C >= v s_k for y' != y_C, and d(y_C) = R_C/Lam >= v s_k/Lam; so w <= log(R/s_k) + log(100Lam).
Not a leaf (induction from the leaves upwards): by the separation, for at least one of the two children all points of the support of its measure have distance >= theta s_k/8 from y'; its part is at most log(8R/(theta s_k)). For the other one use the claim for level k+1:
w <= (1/2)( log(R/s_k) + log(8/theta) ) + (1/2)( log(R/s_k) + log(1/zeta) + A ) <= log(R/s_k) + A.

*End of the proof of (c).* Let nu be the measure of the root; w(nu,y') <= log 4 + A for all y' in E'. A point y = y_{C(x)} in the support of nu satisfies |x-x*| <= R/2 and |y-x| <= diam C(x) <= R_{C(x)}/(5Lam) <= |X-x|/2000 <= R/1000, so |X-y| <= 1.6R. Write (A1) for y in the support in the form
sum_{y' != y} P(y') log(|y'-y|/R) + gamma = log(|X-y|/R) + P(y)( k0 + log(R/d(y)) ),
multiply by nu(y) and add; then move the negative parts of the logarithms to the right:
sum_{y'} P(y') sum_{y != y'} nu(y) log^+(|y'-y|/R) + gamma <= log 1.6 + k0 + sum_{y'} P(y') w(nu,y') <= log 1.6 + k0 + log 4 + A.
For y' in E' and y in the support |y'-X| <= |y'-y| + 1.6R, so log^+(|y'-X|/R) <= log^+(|y'-y|/R) + log 2.6; if nu(y') > 0, then |y'-X| <= 1.6R. In both cases sum_{y != y'} nu(y) log^+(|y'-y|/R) >= log^+(|y'-X|/R) - log 2.6. Since |Y-X| >= R,
E log(|X-Y|/R) + gamma <= log 2.6 + log 1.6 + k0 + log 4 + A =: C(Lam), and A = O(log Lam). QED

## 3. Statement 2: PROVED (level 1)

**Lemma B.** Let b < N, X = x_b, E = {x_{b+1},...,x_N} with the index as order. Let Y = x_a with probability P(a), let d_a > 0 (for P(a) > 0) and gamma >= 0 be such that
(4) E[log|Y-x_i|; Y != x_i] <= log|x_b-x_i| - gamma + P(i)( 5/2 - log(4d_i) ), b < i < N (last term omitted if P(i) = 0).
Then Phi_b <= ell + 5/2 - (N-b-1) gamma + sum_a P(a) Phi_a + sum_{a<N} P(a) log^+( |x_a-x_b|/(4d_a) ).

*Proof.* Gamma lies in K, the points are distinct, w_0 = 1, M_0 = 0. Fix a in {b+1,...,N}. By the hypothesis on the sequence for k = a >= 1 and |w_b(x_a)| <= max_K|w_b|,
sum_{b<i<a} log|x_a-x_i| = log|w_a(x_a)| - log|w_b(x_a)| - log|x_a-x_b| >= M_a - ell - M_b - log|x_a-x_b|.
By the definition of Phi_a (also for a = N: empty sum, Phi_N = 0) sum_{a<i<N} log|x_a-x_i| = M_N - M_a - Phi_a. Adding,
(5) sum_{b<i<N, i != a} log|x_a-x_i| >= M_N - M_b - ell - log|x_a-x_b| - Phi_a.
Sum (4) over the N-b-1 indices b < i < N and exchange the sums on the left:
sum_{b<i<N} log|x_b-x_i| >= (N-b-1) gamma + sum_a P(a) sum_{b<i<N, i != a} log|x_a-x_i| - sum_{a<N} P(a)( 5/2 - log(4d_a) ).
Insert (5) into Phi_b = M_N - M_b - sum_{b<i<N} log|x_b-x_i|. The terms M_N - M_b cancel because sum P = 1:
Phi_b <= ell - (N-b-1) gamma + sum_a P(a) Phi_a + sum_a P(a) log|x_a-x_b| + sum_{a<N} P(a)( 5/2 - log(4d_a) ).
The term a = N of the last but one sum is P(N) log|x_N-x_b| <= 0, because diam K <= 1. For a < N combine log|x_a-x_b| - log(4d_a) <= log^+( |x_a-x_b|/(4d_a) ), and sum_{a<N} P(a)*5/2 <= 5/2. QED

*Statement 2* follows from Theorem 3+ (or from the literal Statement 3) with X = x_b, d_{b,a} := d(x_a), gamma_b := gamma. QED

## 4. Statement 4: PROVED (level 1)

Scale to the closed unit disc, |x_0| = 1; U_m = group of the m-th roots of unity. A finite sequence x_0,...,x_{L-1} on the circle with |w_k(x_k)| = max|w_k| for 1 <= k < L is called a section of length L (for tau = 1 the hypothesis is equality). By compactness every section can be prolonged to an infinite one; the maxima are taken on the circle.

**Lemma C.** (i) A section of length L <= 2^m consists of distinct points of x_0 U_{2^m}. (ii) For s >= 0, k >= 0 with (s+1)2^k <= L the block {x_i : s2^k <= i < (s+1)2^k} is a coset of U_{2^k}.
This is known (Bialas-Ciez and Calvi, Ann. Mat. Pura Appl. 191 (2012); Calvi and Phung, J. Approx. Theory 163 (2011)); a proof for completeness:

(i) Induction on m; m = 0 is trivial. Let it hold for m and let L <= 2^{m+1}; we may prolong to L = 2^{m+1}. The first 2^m points are all of x_0 U_{2^m}, so w_{2^m}(z) = z^{2^m} - x_0^{2^m}. Let y_i = x_{2^m+i}, v_j(z) = prod_{i<j}(z-y_i), so w_{2^m+j} = w_{2^m} v_j. Claim: y_0,...,y_j is a section for 0 <= j < 2^m, and y_0^{2^m} = -x_0^{2^m}. For j = 0: |w_{2^m}| has the maximum 2 exactly at the points with z^{2^m} = -x_0^{2^m}. Let j >= 1 and let y_0,...,y_{j-1} be a section, z* a maximum point of |v_j| on the circle. Then y_0,...,y_{j-1},z* is a section of length j+1 <= 2^m, so z* is in y_0 U_{2^m} by induction, hence |w_{2^m}(z*)| = 2. So max|w_{2^m} v_j| = 2 max|v_j|, and at the maximum point y_j both factors must be maximal: y_0,...,y_j is a section. For j = 2^m - 1: {y_i} = y_0 U_{2^m} = {z : z^{2^m} = -x_0^{2^m}}, and together with x_0 U_{2^m} this is x_0 U_{2^{m+1}}.
(ii) Induction on m for all sections of length L <= 2^{m+1} (prolonged to 2^{m+1}). If s = 0, the block is a section of length 2^k, hence all of x_0 U_{2^k} by (i). If s2^k >= 2^m (so k <= m), the block is the block [s2^k-2^m, (s+1)2^k-2^m) of the section y_0,...,y_{2^m-1} found in (i), and the induction hypothesis applies. If 0 < s2^k < 2^m, then (s+1)2^k <= 2^m, and the block lies in the section x_0,...,x_{2^m-1}. QED

*Proof of Statement 4.* mu is normalized arc length; B(y,r) (open or closed) meets the circle in an arc I or in the whole circle, |I| := mu(B(y,r)). The window (n,N] consists of T = N-n >= 1 consecutive integers. Prolong the sequence to an infinite one. Let k >= 0 with 2^{k-1} < T <= 2^k. The window meets at most two consecutive blocks [s2^k,(s+1)2^k), because their length is at least T. By Lemma C the points of one block are 2^k equally spaced points with gap 2^{-k} (in normalized arc length), so at most 1 + 2^k|I| of them lie in I. Together at most 2 + 2*2^k|I| <= 2 + 4T|I| <= 4(1+T|I|). QED

(Not needed any more, but true: if T|I| >= 4, then I contains x_i for some i in (n,N]. With 2^{k+1}-1 <= T < 2^{k+2}-1 the window contains a complete block, whose gap 2^{-k} < 4/(T+1) is smaller than |I|. So also the lower bound of the first version of Statement 1 holds with A_0 = 4.)

## 5. Statement 1, part I: facts about mu

Delta := diam K <= 1. "Constant" means: depends only on A_0, C_d, c. B(y,r) is the open disc. (If the hypotheses are meant for closed discs, they hold for open discs with C_d^2 instead of C_d and A_0 C_d instead of A_0, because the closed disc (y,r/2) lies in the open disc B(y,r).) Always y in Gamma.

**(M0)** For y in Gamma, 0 < r <= Delta the annulus S = {cr <= |w-y| <= r} meets Gamma. *Proof.* K meets S. If Gamma did not meet S, the connected set S would lie in Omega or be disjoint from Omega; the first is impossible (K meets S), so S and Omega are disjoint. But Omega has points close to y (y is in its boundary) and is unbounded; so |w-y| < cr and |w-y| > r would disconnect Omega. Contradiction.

**(M1)** mu(B(y,s r)) <= C_d s^D mu(B(y,r)) for y in Gamma, r > 0, s >= 1, D := log_2 C_d. (Doubling holds for every r > 0: for r > 1 the disc contains Gamma. Take k with 2^{k-1} < s <= 2^k.) In particular all discs with centre in Gamma have positive mass.

**(M2)** There are constants 0 < alpha <= 1/2 and c_1 = 1/2 with mu(B(y,R)) >= c_1 (R/r)^alpha mu(B(y,r)) for y in Gamma, 0 < r <= R <= Delta.
*Proof.* Let 0 < r' <= Delta and w in Gamma with cr' <= |w-y| <= r' (M0). The discs B(y,cr'/2), B(w,cr'/2) are disjoint and lie in B(y,2r'), and B(y,cr'/2) lies in B(w,2r'), so by (M1) mu(B(y,cr'/2)) <= C_d (4/c)^D mu(B(w,cr'/2)). With beta := C_d^{-1}(c/4)^D <= 1 and q := 4/c we get mu(B(y,qt)) >= (1+beta) mu(B(y,t)) for 0 < t <= c Delta/2 (t = cr'/2). Let k >= 0 be maximal with q^k r <= R. For j < k the number t = q^j r satisfies qt <= Delta, so the inequality applies k times: mu(B(y,R)) >= (1+beta)^k mu(B(y,r)). With alpha := log(1+beta)/log q <= 1/2 and q^{k+1} > R/r: (1+beta)^k >= (R/r)^alpha/(1+beta) >= (1/2)(R/r)^alpha. QED
Comparing (M1) and (M2) for r -> 0 (R = Delta) gives D >= alpha > 0.

**(M3)** For 0 < s <= Delta: int log^+(s/|x-y|) dmu(x) = int_0^s mu(B(y,t)) dt/t <= C_2 mu(B(y,s)), C_2 := 1/(c_1 alpha). (log^+(s/|x-y|) = int_0^s 1{|x-y| < t} dt/t, and mu(B(y,t)) <= c_1^{-1}(t/s)^alpha mu(B(y,s)) by (M2).)

**(M4)** U(z) := int log|z-x| dmu(x) is finite and constant on Gamma.
*Proof.* By (M3) mu has finite energy, so K is not polar, and mu, the harmonic measure of Omega at infinity, is the equilibrium measure of K (Ransford, Potential Theory in the Complex Plane, Theorem 4.3.14). By Frostman's theorem (ibid., Theorem 3.3.4) U = V := log cap K on K outside a polar set; a measure of finite energy does not charge polar sets, so U = V mu-almost everywhere. U is continuous on Gamma: the functions int max(log|z-x|, log s) dmu(x) are continuous and differ from U on Gamma by int log^+(s/|z-x|) dmu(x) <= C_2 c_1^{-1}(s/Delta)^alpha, which tends to 0 uniformly for s -> 0. Every disc with centre in Gamma has positive mass, so the points with U = V are dense in Gamma. Hence U = V on Gamma. QED

**The scale rho_T.** For real T >= 1 let rho_T(y) := inf{ r > 0 : mu(B(y,r)) >= 1/T }. By (M2) mu(B(y,r)) -> 0 for r -> 0, and mu(B(y,r)) = 1 for r > Delta. So 0 < rho_T(y) <= Delta, mu(B(y,r)) < 1/T for r < rho_T(y), mu(B(y,r)) >= 1/T for r > rho_T(y). Properties (X, y in Gamma):

(R1) |rho_T(y)-rho_T(X)| <= |y-X|.
(R2) mu(B(y,s rho_T(y))) <= C_d^2 s^D/T for s >= 1. [(M1) with radius rho_T(y)/2 and factor 2s.]
(R3) mu(B(y,s rho_T(y))) >= c_1(s/2)^alpha/T for s >= 2 with s rho_T(y) <= Delta. [(M2) with r = 2rho_T(y).]
(R4) With L := max(1,|y-X|/rho_T(X)): rho_T(y) >= c_2 L^{1-D/alpha} rho_T(X), hence |y-X| <= c_2^{-1}L^{D/alpha} rho_T(y); c_2 := (c_1/(2C_d^3))^{1/alpha} < 1.
Proof: put rho = rho_T(X), t = c_2L^{1-D/alpha} <= L. As L rho = max(rho,|y-X|) <= Delta, (M2) and (R2) give mu(B(y,t rho)) <= c_1^{-1}(t/L)^alpha mu(B(y,L rho)) <= c_1^{-1}(t/L)^alpha mu(B(X,2L rho)) <= c_1^{-1}(t/L)^alpha C_d^3L^D/T = 1/(2T).
(R5) rho_{T/2}(y) <= lambda_1 rho_T(y) for T >= 2, where lambda_1 >= 2 is defined by c_1(lambda_1/2)^alpha = 2. [If lambda_1 rho_T(y) <= Delta use (R3); otherwise rho_{T/2}(y) <= Delta.]
(R6) If 0 < d <= rho_T(y), then int log^+(4d/|x-y|) dmu(x) <= C_3/T, C_3 := (C_2+2)C_d^4.
Proof: if 4d <= Delta, the integral is at most C_2 mu(B(y,4rho_T(y))) <= C_2 C_d^2 4^D/T = C_2 C_d^4/T by (M3), (R2). If 4d > Delta, it is at most log 4 + int log^+(Delta/|x-y|) dmu <= log 4 + C_2, and T <= C_d^4, because B(y,4rho_T(y)) contains Gamma, so that 1 <= C_d^4/T by (R2).
(R7) Let s >= lambda_1, r := s rho_T(X) <= Delta and |y-X| < r. Then rho_T(y) <= C_4 s^{-alpha/D} r, C_4 := 2(2C_d^2/c_1)^{1/D}.
Proof: B(X,r) lies in B(y,2r), so mu(B(y,2r)) >= c_1(s/2)^alpha/T >= 2/T by (R3); hence rho_T(y) <= 2r, and (R2) with the factor 2r/rho_T(y) gives c_1(s/2)^alpha <= C_d^2(2r/rho_T(y))^D. Solve for rho_T(y).

## 6. Statement 1, part II: the one-step law with discs of size about rho_T

"Constant" = depends only on A_0, C_d, c. From now on Lam := 400. Fix b < N; T := N-b, X := x_b, E := {x_i : b < i <= N}, F := E u {X}, rho := rho_T(X). Isolated sets, R_C, y_C and (I1), (I2) are as in 2.1 (diam C <= R_C/2000).

**(N1)** For y in Gamma, s >= 1: #(E n B(y,s rho_T(y))) <= A_0(1+C_d^2s^D), by the hypothesis with n = b and (R2). With s = 2: the closed disc of radius rho_T(y) about y contains at most m_0 := floor(A_0(1+C_d^3)) points of E.

**(I3)** Let kappa := 1/4400, x in E, 0 < s <= min(rho_T(x),|X-x|/2). There is an isolated C containing x, contained in the closed disc (x,kappa s), with R_C >= kappa^{m_0}s.
*Proof.* The closed disc (x,s) does not contain X, and by (N1) it contains at most m_0-1 points of F besides x. So one of the m_0 disjoint annuli {kappa^{k+1}s < |z-x| <= kappa^k s}, 0 <= k < m_0, contains no point of F. Let C := F n {|z-x| <= kappa^{k+1}s}. Then diam C <= 2kappa^{k+1}s, R_C >= kappa^k(1-kappa)s >= kappa^{m_0}s and 2kappa/(1-kappa) = 2/4399 < 1/2000.

**The law P_b.** Call C *admissible* if C is isolated and diam C <= rho_T(y_C)/5. One-point sets are admissible; by (I1) the maximal admissible sets form a partition P* of E. Put E' := {y_C : C in P*}, d(y_C) := min( R_C/Lam, rho_T(y_C) ).
(P1) 5 diam C <= d(y_C) <= R_C/Lam and d(y_C) <= rho_T(y_C).
(P2) X, the points of E with a larger index than y_C, and all y_{C'} with C' != C are not in C; so their distance to y_C is at least R_C >= Lam d(y_C).
(P3) d(y) >= c_3 min(rho_T(y),|X-y|) for y in E', with c_3 := kappa^{m_0}/(2Lam).
*Proof of (P3).* Let y = y_C, s := min(rho_T(y),|X-y|/2), and let C_1 be the isolated set of (I3) for x = y. By (R1) rho_T(y_{C_1}) >= rho_T(y) - kappa s >= rho_T(y)/2, so diam C_1 <= 2kappa s <= 4kappa rho_T(y_{C_1}) < rho_T(y_{C_1})/5, and C_1 is admissible. By maximality and (I1) C_1 is contained in C, so R_C >= kappa^{m_0}s by (I2), and d(y) >= min(kappa^{m_0}s/Lam, rho_T(y)) >= c_3 min(rho_T(y),|X-y|).

By (P2) Lemma A applies to Q = E', X, d(.); let P, Y, gamma_b be the result and P_b(a) := P(Y=x_a). By (P1), (A2) applies to every x in E\E'. Exactly as in Theorem 3+ this gives (4), and Lemma B yields
(6) Phi_b <= cost_b + sum_a P_b(a) Phi_a, cost_b := ell + 5/2 + L_b - (T-1) gamma_b, L_b := sum_{y in E'} P(y) log^+( |y-X|/(4d(y)) ).

## 7. Statement 1, part III: the cost of one step is at most a constant minus half of the gain

**Lemma D.** There is a constant C_5 such that cost_b <= H - (1/2)(T-1) gamma_b for every b < N (T = N-b), where H := ell + C_5.

*Proof.* Let R := dist(X,E), t := R/rho.

*(O1) E log^+(|Y-X|/R) <= 2 + 2J_0, where J_0 := log(1/(c_2c_3)) + (D/alpha)(log 2 + log^+ t).* Let x* in E with |X-x*| = R, x* in C in P*, y_0 := y_C. As R_C <= R, |y_0-x*| <= diam C <= R/2000 and R <= |y_0-X| <= 1.001R. By (R4) R/rho_T(y_0) <= |y_0-X|/rho_T(y_0) <= c_2^{-1} max(1,2t)^{D/alpha}, and by (P3) d(y_0) >= c_3 min(rho_T(y_0),R); hence log^+(R/d(y_0)) <= J_0. Write (A1) for y_0 in the form
sum_{y != y_0} P(y) log(|y-y_0|/R) + gamma_b = log(|X-y_0|/R) + P(y_0)( k0 + log(R/d(y_0)) ).
For y in E', y != y_0, |y-y_0| >= d(y_0) by (P2), so the negative parts on the left add up to at most J_0, and
E[ log^+(|Y-y_0|/R); Y != y_0 ] + gamma_b <= 0.001 + k0 + 2J_0.
Finally |Y-X| <= |Y-y_0| + 1.001R and log^+(u+1.001) <= log^+ u + log 2.001.

*(O2) L_b <= C_6(1+log^+ t).* By (P3) and (R4), for y in E'
|y-X|/(4d(y)) <= (1/(4c_3)) max(1,|y-X|/rho_T(y)) <= (1/(4c_2c_3)) max(1,|y-X|/rho)^{D/alpha},
so L_b <= log(1/(c_2c_3)) + (D/alpha)( E log^+(|Y-X|/R) + log^+ t ). Insert (O1).

*(O3) gamma_b >= mu(B(X,R/4)) - C_3/T.* Let B' := B(X,R/4), nu := mu restricted to C\B', |nu| <= 1. Since max(log|Y-x|, log 4d(Y)) = log|Y-x| + log^+(4d(Y)/|Y-x|) and d(Y) <= rho_T(Y), integration of (A3) over nu and (R6) give
|nu| gamma_b >= int log|X-x| dnu(x) - E int log|Y-x| dnu(x) - C_3/T.
By (M4) U(X) = U(Y), so the difference of the first two terms is E int_{B'} log( |Y-x|/|X-x| ) dmu(x). For x in B' we have |X-x| < R/4 and |Y-x| >= |Y-X| - R/4 >= 3R/4, so the integrand is at least log 3 > 1. As |nu| <= 1 and gamma_b >= 0, (O3) follows.

*Conclusion.* Let T >= 2. By (O3) (T-1)gamma_b >= (T/2) mu(B(X,R/4)) - C_3/2. If t >= 8, then R/4 = (t/4)rho <= Delta and T mu(B(X,R/4)) >= c_1(t/8)^alpha by (R3), so
L_b - (1/2)(T-1)gamma_b <= C_6(1+log t) - (c_1/4)(t/8)^alpha + C_3/4,
which is bounded from above by a constant for all t >= 8. If t < 8, then L_b <= C_6(1+log 8). If T = 1, then the last term of cost_b vanishes, and (M2) with R = Delta gives 1 <= c_1^{-1}(r/Delta)^alpha for r > rho_1(X), so t <= Delta/rho_1(X) <= c_1^{-1/alpha} and L_b is bounded by a constant. In all cases L_b - (1/2)(T-1)gamma_b <= C_5 - 5/2 with a constant C_5. QED

## 8. Statement 1, part IV: excursions

Let (b_k) be the Markov chain on {0,...,N} with the transition probabilities P_b(a), N absorbing; b_0 = b, X_k := x_{b_k}, T_k := N-b_k, X := X_0, T := N-b, gamma_k := gamma_{b_k}, d_k(.) := the radii used in the step from b_k, past_k := the history up to time k. Let lambda >= max(8,lambda_1) be a number that is fixed below (it will depend on A_0, C_d, c, ell only), and let T > T_*(lambda) := max(4, C_d^2 lambda^D). Put
r := lambda rho_T(X), L := T mu(B(X,r)), L' := T mu(B(X,r/4)).
Then r <= Delta (otherwise B(X,r) contains Gamma and (R2) gives T <= C_d^2lambda^D), and by (R3), (R2), doubling
(7) L >= L' >= c_1(lambda/8)^alpha, L <= C_d^2 L', L <= C_d^2lambda^D, L <= T.
Stopping time: sigma := min{ k >= 1 : |X_k-X| >= r or T_k < T/2 }. The points X_1,...,X_{sigma-1} are different points of E n B(X,r), so
(8) sigma <= 1 + A_0(1+L) <= S := 1 + A_0(1+C_d^2lambda^D).
For k < sigma: |X_k-X| < r, T/2 <= T_k <= T, and rho_{T_k} <= rho_{T/2} <= lambda_1 rho_T on Gamma (R5). Let
G := E sum_{k<sigma} gamma_k, J := E log^+(|X_sigma-X|/r), q := P(|X_sigma-X| < r).

**Lemma E (gain).** T G >= L'(1 - q - C_7q + J) - 2C_3 E sigma, C_7 := C_2C_d^3. In particular, if q <= eta := 1/(2(1+C_7)), then T G >= L'(1/2 + J) - 2C_3 E sigma.

*Proof.* Let B' := B(X,r/4), nu := mu restricted to C\B', |nu| <= 1, u(z) := int log|z-x| dnu(x) (finite on Gamma). As in (O3), (A3) for the step from b_k, integrated over nu, and (R6) give for k < sigma
|nu| gamma_k >= u(X_k) - E[u(X_{k+1}) | past_k] - C_3/T_k, and T_k >= T/2.
Sum over k < sigma and take expectations (sigma is bounded): |nu| G >= u(X) - E u(X_sigma) - (2C_3/T) E sigma. By (M4)
u(X) - u(X_sigma) = int_{B'} log( |X_sigma-x|/|X-x| ) dmu(x).
If |X_sigma-X| >= r, then |X_sigma-x| >= (3/4)|X_sigma-X| and |X-x| < r/4 on B', so the integral is at least mu(B')( log 3 + log(|X_sigma-X|/r) ) >= mu(B')( 1 + log^+(|X_sigma-X|/r) ).
If |X_sigma-X| < r, then |X-x| < r on B', and by (M3) the integral is at least - int log^+(r/|X_sigma-x|) dmu(x) >= -C_2 mu(B(X_sigma,r)) >= -C_2 mu(B(X,2r)) >= -C_7 mu(B').
Hence |nu| G >= mu(B')( (1-q) + J - C_7q ) - (2C_3/T) E sigma. Multiply by T and use |nu| <= 1, G >= 0. QED

**Lemma F (number of steps).** Let Lambda := (alpha/D) log lambda - log(2lambda_1C_4), and let lambda be so large that Lambda >= (alpha/(2D)) log lambda. Then E sigma <= C_8( 1 + (1+L)(1+G+J)/Lambda ) with a constant C_8.

*Proof.* For y in E n B(X,r) let p_y be the probability that the chain visits y at a time k with 1 <= k <= sigma. Then E sigma <= 1 + sum_y p_y. For the at most m_0 points with |y-X| < rho_T(X) (N1) use p_y <= 1. Now fix y in E with rho_T(X) <= |y-X| < r. Let ind(.) be the index of a point and
sigma_y := min{ k >= 1 : k = sigma or ind(X_k) >= ind(y) }.
The chain visits y at a time k <= sigma if and only if X_{sigma_y} = y. For k < sigma_y the point y belongs to the set {x_i : b_k < i <= N} used in the step from b_k, and y != X_k. So (A3) with x = y gives
E[A_k | past_k] >= log|X_k-y| - gamma_k, A_k := max( log|X_{k+1}-y|, log 4d_k(X_{k+1}) ).
If k+1 < sigma_y, then y has a larger index than X_{k+1}, hence |X_{k+1}-y| >= Lam d_k(X_{k+1}) by (P2) and A_k = log|X_{k+1}-y|. So the sum of A_k - log|X_k-y| over k < sigma_y telescopes, and
(9) E A_{sigma_y-1} >= log|X-y| - G.
Upper bound for A_{sigma_y-1}, with k = sigma_y-1 < sigma:
- if X_{sigma_y} = y, then A_k = log 4d_k(y) <= log(4rho_{T_k}(y)) <= log(4lambda_1rho_T(y)) <= log(4lambda_1C_4 lambda^{-alpha/D} r) by (P1), (R5), (R7);
- otherwise A_k <= log(2r) + log^+(|X_{sigma_y}-X|/r), because |X_{sigma_y}-y| <= |X_{sigma_y}-X| + r and 4d_k(X_{sigma_y}) <= (4/Lam)|X_{sigma_y}-X_k| <= (1/100)(|X_{sigma_y}-X| + r); and |X_{sigma_y}-X| < r if sigma_y < sigma.
Hence log|X-y| - G <= p_y log(4lambda_1C_4lambda^{-alpha/D}r) + (1-p_y) log(2r) + J, that is
(10) p_y Lambda <= log(2r/|X-y|) + G + J.
So a point in B(X,r) is visited with probability O(1/log lambda) only. Now sum over y. With n(s) := #(E n B(X,s)) <= A_0(1+T mu(B(X,s))) and (M3)
sum_{rho_T(X) <= |y-X| < r} log(r/|X-y|) <= int_{rho_T(X)}^r n(s) ds/s <= A_0( log lambda + C_2 L ),
and n(r) <= A_0(1+L). Therefore
E sigma <= 1 + m_0 + (1/Lambda)( A_0 log lambda + A_0C_2L + A_0(1+L)(log 2 + G + J) ), and log(lambda)/Lambda <= 2D/alpha. QED

**Lemma G (choice of lambda).** There is lambda, depending only on A_0, C_d, c, ell, such that for T > T_*(lambda) and q <= eta: E sum_{k<sigma} cost_{b_k} <= 0.

*Proof.* For k < sigma we have T_k-1 >= T/2-1 >= T/4. By Lemma D the expected cost is at most H E sigma - (T/8) G. By Lemma E (T/16) G >= (L'/16)(1/2+J) - (C_3/8) E sigma. So, with H_1 := H + C_3/8,
E sum_{k<sigma} cost_{b_k} <= H_1 E sigma - (T/16) G - (L'/16)(1/2+J).
Let H_2 := H_1C_8. By Lemma F H_1 E sigma <= H_2 + (H_2/Lambda)(1+L)(1+J) + (H_2/Lambda)(1+L)G. By (7) 1+L <= 2T and, if L' >= 1, 1+L <= 2L <= 2C_d^2L'; also 1+J <= 2(1/2+J). If Lambda >= 128C_d^2H_2, the last term is at most (T/16)G and the middle term at most (L'/32)(1/2+J). If moreover L' >= max(1,64H_2), the total is at most H_2 - L'/64 <= 0. Since L' >= c_1(lambda/8)^alpha, all these conditions hold for a suitable large lambda, which depends only on the constants and on H = ell + C_5. Fix it. QED

## 9. Statement 1: PROVED (level 1)

lambda is now fixed (Lemma G); S and T_* are numbers that depend only on A_0, tau, C_d, c. By (6) and Phi_N = 0, for every bounded stopping time s of the chain started in b
(11) Phi_b <= E sum_{k<s} cost_{b_k} + E Phi_{b_s} (cost_N := 0),
and cost_{b'} <= H for every b' < N by Lemma D (gamma >= 0).

**Theorem.** Phi_b <= C_*(1+log(N-b)) for all 0 <= b < N, with C_* := max( H T_*, H S/(eta log 2) ), H = ell + C_5.

*Proof.* Induction on T = N-b. If T <= T_*, the chain reaches N after at most T steps, so Phi_b <= H T <= H T_* by (11). Let T > T_* and let the claim hold for all larger b' < N. Use (11) with s = sigma.
*Case q <= eta.* The expected cost is <= 0 (Lemma G), and Phi_{b_sigma} <= C_*(1+log T), since b_sigma > b or b_sigma = N. So Phi_b <= C_*(1+log T).
*Case q > eta.* The expected cost is at most H E sigma <= H S by (8). If |X_sigma-X| < r, then by the definition of sigma T_sigma < T/2, so Phi_{b_sigma} <= C_*(1+log(T/2)) (also for b_sigma = N, because T >= 2); in all other cases Phi_{b_sigma} <= C_*(1+log T). Hence
Phi_b <= H S + C_*(1+log T) - q C_* log 2 <= C_*(1+log T) + H S - eta C_* log 2 <= C_*(1+log T). QED

*Conclusion.* Let 0 <= j < N. As w_N'(x_j) = w_j(x_j) prod_{j<i<N}(x_j-x_i) and log|w_j(x_j)| >= M_j - ell (for j = 0: w_0 = 1, M_0 = 0),
log( max_K|w_N|/|w_N'(x_j)| ) = M_N - log|w_j(x_j)| - sum_{j<i<N} log|x_j-x_i| <= Phi_j + ell <= (C_*+ell)(1+log(N-j)).
The constant C := C_*+ell depends only on A_0, tau, C_d and c. No assumption about discs with few of the last nodes was used. QED

*Order of the constants.* C_d, c -> D, alpha, c_1, c_2, C_2, C_3, C_4, lambda_1, C_7, eta; with A_0 -> m_0, kappa^{m_0}, c_3 -> C_6, C_5, C_8; with ell -> H, H_1, H_2 -> lambda -> S, T_* -> C_*. (The proof gives log lambda of order C(1+ell), so C_* is at most of the form C tau^{-C} with constants C.)

*What was used about mu.* Doubling, uniform perfectness of Gamma, and that the logarithmic potential of mu is constant on Gamma (M4), i.e. that mu is the equilibrium measure. The last point is used only for the gain (O3), Lemma E.

## 10. Remarks for the coordinator

1. *The literal Statements 2 and 3 are weaker than what Statement 1 needs.* They allow gamma = 0 and arbitrarily small d (2.0). So Statement 1 does not follow from the text of Statements 2, 3; the proof must use further properties of the construction. Used here: (A3) (a lower bound for gamma and an upper bound for hitting probabilities), (A1) at one point near x_b, the two-sided bound c_3 min(rho_T(y),|x_b-y|) <= d(y) <= rho_T(y), and (P2). If the paper states the lemmas as in the blind file, these properties should be added to the statements.
2. (c) of Statement 3 is not used in my proof of Statement 1; its role is played by (O1), which has the larger bound C(1+log^+(R/rho_T)) because my discs are never larger than rho_T.
3. The harmonic measure enters only through doubling and through (M4) (constant potential on Gamma). In the Appendix (M4) can be avoided: under (b) there is a late node within lambda_2 rho_T(x_b) of x_b (A.1), so dist(x_b,E) <= lambda_2 rho_T(x_b), and (O2) alone bounds L_b by a constant. So the first version holds for every doubling probability measure on Gamma.
4. In Statement 1 the hypothesis is used only for windows (n,N] with n = b_k, i.e. exactly for the last nodes, as stated.
5. Numerical checks (only as a safeguard against sign errors): Lemma A as described in Section 1; the inequality of Statement 2 with the law of Theorem 3+ for all b on 12 tau-sequences (segment, circle, middle-third Cantor set, boundary of a square; tau = 1, 0.3, 0.02; N = 48): the smallest slack was 0.195 > 0.
   For the excursion argument: circle, an arc of measure 0.2 around x_b that contains only early nodes with twice the mean density, late nodes outside, T = 75, 150, 300, 600 (L = 15,...,120), four orders of the early nodes (random, outward, inward, left to right). Exact computation with the matrix of the laws P_b: gain/L between 1.06 and 1.92, E sigma * log(L)/L between 0.12 and 0.72 and decreasing in L for every order; loss L_b per step between 5.9 and 6.8. This agrees with Lemmas D, E, F.
6. Quoted without proof: Ransford, Theorems 3.3.4 and 4.3.14 (Frostman; harmonic measure = equilibrium measure), and that measures of finite energy do not charge polar sets. Everything else is proved here.

## Appendix. First version of Statement 1: with the lower bound (b) the factor is C(1+ell), C independent of tau

*Additional assumption* (b): if (N-n) mu(B(y,r)) >= A_0, then x_i is in B(y,r) for some i in (n,N]. *Claim:* log( max_K|w_N|/|w_N'(x_j)| ) <= C(1+ell)(1+log(N-j)), where C depends only on A_0, C_d, c. (This was Statement 1 of the first statements file; it is not contained in Section 9, where C depends on tau.) Notation of Sections 5-7; "constant" = depends on A_0, C_d, c only.

**A.1 Late points.** Fix b, T = N-b. An index i in (b,N] and its point are *late* if i > b+floor(T/2) (then N-i < T/2), otherwise *early*. Let lambda_2 >= lambda_1 be defined by c_1(lambda_2/2)^alpha = 2A_0. For every z in Gamma there is a late i with |x_i-z| <= lambda_2 rho_T(z): if lambda_2 rho_T(z) > Delta take i = N; otherwise mu(B(z,lambda_2 rho_T(z))) >= 2A_0/T by (R3), and (b) applies with n = b+floor(T/2), N-n >= T/2.

**A.2 Smaller discs for early points.** Let 0 < tau_1 <= 1/10 be a constant fixed in A.3. Change Section 6 as follows: if y_C is early, admissibility requires also diam C <= tau_1|X-y_C|, and d(y_C) := min( R_C/Lam, rho_T(y_C), 5tau_1|X-y_C| ); for late y_C nothing changes. (P1), (P2) stay true.
(P3') d(y) >= c_3' min(rho_T(y),|X-y|) for y in E', c_3' := tau_1kappa^{m_0}/(2Lam). [In the proof of (P3) take s := tau_1 min(rho_T(y),|X-y|/2). Then diam C_1 <= 2kappa s <= kappa tau_1|X-y| <= 2kappa tau_1|X-y_{C_1}|, because |X-y_{C_1}| >= |X-y|-kappa s >= |X-y|/2; so C_1 is admissible in the new sense.]
(P4') If x in E is late and x in C in P*, then y_C is late, |y_C-x| <= |X-x|/2000 and d(y_C) >= c_4 min(rho_T(x),|X-x|), where c_4 := kappa^{m_0}/(2Lam) does NOT depend on tau_1. [ind(y_C) >= ind(x). The isolated set C_1 of (I3) for x and s := min(rho_T(x),|X-x|/2) contains x, so its last point is late, and C_1 is admissible as in (P3). So C_1 is contained in C, R_C >= kappa^{m_0}s. And rho_T(x) <= rho_T(y_C) + diam C <= (6/5)rho_T(y_C).]
The proof of Lemma D uses only (P1), (P2), (P3), (A1), (A3) and (R1)-(R6). So cost_b <= ell + C_5' for all b < N, with C_5' depending on tau_1.

**A.3 Late or very near with probability 1/2.** Let delta := 1/(2(m_0+1)lambda_2). *There are constants T_0 >= 1 and tau_1 with P( Y is late or |Y-X| < delta rho_T(X) ) >= 1/2 whenever T > T_0.*
Let rho := rho_T(X), M >= 2 with c_1(M/2)^alpha = C_d(8lambda_2/c)^D, T_0 := C_d^2M^D, T > T_0. Then M rho <= Delta by (R2). By (M0) there is z in Gamma with cM rho <= |z-X| <= M rho. As B(X,M rho) lies in B(z,2M rho), (R3) and (M1) give c_1(M/2)^alpha/T <= mu(B(z,2M rho)) <= C_d(8lambda_2/c)^D mu(B(z,cM rho/(4lambda_2))), so rho_T(z) <= cM rho/(4lambda_2), and by A.1 there is a late x in E with |x-z| <= cM rho/4, hence (3/4)cM rho <= |x-X| <= (5/4)M rho. Let y_0 := y_C for the C in P* that contains x. By (P4') and (R4) y_0 is late, |y_0-X| <= 2M rho and d(y_0) >= c_5 rho with a constant c_5 <= 1 that does not depend on tau_1.
*Moment.* As in (O1), now in units of rho: (A1) for y_0 reads sum_{y != y_0} P(y) log(|y-y_0|/rho) + gamma_b = log(|X-y_0|/rho) + P(y_0)(k0 + log(rho/d(y_0))), and |y-y_0| >= d(y_0) >= c_5 rho for the other y in E'. Hence gamma_b <= C_9 and E log^+(|Y-X|/rho) <= C_9 with C_9 := log(2M) + k0 + 2log(1/c_5) + log(1+2M), independent of tau_1.
*Early points.* Let y in E' be early, |y-X| >= delta rho. Then d(y) <= 5tau_1|X-y|. Adding P(y) log|X-y| to (A1),
P(y)( k0 + log(|X-y|/d(y)) ) = sum_{y' != y} P(y') log(|y'-y|/|X-y|) + gamma_b <= E log(1+|Y-X|/(delta rho)) + gamma_b <= 2C_9 + log(1+1/delta) =: C_10,
because log(1+uv) <= log^+ u + log(1+v). So P(y) <= C_10/log(1/(5tau_1)). Let U_0 := exp(4C_9); by Markov's inequality P(|Y-X| >= U_0 rho) <= 1/4, and by (N1) at most m_1 := A_0(1+C_d^2U_0^D) points of E lie in B(X,U_0 rho). With tau_1 := (1/10)exp(-4m_1C_10) (allowed: m_1, C_10 do not depend on tau_1) we get P(Y early, |Y-X| >= delta rho) <= 1/4 + m_1C_10/log(1/(5tau_1)) <= 1/2. QED

**A.4 Number of steps.** Let nu_b be the expected number of steps of the chain from b to N, and m := m_0+1. *Then nu_b <= C(1+log(N-b)).*
*Claim.* If T = N-b > 2T_0, then with probability at least 2^{-m} the remaining time is < T/2 after at most m steps. Let sigma' be the first k with T_k < T/2. For k < sigma' we have T_k >= T/2 > T_0, so by A.3 the event A_{k+1} = { b_{k+1} is late with respect to b_k, or |X_{k+1}-X_k| < delta rho_{T_k}(X_k) } has conditional probability >= 1/2; for k >= sigma' let A_{k+1} be the sure event. So P(A_1 n ... n A_m) >= 2^{-m}. Suppose that A_1,...,A_m occur and sigma' > m. For k < m the point b_{k+1} is not late with respect to b_k (otherwise T_{k+1} < T_k/2 <= T/2), so |X_{k+1}-X_k| < delta rho_{T_k}(X_k) <= delta lambda_2 rho_T(X_k) by (R5). With rho := rho_T(X_0) we get by induction |X_k-X_0| <= k rho/m for k <= m, because then rho_T(X_k) <= 2rho by (R1) and 2delta lambda_2 rho = rho/m. So X_1,...,X_m are m_0+1 different points of E in the closed disc (X_0,rho), which contradicts (N1). Hence sigma' <= m.
*Conclusion.* Let T > 4T_0. As long as T_k >= T/2 (> 2T_0), the claim applies to the state b_k, and T_k/2 <= T/2; by the Markov property P(sigma' > im) <= (1-2^{-m})^i, so E sigma' <= m2^m. Let V(t) := max{ nu_b : N-b <= t }. Then V(t) <= max( 4T_0, m2^m + V(t/2) ), so V(t) <= 4T_0 + m2^m(1+log_2 t) for t >= 1. QED

By (11) with s = the time of arrival in N, Phi_j <= (ell+C_5') nu_j, and log( max_K|w_N|/|w_N'(x_j)| ) <= Phi_j + ell <= C(1+ell)(1+log(N-j)). QED
