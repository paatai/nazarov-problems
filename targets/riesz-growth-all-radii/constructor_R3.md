Curated by Paata Ivanisvili

> **Note after the checks (30 December 2026).** Hostile audit: VALID (`audit_hostile_R3.md`), seven small points C1-C7 (six cosmetic, one credit). Blind reconstruction: PROVED, also for d <= 19 (`blind_reconstruction_R3.md`). The text below is the audited text, unchanged (md5 d72fddf1113ea6479caa2e7d55634e59). The paper `paper/reflectionless-growth-all-radii` contains the proof with all fixes.

# N055: integers s >= 5 (constructor R, third report)

30 December 2026. [G] = `targets/riesz-growth-all-radii/constructor_G.md`, [G2] = `constructor_G2.md` (same folder), [H2] = `targets/riesz-growth-large-s/constructor_H2.md`, [R2] = `constructor_R2.md` (this folder), [Ref] = `targets/reflectionless-square-function/constructor_A.md`.

**Status: complete first version, checked only by the author.** It depends on [H2] and [G2] for the parts that are quoted.

The scheme of proof is that of [H2] (s = 4). New: (1) the mean form is used with the exponents s-b, s and b close to 2; it is then positive whenever the one-centre form of [R2, Section 2] is, so one condition, (C), suffices; (2) for s >= 5 the degenerate regime needs no small gain.

## 1. Claims

(C) s <= 5, or s >= d-3, or d <= 15.

**Theorem R3.** Let s >= 5 be an integer, d >= s+2, and let (C) hold; that is: s = 5 and d is arbitrary, or s in {d-3,d-2}, or d <= 15. Let mu != 0 be nice and reflectionless for the s-Riesz transform in R^d. Then lim_{R -> infinity}R^{-g}mu(B(0,R)) = infinity for every g < 2(s-1)/3.
Since 2(s-1)/3-s/2 = (s-4)/6 > 0, the answer to Question 10.4 is YES in these cases.

**Corollary (with [G2], [H2]).** For integers s in (1,d-1), s != 3, the answer to Question 10.4 is YES if s <= 5, or s >= d-3, or d <= 15.

Sections 2-4 hold for all real s in (3,d-1) with (C). Only Sections 5 and 6 need that s is an integer. (For non-integer s and b close to 2 the Liouville theorem of Section 5 is false, see Remark 5.3; there one needs b < 2(s-floor(s)), which is available under (P), see [R2], or for s < 4, see [H2].)

| No. | Statement | Status |
|---|---|---|
| R3.1 | positivity of the mean form for b close to 2 (2.1, 2.2) | [proof written], uses [Ref, Sections 3, 5], [R2, 2.1] |
| R3.2 | mean estimate, every centre (2.3, 2.4) | [proof written] |
| R3.3 | centre estimate, small gain (Section 3) | [proof written], uses [R2, 2.2] |
| R3.4 | first level: potential bound, thinness (Section 4) | [proof written], uses [R2, 5.1] |
| R3.5 | Liouville theorem for s = k with the weak a-priori bound h_{-b} (Section 5) | [proof written], modification of [H2, 6.1, 6.2], [G2, 14.1] |
| R3.6 | two levels, end of the proof (Section 6) | [proof written], follows [G2, 13, 15], [H2, 8] |

## 2. The mean form with b close to 2

Throughout 3 < s < d-1 and (C) holds. b in (3/2,2) is a fixed number, close to 2 (depending on d, s), such that s-b/2 is not an integer; note s-b > 1. We use [Ref, Theorem 4 and Sections 3.3-3.5, 5] with the exponents s-b (called s there) and s (called s' there), kappa = b, sigma = s-b/2. The numbers there are, for l >= 0, eta = xi/2 > 0, A_eta(x) = arg Gam(x+i eta) (continuous in x real, equal to the usual branch for x > 0),
 a_l = (l-1+b/2)/2, M_b = (s-b+1)/2 > 1, N = (d+1-s)/2 > 1, th_l = A_eta(a_l+M_b)+A_eta(a_l+N)-A_eta(a_l)-A_eta(a_l+M_b+N).

**Lemma 2.1.** If b is close enough to 2, then 0 < th_l < pi for all l >= 0, eta > 0, and [Ref, (3.6)] and hence [Ref, (3.7), (3.8)] hold for kappa = b.
Proof. th_l > 0 is proved in [Ref, 3.3] without any condition. For x > 0 let S(x;M',N) = A_eta(x+M')+A_eta(x+N)-A_eta(x)-A_eta(x+M'+N). For M_0 = (s-1)/2 this is the number S_l of [R2, 2.1] with a = x (there only a >= 0 is used). By [R2, (2.1)] and the case distinction there, S(x;M_0,N) <= pi-del_0 for all x >= 0, eta > 0, with del_0 = del_0(d,s) > 0: the right side of [R2, (2.1)] (second form) is a continuous function of eta, it is < pi for every eta > 0, and it tends to pi/2 for eta -> 0 and to 0 for eta -> infinity. Put e = (2-b)/4 > 0; so M_b = M_0+2e. For x >= 1/2, 0 < A_eta'(x) = sum_n eta/((x+n)^2+eta^2) <= C independent of eta.
*l >= 1.* a_l >= b/4 > 0, so th_l = S(a_l;M_b,N) <= S(a_l;M_0,N)+Ce <= pi-del_0/2 if e is small.
*l = 0.* a_0 = -e. As A_eta(-e) = A_eta(1-e)-arg(-e+i eta),
th_0 = th'+arg(-e+i eta), th' = A_eta(M_0+e)+A_eta(N-e)-A_eta(1-e)-A_eta(M_0+N+e), pi-arg(-e+i eta) = arctan(eta/e).
For e = 0 we have th' = S(0+;M_0,N)-pi/2 <= pi/2-del_0; so th' <= pi/2-del_0/2 for all eta > 0 if e is small. Also th' <= C_1eta for eta <= 1. If arctan(eta/e) >= pi/2-del_0/4, then th_0 <= pi-del_0/4. Otherwise eta <= C_2e, C_2 = C_2(del_0), hence arctan(eta/e) >= c_2eta/e >= 2C_1eta >= 2th' for small e, and pi-th_0 >= C_1eta > 0.
*(3.6) of [Ref].* For eta -> infinity its proof uses no condition. For eta -> 0, |k_l| >= c as there, and sin th_l >= c_leta: for l >= 1, c eta <= th_l <= C_leta (a_l > 0); for l = 0, pi-th_0 >= C_1eta and th_0 >= arg(-e+i eta)-C eta >= pi/4. In between use continuity and 0 < th_l < pi. (3.7), (3.8) of [Ref] follow from (3.6). QED

**Lemma 2.2 (coercivity).** For a finite measure nu put h_{-b}(nu) = int int_0^infinity theta_nu(x,r)^2r^b(dr/r)dnu(x), theta_nu(x,r) = r^{-s}nu(B(x,r)). Let nu have compact support and nu(B(x,r)) <= r^s for all x, r; W = K_{s-b}*nu, K_{s-b}(v) = v|v|^{-(s-b)-1}. Then W is bounded and Hoelder continuous, and
(2.1) h_{-b}(nu) <= C(d,s,b).(1/2)int int K(x-y).(W(x)-W(y))dnu(x)dnu(y).
Proof. This is [H2, Lemma 3.2] (there the exponents were 3 and s). In the normalization of [Ref] for the exponent s-b, (r^{-(s-b)}nu(B(x,r)))^2r^{-b} = theta_nu(x,r)^2r^b. For one fixed kappa the proof of [Ref, 5.3, 5.4] uses: sigma = s-b/2 is not an integer; the bound (iii) in 5.3 in the form At^{sigma-1/4} (sigma > 2); finiteness of H_kappa(eps) for eps > 0 (clear for finite nu). So [Ref, 5.4, (3.8)] give for nu_eps = nu*phi_eps
int int_eps^infinity theta_nu^2r^b(dr/r)dnu <= C int(K_{s-b}*nu_eps).(K*nu_eps)dnu_eps+Ceps^{-b}int_0^infinity Phi(r)om(r/eps)dr/r, Phi(r) = r^{2b}int theta_nu(x,r)^2dnu(x),
om(u) = min(u,u^{-a'}), a' > b. As Phi(r) <= C_nu min(r^{2b},r^{-2(s-b)}), the last term tends to 0 for eps -> 0. The measures nu_eps satisfy nu_eps(B(x,r)) <= Cr^s, so W_eps = K_{s-b}*nu_eps -> W uniformly, with uniform Hoelder bounds (exponent gam' < 1), and int int_{|x-y|<tau}|x-y|^{gam'-s}dnu_epsdnu_eps <= C_nu tau^{gam'}. So the first term on the right tends to the right side of (2.1). QED

**2.3. Conventions (those of [H2, 3.0, 3.1]).** mu is 1-nice (theta <= 1), reflectionless, mu != 0, 0 in E := supp mu; T is a large radius of a sequence with mu(B(0,T)) <= C_*T^g; M, a, t, q, F, **A** as in [G, 5.1, 5.2]. For |p| <= T/2^{13}, 0 < r <= T/4
D_T(p,r) = sum_{j>=0,2^jr<=T/4}2^{-j}theta(p,2^jr)+(r/T)theta(0,T/2).
q' in R^d and f_e: (0,T/16] -> (0,C_f] non-decreasing with f_e(lam r) <= C_f lam^2f_e(r) (lam >= 1) and |q+F(x)-q'| <= f_e(r) for x in E cap B(0,2r), r <= T/32 ("effective field"; basic example q' = q, f_e(r) = Car). D^e_p(r) = D_T(p,r)+C_f'f_e(max(|p|,r)), D^e = D^e_0; so
(2.2) D^e_p(lam r) <= Clam^2D^e_p(r) (lam >= 1), theta(p,r) <= D^e_p(r), D^e_p(r) <= CD^e(r) if |p| <= r, |q+F-q'| <= C_f'f_e(max(|p|,r)) on E cap B(p,2r).
For R <= T/64 and nu = chi_{p,R}mu there is V in L^infinity(nu), the weak limit of K_{s,del}*nu, with int V dnu = 0,
(2.3) V = V^{00}-chi_{p,R}(Q_{p,R}+(q+F-q')), |V^{00}(x)| <= C{e_R(x)+D_T(p,R)}, e_R(x) = R^{-1}int_0^{2R}theta(x,tau)dtau, and |V^{00}(x)| <= CD_T(p,R) if |x-p| <= R/2; |Q_{p,R}| <= C,
(2.4) (1/2)int int K(x-y).(X(x)-X(y))dnu dnu = int V.X dnu for bounded Lipschitz X and for X = W = K_{s-b}*nu.
(2.4) for W holds since W is Hoelder continuous with an exponent gam' > 0 and int int|x-y|^{gam'-s}dnu dnu < infinity. Put h(p,R) = h_{-b}(chi_{p,R}mu) and
g_R(x) = R^{-1}int_0^{2R}theta(x,r)dr+R^{-b}int_0^{8R}r^btheta(x,r)dr/r; so e_R <= g_R, |W| <= CR^bg_R on supp nu.

**Proposition 2.3 (mean estimate).** For every Lam >= 4s there is C = C(d,s,b,C_f,Lam) such that for |p| <= T/2^{13}, R <= T/64
(2.5) h(p,R) <= C{sum_{i>=0,8^iR<=T/64}8^{-Lam i}(8^iR)^bD^e_p(8^iR)^2mu(B(p,2.8^iR))+(R/T)^Lam T^{s+b}}.
Proof. This is [H2, Proposition 3.3] with s-3 replaced by b in the weights. By (2.1), (2.4), (2.3)
(2.6) h(p,R) <= C int|V||W|dnu <= CR^b{int_{B(p,2R)}g_R^2dmu+(D^e_p(R)^2+|Q_{p,R}|^2)mu(B(p,2R))}.
(i) For |x-p| <= 3R and r <= R, theta(x,r) is computed with chi_{p,8R}mu; for lam R <= r <= 8R, theta(x,r) <= C_lam D_T(p,R). By the Cauchy-Schwarz inequality on (0,lam R), and since 0 < 2-b < b,
(2.7) int_{B(p,3R)}g_R^2dmu <= Clam^{2-b}R^{-b}h(p,8R)+C_lam D_T(p,R)^2mu(B(p,3R)), 0 < lam <= 1.
(ii) Let Q_* >= 8^{s+1}, m_i = int chi_{p,8^iR}^2dmu, R_j = 8^jR, j = the first index with mu(B(p,8^{j+1}R)) <= Q_*m_j. Then mu(B(p,2R)) <= Q_*^{1-j}m_j. If 8^{j+1}R <= T/64, then int V dnu = 0 at the radius R_j and (2.3) give |Q_{p,R_j}|^2 <= C_*{m_j^{-1}int_{B(p,2R_j)}g_{R_j}^2dmu+D^e_p(R_j)^2}, and |Q_{p,R}-Q_{p,R_j}| <= Cint_R^{8R_j}theta(p,tau)dtau/tau <= C_*D_T(p,R_j) (as m_i <= Q_*^{-(j-i)}m_j). With (2.7)
|Q_{p,R}|^2mu(B(p,2R)) <= C_*Q_*^{-j}{lam^{2-b}R_j^{-b}h(p,8R_j)+C_lam D^e_p(R_j)^2m_j}.
If 8^{j+1}R > T/64, then mu(B(p,2R)) <= C_*(R/T)^{log_8Q_*}T^s, and h(p,R) <= CT^bmu(B(p,2R)) is bounded by the last term of (2.5) if log_8Q_* >= Lam.
(iii) Insert (i), (ii) in (2.6) (R^b <= R_j^b), multiply by 8^{-Lam i} at the radii 8^iR and sum over i with 8^iR <= T/64 (for 8^{i+1}R > T/64 use the trivial bound h(p,8^iR) <= CT^{s+b}). With log_8Q_* >= 2Lam and then lam small the terms with h on the right side are absorbed; all sums are finite because h(p,R) <= CR^{s+b}. QED

**Corollary 2.4.** Let eps' > 0. For T >= T_0(eps'), |p| <= T/2^{13}, 0 < R <= T^{1-eps'}, with C = C(d,s,b,C_f,eps'):
(2.8) h(p,R) <= CD^e_p(R)^3R^{s+b}, int_{B(p,3R)}g_R^2dmu <= CD^e_p(R)^3R^s, int_{B(p,3R)}g_Rdmu <= CD^e_p(R)^2R^s.
Proof. By (2.2) the i-th term of (2.5) is <= C8^{-Lam i+(4+b+s+2)i}D^e_p(R)^3R^{s+b}; as D^e_p(R) >= c_mu(R/T)T^{-s}, the last term of (2.5) is <= D^e_p(R)^3R^{s+b} if Lam = Lam(eps',s) and T are large. The others follow from (2.7) with lam = 1 and the Cauchy-Schwarz inequality. QED

## 3. The centre estimate and the small gain

S_p(R)^2 := int_0^R(r theta(p,r))^2dr/r.

**Proposition 3.1.** Let eps' > 0, T >= T_0, |p| <= T/2^{13}, 0 < R <= T^{1-eps'}. With C = C(d,s,b,C_f,eps')
(3.1) S_p(R) <= CR D^e_p(R).
*Moreover, if M = varpi t_*^{s+1}, 1 <= t_* <= R, D^e_p(R) <= C_1varpi R and varpi t_*^2 >= T^{-C_1}, then S_p(R) <= C(C_1)varpi t_*R.*
Proof. (It follows [H2, 4.2]; the form of [R2, Section 2] replaces [H2, Lemma 4.1].) Let p = 0 (translation), nu = chi_Rmu, X(x) = |x|^{1-s}x, psi_del(x) = 1-chi(x/del). (2.4) for the Lipschitz field psi_del^2X, and
psi psi(X-X) = psi^2X-psi^2X-(psi-psi)(psi X+psi X) (values at x, y as in [R2, Section 3]),
give B(psi_del nu) = int V.psi_del^2X dnu-E_del, where E_del consists of the terms (iii)-(v) of [R2, Section 3] and tends to 0 for del -> 0. By [R2, Lemma 2.2] (condition (C)) and del -> 0, S_p(R)^2 <= C int|V||x-p|^{2-s}dnu. With (2.3), D := D^e_p(R), m_1 := int_{B(p,2R)}|x-p|^{2-s}dmu, S := S_p(R),
(3.2) S^2 <= C(D+|Q_{p,R}|)m_1+CR^{2-s}int_{B(p,2R)}g_Rdmu
(g_R occurs only for |x-p| > R/2). As s > 2, dyadic annuli and the Cauchy-Schwarz inequality give
(3.3) m_1 <= C{r_1S+mu(B(p,2R))r_1^{2-s}}, 0 < r_1 <= R.
*The vector Q_{p,R}.* Let Lam_1 = Lam_1(s,eps',C_1) >= 3s+1 be large, and let j maximize 8^{-Lam_1i}mu(B(p,2.8^iR)) over all i >= 0 with 8^iR <= T/2^{10}; R_j = 8^jR. So mu(B(p,2R)) <= 8^{-Lam_1j}mu(B(p,2R_j)).
*Case 1: R_j <= T^{1-eps'/2}.* Then mu(B(p,2.8^iR_j)) <= 8^{Lam_1i}mu(B(p,2R_j)), and mu(B(p,2R_j)) >= c_mu'(R_j/T)^{Lam_1}, because the largest admissible ball contains B(0,1). So (2.5) with Lam = Lam(Lam_1,eps',s) large gives h(p,16R_j) <= CR_j^bD^e_p(R_j)^2mu(B(p,2R_j)), and by (2.7) int_{B(p,4R_j)}g_{2R_j}^2dmu <= CD^e_p(R_j)^2mu(B(p,2R_j)). int V dnu = 0 at the radius 2R_j gives |Q_{p,2R_j}| <= CD^e_p(R_j). For i <= j, mu(B(p,2.8^iR)) <= 8^{-Lam_1(j-i)}mu(B(p,2R_j)); hence |Q_{p,R}-Q_{p,2R_j}| <= Cint_R^{16R_j}theta(p,tau)dtau/tau <= CD_T(p,R_j), and
(3.4) |Q_{p,R}| <= CD^e_p(R_j) <= C8^{2j}D.
Moreover mu(B(p,2R)) <= C8^{-Lam_1j}R_j^sD^e_p(R_j) <= C8^{-(Lam_1-s-2)j}R^sD. (3.3) with r_1 = 8^{-2j}R gives |Q_{p,R}|m_1 <= C{RDS+8^{-(Lam_1-3s)j}R^2D^2}; with r_1 = R, D m_1 <= C{RDS+R^2D^2}; the last term of (3.2) is <= CR^2D^2 by (2.8). So S^2 <= C{RDS+R^2D^2}, which is (3.1).
*Case 2: R_j > T^{1-eps'/2}.* Then 8^{-j} = R/R_j <= (R/T)^{1/2} <= T^{-eps'/2}, so mu(B(p,2R)) <= C(R/T)^{Lam_1/2}T^s, while |Q_{p,R}| <= C and D >= c(R/T)T^{-s}. (3.3) with r_1 = R(R/T)T^{-s} gives |Q_{p,R}|m_1 <= CRDS+R^2D^2 if Lam_1 is large. The other terms are as before.
*The second statement.* All balls B(p,2.8^iR), 8^iR <= T/64, have masses <= M. (3.3) with r_1 = t_*: D m_1 <= Cvarpi R{t_*S+varpi t_*^3}, since Mt_*^{2-s} = varpi t_*^3. In Case 1, (3.4) and r_1 = 8^{-2j}t_*, mu(B(p,2R)) <= 8^{-Lam_1j}M give the same bound for |Q_{p,R}|m_1. In Case 2 take r_1 = T^{-C_1} <= varpi t_*R: |Q_{p,R}|m_1 <= C{varpi t_*RS+T^{-Lam_1eps'/2+s+C_1(s-2)}} <= C{varpi t_*RS+(varpi t_*R)^2} for large Lam_1. By (2.5) (D^e_p(8^iR) <= C8^{2i}varpi R; the last term is negligible for large Lam) and (2.7), int_{B(p,2R)}g_R^2dmu <= C(varpi R)^2M, so
R^{2-s}int_{B(p,2R)}g_Rdmu <= CR^{2-s}varpi RM = C(varpi t_*R)^2(t_*/R)^{s-1}.
Altogether S^2 <= C{varpi t_*RS+varpi^2t_*^3R+(varpi t_*R)^2}, and t_* <= R. QED

**Theorem 3.2 (small gain).** Let eps' > 0. There are beta in (0,1/4] and C, depending only on d, s, b, C_f, eps', such that for T >= T_0, |p| <= T/2^{13}, 0 < r <= R <= T^{1-eps'}
(3.5) theta(p,r) <= CD^e_p(R)(R/r)^{1-beta}.
Proof. This is [H2, Theorem 4.3]; its proof uses only (3.1) and (2.2). For completeness: let 0 < beta <= 1/4; the constants c_i, C, J_0 below do not depend on beta. Suppose Y_* := sup_{0<r<=R}theta(p,r)(r/R)^{1-beta} > C_2D^e_p(R). Choose r_* with D_*(r_*/R)^{1-beta} >= Y_*/2, D_* := theta(p,r_*). Then theta(p,tau) <= 2D_*(r_*/tau)^{1-beta} for tau <= R, D^e_p(R) <= (2/C_2)D_*(r_*/R)^{1-beta}, and for r_* <= r' <= R
(3.6) D^e_p(r') <= CD_*(r_*/r')^{1-beta}
(the terms with 2^jr' <= R by the bound for theta; the others sum up to <= C(r'/R)D^e_p(R); f_e is non-decreasing). Since theta(p,r) <= K^sD^e_p(R) for R/K <= r <= R, r_* < R/K if C_2 >= C_2(K). As S_p(r') >= cr_*D_* for r' >= 2r_*, (3.1) gives
(3.7) D^e_p(r') >= c_4D_*r_*/r' for 2r_* <= r' <= R.
Let L_b = e^{1/beta}, so (r_*/r')^{1-beta} <= e r_*/r' for r' <= L_br_*. If R <= L_br_*, (3.7) at r' = R contradicts D^e_p(R) <= (2e/C_2)D_*r_*/R for large C_2. So R > L_br_*. Let 2r_* <= r' <= 2^{-J_0}L_br_*. In D_T(p,r') the terms with j >= J_0 are <= 2^{-J_0}D_T(p,2^{J_0}r') <= C2^{-J_0}D_*r_*/r' by (3.6), and C_f'f_e(max(|p|,r')) <= D^e_p(R) <= (2e/C_2)D_*r_*/r'. For suitable J_0, C_2 it follows from (3.7) that one of the radii tau = 2^jr', 0 <= j < J_0, has tau theta(p,tau) >= c_5r_*D_*, so int_tau^{2tau}(r theta(p,r))^2dr/r >= c_6(r_*D_*)^2. Apply this to r' = 2^{1+J_0i}r_*, i = 0, 1, ...: there are >= c_7/beta admissible i, and the intervals [tau,2tau] overlap at most twice. By (3.1) and (3.6) at r'' = L_br_* <= R
(c_8/beta)(r_*D_*)^2 <= S_p(r'')^2 <= C(r''D^e_p(r''))^2 <= C(r_*D_*)^2(r''/r_*)^{2beta} = Ce^2(r_*D_*)^2,
which is false if beta is small. So (3.5) holds for a suitable beta. QED

## 4. The first level

**4.1.** Let g < s-1 and let eps_0 in (0,1/5] satisfy (1-eps_0)(s-1) > g. *There is no sequence T -> infinity with M = mu(B(0,T)) <= C_*T^g and t >= T^{1-eps_0}, and a > 0.* ([H2, 5.1].) For the basic example and R = T^{1-eps_0}/8 <= t, D^e(R) <= CMR^{-s} (aR <= at^{s+1}R^{-s}); (3.5) with p = 0, r = 1 gives c_mu <= CMR^{1-s}. (a > 0: [R2, Section 4].) So t < T^{1-eps_0} from now on. (3.5) with p = 0, R = t, r = 1, and D^e(t) <= Ca t give, with beta = beta(d,s,eps_0),
(4.1) c_mu <= Ca t^{2-beta}, hence t >= cT^{1/(2-beta)}, t^2/T >= cT^{beta/2}.
**4.2 (potential).** For eps' in (0,eps_0/2], T large, t <= rho <= T^{1-eps'}, x in B(0,2rho):
(4.2) theta(x,r) <= Ca t rho/r (0 < r <= 8rho), int_{|x-y|<4rho}|x-y|^{1-s}dmu(y) <= C(log T)a t rho.
Proof ([H2, 5.2]). R = 32rho, p = x: D^e_x(R) <= C(MR^{-s}+aR) <= CaR, at^2 = Mt^{1-s} >= cT^{1-s}; so S_x(R) <= Ca tR by the second part of 3.1 (varpi = a, t_* = t). theta(x,r) <= Cr^{-1}S_x(2r), and the integral is <= Cint_0^{8rho}theta(x,r)dr <= C(log T)^{1/2}S_x(8rho)+CT^{-2s-2}. QED
**4.3 (thinness).** With eps_1 = eps_0(s-1)/(2s), T_1 = T^{1-eps_1}, 0 < eps_2 <= eps_0/12, t_+ = T^{eps_2}t: by [R2, Proposition 5.1] there are orthogonal subspaces L_1, N_1, dim L_1 <= floor(s)+1, and b_1 in N_1 with
(4.3) |x_{N_1}-b_1| <= CT^{eps_1-1}r^2 for x in E, |x| <= r, t_+ <= r <= T_1; |b_1| <= CT^{eps_2/2}t.
(eps_1 may be replaced by any smaller positive number: the proof in [G, 6.2, 6.3] needs only s eps_1 <= (s-1)eps_0, eps_1+eps_2 <= eps_0.)

## 5. The Liouville theorem for s = k with the weak a-priori bound

Here s = k >= 4 is an integer and all measures live on R^k. For a finite measure om and kappa in (-2,2) let h_kappa(om) = int int_0^infinity theta_om(x,r)^2r^{-kappa}(dr/r)dom(x), theta_om(x,r) = r^{-k}om(B(x,r)).

**Proposition 5.1.** Let 0 < b < 2, 0 < A < 1, a' > 0, and let nu be a measure on R^k with
(L1) nu(B(p,r)) <= C_1rho^{-a'}(rho/r)^Ar^k for |p| <= rho, 0 < r <= rho, rho >= 1; (L2^-) h_{-b}(chi_rho nu) <= C_1rho^{k+b-3a'} for rho >= 1;
(L3) (1/2)int int K(x-y).(X(x)-X(y))dnu dnu = 0 for all X in Lip_0(R^k;R^k).
Then nu = 0.
**Lemma 5.2 (bootstrap).** *Under these hypotheses, for every kappa in (-b,0) there is C with h_kappa(chi_rho nu) <= Crho^{k-kappa-3a'} for all rho >= 1.*
Proof. This is [H2, Lemma 6.1] (there k = 4 and b = s-3 <= 1). By scaling (nu^rho(F) = rho^{a'-k}nu(rho F)) let rho = 1, om = chi nu, Phi(r) = int theta_om(x,r)^2dom(x), H_kappa(eps) = int_eps^infinity Phi(r)r^{-kappa}dr/r. Fix kappa_e in (-b,0), I = [-b,kappa_e], and let now eta_1 = (2-b)/2 in (0,1) if b >= 1, eta_1 = 1/2 if b < 1; w_kappa(u) = u^{2-eta_1} for u <= 1, u^{-kappa-eta_1} for u >= 1. We go through (a)-(d) of the proof in [H2].
(a) *Coercivity* H_kappa(eps) <= C_0{J_kappa(om_eps)+eps^{-kappa}int_0^infinity Phi(r)w_kappa(r/eps)dr/r}, J_kappa(om_eps) = int(K_k*om_eps).(K_{k+kappa}*om_eps)dom_eps, om_eps the mollification in R^{k+1}. [Ref] is used in R^{k+1} with the exponents k+kappa >= k-b > 2 and k: the larger one is k, so N = (k+2-k)/2 = 1 <= 2 and the multipliers are positive ([Ref, Theorem 4(c)]); sigma = k+kappa/2 stays in a compact subset of (k-1,k), so it is never an integer. All constants are uniform for kappa in I.
(b) *Mollification* |J_kappa(om_eps)-J^0| <= C_0eps^{-kappa}int Phi(r)w_kappa(r/eps)dr/r, J^0 = (1/2)int int K(x-y).(F(x)-F(y))dom dom, F = K_{k+kappa}*phi_eps*phi_eps*om. As in [H2] this is reduced to Schur's test for the kernel k(X,Y) = exp(-X-kappa Y-(Y-X)_+)exp(al(X+Y)/2), X = log(t/eps), Y = log(r/eps) >= 0, al = kappa+eta_1. For Y <= X it is exp(-(1-al/2)X-(kappa-al/2)Y), and on Y = X it equals exp(-(1-eta_1)X); for Y >= X it is exp((al/2)X-(1+kappa-al/2)Y), where 1+kappa-al/2 = 1+(kappa-eta_1)/2 >= (2-b-eta_1)/2 > 0, and on X = Y it equals exp(-(1-eta_1)Y). The exponents are linear and negative at both ends of the range of the inner variable, so the four integrals of Schur's test are bounded. For the parts (ii), (iii) one needs 2+2kappa-al = 2+kappa-eta_1 >= 2-b-eta_1 > 0.
(c) *Zero field* |J^0| <= C_4(H_kappa(eps)^{1/2}+1): unchanged, with Theta(x) = int_0^{100}theta_nu(x,t)^2t^bdt/t; one needs b > 0, b < 2 and 2-kappa-b > 0, which holds since kappa < 0.
(d) *Induction.* From (a)-(c) H_kappa(eps) <= C_0eps^{-kappa}int Phi(r)w_kappa(r/eps)dr/r+C_4 for kappa in I, 0 < eps <= 1. As in [H2] there is gam_0 > 0 (depending on C_0, b, eta_1; one needs 2-b-eta_1-gam_0 > 0) such that int_0^1Phi(r)r^{gam_0-kappa}dr/r < infinity implies H_kappa(0+) <= C_4. H_{-b}(0+) < infinity by (L2^-). In steps of length gam_0 we reach kappa_e. QED
Proof of 5.1. [H2, Proposition 6.2], case s = k: for every small zeta > 0, h_{-6zeta}(chi_rho nu) <= C_zeta rho^{k+6zeta-3a'} and int(r^{-k}om(B(y,r)))^2dom(y) <= C_zeta r^{-6zeta} (0 < r <= 1) by 5.2. The proof given there modifies [G2, Proposition 14.1], which is written for every integer k >= 2; the number 4 plays no role: with zeta < min{(1-kappa_*)/12,gam_0/12} (kappa_*, gam_0 = the constants of [G2, 14.5, 14.6] for this k) all steps hold as they stand. QED

**Remark 5.3 (non-integer s).** Let k-1 < s < k, f = s-(k-1), and let nu = H^{k-1} restricted to a hyperplane of R^k. nu satisfies (L3) by symmetry, (L1) with a' = f and any A >= f, and (L2^-) if b > 2f (h_{-b} is finite exactly then). So for non-integer s the analogue of 5.1 is false if b > 2f. For b < 2f it is true for s in (3,4) by [H2]. For integers s the hyperplane has theta ~ 1/r and is excluded by A < 1.

## 6. Two levels: proof of Theorem R3

s = k >= 5 is an integer, d >= k+2, (C) holds. The structure is that of [G2, Sections 13, 15] and [H2, Section 8].
**6.1. Parameters.** Let g < 2(s-1)/3 and suppose that M = mu(B(0,T)) <= C_*T^g for a sequence T -> infinity. eps_0 = 1/5; as (1-eps_0)(s-1) = 4(s-1)/5 > g, 4.1 gives t < T^{4/5} and t^2/T >= cT^{beta/2}. Let eps_* in (0,1/100] be so small that g < 2(s-1)/3-eps_*(s+2); then eps_1 <= eps_*/(100s), eps_2 = eps_1; then a', eps_4 > 0 small. By 4.3 (with this eps_1) there are L_1, N_1, b_1, dim L_1 <= k+1, |x_{N_1}-b_1| <= CT^{eps_1-1}r^2 for x in E, |x| <= r, t_+ = T^{eps_1}t <= r <= T^{1-eps_1}.
**6.2. Effective field** ([G2, 13.2]; its proof uses only s = k). *(A)* dim L_1 <= k: lam = 1, t_2 = t, L_2 = L_1, q' = q, f_e(r) = C_0ar. *(B)* dim L_1 = k+1: the eigenvalues alpha_1 <= ... <= alpha_{k+1} < a of **A** on L_1 have the sum >= (k-s)a = 0. lam := alpha_{k+1}/a in [0,1), t_2 := (M/(lam a))^{1/(s+1)} >= t (= infinity if lam = 0), q' = q_{L_1},
f_e(r) = C_0a{lam r+max(min(r,T^{2eps_1-1}r^2),T^{2eps_1-1}t_+^2)}, C_0 = C_0(d,s).
These are effective fields in the sense of 2.3 with C_f = C_f(d,s). In both cases D_T(0,r) <= CMr^{-s}, 0 < r <= T/4.
*Regime D:* case (B) and lam T < T^{eps_*}t_2. *Regime F:* otherwise; then lam T >= T^{eps_*}t_2 (in case (A) since t < T^{4/5}).
**6.3. Regime D is impossible.** Let t_3^{s+2} = MT/a = t^{s+1}T. Then (t_3/t)^{s+2} = T/t >= T^{1/5}, so t_3 >= t_+, and t_3 <= T^{(4s+9)/(5s+10)} <= T^{9/10}. Mt_3^{-s} = at_3^2/T. If lam > 0, then lam T = t_3^{s+2}/t_2^{s+1}, so (t_3/t_2)^{s+2} < T^{eps_*} and lam t_3 = (t_3^2/T)(t_3/t_2)^{s+1} <= T^{eps_*}t_3^2/T. Hence D^e(t_3) <= CT^{eps_*}at_3^2/T, and (3.5) (p = 0, R = t_3, r = 1, eps' = 1/10) gives c_mu <= CD^e(t_3)t_3 <= CT^{eps_*}at_3^3/T, that is at_3^3 >= cT^{1-eps_*}. With a <= C/T
M = at_3^{s+2}/T = (at_3^3)^{(s+2)/3}a^{-(s-1)/3}T^{-1} >= cT^{(1-eps_*)(s+2)/3+(s-1)/3-1} = cT^{2(s-1)/3-eps_*(s+2)/3}, a contradiction.
**6.4. Regime F, second level.** varpi = lam a, T_2 = lam T^{1-3eps_1}; M = varpi t_2^{s+1}, t <= t_2 <= T^{-eps_*}lam T.
(a) f_e(rho) <= Cvarpi rho for t_2 <= rho <= 2^7T_2, f_e(rho) <= Cvarpi t_2 for rho <= t_2, because T^{2eps_1-1}rho^2 <= Clam rho and T^{2eps_1-1}t_+^2 <= T^{4eps_1-1}t_2^2 <= lam t_2. So D^e(rho) <= Cvarpi rho for t_2 <= rho <= 2^7T_2, D^e(rho) <= Cvarpi t_2(t_2/rho)^s for rho <= t_2.
(b) For t_2 <= rho <= 4T_2, x in B(0,2rho): theta(x,r) <= Cvarpi t_2rho/r (0 < r <= 8rho), int_{|x-y|<4rho}|x-y|^{1-s}dmu(y) <= C(log T)varpi t_2rho. This is the proof of 4.2 with (varpi,t_2) in place of (a,t) (second part of 3.1, p = x, R = 32rho; varpi t_2^2 = Mt_2^{1-s} >= cT^{1-s}).
(c) In case (B) |q_{L_1}| <= CT^{eps_1/2}varpi t_2: [G2, 13.1(c)] with (b).
(d) *There is a subspace L_2, dim L_2 <= k, such that every x in E with |x| <= T^{eps_1}t_2 has a distance <= w_2 := T^{6eps_1}t_2^2/(lam T) from L_2.* This is [G2, 13.2]: the argument of [G, 6.2, 6.3] inside L_1 for the matrix **A**|_{L_1}, whose largest eigenvalue is varpi. The factor (t_2/rho)^{(s+1)/3} there is replaced by (log T)t_2/rho, by (b); s enters only through varpi t_2^{s+1}T_2^{-s} = (at_2^2/T)(t_2/(lam T))^{s-1}T^{3s eps_1} <= at_2^2/T ((s-1)eps_* >= 3s eps_1) and varpi t_2 >= cT^{-s}. In case (A) it is 4.3.
**6.5. Compactness.** Put h_2 = T^{eps_1}w_2 = T^{7eps_1}t_2^2/(lam T); so h_2 <= T^{-eps_*/2}t_2, and h_2 >= t^2/T -> infinity. *For all large T:*
(6.1) D^e(h_2) <= T^{eps_4}varpi t_2(t_2/h_2)^{a'}.
Proof ([G2, 15.1], [H2, 7.1]). Suppose that this fails for T = T_j -> infinity. Choose r_j in [h_2,t_2] with D^e(r)r^{a'} <= 2D^e(r_j)r_j^{a'} for all r in [h_2,t_2]. Then 2D^e(r_j)r_j^{a'} >= T^{eps_4}varpi t_2^{1+a'}, and by 6.4(a) J_j := t_2/r_j -> infinity and f_e(r) <= Cvarpi t_2 <= CT^{-eps_4}D^e(r_j) for r <= t_2. Let nu_j(F) = mu(r_jF)/(r_j^sD^e(r_j)). For 1 <= rho <= J_j, D^e(rho r_j) <= 2rho^{-a'}D^e(r_j). All radii are <= t_2 <= T^{1-eps_*}. So by 3.2 (centre r_jp, radius rho r_j), (2.2) and (2.8), with beta, C independent of j and rho,
nu_j(B(p,r)) <= Crho^{-a'}(rho/r)^{1-beta}r^s (|p| <= rho, 0 < r <= rho), h_{-b}(chi_rho nu_j) = h(0,rho r_j)/(r_j^{s+b}D^e(r_j)^3) <= Crho^{s+b-3a'}.
*Non-triviality:* D_T(0,r_j) >= D^e(r_j)/2, and in D_T(0,r_j) = sum_{i<i_0}2^{-i}theta(0,2^ir_j)+2^{-i_0}D_T(0,2^{i_0}r_j) the last term is <= 2^{1-i_0(1+a')}D^e(r_j) <= D^e(r_j)/4 for a fixed i_0; so nu_j(B(0,2^{i_0})) >= c. *Support:* by 6.4(d) supp nu_j cap B(0,J_j) lies within the distance w_2/h_2 = T^{-eps_1} of L_2; rotate L_2 into R^k. A subsequence of nu_j converges weakly to a measure nu != 0 on R^k. (L1) holds with A = 1-beta. (L2^-) holds, because h_{-b}(om) = (2s-b)^{-1}int int int max(|x-y|,|x-z|)^{-2s+b}dom^3 is lower semicontinuous. (L3) is proved in [G2, 15.1] (with (5.4) of [G], the bound for nu_j(B(p,r)) with an exponent < 1, and the smallness of f_e). By Proposition 5.1 nu = 0, a contradiction. QED
**6.6. Regime F is impossible.** By (3.5) (p = 0, R = h_2, r = 1) and (6.1)
c_mu <= CD^e(h_2)h_2 <= CT^{eps_4+a'}varpi t_2h_2 = CT^{sig_0}at_2^3/T, sig_0 = eps_4+a'+7eps_1.
So at_2^3 >= cT^{1-sig_0}. As lam >= T^{eps_*-1}t_2 and a <= C/T,
M = lam a t_2^{s+1} >= T^{eps_*-1}(at_2^3)^{(s+2)/3}a^{-(s-1)/3} >= cT^{2(s-1)/3+eps_*-sig_0(s+2)/3} > C_*T^g for small sig_0 and large T, a contradiction. So there is no sequence T -> infinity with mu(B(0,T)) <= C_*T^g. This proves Theorem R3. QED

## 7. Remarks and steps an auditor should attack

1. For s = 4 the same proof gives the exponent s/2 = 2 without gain, and the small gain beta in 6.3 decides ([H2, 8.3]; there beta must not depend on eps_*). For s = 3 regime D gives only 4/3 < 3/2.
2. *Lemma 2.1:* the mode l = 0, where a_0 = -(2-b)/4 is slightly negative: here the largeness of 8b/(4-b^2) for b -> 2 is used (pi-arg(-e+i eta) = arctan(eta/e)).
3. *Lemma 2.2:* the use of [Ref, 5.3, 5.4] for one fixed kappa = b and without theta <= 1 in the normalization of [Ref].
4. *(2.7):* both parts of g_R need 0 < b < 2.
5. *Proposition 3.1:* (3.2)-(3.4), in particular the choice r_1 = 8^{-2j}R, and Case 2.
6. *Section 5:* the changes of [H2, 6.1] for b in (1,2): eta_1 = (2-b)/2, Schur's test for kappa close to -2.
7. *6.3, 6.6:* the arithmetic. (For s = 5: exponent 8/3 > 5/2.)
8. *Numerical check of 2.1* (`check_R3_positivity.py`; l < 60, 10^{-6} <= eta <= 60): the minimum of (pi-th_l)/min(1,eta) is positive for b = 1.8, 1.9, 1.98 in all tested cases with (C) (for example 0.27 for s = 5, d = 100, b = 1.8), and also for (s,d) = (8,16), (9,18), (10,19); it is negative for (10,20), b <= 1.9. The minimum is always attained at l = 0.
