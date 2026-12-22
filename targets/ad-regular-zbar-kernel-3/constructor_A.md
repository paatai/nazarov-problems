Curated by Paata Ivanisvili

# N053: the kernel conj(z)/z^2 on AD-regular sets. Densities of all orders, and rigidity: an example must be uniformly non-flat on arbitrarily long ranges of scales

Constructor A, third attack. Problem N053 (Jaye-Nazarov). Started Tuesday 22 December 2026, 04:25 PT; first version 08:50 PT.

**Status: PARTIAL (the question of the sheet stays open), but most of the open part is removed.** Proved: if T_K is bounded on L^2(mu), mu AD-regular and not uniformly rectifiable, then mu has a blow-up limit that is *uniformly non-flat*: at no point and at no scale is it close to a line. Hence no AD-regular set that has a nearly flat piece in every bounded range of scales is an example for N053. No separation, no smoothness and no self-similarity is assumed. Two new tools: conserved densities of every order (Theorem 1), and a rigidity theorem which needs one pole of the generating function of these densities (Theorem 2).
In particular the missing statement of the second attack ("reflectionless with constant densities implies line") is proved for every measure that has one flat blow-up limit, for example for every measure whose support is not purely unrectifiable.
Not claimed: that no uniformly non-flat AD-regular example exists. What is left is stated exactly in Section 7.

[K2] denotes `targets/ad-regular-zbar-kernel-2/constructor_A.md` (audited). Notation and numbering of [K2] are kept where possible.

---

# 1. Claims (self-contained; definitions first)

K(z) = conj(z)/z^2, c(z) = 1/z; dA = area; d = d/dz, dbar = d/d(conj z). Discs B(x,r) are open. A Borel measure mu on the plane is *AD-regular* if C_0^{-1} r <= mu(B(x,r)) <= C_0 r for x in E = supp mu, 0 < r <= diam E, r < infinity.
T_K is *bounded on L^2(mu)* if all truncations int_{|x-y|>eps} K(x-y)f(y)dmu(y) have norm <= C_1 on functions with bounded support. UR = uniformly rectifiable.

W(mu) = blow-up limits = weak limits of mu_{x_i,s_i}, mu_{x,s}(A) = s^{-1}mu(x+sA), x_i in E, s_i/diam E -> 0. They are AD-regular with unbounded support, and 0 lies in the support.

For nu AD-regular with unbounded support put
    C_nu(z) = int [ 1/(z-w) + 1_{|w|>1}/w ] dnu(w),     u_nu(z) = int [ K(z-w) + 1_{|w|>1} K(w) ] dnu(w);
these are in L^p_loc(dA) for all p < infinity, and dbar C_nu = pi nu, dbar u_nu = - d C_nu.

**Definition.** nu has *constant densities of all orders* if there are numbers lambda and gamma_1, gamma_2, ... such that, with C = C_nu, u = u_nu - lambda and gamma(t) = gamma_1 t + gamma_2 t^2 + ..., the identity

    (1.1)    dbar( t u e^{tC} ) + d( e^{tC} ) = t gamma(t) dbar( e^{tC} )

holds as an identity between formal power series in t whose coefficients are distributions. (Coefficient of t^2: dbar(uC)+(1/2)d(C^2) = 0, "nu is reflectionless". Coefficient of t^3: dbar(uC^2)+(1/3)d(C^3) = 2 pi gamma_1 nu, "h is constant", gamma_1 = -pi^2 h/3.) The condition does not change if a constant is added to C_nu; lambda and gamma are unique.

**Theorem 1.** Let mu be AD-regular, T_K bounded on L^2(mu), mu not UR. Then some nu in W(mu) has constant densities of all orders and is not contained in a line. More precisely there is eps_0 > 0, depending only on C_0, such that sup{ dist(y,L) : y in supp nu, |y| <= 2 } >= eps_0 for every line L.

**Theorem 2.** Let nu be AD-regular with unbounded support and with constant densities of all orders. Then gamma converges near 0 and extends to a meromorphic function in the plane. If gamma has a pole, then nu = D H^1|_L for a line L and a number D > 0.

Conversely, for nu = D H^1|_L, L of direction e^{i alpha}: t gamma(t) = e^{-2 i alpha}( s cot s - 1 ), s = pi D e^{-i alpha} t, which has poles.

**Theorem 3.** Let mu be AD-regular and T_K bounded on L^2(mu). If mu is not UR, then some nu in W(mu) has constant densities of all orders with an ENTIRE function gamma, and nu is uniformly non-flat: there is c > 0 such that for all x in supp nu, r > 0 and all lines L
    sup{ dist(y,L) : y in supp nu ∩ B(x,r) } >= c r.

**Corollary 4.** Let E be the support of an AD-regular measure mu. Assume: for every eps > 0 there is N such that every disc B(x,r), x in E, 0 < r <= diam E, r < infinity, contains a disc B(y,s) with y in E, s >= r/N, and a line L with dist(w,L) <= eps s for all w in E ∩ B(y,s). If T_K is bounded on L^2(mu), then mu is UR. So T_K is unbounded on L^2(mu) if E is moreover purely unrectifiable.

**Corollary 5.** Let nu be AD-regular with unbounded support and constant densities of all orders. If nu has one flat blow-up limit (at a point, at infinity, or along any sequence of points and scales), then nu = D H^1|_L. This is so if H^1(supp nu ∩ Gamma) > 0 for some rectifiable curve Gamma.

Corollary 4 contains Huovinen's set and all sets of Corollary E of [K2]: there all blow-up limits are piecewise C^1, hence flat somewhere.

# 2. Claim ledger

| Claim | Tag | Uses |
|---|---|---|
| Theorem 1 | [proved] | [K2] Sections 5.1-5.3 and 5.5 (dyadic cubes of Hytonen-Kairema, Menger curvature, David-Semmes); new: Lemmas 4.1-4.6 |
| Theorem 2 | [proved] | dyadic cubes, Azuma-Hoeffding inequality, Theorem D of [K2] (last step) |
| Theorem 3, Corollaries 4, 5 | [proved] | Theorems 1, 2; Preiss/standard density theorem for rectifiable sets (Cor. 5) |
| identities (n-point identity, line symbol), relative error 1e-13 | [numerical] | code_A/checks.py |
| "no uniformly non-flat nu has constant densities of all orders" | [open] | would settle N053 (answer no) |
| partial information on the open case (Section 7) | [heuristic], marked there | - |

