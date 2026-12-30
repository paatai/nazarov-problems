Curated by Paata Ivanisvili

# Problem N162 (Andrievskii-Nazarov), constructor B: polynomial growth of the Lebesgue constants of Leja sequences for all polygons, including re-entrant corners

Folder leja-general-3. Written Tue Dec 29, 7:20 PM PT - Wed Dec 30, 2026 (times in log_B.md).

**STATUS: PROVED by the constructor for finite disjoint unions of polygons and polygonal arcs with ARBITRARY corners (Theorem 9). PARTIAL for the general question. No independent audit yet.**

## 1. Claims

> **Theorem 9.** Let Gamma be a finite union of pairwise disjoint simple closed polygons and simple polygonal arcs such that every point of Gamma lies on the boundary of the unbounded component of its complement. The angles
> at the corners are arbitrary in (0,2pi); re-entrant corners are allowed. Let K be compact with a Hoelder continuous Green function (for instance uniformly perfect), 0 < tau <= 1, and let (x_j) be a tau-Leja sequence of K
> with all points on Gamma. Then there is C = C(K,Gamma,tau) with
>     Lambda_n <= C n^C   and   |w_n'(x_k)| >= n^{-C} ||w_n||_K   for all 0 <= k < n, n >= 2.
>
> In particular this holds for all tau-Leja sequences on the outer boundary of K if the outer boundary is Gamma or a uniformly perfect subset of Gamma, for instance for every polygon (L-shape), every polygonal arc.

The case of convex polygons and polygonal arcs was known in the project; **new: closed polygons with re-entrant corners**, which the paper of the project lists as the simplest open case. The method is new: the reference measures
are the hitting distributions of one explicit Markov process on Gamma.

The letter T and other branch points, general quasicircles, and general uniformly perfect sets are NOT proved here (Section 7).

## 2. Ledger

| Nr. | Claim | Tag |
|---|---|---|
| 1 | Theorem 9 (polygons with arbitrary corners, polygonal arcs, disjoint unions) | [proved, constructor only] |
| 2 | Lemmas 13-17: the generator A with A log|X-.| <= -slack for all X on Gamma, positive jump kernel | [proved, constructor only]; positivity and uniformity also [numerical] |
| 3 | Point-charge harmonic measure with centres (Lemmas 1-3), exact jump identity, record chain, pair identity (Lemmas 4-6), for all K | [proved]; identities checked numerically |
| 4 | Energy identity for the start at infinity (Lemma 7) and ||w_N|| <= exp(C log^2 N) cap^N for all uniformly perfect K (Corollary 8; the bound was known) | [proved] |
| 5 | Growth of arbitrary separated orders on T, Y, crosses, 6-star at most like log (annealing) | [numerical, lower bounds for the maximum only] |
| 6 | Polynomial growth for T, stars, quasicircles, sets with doubling equilibrium measure, all uniformly perfect sets | [open]; attempts in Section 7 |
| 7 | Counterexample by nested circles | [failed]: the reduced model is not realisable in the plane |

## 3. Notation used in the proof of Theorem 9

K is compact, cap K > 0; w_m = prod_{j<m}(z - x_j); M_m = log max_K |w_m|; g_K is the Green function of the unbounded component of the complement of K with pole at infinity (0 elsewhere);
    h_m = M_m + m g_K - log|w_m| >= 0  on C.
The sequence is tau-Leja iff h_m(x_m) <= ell := log(1/tau) for all m >= 1. For j < N
    D(j,N) = M_N - M_j - sum_{j<i<N} log|x_j - x_i|.
Up to ell, log|w_N'(x_j)| = M_N - D(j,N), so |w_N(z)/((z-x_j) w_N'(x_j))| <= e^{D(j,N)+ell}/|z-x_j| on K, and by the maximum principle and the Hoelder continuity of g_K
(Bernstein's inequality) D(j,N) <= C log N for all j < N implies Theorem 9 (this standard step is Section 2 of the paper of the project).

## 4. Proof of Theorem 9 (the numbering of the lemmas starts with 9; Lemmas 1-8 are in Section 5)

### 4.1 Statement

**Setting.** Gamma is a finite union of pairwise disjoint sets, each of them a simple closed polygon or a simple polygonal arc, and every point of Gamma lies on the boundary of the
unbounded component Omega of C \ Gamma. The corners may have any angles in (0,2pi) (no cusps); in particular re-entrant corners are allowed. V is the set of the vertices (corners and end points).

**Theorem 9.** Let K be a compact set whose Green function g_K is Hoelder continuous (for instance K uniformly perfect), 0 < tau <= 1, and let (x_j) be a tau-Leja sequence of K with all x_j in Gamma.
Then there is a constant C = C(K,Gamma,tau) with D(j,N) <= C log N for all 0 <= j < N, N >= 2. Consequently Lambda_N <= C N^C and |w_N'(x_j)| >= N^{-C} ||w_N||_K.

This applies to every K whose outer boundary is Gamma or a uniformly perfect subset of Gamma, if the nodes lie on the outer boundary (automatic for tau = 1 up to the choice of the maximum
point in K): L-shaped polygons, all non-convex polygons, all polygonal arcs, finite disjoint unions. *Remark (x_0 not on Gamma).* If only x_0 is in K \ Gamma, the theorem holds, too: for j >= 1 the node x_0 is not used in the proof,
and for j = 0 one starts the process below at a random point with the law omega_y, the harmonic measure at y = x_0 of the complement of Gamma; this changes the mean of f_X by - g(y) or 0 for X in Gamma, and the
logarithms in Lemmas 20 and 24 are integrable with respect to omega_y.

We may assume diam Gamma <= 1. By the standard separation lemma (Hoelder continuity of g_K) |x_i-x_k| >= delta := c N^{-A} for 0 <= i < k <= N. So it suffices to prove
D(j,N) <= C log(1/delta). C, c denote positive constants that depend only on Gamma and ell; A ~ B means c A <= B <= C A.

### 4.2 Reduction to a Markov process

Let Z be a strong Markov process on Gamma that hits every point of a set E_N (below) in finite time almost surely. Let y in Gamma be the starting point, y not a node x_i, i > j.
Let I be a set of indices in (j,N], N' = max I; for i in (j,N'] let E_i = {x_m : m in I, m >= i}, T_i = inf{s : Z_s in E_i} and pi_i = law of Z_{T_i}.

**Lemma 10.** Put f_X(z) = log|z-X|, p_i = P_y(Z_{T_i} = x_i) for i in I (p_i = 0 otherwise) and cost_i = E_y f_{x_i}(Z_{T_{i+1}}) - f_{x_i}(y) for j < i < N'. Then
    M_{N'} - M_{j+1} - sum_{j<i<N'} log|y-x_i|  <=  ell + sum_{j<i<N'} ( cost_i + ell p_i ).

*Proof.* E_{i+1} is a subset of E_i, so T_i <= T_{i+1}, and T_i < T_{i+1} only if Z_{T_i} = x_i. Hence pi_{i+1} >= pi_i - p_i delta_{x_i}. Let H_i = int h_i dpi_i >= 0 (all points of E_i are in K).
From h_{i+1} = h_i + M_{i+1} - M_i - f_{x_i} on K we get
H_{i+1} - H_i = int h_i d(pi_{i+1}-pi_i) + M_{i+1} - M_i - int f_{x_i} dpi_{i+1} >= - ell p_i + M_{i+1} - M_i - cost_i - log|y-x_i|, because h_i >= 0 on K and h_i(x_i) <= ell.
Sum over i; H_{N'} = h_{N'}(x_{N'}) <= ell and H_{j+1} >= 0. QED

**Choice of y and I.** A node is called exceptional if its distance to V is < delta/2. Since the nodes are delta-separated, there are at most |V| exceptional nodes. I is the set of all i in (j,N] such that x_i is not exceptional.
We choose y in Gamma with |y-x_j| <= delta/4 and dist(y,V) >= c_0 delta, where c_0 = c_0(Gamma) <= 1/8; then |y-x_i| >= delta/2 for i > j. Put delta_1 = c_0 delta/8. Then dist(y,V) >= 8 delta_1 and dist(x_i,V) >= 8 delta_1
for i in I.

**Lemma 11.** D(j,N) <= sum_{i in I, i < N'} (cost_i + ell p_i)^+ + C log(1/delta).

*Proof.* D(j,N) = D(j,N') + sum_{N' <= i < N} (M_{i+1}-M_i - log|x_j-x_i|) and M_{i+1} - M_i <= log diam K; there are at most |V|+1 terms, each <= C log(1/delta) (if I is empty the claim is trivial).
M_{j+1} - M_j <= C. Next, sum_{j<i<N'} (log|y-x_i| - log|x_j-x_i|) <= sum_i |y-x_j|/|x_j-x_i| <= C log(1/delta), because Gamma contains at most C t/delta nodes at distance <= t from x_j (t >= delta).
For an exceptional node cost_i <= log diam Gamma - log|y-x_i| <= C log(1/delta) and p_i = 0. Now use Lemma 10. QED

So Theorem 9 follows from

**Proposition 12.** There is a process Z as above such that sum_{i in I, i<N'} (cost_i + ell p_i)^+ <= C log(1/delta).

### 4.3 The kernel of the trace of Brownian motion

Every z in Gamma \ V has two sides; each side faces a component D of the complement of Gamma in the sphere (D = Omega, or the interior W of one of the polygons). For a bounded Borel function f
on Gamma let Hf be its harmonic extension to all components (bounded at infinity). If f is C^2 near z, let A_0 f(z) be the sum of the two normal derivatives of Hf at z, each directed into the
domain. Then
    A_0 f(z) = pv int_Gamma (f(w)-f(z)) P(z,w) dw,   P(z,w) = sum (1/2pi) d_n d_n' G_D(z,w) > 0,                       (4.1)
where dw is arclength, the sum is over all pairs of sides of z and w that face the same component D, and G_D is the Green function of D (pole -log). P is symmetric. For a half-plane one
term is 1/(pi |z-w|^2). Let mu be the equilibrium measure of Gamma, g = g_Gamma and mu' its density: 2 pi mu'(z) = sum of d_n g(z) over the sides that face Omega. mu' > 0 on Gamma \ V.

**Lemma 13.** (a) For X in Gamma and z in Gamma \ V, z != X:  A_0 f_X(z) = - 2 pi mu'(z).
(b) Let R be the restriction to Gamma of a C^2 function defined near Gamma, and psi = (1/2pi) A_0 R. Then psi is integrable, int psi dw = 0, and int f_X psi dw = R(X) - int R dmu for X in Gamma.
(c) Let 0 < r < dist(z, Gamma \ e) (e the edge of z), Gamma' = Gamma \ B(z,r), let f be continuous on Gamma and C^2 near the segment J = Gamma n B(z,r), and omega the harmonic measure of the complement
of Gamma' at z. Then int f domega - f(z) = (1/2pi) int_J g_{Gamma'}(z,s) A_0 f(s) ds, where g_{Gamma'}(.,.) is the Green function of the complement of Gamma'.

*Proof.* (a) In a bounded component Hf_X(w) = log|w-X|, in Omega Hf_X(w) = log|w-X| - g(w). The normal derivatives of the smooth function log|.-X| on the two sides of z cancel.
(b) u = HR is continuous on the sphere and harmonic off Gamma, and its distributional Laplacian is 2 pi psi dw (the gradient of u is O(|w-v|^{kappa-1} + 1) near a vertex v, see Lemma 14, so vertices carry no mass and
psi is integrable). u is bounded at infinity, so int psi = 0, and u - int log|.-w| psi(w) dw is a bounded harmonic function on C, i.e. the constant u(infinity) = int R dmu.
(c) Let h be the harmonic extension of f|Gamma' to the complement of Gamma'. h - Hf vanishes on Gamma' and its Laplacian is - A_0 f ds on J. Hence (h-Hf)(z) = (1/2pi) int_J g_{Gamma'}(z,s) A_0 f(s) ds. QED

**Sectors.** Fix r_0 > 0 such that for v in V the set B(v,8r_0) n Gamma consists of one or two radii, and the discs B(v,8r_0) are disjoint. The components S of B(v,8r_0) \ Gamma are sectors; let alpha_S be the angle and
kappa_S = pi/alpha_S. At a corner there are two sectors, alpha_1 + alpha_2 = 2pi, and each of the two rays borders both of them; so min kappa_S <= 1. At an end point there is one sector, alpha = 2pi, kappa = 1/2.
Let kappa_min >= 1/2 and kappa_max be the extreme values over all sectors. For z in Gamma \ V let d(z) = dist(z,V). For a side sigma of z put m_sigma(z) = |z-v|^{kappa_S - 1} if |z-v| < r_0 and sigma faces the sector S at v,
and m_sigma(z) = 1 if d(z) >= r_0.

**Lemma 14.** (a) Let u > 0 be harmonic in S n B(v,r), r <= 8r_0, with boundary values 0 on the radii. There is A > 0 with d_n u(X) ~ A |X-v|^{kappa_S-1} for all X on the two radii with |X-v| <= r/2.
(b) If z is on Gamma and u > 0 is harmonic in a half-disc D n B(z,r) with diameter in Gamma and u = 0 there, then d_n u(z') ~ d_n u(z) for |z'-z| <= r/2, and |(d/ds)^k d_n u(z)| <= C_k r^{-k} d_n u(z).
(c) If z, w are in B(v,2r_0) and a = |z-v|, b = |w-v|, then P(z,w) ~ sum_S (ab)^{kappa_S-1}/|a^{kappa_S} - b^{kappa_S}|^2 for z, w on the same ray, and the same with + in the denominator for different rays.
(d) If z, w are not in a common disc B(v,2r_0) and |z-w| >= c d(z) + c d(w), then P(z,w) ~ sum m_sigma(z) m_sigma'(w) over the pairs of sides that face the same component.
(e) 2 pi mu'(z) ~ sum of m_sigma(z) over the sides facing Omega.
(f) |P(z,w) - 2/(pi|z-w|^2)| <= C d(z)^{-2} if |w-z| <= c_G d(z), where c_G > 0 is such that Gamma n B(z,2c_G d(z)) lies in the edge of z for all z.

*Proof.* (a) zeta = (w-v)^{kappa_S} maps the sector onto a half-disc; there apply (b), which follows from the Poisson formula of a half-disc. (c) Each of the Green functions G_D satisfies G_{S'} <= G_D, S' = S n B(v,8r_0),
which gives the lower bound with the explicit kernel of S'; for the upper bound P_D(z,w) = P_{S'}(z,w) + int_{arc} P_D(xi,w) domega^{S'}_z-density, and by (a) (in both variables, total harmonic measure <= 1) the second term is
<= C (ab)^{kappa_S-1}, which is <= C times the sector kernel. (In case of an arc, pairs of sides that face different sectors at v but the same component add at most C a^{kappa_1-1} b^{kappa_2-1}, which is also dominated by the sum.)
(d),(e) apply (a) in both variables; the constants A are bounded above and below by Harnack's inequality and compactness. (f) reflection. QED

### 4.4 The compensating kernel psi_z

Fix p > max(2, kappa_max). For z in Gamma \ V let d = d(z), tau the unit tangent at z, Gamma(z) the component of Gamma that contains z, and
    q_z(X) = Re( tau^2/(X-z)^2 ),    S_z(X) = d^{p-2} (d^2+|X-z|^2)^{-p/2} on Gamma(z),  S_z = d^{p-2} on Gamma \ Gamma(z).
Note that (d/ds)^2 log|z+s tau - X| at s = 0 equals - q_z(X), and q_z(X) = |X-z|^{-2} if X is on the line of the edge of z. Let c_* < c_G/8 be small, chi_0 a smooth function, chi_0(r) = 0 for r <= c_*/2,
chi_0 = 1 for r >= c_*, 0 <= chi_0' <= 3/c_*, and chi_z(X) = chi_0(|X-z|/d). Put
    R_z = chi_z (q_z - c_1 S_z) - a_z d^{-2} (1-chi_z),    a_z defined by int R_z dmu = 0,    psi_z = (1/2pi) A_0 R_z.

**Lemma 15.** If c_* and then c_1 are small enough (depending on Gamma), then for all z in Gamma \ V:
(i) 1/(2c_*^2) <= a_z <= 5/c_*^2;  (ii) int f_X psi_z dw = R_z(X) for X in Gamma, int psi_z = 0;  (iii) psi_z(w) >= c d^{-3} for |w-z| <= c_* d/4;  (iv) |psi_z(w)| <= (C_1/d) P(z,w) for w != z.

**Lemma 16.** int S_z dmu <= C mu'(z)/d, and |A_0[chi_z S_z](w)| <= (C/d) P(z,w) for |w-z| >= 2c_* d.

*Proof of Lemma 15 from Lemma 16.* (ii) is Lemma 13(b). For a function phi that is C^2 on the segment |t| <= c_* d put L[phi] = int log|t| (d/dt)^2[(1-chi_0(|t|/d)) phi(t)] dt.
Integration by parts gives L[1] = m_0/d, m_0 = 2 int chi_0'(r) dr/r in [2/c_*, 4/c_*]; L[t] = 0; L[t^2 e(t)] = - int (1-chi_0) e dt. So by Taylor's formula
    |L[phi] - (m_0/d) phi(0)| <= 2 c_* d sup|phi''|.                                                               (4.2)
*An identity.* For zeta = z + s tau, |s| small, int log|X-zeta| dmu(X) = log cap Gamma. Split mu = (1-chi_z)mu + chi_z mu (z fixed in chi_z) and differentiate twice at s = 0; in the first part we move the derivatives to the
density. We get
    int chi_z q_z dmu = L[mu'(z+t tau)].                                                                            (4.3)
In the same way, for w' in a component D and zeta as above, int log|X-zeta| domega_{w'}(X) = log|w'-zeta| (- g(w') if D = Omega), hence H[chi_z q_z](w') = q_z(w') + L[density of omega_{w'} at z+t tau]. Now let
w' tend to a point w of Gamma, |w-z| >= 2c_* d, take the normal derivatives on both sides and add: those of the smooth function q_z cancel, so
    A_0[chi_z q_z](w) = L[P(w,z+t tau)].                                                                            (4.4)
(i) By Lemma 14(b) with r = c_G d, |(mu')''| <= C d^{-2} mu'(z) near z, so (4.2), (4.3) give int chi_z q_z dmu = (mu'(z)/d)(m_0 + O(c_*)). Moreover int (1-chi_z) dmu =
d mu'(z) m_1 (1+O(c_*^2)), m_1 = 2 int (1-chi_0) dr in [c_*,2c_*]. With Lemma 16, a_z = (m_0/m_1)(1+O(c_*^2)) + O(c_1/c_*), and m_0/m_1 is in [1/c_*^2, 4/c_*^2]. Choose first c_*, then c_1.
(iii) If X is not on the edge of z, |X-z| >= c_G d and q_z(X) >= -1/(c_G d)^2 >= - a_z/(4d^2) for c_* small; on the edge q_z > 0; and c_1 S_z <= c_1 d^{-2} <= a_z/(4d^2). So R_z + a_z d^{-2} = chi_z(q_z + a_z d^{-2} - c_1 S_z)
>= chi_z a_z/(2d^2) >= 0 on Gamma, and it vanishes for |X-z| <= c_* d/2. For |w-z| <= c_* d/4, psi_z(w) = (1/2pi) int (R_z(X)+a_z d^{-2}) P(w,X) dX >= (a_z/(4 pi d^2)) int chi_z P(w,X) dX >= c d^{-3}.
(iv) For |w-z| >= 2c_* d: by (4.4), (4.2) and Lemma 14(b) (u = P(w,.) near z, r = c_* d) |A_0[chi_z q_z](w)| <= (C/d)P(w,z); A_0[1-chi_z](w) = int (1-chi_z(X)) P(w,X) dX <= C d P(w,z); and Lemma 16. For |w-z| <= 2c_* d:
|R_z| <= C d^{-2} and R_z has C^2-norm of the same size at the scale d near w, hence |psi_z(w)| <= C d^{-3}, while P(z,w) >= c d^{-2}. QED

*Proof of Lemma 16.* Let v be the vertex nearest to z. If X is on Gamma(z) and x = |X-v|, then S_z(X) <= C d^{p-2}(d+x)^{-p}. If d < r_0, then mu'(X) <= C sum_S (x/d)^{kappa_S-1} m_S(z) for x < r_0 (sum over the sectors at v in Omega,
Lemma 14(e)), and int_0 d^{p-2}(d+x)^{-p}(x/d)^{kappa_S-1} dx <= C/d because 0 < kappa_S < p. The rest of Gamma contributes <= C d^{p-2} <= C d^{-1} mu'(z), since mu'(z) >= c d^{kappa_max-1}. If d >= r_0 all is trivial.

Let now |w-z| >= 2c_* d, d' = d(w), T = max(d,|w-z|), s_T = d^{p-2} T^{-p}, S = chi_z S_z. First let w be in Gamma(z). For a side sigma of w let m~_sigma = (d'/T)^{kappa_S-1} if d' < c_5 T, w in B(v',r_0) and sigma faces the
sector S at v', and m~_sigma = 1 otherwise. We show
    |A_0 S(w)| <= (C/d) P(z,w) + C (s_T/T) sum_sigma m~_sigma,     (s_T/T) sum_sigma m~_sigma <= (C/d) P(z,w).             (4.5)

*First inequality of (4.5).* Let r' = c_5 min(T,r_0) and theta a cutoff function, theta = 1 on B(w,r'/2), theta = 0 off B(w,r'), S = S' + S'', S' = S theta. S' extends to a smooth function on C with |D^k S'| <= C s_T r'^{-k}
(k <= 2) and r' ~ T.

(1) |A_0 S'(w)| <= C (s_T/T) sum m~_sigma. If d' >= c r' this is clear (C^2 function at the scale r'). Let d' << r', so that w is close to a vertex v'. Let l be the first order Taylor polynomial of the extended S' at v'.
In each sector at v' let u = HS'. On the radii |S'-l| <= C s_T (|X-v'|/r')^2 for |X-v'| <= r', and |u-l| <= C s_T in the sector. Up to a function that vanishes on the radii and is <= C s_T (its normal derivative at w is
<= C s_T r'^{-1}(d'/r')^{kappa-1} by Lemma 14(a)), u - l is the Poisson integral of k = S'-l in the sector S n B(v',r'), and its normal derivative at w is pv int (k(X)-k(w)) P_S(w,X) dX. The part |X-v'| <= 2d'
is <= C s_T d'/r'^2, and the part |X-v'| = x >= 2d' is at most C s_T int_{2d'}^{r'} (x/r')^2 d'^{kappa-1} x^{-kappa-1} dx <= C s_T r'^{-1} [ (d'/r')^{kappa-1} + (d'/r') log(2r'/d') ].
The normal derivatives of the affine function l on the two sides of w cancel. Since min kappa_S <= 1 over the sectors at v' (which are exactly the sectors that the two sides of w face), the term (d'/r')log is <= C sum m~_sigma.

(2) S'' >= 0 vanishes near w, so 0 <= A_0 S''(w) <= int_{|X-w| >= r'/2} S(X) P(w,X) dX. The measure P(w,X)dX of {|X-w| >= r'/2} is <= C T^{-1} sum m~_sigma (normal derivative of a harmonic measure, Lemma 14(a)).
If T <= C_6 d, use S <= C d^{-2} ~ s_T. If T >= C_6 d (so d < r_0 and |w-v| >= T/2 if C_6 is large), split at |X-v| = T/8. For |X-v| >= T/8 use S <= C s_T. For x = |X-v| <= T/8 Lemma 14(a), applied to
P(.,w) in the sectors at v, gives P(X,w) <= C sum_S (x/d)^{kappa_S-1} P^S(z,w), P^S = the part of P that belongs to the side of z facing S; so this part of the integral is
<= C sum_S P^S(z,w) int_0^infty d^{p-2}(d+x)^{-p}(x/d)^{kappa_S-1} dx <= (C/d) P(z,w).

*Second inequality of (4.5).* If T <= C_6 d and d < r_0, then w is in B(v,2r_0) or d ~ 1; Lemma 14(c),(d) gives P(z,w) >= c d^{-2} sum m~_sigma(w), because both sides of w face sectors that border also the ray of z, and s_T/T ~ d^{-3}.
Let T >= C_6 d. If w is in B(v,2r_0), then d' ~ T and P(z,w) >= c d^{kappa_S-1} T^{-kappa_S-1} >= c (d/T)^p/(dT) = c d s_T/T. If not, T ~ 1, and since z and w lie on the same component of Gamma every side of w faces a component of
the complement that is faced by a side of z; Lemma 14(d) gives P(z,w) >= c d^{kappa_max-1} sum m_sigma(w) >= c d^{p-1} sum m~_sigma(w) ~ d (s_T/T) sum m~_sigma(w). If d >= r_0, the claim is trivial (all quantities ~ 1 except the factors m_sigma(w)).

Finally let w be on another component of Gamma. There S = d^{p-2} is constant on Gamma \ Gamma(z), so |A_0 S(w)| <= int_{Gamma(z)} (S(X)+d^{p-2}) P(w,X) dX. Only the sides of w that face Omega contribute. As in (2) the part near v is
<= (C/d) P(z,w), and the rest is <= C d^{p-2} sum_{sigma facing Omega} m_sigma(w) <= (C/d) P(z,w) by Lemma 14(d). QED

### 4.5 The generator

Let q_0 = kappa_min/2 (so 1/4 <= q_0 < kappa_min), eps > 0 small, then rho_0 > 0 small (rho_0 << eps), rho = rho_0 d(z). For z in Gamma \ V let omega^u_z be the harmonic measure at z of the complement of Gamma \ B(z,u rho) and
    A f(z) = eps d(z) f''(z) + (1/rho) int_1^2 ( int f domega^u_z - f(z) ) du + eps d(z) int f psi_z dw.                      (4.6)

**Lemma 17.** Let eps be small and then rho_0 small. (a) A f(z) = eps d f''(z) + int (f(w)-f(z)) J(z,w) dw with 0 <= J(z,w) and c P~(z,w) <= J(z,w) <= C P~(z,w), where P~(z,w) = P(z,w) for |w-z| >= c_* d/4 and
P~(z,w) = d^{-2} for |w-z| < c_* d/4 (for |w-z| < c_* d/4 the lower bound is c d^{-2}). In particular the total jump rate is <= C/d.
(b) For all X in Gamma, X != z:   A f_X(z) <= - c_2 d s_z(X),   s_z(X) = min( |X-z|^{-2}, d^{p-2}|X-z|^{-p} ).                        (G)
(c) For v in V and |z-v| <= c r_0:  A |.-v|^{q_0}(z) >= c |z-v|^{q_0-1}; here |.-v|^{q_0} is replaced by a smooth bounded function off B(v,r_0).
(d) There is q_1 in (0,q_0) with A |.-v|^{q_1}(z) <= - c |z-v|^{q_1-1} for v in V, z in Gamma, |z-v| <= c r_0.

*Proof.* (a) Let r = u rho, J_r = Gamma n B(z,r), Gamma' = Gamma \ B(z,r), and let k_u be the density of omega^u_z. Lemma 13(c) for functions f that vanish near J_r gives the exact formula
    k_u(w) = (1/2pi) int_{J_r} g_{Gamma'}(z,s) P(s,w) ds.                                                           (4.7)
Since B(z,r) does not meet Gamma', g_{Gamma'}(z,s) >= log(r/|s-z|), so int_{J_r} g_{Gamma'}(z,s) ds >= 2r; since Gamma' contains two segments of length >= r at distance r from z, g_{Gamma'}(z,s) <= C(1+log(r/|s-z|))
and g_{Gamma'}(z,s) <= C((r-|s-z|)/r)^{1/2} for |s-z| >= r/2. If |w-z| >= c_* d/4, P(s,w) = P(z,w)(1+O(rho_0)) on J_r, and (4.7) gives (rho/4) P(z,w) <= k_u(w) <= C rho P(z,w). For r < |w-z| < c_* d/4,
k_u(w) <= C/r + C r^{-1/2}(|w-z|-r)^{-1/2}, hence int_1^2 k_u(w) du <= C/rho. Together with Lemma 15(iii),(iv) this gives (a) if eps <= 1/(8 C_1); constants may depend on eps and rho_0.
(b) Let |X-z| >= 2rho. Then X is in Gamma' for all u in [1,2] and int f_X domega^u_z - f_X(z) = - g_{Gamma'}(z,infinity) <= 0. The other two terms are eps d (- q_z(X) + R_z(X)) = - eps d [ (1-chi_z)(q_z + a_z d^{-2}) + c_1 chi_z S_z ](X),
and q_z(X) = |X-z|^{-2} where chi_z < 1. This gives (G). Let |X-z| < 2rho. If X is in Gamma', the middle term is <= 0 as before; otherwise int f_X domega^u_z - f_X(z) = g_{Gamma'}(z,X) - g_{Gamma'}(z,infinity) <= C(1+log^+(rho/|X-z|)).
So A f_X(z) <= - eps d |X-z|^{-2} + (C/rho)(1+log^+(rho/|X-z|)) <= - (eps/2) d |X-z|^{-2} if rho_0 <= c eps, because d |X-z|^{-2} = (1/(rho_0 rho)) (rho/|X-z|)^2.
(c) Let x = |z-v| = d(z), q = q_0, f = |.-v|^q. In a sector of angle alpha at v the function |w-v|^q cos(q(theta-alpha/2))/cos(q alpha/2) is harmonic, equals f on the radii and has the normal derivative q tan(q alpha/2)|w-v|^{q-1} there;
q alpha/2 < pi/2 since q < kappa_min. It differs from Hf by a function that vanishes on the radii near v and is bounded. So by Lemma 14(a) A_0 f(s) = q |s-v|^{q-1} sum tan(q alpha/2) + O(|s-v|^{kappa_min-1}) (sum over the two sides of s)
>= c |s-v|^{q-1} for |s-v| <= c r_0. By Lemma 13(c) and int_{J_r} g_{Gamma'}(z,.) >= 2r the middle term of (4.6) is >= c x^{q-1} with c independent of eps and rho_0. The first term is - eps q(1-q) x^{q-1}, and by Lemma 15(iv) (and |psi_z| <= C d^{-3}
near z) the last one is at most C eps x^{q-1} in absolute value, because sum_t (t/x)^q (x/t)^{kappa_min} < infinity. Take eps small.
(d) (G) with X = v gives A f_v(z) <= - c_2/x. With l(w) = log(|w-v|/|z-v|), |w-v|^q - x^q <= x^q( q l + q^2 l^2 e^{q|l|} ), hence A|.-v|^q(z) <= x^q { q A f_v(z) + q^2 [ eps d x^{-2} + int l^2 e^{q|l|} J(z,w) dw ] } <= x^{q-1}( - c_2 q + C q^2 ),
since by Lemma 14 and (a) the J(z,.)-measure of {|w-v| in [t,2t]} is <= C x^{-1} min(t/x,x/t)^{kappa_min}. Take q = q_1 small. QED

### 4.6 The process

Let Gamma_0 = {z in Gamma: d(z) > delta_1}. Z moves in Gamma_0 as the diffusion with generator eps d f'' (that is dZ = (2 eps d(Z))^{1/2} dB along the edge) with jumps of intensity J(z,w) dw. When Z comes to a point z with
|z-v| <= delta_1 for some v in V (continuously or by a jump), it is moved at once to a random point with law e_z = harmonic measure at z of the complement of Gamma \ B(v,2 delta_1); this is repeated if the new point is also at distance
<= delta_1 from V (this has probability <= 1/2). We call this a re-entrance. All coefficients are bounded and bounded below on Gamma_0, so Z is a well-defined strong Markov process, and it hits every given point of Gamma_0 in a
time with finite expectation. For X in Gamma with dist(X,V) >= 2 delta_1 a re-entrance changes f_X in the mean by - g_{Gamma\B(v,2delta_1)}(z) <= 0. Hence, by (G):

**(SM)** f_X(Z_s) is a supermartingale up to the first time when Z enters a given neighbourhood of X.  (dist(X,V) >= 2delta_1)

**Lemma 18.** For every C' there is c' > 0 such that: (a) if R is a segment of the edge of z and all points w of R satisfy |w-z| <= C' d(z) and d(w) >= d(z)/C', d(w) > 2delta_1, then with probability >= c' the path started at z passes
through all points of R before its first jump; (b) for Borel B in {d >= 4delta_1},
P_z(the first jump happens before the time d(z) and leads to B) >= c' d(z) int_B P~(z,w) dw. In (b) and from now on re-entrances are also called jumps. (Scaling: the diffusion coefficient is ~ d and the jump rate is <= C/d. For
re-entrances note that by the argument of (4.7) the density of e_z at w, |w-v| >= 3delta_1, is ~ delta_1 P(z_1,w) with |z_1-v| = delta_1; the same holds with <= C for every z in Gamma n B(v,delta_1).)

### 4.7 Nodes that are the first ones at their scale

**Lemma 19.** Let v in V, 8delta_1 <= D <= 1, and let E in {d >= 8 delta_1} be a finite set that contains a point e_0 with |e_0-v| <= D. Let T be the hitting time of E. Then E_w log^+(|Z_T-v|/D) <= C for all w in Gamma n B(v,D).

*Proof.* Let r_1 = c r_0 be so small that Lemma 17(c),(d) hold in B(v,r_1). If D >= c the claim is trivial (diam Gamma <= 1). Let M be a large constant, D < r_1/M^2, sigma_k = inf{s: |Z_s-v| >= M^k D}.

*Claim:* P_z(T < sigma_1) >= c_8 > 0 for z in Gamma n B(v,D). Let a_0 = |e_0-v| <= D and R_0 = {w on the ray of e_0: a_0/2 <= |w-v| <= 2a_0}. It suffices to show that Z enters R_0 before sigma_1 with probability >= c; then use
Lemma 18(a). For x = |z-v| in [a_0/2,2a_0] this follows from Lemma 18(b). Let x > 2a_0. By Lemma 17(d) |Z-v|^{q_1} is a supermartingale until |Z-v| <= 2a_0, so with probability >= 1 - M^{-q_1} >= 1/2 the process enters
B(v,2a_0) before sigma_1 (it cannot stay in the annulus for ever). It enters through a point at distance 2a_0 or by a jump from a point z' with x' = |z'-v| > 2a_0. By Lemma 14(c) the rate of the jumps from z' into B(v,2a_0) is
~ sum_S x'^{-kappa_S-1} a_0^{kappa_S}, and the rate of the jumps into R_0 has the same order, because the ray of e_0 borders all sectors at v. So R_0 is hit at this moment or after one more jump with probability >= c.
Let x < a_0/2. By Lemma 17(c) and because re-entrances only increase |Z-v|, the process leaves B(v,a_0/2) in finite time. If it leaves by a jump from z', x' < a_0/2, the rate for landing in R_0 is ~ sum_S x'^{kappa_S-1} a_0^{-kappa_S},
which is again >= c times the total rate for landing outside B(v,a_0/2). The claim follows (M >= 4 is large).

Let w_K = sup P_z(sigma_K <= T) over z in Gamma n B(v,D), M^K D <= r_1. At the time sigma_1 (on sigma_1 <= T) let x = |Z-v|; the overshoot satisfies E[(x/D)^{q_1}; sigma_1 < infinity] <= C, since the rate of jumps from B(v,MD) to distance >= t
is <= C (MD)^{-1}(MD/t)^{kappa_min} and the mean of int ds/|Z_s-v| over the times s < sigma_1 with |Z_s-v| ~ 2^{-m}MD is <= C 2^{m q_0} by Lemma 17(c) (Dynkin's formula for |.-v|^{q_0}, made constant beyond L M D with a large constant L). From there, by Lemma 17(d), the process reaches |.-v| >= M^K D before B(v,D) with
probability <= (x/(M^K D))^{q_1}. So w_K <= (1-c_8) ( w_K ) + C M^{-K q_1}, i.e. w_K <= C M^{-K q_1}. Hence E_w log^+(|Z_T-v|/D) <= C + log M sum_{K: M^K D <= r_1} w_K + log(1/D) w_{K_1} <= C, M^{K_1} D ~ r_1. QED

**Definition.** Fix a small eta > 0. For i in I, i < N', let X = x_i, d_X = d(X), xi_i = dist(x_i,E_{i+1}). The node x_i is an *L-node* if xi_i > eta d_X.

**Lemma 20.** Let x_i be an L-node, v the vertex nearest to X = x_i and D_i = max(d_X, min(1,dist(v,E_{i+1}))). Then cost_i <= C(1 + log(D_i/d_X)) + 1_{|y-X| < c_3 d_X} log(d_X/|y-X|).

*Proof.* Let B_X = Gamma n B(X,c_3 d_X), c_3 small, and sigma the entrance time into B_X (sigma = 0 if y in B_X). By (SM) E f_X(Z_{T and sigma}) <= f_X(y), T = T_{i+1}. So cost_i <= E[ f_X(Z_T) - f_X(Z_sigma); sigma < T ].
By Lemma 19 with D = 2D_i E_w f_X(Z_T) <= log D_i + C for w in B_X. Moreover E[log(d_X/|X-Z_sigma|); 0 < sigma < T] <= C: if Z enters B_X continuously, |X-Z_sigma| = c_3 d_X; if it enters by a jump from z, the law of Z_sigma
has a density <= C/d_X on B_X, because w -> P~(z,w) is constant up to a factor C on B_X (Lemma 14(b)). QED

**Lemma 21.** The sum of cost_i + ell over all L-nodes is <= C log(1/delta).

*Proof.* Two L-nodes on the same ray at v with distances to v in [t,2t] have a distance >= eta t, so there are at most C of them, and at most C log(1/delta) L-nodes in all. If D_i > d_X, then dist(v,E_i) = |x_i-v| = d_X, so
log(D_i/d_X) <= log(rho_{i+1}/rho_i) with the non-decreasing sequence rho_i = min(1,dist(v,E_i)) >= 8delta_1; for fixed v these terms telescope. The nodes with |y-x_i| < c_3 d_X are treated in the same way: those with
xi_i <= 2|y-x_i| satisfy |y-x_i| > eta d_X/2, so their logarithm is bounded; for the others dist(y,E_i) = |y-x_i| and dist(y,E_{i+1}) >= xi_i - |y-x_i| >= xi_i/2 >= eta d_X/2, so
log(d_X/|y-x_i|) <= C + log( dist(y,E_{i+1})/dist(y,E_i) ), which telescopes. QED

### 4.8 Nodes close to later nodes

Let now xi = xi_i <= eta d_X, X = x_i, and let p in E_{i+1} be the nearest later node, |p-X| = xi. p lies on the edge of X. We use the coordinate on this edge with X = 0, p = -xi. If E_{i+1} has points in (0,c_3 d_X), let
g be the nearest one, otherwise g = c_3 d_X; so g >= xi. I = I_i = (-xi,g). With a small eta_1 > 0 and eta = eta_1 c_3 we call x_i *creeping* if xi <= eta_1 g and *splitting* if xi > eta_1 g; in the second case
g < xi/eta_1 <= c_3 d_X, so both end points of I belong to E_{i+1}, and |I| <= (2/eta_1) xi. (y may lie in I.)

*Excursions.* For w in I let e be the first time when Z leaves I or jumps, and zeta(w) = E_w f_X(Z_e) - f_X(w). Before e, Z is a diffusion without drift whose coefficient is ~ d_X, with killing rate <= C/d_X. So
P_w(jump at e) <= C (w+xi)(g-w)/d_X^2 <= C c_3^2 ((w+xi)/g) ((g-w)/(g+xi)), P_w(Z_e = -xi) >= (g-w)/(g+xi) - P_w(jump at e), and
E_w[log^+(|Z_e-X|/g); jump at e] <= C P_w(jump at e) log(2d_X/g). This gives, for c_3 small,
    zeta(w) <= log(g/|w|) - (1 - C c_3^2 (w+xi)/g) ((g-w)/(g+xi)) log(g/xi) + C c_3 .                              (4.8)
For w > 0 the right side is <= - log(w/xi) + (1+Cc_3^2) ((w+xi)/g) log(g/xi) + C c_3, a convex function of w. Hence zeta(w) <= C + log^+(xi/|w|) for all w in I (for w >= g/2 drop the negative term in (4.8); for w < 0 use (g-w)/(g+xi) >= 1 - xi/g; C depends on eta_1 in the
splitting case, and not in the creeping case). Moreover, given ell there is C' such that for creeping nodes with eta_1 small enough
    zeta(w) <= - ell - 1  for C' xi <= w <= g/2.                                                                   (4.9)
Indeed the convex function is <= - log C' + 1 at w = C'xi and <= - (1/4) log(g/xi) + 2 at w = g/2, if g/xi >= 1/eta_1 is large.

*Entrance density.* Let G(z)dz be the occupation measure E int_0^{T_{i+1}} 1{Z_s in dz} ds. Jumps land in dw, w in {d >= 4delta_1}, with the density a(w) = int G(z) J(z,w) dz + (re-entrances). After a re-entrance at v the process stays
with probability >= c for a time >= c delta_1 in {delta_1 < |z-v| < 3delta_1}, before it can hit E_{i+1}; therefore the expected number of re-entrances at v before T_{i+1} is <= (C/delta_1) int_{|z-v|<3delta_1} G(z) dz, and with the
bound for the density of e_z we get  c int G P~(.,w) <= a(w) <= C int G P~(.,w).  Since w -> P~(z,w) is constant up to constant factors on I, sup_I a <= C_10 inf_I a.

**Lemma 22 (creeping nodes).** If eta_1 is small, every creeping node satisfies cost_i + ell p_i <= 1_{|y-x_i| <= C' xi_i} ( C + log^+(xi_i/|y-x_i|) ).

*Proof.* Consider the excursions that begin when Z enters (-xi,g/2] (or at y, if y is there) and end when Z leaves I or jumps. Outside these excursions f_X(Z) is a supermartingale by (G). So cost_i <= E sum_k zeta(w_k), w_k = starting points,
and p_i <= P(there is an excursion). Z can enter (-xi,g/2] continuously only at g/2 (at -xi it is stopped), where zeta + ell <= -1. The excursions that begin with a jump contribute int_{-xi}^{g/2} (zeta+ell) a dw
<= inf_I a ( C_10 int_{-xi}^{C'xi} (C + ell + log^+(xi/|w|)) dw - (g/2 - C'xi) ) <= 0 if g/xi >= 1/eta_1 is large. The excursion that begins at y contributes <= 0 if y - X >= C'xi, and else <= C + log^+(xi/|y-X|). QED

**Lemma 23 (splitting nodes).** For every splitting node, with g_i = |I_i|,
    cost_i + ell p_i <= E int_0^{T_i} 1{Z_s not in I_i} [ C g_i P~(Z_s,x_i) - c_2 d(Z_s) s_{Z_s}(x_i) ] ds + 1_{|y-x_i| <= C'xi_i} ( C + log^+(xi_i/|y-x_i|) ).   (4.10)
Here we take C' >= 1/eta_1, so that y in I_i implies |y-x_i| <= g <= C' xi_i.

*Proof.* The excursions now begin when Z enters I; this is only possible by a jump (or at y). While Z is outside I, f_X(Z) changes in the mean by int A f_X(Z_s) ds + (re-entrances: <= 0), and we use (G). So
cost_i + ell p_i <= C |I| sup_I a + 1_{y in I}(C + log^+(xi/|y-X|)) - c_2 E int_0^{T_{i+1}} 1{Z not in I} d s_Z(X) ds, and |I| sup_I a <= C g_i int G P~(.,X). The part of the last integral over I is <= C d_X^{-2} E(time in I)
<= C d_X^{-2} (g_i^2/d_X)( int_I a + 1_{y in I} ), so after multiplication by g_i it is absorbed (g_i/d_X is small). This is (4.10) with T_{i+1} in place of T_i. If T_i < T_{i+1}, then Z_{T_i} = X. Started at X, Z leaves I by a jump with
probability <= C (g_i/d_X)^2, and every time when it is in I it hits an end point of I before the next jump with probability >= 1/2. Since g_i P~(z,X) <= C int_I J(z,w)dw for z not in I, we get
E int_{T_i}^{T_{i+1}} 1{Z not in I} C g_i P~ ds <= C p_i (g_i/d_X)^2, and p_i <= E(number of entrances into I before T_i) <= C E int_0^{T_i} 1{Z not in I} g_i P~ ds + C 1_{y in I}. QED

**Lemma 24.** The sum of the terms C + log^+(xi_i/|y-x_i|) over all nodes with |y-x_i| <= C'xi_i is <= C log(1/delta).

*Proof.* If i < k are two such nodes with |y-x_i|, |y-x_k| in [t,2t], then |x_i-x_k| >= xi_i >= t/C'; so there are at most C of them for each dyadic t in [delta/2,1]. If xi_i > 2|y-x_i|, then dist(y,E_i) = |y-x_i| and
dist(y,E_{i+1}) >= xi_i/2, so the logarithms telescope. QED

### 4.9 Summation over the splitting nodes

*Regions.* For v in V, a ray at v and k = 0,1,... let R = {w on the ray: t/2 <= |w-v| <= t}, t = 2^{-k} r_0 >= 8delta_1; the rest of Gamma, where d >= r_0/2, is divided into C segments of length <= r_0/8 (for these put t = 1).
R^+ is the segment R enlarged by the factor 1.1. There are at most C log(1/delta) regions, and every x_i, i in I, lies in one of them. Let tau_R be the first time when the path of Z has passed through all points of R with d >= 8delta_1.
If x_i is in R, then T_i <= tau_R. So by (4.10) and Lemma 24 the sum of (cost_i + ell p_i)^+ over the splitting nodes is <= C log(1/delta) + sum_R E int_0^{tau_R} phi_R(Z_s) ds, where
    phi_R(z) = sum over the splitting nodes x_i in R with z not in I_i of [ C g_i P~(z,x_i) - c_2 d(z) s_z(x_i) ]^+ .

*Bound for phi_R.* Consider the nodes with g_i in [a,2a). If i < k are two of them, |x_i-x_k| >= xi_i >= eta_1 a/2, so the intervals B(x_i,eta_1 a/8) are disjoint, and since P~(z,.) is constant up to a factor C on each of them,
sum g_i P~(z,x_i) <= C P~(z,R^+) := C int_{R^+} P~(z,w) dw. Only the classes with a >= c d(z) s_z(x_i)/P~(z,x_i) count, and a <= C t. Let d = d(z).
(A) z in B(v,r_0), d >= Mt, M large: P~(z,x_i) <= C d^{-2}(t/d)^{kappa_min-1}, s_z(x_i) ~ d^{-2}; so a >= c t (d/t)^{kappa_min} > Ct: phi_R(z) = 0.
(B) z in B(v,r_0), d <= Mt: P~ <= C d^{-2}(1+...) and s_z(x_i) >= c d^{p-2} t^{-p} give t/a <= C (t/d)^{C}. So phi_R(z) <= C (1+log^+(t/d)) P~(z,R^+), which is <= C (1+log(t/d)) d^{-1}(d/t)^{kappa_min} for d <= t/4 and <= C/t for t/4 <= d <= Mt.
(C) otherwise |z-x_i| >= c or t = 1, s_z(x_i) >= c d^{p-2}, and phi_R(z) <= C (1+log(1/d)) P~(z,R^+).

**Lemma 25.** E int_0^{tau_R} phi_R(Z_s) ds <= C for every region R.

*Proof.* *Step 0.* If Z jumps to a point of R^+, then with probability >= c it covers R before the next jump (Lemma 18(a)). So the expected number of jumps into R^+ before tau_R is <= C. By Lemma 17(a) and Lemma 18(b)
    E int_0^{tau_R} P~(Z_s,R^+) ds <= C,   E int_0^{tau_R} t^{-1} 1{t/M' <= |Z_s-v| <= M't} ds <= C(M'),                  (4.11)
the second one because from such a point Z jumps into R with probability >= c. Moreover, P~(z, Gamma n B(v,2t)) <= C P~(z,R) if |z-v| >= 4t: apply Lemma 14(a) to P(.,z) in the sectors at v; the ray of R borders all of them.
This proves the claim for the part of (B) with d >= t/4 and for the part of (C) with d >= c.

*Step 1: |z-v| <= t/4.* Let W(z) = h(|z-v|/t) with a smooth non-decreasing function h, h(x) = x^{q_0} for x <= 1/2, h = 1 for x >= 1. With x = |z-v|, Lemma 17(c) and the bound C x^{-1}(x/t)^{kappa_min} for the rate of the jumps from z to distance >= t/2
give A W(z) >= c x^{-1}(x/t)^{q_0} for x <= c't. For c't <= x <= 4t, A W >= - C/t, and for x >= 4t, A W(z) >= - J(z,B(v,t)) >= - C P~(z,R). Re-entrances at v increase W, re-entrances at other vertices lower W in the mean by at most C times the
probability to land in R. Since 0 <= W <= 1, Dynkin's formula and (4.11) give E int_0^{tau_R} 1{|Z_s-v| <= c't} x^{-1}(x/t)^{q_0} ds <= C, x = |Z_s-v|. This suffices, because (1+log(t/x)) (x/t)^{kappa_min} <= C (x/t)^{q_0}.

*Step 2: z close to a vertex v', v' != v (or t = 1).* Let x = |z-v'| <= c'' and let m_R = t^{kappa}, kappa = the smallest exponent of the sectors at v (m_R = 1 if t = 1). Then P~(z,R^+) <= C x^{kappa_min-1} m_R by Lemma 14(d). Let Mac =
{z: d(z) >= c''}. From every point of Mac the process jumps into R, possibly after one more jump inside Mac, within a bounded time with probability >= c m_R (Lemma 14(d); points of Mac on the component of v have sides facing all the
components of the complement that the sectors at v belong to). So the expected time spent in Mac before tau_R and the expected number of jumps into Mac before tau_R are <= C/m_R. Let W_1 be smooth, W_1 = |.-v'|^{q_0} near v' and constant
off a neighbourhood of v'. As in Step 1, A W_1 >= c x^{q_0-1} near v', A W_1 >= -C on Mac, and near the other vertices A W_1(z) >= - C P~(z,Mac). Therefore
E int_0^{tau_R} 1{|Z_s-v'| <= c''} |Z_s-v'|^{q_0-1} ds <= C + C/m_R, and since (1+log(1/x)) x^{kappa_min-1} <= C x^{q_0-1}, the part of E int phi_R(Z_s) ds near v' is <= C m_R (1+1/m_R) <= C. QED

*End of the proof of Proposition 12.* L-nodes: Lemma 21. Creeping nodes: Lemmas 22 and 24. Splitting nodes: Lemmas 23, 24, 25 and the number of regions. QED

This proves Theorem 9.
## 5. General tools (all K; not used in the proof of Theorem 9)

### 5.0 Notation

K is compact, cap K > 0, the unbounded component of the complement of K is regular, g is its Green function with pole at infinity (g = 0 on K),
mu is the equilibrium measure, x_0, x_1, ... are distinct points of K, w_m = prod_{j<m}(z - x_j), M_m = log max_K |w_m|,

    h_m = M_m + m g - log|w_m|.

h_m >= 0 on C (Bernstein-Walsh), h_m is harmonic off K up to the logarithmic poles at the nodes x_j, j < m, and bounded at infinity.
The sequence is tau-Leja iff h_m(x_m) <= ell := log(1/tau) for all m >= 1. For j < N put

    D(j,N) = M_N - M_j - sum_{j<i<N} log|x_j - x_i|.

Since M_j - ell <= log|w_j(x_j)| <= M_j, one has M_N - D(j,N) - ell <= log|w_N'(x_j)| <= M_N - D(j,N). Hence |L_j(z)| <= exp(D(j,N)+ell)/|z-x_j|
on K, and by Bernstein's inequality for the last factor: D(j,N) <= C log N for all j < N gives Lambda_N <= C N^C (standard; see Section 2 of the paper of the project).

### 5.1 Harmonic measure of point charges with centres (Tool A)

S is a finite set, eps_s > 0 for s in S, and |s-s'| >= C0 max(eps_s,eps_s') for s != s', with C0 >= 22.
k(s,s') = log 1/|s-s'| for s != s', k(s,s) = log 1/eps_s. For u = b + sum_s a_s log(1/|z-s|) put u[s] = b + sum_{s'} a_{s'} k(s',s) (regularised value).

**Lemma 1.** If sum a_s = 0 and u[s] >= 0 for all s in S, then u >= 0 outside the union of the discs D(s,2 eps_s).

*Proof.* u is harmonic outside S, also at infinity. Suppose the infimum -m of u over the complement of the discs is negative. If u is constant, then all
a_s = 0 and u = b = u[s] >= 0. Otherwise -m is attained at a point z0 with |z0-s| = 2 eps_s for some s (the closed discs D(s,2eps_s) are disjoint).
Write u = a log(1/|z-s|) + v, a = a_s, v harmonic in D(s,C0 eps_s - 2 eps_{s'}) for all s', hence near the closed disc D(s,R'), R' = (C0-2) eps_s
(for s' != s: |s-s'| - 2 eps_{s'} >= (1-2/C0)|s-s'| >= (C0-2) eps_s, so the circle |z-s| = R' does not enter the open discs D(s',2eps_{s'})).
Put q0 = C0-2 and W = v + m + a log(1/R'). On |z-s| = R' we have W = u + m >= 0, so W >= 0 on D(s,R'). Moreover
W(s) = u[s] - a log(1/eps_s) + m + a log(1/R') = u[s] + m - a log q0, and W(z0) = -m - a log(1/(2 eps_s)) + m + a log(1/R') = -a log(q0/2).
From W(z0) >= 0 we get a <= 0; from W(s) >= m + |a| log q0 and Harnack's inequality W(z0) >= ((q0-2)/(q0+2)) W(s) we get
|a| log(q0/2) >= ((q0-2)/(q0+2)) (m + |a| log q0), that is |a| ( (4/(q0+2)) log q0 - log 2 ) >= ((q0-2)/(q0+2)) m > 0.
But 4 log q0/(q0+2) < log 2 for q0 >= 20 (at q0 = 20: 0.545 < 0.693, and the left side decreases). Contradiction. QED

*Remark.* The proof also works if sum a_s < 0: then u -> +infinity at infinity and the infimum is again attained on one of the circles.

**Lemma 2.** Let S, eps be as above. (a) For every z outside S there are unique numbers pi_s = pi^z_s (s in S) and c(z) = c^S(z) with

    sum_s pi_s k(s,s') = log 1/|z-s'| + c(z)  for all s' in S,     sum_s pi_s = 1.                                   (5.1)

(b) pi^z_s >= 0 and c(z) >= 0 for z outside the discs D(s,2eps_s). (c) Let |w-s| >= C0 eps_s for all s, w not in S, and
G^S(z,w) = log 1/|z-w| - sum_s pi^z_s log 1/|s-w| + c(z). Then G^S(z,w) >= 0 for z outside the discs, and G^S(z,w) = G^S(w,z) (z,w outside S).

*Proof.* Let A be the symmetric matrix with blocks (k, 1; 1^T, 0). (5.1) says A(pi,-c)^T = (k_z,1)^T, k_z = (log 1/|z-s'|)_{s'}.
If A(a,b)^T = 0, then u = b + sum a_s log 1/|z-s| has sum a_s = 0 and u[s] = 0 for all s; Lemma 1 for u and -u gives u = 0 outside the discs, so
u is identically 0, a = 0, b = 0. So A is invertible; this is (a). By (5.1) pi^z_{s0} = b + sum_{s'} a_{s'} log 1/|z-s'| with (a,b) = the row s0 of A^{-1}, and
A^{-1}A = 1 gives sum a_{s'} = 0; the regularised values of this function at s are obtained by putting k(s,.) for k_z, i.e. they are delta_{s,s0} >= 0.
Lemma 1 gives pi^z_{s0} >= 0. In the same way c(z) = b + sum a_{s'} log 1/|z-s'| with sum a_{s'} = -1 and regularised values 0; the Remark gives c >= 0.
(c) G^S(z,w) = log 1/|z-w| - (k_w,1) A^{-1} (k_z,1)^T is symmetric. As a function of z it has the form of Lemma 1 for the set S + {w} (the coefficients are
1 at w and altogether -1 at S), its regularised values at s in S are log 1/|s-w| - log 1/|s-w| = 0, and at w it is log(1/eps_w) + O(1) > 0 when
eps_w is small. The separation condition for S + {w} holds for small eps_w. Lemma 1 gives G^S(.,w) >= 0 outside the discs and D(w,2eps_w), eps_w -> 0. QED

For z = s in S we put pi^s = delta_s, c(s) = 0 (this is (5.1) with k(s,.) in place of k_z).

**Lemma 3 (adding a node).** Let m be outside S, eps_m > 0, and let S' = S + {m} satisfy the separation condition. Put
G(m,m) = log 1/eps_m - sum_s pi^m_s log 1/|s-m| + c^S(m). Then G(m,m) >= log(C0-2) > 0 and, for z outside the discs of S',

    pi'_m = G^S(z,m)/G(m,m),  pi'_s = pi^z_s - pi'_m pi^m_s,  c^{S'}(z) = c^S(z) - pi'_m c^S(m),
    G^{S'}(z,w) = G^S(z,w) - G^S(z,m) G^S(m,w)/G(m,m).

*Proof.* Insert the right-hand sides in (5.1) for S': at s' in S the two terms give log 1/|z-s'| + c^S(z) - pi'_m (log 1/|m-s'| + c^S(m)) + pi'_m log 1/|m-s'|, as required;
at m one gets log 1/|z-m| + c^S(z) - G^S(z,m) + pi'_m (log 1/eps_m - log 1/eps_m + G(m,m) - c^S(m)) = log 1/|z-m| + c^{S'}(z).
Uniqueness gives the first three formulas and the fourth follows from the definition. For the lower bound let v(z) = G^S(z,m) - log 1/|z-m|, harmonic near m, v(m) = G(m,m) - log 1/eps_m.
On the circle |z-m| = (C0-2)eps_m, which does not enter the discs of S, G^S(z,m) >= 0, so v >= -log 1/((C0-2)eps_m) there and in m. QED

### 5.2 Exact jump identity and the record chain (Tools B, D)

For a <= b let f = h_b - h_a = M_b - M_a + (b-a) g + sum_{a<=l<b} log 1/|z-x_l|. Let S be a finite subset of K with radii as in 5.1. f[s] is the plain value if s is
not one of the x_l, a <= l < b, and the regularised value (log 1/eps_s for the self term) if it is.

**Lemma 4 (jump identity).** For x in C \ S:  f(x) = sum_s pi^x_s f[s] + sum_{a<=l<b, x_l not in S} G^S(x,x_l) + (b-a)(g(x) - c^S(x)); on K the term g(x) is 0.
If x = x_l0 is itself one of the nodes (not in S), the same holds for the regularised value f[x] with radius eps_x, the term l = l0 being
G^S(x,x) = log 1/eps_x - sum_s pi^x_s log 1/|s-x| + c^S(x).

*Proof.* sum_s pi_s f[s] = M_b - M_a + sum_l sum_s pi_s k(s,x_l), since g = 0 on S. By (5.1) the inner sum is log 1/|x-x_l| + c(x) if x_l is in S; otherwise it is
log 1/|x-x_l| + c(x) - G^S(x,x_l) by the definition of G^S. QED

There is no error of discretisation, and only the levels at the points of S enter.

**Lemma 5 (record chain).** Let j < N, let eps_l > 0 (j <= l <= N) satisfy |x_l-x_i| >= C0 max(eps_l,eps_i) for all l != i in [j,N], S_l = {x_{l+1},...,x_N},
pi^l = pi^{x_l,S_l}, c_l = c^{S_l}(x_l), lambda_l = G^{S_l}(x_l,x_l) (radius eps_l), D~(l) = D(l,N) + log 1/eps_l for l < N, D~(N) = 0. Then

    D~(l) = lambda_l - (N-l) c_l + sum_{i>l} pi^l_i ( D~(i) + h_i(x_i) - h_l(x_i) ),                                   (5.2)
    D~(j) = E sum_{records l<N} ( lambda_l - (N-l) c_l - h_l(x_{l'}) + h_{l'}(x_{l'}) ),                              (5.3)

where the records j = l_0 < l_1 < ... < N form the Markov chain with transition probabilities pi^l_i and l' is the record after l.
Here h_{l'}(x_{l'}) <= ell and h_l(x_{l'}) >= 0, c_l >= 0.

*Proof.* D~(l) is the regularised value at x_l of f = h_N - h_l. Lemma 4 with S = S_l: all nodes of [l,N) except x_l lie in S. For i > l,
f[x_i] = (h_N - h_i)[x_i] + (h_i-h_l)(x_i) = D~(i) + h_i(x_i) - h_l(x_i) (for i = N read h_N(x_N) - h_l(x_N)). This is (5.2); iterate. QED

So the growth of D(j,N) is bounded by the expected number of records times (sup lambda + ell), and the terms (N-l)c_l and h_l(x_{l'}) are gains.

**Lemma 6 (pair identity).** For j < t: h_j(x_t) + D(j,t) + log 1/|x_j-x_t| = h_t(x_t) + sum_{j<i<t} log( |x_t-x_i|/|x_j-x_i| ).

*Proof.* h_t(x_t) - h_j(x_t) = M_t - M_j - sum_{j<=i<t} log|x_t-x_i|; insert the definition of D(j,t). QED

### 5.3 Energy identity for the start at infinity (Tool E)

Let x_0,...,x_N in K, radii eps_l (0 <= l <= N) with |x_l-x_i| >= C0 max(eps_l,eps_i), S = {x_0,...,x_N}. For z -> infinity the numbers pi^z_l converge to pi_l >= 0,
sum pi_l = 1, with sum_l pi_l k(x_l,x_i) = V for all i, and c^S(z) = log|z| + V + o(1). Start the record chain with the law pi, let nu_l be the law of the first
record >= l, p_l = nu_l({l}), and I(nu) = sum nu(i)nu(i')k(x_i,x_i').

**Lemma 7.** (a) nu_l is the equilibrium distribution (as above) of S_{>=l} = {x_l,...,x_N}; p_l = c_l/lambda_l for l < N. (b) I(nu_{l+1}) = I(nu_l) + lambda_l p_l^2.
(c) I(nu_l) + log cap K >= -2 sum_i nu_l(i) max_{D(x_i,eps_i)} g.
(d) log||w_N||_K - N log cap K = sum_{l<N} ( lambda_l p_l - (N-l) lambda_l p_l^2 ) - N ( I(nu_0) + log cap K ) + E sum_{records l} ( h_l(x_l) - h_{l^-}(x_l) ),
where l^- is the record before l (for the first record the term is h_l(x_l)).

*Proof.* (a) Let z -> infinity in Lemma 3 with the set S_{>=l+1} and the added node m = x_l: pi'_m = c_l/lambda_l because G(z,m) -> c(m) (symmetry and c(z) = lim G(z,w), w -> infinity),
and the equilibrium distribution of S_{>=l+1} is nu_l restricted to S_{>=l+1} plus p_l pi^l. By induction on l it is nu_{l+1}.
(b) nu_{l+1} - nu_l = p_l (pi^l - delta_l). The potential of pi^l - delta_l is c_l at the points x_i, i > l, and c_l - lambda_l at x_l (regularised). Hence
I(nu_{l+1}) = I(nu_l) + 2p_l(c_l - p_l lambda_l) + p_l^2 (c_l - (c_l-lambda_l)) = I(nu_l) + 2p_l c_l - lambda_l p_l^2, and c_l = lambda_l p_l.
(c) Let sigma = sum nu_l(i) sigma_i, sigma_i = uniform law on |z-x_i| = eps_i. The discs are disjoint, so the logarithmic energy of sigma is I(nu_l).
Positivity of the energy of sigma - mu gives I(sigma) >= 2 int U^mu dsigma - I(mu), and U^mu = -log cap K - g on C (g = 0 on K and in the bounded components).
(d) Lemma 4 with a = 0, b = N (h_0 = 0) and x -> infinity: h_N(x) -> log||w_N|| - N log cap K, all nodes x_l, l < N, lie in S, and g(x) - c^S(x) -> -log cap K - I(nu_0).
So log||w_N|| - N log cap K = sum_l pi_l h_N[x_l] - N(log cap K + I(nu_0)). Now h_N[x_l] = D~(l) + h_l(x_l) and (5.3) give
E sum_records ( lambda_l - (N-l)c_l ) + E sum (h_l(x_l)-h_{l^-}(x_l)); the first sum is sum_l p_l (lambda_l - (N-l) lambda_l p_l). QED

**Corollary 8.** log||w_N||_K - N log cap K <= sum_{l<N} (lambda_l+ell)^2/(4 lambda_l (N-l)) + ell + 2N max_i max_{D(x_i,eps_i)} g.

*Proof.* (lambda+ell)p - s lambda p^2 <= (lambda+ell)^2/(4 s lambda); use Lemma 7(c) for l = 0. QED

If K is uniformly perfect, g is Hoelder continuous and tau-Leja nodes satisfy |x_l-x_i| >= c N^{-A} for l,i <= N; with eps_l = c' N^{-A'} one gets N max g <= C and
lambda_l <= C log N, hence ||w_N||_K <= exp(C log^2 N) cap(K)^N for all uniformly perfect K. This order is known in the project; the proof here is one page.
The factor log N in place of O(1) is only the size of the self-energies lambda_l.

## 6. Bearing on the question

Theorem 9 settles the case that the paper of the project calls the simplest open one: a closed polygon with a re-entrant corner. The proof does not use the greedy dynamics beyond h_i >= 0 on K and h_i(x_i) <= ell, so it holds for
every delta-separated sequence with these two properties, with C log(1/delta). It explains why the audited method fails at a re-entrant corner and what replaces it: static far references with strictly negative
costs need an exterior exponent <= 1, while here the gain comes from (i) the second derivative along Gamma (the diffusion part of Z), and (ii) exact cancellation of its wrong sign by a rearrangement psi_z of the jump
measure of the trace of planar Brownian motion, for which f_X is harmonic up to the constant -2 pi mu'(z).

Possible extensions of the same proof, not carried out: piecewise smooth curves (replace q_z(X) by - (d/ds)^2 log|gamma(s)-X|, which is again harmonic on both sides); points of K inside the polygons.

## 7. What is not proved, and the ideas that failed

**Branch points (letter T, crosses).** The proof uses three times that every ray at a vertex borders all sectors at this vertex (Lemmas 16, 19, 25). In Lemmas 19 and 25 more jumps should help. The real gap is Lemma 16: one needs a slack function S_z > 0 with
A_0[chi_z S_z](w) <= (C/d) P(z,w) also for the points w on rays that have no common sector with the ray of z, where P(z,w) is small or 0. Smallest missing statement for T: construct such an S_z (for instance with a peak at the vertex).

**Sets with doubling equilibrium measure, quasicircles.** Plan: Delta = largest rise of the level at a place without visits during one unit of local time; show Delta <= Delta^{1/2} polylog(Delta). The pieces that work: exact jump
identity, second moment block lemma without counting nodes, clusters by pigeonholed radii. It fails at a *crowd*: if a region was not visited for a long time (local level H >> Delta), a crowd of about H nodes can come during one unit of
local time, and then the Green sum Y over the block is about H and not Delta. Earlier versions failed for other reasons: the inequality u_k n_k <= C(Delta+1) (Key Lemma, log item 25/38) is false because Brownian
motion also escapes through the inside of K (item 41); after-visit levels at the nodes are not bounded below (item 16).

**General uniformly perfect K.** (a) Nested circles seemed to give Lambda_n >= n^{c loglog n} in a reduced model (item 20); the model is not realisable, because a passage probability eps lowers the rates by 1/eps and also makes the outer nodes
raise the inner circles only by the factor 1-eps (item 21). (b) Norms: ||w_n|| <= C n^C cap(K)^n would follow from Lemma 7 if the mean self-energy of the later nodes with block-dependent radii were O(1); the open point is a later
node whose disc should grow over an earlier node that still carries mass (item 50). (c) I know no obstruction to polynomial growth for all uniformly perfect K, and no proof.

**Numerical evidence** (one run per case unless stated; annealing gives lower bounds for maxima): log items 32, 33, 39 (arbitrary orders), 65, 84 (positivity of the jump kernel), 82 (total positive cost of the strategy on the L-shape for
six orders, m = 8, 16, 32, 64: at most about linear in log m). For the grid with an interior base point the annealed maximum divided by log(D/delta) is 5 - 8 and not converged, so nothing is claimed for two-dimensional sets.

## 8. Literature

Andrievskii-Nazarov (Key Lemma on the line, the question for the plane); the paper of the project (convex corners, arcs, exp(C log^4 n) for all uniformly perfect K); Totik (subexponential growth for regular K);
Calvi-Phung (disc). I did not search the literature for Theorem 9 in this run; the search of the project (problem sheet, 29 December 2026) found no result on non-convex polygons.

## 9. Steps that an auditor should attack first

1. Lemma 15(iv)/(4.4): the normal derivatives of q_z on the two sides cancel and only L[P(w,.)] remains; the sign and size of a_z (Lemma 15(i),(iii)).
2. Lemma 16 for w near a vertex v' different from the vertex next to z (in particular sharp convex corner at z, re-entrant corner at w).
3. Lemma 17(b): exactness for |X-z| >= 2rho and the case |X-z| < 2rho.
4. Lemma 19 (hitting a point at the scale D, re-entrances at the vertex).
5. Lemma 22: the average over the entrance density, and the claim that Z enters (-xi,g/2] only by jumps or at g/2.
6. Lemma 23: replacing T_{i+1} by T_i. Lemma 25: the two Lyapunov functions and the count of the visits to Mac.
7. Lemma 10: the direction of the inequality pi_{i+1} >= pi_i - p_i delta.

## 10. Proposed text for the problem sheet (LaTeX)

```latex
\textbf{Polygons with re-entrant corners.} Let $\Gamma$ be a finite union of pairwise disjoint simple closed polygons and simple
polygonal arcs, with arbitrary angles in $(0,2\pi)$, such that $\Gamma$ is the boundary of the unbounded component of its
complement. Let $K$ be uniformly perfect and let $(x_j)$ be a $\tau$-Leja sequence of $K$ with all points on $\Gamma$. Then
$\Lambda_n\le Cn^C$ and $|w_n'(x_k)|\ge n^{-C}\|w_n\|_K$ for $0\le k<n$, $n\ge2$. The reference measures are the hitting
distributions of a jump diffusion on $\Gamma$ whose generator $A$ satisfies $A_z\log|X-z|<0$ for all $X\ne z$ in $\Gamma$.
(Proved by one constructor; not yet audited.) \emph{Still open:} branch points (the letter~T), general quasicircles, and all
uniformly perfect sets.
```
