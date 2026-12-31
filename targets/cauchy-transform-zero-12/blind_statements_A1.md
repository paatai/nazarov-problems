Curated by Paata Ivanisvili

# N054, two isolated ends: statements for a blind reader (Theorems E1, E2, Proposition 11 (a))

Only definitions and statements. Everything refers to the sheet N054, Theorem 2; its data are repeated here. nu is a finite complex measure on C, Cc nu(z) = int dnu(w)/(z-w), C(nu)(x) = lim_{r->0} int_{|x-w|>r}dnu(w)/(x-w).

## Definitions
**Surface.** (M,mu) is a sigma-finite standard measure space without atoms with two measure preserving flows phi ("east"), psi ("north") and a measure preserving involution iota without fixed points, iota phi_s = phi_{-s}iota, iota psi_t = psi_{-t}iota; X = M/iota. (S) *straight:* for a.e. x and every l, as r -> 0, the points phi_s psi_t x and psi_t phi_s x, |s| < l, |t| < r, agree up to changes o(r) of s and t, off sets of parameters of measure o(r); both maps preserve the measure and are injective for s in short intervals; all other orbits that cross this strip for sets of parameters of positive measure have together a flux o(r); null sets of times carry no flux; the same with phi and psi exchanged. (P) *planar:* almost all orbits are injective in X, and pieces of the orbits through almost any finitely many points have finitely many crossings in X and form a graph that can be drawn on the sphere, with the order east, north, west, south at every crossing. *Connected:* every set that is invariant under phi, psi, iota is a null set or has a null complement. *Everywhere below (M,iota) is a connected surface with (S) and (P).* int_X = (1/2)int_M. (Model: X a compact Riemann surface of genus 0 with a quadratic differential, phi and psi the unit speed flows in its two directions. In general X need not contain an open piece of a Riemann surface.)
**Branch.** eps : M -> {1,-1} measurable, eps o iota = -eps, with finite variation along phi and psi.
**Embedding.** Z : M -> S^2 = C u {oo} measurable, Z o iota = Z, absolutely continuous along a.e. orbit, d_psi Z = i d_phi Z, int_M h(Z)|d_phi Z|^2dmu <= 2 int h dA for Borel h >= 0, mu{Z = z} = 0 for every z. Two embeddings are *equivalent* if they differ by a Moebius map.
**Ends.** As on the sheet (Theorem 2, data 1): sets A, iota A that look far out like half-infinite cylinders, with a residue m not 0; along a.e. orbit in A Z tends to one point, the *end point*. An **isolated end** with the residue m is a set V = V_+ u iota V_+ (disjoint) with a map q from V onto {0 < |q| < rho}, q o iota = q, bijective on V_+ up to null sets, that maps mu on V_+ to |m|^2|q|^{-2}dA, and with q(phi_s x) = q(x)e^{s/m}, q(psi_t x) = q(x)e^{it/m} on V_+ as long as |q| stays below rho. So V is an exact half-infinite cylinder with the differential m dq/q. q is unique up to a constant factor: the **natural coordinate** of the end. In it Z is an injective holomorphic function on {|q| < rho}.
**The measure of an embedding.** For a branch eps and an embedding Z, with only finitely many ends, there is exactly one nu = nu_Z with Cc nu(Z(x)) = eps(x)/d_phi Z(x) a.e. on M, Cc nu = 0 a.e. off Z(M); C(nu) = 0 at |nu|-a.e. point without mass; the atoms are the end points in C, with the residues of the ends with eps = 1 as masses; nu(C) = -m_j if the end point x_j is oo, and nu(C) = 0 if no end point is oo. If eps is constant on V_+, the atom is an isolated point of supp nu. nu is a *solution* if C(nu) = 0 at the atoms, too; then Z is called **balanced**.
**Two ends.** Let x_1 be an isolated end with the natural coordinate q, and x_2 a second end, disjoint from it, isolated or not. EMB is the set of all embeddings Z with
 Z(x_1) = 0, Z(x_2) = oo, Z = q+c(Z)q^2+O(q^3) at x_1.
**Double cover.** X^ is the set of the pairs (x,t), x in X, t^2 = Z(x), Z in EMB, with the lifted flows (along an orbit t is a continuous branch of Z^{1/2}); it does not depend on Z in EMB. Near x_1 it is a disc with the coordinate tau = q^{1/2}. *Odd* means: changes the sign under (x,t) -> (x,-t). OO is the space of the real odd functions w on X^ that are absolutely continuous along a.e. orbit, with D(w) = int_{X^}|grad w|^2 < oo, |grad w|^2 = w_phi^2+w_psi^2. A complex function g on X^ is *holomorphic* if it is absolutely continuous along a.e. orbit and g_psi = ig_phi.

## Statements
**Theorem E1.** *(a) The numbers c(Z), Z in EMB, fill a closed disc {|c-c_*| <= R}, R >= 0.*
*(b) There is exactly one pair of odd holomorphic functions P, Q on X^ with finite Dirichlet integrals off every neighbourhood of x_1 and*
 P = 1/tau+p tau+O(tau^3),  Q = 1/tau+p' tau+O(tau^3)  at x_1,
 int_{X^} grad(Re P) . grad w = 0 = int_{X^} grad(Im Q) . grad w  for all w in OO that vanish near x_1.
*p-p' is real and >= 0, and c_* = -(p+p'), R = p-p' = (1/2pi)int_{X^}|(P-Q)_phi|^2.*
*(c) To every c with |c-c_*| = R belongs exactly one Z in EMB: Z = P_th^{-2} with P_th = (1/2)(P+Q)+(1/2)e^{2i th}(P-Q), c = c_*-Re^{2i th}. For every lam with |lam| <= 1 the function Z = ((1/2)(P+Q)+(1/2)lam(P-Q))^{-2} is in EMB, with c = c_*-lam R.*
*(d) R = 0 if and only if P = Q, if and only if all embeddings of (M,iota) are equivalent.*

**Theorem E2.** *Let eps be a branch such that (M,iota,eps) has exactly the two ends x_1, x_2 (and no other loss at infinity, condition (N) of the sheet), let x_1 be isolated and eps constant on V_+. The following are equivalent.*
(i) *There is a solution nu with this surface and this sign whose only atom is x_1 (so x_2 is at oo, and nu(C) is not 0).*
(ii) |p+p'| <= p-p'.
(iii) Re(p conj(p')) <= 0.
(iv) *For one, or every, Z in EMB: C(nu_Z)(0)/m lies in the closed disc with the centre c_*-c(Z) and the radius R; this disc is the set of the numbers f''(0)/2 of all maps f = Z' o Z^{-1}, Z' in EMB.*
(v) *For every th in [0,pi) and every del > 0 there is w in OO with 2 int w Delta_th dA(tau)-D(w)+int x_th Delta_th dA(tau) >= -del. Here x_th = chi Re(e^{-i th}/tau), chi is a fixed smooth function of |tau| with compact support in the disc around x_1 that is 1 near x_1, and Delta_th is the Laplacian of x_th in the coordinate tau.*
*If (ii) holds with "=", the balanced embedding with x_2 at oo is unique up to equivalence. If (ii) holds with "<", there are uncountably many inequivalent balanced embeddings with x_2 at oo.*

**Proposition 11 (a).** *Let x_1 and x_2 both be isolated, with the natural coordinates q_1, q_2, let (M,iota,eps) have no other ends and eps be constant near both. For Z in EMB write c_1 = c(Z) and 1/Z = kap(q_2+c_2q_2^2+O(q_2^3)) at x_2. There is a Moebius map L for which L o Z gives a solution with nu(C) = 0 and exactly the two atoms x_1, x_2, both in C, if and only if c_1c_2 = kap.*

*Facts of the sheet that may be used:* every connected surface has an embedding; the end points of two ends are different; any two embeddings differ by a map f, Z_2 = f o Z_1.
