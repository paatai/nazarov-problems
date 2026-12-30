Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-5, Theorem B: statements for a blind reconstruction (setting, definitions and claims only)
## Setting
m > 0, S = R/2 pi m Z with length |.|, "a.e." with respect to length or product measure. For v not w in S [v,w] is the closed arc from v to w in the positive direction, |v-w| the distance. For four different points {v1,v2} *separates* w1 and w2 if exactly one of w1, w2 lies in [v1,v2]. For a finite positive measure nu on C: C(nu)(x) = lim_{e->0} int_{|x-w|>e} dnu(w)/(x-w), Cc nu(z) = int dnu(w)/(z-w), U(z) = int log|z-w|dnu(w) (compact support). nu is a *solution* if C(nu)(x) exists and is 0 for nu-a.e. x.
**Folded comb of mass m:** measurable maps H : S -> R, tau : S -> S, J : S x S -> R (finite a.e.) with
(C1) tau preserves length, tau(tau(v)) = v, tau(v) is not v, H(tau(v)) = H(v) a.e.; J <= B a.e. for a constant B;
(C2) J(v,w) = J(w,v) >= H(v), J(tau(v),w) = J(v,w) a.e.; J(v,x) <= max(J(v,w),J(w,x)) a.e.;
(C3) for a.e. (v,w) {v,tau(v)} does not separate w and tau(w);
(C4) for a.e. (v,w1,w2): if {v,tau(v)} separates w1 and w2, then J(v,w1) <= J(w1,w2);
(C5) for a.e. (v1,v2,w1,w2): if {v1,v2} separates w1 and w2, then J(v1,w1) <= max(J(v1,v2),J(w1,w2)).
**(T):** for a.e. v and every eps > 0 |{w : |w-v| < r, J(v,w) > H(v)+eps r}| = o(r) as r -> 0. **(T0):** for every u and a.e. v with H(v) < u |{w : |w-v| < r, J(v,w) >= u}| = o(r) as r -> 0.
**Classes.** For H(v) < u let C_u(v) = {w : J(v,w) < u}. Under (T0) {H < u} is, up to a null set, a union of at most countably many disjoint sets of this kind, of positive length.
**Embedding:** Omega = {(u,v) in R x S : u > H(v)}; a measurable Z : Omega -> C with
(E1) for a.e. v Z(.,v) is locally absolutely continuous on (H(v),oo), with derivative Z_u;
(E2) for a.e. u int_{H<u}|Z_u(u,v)|dv < oo, and Z(u,v2)-Z(u,v1) = i int_{[v1,v2] n C_u(v1)}Z_u(u,v)dv for a.e. (v1,v2) with J(v1,v2) < u;
(E3) int int_Omega phi(Z)|Z_u|^2 du dv <= int_C phi dA for all Borel functions phi >= 0;
(E4) e(v) = lim_{u -> H(v)}Z(u,v) (it exists for a.e. v) satisfies e(tau(v)) = e(v) a.e.;
(E5) Z(u,v)e^{-(u+iv)/m} -> 1 uniformly in v as u -> oo.
**The comb of a measure.** nu >= 0 finite, without atoms, compact support, m = nu(C) > 0, F = Cc nu, J_U(x,y) = inf{t : x, y lie in one component of {U < t}}. A *system of lines* of nu is a pair of measurable maps H : S -> R, Z : Omega -> C with
(L1) for a.e. v Z(.,v) is locally absolutely continuous, U(Z(u,v)) = u for all u > H(v), Z_u = 1/F(Z) for a.e. u, and (E5);
(L2) for a.e. v e(v) = lim_{u -> H(v)}Z(u,v) exists, U(e(v)) = H(v), and nu is the image of dv/2pi under e;
(L3) |F|^2dA is the image of du dv on Omega under Z.
nu *has the comb* (H,tau,J) if it has a system of lines (H,Z), and tau, J are measurable with tau(v) not v, e(tau(v)) = e(v), J(v,w) = J_U(e(v),e(w)) a.e., tau length preserving.
## May be used without proof
**[A1]** Let Z be an embedding of a comb with (T0), nu = e_*(dv/2pi), F = Cc nu. Then F(Z(W))Z_u(W) = 1 for a.e. W in Omega* = {Z_u is not 0}, and F = 0 a.e. off Z(Omega*). For a.e. v U(Z(u,v)) = c-|{u' in (u,c) : Z_u(u',v) is not 0}| >= u for all u >= H(v) (Z(H(v),v) := e(v)), c large.
**[A2]** If moreover Z_u is not 0 a.e. on Omega, then (L1)-(L3) hold and J(v,w) = J_U(e(v),e(w)) for a.e. (v,w).
**[G]** For a finite measure nu >= 0 let, for t > U(x), D_t(x) be the component of {U < t} that contains x, and h_t(x) the distance from x to its boundary. (S) at x: for every L >= 1 the part of the symmetric difference of D_t(x) and 2x-D_t(x) in the disc B(x,Lh_t(x)) has an area o(h_t(x)^2) as t decreases to U(x). *C(nu) = 0 at nu-a.e. point without mass if and only if (S) holds at nu-a.e. such point.*
**[Structure]** If nu >= 0 has no atoms and C(nu) = 0 nu-a.e., then nu = g H^1|_E with a countably rectifiable set E and g in L^1. The results in targets/cauchy-transform-zero-4/blind_statements.md on finite plane trees may also be used.
## Claims
**Theorem B.** Let (H,tau,J) be a folded comb of mass m.
**(B1)** If (T0) holds (in particular, if (T) holds), then the comb has an embedding, even one with Z = e^{(u+iv)/m}+O(e^{-u/m}) as u -> oo.
**(B2)** If (T) holds, then for every embedding Z of the comb nu = e_*(dv/2pi) is a positive solution without atoms, with compact support and mass m; nu has the comb (H,tau,J), and Z is its system of lines.
**Supplement.** For every embedding Z of a comb with (T0) (without (T)): (i) nu = e_*(dv/2pi) has no atoms; (ii) Z_u is not 0 a.e. on Omega; so nu has the comb (H,tau,J) by [A2].
[Not claimed: that the embedding is unique (it is not, in general); that (T) is necessary.]
