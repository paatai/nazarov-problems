Curated by Paata Ivanisvili

# N054, blind reconstruction of Theorem C (a), (b), (c) and the Corollary (statements file n054_5C_blind_statements.md, md5 59ba4a2ab60ca040cf9b2aada825841f)

Started 30 December 2026, 03:55 PST; all proofs written out by 30 December 2026, 04:16 PST.

## 0. What was read

- The statements file n054_5C_blind_statements.md (complete).
- The statement of Theorem 3 (only this paragraph, extracted by a script) in n054_6A_blind_statements.md. It is not used in the proofs; the example in Section 7 is constructed and proved directly.
- Of the sheet problems/N054-*/problem.tex only the section titles and a list of line numbers of a few key words; its text was NOT read, in order to keep the reconstruction blind. No paper of the repository on this problem and no other n054 file was opened.
- Literature: abstract and introduction of Mattila and Melnikov, Proc. AMS 120 (1994); the other quoted theorems are textbook results.

## 1. Verdicts

- **(a): PROVED** (Section 3).
- **(b): PROVED** (Section 8).
- **(c): PROVED** (Sections 4-7), including the last sentence, with the explicit example f(z) = z+1/z.
- **Corollary: PROVED** (Section 9).

Level 1 (no "level 2 request" was sent). Used without proof, as allowed: Theorem A, Theorem B, the blow-up statement (only for Lemma 3).

Main idea: for two solutions with the same comb, integration by parts along lines and level curves gives the identity f Cc(nu_1) = m + Cc(f nu_1) a.e. in C, and the same for f^2 (Section 6). (c) follows at once. For (b), the jump relations of the Cauchy integral on a continuum of finite length, applied to nu_1, f nu_1, f^2 nu_1, show that f has equal boundary values from both sides; so f is entire and f(z) = z+b.

## 2. Conventions

dA = area, H^1 = length, Cc mu(z) = int dmu(w)/(z-w), dbar = (d_x + i d_y)/2, d = (d_x - i d_y)/2, B(x,r) = disc. "a.e." on S, Omega, C refers to dv, du dv, dA. m, M = 2 pi m, S = R/MZ are fixed. Combs, Z and e are identified if they agree a.e.; all maps are taken Borel. F(z) = m/z + O(|z|^{-2}), U(z) = m log|z| + O(1/|z|) for z -> oo; F is in L^1_loc(dA), dbar F = pi nu in the sense of distributions.

**(2.1)** For a solution nu let R(nu) = {z : int dnu(w)/|z-w| < oo, F(z) not 0}. At z in R(nu) the principal value is F(z), so nu(R(nu)) = 0; and {F not 0} \ R(nu) has area 0.

**(2.2)** (L3) says int Phi |F|^2 dA = iint_Omega Phi(Z) du dv for Borel Phi >= 0. With Phi = 1 off R(nu): Z(u,v) in R(nu) for a.e. (u,v). So Z_u = 1/F(Z) is finite and not 0 a.e. in Omega.

## 3. Part (a)

By Theorem A a solution nu determines its system of lines (H,Z) and its comb (H,tau,J); the comb is a folded comb with (T) and Z is an embedding of it. So nu -> (comb,Z) is a well defined map into the set of pairs. *Injective:* nu = e_*(dv/2pi) by (L2), and e is determined by Z and H. *Surjective:* let (H,tau,J) be a folded comb with (T) and Z an embedding of it. By Theorem B nu = e_*(dv/2pi) is a solution with this comb and with the system of lines (H,Z). So the pair is the image of nu, and the inverse map is nu = e_*(dv/2pi).

*Affine images.* Let T(z) = az+b, a = |a|e^{i alpha}, nu' = T_*nu, l = m log|a|. Since |T(x)-T(w)| = |a||x-w|, the truncated integrals satisfy int_{|T(x)-w'|>|a|e} dnu'(w')/(T(x)-w') = a^{-1} int_{|x-w|>e} dnu(w)/(x-w); so nu' is a solution. Moreover F'(T(z)) = F(z)/a, U'(T(z)) = U(z)+l. Define H', Z' by the formulas of the theorem; then e'(v+m alpha) = T(e(v)). Put u' = u+l, v' = v+m alpha.
(L1): U'(Z'(u',v')) = U(Z(u,v))+l = u'; Z'_{u'} = a Z_u = a/F(Z) = 1/F'(Z'); e^{-(u'+iv')/m} = e^{-(u+iv)/m}/a, so Z'(u',v') e^{-(u'+iv')/m} = (Z(u,v)+b/a) e^{-(u+iv)/m} -> 1 uniformly. (L2): U'(e'(v')) = H(v)+l = H'(v') and e'_*(dv/2pi) = T_*e_*(dv/2pi) = nu'. (L3): |F'|^2 dA is the image of |F|^2 dA under T, since |F'(T)|^2 = |F|^2/|a|^2 and T multiplies areas by |a|^2.
So (H',Z') is the system of lines of nu'. tau' preserves length, tau'(v') is not v', e'(tau'(v')) = T(e(tau(v))) = T(e(v)) = e'(v'). As {U' < t+l} = T({U < t}), J_{U'}(e'(v'),e'(w')) = J_U(e(v),e(w))+l = J'(v',w'). By the uniqueness in Theorem A, (H',tau',J') is the comb of nu'. **(a) is proved.**

## 4. Level curves; Z is injective, e is two-to-one

Let (H,tau,J) be a folded comb with (T) and Z an embedding of it. By Theorem B Z belongs to the system of lines of the solution nu = e_*(dv/2pi), so (2.1), (2.2) hold. Put K(u,v) = {w in S : J(v,w) < u}.

**Lemma 1 (level curves).** For every u the set {H < u} is, up to a null set, the disjoint union of countably many sets K_j = K_j(u) of positive measure with J(v,w) < u for a.e. (v,w) in K_j x K_j and K(u,v) = K_j (up to a null set) for a.e. v in K_j. They depend only on J and H. For a.e. u and every j there is an absolutely continuous function G_j = G_j(u,.) : S -> C with G_j(v) = Z(u,v) for a.e. v in K_j and G_j' = i 1_{K_j} Z_u(u,.) a.e. on S.

Proof. For a.e. v we have: (i) |(v-r,v+r) \ K(u,v)| = o(r) for all u > H(v), by (T); (ii) for a.e. w and all u > J(v,w): K(u,v) = K(u,w) up to a null set, by the ultrametric inequality and the symmetry in (C2); also K(u,v) is contained in {H < u} up to a null set. Let S_1 be the set of these v and fix u. If v, v' in S_1 n {H < u} and |K(u,v) n K(u,v')| > 0, then by (ii) with a generic w in the intersection K(u,v) = K(u,w) = K(u,v') up to null sets. So the sets K(u,v), v in S_1 n {H < u}, are pairwise equal or disjoint up to null sets, and have positive measure by (i). Hence there are only countably many different ones; call them K_j. If X = {H < u} \ U K_j had positive measure, take a density point v in X n S_1 of X; by (i) |K(u,v) n X| > 0, but K(u,v) is one of the K_j. Contradiction.
For a.e. u, (E2) holds for a.e. pair. So for a.e. o in K_j and a.e. v in K_j we have Z(u,v)-Z(u,o) = i int_{[o,v] n K_j} Z_u dw and Z(u,o)-Z(u,v) = i int_{[v,o] n K_j} Z_u dw. Adding these, int_{K_j} Z_u dw = 0. So G_j(v) := Z(u,o) + i int_{[o,v] n K_j} Z_u dw is an absolutely continuous function on the *closed* curve S. []

**Lemma 2.** There is a null set N' in Omega such that Z is injective on Omega \ N' and Z(Omega \ N') is contained in R(nu).

Proof. By (E1) Z has a.e. the partial derivative Z_u. By Lemma 1, for a.e. u, Z(u,.) has at a.e. v in {H < u} the approximate derivative i Z_u(u,v) (density points of K_j at which G_j is differentiable). A measurable function whose approximate partial derivatives exist a.e. is approximately differentiable a.e., and Omega is, up to a null set N_1, a countable union of measurable sets on which Z is Lipschitz (Federer, Geometric Measure Theory, 3.1.4, 3.1.8). As |det(Z_u, iZ_u)| = |Z_u|^2, the area formula (3.2.3) gives iint_{Z in B, not in N_1} |Z_u|^2 du dv = int_B n(z) dA(z) for Borel B, n(z) = number of points of Z^{-1}(z) \ N_1. By (E3) n <= 1 a.e. So {n >= 2} is a null set, hence Z_u = 0 a.e. on Z^{-1}({n >= 2}) \ N_1, and by (2.2) this set is a null set. Add it and {Z not in R(nu)} to N_1. []

**Lemma 3 (e is two-to-one).** There is a set S_0 in S of full measure, tau(S_0) = S_0, such that for v, w in S_0: e(v) = e(w) if and only if w in {v, tau(v)}.

Proof. Let S_0 be a tau-invariant set of full measure on which tau is an involution without fixed points, e(tau(v)) = e(v), and at whose points the blow-up statement holds. Let v_0 in S_0, x = e(v_0), Q = (0,2) x (-2,2), and let zeta_r^+, zeta_r^- be the two maps of the blow-up statement, without the points that come from N'. There are measurable sets A_r^+, A_r^- in Q with |Q \ A_r^+| + |Q \ A_r^-| = o(1) such that zeta_r^+(x+iy) = x+iy+o(1) uniformly on A_r^+, zeta_r^-(x+iy) = -x+iy+o(1) uniformly on A_r^-, and d_x zeta_r^+ - 1, d_x zeta_r^- + 1 have norm o(1) in L^2(A_r^+), L^2(A_r^-). By the area formula in the proof of Lemma 2 and the injectivity of Z, area(zeta_r^+(A)) = int_A |d_x zeta_r^+|^2 dxdy for measurable A in Q, and the same for zeta_r^-. So for D^+ = B(0,1) n {Re > 0} the image under zeta_r^+ of A_r^+ n D^+ has area int_{A_r^+ n D^+} |d_x zeta_r^+|^2 = |D^+| + o(1), and it lies in the o(1)-neighbourhood of D^+. So it covers D^+ up to a set of area o(1). In the same way zeta_r^- covers the left half of B(0,1). Hence
(4.1) Z({(u,v) in Omega \ N' : |v-v_0| < 2r or |v-tau(v_0)| < 2r}) covers B(x,|b_r|) up to a set of area o(|b_r|^2).
Take r in the sequence r_k = 2^{-k} r_0. As b_{r_k} is not 0, b_{r_k} -> 0 and b_{r_{k+1}}/b_{r_k} -> 1/2, for every small rho there is a k = k(rho) with rho <= |b_{r_k}| <= 3 rho, and k(rho) -> oo for rho -> 0. So for every small rho the images under Z of thin strips around v_0 and tau(v_0) cover B(x,rho) up to o(rho^2).
Suppose v_1 in S_0, e(v_1) = x, v_1 not in {v_0,tau(v_0)}. Then the four points v_0, tau(v_0), v_1, tau(v_1) satisfy {v_0,tau(v_0)} n {v_1,tau(v_1)} = empty. For small rho the strips around v_1, tau(v_1) are disjoint from the strips around v_0, tau(v_0), and both pairs of strips cover B(x,rho) up to o(rho^2). This contradicts the injectivity of Z on Omega \ N'. []

## 5. The map f of part (c)

Let nu_1, nu_2 be solutions with the same comb (H,tau,J); Z_i, e_i, F_i, U_i as in the statement. By Theorem A Z_1, Z_2 are embeddings of the same comb. Take N' and S_0 for both at the same time; by (2.1) we may also assume e_i(S_0) n R(nu_i) = empty. Define
 f(Z_1(u,v)) = Z_2(u,v) for (u,v) in Omega \ N', f(e_1(v)) = e_2(v) for v in S_0.
This is well defined: Z_1 is injective on Omega \ N'; e_1(v) = e_1(w) implies w in {v,tau(v)} (Lemma 3), so e_2(v) = e_2(w); and Z_1(Omega \ N') in R(nu_1) is disjoint from e_1(S_0). By the same facts for nu_2, f is injective.

*First statements of (c).* By (2.2) and (L3) the set {F_1 not 0} \ Z_1(Omega \ N') has area 0, and nu_1(C \ e_1(S_0)) = 0. So f is defined and injective a.e. on {F_1 not 0} and nu_1-a.e., Z_2 = f o Z_1 and e_2 = f o e_1 a.e. Hence f_*nu_1 = f_*(e_1)_*(dv/2pi) = (e_2)_*(dv/2pi) = nu_2, and U_2(f(Z_1(u,v))) = u = U_1(Z_1(u,v)), U_2(f(e_1(v))) = H(v) = U_1(e_1(v)), that is U_2 o f = U_1.

**(5.1)** *f is bounded on bounded sets, and f(z)/z -> 1 for z -> oo (z in the domain of f).* By (L1) Z_i(u,v)e^{-(u+iv)/m} -> 1 uniformly, so Z_2/Z_1 -> 1 uniformly for u -> oo. If |z| < R and z = Z_1(u,v), then u <= u_0(R), so U_2(f(z)) = u <= u_0(R), and {U_2 <= u_0(R)} is bounded; if z = e_1(v), then U_2(f(z)) = H(v) <= sup H. If z = Z_1(u,v) -> oo, then u = U_1(z) -> oo, so f(z)/z = Z_2/Z_1 -> 1.

## 6. The main identity

**Proposition 4.** Let h be a polynomial. Then, in the sense of distributions on C,
(6.1) dbar( h(f) F_1 ) = pi h(f) nu_1 (h(f)F_1 := 0 where F_1 = 0).
Consequently, a.e. in C, with some constants alpha, beta,
(6.2) f F_1 = m + Cc(f nu_1), (6.3) f^2 F_1 = alpha + beta z + Cc(f^2 nu_1).

For f(z) = z this is dbar(h F_1) = pi h nu_1, which is trivial. The point is that it holds for *every* f that comes from two solutions with the same comb, although f need not be holomorphic across supp nu_1 in any obvious sense.

Proof of (6.1). Let phi in C_c^inf(C), Y = h(Z_2) = h(f)(Z_1), psi = phi(Z_1), functions on Omega. On {psi not 0} Z_1 and, by (5.1), Z_2 and Y are bounded. For a.e. (u,v) put
psi_u = d phi(Z_1) Z_{1,u} + dbar phi(Z_1) conj(Z_{1,u}), psi_v := i d phi(Z_1) Z_{1,u} - i dbar phi(Z_1) conj(Z_{1,u}), Y_u = h'(Z_2) Z_{2,u}.
psi_u and Y_u are the derivatives of psi, Y along a.e. line v = const. Since 1/conj(F_1(Z_1)) = conj(Z_{1,u}), (2.2) with Phi = h(f) dbar phi/conj(F_1) gives
(6.4) I := int_C h(f) F_1 dbar phi dA = iint_Omega Y dbar phi(Z_1) conj(Z_{1,u}) du dv = (1/2) iint_Omega Y (psi_u + i psi_v) du dv.
Both terms converge absolutely: iint |Y| |(grad phi)(Z_1)| |Z_{1,u}| du dv = int |h(f)| |grad phi| |F_1| dA < oo.

*Cut-off.* Let chi_n(u) = 0 for u <= -2n, = 1 for u >= -n, linear between. Let I_n be (1/2) iint Y chi_n (psi_u + i psi_v). By dominated convergence I_n -> I. On supp phi we have U_1 <= c_phi, so chi_n psi is not 0 only for -2n < u <= c_phi, a set of finite measure in Omega. There |Z_2| <= R', so by (E3) for Z_2, iint chi_n |Y_u psi| <= C (2n+c_phi)^{1/2} M^{1/2} (iint_{|Z_2| <= R'} |Z_{2,u}|^2)^{1/2} <= C_n (pi R'^2)^{1/2} < oo.
*Lines.* For a.e. v the functions Y(.,v), psi(.,v) are locally absolutely continuous on (H(v),oo) with the limits h(e_2(v)), phi(e_1(v)) at H(v), psi(u,v) = 0 for large u, and Y chi_n psi_u, chi_n Y_u psi are integrable on (H(v),oo). So
int_{H(v)}^oo Y chi_n psi_u du = -h(e_2(v)) phi(e_1(v)) chi_n(H(v)) - int chi_n Y_u psi du - int Y chi_n' psi du.
*Level curves.* For a.e. u apply Lemma 1 to Z_1 and to Z_2; the sets K_j are the same, because the combs are the same. Let G_j^1, G_j^2 be the functions of Lemma 1. On K_j, a.e., Y = h(G_j^2), psi = phi(G_j^1), (h(G_j^2))' = i Y_u, (phi(G_j^1))' = psi_v; off K_j these derivatives are 0 a.e. Integration by parts on the closed curve S gives
int_{K_j} Y psi_v dv = int_S h(G_j^2) (phi(G_j^1))' dv = - int_S (h(G_j^2))' phi(G_j^1) dv = -i int_{K_j} Y_u psi dv.
Sum over j (absolutely convergent for a.e. u with chi_n(u) > 0, by Fubini) and integrate over u: iint Y chi_n psi_v = -i iint chi_n Y_u psi.
*Sum.* The terms with Y_u psi cancel: i(-i) = 1. So
I_n = -(1/2) int_S h(e_2) phi(e_1) chi_n(H) dv - (1/2) iint Y chi_n' psi du dv.
The last integral is <= C n^{-1} |{(u,v) in Omega : -2n < u < -n}| <= C |{v : H(v) < -n}| -> 0, because H is real valued. Hence
I = -(1/2) int_S h(e_2(v)) phi(e_1(v)) dv = -pi int h(f) phi dnu_1.
This is (6.1). []

*Proof of (6.2), (6.3).* dbar Cc(h(f)nu_1) = pi h(f)nu_1 as well (f is bounded nu_1-a.e.). So E_h := h(f)F_1 - Cc(h(f)nu_1), which is in L^1_loc, is a.e. equal to an entire function (Weyl's lemma). For z -> oo F_1(z) = m/z + O(|z|^{-2}), Cc(h(f)nu_1)(z) -> 0 and f(z)/z -> 1 by (5.1). For h(z) = z this gives E_h -> m, so E_h = m. For h(z) = z^2 it gives E_h = O(|z|), so E_h is a polynomial of degree <= 1. []

## 7. The rest of (c)

**(7.1) f is holomorphic on the components.** Let G be a component of C \ supp nu_1 on which U_1 is not constant. In G the functions F_1 = 2 d U_1 and Cc(f nu_1) are holomorphic and F_1 is not identically 0. By (6.2) f = (m + Cc(f nu_1))/F_1 a.e. in G. The right side is meromorphic in G and by (5.1) bounded a.e. near every point, so it has no poles: f agrees a.e. in G with a holomorphic function g. *g is injective:* f is injective on a set of full measure in G, so g is not constant. If g(z_1) = g(z_2), z_1 not z_2, take disjoint discs D_1, D_2 in G around z_1, z_2; W = g(D_1) n g(D_2) is open and not empty. The exceptional null set of G has a null image under g, so for a.e. w in W there are z in D_1, z' in D_2 with g(z) = g(z') = w, both in the set where f = g and f is injective. Contradiction. In the same way: *the holomorphic versions of f on different components have disjoint images.*

**(7.2) Near oo.** For large R the set {|z| > R} lies in one component of C \ supp nu_1, and U_1 is not constant there. So f is holomorphic in {|z| > R}, f(z)/z -> 1, hence f(z) = z + b_0 + O(1/|z|) = z + O(1).

**(7.3) An example with f(z) = z + 1/z.** (I give a direct proof; the example has the form described in Theorem 3(a) of target -6, but nothing from there is used.)

*The surface X.* Let E be a Cantor set in the unit circle, of length 0 and of positive logarithmic capacity, e.g. the image of the ternary Cantor set under x -> e^{2 pi i x}. Let I_k = {e^{i(m_k+s)} : |s| < L_k/2} be the components of (unit circle) \ E; so sum L_k = 2 pi. Let D_oo = {1 < |b| <= oo} and let X be D_oo u U I_k, where e^{i(m_k+s)} and e^{i(m_k-s)} are identified. Near I_k use the chart w = (log b - i m_k)^2: the map zeta -> zeta^2 is a bijection of V_k = {zeta = rho+is : 0 <= rho < 1, |s| < L_k/2} with is ~ -is onto an open neighbourhood W_k of the slit (-L_k^2/4,0], and W_k is star-shaped with respect to 0. So X is a Riemann surface. (X is Hausdorff: the arcs I_k are open and pairwise disjoint.) *X is simply connected:* X is the union of the increasing open sets X_n = D_oo u I_1 u ... u I_n; X_n = X_{n-1} u W_n, where W_n is simply connected and X_{n-1} n W_n (the image of {0 < rho < 1, |s| < L_n/2}) is connected; use van Kampen's theorem. X is not compact: points b_j in D_oo with b_j -> b in E have no limit point in X.
*X is not conformally equivalent to C.* Otherwise there would be for every delta > 0 a continuous function p with compact support in X, p = 1 on {|b| >= 2}, 0 <= p <= 1, with Dirichlet integral < delta (logarithmic cut-off in C). As supp p is compact in X, p = 0 on D_oo near E. The function 1-p(b) for 1 <= |b| <= 2, continued by reflection b -> 1/conj(b) to 1/2 <= |b| <= 1, is continuous, 0 for |b| = 2 and |b| = 1/2, 1 in a neighbourhood of E, and has Dirichlet integral < 2 delta. For delta -> 0 this gives capacity 0 for E, a contradiction. So by the uniformization theorem X is conformally equivalent to the unit disc, and also to every simply connected domain in the sphere whose complement is a continuum.

*The solution nu_N.* Let N in C be a continuum (more than one point) with C \ N connected, and let f_N : X -> (C u {oo}) \ N be conformal with f_N(oo) = oo, f_N(b) = cb + O(1) at oo, c > 0. Put kappa = log c. On X the function u = log|b| (u = 0 on the slits) is continuous with values in [0,oo]. Let u_N = u o f_N^{-1} on C \ N, u_N = 0 on N. For z -> bd N the points f_N^{-1}(z) leave the compact sets {u >= delta} of X, so u_N is continuous on C. In C \ N it is subharmonic: it is harmonic off the slits, and near a point of a slit that is not its tip there is a conformal coordinate zeta (a branch of w^{1/2}) in which the slit is {Re zeta = 0} and u_N = |Re zeta|; at the points where u_N = 0 the submean inequality is trivial. So u_N is subharmonic in C. Let nu_N = (1/2 pi) Laplace(u_N) >= 0. Since u_N(z) = log|z| - kappa + o(1) at oo, nu_N(C) = 1. On the slit gamma_k = f_N(I_k) (without the tip) nu_N = (1/pi)|d zeta|, that is ds/pi for 0 < s < L_k/2, so nu_N(gamma_k) >= L_k/(2 pi). The sum of these numbers is 1. Hence nu_N lives on the slits, has no atoms (none at the tips and none on N), nu_N(N) = 0. It has compact support. U_{nu_N} - u_N is harmonic in C and tends to kappa at oo, so U_{nu_N} = u_N + kappa.
*nu_N is a solution:* near a point x of gamma_k that is not the tip, nu_N has a real analytic density on an analytic arc, F = 2 d U_{nu_N} = +- zeta'(z) on the two sides, and the principal value at x is the mean value of the two one-sided limits, so it is 0.
*Its comb.* m = 1, S = R/2 pi Z. Put H(v) = kappa, Z(u,v) = f_N(e^{u-kappa+iv}) for u > kappa. Then U_{nu_N}(Z(u,v)) = u, Z_u = dz/d(log b) = 1/F(Z), Z e^{-(u+iv)} -> c e^{-kappa} = 1 uniformly: (L1). For e^{iv} in I_k, e(v) = f_N([e^{iv}]) in gamma_k; each half of I_k is mapped onto gamma_k with ds/2 pi, so nu_N = e_*(dv/2 pi): (L2). Z is a conformal bijection of Omega onto C \ (N u slits), and F = 0 a.e. on N (U_{nu_N} is constant there): (L3). tau(v) = 2m_k - v for e^{iv} in I_k. For t > kappa the set {U_{nu_N} < t} is the complement of the closed Jordan domain f_N({|b| >= e^{t-kappa}}) around oo, so it is connected; for t <= kappa it is empty. So J = kappa. *The comb (kappa, tau, kappa) of nu_N depends on N only through c.*

*Conclusion.* Let N_1 = {|z| <= 1}, f_1 = f_{N_1}, f(z) = z+1/z, N_2 = [-2,2]. f maps {|z| > 1} conformally onto C \ N_2, so f_{N_2} = f o f_1, with the same c. The solutions nu_1 = nu_{N_1}, nu_2 = nu_{N_2} have the same comb, Z_2 = f o Z_1, e_2 = f o e_1. So the map of part (c) is f(z) = z+1/z on {|z| > 1} off the slits, which is not of the form z+b. **(c) is proved.**

*Test of (6.2) in this example.* For |z| < 1 we have F_1 = 0; so int dnu_1(w)/w = 0, and with 1/(w(z-w)) = (1/z)(1/w + 1/(z-w)) one finds Cc(f nu_1) = zF_1 - 1 + F_1/z for |z| > 1 and = -1 for |z| < 1. This is (6.2).

## 8. Part (b)

Let K be a compact connected set, H^1(K) < oo, not a point. For a unit vector t and x in C let H^+(x) = {zeta : Im(zeta conj t) > 0}, H^-(x) = -H^+(x). (t = t(x) below.)

**(8.1) Tangents.** For H^1-a.e. x in K there is a unit vector t(x) such that for every theta > 0 there is rho > 0 with K n B(x,rho) contained in the double sector {x + s t(x) e^{i beta} : s real, |beta| <= theta}. Proof: H^1-a.e. x has a tangent in the measure sense, r^{-1}H^1((K n B(x,r)) \ double sector) -> 0 for every theta (Falconer, The Geometry of Fractal Sets, Cor. 3.15). If there were y_j in K, y_j -> x, outside the double sector of opening 2 theta, then, K being connected and larger than B(y_j,c|y_j-x|), H^1(K n B(y_j,c|y_j-x|)) >= c|y_j-x|, and this disc lies outside the double sector of opening theta if c = c(theta) is small; a contradiction. So for every compact Q in H^+(x) u H^-(x) we have x + rQ in C \ K for small r > 0.

**Lemma 5 (boundary values).** Let nu >= 0 be a finite measure on K, k a bounded Borel function, mu = k nu. For H^1-a.e. x in K the finite limits d(x) = lim nu(B(x,r))/2r and p_mu(x) = lim_{e->0} int_{|x-w|>e} dmu(w)/(x-w) exist, and, uniformly for zeta in compact subsets of H^{+-}(x),
(8.2) Cc mu(x+r zeta) -> p_mu(x) -+ pi i k(x) d(x) conj(t(x)) as r -> 0+ (upper sign for H^+; k(x)d(x) := 0 if d(x) = 0).
On {d > 0} a nu-null set is an H^1-null set.
Proof. K is a union of countably many rectifiable curves and an H^1-null set (Falconer, Thm 3.14). So p_mu exists H^1-a.e. by Mattila and Melnikov (Proc. AMS 120 (1994), 143-149: for any finite Borel measure and any rectifiable curve the finite principal value exists for almost all points of the curve with respect to length). Let nu = d H^1|_K + nu_s be the Lebesgue decomposition. At H^1-a.e. x the measures mu_r(A) = r^{-1} mu(x+rA) converge weakly to k(x)d(x) H^1|_{R t(x)} (density theorem for nu_s, Lebesgue points of kd, approximate tangents of rectifiable sets), and T = sup_r |mu|(B(x,r))/r < oo. For large L, Cc mu(x+r zeta) = int_{|w-x|>Lr} dmu(w)/(x-w) + I_1 + I_2,
I_1 = int_{|y|<=L} dmu_r(y)/(zeta-y), |I_2| <= int_{|w-x|>Lr} r|zeta| |dmu(w)| /(|x-w| |x+r zeta-w|) <= C T|zeta|/L.
By (8.1) the supports of mu_r in {|y| <= L} stay away from zeta, so I_1 -> k d int_{-L}^L ds/(zeta-st) = k d conj(t) log((zeta'+L)/(zeta'-L)), zeta' = zeta conj(t), and for Im zeta' > 0 this is k d conj(t)(-pi i + O(|zeta'|/L)); for Im zeta' < 0 it is k d conj(t)(+pi i + O(|zeta'|/L)). Let r -> 0, then L -> oo. The last statement holds since d H^1|_K <= nu. []

**Lemma 6 (uniqueness).** Let G be a component of C \ K, F holomorphic in G, A in K Borel with H^1(A) > 0. Suppose that for x in A, with one fixed sign +- , for every compact Q in H^{+-}(x) x+rQ is in G for small r and F(x+r zeta) -> 0 uniformly for zeta in Q, r -> 0. Then F = 0 in G.
Proof. Let the sign be +. By (8.1) and countable subadditivity we find a compact A' in A, H^1(A') > 0, a unit vector t_0 (say t_0 = 1 after a rotation) and rho > 0 such that diam A' < rho/10 and for all x in A': |t(x)-1| is small, K n B(x,rho) is contained in {|Im(z-x)| <= tan(pi/8)|Re(z-x)|}, and Y(x) n B(x,rho) is in G, Y(x) = {Im(z-x) > tan(pi/8)|Re(z-x)|} (the set Y(x) n B(x,rho) is connected and in C \ K, and meets x+rQ). Let g(s) = min_{x in A'}(Im x + tan(pi/8)|s - Re x|), [s_1,s_2] the convex hull of Re A', and let D' be the set {s+iy : s_1 < s < s_2, g(s) < y < g(s)+rho/4}. D' is bounded by a rectifiable Jordan curve that contains A', and every point of D' lies in Y(x) n B(x,rho) for some x in A'; so D' is in G. Let q be a conformal map of the unit disc onto D'. By the theorem of F. and M. Riesz q^{-1}(A') has positive length, and at almost every point of it q has a finite non-zero angular derivative; so F o q has the angular limit 0 on a set of positive length. By Privalov's uniqueness theorem F o q = 0 (see e.g. Pommerenke, Boundary Behaviour of Conformal Maps, Ch. 6). So F = 0 in G. []

**Lemma 7 (generic lines).** Let K' in K, H^1(K \ K') = 0, and let omega be a unit vector. For almost every line L parallel to omega: L n K is finite, contained in K', and for x in L n K the tangent t(x) exists and is not parallel to omega. So near x the line L passes from one of the sets x+rH^-(x), x+rH^+(x) (r > 0) to the other one.
Proof. Let P be the orthogonal projection onto the line orthogonal to omega. int #(K n P^{-1}(s)) ds <= C H^1(K) < oo (Eilenberg's inequality), and P maps H^1-null sets onto null sets. Let K'' be the set of x with t(x) parallel to omega. For theta > 0 let K''_j be the set of x in K'' with K n B(x,1/j) in the double sector of opening theta around x+R omega. On subsets of K''_j of diameter < 1/j P is Lipschitz with constant sin theta, so |P(K''_j)| <= C sin(theta) H^1(K); K'' is the increasing union of the K''_j. So |P(K'')| <= C sin(theta) H^1(K) for every theta, that is |P(K'')| = 0. []

**Proof of (b).** Let nu be a solution, supp nu in K, K as above, and let nu_2 be a solution whose comb is equivalent to the comb (H,tau,J) of nu: H_2(v+s) = H(v)+l, tau_2(v+s) = tau(v)+s, J_2(v+s,w+s) = J(v,w)+l. Put a = e^{(l+is)/m}. By (a) the image nu_1 of nu under z -> az has the comb of nu_2, and its support lies in aK. So we may assume that nu_1 = nu and nu_2 have the same comb, and we have to show nu_2 = nu_1 + b, the image under a translation. Let f be the map of (c), F = F_1. Let K' be the set of x in K for which (8.1) and Lemma 5 hold for nu_1 with k = 1, k = f and k = f^2, and for which p_{nu_1}(x) = 0 if d(x) > 0. H^1(K \ K') = 0, because nu_1 is a solution and by the last statement of Lemma 5. For x in K' let F^{+-}(x) be the limits (8.2) of F = Cc nu_1; let G^{+-}(x) be the component of C \ K that contains x+rQ, Q in H^{+-}(x), for small r.

*Step 1: F is not identically 0 on any component of C \ K.* Call a component G a zero component if F = 0 on G. Let x in K' with G^+(x) a zero component. Then F^+(x) = 0, that is p(x) = pi i d(x) conj(t(x)). If d(x) > 0, then p(x) = 0, a contradiction. So d(x) = 0 and p(x) = 0, hence F^-(x) = 0. By Lemma 6, for every component G that is not a zero component the set of x in K' with F^-(x) = 0, G^-(x) = G has length 0. There are countably many components. So for H^1-a.e. x: G^+(x) is a zero component if and only if G^-(x) is one (the other direction is the same).
Suppose that there is a zero component G_0. The unbounded component G_oo is not one, since F ~ m/z. Choose discs of radius delta in G_0 and in G_oo and let omega be the direction from the centre of the first to the centre of the second. By Lemma 7 almost every line L parallel to omega that meets both discs crosses K between them in finitely many points x_1, ..., x_q of K' for which the equivalence just proved holds, and at x_i it passes from G^{+-}(x_i) to G^{-+}(x_i). Between x_i and x_{i+1} it stays in one component. So all these components are zero components, also G_oo. Contradiction.

*Step 2: F^+(x) and F^-(x) are not 0 for H^1-a.e. x in K.* This follows from Step 1 and Lemma 6.
By Step 1 and (7.1) (every component of C \ K lies in a component of C \ supp nu_1) f is holomorphic and injective on C \ K, and there (6.2), (6.3) hold everywhere.

*Step 3: f has the same boundary values from both sides.* Let x in K' with F^{+-}(x) not 0, t = t(x), d = d(x). By (6.2) and (8.2) the limits f^{+-}(x) = lim f(x+r zeta), zeta in compact subsets of H^{+-}(x), exist.
If d = 0: F^+(x) = F^-(x) = p_{nu_1}(x), and f^{+-}(x) F^{+-}(x) = m + p_{f nu_1}(x) for both signs. So f^+(x) = f^-(x).
If d > 0: put q = pi i d conj(t), not 0, and let y = f(x) be the value of f on the domain nu_1-a.e. (for H^1-a.e. such x it is defined, by the last statement of Lemma 5). The densities of nu_1, f nu_1, f^2 nu_1 at x are d, yd, y^2 d. Since p_{nu_1}(x) = 0, F^{+-}(x) = -+q. With A = m + p_{f nu_1}(x) and A_2 = alpha + beta x + p_{f^2 nu_1}(x), (6.2), (6.3) and (8.2) give
 f^{+-} (-+q) = A -+ qy, (f^{+-})^2 (-+q) = A_2 -+ q y^2.
From the first equation f^{+-} = y -+ A/q. Insert this into the second one: (-+q)(y^2 -+ 2yA/q + A^2/q^2) = -+q y^2 + 2yA -+ A^2/q. So 2yA -+ A^2/q = A_2 for both signs, hence A = 0 and f^+(x) = f^-(x) = f(x).
So f^+(x) = f^-(x) for H^1-a.e. x in K.

*Step 4: f is entire.* Let B be a large disc, K in B. By (5.1) |f| <= R' on B \ K. f is injective on C \ K, so int_{B \ K} |f'|^2 dA = area f(B \ K) <= pi R'^2. By Lemma 7, for almost every line L parallel to one of the coordinate axes: L n K is finite, L passes at each of its points x from one of the sets x+rH^{+-}(x) to the other one, f^+(x) = f^-(x) at these points, and int_{L n B \ K} |f'| ds < oo. So f|_L, with the value f^+(x) at the points x of L n K, is absolutely continuous on L n B. Hence f is in W^{1,2}(B) (absolute continuity on almost all lines parallel to the axes and square integrable derivatives), and dbar f = 0 a.e. By Weyl's lemma f agrees a.e. in B with a holomorphic function. So f extends to an entire function (H^1(K) < oo, so K has area 0). By (7.2) f(z) - z is bounded near oo, so f(z) = z+b.

*Step 5.* Z_1(u,v) is in C \ K for a.e. (u,v), so Z_2 = f(Z_1) = Z_1 + b a.e.; letting u -> H(v) for a.e. v, e_2 = e_1 + b, and nu_2 = (e_2)_*(dv/2pi) is the image of nu_1 under z -> z+b. **(b) is proved.**

*Remarks.* (1) The blow-up statement is used in (b) only through Lemma 3, i.e. to have f as a function nu_1-a.e.; the continuity of f across K comes from the identities for f and f^2. (2) Only the support of one of the two solutions is assumed to lie on a continuum of finite length. (3) In the example (7.3) f is not of the form z+b; so by (b) neither supp nu_1 nor supp nu_2 lies on a continuum of finite length.

## 9. The Corollary

**(9.1) If nu lies on a line, then tau(v) = 2v_0 - v.** By (a) we may assume that the line is R (tau changes by a conjugation with a rotation of S, so the form of tau is preserved). Let (H,Z) be the system of lines of nu and put H'(v) = H(-v), Z'(u,v) = conj(Z(u,-v)). Since U(conj z) = U(z), F(conj z) = conj(F(z)) and nu is invariant under conjugation, (H',Z') satisfies (L1), (L2), (L3) for nu. By uniqueness (Theorem A) H(-v) = H(v), Z(u,-v) = conj(Z(u,v)) a.e. So e(-v) = conj(e(v)) = e(v), because e(v) is real for a.e. v. The map v -> -v preserves length, has no fixed points except 0 and pi m, and e(-v) = e(v); so (H, v -> -v, J) is a comb of nu, and by uniqueness tau(v) = -v a.e.

**(9.2) If tau(v) = 2v_0 - v a.e., then nu lies on a line.** By a rotation of S (part (a)) let v_0 = 0, tau(v) = -v. Let I = (0,pi m). *Claim: the comb (H,tau,J) has an embedding Z' with e'(v) real for a.e. v.* Then by Theorem B nu' = e'_*(dv/2pi) is a solution with the comb (H,tau,J), and it lies on a segment of R, which is a continuum of finite length. By (b), applied to nu', nu is the image of nu' under some z -> az+b, so nu lies on a line.

*A pointwise H.* For v_1 < v_2 < v_3 in I exactly one of v_1, v_3 lies in [v_2,tau(v_2)] = {|w| >= v_2}, so (C4) says, for a.e. such triple,
(9.3) J(v_2,v_1) <= J(v_1,v_3), J(v_2,v_3) <= J(v_1,v_3).
Choose the points of D = {d_1,d_2,...} in I independently and uniformly distributed. By Fubini's theorem, almost surely: D is dense in I; (C2) and (9.3) hold for all triples from D; for a.e. v (a.e. (v_1,v_2)) they hold for all triples and pairs formed by v (by v_1, v_2) and points of D; and for a.e. v and every n there are d < v < d' in D with J(v,d), J(v,d') <= H(v)+1/n (by (T) the sets of such points in (v-1/n,v) and (v,v+1/n) have positive measure). Fix such a D and put
 h(v) = inf{J(d,d') : d, d' in D, d < v < d'}, v in I.
By (9.3) J(d_2,d_3) <= J(d_1,d_4) if d_1 <= d_2 < d_3 <= d_4 (monotonicity); the same holds if d_1, d_4 or d_2, d_3 are replaced by a.e. (v_1,v_2). 
(i) h is upper semicontinuous, and bounded from above by (C1). (ii) *h = H a.e.:* H(v) <= J(v,d) <= J(d,d') for d < v < d', and J(d,d') <= max(J(d,v),J(v,d')) <= H(v)+1/n for suitable d, d'. (iii) *For a.e. (v_1,v_2), v_1 < v_2, and all u: J(v_1,v_2) < u if and only if h < u on [v_1,v_2].*
Proof of (iii). If J(v_1,v_2) < u and v in (v_1,v_2), take d in D n (v_1,v), d' in D n (v,v_2): h(v) <= J(d,d') <= J(v_1,v_2) < u; and h(v_i) = H(v_i) <= J(v_1,v_2) for a.e. v_i. Conversely let h < u on [v_1,v_2]. By compactness [v_1,v_2] is covered by finitely many intervals (d,d') with d, d' in D, J(d,d') < u. If two of them, (d_1,d_1') and (d_2,d_2'), overlap and d_1 < d_2 < d_1' < d_2', then J(d_1,d_2') <= max(J(d_1,d_1'),J(d_1',d_2')) <= max(J(d_1,d_1'),J(d_2,d_2')) < u. So [v_1,v_2] lies in one interval (d,d') with J(d,d') < u, and J(v_1,v_2) <= J(d,d') < u by monotonicity.
As J(-v,w) = J(v,w) by (C2), (iii) shows: for a.e. v and all u > H(v) the set K(u,v) of Section 4 is, up to a null set, (alpha,beta) u (-beta,-alpha), where (alpha,beta) is the component of {w in I : h(w) < u} that contains |v|.

*The conformal map.* W = {u+iv : v in I, u > h(v)} is open by (i), contains {u > c_0} x I with c_0 = sup h, and is simply connected (move points to the right into the half-strip). Let Phi be a conformal map of W onto the upper half-plane C_+; by the reflection argument that follows it has a limit at the end u = +oo, and after a Moebius map of C_+ this limit is oo. Phi(m log z) is defined and injective for Im z > 0, |z| > R_0, and real on the two half-lines z real, |z| > R_0 (they correspond to free boundary arcs of W). By reflection it is univalent in {|z| > R_0} with value oo at oo; so it is Az+O(1), and A > 0. Normalize A = 1. Then Phi(u+iv) e^{-(u+iv)/m} -> 1 uniformly in v for u -> oo.
Define Z'(u,v) = Phi(u+iv), Z'(u,-v) = conj(Phi(u+iv)) for v in I, u > H(v) (for a.e. v we have H(v) = h(v)).

*Z' is an embedding of (H,tau,J).* (E1), (E5): clear. (E3): Z' is injective and Z'_v = i Z'_u for v in I and for v in -I, so its Jacobian is |Z'_u|^2. (E4): the image under Phi of {u < c} n W is bounded for every c, so for every n
int_{v in I, H(v) > -n} int_{H(v)}^c |Phi'(u+iv)| du dv <= (pi m (c+n))^{1/2} (area Phi({u < c} n W))^{1/2} < oo.
So for a.e. v in I the limit e'(v) of Phi(u+iv) for u -> H(v) exists; since H(v)+iv = h(v)+iv is a boundary point of W, e'(v) is real. Hence e'(-v) = conj(e'(v)) = e'(v), i.e. e'(tau(v)) = e'(v).
(E2): in the same way int_{h < u} |Phi'(u+iv)| dv < oo for a.e. u. Fix such a u and a component (alpha,beta) of {h < u}. The limits of Phi(u+iv) for v -> alpha+ and v -> beta- exist and are real, because u+i alpha, u+i beta are boundary points of W. On (alpha,beta) let g(v) = Phi(u+iv), on (-beta,-alpha) let g(v) = conj(Phi(u-iv)). Then g(v) = Z'(u,v), g' = i Z'_u(u,.), and g(beta-) = g(-beta+), g(alpha+) = g(-alpha-).
By (iii), for a.e. (v_1,v_2) with J(v_1,v_2) < u the numbers |v_1|, |v_2| lie in the same component (alpha,beta), and {v : J(v_1,v) < u} = (alpha,beta) u (-beta,-alpha) up to a null set. If v runs from v_1 to v_2 in the positive direction through this set, g is absolutely continuous on each of the intervals and does not jump from beta to -beta and from -alpha to alpha. So Z'(u,v_2) - Z'(u,v_1) = i int_{[v_1,v_2] n {v : J(v_1,v) < u}} Z'_u(u,v) dv. This is (E2), and the claim is proved.

**(9.4)** If nu lies on a line, its support lies on a segment, a continuum of finite length. By (b) every solution with an equivalent comb is the image of nu under some z -> az+b. **The Corollary is proved.** (Items (2), (3) and (C)(b) of the sheet were not needed.)

## 10. Remarks

**Points that decide the validity.** (1) *The identity (6.1).* It is an integration by parts in the coordinates (u,v): along the lines v = const (E1), and along the level curves, which by (E2) are closed absolutely continuous curves with the *same* parameter sets K_j(u) for both solutions; this is the only place where J enters. The interior terms cancel because Z_{2,v} = i Z_{2,u}, and no second derivatives and no regularity of f as a function on C are needed. The boundary term at u = H(v) is -pi int h(f) phi dnu_1, because e_2 = f o e_1. (2) *The use of f and f^2 together* in Step 3 of (b): the identity for f alone leaves a possible jump -2A/q of f across K at points of positive density; the identity for f^2 excludes it. (3) *No zero components* (Step 1 of (b)): without it f would not be defined everywhere off K. In example (7.3) F_1 = 0 on the unit disc, and there the conclusion of (b) fails. (4) The a.e. existence of principal values for *all* finite measures on a rectifiable set (Mattila and Melnikov), which is needed for the three measures nu_1, f nu_1, f^2 nu_1; their singular parts are allowed.

**Consistency tests.** (6.2) was verified by hand in the example f(z) = z+1/z (end of Section 7). For f(z) = z+b (6.2) reads (z+b)F_1 = m + Cc(w nu_1) + bF_1, which is true.

**By-product.** By (6.2) the map f of (c) solves the linear equation f Cc(nu_1) = m + Cc(f nu_1) a.e.; the proof gives the same for all powers of f.

**Constants, normalization.** In (b) a = e^{(l+is)/m}, where s is the rotation of S and l the additive constant.

**Not checked.** Theorems A and B and the blow-up statement (used as given); novelty and credit; whether the constructor's proof is of the same kind.
