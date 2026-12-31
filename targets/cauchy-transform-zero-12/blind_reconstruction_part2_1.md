Curated by Paata Ivanisvili

# N054, isolated ends, part 2 (Theorems E3, E4', E4): blind reconstruction

Input: blind_inputs/N054_isolated_ends_blind_L1_part2.md (md5 8a7bcb9acd687ac8dec9e52a22a8530d), its first part, and my own reports [C1a] = n054_C1a_blind_reconstruction.md, [E1] = n054_ends_blind_1.md. Started 8:35 PM, finished 8:54 PM Pacific time, Dec 30, 2026.

| claim | verdict | level |
|---|---|---|
| E3 (a) compactness of EMB, continuity of c_j, a_j | PROVED (sections 1, 2.1); for a non-isolated x_0 on a surface without a branch one property of an end is read off from its definition (1.3) | 1 |
| E3 (b1) | PROVED (2.3) | 1 |
| E3 (b2) | PROVED WITH CHANGES: a_0(Z) := -c_0/kap_0 must be added to the definition (2.2, 2.3); without it FALSE | 1 |
| E4' | PROVED (section 4) | 1 |
| E4 (i) <=> (ii) | PROVED (5.9, 5.10) | 1 |
| E4 (iii) if X° is connected | PROVED (5.11) | 1 |

Plan: 1 a Rellich lemma on M; limits of embeddings; the value at x_0. 2 E3. 3 the functions P_A, S_A, K_A: reproducing property, symmetry, area formula. 4 E4'. 5 E4: the kernel Gam(x,y) with Gam(x,y)(h(x)-h(y))^2 = -h'(x)h'(y).

## 1. Compactness

**1.1 Rellich lemma.** *Let f_n : M -> R^m, |f_n| <= 1, be absolutely continuous along a.e. orbit of phi and psi, int_M|grad f_n|^2dmu <= C. Then a subsequence converges a.e. on M to a function f of the same kind, and (f_n)_phi -> f_phi, (f_n)_psi -> f_psi weakly in L^2(M).*

Proof. By [C1a, 6.1] M is covered, up to a null set, by countably many charts h(s,t) = phi_s psi_t x_0, s in I, t in T, |I| <= del(x_0)/4 (injective, measure preserving). It is enough that (f_n o h) is totally bounded in L^2(I x T) for each chart. Let f be one of the f_n, r > 0 small. Divide I x T by a grid into squares I_l x J_m of side 2r. Fix a row J_m. For a.e. b in J_m n T the point q = psi_b x_0 is generic (for the null set where the versions of some f_n along phi and psi differ), and [C1a, 1.3, 1.5] says: for e > 0, r < r(q,e) there is T' in (-4r,4r), |(-4r,4r)\T'| <= er, such that for t_1, t_2 in T' and every interval I_l the lines s -> phi_s psi_{t_1}q, s -> phi_s psi_{t_2}q both meet the line t -> psi_t phi_{s~}q, up to shifts <= er of the parameters, for all s~ in I_l but a set of measure <= er. Let T_g(r,e) be the set of these b; |T\T_g(r,e)| -> 0 as r -> 0. For s, s' in I_l we go from phi_s psi_{t_1}q along the first line, then along the line s~, then along the second line, and take the mean over s~. By Schwarz, with I_l* the interval I_l enlarged by r,
(1.1) int_{I_l x J_m}|f o h - mean|^2 <= C r^2(int_{I_l* x J_m*}|f_phi o h|^2ds dt + int_{I_l}int_{|t|<4r}|f_psi(psi_t phi_s psi_b x_0)|^2dt ds) + C e r^2
(the last term contains the exceptional t). Now take the mean over b in J_m n T_g. Since h preserves the measure and the sets h(I x J_m) are disjoint, the sum over l, m of the means of the second integral is <= (C/r)int_{|t|<4r}int_M|f_psi(psi_t p)|^2dmu(p)dt <= C int_M|f_psi|^2. The rows with |J_m n T_g| < r/2 cover a part of T of measure e'(r) -> 0 (|T\T_g| -> 0 and Lebesgue's density theorem for T). So
sum_{l,m} int_{I_l x J_m}|f o h - mean|^2 <= C r^2 int_M|grad f|^2dmu + C e|I x T| + C|I|e'(r),
uniformly in f = f_n; the right side is small for small e and then small r. So f_n o h is close in L^2 to step functions on a fixed finite grid with values in the unit ball: (f_n o h) is totally bounded.
Let f_n -> f a.e. and (f_n)_phi -> F weakly in L^2(M) (subsequence). For chi in L^1 n L^2(M) int chi(x)(f_n(phi_sx)-f_n(x))dmu = int_0^s int chi(x)(f_n)_phi(phi_ax)dmu da; so f(phi_sx)-f(x) = int_0^sF(phi_ax)da for a.e. (x,s). The same for psi. []

(Unbounded functions, or functions with poles, are treated as maps into S^2 in R^3.)

**1.2 Limits.** *Let u_n : M -> S^2 be absolutely continuous along a.e. orbit, u_n o iota = u_n, (u_n)_psi = i(u_n)_phi, and int_X chi(u_n)|(u_n)_phi|^2 <= int_{S^2}chi dA+e_n(chi), e_n(chi) -> 0, for all chi in a dense set of continuous functions >= 0 on S^2, one of them positive. Then a subsequence converges a.e. to a map u with u o iota = u, u_psi = iu_phi and*
(1.2) int_X chi(u)|u_phi|^2 <= int_{S^2}chi dA for all Borel functions chi >= 0.
*If u is not constant, u is an embedding.*
Proof. 1.1 gives u_n -> u a.e., (u_n)_phi -> u_phi, (u_n)_psi -> u_psi weakly. The complex structure of S^2 is X -> kap n x X at n, so (u_n)_psi = kap u_n x (u_n)_phi, and strong times weak convergence gives u_psi = kap u x u_phi. chi(u_n)^{1/2}(u_n)_phi -> chi(u)^{1/2}u_phi weakly; so (1.2) holds for the chi of the dense set, then for all. By (1.2) and [C1a, 1.1] for each z a.e. orbit misses z under u or u = z on it; so {u = z} is invariant under the flows and iota, so it is null or full. If u is not constant, it is null for every z. []

**1.3 The value at a second end.** Let x_0 be an end and Z an embedding with Z(x_1) = 0, Z = q_1+O(q_1^2), which is the limit a.e. of Z_n in EMB. *Then Z(x_0) = oo.*
(a) *x_0 isolated.* See 2.1 below: Z_n -> Z uniformly near x_0 in the coordinate q_0.
(b) *x_0 not isolated.* Let X^ be the double cover for x_1, x_0 of the first input (the same for all elements of EMB), G_n = Z_n^{-1/2} on X^, odd, G_n = 1/tau+O(tau). Off a neighbourhood N_r of x_1 |G_n| <= C, since Z_n is injective and Z_n(N_r) contains a fixed neighbourhood of 0 (Koebe). 1.1 holds on X^, too: for a generic base point and small r the lifts of the two paths of a crossing end at the same point, because along the short transversal pieces Z_1 stays close to its values on the segment phi_s x, |s| < l, which are bounded away from 0 and oo. So G_n -> G a.e. for a subsequence, G is odd and holomorphic, G^{-2} = Z. Suppose z_0 = Z(x_0) is not oo; it is not 0 = Z(x_1), because the end points of different ends are different. Then Z'' = Z/(1-Z/z_0) is in EMB, so (Z'')^{-1/2} =: G'' is an odd function on X^, and k = G''/G is even, a holomorphic function on X, k^2 = Z/Z'' = 1-Z/z_0. k is injective off a null set, since k^2 is; for the same reason int chi(k)|k'|^2 <= int chi dA. So *k is an embedding of M with k(x_0) = 0, and k(X), -k(X) are disjoint up to null sets.* Hence k(X) has at 0 a density <= 1/2. On the other hand *the image of an embedding has density 1 at the end point of an end:*
- if M has a branch of finite variation and nu_k exists (finitely many ends, or condition (N)), then nu_k has an atom of mass m_0 not 0 at 0, so rCc nu_k(r zeta) -> m_0/zeta in L^1_loc as r -> 0; as Cc nu_k = 0 off k(X), the density of k(X) at 0 is 1;
- in general this is part of the definition of an end (A looks far out like a half-infinite cylinder, on which k is asymptotically a multiple of e^{+-(s+it)/m_0}), which I know in the short form of the sheet.
This contradiction proves Z(x_0) = oo. (This argument is shorter than [E1, 2.6] and can replace it.) []

## 2. Theorem E3

**2.1 Proof of (a).** Let Z_n in EMB, u_n = Z_n : M -> S^2. int_X|(u_n)_phi|^2 <= 4 pi, and 1.2 applies with e_n = 0: for a subsequence Z_n -> Z a.e. On V_1 = {|q_1| < rho_1} Z_n is injective, holomorphic, Z_n = q_1+O(q_1^2), without the value oo; by Koebe's theorem this is a normal family, so (subsequence) Z_n -> Z locally uniformly on V_1, Z = q_1+O(q_1^2). So Z is not constant, and by 1.2 it is an embedding, Z(x_1) = 0.
*At an isolated end x_j* (j = 0 included) Z_n and Z are injective holomorphic maps g_n, g of the disc {|q_j| < rho_j} (with the end point as value at 0) into S^2, g_n -> g a.e. Choose three points p_1, p_2, p_3 of the disc with g_n(p_i) -> g(p_i), g(p_i) different, and Moebius maps L_n with L_n(g_n(p_i)) = 0, 1, oo; L_n -> L, a Moebius map. The functions L_n o g_n omit 0, 1, oo on the disc without the p_i; by Montel's theorem they form a normal family there, and by the maximum principle (for L_n o g_n, 1/(L_n o g_n), as they are injective) also near the p_i. Every limit is L o g a.e.; so L_n o g_n -> L o g and g_n -> g locally uniformly on the disc, in the spherical metric. In particular the end points converge: Z(x_j) = lim Z_n(x_j), and Z(x_0) = oo if x_0 is isolated. If x_0 is not isolated, Z(x_0) = oo by 1.3 (b). So Z in EMB.
*Compactness and continuity.* Convergence a.e. of subsequences is convergence in measure (for a finite measure equivalent to mu), a metrizable topology; EMB is compact. If Z_n -> Z in EMB in this topology, then by the argument above (every subsequence has a further subsequence) Z_n -> Z locally uniformly at x_j. For j not 0 z_j = Z(x_j) is not oo (different end points), so the Taylor coefficients z_j, A_j, A_jc_j are continuous, A_j is not 0, and c_j, a_j = z_j-A_j/c_j in S^2 are continuous. If x_0 is isolated, 1/Z = kap_0(q_0+c_0q_0^2+...), and kap_0, c_0 are continuous. []

**2.2 The balance point; a definition that is missing in (b2).** Let Z be an embedding, x_j an isolated end with eps constant near it, L a Moebius map with L(z_j) in C. By [E1, 6.1] the measure of L o Z satisfies C(nu)(L(z_j)) = 0 iff the coefficient of q_j^2 in L o Z at x_j is 0. For z_j in C, L(z) = 1/(z-a), a not z_j:
L(Z) = L(z_j)+L'(z_j)A_j(q_j+(c_j-A_j/(z_j-a))q_j^2+...); so this holds iff a = z_j-A_j/c_j = a_j(Z), that is
(2.1) *L o Z is balanced at x_j iff L^{-1}(oo) = a_j(Z)*
(L affine: a = oo, c_j = 0). a_j(Z) is not z_j. The input defines a_j(Z) only for j not 0, but (b2) uses it for all j in J, so also for x_0, where Z(x_0) = oo. The definition must be
(2.2) a_0(Z) := -c_0/kap_0, where 1/Z = kap_0(q_0+c_0q_0^2+...) at x_0;
with it (2.1) holds for j = 0, too: with Y = 1/Z, L(Z) = 1/(1/Y-a) = Y+aY^2+... = kap_0(q_0+(c_0+a kap_0)q_0^2+...). *Without the end x_0 in (b2) the statement would be false:* for two isolated ends and J = {0,1} the condition for I in {1} is empty, but by [E1, Prop. 11 (a)] a solution with nu(C) = 0 exists only if c_1c_0 = kap_0 for some Z in EMB, that is a_1(Z) = -1/c_1 = -c_0/kap_0 = a_0(Z). (Example: M = two copies of C\{0}, dW = m dz/z, eps = 1 on one copy: EMB = {z}, c_1 = c_0 = 0, kap_0 = 1, a_1 = oo, a_0 = 0, and nu = m(dl_a-dl_b) is not a solution.)

**2.3 Proof of (b).** By (N) and Theorem 2 (a) of the sheet nu_Z exists for every embedding Z (J may be infinite), its atoms are the z_j in C, and C(nu_Z) = 0 at |nu_Z|-a.e. point without mass. So nu_Z is a solution iff C(nu_Z)(z_j) = 0 at all z_j in C.
*(b1)* An embedding with x_0 at oo is al Z+be, Z in EMB. By (2.1) with an affine L it gives a solution iff c_j(Z) = 0 for all j in J\{0}. So the condition is necessary. Let it hold, J\{0} = union of finite sets I_1 in I_2 in ..., x_1 in I_1, Z_n in EMB with c_j(Z_n) = 0 for j in I_n. By (a) a subsequence converges to Z in EMB, and by the continuity c_j(Z) = 0 for all j in J\{0}: Z gives a solution with x_0 at oo. (If x_0 is not isolated or eps is not constant near x_0, nothing changes: x_0 gives no equation; for Z(x_0) = oo see 1.3 (b), first item: here a branch and (N) are given.)
*(b2)* (with (2.2)). Let nu = nu_{Z'} be a solution with nu(C) = 0; then no end point of Z' is oo. There are Z in EMB and a Moebius map L with Z' = L o Z, and by (2.1) L^{-1}(oo) = a_j(Z) for all j in J. So all a_j(Z) coincide. Conversely let the condition hold. As in (b1) the sets {Z in EMB : a_j(Z), j in I, coincide} are closed (a_j is continuous, also for j = 0), not empty and decreasing in I; so there is Z in EMB with a_j(Z) = a for all j in J. a is not one of the z_j, j in J (a_j not z_j, and a_0 not oo = z_0). Let L be a Moebius map with L(a) = oo. All end points of L o Z are in C, so nu_{L o Z}(C) = 0, and by (2.1) it is balanced at all ends: a solution. []

**Theorem E3 is proved; in (b2) with the definition (2.2) of a_0.**

## 3. The functions P_A, S_A, K_A

X° contains the disc points; near a disc point y with the coordinate q all functions below are classical functions of q (at an isolated end they extend to q = 0). Fix the points y_1 = x_1, y_2, ... with disjoint discs {|q_i| < rho_i}; N_e = the union of the discs {|q_i| < e} at the poles that occur.

**3.1 HH and Dirichlet functions.** Let WW be the space of the real functions w on X, absolutely continuous along a.e. orbit, D(w) < oo, modulo constants. *WW and HH are Hilbert spaces*, and convergence in norm of functions normalized in the disc at y_1 (mean 0 there, resp. value 0 at y_1) implies, for a subsequence, convergence a.e. on X: this is [E1, 1.6] (convergence in the disc by Poincare's inequality; the set where a subsequence converges is invariant, hence everything). For f in HH, f(y_1) = 0, the functionals f -> bet_{il}(f) and f -> f(y_i) are bounded (closed graph; convergence a.e. and bounded Dirichlet integrals give locally uniform convergence in the discs). So *if k_n -> k weakly in HH, then all Taylor coefficients at all y_i converge, also the constant terms, if k_n(y_1) = k(y_1) = 0.*

**3.2 Existence of P_A.** Let x_A = sum_i chi_iRe(sum_l A_{il}q_i^{-l}), chi_i cut-off functions. Laplace(x_A) is smooth, with support in the discs, 0 near the y_i, and has the integral 0 over each disc. So w -> int w Laplace(x_A) is bounded on WW, and there is exactly one y in WW with int grad y.grad w = int w Laplace(x_A) for all w; u = x_A+y satisfies int grad u.grad w = 0 for all w in WW that vanish near the y_i. *Conjugate function:* as in [E1, 1.5], with an embedding Z_0 of M: the form h dz+conj(h)dz^-, h = -(u_psi+iu_phi)/(2 d_phi Z_0) at z = Z_0(x), is in L^2_loc and closed on S^2 without the points Z_0(y_i), and its periods around these points are the fluxes of u, which are 0. So it is exact, u has a conjugate function v on X, and P_A = u+iv. Uniqueness up to a constant: the difference of two such functions has a real part r in WW with int|grad r|^2 = 0.

**3.3 Linearity.** P_{cA} = cP_A for real c, P_{A+B} = P_A+P_B. Q_A = -iP_{iA} has the polar part A, and int grad(Im Q_A).grad w = 0 for w vanishing near the y_i. Hence S_{iA} = iS_A, K_{iA} = -iK_A: *S_A is linear and K_A antilinear in A*; S_A has the polar part A, K_A is in HH. P_A = S_A+K_A, Q_A = S_A-K_A.

**3.4 Boundary terms.** For functions f = sum A_lq^{-l}+sum_{l>=0} f_lq^l, g = sum B_lq^{-l}+sum_{l>=0} g_lq^l near q = 0, on |q| = e, with the derivative in the direction of growing |q|:
int Re f d_r(Re g)ds - int Re g d_r(Re f)ds = 2 pi Re sum_l l(A_lg_l-B_lf_l)+O(e),
int Re f d_r(Re f)ds = -pi sum_l l|A_l|^2e^{-2l}+O(e) (the mixed terms A_lf_l cancel),
and for B = 0: -int Re g d_r(Re f)ds = pi Re sum_l lA_lg_l+O(e), -int Im g d_r(Im f)ds = -pi Re sum_l lA_lg_l+O(e).
For holomorphic f, g grad Re f.grad Re g = grad Im f.grad Im g = Re(f_phi conj(g_phi)).

**3.5 Reproducing property.** *For g in HH: (3.1) <g,K_A> = pi(A,bet(g)), and (3.2) lim_{e->0} int_{X\N_e}(S_A)_phi conj(g_phi) = 0.*
Proof. As Re P_A satisfies the Neumann condition, int_{X\N_e}grad Re P_A.grad Re g = -int_{dN_e}Re g d_r(Re P_A)ds = pi Re(A,bet(g))+O(e); in the same way int_{X\N_e}grad Im Q_A.grad Im g = -pi Re(A,bet(g))+O(e). (Test functions: Re g times a cut-off function.) Half of the difference: Re<K_A,g> = pi Re(A,bet(g)); half of the sum: Re int_{X\N_e}(S_A)_phi conj(g_phi) -> 0. Put ig in place of g: Im<K_A,g> = -pi Im(A,bet(g)), and (3.2) for the imaginary part. []

**3.6 Symmetry.** *For polar parts A, B: (3.3) (B,bet(S_A)) = (A,bet(S_B)).* Proof. int_{X\N_e}grad Re P_A.grad Re P_B is symmetric and = -int_{dN_e}Re P_B d_r(Re P_A)ds. By 3.4 Re(A,bet(P_B)) = Re(B,bet(P_A)). As bet(Q_A) = -i bet(P_{iA}), Re(B,bet(Q_A)) = -Re(iB,bet(P_{iA})) is symmetric, too. So Re(B,bet(S_A)) is symmetric; put iA in place of A: (3.3), since both sides are complex linear in A. []

**3.7 Area formula.** *Let h be an embedding, r a rational function, g = r(h), with the polar part A at some of the points y_i (so r has poles only at the values h(y_i)), k = g-S_A. Then k in HH and*
(3.4) <k,k>+int_{S^2\h(X)}|r'|^2dA = <K_A,K_A>.
Proof. Let D_i(e) be the full disc {|q_i| < e}, U_e the union of the h(D_i(e)) at the poles. As h is injective off a null set, int_{X\N_e}|g_phi|^2 = int_{S^2\U_e}|r'|^2dA-int_{S^2\h(X)}|r'|^2dA, and by Green's formula in S^2\U_e the first integral is -int_{dN_e}Re g d_r(Re g)ds = pi sum l|A_{il}|^2e^{-2l}+O(e). In particular g has a finite Dirichlet integral off N_e, k in HH. In the same way (Neumann condition) int_{X\N_e}|(P_A)_phi|^2 = pi sum l|A_{il}|^2e^{-2l}+O(e). With P_A = S_A+K_A and (3.2) this gives int_{X\N_e}|(S_A)_phi|^2 = pi sum l|A_{il}|^2e^{-2l}-<K_A,K_A>+o(1), and with g = S_A+k and (3.2) int_{X\N_e}|g_phi|^2 = int_{X\N_e}|(S_A)_phi|^2+<k,k>+o(1). Compare. []

*Consequence:* for an embedding h with jets J, (A,bet(r_A(J))-bet(S_A)) = (A,bet(k)) = <k,K_A>/pi, so its modulus is <= <K_A,K_A>/pi: *(GI_n) holds for all n.* For h = 1/q_1+O(q_1) at x_1: h = S_{A_1}+k, <k,k> <= <K_{A_1},K_{A_1}>.

## 4. Theorem E4'

*Reading of the statement.* S_{A_1} and k are given up to constants; h = S_{A_1}+k is normalized by h = 1/q_1+0+O(q_1) at x_1. The Taylor coefficients of h at the ends of I and x_0 are the eta_{il}; "(B) up to 1/n" means |eta_{00}| <= 1/n (only in case (B1)) and |eta_{j0}eta_{j2}-eta_{j1}^2| <= 1/n for x_j in I, j not 1. In (B1) x_0 is not in I.

**4.0 (B) means balance.** Let h be an embedding, h = 1/q_1+O(q_1), Z = 1/h. At x_1 Z = q_1-eta_{11}q_1^3+..., c_1 = 0: balanced. At x_j with eta_{j0} not 0 Z = (1/eta_{j0})(1-(eta_{j1}/eta_{j0})q+((eta_{j1}/eta_{j0})^2-eta_{j2}/eta_{j0})q^2+...), eta_{j1} not 0, so c_j = 0 iff eta_{j0}eta_{j2} = eta_{j1}^2. If eta_{j0} = 0, then Z(x_j) = oo and the equation fails, since eta_{j1} is not 0. (B1) says in addition Z(x_0) = oo.

**4.1 (i) => the condition.** Let h be as in (i), k_0 = h-S_{A_1}, <k_0,k_0> <= <K_{A_1},K_{A_1}> (3.7). There are finite linear combinations k_m of the f_i with ||k_m-k_0|| -> 0 and <k_m,k_m> <= <K_{A_1},K_{A_1}> (multiply by numbers < 1 that tend to 1; if K_{A_1} = 0, then k_0 = 0, k_m = 0). Let h_m = S_{A_1}+k_m, normalized. By 3.1 the Taylor coefficients of h_m at x_0 and at the ends of I converge to those of h, so (B) holds for h_m up to errors -> 0. For a subsequence h_m -> h a.e.; the spherical derivative is |h_phi|_s^2 = 4|h_phi|^2/(1+|h|^2)^2. Off a neighbourhood N of x_1 (h_m)_phi -> h_phi in L^2, so |(h_m)_phi|^2 converges in L^1(X\N); on N h_m -> h uniformly as maps into S^2 with the derivatives in q_1. So int_X chi_l(h_m)|(h_m)_phi|_s^2 -> int_X chi_l(h)|h_phi|_s^2 <= int chi_l dA for every l, because h is an embedding. Given n take m large.

**4.2 The condition => (i).** For every n let k_n be as in the statement, h_n = S_{A_1}+k_n, normalized. By the integral condition with chi_1 = 1 and the others (for each l e_n(chi_l) <= 1/n for n >= l) 1.2 applies to u_n = h_n : M -> S^2: for a subsequence h_n -> h a.e., with (1.2). As ||k_n|| <= ||K_{A_1}|| and k_n is normalized at x_1, the k_n are bounded on compact subsets of the disc at x_1; so for a subsequence h_n -> h locally uniformly there, h = 1/q_1+O(q_1). So h is not constant, and by 1.2 *h is an embedding.* At another isolated end x_j h_n is holomorphic in |q_j| < rho_j, int|(h_n)_phi|^2 is bounded there, and h_n -> h a.e., h finite a.e. (h = oo is a null set). So h_n is bounded at some point, hence locally uniformly bounded, and h_n -> h locally uniformly near x_j: the Taylor coefficients converge, and h satisfies (B) exactly. By 4.0 this is (i). []

**Theorem E4' is proved.** (Property (R) and planarity (P) are not used here, except that embeddings exist.)

## 5. Theorem E4

*Reading.* J_1 = 1/q_1+sum_{l>=1}eta_{1l}q_1^l, J_i = sum_{l>=0}eta_{il}q_i^l (i > 1). "System of jets" and (GI_n) concern the first n points y_i and orders <= n; this is what I use in (ii), too (h = S_{A_1}+k normalized as in section 4). AA = union of the AA_n. q_j^{-m} also denotes the polar part q_j^{-m} at y_j. r_A is linear in A.

**5.1 Lemma (algebra).** *For a system of jets J put c_{il,jm}(J) = (q_i^{-l},bet(r_{q_j^{-m}}(J))) = l bet_{il}(r_{q_j^{-m}}(J)), l, m >= 1. Then, as formal series in u = q_i, v = q_j,*
(5.1) [-dl_{ij}(u-v)^{-2}+sum_{l,m>=1}c_{il,jm}(J)u^{l-1}v^{m-1}] (J_i(u)-J_j(v))^2 = -J_i'(u)J_j'(v).
*(If i or j is 1, multiply both sides by J_1^{-2} at the corresponding place; with W = 1/J_1 = q_1+O(q_1^3) all series are power series.) In particular c_{il,jm} = c_{jm,il}.*
Proof. The coefficients are rational functions of finitely many eta; so we may assume that the J_i converge. Fix u not 0 small, w = J_i(u). Let r = r_{q_j^{-m}}. The coefficient of v^{m-1} in -J_j'(v)/(w-J_j(v))^2 = -(d/dv)(1/(w-J_j(v))) is (circles around v = 0, |v| < |u|)
-(1/2 pi i)oint v^{-m}d(1/(w-J_j(v))) = (1/2 pi i)oint (w-J_j(v))^{-1}d(v^{-m}) = (1/2 pi i)oint (w-J_j(v))^{-1}d(r(J_j(v))),
because r(J_j(v))-v^{-m} and 1/(w-J_j(v)) are holomorphic at v = 0. With H = J_j(v) this is the integral of r'(H)/(w-H) around the only pole eta_{j0} (oo if j = 1) of r; the other residue is at H = w (r'(H)/(w-H) = O(H^{-2}) at oo for j not 1), so the value is r'(w). Multiply by J_i'(u): -J_i'(u)J_j'(v)/(J_i(u)-J_j(v))^2 = sum_m v^{m-1}(d/du)r_{q_j^{-m}}(J_i(u)), and r_{q_j^{-m}}(J_i(u)) = dl_{ij}u^{-m}+const+sum_l bet_{il}u^l. This is (5.1). []

**5.2 From quadratic to bilinear forms.** B_J(A',A) := pi(A',bet(r_A(J))-bet(S_A)) is bilinear, and symmetric by 5.1 and (3.3). (GI_n) says |B_J(A,A)| <= <K_A,K_A>. If this holds up to an error dl for |A| <= 1 (dl = pi/n for the error 1/n in (GI_n)), then, since 4B_J(A,A') = B_J(A+A',A+A')-B_J(A-A',A-A'),
|B_J(A,A')| <= (||K_A||^2+||K_{A'}||^2+dl)/2 for |A|, |A'| <= 1/2.

**5.3 Limit.** *Let J^(n) be systems of jets that satisfy (GI_n) up to errors dl_n -> 0 for |A| <= 1. Then for a subsequence B_{J^(n)}(A',A) -> B(A',A) for all A, A' in AA, B is bilinear and symmetric, |B(A',A)| <= ||K_{A'}|| ||K_A||, and c_{il,jm}(J^(n)) -> c_{il,jm} for all i,l,j,m.* Proof: diagonal sequence; in the limit |B(A,A')| <= (||K_A||^2+||K_{A'}||^2)/2 for small A, A'; insert stA, st^{-1}A', s small, divide by s^2 and minimize over t > 0. []

**5.4 Density.** *Let (R) hold and let every component of X° contain one of the points y_i. Then the K_A, A in AA, span a dense subspace of HH.* If g in HH is orthogonal to all K_A, then by (3.1) all bet_{il}(g) are 0, so g_phi = 0 on X°, a.e. on X, and g is constant. []

**5.5 The operator T.** In the situation of 5.3, 5.4 there is exactly one antilinear map T : HH -> HH with ||Tf|| <= ||f|| and <TK_A,K_{A'}> = B(A',A) for all A, A' in AA; and <Tf,g> = <Tg,f>. Proof. K_{A'} -> conj(B(A',A)) is well defined and linear on the span, of norm <= ||K_A||; Riesz gives TK_A, which depends linearly on A, while K_A is antilinear in A. Extend by continuity. []

**5.6 The kernel.** For x in X° fix a coordinate q_x of a small disc around x (for x near y_i take q_i-q_i(x)); A_x = the polar part 1/q_x at x. By (3.1) <g,K_{A_x}> = pi g'(x), g' = the derivative in this coordinate. For x, y in X°, x not y, let
(5.2) Gam(x,y) = (S_{A_y}+TK_{A_y})'(x).
By (3.3) (S_{A_y})'(x) = (A_x,bet(S_{A_y})) is symmetric in x, y, and (TK_{A_y})'(x) = <TK_{A_y},K_{A_x}>/pi is symmetric by 5.5. So Gam(x,y) = Gam(y,x), Gam is holomorphic in each variable off the diagonal (hence jointly), and near the diagonal, in one coordinate q, Gam(x,y) = -(q(x)-q(y))^{-2}+holomorphic. *Near (y_i,y_j)*
(5.3) Gam(x,y) = -dl_{ij}(q_i(x)-q_j(y))^{-2}+sum_{l,m>=1}c_{il,jm}q_i(x)^{l-1}q_j(y)^{m-1}, c_{il,jm} from 5.3.
Proof. Fix x near y_i, x not y_j, and expand Gam(x,y) = (S_{A_x}+TK_{A_x})'(y) at y = y_j: the coefficient of q_j(y)^{m-1} is (q_j^{-m},bet(S_{A_x}+TK_{A_x})), which is, by (3.3), (3.1) and 5.5, equal to (S_{q_j^{-m}}+TK_{q_j^{-m}})'(x) = -dl_{ij}mq_i(x)^{-m-1}+sum_l l bet_{il}(S_{q_j^{-m}}+TK_{q_j^{-m}})q_i(x)^{l-1}, and l bet_{il}(S_{q_j^{-m}}+TK_{q_j^{-m}}) = (q_i^{-l},bet(S_{q_j^{-m}}))+B(q_i^{-l},q_j^{-m})/pi = lim c_{il,jm}(J^(n)) by the definition of B_J. []

**5.7 Main identity.** *Let h be in S_{A_1}+HH, h = 1/q_1+0+O(q_1) at y_1, and suppose that for two indices i, j the series J_i^(n), J_j^(n) converge coefficientwise (constant terms included) to the Taylor (Laurent) series of h at y_i, y_j. Let C_i, C_j be the components of X° that contain y_i, y_j. Then*
(5.4) Gam(x,y)(h(x)-h(y))^2 = -h'(x)h'(y) for x in C_i, y in C_j, x not y, h(x), h(y) finite.
Proof. In (5.1) for J^(n) every coefficient of the product contains only finitely many eta and c; let n -> oo. By (5.3) the result is (5.4) as an identity of power series near (y_i,y_j) (after the multiplication by 1/h(x)^2, 1/h(y)^2 at y_1). Both sides are meromorphic on C_i x C_j off the diagonal, a connected set. []

**5.8 Consequence.** *Suppose (5.4) holds for all x, y in a union C of components of X° on each of which h is not constant. Then h is injective on C and h' has no zero there.* Proof. h has only the pole y_1. If h'(x) = 0, x in C, then by (5.4) Gam(x,y) = 0 for all y in the component of x with h(y) not h(x), hence for all y not x; but Gam(x,.) has a double pole at x. If h(x) = h(y), x not y, then (5.4) gives h'(x)h'(y) = 0: impossible. []

**5.9 (ii) => (i).** Let k_n be as in (ii), h_n = S_{A_1}+k_n, J^(n) the jets of h_n. ||k_n|| <= ||K_{A_1}||, so for a subsequence k_n -> k weakly; h := S_{A_1}+k, normalized. By 3.1 the jets of h_n converge at every y_i, constant terms included, to those of h. 5.3-5.5 apply (every component of X° contains one of the y_i), and by 5.7 (5.4) holds for all pairs of components. Let C be the union of the components on which h is not constant. By 5.8 h is injective on C; on the other components h_phi = 0. As X\X° is a null set (R),
int_X chi(h)|h_phi|_s^2 = int_{h(C)}chi dA <= int_{S^2}chi dA for all chi >= 0.
So (1.2) holds for h, and h is not constant (pole at y_1): by the last part of 1.2 *h is an embedding* (in particular every set {h = z} is a null set, so there are no components on which h is constant; here the connectedness of the surface is used). (B) holds for J^(n) up to 1/n, hence for h exactly. By 4.0 this is (i). []

**5.10 (i) => (ii).** Let h be as in (i), k_0 = h-S_{A_1}, <k_0,k_0> <= <K_{A_1},K_{A_1}> (3.7). By 5.4 there are finite linear combinations k_m of functions K_B, B in AA, with k_m -> k_0 in norm and <k_m,k_m> <= <K_{A_1},K_{A_1}> (as in 4.1). The jets of h are a system of jets: h is injective off a null set and holomorphic on X°, so it is injective on X° with h' not 0. They satisfy (GI_n) (3.7) and (B) (4.0). Given n, the jets of S_{A_1}+k_m at the first n points converge for m -> oo to those of h (3.1). So for large m they form a system of jets at these points, r_A(J) and its coefficients up to the order n depend continuously on J, uniformly for |A| <= 1, A in AA_n, and (GI_n) and (B) hold up to 1/n. []

**5.11 X° connected: (i) <=> (iii).** The points y_i are now the ends of I and x_0. *(i) => (iii):* the jets of h (3.7, 4.0). *(iii) => (i):* let J^(n) satisfy (GI_n) and (B). 5.3-5.5 apply with dl_n = 0 (X° has one component, it contains y_1). Let h = S_{A_1}+TK_{A_1}, h = 1/q_1+0+O(q_1) at y_1. r_{A_1}(z) = z, so by the definition of B
(5.5) eta_{il}^(n) = bet_{il}(r_{A_1}(J^(n))) -> bet_{il}(S_{A_1})+(1/pi l)B(q_i^{-l},A_1) = bet_{il}(h) for all i and all l >= 1.
For i = 1 there is no constant term; so J_1^(n) converges to the series of h at y_1. By 5.7 with i = j = 1 (5.4) holds on X° x X°; h is not constant, so by 5.8 h is injective on X°, h' not 0. As in 5.9 h is an embedding.
*The constant terms.* Let i > 1. In (5.1) for J^(n) with j = 1, W = 1/J_1 = v+O(v^3): the right side divided by (J_i-J_1)^2 is J_i'(u)W'(v)/(1-J_i(u)W(v))^2 = J_i'(u)(1+2J_i(u)v+O(v^2)). Its coefficient of u^0v^1 is 2 eta_{i0}^(n)eta_{i1}^(n) = c_{i1,12}(J^(n)). It converges to the same coefficient of Gam, which is 2h(y_i)h'(y_i) by (5.4) (h(y_i) is finite, since h is injective with its pole at y_1). As eta_{i1}^(n) -> h'(y_i), not 0, eta_{i0}^(n) -> h(y_i). So all jets of J^(n) converge to those of h, and (B) passes to the limit: h satisfies (B). By 4.0 this is (i). []

**Theorem E4 is proved** (reading of "system of jets" in (ii): at the points that occur in (GI_n) and (B)).

*Where the connectedness of X° is used in (iii):* only there (5.4) for the pair (1,1) gives the injectivity on all of X° and the constant terms at the y_i. For several components the constant terms of a mere system of jets are not controlled by this argument; in (ii) they are, because the jets come from one function on X. (I did not look for an example that (iii) is false if X° is not connected.)

## 6. Remarks

- *What is used.* From the input: existence of embeddings, different end points of different ends, X^ does not depend on the element of EMB; (N) and Theorem 2 (a) only in E3 (b). From [C1a]: windows, crossings (1.5), charts (6.1), orbits miss points, embeddings are injective with derivative not 0 a.e. From [E1]: 1.5, 1.6, 6.1. Outside facts: Koebe, Montel, Riesz, Hartogs.
- *One reservation (E3 (a), x_0 not isolated, surface without a branch):* the image of an embedding has density 1 at the end point of an end (1.3). With a branch (E3 (b)) this is proved. If x_0 is isolated, nothing is needed. In E4 and E4' x_0 is isolated.
- *Change in E3 (b2):* a_0(Z) must be defined by (2.2); without it the statement is false (example in 2.2).
- *For an auditor:* 1.1 (mean over the base point b, so that the vertical pieces have bounded overlap), 1.3 (b), 5.1, 5.6, 5.9.
- *Tests.* (5.1) and the symmetry of c_{il,jm} for random jets at three points, orders <= 3, in exact rational arithmetic: no violation. (3.1), (3.4) and (GI) on X = {|w| > 1}, h = w+0.8e^{0.9i}/w, A = the polar part 1/(w-c), c = 1.7+0.6i: <k,k>+(omitted area integral) = 0.620562 = <K_A,K_A> = pi bet_1(K_A); 0.130 <= 0.198.
- I reread sections 1, 2 and 5 once after writing, not sections 3 and 4. Nobody else has checked the report.
