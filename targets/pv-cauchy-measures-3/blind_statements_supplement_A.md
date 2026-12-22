Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Problem N054, target pv-cauchy-measures-3, supplement

**Notation.** All measures are finite Borel measures on C. For a complex measure nu and r>0 let C_r nu(x) = int_{|x-w|>r} dnu(w)/(x-w), C(nu)(x) = lim_{r->0} C_r nu(x) (principal value), and Cnu(z) = int dnu(w)/(z-w), which is defined for almost every z with respect to area. |nu| is the total variation measure and ||nu|| = |nu|(C). nu is a *solution* if C(nu)(x) exists and equals 0 for |nu|-almost every x. H^1 is length, dw the complex line element. A *C^1 arc* is the image of a compact interval under an injective C^1 map with nowhere vanishing derivative.

May be used without proof (known, or proved earlier in this project): every solution has the form nu = sum_j m_j delta_{z_j} + g H^1|_E with countably many points z_j, a countably 1-rectifiable Borel set E and g in L^1(H^1|_E).

**Elementary solutions.** Let gamma=(gamma_1,...,gamma_m), m>=0, be pairwise disjoint C^1 arcs with end points a_i, b_i, and let rho(z) = prod_i ((z-a_i)(z-b_i))^{1/2}, the branch that is holomorphic outside the arcs and asymptotic to z^m at infinity (rho=1 for m=0).
(E1) If P is a polynomial of degree less than m, then P/rho = Cnu for a measure nu carried by the arcs, dnu = (i/pi)(P/rho_+)dw, where rho_+ is the boundary value from the left side of the oriented arcs. nu is a solution without atoms.
(E2) More generally let R be a rational function with simple poles c_1,...,c_J, none of them on the arcs, with R/rho = O(1/z) at infinity, and let the constant term of the Laurent expansion of R/rho at each c_j be 0. Then R/rho = Cnu for a solution nu, which has atoms at the points c_j.
The measures in (E2) are called *elementary solutions*; those in (E1) are the elementary solutions without atoms.

A *motion of size d* (0<d<1/4) is a homeomorphism Psi of C with |Psi(z)-z|<=d and |(Psi(z)-z)-(Psi(w)-w)|<=d|z-w| for all z, w. Psi_*mu is the image of the measure mu.

**Theorem 5.** Let nu be a finite positive measure on C without atoms. Then C(nu)=0 nu-almost everywhere if and only if for every d>0 there are a positive elementary solution nu' without atoms and a motion Psi of size d with ||Psi_*nu'-nu||<d. The same is true for real measures nu and real elementary solutions nu' without atoms that have a constant sign on each of their arcs.

**Theorem 6.** Let nu be a finite complex measure without atoms with C(nu)=0 |nu|-almost everywhere, and d>0. There are finitely many disjoint Borel sets I_j with |nu|(C\U I_j)<d and diam I_j<d, and disjoint C^1 arcs s_j with dist(s_j,I_j)<d, such that there is exactly one elementary solution nu' without atoms that is carried by the arcs s_j and satisfies nu'(s_j)=nu(I_j) for all j; and ||nu'-nu||<d.
