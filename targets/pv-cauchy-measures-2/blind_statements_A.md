Curated by Paata Ivanisvili

# N054, second target: statements only (for a blind reconstruction)

## Definitions

B(x,r) is the closed disc, A is area, H^1 is length. nu is a finite complex Borel measure on C, |nu| its total variation. For r>0 and x in C
    C_r nu(x) = int_{|x-y|>r} dnu(y)/(x-y),   C_* nu(x) = sup_{r>0} |C_r nu(x)|,   C(nu)(x) = lim_{r->0} C_r nu(x) (principal value, where the limit exists),
    Theta(x,r) = |nu|(B(x,r))/r.
Cnu(z) = int dnu(w)/(z-w), defined for A-almost every z.

**Solution.** nu is a solution if C(nu)(x) exists and equals 0 for |nu|-almost every x.
**Tame point.** x is a tame point of nu if there is M<infinity such that max(|C_r nu(x)|-M, 0)/Theta(x,r) -> 0 as r->0. X(nu) is the set of tame points. (Every x with C_* nu(x)<infinity is tame.)
**Rectifiable curve:** a curve of finite length. A Borel set E is *countably 1-rectifiable* if H^1-almost all of E lies in a countable union of rectifiable curves, and *purely unrectifiable* if H^1(E∩Gamma)=0 for every rectifiable curve Gamma. "nu is carried by E" means |nu|(C\E)=0.
**Approximate limit.** A measurable function u has the approximate limit q at x if for every eta>0 the area of {z in B(x,r): |u(z)-q|>eta} is o(r^2) as r->0.
**Critical measure.** Let mu be a positive measure with compact support and finite logarithmic energy, and P a compact polar set (logarithmic capacity 0). mu is critical with respect to P if for every h in C_c^infinity(C) with h=0 on P the energy iint log(1/|z-w|) dmu^t(z)dmu^t(w) of the image mu^t of mu under z -> z+t h(z) has derivative 0 at t=0.

## Known fact that may be used

(P) Let nu be a finite complex measure and alpha in C. The set of all x with Theta(x,r)->0 (r->0) for which C(nu)(x) exists and equals alpha has |nu|-measure 0.
(Theorem 1.1 of the paper `paper/cauchy-pv-zero-density` of this project. Standard theorems of harmonic analysis and geometric measure theory may be cited too; the structure theorem of Tolsa for positive measures should not be needed.)

## Statements

**Theorem 1.** Let nu be a finite complex Borel measure on C. For |nu|-almost every x in X(nu), either nu({x}) is not 0, or limsup_{r->0} Theta(x,r) < infinity.

**Theorem 2.** The restriction of |nu| to X(nu) is a sum
    sum_j a_j delta_{z_j} + sum_i g_i H^1|_{Gamma_i} + mu_0
with countable sums, a_j>0, rectifiable curves Gamma_i, 0<=g_i in L^1(H^1|_{Gamma_i}), and a positive measure mu_0 such that Theta(x,r)->0 as r->0 for mu_0-almost every x.

**Theorem 3.** Suppose that C(nu)(x) exists for |nu|-almost every x and that C(nu) takes only countably many values |nu|-almost everywhere (for instance, nu is a solution). Then
    nu = sum_j m_j delta_{z_j} + sum_i g_i H^1|_{Gamma_i}
with countable sums, complex m_j, rectifiable curves Gamma_i and complex g_i in L^1(H^1|_{Gamma_i}). In particular a solution without atoms is carried by countably many rectifiable curves and is absolutely continuous with respect to arc length, and a solution carried by a purely unrectifiable set is purely atomic.

**Theorem 4.** Let nu be a finite complex measure without atoms. nu is a solution if and only if nu=g H^1|_E with a countably 1-rectifiable Borel set E and g in L^1(H^1|_E), g not 0 on E, and the function (Cnu)^2 has an approximate limit at H^1-almost every point of E. In this case the approximate limit is -pi^2 g(x)^2 tau(x)^{-2} for H^1-almost every x in E, where tau(x) is a unit tangent vector of E at x.

**Theorem 5.**
(i) Let E be a bounded Borel subset of R with |E|>0, and h(x) = p.v. int_E dt/(x-t). Then dnu_E = (2/pi) cosh(h(x)/2) 1_E(x) dx is a finite positive measure of mass |E|, it is a solution, and Cnu_E(z) = 2 sinh( (1/2) int_E dt/(z-t) ) for z not in R.
(ii) There is an absolute constant kappa_0>0 with the following property. Let Gamma={t+i gamma(t): t in R} with a Lipschitz function gamma, |gamma'|<=kappa_0, let E be a bounded Borel subset of Gamma with H^1(E)>0, let b(z)=int_E dw/(z-w) (orientation of increasing t) and let b_pv be the principal value of this integral at the points of Gamma. Then dnu_E = (2/pi) cosh(b_pv/2) dw|_E is a finite complex measure, not 0, without atoms, it is a solution, and Cnu_E = 2 sinh(b/2) off Gamma.
(iii) Let E be a Borel subset of C. There is a solution that is not 0, has no atoms and is carried by E if and only if E is not purely unrectifiable.

**Corollary 6.** Let E be a compact subset of R with |E|>0 and without interior points. The positive measure nu_E of Theorem 5(i) has compact support, finite logarithmic energy, and C(nu_E)=0 nu_E-almost everywhere, but it is not critical with respect to any compact polar set.
