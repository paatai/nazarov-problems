Curated by Paata Ivanisvili

# Reflectionless measures on undulated hyperplanes (N060, question 1: rigidity is false)

Problem N060. Constructor R, first report, 29 December 2026. A second report (complete parametrization of the product measures) is in preparation; the two are independent.

**Status: PARTIAL for N060; the question "is every reflectionless measure, up to a rigid motion, a product m_{d-1} x nu (or rotation invariant)?" is answered NO for every s in (d-1,d).** (For the single value s = d-1+0.42505... this was known: sheet, item (34).) Proved: near the lattice of equally spaced parallel hyperplanes there are reflectionless measures carried by periodically undulated hypersurfaces. In the plane they are invariant under no one-parameter group of rigid motions; so, unlike the products and the concentric spheres, they have no continuous symmetry, and unlike the measure on two orthogonal hyperplanes (sheet, item (34)) they are not homogeneous and exist for every s.

## 1. Claims

**Theorem A.** Let d >= 2, d-1 < s < d. There are eps_0 > 0 and measures mu_eps, 0 < |eps| < eps_0, on R^d, depending real-analytically on eps, that are diffuse, have restricted growth at infinity and are reflectionless for the s-Riesz transform, but are not the image of a product m_{d-1} x nu under a rigid motion, and are not invariant under the rotations about any point.
- For d = 2, mu_eps = sum over j in Z of (1+sigma_eps(kx+j pi))dx on the curves y = j+h_eps(kx+j pi), where k = k(eps), h_eps and sigma_eps are 2pi-periodic and even, h_eps(theta+pi) = -h_eps(theta), sigma_eps(theta+pi) = sigma_eps(theta), h_eps = eps cos+O(eps^2), sigma_eps = O(eps^2), and k(0) = xi_0 > 0 is the unique zero of the function E of Section 5. (So neighbouring curves are in antiphase.) mu_eps is invariant under no one-parameter group of rigid motions of the plane.
- For d > 2, mu_eps is the product of m_{d-2} and the plane measure for the index s-d+2.

Here (x)dx means: the image of the measure (x)dx under x -> (x,y(x)). eps_0 is so small that |sigma_eps| <= 1/2 and |h_eps| <= 1/8; so these are positive measures on disjoint curves. Analytic dependence means: (k,h_eps,sigma_eps) is a real-analytic function of eps with values in R x C^{1,eta} x C^eta (Section 4).

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Reduction to d = 2 (Section 3) | [proved] |
| Lemma A.1 (the field is an analytic map between Hoelder spaces) | [proved] |
| Lemma A.2 (E has exactly one zero, it is simple; T > 0) | [proved] |
| Bifurcation (Section 6) | [proved], uses the theorem of Crandall and Rabinowitz on bifurcation from a simple eigenvalue (analytic version) and the mapping properties of |D|^r on Hoelder spaces |
| Reflectionless, not a product, no one-parameter symmetry (Sections 7, 8) | [proved] |
| Values of xi_0; Newton solution of the full nonlinear equations (Section 9) | [numerical], not used |
| Undulations with other phase shifts between neighbours, or with several frequencies | not claimed |

## 3. Reduction to d = 2

 int_{R^{d-2}} (x,z)|(x,z)|^{-s-1}dz = (c x|x|^{-(s-d+2)-1}, 0), c > 0, x in R^2. So the field of mu x m_{d-2} is c times that of mu. From now on d = 2, 1 < s < 2, b = s-1, K(X) = X|X|^{-s-1} = -grad U, U = |X|^{1-s}/(s-1).

## 4. The equations

 Fix alpha in (0,2-s), eta = s-1+alpha in (0,1). For k > 0 and small 2pi-periodic h in C^{1,eta}, sigma in C^eta let mu be as above. The map (x,y) -> (x-pi/k,y+1) sends the curve j to the curve j+1 and preserves mu; so it suffices to know the field on the curve 0. With theta = kx, v = k(x-x'), q(theta,v) = (h(theta)-h(theta-v))/v, a(q) = (1+q^2)^{-(s+1)/2}, the curve 0 contributes
F^0(theta) = k^{s-1} int_0^infty v^{-s}[ A(theta,v)-A(theta,-v) ]dv, A = ( a(kq), kq a(kq) )(1+sigma(theta-v)),
and the curves j not 0 contribute F^1(theta) = lim_J sum_{0<|j|<=J} k^{-1} int K( v/k, h(theta)-j-h(theta-v+j pi) )(1+sigma(theta-v+j pi))dv.
Symmetry classes (all functions 2pi-periodic): X_1 = {h in C^{1,eta} even, h(theta+pi) = -h(theta)}, X_2 = {sigma in C^eta even, pi-periodic, mean 0}, Y_1 = {f in C^alpha even, f(theta+pi) = -f(theta)}, Y_2 = {f in C^alpha odd, pi-periodic}. For h in X_1, sigma in X_2 the measure is invariant under (x,y) -> (-x,y) and (x,y) -> (x+pi/k,-y); hence F_y in Y_1, F_x in Y_2 (once F is known to be in C^alpha). Let Phi(k,h,sigma) = (F_y,F_x), F = F^0+F^1.

**Lemma A.1.** Phi is real-analytic from (0,infty) x (small balls of X_1 x X_2) to Y_1 x Y_2, and Phi(k,0,0) = 0.
*Proof.* Let B be the space of the functions A(theta,v), v not 0, with finite norm sup_v||A(.,v)||_{C^eta}+sup_{0<v<=1}|A(.,v)-A(.,-v)|v^{-eta}. B is an algebra with ||AA'|| <= C||A|| ||A'||. h -> q = int_0^1 h'(theta-tau v)d tau is bounded from C^{1,eta} to B, sigma -> sigma(theta-v) from C^eta to B. So (k,h,sigma) -> A is given by convergent power series near every (k,0,0), with values in B. The map A -> I, I(theta) = int_0^infty v^{-s}[A(theta,v)-A(theta,-v)]dv, is bounded from B to C^alpha: |I| <= C||A||(int_0^1v^{eta-s}dv+int_1^infty v^{-s}dv), and for delta = |theta-theta'| <= 1 the part v < delta of I(theta)-I(theta') is at most C||A||int_0^delta v^{eta-s}dv = C||A||delta^alpha, the part v > delta at most C||A||delta^eta int_delta^infty v^{-s}dv = C||A||delta^{eta+1-s}, eta+1-s = alpha. *F^1:* let |h| <= 1/8, w = h(theta)-h(theta-v+j pi). K(v/k,w-j)-K(v/k,-j) is a convergent power series in w whose value is O((v^2+j^2)^{-(s+1)/2}); integration in v gives O(|j|^{-s}), summable, with values in C^eta. In the remaining term K(v/k,-j)(1+sigma): the integral of K_x(v/k,-j) is 0 and those of K_y(v/k,-+j) cancel; sigma has mean 0, sigma = Sigma' with Sigma in C^{1,eta} periodic, and int K(v/k,-j)sigma(theta-v+j pi)dv = int d_v[K(v/k,-j)]Sigma(theta-v+j pi)dv = O(|j|^{-s}). All series converge uniformly near (k,0,0), also as functions of k. QED

## 5. The linearization

 Let L_k = D_{(h,sigma)}Phi(k,0,0). (Trigonometric polynomials are not dense in C^{1,eta}, but L_k is continuous from C^{1,eta'} x C^{eta'} to C^{alpha'}, eta' < eta, where Fejer means converge; so L_k is given by these multipliers on all of X_1 x X_2.) By translation invariance it acts on Fourier modes, and by the symmetry classes h (odd modes) only enters F_y, sigma (even modes) only F_x: L_k cos(m theta) = E(mk)cos(m theta) for h, m odd; = T(mk)sin(m theta) for sigma, m even, m >= 2, where
E(xi) = int_R(1-cos xi u)|u|^{-s-1}du + sum_{j not 0}[ G(0,j)-(-1)^jG(xi,j) ],  G(xi,v) = int_R (d/dv)K_y(u,v)cos(xi u)du,
T(xi) = int_R sgn(u)|u|^{-s}sin(xi u)du + sum_{j not 0} int_R K_x(u,j)sin(xi u)du.

**Lemma A.2.** (i) E is real-analytic on (0,infty), E' > 0, E(0+) < 0, E(xi) -> infinity. So E has exactly one zero xi_0, and it is simple. (ii) T(xi) > 0 for all xi > 0.
*Proof.* (i) int_R K_y(u,v)du = c_1sgn(v)|v|^{-b}, c_1 > 0, so G(0,j) = -bc_1|j|^{-s}. For v not 0, G(xi,v) and its xi-derivatives decay exponentially in |v|, and G(xi,j) -> G(0,j) as xi -> 0. Hence E(0+) = 2 sum_{j odd}G(0,j) < 0, and E(xi) = c_2xi^s+O(1), c_2 > 0, for xi >= 1. Put M(xi,v) = (d/dxi)G(xi,v) = -int u sin(xi u)[ r^{-s-1}-(s+1)v^2r^{-s-3} ]du, r^2 = u^2+v^2. As v -> 0 the second term is O(v^2 int u^2r^{-s-3}du) = O(|v|^{2-s}); so M(xi,.) is continuous with M(xi,0) = -int u sin(xi u)|u|^{-s-1}du, and E'(xi) = -sum_{j in Z}(-1)^jM(xi,j). The Fourier transform of U in R^2 is C_s(xi^2+eta^2)^{-(3-s)/2}, C_s > 0, and dK_y/dv = -d^2U/dv^2. So int M(xi,v)e^{-i eta v}dv = (d/dxi)[ C_s eta^2(xi^2+eta^2)^{-(3-s)/2} ] = -(3-s)C_s xi eta^2(xi^2+eta^2)^{-(5-s)/2}, which is integrable in eta (s < 2). Poisson's summation formula gives, with eta_k = (2k+1)pi,
E'(xi) = (3-s)C_s xi sum_{k in Z} eta_k^2(xi^2+eta_k^2)^{-(5-s)/2} > 0.
(ii) The first term is 2 Gamma(1-s)cos(pi s/2)xi^{s-1} > 0 (both factors are negative for 1 < s < 2). For j not 0, int K_x(u,j)sin(xi u)du = -(d/dxi)int (u^2+j^2)^{-(s+1)/2}cos(xi u)du, and the last integral is a positive multiple of xi^{s/2}K_{s/2}(|j|xi) (Bessel function), which is strictly decreasing because (z^nu K_nu)' = -z^nu K_{nu-1} < 0. QED

## 6. Bifurcation

 *L_k : X_1 x X_2 -> Y_1 x Y_2 is Fredholm of index 0.* Note C^{1,eta} = C^{s+alpha}, and s+alpha, s-1+alpha, alpha are not integers. |D|^s is an isomorphism of C^{s+alpha} onto C^alpha on functions of mean 0, and E(mk) = c_2k^s m^s+const+(exponentially decaying in m); the last two terms are compact from C^{s+alpha} to C^alpha. T(mk) = c_3(mk)^{s-1}+(exponentially decaying), c_3 > 0, and cos -> sin is the Hilbert transform, bounded on C^alpha. At k = xi_0 the kernel is spanned by (cos theta,0): E(m xi_0) > 0 for odd m >= 3 and T(m xi_0) > 0 for even m >= 2. The range is the set of (f_1,f_2) for which f_1 has no cos theta-component. Transversality: d/dk L_k(cos theta,0) at xi_0 is (E'(xi_0)cos theta,0), not in the range. By the theorem of Crandall and Rabinowitz (bifurcation from a simple eigenvalue, analytic version) there is an analytic curve (k(eps),h_eps,sigma_eps) of zeros of Phi with k(0) = xi_0, h_eps = eps cos theta+O(eps^2), sigma_eps = O(eps^2).

## 7. The measures are reflectionless

Let d >= 2 and let mu = mu_eps (d = 2) or mu = mu_eps x m_{d-2} (d > 2, mu_eps for the index s' = s-d+2). Write X = (X_1,z), X_1 = (x,y) in R^2, z in R^{d-2}. mu is a sum of measures with bounded density on C^{1,eta} hypersurfaces in the disjoint slabs |y-j| <= 1/8, so mu(B(X,r)) <= C(r^{d-1}+r^d); hence it is diffuse (s-1 < d-1) and has restricted growth (s+1 > d).

Let f in Lip_0(R^d), int f dmu = 0, and S_J = {|y| < J+1/2}. Since |R(f mu)(X)| <= C|X|^{-s-1} for large |X| is mu-integrable, the pairing of the source is
<R(f mu),1>_mu = lim_J (1/2) int int_{S_J x S_J} K(X-X')[f(X')-f(X)] dmu(X)dmu(X').
For fixed J this integral converges absolutely: near the diagonal the integrand is O(|X-X'|^{1-s}), and int_{S_J, |X-X'|>1}|X-X'|^{-s}dmu(X') < infinity because s > d-1. So it is the limit, as delta -> 0, of the integrals over |X_1-X'_1| > delta, and by antisymmetry these are equal to -int f(X) F_{delta,J}(X_1)dmu(X), where F_{delta,J}(X_1) is the integral of K(X-X') over X' in S_J, |X_1-X'_1| > delta. By Section 3 it is c times the corresponding integral for mu_eps in the plane (c = 1 if d = 2), with zero components in the directions z.
Now F_{delta,J} -> F uniformly on compact subsets of the support, first delta -> 0, then J -> infinity. For delta: on the curve through X_1, |X_1-X'_1| = |x-x'|(1+q^2)^{1/2} with q = kh'(kx)+O(|x-x'|^eta); so the domain |X_1-X'_1| > delta differs from |x-x'| > delta', delta' = delta(1+k^2h'(kx)^2)^{-1/2}, only by a set of measure O(delta^{1+eta}) near |x-x'| = delta', where |K| <= C delta^{-s'}, and 1+eta-s' = alpha > 0; for the domain |x-x'| > delta' the convergence is contained in the proof of Lemma A.1 (the integral over v < k delta' is O(delta^alpha)). For J: this is the convergence of the sums in F^1; for a point on the curve i instead of the curve 0 the sum over |j| <= J differs from the sum over |j-i| <= J by at most 2|i| curves at distance about J, whose fields are O(J^{-b}). As F = 0 on all curves, <R(f mu),1>_mu = 0. QED

## 8. Not a product, no one-parameter symmetry

If a rigid motion mapped a product m_{d-1} x nu to mu, the support of mu would be a union of parallel hyperplanes. But near each of its points it is the graph of the function h_eps(kx+j pi) (times R^{d-2}), and h_eps, periodic and not constant for small eps, is not affine near some point; there the support contains no piece of a hyperplane. Let d = 2 and let mu be invariant under a one-parameter group of rigid motions. If the group consists of the translations by tv, the support contains the line through each of its points in the direction v; a line contained in the union of the disjoint slabs |y-j| <= 1/8 is horizontal, so h_eps would be constant. If it consists of the rotations about P, the support contains the circle about P through each of its points, but a circle of radius > 1 does not lie in one of these slabs. For d > 2, invariance under the rotations about a point together with the invariance under the translations of R^{d-2} gives invariance under all translations, and the support would be R^d. This completes the proof of Theorem A. QED

## 9. Numerical check (not used in the proof)

Zero xi_0 of E: 2.311139 (s = 1.1), 2.109395 (1.3), 1.858247 (1.5), 1.517457 (1.7), 0.943046 (1.9); program code_R/killA2.py, E computed by Bessel functions and compared with direct quadrature.
Full nonlinear equations, d = 2, s = 1.5, unknowns k, h_3, h_5, sigma_2, sigma_4, sigma_6 (three harmonics each), Newton's method (code_R/nonlin2.py, newt2.py):

| eps | k(eps) | (k-xi_0)/eps^2 | sigma_2 | max of F over the whole curve |
|---|---|---|---|---|
| 0.05 | 1.864615 | 2.547 | -0.004373 | 2.0e-9 |
| 0.1 | 1.884189 | 2.594 | -0.017617 | 2.9e-7 |
| 0.2 | 1.970506 | 2.806 | -0.072562 | 5.8e-5 |

(The values of k are those of the audit; the first program gave values that were too large by about 2.2e-5.) The residual behaves like eps^7, the size of the first omitted harmonic h_7. (A first version of the program suffered from roundoff and did not converge; the cause was the subtraction h(theta)-h(theta-v) for tiny v.)

## 10. What this says about the question

- The hoped-for rigidity "all layers are parallel hyperplanes" is false, arbitrarily close to the example of the source (equally spaced equal hyperplanes), even among measures with bounded density on C^{1,eta} surfaces and with two independent periods.
- Known before: products; the self-similar families of concentric spheres (sheet, item (11)); for one value of s a homogeneous measure on two orthogonal hyperplanes (item (34)). Rotation or translation invariance or homogeneity reduces each of them to a problem in one variable. The new measures have, for d = 2, only a discrete symmetry group, and no dilation maps them to a multiple of themselves.
- The mechanism: equal parallel lines repel each other, which stabilizes them against long waves; a single line is unstable against bending, the more so the shorter the wave (E(xi) -> infinity). At exactly one wave number the two effects balance.
- Heuristic, not claimed: for every phase shift zeta in (0,pi] between neighbours there should be a similar branch, and superpositions of waves should give families with arbitrarily many parameters. So a classification outside the class of products cannot be a short list.

## 11. Literature

The method (bifurcation from a simple eigenvalue for a nonlocal equation in Hoelder spaces) is that of Cabre, Fall, Sola-Morales and Weth, Curves and surfaces with constant nonlocal mean curvature: meeting Alexandrov and Delaunay (J. Reine Angew. Math. 2018, arXiv:1503.00469) and Cabre, Fall, Weth, Delaunay hypersurfaces with constant nonlocal mean curvature (J. Math. Pures Appl. 2018, arXiv:1602.02623), who bend a single band or cylinder with constant nonlocal mean curvature. Families of infinitely many layers were bent before for a scalar equation: Minlend, Niang and Thiam, Multiply-periodic hypersurfaces with constant nonlocal mean curvature (ESAIM Control Optim. Calc. Var. 26 (2020), arXiv:1804.01782), bifurcate from equally spaced parallel slabs; Ren and Wei, Wriggled lamellar solutions and their stability in the diblock copolymer problem (SIAM J. Math. Anal., DOI 10.1137/S0036141003433589), from lamellar solutions. A curve and a density on it are the unknowns in Gomez-Serrano, Park, Shi and Yao, Remarks on stationary and uniformly rotating vortex sheets: flexibility results (Phil. Trans. R. Soc. A 380 (2022), 20210045, arXiv:2012.08709), where the kernel has the exponent s = 1. In the papers on nonlocal mean curvature the unknown is a set and the equation is scalar; here the unknown is a measure on curves, the tangential force has to vanish as well (hence the density sigma), and the kernel K has the opposite order of singularity along the curve (s > 1 = dimension of the curve). The source (arXiv:1602.02821, Section 5) and the papers of Jaye and Nazarov (arXiv:1409.8556, 1507.08329, 1309.6661) contain no such example. Web search, 29 December 2026: no earlier non-product example near families of hyperplanes found.

## 12. Steps an auditor should attack

1. Lemma A.1: that B is an algebra, the gain from v^{-eta}, and that alpha < 2-s is used (eta < 1).
2. The symmetry classes: h enters only F_y and sigma only F_x in the linearization (the cross terms are odd in j).
3. Lemma A.2: continuity of M(xi,.) at v = 0 and the use of Poisson's formula with alternating signs; the sign of E(0+).
4. T > 0 for all xi > 0, also the first term Gamma(1-s)cos(pi s/2) > 0.
5. Fredholm index 0: |D|^s from C^{s+alpha} to C^alpha on odd modes, no loss from the constant term in E(mk).
6. Section 7: the order of the limits delta -> 0, J -> infinity.

## 13. Proposed sheet text (LaTeX)

\item[(37)] \emph{Rigidity fails: undulated hyperplanes}. For all $d\ge2$, $s\in(d-1,d)$ there is a real-analytic one-parameter family of reflectionless measures $\mu_\varepsilon$, $0<|\varepsilon|<\varepsilon_0$, near the equally spaced hyperplanes of the source, which are not products. For $d=2$ they are $\sum_{j\in\Z}(1+\sigma_\varepsilon(kx))\,dx$ on the curves $y=j+(-1)^jh_\varepsilon(kx)$, with $h_\varepsilon=\varepsilon\cos+O(\varepsilon^2)$, $\sigma_\varepsilon=O(\varepsilon^2)$ and $k=k(\varepsilon)\to\xi_0(s)>0$; they are invariant under no one-parameter group of rigid motions. For $d>2$ take the product with $m_{d-2}$. Proof: the field on the curves is a real-analytic map between H\"older spaces; its linearization is diagonal in Fourier modes, the normal component has exactly one zero $\xi_0$, which is simple (Poisson summation), and the tangential component is positive; then bifurcation from a simple eigenvalue. New as far as we can tell (the method is that of Cabr\'e, Fall, Sol\`a-Morales and Weth for nonlocal mean curvature; for infinitely many parallel slabs see Minlend, Niang and Thiam).

---

# Changes after the audit (30 December 2026)

The audited text has md5 ba69e4fd59945be71c3995aca681f0a3 (`audit_hostile_R.md`: VALID, nine issues, none in the proofs). All nine issues are carried out with the replacement text of the audit: status and Section 10 (issue 1, item (34) of the sheet), number of the proposed sheet item (issue 2; it is (37), because (36) is the description of the product measures), positivity and meaning of the analytic dependence in Theorem A (issues 4, 6), "C^{1,eta} surfaces" (issue 5), the values of k in Section 9 (issue 7), credits in Section 11 (issue 8), the remark on Fourier multipliers in Section 5 (issue 9). Issue 3 concerns `constructor_R3.md`.
