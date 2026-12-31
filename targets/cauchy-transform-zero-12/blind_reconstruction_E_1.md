Curated by Paata Ivanisvili

# N054, two isolated ends (Theorems E1, E2, Proposition 11 (a)): blind reconstruction

Input: blind_inputs/N054_two_isolated_ends_blind_L1.md (md5 856679ed2aec20bcffa5c3780fe3a190), the data and the statement of Theorem 2 in the sheet, my own earlier reports. Started 8:08 PM, finished 8:30 PM Pacific time, Dec 30, 2026. (To find Theorem 2 I listed the first 140 characters of all lines with bold labels in the section "Our progress" of the sheet; the list also showed the beginning of a sentence of Theorem 3 on surfaces with exactly one end. I did not read further there and did not use it.)

| claim | verdict | level |
|---|---|---|
| E1 (a) the numbers c(Z) fill a closed disc | PROVED (3.3, 5.1, 5.2) | 1 |
| E1 (b) P, Q; c_* = -(p+p'), R = p-p' | PROVED (sections 2, 3) | 1 |
| E1 (c) boundary points unique; all lambda, abs(lambda) <= 1 | PROVED (3.3, 4, 5.1) | 1 |
| E1 (d) R = 0 iff P = Q iff all embeddings equivalent | PROVED (5.2) | 1 |
| E2 (i)-(v) equivalent | PROVED (6.2, 6.3) | 1 |
| E2 uniqueness statement | PROVED (6.4, 6.5) | 1 |
| Proposition 11 (a) | PROVED (section 7) | 1 |

Remark to the table: that P_th^{-2} etc. have the value oo at x_2 is proved for an isolated x_2 (2.5), and for every x_2 if M has a branch and finitely many ends (2.6), so always in E2. Only in E1 for a non-isolated x_2 on a surface without such a branch one property of an end, (2.4), is read off from its definition (short form in the sheet).

## 0. Tests and plan

**Tests (before the proofs).** X = sphere minus one closed set K, 0 = x_1, oo = x_2, q = z; X^ in the coordinate 1/t is the sphere minus two sets K', -K'. (1) K' = disc, centre 1.5+0.4i, radius 0.6: P, Q from a series (error 1e-15): p-p' = 1.442171 is real and positive. (2) K' = a slit in the direction 0 or 0.7: |c_*|-R = 0 up to 1e-15; this is right, because the identity (c = 0) is then an extremal map. In all cases Re((P(x)-P(y))conj(Q(x)-Q(y))) >= 0 for 600,000 random pairs (with equality for pairs on one boundary curve), and the complement of G_lam = (P+Q)/2+lam(P-Q)/2 has the area (pi R/2)(1-|lam|^2) up to 1e-6. (3) K small, |K| ~ pi r^2 at a: first order perturbation gives the disc |c| <= r^2/|a|^3 and p-p' = r^2/|a|^3. So no refutation; the inequality for pairs is the key to the interior of the disc.

**Plan.** 1 tools on X^; 2 the functions P_th (a minimum problem; the image measure is invariant under translations, so P_th is injective); 3 an area formula: c(Z) lies in the disc, uniqueness on the circle; 4 the inequality for pairs (monotonicity), the new point for surfaces without open pieces; 5 end of the proof of E1; 6 E2; 7 Proposition 11 (a).

## 1. Tools

[C1a], [B3], [7U] are my reports n054_C1a_, n054_B3_, n054_7U_blind_reconstruction.md. Q_1 = (-1,1)^2, w = s+it.

**1.1 The double cover.** M^ = {(m,t) : m in M, t^2 = Z_0(m)}, Z_0 in EMB fixed, with the lifted flows, iota^(m,t) = (iota m,t), j(m,t) = (m,-t); X^ = M^/iota^, int_{X^} = (1/2)int_{M^}. Functions on X^ are functions g = g o iota^ on M^; g_phi, g_psi change the sign under iota^, so |grad g|^2 and g' conj(h') are functions on X^; here g' := g_phi for holomorphic g. a.e. orbit misses the points Z_0 = 0, oo [C1a, 1.1], so t is continuous along the orbits. V^ = the part over V: the punctured disc {0 < |tau| < rho^{1/2}}, tau = q^{1/2}; there all functions below are classical. N_r = {|tau| < r}.
*M^ is connected:* let A be invariant under the flows and iota^. A n jA and A u jA project to invariant sets of M. If A is not null or full, then A n jA is null and A u jA is full. On V^_+ (over V_+) the flows are the local translations of m log q, so 1_A is constant on V^_+; but j maps V^_+ onto itself: contradiction. *Hence a function w on X^ with w_phi = w_psi = 0 a.e. is constant.*

**1.2 Windows.** By (S) for a.e. y in M^ there are E_r in Q_1, |Q_1\E_r| -> 0 (r -> 0), such that W_r(w) = phi_{rs}psi_{rt}y is injective on E_r, also after projection to X [C1a, 4.2, 5.1], and mu(W_r(E')) = r^2|E'|, E' in E_r. *For f in L^2 (off a neighbourhood of x_1) and a.e. y f(W_r(.)) -> f(y) in L^1(Q_1)* (two Lebesgue theorems along the flows, as in [C1a, 1.4]; the maximal function of f along phi is in L^2). *Hence, if g is absolutely continuous along a.e. orbit with g_phi, g_psi in L^2 off a neighbourhood of x_1, then for a.e. y*
(1.1) g(W_r(w)) = g(y)+r(s g_phi(y)+t g_psi(y))+o(r) in measure on Q_1,
for g holomorphic = g(y)+rg'(y)w+o(r). (g(phi_{rs}psi_{rt}y)-g(psi_{rt}y) is the integral of g_phi; g(psi_{rt}y)-g(y) = rtg_psi(y)+o(r) for a.e. y.)

**1.3 One embedding as a coordinate; area formula.** For Z in EMB let G_Z = 1/t, t^2 = Z: an odd holomorphic function on X^, G_Z = 1/tau+g_1tau+O(tau^3), g_1 = -c(Z)/2. By [C1a, 3.2, 6.3] Z_phi is not 0 a.e., Z is injective on X off a null set, and int_M h(Z)|Z_phi|^2dmu = 2 int_{Z(M)}h dA; so G_Z is injective on X^ off a null set, G_Z' not 0 a.e., and int_{X^}h(G_Z)|G_Z'|^2 = int_{G_Z(X^)}h dA. Let G_0 = G_{Z_0}. For a.e. y the set W_r({w : (1.1) holds up to dl r for G_0 and g}) has under G_0 an image of area >= r^2(4|G_0'(y)|^2-o(1)) (convergence in measure of |G_0'(W_r)|^2 is enough for this lower bound), contained in a square of area r^2(4|G_0'(y)|^2+C dl). So the image is almost the full square, and (1.1) for g and G_0 says: g o G_0^{-1} is approximately differentiable at G_0(y) with the complex linear differential g'(y)/G_0'(y) (g holomorphic). By the area formula for approximately differentiable maps (Federer 3.2.3) there is a set X_g in X^ of full measure with
(1.2) int_{X^}h(g)|g'|^2 = int_C h N_g dA, N_g(z) = #{x in X_g : g(x) = z}, h >= 0.

**1.4 Dirichlet functions.** 𝒟 = the real functions w on X^ that are absolutely continuous along a.e. orbit, with |grad w| in L^2, w = 0 on some N_r. If w in 𝒟, then w = w_odd+w_even, both in 𝒟. If a function v on X^ is odd with grad v in L^2 off N_r, then int grad v.grad w_even = 0 (apply j). *So a relation int grad v.grad w = 0 for all odd w in 𝒟 holds for all w in 𝒟.* Products and Lipschitz functions of bounded Dirichlet functions are Dirichlet functions. If f in W^{1,2}_loc(C), then f o G_0 is absolutely continuous along a.e. orbit, off x_1, with the chain rule [7U, 1.3; the proof uses only int h(G_0)|G_0'|^2 <= int h].

**1.5 Conjugate functions.** *Let u be a real odd function, absolutely continuous along a.e. orbit, grad u in L^2 off every N_r, int grad u.grad w = 0 for all w in 𝒟. Then there is exactly one odd v of the same kind with v_phi = -u_psi, v_psi = u_phi; so u+iv is holomorphic.* Proof. [7U, 1.4]: h(z) = -(u_psi+iu_phi)/(2G_0') at z = G_0(x) is in L^2_loc(C) and the form h dz+conj(h)dz^- is closed, because its integral against df, f in C_c^oo(C), is int grad u.grad(f o G_0) = 0. So it is dF, F in W^{1,2}_loc(C), and v = F o G_0. v+v o j is constant by 1.1; subtract half of it. []

**1.6 OO is a Hilbert space** with the norm D(w)^{1/2}. A constant odd function is 0. Let (w_n) be a Cauchy sequence. On V^ odd functions satisfy int|w|^2dA(tau) <= C D(w); so w_n converges in L^2(V^), and for a subsequence a.e. on V^, and int_0^1|grad(w_n-w_{n+1})|(phi_sx)ds is summable for a.e. x, the same for psi. The set of the x for which w_n(x) converges is invariant under the flows and contains V^; so it is everything. The limit is in OO and is the limit in norm. []

## 2. The functions P_th

Let e_th = (cos th, sin th) = e^{i th}, e_th' = i e_th. x_th = chi Re(e^{-i th}/tau) as in E2 (v), Delta_th its Laplacian, a smooth odd function on V^ that is 0 near tau = 0.

**2.1 Existence and uniqueness.** Lam(w) = int w Delta_th dA(tau) is bounded on OO (1.6). By Riesz there is exactly one y_th in OO with
(2.1) int_{X^}grad y_th.grad w = int w Delta_th dA(tau) for all w in OO.
u_th = x_th+y_th. For odd w in 𝒟 int grad x_th.grad w = -int w Delta_th, so by 1.4
(2.2) int_{X^}grad u_th.grad w = 0 for all w in 𝒟.
Near x_1 u_th-Re(e^{-i th}/tau) is harmonic for tau not 0 with a finite Dirichlet integral, so harmonic at 0, and odd. Let v_th be the conjugate function of 1.5 and P_th = e^{i th}(u_th+iv_th): *odd, holomorphic, P_th = 1/tau+p_th tau+O(tau^3) at x_1, finite Dirichlet integral off every N_r, and Re(e^{-i th}P_th) satisfies (2.2).* It is the only function with these properties: the real part u of e^{-i th} times the difference of two of them is in OO, and (2.2) holds for u and all w in OO (both u and w are harmonic, resp. W^{1,2}, near x_1), so D(u) = 0, u = 0; then the imaginary part is constant and odd, so 0.
P := P_0, Q := P_{pi/2}: Re(e^{-i pi/2}Q) = Im Q. This is (b), first part, with p = p_0, p' = p_{pi/2}. P_th^* := (P+Q)/2+e^{2i th}(P-Q)/2 satisfies e^{-i th}P_th^* = P cos th-iQ sin th, so Re(e^{-i th}P_th^*) = cos th Re P+sin th Im Q satisfies (2.2). By uniqueness
(2.3) P_th = (P+Q)/2+e^{2i th}(P-Q)/2, p_th = (p+p')/2+e^{2i th}(p-p')/2.

**2.2 P_th is bounded off N_r.** Let m_0 = max of u_th on |tau| = r. w = (u_th-m_0)^+ off N_r, w = 0 in N_r, is in 𝒟, and (2.2) gives D(w) = 0, so w = 0 (1.1). The same for -u_th. Let m_1 = max of v_th on |tau| = r, h in C_c^oo((m_1,oo)), h >= 0, w = u_th h(v_th) off N_r, 0 in N_r. As grad u_th.grad v_th = 0, (2.2) gives int h(v_th)|grad u_th|^2 = 0. So grad(v_th-m_1)^+ = 0 off N_r, v_th <= m_1. The same for -v_th.

**2.3 The image measure is dA.** Let lam be the image of |P_th'|^2dmu^ (on X^) under P_th. For psi in C_c^oo(C) w = psi(P_th) is in 𝒟. In the coordinates X = Re(e^{-i th}z), Y = Im(e^{-i th}z) (2.2) gives 0 = int(psi_X|grad u_th|^2+psi_Y grad u_th.grad v_th) = int psi_X dlam. So lam is invariant under the translations z -> z+ae_th, a real. For small r P_th is injective on N_r, its image contains {|z| > R_1}, and P_th is bounded off N_r; so lam = dA on {|z| > R_2}. By translation *lam = dA on C.*

**2.4 P_th is injective.** By 2.3 and the argument of [C1a, 1.1], for every z_0 a.e. orbit on X^ misses z_0 under P_th or P_th = z_0 on it. So {P_th = z_0} is invariant, and it is a null set, since P_th is not constant (1.1). As lam = dA, Z_th := P_th^{-2} : X -> S^2 satisfies int_X h(Z_th)|(Z_th)_phi|^2 = (1/2)int_C h(z^{-2})4|z|^{-6}dA(z) = int_C h dA. So Z_th is an embedding of (M,iota). By [C1a, 3.2] P_th' is not 0 a.e., and N_{P_th} = 1 a.e. in (1.2); so P_th is injective off a null set, and its image has full measure. []

**2.5 The second end.** *Property used:*
(2.4) if g is odd and holomorphic on X^, bounded off N_r, D(g) < oo off N_r, and g^2 tends to one constant a along a.e. orbit in the set A of the end x_2, then a = 0.
This says that the double cover is branched at x_2: one turn around the end changes the sign of t = Z_0^{1/2}, since Z_0 is injective and tends to oo there.
- *x_2 isolated:* (2.4) is proved as follows. 1/Z_0 = kap_0(q_2+...), so the part of X^ over the end is the punctured disc {0 < |tau_2| < rho'}, tau_2 = q_2^{1/2}, j(tau_2) = -tau_2; g is holomorphic there with a finite Dirichlet integral, so it extends to tau_2 = 0, and it is odd: g(0) = 0.
- *x_2 not isolated:* far out in A the map w -> phi_s psi_t x on a square of side 10|m_2| is, up to small errors, the universal cover of a cylinder with the period 2 pi i m_2 (definition of an end), and on the lifted squares the points w and w+2 pi i m_2 are interchanged by j (up to small errors). The energy of g on these squares tends to 0, so g is almost constant on a square (in measure; compactness lemma [C1a, Lemma 2]), and this constant is almost its own negative. I use the definition of an end in this form.

*Consequence:* if g is odd and holomorphic, g = 1/tau+O(tau), and Z = g^{-2} is an embedding, then Z in EMB. Indeed Z = tau^2(1+O(tau^2)) at x_1, and Z has an end point z_2 at x_2, z_2 not 0 (fact of the sheet); g^2 = 1/Z -> 1/z_2 =: a (g is bounded off N_r, because Z is injective and covers a neighbourhood of 0), so a = 0, z_2 = oo. *So Z_th = P_th^{-2} in EMB*, and
(2.5) c(Z_th) = -2p_th = -(p+p')-e^{2i th}(p-p').

**2.6 A proof without (2.4), if M has a branch and only finitely many ends** (so in the situation of E2, for every kind of end x_2). Let g be odd and holomorphic on X^, g = 1/tau+O(tau), Z' = g^{-2} an embedding with the end point z_2 at x_2, and suppose z_2 is not oo. z_2 is not 0. Let nu' = nu_{Z'}, F' = Cc nu', m_2 = nu'({z_2}), not 0.
*(i) A square root on X.* Z'' = Z'/(1-Z'/z_2) is in EMB. As X^ does not depend on the element of EMB (input), there is an odd t'' on X^, continuous along the orbits, with t''^2 = Z''. So k = 1/(g t'') is even, a holomorphic function on X, and k^2 = Z'/Z'' = 1-Z'/z_2. For U = k o Z'^{-1} we have U(z)^2 = 1-z/z_2 a.e. on Z'(M).
*(ii) Blow-up at z_2.* Let r -> 0, F_r(zeta) = rF'(z_2+r zeta), U_r(zeta) = r^{-1/2}U(z_2+r zeta). F_r is the Cauchy transform of the image nu'_r of nu' under z -> (z-z_2)/r; nu'_r({0}) = m_2, |nu'_r|({0 < |zeta| < R}) -> 0 for all R, and the part of nu'_r on |zeta| > R contributes at most 2||nu'||/R on |zeta| < R/2. So F_r -> m_2/zeta in L^1_loc(C), and d_{z^-}F_r -> 0 in variation on every disc D with closure in C\{0}. This is the situation of [B3, 5.1] with Phi = m_2/zeta: there are e_r with e_rF_r -> m_2/zeta in L^2(D'), ||d_{z^-}(e_rF_r)||_{M(D')} -> 0, and eps e_r((Z'-z_2)/r) has finite variation. [B3, Lemma 3] for the embedding (Z'-z_2)/r and the function r^{-1/2}k (bounded on the part of M that is mapped into D', holomorphic, so b = 0) gives ||d_{z^-}(e_rF_rU_r)||_{M(D')} -> 0. As in [B3, Theorem 6] a subsequence of U_r converges in measure on compact subsets of C\{0} to a holomorphic function U_0 on C\{0}. But U_0^2 = -zeta/z_2, and zeta has no holomorphic square root on C\{0}: contradiction. So z_2 = oo, and Z' is in EMB. []

## 3. An area formula; the disc

**3.1** *Let Z in EMB, G = G_Z = 1/tau+g_1tau+..., g_1 = -c(Z)/2, E(Z) = area of C \ G(X^). Then for all th*
(3.1) 2 pi Re(e^{-2i th}(p_th-g_1)) = D(y)+E(Z), y = Re(e^{-i th}(G-P_th)) in OO, D(y) = int_{X^}|G'-P_th'|^2.
Proof. G is injective on N_r for small r, and by the injectivity in 1.3 its values off N_r lie in the bounded set C\G(N_r); so G is bounded and has a finite Dirichlet integral off N_r, and y is in OO (it is harmonic near tau = 0). The curve G(|tau| = r) encloses the area pi r^{-2}+O(r^2), the same for P_th. So by 1.3 and 2.3
int_{X^\N_r}|G'|^2 = pi r^{-2}-E(Z)+O(r^2), int_{X^\N_r}|P_th'|^2 = pi r^{-2}+O(r^2).
From (2.2) (test functions y times a cut-off in |tau|) int_{X^\N_r}grad u_th.grad y = -int_{|tau|=r}y d_ru_th ds. With tau = re^{i al}, d = g_1-p_th: y = rRe(e^{-i th}d e^{i al})+O(r^3), d_ru_th = -r^{-2}Re(e^{-i th}e^{-i al})+O(1). As int_0^{2pi}Re(ae^{-i al})Re(be^{i al})d al = pi Re(ab), the integral is pi Re(e^{-2i th}d)+O(r^2). Since |G'|^2 = |grad Re(e^{-i th}G)|^2 = |grad u_th|^2+2grad u_th.grad y+|grad y|^2,
pi r^{-2}-E(Z) = pi r^{-2}+2pi Re(e^{-2i th}d)+D(y)+O(r^2); r -> 0. []

**3.2 p-p' is real, and p-p' = (1/2pi)int_{X^}|(P-Q)'|^2 >= 0.** Take Z = Z_0^* := P^{-2} (g_1 = p, E = 0) in (3.1), with dl = p-p', I = int_{X^}|(P-Q)'|^2. By (2.3) p_th-p = (e^{2i th}-1)dl/2, P_th-P = (e^{2i th}-1)(P-Q)/2. So for all th
pi Re((1-e^{-2i th})dl) = (1/4)|e^{2i th}-1|^2 I = (1/2)(1-cos 2th)I.
The left side is pi((1-cos 2th)Re dl - sin 2th Im dl). Divide by sin 2th and let th -> 0: Im dl = 0; then 2pi Re dl = I. []
Put R = p-p' >= 0, c_* = -(p+p'). (2.5) becomes c(Z_th) = c_*-Re^{2i th} (R times e^{2i th}).

**3.3 c(Z) lies in the disc; uniqueness on the circle.** For Z in EMB p_th-g_1 = (c(Z)-c_*+Re^{2i th})/2. So (3.1) says
(3.2) pi(Re(e^{-2i th}(c(Z)-c_*))+R) = D(y)+E(Z) >= 0 for all th.
Choose th such that e^{-2i th}(c(Z)-c_*) = -|c(Z)-c_*|: |c(Z)-c_*| <= R. If |c(Z)-c_*| = R, then for this th D(y) = 0 and E(Z) = 0, so y = 0, G_Z-P_th is constant and odd, G_Z = P_th and Z = Z_th. So to every c on the circle belongs exactly one Z in EMB, namely Z_th with c = c_*-Re^{2i th}. (If R = 0, all Z_th are equal, and EMB = {P^{-2}}.)

*This proves (b), the statement on the circle in (c), and that all c(Z) lie in the disc.*

## 4. The inequality for pairs

Let Pi = (Re P, Im Q), Pi' = (Re Q, Im P) : X^ -> R^2, and for x, y in X^
rh(x,y) = <Pi(x)-Pi(y),Pi'(x)-Pi'(y)> = Re((P(x)-P(y))conj(Q(x)-Q(y))).
**Theorem 4.** *There is a set X_* of full measure in X^ with rh(x,y) >= 0 for all x, y in X_*.*

(In the smooth case this is known: P+Q and P-Q are the parts of a harmonic map onto a plane with punctures. The usual proof uses that no P_th' has a zero and that X^ is a connected surface; here the exceptional null set of P_th may depend on th, and there are uncountably many th. This is the difficulty.)

**4.1 Formulas.** By (2.3) e^{-i th}P_th = cos th Re P+sin th Im Q+i(cos th Im P-sin th Re Q), that is
(4.1) P_th = <Pi,e_th>e_th+<Pi',e_th'>e_th'.
J := Re(P'conj(Q')) = |(P'+Q')/2|^2-|(P'-Q')/2|^2 = the Jacobian of Pi' (and of Pi). *If J(x) is not 0, then P_th'(x) is not 0 for all th*, because P_th' = (P'+Q')/2+e^{2i th}(P'-Q')/2.
Let y be fixed, V = Pi(x)-Pi(y), V' = Pi'(x)-Pi'(y), rh(x,y) = 0, (V,V') not 0. Then there is th with V' = v'e_th, V = ve_th' (V is orthogonal to V'), so
(4.2) P_th(x) = P_th(y), grad_x rh = v'grad<Pi,e_th>+v grad<Pi',e_th'>, |grad_x rh| = |P_th'(x)|(|V|^2+|V'|^2)^{1/2},
since <Pi,e_th> and <Pi',e_th'> are the real and the imaginary part of e^{-i th}P_th. By symmetry the same holds for grad_y.

**4.2 Typical points.** Let Lam_0 be a countable dense set of angles th, B_1,B_2,... Borel sets that separate the points of X^. X_0 is a set of full measure such that at every y in X_0 (more exactly at its two preimages in M^): (1.1) holds for P and Q; W_r is injective on E_r; the B_i with y in B_i have density 1 at y (the measure of {w in Q_1 : W_r(w) not in B_i} tends to 0), the other ones density 0; and all P_th, th in Lam_0, are injective on X_0 (2.4).

**Lemma 4.1.** *Let x, y in X_0, x not y, rh(x,y) = 0. Then (V,V') is not 0, and for the angle th_0 of (4.2) P_{th_0}'(x) = 0 or P_{th_0}'(y) = 0.*
Proof. V = V' = 0 would mean P(x) = P(y); take 0 in Lam_0. Suppose that both derivatives are not 0 and let 2l be the smaller modulus. By (1.1) and (2.3), uniformly in th, P_th(W_r^x(w)) = P_th(x)+rP_th'(x)w+o(r) in measure, |P_th'(W_r^x)| -> |P_th'(x)| in measure; the same at y. For th in Lam_0 near th_0 P_th is injective, so as in 1.3 the image of the window W_r^x covers the disc B(P_th(x),lr) up to an area o(r^2), and in the same way for y; o(r^2) is uniform in these th. Now P_{th_0}(x) = P_{th_0}(y), so |P_th(x)-P_th(y)| <= C|th-th_0|. For every small r choose th in Lam_0 with C|th-th_0| < lr/10. Then the images of the two windows have a common part of area >= cr^2; since P_th is injective on X_0, the windows themselves have a common part of measure >= c'r^2. But if x in B_i, y not in B_i, then the part of the first window outside B_i and the part of the second one inside B_i have measure o(r^2): contradiction. []

**4.3 The first zero on an orbit.** For x in M^, y in X^ let R(s) = rh(phi_sx,y), 0 <= s <= 1 (continuous for a.e. x), and let 𝒯 be the set of the (x,y) with J(y) not 0 for which R has positive and non-positive values. For (x,y) in 𝒯 let s_0 = s_0(x,y) be the smallest zero of R.
**Lemma 4.2.** *𝒯 is a null set in M^ x X^. The same for psi in place of phi.*
Proof. For a.e. (x,y): y in X_0; the orbit of x does not contain y and misses the point P(y) under P (2.4), so (V,V') is not 0 at every s; phi_sx in X_0, and Pi, Pi' have at s the derivatives Pi_phi(phi_sx), Pi'_phi(phi_sx), for all s in [0,1] outside of a null set S_x. We show: *for a.e. x the set of the y with (x,y) in 𝒯 and*
(4.3) s_0 in S_x, *or* s_0 not in S_x and (d/ds)R(s_0) = 0
*is a null set.* This is enough: for the other (x,y) in 𝒯 the point x_0 = phi_{s_0}x is in X_0, rh(x_0,y) = 0, grad_x rh(x_0,y) is not 0, so P_{th_0}'(x_0) is not 0 by (4.2), and P_{th_0}'(y) is not 0 because J(y) is not 0. This contradicts Lemma 4.1.
Fix a good x and let y in X_0 satisfy (x,y) in 𝒯 and (4.3). By (4.2) grad_y rh(phi_{s_0}x,y) is not 0, because |grad_y rh| = |P_{th_0}'(y)|(|V|^2+|V'|^2)^{1/2}. So its phi- or its psi-component is not 0; we treat the first case. By Fubini it is enough that for a.e. y_0 the set Sigma of the sg in [0,1] for which y = phi_sg y_0 is such a point is a null set. Let R(s,sg) = rh(phi_sx,phi_sg y_0). This is a sum of products of absolutely continuous functions of s and of sg; so d(s,sg) = (d/dsg)R(s,sg) exists for a.e. sg and all s and is continuous in s, and |R(s,sg)-R(s',sg)| <= |int_{s'}^s g| with one g in L^1(0,1) for all sg. Suppose |Sigma| > 0. By Egorov's theorem there are Sigma_1 in Sigma, |Sigma_1| > 0, of small diameter, and c > 0 with |d(s_0(sg),sg)| >= c for sg in Sigma_1 and
(4.4) |R(s,sg_2)-R(s,sg_1)-d(s,sg_1)(sg_2-sg_1)| <= (c/4)|sg_2-sg_1| for all sg_1,sg_2 in Sigma_1, s in [0,1]
(s_0(sg) = s_0(x,phi_sg y_0)). Let s_i = s_0(sg_i), so R(s_i,sg_i) = 0.
*(a)* (4.4) with s = s_1 gives (3c/4)|sg_2-sg_1| <= |R(s_1,sg_2)| = |R(s_1,sg_2)-R(s_2,sg_2)| <= |int_{s_1}^{s_2}g|. So s_0 is injective on Sigma_1, and if N in Sigma_1 and s_0(N) is a null set, cover s_0(N) by intervals I_n with sum int_{I_n}g < e: N is covered by sets of diameters <= C int_{I_n}g. So N is a null set. *In particular s_0(sg) is not in S_x for a.e. sg in Sigma_1.*
*(b)* Let Sigma_2 be the set of the sg_1 in Sigma_1 with s_1 not in S_x, (d/ds)R(s_1,sg_1) = 0. For sg_2 in Sigma_1 with s_2 close to s_1 |d(s_2,sg_1)| >= 3c/4, and (4.4) with s = s_2 gives (c/2)|sg_2-sg_1| <= |R(s_2,sg_1)| = |R(s_2,sg_1)-R(s_1,sg_1)| = o(|s_2-s_1|). So for e > 0 Sigma_2 is the increasing union of the sets Sigma_{2,n} of the sg_1 with |sg_2-sg_1| <= e|s_2-s_1| for all sg_2 in Sigma_1 with |s_2-s_1| <= 1/n. Divide [0,1] into n intervals of length 1/n: the part of Sigma_{2,n} with s_0 in one of them has a diameter <= e/n; so |Sigma_{2,n}| <= e, |Sigma_2| <= e, |Sigma_2| = 0.
By (a), (b) almost no sg in Sigma_1 satisfies (4.3): contradiction. The psi-component is treated with psi_sg y_0. []

**4.4 Conclusion for J(y) not 0.** By Lemma 4.2 for a.e. y with J(y) not 0 the set A_y = {x : rh(x,y) > 0} is invariant under phi_s, psi_s, 0 <= s <= 1, hence under both flows, and under iota^. As P, Q = 1/tau+O(tau), rh(x,y) = |tau|^{-2}+O(|tau|^{-1}) > 0 for x near x_1. So A_y is not null, and by 1.1
(4.5) for a.e. y with J(y) not 0: rh(x,y) > 0 for a.e. x in X^.
*J >= 0 a.e.:* for a.e. such y (1.1) gives rh(W_r(w),y) = r^2|w|^2J(y)+o(r^2) in measure on Q_1; by (4.5) (for a.e. y a.e. point of the window is good) J(y) > 0.

**4.5 Pi' has degree one.** *For psi in C_c^oo(R^2) int_{X^}psi(Pi')J dmu^ = int psi dA (measure of X^).* Write q_1 = Re Q, q_2 = Im Q, p_1 = Re P, p_2 = Im P and j(f,g) = f_phi g_psi-f_psi g_phi; j(q_1,p_2) = J. If psi = d_1Y_1+d_2Y_2 with Y_i in C_c^oo, then psi(Pi')J = j(Y_1(Pi'),p_2)+j(q_1,Y_2(Pi')) = grad(Y_1(Pi')).grad p_1+grad(Y_2(Pi')).grad q_2, because (p_2)_psi = (p_1)_phi, (p_2)_phi = -(p_1)_psi, (q_1)_phi = (q_2)_psi, (q_1)_psi = -(q_2)_phi. Y_i(Pi') is in 𝒟 (Pi' -> oo at x_1), so the integral is 0 by (2.2) for th = 0 and pi/2. Every psi with int psi = 0 is of this form; so the image of J dmu^ under Pi' is C dA. Near x_1 Pi' = 1/tau+O(|tau|) is injective with J > 0, and Pi' is bounded off N_r; so C = 1. []
Since J >= 0, *Pi'({J > 0}) meets every set of positive area; so it is dense in R^2*, also after removing a null set from {J > 0}.

**4.6 End of the proof of Theorem 4.** Choose countably many points y_1,y_2,... in {J > 0}, good in (4.5), such that the points Pi'(y_n) are dense in R^2 (4.5: possible), and let X_* be the set of the x in X^ with rh(x,y_n) > 0 for all n; it has full measure. Let also rh(y_n,y_k) > 0 for n not k (choose the y_n one after the other). Let x, x' in X_*, a = Pi'(x), a' = Pi'(x'), b = Pi(x), b' = Pi(x'); we may assume a not a'. Take y_n with Pi'(y_n) -> (a+a')/2 along a subsequence. The vectors b_n = Pi(y_n) are bounded: choose three of the points, y_k, y_l, y_m, such that (a+a')/2 is an inner point of the triangle with the corners Pi'(y_k), Pi'(y_l), Pi'(y_m); rh(y_n,y_k) > 0 gives <b_n,Pi'(y_k)-Pi'(y_n)> <= <Pi(y_k),Pi'(y_k)-Pi'(y_n)> <= C, and the same for l, m; these three directions span the plane positively. Now
0 < <b-b_n,a-Pi'(y_n)> , 0 < <b_n-b',Pi'(y_n)-a'>,
and in the limit (for a subsequence b_n -> b_oo) <b-b_oo,a-a'> >= 0, <b_oo-b',a-a'> >= 0. The sum is rh(x,x') >= 0. []

## 5. End of the proof of Theorem E1

**5.1** *For |lam| <= 1 G_lam := (P+Q)/2+lam(P-Q)/2 is injective on X^ off a null set, and Z_lam = G_lam^{-2} is in EMB, c(Z_lam) = c_*-lam R.* For |lam| = 1 this is section 2. Let |lam| < 1, x, y in X_* n X_0, A = (P+Q)(x)/2-(P+Q)(y)/2, B = (P-Q)(x)/2-(P-Q)(y)/2. Then |A|^2-|B|^2 = rh(x,y) >= 0. If G_lam(x) = G_lam(y), then |A| = |lam||B| <= |lam||A|, so A = B = 0, P(x) = P(y), x = y. So N_{G_lam} <= 1 in (1.2): int_{X^}h(G_lam)|G_lam'|^2 <= int h dA for h >= 0. G_lam is odd; so Z_lam is a function on X, injective off a null set, and int_X h(Z_lam)|(Z_lam)_phi|^2 = (1/2)int_{X^}h(G_lam^{-2})4|G_lam|^{-6}|G_lam'|^2 <= int_C h dA. So Z_lam is an embedding (mu{Z_lam = z} = 0 because Z_lam is injective), by 2.5 it is in EMB, and c(Z_lam) = -2 times the coefficient of tau = -(p+p')-lam(p-p'). []

**5.2 (a), (c), (d).** By 3.3 all c(Z) are in the disc |c-c_*| <= R, and by 5.1 every point c_*-lam R, |lam| <= 1, occurs: (a). (c) is 3.3 and 5.1. (d): R = (1/2pi)int|(P-Q)'|^2 = 0 iff (P-Q)' = 0 iff P-Q is constant, that is 0 (odd). If R = 0, then EMB = {P^{-2}} (3.3). If R > 0, EMB has more than one element. Every embedding of (M,iota) is equivalent to exactly one element of EMB: its values at x_1 and x_2 are different (fact), it is injective and holomorphic in q near x_1, so there is exactly one Moebius map that carries the values to 0, oo and the derivative at q = 0 to 1; and a Moebius map that maps one element of EMB to another one fixes 0, oo and has the derivative 1 at 0, so it is the identity. So all embeddings are equivalent iff EMB has one element iff R = 0. []

**Theorem E1 is proved.** An additional formula: with c(Z_lam) in (3.2), D(y) = (1/4)|lam-e^{2i th}|^2 2 pi R, one gets
(5.1) E(Z_lam) = area of C\G_lam(X^) = (pi R/2)(1-|lam|^2).

## 6. Theorem E2

**6.1 The value at the atom.** Let eps be constant on V_+, m_1 = the residue of that one of the sets V_+, iota V_+ where eps = 1, and let Z be an embedding with Z(x_1) in C, Z = z_1+al(q+c q^2+O(q^3)) at x_1. Then
(6.1) C(nu_Z)(z_1) = -m_1 c/al.
Proof. On V_+ q_phi = q/m, so Cc nu_Z(Z) = eps/Z_phi = eps m/(qZ_q) = m_1/(al(q+2cq^2+...)). With z = Z-z_1 q = z/al-c(z/al)^2+..., so Cc nu_Z = m_1(1/z-c/al+O(z)). nu_Z is m_1 delta_{z_1} plus a measure that vanishes near z_1, and C(nu_Z)(z_1) is the value of its Cauchy transform at z_1. []
In particular C(nu_Z)(0) = -m_1c(Z) for Z in EMB. (In (iv) m is this residue m_1, the mass of the atom.)

**6.2 (i) <=> (ii).** The atoms of nu_Z are the end points in C. So a solution as in (i) is a nu_Z with Z(x_2) = oo and C(nu_Z)(Z(x_1)) = 0; Z = al Z_1+z_1 with Z_1 in EMB, and by (6.1) the condition is c(Z_1) = 0. By E1 (a) such a Z_1 exists iff |c_*| <= R, that is |p+p'| <= p-p'. nu(C) = -m_2 is not 0.
**(ii) <=> (iii).** |p-p'|^2-|p+p'|^2 = -4Re(p conj(p')) and p-p' >= 0.
**(ii) <=> (iv).** C(nu_Z)(0)/m_1-(c_*-c(Z)) = -c_* by 6.1, for every Z in EMB; so (iv) for one or for every Z says |c_*| <= R. For f = Z' o Z^{-1}, Z' in EMB, f(z) = z+(c(Z')-c(Z))z^2+... near 0, so f''(0)/2 = c(Z')-c(Z), and by E1 (a) these numbers fill the disc with the centre c_*-c(Z) and the radius R.
**6.3 (ii) <=> (v).** (dA(tau) is taken over the disc of X^ around x_1.) By (2.1) with w and with y_th, 2 int w Delta_th-D(w) = 2 int grad y_th.grad w-D(w) = D(y_th)-D(w-y_th). So the supremum over w in OO is D(y_th) = int y_th Delta_th (attained at y_th), and (v) says: for all th in [0,pi)
S_th := int (y_th+x_th)Delta_th dA(tau) = int u_th Delta(x_th)dA(tau) >= 0.
*S_th = 2 pi Re(e^{-2i th}p_th).* On {|tau| > r} in the disc (where u_th is harmonic and x_th = 0 near the outer boundary) Green's formula gives S_th = -int_{|tau|=r}(u_th d_rx_th-x_th d_ru_th)ds for small r. There x_th = Re(e^{-i th}/tau), u_th = x_th+f, f = Re(e^{-i th}p_th tau)+O(r^3), so with tau = re^{i al}
f d_rx_th-x_th d_rf = -(2/r)Re(e^{-i th}p_th e^{i al})Re(e^{-i th}e^{-i al})+O(r),
and the integral over the circle is -2 pi Re(e^{-2i th}p_th)+O(r^2). []
By (2.3) S_th = pi(Re(e^{-2i th}(p+p'))+(p-p')). This is >= 0 for all th iff |p+p'| <= p-p'. So (v) <=> (ii). (If (ii) fails, then for the th with S_th < 0 (v) is false for dl < -S_th.) []

**6.4 "=" in (ii).** Then |c_*| = R, so c = 0 is on the circle. If Z is balanced with Z(x_2) = oo, then Z = al Z_1+z_1, Z_1 in EMB, c(Z_1) = 0 (6.2), and by 3.3 Z_1 is unique. (If R = 0 = c_*, EMB has one element.) So Z is unique up to equivalence.

**6.5 "<" in (ii).** Then R > 0 and 0 = c_*-lam_0R with |lam_0| < 1. Let G = G_{lam_0}, K = C\G(X^): a bounded measurable set, K = -K up to a null set, |K| = (pi R/2)(1-|lam_0|^2) > 0 by (5.1). For a bounded even function mu, ||mu||_oo < 1, mu = 0 off K, let f_mu be the homeomorphic W^{1,2}_loc solution of f_{z^-} = mu f_z with f(z) = z+O(1/z) at oo (measurable Riemann mapping theorem). -f_mu(-z) is a solution of the same kind, so f_mu is odd: f_mu = z+a(mu)/z+b(mu)/z^3+..., and a, b depend holomorphically on parameters in mu, with
a(mu) = (1/pi)int_K mu dA+O(||mu||^2), b(mu) = (1/pi)int_K mu z^2dA+O(||mu||^2).
*f_mu o G is an odd holomorphic function on X^ and (f_mu o G)^{-2} is in EMB:* by 1.4 (with G in place of G_0) f_mu o G is absolutely continuous along a.e. orbit, with (f_mu o G)_phi = f_z(G)G_phi+f_{z^-}(G)conj(G_phi) = f_z(G)G', since f_{z^-} = 0 a.e. off K and preimages of null sets are null sets; the same for psi, so it is holomorphic. It is injective off a null set, and int h(f_mu(G))|f_z(G)|^2|G'|^2 <= int_{C\K}h(f_mu)(|f_z|^2-|f_{z^-}|^2)dA <= int h dA (area formula for f_mu). As in 5.1, 2.5 it belongs to an element Z_mu of EMB.
f_mu(G) = 1/tau+(g_1+a(mu))tau+(g_3+b(mu)+a(mu)*const)tau^3+..., g_1 = -c/2 = 0. The functions 1 and z^2 are linearly independent in L^2(K); so there are even functions mu_1, mu_2 in span{1_K, conj(z^2)1_K} for which the matrix (int mu_i dA, int mu_i z^2dA) is the identity. The map (s_1,s_2) -> (a,b)(s_1mu_1+s_2mu_2) is holomorphic near 0 in C^2 with an invertible derivative at 0; so it takes all values (0,b), |b| < b_0. The corresponding Z_mu in EMB have c(Z_mu) = -2a(mu) = 0, so they are balanced, and the coefficients of tau^3 are g_3+b, so they are different. *So there are uncountably many inequivalent balanced embeddings with x_2 at oo.* []

**Theorem E2 is proved.**

## 7. Proposition 11 (a)

Both ends are isolated and eps is constant near both, so (6.1) holds at x_1 and at x_2 (with the natural coordinate of the end). Let L be a Moebius map for which L o Z has both end points L(0), L(oo) in C. Then beta := 1/L^{-1}(oo) is defined and not 0 or oo, and L(z) = A(z/(1-beta z))+B with A not 0. By (6.1) A and B do not matter for balance; let A = 1, B = 0.
*At x_1:* L(Z) = Z+beta Z^2+... = q_1+(c_1+beta)q_1^2+O(q_1^3). So L o Z is balanced at x_1 iff beta = -c_1.
*At x_2:* with Y = 1/Z = kap(q_2+c_2q_2^2+...), kap not 0,
L(Z) = 1/(Y-beta) = -1/beta - Y/beta^2 - Y^2/beta^3 - ... = -1/beta - (kap/beta^2)(q_2+(c_2+kap/beta)q_2^2+O(q_2^3)).
So L o Z is balanced at x_2 iff c_2 = -kap/beta.
If both hold, then beta = -c_1, c_1 is not 0 and c_1c_2 = kap. Conversely, if c_1c_2 = kap (so c_1 is not 0), then beta := -c_1 is not 0 and both conditions hold for L(z) = z/(1+c_1z). There are no other ends; so nu_{L o Z} has exactly the two atoms L(0) = 0 and L(oo) = 1/c_1, both in C, nu(C) = 0 because no end point is oo, and it is a solution iff it is balanced at both atoms. []

(Test: Z = z on the sphere without boundary, dW = m dz/z, q_1 = z, q_2 = 1/z: c_1 = c_2 = 0, kap = 1; no such L exists. This is right: nu = m(dl_a-dl_b) is not a solution.)

**Proposition 11 (a) is proved.**

## 8. Remarks

- *What is used.* From the input: existence of an embedding, different end points of different ends, existence and uniqueness of nu_Z and its atoms. From [C1a] ((S) and the definition of an embedding only): Z_phi not 0 a.e., injectivity on X, area formula, windows, orbits miss points. From [7U]: the scheme of sections 2 and 3, there for combs; it is written out here for odd functions on X^. Outside facts: Riesz' theorem, Weyl's lemma, area formula for approximately differentiable maps, Egorov, measurable Riemann mapping theorem (only 6.5). Property (P) is not used directly. In E1 M may have further ends.
- *The value at the second end.* Z(x_2) = oo for Z = P_th^{-2}, G_lam^{-2}, f_mu(G)^{-2} is proved in 2.5 for an isolated x_2 and in 2.6 for every x_2 if there is a branch and only finitely many ends (E2). In E1 without these assumptions I use (2.4), read off from the definition of an end ("looks far out like a half-infinite cylinder"), which I know only in the short form of the sheet.
- *The point that is new compared with domains in the plane* is Theorem 4. For domains |P'-Q'| < |P'+Q'| and the injectivity of G_lam, |lam| < 1, follow from the argument principle on the boundary curves. Here there are no boundary curves and only a.e. statements for each single th. The proof uses the injectivity of P_th for countably many th, windows, and a Sard-type argument for the first zero of rh on an orbit (Lemma 4.2), then connectedness, then the degree of Pi'.
- *For an auditor:* Lemma 4.1 (uniformity in th), Lemma 4.2 (a), (b), 4.6, and (2.4).
- Numerical tests: section 0. Nobody else has checked this report.
