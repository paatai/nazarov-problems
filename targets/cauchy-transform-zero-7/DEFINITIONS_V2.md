Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-7: definitions, version 2 (FINAL; agreed by both writers in NOTE_PLAN.md, 30 December 2026)
Everything as in targets/cauchy-transform-zero-5/DEFINITIONS.md (version 1, frozen), with these changes.
**Measures.** nu is a finite non-negative Borel measure on C, not 0, atoms and unbounded support allowed; m = nu(C). U(z) = int (log|z-w|-log^+|w|)dnu(w); U(z) <= m log(1+|z|).
**General comb of mass m:** measurable H : S -> [-oo,oo), J : S x S -> [-oo,oo), A = {H = -oo}, tau : S\A -> S\A.
(G1) a.e. on S\A: tau preserves length, tau(tau(v)) = v, tau(v) is not v, H(tau(v)) = H(v). No bound for J from above.
(G2) J(v,w) = J(w,v) >= H(v) a.e.; J(tau(v),w) = J(v,w) for a.e. v not in A, w in S; J(v,x) <= max(J(v,w),J(w,x)) a.e.
(G3) = (C3) for v, w not in A.  (G4) = (C4) for v not in A, w1, w2 in S.  (G5) = (C5).
(G6) for a.e. v in A the set {w : J(v,w) = -oo} has positive length. So A is, up to a null set, a disjoint union of at most countably many sets A_j of positive length, J = -oo exactly on the sets A_j x A_j. m_j := |A_j|/2pi.
(T): the old condition for a.e. v not in A. (T0): the old one, for all real u and a.e. v with H(v) < u; on A it holds by itself (points of density of A_j).
**Embedding:** Omega = {u > H(v)}; (E1), (E3) as before.
(E2) for a.e. u and every class C of level u: int_C|Z_u(u,v)|dv < oo, and Z(u,v2)-Z(u,v1) = i int_{[v1,v2] n C}Z_u(u,v)dv for a.e. v1, v2 in C. [Changed 04:21 PT: the integral is finite over every class, not over {H < u}. For combs of version 1 this is the same by (E3).]
(E4') e(v) = lim_{u -> H(v)}Z(u,v) exists for a.e. v; e(tau(v)) = e(v) for a.e. v not in A; for every j there is x_j with e = x_j a.e. on A_j.
(E5') there is a constant K with u <= m log(1+|Z(u,v)|)+K for a.e. (u,v) in Omega.
[If J <= B and A is empty, (E5') says the same as (E5), up to Z -> aZ+b, a rotation of S and a constant.]
**Equivalence.** (comb,Z) and (comb',Z') are equivalent if they differ by a rotation of S and one additive constant in H, J, u.
**System of lines of nu:** (H,Z) with (L1)-(L3) as before, but without (E5) in (L1), H = -oo allowed, and
(L4) (E2) holds for the function J(v,w) = J_U(e(v),e(w)). [(L4) fixes the cyclic order; (E5) did this before. Without it the lines are unique only up to a length preserving map of S.]
J_U(x,y) = inf{t : x, y lie in one component of {U < t}}; so J_U(x,x) = U(x), and -oo at an atom.
**The comb of nu.** nu *has the comb* (H,tau,J) if it has a system of lines (H,Z), and tau, J are measurable with J(v,w) = J_U(e(v),e(w)) a.e., and on S\A: tau preserves length, tau(v) is not v, e(tau(v)) = e(v). Combs and lines are determined at most up to equivalence.
**Balance.** An embedding is *balanced at the atom j* if int_{{v : |e(v)-x_j| > r}} dv/(x_j-e(v)) -> 0 as r -> 0.
The pair (comb,Z) is *balanced* if Z is balanced at every atom. This is the equation C(nu)(x_j) = 0 for nu = e_*(dv/2pi), if the points x_j are different.
