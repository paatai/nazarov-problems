Curated by Paata Ivanisvili

# N162 (Leja points on uniformly perfect plane sets): blind reconstruction no. 1

Started Wed Dec 30 09:07:42 AM PST 2026. Rules followed: EX/briefs/OWN_VM_RULES.md, EX/briefs/CHECK_BRIEF.md.
Inputs: stage 1 only n162_U_blind_statements.md (md5 1bec6f2457708339cc43b799c77b813c);
stage 2 n162_U_level2.md (md5 825d97344672cbd2d92ab1d26e6e0dc5), opened only after stage 1 was closed.

## Table of verdicts

| item | verdict | place |
|---|---|---|
| Stage 1 (statement only) | NOT DONE: no mechanism, no refutation; obstacle described | Part I |
| Lemmas 1, 2, 3 | PROVED (Lemma 2 even for all t >= d) | II.1 |
| Lemma 4 (gain of a layer, every subset) | PROVED | II.2 |
| Section 2 claims, Lemma 5 | PROVED | II.3 |
| Section 4, Proposition 8 (Lemma 7, (3.5) given) | PROVED, constants independent of M | II.4 |
| Lemma 9, Proposition 10 | PROVED | II.5 |
| (7.1), limit argument of Section 7 | PROVED | II.6 |
| Lemma 13 (with an explicit outer family), Lemma 11 | PROVED | II.6 |
| Section 3: (3.1)-(3.4), Lemma 6, zeros of w, leaves | PROVED | II.7 |
| (3.5), Lemma 7 | PROVED | II.8 |
| Theorem 12 | PROVED (level 2: construction and statements were given, all proofs are my own) | II.9 |

# Part I. Stage 1 (only the statement known)

## I.1 Reformulation: excess of points around x_k (proved)

Notation: M_n = max_K|w_n|, g = Green function of the unbounded component Omega of the complement of K with pole at infinity
(g = 0 on K; K uniformly perfect, hence regular), mu = equilibrium measure. Put f_n = log|w_n| - log M_n - n g.
f_n is subharmonic where g is harmonic, f_n(infinity) is finite and f_n <= 0 on K, so f_n <= 0 in the whole plane (Bernstein-Walsh).
Let p = x_k, k < n, N(s) = #{l < n, l != k : |x_l - p| < s}, Exc_n(p,s) = N(s) - n mu(B(p,s)). Jensen's formula for
log|w_n(z)/(z-p)| and for g (g(p) = 0) on the circle |z-p| = r gives

  log|w_n'(p)| = log M_n - log r + (mean of f_n over |z-p| = r) - int_0^r Exc_n(p,s) ds/s
              <= log M_n - log r - int_0^r Exc_n(p,s) ds/s.                                   (1)

So super-polynomial smallness of w_n'(x_k)/M_n follows as soon as the EXCESS of the later points is large and positive on most
logarithmic scales around x_k: mean excess >= A over a logarithmic length >= c log n. Conversely mean f_n is the only other term.

## I.2 What the plane has and the line has not (proved: gain of one layer)

Let Z = {r e(j/N)} (N sites on a circle about p), F a nonempty set of k free sites, S = Z \ F. For z in F
 sum_{y in S} log|z-y| = (N-1) log r + log N - sum_{y in F, y != z} log|z-y|, and prod_{y != z in F}|y-z| <= r^{k(k-1)} k^k (Hadamard).
Averaging over z in F:  max_{z in F} sum_{y in S} log|z-y| >= |S| log r + log(N/k).                (2)
|S| log r is the potential of S at the centre p. So, when the last free site of a layer is filled, the potential at the centre is lower
than the maximum by log N. On the line a circle about p contains at most two points of K, so N <= 2 and the gain per scale is O(1).

## I.3 First design and its bookkeeping (heuristic, stage 1)

Design tried: point p, concentric layers at radii r_{i+1} = (1+L) r_i, each with N small uniformly perfect clusters ("sites") at the
N-th roots of unity, or groups of such clusters. a_i(t) = mean of f_t over layer i; e_i(t) = excess of layer i; E_i = sum_{j<=i} e_j.
Then a_{i+1} - a_i = L E_i, and greedy means a_i + (gain of layer i) <= 0 with equality when layer i is being filled.
Wanted: layers are completed from inside to outside, T_1 < T_2 < ..., and each completion lowers the potential at p by g more:
a_i(T_i) <= -log N, but a_{i+1}(T_i) >= -log N + g. Cost of one step: factor D = mu(layer i+1)/mu(layer i) in n. Exponent about g/log D.
Balance found (all quantities per capacity unit of the layer):
 (B1) to lower the potential of layer i+1 by g one must fill k >= e^g sites there (by (2));
 (B2) meanwhile the finished layers miss k/D points each, and these deficits RAISE the potential at p (Green's functions are positive);
      the excess that a layer can hold when it is finished is at most g (per capacity unit), so k/D <= g is needed.
Hence e^g/D <= g, i.e. g <= log D + log log D + O(1): every "steady" design of this type gives only a bounded exponent.
Groups of clusters, two-dimensional arrays, spirals, auxiliary silent sets were tried: the same balance appears each time (the deficits are
swept to the front, potential >= 0 at p). So a new idea must break (B1) or (B2).

## I.4 What else was tried at stage 1 (status: ideas, not proofs)

(a) Layers very close together (L << 1/N): the last 1/L sites of a layer are filled in one "avalanche" (the gain grows by 1/k when the k-th last
    site is filled, the mean potential drops only by L). In such an avalanche the finished layer can keep K = g/L extra points provided its set Z of
    last sites satisfies, for EVERY proper subset S of Z,  max_{z in Z\S} sum_{b in S} log|z-b| >= sum_{b in S} log(r_next)   (*)
    (all lengths with respect to the next layer). This "gain for every subset" is the robust form of the wanted ordering: it needs no knowledge of
    the greedy order. For N-th roots of unity (*) holds with total gain g bounded (alternate sites: value 2 or 2^{3/2}).
(b) A set Z = A u B (A few inner sites, B many sites on the circle with slightly modulated density) satisfies (*) with g about log N, but
    costs a factor N in time, so the exponent stays bounded.
(c) Minimum principle: if every site has been filled at level >= 0, log|P_Z| >= -log(1/h_min) - C everywhere, so one avalanche
    cannot lower p by more than log(1/h_min) (h_min = smallest distance of sites).

## I.5 Exact obstacle at the end of stage 1

I did not find a proof or a refutation. What is missing is a mechanism in which the gain per unit of log n is unbounded with kappa fixed.
In all designs the relation  e^g <= g * D  (gain g, time factor D per step) or  g <= log(number of sites) with cost log(number of sites)
appears. To win one has to make the points missing in finished layers harmless, or to get many gains out of one long waiting time.

## I.6 Two exact statements found at stage 1 that restrict every construction (proved)

(i) Minimum principle for finished regions. Let t < t' and let U be a region that receives no point during (t, t'). Then f_{t'} - f_t is
    superharmonic in U (its Riesz mass there is -(t'-t) mu), so for p in U the potential can drop by g between t and t' only if it drops by at
    least g somewhere on the boundary of U, i.e. at places that are being filled. Hence the whole loss at p must be produced at the moving front
    of filled places; missing points in U only raise the potential.
(ii) Chain inequality. If y_i, y_j (i < j) are points of a Leja sequence, then |w_i(y_i)| >= |w_i(y_j)|, hence
    log M_j - log M_i <= sum_{l=i}^{j-1} log|y_j - y_l|  for all i < j.
    Averaging over j in a block of q consecutive indices gives: mean of log M_j - (j-i) log cap over the block <= log M_i + (1/2) log q + C.
    So the "gain" log M_j - j log cap can grow in q steps by at most (1/4) log^2 q + O(log q); a growth faster than C log q inside one
    cell would already give the Statement, because the mean over k < n of log|w_n'(x_k)| equals (2/n) sum_{l<n} log M_l.

End of stage 1: no proof, no refutation; the obstacle is the one described in I.5.

## I.7 Sharp form of the obstacle for concentric layers (heuristic computation)

Let s_l = sum_{j<l} 1/(D_{j+1}...D_l) (D_l = ratio of harmonic measures of layers l and l-1; all quantities per capacity unit). In the
model of I.3 the best number of sites to be filled in step l is 1/s_l, the gain of step l is -log s_l, and s_l = (1+s_{l-1})/D_l. Hence
 total gain = sum(-log s_l) = sum log D_l - sum log(1+s_l) < sum log D_l = (log n)(1+o(1)):
the exponent stays below 1 for every choice of the ratios. The continuous analogue is the domination principle of potential theory
(U^nu <= U^mu - c on supp nu with equal masses is impossible for c > 0): new points cannot, on the average over a long time, stay away from the
places where the harmonic measure grows. So the wanted mechanism has to use discreteness (few points per place) in an essential way.
Stage 1 closed (no mechanism found, no refutation found).

# Part II. Stage 2 (level 2 file opened after stage 1 was closed)

Main idea of the construction (my reading). My stage 1 bookkeeping assumed that the harmonic measure has to restore the balance between two
finished layers. The construction avoids this: K is a "crystal" with N tiny leaves placed at the zeros of a polynomial w whose size on every
cluster is prescribed. When every leaf has one node, the deficits needed by ALL M layers are already built in (total only about pM points, small
against the number of leaves of each cluster), and then the second visits run through all layers in one chain reaction of pM steps. No harmonic measure grows
in between, so (B2) of I.3 disappears. The corridor (opening alpha ~ p^{-1/2}, p alpha^2 <= 4) costs only O(1) in the gain of a layer, while one
layer (thickness P_0/p) costs only exp(C P_0/sqrt p) in n. Hence exponent about sqrt(p)/P_0(g), unbounded.

## II.1 Lemmas 1, 2, 3: PROVED as stated

**Lemma 1.** The closed discs of radii d_c/4 are disjoint (|c-c'| >= (d_c+d_c')/2). Let D be the complement of the union of the open discs. log|v| is harmonic
in int D, tends to infinity at infinity and is not constant, so m := min_D|v| is attained at some z_0 with |z_0-c| = d/4, c in R, d = d_c. For c' != c:
|c'-c| - d_c'/4 >= (3/4)|c'-c| >= 3d/4, so d/4 <= |z-c| <= 3d/4 lies in D and |v| >= m there. u := log|v(z)/(z-c)| is harmonic in B(c,d),
u >= l := log(4m/(3d)) on |z-c| = 3d/4, hence inside. Harnack (radius ratio 1/3): u(z_0)-l >= (1/2)(u(c)-l), i.e.
log 3 = log m - log(d/4) - l >= (1/2)(log|v'(c)| - l) >= (1/2) log(3a/(4m)). So m >= a/12. QED

**Lemma 2.** phi := log|v| - log(a/12) >= 0 is harmonic outside the discs B(c,d_c/4) (Lemma 1), in particular for |z| > 1+d/4.
For c' in R and 1 < rho <= 2, using Re(omega/(rho omega - c)) = 1/(2 rho) + (rho^2-1)/(2 rho |rho omega - c|^2) for |c| = 1:
 d/drho log|v(rho c')| >= (rho+1)/(2 rho(rho-1)) >= (3/4)/(rho-1). As (1+d)c' lies outside all discs, phi((1+tau)c') >= (3/4) log(tau/d), d <= tau <= 1.   (L2)
Given omega, let c' in R be nearest to omega, s = |omega-c'|, tau := min(1, max(s,t)) (so tau >= t, tau >= s/2).
 If s <= t: both (1+t)omega, (1+t)c' have distance >= 3t/4 from {|z| <= 1+d/4} and distance <= 2t from each other: Harnack chain of bounded length.
 If s > t: every point (1+t')omega, t <= t' <= tau, has distance >= max(t', s-t') - d/4 >= s/2 - s/4 from the discs; the segment has length <= s; then go along
 |z| = 1+tau from (1+tau)omega to (1+tau)c' (length <= 4 pi tau, distance >= 3 tau/4 from {|z| <= 1+d/4}). Again a chain of bounded length.
So phi((1+t)omega) >= c_H phi((1+tau)c') >= (3c_H/4) log(t/d); c_3 := 3c_H/4. QED

**Lemma 3.** Put s_r = t_r/2, x = cos(t/2). theta_{p-1-r} = pi - theta_r gives t_{p-1-r} = 2pi - t_r, and p even gives t_r != pi. For a pair t_r, 2pi-t_r:
|e^{it}-e^{it_r}||e^{it}-e^{-it_r}| = 4|x^2-cos^2 s_r|. The product over the p/2 pairs is 2^p prod_r|x-b cos theta_r| = 2^p b^p 2^{1-p}|T_p(x/b)|: (a).
(b): |P'(e^{it_r})| = |d/dt 2b^p T_p(cos(t/2)/b)| at t_r, T_p'(cos theta_r) = +-p/sin theta_r. (c) sin^2 s_r = 1-b^2cos^2 theta_r >= sin^2 theta_r, so d_r <= 1/p;
d_r|P'| = b^{p-1} by (b). Separation: s(theta) := arccos(b cos theta), s' = b q, q(theta) = sin theta/sin s(theta) = (1+(1-b^2)cot^2 theta)^{-1/2} increases on
(0,pi/2), q(pi-theta) = q(theta), d_r = q(theta_r)/p. For neighbours in (0,pi/2): q(x) >= q(theta_r) sin x/sin theta_r (x <= theta_r), and the mean of sin over
[theta_{r-1},theta_r] is >= (1/2) sin theta_r; for the middle pair q >= q(theta_r) between them. So |s_r-s_l| >= (b pi/2) max(d_r,d_l) for all r != l.
|e^{it_r}-e^{it_l}| = 2 sin|s_r-s_l|. If |s_r-s_l| <= pi/2 this is >= (4/pi)(b pi/2) max d = 2b max d. If s_r-s_l > pi/2 (l<r), it equals 2 sin(s_l+(pi-s_r))
>= 2 max(sin s_l, sin s_r), and 2 sin s_l >= d_l because p sin^2 s_l >= p sin(pi/(2p)) sin theta_l >= sin theta_l (also for r). QED (only b >= 1/2 is used.)

## II.2 Lemma 4 (gain of a layer, every subset): PROVED as stated

Remark to Lemma 2: it holds for all t >= d (not only t <= 1), same c_3. The zero c' alone contributes d/drho log|rho c'-c'| = 1/(rho-1) and the other zeros a
positive amount, so (L2) holds for all tau >= d (with constant 1); for t >= 1 the points (1+t)omega, (1+t)c' have distance >= (1+t)/4 from {|z| <= 1+d/4}
and distance <= 2(1+t), so the Harnack chain has bounded length.
P_0(g) := (24 e^g)^{1/c_3}. Since p alpha^2 <= 4, alpha < 1: b >= cos(1/2) > 3/4 and b^{p-1} >= (1-alpha^2/8)^p >= (1-1/(2p))^p >= 1/2.
For c in R: P'(c) = u_S(c) v_S'(c), and d_c|P'(c)| = b^{p-1} (Lemma 3c), so with a := min_{c in R} d_c|v_S'(c)|:
   max_{c in R}|u_S(c)| = b^{p-1}/a.                                                              (G)
R != empty satisfies the hypotheses of Lemmas 1, 2 with d = 1/p. Hence, X-1 >= P_0/p >= d, |v_S(X omega)| >= (a/12)(p(X-1))^{c_3} >= (a/12) P_0^{c_3}, and
   max_R|u_S| |v_S(X omega)| >= b^{p-1} P_0^{c_3}/12 >= P_0^{c_3}/24 = e^g : (1.1).
(1.2): for c in S, u_S^{(c)}(c) = u_S'(c) = P'(c)/v_S(c); c lies outside the discs B(c',d_c'/4), c' in R, so |v_S(c)| >= a/12 (Lemma 1) and
   d_c|u_S^{(c)}(c)| = b^{p-1}/|v_S(c)| <= 12 b^{p-1}/a = 12 max_R|u_S|. QED.
P_0 depends on g only, not on p, alpha, S.  This is the decisive point: the gain holds for EVERY S because (G) is an identity.

## II.3 Section 2: small claims and Lemma 5: PROVED as stated

Scaling: |P_l(z)| = |P(z/r_l)|, |u_S(z)| = product over the scaled sites (moduli of (1-z/c) = |z-c|/r_l). Distances in T: 8^{-i}(1 +- 1/7). (2.1): same site:
(d(c)/10)(6/7)8^{-G} = (6/7)s_I/eps_0; same layer: >= max d (1-1/35); layers l < l': >= r_l'(1-1/X) - r_l'/(35p) >= r_l'/p (P_0 >= 4, p >= P_0); I_0: >= (3/4) r_0. The
rest of (2.1), R_I, "no site != c_I in B(c_I,2R_I)", C_1(p) <= 8p^2 eps_0 (|log|1-x|| <= 2|x|, |x| <= 1/2) follow at once.

Notation: h := p log X > 0, m := lambda(I), k := m - lambda, l_I := p log(|c_I|/r_m) for 0 <= m < M (|l_I| <= 1/50), l_I := p log|c_I| for I outer, l_{I_0} := 0,
A(m) := h m(m+1)/2. For |z| = r_l X^{j}..., j >= 1: log|P_l(z)| = p log|z/r_l| + O(C X^{-j}); for |z| <= r_l X^{-j}(1+1/(50p)), j >= 1: |log|P_l(z)|| <= C X^{-j}
(|log|1-x|| <= C|x| for |x| <= X^{-1/2}). At distance >= c d(c) from all sites of its own layer |log|P_l|| <= C. Summation over the layers gives for z = c_I
 sum_{l'<l}log|P_l'(c_I)| = A(m) + m l_I - h k(k+1)/2 - k l_I + O(C) for l = lambda, k >= 0;  = A(m) + m l_I + O(C) for k < 0 (own site omitted if c_I in V).   (P)
 log|u_S(c_I)| = |S|(k log X + l_I/p) + O(C) for k >= 1; = O(C) for k <= 0 (own site omitted).  Also |max_{L_l \ S}log|u_S|| <= C(p): upper bound p log 2,
lower bound by (G) with a <= 2^{p-1}/p. So y(lambda,S) = -2 lambda + O(C).

**Lemma 5 (a).** State (lambda,S), R := L_lambda \ S, U := max_R log|u_S|.
 * c in R: all terms of the earlier layers cancel, Ups = U - log|u_S(c)| >= 0, = 0 where the maximum is attained.
 * I not a main cluster: Ups_I >= g_I + |k| >= g + |k| by the definition of beta_I as a maximum (the state itself is admitted).
 * I = I_c, c in L_{lambda+k}, k >= 1: Ups = -2k + sum_{lambda<l'<lambda+k} log|P_l'(c)| + log|v_S(c)| + U. By (1.1) (|c|/r_lambda = X^k >= X) the last two terms are
   >= g, and each |P_l'(c)| >= e^g. So Ups >= k(g-2) >= g/2 - 1 + k (g >= 4).
 * I = I_c, c in S: Ups = log(|c|/(3 s_I)) - log|u_S^{(c)}(c)| + U >= log(r_lambda d_r/(36 s_I)) = log(10*8^G/(36 eps_0)) by (1.2) (s_I = eps_0 8^{-G} d(c)/10).
 * I = I_c, c in L_{lambda-j}, j >= 1: with |P_{lambda-j}^{(c)}(c)| = b^{p-1} r/d(c), r = |c|:
   Ups = 2j + log(d(c)/(3 s_I)) + log b^{1-p} - sum_{lambda-j<l'<lambda} log|P_l'(c)| - log|u_S(c)| + U >= 2j + G log 8 - C(p), because |log|P_l'(c)|| <= C(p)X^{-(l'-lambda+j)}.
   So G >= G_0(p) gives the claim in the last two cases (G_0 depends on p, g, eps_0). QED (a)
**(c).** For a main cluster beta = -2m + A(m) + m l_I + O(C). For the others insert (P) in the definition: with lambda = m-k the bracket equals
 A(m) - 2m + m l_I + O(C) + { 3k - h k(k+1)/2 - k l_I + |S|(k log X + l_I/p) } for k >= 0 and A(m) - 2m + m l_I + O(C) - |k| for k < 0 (-2 lambda + |k| = -2m - |k|).
 The brace is <= 3k - h k(k-1)/2 + C <= C, and the state k = 0, S = empty (for outer I: k = 1) gives the reverse inequality. So in all cases with m >= 0
   beta_I = A(m) - 2m + m l_I + O(C);  beta_{I_0} = O(C) (Pi(0) = 0, max of -2lambda + lambda + 1 at lambda = 0).      (beta)
 This is (c).
**(b).** Subtract (P) and y from (beta) (visited main clusters: the additional log(|c|/(3s_I)) is O(C)):
   Ups_I = h k(k+1)/2 - 2k + k l_I - |S|(k log X + l_I/p) + O(C)  (k >= 0),   Ups_I = 2|k| + O(C) (k < 0).               (U)
 As |S| <= p, for k >= 0: Ups_I >= h k(k-1)/2 - 2k - C >= (h/4)k^2 - C(1+k), and Ups_I <= C(1+k)^2. For I' with k' := lambda(I')-lambda >= -1, j := (k'-k)^+:
 if k' = -1, Ups_I' = O(C) <= Ups_I + C(1+k). If 0 <= k' <= k: (U) is, up to C(1+k), h k(k+1)/2 - |S|k log X + k l_I (last term >= -C, large only for outer I,
 where k is maximal), so Ups_I' - Ups_I <= (k-k')(|S|log X + 2) - h(k-k')(k+k'+1)/2 + C(1+k) <= C(1+k). If k' = k + j: Ups_I' - Ups_I <= h j(2k+j+1)/2 + C(k+j) + C
 <= C(1+k)(1+j)^2. QED. (Constants: C, c depend on eps_0, p, g, G, max|c_I|, not on M.)

## II.4 Section 4, Proposition 8 (Lemma 7 and (3.5) taken as given)

Setting. Induction over the visits that are not first visits. Let x_t be such a visit and assume that the earlier ones are exactly one visit in each I_c,
c in V = V(lambda,S), and that Prop. 8 was true for them. Let U be the set of leaves not visited before t (choose x_i' in E_i arbitrarily for i in U; x_i' = node for the others).
By induction the clusters of leaves in U are not of the form I_c, c in V, and lie in layers >= lambda-1 (>= lambda+1 if S = empty, lambda >= 1; >= lambda+2 if S is not empty).
v(z) := sum_{i in U} log|z-x_i'|. Up to an additive constant -log|w_t| = F + v =: F_t on K (F of Lemma 7), and Phi := F_t(x_t) = min_K F_t.
Fix c* in L_lambda \ S with Ups_{I_c*} = 0 (Lemma 5a), I* := I_c*, and put v# := v + y(lambda,S) + tau_{I*} - Phi. k_J := lambda(J) - lambda.
Constants C, C_1, ... below: independent of M (they depend on eps_0, theta, g, p, G, the outer family).

(4.a) Information at the leaves. J "free" := J is not a cluster I_c, c in V. By Lemma 7(a), (3.5), |tau_J - tau_{I*}| <= C_a + |k_J|/4 and l_J(c_J) = y + Ups_J:
  * i in J free, visited: take z_i in E_i with |z_i-x_i'| >= 0.9 theta delta_J; F_t(z_i) >= Phi gives v#(z_i) >= -Ups_J - C(1+|k_J|);
  * i in U, i in J: F_t >= Phi at x_i' gives v^{(i)}(x_i') + log delta_J + y + tau_{I*} - Phi >= -Ups_J - C(1+|k_J|)   (v^{(i)}: own term omitted);
  * the visit x_t in a visited leaf of I (|x_t-x_i'| <= 2.1 theta delta_I; Lemma 7(a) or (b)): v#(x_t) <= -(l_I(x_t) - y) - (tau_I - tau_{I*}) - log(1/theta) + C_a.    (V)

(4.b) **Lemma A (lower barrier).** Let U be non-empty, I a cluster with k := lambda(I)-lambda >= 0, b_I := sum_{lambda(I)<mu<M} log|P_mu|, and let FF be the set of
free clusters J with lambda(J) >= lambda-1. With suitable C_1, C_2:  v#(z) >= -Ups_I - (1+k)(C_1 b_I(z) + C_2) for z outside the discs B(c_J,R_J/2), J in FF.
In particular v# >= -Ups_I - C(1+k)(1+j)^2 for |z| <= rho_{lambda(I)+j} (and for |z| <= R_out+1 if lambda(I)+j >= M), z outside these discs; the same bound holds in
B(c_J,0.9R_J) outside the discs B(x_i',delta_J), i in U, i in J (j := (lambda(J)-lambda(I))^+).
Proof. For J in FF put j_J := (lambda(J)-lambda(I))^+. By (4.a) and Lemma 5(b) the lower bounds at the leaves of J are >= -Ups_I - C_3(1+k)(1+j_J)^2.
At the leaves of J (|z-c_J| about s_J) b_I >= c_4 j_J^2 - C_5. Choose C_1 with C_1c_4 >= 2C_3, then C_2 so large that with W := v# + Ups_I + (1+k)(C_1b_I+C_2)
the lower bounds of W at all leaves of all J in FF are >= (1+k)C_6; C_6 is as large as we like after C_1 has been fixed. (At i in U: bound for
W^{(i)}(x_i') + log delta_J.) W is harmonic outside the leaves of U and the sites of layers > lambda(I), all inside discs |z-c_J| <= 2s_J, J in FF, and W -> +infinity.
Let m := min of W outside the discs B(c_J,R_J/2) (J in FF), attained at z_0, |z_0-c_J| = R_J/2. Assume m < 0. Replace b_I near J by the harmonic function
b^J := b_I - log|(z-c_J)/s_J| if J is a main cluster of a layer > lambda(I), b^J := b_I otherwise; |b^J-b_I| <= C_a for |zeta| >= 3/4; W^J correspondingly.
On |z-c_J| = 0.9R_J: W^J >= m' := m - (1+k)C_1C_a. Let Y := B(c_J,0.9R_J) minus the discs B(x_i',delta_J), i in U, i in J; distances of these x_i' are >= 3.8 delta_J.
 (1) m_1 := min_Y W^J >= min(m', (1+k)C_6 - 2). For if m_1 is attained on |z-x_i'| = delta_J, then u := W^J - log(|z-x_i'|/delta_J) is harmonic in
 B(x_i',2.5 delta_J), u >= m_1 - log 2.5, u(x_i') >= (1+k)C_6; Harnack (ratio 0.4) gives log 2.5 >= (3/7)((1+k)C_6 - m_1 + log 2.5).
 (2) Harnack in Y along the curve gamma_J through the x_{J,l} (steps of size delta_J, bounded chains from the nearest leaf): W^J >= m_1 + c((1+k)C_6 - m_1 - 2) at the
 points of gamma_J with distance >= 1.5 delta_J from the x_i', i in U, and on the circles |z-x_i'| = 1.5 delta_J. This set encloses B(c_J,s_J/2), so its harmonic measure
 (in the part of B(c_J,0.9R_J) outside of it) is >= log(1.8)/log(1.8R_J/s_J) at z_0. Hence W^J(z_0) >= m_1 + c'((1+k)C_6 - m_1 - 2), c' = c'(eps_0) > 0.
As W^J(z_0) <= m + (1+k)C_1C_a, both cases of (1) give a contradiction if C_6 > 2C_1C_a/c' + C_1C_a + 3. So m >= 0; then (1) gives the bound inside. b_I <= C(1+j)^2 for |z| <= rho_{lambda(I)+j}. QED
(In (2) read "- C_a" for "- 2"; the numerical constant is irrelevant.)

(4.c) **Reduction inside the cluster of x_t.** Let x_t lie in I. Put H_I := v# + l_I - y(lambda,S) + tau_I - tau_{I*}, harmonic in B(c_I,R_I) off the x_i', i in U cap I.
(V) says H_I(x_t) <= -log(1/theta) + C_a. By (3.5) l_I varies by <= C(1+|k|)M^{-4} <= 1 on distances delta_I, so (4.a) gives H_I^{(i)}(x_i') + log delta_I >= -C_a for
i in U cap I. If H_I >= 0 on |z-c_I| = R_I/2, then as in (1) of Lemma A H_I >= -C_a in B(c_I,R_I/2) off the discs B(x_i',delta_I) (no U-leaves in I: minimum principle),
which contradicts (V) if log(1/theta) > 2C_a. Hence:   min of H_I over |z-c_I| = R_I/2 is < 0.   (R)      [theta is chosen here: small absolute.]

(4.d) **k_I := lambda(I)-lambda <= C_*.** Assume U non-empty, k := k_I >= 1 (then I is free). v# is subharmonic, so its mean over |z| = rho_mu increases with mu; by Lemma A
for I* (k = 0, Ups = 0) it is >= -C for mu = lambda. By Lemma A for I, psi := v# + Ups_I + C(1+k) >= 0 in rho_{lambda(I)-2} < |z| < rho_{lambda(I)+2} (or up to
|z| = R_out+1), outside the discs of FF, and its mean over |z| = rho_{lambda(I)} (rho_{M-1} for outer I) is >= Ups_I - C >= ck^2 - C(1+k) (Lemma 5b). Harnack in this region
(scale invariant, constant independent of M and k): psi >= c(ck^2 - C(1+k)) on |z-c_I| = R_I/2, so v# >= -Ups_I + c'k^2 - C(1+k) there and, since l_I >= y + Ups_I - C(1+k)
and |tau_I-tau_{I*}| <= C_a + k/4, H_I >= c'k^2 - C(1+k) > 0 for k > C_*. This contradicts (R). (If U is empty, v# is constant; this case is contained in (4.f).)

(4.e) **For every K_0 there is M_0 such that for M >= M_0 no leaf of a cluster J with lambda(J) <= lambda+K_0 is in U.** Let K_0 >= C_*, i in U, i in J, k_J <= K_0; n := #(U cap J) >= 1.
Lemma A (for I*): v# >= -C(K_0) =: -C' in |z| <= rho_{lambda+K_0+2} outside the discs of FF and in B(c_J,0.9R_J) off the discs B(x_l',delta_J), l in U.
v# = sum_{l in U cap J} log|z-x_l'| + e(z), e harmonic in B(c_J,R_J). On |z-c_J| = 0.9R_J: e >= -C' - n log(0.9R_J + 1.1s_J) =: -q. At x_i', by (4.a) and
Ups_J <= C(K_0): e(x_i') >= log(1/delta_J) - C' - (n-1)log(2.2 s_J). Harnack for e + q >= 0: e(c_J) + q >= c_H(log(R_J/delta_J) - C' + (n-1)log(R_J/(2.4s_J))), c_H absolute.
Mean of v# over |z-c_J| = 0.9R_J = n log(0.9R_J) + e(c_J) >= c_H log D_J - 2C' + c_H(n-1)log(1/(10 eps_0)) - n log(1+5 eps_0) >= 4c_H log M - C'' (eps_0 small, absolute).
Harnack for v# + C' >= 0 (region |z| < rho_{lambda+K_0+2}; constant depends on K_0, not on M): v# >= c(K_0)log M - C(K_0) on |z-c_I| = R_I/2 if I in FF (k_I <= C_* <= K_0), and
on |z| = rho_{lambda-2} and on |z-c_I'| = R_I', all I'. If I in FF: H_I > 0 on |z-c_I| = R_I/2 for large M, contradiction to (R). If I is not in FF, v# is harmonic in
B(c_I,R_I) (I = I_c, c in V) or in |z| < rho_{lambda-2}; the minimum principle gives v#(x_t) >= c(K_0) log M - C(K_0), but (V) gives v#(x_t) <= C. Contradiction. QED
(In (4.c) the variation of l_I is not needed: H_I contains l_I, and u = H_I - log(|z-x_i'|/delta_I) is harmonic near x_i' with u(x_i') >= -C_a.)

(4.f) **Conclusion.** Let K_0 be large, M >= M_0(K_0). By (4.e) v is harmonic in |z| < rho_{lambda+K_0} (U = empty if lambda+K_0 >= M). If U is not empty: Lemma A for I* and
the minimum principle give v# >= -C(1+K_0)^2 in |z| <= rho_{lambda+K_0-1}; by (V) and (4.d) v#(x_t) <= C, |x_t| <= rho_{lambda+C_*}. Harnack in the disc gives, with
eta := X^{-(K_0-1-C_*)}, |v#(z)-v#(x_t)| <= (((1+eta)/(1-eta))^2 - 1)(C(1+K_0)^2 + C) <= 1 for |z| <= rho_{lambda+C_*}, if K_0 >= K_0(p,g,G,...), not depending on M. If U is
empty, v# is constant. So all leaves of clusters with lambda(J) <= lambda+1 have been visited, and in both cases v#(x_t) >= v#(z*) - 1, where z* is the point z_i of (4.a) for
a leaf i of I*. As l_{I*}(c*) = y, (3.5) with k = 0 gives (4.a) in the sharp form v#(z*) >= -log(1/theta) - C_a. With (V):
     l_I(x_t) - y + tau_I - tau_{I*} <= C_a     (log(1/theta) cancels).
By (3.5) and |tau_I-tau_{I*}| <= C_a + |k|/4, k = k_I: Ups_I - (3/8)|k| <= C_a (I != I_0), resp. g + (3/4)|k| <= C_a (I = I_0). If I is not one of the I_c, c in L_lambda \ S,
Lemma 5(a) gives g/2 - 1 + (5/8)|k| <= C_a, which is false for g >= 2C_a + 4. [g is chosen here, absolute, C_a independent of theta, g.] So x_t lies in I_c,
c in L_lambda \ S, a cluster without a second node; the new state is (lambda, S + c), or (lambda+1, empty) if S + c = L_lambda. The induction runs until all pM main
clusters have their second node (there are infinitely many visits that are not first visits). **Proposition 8: PROVED**, given Lemma 7, (3.5).

Remarks. 1. The bound N <= e^{M/4} is not needed in this proof. 2. All constants (C, C_*, C_1, C_2, C_6, K_0, M_0) depend on eps_0, theta, g, p, G, the outer family
only; M_0 is chosen last. Nothing depends on M: Harnack constants are for regions of a bounded number of layers and the picture is invariant under z -> Xz.

## II.5 Section 5: Lemma 9 and Proposition 10 (given Lemma 7): PROVED as stated

**Lemma 9.** Omega := complement of the union of the B_I (with infinity), u_I(z) := harmonic measure of dB_I in Omega at z, omega_I = u_I(infinity).
(1) I in layer lambda: from the point r_lambda (centre of the corridor) there is a Harnack chain of bounded length inside rho_{lambda-1} < |z| < rho_lambda to a point at distance
s_I/10 from B_I, where u_I >= c. By z -> Xz the constants do not depend on lambda, M: u_I(r_lambda) >= c = c(p,G,eps_0). Same for I_0 with the point r_0/2.
(2) Corridor. For x in [r_0/2, 1] the disc B(x, x sin(alpha/2)) lies in Omega: a site r_mu e^{it}, alpha <= |t| <= pi, has distance >= x sin alpha from x, and >= r_mu/2 if
r_mu >= 2x; its clusters lie within r_mu/(60p) of it; sin alpha - sin(alpha/2) >= 1/(30p) as alpha = 2p^{-1/2}. I_0 is clear, outer clusters have |c_I| >= 2.
One Harnack step from x to x(1-alpha/8) costs an absolute factor; from 1 to r_lambda (or r_0/2) one needs <= (8/alpha)(M log X + 1) <= 4 P_0 M/sqrt p + C(p) steps.
So u_I(1) >= c exp(-C_a P_0 M/sqrt p). (3) u_I(infinity) >= c u_I(1), a chain in the fixed region |z| > X^{-1/2} outside the outer clusters. For outer I compare with the
fixed smaller domain |z| > 1 minus the outer clusters. As sum omega_I = 1: N <= N_0 + #clusters <= 2N_0 for large M and N_0 = M^4/min omega_I gives the bound for N. QED

**Proposition 10.** The visit x_n takes place in a state (M-1,S), S = L_{M-1} minus one site c*. By Prop. 8 all clusters with lambda(I) <= M, i.e. all, have been visited
completely; so N first and pM-1 other visits precede: n = N+pM-1 <= 2N. Now U is empty, F = -log|w_n| + const. Let Phi = min_K F = F(x_n), I* = I_{c*}.
A point z* of a leaf of I* with |z*-x_i'| >= 0.9 theta delta gives Phi <= y(M-1,S) + tau_{I*} + log(1/theta) + C_a (Lemma 7a, (3.5), Ups_{I*} = 0), y <= -2(M-1) + C.
For a leaf i of I_0 with node x_k: -log|w_n'(x_k)| + const = (F + log|z-x_k|)(x_k) >= l_{I_0}(x_k) + log delta_{I_0} + tau_{I_0} - C_a, and l_{I_0} = beta_{I_0} - Pi >= -C. Hence
 log(|w_n'(x_k)|/||w_n||_K) <= -2M + C + |tau_{I*}-tau_{I_0}| + log D_{I_0} + log(1/s_{I_0})
   <= -2M + M/4 + (C_a P_0 M/sqrt p + 5 log M) + M P_0/p + C <= -M   for p >= p_0 (C_aP_0/sqrt p + P_0/p <= 1/2), M >= M_0.
(D_{I_0} <= N; s_{I_0} = eps_0 X^{-M}.) This is the only place where log N << M is used. log n <= log(2N). QED
Consequence: exponent M/log n >= M/(C_aP_0M/sqrt p + 6 log M) -> sqrt p/(C_aP_0(g)) (M -> infinity), unbounded in p. Lambda_n >= ||w_n||/(diam K |w_n'(x_k)|) is clear.

## II.6 Section 7: limit argument PROVED; Lemma 13 PROVED (construction of the outer clusters below); Lemma 11 PROVED

**Existence of eta_{j+1} in (7.1).** Otherwise there are compact K_m -> K^{(j)} (Hausdorff) with Leja sequences violating the inequality. Pass to a subsequence such that the first
n_j+1 points converge to x_0,...,x_{n_j} in K^{(j)}. |w_t(x_t)| = max_{K^{(j)}}|w_t| for t <= n_j by uniform convergence of the polynomials, so (greedy continuation) this is the
beginning of a Leja sequence of K^{(j)}, and min_k|w'(x_k)| <= n_j^{-j}||w||; the limit of the violated inequality is min_k|w'(x_k)| >= 2n_j^{-j}||w||, and ||w|| > 0. Contradiction.
**Limit.** d_H(K^{(j)},K^{(j+1)}) <= eta_{j+1} <= eta_j/4: Cauchy, limit K, d_H(K^{(j)},K) <= (4/3)eta_{j+1} <= 2eta_{j+1}. By (7.1) every Leja sequence of K satisfies
min_{k<n_j}|w_{n_j}'(x_k)| <= 2n_j^{-j}||w_{n_j}||_K for all j >= 1; n_j >= j; given A, 2n_j^{-j} <= n_j^{-A} for j >= A+1, n_j >= 2. Lambda_n >= n^A/diam K follows.
**Uniform perfectness of K.** [0,1] has the constant 1/2. By Lemma 13(iii) K^{(j)} has the constant kappa_j >= min(1/2,kappa_a) prod_{i<=j}(1-eta_i) >= kappa_* := (7/8)min(1/2,kappa_a).
For z in K, 0 < r <= diam K take z_j in K^{(j)}, z_j -> z, r_j := min(r,diam K^{(j)}) -> r, z_j' in K^{(j)} with kappa_* r_j <= |z_j-z_j'| <= r_j; a limit point z' does it. QED

**Lemma 13.** Let gamma be the arcs of K'; eta <= (1/4)min diam gamma, eta <= diam K'. Choose p with 4 C_aP_0(g)A <= sqrt p (p >= p_0), a_0 in K', and rho_0 <= kappa' eta^2/40 (also
10 rho_0 <= (eta/2) diam K'). Let {a_nu} be a maximal rho_0-separated subset of K' \ B(a_0,3rho_0). In the coordinate (z-a_0)/rho_0 take as outer clusters
  centre (a_nu-a_0)/rho_0 + tau/10, tau in T_{G'}, radius s := eps_0 8^{-G'}/10,   T_{G'} the set T with G' digits, G' >= G large.
 * |c_I| >= 3 - 1/70 >= 2, s <= 1/(100p). (2.1): same nu: >= (6/7)s/eps_0; otherwise distances >= 1 - 1/35.
 * (2.0): same nu: sum_{i<=G'} 2^{G'-i} s/((6/70)8^{-i}) = (7/6)eps_0 4^{-G'} sum_i 4^i <= (14/9)eps_0; all others: <= 2 * 2^{G'} s * #{nu} = 4^{-G'}(eps_0/5)#{nu} <= 1/2, G' = G'(K',rho_0,p) large.
The family is finite and fixed before M -> infinity. K'' := a_0 + rho_0 K, K the set of Section 3 with this family and M large. It is a finite union of disjoint analytic arcs.
(i) d_H(K',K'') <= 5rho_0 <= eta (points of K'' lie within rho_0 of some a_nu or of a_0; points of K' within rho_0 of some a_nu or within 3rho_0 of a_0).
(ii) Prop. 10: the ratio |w_n'(x_k)|/||w_n|| of K'' is rho_0^{-1} times that of K: <= e^{-M}/rho_0 <= n^{-A}, since A log n <= A C_aP_0M/sqrt p + 6A log M <= M/4 + 6A log M; M large; n >= M^4 >= A.
(iii) r >= eta: for z in K'' take zz in K', |z-zz| <= 5rho_0, z_1 in K' with kappa' r_1 <= |zz-z_1| <= r_1, r_1 := (1-eta/2)r (<= diam K' because r <= diam K' + 10rho_0),
and z' in K'' with |z'-z_1| <= 5rho_0. 10rho_0 <= kappa' eta r/4 gives (1-eta)kappa' r <= |z-z'| <= r.
40rho_0 <= r <= eta: the arc of K' through zz is connected with diameter >= 4eta, so it contains z_1 with |zz-z_1| = 0.4r; z' within 5rho_0 of z_1: r/10 <= |z-z'| <= r.
r <= 40rho_0 (coordinate (z-a_0)/rho_0, r <= 40): this is the local statement (LU) below. It holds with a constant depending on eps_0, theta only. QED

**(LU) and Lemma 11.** Let p >= P_0 (so X <= 2), M large. For z in K and 0 < r <= 40 (for Lemma 11: r <= diam K) there is z' in K with kappa_a r <= |z-z'| <= r.
 Leaf scale: z in E_{I,l}; E is connected, diam E >= 1.9 theta delta_I: for r <= 0.9 theta delta_I it contains a point at distance exactly r. For 0.9 theta delta_I <= r <= 8 delta_I
   take the same leaf (ratio c theta).
 Cluster scale: consecutive leaves of I have distances in [3.9 delta_I, 7 delta_I] and the leaves run once around B(c_I,s_I/2), so for 8 delta_I <= r <= s_I there is a leaf at distance
   in [r/4,r] (go along the leaves until the distance first exceeds r/2 - ...; steps <= 7.1 delta_I); for s_I <= r <= 2s_I/eps_0 use r = s_I (ratio eps_0/8).
 Cantor scale: I = (c,tau), unit d = d(c) (d = 1 for the outer groups, G' digits). For every i <= G there is tau' first differing from tau in the i-th digit; cluster distance in
   d 8^{-i}[6/70, 8/70], corrections <= 2.2 s_I <= d 8^{-G}eps_0/4. So for 2s_I/eps_0 <= r <= d/8 there is z' with |z-z'| >= r/20, and for d/8 <= r <= C_a d ratio 1/(100 C_a).
   Outer groups: C_a = 40 suffices and (LU) is proved for them.
 Layer scale, C_a d(c) <= r <= r_lambda: neighbouring nodes satisfy |e^{it_{r+1}}-e^{it_r}| <= 2(pi/p)max q <= (6 pi/p) min(q(theta_r),q(theta_{r+1})) = C_a' min(d_r,d_{r+1}) (Lemma 3: q(x)/sin x
   decreases, sin(3a)/sin(a) <= 3). Go from c along the nodes (towards the farther end) until the distance exceeds r/(4(1+C_a')) for the first time, at the node c''; its predecessor c^ has
   distance <= r/(4(1+C_a')), and |c''-c^| <= C_a' d(c^) <= C_a' max(|c-c^|, d(c)) <= r/4: distance of c'' in [r/(4(1+C_a')), r/2]. The main cluster of c'' gives z'.
 Global scale, r >= r_lambda: the radii r_mu grow by factors X <= 2 up to r_{M-1} >= 1/2. If r <= 8r_lambda use the previous step. If r > 8 r_lambda take the largest mu <= M-1
   with r_mu <= r/2. Either r_mu >= r/4; then every point of layer mu has distance between r/4 - 1.1r/8 >= r/10 and r/2 + 1.1r/8 <= r from z. Or mu = M-1 and r/80 <= r_mu < r/4;
   then some point of layer M-1 (a nearly full circle) has distance between r_mu/2 >= r/160 and 2.2r_mu <= r from z.
 z in I_0: scales up to s_{I_0}/eps_0 = r_0 as above, then the global step with r_lambda replaced by r_0.
All ratios depend on eps_0 and theta only. This proves (LU) and Lemma 11. QED

## II.7 Section 3: assertions on w, (3.1)-(3.4), Lemma 6: PROVED as stated

**(3.1).** B(c_I,2R_I) contains no other cluster disc. Reflection g(1/conj zeta) = -g(zeta) gives the expansion; the coefficient of log is omega_I (flux). On |zeta| = r:
g = omega_I log r + sum Re(a_k(r^k-r^{-k})e^{ik phi}), g >= 0, so |a_k|(r^k-r^{-k}) <= 2 omega_I log r; r -> Lambda_1. Then |g/omega_I - log|zeta|| <= 4 log Lambda_1 sum_k Lambda_1^{-k}(|zeta|^k+|zeta|^{-k}),
which is <= C_a eps_0 log(1/eps_0) on [3/4,2]; for Lambda_1/32 <= |zeta| <= Lambda_1/16 g/omega_I >= log(Lambda_1/32) - 0.3 log Lambda_1 >= 1 if eps_0 <= 1/2000.
**Lemma 6.** g is harmonic for |zeta_I| > 1/Lambda_1 (all I). Replace it in |zeta_I| < 1/2 by the harmonic extension of its values on |zeta_I| = 1/2. The new function is, up to a constant,
the potential of a measure nu on these circles with density (omega_I + sum_k 2k 2^k Re(a_k e^{ik phi})) dphi/2pi >= omega_I/2 dphi/2pi on the circle of I, nu(circle I) = omega_I:
 g(z) = int log|z-xi| dnu(xi) - gamma_0 for |zeta_I| >= 1/2 (all I).
Divide the circle of I into D_I arcs of equal nu-mass (length <= C_a s_I/D_I) and take one zero xi_{I,l} in each. For |zeta_J| >= 3/4 (all J), |z| <= R_out:
 |sum_l log|z-xi_{I,l}| - (D_I/omega_I) int_I log|z-xi| dnu| <= C_a s_I/|z-c_I| <= C_a,  0 <= D_I - N_0 omega_I < 1,  |mean of log|z-xi| over the circle of I| <= CM.
With <= CM clusters: Q := e^{q} prod (z-xi_{I,l}) satisfies |log|Q| - N_0 g - N_0 gamma_0 - q| <= E := CM^2 (>= 1); take q = -N_0 gamma_0 - 2E. QED
**w.** |log|h_I|| <= CM^2: |beta_I| <= CM^2 and each factor contributes <= C. The formulas for L_I, K_I, (3.2) are Cauchy's formula; one of the two circles has distance >= Lambda_1 s_I/64 from z,
|K_I| <= 4 e^{CM^2 - M^4/2}, so |KK| <= e^{-M^3}. |zeta| <= 3/4: |Q| <= e^{-M^4/5} << |h_I| (maximum principle from |zeta| = 3/4), w != 0. If |z-c_I| >= Lambda_1 s_I/32 for all I:
g >= min_I omega_I by the minimum principle, so log|Q| >= M^4 - 3E >= M^4/2 for |z| <= R_out, and for |z| >= R_out since log|Q| is harmonic there and -> infinity; |h_I| <= e^{CM^2}: w != 0.
In 1/2 < |zeta| < R_I/s_I Q has winding number D_I and no zeros: Q = Phi_I^{D_I}. For |zeta| < Lambda_1/32 take Gamma_I = {|zeta| = Lambda_1/16}; KK is analytic there, (1+KK)/h_I has an
analytic D_I-th root: (3.3). log|Xi_I| = (N_0 g + O(CM^2))/D_I, D_I = N_0 omega_I(1+O(M^{-4})), D_I >= M^4: |log|Xi_I/zeta|| <= 2 eps_1 on [3/4,2], M large. f := log(Xi_I/zeta) is single valued,
|f'| <= C_a eps_1 on [0.8,1.9]; Xi_I = e^{i phi_0} zeta (1+O(C_a eps_1)) and Xi_I - e^{i phi_0}zeta has derivative O(C_a eps_1); any two points of the annulus are joined in it by a path of length <= C_a|zeta-zeta'|:
(3.4), univalence; the image by the argument principle. For 2 <= |zeta| < Lambda_1/32 g >= omega_I/2 (minimum principle), so |Xi_I| > 1. So the zeros of w are exactly the N = sum D_I = deg w simple zeros
x_{I,l}. The leaves: diam in 2 theta delta_I(1+O(C_a eps_1)), |x_i-x_i'| >= (1-C_a eps_1) s_I 2 sin(pi|l-l'|/D_I) >= 3.9 delta_I |l-l'|. QED (order: eps_0 small absolute, then M large.)

## II.8 (3.5) and Lemma 7: PROVED as stated

**(3.5).** Write D f := f(z) - f(c_I), m := lambda(I), k = m - lambda. From the definitions
 l_I(z)-l_I(c_I) = sum_{lambda<l'<m} D log|P_l'| + D log|v_S| (k > 0);  = -D log|u_S| (k = 0);  = -sum_{m<=l'<lambda} D log|P_l'| - D log|u_S| (k < 0),
own site omitted for visited main clusters. In B(c_I,R_I/2) each term is <= C and for l' > m it is <= C X^{-(l'-m)}: first claim. Let |z-c_I| <= 2s_I, I in a layer 0 <= m < M.
|D log|1-z/c'|| <= 2s_I/(|c_I-c'|-2s_I): for the site of I itself (tau != 0) <= 3eps_0; for the other sites of layer m <= C_a 8^{-G}; for sites of layer l' <= C_a 8^{-G} p r_m/max(r_m,r_l')
(distance >= max(r)/(2p)). Sum: <= C_a + C(p)8^{-G} + k^+ C_a p^2 8^{-G} <= C_a + k^+/8 for G >= G_1(p). Outer I: |c'-z| >= 0.9, s_I <= 1/(100p): <= 0.03 per layer. For I_0:
l_{I_0}(z) = beta_{I_0} - Pi(z) >= [g + C_1(p) + y + Pi(0) + |k|] - C_1(p), Pi(0) = 0. QED
**Lemma 7.** Let i = (I,l), z in B(x_i,delta_I), xi = Xi_I(z).
 (1) xi = e^{2 pi i l/D_I}(1+eta), |eta| = (1+O(C_a eps_1))|z-x_i|/s_I <= 1.1/D_I; so |xi^{D_I}-1| = |z-x_i|/delta_I up to absolute factors, and by (3.3)
     -log|w(z)| = -log|h_I(z)| - log|z-x_i| + log delta_I + O(C_a). The term i of the second sum turns -log|z-x_i| into -log|z-x_i'|.
 (2) Other leaves l' of I. This sum is only conditionally small; radial leaves are essential. log((Xi_I(z)-Xi_I(x))/(z-x)) is analytic in (z,x), real part up to log s_I O(C_a eps_1), so replacing
     x_{l'}, x_{l'}' by their images costs sum <= D_I C_a eps_1 theta/D_I. With image points e^{i phi'}, rho e^{i phi'}, |rho-1| <= theta/D_I, psi = arg xi - phi', |psi| >= c|l-l'|/D_I:
     |d/drho log|xi - rho e^{i phi'}|| = | |xi|cos psi - rho | / | |xi|e^{i psi}-rho |^2 <= C_a(psi^2 + 1/D_I)/psi^2 <= C_a(1 + D_I/|l-l'|^2). Times theta/D_I, summed over l': <= C_a.
 (3) Leaves of J != I: T_J(z) := sum_{i' in J} log(|z-x_i'|/|z-x_i''|) (x'' the moved points), |T_J(z)| <= C_a theta s_J/|z-c_J|. Outer J: total <= C_a by (2.0). Layer m of I and I_0: <= C_a
     (same site <= C_a eps_0, others <= C_a p 4^{-G}). Layers mu < m: <= C(p)4^{-G} sum X^{-(m-mu)} <= 1. Layers mu > m: T^{(mu)}(z) = t_mu + O(C(p)4^{-G}X^{-(mu-m)}), t_mu := T^{(mu)}(0),
     |t_mu| <= C_a theta 4^{-G} <= 1/8.
 (4) sum_{c in V} log(|c|/|z-y_c|) = -Pi(z) + sum_c log(|z-c|/|z-y_c|), |y_c-c| <= 1.1 s_{I_c}. For I != I_c the terms are treated as in (3): <= C_a from the own layer and the layers
     mu < m, and t'_mu + O(C(p)8^{-G}X^{-(mu-m)}) from mu > m, t'_mu := sum_{c in V cap L_mu} log(|c|/|y_c|), |t'_mu| <= 1/8. If I = I_c, c in V: |z-y_c| <= 3s_I, so that term is >= log(|c|/(3s_I)).
Put tau_I := sum_{mu > lambda(I)} (t_mu + t'_mu): |tau_I-tau_I'| <= |lambda(I)-lambda(I')|/4. Adding (1)-(4) gives (a), and (b) in the case I = I_c. C_a does not depend on theta, g, p, G, M, outer
family, because the p-dependent sums are made <= 1 by G >= G_1(p) and the outer sums by (2.0). QED

## II.9 Summary of stage 2

**Order of the constants.** (1) eps_0: small absolute (Lambda_1 = 1/(2 eps_0) >= 1000, C_a eps_1 small, (4.e)); then the constants C_a (depend on eps_0 only) are fixed.
(2) theta: log(1/theta) > 2C_a + C ((4.c)); it cancels in (4.f). (3) g >= 2C_a + 4 ((4.f)), g >= 10. (4) P_0 = P_0(g) = (24e^g)^{1/c_3} (Lemma 4), absolute.
(5) p even, p >= p_0(P_0,C_a) (Prop. 10) and sqrt p >= 4C_aP_0A for the exponent A. (6) G >= G_0(p), G_1(p) (Lemma 5a, (3.5), Lemma 7). (7) rho_0(K',eta), G' and the outer family
(finite; may depend on p, K', eta, A). (8) C, c, C_1, C_2, C_6, C_*, K_0 (Section 4), depending on (1)-(7) only. (9) M >= M_0, last. In Section 4 nothing depends on M: Lemma 5, (3.5), the Harnack constants
(regions of a bounded number of layers, invariance under z -> Xz) and Lemma A are uniform in M; M enters only through D_I >= M^4 (good for us) in (4.e).

**Changes and remarks (no statement had to be weakened).**
 1. Lemma 2 is used (and proved) for all t >= d, otherwise Lemma 4 would need p >= P_0. 2. Lemma 3(c) needs only b >= 1/2. 3. The bound N <= e^{M/4} is not needed for Prop. 8,
 only log N <= M/4 (or so) in Prop. 10. 4. In Lemma 13 the outer clusters must be arranged in Cantor groups (T with G' digits): single small discs along a net of K' would violate either (2.0) or the
 absolute constant kappa_a. 5. Radial leaves are essential in Lemma 7 (step 2); tangential shifts of the nodes would give an error of size theta log D_I.

**Theorem 12: PROVED** (Prop. 8 + Prop. 10 + Lemma 13 + limit argument). Exponent for given p: about sqrt p/(C_aP_0), with the same kappa_a for all p.

**Numerical sanity check (not part of the proof; folder n162_U_blind_reconstruction_1_code).** (a) Lemma 3(b),(c) to machine precision, Lemma 4 for p = 8,...,200 and about 600 subsets each: the worst S is
"all but one", the gain is about log(0.61 P_0). (b) Toy model of Section 3/4 with main clusters and central cluster only, p = 8, X = 2.5, theta = 0.01, level step 1 instead of 2, leaves computed from
the equation for the zeros of w, exact Leja sequences: M = 3 (N = 6829, two starting points), M = 4 (N = 20843). In all runs the first pM visits that are not first visits go to the main clusters, exactly one
in each, layer after layer 0,1,...,M-1, and n = N+pM-1, as Prop. 8 and Prop. 10 say; unvisited leaves at the first second visits lie outside and disappear in time.

**Second reading (own proof checked line by line; small supplements).**
 * r_l/p^2 <= d(c) <= r_l/p: d_r = sin theta_r/(p sin s_r) >= sin(pi/(2p))/p >= 1/p^2 and Lemma 3(c).
 * C_1(p) <= 4p eps_0 X/(X-1) = 4p^2 eps_0(1/P_0+1/p) <= 8p^2 eps_0.
 * Lemma A: the discs of visited main clusters are not removed; v and b_I are harmonic there (their sites lie in layers <= lambda <= lambda(I)), so the minimum principle covers them.
 * (4.c)-(R) is valid for every cluster I that contains x_t (free: Lemma 7(a); I = I_c, c in V: Lemma 7(b), no leaf of U in I).
 * (4.f): if lambda(I) = M then M <= lambda + C_* < lambda + K_0, so U is empty by (4.e).
 * Lemma 9(2): sin alpha - sin(alpha/2) = 2cos(3 alpha/4)sin(alpha/4) >= 0.35 alpha = 0.7 p^{-1/2}.
 * Lemma 7(3): outer clusters enter with |z-c_J| >= (1-2eps_0)|c_I-c_J|, so (2.0), a condition at the centres, suffices.
 * Decisive points, each derived above independently: (i) Lemma 4 for every S follows from the identity d_c|P'(c)| = b^{p-1} together with p alpha^2 <= 4 (the corridor costs only a bounded factor);
   (ii) one layer costs exp(C P_0/sqrt p) in n, because the corridor has width about p^{-1/2} and the layer has thickness P_0/p; (iii) D_I >= M^4 forces all leaves in the next K_0 layers to be visited
   before a second visit, uniformly in M ((4.e)); (iv) the levels of all clusters are prescribed exactly by the zeros of w (Section 3), Lemma 7 shows that moving the nodes inside the leaves changes them
   by an absolute constant only.
Not checked: novelty, credit, optimal constants. No file named as forbidden was opened; no literature beyond standard facts (Harnack, Bernstein-Walsh, Hadamard, Chebyshev polynomials) was used.
Finished: Wed Dec 30 10:31:06 AM PST 2026
