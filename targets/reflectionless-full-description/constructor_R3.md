Curated by Paata Ivanisvili

# Non-product reflectionless measures: families of every finite dimension (N060, supplement to question 1)

Problem N060. Constructor R, third report, 29-30 December 2026. It continues `constructor_R.md` ([R1]); notation of [R1]: d = 2, 1 < s < 2, b = s-1, K(X) = X|X|^{-s-1} = -grad U, U = |X|^{1-s}/(s-1), alpha in (0,2-s), eta = s-1+alpha, C_s(xi^2+eta^2)^{-(3-s)/2} the Fourier transform of U, E(xi) and xi_0 of [R1], Lemma A.2.

**Status: PARTIAL for N060.** Proved: the reflectionless measures that are not products contain, for every N, a real-analytic N-parameter family, injectively parametrized up to finitely many coincidences, modulo rigid motions. The parameters are the masses of the layers and an amplitude of undulation. So these measures are not contained, modulo rigid motions, in a countable union of families with a bounded number of parameters, if the integral of every Lipschitz function with compact support depends locally Lipschitz continuously on the parameters (Corollary D').

## 1. Claims

**Theorem D.** Let d >= 2, d-1 < s < d, L >= 2 even. There are a neighbourhood V of (1,...,1) in (0,infinity)^L, eps_0 > 0 and measures mu_{w,eps} on R^d, (w,eps) in V x (-eps_0,eps_0), depending real-analytically on (w,eps), diffuse, with restricted growth and reflectionless for the s-Riesz transform, such that (V and eps_0 are so small that |sigma_j| <= 1/2, w_j > 0 and |h_j| <= 1/8; so these are positive measures on disjoint curves; analytic dependence means that (k,h,sigma) is a real-analytic function of (w,eps) with values in R x C^{1,eta} x C^eta):
(a) for d = 2, mu_{w,eps} = sum over j in Z of w_j(1+sigma_j(kx))dx on the curves y = p_j+h_j(kx), all data L-periodic in j (p_{j+L} = p_j+L), h_j and sigma_j even and 2pi-periodic, int sigma_j = 0, k = k(w,eps), k(1,0) = xi_0, and (h,sigma) = eps((-1)^jcos, 0)_j + O(|eps|(|w-1|+|eps|)) in the space X of Section 3; for d > 2, mu_{w,eps} is the product of m_{d-2} with the plane measure for the index s-d+2;
(b) mu_{w,0} is the product measure of the L-periodic reflectionless measure sum w_j delta_{p_j(w)} on the line; for eps != 0, mu_{w,eps} is not the image of a product m_{d-1} x nu under a rigid motion, and for d = 2 it is invariant under no one-parameter group of rigid motions;
(c) for d = 2, each mu_{w,eps} is the image under a rigid motion of at most 4L of the measures mu_{w',eps'}.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Lemma D.1 (the field is analytic in (w,k,h,sigma)) | [proved], modification of [R1], Lemma A.1 |
| Lemma D.2 (all Fourier blocks except one are invertible at k = xi_0) | [proved], uses [R1], Lemma A.2 |
| Theorem D | [proved] |
| Newton solution for L = 2, unequal weights (Section 6) | [numerical], not used |

## 3. The equations

It suffices to treat d = 2 ([R1], Sections 3 and 7, whose arguments use only the form of the measure). Let c_1sgn(v)|v|^{-b} = int_R K_y(u,v)du, c_1 > 0, and Phi_L(y) = lim_n sum_{|m| <= n}k(y+mL), k(t) = sgn(t)|t|^{-b}, the periodic kernel of the paper (Lemma lem:periodic); Phi_L is odd, L-periodic, analytic off LZ, Phi_L' < 0.

*Positions.* For w near 1 := (1,...,1) the equations sum_{j != i}w_jPhi_L(p_i-p_j) = 0 (1 <= i <= L), sum p_j = sum j have a unique solution p(w) near (1,...,L), analytic in w: at w = 1 the derivative with respect to p in the direction pi is sum_jPhi_L'(i-j)(pi_i-pi_j), a symmetric map, negative definite on {sum pi_j = 0}, and sum_iw_iE_i = 0 identically for the left sides E_i because Phi_L is odd.

*Spaces.* X = {(h,sigma) : h_j in C^{1,eta}, sigma_j in C^eta, 1 <= j <= L, even, 2pi-periodic, int sigma_j = 0, sum_j int h_j = 0}, Y = {(f,g) : f_j, g_j in C^alpha, f_j even, g_j odd, sum_j int f_j = 0}. For (h,sigma) small in X let mu be the measure in (a) with p = p(w), and F^i = (F^i_x,F^i_y) its field on the curve i as a function of theta = kx (principal value along the curve i, symmetric summation in the layers). By the reflection x -> -x, F_x^i is odd and F_y^i even. Put
Phi(w,k,h,sigma) = ( (F^i_y-c_0)_i, (F^i_x)_i ),  c_0 = (2pi L)^{-1} sum_i int_0^{2pi}F^i_y dtheta.
*A zero of Phi is a zero of F.* By antisymmetry of K and periodicity (total force of one period cell on itself and its images), sum_iw_i int(1+sigma_i)F^i_ydtheta = 0. If F^i_y = c_0 for all i, this reads 2pi c_0 sum w_i = 0, so c_0 = 0.

**Lemma D.1.** Phi is real-analytic from a neighbourhood of {(1,k,0,0) : k > 0} in R^L x (0,infinity) x X to Y, and Phi(w,k,0,0) = 0.

Proof. The curve i acts on itself by w_i times the term F^0 of [R1], Section 4, which is analytic with values in C^alpha ([R1], Lemma A.1; no parity in theta was used there). The curves j+nL, (j,n) != (i,0), contribute, with D = p_i(w)-p_j(w)-nL, |D| >= 1/2, and om = h_i(theta)-h_j(theta-v),
k^{-1}w_j int K(v/k,D+om)(1+sigma_j(theta-v))dv.
K(v/k,D+om)-K(v/k,D) is a convergent power series in om (|om| <= 1/4) of size O((v^2+D^2)^{-(s+1)/2}); its integral is O(|D|^{-s}), summable over n, with values in C^eta. int K_x(v/k,D)dv = 0, and k^{-1}int K_y(v/k,D)dv = c_1sgn(D)|D|^{-b}, whose symmetric sum over n is c_1Phi_L(p_i-p_j) (0 for j = i); the sum over j with the weights w_j vanishes by the choice of p(w). The part with sigma_j is O(|D|^{-s}) after one integration by parts, since sigma_j has mean 0. All series converge uniformly near the given points, also for complex parameters, so the sum is analytic. For h = sigma = 0 all terms vanish. QED

## 4. The linearization at w = 1

Let L_k = D_{(h,sigma)}Phi(1,k,0,0). It commutes with the shift j -> j+1 and acts on Fourier modes in theta. For zeta in (2pi/L)Z/2piZ, m >= 1 and xi = mk it maps h_j = a e^{i zeta j}cos(m theta), sigma_j = c e^{i zeta j}cos(m theta) to
(e^{i zeta j}cos(m theta)[E(xi,zeta)a + iO(xi,zeta)c],  e^{i zeta j}sin(m theta)[i xi O(xi,zeta)a + T(xi,zeta)c]),   (1)
with, for phi_xi(v) = int_R U(u,v)cos(xi u)du (v real; a conditionally convergent integral),
E(xi,zeta) = int(1-cos xi u)|u|^{-s-1}du + 2 sum_{v >= 1}[phi_xi''(v)cos(zeta v) - b c_1v^{-s}],
O(xi,zeta) = 2 sum_{v >= 1}sin(zeta v)phi_xi'(v),  T(xi,zeta) = xi sum_{v in Z}e^{i zeta v}phi_xi(v).
Indeed, for v != 0, int K_y(u,v)cos(xi u)du = -phi_xi'(v), int d_vK_y(u,v)cos(xi u)du = -phi_xi''(v), int K_x(u,v)sin(xi u)du = xi phi_xi(v) and int d_vK_x(u,v)sin(xi u)du = xi phi_xi'(v); the layer i-v acts on the layer i at the height difference v and has the phase e^{-i zeta v}; terms odd in v give the sines. (For xi -> 0 the term of the displacement of the layer i itself is int d_vK_y(u,v)du = -bc_1|v|^{-s}.) For zeta = pi, E(xi,pi) = E(xi) of [R1].

**Lemma D.2.** (i) T(xi,zeta) > 0 for all xi > 0 and all zeta. (ii) E(xi,zeta) > E(xi,pi) for all xi > 0 and zeta not = pi mod 2pi. (iii) O(xi,pi) = 0. (iv) At k = xi_0, the matrix in (1) is singular only for m = 1, zeta = pi, where it is [[0,0],[0,T]], T > 0.

Proof. (i) The Fourier transform of phi_xi in v is C_s(xi^2+eta^2)^{-(3-s)/2}, which is integrable, and phi_xi decays exponentially. By Poisson's formula T(xi,zeta) = xi C_s sum_{n in Z}(xi^2+(zeta+2pi n)^2)^{-(3-s)/2} > 0.
(ii) With nu = (2-s)/2 in (0,1/2), phi_xi(v) is a positive multiple of (|v|/xi)^nu K_nu(xi|v|), and K_nu = K_{-nu} has the representation z^nuK_nu(z) = const int_1^infinity e^{-zt}(t^2-1)^{-nu-1/2}dt with a positive constant. So phi_xi(v) = int_{(xi,infinity)}e^{-vt}dm_xi(t), v > 0, with a positive measure m_xi, and
E(xi,zeta)-E(xi,pi) = 2 int t^2 sum_{v >= 1}[cos(zeta v)-(-1)^v]e^{-vt} dm_xi(t).
As 2 sum_{v >= 1}cos(zeta v)e^{-vt} = sinh t/(cosh t-cos zeta)-1 is smallest exactly for cos zeta = -1, (ii) follows. (iii) is clear. (iv) The determinant of the matrix in (1) is E T+xi O^2. If m >= 2, E(m xi_0,zeta) >= E(m xi_0) > E(xi_0) = 0; if m = 1 and zeta != pi, E(xi_0,zeta) > E(xi_0) = 0. In these cases the determinant is positive by (i). QED

*Fredholm property.* On the modes m = 0, L_k maps the vectors (h_j) with sum h_j = 0 isomorphically to the vectors (f_j) with sum f_j = 0 (c_1 times the negative definite map of Section 3). For m >= 1, E(mk,zeta) = c_2k^sm^s+O(1), T(mk,zeta) = c_3(mk)^{s-1}+(exponentially small), O exponentially small as m -> infinity, uniformly in zeta. As in [R1], Section 6, L_k : X -> Y is Fredholm of index 0. By Lemma D.2, at k = xi_0 its kernel is spanned by e = ((-1)^jcos theta, 0) (real because L is even), and its range Y_1 consists of the (f,g) for which f has no component along ((-1)^jcos theta). Moreover (d/dk)L_ke at k = xi_0 is E'(xi_0)((-1)^jcos theta, 0), which is not in Y_1, since E'(xi_0) > 0.

## 5. Proof of Theorem D

*Bifurcation with parameters.* Let X_1 be the set of (h,sigma) in X for which h has no component along (-1)^jcos theta. Put Psi(w,k,eps,psi) = eps^{-1}Phi(w,k,eps(e+psi)) for eps != 0 and Psi(w,k,0,psi) = D_{(h,sigma)}Phi(w,k,0,0)(e+psi), psi in X_1. Since Phi(w,k,0,0) = 0, Psi is real-analytic near (1,xi_0,0,0), and Psi(1,xi_0,0,0) = 0. Its derivative with respect to (k,psi) at this point is (kap,psi) -> kap (d/dk)L_ke+L_{xi_0}psi, an isomorphism of R x X_1 onto Y by Section 4. The analytic implicit function theorem gives analytic functions k(w,eps), psi(w,eps) with k(1,0) = xi_0, psi(1,0) = 0 and Psi = 0. The measures mu_{w,eps} belonging to (h,sigma) = eps(e+psi(w,eps)) have F = 0 on all curves. As in [R1], Section 7, they are diffuse, have restricted growth and are reflectionless. At w = 1 they are the measures of [R1], by uniqueness in the implicit function theorem. As psi(w,eps) = O(|w-1|+|eps|), (a) follows.

*(b)* For eps = 0 the measure is sum w_j delta_{p_j} times dx. For eps != 0 (V and eps_0 small) h_j has the first Fourier coefficient (-1)^jeps(1+small) different from 0, so it is not constant, and the argument of [R1], Section 8 applies: the curves lie in disjoint slabs.

*(c)* Let d = 2 and let A be a rigid motion with A_#mu_{w,eps} = mu_{w',eps'}. A maps the curves of the first support to those of the second. Each curve lies in a horizontal strip of finite width and is unbounded in both directions, so the linear part of A maps the direction of the x-axis to itself: A(x,y) = (+-x+x_0,+-y+y_0). It permutes the curves by j -> +-j+j_0, and the mean of the density over long x-intervals gives w'_{+-j+j_0} = w_j. So w' is one of at most 2L vectors obtained from w. The amplitude |eps| is the modulus of the coefficient of (-1)^jcos in h, normalized by (h,sigma) = eps(e+psi), psi in X_1; the translation in x maps the even functions h_j(kx) to even functions with the same frequency k (the smallest positive one for which all h_j(kx), sigma_j(kx) have the period 2pi/k; it is k because the first Fourier coefficient of h_j does not vanish), so kx_0 is a multiple of pi, and the coefficient changes at most by its sign. So eps' = +-eps. This gives at most 4L possibilities. QED

**Corollary D'.** Let (nu^i_t), t in O_i, i = 1,2,..., O_i an open subset of R^{n_i} with n_i <= n, be countably many families of locally finite measures on R^d such that for every i and every Lipschitz function f with compact support t -> int f dnu^i_t is locally Lipschitz. Then for every even L > n+d(d+1)/2 there are measures mu_{w,eps} of Theorem D, with eps != 0 arbitrarily small, that are not the image of any nu^i_t under a rigid motion.
Proof (of the auditor). Let L > n+d(d+1)/2 be even; let first d = 2. Let f_j(x,y) = phi(x)chi_j(y), 1 <= j <= L, with phi >= 0 in C_c^infty, int phi = 1, chi_j Lipschitz, chi_j = 1 for |y-j| <= 1/8, chi_j = 0 for |y-j| >= 1/4. The map w -> (int f_j dmu_{w,eps})_j = (w_j int phi(x)(1+sigma_j(kx))dx)_j is C^1 in (w,eps) and equal to w -> w for eps = 0; so for small eps it is a local diffeomorphism near w = 1, and its image contains an open subset of R^L. For an image g_#nu_t of a member of one of the families under a rigid motion g this vector is (int f_j(g(.)) dnu_t)_j, a locally Lipschitz function of (t,g): in g, because the masses nu_t(B) are locally bounded in t; in t, because by the uniform boundedness principle the Lipschitz constant on a compact set of parameters is uniform for f in bounded sets of Lipschitz functions supported in one ball. So it depends on at most n+3 real variables, and the vectors of countably many families form a set of Hausdorff dimension <= n+3 < L. For d > 2 multiply f_j by a Lipschitz function of z with compact support and integral 1; the group of the rigid motions of R^d has the dimension d(d+1)/2. QED

*Remark.* A dilation changes the vertical period L; so the family (w,eps) already is normalized with respect to dilations. Multiplication of mu by a constant multiplies w. So modulo rigid motions, dilations and constant factors L essential parameters remain.

## 6. Numerical checks (not used in the proof)

s = 1.5. (1) code_R/blocks.py: the linear response of four layers with zeta = pi/2, k = 1.7, computed by quadrature from the nonlinear field program, agrees with formula (1) (E = 0.79871, O = -1.27803, T = 6.35922) in all entries to about 2e-4 relative error, including the signs of the coupling terms.
(2) code_R/multi.py: Newton's method for L = 2, four harmonics in every function, eps = 0.05 (maximum of F over all curves in the last column):

| w | k | first coefficients of h_0, h_1 | second coefficients of sigma_0, sigma_1 | max of F |
|---|---|---|---|---|
| (1, 1) | 1.8646154 | 0.05, -0.05 | -0.004373, -0.004373 | 1.1e-6 |
| (1.15, 0.85) | 1.9306662 | 0.030864, -0.069136 | -0.002029, -0.008229 | 8.3e-7 |
| (1.3, 0.7) | 2.1379438 | 0.015805, -0.084195 | -0.000779, -0.014204 | 2.10e-06 |
(The values of k are those of the audit, computed with an independent program; the first program gave values that were too large by about 2.2e-5.) The first line agrees with [R1], Section 9. The heavier layer is bent less.

## 7. What this says about the question

- The products are described completely by their ordered masses (`constructor_R2.md`). Near the lattice of equal hyperplanes there are at least as many reflectionless measures that are not products: every L-periodic choice of masses near 1, L even, comes with its own branch of undulated configurations.
- So a description of all reflectionless measures in R^d has to contain, besides the ordered masses, at least the data of such undulations. What the full set of these data is, is open. Heuristic, not claimed: the linearized problem at the lattice has bounded solutions for all pairs (k,zeta) on a curve k = xi_*(zeta), so superpositions with infinitely many parameters should exist.

## 8. Literature

As in [R1], Section 11 (also for families of infinitely many layers: Minlend, Niang and Thiam; Ren and Wei; and for curves with a density: Gomez-Serrano, Park, Shi and Yao). The parameter version of bifurcation from a simple eigenvalue is standard.

## 9. Steps an auditor should attack

1. Section 3: the reduction from Phi = 0 to F = 0 by the total force of a period cell (symmetric summation of the images).
2. Formula (1): signs and phases of the coupling terms, det = E T+xi O^2.
3. Lemma D.2(ii): complete monotonicity of phi_xi for order nu < 1/2; interchange of sum and integral (t >= xi > 0).
4. The range of L_{xi_0} and the identification of the complement; L even is needed for the real mode (-1)^j.
5. Theorem D(c): counting of coincidences.

## 10. Proposed sheet text (LaTeX)

\item[(37)] (second part) \emph{Non-product families of every finite dimension}. For every even $L$ the family of (37), first part, extends to all $L$-periodic masses $w$ near $(1,\dots,1)$: there are reflectionless measures $\mu_{w,\varepsilon}$, real-analytic in $(w,\varepsilon)\in\R^{L+1}$, on undulated curves $y=p_j(w)+h_j(kx)$ with densities $w_j(1+\sigma_j(kx))$ (times $m_{d-2}$ if $d>2$); $\mu_{w,0}$ is the product measure with these masses, and for $\varepsilon\ne0$ the measure is not a product. At most $4L$ of them are congruent to a given one. So these measures are not contained, modulo rigid motions, in a countable union of families with a bounded number of parameters, if the integral of every Lipschitz function with compact support depends locally Lipschitz continuously on the parameters. Proof: at the lattice all Fourier blocks of the linearized force other than the alternating one are invertible at the critical wave number, by Poisson summation and the complete monotonicity of the partial Fourier transform of the kernel; then bifurcation from a simple eigenvalue with the masses as parameters. New as far as we can tell.

---

# Changes after the audit (30 December 2026)

The audited text has md5 2120a0fa019f8258e1f104ebbf78d2de (`audit_hostile_R.md`: VALID, nine issues for R and R3 together, none in the proofs). Carried out with the replacement text of the audit: the exact form of "no finite list" with its proof, now Corollary D' (issue 3); number of the proposed sheet item (issue 2; both parts are one item, (37)); positivity and meaning of the analytic dependence (issues 4, 6); values of k in Section 6 (issue 7); credits (issue 8).
