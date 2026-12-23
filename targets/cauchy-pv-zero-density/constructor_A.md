Curated by Paata Ivanisvili

# Positive measures whose principal-value Cauchy transform vanishes are rectifiable

Problem N054 (sub-question "under which conditions on nu does C(nu) = 0 nu-a.e. force nu = 0?", and the description of the solutions).
Folder `targets/cauchy-pv-zero-density/`, constructor A, fourteenth pass.
Times (PT, Monday 21 December 2026): started 12:49, target chosen 13:12, first complete version 13:22; last edit: see the end of the file.

**STATUS: PROVED (partial answer to N054; the full characterization stays open).**
For *positive* finite measures mu on C we prove, with no curvature, growth-rate or maximal-function hypothesis:

* **Theorem 1.** The set of points z at which mu has zero linear density (mu(B(z,r)) = o(r)) and the principal value C(mu)(z) exists and
  equals 0 has mu-measure zero. The same holds with 0 replaced by any constant, or by any function holomorphic in an open set.
* **Theorem 2.** (Theorem 1 + a theorem of Tolsa, GAFA 2007.) If mu has no atoms and C(mu) = 0 mu-a.e. in the principal-value sense, then mu
  is carried by countably many rectifiable curves and is absolutely continuous with respect to arc length. In particular every purely
  unrectifiable such mu, and every such mu with zero linear density mu-a.e., is 0.
* **Theorem 2'.** (Characterization, positive measures.) A positive mu without atoms satisfies C(mu) = 0 mu-a.e. if and only if mu = g H^1|E with E
  countably 1-rectifiable and, at mu-a.e. point, the two one-sided gradients of the logarithmic potential of mu are opposite (tangential derivative 0
  and equal outer normal derivatives: equilibrium together with the S-property of Stahl and Gonchar-Rakhmanov). Given Theorem 2 this is a pointwise reformulation.
* **Theorem 3.** (Independent of Theorems 1 and 2, elementary, complex measures allowed.) For a finite complex nu without atoms and a finite
  set F: C(nu) = 0 |nu|-a.e. with C_* nu locally |nu|-integrable off F **if and only if** (C nu)^2 is a.e. equal to a rational function with at most
  simple poles, all in F, vanishing to order >= 2 at infinity. This describes all solutions in that class; if F has at most one point, nu = 0.

The main tool for Theorem 1 is an exact identity (Lemma 1), which extends the formula of Carleson and of Jones and Wolff for Green's functions, for the integral of log|C(nu)| against nu, for smooth positive nu, in terms of the
critical values of the logarithmic potential; it gives a lower bound because a logarithmic potential of a positive measure has no local maxima.

Not claimed: Theorems 1, 2, 2' for general complex measures (Corollary 2 covers those that are locally a positive measure times a zero-free
holomorphic function); an intrinsic description of the weights and rectifiable sets that satisfy the condition of
Theorem 2' (outside Theorem 3); other kernels.

## 1. Claim ledger

| # | Claim | Tag |
|---|---|---|
| L1 | Lemma 1: for smooth compactly supported rho >= 0, nu = rho dA, m = nu(C) > 0: int log\|C nu\| dnu >= m log m - m - min U_nu; exact identity in the nondegenerate case | [proved] |
| L2 | Lemma 2: regularization of mu away from a compact set W on which the density and C_s mu tend to 0 uniformly | [proved] |
| T1 | Theorem 1 | [proved] |
| T2 | Theorem 2 | [proved], using Tolsa's Theorem 1.1 (GAFA 17 (2007)), quoted in Section 6 |
| T2' | Theorem 2' (Theorem 2 + blow-up at points with an approximate tangent) | [proved], using Theorem 2 and the existence a.e. of approximate tangents of rectifiable measures |
| Cor2 | Corollary 2: extension of Theorems 1 and 2 to complex measures that are locally h mu, mu >= 0, h holomorphic without zeros | [proved], with the same inputs as Theorem 2 |
| T3 | Theorem 3 (equivalence, and the parametrization of the solutions) | [proved]; for positive measures the structure of the support is quoted from Martinez-Finkelshtein--Rakhmanov, uniqueness is proved |
| N1 | The identity of Lemma 1 checked on 7 random configurations of discs, agreement to 5 digits (`code_A/check_log_identity.py`) | [numerical] |
| C1 | The analogue of Theorems 1 and 2 for general complex measures | not claimed, open |

## 2. Setting and statements

B(z,r) = {w : |w-z| <= r} (closed discs), A = area measure, d = d/dz and dbar = d/dzbar are the Wirtinger derivatives. "Measure" means
finite positive Borel measure on C unless said otherwise. For eps > 0

  C_eps mu(z) = int_{|w-z|>eps} dmu(w)/(z-w),   C(mu)(z) = lim_{eps->0} C_eps mu(z) when the limit exists (principal value).

mu has *zero linear density* at z if mu(B(z,r))/r -> 0 as r -> 0. (Then mu({z}) = 0.)

**Theorem 1.** Let mu be a finite positive Borel measure on C, let U be open and let h be holomorphic in U. Put

  Z_h(mu) = { z in U : mu has zero linear density at z, C(mu)(z) exists, and C(mu)(z) = h(z) }.

Then mu(Z_h(mu)) = 0.

**Theorem 2.** Let mu be a finite positive Borel measure on C without atoms, such that C(mu)(z) exists and equals 0 for mu-a.e. z. Then there
are countably many rectifiable curves Gamma_i and functions 0 <= g_i in L^1(H^1|Gamma_i) with mu = sum_i g_i H^1|Gamma_i. The same
conclusion holds if C(mu) exists mu-a.e. and takes only countably many values mu-a.e.

**Theorem 2'.** Let mu be a finite positive Borel measure on C without atoms. Write grad U = conj(C mu), an L^1_loc function (it is the gradient of
U = int log|z-w| dmu(w) when mu has compact support). We say that x + R tau, |tau| = 1, is the *approximate tangent line of mu at x with density g* if the measures
A -> r^{-1} mu(x + rA) converge vaguely to g H^1|(R tau) as r -> 0. The following are equivalent.
(a) C(mu)(z) exists and equals 0 for mu-a.e. z.
(b) mu = g H^1|E with E a countably 1-rectifiable Borel set, 0 < g in L^1(H^1|E), and for mu-a.e. x, at which mu then has an approximate tangent line x + R tau with density g(x), the following
holds with n = i tau: the fields zeta -> grad U(x + r zeta) converge in L^1(B(0,1)), as r -> 0, to a constant vector V_+(x) on {Re(zeta conj(n)) > 0} and to a constant vector V_-(x) on
{Re(zeta conj(n)) < 0}, and V_+(x) = -V_-(x).
In this case V_+(x) = pi g(x) n, V_-(x) = -pi g(x) n for mu-a.e. x.

(So the tangential derivatives of U vanish on both sides, and the two outer normal derivatives are equal. The second condition alone is the S-property of Stahl and of Gonchar and Rakhmanov; it does not suffice: for dx on
[0,1] both outer normal derivatives are pi, but C(mu)(x) = log(x/(1-x)). At a point where the approximate tangent and C(mu)(x) exist one has V_+ + V_- = 2 conj(C(mu)(x)), so given Theorem 2 the equivalence is a pointwise
reformulation; the content is that no solution exists outside the rectifiable measures.)

**Corollary.** Let mu be a finite positive Borel measure without atoms with C(mu) = 0 mu-a.e. Then mu = 0 in each of the following cases:
(a) mu(B(z,r)) = o(r) as r -> 0 for mu-a.e. z (for instance mu << H^s with H^s sigma-finite on a carrier and s > 1, or
mu(B(z,r)) <= C r^s with s > 1, or mu << A);
(b) mu is purely unrectifiable, i.e. mu(Gamma) = 0 for every rectifiable curve Gamma.

**Corollary 2 (complex measures with locally holomorphic phase).** Let nu be a finite complex Borel measure on C without atoms such that every point of C is the centre of an open disc D on which nu = h mu, where mu is a finite positive
measure on D and h is holomorphic without zeros in a neighbourhood of the closure of D. If C(nu) exists and equals 0 |nu|-a.e., then nu is carried by countably many rectifiable curves and |nu| is absolutely continuous with respect to arc length. If
moreover |nu| has zero linear density |nu|-a.e., then nu = 0. (Example: nu = sum of c_k mu_k with mu_k >= 0 carried by pairwise disjoint compact sets, finitely many, c_k complex.)

*Sharpness.* The density hypothesis in Theorem 1 cannot be dropped: d mu = (1/pi)(1-x^2)^{-1/2} dx on [-1,1] satisfies C(mu) = 0 mu-a.e. (Melnikov,
Poltoratski, Volberg); it has positive density a.e. on its support.

**Theorem 3.** Let nu be a finite complex Borel measure on C without atoms, F = {a_1,...,a_n} (n >= 0) a finite set, Q(z) = prod (z - a_k), and
C_* nu(z) = sup_{eps>0} |C_eps nu(z)|. The following are equivalent.
(i) C(nu)(z) exists and equals 0 for |nu|-a.e. z, and int_K C_* nu d|nu| < infinity for every compact K in C \ F.
(ii) There is a polynomial P, deg P <= n - 2 (P = 0 if n <= 1), with (C nu)^2 = P/Q A-a.e.
If they hold, then C_* nu(z) <= c sum_k |z - a_k|^{-1/2} for every z not in F, and |nu| is absolutely continuous with respect to H^1 on a countably
1-rectifiable set. For given P, Q the measures in (ii) are exactly nu = (1/pi) dbar s, where s runs over the measurable functions with s^2 = P/Q
a.e. whose distributional derivative dbar s is a finite measure; then C nu = s a.e. In particular nu = 0 if n <= 1. If nu is positive, nonzero and
compactly supported, then nu is determined by P/Q, and its support is a union of closures of trajectories of the quadratic differential -(P/Q)dz^2 with finitely many
connected components (the latter by Martinez-Finkelshtein--Rakhmanov); for n = 2 it is a multiple of the arcsine measure of the segment [a_1,a_2].

*Measurability.* For fixed r the functions z -> mu(B(z,r)) and z -> C_r mu(z) are Borel, and for fixed z both are right-continuous in
r > 0 (closed discs; dominated convergence). So suprema and limits over real parameters may be computed along rationals, and Z_h(mu) is Borel.

**Fixed bump.** chi in C_c^infinity(C) is radial, chi >= 0, supp chi in {|xi| <= 1}, int chi dA = 1, chi(0) > 0. Put a_chi = (pi sup chi)^{1/2};
since 1 = int chi dA <= pi sup chi, a_chi >= 1. For t > 0 let P(t) = int_{|xi|<t} chi dA; so P(t) > 0, P(t) = 1 for t >= 1, P(t) <= a_chi^2 t^2.

## 3. The log identity

For rho in C_c^infinity(C), rho >= 0, nu = rho dA, m = nu(C) > 0, put U(z) = int log|z-w| dnu(w) and f(z) = C nu(z) = int dnu(w)/(z-w). Both are
C^infinity on C, and

  f = 2 dU,  dbar f = pi rho,  Laplacian(U) = 4 dbar d U = 2 pi rho.                                            (3.1)

As a real vector, grad U = conj(f). As |z| -> infinity,

  U = m log|z| + O(1/|z|),  f = m/z + O(|z|^{-2}),  f'(z) = -m/z^2 + O(|z|^{-3})                               (3.2)

(f is holomorphic outside supp rho). In particular U -> +infinity at infinity, so min U is attained, and the zero set of f is compact.

**Lemma 1.** int log|C nu| dnu >= m log m - m - min_C U.

(The integrand is bounded above, so the integral is defined in [-infinity, infinity); the lemma says in particular that it is finite.)

**Consequence.** If supp nu is contained in B(0,R), pick z_0 in supp nu: min U <= U(z_0) <= m log(2R). Hence

  int log|C nu| dnu >= m log( m/(2eR) ).                                                                      (3.3)

### 3.1. The identity when all zeros of f are nondegenerate

Assume that at every zero z_j of f the real Jacobian is not 0. Write alpha_j = df(z_j), beta_j = dbar f(z_j) = pi rho(z_j) >= 0. The Jacobian of f
is |alpha|^2 - beta^2, so |alpha_j| != beta_j. The zeros are isolated and lie in a compact set, so there are finitely many. Let

  M = { j : beta_j > |alpha_j| },  S = { j : |alpha_j| > beta_j }.

**Claim A.**  int log|f| dnu = sum_{j in S} U(z_j) - sum_{j in M} U(z_j) + m log m - m.

*Proof.* Let G = B(0,R) minus the union of the discs B(z_j,eps), R large, eps small. Green's identity:

  int_G ( log|f| Lap U - U Lap log|f| ) dA = int_{bd G} ( log|f| d_n U - U d_n log|f| ) ds,                     (3.4)

n the outward unit normal of G.

(1) *Lap log|f|.* Locally on G choose a branch of log f. Then dbar log f = pi rho/f, and since d dbar is a real operator,
d dbar log|f| = Re d dbar log f = pi Re d(rho/f). So Lap log|f| = 4 pi Re d(rho/f) on G.

(2) *The second term on the left.* Since dU = f/2,

  int_G U Lap log|f| dA = 4 pi Re int_G d(U rho/f) dA - 4 pi Re int_G (dU)(rho/f) dA = 4 pi Re int_G d(U rho/f) dA - 2 pi int_G rho dA.

For g in C^1, int_G dg dA = (1/2) int_{bd G} g (n_1 - i n_2) ds. On |z| = R we have rho = 0. On the circle z = z_j + eps e^{i t} the normal is
n = -e^{i t}, so n_1 - i n_2 = -e^{-i t}, and f(z_j + eps e^{it}) = eps(alpha_j e^{it} + beta_j e^{-it}) + O(eps^2) with
|alpha_j e^{it} + beta_j e^{-it}| >= | |alpha_j| - beta_j | > 0. Hence, as eps -> 0, the contribution of z_j to int_G d(U rho/f) dA tends to

  -(1/2) U(z_j) rho(z_j) J_j,  J_j = int_0^{2 pi} e^{-it} dt/(alpha_j e^{it} + beta_j e^{-it}) = int_0^{2 pi} dt/(alpha_j e^{2it} + beta_j).

Expanding in a geometric series: J_j = 2 pi/beta_j if beta_j > |alpha_j|, and J_j = 0 if beta_j < |alpha_j|. Since beta_j = pi rho(z_j), the contribution
is -U(z_j) for j in M and 0 for j in S. Therefore int_G U Lap log|f| dA -> -4 pi sum_M U(z_j) - 2 pi m.

(3) *The first term on the left.* |f| >= c|z - z_j| near z_j, so log|f| is integrable and int_G log|f| Lap U dA -> 2 pi int log|f| dnu.

(4) *Small circles on the right.* |d_n U| <= |f| <= C eps, |log|f|| <= C log(1/eps), so the first term is O(eps^2 log(1/eps)). For the second,
d_n = -d_r and d_r log|f| = Re( d_r f / f ) = 1/eps + O(1), because f(z_j + eps e^{it}) = eps(alpha_j e^{it} + beta_j e^{-it}) + O(eps^2) and
d_r f = alpha_j e^{it} + beta_j e^{-it} + O(eps). So - int U d_n log|f| ds -> 2 pi U(z_j) (for every j in M and S).

(5) *The big circle.* By (3.2), log|f| = log m - log R + O(1/R), d_r log|f| = -1/R + O(R^{-2}), U = m log R + O(1/R), d_r U = m/R + O(R^{-2}). So the
boundary integral is 2 pi [ m(log m - log R) + m log R ] + O(R^{-1} log R) -> 2 pi m log m.

Collecting, and letting eps -> 0 and then R -> infinity (the left side of (3.4) does not depend on R once B(0,R) contains supp rho and the zeros,
because outside supp rho both Laplacians vanish on G):

  2 pi int log|f| dnu + 4 pi sum_M U(z_j) + 2 pi m = 2 pi sum_{M u S} U(z_j) + 2 pi m log m,

which is Claim A. QED

**Claim B.** For j in M, z_j is a nondegenerate local minimum of U and the index of the vector field grad U at z_j is +1; for j in S, z_j is a
nondegenerate saddle and the index is -1.

*Proof.* det D^2 U = 4( U_{z zbar}^2 - |U_{zz}|^2 ) and U_{zz} = alpha/2, U_{z zbar} = beta/2 at z_j. So det D^2U(z_j) = beta_j^2 - |alpha_j|^2 and
tr D^2U(z_j) = 2 beta_j. For j in M the determinant is positive and the trace is 2 beta_j > 0: positive definite. For j in S the determinant is
negative. The index at a nondegenerate zero of a gradient field is the sign of det D^2 U. QED

**Claim C.** sum_S U(z_j) - sum_M U(z_j) >= - min U.

*Proof.* Let c_0 = min U. For real t let Omega_t = {U < t}, a bounded open set, and n_M(t), n_S(t) the numbers of j in M, S with U(z_j) < t. Let
t > c_0 be different from all U(z_j). Then grad U != 0 on {U = t}, so bd Omega_t = {U = t} is a compact smooth 1-manifold, and Omega_t has finitely
many components K_1, ..., K_N, N = N(t) >= 1, each bounded with smooth boundary.

*Each K = K_i is simply connected.* Otherwise C \ K has a bounded component H; H is compact and nonempty. Every x in bd H lies in the closure of K
(if not, a small disc around x misses K, its union with H is connected, and x would be interior to H). As x is in H, x is not in K; so x is in bd K, and U(x) = t (if U(x) < t, then x lies in a component of
Omega_t different from K, which is open and would meet K). Take x in bd H. For small
tau_0 > 0 the segment {x + tau grad U(x) : 0 <= tau <= tau_0} lies in {U >= t}, hence misses K, meets H at x, so it is contained in H; and U > t
at its points with tau > 0. So max_H U > t, while U = t on bd H. This contradicts the maximum principle, because U is subharmonic
(Lap U = 2 pi rho >= 0). So C \ K is connected, K is simply connected, and its closure is a closed disc with smooth boundary.

On bd K_i the field grad U is a positive multiple of the outward normal. By the Poincare-Hopf theorem for the compact manifold with boundary closure(K_i) and a field
pointing outward on the boundary, the sum of the indices of grad U in K_i is the Euler characteristic of closure(K_i), which is 1. By Claim B, #(M in K_i) - #(S in K_i) = 1. Summing
over i,

  n_M(t) - n_S(t) = N(t) >= 1 for all noncritical t > c_0;   n_M(t) = n_S(t) = 0 for t <= c_0.                 (3.5)

The same theorem in B(0,R), R large, where grad U = conj(f) = (m/R) e^{i theta}(1 + O(1/R)) points outward on the boundary, gives #M - #S = 1. Let T be larger
than all U(z_j) and than c_0. Then U(z_j) = T - int_{-inf}^T 1_{t > U(z_j)} dt, so

  sum_S U - sum_M U = T(#S - #M) + int_{-inf}^T ( n_M(t) - n_S(t) ) dt = -T + int_{c_0}^T N(t) dt >= -T + (T - c_0) = -c_0. QED

Claims A and C prove Lemma 1 when all zeros of f are nondegenerate.

### 3.2. The general case

Let p_1, p_2, p_3 be the vertices of a triangle (not collinear), psi_i(z) = chi(z - p_i), g_i = C(psi_i dA). By radial symmetry
g_i(z) = P(|z - p_i|)/(z - p_i) for z != p_i and g_i(p_i) = 0. For t = (t_1,t_2,t_3) in (0,1)^3 let rho_t = rho + sum t_i psi_i, nu_t = rho_t dA,
f_t = C nu_t = f + sum t_i g_i.

*For every z the vectors g_1(z), g_2(z), g_3(z) span C over R.* If z is not one of the p_i, then g_i(z) is a positive multiple of 1/(z - p_i), and
1/(z - p_i), 1/(z - p_k) are linearly dependent over R if and only if z lies on the line through p_i and p_k; the three lines have no common point. If
z = p_1, then g_2(z), g_3(z) are positive multiples of 1/(p_1 - p_2), 1/(p_1 - p_3), which are independent because the points are not collinear; same for p_2, p_3.

So 0 is a regular value of the smooth map (z,t) -> f_t(z) on C x (0,1)^3, and by the parametric transversality theorem (a consequence of Sard's theorem) for
almost every t in (0,1)^3 the number 0 is a regular value of f_t, i.e. all zeros of f_t are nondegenerate. By 3.1, for such t,

  int log|f_t| dnu_t >= m_t log m_t - m_t - min U_{nu_t},  m_t = nu_t(C).                                        (3.6)

Let t -> 0 along a sequence of such values. Then m_t -> m; min U_{nu_t} -> min U (the potentials V_i of psi_i dA are continuous and bounded below, so
min U + sum t_i min V_i <= min U_{nu_t} <= U(z*) + sum t_i V_i(z*), z* a minimum point of U); f_t -> f uniformly on C (|g_i| <= a_chi); rho_t -> rho uniformly, with
supports in a fixed compact set. Let L be a common upper bound of log|f_t|, 0 <= t_i <= 1. By Fatou's lemma applied to (L - log|f_t|) rho_t >= 0
(pointwise liminf at least (L - log|f|) rho, read as 0 where rho = 0 and as +infinity where rho > 0, f = 0),
int (L - log|f|) dnu <= liminf int (L - log|f_t|) dnu_t. So int log|f| dnu >= limsup int log|f_t| dnu_t >= m log m - m - min U. This proves Lemma 1. QED

*Example (check of constants).* rho = 1 on the unit disc (not smooth, but the formula persists): m = pi, f = pi conj(z) in the disc, int log|f| dnu =
pi log pi - pi/2; U = (pi/2)(|z|^2 - 1) in the disc, min U = -pi/2, and m log m - m - min U = pi log pi - pi/2. Equality.

## 4. Regularization away from a compact set

**Lemma 2.** Let mu be a finite positive Borel measure with supp mu in B(0,R), R >= 1, and W in B(0,R) a nonempty compact set. Suppose there is a bounded
nondecreasing eta : (0,infinity) -> [0,infinity) with eta(s) -> 0 as s -> 0 and

  mu(B(y,s)) <= eta(s) s  and  |C_s mu(y)| <= eta(s)   for all y in W, s > 0.                                   (4.1)

Put Phi(a) = dist(a,W) and, for 0 < s <= 1, r(a) = r_s(a) = (Phi(a) + s)/4,

  nu_s = rho_s dA,  rho_s(z) = int r(a)^{-2} chi( (z-a)/r(a) ) dmu(a).

Then (i) rho_s in C_c^infinity, rho_s >= 0, nu_s(C) = mu(C), supp nu_s in B(0,2R);
(ii) nu_s( {z : Phi(z) <= s/4} ) >= mu(W);
(iii) |C nu_s(z)| <= omega( Phi(z) + s ) for all z in C, where omega : (0,infinity) -> [0,infinity) is nondecreasing, bounded, independent of s, and
omega(d) -> 0 as d -> 0.

*Proof.* (i) r(a) >= s/4, so all z-derivatives of the integrand are bounded uniformly in a, and rho_s is C^infinity. For |a| <= R we have Phi(a) <= 2R, r(a) <= (2R+1)/4 <= R,
so supp nu_s is in B(0,2R). Mass: Fubini. (ii) If a is in W, r(a) = s/4 and the unit mass r(a)^{-2} chi((. - a)/r(a)) dA is carried by B(a,s/4), which is in
{Phi <= s/4}.

(iii) Let k_a(z) = int r(a)^{-2} chi((w-a)/r(a)) dA(w)/(z-w), the Cauchy transform of a radially symmetric probability density. By radial symmetry
k_a(z) = P(|z-a|/r(a))/(z-a) for z != a, k_a(a) = 0. Hence

  k_a(z) = 1/(z-a) if |z-a| >= r(a);   |k_a(z)| <= 1/|z-a|;   |k_a(z)| <= a_chi/r(a)                              (4.2)

(the last because min(1, a_chi^2 x^2)/x <= a_chi for x > 0). By Fubini C nu_s(z) = int k_a(z) dmu(a).

Fix z, put d = Phi(z) + s, and choose y in W with |z-y| = Phi(z) <= d.

*Far part, |a-y| > 4d.* Here Phi(a) <= |a-y| and s <= d < |a-y|/4, so r(a) <= (5/16)|a-y|, while |z-a| >= |a-y| - d >= (3/4)|a-y| > r(a). So k_a(z) = 1/(z-a) and
|1/(z-a) - 1/(y-a)| = |y-z|/(|z-a||y-a|) <= (4/3) d |a-y|^{-2}. Since |a-y|^{-2} = int_{|a-y|}^infinity 2 t^{-3} dt,

  int_{|a-y|>4d} |a-y|^{-2} dmu(a) <= int_{4d}^infinity 2 t^{-3} mu(B(y,t)) dt <= int_{4d}^infinity 2 t^{-2} eta(t) dt = (2/d) int_4^infinity v^{-2} eta(vd) dv.

So | int_{|a-y|>4d} k_a(z) dmu(a) - C_{4d} mu(y) | <= (8/3) int_4^infinity v^{-2} eta(vd) dv.

*Near part, |a-y| <= 4d.* If |a-z| <= d/2, then Phi(a) + s >= Phi(z) - |a-z| + s >= d/2, so r(a) >= d/8 and |k_a(z)| <= 8 a_chi/d. If |a-z| > d/2, then
|k_a(z)| <= 2/d <= 8 a_chi/d. So | int_{|a-y|<=4d} k_a(z) dmu(a) | <= (8 a_chi/d) mu(B(y,4d)) <= 32 a_chi eta(4d).

Together with |C_{4d} mu(y)| <= eta(4d) this gives (iii) with

  omega(d) = (1 + 32 a_chi) eta(4d) + (8/3) int_4^infinity v^{-2} eta(vd) dv.

omega is nondecreasing, bounded by (2 + 32 a_chi) sup eta, and tends to 0 as d -> 0 by dominated convergence. QED

## 5. Proof of Theorem 1

**Step 1: h = 0, U = C, supp mu compact.** Let supp mu in B(0,R), R >= 1, Z = Z_0(mu), and suppose mu(Z) > 0. For y in Z and n >= 1 let
G_n(y) = sup_{0<s<=1/n} max( mu(B(y,s))/s, |C_s mu(y)| ), which tends to 0 as n -> infinity. (G_n is Borel, see the remark on measurability in Section 2.) By Egorov's theorem and inner regularity there is a compact set W in the intersection of Z and supp mu, with mu(W) > 0,
on which G_n -> 0 uniformly; W is in B(0,R). Let eta(s) = sup{ max( mu(B(y,t))/t, |C_t mu(y)| ) : y in W, 0 < t <= s }. It is nondecreasing, eta(s) -> 0 as s -> 0, and it is bounded:
for t <= 1/n with n large the quantities are at most 1, and for t > 1/n they are at most n mu(C). So (4.1) holds.

Let nu_s be as in Lemma 2, m = mu(C) > 0. By (3.3) and Lemma 2(i), for all 0 < s <= 1,

  int log|C nu_s| dnu_s >= m log( m/(4eR) ).                                                                 (5.1)

On the other hand, let Omega* = sup omega < infinity. On the set {Phi <= s/4} we have |C nu_s| <= omega(5s/4) by Lemma 2(iii), and this set has nu_s-measure at least mu(W) by
Lemma 2(ii). For s so small that omega(5s/4) <= 1, so that log omega(5s/4) is in [-infinity,0],

  int log|C nu_s| dnu_s <= mu(W) log omega(5s/4) + m log^+ Omega*.                                           (5.2)

As s -> 0 the right side of (5.2) tends to -infinity, because omega(5s/4) -> 0 and mu(W) > 0. This contradicts (5.1). So mu(Z_0(mu)) = 0.

**Step 2: the general case.** Suppose mu(Z_h(mu)) > 0. The open set U is a countable union of open discs whose closed concentric discs of a slightly larger radius are in U;
so, after a translation, there is R > 0 such that h is holomorphic in a neighbourhood of B(0,R) and mu( Z_h(mu) in {|z|<R} ) > 0. Let mu_1 be the restriction of mu to B(0,R) and
mu_2 = mu - mu_1. We build a positive measure sigma on the circle |zeta| = R with

  C sigma(z) = C mu_2(z) - h(z)  for |z| < R.                                                                (5.3)

*Sweeping.* For |w| > R let omega_w be the probability measure (2 pi)^{-1} (|w|^2 - R^2)|w - R e^{i theta}|^{-2} d theta on the circle (harmonic measure of {|zeta| > R} at w). For |z| < R
the function zeta -> 1/(z - zeta) is harmonic in |zeta| > R, continuous in |zeta| >= R and vanishes at infinity, so int domega_w(zeta)/(z-zeta) = 1/(z-w). Hence
sigma_2 = int omega_w dmu_2(w) is a positive finite measure on the circle with C sigma_2 = C mu_2 in |z| < R.

*Producing -h.* Let h(z) = sum_{k>=0} h_k z^k, so sum |h_k| R^{k+1} < infinity. Put g(theta) = (1/pi) Re sum_{k>=0} h_k R^{k+1} e^{i(k+1) theta}, a continuous real function, and
sigma_3 = (max|g| + g(theta)) d theta >= 0. For |z| < R, 1/(z - R e^{i theta}) = - sum_{k>=0} z^k R^{-k-1} e^{-i(k+1) theta}, and int_0^{2 pi} (max|g| + g) e^{-i(k+1) theta} d theta = h_k R^{k+1}. So
C sigma_3(z) = - sum h_k z^k = -h(z).

Put sigma = sigma_2 + sigma_3 and mu' = mu_1 + sigma, a finite positive measure with support in B(0,R). In {|z| < R} the measures mu and mu' coincide, and for |z| < R, 0 < eps < R - |z|,
C_eps mu'(z) = C_eps mu_1(z) + C sigma(z) = C_eps mu(z) - h(z). So Z_h(mu) in {|z|<R} is contained in Z_0(mu'), and mu'(Z_0(mu')) >= mu( Z_h(mu) in {|z|<R} ) > 0. This contradicts Step 1. QED

(In Step 1 the normalization R >= 1 is no restriction: enlarge R.)

## 6. Proof of Theorem 2 and of the Corollary

**Theorem (Tolsa, GAFA 17 (2007), 605-643, Theorem 1.1; read in the author's version, pp. 2-3).** *Let mu be a finite Radon measure on the complex plane* [positive, as in the first lines of that paper] *and
E = {z in supp mu : C_* mu(z) < infinity}, C_* mu(z) = sup_{eps>0} |C_eps mu(z)|. Then mu|E = mu_d + mu_r + mu_0, where mu_d = sum a_i delta_{z_i}, a_i > 0;
mu_r = sum g_i H^1|Gamma_i for some rectifiable curves Gamma_i and nonnegative g_i in L^1(H^1|Gamma_i); and mu_0 = sum sigma_i, where sigma_i are measures with finite curvature such that
Theta_{sigma_i}(z) = 0 for sigma_i-a.e. z.* (Theta = linear density. The kernel there is 1/(xi - z); only the sign differs.)

*Proof of Theorem 2.* If the principal value exists at z, then C_* mu(z) < infinity: C_eps mu(z) is bounded for small eps, and |C_eps mu(z)| <= mu(C)/eps_0 for eps >= eps_0. So mu(C \ E) = 0 and
mu = mu_r + mu_0 (mu_d = 0 since mu has no atoms). Let sigma = sigma_i be one of the measures in mu_0. Since sigma <= mu, sigma = q mu with 0 <= q <= 1. By Besicovitch's differentiation theorem
sigma(B(z,r))/mu(B(z,r)) -> q(z) for mu-a.e. z, and q > 0 sigma-a.e.; so for sigma-a.e. z

  mu(B(z,r))/r = [ mu(B(z,r))/sigma(B(z,r)) ] sigma(B(z,r))/r -> q(z)^{-1} * 0 = 0.

So sigma-a.e. point is a point of zero linear density of mu, at which C(mu) exists and (sigma << mu) has a value in the given countable set {a_1, a_2, ...} (= {0} in the first statement). Hence sigma is
carried by the union of the sets Z_{a_k}(mu) (h = a_k constant, U = C), which are mu-null by Theorem 1. So sigma(C) = 0. Therefore mu_0 = 0 and mu = mu_r. QED

*Proof of Theorem 2'.* Let mu = g H^1|E, E countably 1-rectifiable, 0 < g in L^1(H^1|E). For mu-a.e. x there is a unit vector tau such that the measures mu_{x,r}, defined by mu_{x,r}(A) = r^{-1} mu(x + rA),
converge vaguely to g(x) H^1|(R tau) as r -> 0 (Ambrosio-Fusco-Pallara, Functions of bounded variation and free discontinuity problems, Theorem 2.83). In particular mu(B(x,r))/r -> 2g(x), and
M_x = sup_{r>0} mu(B(x,r))/r < infinity. We write f = C mu.

*(a) => (b).* By Theorem 2, mu has the form above. Let x be a point as above with C(mu)(x) = 0. By the change of variables w = x + r omega, f(x + r zeta) = int dmu_{x,r}(omega)/(zeta - omega). Let |zeta| <= 1, T >= 2. Then
  int_{|omega|>T} dmu_{x,r}(omega)/(zeta-omega) = - int_{|omega|>T} dmu_{x,r}(omega)/omega + O( int_{|omega|>T} |omega|^{-2} dmu_{x,r} ) = C_{rT} mu(x) + O(M_x/T),
with an absolute constant in O (use |zeta - omega| >= |omega|/2 and int_{|omega|>T}|omega|^{-2} dmu_{x,r} <= int_T^infinity 2t^{-3} mu_{x,r}(B(0,t)) dt <= 2M_x/T). The limit measure does not charge the circle |omega| = T, so the restrictions of
mu_{x,r} to B(0,T) converge weakly, and since 1/zeta is in L^1_loc, int_{|omega|<=T} dmu_{x,r}(omega)/(zeta-omega) -> g(x) int_{-T}^{T} dt/(zeta - t tau) in L^1(B(0,1)) (approximate the kernel in L^1 by continuous kernels). For
zeta = tau(u + iv), v != 0, the last integral is conj(tau) int_{-T}^{T} dt/(u - t + iv), which tends to -i pi sgn(v) conj(tau) as T -> infinity, uniformly for 0 < |v| <= 1, |u| <= 1. Letting r -> 0 and then T -> infinity, and using
C_{rT} mu(x) -> C(mu)(x) = 0, we get f(x + r zeta) -> -i pi g(x) conj(tau) sgn(v) in L^1(B(0,1)). Taking conjugates, grad U(x + r zeta) -> pi g(x) i tau sgn(v) = pi g(x) n sgn(v), and v > 0 means Re(zeta conj(n)) > 0. This is (b) with the stated values.

*(b) => (a).* Let x be a point where the convergence in (b) holds and mu(B(x,r))/r -> 2g(x). For a.e. t > 0, C_t mu(x) is the mean m(t) of f over the circle |z - x| = t ((7.3) below, whose proof is independent). The means over circles of the limit
function are (1/2) conj(V_+ + V_-) = 0, so r^{-2} int_0^r |m(t)| t dt -> 0. As in the last paragraph of the proof of (ii) => (i) in Section 6bis: for kappa in (0,1) and small t there is t' in (t,(1+kappa)t) with |m(t')| <= kappa and
C_{t'} mu(x) = m(t'), and |C_t mu(x) - C_{t'} mu(x)| <= mu(B(x,(1+kappa)t) \ B(x,t))/t = 2g(x) kappa + o(1). So C(mu)(x) = 0. QED

*Proof of the Corollary.* (a) mu is carried by Z_0(mu), so mu = 0 by Theorem 1 (Tolsa's theorem is not needed). The examples: if mu(B(z,r)) <= C r^s, s > 1, clear; if mu = q H^s|E with H^s(E) < infinity, then
limsup r^{-s} mu(B(z,r)) < infinity mu-a.e. (Mattila, Geometry of sets and measures, Theorem 6.2 and differentiation), so the linear density is 0; if mu is carried by countably many disjoint sets E_i of this kind, use in addition
mu(B(z,r) \ E_i)/mu(B(z,r)) -> 0 for mu-a.e. z in E_i (Besicovitch); for A, Lebesgue's theorem.
(b) By Theorem 2 mu is carried by countably many rectifiable curves, so mu = 0 if each of them is mu-null. QED

*Proof of Corollary 2.* Fix such a disc D and let z be in D, 0 < eps < dist(z, bd D). Then

  C_eps nu(z) = h(z) C_eps(mu)(z) - int_{D, |w-z|>eps} (h(z)-h(w))/(z-w) dmu(w) + C(nu|(C \ D))(z).

The function (h(z)-h(w))/(z-w) extends to a holomorphic function of z in D, bounded for z in compact subsets of D and w in D. Since mu has no atoms, the integral tends to H_1(z) = int_D (h(z)-h(w))/(z-w) dmu(w), which is holomorphic in D; the last term, H_2,
is holomorphic in D. So for |nu|-a.e. z in D (equivalently mu-a.e.) C(mu)(z) exists and equals H(z) = (H_1(z) - H_2(z))/h(z), with H holomorphic in D. The proof of Theorem 2, applied to the measure mu on D, gives mu = mu_r + mu_0 with mu_0 carried by the points of zero
linear density of mu in D at which C(mu) = H, and mu_0 = 0 by Theorem 1. If |nu| = |h| mu has zero linear density |nu|-a.e., Theorem 1 gives mu = 0 directly. Countably many discs D cover C. QED

## 6bis. Proof of Theorem 3

Put I(z) = int d|nu|(w)/|z-w|. Then I is in L^1_loc, I < infinity A-a.e., and for discs of radius r,

  int_{B(b,r)} dA(z)/|z-w| <= 2 pi r for all b, w,  so  int_{B(b,r)} I dA <= 2 pi r |nu|(C).                     (7.1)

**(i) => (ii).** *Step 1: (C nu)^2 is holomorphic off F.* From 1/((z-a)(z-b)) = [1/(z-a) - 1/(z-b)]/(a-b), a != b, and antisymmetry,

  int int_{|a-b|>eps} dnu(a)dnu(b)/((z-a)(z-b)) = 2 int C_eps nu(a) dnu(a)/(z-a)    whenever I(z) < infinity.     (7.2)

Since nu has no atoms, the diagonal is |nu| x |nu|-null, so by dominated convergence the left side tends to (C nu(z))^2 as eps -> 0, and it is bounded by I(z)^2. Let D be an
open disc whose closure is disjoint from F, and K a compact neighbourhood of the closure of D disjoint from F. Split the right side of (7.2) as h_eps(z) + e_eps(z), where e_eps is the
integral over a in K and h_eps the integral over the complement of K. By (7.1), int_D |e_eps| dA <= C_D int_K |C_eps nu| d|nu| -> 0 (dominated convergence with majorant C_* nu,
integrable on K). h_eps is holomorphic in D, and |h_eps|^{1/2} <= I + |e_eps|^{1/2}, so int_D |h_eps|^{1/2} dA is bounded. As |h_eps|^{1/2} is subharmonic, the h_eps are
uniformly bounded on compact subsets of D. Along a sequence eps_j -> 0, e_{eps_j} -> 0 a.e. in D and h_{eps_j} converges locally uniformly, to a holomorphic function which therefore
equals (C nu)^2 a.e. in D. Covering C \ F by such discs we get G holomorphic in C \ F with (C nu)^2 = G a.e.

*Step 2: behaviour at infinity and at F.* |G|^{1/2} is subharmonic off F and equals |C nu| <= I a.e. If |z| = 2R and F lies in {|zeta| < R}, then by (7.1)
|G(z)|^{1/2} <= (pi R^2)^{-1} int_{B(z,R)} I dA <= 2|nu|(C)/R. So G = O(|z|^{-2}) at infinity. Let a be in F, delta > 0 small, r = |z-a| < delta/4. In B(z,r/2) we have
I <= I_1 + 2|nu|(C)/delta, I_1 the potential of |nu| restricted to B(a,delta) (points outside B(a,delta) are at distance >= delta/2). By (7.1),
|G(z)|^{1/2} <= (4/(pi r^2)) * pi r |nu|(B(a,delta)) + 2|nu|(C)/delta. So limsup_{z->a} |z-a| |G(z)|^{1/2} <= 4|nu|(B(a,delta)), which tends to |nu|({a}) = 0 as delta -> 0. Hence
|z-a|^2 |G(z)| -> 0 and G has at most a simple pole at a. So P = GQ is entire and O(|z|^{n-2}), a polynomial of degree <= n-2, and P = 0 if n <= 1.

If P = 0 then C nu = 0 a.e. and nu = (1/pi) dbar(C nu) = 0.

**(ii) => (i).** We may assume P != 0, so n >= 2; G = P/Q. There is c_G with |G|^{1/2} <= c_G sum_k |zeta - a_k|^{-1/2} on C (simple poles; O(1/|zeta|) at infinity).

*Circular means.* The mean of 1/(zeta - w) over the circle |zeta - z| = eps is 1/(z-w) if |z-w| > eps and 0 if |z-w| < eps. Fix z. Since I is integrable on discs, for a.e. eps > 0 Fubini's
theorem applies on the circle |zeta - z| = eps, |nu| does not charge it, and (C nu)^2 = G a.e. on it; for such eps

  C_eps nu(z) = (1/2 pi) int_0^{2 pi} C nu(z + eps e^{i theta}) d theta.                                          (7.3)

*Maximal function.* Let z be not in F and d_k = |z - a_k|. The mean of |zeta - a_k|^{-1/2} over |zeta - z| = eps is at most (d_k/2)^{-1/2} if eps <= d_k/2; if eps > d_k/2, the distance from a_k to
z + eps e^{i theta} is at least eps|sin(theta - theta_k)|, theta_k = arg(a_k - z), so the mean is at most c eps^{-1/2} <= c' d_k^{-1/2}. By (7.3), |C_eps nu(z)| <= c sum_k |z-a_k|^{-1/2} for a.e. eps,
and for all eps > 0 because eps -> C_eps nu(z) is right-continuous. So C_* nu is bounded on compact subsets of C \ F, in particular locally |nu|-integrable there.

*Vanishing.* F and the zeros of P form a finite, hence |nu|-null, set. Let D be an open disc whose closure is disjoint from it, with a holomorphic branch g of G^{1/2} near the closure of D (g has no zeros
there). Then sigma = C nu/g takes the values +1, -1 a.e. in D, and dbar sigma = pi nu/g is a finite measure in D. sigma is real, so d sigma is the complex conjugate of dbar sigma; so sigma is in BV_loc(D) and
E = {sigma = 1} has locally finite perimeter in D. With sigma = 2 1_E - 1 and |dbar 1_E| = (1/2)|grad 1_E| we get

  |nu| = (|g|/pi) H^1 restricted to the reduced boundary bd*E   (in D),                                          (7.4)

by De Giorgi's structure theorem (Evans--Gariepy, Measure theory and fine properties of functions, Section 5.7: bd*E is countably 1-rectifiable, |grad 1_E| = H^1|bd*E, and at every x in bd*E the
blow-ups (E - x)/r converge in L^1_loc to a half-plane with 0 on its boundary, and H^1(bd*E in B(x,r))/(2r) -> 1).
Let x be in bd*E in D, and let m(t) be the mean of sigma over |zeta - x| = t. For a half-plane with x on its boundary the corresponding mean is 0, so (1/r^2) int_0^r |m(t)| t dt -> 0. By (7.3) and the
continuity of g, C_t nu(x) = g(x) m(t) + o(1) for a.e. small t. By (7.4) |nu|(B(x,r)) = (2|g(x)|/pi) r + o(r). Fix kappa in (0,1). For small t there is t' in (t,(1+kappa)t) with |m(t')| <= kappa for which (7.3) holds, and
|C_t nu(x) - C_{t'} nu(x)| <= |nu|(B(x,(1+kappa)t) \ B(x,t))/t = (2|g(x)|/pi) kappa + o(1). So limsup_{t->0} |C_t nu(x)| <= (|g(x)| + 2|g(x)|/pi) kappa. As kappa is arbitrary, C(nu)(x) = 0. By (7.4) this holds
for |nu|-a.e. x in D, and countably many discs D cover C minus a finite set. This proves (i), and (7.4) gives the statement on absolute continuity.

**Parametrization.** If (ii) holds, s = C nu has s^2 = P/Q a.e. and dbar s = pi nu. Conversely let s be measurable, s^2 = P/Q a.e., nu = (1/pi) dbar s a finite measure. Then s - C nu is in L^1_loc and
is annihilated by dbar, so it is an entire function H (Weyl). Since |s| = O(1/|z|) and by (7.1), the mean of |H| over {R < |z - z_0| < 2R} tends to 0 as R -> infinity, so H(z_0) = 0 for every z_0. So C nu = s.
nu has no atoms: if nu({b}) = q != 0, write C nu = q/(z-b) + C nu', nu'({b}) = 0; by (7.1), r^{-1} int_{B(b,r)} |C nu'| dA <= 2 pi |nu'|(B(b,delta)) + O(r/delta), so r^{-1} int_{B(b,r)} |C nu'| dA -> 0, while
r^{-1} int_{B(b,r)} |q|/|z-b| dA = 2 pi |q| and r^{-1} int_{B(b,r)} |s| dA -> 0, because |s| = O(|z-b|^{-1/2}) near b; a contradiction.

**Positive measures.** *Uniqueness.* Let nu_1, nu_2 be positive, compactly supported, with (C nu_1)^2 = (C nu_2)^2 = P/Q a.e., P != 0. Since C nu_i(z) = nu_i(C)/z + O(|z|^{-2}), nu_1(C)^2 = nu_2(C)^2, so the masses are equal. Let U_i be
the logarithmic potentials. |grad U_i| = |P/Q|^{1/2} is in L^3_loc (simple poles), so the U_i are continuous (Morrey). Put u = U_1 - U_2, v = U_1 + U_2. Then u -> 0 at infinity and grad u . grad v = |grad U_1|^2 - |grad U_2|^2 = 0 a.e.
For c > 0 the function (u-c)^+ is continuous, compactly supported and in W^{1,3}, so 2 pi int (u-c)^+ d(nu_1+nu_2) = - int grad (u-c)^+ . grad v dA = - int_{u>c} grad u . grad v dA = 0. Hence (nu_1+nu_2)({u > 0}) = 0, u is harmonic in
the open set {u > 0}, vanishes on its boundary and at infinity, so {u > 0} is empty by the maximum principle. By symmetry u = 0 and nu_1 = nu_2.
*Support.* A. Martinez-Finkelshtein, E. A. Rakhmanov, Comm. Math. Phys. 302 (2011) (read in arXiv:0902.0193v3), Lemma 5.5 with r = 0: a finite signed measure mu with (C mu)^2 = R a.e., R rational, is supported on a union of analytic arcs that are trajectories of
-R dz^2, and the number of connected components of supp mu is finite. (There are no point masses here.)
*n = 2.* P is a constant, P = lim z^2 (C nu)^2 = nu(C)^2 > 0, and the arcsine measure of [a_1,a_2] with mass nu(C) has the same squared Cauchy transform nu(C)^2/((z-a_1)(z-a_2)); by uniqueness it is nu. QED

*Remarks.* (1) For n = 0 the implication (i) => (ii) is the uniqueness theorem of Melnikov, Poltoratski and Volberg (with local integrability), and the proof of Step 1 localizes theirs (their Theorem 2.2); sets of finite
perimeter were used in the same way in their Section 3 for the equations C(mu) = 1 and C(mu) = z. (2) There are many complex solutions already for n = 2: e.g. for any bounded domain with rectifiable boundary containing
[a_1,a_2] one may change the sign of the branch inside. (3) For infinite closed F other solutions appear: nowhere dense
compact subsets of the line of positive length can carry positive solutions (Melnikov-Poltoratski-Volberg, Theorem 5.4, when the harmonic measure is absolutely continuous).

## 7. What this says about N054, and what stays open

* The sheet asks for a characterization of the finite nu with C(nu) = 0 |nu|-a.e., and for conditions that force nu = 0. Theorem 2 says that a positive solution without atoms must be absolutely continuous with respect to
  arc length on a rectifiable set. "Zero linear density" alone forces nu = 0 (no finite curvature, no integrable maximal function), and so does "purely unrectifiable". The restriction to a rectifiable carrier cannot be
  removed: rectifiable sets do carry nonzero positive solutions (the arcsine measure; absolutely continuous harmonic measures of compact subsets of the line, Melnikov-Poltoratski-Volberg, Theorem 5.4).
* Theorem 2' says exactly which rectifiable measures are solutions, in terms of the one-sided gradients of the potential. It reduces the positive case of N054 to a question on rectifiable sets.
* Theorem 3 is a complete description, for complex measures, of the solutions whose maximal Cauchy transform is locally integrable off a finite set.
* Compared with Tolsa-Verdera (2006): their Theorem 1 (complex f in L^1(dA)) is covered by our Corollary (a) only for f >= 0; their Theorem 2 needs c^2(mu) < infinity and M_1 mu in L^2(mu). Compared with
  Melnikov-Poltoratski-Volberg (2008): their Theorem 2.1 needs C_* mu in L^1(|mu|) and allows complex measures. For every complex mu the set {C(mu) = 0} is null for the part of mu that is absolutely continuous with respect to area
(Melnikov-Poltoratski-Volberg, Corollary 4.4; see also Ambrosio-Ponce-Rodiac, Rev. Mat. Iberoam. 36 (2020), 2033-2072, Theorem 1.1). So the new part of Theorem 1 is the singular part of mu.
* Open: (a) Theorems 1, 2 and 2' for general complex measures (Corollary 2 covers a locally holomorphic phase). Positivity is used in Lemma 1, Claims B and C (sign of the trace, maximum principle), and in (5.2) (the set {Phi <= s/4} has nu_s-measure at least mu(W), and log|C nu_s| is bounded above on the rest); for a real density of variable sign Claim A still holds with M = all local
  extrema, but then the signed sum has no sign. (b) An intrinsic description of the rectifiable sets and weights that satisfy the condition of Theorem 2', beyond Theorem 3
  (on the line this is the theory of reflectionless Herglotz functions; there every compact E of positive length whose harmonic measure is absolutely continuous gives an example).

## 8. Literature

*Read:* Tolsa-Verdera, Ann. Acad. Sci. Fenn. Math. 31 (2006), 479-494, full text; Melnikov-Poltoratski-Volberg, arXiv:0704.0621v1, full text; Jones-Poltoratski, Ann. Acad. Sci. Fenn. Math. 29 (2004), 99-120, introduction (Corollary 1.5:
positive lower density and existence of C(mu) mu-a.e. imply rectifiability and absolute continuity, up to atoms); Tolsa, GAFA 17 (2007), 605-643, introduction (author's version); Tolsa, Proc. Amer. Math. Soc. 128 (2000), 2111-2119, introduction;
Martinez-Finkelshtein-Rakhmanov, arXiv:0902.0193v3, Sections 3.1 and 5.1-5.3. *Seen in part:* an unrefereed preprint of 5 December 2026 (Koide, Reflectionless measures and criticality with compact polar sets, DOI 10.6084/m9.figshare.35233315), which gives a
counterexample on the line to Conjecture 5.13 of Martinez-Finkelshtein-Rakhmanov; it concerns measures on R and does not overlap with our statements.

*Searched (21 December 2026):* arXiv listing queries (reflectionless measure and Cauchy; Cauchy transform, principal value, vanishes; critical measures and quadratic differentials; the titles above); web searches for uniqueness
theorems at points of zero linear density, for the Riesz measure of a subharmonic function on the zero set of its gradient, for the identity of Lemma 1, for reflectionless measures in the plane; OpenAlex lists of the works citing
Melnikov-Poltoratski-Volberg (15 listed) and Tolsa-Verdera (13 listed), titles checked. No statement of the type of Theorem 1 or 2 was found.

*Verdicts.* Lemma 1: the identity is not new in kind. For Green's functions it is the formula (1/2pi) int dG/dn log(dG/dn) ds = gamma + sum_j G(z_j), z_j the critical points of G, of Carleson (Ann. Acad. Sci. Fenn. Ser. A I Math. 10 (1985), 113-123) and
Jones-Wolff (Acta Math. 161 (1988), 131-144, (0.1)); for finite-gap subsets of the line it is a classical relation from the theory of Parreau-Widom sets (compare Christiansen, arXiv:1104.1915, (4.2)). For general U it is the identity (1.6) of
Alessandrini-Magnanini for Laplacian(log|grad U|), integrated against U. Jones and Wolff (Lemma 3.1) also bound their integral from below by counting components of level sets. The lower bound for arbitrary smooth positive nu: NEW AS FAR AS WE CAN TELL. Theorem 1: NEW AS FAR AS WE CAN TELL. Theorem 2: NEW AS FAR AS WE CAN TELL; it combines
Theorem 1 with Tolsa's theorem, which is the deep input and which leaves exactly the part of zero linear density. Theorem 3: NEW AS FAR AS WE CAN TELL in this form, but close to known results: the local version of the argument of
Melnikov-Poltoratski-Volberg (their Theorem 2.2 and Section 3), and, for positive measures with (C mu)^2 rational, Lemma 5.5 and Proposition 5.23 of Martinez-Finkelshtein-Rakhmanov. The step "square of the field holomorphic implies rectifiable
support" also appears, for finite-energy measures with divergence-free stress-energy tensor (limiting vorticities), in Rodiac, Ann. Inst. H. Poincare C 36 (2019), no. 3, 783 ff. (arXiv:1803.02239, Theorem 1.1); there the equation is assumed in the
sense of distributions, which is stronger than C(mu) = 0 mu-a.e. (for the arcsine measure the distribution dbar((C mu)^2) is a nonzero combination of two point masses). Theorem 2': for measures on analytic arcs the
relation with equilibrium and the S-property is in Martinez-Finkelshtein-Rakhmanov, Section 5; new here is that nothing else occurs.

*Credit.* The decomposition into rectifiable and zero-density parts is Tolsa's (with Leger's theorem and the theorems of Nazarov, Treil and Volberg behind it). Regularizing at the scale of the distance to a good set is in the spirit of the
suppressed kernels of Nazarov, Treil and Volberg. Differential identities for log|grad u| with point masses at the critical points of a plane function u, proved with index calculus and the Gauss-Bonnet theorem, are in
Alessandrini-Magnanini, Ann. Sc. Norm. Super. Pisa Cl. Sci. (4) 19 (1992), 567-589 (Theorem 1.2); Claim A is such an identity integrated against U. The strategy of Theorem 1 is that of Jones and Wolff for harmonic measure: regularize, bound the log integral from below by counting components of level sets,
and conclude that little mass lives where the gradient is small. What we did not find is the lower bound for arbitrary positive nu and its use for principal values. Heuristic behind Lemma 1: for mu-random z the field C_eps mu(z), as eps decreases, behaves like a conformal martingale where the density is small, log|.| of it is a (sub)martingale, and such a process cannot converge to 0.

## 9. Steps an auditor should attack hardest

1. Lemma 1, Claim A, item (2): the boundary term at the zeros of f (J_j = 2 pi/beta_j or 0) and the signs. Tests: the Example at the end of 3.2 and `code_A/check_log_identity.py` (7 configurations, up to 4 minima and 3 saddles).
2. Lemma 1, Claim C: simple connectivity of the components of {U < t}, the count n_M - n_S = N(t), and the summation formula.
3. Lemma 2(iii): the near part, where mu may be very concentrated near points a not in W; the bound uses only r(a) >= d/8, i.e. the 1/4-Lipschitz choice of r, and mu(B(y,4d)) <= 4d eta(4d).
4. Section 5, (5.1)-(5.2): the lower bound is uniform in s, the upper bound tends to -infinity. This is the whole contradiction.
5. Section 6: zero density of sigma_i implies zero density of mu at sigma_i-a.e. point; that Tolsa's Theorem 1.1 is quoted correctly; and the reduction of Corollary 2 to positive measures.
6. Theorem 3, (i) => (ii), Step 1 (normal families with an L^{1/2} bound) and (ii) => (i), the passage from means over a.e. circle to all small eps.

## 10. Proposed sheet text (LaTeX) for N054

Line at the top: `\textbf{Our progress:} claimed, audit pending --- partial result (positive solutions are rectifiable).\\` In Section 2 the bullet "What remains" stays; add there the reference \cite{MFR11} for critical measures.
The disclosure sentence required for new sheets is to be added by the coordinator.

```latex
\section{Our progress}
claimed, audit pending --- partial result.

\begin{quote}
\textbf{Partial result; the full characterization remains open.}

All measures are finite Borel measures on $\C$, and $C(\mu)$ is the principal value.
\begin{itemize}
\item[(1)] \emph{Uniqueness at points of zero linear density.} Let $\mu\ge0$. The set of points $z$ with
$\mu(B(z,r))=o(r)$ as $r\to0$ at which $C(\mu)(z)$ exists and equals $0$ has $\mu$-measure zero. More generally, if $h$ is
holomorphic in an open set $\Omega$, the set of $z\in\Omega$ of zero linear density with $C(\mu)(z)=h(z)$ is $\mu$-null.
\item[(2)] \emph{Structure of the positive solutions.} If $\mu\ge0$ has no atoms and $C(\mu)=0$ $\mu$-a.e., then
$\mu=\sum_ig_i\,\mathcal H^1|_{\Gamma_i}$ with countably many rectifiable curves $\Gamma_i$ and
$0\le g_i\in L^1(\mathcal H^1|_{\Gamma_i})$. In particular $\mu=0$ if $\mu$ is purely unrectifiable, or if
$\mu(B(z,r))=o(r)$ for $\mu$-a.e.\ $z$. No curvature, growth-rate or maximal-function hypothesis is needed. Precisely, a
positive measure $\mu$ without atoms is a solution if and only if $\mu=g\,\mathcal H^1|_E$ with $E$ countably $1$-rectifiable and,
at $\mu$-a.e.\ $x$, the one-sided limits of $\nabla U:=\overline{C\mu}$ (as $L^1$ blow-ups on the two sides of the approximate
tangent) are opposite; they are then $\pm\pi g(x)n(x)$, $n$ the unit normal. Here $U$ is the logarithmic potential, and the
condition is equilibrium together with the $S$-property of Stahl and Gonchar--Rakhmanov.
\item[(3)] \emph{Complex measures, finite exceptional set.} Let $\nu$ be complex without atoms and
$F=\{a_1,\dots,a_n\}$. Then $C(\nu)=0$ $|\nu|$-a.e.\ with $\sup_\varepsilon|C_\varepsilon(\nu)|$ locally $|\nu|$-integrable
in $\C\setminus F$ if and only if $(C\nu)^2=P/\prod_k(z-a_k)$ a.e.\ for a polynomial $P$ of degree at most $n-2$
($P=0$ if $n\le1$). The solutions with given $P$ are the measures $\frac1\pi\bar\partial s$, where $s$ is any
measurable branch of the square root with $\bar\partial s$ a finite measure. If $n\le1$, then $\nu=0$.
\end{itemize}
\end{quote}

\noindent\emph{Proofs in brief.}
\begin{itemize}
\item \emph{A log identity.} Let $\nu=\rho\,dA$, $0\le\rho\in C_c^\infty(\C)$, $m=\nu(\C)>0$,
$U(z)=\int\log|z-w|\,d\nu(w)$, so $C\nu=2\partial U$. If the critical points of $U$ are nondegenerate, Green's formula gives
\[\int\log|C\nu|\,d\nu=\sum_{\text{saddles}}U-\sum_{\text{minima}}U+m\log m-m .\]
$U$ is subharmonic, so it has no local maxima, the components of $\{U<t\}$ are simply connected, and the number of minima
minus the number of saddles below level $t$ is the number of these components. Hence, for all such $\nu$,
$\int\log|C\nu|\,d\nu\ge m\log m-m-\min U$.
\item \emph{Item (1).} One may assume $h=0$ and $\operatorname{supp}\mu$ compact (sweep the outer part to a circle and add a
positive measure on the circle that produces $-h$). If the set has positive measure, take a compact part $W$ on which
$\mu(B(z,r))/r$ and $C_r(\mu)(z)$ tend to $0$ uniformly, and spread the mass at each point $a$ uniformly over a disc of
radius $\frac14(\operatorname{dist}(a,W)+s)$. The new measures $\nu_s$ satisfy $|C\nu_s|\le M$ everywhere and
$|C\nu_s|\le\omega(s)\to0$ on a set of $\nu_s$-measure at least $\mu(W)$. So $\int\log|C\nu_s|\,d\nu_s\to-\infty$, against the
lower bound of the identity.
\item \emph{Item (2).} If $C(\mu)$ exists $\mu$-a.e., Tolsa's theorem \cite[Theorem~1.1]{Tol07} splits $\mu$ into atoms, a part
$\sum g_i\mathcal H^1|_{\Gamma_i}$ and a part of zero linear density. By (1) the last part is zero. The condition on
the one-sided gradients follows by blowing up at points with an approximate tangent; for the converse, $C_\varepsilon(\mu)(x)$ is the mean of $C\mu$ over the circle
$|\zeta-x|=\varepsilon$.
\item \emph{Item (3).} The identity $(C\nu)^2=\lim_{\varepsilon\to0}2C(C_\varepsilon(\nu)\,\nu)$ of \cite{MPoV08} is localized: off
$F$ the limit is holomorphic, and at the points of $F$ it has at most simple poles because $\nu$ has no atoms. Conversely,
$C_\varepsilon(\nu)(z)$ is the mean of $C\nu$ over the circle $|\zeta-z|=\varepsilon$, and De~Giorgi's theorem on sets of finite
perimeter applies to $\{C\nu=+\sqrt{P/Q}\}$.
\end{itemize}

\noindent\emph{Novelty and credit.} We found no written statement of the identity, of (1) or of (2). The deep input in (2) is
Tolsa's theorem. Tolsa--Verdera \cite{TV06} proved $\mu=0$ for $\mu=f\,dA$ with complex $f$ (item (1) covers $f\ge0$) and for
positive $\mu$ under two integrability conditions; \cite{MPoV08} assumed an integrable maximal function. Item (3) is close to
\cite{MPoV08} and, for positive measures, to the theory of critical measures \cite[\S5]{MFR11}, where the support is shown to be
a finite union of trajectories of a quadratic differential. For equilibrium measures of finite-gap sets the identity reduces to
a classical formula from the theory of Parreau--Widom sets; pointwise identities for $\log|\nabla u|$ with point masses at
critical points are in \cite{AM92}.

\noindent\emph{What remains.}
\begin{itemize}
\item (1) and (2) for general complex measures (positivity is used in the log identity; the proofs extend to measures that are
locally $h\mu$ with $\mu\ge0$ and $h$ holomorphic without zeros).
\item An intrinsic description of the rectifiable sets and weights that satisfy the condition in (2), beyond (3).
\end{itemize}

% new bibliography entries
\bibitem{Tol07} X.~Tolsa, \emph{Growth estimates for Cauchy integrals of measures and rectifiability}, Geom.\ Funct.\ Anal.\
\textbf{17} (2007), no.~2, 605--643. DOI~10.1007/s00039-007-0598-7.
\bibitem{MFR11} A.~Mart\'inez-Finkelshtein, E.~A.~Rakhmanov, \emph{Critical measures, quadratic differentials, and weak limits of
zeros of Stieltjes polynomials}, Comm.\ Math.\ Phys.\ \textbf{302} (2011), no.~1, 53--111. DOI~10.1007/s00220-010-1177-6;
arXiv:0902.0193.
\bibitem{AM92} G.~Alessandrini, R.~Magnanini, \emph{The index of isolated critical points and solutions of elliptic equations in the
plane}, Ann.\ Scuola Norm.\ Sup.\ Pisa Cl.\ Sci.\ (4) \textbf{19} (1992), no.~4, 567--589.
```

Last edit: 13:42 PT, Monday 21 December 2026. (Two internal checkers read an earlier version, one Sections 2-5 and one Sections 2, 6 and 6bis, and found no fatal error. Their corrections are incorporated; the main ones: the condition in Theorem 2' is equilibrium together
with the S-property, not the S-property alone, and uniqueness in Theorem 3 is now proved. Corollary 2 and that uniqueness proof were written afterwards and have not been read by anyone else. None of this replaces the hostile audit
and the blind reconstruction.)
