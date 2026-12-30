Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-5: definitions for Theorems A, B, C (version 1, 30 December 2026)

**Notation.** m > 0, S = R/2 pi m Z with length |.|, "a.e." on S, S x S, ... means with respect to length (product measure). For v, w in S, v not w, [v,w] is the closed arc from v to w in the positive direction. For four different points {v1,v2} *separates* w1 and w2 if exactly one of w1, w2 lies in [v1,v2]. |v-w| is the distance on S.

**Folded comb.** A folded comb of mass m is a triple (H,tau,J) of measurable maps H : S -> R, tau : S -> S, J : S x S -> R (finite a.e.) such that
- (C1) tau preserves length, tau(tau(v)) = v and tau(v) is not v for a.e. v; H(tau(v)) = H(v) a.e.; J <= B a.e. for a constant B;
- (C2) for a.e. v, w: J(v,w) = J(w,v) >= H(v) and J(tau(v),w) = J(v,w); for a.e. (v,w,x): J(v,x) <= max(J(v,w),J(w,x));
- (C3) for a.e. (v,w): {v,tau(v)} does not separate w and tau(w);
- (C4) for a.e. (v,w1,w2): if {v,tau(v)} separates w1 and w2, then J(v,w1) <= J(w1,w2);
- (C5) for a.e. (v1,v2,w1,w2): if {v1,v2} separates w1 and w2, then J(v1,w1) <= max(J(v1,v2),J(w1,w2)).

*Meaning:* v is a line of steepest descent from oo, H(v) the level of its end, tau(v) the other line with the same end, J(v,w) the level at which the ends of v and w are connected ("merging level"). Combs that agree a.e. are identified. Combs are *equivalent* if they differ by a rotation of S and by one additive constant (added to H and J).

**Condition (T).** For a.e. v in S and every eps > 0:  |{w in S : |w-v| < r, J(v,w) > H(v)+eps r}| = o(r) as r -> 0.

**Classes.** For a.e. v with H(v) < u let C_u(v) = {w : J(v,w) < u}. By (C2) two such sets are equal or disjoint up to null sets, and H < u a.e. on C_u(v). If (T) holds [it is enough that |{|w-v|<r, J(v,w) >= u}| = o(r) for a.e. v with H(v) < u; call this (T0)], they have positive length; so {H < u} is, up to a null set, a union of at most countably many disjoint classes, and a.e. v is a point of density of its class.

**Embedding.** Omega = {(u,v) in R x S : u > H(v)}. An embedding of (H,tau,J) is a measurable map Z : Omega -> C with
- (E1) for a.e. v the function Z(.,v) is locally absolutely continuous on (H(v),oo);
- (E2) for a.e. u: int_{H<u}|Z_u(u,v)|dv < oo, and for a.e. (v1,v2) with J(v1,v2) < u:  Z(u,v2)-Z(u,v1) = i int_{[v1,v2] n C_u(v1)} Z_u(u,v)dv   (Z_u is the derivative with respect to u);
- (E3) int int_Omega phi(Z)|Z_u|^2 du dv <= int_C phi dA for all Borel functions phi >= 0;
- (E5) Z(u,v)e^{-(u+iv)/m} -> 1 uniformly in v as u -> oo;
- (E4) e(v) := lim_{u -> H(v)} Z(u,v), which exists for a.e. v by (E1), (E3), (E5), satisfies e(tau(v)) = e(v) for a.e. v.

**The comb of a measure.** Let nu be a finite positive measure on C without atoms, with compact support, m = nu(C) > 0, U(z) = int log|z-w|dnu(w), F = Cc nu; so grad U = conj(F). For x, y in C let J_U(x,y) = inf{t : x and y lie in one component of the open set {U < t}}. A *system of lines* of nu is a pair of measurable maps H : S -> R, Z : Omega -> C with
- (L1) for a.e. v: Z(.,v) is locally absolutely continuous on (H(v),oo), U(Z(u,v)) = u for all u > H(v), Z_u = 1/F(Z) for a.e. u (this is grad U/|grad U|^2: a curve of steepest ascent), and (E5);
- (L2) for a.e. v e(v) = lim_{u -> H(v)}Z(u,v) exists, U(e(v)) = H(v), and nu is the image of dv/2pi under e;
- (L3) |F|^2dA is the image of du dv on Omega under Z.
nu *has the comb* (H,tau,J) if it has a system of lines and tau, J are measurable maps with tau(v) not v, e(tau(v)) = e(v), J(v,w) = J_U(e(v),e(w)) a.e., tau length preserving.

**Theorem A.** Let nu be a positive solution (C(nu) = 0 nu-a.e.) without atoms, not 0, with compact support. Then nu has exactly one system of lines and exactly one comb (up to null sets); the comb satisfies (T), and Z is an embedding of it.

**Theorem B.** Let (H,tau,J) be a comb with (T). (B1) It has an embedding. (B2) For every embedding Z the measure nu = e_*(dv/2pi) is a positive solution without atoms and with compact support, it has the comb (H,tau,J), and Z is its system of lines.

**Theorem C.** (C-a) nu -> (comb, Z) is a bijection between the solutions as in Theorem A and the pairs (comb with (T), embedding); z -> az+b corresponds to a rotation of S, a constant added to H and J, and Z -> aZ+b. (C-b) If supp nu lies on a compact connected set of finite length, then every solution with an equivalent comb is the image of nu under some z -> az+b. (C-c) In general not (Theorem 3 of target -6 in these words: H = 0, J = 0, tau = the reflections of the complementary intervals of a closed set of length 0 and positive capacity).

**Lemmas for both texts (full proofs in constructor_A.md, Section 1; B may quote them).** Let Z be an embedding of a comb with (T0), nu = e_*(dv/2pi).
*Lemma 1.* F = Cc nu satisfies F(Z(W))Z_u(W) = 1 for a.e. W in Omega* = {Z_u is not 0}, and F = 0 a.e. off Z(Omega*). For a.e. v U(Z(u,v)) = c-|{u' in (u,c) : Z_u(u',v) is not 0}| >= u for all u >= H(v) (Z(H(v),v) := e(v)), c large.
*Lemma 2.* If Z_u is not 0 a.e. on Omega, then (L1)-(L3) hold and J(v,w) = J_U(e(v),e(w)) for a.e. (v,w).
(So for (B2) one has to show: Z_u is not 0 a.e., and C(nu) = 0 nu-a.e.; this is the blow-up.)
*Lemma 3 (uniqueness of lines).* If Z is an embedding of a comb and Lemma 2 applies, every system of lines of nu agrees with Z a.e.
