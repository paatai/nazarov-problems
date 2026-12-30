Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-9, Theorem B2: statement for a blind reconstruction (definitions, black boxes and statement only)
**Flat surface with a half-turn.** (M,mu) is a sigma-finite standard measure space without atoms, phi = (phi_s), psi = (psi_t) are measurable flows on M that preserve mu, iota is an involution that preserves mu, has no fixed points (a.e.), and iota phi_s = phi_{-s}iota, iota psi_t = psi_{-t}iota. The following condition holds.
**(S)** For a.e. x in M and all l, om > 0 there is r_0 > 0 such that for 0 < r < r_0 there are T in (-r,r) and Sig in (-l,l), |(-r,r)\T| <= om r, |(-l,l)\Sig| <= om r, with the following properties. Let h_t : s -> phi_s psi_t x (t in T, |s| < l) and k_s : t -> psi_t phi_s x (s in Sig, |t| < r), let H be the union of the h_t, P that of the k_s.
 (S1) For t in T and all s in (-l,l) but a set of measure <= om r, and for s in Sig and all t in (-r,r) but a set of measure <= om r, there are s', t' with |s'-s|, |t'-t| <= om r and psi_{t'}phi_s x = phi_{s'}psi_t x.
 (S2) There is del > 0, which depends only on x and l, such that for every interval I in (-l,l) of length del the maps (s,t) -> phi_s psi_t x on I x T and (s,t) -> psi_t phi_s x on (I n Sig) x (-r,r) are injective and preserve the measure.
 (S3) k_s(t) is a point h_{t'}(s') of H with |s'-s|, |t'-t| <= om r for s in Sig and all t in (-r,r) but a set of measure <= om r; h_t(s) is a point k_{s'}(t') of P with the same bounds for t in T and all s in (-l,l) but a set of measure <= om r. mu(phi_{(0,1)}(P\H)) <= om r, mu(psi_{(0,1)}(H\P)) <= om r.
The same holds with the roles of phi and psi exchanged.
[Example: a compact Riemann surface with a holomorphic differential dW and an involution iota with iota^*dW = -dW, without the fixed points of iota and the zeros of dW; phi_s, psi_t are the flows with dW = ds, dW = i dt. In general M need not contain any open rectangle.]
M is *connected* if every measurable set that is invariant under phi, psi and iota (up to null sets) is a null set or has a null complement. X = M/iota.
**Planar.** (P): For almost every choice of finitely many points x_1,...,x_n in M and every l > 0 the images in X of the segments {phi_s x_i : |s| <= l}, {psi_t x_i : |t| <= l} meet only in finitely many inner points, always one phi-segment and one psi-segment; the graph that they form, with the cyclic order east, north, west, south of the four directions at each crossing, has genus 0 (V-E+F = 1+number of components).
**Absolute continuity.** All objects matter only up to null sets. A measurable map f from M into a Euclidean space is *absolutely continuous along phi with the derivative f_phi* if f_phi is integrable over every bounded piece of a.e. phi-orbit and f(phi_s x)-f(x) = int_0^s f_phi(phi_a x)da for a.e. (x,s) in M x R. The same for psi.
**Embedding.** S^2 is the unit sphere in R^3 with its length, its area dA and its complex structure i. An embedding of (M,iota) is a measurable map Z : M -> S^2 with Z o iota = Z and
 (E1) Z is absolutely continuous along phi and psi, and Z_psi = iZ_phi a.e.;
 (E2) int_M h(Z)|Z_phi|^2dmu <= 2 int_{S^2} h dA for all Borel functions h >= 0;
 (E3) mu{Z = z} = 0 for every z in S^2.

**Black boxes that may be used.**
(BB1) Every connected flat surface with a half-turn that satisfies (P) has an embedding.
(BB2) For every embedding Z: Z_phi is not 0 a.e.; Z is injective on X up to a null set; there is a set Z(M) in S^2 with int_M h(Z)|Z_phi|^2dmu = 2 int_{Z(M)}h dA for all Borel functions h >= 0.
(BB3) (windows) Let Z be an embedding, x_1 a typical point, Z(x_1) in C. There are numbers b_r -> 0 such that for every N, as r -> 0, (Z(phi_{rs}psi_{rt}x_1)-Z(x_1))/b_r -> s+it in measure on (-N,N)^2, and the derivative with respect to s tends to 1 in L^2 on the part of (-2N,2N)^2 where this quotient is smaller than N in absolute value; the same is true with psi_{rt}phi_{rs}x_1, the same b_r and the derivative with respect to t (limit i).
(BB4) The measurable Riemann mapping theorem.
You may also use the *proof* of (BB1) that you prefer. [In the text to be checked a special construction is used: for two typical points of M embeddings with zero and pole at these points.]

**Dirichlet functions.** For functions on X int_X f = (1/2)int_M f dmu. WW is the space of the real functions w on X (w o iota = w) that are absolutely continuous along phi and psi with w_phi, w_psi in L^2(M). A *holomorphic Dirichlet function* is a function g = a+ib with a, b in WW and g_psi = ig_phi. For v, w in WW put [v,w] = int_X(v_phi w_psi-v_psi w_phi). Two embeddings Z_1, Z_2 are *equivalent* if Z_2 = L o Z_1 a.e. with a Moebius map L.

**Theorem B2.** Let (M,iota) be a connected flat surface with a half-turn that satisfies (P). The following statements are equivalent.
(a) All embeddings of (M,iota) in S^2 are equivalent.
(b) [v,w] = 0 for all v, w in WW.
(c) Every holomorphic Dirichlet function on X is constant.
(d) For one embedding Z the set S^2\Z(M) has area 0, and WW = {W o Z : W in W^{1,2}(S^2)}.
If they hold, (d) is true for every embedding. If they do not hold, there are uncountably many embeddings no two of which are equivalent.
