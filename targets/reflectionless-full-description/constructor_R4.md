Curated by Paata Ivanisvili

# Rotation-invariant reflectionless measures, and all measures with (d-1)-dimensional symmetry: complete description by ordered masses (N060)

Problem N060. Constructor R, fourth report, 30 December 2026. It continues `constructor_R2.md` ([R2], Theorem B: the products). [A] is `targets/reflectionless-growth-3/constructor_A.md`.

**Status: COMPLETE for measures invariant under a connected group of isometries with (d-1)-dimensional orbits; PARTIAL for N060.** Proved: a rotation-invariant reflectionless measure is given, up to a dilation, by its ordered masses (which spherical shells carry atoms of the radial mass, in which order, and how much diffuse mass lies between them), and every such datum of infinite mass occurs. In particular every sequence of positive masses with infinite sum is realized by concentric spheres, in exactly one way up to dilation. None of these measures, except c m_d, is a product.

## 1. Claims

d >= 2, d-1 < s < d, beta = s-d+1 in (0,1). omega_t is the rotation-invariant probability measure on {|x| = t}. For a measure nu on (0,infinity) with nu((0,R]) < infinity for all R let mu_nu = int omega_t dnu(t). *Quantile function* Q : (0,infinity) -> (0,infinity) (nondecreasing, left-continuous, Q_#m_1 = nu) and *mass structure* S (one interval (tau,tau'] of the mass axis for each atom x of nu, [tau,tau'] = closure of {Q = x}) as in [R2], type R.

**Theorem E.** (a) Every nonzero rotation-invariant reflectionless measure on R^d (diffuse, restricted growth) is mu_nu for some nu of infinite mass. (b) For every family S of pairwise disjoint bounded intervals (tau,tau'] of (0,infinity) there is exactly one nu with mass structure S, up to dilations of R^d, for which mu_nu is reflectionless. For S empty it is c m_d.

**Corollary 1 (concentric spheres).** For w_0, w_1, ... > 0 there are radii 0 < r_0 < r_1 < ... -> infinity for which sum w_j omega_{r_j} is reflectionless if and only if sum w_j = infinity, and they are unique up to a common factor.

**Theorem E' (all measures with (d-1)-dimensional symmetry).** Let mu != 0 be a reflectionless measure on R^d for the s-Riesz transform, invariant under a connected group of isometries that has an orbit of dimension d-1. Up to a rigid motion, mu = m_{d-1} x nu with nu as in Theorem B of [R2], or mu = m_{d-m} x mu_nu with 2 <= m <= d and mu_nu on R^m as in Theorem E for the index s-d+m. So all of them are given by ordered masses, and all ordered masses of infinite total mass occur (for m_{d-1} x nu also one single atom).

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Kernel facts (K1)-(K5), Lemma 1 (pair inequality) | [proved]; checked numerically, code_R/radial.py |
| Proposition 2 (weak equation) | [proved] |
| Lemma 3 (universal inequalities), Proposition 4 (limits) | [proved] |
| Lemmas 5-7 (finite problems, squeezing) | [proved]; Lemma 7 uses [A], Lemma 7 |
| Proposition 8 (discrete window problems converge) | [proved] |
| Theorem E, Corollary 1 | [proved] |
| Theorem E' | [proved]; uses Theorem B of [R2] and the classification of isoparametric hypersurfaces of R^d (Levi-Civita, Segre) |

The structure theory of the paper (isolated atoms, no singular continuous part, energy condition (H1)) is NOT used for the rotation-invariant measures. Nobody else has checked the text.

## 3. The kernel of concentric spheres

C, c are positive constants depending only on d and s. e is a unit vector, W(r,t) = int |re-x|^{1-s}domega_t(x), and
a_n = ((s-1)/2)_n(beta/2)_n/((d/2)_n n!) > 0, a_0 = 1, a_n ~ C n^{s-d-1}, W_1 = sum a_n < infinity.

(K1) W(r,t) = sum_n a_n min(r,t)^{2n}max(r,t)^{1-s-2n}; W is continuous on (0,infinity)^2 and W(r,r) = W_1r^{1-s}; c <= W(r,t)max(r,t)^{s-1} <= C.
Indeed W is symmetric (rotate e), so for r < t it is the mean of |y|^{1-s} over a sphere of radius r about a point at distance t from 0. Delta|y|^{-p} = p(p+2-d)|y|^{-p-2} gives Delta^n|y|^{1-s} = 4^n((s-1)/2)_n(beta/2)_n|y|^{1-s-2n}, and (K1) is Pizzetti's formula; the series converges for r < t because the mean is real-analytic in r < t and the coefficients are positive. By monotone convergence (K1) holds for r = t.

(K2) For r != t the field of omega_t at x, |x| = r, is K(r,t)x/|x| with K(r,t) = -(s-1)^{-1}dW/dr = r^{-s}kap(t/r),
kap(x) = (s-1)^{-1}sum(2n+s-1)a_nx^{2n} for 0 < x < 1,  kap(x) = -(s-1)^{-1}sum 2n a_nx^{1-s-2n} for x > 1.
Put kap(1) = W_1/2 and K(r,r) = r^{-s}kap(1) (the self-force, see Section 4). Then kap >= 1 on (0,1), kap < 0 on (1,infinity), D := kap' > 0 on both intervals; kap -> +infinity as x -> 1-, kap -> -infinity as x -> 1+, |kap(x)| <= C|x-1|^{-beta} for 1/2 < x < 2, x != 1, and c x^{-1-s} <= |kap(x)|, with |kap(x)| <= Cx^{-1-s} for x >= 2.
(K3) D(1/x) = x^{1+s}D(x) for x > 1. For r < t, r|K(r,t)| = r^{1-s}|kap(t/r)| = (s-1)^{-1}sum 2n a_nr^{2n}t^{1-s-2n} increases with r.
(K4) rK(r,t)+tK(t,r) = W(r,t) for all r, t > 0 (Euler's identity for the homogeneous function W; for r = t by the definition of K(r,r)).
(K5) B(x) := kap(x)+kap(1/x) is continuous on (0,infinity), 1 <= B <= C, B(1) = W_1, and B(x)-1 <= Cx^{-2} for x >= 1. Indeed for x > 1, B(x) = (s-1)^{-1}sum a_nx^{-2n}[2n(1-x^{1-s})+s-1], and sum 2n a_nx^{-2n} <= C|x-1|^{-beta} for 1 < x < 2, so the first part tends to 0 as x -> 1+.

**Lemma 1 (pair inequality).** Let 0 < a < a', 0 < b < b', x = a'/a, y = b'/b, Del = kap(y)-kap(x), Del' = kap(1/y)-kap(1/x). Then
b^{1-s}Del+b'^{1-s}Del' >= 0 >= a^{1-s}Del+a'^{1-s}Del'.
Proof. Del = int_x^yD(z)dz, and by (K3) Del' = -int_x^yD(1/z)z^{-2}dz = -int_x^yz^{s-1}D(z)dz (signed integrals; x, y > 1). So y^{s-1}Del+Del' = int_x^y(y^{s-1}-z^{s-1})D(z)dz >= 0 and x^{s-1}Del+Del' = int_x^y(x^{s-1}-z^{s-1})D(z)dz <= 0, both for x <= y and for x >= y. Multiply by b'^{1-s} and by a'^{1-s}. QED

## 4. The weak equation

A diffuse measure has no atom at 0, so a rotation-invariant diffuse mu is mu_nu, nu the image of mu under |x|. By (K1), mu_nu is diffuse with restricted growth if and only if
(D) int int_{(0,1]^2}max(r,t)^{1-s}dnu dnu < infinity,  (R) int(1+t)^{-1-s}dnu(t) < infinity.
We assume (D) and (R) and put for p > 0
I(p) = (1/2)int int_{(0,p]^2}B(t/r)dnu dnu,  J(p) = int int_{r<=p<t}|kap(t/r)|dnu dnu,
I_1(p) = (1/2)int int_{(0,p]^2}W(r,t)dnu dnu,  J_1(p) = int int_{r<=p<t}r|K(r,t)|dnu dnu.

**Proposition 2.** The following are equivalent: (i) mu_nu is reflectionless; (ii) I_1 = J_1 almost everywhere on (0,infinity); (iii) I = J almost everywhere. If they hold, then for EVERY p > 0: J(p) <= I(p), J_1(p) <= I_1(p), and the same for the cut left of p: int int_{r<p<=t}|kap(t/r)| <= I(p-), int int_{r<p<=t}r|K(r,t)| <= I_1(p-).

Proof. Let G be the set of the Lipschitz functions g on [0,infinity) with compact support and g(0) = 0, and L(g) = (1/2)int int [K(r,t)g(r)+K(t,r)g(t)]dnu dnu, where pairs with one point far outside supp g are taken last. This converges absolutely: for r < t, by (K4), the bracket equals rK(r,t)[g(r)/r-g(t)/t]+W(r,t)g(t)/t, |g(r)/r-g(t)/t| <= C(t-r)/t, and r|K(r,t)|(t-r)/t <= Ct^{1-s} by (K2), so (D) applies near 0; for t -> infinity use |K(r,t)| <= Crt^{-1-s} and (R).
*(i) <=> L = 0 on G.* For g in G the functions f_i = g(|x|)x_i/|x| are Lipschitz and int f_idmu_nu = 0. Symmetrizing the pairing of the source (antisymmetry of K, |x-y|^{1-s} locally integrable), sum_i<R(f_imu),1>_i = -(1/2)int int K(x-y).(x g(|x|)/|x|-y g(|y|)/|y|)dmu dmu (far part last). Integration over the spheres gives -L(g); for |x| = |y| = r one gets (1/2)r^{-1}g(r)int|x-y|^{1-s} = g(r)W_1r^{-s}/2 = K(r,r)g(r). So (i) implies L = 0. Conversely let f in Lip_0, int f dmu = 0, T(f) = <R(f mu),1> in R^d. By rotation invariance T(f o rho^{-1}) = rho T(f) for rho in O(d), so e.T(f) = int (rho e).T(f o rho^{-1})drho = sum_iT_i(X_i), X(x) = int (rho e)f(rho^{-1}x)drho. X is O(d)-equivariant, hence X(x) = g(|x|)x/|x| with g in G, and e.T(f) = -L(g) = 0.
*Formula.* Let th be Lipschitz with compact support in [0,infinity). For r < t, th(r) = -int 1_{r<=p}th'(p)dp and (K4) give rK(r,t)th(r)+tK(t,r)th(t) = -int th'(p)[W 1_{t<=p}-r|K(r,t)|1_{r<=p<t}]dp. So L(r th) = -int_0^infinity th'(I_1-J_1)dp; absolute convergence follows from r|K(r,t)|(t-r)/t <= Ct^{1-s}. In the same way, with kap(x)+kap(1/x) = B, L(r^s th) = -int_0^infinity th'(I-J)dp. Both formulas extend to all g in G, th = g/r or g/r^s, |th'| <= C/r, resp. C r^{-s}, near 0: the double integrals converge by the bound for L. As th' is arbitrary, (ii) and (iii) are each equivalent to L = 0.
*Every p.* Let p_n decrease to p with J(p_n) = I(p_n). Then 1_{r<=p_n<t} -> 1_{r<=p<t}, and Fatou's lemma gives J(p) <= lim I(p_n) = I(p). For p_n increasing to p, 1_{r<=p_n<t} -> 1_{r<p<=t} and I(p_n) -> I(p-). The same for I_1, J_1. QED

**Infinite mass (Theorem E(a)).** Let mu_nu be reflectionless and 0 < nu((0,infinity)) < infinity. By (K2), int_R^{2R}J(p)dp/p <= C nu((0,infinity))nu((R,infinity)) -> 0 as R -> infinity, while I(p) >= nu((0,p])^2/2. This contradicts I = J almost everywhere.

**Labels.** Let N(p) = nu((0,p]), let Q be the quantile function and S the mass structure of nu, and E = (0,infinity) minus the interiors of the elements of S. For e in E put
Psi(e) = (1/2)int int_{(0,e]^2}B(Q(tau')/Q(tau)) - int int_{tau<=e<tau'}|kap(Q(tau')/Q(tau))|,
Psi_1(e) = (1/2)int int_{(0,e]^2}W(Q(tau),Q(tau')) - int int_{tau<=e<tau'}Q(tau)|K(Q(tau),Q(tau'))|  (Lebesgue measure dtau dtau').
If mu_nu is reflectionless, then Psi(e) >= 0 and Psi_1(e) >= 0 for all e in E, and Psi(N(p)) = Psi_1(N(p)) = 0 for almost every p > 0.   (1)
Indeed let p = Q(e). If e = N(p), these are I(p)-J(p) and I_1(p)-J_1(p). Otherwise p is an atom and e = N(p-); then Q(tau) < p for tau < e and Q(tau') >= p for tau' > e, and Proposition 2 for the cut left of p applies. For almost every p the first case holds with e = N(p) and equality.

**Traps.** For theta >= 0 a *theta-measure* is a measure nu != 0 with (R) for which
I(p) = J(p)+theta int_{(0,p]}r^{1+s}dnu for almost every p, and I_1(p) = J_1(p)+theta int_{(0,p]}r^2dnu for almost every p.   (2)
For theta = 0 and with (D) these are the nu with mu_nu reflectionless. A finite sum nu = sum_{i<=n}w_idelta_{r_i}, r_1 < ... < r_n, with
F_i := sum_jw_jK(r_i,r_j) = theta r_i for all i   (3)
is a theta-measure: multiply (3) by w_ir_i^s, resp. w_ir_i, and sum over r_i <= p; by (K4), (K5) the terms with both indices in the sum give I(p), resp. I_1(p). In this case (2) holds for every p.

## 5. Universal inequalities and limits

For a theta-measure nu let a(y) = theta+int_{t>y}t^{-1-s}dnu(t) and Lam(y) = N(y)+y^{1+s}a(y), y > 0.

**Lemma 3.** With constants depending only on d and s:
(a) N(y) <= C_2y^{1+s}a(y) for all y > 0;  (b) a(y) <= C_1N(y)y^{-1-s} for y in supp nu;
(c) for rho >= 1 and R > 0, rho^kappa Lam(R) <= Lam(rho R) <= rho^{1+s}Lam(R), kappa = (1+s)/(1+C_2); and N(y) <= Lam(y) <= C_3N(y) for y in supp nu.

Proof. (a) Let N(y) > 0. For r <= y_1 < t, |kap(t/r)| <= |kap(t/y_1)|, so J(y_1) <= N(y_1)Y(y_1), Y(y_1) = int_{t>y_1}|kap(t/y_1)|dnu(t). By (K2), int_y^{2y}Y(y_1)dy_1/y <= C int_{t>y}(y/t)^{1+s}dnu(t). So there is y_1 in (y,2y) with (2) and Y(y_1) <= Cy^{1+s}a(y). As I(y_1) >= N(y_1)^2/2, (2) gives N(y_1)/2 <= Cy^{1+s}a(y)+theta(2y)^{1+s}.
(b) First let y satisfy (2) and nu((y/2,y]) > 0. Let v in (y/4,y/2) satisfy (2) and V = (v,y]. Subtract (2) at v from (2) at y. For r in V, t <= v the terms B(t/r) and |kap(r/t)| add up to kap(t/r), so
(1/2)int int_{VxV}B(t/r) + int_{r in V}int_{t<=v}kap(t/r) = int_{r in V}int_{t>y}|kap(t/r)| + theta int_Vr^{1+s}dnu.   (4)
The right side is >= c nu(V)y^{1+s}a(y) by (K2). On the left kap(t/r) <= kap(t/v) for r >= v, and the mean over v in (y/4,y/2) of int_{t<v}kap(t/v)dnu(t) is <= CN(y); so for a suitable v the left side is <= Cnu(V)^2+nu(V)CN(y). Divide by nu(V) > 0. If y in supp nu, apply this to a sequence y' -> y+ with (2); N and a are right-continuous, and nu((y'/2,y']) > 0.
(c) Lam(R) = theta R^{1+s}+int min(1,(R/t)^{1+s})dnu(t), so the upper bound is clear, and RLam'(R) = (1+s)R^{1+s}a(R) almost everywhere. By (a), Lam(R) <= (1+C_2)R^{1+s}a(R), so RLam' >= kappa Lam. For y in supp nu, (a) and (b) give Lam(y) <= (1+C_2)y^{1+s}a(y) <= C_3N(y). QED

**Proposition 4 (limits).** Let S be a family as in Theorem E, E as in Section 4, M_n in E, M_n -> infinity, and let P_n be a partition of (0,M_n] into finitely many intervals (cells) with end points in E and 0 such that the first n elements of S contained in (0,M_n] (in a fixed enumeration) are cells and all other cells have length <= 1/n. Let nu_n be solutions of (3), theta = theta_n, whose weights are the lengths of the cells of P_n in their order, and Q_n their quantile functions, with Q_n(tau_*) = 1 for a fixed label tau_*. Then theta_n -> 0, and a subsequence of Q_n converges almost everywhere to the quantile function of a measure nu with mass structure S for which mu_nu is reflectionless.

Proof. *Positions.* N_n(Q_n(tau)) is the right end point of the cell of tau; it lies between tau and a number C(tau) that does not depend on n. By Lemma 3(c), if Q_n(tau) >= 1, then Q_n(tau)^kappa <= Lam_n(Q_n(tau))/Lam_n(1) <= C_3C(tau)/tau_*; if Q_n(tau) < 1, then Q_n(tau)^{-kappa} <= C_3C(tau_*)/tau. By Helly's theorem a subsequence converges almost everywhere to a nondecreasing left-continuous Q : (0,infinity) -> (0,infinity).
*Tails.* h_n(R) = R^{-1-s}Lam_n(R) is nonincreasing, a_n <= h_n, and R(d/dR)log h_n = -(1+s)N_n/Lam_n. If y = Q_n(tau) >= 1 and y <= R <= 2y, then N_n(R) >= N_n(y) >= Lam_n(y)/C_3 >= 2^{-1-s}Lam_n(R)/C_3; so h_n(2y) <= 2^{-c}h_n(y). Choose labels tau_* < tau_1 < tau_2 < ... with tau_{j+1} >= 2^{1+s}C_3C(tau_j). By Lemma 3(c), Q_n(tau_{j+1}) >= 2Q_n(tau_j), so h_n(R) <= 2^{-cK}h_n(1) <= C2^{-cK} for R >= 2Q_n(tau_K), n large. As the Q_n(tau_K) are bounded, sup_{n >= n(R)}a_n(R) -> 0 as R -> infinity. In particular theta_n -> 0.
*The limit.* Let nu = Q_#m_1. As N_n(Q_n(tau)) >= tau, Lemma 3(c) gives tau <= Lam_n(Q_n(tau)) <= max(1,Q_n(tau))^{1+s}Lam_n(1), so Q_n(tau) -> infinity as tau -> infinity, uniformly in n; hence nu is locally finite, has infinite mass, and nu_n -> nu vaguely on (0,infinity), with no mass lost at 0 because Q > 0. (R) follows from the tails.
Let phi be continuous with compact support in (0,infinity). Then int phi I_n dp -> int phi I dp by dominated convergence in the labels (B is bounded and continuous, and Q_n(tau')/Q_n(tau) -> Q(tau')/Q(tau) almost everywhere). Moreover int phi J_n dp = int int_{r<t}|kap(t/r)|(int_r^tphi dp)dnu_n dnu_n, where the integrand, extended by 0 to r = t, is continuous and bounded by C min(1,(r/t)^{1+s}) for r in a compact set, and vanishes if r > sup supp phi; for r -> 0 it is <= C(r/inf supp phi)^{1+s}. With the uniform tails, int phi J_n -> int phi J. As theta_nint_{(0,p]}r^{1+s}dnu_n -> 0, I = J almost everywhere.
(D): for y_1 as in the proof of Lemma 3(a) with y = 1, by (K3), J_1(y_1) <= N_n(y_1)y_1^{1-s}Y(y_1) <= CN_n(2)a_n(1), so (2) bounds I_1(1) for nu_n uniformly in n; Fatou's lemma gives (D) for nu. By Proposition 2, mu_nu is reflectionless.
*Mass structure.* Q is constant on every element of S, since Q_n is for large n. Let Q = x on an open interval (tau_a,tau_b) that is not contained in an element of S. Then it contains some e_0 in E, and there are end points e_n of cells of P_n with e_n -> e_0 (the cell containing e_0 has length <= 1/n, or e_0 is its end point). Take labels tau_a < tau_- < e_0 < tau_+ < tau_b at which Q_n converges. For large n, by (2) at the position of the cell ending at e_n,
(e_n-tau_-)(tau_+-e_n)|kap(Q_n(tau_+)/Q_n(tau_-))| <= int int_{tau<=e_n<tau'}|kap(Q_n(tau')/Q_n(tau))| <= I_n <= Ce_n^2,
but the left side tends to infinity, because Q_n(tau_+)/Q_n(tau_-) -> 1+. This is a contradiction. So the maximal intervals of constancy of Q are the elements of S. QED

## 6. Finite problems

**Lemma 5 (traps).** For w_1, ..., w_n > 0 and theta > 0, (3) has exactly one solution 0 < r_1 < ... < r_n. For different theta the solutions are dilates of each other.

Proof. Let U(r) = (2(s-1))^{-1}sum_{i,j}w_iw_jW(r_i,r_j)+(theta/2)sum w_ir_i^2 on {0 < r_1 <= ... <= r_n}. U -> infinity if r_1 -> 0 or r_n -> infinity, so there is a minimizer. If r_i = ... = r_k is a maximal block of equal radii, i < k, move r_k outward by h: by (K2), W(r_i,r_i+h)-W(r_i,r_i) <= -ch^{1-beta}, all other changes are O(h), a contradiction. So the minimizer is strictly ordered, and 0 = dU/dr_i = w_i(-F_i+theta r_i). *Uniqueness.* Let r, r' be two solutions, lam = max r'_j/r_j = r'_i/r_i, and suppose lam > 1. K(r,t) = r^{-s}kap(t/r) increases with t on each side of r, and r'_j <= lam r_j; so theta r'_i = sum_jw_jK(lam r_i,r'_j) <= sum_jw_jK(lam r_i,lam r_j) = lam^{-s}theta r_i < theta r'_i, a contradiction. By symmetry r' = r. If r solves (3) for theta, then br solves it for b^{-1-s}theta. QED

In the rest of the report nu is a measure with mu_nu reflectionless, Q, S, E belong to nu, M in E, b = Q(M). "Exterior" means the labels tau > M with the positions Q(tau) >= b.

**Lemma 6 (window problem).** Let c_1, ..., c_n be the lengths of the cells I_1 < ... < I_n of a partition of (0,M] with end points in E. The function
U(z) = (1/2)sum_{i,j}c_ic_jW(z_i,z_j)+sum_ic_iV(z_i), V(r) = int_M^infinity [W(r,Q(tau))-Q(tau)^{1-s}]dtau, on {0 < z_1 <= ... <= z_n <= b}
has a minimizer; it satisfies z_1 < ... < z_n, and with
Phi_i := sum_jc_jkap(z_j/z_i)+int_M^infinity kap(Q(tau)/z_i)dtau
one has Phi_i = 0 if z_i < b, and Phi_n >= 0 if z_n = b.

Proof. 0 <= W(r,t)-t^{1-s} <= Cr^2t^{-1-s} for r <= t, so V is continuous on [0,b], and V' = -(s-1)int_M^infinity K(r,Q(tau))dtau on (0,b). U -> infinity as z_1 -> 0; so there is a minimizer. Here V' > 0, so V increases. A block of equal positions below b is split as in Lemma 5; in a block at b move the first particle inwards, which also lowers V. For z_i < b, dU/dz_i = -(s-1)c_iz_i^{-s}Phi_i = 0. If z_n = b, then U does not decrease when z_n moves inwards; so V has a finite left derivative at b, the exterior integral in Phi_n converges by monotone convergence, and Phi_n >= 0. QED

**Lemma 7 (squeezing).** Let 0 < z_1 < ... < z_n with weights w_i, and let rho != 0 be a measure on [z_n+delta,infinity), delta > 0, with (R), such that sum_jw_jK(z_i,z_j)+int K(z_i,t)drho(t) = 0 for i <= n. If G is a solution of (3) for the weights w_1, ..., w_n, then G_i/z_i is nondecreasing in i.

Proof. For theta >= 0 consider F_i := sum_jw_jK(z_i,z_j)+int K(z_i,t)drho = theta z_i, i <= n, with z = z(theta), z(0) = z. With D(r,t) := dK/dt = r^{-1-s}kap'(t/r) and z_i' = z_iv_i, homogeneity (r dK/dr = -sK-tD) gives F_i' = -sF_iv_i+sum_{j != i}w_jz_jD(z_i,z_j)(v_j-v_i)-v_i int tD(z_i,t)drho. Hence psi = -v satisfies
sum_{j != i}Q_{ij}(psi_i-psi_j)+K_ipsi_i = 1, Q_{ij} = w_jz_jD(z_i,z_j)/z_i, K_i = (1+s)theta+z_i^{-1}int tD(z_i,t)drho(t) > 0.   (5)
By (K2), D(r,t) = (s-1)^{-1}sum_{n>=1}2n(2n+s-1)a_n min(r,t)^{2n-1}max(r,t)^{-s-2n}; so D(r,t)/r increases with r for r < t and decreases for r > t. Therefore Q_{ij} <= Q_{i+1,j} for j >= i+2, Q_{ij} >= Q_{i+1,j} for j <= i-1, and K_i is nondecreasing. By [A], Lemma 7, the matrix of (5) is invertible and psi_1 >= ... >= psi_n > 0, psi_1 <= 1/K_1. By the implicit function theorem z(theta) exists near every solution, and d log(z_{i+1}/z_i)/dtheta >= 0.
*Global curve and limit.* The z_i(theta) decrease, their ratios z_{i+1}/z_i do not decrease, and -d log z_i/dtheta <= 1/((1+s)theta); so z(theta) stays in a compact set of ordered configurations for bounded theta, and the curve exists for all theta >= 0. Let y_i(theta) = theta^{1/(1+s)}z_i(theta). It is nondecreasing for theta > 0. It is bounded: theta z_i = F_i <= sum_{j<=i}w_jz_i^{-s}kap(z_j/z_i), and z_j/z_i for j < i stays below its value at theta = 0, which is < 1; so y_i^{1+s} <= C'. Hence y(theta) converges to some y with 0 < y_1 < ... < y_n. Multiply F_i = theta z_i by theta^{-s/(1+s)}: the particles give sum_jw_jK(y_i,y_j), the exterior gives a term of modulus <= C theta^{-s/(1+s)}z_i int t^{-1-s}drho -> 0, and the right side is y_i. So y solves (3) with theta = 1, and by Lemma 5 it is a dilate of G. Since log(z_{i+1}/z_i) is nondecreasing in theta, y_{i+1}/y_i >= z_{i+1}(0)/z_i(0). QED

## 7. The window problems converge

**Partitions.** Let P_n, n = 1, 2, ..., be partitions of (0,M] into cells I_1 < ... < I_{k(n)}, I_i = (e_{i-1},e_i], e_i in E for i >= 1, e_0 = 0, such that
(P1) the first n elements of S in (0,M] are cells; (P2) every cell I_i with i >= 2 is an element of S or has length <= e_{i-1}/n; (P3) I_1 is an element of S, or e_1 <= 1/n and I_1 lies to the left of the first n elements.
They exist: choose e_1, then list also the finitely many elements in (e_1,M] of length > e_1/(2n) as cells, and divide the rest. They depend only on S and M. If I_1 is not an element of S for all n, then no element of S begins at 0, and e_2 -> 0 as n -> infinity (for n large all labels up to e_2 lie to the left of any given label; elements beginning near 0 end near 0, because they are disjoint).

**Proposition 8.** Let Z^n be the position function on (0,M] (constant on the cells) of a minimizer in Lemma 6 for P_n. Then Z^n -> Q in measure on (0,M] as n -> infinity.

Proof. *Step 1: compactness.* It suffices to find a.e. limits of subsequences. By Helly's theorem let Z^n -> Z almost everywhere, Z : (0,M] -> [0,b] nondecreasing, left-continuous. For nondecreasing R : (0,M] -> (0,b] let
EE(R) = (1/2)int int_{(0,M]^2}W(R(tau),R(tau'))+int_0^MV(R(tau))dtau,
and let R^n be the function that is equal to R(e_i) on I_i. If R is constant on the elements of S and EE(R) < infinity, then EE(R^n) -> EE(R): R^n >= R, R^n -> R almost everywhere, W <= C max^{1-s}. EE(Q) < infinity by (D).
Minimality gives EE(Z^n) <= EE(Q^n) -> EE(Q), so EE(Z) < infinity by Fatou's lemma and Z > 0. Z is constant on the elements of S, so also EE(Z^n) <= EE of the discretization of Z -> EE(Z). Hence EE(Z^n) -> EE(Z), and by Scheffe's lemma W(Z^n(tau),Z^n(tau')) -> W(Z(tau),Z(tau')) in L^1((0,M]^2). As W >= c max^{1-s},
lim_{h->0}sup_n int_0^h tau Z^n(tau)^{1-s}dtau = 0; the same holds for Q; and e^2Z^n(e)^{1-s} <= 2int_0^e tau Z^n(tau)^{1-s}dtau.   (6)
We write Z for Z^n from now on, Z' = Z(tau'), Q' = Q(tau'), and Z = Q for the labels tau > M. If I_1 is not an element of S put e_* = e_1; otherwise e_* = 0. "Error" means a quantity that tends to 0 as n -> infinity, if necessary after averaging over c in (c_0,2c_0).

*Step 2: Z <= Q in the limit.* Suppose that for some c_0 > 0 the set {log(Z/Q) > 2c_0} has measure >= m_0 > 0 for infinitely many n. For c in (c_0,2c_0) let A = {tau in (e_*,M] : Z > e^cQ}. In each cell A cap I_i = (e_{i-1},q_i], q_i = min(e_i,N(e^{-c}z_i)), if this is not empty. Let
T_Z = int_AQ^{1-s}int_0^infinity kap(Z'/Z)dtau'dtau,  T_Q = (1/2)int int_{AxA}W(Q,Q')+int_{tau in A}int_{tau' not in A}Q^{1-s}kap(Q'/Q).
T_Z >= 0 by Lemma 6. *T_Q <= 0 for almost every c:* 1_A = sum_i[1_{(0,q_i]}-1_{(0,e_{i-1}]}] over the cells that meet A, so T_Q = sum_i[Psi_1(q_i)-Psi_1(e_{i-1})]. By (1), Psi_1(e_{i-1}) >= 0. If q_i = N(e^{-c}z_i), then Psi_1(q_i) = 0 for almost every c. If q_i = e_i < N(e^{-c}z_i), then i < k(n) (e^{-c}z_i < b = Q(M)), N(e^{-c}z_{i+1}) > e_i, so the next cell meets A and -Psi_1(e_i) cancels Psi_1(q_i).
So T_Z-T_Q >= 0. On the other hand T_Z-T_Q is the sum of the following parts.
- tau, tau' in A in different cells: (1/2)int int [Q^{1-s}(kap(Z'/Z)-kap(Q'/Q))+Q'^{1-s}(kap(Z/Z')-kap(Q/Q'))] <= 0, by Lemma 1 with a = Q, b = Z.
- tau in A, tau' not in A, tau' in (e_*,M] in another cell: Z'/Z < Q'/Q on the same side of 1, so <= 0.
- tau in A, tau' > M: kap(Q'/Z)-kap(Q'/Q) <= -g_0(Q'/Q), g_0(x) := int_{e^{-c_0}x}^xD(z)dz > 0 (note e^{-c_0}Q'/Q >= Q'/Z >= 1). This part is <= -int_Ag, g(tau) = Q^{1-s}int_M^infinity g_0(Q'/Q)dtau' > 0, and int_Ag >= c_1 > 0 with c_1 independent of n and c.
- tau, tau' in the same cell. If the cell is an element of S, then Q = Q' and the part is 0. Otherwise, for tau, tau' in A it is <= kap(1)Q^{1-s}+kap(1)Q'^{1-s}, and for tau in A, tau' not in A (so Q < e^{-c}z_i <= Q') it is <= Q^{1-s}(kap(1)+|kap(Q'/Q)|). The integral over c in (c_0,2c_0) is <= CQ^{1-s} for each pair, because |kap(x)|min(log x,c_0) <= C. By (P2) the sum over the cells is <= C sum_i|I_i|int_{I_i}Q^{1-s} <= (C/n)int_0^M tau Q^{1-s}dtau -> 0: error.
- tau in A, tau' in I_1, if e_* = e_1: kap(Q'/Q) >= 1 and kap(z_1/Z)-1 = (B(Z/z_1)-1)+|kap(Z/z_1)|. As Q^{1-s} <= Q(e_1)^{1-s} for tau > e_1, and e_1kap(1) = sum_{j>=2}c_j|kap(z_j/z_1)|+(exterior) >= int_{e_1}^M|kap(Z/z_1)|dtau by Phi_1 = 0, this part is <= C e_1int_{e_1}^MQ^{1-s}dtau+Ce_1^2Q(e_1)^{1-s} -> 0 (dominated convergence with e_1Q^{1-s} <= tau Q^{1-s}, and (6)): error.
Averaging over c we get 0 <= -c_1+o(1), a contradiction. So limsup log(Z/Q) <= 0 in measure.

*Step 3: Z >= Q in the limit.* Suppose {log(Z/Q) < -2c_0} has measure >= m_0 > 0 for infinitely many n. For c in (c_0,2c_0) let A = {tau in (e_*,M] : Z < e^{-c}Q}; A cap I_i = (q_i,e_i], q_i = max(e_{i-1},N(e^cz_i)), if not empty. Let m = Z^{1-s}, which is constant on the cells, m_i = z_i^{1-s}, and
T_Z = int_Am int_0^infinity kap(Z'/Z),  T_Q = (1/2)int int_{AxA}[m kap(Q'/Q)+m'kap(Q/Q')]+int_{tau in A}int_{tau' not in A}m kap(Q'/Q).
T_Z = 0: a cell with z_i = b >= Q does not meet A. *T_Q >= -error for almost every c:* T_Q = sum m_i[Psi(e_i)-Psi(q_i)] over the cells that meet A. If q_i = N(e^cz_i), then Psi(q_i) = 0 for almost every c. If q_i = e_{i-1} > N(e^cz_i) and i-1 >= 2 or e_* = 0, then N(e^cz_{i-1}) < e_{i-1}, so the cell i-1 meets A as well, and m_{i-1}Psi(e_{i-1})-m_iPsi(e_{i-1}) >= 0 (for i = 1, Psi(0) = 0). There remains -m_2Psi(e_1) if e_* = e_1; Psi(e_1) <= Ce_1^2, and m_2e_1^2 <= Z(e_2)^{1-s}e_2^2 -> 0 by (6), since e_2 -> 0.
So T_Z-T_Q <= error. On the other hand T_Z-T_Q is the sum of the following parts.
- tau, tau' in A in different cells: >= 0 by Lemma 1 with a = Q, b = Z. - tau in A, tau' not in A, in (e_*,M] in another cell: Z'/Z > Q'/Q, so >= 0.
- tau in A, tau' > M: >= int_Am int_M^infinity g_1(Q'/Q), g_1(x) = int_x^{e^{c_0}x}D dz > 0, and m >= Q^{1-s}; so >= c_1 > 0, uniformly in n and c.
- the same cell: 0 for elements of S; otherwise, after integration over c, >= -Cm_i per pair as in Step 2 (kap(x)min(log(1/x),c_0) <= C for x < 1), in total >= -C sum_{i>=2}m_i|I_i|e_{i-1}/n >= -(C/n)int_0^M tau Z^{1-s}dtau: error by (6).
- tau in A, tau' in I_1, if e_* = e_1: m[kap(z_1/Z)-kap(Q'/Q)] >= -m[(B(Q/Q')-1)+|kap(Q/Q')|]. As m <= m_2, the last term contributes >= -m_2int int_{tau'<=e_1<tau}|kap(Q/Q')| >= -Cm_2e_1^2 by (1), an error as above; the first one >= -Ce_1int_{e_1}^MZ^{1-s}dtau, an error by (6).
Averaging over c we get c_1 <= o(1), a contradiction. So Z^n -> Q in measure. QED

## 8. Uniqueness

**Proposition 9.** Let mu_nu, mu_nu* be reflectionless and let nu, nu* have the same mass structure S. Then nu* is the image of nu under a dilation.

Proof. Fix a label tau_* at which the quantile functions Q of nu and Q* of nu* are continuous. For M in E and n >= 1 let P_n be the partitions of Section 7, and let G = G^{n,M} be the solution of (3) whose weights are the lengths c_1, ..., c_{k-1} of all cells of P_n but the last one (k = k(n)), dilated so that G_l = 1, l = index of the cell of tau_*; let theta = theta^{n,M} be its strength. G depends only on S, n, M, tau_*. We show that for suitable M_j -> infinity, n_j -> infinity,
G^{n_j,M_j}(tau) -> Q(tau)/Q(tau_*) for almost every tau > 0;   (7)
the choice of n_j can be made for nu and nu* at the same time. Then Q/Q(tau_*) = Q*/Q*(tau_*) almost everywhere, hence everywhere by left-continuity.
Let Z = Z^n be as in Proposition 8. By Lemma 6 the particles z_1, ..., z_{k-1} have Phi_i = 0, so Lemma 7 applies to them, with rho = the last particle and the exterior. Let zh_i = z_i/z_l. So G_i/zh_i is nondecreasing in i; it is <= 1 for i <= l and >= 1 for i >= l.
*The identity.* Multiply sum_{j<k}c_jkap(G_j/G_i) = theta G_i^{1+s} and sum_{j<k}c_jkap(zh_j/zh_i)+int kap(t/z_i)drho = 0 by c_iG_i^{1-s}, subtract, and sum over i <= l:
sum_{i,j<=l}c_ic_jG_i^{1-s}[kap(G_j/G_i)-kap(zh_j/zh_i)] + sum_{i<=l<j<k}c_ic_jG_i^{1-s}[kap(G_j/G_i)-kap(zh_j/zh_i)] - sum_{i<=l}c_iG_i^{1-s}int kap(t/z_i)drho = theta sum_{i<=l}c_iG_i^2.
The first sum is >= 0 by Lemma 1 (a = zh, b = G; the terms i = j vanish). In the second sum G_j/G_i >= zh_j/zh_i > 1, so all terms are >= 0. The third term is >= 0. As G_i <= 1 for i <= l and 1-s < 0,
0 <= sum_{i<=l<j<k}c_ic_j[kap(G_j/G_i)-kap(zh_j/zh_i)] <= theta e_l.   (8)
*theta is small.* By (2) for G at the position of the cell m, l < m < k, theta sum_{i<=m}c_iG_i^{1+s} <= Ce_m^2, and G_i >= zh_i for i >= l. Let p in E, p > tau_*, and let M be so large that for large n the last cell of P_n begins beyond p (the last cell ends at M and is short or an element of S; the elements are disjoint, so its beginning tends to infinity with M). As n -> infinity, zh -> Q/Q(tau_*) in measure by Proposition 8 (at tau_* by continuity, since the functions are monotone); so by Fatou's lemma
limsup_n theta^{n,M} <= Cp^2Q(tau_*)^{1+s}/int_{tau_*}^pQ^{1+s}dtau.
By the Cauchy-Schwarz inequality (p-p_0)^2 <= int_{p_0}^pQ^{1+s}int_{p_0}^infinity Q^{-1-s}, and the last integral tends to 0 as p_0 -> infinity by (R). So the right side tends to 0 as p -> infinity.
*Conclusion.* Choose M_j -> infinity in E and then n_j so large that theta_j -> 0 and zh^{(j)} -> Q/Q(tau_*) almost everywhere on (0,infinity). By (8), after passing to a subsequence, kap(G'/G)-kap(zh'/zh) -> 0 for almost all tau < e_l < tau'. (e_l depends on j; it converges along a subsequence to the right end point tau^# >= tau_* of the element of tau_*, or to tau_*.) For almost all such pairs zh'/zh -> Q(tau')/Q(tau) > 1, so G'/G has the same limit, because kap is a homeomorphism of (1,infinity) onto (-infinity,0). So log(G'/zh')-log(G/zh) -> 0; as log(G/zh) <= 0 <= log(G'/zh'), both tend to 0. This is (7); on the cell of tau_* itself G = zh = 1. QED

## 9. Proof of Theorem E and Corollary 1

(a) was proved in Section 4. (b) *Existence.* Given S, choose M_n in E, M_n -> infinity, and partitions P_n as in Proposition 4 (between the first n elements of S the set E and the remaining elements are divided into cells of length <= 1/n; all but finitely many elements in (0,M_n] are shorter than 1/(2n) and the exceptional ones are taken as cells). By Lemma 5 the lengths of the cells are the weights of a solution of (3) with theta = 1; a dilation gives Q_n(tau_*) = 1. Proposition 4 gives nu. *Uniqueness* is Proposition 9. For S empty the measure c m_d is reflectionless ([source], Section 5), of the form mu_nu with nu = c't^{d-1}dt, and its mass structure is empty. QED

*Corollary 1.* The masses w_0, w_1, ... with infinite sum are the lengths of the elements of the partition S = {(0,w_0], (w_0,w_0+w_1], ...} of (0,infinity); a measure with this mass structure is sum w_jdelta_{r_j} with r_0 < r_1 < ..., and r_j -> infinity because it is locally finite. If the sum is finite, use (a). QED

## 10. Proof of Theorem E'

*Reduction of the group.* mu is also invariant under the closure H of the group in the isometry group of R^d. H is closed and connected and acts properly; every orbit carries, up to a factor, exactly one locally finite H-invariant measure. If H is transitive, then mu = c m_d = m_{d-1} x c m_1. Otherwise H acts with cohomogeneity one, its principal orbits are parallel isoparametric hypersurfaces of R^d, and by the theorem of Levi-Civita (d = 3) and Segre they are parallel hyperplanes, or concentric spheres, or coaxial cylinders S^{m-1} x R^{d-m} with 2 <= m <= d-1; in the last two cases the only other orbit is the centre or the axis. The invariant measures on the principal orbits are the multiples of the surface measures. In the first case mu is invariant under all translations parallel to a hyperplane, so mu = m_{d-1} x nu up to a rigid motion, and [R2], Corollary 1, applies.
In the other cases mu = m_{d-m} x mu' up to a rigid motion, with a rotation-invariant measure mu' on R^m, 2 <= m <= d; points are (X,z), X in R^m, z in R^{d-m}. Put s' = s-d+m in (m-1,m).

*Reduction to R^m.* As s' > 1, int int_{|z|,|z'|<1}|(X-X',z-z')|^{1-s}dzdz' is comparable to |X-X'|^{1-s'} for |X-X'| < 1 (infinite for X = X'), and int(1+|X|+|z|)^{-s-1}dz to (1+|X|)^{-s'-1}. So mu is diffuse (has restricted growth) for s if and only if mu' is for s'; in particular mu' has no atoms. Let f in Lip_0(R^d), int f dmu = 0, F(X) = int f(X,z)dz. Since R(f mu)(x) = O(|x|^{-s-1}) is mu-integrable at infinity, with S_J = {|X| < J},
<R(f mu),1>_mu = lim_J (1/2)int int_{S_JxS_J}K(x-y)[f(y)-f(x)]dmu dmu.
For fixed J this converges absolutely: near the diagonal mu is diffuse, and int_{S_J,|x-y|>1}|x-y|^{-s}dmu(y) < infinity because s > d-1 >= d-m. Integrate first over z and z' for fixed X != X': int K(X-X',z)dz = c_0(X-X')|X-X'|^{-s'-1} with zero components along R^{d-m}, c_0 > 0. So the double integral is equal to c_0(1/2)int int_{|X|,|X'|<J}(X-X')|X-X'|^{-s'-1}[F(X')-F(X)]dmu'dmu', and
<R(f mu),1>_mu = c_0<R'(F mu'),1>_{mu'},  R' the s'-Riesz transform in R^m.
Every F in Lip_0(R^m) with int F dmu' = 0 occurs (f = F(X)a(z), int a = 1). Hence mu is reflectionless if and only if mu' is, and Theorem E in R^m applies. Conversely all these measures have the symmetry required. QED

## 11. What this says about the question

- "Describe all": for measures with a (d-1)-dimensional symmetry group the answer is now complete and has one form: the ordered masses, transversally to the orbits, are arbitrary (infinite total mass), and they determine the measure up to the obvious similarities. The groups are the only ones for which the problem is one-dimensional.
- Examples given by data: S empty: c m_d. If (0,w) contains no element of S and (w,w+w_1] is one, the support begins with a full ball of mass w, surrounded by further shells (Proposition 10): the ball is a compact component of the support. If S begins with (0,w], the innermost part is a sphere, and the ball inside is empty.
- All these measures, except c m_d, are not products, for every s in (d-1,d). With arbitrary sequences of masses this is an infinite-dimensional family of reflectionless measures that are not products, in every dimension d >= 2.
- In contrast to the products, no single atom of the radial mass is reflectionless: a sphere pushes itself outwards.

**Proposition 10 (gaps).** Let mu_nu be reflectionless and (r_1,r_2), 0 <= r_1 < r_2 < infinity, a component of (0,infinity) minus supp nu. If r_1 = 0, then r_2 is an atom of nu. If r_1 > 0, then r_1 or r_2 is an atom of nu.

Proof. Let r_1 = 0. For almost every p > r_2, cN(p) <= N(p)int_{t>p}|kap(t/r_2)|dnu <= J(p) = I(p) <= CN(p)^2 for p <= 2r_2 with c > 0, so N(p) >= c/C, and N(r_2) > 0. Let r_1 > 0 and suppose that neither is an atom. Phi(r) = int kap(t/r)dnu(t) is finite and strictly decreasing in (r_1,r_2). Use (4) (theta = 0) for V = (v,p], v in the gap, p -> r_2+ (almost every p), and divide by nu(V) -> 0. The first term tends to 0, |kap(t/r)| >= |kap(t/r_2)| for r in V, t > p, and kap(t/r) -> kap(t/r_2) uniformly for t <= r_1. So int_{t>r_2}|kap(t/r_2)|dnu <= int_{t<=r_1}kap(t/r_2)dnu, that is Phi(r_2-) >= 0 (monotone convergence). In the same way V = (p,v], p -> r_1-, gives int_{t<r_1}kap(t/r_1)dnu <= int_{t>=r_2}|kap(t/r_1)|dnu, that is Phi(r_1+) <= 0. This contradicts the strict monotonicity. QED

(If (0,w) contains no element of S, then by Proposition 10 the support of nu has no gap below Q(w), and it reaches 0.)

## 12. Numerical checks (not used in the proofs)

1. code_R/radial.py, (d,s) = (2,1.3), (2,1.8), (3,2.5), (5,4.1): kap at 0.6 and 1.7 agrees with a Monte Carlo mean over the sphere (4e5 points) to its accuracy; both inequalities of Lemma 1 hold for 2e5 random pairs (x,y) in each case; B lies between 1 and W_1.
2. code_R/radial2.py: radii r_1/r_0, r_2/r_0 for the first n of given masses in two different traps, F_i = theta r_i and F_i = theta r_i^3, d = 2, s = 1.5 and d = 3, s = 2.5. In both the ratios for the linear trap decrease with n and those for the cubic trap increase, e.g. for equal masses, d = 2: r_1/r_0 = 1.617, 1.609, 1.605, 1.604 against 1.435, 1.475, 1.515, 1.541 (n = 6, 12, 24, 40). This is consistent with uniqueness, but the second sequence converges slowly; it is no sharp test.

## 13. Literature

Uniform measures on several concentric spheres with given masses as states of an interaction equation: Balague, Carrillo, Laurent, Raoul (arXiv:1109.5258) and Balague, Barbaro, Carrillo, Volkin (SIAM J. Appl. Dyn. Syst. 2020), for finitely many shells and attractive-repulsive potentials. The self-similar families of concentric spheres are sheet item (11). Web search 30 December 2026: no classification for infinite mass and purely repulsive forces found. New as far as I can tell: Theorems E, E', Lemma 1 and its use in place of convexity, and the convergence of the discrete problems without structure theory. [A], Lemma 7 is the monotone chain of sheet item (30).

## 14. Steps an auditor should attack

1. (K5) and the self-force: kap(1) = B(1)/2 = W_1/2, so that the diagonal is treated correctly in the weak equation (Proposition 2).
2. Proposition 2: the formula L(r^s th) = -int th'(I-J), and the inequality at every cut; formula (1) for labels e = N(p-).
3. Lemma 3(a): the choice of y_1, no condition on y; (b): identity (4).
4. Lemma 1 for both orders of x and y.
5. Lemma 7: Q_{ij} uses D(r,t)/r, and the harmonic trap F_i = theta r_i is the one for which the right side of (5) is constant.
6. Proposition 8: signs of the cut terms Psi(e_i) in Steps 2 and 3 (the inequalities go in the right direction in both), the excluded first cell, uniform integrability (6).
7. Proposition 9: all terms of the identity have one sign because the weights are G_i^{1-s}; G depends only on S.
8. Section 10: use of the classification of cohomogeneity one actions; reduction from R^d to R^m.

## 15. Proposed sheet text (LaTeX)

\item[(38)] \emph{All measures with a $(d-1)$-dimensional symmetry group}. Let $\mu\ne0$ be reflectionless for $R^s$, $s\in(d-1,d)$, and invariant under a connected group of isometries with a $(d-1)$-dimensional orbit. Then, up to a rigid motion, $\mu$ is a product $m_{d-1}\otimes\nu$ as in (36), or $\mu=m_{d-m}\otimes\mu'$ with a rotation-invariant reflectionless measure $\mu'$ on $\R^m$, $2\le m\le d$, for the index $s-d+m$. The rotation-invariant reflectionless measures on $\R^d$, $d\ge2$, are described by their ordered masses: for every family $S$ of pairwise disjoint bounded intervals of the mass axis $(0,\infty)$ there is exactly one, up to dilations, whose radial mass distribution has the atoms prescribed by $S$ (for $S=\emptyset$ it is $c\,m_d$), and there are no others. In particular, positive masses $w_0,w_1,\dots$ on concentric spheres can be put in equilibrium by a choice of the radii if and only if $\sum_jw_j=\infty$, and the radii are unique up to a common factor. Except for $c\,m_d$ these measures are not products. The proof does not use the structure theory of (18)--(26): the reflectionless condition is one identity for almost every cut (self-repulsion of the ball equals compression from outside), the forces between spheres satisfy a pair inequality that replaces convexity, and a comparison with a harmonic trap gives uniqueness. New as far as we can tell.
