Curated by Paata Ivanisvili

# N054, complex measures: blind file 1b (every solution without atoms and with total mass 0 is an item: existence)
*For a reader who has not seen any proof. Definitions, statements and admissible black boxes only. Task: prove or refute the claim; report every step that you cannot justify.*

## Definitions
nu is a finite complex Borel measure on C, |nu| its variation, C_r nu(x) = int_{|x-w|>r}dnu(w)/(x-w), C(nu) = lim_{r->0}C_r nu, F = Cc nu(z) = int dnu(w)/(z-w), so dbar F = pi nu. nu is a *solution* if C(nu) = 0 |nu|-a.e. S^2 = C u {oo}.
**Definition 1 (flat surface with a half-turn).** (M,mu) is a sigma-finite standard measure space without atoms, phi = (phi_s), psi = (psi_t) are measurable flows on M that preserve mu, iota is an involution that preserves mu, has no fixed points (a.e.), and iota phi_s = phi_{-s}iota, iota psi_t = psi_{-t}iota. The following condition holds.
**(S) (straight)** For a.e. x in M and all l, om > 0 there is r_0 > 0 such that for 0 < r < r_0 there are T in (-r,r) and Sig in (-l,l), |(-r,r)\T| <= om r, |(-l,l)\Sig| <= om r, with the following properties. Let h_t : s -> phi_s psi_t x (t in T, |s| < l) and k_s : t -> psi_t phi_s x (s in Sig, |t| < r), let H be the union of the h_t, P that of the k_s.
 (S1) *They cross:* for t in T and all s in (-l,l) but a set of measure <= om r, and for s in Sig and all t in (-r,r) but a set of measure <= om r, there are s', t' with |s'-s|, |t'-t| <= om r and psi_{t'}phi_s x = phi_{s'}psi_t x.
 (S2) *They are flat coordinates:* there is del > 0, which depends only on x and l, such that for every interval I in (-l,l) of length del the maps (s,t) -> phi_s psi_t x on I x T and (s,t) -> psi_t phi_s x on (I n Sig) x (-r,r) are injective and preserve the measure.
 (S3) *There is little else:* k_s(t) is a point h_{t'}(s') of H with |s'-s|, |t'-t| <= om r for s in Sig and all t in (-r,r) but a set of measure <= om r; h_t(s) is a point k_{s'}(t') of P with the same bounds for t in T and all s in (-l,l) but a set of measure <= om r. The orbits of phi that meet P\H and the orbits of psi that meet H\P have a flux <= om r: mu(phi_{(0,1)}(P\H)) <= om r, mu(psi_{(0,1)}(H\P)) <= om r.
The same holds with the roles of phi and psi exchanged.
Compact Riemann surfaces with a holomorphic differential dW (phi: dW = ds, psi: dW = i dt) satisfy (S); in general M need not contain any open rectangle.
**Definition 2 (branch).** A *branch* is a measurable function eps : M -> {1,-1} with eps o iota = -eps such that for a.e. x the functions s -> eps(phi_s x), t -> eps(psi_t x) have locally finitely many jumps, and the numbers n_phi(x), n_psi(x) of their jumps in (0,1] have finite integrals Var_phi(eps), Var_psi(eps) over M. In the same way Var_phi(1_B), Var_psi(1_B) are defined for sets B. M_+ = {eps = 1}.
**(N) (no ends)** There are sets A_k = iota A_k of finite measure with 1_{A_k} -> 1 a.e. and Var_phi(1_{A_k})+Var_psi(1_{A_k}) -> 0.
**Definition 3 (embedding).** A measurable map Z : M -> S^2 with Z o iota = Z and
 (E1) for a.e. x the function s -> Z(phi_s x) agrees for a.e. s with a locally absolutely continuous function, and so does t -> Z(psi_t x); the derivatives are called Z_phi, Z_psi, and Z_psi = iZ_phi a.e. (i is the complex structure of S^2). On a given orbit Z(phi_s x) always means the value of the continuous function;
 (E2) int_M h(Z)|Z_phi|^2dmu <= 2 int h dA for all Borel functions h >= 0 (area and norm of S^2, or of C; this is conformally invariant);
 (E3) mu{Z = z} = 0 for every z in S^2.
So Z is a map of X = M/iota that is conformal and injective in the sense of area. An embedding *in C* is one for which oo is not used: Z is regarded as a function with values in C (a.e.; by (E3)).
**Definition 4 (planar).** (P): For almost every choice of finitely many points x_1,...,x_n in M and every l > 0 the images in X of the segments {phi_s x_i : |s| <= l}, {psi_t x_i : |t| <= l} meet only in finitely many inner points, always one phi-segment and one psi-segment; the graph that they form, with the cyclic order east, north, west, south of the four directions at each crossing, has genus 0 (V-E+F = 1+number of components).
Two items (M,iota,eps,Z) are *isomorphic* if there is an isomorphism of the measure spaces that respects phi, psi, iota, eps, Z a.e.


## Claim
Let nu be a solution without atoms, nu not 0, nu(C) = 0. For all theta in [0,2pi) outside of a countable set there is a flat surface (M,iota) with a half-turn that satisfies (P), a branch eps with (N) and an embedding Z in C such that
 (0.1)  Cc(e^{i theta}nu)(Z(x)) = eps(x)/Z_phi(x) for a.e. x in M,  Cc(e^{i theta}nu) = 0 a.e. off Z(M).
*More precisely* one can take M = {F not 0} x {1,-1}, F = Cc(e^{i theta}nu), with the measure |F|^2dA on both sheets, iota(z,+-1) = (z,-+1), eps(z,+-1) = +-1, Z(z,+-1) = z.

## Black boxes
**[B] (known facts; may be used without proof).** nu denotes a finite complex Borel measure on C, C_* nu(x) = sup_{r>0}|C_r nu(x)|.
 [B1] The points z with |nu|(B(z,r))/r -> 0 (r -> 0) and C(nu)(z) = 0 form a |nu|-null set.
 [B2] |nu| restricted to the set {C_* nu < oo}, and also |nu| restricted to the set of the z with C_r nu(z) = o(|nu|(B(z,r))/r) (r -> 0), is a sum of point masses, of a measure sum_i g_i H^1|_{Gam_i} (countably many rectifiable curves, 0 <= g_i in L^1), and of a measure at whose points |nu| has zero linear density. In particular every solution nu has the form sum_j m_j delta_{z_j}+sum_i g_i H^1|_{Gam_i} with complex g_i in L^1.
 [B3] For nu = g H^1|_E, E countably rectifiable, g in L^1: at H^1-a.e. x in E, with unit tangent tau, |nu|(B(x,r)) = 2|g(x)|r+o(r), C(nu)(x) exists, and Cc nu(x+r tau(xi+i eta)) -> C(nu)(x)-+i pi g(x)/tau for +-eta > 0, in L^1((-1,1)^2) as r -> 0.
 [Q] C(nu) = 0 at |nu|-a.e. point without mass if and only if (Q1) at |nu|-a.e. such point (Cc nu)^2 has an approximate limit in C and Cc nu has none. (h has the approximate limit h_0 at x if the area of {z in B(x,r) : |h(z)-h_0| > eta} is o(r^2) for every eta > 0.)
**[M3] (approximation in total variation; may be used without proof).** An *elementary solution without atoms* is nu' with Cc nu' = P/rho: gam_1,...,gam_m are disjoint C^1 arcs with end points a_i, b_i, rho = prod_i((z-a_i)(z-b_i))^{1/2} is holomorphic off the arcs, rho ~ z^m at oo, P is a polynomial of degree < m; then nu' = (i/pi)(P/rho_+)dw on the arcs, and C(nu') = 0 |nu'|-a.e.
 (i) A finite complex measure without atoms is a solution if and only if it is a limit in total variation of elementary solutions without atoms.
 (ii) Let nu be a solution without atoms, nu = g H^1|_E, K a compact subset of E in a finite union Gam of disjoint C^1 arcs, |g| and C_* nu bounded on K, C(nu) = 0 on K, ||nu-nu|_K|| < eps. Then there is an elementary solution nu' without atoms with ||nu'-nu|| <= 14 eps; its arcs are closed subarcs of Gam near K, which cover K, and finitely many short segments.
**[W] (weak type).** If Gam is a finite union of disjoint C^1 arcs, then C(sig) exists H^1-a.e. on Gam and H^1{x in Gam : C_* sig(x) > t} <= c_Gam ||sig||/t for every finite complex measure sig and t > 0.
**Standard facts** of analysis may be quoted (uniformization theorem, Hersch's lemma on barycentres, regularity theory, BV and SBV functions, potential theory, ergodic theorems, Lusin-Privalov).
