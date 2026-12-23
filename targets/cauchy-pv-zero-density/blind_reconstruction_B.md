Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): localized Radó theorem and complex measures with vanishing principal-value Cauchy transform

Target `cauchy-pv-zero-density`, problem N054. Brief: `blind_statements_B.md` (hypotheses and conclusions only).
Started 15:49 PT, Monday 21 December 2026; the time of the last edit is at the end.

## 0. Verdicts

| Claim | Verdict | What the proof uses |
|---|---|---|
| **R** (localized Radó theorem) | **VALID** | self-contained: a log inequality for positive densities (Section 3), Hahn-Banach and an exhaustion argument (Section 4) |
| **A** (uniqueness at points of zero density) | **VALID** | R, and smearing the measure off a compact set at the scale of the distance to it (Section 5) |
| **B** (structure) | **VALID**; "without atoms" is redundant | A, the Tb theorem of Nazarov-Treil-Volberg for complex bounded b, the Melnikov-Verdera identity, Léger's theorem (Section 6) |
| **N** (novelty) | nothing found in print: NEW AS FAR AS WE CAN TELL | time-limited search (Section 8) |

**The idea.** R for complex measures follows from R for positive measures by a soft duality argument. No information on the phase of the measure is needed.
The positive case is item (1) of the sheet. The brief allows it as a known result, but the proof below does not use it: Section 3 gives a direct proof of what is needed. A contains item (1), so item (1) is reproved as well.

**Disclosure.** Before I had read the rule against it, I listed the file names in the target folder once. I opened there only the brief and `constructor_A.md`. I had read `constructor_A.md` (allowed) before writing Sections 3 and 5.
Lemma 3.1 is its Lemma 1 with a different proof, and the smearing in Section 5 is its Lemma 2 for complex measures.

**Notation.** B(z,r) is the closed disc, A is area, dbar = d/d(zbar), d = d/dz, <dbar u, phi> = - int u dbar(phi) dA. For a finite measure nu, C(nu) also denotes the L^1_loc function int dnu(w)/(z-w), defined A-a.e.; dbar C(nu) = pi nu.

## 1. Published theorems used (only for B)

**(I1)** (Nazarov-Treil-Volberg, arXiv:1401.2479, Section XXIII, Theorem 3; read in the source.) Let mu be a positive measure on C, ||mu|| = 1, with
limsup_{r->0} mu(B(x,r))/r < infinity for mu-a.e. x. Let b be complex-valued, ||b||_{L^infinity(mu)} = 1, |int b dmu| = gamma > 0, and suppose that
sup_{eps>0} |int_{|z-x|>eps} b(z) dmu(z)/(x-z)| < infinity for mu-a.e. x. Then there is a set F with mu(F) >= 3 gamma/16 such that the Cauchy operator is bounded on L^2(F, mu).

**(I2)** (Melnikov-Verdera, Int. Math. Res. Not. 1995.) If sigma(B(x,r)) <= N r for all x, r, then ||C_eps(sigma)||^2_{L^2(sigma)} = (1/6) c^2_eps(sigma) + O(N^2 ||sigma||). So c^2(sigma) < infinity
if the Cauchy operator is bounded on L^2(sigma). (Read in Tolsa's survey *Painlevé's problem and analytic capacity*, Proposition 2; also Tolsa-Verdera (2006), identity (4).)

**(I3)** (Léger, Ann. of Math. 149 (1999), Theorem 0.1; read in arXiv:math/9905212.) If E is a Borel set with 0 < H^1(E) < infinity and c^2(H^1|E) < infinity, then E is rectifiable.

**(I4)** (Mattila, Geometry of sets and measures, Theorem 6.9; quoted from memory.) If the upper linear density of mu is between 1/k and k at every point of a Borel set E, then
H^1(S) <= c k mu(S) and mu(S) <= c k H^1(S) for all Borel S in E.

## 2. Attempts to refute R

1. **The analogue for the divergence is false, also for continuous fields.** Let 1/4 < lambda < 1/2, let K be the planar Cantor set with 4 corner squares of ratio lambda at each
   step, and mu its natural probability measure; its dimension is log 4/log(1/lambda), in (1,2). For a square Q of generation n let psi_Q be a smooth probability density with compact support in int(Q)
   minus its 4 children, copied by scaling. The domain int(Q) minus the 16 closed grandchildren is connected, so it carries a smooth compactly supported field b_Q with
   div b_Q = psi_Q - (1/4) sum_{Q' child of Q} psi_{Q'}, again copied by scaling, |b_Q| <= c lambda^{-n}. Put b = sum_n 4^{-n} sum_{Q of gen. n} b_Q. The n-th term is at most
   c (4 lambda)^{-n}, so b is continuous; each b_Q vanishes on K, so b = 0 on K; and div b = psi_{Q_0} - mu. So |div b| charges {b = 0}.
   For absolutely continuous measures this failure is known: Alberti-Bianchini-Crippa for bounded fields, Ambrosio-Ponce-Rodiac, Example 1.1, for continuous fields.
   So a proof of R must use something special about dbar. Here this is Lemma 3.1.
2. **BV is easy.** If f is in BV_loc, let S_t be the length of {|f| = t} in supp phi. Then int_{|f|<t} phi dnu = O(t S_t) + o(1), and int_0^1 S_t dt < infinity gives liminf_{t->0} t S_t = 0.
   So R can only fail if d f is not a measure. In general d f is only in weak L^1.
3. **The same Cantor sets are exactly critical for dbar.** If dbar f = mu near K and f = 0 on K, one has to correct f by its value, of size l^{s-1}, on each square of side l. This costs mass l^s per square,
   so about 1 per generation. The sum over the generations diverges, but only like their number. I found no cheaper arrangement. The proof shows that none has finite cost.
4. **Zeros of f - lambda, lambda -> 0.** This gives R if the zeros of negative index are controlled, and I could not control them directly. The duality argument avoids this.

## 3. The positive case

**Lemma 3.1 (log inequality).** Let 0 <= rho in C_c^infinity(C), m = int rho dA > 0, U(z) = int log|z-w| rho(w) dA(w). Then |grad U| = |C(rho dA)| and

  int log|grad U| rho dA >= m log m - m - min U.                                                                 (3.1)

If supp rho is in B(0,R), R >= 1, the right side is at least m log(m/(2eR)).

*Proof.* We have 2 dU = C(rho dA), Laplacian(U) = 2 pi rho, and at infinity U = m log|z| + O(1/|z|), grad U = m z/|z|^2 + O(|z|^{-2}).

*Setting.* Let T be large and t_1 = m log T. By Sard's theorem for the map grad U, for a.e. a in R^2 all critical points of V(z) := U(z) - <a,z> are nondegenerate. Take such an a, small depending on T. Let G = {|z| < 2T : V(z) < t_1}.
For large T and small a we have d_r V > 0 for T/2 <= |z| <= 2T, V < t_1 for |z| <= T/2 (maximum principle for U) and V > t_1 for |z| = 2T. So G is a domain, starlike about 0, with smooth boundary Gamma, and grad V is nonzero on Gamma and points outwards.
V has finitely many critical points in G, and Laplacian(V) = 2 pi rho >= 0. Write u = |grad V|, n = grad V/u, kappa = div n (off the critical points). On a level curve kappa is the curvature with respect to the normal n.

*(i) Topology.* Let s < t_1 be a regular value and K a component of {V < s} in G. Then K is compactly contained in G and has smooth boundary. K is simply connected. Otherwise C \ K has a bounded component H, and H is in G, because C \ G is connected, unbounded and disjoint from K.
V = s on bd H, which is part of bd K, so V <= s in H by the maximum principle. But at a point of bd H we have grad V != 0, and the side {V > s} of the level curve belongs to H, a contradiction. So bd K is one Jordan curve with exterior normal n, and int_{bd K} kappa dl = 2 pi.
Hence int_{V = s} kappa dl = 2 pi N(s), where N(s) is the number of components, and N(s) >= 1 for min_G V < s < t_1.

*(ii) Identity.* Off the critical points Laplacian(V) = div(u n) = u kappa + d_n u, and grad(log u) . grad V = d_n u. So

  div( log u grad V ) = log u Laplacian(V) + Laplacian(V) - kappa u.                                             (3.2)

Near a critical point z_j we have c|z-z_j| <= u <= C|z-z_j|. So log u grad V -> 0 there, and kappa u = Laplacian(V) - d_n u is bounded. We integrate (3.2) over G minus small discs about the z_j and let their radii tend to 0. By the coarea formula and (i),
int_G kappa u dA = 2 pi int_{min V}^{t_1} N(s) ds >= 2 pi (t_1 - min_G V). So

  int_G log u Laplacian(V) dA >= int_Gamma u log u dl - 2 pi m + 2 pi (t_1 - min_G V).                            (3.3)

*(iii) Limits.* Let a -> 0. The right side converges to the same expression for U. On supp rho the functions log|grad V| are bounded above and converge to log|grad U|, so by Fatou's lemma 2 pi int log|grad U| rho dA is at least the limit of the right side.
Now let T -> infinity. On Gamma = {U = t_1} we have |z| = T(1 + O(1/T)) and |grad U| = (m/T)(1 + O(1/T)), and the flux of grad U through Gamma is 2 pi m. So int_Gamma |grad U| log|grad U| dl + 2 pi t_1 -> 2 pi m log m. This is (3.1).
Finally min U <= U(z_*) <= m log(2R) for z_* in supp rho. QED

(Check: rho = 1 on the unit disc gives equality, both sides are pi log pi - pi/2. If the critical points of U are nondegenerate, the proof gives equality in (3.1) after adding int_{min U}^infinity (N(s) - 1) ds on the right. `code_blind_B/check_log_inequality.py` compares it with quadrature for 12 random sums of Gaussians, with up to 3 components:
the two sides agree to within 0.005, and in the one case that I refined the gap decreased to 5e-5. This is a sanity check, not part of the proof.)

**Proposition 3.2 (positive case).** Let V be open and W in V compact. Let f_1 be in L^infinity_loc(V), let dbar f_1 = mu_1 be a positive Radon measure on V, and suppose |f_1(z)| <= w(dist(z,W)) for a.e. z near W, where w is nondecreasing and w(r) -> 0 as r -> 0. Then mu_1(W) = 0.

*Proof.* Suppose mu_1(W) > 0. After a translation there are concentric discs D_2, D_3, D_1 about 0 of radii R_2 < R_3 < R_1, D_1 in V, with mu_1(W_2) > 0 for W_2 = W cap D_2.

*Globalization.* Let theta in C_c^infinity(V), 0 <= theta <= 1, theta = 1 on D_1, and mu_2 = theta mu_1. Since dbar(theta f_1) = mu_2 + f_1 dbar(theta) dA and theta f_1 has compact support, pi theta f_1 = C(mu_2) + C(f_1 dbar(theta) dA) a.e.
The last function is bounded, and holomorphic in the interior of D_1. So C(mu_2) is bounded, and pi f_1 = C(mu_2) + pi h_1 in D_1 with h_1 holomorphic in the interior of D_1. We produce h_1 by a positive measure on the circle |zeta| = R_3.
Let h_1(z) = sum_{j>=0} c_j z^j and g(t) = - Re sum_{j>=0} c_j R_3^{j+1} e^{i(j+1)t}, a smooth real function, and let tau = (max|g| + g(t)) dt >= 0 on zeta = R_3 e^{it}. For |z| < R_3 we have
1/(z - R_3 e^{it}) = - sum_{j>=0} z^j R_3^{-j-1} e^{-i(j+1)t}, and int_0^{2pi} (max|g| + g) e^{-i(j+1)t} dt = - pi c_j R_3^{j+1}. So C(tau) = pi h_1 in |z| < R_3. For |z| > R_3 the function C(tau) is bounded too (expand in powers of 1/z).
Let mu^ = mu_2 + tau. This is a finite positive measure with support in some B(0,R-1), R >= 2, |C(mu^)| <= L < infinity a.e., and C(mu^) = pi f_1 a.e. in D_3.

*Conclusion.* Let phi_eps be a mollifier supported in B(0,eps), rho_eps = mu^ * phi_eps, m = mu^(C) = int rho_eps dA. Then C(rho_eps dA) = C(mu^) * phi_eps is bounded by L, and by pi w(2 eps) on S_eps = {z : dist(z,W_2) <= eps} if eps is small.
Also int_{S_eps} rho_eps dA >= mu_1(W_2). So

  int log|C(rho_eps dA)| rho_eps dA <= mu_1(W_2) log( pi w(2 eps) ) + m log^+ L -> -infinity  (eps -> 0),

while by Lemma 3.1 the left side is at least m log(m/(2eR)) for all eps < 1. This is a contradiction. QED

## 4. Proof of R

Let Z = {f = 0} and nu = dbar f. By inner regularity it is enough to prove nu|W = 0 for every compact W in Z. (For {f = h} apply this to f - h.) Fix W.

**Lemma 4.1.** Let V be open, W in V, closure of V compact in Omega. Let sigma be a nonzero finite positive measure on W, and M < infinity. There is k in C_c^infinity(V; C) with Re k >= 0 and

  int Re k dsigma > M int_V |f| |dbar k| dA.                                                                     (4.1)

*Proof.* Suppose that no such k exists. Let X = C_c^infinity(V; C) as a real vector space, P = {k in X : Re k >= 0}, p(k) = M int_V |f||dbar k| dA and beta(k) = int Re k dsigma. So beta <= p on the convex cone P.

*Hahn-Banach.* Put q(v) = inf_{k in P} [p(v+k) - beta(k)]. Then q is sublinear and q <= p, and q(v) >= -p(-v), because p(v+k) >= p(k) - p(-v) >= beta(k) - p(-v). Let L be a real-linear functional on X with L <= q.
Then L <= p, and for k in P we have L(-k) <= q(-k) <= p(0) - beta(k), i.e. L(k) >= beta(k).
Since |L(k)| <= p(k), L(k) depends only on the element f dbar k of L^1(V; C), and L extends from the subspace of these elements to L^1(V; C) with norm at most M. So there is G in L^infinity(V; C), |G| <= M, with

  Re int_V G f dbar k dA >= int Re k dsigma  for all k in P.                                                      (4.2)

*Positivity.* Take k = +i k_2 and k = -i k_2 with k_2 real: Im int G f dbar k_2 dA = 0. So for real k_1 >= 0 the number int G f dbar k_1 dA is real and at least int k_1 dsigma. Put f_1 = -G f. Then
<dbar f_1, k_1> = int G f dbar k_1 dA >= int k_1 dsigma. So dbar f_1 - sigma is a positive distribution on V, i.e. dbar f_1 = mu_1 is a positive Radon measure on V, and mu_1 >= sigma.

Moreover |f_1| <= M|f|, f is uniformly continuous near W and f = 0 on W. So Proposition 3.2 applies and gives mu_1(W) = 0. But mu_1(W) >= sigma(W) > 0, a contradiction. QED

**Lemma 4.2 (cut-off).** For every V as in Lemma 4.1 and every eta > 0 there is psi in C^infinity(Omega) with |psi| <= 1, psi = 1 off a compact subset of V,

  int_W |psi| d|nu| < eta  and  int_Omega |f| |dbar psi| dA < eta.

*Proof.* Let sigma_0 = |nu| restricted to W; if sigma_0 = 0, take psi = 1. Let M > sigma_0(W)/eta. We construct k_0, k_1, ... in P (the cone of Lemma 4.1) and put K_n = k_0 + ... + k_{n-1}, sigma_n = exp(-Re K_n) sigma_0. Given K_n, let T_n be the set of all k in P with

  M int |f||dbar k| dA <= int (1 - exp(-Re k)) dsigma_n,                                                         (4.3)

and a_n = sup_{k in T_n} int (1 - exp(-Re k)) dsigma_n, which is at most sigma_0(W). T_n contains 0. Choose k_n in T_n with int (1 - exp(-Re k_n)) dsigma_n >= a_n/2. The last integral is sigma_n(W) - sigma_{n+1}(W). So

  sum a_n <= 2 sigma_0(W),  a_n -> 0,  and  sum_n int |f||dbar k_n| dA <= sigma_0(W)/M < eta.                         (4.4)

The measures sigma_n decrease to a measure sigma_infinity, because Re K_n increases. *Claim: sigma_infinity = 0.* Otherwise let k be as in Lemma 4.1 for sigma = sigma_infinity. As t -> 0+,
(1 - exp(-t Re k))/t -> Re k uniformly, so by the strict inequality (4.1) there is t in (0,1] with int (1 - exp(-t Re k)) dsigma_infinity >= M int |f||dbar(tk)| dA. Since sigma_n >= sigma_infinity, tk is in T_n for every n, and
a_n >= int (1 - exp(-t Re k)) dsigma_infinity > 0 for every n. This contradicts a_n -> 0.

So sigma_n(W) -> 0 by dominated convergence. Let psi = exp(-K_n) with n large. Then |psi| = exp(-Re K_n) <= 1, int_W |psi| d|nu| = sigma_n(W) < eta, and |dbar psi| = |psi||dbar K_n| <= sum_{i<n} |dbar k_i|, so (4.4) gives the last bound. QED

**End of the proof of R.** Let V_j = {z : dist(z,W) < 1/j}, j large, and let psi_j be the function of Lemma 4.2 for V_j and eta = 1/j. Let phi be in C_c^infinity(Omega). Since psi_j is smooth, dbar(f psi_j) = psi_j nu + f dbar(psi_j) dA, i.e.

  int phi psi_j dnu + int phi f dbar(psi_j) dA = - int f psi_j dbar(phi) dA.                                        (4.5)

Let j -> infinity. We have psi_j -> 1 on Omega \ W, |psi_j| <= 1, and |nu| is finite on supp phi. So the first term tends to int_{Omega \ W} phi dnu, because its part on W is at most ||phi||_infinity / j.
The second term tends to 0. The right side tends to - int_{Omega \ W} f dbar(phi) dA = - int_Omega f dbar(phi) dA = int phi dnu, because f = 0 on W. Hence int_W phi dnu = 0 for every phi, and nu|W = 0. **QED (R)**

*What the proof shows.* Section 4 is soft: for any first-order operator with a Leibniz rule, "no charge on the zero set for positive measures" (in the form of Proposition 3.2, for bounded fields that tend to 0 at W) implies the same for all signed or complex measures.
This is consistent with Section 2: for the divergence the positive case already fails.

## 5. Proof of A

Let Z_h be the set in the claim (it is Borel) and suppose |nu|(Z_h) > 0. By Egorov's theorem and inner regularity there are a compact W in Z_h with |nu|(W) > 0 and a bounded nondecreasing function e with e(s) -> 0 as s -> 0 and

  |nu|(B(y,s)) <= e(s) s,  |C_s(nu)(y) - h(y)| <= e(s)   for y in W, s > 0.                                      (5.1)

(For s >= s_0 > 0 the quantities |nu|(B(y,s))/s and |C_s(nu)(y) - h(y)| are bounded on W, so e can be chosen bounded.)

**Smearing.** Let Phi(a) = dist(a,W), and r(a) = Phi(a)/4 for a not in W. Let chi be a radial smooth bump, 0 <= chi <= c_0, supp chi in the unit disc, int chi dA = 1. Put

  rho_0(z) = int_{C \ W} r(a)^{-2} chi((z-a)/r(a)) dnu(a)  for z not in W,   nu_0 = nu|W + rho_0 1_{C \ W} dA.

If the integrand is not 0, then |z-a| <= Phi(a)/4, so (3/4) Phi(a) <= Phi(z) <= (5/4) Phi(a). So rho_0 is C^infinity off W, int |rho_0| dA <= |nu|(C \ W), and nu_0 is a finite complex measure with nu_0|W = nu|W.

Let k_a(z) be the Cauchy transform of the density r(a)^{-2} chi((. - a)/r(a)) dA. By radial symmetry

  k_a(z) = 1/(z-a) if |z-a| >= r(a);  |k_a(z)| <= 1/|z-a|;  |k_a(z)| <= c/r(a),                                   (5.2)

and F := C(nu_0) = int_W dnu(a)/(z-a) + int_{C \ W} k_a(z) dnu(a). F is C^infinity off W.

**Claim: F(z) - h(z) -> 0 as z -> W, z not in W.** Let d = Phi(z) > 0 be small and y in W with |z-y| = d.
* *Far part, |a-y| > 4d.* If a is not in W, then r(a) <= |a-y|/4 < (3/4)|a-y| <= |z-a|, so k_a(z) = 1/(z-a). The far part therefore differs from C_{4d}(nu)(y) by at most
  int_{|a-y|>4d} d/(|z-a||y-a|) d|nu|(a) <= (4/3) d int_{|a-y|>4d} |a-y|^{-2} d|nu|(a) <= (8/3) int_4^infinity v^{-2} e(vd) dv, which tends to 0 with d by dominated convergence.
* *Near part, |a-y| <= 4d.* If a is in W, then |z-a| >= d. If a is not in W and |a-z| <= d/2, then Phi(a) >= d/2 and |k_a(z)| <= 8c/d. If |a-z| > d/2, then |k_a(z)| <= 2/d. So the near part is at most (c'/d)|nu|(B(y,4d)) <= 4c' e(4d).

With (5.1) and the continuity of h this proves the claim.

**Application of R.** For A-a.e. z in W the integral int d|nu|(a)/|z-a| is finite, and then F(z) = C(nu)(z) = h(z), because |z-a| >= Phi(a) > r(a) for a not in W. Let f = F - h on U \ W and f = 0 on W. Then f is continuous in U,
f = F - h a.e. in U, and dbar f = pi nu_0 in U. By R, |nu_0|({f = 0}) = 0. So |nu|(W) = |nu_0|(W) = 0, a contradiction. **QED (A)**

*The "in particular".* If C(nu) takes |nu|-a.e. values in {a_1, a_2, ...} and |nu| has zero linear density |nu|-a.e., then |nu| is carried by the union of the sets of the claim with h = a_j and U = C, so nu = 0.

*Conversely A gives R.* Work in a disc D with closure in Omega, where f = C(nu|D)/pi + h_0 with h_0 holomorphic. Let z_0 in D be a zero of f and a Lebesgue point of dnu/d|nu|. By Green's formula |nu(B(z_0,r))| <= pi r max_{|z-z_0|=r} |f| = o(r) for a.e. small r,
and |nu|(B(z_0,r)) <= 2|nu(B(z_0,r))| for small r. So nu has zero linear density at |nu|-a.e. zero of f. For a.e. small eps, C_eps(nu|D)(z_0) is the mean of the function C(nu|D) over the circle |z - z_0| = eps, so it tends to -pi h_0(z_0).
So the zeros of f in D are, up to a |nu|-null set, points of the set in A for nu|D and h = -pi h_0.

## 6. Proof of B

Let mu = |nu|, nu = b mu, |b| = 1, and theta(z) = limsup_{r->0} mu(B(z,r))/r, which is finite mu-a.e. by hypothesis; so there are no atoms. If nu = 0 there is nothing to prove.

**Step 1: theta > 0 mu-a.e.** Let a_1, a_2, ... be the values of C(nu). The points with theta = 0 at which C(nu) exists and equals a_j form a mu-null set, by A with h = a_j.

**Step 2: for every Borel set E with mu(E) > 0 there is a Borel set F in E with mu(F) > 0 and c^2(mu|F) < infinity.** By Besicovitch's differentiation theorem there are z_0 in E and r > 0 such that B_0 = B(z_0,r) satisfies mu(bd B_0) = 0,
mu(B_0 \ E) <= mu(B_0)/16 and |int_{B_0} b dmu| >= (15/16) mu(B_0). Let mu_0 = mu|B_0 / mu(B_0). Where the principal value C(nu)(z) exists, sup_eps |C_eps(nu)(z)| < infinity. For z in the interior of B_0 the part of nu off B_0
changes C_eps(nu)(z) by at most ||nu||/dist(z, bd B_0). So the maximal function of b mu_0 is finite mu_0-a.e. (I1) with gamma >= 15/16 gives F_0 with mu_0(F_0) >= 45/256 > 1/16 and the Cauchy operator bounded on L^2(F_0, mu_0).
So mu(F_0 cap B_0 cap E) > 0. Let F be the set of z in F_0 cap B_0 cap E with mu(B(z,r)) <= N r for all r > 0; mu(F) > 0 if N is large. Then mu|F has linear growth and c^2(mu|F) < infinity by (I2).

By exhaustion there are disjoint Borel sets F_1, F_2, ... with c^2(mu|F_n) < infinity and mu(C \ union F_n) = 0.

**Step 3.** Let E_k = {1/k < theta < k}. By Step 1 and the hypothesis mu is carried by the union of the E_k. By (I4) mu|E_k = g_k H^1|E_k with g_k between 1/(ck) and ck, and H^1(E_k) < infinity. So c^2(H^1|(F_n cap E_k)) <= (ck)^3 c^2(mu|F_n) < infinity, and by (I3)
F_n cap E_k is covered, up to an H^1-null set, by countably many rectifiable curves. The exceptional set is mu-null, since mu|E_k <= ck H^1. So mu is carried by a countable union of rectifiable curves and is absolutely continuous with respect to H^1 there. **QED (B)**

## 7. Corrections and remarks on the statements

* R and A need no correction. In B, "without atoms" follows from the density hypothesis and can be dropped.
* R assumes that dbar f is a measure *across* {f = 0}. Radó's classical theorem does not assume this, so it is not literally a special case of R. The variant "if dbar f is a measure of finite mass off {f = 0}, then it is this measure in all of Omega" is not claimed in the brief
  and not proved here. The text should say this next to the name "localized Radó theorem".
* *Real form of R.* If Omega is a planar open set, u in C^1(Omega) is real and Laplacian(u) is a (signed) measure, then |Laplacian(u)|({grad u = e}) = 0 for every constant vector e. (Take f = 2 du; dbar f = Laplacian(u)/2.) For C^1 functions in the plane this extends the statement of
  Ambrosio-Ponce-Rodiac quoted in Section 8 from the absolutely continuous part to the whole measure. The proof is planar (Gauss-Bonnet in Lemma 3.1); I did not study higher dimensions.
* The proof of R uses the continuity of f only through f(z) -> 0 as z -> z_0, z_0 in W. A is the sharper form.
* The density hypothesis in B is used in (I1) and (I4). For positive measures Tolsa's theorem makes it unnecessary. I do not know such a theorem for complex measures.
* The density hypothesis in A cannot be dropped: the arcsine measure on [-1,1] has C(mu) = 0 mu-a.e.

## 8. Literature (claim N)

**Closest results found.**
* *Radó-type theorems.* Radó (1924); Stout (1968) and later work with polar image sets; Král (1983), C^1 functions that are harmonic off {u = 0} or off {grad u = 0}; Harvey-Polking, Acta Math. 125 (1970), Theorems 4.1-4.5: removability under Hausdorff measure conditions on the exceptional set,
  no zero set; Kilpeläinen (1994), p-harmonic functions in the plane; Gardiner-Sjödin (2019): a C^1 function that is subharmonic off {grad u = 0} is subharmonic; Gong-Rosay, Math. Scand. 101 (2007), Proposition C:
  if f is continuous and dbar f = A f off {f = 0} with A in L^p, p > 2, then the equation holds everywhere. The last one is the closest to R that I found. All of these assume an equation or a sign off the zero set; none allows an arbitrary measure.
* *Fine properties.* Ambrosio-Ponce-Rodiac, Rev. Mat. Iberoam. 36 (2020), Theorem 1.1: the *absolutely continuous part* of Laplacian(u) vanishes a.e. on {grad u = e}. Alberti-Bianchini-Crippa: the divergence of a bounded field can live on the zero set of the field.
  Papers on functions of bounded A-variation use dbar as the standard elliptic operator that is not C-elliptic and leave it out of the structure theory. I found no statement on the singular part of dbar f on {f = 0}.
* *A special case.* Rodiac, arXiv:1803.02239, Theorem 1.1: for limiting vorticities, mu = -Laplacian(h) + h with a divergence-free stress tensor, the restriction of mu to {grad h = 0} is h dA. The proof goes through grad h in BV_loc (compare Section 2, item 2). R gives this formula for every h in C^1
  for which Laplacian(h) is a measure, without the stress tensor condition. This is worth a remark in the text.
* *Cauchy transforms.* Tolsa-Verdera (2006): Theorem 1 (nu << A), and the remark that the answer is yes if C(nu) is continuous and the support is compact; Melnikov-Poltoratski-Volberg (2008): Theorem 2.1 (maximal function in L^1(|nu|)) and Corollary 4.4 (absolutely continuous part);
  Tolsa, Geom. Funct. Anal. 17 (2007), for positive measures. None of them covers the zero-density case for complex measures. Mattila-Verdera, arXiv:0711.1291 (abstract read), goes in the other direction: L^2 boundedness and zero density give existence of principal values.
  Tolsa's 2026 survey, arXiv:2607.16457, mentions the problem after its Question 4.10 and refers only to Melnikov-Poltoratski-Volberg.

**Searches (21 December 2026).** Web: Radó's theorem with measures; mass of dbar f on the zero set; Riesz measure of the critical set; limiting vorticities; locality of the divergence; bounded A-variation and dbar; complex measures with vanishing principal values or with finite maximal
Cauchy transform. arXiv listings: Radó's theorem and zero sets, reflectionless measures, Cauchy transform with "vanishes". Citation lists, titles checked: Melnikov-Poltoratski-Volberg (15 works), Tolsa-Verdera (13), Tolsa 2007 (13), Gardiner-Sjödin (1).

**Verdict.** R, A and B: NEW AS FAR AS WE CAN TELL. B combines A with known deep theorems. Not consulted in full text: Král, Stout, Gardiner-Sjödin, and the survey literature on Radó's theorem.

## 9. Steps an auditor should attack first

1. Lemma 3.1 (i) and (ii): simple connectivity of the components, the sign of kappa, the behaviour at the critical points, and N(s) >= 1.
2. Lemma 4.1: the sandwich form of Hahn-Banach, and that (4.2) for all complex k with Re k >= 0 makes dbar(-G f) real and positive. The measure mu_1 is produced by Hahn-Banach; only |f_1| <= M|f| near W is known about f_1.
3. Lemma 4.2: t is chosen once, for sigma_infinity, and works for all n because sigma_n >= sigma_infinity.
4. Section 6: (I1) is applied to the restriction of nu to a disc, where only a.e. finiteness of the maximal function is needed.

Last edit: 16:38 PT, Monday 21 December 2026.
