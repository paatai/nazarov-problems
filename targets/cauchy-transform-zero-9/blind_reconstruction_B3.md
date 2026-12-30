Curated by Paata Ivanisvili

# N054, Theorems B3, B3+, B3e (typical solutions: the surface determines the embedding up to Moebius maps): blind reconstruction

Input: blind_inputs/n054_B3.md (md5 50626c9baa51b460c5dd6a513c8a3d0a) and my own reports n054_C1a, 5B, 7B, 7U. Started 2:01 PM, this version 2:46 PM Pacific time, Dec 30, 2026.

| claim | verdict | level |
|---|---|---|
| B3: supp nu = C and Cc nu not 0 a.e. for typical nu in SS | PROVED (section 7) | 1 |
| B3: M(nu,theta) connected for all theta not in Theta(nu), typical nu | PROVED (sections 2-7) | 1 |
| B3: any two embeddings of M(nu,theta) differ by a Moebius map, all theta not in Theta(nu), typical nu | PROVED (sections 2-7) | 1 |
| B3+ for SP(B): embeddings of the comb of a typical nu are aZ_nu+b; P = Q | PROVED (sections 8-10) | 1 |
| B3+ for SP: the same | PROVED (sections 8-10) if (M) contains: the solutions on finitely many arcs are dense in SP (10.1) | 1 |
| B3e: SA, SA_0 closed; the statements of B3 for typical nu in SA and in SA_0 | PROVED (section 7) | 1 |

Sections: 0 refutation attempts and plan; 1-3 items, injectivity on orbits, partial integration; 4 cut-off in the plane; 5 local lemma; 6 compactness and stability; 7 B3 and B3e; 8 combs as flat surfaces; 9 motions; 10 B3+; 11 remarks.

## 0. Attempts to refute, and the plan

*Attempts to refute.* (1) theta runs through an uncountable set: a Baire argument for each theta alone is not enough, so all estimates below are uniform in theta. (2) A small change of nu in total variation can change the surface very much: long cylinders can be attached through slits of small length, so Cc nu is in general not in L^2(D) for any disc D, and mu(Z^{-1}(D)) = oo. So convergence nu_k -> nu_0 does not give convergence of the flat metrics in L^2; a cut-off is needed. (3) On Cantor sets of generation N with density dl, dl sqrt(N) -> oo, dl -> 0, the function F_k = Cc nu_k can become large near the whole Cantor set, whose length content is not small; so "F_k is close to F_0 except on discs with a small sum of radii" is false, and a cut-off along circles where |F_k| is large can cost too much. The stopping rule in section 4 (density of |nu| against the mean of F) avoids this. No counterexample was found; the theorems are proved below.

*Plan.* Elementary solutions have the property that all embeddings differ by Moebius maps. The main step is a stability theorem (section 6): if nu_k -> nu_0 in total variation, nu_0 elementary, and u_k are bounded functions of finite Dirichlet integral on the surfaces of nu_k, then u_k o Z_k^{-1} converges in measure to a W^{1,2} function on the plane. For u_k = an embedding the limit is a Moebius map, for u_k = 1_A, A invariant, it is a constant. Then Baire's theorem gives everything.

## 1. Conventions

[C1a] is my report n054_C1a_blind_reconstruction.md. An *item* (M,eps,Z;nu) consists of a flat surface with (S), a branch eps, an embedding Z of M and a finite complex measure nu with
(1.1) F(Z) = eps/Z_phi mu-a.e., F = 0 a.e. off Z(M), F = Cc nu.
By (BB2) every nu in SS, nu not 0, and theta not in Theta(nu) give the item (M(nu,theta),eps,Z_nu;e^{i theta}nu); by (BB5) the same for nu in SA. (I read (BB2) in this way: Cc(e^{i theta}nu) is the function F(Z_nu) of the paragraph "Branch, item", so it is 0 a.e. off Z_nu(M).) (P) and the formula for the jumps are not needed. Z = oo on a null set, and a.e. orbit misses oo [C1a, 1.1]; so Z is a map into C. (BB2): Z_phi is not 0 a.e.; there is M* = iota M* of full measure on which Z is injective modulo iota; for Borel h >= 0
(1.2) int_M h(Z)|Z_phi|^2dmu = 2 int_{Z(M)}h dA, int_M h(Z)|Z_phi|dmu = 2 int h|F|dA, int_M h(Z)dmu = 2 int h|F|^2dA.
So Z^{-1}(null set) is a null set, and functions u = u o iota on M correspond to functions U = u o Z^{-1} on Z(M); we put U = 0 off Z(M). M(D) = finite complex measures on an open set D with the total variation norm; C denotes constants that do not depend on k.

*Functions with finite variation.* g : M -> {-1,0,1} has finite variation if on a.e. orbit g is a.e. equal to a function with locally finitely many jumps and the numbers of jumps in (0,1] have finite integrals Var_phi(g), Var_psi(g). Then D_phi g is the measure on M with D_phi g(w) = int_M sum_{0<s<=1}[jump of g(phi_.x) at s]w(phi_sx)dmu(x), |D_phi g| its variation; D_psi g in the same way.

## 2. Orbits have different images; jumps do not cancel

**Quoted from [C1a, 5.1, 5.5, 5.6, 6.4]** (this is the asymptotic linearity in (BB2); it holds for every flat surface with (S) and every embedding in C). For mu-a.e. x and all s_0 in R let y = phi_{s_0}x, z = Z(y), W_r(w) = phi_{s_0+rs}psi_{rt}x, w = s+it in Q = (-1,1)^2. There are a(r) not 0, a(r) -> 0, a(r/2)/a(r) -> 1/2 (r -> 0), and E_r in Q, |Q\E_r| -> 0, such that on E_r W_r is injective, mu(W_r(E')) = r^2|E'|, W_r(E_r) and iota W_r(E_r) are disjoint, Z(W_r(w)) = z+a(r)(w+o(1)) in measure, and |Z(W_r(E'))| = |a(r)|^2(|E'|+o(1)) uniformly in E' in E_r. So Z(W_r(E_r)) covers z+a(r)Q up to an area o(|a(r)|^2). The same for psi.

**Lemma 1.** *There is a set M_1 = iota M_1 of full measure such that for x,x' in M_1, s_0,s_0' in R: Z(phi_{s_0}x) = Z(phi_{s_0'}x') implies phi_{s_0'}x' in {phi_{s_0}x, iota phi_{s_0}x}. The same for psi.*

Proof. Let B_1,B_2,... be Borel sets that separate the points of M, g_i(p) = 1_{B_i}(phi_.p) in L^1(-l,l). M_1 is the set of the x for which the quoted facts hold and t -> g_i(psi_tx) is approximately continuous at t = 0 for all i and l [C1a, 1.2]. Let y = phi_{s_0}x, y' = phi_{s_0'}x', Z(y) = Z(y') = z, and let W_r, a; W'_r, a' belong to them. For small rho choose r,r' with |a(r)|,|a'(r')| in [rho,3rho]. The images of W_r and W'_{r'} both cover B(z,rho) up to an area o(rho^2). As Z is injective modulo iota on M*, for a set of w in E_r of measure >= pi/9-o(1) there is w' in E'_{r'} with W'_{r'}(w') = W_r(w) or = iota W_r(w). One of the two cases, say the first, occurs for infinitely many rho = rho_n -> 0 on a set of w of measure >= 1/7. The areas of the images and the measure preserving property show that r/r' stays between two positive constants. So for given n_0 and large n we can choose such w = s+it, w' = s'+it' for which rt and r't' are not in the exceptional sets (of measure o(r)) of the approximate continuity of g_1,...,g_{n_0}. From phi_{s_0+rs}psi_{rt}x = phi_{s_0'+r's'}psi_{r't'}x' we get
g_i(psi_{r't'}x')(a) = g_i(psi_{rt}x)(a+s_0-s_0'+rs-r's'), i <= n_0,
and in the limit 1_{B_i}(phi_ax') = 1_{B_i}(phi_{a+s_0-s_0'}x) for a.e. |a| < 1 and all i. So phi_ax' = phi_{a+s_0-s_0'}x for some a, that is y' = y. In the second case iota W'_{r'}(w') = phi_{-s_0'-r's'}psi_{-r't'}iota x'; the same argument with iota x', -s_0' gives iota y' = y. []

**Lemma 2 (no cancellation).** *Let g have finite variation, g o iota = -g. Then as measures on C*
(2.1) Z_*(|D_phi g|+|D_psi g|) <= 2|Z_*((D_phi+iD_psi)g)|.
Proof. D_phi g = J lam, lam = the measure that counts the jumps, J(y) = the jump at y (value after minus value before, along the orbit of y). lam is carried by the points phi_sx, x in M_1. As g o iota = -g and iota reverses the orbits, J(iota y) = J(y). By Lemma 1 J = j o Z on this set. So |Z_*(J lam)| = |j|Z_*lam = Z_*|D_phi g|, and the same holds for psi. The measures Z_*D_phi g and Z_*D_psi g are the real and the imaginary part of Z_*((D_phi+iD_psi)g). []

## 3. Partial integration; crossings

*Class W(M):* measurable u : M -> R^m, |u| <= 1, u o iota = u, absolutely continuous along phi and psi, u_phi, u_psi in L^2(M). For u in W(M) put U = u o Z^{-1} and b = ((u_phi+iu_psi)/(2 conj(Z_phi))) o Z^{-1} on Z(M), U = b = 0 off Z(M). (b takes the same value at x and iota x, since u_phi, u_psi, Z_phi change the sign under iota.) By (1.2)
(3.1) int|b|^2dA = (1/8)int_M(|u_phi|^2+|u_psi|^2)dmu.

**Lemma 3.** *Let (M,eps,Z;nu) be an item, e : C -> {-1,0,1} a Borel function with compact support, eF in L^2(C), g = eps e(Z) of finite variation, u in W(M). Then in the sense of distributions on C*
(3.2) d_{z^-}(eFU) = (1/4)Z_*(u(D_phi+iD_psi)g) + eFb, *in particular* d_{z^-}(eF) = (1/4)Z_*((D_phi+iD_psi)g),
*and therefore, by (2.1),* |d_{z^-}(eFU)-eFb| <= 2|d_{z^-}(eF)| *as measures.*

Proof. Let chi in C_c^oo(C). From Z_psi = iZ_phi we get (chi o Z)_phi+i(chi o Z)_psi = 2chi_{z^-}(Z)conj(Z_phi). By (1.1), (1.2), with v = u chi(Z),
int eFU chi_{z^-}dA = (1/2)int_M g u chi_{z^-}(Z)conj(Z_phi)dmu = (1/4)int_M g(v_phi+iv_psi)dmu - (1/4)int_M g chi(Z)(u_phi+iu_psi)dmu,
and the last term is -int chi eFb dA, since g = e(Z)F(Z)Z_phi. Here g in L^1 n L^2(M), because int|g|dmu = int g^2dmu = 2int e^2|F|^2dA; v is bounded, v_phi, v_psi in L^2(M). For a.e. x int_0^1(gv_phi)(phi_sx)ds = (gv)(phi_1x)-(gv)(x)-sum_{0<s<=1}[jump of g at s]v(phi_sx) (for a.e. x g is continuous at x and at phi_1x along the orbit). Integrate over M: the first two terms cancel, since gv in L^1(M). So int_M g v_phi dmu = -D_phi g(v); the same for psi. The case u = 1 is the second formula. (In u(D_phi+iD_psi)g the value of u at a jump is that of the continuous version of u along the orbit.) []

**3.1 Crossings.** Let q : C -> R be a Lipschitz function with constant 1, O a Borel set, and N_rho(x) the number of the s in (0,1] with q(Z(phi_sx)) = rho, Z(phi_sx) in O. The function s -> q(Z(phi_sx)) is absolutely continuous for a.e. x, so by the area formula in one variable and (1.2)
(3.3) int_al^be int_M N_rho dmu drho <= int_M 1{Z in O, al < q(Z) < be}|Z_phi|dmu = 2 int_{O n {al<q<be}}|F|dA.
The same for psi. The indicator function of {q(Z) < rho} jumps along an orbit only at such points.

## 4. A cut-off in the plane

**Lemma 4.** *Let D = B(p,R), R <= 1, D_1 = B(p,R/2), Phi holomorphic near the closure of D without zeros there. Let H_k in L^1(D), H_k -> Phi in L^1(D), d_{z^-}H_k = pi tau_k, tau_k in M(D), dl_k = |tau_k|(D) -> 0. Then for large k there are z_{kj} in D_1, r_{kj} > 0 (j = 1,2,...) such that for all rho_{kj} in (5r_{kj},10r_{kj}) and G_k = D_1 \ U_j B(z_{kj},rho_{kj})*
(a) |D_1\G_k| -> 0, int_{G_k}|H_k-Phi|^2dA -> 0; (b) sum_j (1/r_{kj})int_{B(z_{kj},10r_{kj})}|H_k|dA <= C dl_k.

Proof. We drop k. H = Cc tau+Phi_k in D, Phi_k holomorphic, Phi_k -> Phi uniformly with the derivatives on B(p,3R/4). For z in D_1, 0 < r < R/4 let m(z,r) = |tau|(B(z,r)) and let f(z,r) be the mean of H over B(z,r). For w in C the mean of 1/|zeta-w| over B(z,r') is <= 2/r'. In B(z,r) H-Cc(tau|B(z,r)) is holomorphic; so
(4.1) |f(z,r)-f(z,r')| <= 4m(z,r)/r' for r/2 <= r' <= r.
Let kap = 1/100, fix r_0 < R/8, and put r(z) = max{r in (0,r_0] : m(z,r) >= kap r|f(z,r)|}, r(z) = 0 if there is no such r (the maximum exists: open discs, f is continuous in r). For r in [r_0/40,r_0] |f(z,r)| >= |Phi_k(z)|-2dl/r is >= c > 0 for large k, but m <= dl; so r(z) < r_0/40 for large k. For r(z) < r' <= r <= 2r', r <= r_0, (4.1) gives |f(z,r)-f(z,r')| <= 8kap|f(z,r)|, so
(4.2) 0.92|f(z,r)| <= |f(z,r')| <= 1.08|f(z,r)|, and by iteration c r^{1/4} <= |f(z,r)| <= C r^{-1/4} for r(z) <= r <= r_0
(log_2 1.08 < 1/4, log_2(1/0.92) < 1/4; c, C depend on Phi and r_0). Therefore
(4.3) m(z,r) <= C r^{3/4} for r(z) < r <= r_0, and, with a larger C, for all r > r(z).
By Vitali's lemma there are z_j in D_1, r_j = r(z_j) > 0 such that the B(z_j,r_j) are disjoint and the B(z_j,5r_j) cover {z in D_1 : r(z) > 0}. So r(z) = 0 on G, and (4.3) holds there for all r > 0.

*(b)* Let z = z_j, r = r_j, f = |f(z,20r)|. On B(z,20r) H = Cc(tau|B(z,20r))+h, h holomorphic, |h(z)| <= f+m(z,20r)/r <= 2f. For zeta in B(z,10r)
|h(zeta)-h(z)| <= Cr+sum_{i>=0} 20r (2^i 20r)^{-2} m(z,2^{i+1}20r).
For 2^{i+1}20r <= r_0 the i-th term is <= 2kap 2^{-i}(0.92)^{-i-1}f, because m(z,s) <= kap s|f(z,s)|; the other terms have a sum <= Cr. By (4.2) r <= Cr^{1/4} <= Cf. So |h| <= Cf on B(z,10r), and (1/r)int_{B(z,10r)}|H|dA <= C(m(z,20r)+rf) <= Crf <= Cr|f(z,r)| <= Cm(z,r). The discs B(z_j,r_j) are disjoint: (b).

*Area.* By (4.2) r_j^{5/4} <= Cr_j|f(z_j,r_j)| <= Cm(z_j,r_j); so sum_j r_j^2 <= sum_j r_j^{5/4} <= C dl.

*(a)* Let P(z) = int_D d|tau|(w)/|z-w|. We show int_G P^2dA <= C dl. As int_G P^2dA = int d|tau|(w)int_G P(z)|z-w|^{-1}dA(z), it is enough that int_G P(z)|z-w|^{-1}dA(z) <= C for all w in D. For rho = 2^{-i}2R, i >= 0, let A = {z in G : rho/2 <= |z-w| < rho}. If A is not empty, take z' in A; then |tau|(B(w,s)) <= m(z',2s) <= Cs^{3/4} for all s >= rho by (4.3). So
int_A P dA <= int d|tau|(w')int_{B(w,rho)}dA(z)/|z-w'| <= C rho|tau|(B(w,2rho)) + C rho^2 int_{|w'-w|>=2rho}d|tau|(w')/|w'-w| <= C rho^{7/4} + C rho^2 sum_{l>=1}(2^l rho)^{3/4-1} <= C rho^{7/4},
and int_A P|z-w|^{-1}dA <= C rho^{3/4}; the sum over i is <= C. Now |H-Phi| <= P+|Phi_k-Phi| gives (a). []

**Corollary 4.1.** *The numbers rho_{kj} in (5r_{kj},10r_{kj}) can be chosen such that*
(4.4) sum_j int_{dB(z_{kj},rho_{kj})}|H_k||dz| <= C dl_k, ||d_{z^-}(1_{G_k}H_k)||_{M(D_1)} <= C dl_k.
*Every further condition that holds for all rho in (5r_{kj},10r_{kj}) but a set of measure <= r_{kj}/10 can be satisfied as well.*
Proof. By Fubini int_{dB(z,rho)}|H||dz| <= (C/r)int_{B(z,10r)}|H|dA for all rho in (5r,10r) but a set of measure <= r/10. For a.e. rho |tau|(dB(z,rho)) = 0, int_{dB(z,rho)}int d|tau|(w)/|zeta-w||d zeta| < oo and d_{z^-}(1_{B(z,rho)}H) = 1_{B(z,rho)}pi tau minus the measure H dz/2i on the circle (Green's formula for 1/(zeta-w), Fubini in w). So for n discs the variation of d_{z^-}(1_{D_1\(B_1 u...u B_n)}H) on D_1 is <= pi dl+(1/2)sum_j int_{dB_j}|H||dz|. n -> oo: the functions converge in L^1, and the variation is lower semicontinuous. []

**Remark.** The exponent 3/4 in (4.3) is not important; any bound |tau|(B(z,r)) <= Cr^al outside the discs, al > 0, gives (a).

## 5. The situation near a point of the plane

*Elementary* means here: nu_0 = (1/pi)d_{z^-}F_0, not 0, F_0 = R_0/rho_0 = Cc nu_0, rho_0 as in the input (finitely many disjoint C^1 arcs, Gam_0 = their union), R_0 rational with finitely many simple poles off Gam_0, F_0 = O(1/z). (R_0 = P is a polynomial for the elementary solutions without atoms.) Let E_0 be the finite set of the end points of the arcs, the zeros and poles of F_0 and oo. Let nu_k -> nu_0 in total variation, sig_k = nu_k-nu_0, t_k = ||sig_k|| -> 0, F_k = Cc nu_k, and let (M_k,eps_k,Z_k;nu_k) be items.

**Lemma 5.** *Every p in C\E_0 has a disc D' = B(p,R') with the following property. There are s : D' -> {1,-1}, a holomorphic function Phi without zeros in D' with F_0 = s Phi, and (for large k) e_k : D' -> {-1,0,1} with*
(5.1) e_kF_k -> Phi in L^2(D'), ||d_{z^-}(e_kF_k)||_{M(D')} -> 0, *and g_k = eps_k e_k(Z_k) (e_k = 0 off D') has finite variation.*

Proof. **5.1 Points off Gam_0.** Let B(p,2R) contain no point of Gam_0 and E_0, R <= 1, s = 1, Phi = F_0, D = B(p,R), H_k = F_k. Then d_{z^-}H_k = pi sig_k in D, H_k-Phi = Cc sig_k -> 0 in L^1(D), so Lemma 4 holds with dl_k <= t_k. Take R' in (R/4,R/2), rho_{kj} as in Corollary 4.1, e_k = 1_{G_k} on D'. This gives the first two parts of (5.1). By (3.3) (q = |z-z_{kj}|) we can also choose rho_{kj} such that the number of the times in (0,1] at which the orbits are on dB(z_{kj},rho_{kj}) has an integral <= (C/r_{kj})int_{B(z_{kj},10r_{kj})}|F_k|dA, and R' such that the number for dD' has a finite integral (for all k; a.e. R'). By Lemma 4 (b) the sum over j is finite. As eps_k has finite variation, g_k has finite variation.

**5.2 Points of Gam_0.** Let p in Gam_0\E_0. We choose coordinates and R <= 1 so that in B(p,10R) Gam_0 is the graph x_2 = gam(x_1) of a C^1 function with |gam'| <= 1/10 and there are no points of E_0. Let q(z) = x_2-gam(x_1), s = 1 where q > 0, s = -1 where q < 0. rho_0 changes the sign on Gam_0; so Phi = sF_0 is holomorphic in B(p,10R) and has no zeros. D = B(p,R).

*(a) Large values of Cc sig_k on Gam_0.* For x in Gam_0 n B(p,8R) let N_k(x) = sup_{r>0} r^{-2}int_{B(x,r)}|Cc sig_k|dA. We have N_k(x) <= C(C_*sig_k(x)+sup_r |sig_k|(B(x,r))/r), C_*sig = sup_r|C_r sig|: divide sig_k into the parts in B(x,2r) and outside. By the weak type estimate on Lipschitz arcs (BB6) H^1{N_k > et} <= Ct_k/et. Put et_k = t_k^{1/2}, S_k = {x in Gam_0 n B(p,8R) : N_k(x) > et_k}, h_k = H^1(S_k) <= Ct_k^{1/2}. N_k is lower semicontinuous, so S_k is relatively open. Let I_i (i = 1,2,...) be the components of S_k that meet B(p,4R), l_i = H^1(I_i), sum_i l_i <= h_k; for large k one end point x_i of I_i lies in Gam_0 n B(p,8R)\S_k. Let B_i = B(x_i,rho_i), rho_i in (3l_i,6l_i), E_k = D \ U_i B_i. As N_k(x_i) <= et_k,
(5.2) int_{B(x_i,6l_i)}|F_k|dA <= C l_i^2, int_{B(x_i,6l_i)}|Cc sig_k|dA <= 36et_k l_i^2.

*(b)* *H_k = s1_{E_k}F_k -> Phi in L^1(D) and ||d_{z^-}H_k||_{M(D)} -> 0.* H_k = 1_{E_k}Phi+s1_{E_k}Cc sig_k; this gives the first claim, because |U B_i| -> 0. By Fubini and (5.2) we can choose rho_i such that int_{dB_i}|Cc sig_k||dz| <= Cl_i. So ||d_{z^-}(1_{E_k}Phi)||_{M(D)} <= C sum_i l_i -> 0. For the other part let s_tau = s(z-i tau) = sgn(q-tau), Gam_tau = {q = tau}, 0 < tau < R. For a.e. tau |sig_k|(Gam_tau) = 0 and, as in the proof of Corollary 4.1,
||d_{z^-}(s_tau 1_{E_k}Cc sig_k)||_{M(D)} <= pi t_k+C sum_i l_i+int_{Gam_tau n D n E_k}|Cc sig_k||dz|.
Let 0 < t < R/10, N_t = {z in D : 0 < q(z) < t}. Choose points y_1,...,y_n of Gam_0 n B(p,2R), n <= CR/t, such that the discs B(y_m,2t) cover N_t. The part of Gam_0 near y_m that lies in B(y_m,2t) is an arc of length >= 4t. If it contains a point x not in S_k, then int_{B(y_m,2t)}|Cc sig_k|dA <= int_{B(x,4t)}|Cc sig_k|dA <= 16et_k t^2. If not, it lies in one I_i, l_i >= 4t, and B(y_m,2t) is contained in B(x_i,2l_i), so in B_i, and does not meet E_k. Hence
(5.3) (1/t)int_0^t int_{Gam_tau n D n E_k}|Cc sig_k||dz|dtau <= (C/t)int_{N_t n E_k}|Cc sig_k|dA <= C et_k.
So there are tau_n -> 0 for which the inner integral is <= Cet_k. As s_{tau_n}1_{E_k}Cc sig_k -> s1_{E_k}Cc sig_k in L^1(D), the lower semicontinuity of the variation gives ||d_{z^-}(s1_{E_k}Cc sig_k)||_{M(D)} <= pi t_k+C sum_i l_i+Cet_k -> 0.

*(c)* Apply Lemma 4 and Corollary 4.1 to H_k, and put e_k = s1_{E_k}1_{G_k} on D' = B(p,R'), R' in (R/4,R/2). Then e_kF_k = 1_{G_k}H_k, and the first two parts of (5.1) hold.

*(d) Finite variation.* Write g_k = eps_k s(Z_k)1_{E_k}(Z_k)1_{G_k}(Z_k)1_{D'}(Z_k). Along an orbit, at the times when Z_k is in the open set U B_i all this is 0. By (3.3), (5.2), Lemma 4 (b) and the choice of rho_i, rho_{kj}, R' (each condition excludes a small part of the intervals) the numbers of the times in (0,1] with Z_k on some dB_i, on some dB(z_{kj},rho_{kj}) n E_k, or on dD', have finite integrals: they are <= C sum_i l_i, <= C sum_j (1/r_{kj})int_{B(z_{kj},10r_{kj})}|H_k|dA, and C_k. So the function without the factor s(Z_k) has finite variation. Replace s by s_tau: the additional jumps occur when Z_k is in Gam_tau n E_k n D. By (3.3) with the function q/2 and (5.3) their number N_tau satisfies
int_0^t int N_tau dmu_k dtau <= C int_{N_t n E_k}|F_k|dA <= C int_{N_t}|F_0|dA+C int_{N_t n E_k}|Cc sig_k|dA <= Ct.
So there are tau_n -> 0 such that the functions g_k^n with s_{tau_n} in place of s have Var_phi+Var_psi <= C_k. As mu_k{x : g_k^n not = g_k} <= 2int_{G_k n {0<=q<=tau_n}}|H_k|^2dA -> 0 (H_k in L^2(G_k)), for a subsequence g_k^n(phi_.x) -> g_k(phi_.x) in L^1(0,1) for a.e. x; the essential variation is lower semicontinuous, and by Fatou's lemma g_k has finite variation; the same for psi. []

## 6. Compactness and stability

**Theorem 6.** *Let nu_0 be elementary (section 5), (M_k,eps_k,Z_k;nu_k) items, nu_k -> nu_0 in total variation, u_k in W(M_k), int(|(u_k)_phi|^2+|(u_k)_psi|^2)dmu_k <= C, U_k, b_k as in section 3. Then a subsequence of U_k converges in measure on every disc to a function U_0 in W^{1,2}_loc(C), |U_0| <= 1, grad U_0 in L^2(C), and b_k -> d_{z^-}U_0 weakly in L^2_loc(C\E_0).*

Proof. Cover C\E_0 by countably many discs D' of Lemma 5. In one of them Lemma 3 and (5.1) give
d_{z^-}(e_kF_kU_k) = be_k+e_kF_kb_k, ||be_k||_{M(D')} <= 2||d_{z^-}(e_kF_k)||_{M(D')} -> 0.
By (3.1) ||b_k||_{L^2(C)} <= C. So e_kF_kU_k is bounded in L^2(D') and d_{z^-}(e_kF_kU_k) in M(D'); hence it is precompact in L^1_loc(D') (after multiplication with a cut-off function it is a Cauchy transform of bounded measures). For a subsequence e_kF_kU_k -> V in L^1_loc and a.e., e_kF_k -> Phi a.e., b_k -> b_0 weakly in L^2(D'). As Phi has no zeros, U_k -> U_0 := V/Phi a.e. in D'. As e_kF_k -> Phi in L^2, e_kF_kb_k -> Phi b_0 weakly in L^1(D'). So d_{z^-}(Phi U_0) = Phi b_0, that is d_{z^-}U_0 = b_0 in L^2(D'). U_0 is real, so |grad U_0| = 2|b_0|. By a diagonal argument this holds in all these discs, and ||d_{z^-}U_0||_{L^2(C)} <= liminf||b_k||_{L^2(C)}. The points of E_0 n C have capacity 0 and U_0 is bounded; so U_0 in W^{1,2}_loc(C). []

**Corollary 6.1 (invariant sets).** *In the situation of Theorem 6 let A_k in M_k be invariant under phi, psi, iota. Then a subsequence of 1_{A_k} o Z_k^{-1} converges in measure on every disc to the constant 0 or to the constant 1.*
Proof. u_k = 1_{A_k} is in W(M_k) with u_phi = u_psi = 0. So b_k = 0, grad U_0 = 0, U_0 is constant with values in {0,1}. []

**Corollary 6.2 (embeddings).** *Let Z'_k be embeddings of M_k in S^2. There are Moebius maps T_k such that for a subsequence T_k o Z'_k o Z_k^{-1} -> id in measure on every disc.*
Proof. (i) *Limits.* Let T_k be any Moebius maps and u_k = T_k o Z'_k : M_k -> S^2 in R^3. T_k o Z'_k is an embedding ((E2) is conformally invariant). So u_k in W(M_k), int|(u_k)_phi|^2dmu_k <= 8pi, |(u_k)_psi| = |(u_k)_phi|. Let U_k -> U_0 as in Theorem 6. |U_0| = 1, because |U_k| = 1 on Z_k(M_k) and |D'\Z_k(M_k)| -> 0 (F_k = 0 a.e. off Z_k(M_k)). The complex structure of S^2 at the point n is X -> kap n x X, kap = 1 or -1 fixed. So (u_k)_psi = kap u_k x (u_k)_phi, u_k x ((u_k)_phi+i(u_k)_psi) = -i kap((u_k)_phi+i(u_k)_psi), hence U_k x b_k = -i kap b_k. In the limit U_0 x d_{z^-}U_0 = -i kap d_{z^-}U_0; the real and the imaginary part say
U_0 x d_1U_0 = kap d_2U_0, U_0 x d_2U_0 = -kap d_1U_0.
So d_1(U_0 x d_1U_0)+d_2(U_0 x d_2U_0) = 0: U_0 is a weakly harmonic map C -> S^2 of finite energy, hence smooth (BB6), and holomorphic by these equations. Because of the finite energy it extends to a holomorphic map S^2 -> S^2 of a degree d. By (3.1) 2pi d = int|d_{z^-}U_0|^2dA <= liminf int|b_k|^2dA <= (1/8)*2*8pi = 2pi. *So U_0 is constant or a Moebius map.*
(ii) *Normalization.* Let K_k = {|z| < 1} n Z_k(M_k), w_k = Z'_k o Z_k^{-1} : K_k -> S^2, and m_k = min_{b in S^2} med_{K_k}|w_k-b| (lower median with respect to the area), attained at b_k. m_k <= sqrt 2 (compare b and -b). m_k > 0, because otherwise Z'_k is constant on a set of positive measure, against (E3). Let R_k be a rotation of S^2 that carries b_k to the point 0 of C, and T_k = R_k/m_k. On at least half of K_k the chordal distance 2|zeta|/(1+|zeta|^2)^{1/2} of zeta = R_kw_k and 0 is <= m_k, so |zeta| <= m_k, |T_kw_k| <= 1. So oo is not the constant limit of a subsequence of T_kw_k. If T_kw_k -> c in C in measure, then |R_kw_k-m_kc| = o(m_k) and |w_k-R_k^{-1}(m_kc)| = o(m_k) on more than half of K_k, against the minimality of m_k. So by (i) T_kw_k -> T, T a Moebius map, for a subsequence. Replace T_k by T^{-1} o T_k. []

*The rotation theta.* For two measurable maps w, w' from a part of S^2 into S^2 let d(w,w') = int|w-w'|dA_{S^2}, where |w-w'| := 2 at the points where one of them is not defined; d is a metric for convergence in measure.

**Theorem 7 (stability).** *Let 𝒮 be SS, SA_0 or SA, nu_0 in 𝒮 elementary. For every eta > 0 there is r > 0 such that for all nu in 𝒮, ||nu-nu_0|| < r, all theta for which (BB2) ((BB5)) gives an item with the surface M = M(nu,theta) and the embedding Z_nu:*
(a) *for every embedding Z' of M in S^2 there is a Moebius map T with d(T o Z' o Z_nu^{-1}, id) < eta;*
(b) *for every invariant set A in M Z_nu(A) or S^2\Z_nu(A) has an area < eta on S^2;* (c) *the area of {Cc nu = 0} on S^2 is < eta.*
Proof. Otherwise there are nu_k -> nu_0, theta_k and Z'_k or A_k (or nothing, for (c)) for which one of the statements fails. For a subsequence e^{i theta_k} -> e^{i theta_0}, so e^{i theta_k}nu_k -> e^{i theta_0}nu_0 in total variation, and e^{i theta_0}nu_0 is elementary. The items (M(nu_k,theta_k),eps_k,Z_{nu_k};e^{i theta_k}nu_k) are as in Theorem 6. (a) contradicts Corollary 6.2, (b) Corollary 6.1. (c): Cc nu_k -> Cc nu_0 in L^1_loc, and Cc nu_0 is not 0 a.e. []

## 7. Theorems B3 and B3e

**7.1 The spaces are complete.** SS is closed in total variation (BB1). *SA and SA_0 are closed.* Let nu_n in SA, nu_n -> nu in total variation. By (BB5) the parts without atoms are nu_{n,c} = g_nH^1|_{E_n}, E_n countably rectifiable. ||nu_c-nu_{n,c}|| <= ||nu-nu_n||, so nu_c = gH^1|_E, E = U E_n, and g_n -> g in L^1(H^1|_E) (g_n = 0 off E_n). H^1-almost all of E lies in countably many Lipschitz arcs Gam_i. By (BB6) the principal values C(nu_n), C(nu) exist H^1-a.e. on Gam_i and H^1{x in Gam_i : |C(nu-nu_n)(x)| > t} <= C_i||nu-nu_n||/t. So for a subsequence C(nu_n) -> C(nu) and g_n -> g H^1-a.e. on E. For a.e. x in E with g(x) not 0 we have g_n(x) not 0 for large n, hence C(nu_n)(x) = 0 (nu_n in SA; |nu_{n,c}| and H^1 have the same null sets in {g_n not 0}), and C(nu)(x) = 0. The points without mass carry exactly |nu_c|; so nu in SA. nu -> nu({z}) is continuous, so SA_0 is closed. []

**7.2 Two changes of an elementary solution** nu_0 = (1/pi)d_{z^-}F_0. (i) *A new arc.* For c in C\(Gam_0 u E_0) and small h > 0 let kap_h(z) = (z-c)/((z-c-h)(z-c+h))^{1/2} with the cut [c-h,c+h], kap_h(oo) = 1. F_0kap_h is again of the same kind (one arc more, the numerator gets the factor z-c; the order at oo does not change). On the old arcs and atoms (1/pi)d_{z^-}(F_0kap_h) is kap_h nu_0, and kap_h -> 1 uniformly there; on [c-h,c+h] it has a density of modulus <= C|x-c|(h^2-|x-c|^2)^{-1/2}, with the integral <= Ch. So it tends to nu_0 in total variation as h -> 0, and it charges every neighbourhood of c.
(ii) *Total mass 0.* Let nu_0 have no atoms, F_0 = al/z+O(z^{-2}), al = nu_0(C). For large A > 0 let lam_A(z) = ((1-z/A)(1-z/2A))^{-1/2} with the cut [A,2A], lam_A(0) = 1. F_0lam_A = O(z^{-2}) is elementary with one arc more and the same numerator P (up to a factor), so (1/pi)d_{z^-}(F_0lam_A) is in SS. As A -> oo lam_A -> 1 uniformly on the old arcs, and on [A,2A] the variation is <= int_A^{2A}(C|al|/x+C_0/x^2)|(1-x/A)(1-x/2A)|^{-1/2}dx <= C|al|+C_0/A, C an absolute constant.

**7.3 Density.** The elementary measures in 𝒮 are dense in 𝒮: for SA and SA_0 this is (BB5) and (BB1). For nu in SS let nu_n be elementary without atoms, nu_n -> nu (BB1). nu_n(C) -> 0, so by 7.2 (ii) we may change nu_n such that nu_n in SS. (nu_0 = 0 can be omitted: 0 is the limit of c nu_0, c -> 0.)

**7.4 Baire's theorem.** Let 𝒮 be SS, SA_0 or SA, a complete metric space. For n in N let 𝒢_n be the union of the open balls (in 𝒮) around the elementary nu_0 in 𝒮, nu_0 not 0, with the radius r from Theorem 7 for eta = 1/n. 𝒢_n is open and, by 7.3, dense. For every disc B with rational data {nu in 𝒮 : |nu|(B) > 0} is open, and dense by 7.2 (i). So the intersection 𝒢 of all these sets is a dense G_delta in 𝒮. Let nu in 𝒢 and theta as in Theorem 7, M = M(nu,theta).
- supp nu = C. By Theorem 7 (c) Cc nu is not 0 a.e.; so C\Z_nu(M) is a null set.
- *M is connected.* For an invariant set A one of the sets Z_nu(A), C\Z_nu(A) is a null set, by (b) for all n. Preimages of null sets are null sets, so A or M\A = M\Z_nu^{-1}(Z_nu(A)) (up to a null set, A = iota A) is a null set.
- *Embeddings.* Let Z' be an embedding of M in S^2, w = Z' o Z_nu^{-1}, defined a.e. on S^2. By (a) there are Moebius maps T_n with T_n o w -> id in measure. If (T_n) had no subsequence that converges to a Moebius map, then for a subsequence there would be a, b in S^2 with T_n(zeta) -> a for all zeta not b; by (E3) w is not b a.e., so T_n o w -> a a.e., a contradiction. So for a subsequence T_n -> T, T o w = id a.e., and Z' = T^{-1} o Z_nu a.e. Hence any two embeddings of M differ by a Moebius map.
This holds for all theta not in Theta(nu) at the same time. **This proves Theorem B3 (𝒮 = SS) and Theorem B3e (𝒮 = SA, SA_0).** []

## 8. Combs as flat surfaces with a half-turn

**8.1 Definitions used here** (as in my reports n054_5B, 7B, 7U, quoted as [5B], [7B], [7U]; to be compared with Theorem 1 and (B) of the sheet). For nu in SP let m = nu(C), S = R/2 pi mZ. The *comb* of nu consists of measurable H : S -> R, a measure preserving involution tau of S without fixed points, and a symmetric J : S x S -> R with, for a.e. v,w,x,
(8.1) J(v,w) >= max(H(v),H(w)), J(v,w) <= max(J(v,x),J(x,w)), J(v,tau(v)) = H(v) = H(tau(v)), J(tau(v),w) = J(v,w),
and with property (T): for a.e. v and all e > 0 |{w : |w-v| < r, J(v,w) > H(v)+er}| = o(r), r -> 0.
Omega = {(u,v) : u > H(v)}, C_u(v) = {w : J(v,w) < u} is the class of v of the level u, S_C the circle that C becomes when its gaps are removed. An *embedding of the comb* is a measurable Z : Omega -> C with: (E1) Z(.,v) is locally absolutely continuous on (H(v),oo) for a.e. v; (E2) for a.e. u and all classes C of the level u Z(u,.) is a.e. equal on C to an absolutely continuous function on S_C with the derivative iZ_u; (E3) int int h(Z)|Z_u|^2du dv <= int h dA for Borel h >= 0; (E4) for a.e. v e(v) = lim_{u->H(v)}Z(u,v) exists and e(tau(v)) = e(v); (E5) Z(u,v) -> oo uniformly in v as u -> oo. *Facts:* nu has an embedding Z_nu with nu = e_*(dv/2pi), and for F = Cc nu [7B, Lemma 2, proof of 13']
(8.2) F(Z_nu)(Z_nu)_u = 1 a.e. on Omega, F = 0 a.e. off Z_nu(Omega).
For a.e. v_0 and all e > 0, as r -> 0 [5B, Lemma 5; 7B, section 2]: (g1) |{w : |w-w_0| < r, J(v_0,w) > H(v_0)+er}| = o(r) for w_0 = v_0 and w_0 = tau(v_0); (g2) |{w : |w-v_0| < r, |H(w)-H(v_0)| > er}| = o(r); (g3) |{w : |w-v_0| < r, |tau(w)-(tau(v_0)-(w-v_0))| > er}| = o(r).

**8.2 The double.** M^c consists of the points (u,v,sg), u >= H(v), sg = 1 or -1, where (H(v),v,sg) and (H(v),tau(v),-sg) are identified; mu = du dv on both sheets; iota(u,v,sg) = (u,v,-sg); eps(u,v,sg) = sg.
phi_s(u,v,1) = (u+s,v,1) while u+s > H(v), = (2H(v)-u-s,tau(v),-1) for u+s <= H(v); phi_s(u,v,-1) = iota phi_{-s}(u,v,1).
psi_t(u,v,1) = (u,v',1), v' = the point of the class C = C_u(v) with |C n (v,v')| = t mod |C|; psi_t(u,v,-1) = iota psi_{-t}(u,v,1).
These are measure preserving flows (after a change on null sets), iota phi_s = phi_{-s}iota, iota psi_t = psi_{-t}iota, eps o iota = -eps; eps has one jump on every phi-orbit and none on psi-orbits, and Var_phi(eps) = |S| < oo. For an embedding Z of the comb let Z(u,v,sg) = Z(u,v). Then Z_phi = sg Z_u, Z_psi = sg iZ_u = iZ_phi, and Z passes continuously through the fold by (E4). By (E1)-(E3) and [7B, Lemma 1] *Z is an embedding of M^c in C* in the sense of the input, and eps/Z_phi = 1/Z_u.

**Lemma 8.** *M^c satisfies (S2) and the first sentence of (S3), also with phi and psi exchanged.* (Only these parts of (S) are used in [C1a]; (S1) follows in the same way.)

Proof. *(phi, psi).* Let x = (u_0,v_0,1), v_0 as in (g1)-(g3), u_0 > H(v_0), v_0 a density point of C_0 = C_{u_0}(v_0); let l and om be given and om_1 = om/20. For small r the set N of the t in (-2r,2r) with
J(v_0,w) < H(v_0)+om_1r, |H(w)-H(v_0)| < om_1r, |tau(w)-(tau(v_0)-t)| < om_1r, w = v_0+t in C_0,
has a complement of measure <= om_1r, and so has the corresponding set at tau(v_0). For u > H(v_0)+om_1r v_0+N lies in C_u(v_0). So the coordinate th_u(w) = +-|C_u(v_0) n (v_0,w)| satisfies |th_u(w)-(w-v_0)| <= om_1r for |w-v_0| < 2r; the same at tau(v_0). Note psi_t(u,v_0,1) = (u,w,1) with th_u(w) = t. Let v_t be the point with th_{u_0}(v_t) = t, T = {|t| < r : v_t in v_0+N}, Sig = {|s| < l : |u_0+s-H(v_0)| > om_1r}.
Upper part, u_0+s > H(v_0)+3om_1r, t in T: h_t(s) = (u_0+s,v_t,1) = k_s(t') with t' = th_{u_0+s}(v_t), |t'-t| <= 2om_1r. Conversely k_s(t) = (u_0+s,w,1), th_{u_0+s}(w) = t; for all t in (-r,r) but a set of measure <= 5om_1r w = v_{t'} with t' in T, and k_s(t) = h_{t'}(s).
Lower part, u_0+s < H(v_0)-3om_1r: h_t(s) = (2H(v_t)-u_0-s,tau(v_t),-1). With s' = s+2H(v_0)-2H(v_t) this is a point of the level 2H(v_0)-u_0-s' > H(v_0)+om_1r, and J(tau(v_0),tau(v_t)) = J(v_0,v_t); so it is k_{s'}(t') with |s'-s| <= 2om_1r, |t'-t| <= 3om_1r. The converse is similar. This is (S3). (S2): h is injective on (-l,l) x T, since the v_t (t in T) are different, and k is injective on Sig x (-r,r), since |C_u(v_0)| > 2r for the levels u > H(v_0)+om_1r that occur, and different s give different points (u,sg). Both preserve the measure (tau and the rotations preserve dv).
*(psi, phi).* Let N(u) = |C_u(v_0)|. *For a.e. (u_0,v_0) N'(u_0) = 0.* For a.e. (v_0,w) the function j = J(v_0,.) has the approximate derivative 0 at w: if j(w) > H(w), then j(w') = j(w) for all w' with J(w,w') < j(w) by the ultrametric inequality, and by (T) these w' have density 1 at w; if j(w) = H(w), then H(w') <= j(w') <= max(j(w),J(w,w')) <= H(w)+er and H(w') >= H(w)-er for w' of density 1 ((T), (g2)). So (Federer 3.1.8 and the area formula) j maps a set of full measure onto a null set, N is a singular monotone function, N' = 0 a.e. Now let x = (u_0,v_0,1), N'(u_0) = 0, |C_0| > 0. The points psi_s phi_t x and phi_t psi_s x, |t| < r, |s| < l, lie on the level u_0+t; they are given by the coordinates s on the circles of C_{u_0+t}(v_0) and of C_0, and phi_t psi_s x stays on the sheet 1 if psi_s x = (u_0,w,1) with w in C_{u_0-r}(v_0), because H(w) <= J(v_0,w) < u_0-r. All these classes differ only by subsets of C_{u_0+r}(v_0)\C_{u_0-r}(v_0), which has measure o(r). So with Sig = {s : w in C_{u_0-r}(v_0)} we get |(-l,l)\Sig| = o(r), phi_t psi_s x = psi_{s'}phi_t x with |s'-s| = o(r) for s in Sig, and conversely. (S2) holds with every del < |C_{u_0-r_0}(v_0)|. []

*Consequence.* (M^c,eps,Z_nu;nu) is an item in the sense of section 1 for every nu in SP: (1.1) is (8.2), and Z_phi not 0, injectivity modulo iota, (1.2) and the facts quoted in section 2 are proved in [C1a, sections 3-6] for every flat surface with these properties and every embedding in C. So Theorem 6 and its corollaries hold for these items.

## 9. Motions: stability of positive solutions

A *motion* of size <= dl is here any map S : C -> C with |S(z)-z| <= dl(1+|z|) and |(S(z)-z)-(S(w)-w)| <= dl|z-w|; |S| = the smallest dl. This contains the rigid motions z -> e^{ial}z+a (|S| <= |al|+|a|) and the C^1-small diffeomorphisms; the wording of (M) was not available to me, so I treat this general case.

**Theorem 9.** *Theorem 6 and Corollaries 6.1, 6.2 remain true if nu_k -> nu_0 is replaced by ||nu_k-(S_k)_*nu_0|| -> 0 with motions S_k, |S_k| -> 0.*

Proof. Only Lemma 5 must be proved again. Let mu_k = (S_k)_*nu_0, sig_k = nu_k-mu_k, t_k = ||sig_k||, F_k = Cc mu_k+Cc sig_k. mu_k -> nu_0 weakly with equal variations, so Cc mu_k -> F_0 in L^1_loc. If p is not in Gam_0 u E_0, then Cc mu_k is holomorphic near p for large k, Cc mu_k -> F_0 uniformly there, d_{z^-}F_k = pi sig_k, and 5.1 is unchanged. Let p in Gam_0\E_0 and R as in 5.2 (with 20R in place of 10R). Near p Gam_k = S_k(Gam_0) is a Lipschitz graph x_2 = gam_k(x_1) with |gam_k'| <= 1/5; let q_k = x_2-gam_k(x_1), s_k = sgn q_k.

*(i) C(mu_k) -> 0 in L^2(Gam_k n B(p,8R)).* nu_0 has near p a bounded density on Gam_0, and C(nu_0) = 0 on Gam_0 because F_0 has opposite boundary values. For x in Gam_0, eps_k = S_k-id,
C(mu_k)(S_kx)-C(nu_0)(x) = p.v. int [1/(S_kx-S_ky)-1/(x-y)]dnu_0(y) = sum_{j>=1}(-1)^j p.v. int (eps_k(x)-eps_k(y))^j(x-y)^{-j-1}dnu_0(y).
For the part of nu_0 far from p this is O(|S_k|) uniformly; for the part near p these are Calderon commutators on a Lipschitz graph with L^2 norms <= (C|S_k|)^j (Coifman-McIntosh-Meyer), so the sum tends to 0 in L^2. (The two truncations of the principal value, |x-y| > r and |S_kx-S_ky| > r, give the same limit a.e., since S_k has a derivative along Gam_0 a.e.)
*(ii)* The maximal functions N'_k(x) = sup_r r^{-2}int_{B(x,r)}|Cc mu_k|dA are bounded in L^2(Gam_k n B(p,8R)) (BB6), and Cc mu_k has non-tangential limits C(mu_k) +- j_k there. So d_{z^-}(s_kCc mu_k) has on D the variation int_{Gam_k n D}|C(mu_k)||dz| -> 0, and s_kCc mu_k -> sF_0 = Phi in L^1(D).
*(iii)* Now repeat 5.2 with Gam_k, q_k, s_k, and with S_k^{bad} = {x in Gam_k n B(p,8R) : N_k(x) > et_k or N'_k(x) > Lam_k}, et_k = t_k^{1/2}, Lam_k = min(k,t_k^{-1/4}) (N_k as before, for sig_k). Then h_k = H^1(S_k^{bad}) <= C(t_k^{1/2}+Lam_k^{-2}), Lam_kh_k -> 0. At the end points x_i of the components the averages of |Cc mu_k| are <= Lam_k; so all sums over the discs B_i that were <= C sum l_i before are now <= C Lam_k sum l_i -> 0. (5.3) is unchanged. In (d) we need int_{N_t n E_k}|Cc mu_k|dA <= C_kt; this follows from int_{B(y_m,2t)}|Cc mu_k|dA <= 16t^2 N'_k(x) for x in Gam_k n B(y_m,2t) and N'_k in L^1. The rest is the same. []

## 10. Theorem B3+

**10.1 The space.** Let 𝒫 = SP u {0}, V_dl(nu) = {nu' in 𝒫 : ||nu'-S_*nu|| < dl for a motion S, |S| < dl}; these are the neighbourhoods of the topology in the theorem. For |S|,|S'| < 1/2 S is a homeomorphism of C (id plus a contraction), 1+|S o S'| <= (1+|S|)(1+|S'|), |S^{-1}| <= |S|/(1-|S|) (direct computation). So the V_dl are a countable base of a separated uniform structure, and 𝒫 is metrizable. (The same is true for a smaller class of motions that is a group and closed under limits, for example the rigid motions.)

*(i) 𝒫 is closed:* if nu_n in 𝒫, nu is a finite measure, ||nu_n-(S_n)_*nu|| -> 0, |S_n| -> 0, then nu in 𝒫. nu >= 0 and nu has no atoms (test with one point). nu_n = g_nH^1|_{E_n} (BB3), so up to a mass that tends to 0 nu is carried by the rectifiable sets S_n^{-1}(E_n) and absolutely continuous with respect to H^1; hence nu = gH^1|_E, E countably rectifiable. Let Gam be a C^1 arc (a graph with small slope), sig_n = nu_n-(S_n)_*nu. On Gam C(sig_n) o S_n -> 0 in measure (weak type estimate on the Lipschitz arcs S_n(Gam)). C((S_n)_*nu) o S_n - C(nu) is given by the kernels 1/(S_nx-S_ny)-1/(x-y); they are Calderon-Zygmund kernels with constants <= C|S_n| and bounded in L^2(Gam) with norms <= C|S_n| (Calderon commutators), so of weak type (1,1) from M(C) to L^{1,oo}(Gam) with norms <= C|S_n|. So C(nu_n) o S_n -> C(nu) in measure on Gam. The nu-measure of the x in Gam with C(nu_n)(S_nx) not 0 is <= ||sig_n|| -> 0. So C(nu) = 0 nu-a.e. on Gam, and countably many Gam are enough.

*(ii) 𝒫 is complete.* Let (after passing to a subsequence) ||nu_n-(S_n)_*nu_{n+1}|| < 2^{-n}, |S_n| < 2^{-n}, n >= 3. R_n = S_3 o ... o S_{n-1} converges uniformly on compact sets to a motion R, and S_n o S_{n+1} o ... = R_n^{-1} o R has a size <= C2^{-n}. ||(R_n)_*nu_n-(R_{n+1})_*nu_{n+1}|| < 2^{-n}, so (R_n)_*nu_n -> nu' in total variation. Put nu = (R^{-1})_*nu'. Then ||nu_n-(R_n^{-1}R)_*nu|| = ||(R_n)_*nu_n-nu'|| -> 0, and nu in 𝒫 by (i). So nu_n -> nu.

So Baire's theorem holds in 𝒫, in its open subset SP and in the relatively closed subset SP(B) of SP.

**10.2 Proof of the theorem.** Let 𝒜 be the set of the solutions in SP that fill finitely many disjoint arcs. For nu_0 in 𝒜 F_0 = Cc nu_0 = P/rho_0 with a polynomial P ([7B, Theorem F (a)], sheet), so nu_0 is elementary in the sense of section 5. *For every n there is r > 0 such that for all nu in SP n V_r(nu_0) and every embedding Z' of the comb of nu there is a Moebius map T with d(T o Z' o Z_nu^{-1}, id) < 1/n.* Otherwise there are nu_k, S_k, Z'_k with |S_k| -> 0, ||nu_k-(S_k)_*nu_0|| -> 0 for which this is false; but (M^c(nu_k),eps,Z_{nu_k};nu_k) are items, Z'_k gives an embedding of M^c(nu_k) (section 8), and Theorem 9 with Corollary 6.2 is a contradiction.
Let 𝒢_n be the union of the interiors of these sets V_r(nu_0), nu_0 in 𝒜. It is open and contains 𝒜. In SP(B) (the closure of the nu_0 in 𝒜 with arcs in B) 𝒢_n n SP(B) is dense by definition. In SP it is dense if
(10.1) 𝒜 is dense in SP *(this is taken from (M)).*
For nu in the intersection of all 𝒢_n and an embedding Z' of its comb we get, as in 7.4, a Moebius map T with Z' = T o Z_nu a.e.; by (E5) Z' and Z_nu tend to oo as u -> oo, so T(oo) = oo and Z' = aZ_nu+b. If nu in SP(B), then supp nu is compact and P, Q are embeddings with the expansion 1/q+O(q) [7U (a)]; so P = aQ+b, a = 1, b = 0: P = Q. **This proves Theorem B3+ for SP(B), and for SP with (10.1).** []

## 11. Remarks

- *What is used.* (BB1): SS is closed, density of the elementary solutions. (BB2), (BB5): existence of the item, Z_phi not 0, injectivity modulo iota, area formula, asymptotic linearity (the last three also in [C1a]). (BB3): only in 7.1 and 10.1. (BB4): definitions and facts in section 8, (10.1). (BB6): weak type estimate on Lipschitz arcs, L^2 bounds on Lipschitz graphs (only in sections 9, 10.1), principal values, regularity of weakly harmonic maps. Not used: Theorem B2, Hersch's lemma, property (P), the formula for the jumps in (BB2), the exceptional set Theta(nu) (only through the existence of the item).
- *More is proved than stated.* For typical nu in SS, SA_0, SA, SP(B) and all admissible theta every bounded function u = u o iota on M with u_phi, u_psi in L^2(M) is f(Z_nu) with f in W^{1,2}_loc(C), grad f in L^2(C). Indeed by Theorem 6 (argue by contradiction as in Theorem 7) for nu near an elementary nu_0 the function u o Z_nu^{-1} has a distance < 1/n in measure from a function f with |f| <= sup|u| and ||grad f||_2 <= C||u_phi||_2+C||u_psi||_2, and the set of these f is closed under convergence in measure.
- *The open point (10.1).* The wording of (M) in the sheet was not available to me (it is not in the section "Statement" of the sheet; I asked for it). Section 9 covers every notion of a motion for which S-id has a small Lipschitz constant. If only rigid motions z -> e^{ial}z+a are allowed, then (10.1) needs a check: the arcs of a positive solution on finitely many arcs are trajectories of the rational quadratic differential F^2dz^2, so they are analytic, and every limit in this topology is carried by countably many analytic arcs. I expect that SP contains solutions that are not (arcs of class C^{1,al} with small slits accumulating at them), so that in this case another dense set would be needed for SP. This is an expectation, not a proof. It does not concern SP(B), B3 and B3e.
- *Points for an auditor.* (1) Lemma 1: the asymptotic linearity at every point of a typical orbit is needed, because the jumps form a mu-null set. (2) Lemma 4: the stopping rule m(z,r) >= kap r|f(z,r)|; the cost of the cut is paid by |tau|, and outside the discs |tau| has growth r^{3/4}, which is enough for L^2. (3) 5.2 (b), (5.3): the smallness on Gam_0 is obtained from parallel curves, without using traces. (4) Theorem 6: b_k converges only weakly, e_kF_k strongly in L^2; this gives the equation in the limit. (5) Section 8: (S) for the double of a comb, with phi and psi exchanged, uses that u -> |C_u(v_0)| is a singular function.
- No numerical tests were made. I reread sections 1-7 once after writing, not sections 8-11; nobody else has checked them.
