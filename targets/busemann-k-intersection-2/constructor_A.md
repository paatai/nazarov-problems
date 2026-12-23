Curated by Paata Ivanisvili

# N118: two unconditional sharp inequalities for I_kK in the open range, in particular for (n,k) = (5,2)

Constructor report, second attack on N118 (after `SKETCH.md`, `NOTE.md`, `code_A/` in this folder, which are by another worker and are not repeated).
Written 22 December 2026, PT; start 02:54, this version see `MAIN_READY.txt`. Ideas and failed routes: `SKETCH_2.md`. Numerical check: `code_A2/`.

## 0. Claims and what is not claimed

**Not claimed:** the conjecture |I_kK| <= |I_kB_K| for k not dividing n. It stays open, also for (5,2).

**Claimed.** Let S = S^{n-1}, and for 0 < beta < 2 put k = (n-beta)/2, so n/2 - 1 < k < n/2 (k real). For n odd the only integer k in this
range is k = (n-1)/2 (beta = 1): (3,1), **(5,2)**, (7,3), (9,4), ...; k divides n only for (3,1). For n even the endpoint beta = 2 is k = n/2 - 1:
(4,1), (6,2), (8,3), (10,4), ...

* **Theorem A.** For every origin-symmetric star body K in R^n and 0 < beta < 2,
  |{ |F_K^| > 1 }|^{2k} * |Gamma_beta^o K|^beta  <=  the same expression for a ball,
  where F_K = ||x||_K^{-n+k}, F_K^ is its Fourier transform (homogeneous of degree -k), and Gamma_beta^o K = { y : int_K |x.y|^beta dx <= 1 }
  is, up to a dilation, the polar L_beta-centroid body of K. No sign condition on F_K^. Both sides are invariant under GL(n). If rho_K is smooth, equality
  holds only for centred ellipsoids. If I_kK exists, then rho_{I_kK}^k = (k/(n-k)) F_K^ on S, and Theorem A reads
  **(|I_kK| / |I_kB_K|)^{2k} <= (|Gamma_beta^o B_K| / |Gamma_beta^o K|)^beta.**
* **Corollary A1 (case beta = 1; first open case (5,2)).** For n = 2k+1 and every K for which I_kK exists,
  (|I_kK|/|I_kB_K|)^{n-1} <= |Gamma_1^o B_K| / |Gamma_1^o K|. By the (polar) Busemann-Petty centroid inequality the right side is >= 1, with equality only
  for ellipsoids; so Theorem A follows from the conjecture, and it is an unconditional weaker form of it. Any counterexample K to the conjecture for (5,2)
  has a polar centroid body smaller than that of B_K at least by the factor (|I_2K|/|I_2B_K|)^{-4}.
* **Corollary A2 (beta = 2, isotropic constant).** For n even, k = n/2 - 1 >= 1 and every K for which I_kK exists,
  L_B/L_K <= (|I_kK|/|I_kB_K|)^{1/n} <= (L_K/L_B)^{1/k},
  L_K the isotropic constant. The left inequality is Theorem 1.3 of Koldobsky, Paouris and Zymonopoulou; the right one is new. Both are equalities for
  ellipsoids; so |I_kK| is close to |I_kB_K| for every star body whose isotropic constant is close to that of the ball (no closeness in the
  Banach-Mazur distance is needed).
* **Corollary A3.** For all even f in L^2(S) and n/2 - 1 < k < n/2: ||Lambda_k f||_{L^{n/k}(sigma)} <= ||f||_{L^2(sigma)}, where Lambda_k = T_k/T_k1
  and T_kf is the Fourier transform of |x|^{-n+k}f(x/|x|) on S. The constant 1 is sharp (f = 1).
* **Theorem B.** Let n = 2k+1 and suppose that I_kK exists. Then |I(I_kK)| <= |I(I_kB_K)|, with equality only for centred ellipsoids (I is the usual
  intersection body). For (5,2): the conjecture is true after one more application of I. This is a corollary of Theorem 2 of
  `paper/busemann-k-intersection` (verified), obtained by choosing one of the bodies in it as I(I_kK).

New as far as I can tell: Theorem A with its corollaries (the link between I_kK and centroid bodies, unconditional for k close to n/2) and Theorem B.
The method of Theorem A is the affine fractional Polya-Szego inequality of Haddad and Ludwig (arXiv:2207.06375, Theorem 6; arXiv:2209.10540, Theorem 12),
applied on the Fourier side to the homogeneous function F_K^; for homogeneous functions it needs a version per logarithmic scale, which is proved here
directly. The new point is that the affine energy of F_K^ is, by Plancherel, the centroid functional of K.

## 1. Notation

f^(xi) = int f(x) e^{-2 pi i x.xi} dx. For even f on S and 0 < k < n, f_[k](x) = |x|^{-n+k} f(x/|x|), and T_kf is the restriction of (f_[k])^ to S.
For f in C^infty(S) this is a C^infty function; T_k1 = lambda = pi^{n/2-k} Gamma(k/2)/Gamma((n-k)/2) > 0; T_k commutes with rotations; on the
harmonics H_{2j} it is multiplication by lambda m_j, |m_j| <= C j^{k-n/2}. *Parseval on S:* if k_1 + k_2 = n and f, g in C^infty(S) are even, then
int_S (T_{k_1}f)(T_{k_2}g) = int_S f g (Lemma 2.2(b) of `paper/busemann-k-intersection`, case l = 2; here int_S is with respect to surface measure).
A star body is a compact set {x : |x| <= rho(x/|x|)} with rho in C(S) positive and even. For 0 < beta < 2 and a star body M:
v_M(zeta) = ||zeta||_M^{-(n+beta)},  psi_M(x) = int_{R^n} (1 - cos(2 pi x.zeta)) v_M(zeta) dzeta.
In polar coordinates, with gamma_beta = (2 pi)^beta int_0^infty (1 - cos t) t^{-1-beta} dt in (0,infty),
(1)  psi_M(x) = gamma_beta int_S rho_M(omega)^{n+beta} |x.omega|^beta domega = gamma_beta (n+beta) int_M |x.y|^beta dy.
Theorem A is proved for a general function: let f in L^2(S) be real and even, f not 0, F = f_[k], W = F^ (homogeneous of degree -k, even, real), and
G_f(y) = int_S f(theta)^2 |theta.y|^beta dtheta,   Gamma_f = { y : G_f(y) <= 1 },   L_f = { xi : |W(xi)| > 1 } (with 0 added), |L_f| = (1/n) int_S |T_kf|^{n/k}.
For f = rho_K^{n-k} we have f^2 = rho_K^{n+beta}, G_f = (n+beta) int_K |x.y|^beta dx, and Gamma_f is a dilate of Gamma_beta^o K.

**Theorem A'.** Let 0 < beta < 2, k = (n-beta)/2, n >= 2 (n > beta). For every real even f in L^2(S), f not 0:
|L_f|^{2k} |Gamma_f|^beta <= |L_1|^{2k} |Gamma_1|^beta.  If f in C^infty(S), equality holds if and only if f = c rho_E^{n-k} for some centred ellipsoid E, c != 0.

## 2. Step 1: the energy of W is the centroid functional

Let f in C^infty(S) and let M be a star body with smooth rho_M. Put W = F^ and
q(W,v) = int_S int_{R^n} |W(theta) - W(eta)|^2 v(theta - eta) deta dtheta   (v = v_M).

**Lemma 1.** q(W,v_M) = 2 int_S f(theta)^2 psi_M(theta) dtheta.

*Proof.* (a) *The operator.* For xi != 0 let A W(xi) = lim_{eps -> 0} int_{|xi-eta|>eps} (W(xi)-W(eta)) v(xi-eta) deta = -(1/2) int (W(xi+zeta)+W(xi-zeta)-2W(xi)) v(zeta) dzeta.
The second integral converges absolutely (second differences are O(|zeta|^2) near 0 and beta < 2; |W(eta)| <= C|eta|^{-k} is locally integrable;
v decays like |zeta|^{-n-beta}), and the truncated integrals are bounded by C|xi|^{-k-beta}, uniformly in eps > 0 (scale xi to |xi| = 1).
Let v_eps = v 1_{|zeta|>eps}; this is an integrable function. The inverse Fourier transform of W int v_eps - W*v_eps is F (int v_eps - v_eps^v) = F psi_eps,
psi_eps(x) = int (1-cos(2 pi x.zeta)) v_eps(zeta) dzeta. As eps -> 0, psi_eps increases to psi_M <= C|x|^beta, and |F| psi_M <= C|x|^{-k} is locally integrable;
on the other side the functions converge pointwise and are bounded by C|xi|^{-(n-k)}, which is also locally integrable (k + beta = n - k).
So both sides converge in the sense of tempered distributions, and AW is the Fourier transform of psi_M F. The function psi_M is smooth on S (by (1) and the
Funk-Hecke formula, it is a smooth function convolved with |x.omega|^beta), so psi_M F = g_[n-k] with g = f psi_M|_S in C^infty(S), and T_{n-k} g = AW on S.
Parseval's formula on S with k_1 = k, k_2 = n-k gives  int_S W AW dtheta = int_S f^2 psi_M dtheta.
(b) *Symmetrization.* Let R_eps = { (xi,eta) : |xi-eta| > eps max(|xi|,|eta|) }. This set is symmetric in (xi,eta) and invariant under dilations.
Let h in C_c((0,infty)), h >= 0, int_0^infty h(r) dr/r = 1. Since |W(xi)-W(eta)|^2 v(xi-eta) and W(xi)(W(xi)-W(eta)) v(xi-eta) are homogeneous of degree
-2k-n-beta = -2n in (xi,eta), the substitution xi = r theta, eta = r eta' gives
q_eps := int_S int_{R_eps(theta)} |W(theta)-W(eta)|^2 v deta dtheta = iint_{R_eps} |W(xi)-W(eta)|^2 v(xi-eta) h(|xi|) dxi deta,
and 2 int_S W A_eps W dtheta = 2 iint_{R_eps} W(xi)(W(xi)-W(eta)) v(xi-eta) h(|xi|) dxi deta, where A_eps W(theta) = int_{R_eps(theta)} (W(theta)-W(eta)) v(theta-eta) deta.
Their difference is D_eps = iint_{R_eps} (W(eta)^2-W(xi)^2) v(xi-eta) h(|xi|) dxi deta = (1/2) iint_{R_eps} (W(eta)^2-W(xi)^2) v(xi-eta) (h(|xi|)-h(|eta|)) dxi deta
(swap the variables and average). In polar coordinates (xi,eta) = r(xi',eta') of R^{2n}, the r-integral of h(r|xi'|)-h(r|eta'|) with respect to dr/r is 1-1 = 0; Fubini's
theorem applies because |W(eta')^2-W(xi')^2| v(xi'-eta') is integrable over S^{2n-1} cap R_eps (the only singularities are |eta'|^{-2k} and |xi'|^{-2k}, and 2k < n).
So D_eps = 0 and q_eps = 2 int_S W A_eps W. As eps -> 0, q_eps increases to q(W,v). On S, R_eps(theta) differs from { |theta-eta| > eps } only by the set
eps < |theta-eta| <= eps max(1,|eta|), of measure O(eps^{n+1}), where |W(theta)-W(eta)| v <= C eps^{1-n-beta}; so A_eps W -> AW uniformly on S (the difference is
O(eps^{2-beta})). Hence q(W,v) = 2 int_S W AW = 2 int_S f^2 psi_M. []

## 3. Step 2: rearrangement of homogeneous functions

For a star-shaped set L = { |x| < rho_L(x/|x|) } with rho_L continuous and nonnegative (not identically 0), |L| = (1/n) int_S rho_L^n; let L* be the ball with |L*| = |L|, and
similarly M*. Put u_L = ||.||_L^{-k} (= rho_L^k on S, homogeneous of degree -k), and for lambda > 1
I_{L,v}(lambda) = int_L int_{(lambda L)^c} v(xi-eta) deta dxi in (0,infty].

**Lemma 2.** (a) q(u_L, v) = 4k^2 int_1^infty lambda^{-k-1} I_{L,v}(lambda) dlambda for every v = v_M (M any star body).
(b) I_{L,v_M}(lambda) >= I_{L*,v_{M*}}(lambda) for every lambda > 1. Hence q(u_L, v_M) >= q(u_{L*}, v_{M*}).
(c) If q(u_L,v_M) = q(u_{L*},v_{M*}) < infty, then L is, up to a null set, a centred ellipsoid.

*Proof.* (a) For a, b >= 0, |a-b|^2 = 2 int_0^infty int_s^infty (1_{a>t} 1_{b<=s} + 1_{b>t} 1_{a<=s}) dt ds. With h as in Lemma 1, homogeneity and a swap of variables give
q(u_L,v) = 2 iint_{0<s<t} iint 1_{u_L(xi)>t} 1_{u_L(eta)<=s} [h(|xi|)+h(|eta|)] v(xi-eta) dxi deta ds dt.
{u_L > t} = aL with a = t^{-1/k}, {u_L <= s} = (bL)^c with b = s^{-1/k} > a, and ds dt = k^2 (ab)^{-k-1} da db. Put b = a lambda and xi = a xi', eta = a eta'. The powers of a
combine to a^{2n-(n+beta)-2k-1} = a^{-1}, and int_0^infty [h(a|xi'|)+h(a|eta'|)] da/a = 2. All integrands are nonnegative, so Tonelli's theorem applies. []
(b) Let v_m = min(v_M, m), an integrable function. Then int_L int_{(lambda L)^c} v_m = |L| int v_m - int_L int_{lambda L} v_m(xi-eta) deta dxi. The first term does not change when L and M are
replaced by L* and M*, and (v_m)* = min(v_{M*}, m), because all superlevel sets of v_M are dilates of M. By the Riesz rearrangement inequality the second integral does not decrease.
Let m -> infinity (monotone convergence).
(c) By (a) and (b), I_{L,v_M} = I_{L*,v_{M*}} for almost every lambda > 1. Put R_m(lambda) = int_{L*} int_{lambda L*} v_{M*,m} - int_L int_{lambda L} v_{M,m} >= 0; this increases with m and
its limit is I_{L,v_M}(lambda) - I_{L*,v_{M*}}(lambda) = 0, so R_m(lambda) = 0 for all m. Writing v_m = int_0^m 1_{v_M>r} dr, we see that for almost every (lambda, r) there is equality in
Riesz's inequality for the sets L, lambda L and {v_M > r} = r^{-1/(n+beta)} M. We can choose such lambda close to 1 and r so that the radii alpha = r_L, lambda r_L and gamma = r^{-1/(n+beta)} r_M of
the three symmetrized sets satisfy |alpha - lambda alpha| < gamma < (1+lambda) alpha. Burchard's theorem says that L is, up to a null set, a translate of an ellipsoid; since L = -L,
the ellipsoid is centred. []

## 4. Step 3: proof of Theorem A'

*The basic inequality.* Let f in C^infty(S) be even, f not 0, W = (f_[k])^, and let M be a star body with smooth rho_M. T_k is injective on even smooth functions (all
multipliers are nonzero), so |W| = u_{L_f} is continuous and not identically 0. By Lemma 1, ||W(xi)|-|W(eta)|| <= |W(xi)-W(eta)| and Lemma 2(b),
(2)  2 int_S f^2 psi_M = q(W,v_M) >= q(|W|,v_M) = q(u_{L_f},v_M) >= q(u_{(L_f)*}, v_{M*}).
For f = 1: W_1 = lambda |xi|^{-k}, L_1 is the ball of radius lambda^{1/k}, and q(W_1,v_B) = 2 int_S psi_B (Lemma 1). Let r_L = (|L_f|/|L_1|)^{1/n}, r_M = (|M|/|B|)^{1/n}. Then
u_{(L_f)*} = r_L^k W_1 and v_{M*} = r_M^{n+beta} v_B, so the right side of (2) is 2 r_L^{2k} r_M^{n+beta} int_S psi_B. By (1) and Fubini's theorem,
int_S f^2 psi_M = gamma_beta int_S rho_M^{n+beta} G_f domega = gamma_beta (n+beta) int_M G_f dy. So
(3)  int_M G_f dy >= r_L^{2k} (|M|/|B|)^{(n+beta)/n} int_B G_1 dy   for every star body M
(first for smooth rho_M, then for all M, because both sides are continuous in rho_M for uniform convergence).

*Optimal M.* f is not 0, so G_f > 0 on S, and Gamma_f = {G_f <= 1} is a star body; its radial function G_f^{-1/beta} is smooth. By homogeneity
int_{Gamma_f} G_f = (n/(n+beta)) |Gamma_f|. Let Gamma_1 = r_1 B; then int_B G_1 = (n/(n+beta)) r_1^{-beta} |B|. Take M = Gamma_f in (3):
(|Gamma_f|/|B|)^{-beta/n} >= r_L^{2k} r_1^{-beta},  that is,  (|L_f|/|L_1|)^{2k} <= (|Gamma_1|/|Gamma_f|)^beta.
(This M is the optimal one: for fixed |M|, int_M G_f is minimal when M is a sublevel set of G_f.)

*General f in L^2(S).* Let f_j be averages of f over small rotations with smooth densities; f_j in C^infty(S) is even, f_j -> f in L^2(S). T_k maps L^2(S) into H^{n/2-k}(S), and
H^{n/2-k}(S) embeds into L^{n/k}(S) because 1/2 - (n/2-k)/(n-1) <= k/n (this is n-2k >= 0); so |L_{f_j}| -> |L_f|. Since f_j^2 -> f^2 in L^1(S), G_{f_j} -> G_f uniformly on S and
|Gamma_{f_j}| -> |Gamma_f|. []

*Equality for smooth f.* If equality holds, all inequalities in (2) with M = Gamma_f are equalities; q is finite, because 2 int f^2 psi_M < infty. By Lemma 2(c), L_f is a centred
ellipsoid E' up to a null set, and since rho_{L_f} is continuous, |W| = ||.||_{E'}^{-k} everywhere. W is continuous and has no zero on the connected set S, so W = +-||.||_{E'}^{-k}. If E' = A^{-T}B with
A in GL(n), then F_E = |A^{-1}x|^{-n+k} for E = AB has the Fourier transform |det A| lambda |A^T xi|^{-k} = |det A| lambda ||xi||_{E'}^{-k}. The Fourier transform is injective, so f_[k] = c F_E,
f = c rho_E^{n-k}. Conversely, there is equality for f = c rho_E^{n-k}: multiplying f by c multiplies |L_f|^{2k} by |c|^{2n} and |Gamma_f|^beta by |c|^{-2n}, and for c = 1 this is
the case K = E of the following remark. []

*Invariance under GL(n) for star bodies.* For f = rho_K^{n-k}: F_{AK} = F_K o A^{-1}, F_{AK}^ = |det A| F_K^ o A^T, so L_{AK} = |det A|^{1/k} A^{-T} L_K; and
int_{AK} |x.y|^beta dx = |det A| int_K |x.A^T y|^beta dx, so Gamma_beta^o(AK) = |det A|^{-1/beta} A^{-T} Gamma_beta^o K. Then |L_{AK}|^{2k} |Gamma_beta^o(AK)|^beta changes by the factor
|det A|^{2n - 2k - n - beta} = 1. In particular there is equality for all centred ellipsoids.

## 5. Case beta = 2 and Corollaries A1-A3

*beta = 2.* Let n >= 3 and k = n/2-1. For smooth even f not 0 and beta -> 2-, k_beta = (n-beta)/2 -> k, and T_{k_beta} f -> T_k f uniformly on S (the multipliers are continuous in k and bounded by
C j^{k-n/2} uniformly near k, and the harmonic coefficients of f decrease rapidly); G_f and the quantities for f = 1 are continuous in beta. So Theorem A' holds for beta = 2, k = n/2-1, first for smooth f,
then for f in L^2(S) as in Section 4 (H^1(S) embeds into L^{n/k}(S) for n >= 3). (Equality holds for ellipsoids; uniqueness is not claimed for beta = 2.) Alternatively one can use the
sliced Polya-Szego inequality for int |A grad W|^2, A in GL(n).

*A1.* If I_kK exists, then rho_{I_kK}^k = (k/(n-k)) F_K^ on S (Koldobsky; see the sheet), so |I_kK|/|I_kB_K| = |L_K|/|L_{B_K}|, and Theorem A gives A1 for beta = 1. For beta >= 1 the inequality
|Gamma_beta^o K|^beta |K|^{n+beta} <= |Gamma_beta^o B|^beta |B|^{n+beta} is the polar L_beta-centroid inequality of Lutwak and Zhang (beta = 1: Busemann-Petty centroid inequality,
polar form, Petty), with equality only for centred ellipsoids. So for beta >= 1 the conjecture would imply Theorem A.

*A2.* For beta = 2, int_K (x.y)^2 dx = y^T S_K y with S_K = int_K x x^T dx, so |Gamma_2^o K| = |B| (det S_K)^{-1/2}. The isotropic constant satisfies
L_K^2 = (det S_K)^{1/n} |K|^{-1-2/n}. If |K| = |B_K|, then (|Gamma_2^o B_K|/|Gamma_2^o K|)^2 = (L_K/L_B)^{2n}, and Theorem A gives |I_kK|/|I_kB_K| <= (L_K/L_B)^{n/k}. The lower bound is
Theorem 1.3 of Koldobsky-Paouris-Zymonopoulou (arXiv:1105.2629), valid for every k. For k = 1 (n = 4) the upper bound is weaker than Busemann's inequality; for n >= 8 the pair
(n, n/2-1) is not covered by Theorem 1 of `paper/busemann-k-intersection` (n/k = 2 + 4/(n-2) is not an integer).

*A3.* Take M = B in (3). By Fubini's theorem int_B G_f = (n+beta)^{-1} int_S f(theta)^2 int_S |theta.omega|^beta domega dtheta = c int_S f^2 with c independent of f. So (3) reads
r_L^{2k} <= int f^2 dsigma, and r_L^k = ||T_kf||_{L^{n/k}(sigma)}/lambda = ||Lambda_k f||_{L^{n/k}(sigma)}. For f in L^2(S) use the approximation of Section 4. (A sharp subcritical Sobolev inequality for Lambda_k; since n/k > 2, it does not follow from |m_j| <= 1.)

## 6. Theorem B

Let n = 2k+1 and L = I_kK. In Theorem 2 of `paper/busemann-k-intersection` take l = 3, (k_1,k_2,k_3) = (k,k,1), K_1 = K_2 = K and K_3 = N := IL, which is a star body; I_1N exists.
Let R be the spherical Radon transform; it is self-adjoint on L^2(S), and rho_{IM} = c_1 R[rho_M^{n-1}] for every star body M. So, with n - 1 = 2k,
int_S rho_L^{2k} rho_{I_1N} dsigma = c_2 int_S rho_L^{2k} R[rho_N^{2k}] dsigma = c_2 int_S R[rho_L^{2k}] rho_N^{2k} dsigma = c_3 int_S rho_N rho_N^{2k} dsigma = c_4 |IL|.
By Theorem 2 this is at most the value for the balls B_K, B_K, B_N, which is c_5 |K|^{2(n-k)/n} |IL|^{(n-1)/n}. Hence |IL|^{1/n} <= (c_5/c_4) |K|^{2(n-k)/n}. If K is a ball, then L and N are balls
and there is equality in every step; so (c_5/c_4) is the constant for which |I(I_kK)| <= |I(I_kB_K)|. If equality holds, then equality holds in Theorem 2, and K is a centred ellipsoid;
the converse follows from the equivariance of I_k and I under GL(n). []

(The same argument works for all integers n > 2k with n-2k >= 2 whenever I_{n-2k}(I_kK) exists, and gives |I_{n-2k}(I_kK)| <= |I_{n-2k}(I_kB_K)|.)

## 7. Numerical check (evidence only)

`code_A2/check_52.py` (zonal star bodies, 60 even harmonics, output `check_52.out`): (n,k) = (5,2), (7,3), (9,4), (5,1.8), (7,2.7), three amplitudes, 149 random bodies each. The normalized left side of
Theorem A is at most 1 in every case (maximum 0.9999...), also for the bodies (up to 74 of 149 per run) for which F_K^ changes sign; for an ellipsoid of revolution it is 1 up to the quadrature
error of |t|^beta (4e-5). Theorem B: the ratio is at most 1 in every case. The conjecture itself also held in all cases, in agreement with `NOTE.md`.
`code_A2/ascent_symmetric.py`: local ascent of the conjecture's ratio over O(a)xO(b)-invariant bodies, (5,2) with a = 1, 2 and (7,3) with a = 1, 2, 3, six starts each, without the condition
F_K^ >= 0: the ratio never exceeded 1 (maximum 1.000000, reached in the limit), and the product in Theorem A stayed at most 1.

## 8. Status of N118 after this report

Open: the conjecture for k not dividing n, first case (5,2). For (5,2) two unconditional sharp inequalities are now known: |I_2K|^4 |Gamma_1^o K| <= the value of B_K, and
|I(I_2K)| <= |I(I_2B_K)|. Each follows from the conjecture together with a known inequality (the first with Petty's polar centroid inequality, the second with Busemann's inequality), so both are
necessary for the conjecture and are now proved without it.

## Errata after the audit (22 December 2026, 05:55 PT)

The text above is unchanged (md5 without this section: 8f9791760284d94a0505cd8af79c22b7). Corrections required by `audit_hostile_A.md`; the blind reconstruction `blind_reconstruction_A.md` found the same facts independently.
1. **A3 is not new in substance.** It follows from the sharp Hardy-Littlewood-Sobolev inequality on the sphere (Lieb 1983; in spectral form Beckner, Ann. of Math. 138 (1993)), for all 0 < k < n/2, with equality only
   for constants: the multipliers satisfy gamma_2j m_j^2 < 1 for j >= 1. The remark in brackets at the end of A3 in Section 5 is withdrawn. The right inequality of **A2** is A3 for k = n/2 - 1 after a linear map to isotropic
   position; so it follows from the same known inequality, with equality only for centred ellipsoids. For all 0 < k < n/2 the same argument gives (V_k(K)/V_k(B_K))^{2k/n} <= min_{A in SL(n)} int_K |Ax|^{n-2k} dx / int_{B_K} |x|^{n-2k} dx.
2. **Section 6, last remark.** Theorem 2 of the paper cannot be applied as stated if n - 2k >= 2. The remark is true for all integers 1 <= k < n/2, and I_{n-2k}(I_kK) exists whenever I_kK exists: its radial function to the power
   n - 2k is a multiple of F_K*F_K > 0. Proof: Section 4.3 of the audit, Section 8 of the blind reconstruction.
3. **Theorem A:** n >= 2. Equality holds only for centred ellipsoids for all star bodies (no smoothness), and in Theorem A' only for f = c rho_E^{n-k} for all f in L^2(S).
4. **Credits.** The identity between the affine fractional L^2 energy of u and the centroid functional of |u^|^2 is recorded in arXiv:2605.03732, (2.3), and arXiv:2612.30263, Proposition 5. For 0 < beta < 1 the polar
   L_beta-centroid inequality is Theorem 2.2 of arXiv:2211.16263; so the conjecture for real k implies Theorem A for all 0 < beta < 2.
5. Parseval's formula on S is Lemma 2.3(b) of `paper/busemann-k-intersection`, not Lemma 2.2(b).
