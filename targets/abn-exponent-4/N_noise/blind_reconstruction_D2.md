Curated by Paata Ivanisvili

# Blind reconstruction, N131, line D: NOISE (Statements 1, 2) and DEFECT (D1-D3)

| statement | verdict | level |
|---|---|---|
| D1 (level sets of X_S with defect) | PROVED | 1 |
| D2 (properties of mu_delta) | PROVED | 1 |
| Statement 1 (short pieces in any number) | PROVED | 1 |
| Statement 2 (transplantation version) | PROVED | 1 |
| D3 (Theorem 1 of BOUND with defect) | PROVED | 1 (BOUND_FINAL_D.md opened, as permitted) |

Input: blind_inputs/n131_NOISE.md (md5 1a37ed444b241d8134e452565653f829), blind_inputs/n131_DEFECT.md (md5 a9e30f30d0201f778c28b80d24a963e4). Report begun: 30 December 2026, 14:06 Pacific. Not opened: NOISE_FINAL_D.md, DEFECT_FINAL_D.md, LOCAL_NOISE_E.md, the folders n131_D2_audit_version, n131_LN_audit_version, n131_A5_audit_version, targets/abn-exponent-4, other reports on N131 except my own blind report n131_BOUND_blind_reconstruction.md (called [BR] below; its use is permitted).

## D1 — PROVED

0 <= de < 1, m = (1-de)/2, f(w) = w(w^2-m^2)^{-1/2} (holomorphic in C_+, |w|(w^2-m^2)^{-1/2} on |w| > m, imaginary on |w| < m, f = 1+O(w^{-2})). E[g] = Poisson extension to C_+.
**1.1 The function om.** om(X) := (2/pi)Re arccos(X/c) on {Re X > 0}: it is the harmonic function in {Re X > 0} minus [c,inf) with the values 1 on iR and 0 on the slit; so 0 <= om <= 1, om is subharmonic in {Re X > 0}, and on (0,c) om(X) = (2/pi)arccos(X/c) is decreasing. r(w) := om(f(w)): on R it is 1 for |w| < m, 0 for m < |w| <= w_c (there f >= c), and r(w) = (2/pi)arccos(f(w)/c) > 0, increasing in |w|, for |w| > w_c; r_inf := om(1) = (2/pi)arccos(1/c) = lim r. f maps C_+ into {Re > 0} minus [1,inf), so om(f(w)) is harmonic in C_+, bounded, = r_inf+O(|w|^{-2}) at infinity. Hence
  (1.1) int_R (r(w)-r_inf)dw = 0, i.e. for W_1 >= w_c: 2m+2 int_{w_c}^{W_1}r dw = 2W_1r_inf+2 int_{W_1}^inf(r_inf-r)dw.
**1.2 The map w.** Let |S| = 1, m(S) = m. th_S is univalent (Re th_S' > 0) and maps C_+ onto C_+ minus vertical slits over the components of S (comb domain; standard); normalise the additive constant so that a slit of height m stands at 0. w(z) := (th_S(z)^2+m^2)^{1/2} is holomorphic, C_+ -> C_+, w(z) = z+b+O(1/z). Im w >= Im z (the difference is harmonic, >= 0 on R, -> 0 at infinity). On R minus S: th_S and w are real, |w| >= m, w' >= 1, and th_S th_S' = w w' gives X_S = f(w)w' >= f(w). On int S: X_S is in iR, w in the closure of C_+. X_S(z) = 1+O(z^{-2}), Re X_S > 0.
**1.3 The estimate.** Let W_1 > w_c, r_1 := r(W_1) > 0, ps_0(w) := (r(w)/r_1-1)1_{|w| > W_1} >= 0 on R, ps := E[ps_0] >= 0, and
  Ph(z) := 1-om(X_S(z))/r_1+ps(w(z)).
Ph is bounded and superharmonic in C_+. *Boundary values:* on int S: Ph >= 1-1/r_1. On R minus S, X = X_S(x) >= f(w), w = w(x): |w| <= w_c: X >= c, Ph = 1. w_c < |w| <= W_1: Ph = 1-om(X)/r_1 >= 1-r(w)/r_1 >= 0, and = 1 if X >= c. |w| > W_1: Ph = (r(w)-om(X))/r_1 >= 0, and = r(w)/r_1 >= 1 if X >= c. So with N := |{x in R minus S : X_S(x) >= c}|
  N-(1/r_1-1)|S| <= liminf_{Y -> inf} pi Y Ph(iY).
*At infinity:* om(X_S(iY)) = r_inf+O(Y^{-2}), and ps(w(iY)) = r_inf/r_1-1+E[ps_0-(r_inf/r_1-1)](w(iY)) with an integrable function (O(w^{-2})). So the limit is, by (1.1),
  int_R(ps_0-r_inf/r_1+1)dw = 2W_1(1-r_inf/r_1)+(2/r_1)int_{W_1}^inf(r-r_inf)dw = 2W_1-(1/r_1)(2m+2 int_{w_c}^{W_1}r dw).
With |S| = 1 = 2m+de: |S|+N <= 2W_1+(1/r_1)(de-2 int_{w_c}^{W_1}r dw) for every W_1 > w_c.
If de > 0 take W_1 = w_1 (the bracket is 0): |S|+N <= 2w_1 = mu_de(c). If de = 0, then the bracket is <= 0, and W_1 -> w_c gives |S|+N <= 2w_c = mu_0(c). QED

## D2 — PROVED

r > 0 on (w_c,inf) and r -> r_inf > 0; so 2 int_{w_c}^{W_1}r dw increases from 0 to infinity and w_1 exists, is unique, and depends continuously on (de,c), 0 <= de < 1, c > 1. *Decreasing in c:* for larger c, w_c is smaller and r(w) = (2/pi)arccos(f(w)/c) is larger, so w_1 is smaller. *Increasing in de:* by (1.1) w_1 is defined by 1 = 2w_1r_inf+2 int_{w_1}^inf(r_inf-r)dw. If de increases, m and f(w) decrease, r(w) increases, so the right side, for fixed w_1, decreases (r_inf does not depend on m; the right side increases in w_1 with derivative 2r(w_1) > 0): w_1 increases. *Values:* de = 0: m = 1/2, w_1 = w_c, mu_0(c) = c(c^2-1)^{-1/2}. de -> 1: m -> 0, r -> r_inf, 0 <= r_inf-r <= Cm^2w^{-2} for w >= w_1 >= m+const; so 2w_1r_inf -> 1, mu -> pi/(2arccos(1/c)). c -> inf: w_c -> m, r -> 1, so 2m+2(w_1-m) -> 1, mu -> 1. QED

## Common tools for Statements 1, 2 and D3

I use my own proof of BOUND, report n131_BOUND_blind_reconstruction.md (= [BR]), Parts A-D: the limit functions W_j, m, om, the numbers k_1 = h_1-M, th (called th_S there; ze_S' = X_S), chi, and the peeling D1. mu_u = Riesz measure of u.
**L1 (locality).** *Let u be a locally bounded subharmonic function, g continuous subharmonic, v = max(u,g). Then mu_v = mu_u on {u > g}.* Proof. u, v are in W^{1,2}_loc. ps = (u-g)^+ is bounded, quasi-continuous, in W^{1,2}_loc, and v-u = (g-u)^+. For ph in C_c^inf: int ph ps d(mu_v-mu_u) = -(1/2pi)int grad(ph ps).grad(v-u) dA = 0, because ps = 0 or v-u = 0 at every point, so both products of gradients vanish a.e. (mu_u, mu_v do not charge polar sets.) So ps(mu_v-mu_u) = 0. []
**L2 (one inequality with a variable gap).** Let 0 < ta_* <= M, 0 = tau_0 < .. < tau_N = ta_* a partition containing all sigma_i < ta_* (i >= 2), A_k = {i >= 2 : sigma_i > tau_k}. Let W^k, Z_k, ep_k be as in [BR] D1; choose there in addition (one after the other) ep_{k+1} such that {m = W^k+ep_{k+1}} has measure 0 (all but countably many values), E_k := {y : m(y) > W^k(y)+ep_{k+1}}, |Z_k minus E_k| <= ep. Let H >= 0 be non-decreasing on [0,ta_*], H(0) = 0, q > 0, and
   (G) qX >= H(ta_*),  qD_ij >= H(tau_{k+1}) for all i != j in A_k, 0 <= k < N   (X = min_{j>=2}D_1j).
 Then sum_{k<N}(H(tau_{k+1})-H(tau_k))|E_k| <= (qM+H(ta_*))(V|S|+ep), V = ((X+h_1)/(X+M))^{1/2}.
*Proof.* The E_k decrease in k. Let g(y) = H(tau_{k+1})/q for y in E_k minus E_{k+1} (E_N := empty), g = 0 off E_0. So q int g dy is the left side, and g <= H(ta_*)/q <= X.
 *Mass.* [BR] C3 with A = A_k, W = W^k, ep_k < ep_{k+1}: on E_k minus S the measure of max(om,W^k+ep_{k+1}) is >= (g_k+M)(1-th_k)dy, g_k = min(X_k, min_{A_k}D_ij) >= H(tau_{k+1})/q by (G), and th_k <= th := min(1,k_1(X_S-1)/(2(X+M))) because X_k >= X. W^k is continuous and subharmonic in C (each u_Z is), W^k+ep_{k+1} >= ep_1. By L1, applied to om and g = ep_1 and to om and g = W^k+ep_{k+1}, the measures of max(om,ep_1), of om and of max(om,W^k+ep_{k+1}) coincide on {om > W^k+ep_{k+1}}. So the measure mu of w := (om-ep_1)^+ is >= (g(y)+M)(1-th(y))dy on E_0 minus S.
 *Integration.* As in [BR] C5 (ta = 0, Z = Z_0): 0 <= w <= pi M u_{Z_0}-int G_{Z_0}dmu on Z_0. Integrate against chi of Z_0 ([BR] (A2)): 0 <= M|Z_0|-mu(Z_0) <= int_{Z_0}[M-(M+g)(1-th')]dy, th' = th on E_0 u S, th' = 1 on the rest of Z_0. So int g <= int_{Z_0}(M+g)th' <= (M+H(ta_*)/q)(V|S|+ep) by [BR] (A3). []

## Statement 1 — PROVED

Take ta_* = tau, H(s) = s, q = rho. (G): rho X >= tau; for i != j in A_k we have sigma_i, sigma_j > tau_k, so min{sigma_i,sigma_j,tau} >= tau_{k+1} (the partition contains all sigma_i < tau), and rho D_ij >= min{sigma_i,sigma_j,tau} >= tau_{k+1}. L2: sum_k(tau_{k+1}-tau_k)|E_k| <= (rho M+tau)(V|S|+ep). By [BR] D1 (1_N), for i >= 2 with sigma_i <= tau, on R:
  W_i <= W^N+ep_N = pi sum_k(tau_{k+1}-tau_k)u_{Z_k}+ep_N <= (pi/2)sum_k(tau_{k+1}-tau_k)(|E_k|+ep)+ep.
ep -> 0: W_i <= pi (1/2)V(tau+rho M)|S| = pi nu|S| on R, for every limit function. By [BR] E0-E3 (with be_i replaced by nu) A_eta(Sigma,S) <= nu|S| uniformly for eta in these K_i. QED
(The logarithm of the step-by-step estimate |Z_k| <= V|S|(g+M)/(g+tau_k) disappears because all levels are treated in one inequality: at a point y of level tau_k only clusters longer than tau_k compete.)

## Statement 2 — PROVED

**2.0 Reduction.** For bounded t use [BR] E0 (all exponents are >= 0). If the statement fails for xi, there are ep_* > 0, t_n -> inf, f_n in L^2(S) with int_{R minus t_nSigma}|f_n^|^2 = 1 and |f_n^(t_nxi)|^2 >= exp(2 pi t_n(B_xi+ep_*)), B_xi = the right side of the statement. Let G_{j,n} have the transform 1_{t_nK_j}f_n^, F_n = sum_jG_{j,n}, e_n = f_n-F_n, ||e_n|| = 1; f_n = 0 off S, so int_{R minus S}|F_n|^2 <= 1 and F_n is in Fam_{t_n}. Pass to a subsequence with limit functions W_j; b_i := sup_R W_i (i >= 2). By [BR] B1, B4, for every ep > 0: sup_R|G_{i,n}| <= exp(t_n(b_i+ep)) for n >= n(ep).
**2.1 End points.** If xi is an end point of B, say beta_2, then u_B(xi) = 0, h = 0, B_xi = 0. The functions (1/2t_n)log(1+|f_n^(t_nz)|^2) are subharmonic and <= C(1+|Im z|); a limit function vanishes a.e. on (beta_2,beta_2+c), as int |f_n^(t_ny)|^2dy <= 1 there, so it vanishes at beta_2 ([BR] B2), and limsup (1/2t_n)log(1+|f_n^(t_nxi)|^2) <= 0: contradiction. From now on beta_1 < xi < beta_2; then om_R(r), om_L(r) > 0 for r > 0, h(M) > 0, rho_h > 0.
**2.2 One function, all clusters.** Let 3c < all distances of the clusters. *For n large: |f_n^(t_ny)| <= C(1+sup_R|G_{i,n}|) for y in K_i, C independent of n, y.* Proof. Let S be in [-ro,ro], ||f_n|| <= Ce^{Ct_n} (Nazarov). Let k be an even integer in [ct,ct+2], ph(x) = (sin(pi ctx/k)/(pi ctx/k))^k >= 0: spectrum in [-ct/2,ct/2], int ph >= c'k^{-1/2}, ph(x) <= (2/(pi|x|))^k for large t. Put cu = 1_{[-R,R]}*ph/int ph: spectrum in [-ct,ct], 0 <= cu <= 1, ||cu||_1 = 2R, and for R large (fixed) |1-cu| <= e^{-2Ct} on [-ro,ro]. For y in K_i the function cu e(-ty.) has its spectrum in ty+[-ct,ct] up to sign, which does not meet tK_j, j != i. So int f_ncu e(-ty x)dx = int(G_{i,n}+e_n)cu e(-ty x)dx is at most 2R sup|G_{i,n}|+(2R)^{1/2}, and int|f_n(1-cu)| <= |S|^{1/2}||f_n||e^{-2Ct} <= C. []
**2.3 Transplantation.** For y off B let b*(y) = max{b_i : i >= 2, K_i on the same side of B as y, r_i >= dist(y,B)} (0 if there is none): non-increasing when y moves away from B. Weight: ka(y) = 0 on B, ka(y) = exp(-2t_n(b*(y)+ep)) off B. By 2.2, r_i >= dist(y,B) for y in K_i, and ka <= 1: int|f_n^(t_ny)|^2ka(y)dy <= 1+sum_{i>=2}C|K_i| <= C.
 *Interval J, |J| = |S|, centre 0.* For g in L^2(J), 0 < de' < de, B' = (beta_1-de',beta_2+de'), t = t_n: |g^(tz)| <= C_ge^{pi t|J||Im z|}, so log|g^(t xi)|^2 <= 2 pi t|S|u_{B'}(xi)+int log|g^(ty)|^2dom'(y), om' = the exit distribution for B'. Average over de' in (0,de): the averaged measure om^- has a density <= C_de (each density is <= C(dist(y,B'))^{-1/2} near B' and bounded elsewhere). Write |g^|^2 = (|g^|^2ka)/ka and use Jensen's inequality:
  |g^(t xi)|^2 <= C_de exp( 2 pi t|S|u^- + 2t(int b*dom^- + ep) ) int|g^(ty)|^2ka(y)dy,  u^- = average of u_{B'}(xi).
 As a function of t(y-xi), ka is non-increasing on (-inf,0) and non-decreasing on (0,inf). The transplantation theorem (for f_ne(-t xi .)) gives the same inequality for f_n. With the bound for int|f_n^|^2ka, then n -> inf, de -> 0, ep -> 0 (b* is a bounded step function, the exit distribution for xi has no atoms):
  (2.3) limsup (1/(2 pi t_n))log|f_n^(t_nxi)|^2 <= |S|u_B(xi)+(1/pi)int_{R minus B}b*(y)dom_xi(y).
**2.4 The noise.** L2 with ta_* = M, the partition consisting of 0 and all sigma_i (i >= 2), H = h, q = rho_h. (G): rho_hX >= h(M); for i != j in A_k min{sigma_i,sigma_j} >= tau_{k+1}, so rho_hD_ij >= h(tau_{k+1}). By (1_k) with tau_k = sigma_i: b_i <= (pi/2)sum_{k : tau_k < sigma_i}(tau_{k+1}-tau_k)|E_k|+C ep. For y right of B: if b*(y) = b_i, then sigma_i > tau_k and dist(y,B) <= r_i imply dist(y,B) <= r_R(tau_k). So b*(y) <= C ep+(pi/2)sum_k(tau_{k+1}-tau_k)|E_k|1{dist(y,B) <= r_R(tau_k)}, in the same way on the left. As h' = om_R(r_R(tau_k))+om_L(r_L(tau_k)) on (tau_k,tau_{k+1}), integration and L2 give
  (1/pi)int b*dom_xi <= C ep+(1/2)sum_k(h(tau_{k+1})-h(tau_k))|E_k| <= C ep+(1/2)(rho_hM+h(M))V(|S|+ep).
With (2.3) and ep -> 0 the limsup is <= B_xi: contradiction. QED

## D3 — PROVED

I use the scheme of [BR] (Parts C, D); BOUND_FINAL_D.md, Sections 3-6, was opened only after the proofs of D1, D2 and Statements 1, 2 were saved. De := h_1-M = k_1, e(y) := De(X_S(y)-1)/2 on R minus S.
**3.1 The mass lemma with the excess.** Let A = A(ta), X = X(ta), g = g(ta), s := g+M, and
  e~ := s on S,  e~ := min{s,(e-(X-g))^+} on R minus S.
*In [BR] C3 the measure of max(om,W+ep') is >= (s-e~)dy on Y.* It is >= 0. By [BR] C4 it is, up to an arbitrarily small de, >= M+ga-ka_nu near a point of Y with e~ < s, where either ga >= X and ka_nu = e (gap next to K_1), or ga >= g and ka_nu <= (e-X)^+. In the first case M+ga-ka_nu >= s-(e-(X-g)), in the second >= s-(e-X)^+; both are >= s-(e-(X-g))^+. []
**3.2 Excess of a subset.** *Let d(S) <= de. For measurable G' in R with |G'| = y|S|: int_{G'}e~ <= |S|E_de(y;ta).* For 0 < a < s: {e~ > a} is contained in S u {x off S : X_S(x) >= c_a}, c_a = 1+2(a+X-g)/De > 1 (only S if De = 0; mu(inf) := 1). By D1 (scaled to |S|, X_S is invariant) and D2 (monotone in de) its measure is <= mu_de(c_a)|S|. So int_{G'}e~ = int_0^s|G' cap {e~ > a}|da <= |S|int_0^s min{y,mu_de(c_a)}da. And int_R e~ <= Vs|S| by [BR] (A3): for 0 <= e <= X+M we have (e-(X-g))^+ <= (s/(X+M))e, so e~ <= s th, th = min(1,e/(X+M)) off S. []
**3.3 Main inequality.** In the situation of [BR] C5 (level ta < M, W, Z, w = (om-W-ep')^+), let e' = e~ on E u S, e' = s on the rest of Z (measure <= de'), ga_0 := g+ta. As s-(M-ta) = ga_0, the proof of C5 gives with 3.1, for x in Z,
  (3.1) 0 <= w(x) <= int_Z e'(y)G_Z(x,y)dy - pi ga_0u_Z(x);  integrated against chi: ga_0|Z| <= int_Ze'.
 *Measure.* So y = |Z|/|S| satisfies ga_0y <= E_de(y;ta)+s de'/|S|. E_de is continuous, bounded, so for de' -> 0: |Z| <= (ze_de(ta)+o(1))|S|.
 *Maximum.* Let L = u_Z(x) <= |Z|/2, G_0(y) = arccosh(L/|y|) on (-L,L). int(G_0-r)^+dy = int_r^inf 2L dr'/cosh r' = 4L arctan e^{-r}; [BR] (A1) says int_Z(G_Z(x,.)-r)^+ <= 4L arctan e^{-r} for every r > 0. So for the decreasing rearrangements int_0^vG_Z* <= int_0^vG_0* for all v (take r = G_0*(v)), G_0*(v) = arccosh(2L/v) for v < 2L. By Hardy-Littlewood and partial integration, with e'* the rearrangement of e' and int_0^ve'* <= |S|E_de(v/|S|;ta)+s de' (by 3.2):
  int_Ze'G_Z(x,.) <= int_0^{2L}e'*(v)arccosh(2L/v)dv = int_0^{2L}(int_0^ve'*) 2L v^{-1}(4L^2-v^2)^{-1/2}dv.
 Also pi ga_0L = int_0^{2L}ga_0v 2L v^{-1}(4L^2-v^2)^{-1/2}dv. Put v = 2q|S|, L = l|S|. (int_0^ve'* <= sv as well; so the error term, <= min(s de',sv) for small v, contributes o(1) for de' -> 0.) Hence
  (3.3a) w(x) <= |S| l int_0^l(E_de(2q;ta)-2q(g+ta))q^{-1}(l^2-q^2)^{-1/2}dq+o(1), 0 < 2l <= ze_de(ta)+o(1), so max w <= pi B_de(ta)|S|+o(1).
 (Continuity in l up to 2l = ze_de(ta): substitute q = lq'; the integrand is bounded by C(1-q'^2)^{-1/2}.)
**3.4 End.** Replace in [BR] D1, D2 the bound (2_k) by |Z_k| <= (ze_de(tau_k)+ep)|S| and C5 (ii) by m <= W^N+ep_{N+1}+pi B_de(ta_*)|S|+o(1). On each interval where A(ta) is constant, g, X, E_de(.;ta) are constant and g+ta increases, so ze_de is non-increasing there, and ze_de <= Vs/(g+ta); the Riemann sums converge. So on R, for all limit functions:
  W_i <= (pi/2)|S|int_0^{sigma_i}ze_de dta (i >= 2);  W_i <= pi be|S| (i >= 2), W_1 <= pi(h_1-M)u_S+pi be|S|, be = (1/2)int_0^{ta_*}ze_de+B_de(ta_*);
 for ta_* = M as in [BR] D2 (b') with B_de(M) = 0. With W = 0, ta = 0: |S u {m >= ep'}| <= ze_de(0)|S|. The passage to the statements is [BR] E0-E3, (c), and (d) with L_0 = ze_de(0)|S|. QED

## Summary, checks, and what was not checked

- All five statements are proved as stated, at level 1. For D3 I opened BOUND_FINAL_D.md (permitted), Sections 3-6, before writing the proof; the proof itself uses my own scheme [BR].
- Main ideas. D1: om(X_S) is subharmonic; the defect enters through the map w = (th_S^2+m^2)^{1/2} and one more harmonic function ps(w); the comparison is sharp for one long interval with infinitely many tiny ones around it. Statement 1: one mass inequality for all levels at once (L2), so no logarithm. Statement 2: a bound for one fixed f on all clusters (2.2), so that the weight in the transplantation theorem may depend on f; then L2 with H = h. D3: the excess is estimated level by level with D1, and (A1) of [BR] says that the Green function of any Z is majorised by the one of an interval of length 2u_Z(x), which gives the kernel of B_delta.
- Attempts to refute (none succeeded). D1: 260 random unions, quotient <= 1.00003 (discretisation error; the bound is sharp). S an interval (exact rate u_Sigma): Statement 1, 900 cluster systems, quotient <= 0.90; Statement 2, the same systems and 28 cases in high precision, (u_Sigma-u_B)/noise <= 0.08; D3 with delta = 0: 90 systems with coarse quadrature; the four largest quotients recomputed with finer quadrature, the largest one and six other two-cluster cases in high precision, there quotient <= 0.9989. D3 with S of 2-3 components and its true defect: 79 cases with 60 digits, quotient <= 0.83.
- False alarms, for the record: first double precision runs gave quotients > 1: 173 for Statement 2, up to 1.02 for D3. Both were errors of the test programs (half-cell error in a running sum; inaccurate quadrature for zeta_delta and B_delta) and disappeared in independent high precision computations of the same cases.
- Quoted, not proved again: [BR] (my own report, not yet refereed as far as I know; everything here except D1, D2 depends on it), the transplantation theorem and the fact on A*_+ (permitted), the comb map theta_S, W^{1,2} theory of bounded subharmonic functions, Hardy-Littlewood rearrangement.
- Points for a second reader: L1 and L2; step 2.2; 3.1 and the majorisation in 3.3; in D1 the boundary values of Ph.
- Not done: no formal verification, no comparison with the constructor's texts NOISE and DEFECT (not opened).

Finished: 30 December 2026, 14:22 Pacific.
