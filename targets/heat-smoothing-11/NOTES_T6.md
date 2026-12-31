Curated by Paata Ivanisvili

# N213, letter T, notes 6: c(L) -> 0 for reversible chains, and which property of the cube is needed (30 December 2026, 23:10 PT)

Order of 22:40 PT. Notation: N generator of a reversible chain, T_D = Spec[D,oo), f_p = |f|^{p-2}f, p > 2,
U_C(f) = [E f_pNf + C E|f|^{p/2}N|f|^{p/2}]/E|f|^p.  kappa_p(q) = q+1-q^{1/p}-q^{1/p'}.
**Final version, 31 December 2026** (integrator). Base: the audited text, md5 cbc8e59918b5ffaf3fe90fdfc98225a3. The fixes of the hostile audit (`audit_hostile_1.md`, Fixes 3 and 7) stand at the marks [Fix …], additions of the integrator at the marks [I]. Checks: `AUDIT.md`.
This version has Sections 1 to 4 only. Sections 5 to 7 of the working text were not audited and are not part of this record. Status marks: [proved]; [by hand] and [numerical]: not audited, except where the audit says so.

**Priority.** That c(L) -> 0 for reversible chains was found by letters Q (22:48) and P (22:49, 22:50) before I wrote it down; my proof is the same as Q's. New here: Sections 2, 3, 4. [I] The word "open" and the marks concern the state of 30 December.

## 1. The chain
States 0, ..., M; rates j -> j+1: q (j < M), j -> j-1: 1 (j >= 1); q > 1; pi_j = q^j. Eigenvalues: 0 and lam_k = q+1-2 sqrt(q) cos(k pi/(M+1)), k = 1..M, all simple. So
   gap > gamma := (sqrt q-1)^2,   top < tau := (sqrt q+1)^2,   tau-gamma = 4 sqrt q.
**Fact 1 [proved, = Q].** For M = oo, p > 2 and every D < tau the space T_D is dense in L^p(pi).
*Proof.* pi >= 1, so l^{p'} c l^2 c l^p. Let g in l^{p'}(pi) annihilate T_D; then g is in l^2 and its transform G(xi) = Sum_j g(j)pi_jP_j(xi) vanishes where q+1-2 sqrt(q) cos xi >= D. Here P_j(xi) = q^{-j/2}[sin((j+1)xi)-q^{-1/2}sin(j xi)]/sin(xi), |P_j(xi)| <= C(j+1)q^{-j/2}e^{j|Im xi|}, so by Hoelder the series converges and G is holomorphic for |Im xi| < (1/2-1/p)log q. Hence G = 0 and g = 0. []
N is bounded on L^p(pi), so U_C is continuous there and inf_{T_D}U_C = inf_{L^p}U_C <= kappa_p(q)+C gamma (take q^{-j/p}1{j <= m}, m -> oo).
**Fact 2 [proved].** The same holds in the limit M -> oo for the finite chains. *Proof.* Fix phi with finite support. If dist_{L^p}(phi, T_D^{(M)}) >= delta for infinitely many M, there are g_M in the span of the levels < D with ||g_M||_{p'} <= 1, <phi,g_M> >= delta. A weak limit g satisfies |<N^k psi,g>| <= D^k||psi||_2 for finitely supported psi (N_M = N near the support for large M), so g is in Spec[0,D], ||g||_{p'} <= 1, <phi,g> >= delta. By Fact 1 (with D' in (D,tau)) g = 0. Contradiction. []
As q -> 1: kappa_p(q)+C gamma = O((log q)^2), while D may be any number < tau -> 4. So c = 0 for every C.
*Numbers* (hyp2.py; low modes with multiprecision; U_C/D, upper bounds): p = 4, C = 3/4, q = 2, D = 4 gamma: .982, .849, .733, .667, .551, .478 for M = 40, 80, 160, 240, 480, 960 (33 ... 773 levels). p = 10, D = 8 gamma: .449, .277, .218 for M = 80, 240, 480.

## 2. The rule |a-b| <= j <= a+b for the products f_af_b does not help [proved]
**Theorem.** Let 1 < q < 33 and D = 4 sqrt q (= tau-gamma). Let f have all its levels in the top band [D,tau) [Fix 7: D is included]. Then for any two levels a, b of f every level j of f_af_b satisfies |a-b| <= j <= a+b, and j = 0 occurs only for a = b. Nevertheless inf U_C/D over such f tends (M -> oo) to at most (kappa_p(q)+C gamma)/(4 sqrt q), which tends to 0 as q -> 1. The band is narrow: tau/D -> 1.
*Proof.* |a-b| < tau-D = gamma < every nonzero level j; j <= tau < 2D < a+b because q+1 < 6 sqrt q; j = 0 means E f_af_b != 0, so a = b. The second statement is Section 1. []
**Integer levels.** N_M+eps(I-E) has the same eigenfunctions, levels lam_k+eps, and strictly positive rates between all states. Change the levels slightly into rational numbers with even numerators over a common denominator (the rates stay positive, constants stay in the kernel) and multiply by the denominator: all levels are even integers, the eigenfunctions f_a are unchanged, and the strict inequalities above survive.
**Consequence for p = 4 (certificates of letter A, 21:41 and 22:00).** The identities used there,
   E f_af_b Gamma(f_c,f_d) = Sum_j ((c+d-j)/2) <(f_af_b)^(j),(f_cf_d)^(j)>,   E f_aGamma(f_b,W) = Sum_j ((b-a+j)/2) <(f_af_b)^(j),W^(j)>,   E(f_af_b)(f_cf_d) = E(f_af_c)(f_bf_d),
hold for every reversible chain (checked on random chains, facts.py), and so does the positivity of the squares with first differences. Therefore a certificate for a set of (even) levels is valid for the chain above, and **its best constant c tends to 0 when the level set grows, even inside a band [d,(1+delta)d], for every lam.** The same for every method that uses only levels, pair products with the triangle rule, Gamma and exchange.
*Numbers* (pairs.py), p = 4, value of [E f^3Nf+(lam/2)E f^2Nf^2]/(D E f^4), lam = 3, f in the top band:
 q = 9:  1.312, 1.299, 1.088, .977, .876, .828 for 10, 19, 39, 78, 157, 274 levels (limit <= .756);
 q = 6:  1.523, 1.050, .989, .884, .778 for 15, 30, 61, 122, 214 levels (limit <= .485).
 So 7 levels with c = 1.0000 say nothing about 100 levels.
**Curvature.** The chain satisfies Gamma_2 >= 0 at every point, and Gamma_2 >= kappa Gamma with kappa > 0 if the down-rates grow slowly (cd2.py). So squares with |W| = 2 (symbol b(b-1)/2, valid if Gamma_2 >= Gamma) do not exclude it either, if the certificate is uniform in real levels [by hand].

## 3. Exact first-order commutation does not help [proved, with standard facts]
On the cube D_iP_s = e^{-s}P_sD_i exactly. In the diffusion setting this is Bochner's formula without curvature term, (1/2)L|grad f|^2 = |Hess f|^2+<grad f, grad Lf>, i.e. Ric+Hess(phi) = 0.
**Example: Hamilton's cigar.** R^2 with ds^2+tanh^2(s)dtheta^2 and the measure e^{-phi}dvol, phi = -2 log cosh s. It is smooth and complete, Ric+Hess(phi) = 0 exactly (checked symbolically), and on radial functions L = d_s^2+2coth(2s)d_s = 4 x (radial Laplacian of the hyperbolic plane), measure (1/2)sinh(2s)ds. The spectrum on radial functions is [1,oo); for p > 2 radial functions with spectrum in [D,oo) are dense in the radial part of L^p for EVERY D (spherical transforms of L^{p'} functions are holomorphic in a strip). So inf U_C/D <= (4/(pp')+C)/D -> 0.
**So a proof that uses only f_lam, grad f_lam and Bochner's formula with equality (fields g(z(x),D_iz(x)) and the equation for D_if_lam on 2-faces) cannot give c > 0, if it is uniform in n** (then it passes to the diffusion limit n/d -> oo and holds on the cigar as well). For n <= Cd, which is enough by letter A's reduction, the cigar excludes such a proof only heuristically (a random walk with small steps on the cigar satisfies the conditions on 2-faces up to an error of higher order in the step) [by hand]. The cube has more: all D_i commute without holonomy, i.e. D_iD_jf_lam has level exactly lam-2 for all i, j. In the diffusion setting the same equation for second derivatives contains the curvature tensor, so it forces a flat metric [by hand], and flat space has the full rate (Theorem W).

## 4. The tree: everything except commutation
**Example: 3-regular tree** = Cayley graph of Z/2*Z/2*Z/2, N = Sum_{i<=3}(I-E_i), E_i = average over the edge in direction i (a conditional expectation). It is vertex transitive, each I-E_i is a projection as on the cube, only E_iE_j != E_jE_i. Spectrum [.0858, 2.9142], inf over L^4 of k_4 is (3-2^{1/4}-2^{3/4})/2 = .0645, and T_D is dense in L^4 for every D < 2.9142: ratio .0645/2.9142 = **.022** (with C = 3/4: .044). Finite versions: Cayley graphs of finite quotients with large girth (Fact 2).
[Fix 3] *Proof.* Let p' = p/(p-1) < 2 and let g in l^(p') annihilate T_D. Then g is in l^2 and E_[D,oo)g = 0. Fix a vertex x. With phi_z = spherical function, |phi_z(n)| <= C(n+1)2^(-n/2)e^(|Im z|n) and 3*2^(n-1) vertices at distance n >= 1, Hoelder's inequality shows that G_x(z) = Sum_y g(y)phi_z(d(x,y)) converges and is holomorphic for |Im z| < (1/2-1/p)log 2. For Borel sets B in [D,oo), 0 = (E_Bg)(x) = int_B G_x dmu, mu = spectral measure of delta_x, whose support is the whole spectrum. So G_x = 0 on an interval, G_x = 0 everywhere, and g(x) = int G_x dmu = 0. []
[I] For this tree the constant is small, but it is not 0: by Theorem 1.17 of Heilman, Mossel and Oleszkiewicz the quotient has a positive lower bound for every fixed tree (`audit_hostile_2.md`, I2). The tree shows that the constant cannot be larger than .022 for p = 4, while 2/p = .5 is the upper bound known on the cube.

| property | holds in | enough for c > 0? |
|---|---|---|
| reversible, integer levels, log-Sobolev constant 1 | drift chain (after scaling) | no |
| Gamma_2 >= kappa Gamma, kappa > 0 | drift chain, half-line Gauss measure (P) | no |
| levels of f_af_b in [abs(a-b), a+b] for the levels a, b of f | top band of the drift chain | no |
| exact Bochner formula for grad f_lam | cigar | no |
| homogeneous, N = sum of projections I-E_i | tree | no |
| A_sA_t c A_{s+t} for ALL levels, also low ones (A_t = levels <= t); on the cube a consequence of E_iE_j = E_jE_i | cube, Gauss space, orthogonal polynomials with N = degree; none of the examples | open |

What fails in Section 2 is the rule with a LOW level: u = (f_af_b)^(j) with j near gamma, times f_c: the product has levels far below c-j. On the cube u f_c is in T_{c-j}. So:
**The information that must enter is (f_af_b)^(j) f_c in levels [c-j, c+j] for small j, i.e. products of THREE components, or D_iD_jf_lam.**
