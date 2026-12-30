Curated by Paata Ivanisvili

# N054, complex measures: blind file 2a (ends: every surface with ends gives a solution off its atoms)
*For a reader who has not seen any proof. Definitions, statements and admissible black boxes only. Task: prove or refute the claim; report every step that you cannot justify.*

## Definitions
nu is a finite complex Borel measure on C, |nu| its variation, C_r nu(x) = int_{|x-w|>r}dnu(w)/(x-w), C(nu) = lim_{r->0}C_r nu, F = Cc nu(z) = int dnu(w)/(z-w), so dbar F = pi nu. nu is a *solution* if C(nu) = 0 |nu|-a.e. S^2 = C u {oo}.
**Definition 1 (flat surface with a half-turn).** (The flows are fixed as families of maps, up to an invariant null set of points; functions and sets matter only up to null sets.) (M,mu) is a sigma-finite standard measure space without atoms, phi = (phi_s), psi = (psi_t) are measurable flows on M that preserve mu, iota is an involution that preserves mu, has no fixed points (a.e.), and iota phi_s = phi_{-s}iota, iota psi_t = psi_{-t}iota. The following condition holds.
**(S) (straight)** For a.e. x in M and all l, om > 0 there is r_0 > 0 such that for 0 < r < r_0 there are T in (-r,r) and Sig in (-l,l), |(-r,r)\T| <= om r, |(-l,l)\Sig| <= om r, with the following properties. Let h_t : s -> phi_s psi_t x (t in T, |s| < l) and k_s : t -> psi_t phi_s x (s in Sig, |t| < r), let H be the union of the h_t, P that of the k_s.
 (S1) *They cross:* for t in T and all s in (-l,l) but a set of measure <= om r, and for s in Sig and all t in (-r,r) but a set of measure <= om r, there are s', t' with |s'-s|, |t'-t| <= om r and psi_{t'}phi_s x = phi_{s'}psi_t x; for every given null set N in M these common points can be chosen outside of N (T, Sig, r_0 may depend on N).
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
**Definition 4 (planar).** (P): For all n and l > 0 and for almost every (x_1,...,x_n) in M^n the segments {phi_s x_i : |s| <= l}, {psi_t x_i : |t| <= l} are mapped injectively into X (in particular almost no orbit is closed), their images meet only in finitely many inner points, always one phi-segment and one psi-segment; the graph that they form, with the cyclic order east, north, west, south of the four directions at each crossing, has genus 0 (V-E+F = 1+number of components).
Two quadruples (M,iota,eps,Z) are *isomorphic* if there is an isomorphism of the measure spaces that respects phi, psi, iota, eps, Z a.e.
*Jumps.* For a set B in M with locally finitely many jumps along phi, and a bounded function w that is continuous along a.e. orbit of phi, D_phi 1_B(w) = int_M sum_{0<s<=1}[jump of 1_B(phi_. x) at s]w(phi_s x)dmu(x), jump = value after s minus value before s; D_psi in the same way. (On an orbit of phi f o Z means f of the continuous function in (E1).)
A measure nu is a *solution off its atoms* if C(nu) = 0 at |nu|-a.e. point z with nu({z}) = 0. Let (M,iota) be a flat surface with a half-turn, eps a branch.
**Definition 5 (end).** A *forward end* is a set A in M_+ with phi_s A in A for s > 0, with no point in all sets phi_s A, and with 0 < t_0 := mu(A\phi_1 A) < oo (so A consists of half-orbits of flux t_0), for which there is a_0 in R such that for every del > 0 the following is true for all points x of phi_s A\phi_{s+1}A but a set whose measure tends to 0 as s -> oo: there are t', a' with |t'-t_0|, |a'-a_0| < del and psi_{t'}x = phi_{a'}x such that psi_{[0,t']}x and the piece of the orbit of phi between x and phi_{a'}x form a simple closed curve c(x) in M_+, and all half-orbits in A but a set of flux < del meet psi_{[0,t']}x exactly once. As in (S1) the point psi_{t'}x = phi_{a'}x can be chosen outside of a given null set (so that Z has the same value there along both orbits). c(x) is called a del-*loop* of the end. The *residue* of the end is m = -(t_0+ia_0)/2 pi. *Backward ends*: the same with phi_{-s} in place of phi_s (s > 0), and m = (t_0+ia_0)/2 pi.
*Example:* for F = m/(z-x) and W = m log(z-x) phi: W -> W+s, psi: W -> W+it; Re m < 0 gives a forward end, Re m > 0 a backward one; the loops go once around x.

## Claims
**Lemma 10 (end points).** *Let Z : M -> S^2 be an embedding of the flat surface (M,iota). For every end A there is a point x_A in S^2 such that Z(phi_s x) -> x_A as s -> oo (s -> -oo for backward ends) for a.e. x in A. Disjoint ends have different end points.*

For the second claim we need the following condition.
**(N_e) (no other ends)** There are at most countably many ends A_j, j in J, pairwise disjoint, with the residues m_j and the end points x_j, numbers C_j with sum C_j < oo, sets A^k = iota A^k of finite measure with 1_{A^k} -> 1 a.e., and neighbourhoods V_{k,j} of x_j, whose diameters tend to 0 as k -> oo for every j, such that the jumps of 1_{A^k} (along phi and psi) can be divided into parts, one for every j, at points with Z in V_{k,j} and with a variation <= C_j, and a rest whose variation tends to 0. (Without ends this is (N).)

**Claim (a).** *(a) (Every item is a solution off its atoms.) Let (M,iota,eps,Z) satisfy (S) and (N_e). There is a finite complex measure nu on C with*
 (0.1)  Cc nu(Z(x)) = eps(x)/Z_phi(x) for a.e. x in M,  Cc nu = 0 a.e. off Z(M).
*nu = nu_c+sum_{x_j not oo}m_j del_{x_j}, where int f dnu_c = (1/2pi)(D_phi+iD_psi)1_{M_+}(f o Z); nu_c has no atoms. nu(C) = -m_j if x_j = oo, and nu(C) = 0 if oo is not one of the x_j. nu is a solution off its atoms. So nu is a solution if and only if*
 (0.2)  lim_{r -> 0} int_{|w-x_j| > r}dnu(w)/(x_j-w) = 0 for every x_j not oo.

## Black boxes
**[L] (local facts, proved for surfaces without ends by arguments that are local; may be used).** Let (M,iota) satisfy (S), Z an embedding in C.
 [L1] If b = phi_{s_0}x_0 or psi_{t_0}x_0, b' = phi_{s_1}x_1 or psi_{t_1}x_1 with x_0, x_1 outside of a null set and arbitrary times, and Z(b) = Z(b'), then b' = b or b' = iota b. Z_phi is not 0 a.e., and int_M h(Z)|Z_phi|^2dmu = 2 int_{Z(M)}h dA. A.e. orbit does not meet a given point of S^2.
 [L2] Let eps be a branch, F defined by (0.1), F = Cc nu with a finite measure nu, and let nu, restricted to the complement of a countable set D, be the image of the jumps of eps (int f dnu = (1/2pi)(D_phi+iD_psi)1_{M_+}(f o Z) for f = 0 on D). Then C(nu) = 0 at |nu|-a.e. point outside of D.
**[B] (known facts; may be used without proof).** nu denotes a finite complex Borel measure on C, C_* nu(x) = sup_{r>0}|C_r nu(x)|.
 [B1] The points z with |nu|(B(z,r))/r -> 0 (r -> 0) and C(nu)(z) = 0 form a |nu|-null set.
 [B2] |nu| restricted to the set {C_* nu < oo}, and also |nu| restricted to the set of the z with C_r nu(z) = o(|nu|(B(z,r))/r) (r -> 0), is a sum of point masses, of a measure sum_i g_i H^1|_{Gam_i} (countably many rectifiable curves, 0 <= g_i in L^1), and of a measure at whose points |nu| has zero linear density. In particular every solution nu has the form sum_j m_j delta_{z_j}+sum_i g_i H^1|_{Gam_i} with complex g_i in L^1.
 [B3] For nu = g H^1|_E, E countably rectifiable, g in L^1: at H^1-a.e. x in E, with unit tangent tau, |nu|(B(x,r)) = 2|g(x)|r+o(r), C(nu)(x) exists, and Cc nu(x+r tau(xi+i eta)) -> C(nu)(x)-+i pi g(x)/tau for +-eta > 0, in L^1((-1,1)^2) as r -> 0.
 [Q] C(nu) = 0 at |nu|-a.e. point without mass if and only if (Q1) at |nu|-a.e. such point (Cc nu)^2 has an approximate limit in C and Cc nu has none. (h has the approximate limit h_0 at x if the area of {z in B(x,r) : |h(z)-h_0| > eta} is o(r^2) for every eta > 0.)
**Standard facts** of analysis may be quoted (uniformization theorem, Hersch's lemma on barycentres, regularity theory, BV and SBV functions, potential theory, ergodic theorems, Lusin-Privalov).
