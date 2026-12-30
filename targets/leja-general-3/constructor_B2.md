Curated by Paata Ivanisvili

# Problem N162 (Andrievskii-Nazarov), constructor B, second report: polynomial growth of the Lebesgue constants of Leja sequences for all sets whose outer boundary lies in a finite union of segments

Folder leja-general-3. Wed Dec 30, 2026. This report is self-contained. It contains Theorem 9 of constructor_B.md (polygons) as a special case and has a simpler proof; constructor_B.md is not changed any more.

**STATUS: PROVED by the constructor. PARTIAL for the general question (general uniformly perfect sets are open). No independent audit yet.**

## 1. Claims

> **Theorem 1.** Let K be a compact set whose Green function g_K (pole at infinity, extended by 0) is Hoelder continuous, for instance a uniformly perfect set, and suppose that the outer boundary F of K is contained in a finite union of
> line segments. Let 0 < tau <= 1 and let (x_j) be a tau-Leja sequence of K with all points on F. Then there is C = C(K,tau) with
>     Lambda_n <= C n^C   and   |w_n'(x_k)| >= n^{-C} ||w_n||_K   for all 0 <= k < n, n >= 2.

Examples: every polygon (also with re-entrant corners), the letter T, crosses and stars, every connected or disconnected polygonal graph, and all uniformly perfect subsets of such sets.
New compared with constructor_B.md: branch points. The two cases "re-entrant corner" and "letter T" are the open examples in the paper of the project; both are settled by Theorem 1.

## 2. Ledger

| Nr. | Claim | Tag |
|---|---|---|
| 1 | Theorem 1 | [proved, constructor only] |
| 2 | Lemma 8: an operator A = eps d f'' + jumps on Gamma, with positive jump kernel, such that A log|X-.| <= 0 for all X on Gamma, with slack for X on the edge of z | [proved, constructor only] |
| 3 | uniform bound min psi_z d/P(z,.) >= -1.4 for T (bar and stem), Y and cross at d = 0.3, 0.1, 0.03, 0.01 (code_B/gen_graph.py; the 6-star was not resolved numerically); total positive cost of the strategy on T and cross for seven orders grows at most about linearly in log(1/delta), delta = 1/16 ... 1/64 or 1/128 (log items 93-95) | [numerical, one run per case] |
| 4 | general uniformly perfect sets, curved sides, points of K inside F | [open / not treated] |

## 3. Notation and the reduction to a graph

K compact, w_m = prod_{j<m}(z-x_j), M_m = log max_K |w_m|, h_m = M_m + m g_K - log|w_m| >= 0 on C. The sequence is tau-Leja iff h_m(x_m) <= ell := log(1/tau) for m >= 1. For j < N
    D(j,N) = M_N - M_j - sum_{j<i<N} log|x_j-x_i| .
Up to ell, log|w_N'(x_j)| = M_N - D(j,N). By a standard argument (Bernstein's inequality and Hoelder continuity of g_K; Section 2 of the paper of the project) Theorem 1 follows from D(j,N) <= C log N for all 0 <= j < N, N >= 2. By the
separation lemma (same place) there are c, A > 0 with |x_i-x_k| >= delta := c N^{-A} for 0 <= i < k <= N. So we have to prove
    D(j,N) <= C log(1/delta).                                                                                       (3.1)

**Lemma 1.** Let F be the outer boundary of K, contained in a finite union of segments, and let g_K be continuous. There is a finite union Gamma of closed segments of positive length with F in Gamma, such that every point of Gamma lies on the
boundary of the unbounded component Omega of C \ Gamma.

*Proof.* Let Gamma_0 contain F, a finite plane graph with straight edges, and let Omega_K be the unbounded component of the complement of K, F = boundary of Omega_K. Every face of Gamma_0 is connected and does not meet F, so it lies in Omega_K or
is disjoint from it. Omega_K minus the vertices of Gamma_0 is connected, hence the faces in Omega_K are connected with each other through points of Omega_K in the interior of edges. Choose finitely many such points so that all
faces in Omega_K are connected, and remove from Gamma_0 a small open interval about each of them, with closure in Omega_K. The unbounded component Omega_1 of the complement of the new graph contains all faces that lay in Omega_K. Let Gamma be the union of the
closed edges that have Omega_1 on at least one side. If x is in F, it is a limit of points of faces in Omega_K, so it lies on a closed edge that borders one of them (F has no isolated points, because g_K is continuous). So F is
contained in Gamma. The removal of the other edges does not change the unbounded component. QED

From now on Gamma is as in Lemma 1; diam Gamma <= 1 (scaling). V is the finite set of its vertices (end points, corners, branch points; no other points of the edges are common to two edges), so Gamma \ V is a finite union of open segments (edges).
C, c > 0 depend only on Gamma and ell. A ~ B means cA <= B <= CA. f_X(z) := log|z-X|.

## 4. Reduction to a Markov process

Fix j < N. *Choice of y and I.* A node is called exceptional if its distance to V is < delta/2. The nodes are delta-separated, so there are at most |V| exceptional nodes. I is the set of all i in (j,N] such that x_i is not exceptional.
Choose y in Gamma with |y-x_j| <= delta/4 and dist(y,V) >= c_0 delta, c_0 = c_0(Gamma) <= 1/8. Then |y-x_i| >= delta/2 for i > j. Put delta_1 = c_0 delta/8. So y and all x_i, i in I, have distance >= 8delta_1 from V.
If I is empty, then N-j <= |V|+1 and (3.1) is trivial. Let N' = max I and E_i = {x_m : m in I, m >= i} for j < i <= N'.

Let Z be a strong Markov process on Gamma, started at y, that hits every point of E_{j+1} in finite time almost surely. Let T_i = inf{s : Z_s in E_i}, p_i = P(Z_{T_i} = x_i) for i in I and p_i = 0 otherwise, and
    cost_i = E f_{x_i}(Z_{T_{i+1}}) - f_{x_i}(y)      (j < i < N').

**Lemma 2.** D(j,N) <= sum_{i in I, i < N'} (cost_i + ell p_i)^+ + C log(1/delta).

*Proof.* Let pi_i be the law of Z_{T_i} and H_i = int h_i dpi_i >= 0. E_{i+1} is a subset of E_i, so T_i <= T_{i+1}, and T_i < T_{i+1} only if Z_{T_i} = x_i. Hence pi_{i+1} >= pi_i - p_i delta_{x_i}. On K we have
h_{i+1} = h_i + M_{i+1} - M_i - f_{x_i}, h_i >= 0 and h_i(x_i) <= ell. So
    H_{i+1} - H_i = int h_i d(pi_{i+1}-pi_i) + M_{i+1} - M_i - int f_{x_i} dpi_{i+1} >= - ell p_i + M_{i+1} - M_i - cost_i - log|y-x_i| .
Sum over j < i < N'. Since H_{N'} = h_{N'}(x_{N'}) <= ell and H_{j+1} >= 0,
    M_{N'} - M_{j+1} - sum_{j<i<N'} log|y-x_i| <= ell + sum_{j<i<N'} (cost_i + ell p_i).
Replacing y by x_j on the left increases the left side by at most sum_i |y-x_j|/|x_j-x_i| <= sum_i delta/|x_i-x_j| <= C log(1/delta), because Gamma contains at most C t/delta nodes at distance <= t from x_j, t >= delta. If x_i is exceptional,
then p_i = 0 and cost_i <= - log|y-x_i| <= C log(1/delta) (diam Gamma <= 1). Finally M_{m+1} - M_m <= log diam K, and there are at most |V| indices in (N',N]; so D(j,N) differs from the corresponding quantity for N' by at most
C log(1/delta). QED

So Theorem 1 follows from

**Proposition 3.** There is a process Z as above with sum_{i in I, i < N'} (cost_i + ell p_i)^+ <= C log(1/delta).

## 5. The trace of planar Brownian motion on Gamma

Every z in Gamma \ V has two sides, and each side faces a component D of the complement of Gamma in the sphere; at least one of them is Omega. For a bounded Borel function f on Gamma let Hf be the harmonic extension to
all components (bounded at infinity). If f is C^2 near z, let A_0 f(z) be the sum of the two normal derivatives of Hf at z, directed into the domain. Then
    A_0 f(z) = pv int_Gamma (f(w)-f(z)) P(z,w) dw,   P(z,w) = sum P_{sigma sigma'}(z,w),  P_{sigma sigma'} = (1/2pi) d_n d_n' G_D(z,w) > 0,   (5.1)
dw = arclength, the sum is over all pairs (sigma,sigma') of a side of z and a side of w that face the same component D, G_D = Green function of D with the singularity -log. P is symmetric and P > 0. For a half-plane P_{sigma sigma'} = 1/(pi|z-w|^2).
Let mu be the equilibrium measure of Gamma, g its Green function, mu' the density: 2 pi mu'(z) = sum of d_n g(z) over the sides facing Omega; mu' > 0 on Gamma \ V.

**Lemma 4.** (a) A_0 f_X(z) = - 2 pi mu'(z) for X in Gamma, z in Gamma \ V, z != X.
(b) Let R be continuous on Gamma and C^2 on every closed edge, psi = (1/2pi) A_0 R. Then psi is integrable, int psi dw = 0 and int f_X psi dw = R(X) - int R dmu for X in Gamma.
(c) Let z in Gamma \ V, r > 0 smaller than the distance from z to the other edges and to V, J_r = Gamma n B(z,r), Gamma' = Gamma \ B(z,r), and let omega be the harmonic measure at z of the complement of Gamma'. If f is continuous on Gamma and C^2
near J_r, then int f domega - f(z) = (1/2pi) int_{J_r} g_{Gamma'}(z,s) A_0 f(s) ds, g_{Gamma'}(.,.) = Green function of the complement of Gamma'.

*Proof.* (a) Hf_X = log|.-X| in the bounded components and log|.-X| - g in Omega; the normal derivatives of log|.-X| on the two sides of z cancel. (b) u = HR is continuous on the sphere, harmonic off Gamma, |grad u| = O(|w-v|^{kappa-1} + log(1/|w-v|))
near v in V with some kappa >= 1/2 (Lemma 5(a)), so its distributional Laplacian is 2 pi psi dw with an integrable psi. u is bounded at infinity, so int psi = 0, and u - int log|.-w| psi(w)dw is a bounded harmonic function on C, i.e. the constant
u(infinity) = int R dmu. (c) Let h be the harmonic extension of f|Gamma' to the complement of Gamma'. h - Hf = 0 on Gamma' and its Laplacian is - A_0 f ds on J_r. QED

**Sectors.** Let r_0 > 0 be so small that for v in V the discs B(v,8r_0) are disjoint, B(v,8r_0) n Gamma is a union of k = k(v) >= 1 radii (rays), and every edge has length >= 16 r_0. For k >= 2 the components of B(v,8r_0) \ Gamma are k sectors S with
angles alpha_S > 0, sum = 2pi; for k = 1 there is one sector with alpha_S = 2pi. Put kappa_S = pi/alpha_S >= 1/2; let kappa_min >= 1/2 and kappa_max be the extreme values over all v and S. Two rays are called adjacent if they border a common
sector. d(z) = dist(z,V). For a side sigma of z let m_sigma(z) = |z-v|^{kappa_S-1} if |z-v| < r_0 and sigma faces the sector S at v, and m_sigma(z) = 1 if d(z) >= r_0.

**Lemma 5.** (a) Let u > 0 be harmonic in S n B(v,r), r <= 8r_0, with boundary values 0 on the two radii. There is A > 0 with d_n u(X) ~ A |X-v|^{kappa_S-1} for all X on these radii with |X-v| <= r/2.
(b) Let u > 0 be harmonic in a half-disc of radius r whose diameter lies in Gamma, z its centre, u = 0 on the diameter. Then d_n u(z') ~ d_n u(z) for |z'-z| <= r/2, and |(d/ds)^k d_n u(z')| <= C_k r^{-k} d_n u(z), k = 1, 2.
(c) Let z, w lie in B(v,4r_0), a = |z-v|, b = |w-v|, and let the sides sigma, sigma' face the same sector S at v, kappa = kappa_S. If sigma = sigma' (one side of one ray), P_{sigma sigma'}(z,w) ~ (ab)^{kappa-1}/(a^kappa-b^kappa)^2;
in the other cases P_{sigma sigma'}(z,w) ~ K_kappa(a,b) := (ab)^{kappa-1}/(a^kappa+b^kappa)^2.
(d) For all other pairs of sides that face the same component P_{sigma sigma'}(z,w) ~ m_sigma(z) m_sigma'(w); if sigma = sigma' is a side of one edge, we assume here that |z-w| >= r_0/4.
(e) mu'(z) ~ sum of m_sigma(z) over the sides facing Omega. In particular mu'(z) > 0.
(f) There is c_G in (0,1/4) such that Gamma n B(z,2c_G d(z)) lies in the edge of z and |P(z,w) - 2/(pi|z-w|^2)| <= C d(z)^{-2} for |w-z| <= c_G d(z).
(g) Let v in V, 0 < s <= 1, u >= 1. If |z-v| >= 2s, then P(z,{|w-v| <= s/u}) <= C u^{-kappa_min} P(z,{|w-v| <= s}); if |z-v| <= s/2, then P(z,{|w-v| >= us}) <= C u^{-kappa_min} P(z,{|w-v| >= s}). (P(z,B) := int_B P(z,w)dw.)
Moreover P(z,{|w-z| >= eta d(z)}) <= C_eta/d(z).

*Proof.* (b) is the Poisson formula of the half-disc (after reflection). (a) follows from (b) by the map (w-v)^{kappa_S}, which maps the sector onto a half-disc. (c) Let S' = S n B(v,8r_0). The kernel of S' is explicit up to constants
(the same map) and has the claimed size; G_{S'} <= G_D gives the lower bound. For the upper bound, P_{sigma sigma'} is the kernel of S' plus the mean over the arc |xi-v| = 8r_0 of d_n of the Poisson kernel of D at xi with respect to the
harmonic measure of S'; by (a) in both variables this is <= C (ab)^{kappa-1} <= C K_kappa(a,b). (d), (e): apply (a) in both variables; the constants A are bounded above and below by Harnack's inequality and compactness.
(f) reflection. (g) First claim: for |w-v| = b <= s <= |z-v|/2 every term of P(z,w) is comparable to a constant multiple of b^{kappa'-1} with the exponent kappa' of a sector at v; integrate. Second claim: let a = |z-v| <= s/2 and let sigma be a side of z
facing the sector S. The terms of P(z,.) with this sigma contribute ~ a^{kappa_S-1} s^{-kappa_S} to P(z,{|w-v| >= s}) (from Lemma 5(c)), and at most C a^{kappa_S-1}(us)^{-kappa_S} + C a^{kappa_S-1} <= C a^{kappa_S-1}(us)^{-kappa_S} to
P(z,{|w-v| >= us}), because us <= 1 (otherwise the set is empty). The last claim follows in the same way. QED

## 6. The compensating kernel psi_z

Fix numbers p, m_1 > 2 + kappa_max, m_1 >= 3, and a smooth F > 0 on (0,infinity) with F(x) = x^{m_1} for x <= 1/2 and F(x) = x^{-p} for x >= 2, and smooth functions eta = 1 on [0,1], eta = 0 on [2,infinity), 0 <= eta <= 1.
For z in Gamma \ V let d = d(z), e(z) the edge of z, tau the unit tangent, and q_z(X) = Re( tau^2/(X-z)^2 ). Then (d/ds)^2 log|z+s tau-X| = - q_z(X) at s = 0, and q_z(X) = |X-z|^{-2} for X in e(z). *Slack function* S_z >= 0:
  if d < r_0 and v is the vertex next to z:  S_z(X) = d^{-2} F(|X-v|/d) eta(|X-v|/r_0) for X in e(z), S_z = 0 on Gamma \ e(z);
  if d >= r_0:  S_z(X) = a fixed function on e(z), smooth and positive inside e(z), equal to |X-v|^{m_1} near the end points v of e(z); S_z = 0 on Gamma \ e(z).
Let 0 < c_* < c_G/8, chi_0 smooth, chi_0(r) = 0 for r <= c_*/2, chi_0(r) = 1 for r >= c_*, 0 <= chi_0' <= 3/c_*, chi_z(X) = chi_0(|X-z|/d), 0 < c_1 < 1 and
    R_z = chi_z (q_z - c_1 S_z) - a_z d^{-2} (1-chi_z),   int R_z dmu = 0 (this defines a_z),   psi_z = (1/2pi) A_0 R_z.             (6.1)

**Lemma 6.** int S_z dmu <= C mu'(z)/d, and |A_0[chi_z S_z](w)| <= (C/d) P(z,w) for w in Gamma \ V, |w-z| >= 2c_* d.

*Proof.* If d >= r_0, both claims follow from the behaviour |X-v|^{m_1} of S_z at the end points of e(z), as in the following case, with d replaced by 1. Let d < r_0, x = |X-v|. For a side sigma of e(z) that faces the sector S at v, kappa = kappa_S < p,
    int d^{-2} F(x/d) x^{kappa-1} dx <= C d^{kappa-2} = C d^{-1} m_sigma(z).                                              (6.2)
With Lemma 5(e) this is the first claim. For the kernels in Lemma 5(c) we have
    int d^{-2} F(x/d) K_kappa(x,b) dx <= C d^{-1} K_kappa(d,b)   (b > 0).                                                  (6.3)
By scaling let d = 1. If b <= 1, the parts x <= b, b <= x <= 1, x >= 1 of the integral are at most C b^{m_1-1}, C b^{kappa-1}, C b^{kappa-1}, and K(1,b) ~ b^{kappa-1}. If b >= 1, the parts x <= b and x >= b are at most C b^{-kappa-1} and
C b^{-p-1}, and K(1,b) ~ b^{-kappa-1}.
*w not on e(z).* Then chi_z S_z(w) = 0 and 0 <= A_0[chi_z S_z](w) <= int S_z(X) P(X,w) dX. By (6.3) for the pairs of sides as in Lemma 5(c) and (6.2) for those in Lemma 5(d) this is <= (C/d) P(z,w).
*w on e(z).* Let b = |w-v|. If b >= 4r_0, S_z vanishes near w and the same argument applies. Let b < 4r_0, S^ = d^{-2}F(b/d). On B(w,b/4), |S_z^{(k)}| <= C b^{-k} S^, k <= 2 (for b >= r_0 with S^ replaced by d^{p-2}, which is ~ S^); by Lemma 5(f)
the part of the integral pv int (chi_z S_z(X) - chi_z S_z(w)) P(w,X) dX over B(w,b/4) is <= C S^/b (note |w-z| >= 2c_* d; if B(w,b/4) meets the set chi_z < 1, then b ~ d and the bound is the same). The part over the complement of B(w,b/4) lies between - C S^/b
and int_{|X-w| >= b/4} S_z(X)P(X,w)dX <= (C/d) P(z,w), as before. Finally S^/b <= (C/d) K_kappa(d,b) <= (C/d) P(z,w): for b <= d the left side is d^{-3}(b/d)^{m_1-1} and the right side ~ d^{-3}(b/d)^{kappa-1}; for b >= d they are
d^{p-2} b^{-p-1} and ~ d^{kappa-2} b^{-kappa-1}. QED

**Lemma 7.** If c_* and then c_1 are small enough (depending on Gamma), then for all z in Gamma \ V, d = d(z):
(i) 1/(2c_*^2) <= a_z <= 5/c_*^2;  (ii) int f_X psi_z dw = R_z(X) for X in Gamma, int psi_z dw = 0;  (iii) psi_z(w) >= c d^{-3} for |w-z| <= c_* d/4;  (iv) |psi_z(w)| <= (C_1/d) P(z,w) for all w != z in Gamma \ V.

*Proof.* R_z is continuous on Gamma and C^2 on every closed edge (S_z vanishes of order >= 3 at the vertices), so (ii) is Lemma 4(b). For a C^2 function phi on |t| <= c_* d put L[phi] = int log|t| (d/dt)^2[ (1-chi_0(|t|/d)) phi(t) ] dt. Integration
by parts gives L[1] = m_0/d with m_0 = 2 int chi_0'(r) dr/r in [2/c_*,4/c_*], L[t] = 0 and L[t^2 e(t)] = - int (1-chi_0(|t|/d)) e(t) dt. By Taylor's formula
    |L[phi] - (m_0/d) phi(0)| <= 2c_* d sup|phi''|.                                                                  (6.4)
*Two identities.* For zeta = z+s tau, |s| small, int log|X-zeta| dmu(X) = log cap Gamma. Write mu = (1-chi_z)mu + chi_z mu with z fixed in chi_z and differentiate twice with respect to s at s = 0; for the first part move the derivatives to
the density of mu. This gives
    int chi_z q_z dmu = L[ mu'(z+t tau) ].                                                                           (6.5)
Let w' be a point of a component D and omega_{w'} its harmonic measure. For zeta as above int log|X-zeta| domega_{w'}(X) = log|w'-zeta| (minus g(w') if D = Omega), so in the same way H[chi_z q_z](w') = q_z(w') + L[ density of omega_{w'} at z+t tau ].
Let w' tend to w in Gamma \ V, |w-z| >= 2c_* d, take the normal derivatives on the two sides of w and add them. Those of q_z, which is smooth near w, cancel, and we get
    A_0[chi_z q_z](w) = L[ P(w,z+t tau) ].                                                                           (6.6)
(i) mu' is, near z, the normal derivative of positive harmonic functions that vanish on the edge; by Lemma 5(b) with r = c_G d, |(mu')''| <= C d^{-2} mu'(z). So by (6.4), (6.5) int chi_z q_z dmu = (mu'(z)/d)(m_0+O(c_*)). Also
int (1-chi_z)dmu = d mu'(z) m_1' (1+O(c_*)), m_1' = 2 int (1-chi_0) dr in [c_*,2c_*]. With Lemma 6: a_z = (m_0/m_1')(1+O(c_*)) + O(c_1/c_*), and m_0/m_1' is in [1/c_*^2,4/c_*^2]. Choose c_*, then c_1.
(iii) If X is not in e(z), then |X-z| >= c_G d and q_z(X) >= -(c_G d)^{-2} >= - a_z/(4d^2) if c_* is small; on e(z) q_z > 0; and c_1 S_z <= C c_1 d^{-2} <= a_z/(4d^2). Hence R_z + a_z d^{-2} = chi_z ( q_z + a_z d^{-2} - c_1 S_z ) >= chi_z a_z/(2d^2)
on Gamma, with value 0 for |X-z| <= c_* d/2. For |w-z| <= c_* d/4 we get psi_z(w) = (1/2pi) int (R_z(X)+a_z d^{-2}) P(w,X)dX >= (a_z/(4pi d^2)) int chi_z P(w,X)dX >= c d^{-3}.
(iv) Let |w-z| >= 2c_* d. By (6.6), (6.4) and Lemma 5(b), applied to P(w,.) near z with r = c_* d, |A_0[chi_z q_z](w)| <= (C/d)P(w,z). Next A_0[1-chi_z](w) = int (1-chi_z(X))P(w,X)dX <= C d P(w,z). With Lemma 6 this gives (iv). For |w-z| <= 2c_* d,
R_z is bounded by C d^{-2} and its derivatives of order k <= 2 near w by C d^{-2-k}, so |psi_z(w)| <= C d^{-3}, while P(z,w) >= c d^{-2}. QED

## 7. The process

Let eps > 0 be small, then rho_0 > 0 small, rho = rho_0 d(z), and let omega^u_z be the harmonic measure at z of the complement of Gamma \ B(z,u rho). Put
    A f(z) = eps d(z) f''(z) + (1/rho) int_1^2 ( int f domega^u_z - f(z) ) du + eps d(z) int f psi_z dw,     z in Gamma \ V.      (7.1)

**Lemma 8.** Let eps and then rho_0 be small enough. (a) A f(z) = eps d f''(z) + int (f(w)-f(z)) J(z,w)dw with J >= 0 and J(z,w) ~ P~(z,w), where P~(z,w) = P(z,w) for |w-z| >= c_* d/4 and P~(z,w) = d^{-2} for |w-z| < c_* d/4. So int J(z,w)dw <= C/d.
(b) For all X in Gamma, X != z,
    A f_X(z) <= - c_2 d s_z(X),    s_z = (1-chi_z)|X-z|^{-2} + chi_z S_z >= 0 .                                       (G)

*Proof.* (a) Let r = u rho, J_r = Gamma n B(z,r), Gamma' = Gamma \ B(z,r), k_u = density of omega^u_z. Lemma 4(c) for functions that vanish near J_r gives
    k_u(w) = (1/2pi) int_{J_r} g_{Gamma'}(z,s) P(s,w) ds.                                                            (7.2)
B(z,r) does not meet Gamma', so g_{Gamma'}(z,s) >= log(r/|s-z|) and int_{J_r} g_{Gamma'}(z,s)ds >= 2r. Since Gamma' contains two segments of length >= r at the distance r from z, g_{Gamma'}(z,s) <= C(1+log(r/|s-z|)), and
<= C((r-|s-z|)/r)^{1/2} for |s-z| >= r/2. If |w-z| >= c_* d/4, then P(s,w) = P(z,w)(1+O(rho_0)) on J_r, and (rho/4)P(z,w) <= k_u(w) <= C rho P(z,w). For r < |w-z| < c_* d/4 we get k_u(w) <= C/r + C r^{-1/2}(|w-z|-r)^{-1/2}, so
int_1^2 k_u(w)du <= C/rho. With Lemma 7(iii),(iv) and eps <= 1/(8C_1) this proves (a); the constants may depend on eps and rho_0.
(b) If |X-z| >= 2rho, then X is in Gamma' for all u in [1,2] and int f_X domega^u_z - f_X(z) = - g_{Gamma'}(z,infinity) <= 0. The other terms of (7.1) are eps d (R_z(X)-q_z(X)) = - eps d [ (1-chi_z)(q_z+a_z d^{-2}) + c_1 chi_z S_z ](X), and
q_z(X) = |X-z|^{-2} where chi_z < 1. If |X-z| < 2rho, the middle term is <= (C/rho)(1+log^+(rho/|X-z|)) (Green function of the complement of Gamma'), and the rest is <= - eps d |X-z|^{-2} = - (eps/rho_0)(rho/|X-z|)^2/rho. So the sum is
<= - (eps/2) d|X-z|^{-2} if rho_0 <= c eps. QED

**Definition of Z.** Let Gamma_0 = {z in Gamma: d(z) > delta_1}. In Gamma_0 the process is the diffusion with generator eps d f'' along the edges with jumps of intensity J(z,w)dw. When Z comes to a point z with |z-v| <= delta_1, v in V (continuously or by a
jump), it is moved at once to a random point with the law e_z = harmonic measure at z of the complement of Gamma \ B(v,2delta_1); this is repeated if the new point also has a distance <= delta_1 from V, which has probability <= 1/2.
These moves are called re-entrances; they are counted among the jumps. On Gamma_0 all coefficients are bounded and bounded below, so Z is a well-defined strong Markov process and hits every given point of Gamma_0 in finite time almost surely.
For X in Gamma with dist(X,V) >= 2delta_1 a re-entrance changes f_X in the mean by - g_{Gamma\B(v,2delta_1)}(z) <= 0, and for X = v' in V a re-entrance at v != v' does the same. With (G):

**(SM)** For X in Gamma with dist(X,V) >= 2delta_1, f_X(Z_s) is a supermartingale up to the entrance into any neighbourhood of X. For v in V, L(Z_s), L(z) := log|z-v|, is a supermartingale as long as |Z_s-v| > delta_1.

The density of e_z at w, |w-v| >= 3delta_1, is by the argument of (7.2) <= C delta_1 P(z_1,w), and it is >= c delta_1 P(z_1,w) if |z-v| = delta_1; here z_1 is a point with |z_1-v| = delta_1. So Lemma 5(g) holds for re-entrances, too.

**Lemma 9.** There are M > 8 and c > 0 with the following properties. Let v in V, z in Gamma_0, s = |z-v| <= r_0, and theta = inf{u: |Z_u-v| is not in [s/M,Ms]}.
(a) For every ray e at v and every s' in [max(s/8,8delta_1), 8s], s' <= 4r_0, there is an event of probability >= c on which Z jumps, before theta and before the time s, to a point w of {w in e: s'/2 <= |w-v| <= s'} such that the law of w
on this event has a density ~ 1/s there. (b) From a point w in e, |w-v| ~ s, |w-v| >= 4delta_1, Z covers {w' in e: |w'-w| <= |w-v|/4} before its first jump with probability >= c; and with probability >= 1/2 it neither jumps nor leaves
this set before the time cs. (c) Let e_0 be a point with |e_0-v| in [s/8,8s] and dist(e_0,V) >= 8delta_1. Then P_z(Z hits e_0 before theta) >= c.

*Proof.* (b) and the behaviour under scaling are clear, since the diffusion coefficient is ~ s and the jump rate <= C/s. If z' and w lie on adjacent rays (or on the same ray, |z'-w| >= cs), at distances ~ s from v, then J(z',w) >= c/s^2 by
Lemma 5(c). So Z can go from ray to ray, at distances ~ s, with at most k(v)+1 jumps, each with probability >= c before a time cs; (if s is close to delta_1, the first jump may be a re-entrance or a jump to the distance 8delta_1). This is (a).
(c) follows from (a), (b). QED

## 8. The first nodes at their scale

**Lemma 10.** Let v in V, E in {d >= 8delta_1} finite, T its hitting time, e_0 in E, |e_0-v| <= r_0, o = log|e_0-v|. Then for every z in Gamma
    E_z ( L(Z_T) - o )^+ <= (L(z)-o)^+ + C.

*Proof.* If Z jumps from a point z' with L(z') <= o into {L > o}, then, given this event, E(L(Z)-o)^+ <= C, and P(L(Z) > o+1+h) <= Ce^{-kappa_min h}; if it jumps from {L > o} into {L <= o}, then E(o-L(Z)) <= C. This is Lemma 5(g). (All
L are <= 0, and jumps to distance >= r_0 have probability <= C e^{kappa_min o}.) Let tau be the first time with L(Z) <= o. If L(z) = o+lambda > o, L(Z) is a supermartingale up to tau and T, hence
E[(L(Z_T)-o)^+; T < tau] <= E(L(Z_{T and tau})-o) + E(o-L(Z_tau))^+ <= lambda + C. After tau the process crosses the level o upwards N times before T. After each crossing it is with probability >= 1/2 at a point with L <= o+C, and from there it
hits e_0 with probability >= c before it goes back below o-C or above o+2C (Lemma 9(c), applied a bounded number of times); so E N <= C. After each upward crossing we apply the first part of the proof with the new lambda, E lambda <= C. QED

**Definition.** Fix eta > 0 small. For i in I, i < N', let X = x_i, d_X = d(X), xi_i = dist(x_i,E_{i+1}). x_i is an *L-node* if xi_i > eta d_X.

**Lemma 11.** The sum of (cost_i + ell p_i)^+ over all L-nodes is <= C log(1/delta).

*Proof.* Two L-nodes on the same ray at v with |x-v| in [t,2t] have a distance >= eta t. So there are at most C for each ray and each dyadic t >= delta_1, and at most C log(1/delta) in all. Hence the terms ell p_i are harmless. *The terms near y.*
Let us show first
    f_X(y) >= max(L(y),log d_X) - C - 1_{|y-X| <= d_X/2} log(d_X/|y-X|)                                                  (8.1)
if v is the vertex next to X and d_X = |X-v|: if |y-X| >= d_X/2, then |y-v| <= |y-X|+d_X <= 3|y-X|. The last terms in (8.1) have a sum <= C log(1/delta): if xi_i <= 2|y-x_i|, then |y-x_i| >= eta d_X/2 and the term is <= C; otherwise
dist(y,E_i) = |y-x_i| and dist(y,E_{i+1}) >= xi_i - |y-x_i| >= xi_i/2 >= eta d_X/2, so the term is <= C + log( dist(y,E_{i+1})/dist(y,E_i) ), and these terms telescope (dist(y,E_i) >= delta/2).
*L-nodes with d_X >= r_0/2.* There are at most C, and cost_i <= - f_X(y).
*L-nodes with d_X < r_0/2.* Fix the vertex v next to X. Since |Z_T-X| <= |Z_T-v|+d_X, (8.1) gives, with l_X = log d_X, L_0 = L(y) and T = T_{i+1},
    cost_i <= E max(L(Z_T),l_X) - max(L_0,l_X) + C + 1_{|y-X| <= d_X/2} log(d_X/|y-X|).                                (8.2)
Let O_i = {log|e-v| : e in E_{i+1}, |e-v| <= r_0} and a_i = max{o in O_i: o <= L_0}, b_i = min{o in O_i: o >= L_0} (a_i = -infinity, b_i = 0 if there is no such o). All L <= 0. We use Lemma 10.
(1) L_0 <= l_X <= b_i: E max(L(Z_T),l_X) <= b_i + E(L(Z_T)-b_i)^+ <= b_i + C (trivial if b_i = 0). So cost_i <= (b_i - l_X) + C + (last term of (8.2)). For the next index (E_i in place of E_{i+1}) b_{i-1} = l_X.
(2) L_0 <= b_i < l_X: E max(L(Z_T),l_X) <= l_X + E(L(Z_T)-b_i)^+ <= l_X + C.  So cost_i <= C + (last term).
(3) a_i <= l_X < L_0, a_i > -infinity: E max(L(Z_T),l_X) <= l_X + E(L(Z_T)-a_i)^+ <= l_X + (L_0-a_i) + C. So cost_i <= (l_X-a_i) + C + (last term), and a_{i-1} = l_X.
(4) l_X < a_i <= L_0: E max(L(Z_T),l_X) <= a_i + E(L(Z_T)-a_i)^+ <= L_0 + C. So cost_i <= C + (last term).
(5) l_X < L_0, a_i = -infinity: cost_i <= - L_0 + C + (last term) <= C log(1/delta) + (last term). This happens at most once for each v, because afterwards a_{i-1} > -infinity.
The numbers b_i - l_X in (1) and l_X - a_i in (3) telescope, since b_i is non-decreasing and a_i non-increasing in i, and all finite values lie in [log(8delta_1),0]. QED

## 9. Nodes close to later nodes

Let xi = xi_i <= eta d_X, X = x_i, and let p in E_{i+1} be a nearest later node, |p-X| = xi; p is on the edge of X. Use the coordinate on this edge with X = 0, p = -xi. If E_{i+1} has points in (0,c_3 d_X), let g be the
nearest one, otherwise g = c_3 d_X; so g >= xi. Let I_i = (-xi,g), eta_1 > 0 small, eta = eta_1 c_3. x_i is called *creeping* if xi <= eta_1 g and *splitting* if xi > eta_1 g. In the second case g < xi/eta_1 <= c_3 d_X, so both end points of I_i
belong to E_{i+1}, and |I_i| <= (2/eta_1)xi. The constants are chosen in the order c_3, then (depending on ell) eta_1.

*Excursions.* For w in I_i let e be the first time when Z leaves I_i or jumps, and zeta(w) = E_w f_X(Z_e) - f_X(w). Before e, Z is a diffusion without drift with coefficient ~ d_X, killed at a rate <= C/d_X. So
P_w(jump at e) <= C(w+xi)(g-w)/d_X^2 <= C c_3^2 ((w+xi)/g)((g-w)/(g+xi)), P_w(Z_e = -xi) >= (g-w)/(g+xi) - P_w(jump at e), and E_w[log^+(|Z_e-X|/g); jump at e] <= C P_w(jump at e) log(2d_X/g). Hence
    zeta(w) <= log(g/|w|) - (1 - C c_3^2 (w+xi)/g) ((g-w)/(g+xi)) log(g/xi) + C c_3 .                                  (9.1)
For w > 0 the right side is at most - log(w/xi) + (1+C c_3^2)((w+xi)/g) log(g/xi) + C c_3, a convex function of w. It follows that zeta(w) <= C + log^+(xi/|w|) for all w in I_i (for w >= g/2 drop the negative term in (9.1); for w < 0
use (g-w)/(g+xi) >= 1-xi/g; C depends on eta_1 for splitting nodes and does not for creeping nodes). Moreover there is C' = C'(ell) such that for creeping nodes, if eta_1 is small enough,
    zeta(w) <= - ell - 1   for C'xi <= w <= g/2 ;                                                                      (9.2)
the convex function is <= - log C' + 2 at w = C'xi and <= - (1/4)log(g/xi) + 2 at w = g/2 when g/xi >= 1/eta_1 is large.

*Entrance density.* Let G(z)dz = E int_0^{T_{i+1}} 1{Z_s in dz} ds. The points w in {d >= 4delta_1} to which Z jumps before T_{i+1} have the density a(w) = int G(z)J(z,w)dz + (re-entrances). After a re-entrance at v, Z stays with probability >= c
for a time >= c delta_1 in {delta_1 < |z-v| < 3delta_1}, where it does not meet E_{i+1}. So the expected number of re-entrances at v is <= (C/delta_1) int_{|z-v|<3delta_1} G(z)dz, and with Lemma 8(a) and the bound of the density of e_z
we get a(w) ~ int G(z) P~(z,w)dz. Since w -> P~(z,w) is constant on I_i up to a factor C (Lemma 5(b)), sup a <= C inf a on I_i.

**Lemma 12 (creeping nodes).** cost_i + ell p_i <= 1_{|y-x_i| <= C'xi_i} ( C + log^+(xi_i/|y-x_i|) ) if x_i is creeping and eta_1 is small.

*Proof.* Consider the excursions that begin when Z enters (-xi,g/2] (or at y, if y is there) and end when Z leaves I_i or jumps. Outside of them f_X(Z) is a supermartingale by (G), (SM). So cost_i <= E sum_k zeta(w_k) with the starting points w_k,
and p_i <= P(there is an excursion). Z can enter (-xi,g/2] without a jump only at g/2, since it is stopped at -xi in E_{i+1}; there zeta+ell <= -1. The excursions that begin with a jump contribute int_{-xi}^{g/2} (zeta+ell) a dw <=
(inf a) ( C int_{-xi}^{C'xi} (C+ell+log^+(xi/|w|))dw - (g/2-C'xi) ) <= 0 if g/xi >= 1/eta_1 is large. An excursion that begins at y contributes <= 0 if y-X >= C'xi and else <= C + log^+(xi/|y-X|). QED

**Lemma 13 (splitting nodes).** Let g_i = |I_i| and C' >= 1/eta_1. If x_i is splitting, then
    cost_i + ell p_i <= E int_0^{T_i} 1{Z_s not in I_i} [ C g_i P~(Z_s,x_i) - c_2 d(Z_s) s_{Z_s}(x_i) ] ds + 1_{|y-x_i| <= C'xi_i} ( C + log^+(xi_i/|y-x_i|) ).     (9.3)

*Proof.* Now the excursions begin when Z enters I_i, which is only possible by a jump (or at y). While Z is outside I_i, f_X(Z) changes in the mean by at most int A f_X(Z_s)ds. So by (G)
cost_i + ell p_i <= C g_i sup_{I_i} a + 1_{y in I_i}(C+log^+(xi/|y-X|)) - c_2 E int_0^{T_{i+1}} 1{Z_s not in I_i} d(Z_s) s_{Z_s}(X) ds,  g_i sup a <= C g_i int G P~(.,X)dz.
The part of the last integral over I_i is <= C d_X^{-2} E(time in I_i) <= C d_X^{-2}(g_i^2/d_X)( int_{I_i} a + 1_{y in I_i} ); multiplied by g_i it is absorbed, since g_i/d_X is small. This is (9.3) with T_{i+1} instead of T_i.
If T_i < T_{i+1}, then Z_{T_i} = X. From X the process leaves I_i by a jump with probability <= C(g_i/d_X)^2, and each time when it is in I_i it hits an end point of I_i before the next jump with probability >= 1/2. Since g_i P~(z,X) <=
C int_{I_i} J(z,w)dw for z not in I_i, E int_{T_i}^{T_{i+1}} 1{Z_s not in I_i} C g_i P~(Z_s,X)ds <= C p_i (g_i/d_X)^2; and p_i <= E(number of entrances into I_i before T_i) + 1_{y in I_i} <= C E int_0^{T_i} 1{Z_s not in I_i} g_i P~(Z_s,X)ds + 1_{y in I_i}.
QED

**Lemma 14.** The sum of C + log^+(xi_i/|y-x_i|) over all i in I, i < N', with |y-x_i| <= C'xi_i is <= C log(1/delta).

*Proof.* If i < k are two such indices with |y-x_i|, |y-x_k| in [t,2t], then |x_i-x_k| >= xi_i >= t/C'. So there are at most C of them for each dyadic t in [delta/4,1]. If xi_i > 2|y-x_i|, then dist(y,E_i) = |y-x_i| and dist(y,E_{i+1}) >= xi_i/2, so
the logarithms telescope. QED

## 10. Summation over the splitting nodes

For v in V, a ray e at v and t = 2^{-k}r_0 >= 8delta_1, k = 0,1,..., let R = R(v,e,t) = {w in e: t/2 <= |w-v| <= t}. The rest of Gamma, where d >= r_0/2, is divided into at most C segments of length <= r_0/16; for these *big* regions put t = r_0. There are at most
C log(1/delta) regions, and every x_i, i in I, is in one of them. For a big region put N_y(R) = 0; for R = R(v,e,t) put N_y(R) = min( |log_2(|y-v|/t)|, log_2(r_0/t) ). Then
    sum_R e^{-lambda N_y(R)} <= C(lambda)    for every lambda > 0.                                                       (10.1)

**Lemma 15.** There are lambda, c' > 0 such that for every splitting node x_i in R with 2^{-n-1} < g_i/t <= 2^{-n}, n >= 0:
    cost_i + ell p_i <= C 2^{-n} ( e^{-c'n} + e^{-lambda N_y(R)} ) + 1_{|y-x_i| <= C'xi_i}( C + log^+(xi_i/|y-x_i|) ).

*Proof.* Let U = {w : w on the edge of x_i, |w-x_i| <= t/16}. Since d_X ~ t, g_i P~(z,x_i) <= C (g_i/t) int_U P~(z,w)dw <= C (g_i/t) int_U J(z,w)dw for all z (Lemma 5(b),(f), Lemma 8(a)). After a jump into U the process hits x_i before its next jump with
probability >= c (Lemma 9(b)). So the mean number of jumps into U before T_i is <= C pi_i, pi_i = P(Z jumps into U before T_i), and the first term in (9.3) contributes at most C 2^{-n} pi_i. For a big region we use pi_i <= 1; the claim follows since
N_y(R) = 0. Let R = R(v,e,t). For N >= 0 with 2^N t <= r_0 put W_N = {z in Gamma: 2^{-N}t <= |z-v| <= 2^N t} and
    gamma_i(N) = E int_0^{T_i} 1{Z_s in e, Z_s in W_N, Z_s not in I_i} |Z_s-v|^{-1} ds .
If z in e and |z-v| = 2^k t <= r_0, |k| <= N, then d(z) s_z(x_i) >= c d(z)^{-1} 2^{-C_0 N}, C_0 = max(p,m_1): this is clear where s_z(x_i) = |x_i-z|^{-2}/2 or more, and otherwise s_z(x_i) >= S_z(x_i)/2 = F(|x_i-v|/|z-v|)/(2|z-v|^2).
So (9.3) gives, with A_y for the last term of (9.3),
    cost_i + ell p_i <= C 2^{-n} pi_i - c 2^{-C_0 N} gamma_i(N) + A_y    for all N >= 0 with 2^N t <= r_0.                   (10.2)

*Claim.* There are lambda_0 > 0 and C_1' such that pi_i <= C ( e^{-lambda_0 N} + gamma_i(N+C_1') ) for all N >= 0 with N+C_1' <= N_y(R).

The lemma follows from the claim: let N = min( n/(4C_0), N_y(R) ) - C_1' - 1 (rounded down). If N < 0 or n <= n_0, use pi_i <= 1; then e^{-c'n} or e^{-lambda N_y(R)} is bounded below. Otherwise C 2^{-n} gamma_i(N+C_1') is not larger than
c 2^{-C_0(N+C_1')} gamma_i(N+C_1') if n_0 is large, and (10.2) with N+C_1' in place of N gives cost_i + ell p_i <= C 2^{-n} e^{-lambda_0 N} + A_y.

*Proof of the claim.* By the choice of N_y(R), 2^N t <= r_0 and y is not in the interior of W_N. We follow the path up to T_i and define times 0 = theta_0 < theta_1 < ... . If Z_{theta_m} is not in W_N, theta_{m+1} is the first entrance into W_N (or T_i).
If z = Z_{theta_m} is in W_N, s = |z-v|, let theta_{m+1} be the first time u > theta_m when |Z_u-v| is not in [s/M',M's], or u = T_i, or Z has spent since theta_m the time c_0 s in e \ I_i. In the last case we say that a *good event* has occurred.
(1) If Z_{theta_m} is in W_N, then with probability >= c_9 the step ends with T_i or with a good event. By Lemma 9(a) Z jumps with probability >= c to a point w of e at a distance ~ s from v whose law has a density ~ 1/s; w is not in I_i with
conditional probability >= 1/2, because |I_i| <= 2c_3 d_X with c_3 small. From w it cannot enter I_i before T_i, since the end points of I_i belong to E_i. By Lemma 9(b) it stays with probability >= 1/2 for the time c_0 s near w on e, unless T_i occurs.
(2) The increments log|Z_{theta_{m+1}}-v| - log|Z_{theta_m}-v| have, conditionally on the past, exponential tails (Lemma 5(g)); the same holds for the distance between log|Z-v| and the nearer end of [log(2^{-N}t),log(2^N t)] at an entrance into W_N.
Call the part of the path between an entrance into W_N and the next exit from W_N, or T_i, or a good event, or a jump into U, an *attempt*. By (1) every attempt ends with T_i or a good event or in U with probability >= c, so the mean number of
attempts before T_i or the first good event is <= C. In an attempt that ends in U without a good event, the sum of the entrance depth and of the absolute values of the increments is at least N log 2 - C. Let q_m be the event that the first m steps of the
attempt end neither with T_i nor with a good event. By (1), (2) and the Cauchy-Schwarz inequality, for small lambda_0 > 0 the conditional expectation of 1_{no T_i, no good event} e^{lambda_0 |increment|} in each step is at most
(1-c_9)^{1/2} (E e^{2 lambda_0|increment|})^{1/2} <= 1 - c_9/4. Hence the probability that an attempt ends in U without a good event is at most C e^{-lambda_0 N} sum_m (1-c_9/4)^m <= C e^{-lambda_0 N}. So
    pi_i <= C e^{-lambda_0 N} + P(there is a good event before T_i).
Different good events use disjoint time intervals, and each of them contributes at least c to int 1{Z_s in e \ I_i, Z_s in W_{N+C_1'}} |Z_s-v|^{-1} ds, 2^{C_1'} >= M'. So the last probability is <= C gamma_i(N+C_1'). QED

*Proof of Proposition 3.* The L-nodes: Lemma 11. The creeping nodes: Lemmas 12 and 14. For the splitting nodes the terms A_y are treated by Lemma 14. Let R be a region and n >= 0. If i < k belong to splitting nodes in R with g_i/t, g_k/t in (2^{-n-1},2^{-n}],
then |x_i-x_k| >= xi_i >= eta_1 g_i/2 >= c 2^{-n} t. So there are at most C 2^n of them, and by Lemma 15 they contribute at most C(e^{-c'n} + e^{-lambda N_y(R)}). Since g_i >= xi_i >= delta, only n <= C log(1/delta) occur. The sum over n is
<= C + C log(1/delta) e^{-lambda N_y(R)}, and the sum over the at most C log(1/delta) regions is <= C log(1/delta) by (10.1). QED

This proves Theorem 1.

## 11. Remarks

1. *What is used about the sequence.* Only |x_i-x_k| >= delta, h_i >= 0 at the nodes and h_i(x_i) <= ell. The constant in D(j,N) <= C log(1/delta) depends on Gamma and ell only.
2. *x_0 not on F.* For j >= 1 the node x_0 does not enter. For j = 0 start the process with the harmonic measure omega_y of y = x_0 (complement of Gamma) as initial law; this changes the mean of f_X, X in Gamma, by -g(y) or 0, and the logarithms
in Lemmas 11, 12, 14 are integrable with respect to omega_y. So Theorem 1 holds if x_j is on F for j >= 1, which is automatic for tau = 1 (maximum principle).
3. *Difference to constructor_B.md.* There the slack function was positive on all of Gamma; this is impossible at general branch points: a_z >= 0 forces
int S_z dmu <= C mu'(z)/d, and for z on the stem of a T, mu'(z) ~ d while mu of the bar at the scale d is ~ d, so S_z ~ d^{-2} on the bar is not allowed. Here
the slack is only on the ray of z, and Lemma 15 replaces the Lyapunov functions.
4. *Not treated:* curved sides. For a smooth arc gamma one should take q_z(X) = -(d/ds)^2 log|gamma(s)-X|, which is again harmonic in X on both sides of Gamma, so (6.6) persists; the kernel estimates of Lemma 5 need conformal maps of piecewise smooth
domains. I did not write this. Two-dimensional sets (dusts, carpets) are not covered: the process must hit points.

## 12. Steps that an auditor should attack first

1. (6.5), (6.6) and the sign of a_z (Lemma 7(i),(iii)). 2. (6.3) and the case "w on e(z)" in Lemma 6. 3. Lemma 8(b), |X-z| < 2rho. 4. Lemma 10: undershoot and the number of crossings. 5. Lemma 11, cases (1)-(5) and the telescoping.
6. Lemma 12: entrance only by jumps or at g/2; average over the entrance density. 7. Lemma 13: T_i in place of T_{i+1}. 8. The claim in the proof of Lemma 15 (attempts, exponential moments). 9. Lemma 1 (cuts in the complement of F).

## 13. Proposed text for the problem sheet (LaTeX)

```latex
\textbf{Finite unions of segments.} Let $K$ be uniformly perfect and suppose that its outer boundary $F$ is contained in a finite union of line
segments; for instance $K$ is a polygon, possibly with re-entrant corners, the letter~T, or a star. Then for every $\tau$-Leja sequence of $K$ with
points on $F$ we have $\Lambda_n\le Cn^C$ and $|w_n'(x_k)|\ge n^{-C}\|w_n\|_K$ for $0\le k<n$, $n\ge2$. The reference measures are the hitting distributions
of a jump diffusion on a graph $\Gamma\supset F$ whose generator $A$ satisfies $A_z\log|X-z|\le0$ for all $X\in\Gamma\setminus\{z\}$, with a strict
inequality for $X$ on the edge of~$z$. (Proved by one constructor; not yet audited.) \emph{Still open:} curved boundaries with re-entrant corners or
branch points, general quasicircles, and all uniformly perfect sets.
```
