Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-9, Theorem B1: statement for a blind reconstruction (definitions and statement only)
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

**Theorem B1.** Every connected flat surface with a half-turn that satisfies (P) has an embedding.
