Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-7, constructor_B2: statements for a blind reconstruction (setting, definitions and claims only)
## Setting
S = R/2 pi m Z, m > 0, with length |.|; "a.e." with respect to length or product measure. For four different points {v1,v2} *separates* w1 and w2 if exactly one of them lies on the arc [v1,v2] (positive direction from v1 to v2). For a finite measure nu >= 0 on C, nu not 0 (atoms and unbounded support allowed): C(nu)(x) = lim_{r->0} C_r(nu)(x), C_r(nu)(x) = int_{|x-w|>r}dnu(w)/(x-w); F(z) = Cc nu(z) = int dnu(w)/(z-w); U(z) = int(log|z-w|-log^+|w|)dnu(w). nu is a *solution* if C(nu)(x) exists and is 0 for nu-a.e. x, atoms included.
**General comb of mass m:** measurable H : S -> [-oo,oo), J : S x S -> [-oo,oo), A = {H = -oo}, tau : S\A -> S\A with
(G1) a.e. on S\A: tau preserves length, tau(tau(v)) = v, tau(v) is not v, H(tau(v)) = H(v);
(G2) J(v,w) = J(w,v) >= H(v) a.e.; J(tau(v),w) = J(v,w) for a.e. v not in A, w in S; J(v,x) <= max(J(v,w),J(w,x)) a.e.;
(G3) for a.e. v, w not in A {v,tau(v)} does not separate w and tau(w);
(G4) for a.e. v not in A, w1, w2 in S: if {v,tau(v)} separates w1 and w2, then J(v,w1) <= J(w1,w2);
(G5) for a.e. (v1,v2,w1,w2): if {v1,v2} separates w1 and w2, then J(v1,w1) <= max(J(v1,v2),J(w1,w2));
(G6) for a.e. v in A |{w : J(v,w) = -oo}| > 0. So A is, up to a null set, a disjoint union of at most countably many sets A_j ("atoms") of positive length, J = -oo exactly on the A_j x A_j; m_j = |A_j|/2pi.
**(T):** for a.e. v not in A and every eps > 0 |{w : |w-v| < r, J(v,w) > H(v)+eps r}| = o(r) as r -> 0. **(T0):** for every real u and a.e. v with H(v) < u |{w : |w-v| < r, J(v,w) >= u}| = o(r). ((T) implies (T0).)
**Classes** of level u: the sets {w : J(v,w) < u}, H(v) < u; under (T0) at most countably many different ones, of positive length.
**Embedding:** measurable Z : Omega = {(u,v) in R x S : u > H(v)} -> C with
(E1) for a.e. v Z(.,v) is locally absolutely continuous on (H(v),oo), derivative Z_u;
(E2) for a.e. u and every class C of level u int_C|Z_u|dv < oo and Z(u,v2)-Z(u,v1) = i int_{[v1,v2] n C}Z_u(u,v)dv for a.e. v1, v2 in C;
(E3) int int_Omega phi(Z)|Z_u|^2 du dv <= int_C phi dA for all Borel functions phi >= 0;
(E4') e(v) = lim_{u -> H(v)}Z(u,v) exists for a.e. v; e(tau(v)) = e(v) for a.e. v not in A; e = x_j a.e. on A_j with a point x_j;
(E5') there is K with u <= m log(1+|Z(u,v)|)+K a.e. on Omega.
Z is *balanced at the atom j* if int_{|e(v)-x_j|>r}dv/(x_j-e(v)) -> 0 as r -> 0, and *balanced* if this holds for all j.
**Finite comb:** S is, up to finitely many points, a union of open intervals I_a, J is constant (possibly -oo) on every I_a x I_b, J = H on I_a x I_a, tau maps every I_a not in A onto another one by v -> const-v.
**Isolated atom:** A_j is a class of some real level h. Then q = e^{(u+il(v))/m_j}, l(v) the length of the part of A_j between a fixed point and v.
**Reduced energy:** E(s) = int int_{z not w}log|z-w|ds(z)ds(w). **Inner radius** of a simply connected domain Q at x: r(x,Q) = |f'(0)|, f a conformal map of the unit disc onto Q with f(0) = x.
## May be used without proof
**[V1]** Combs of version 1 are general combs with A empty and J <= B < oo. For them, with (T0): (i) an embedding exists, with Z = e^{(u+iv)/m}+O(e^{-u/m}) as u -> oo; (ii) for every embedding with Z e^{-(u+iv)/m} -> 1 uniformly as u -> oo, Z_u is not 0 a.e., and with U_1(z) = int log|z-w|dnu(w): U_1(Z(u,v)) = u for a.e. v and all u >= H(v), J(v,w) = inf{t : e(v), e(w) lie in one component of {U_1 < t}} a.e. (These are Theorem (B1) and the supplement in targets/cauchy-transform-zero-5/blind_statements_B.md, and [A1], [A2] there.)
**[L0]** Let s be a positive measure of mass m, U_s = int(log|.-w|-log^+|w|)ds(w). Every component of {U_s < u} is bounded and simply connected. For every R there is C = C(R,m) such that for |x| <= R, 0 < r <= 1, u < m log r-C the component of {U_s < u} that contains x lies in B(x,2r).
**[LB]** For every embedding of a general comb with (T0), a.e. v_0 and all u_1 > H(v_0), Z is bounded on {(u,v) : J(v_0,v) < u_1, u <= u_1}.
**[L2]** Let Z be an embedding of a general comb with (T0) for which Z_u is not 0 a.e. on Omega, nu = e_*(dv/2pi). There is a constant k_0 with U(Z(u,v)) = u+k_0 for a.e. v and all u > H(v), and U(e(v)) = H(v)+k_0 for a.e. v not in A; F(Z)Z_u = 1 a.e. on Omega; J(v,w)+k_0 = inf{t : e(v), e(w) lie in one component of {U < t}} a.e.; the points x_j are different.
**[LC]** In [L2] let C_u be the class of level u that contains A_j, D_u the component of {U < u+k_0} that contains x_j. For a.e. u (1/2pi)int_{C_u}dv/(Z(u,v)-x_j) = int_{C\D_u}dnu(w)/(x_j-w).
**[G]** For a finite nu >= 0 and t > U(x) let D_t(x) be the component of {U < t} that contains x, h_t(x) the distance from x to its boundary. (S) at x: for every L >= 1 the part of the symmetric difference of D_t(x) and 2x-D_t(x) in B(x,Lh_t(x)) has an area o(h_t(x)^2) as t decreases to U(x). C(nu) = 0 at nu-a.e. point without mass if and only if (S) holds at nu-a.e. such point.
## Claims
Let (H,tau,J) be a general comb of mass m with (T0), nu = e_*(dv/2pi) for an embedding Z.
**(B1')** The comb has an embedding. **(Lemma 13')** For every embedding Z_u is not 0 a.e. on Omega, and the atoms of nu are exactly the points x_j, with nu({x_j}) = m_j. **(B2')** If (T) holds, then for every embedding C(nu)(x) = 0 for nu-a.e. x that is no atom; so nu is a solution if and only if Z is balanced.
**Theorem E.** Let (T) hold and let x_j be an atom. (a) If int_{w not x_j}dnu(w)/|w-x_j| < oo, let c_j = int_{w not x_j}dnu(w)/(x_j-w); then C_r(nu)(x_j) -> c_j as r -> 0, (1/2pi)int_{C_u}dv/(Z(u,v)-x_j) -> c_j as u -> -oo (for a.e. u), and Z is balanced at j if and only if c_j = 0. (b) If the atom is isolated, then Z = x_j+a_jq+b_jq^2+..., a_j not 0, and c_j = -m_jb_j/a_j^2; so Z is balanced at j if and only if b_j = 0, and if and only if x_j is a critical point of r(.,Q), Q the component of {U < t} that contains x_j, t close to -oo. (c) In (b) let x be in Q, w_y the harmonic measure of Q at y, nu_x = nu-m_jdelta_{x_j}+m_jdelta_x+m_j(w_{x_j}-w_x). Then E(nu_x)-E(nu) = -m_j^2 log(r(x,Q)/r(x_j,Q)) (the difference is well defined, since nu has no other charge near cl Q). (d) For a finite comb F^2 = sum_j m_j^2/(z-x_j)^2+sum_j 2m_jc_j/(z-x_j)+sum_a r_a/(z-a) with finitely many points a, r_a not 0, and for every smooth h : C -> C with compact support d/ds E((id+sh)_*nu) = Re[sum_j 2m_jc_jh(x_j)+sum_a r_ah(a)] at s = 0.
**Theorem F.** (a) A finite comb with (T0) has exactly one embedding up to z -> az+b. (b) If an isolated A_j is, up to a null set, an arc of S and |S\A_j| > 0, then no embedding is balanced at j. (c) For every finite comb with at least one atom and every d > 0 there is a finite comb with the same number of atoms that differs from it only on a set of length < d in S (H, tau) and on a set of measure < d in S x S (J), and whose embedding is balanced. (d) If the atom j is isolated and Z' = f o Z is another embedding, f holomorphic near x_j, then c_j' = (c_j-m_jf''(x_j)/(2f'(x_j)))/f'(x_j). (e) For every general comb with (T0) there are balanced finite combs with arctan H_n -> arctan H, arctan J_n -> arctan J in measure and tau_n -> tau in measure on S\A.
[Not claimed: a criterion for a general comb with atoms that decides without an embedding whether a balanced embedding exists.]
