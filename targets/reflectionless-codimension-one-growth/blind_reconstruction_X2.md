Curated by Paata Ivanisvili

# N051 / N052 (b), Theorem X and Theorem X': blind reconstruction, reader 2

**Verdict: Theorem X and Theorem X' PROVED as stated, level 1** (complete proof below; no hints were used, the level 2 file was not opened). Started Wednesday 30 December 2026, 04:56 PT.
Read: blind_inputs/n051_X_blind_statements.md; n051_X_uses_Z2.md, only Section 1, Lemmas 1-3 with (2.2), (2.3), Lemma 5 and Proposition 6 (I also saw its paragraph "Idea" and, through a search for headings, its claim ledger and the first lines of the other lemmas; they concern the exponents s < d-1); paper/flat-reflectionless-measures/main.tex. Not opened: the other reader's report, audit files, targets/riesz-random-zoom, blind_inputs/n051_X_level2.md.
Used from Z2 as given: Lemmas 1, 2, 3 with (2.2), (2.3), Lemma 5 (i) for s = d-1, Prop. 6 (I read these proofs and saw no error, but this is not an audit of them). From the paper: no statement; only two standard arguments (uniqueness of the constant in 1.4; the graph and u = |V| in Lemma 6.1), written out here.
No lower bound for mu(B(x,r)) is used anywhere.

## 0. The proof in short
F = grad u, sup|F| = 1, T = F(x)F - |F|^2 I/2 (div T = 0), k = d-1 >= 2, x = y+he, F_perp = F-(F.e)e. The *excess* of (z,t) is the distance of T from the constants b^2(e(x)e - I/2), b in [1/2,1], |e| = 1, on B(z,t) in a weak norm (dual of C^1).
1. *Exact identity (2.3):* (k-1) int chi|F_perp|^2 = int ((T-T_{b,e})grad chi).(y+khe). So the weak excess bounds the energy of F_perp, linearly.
2. *Linearization (Lemma 3.3).* The normalized limits of T-T_{b,e} solve linear equations in R^d; the only obstruction to harmonicity across the plane is energy of F_perp that concentrates on the plane. If the excess at the points of G at smaller scales grows at most like t^{-alpha}, alpha < 1, then by 1. the energy
   in a slab of thickness tau is O(tau^{1-alpha}) times the excess: no concentration. The limit is harmonic with growth R^alpha, a constant, and the excess was not minimal.
3. *Sign (Lemma 4.1).* Near the density b = 1 = sup|F| the quantity g = (1-F_e^2+|F_perp|^2)/2 is >= 0 and dominates |F_perp|^2, so there is no concentration either. A solution on R^d whose distance to the tensor with b = 1 decays like R^{-alpha} is flat, because the normalized limit of g is a positive harmonic function, a constant.
4. *Epsilon-regularity (Section 5).* Close to b = 1 at the scale 1 implies excess(z,t) <= Ct^{1/2} for z in G near 0: weighted supremum of the excess over all points of G and scales above the "bad" ones, using 2.; the bad scales are excluded by a blow-up at a well chosen bad point, using 3.
5. *End (Section 6).* Points with |F| -> 1 have flat limits (Prop. 6). Go up in scale. If T stays close to b = 1 for ever, 4. gives T = const. Otherwise at the exit scale 4. gives u = c+|V| near a point, V harmonic, |grad V| = 1 there; so |F| = 1 is attained and the limit is flat, a contradiction.

## 1. The class U; X and X' are equivalent

d >= 3, k = d-1 >= 2, w_d = area of S^{d-1}, K(v) = v|v|^{-d} = grad Phi. C, c depend only on d. **U** = set of all u on R^d with |grad u| <= 1 a.e., Lap u = w_d mu with a measure mu >= 0, and div T[u] = 0 in D', where F = grad u, T[u] = F(x)F - |F|^2 I/2. G = supp mu.
U is invariant under u -> u_{z,t}(x) = (u(z+tx)-u(z))/t (t > 0) and rotations. We write T for T[u]. At each point T determines F up to its sign: tr T = (1-d/2)|F|^2, F(x)F = T + |F|^2 I/2 (here d >= 3 is used). Here a(x)b is the matrix (a_ib_j), A:B = sum A_{ij}B_{ij}, (DX)_{ij} = d_jX_i.

**1.1 Growth.** mu(B(x,r)) <= C r^k for u in U: test Lap u with a cut-off of B(x,r).

**1.2 Compactness.** If u_j in U, u_j(0) = 0, then a subsequence converges locally uniformly to some u in U, mu_j -> mu weakly, F_j -> F in L^1_loc, T[u_j] -> T[u] in L^1_loc. If B(x,r) does not meet G_j (j large), then F_j -> F smoothly in B(x,r).
Proof. Arzela-Ascoli gives u, and Lap u = w_d lim mu_j. For a cut-off chi = 1 on B(0,2R): F_j = K*(chi mu_j) + H_j on B(0,R), H_j = gradient of a harmonic function on B(0,2R), bounded in L^1(B(0,2R)), so precompact in C(B(0,R)). As K is in L^1_loc and the masses are bounded, K*(chi mu_j) is
precompact in L^1(B(0,R)). The limit is grad u. |F_j| <= 1, so T[u_j] -> T[u] in L^1_loc and div T[u] = 0. The last statement: the u_j are harmonic there.

**1.3 u in U => mu reflectionless, and F is the field of mu of Section 1 of Z2.** Let mu != 0, F_mu = lim_N [int X_N(y)K(x-y)dmu(y) - c_N] (Z2). div(F-F_mu) = 0, curl(F-F_mu) = 0, so F-F_mu is a harmonic vector field. By 1.1, int_{B(0,R)}|F_mu| <= C R^d log R for large R
(for |x| < R split the integral at |y| = 4R: the near part has L^1-norm <= C R^d; the far part V_R(x), a smooth function, satisfies |V_R(x)-V_R(0)| <= C int_{|y|>4R}R|y|^{-d}dmu <= C and |V_1(0)-V_R(0)| <= int_{4<|y|<4R}|y|^{-k}dmu <= C log R). So F-F_mu = A is constant (Liouville), and F_mu is bounded.
Let X be a C_c^infinity vector field, F_delta, mu_delta mollifications (radial mollifier). div(F_delta(x)F_delta - |F_delta|^2I/2) = w_d mu_delta F_delta, so 0 = int T:DX = -w_d lim int X.F_delta mu_delta dx. As in Z2, Lemma 5 (eps = 0), but without assuming that mu is reflectionless:
int X.F_delta mu_delta dx = int X.(F*q_delta)dmu + O(delta), where q_delta (the mollifier convolved with itself) is a mean of the uniform measures on spheres of radii rho < 2delta, because |F_delta| <= 1. The mean of K over the sphere of radius rho about v is K(v)1_{|v|>rho}. So for the mean Fbar_rho of F_mu over spheres of radius rho,
int X.Fbar_rho dmu = lim_N {(1/2) iint_{|x-y|>rho} K(x-y).[X(x)X_N(y)-X(y)X_N(x)]dmu dmu - c_N.int X dmu} = <X.F_mu> + O(rho), since the part |x-y| < rho of I_N is at most C int_{supp X} int_{|x-y|<rho}|x-y|^{1-k}dmu dmu <= C rho. So the limit is <X.F_mu> + A.int X dmu;
hence <X.F_mu> + A.int X dmu = 0 for all X, and by approximation for Lipschitz X with compact support. For phi with int phi dmu = 0 this gives <phi F_mu> = 0, that is, <R(phi mu),1>_mu = 0: mu is reflectionless. With phi_0: A = 0.
Conversely Z2, Lemmas 1 and 5(i): a reflectionless mu != 0 with growth has a bounded field F = grad u, and u/sup|F| is in U.

**1.4 X <=> X'.** X => X': let u be as in X', not constant, sup|grad u| = 1; if mu = 0, u is affine (Liouville). Otherwise mu = cH^k|_L by 1.3 and X, L = {x.e = b}; u - (w_d c/2)|x.e-b| is harmonic and Lipschitz, = l.x + const; div T[u] = w_d mu l (F has the mean l on both sides of L), so l = 0.
X' => X: by 1.3 (converse part). So it is enough to prove:
**Theorem.** If u in U, mu != 0 and sup|F| = 1, then u = |x.e-b| + c.
Let u in U, mu != 0. By 1.1 and 1.3 mu is reflectionless with growth, and by Z2, Lemma 2, it is Lambda_d-nice, because sup|F| <= 1. So Z2, Lemma 3, Corollary (2.2) and Prop. 6 hold for it. In this form: **(Prop. 6)** if u in U, mu != 0 and |F(p)| = 1 for a point p not in G, then u = |x.e-b| + c.

## 2. The excess
For a bounded matrix field A put |||A|||_{z,t} = sup t^{-d} int A:Psi dx over all Psi in C_c^1(B(z,t); R^{dxd}) with |Psi| <= 1, |D Psi| <= 1/t. For constant A it is comparable with |A|. Clearly
(2.1) |||A|||_{z',t'} <= (t/t')^{d+1} |||A|||_{z,t} if B(z',t') is contained in B(z,t).
For b in [1/2,1], |e| = 1 let T_{b,e} = b^2(e(x)e - I/2) (the tensor of u = b|x.e|), and for u in U
 kappa(z,t) = min over b in [1/2,1], e of |||T-T_{b,e}|||_{z,t},   kappa^1(z,t) = min over e of |||T-T_{1,e}|||_{z,t} >= kappa(z,t).
Both are continuous in (z,t), t > 0, continuous under the convergence 1.2 (if also z_j -> z, t_j -> t), and kappa_{u_{z,t}}(0,1) = kappa_u(z,t). A pair (b,e) with kappa(z,t) = |||T-T_{b,e}|||_{z,t} is called optimal for (z,t). |T_{b,e}-T_{b',e'}| is comparable with |b-b'| + min|e -/+ e'|. By (2.1):
(2.2) if B(z',t') is contained in B(z,t), t <= 4t', and (b,e), (b',e') are optimal for (z,t), (z',t'), then |T_{b,e}-T_{b',e'}| <= C(kappa(z,t)+kappa(z',t')).

**Lemma 2.1.** For every eps' in (0,1/10) there is kappa_0(eps') > 0: if u in U, z in G, t > 0, kappa(z,t) <= kappa_0(eps') and (b,e) is optimal, then, after replacing u by u_{z,t} (so z = 0, t = 1),
(i) |u(x)-u(0)-b|x.e|| <= eps' for |x| <= 3/4;  (ii) |x.e| <= eps' for x in G, |x| <= 3/4, and dist(x,G) <= eps' if |x| <= 3/4, x.e = 0;  (iii) |F(x) - b sgn(x.e)e| <= eps' if |x| <= 3/4, |x.e| >= eps'.
Proof. Otherwise there are u_j in U, 0 in G_j, u_j(0) = 0, kappa_j -> 0, b_j -> b >= 1/2, e_j = e (rotate), for which one of the statements fails; by 1.2 u_j -> u. T[u] = T_{b,e} on B(0,1), so F(x)F = b^2 e(x)e, F = +-be a.e.; u depends only on h = x.e on B(0,1) and is convex in h (Lap u >= 0).
So on B(0,1) either F is constant or u = c + b|h-h_0|. *No dust:* if z_j in G_j, z_j -> z_0, |z_0| < 1, then u is not affine near z_0. Suppose it is, on B(z_0,4r_0), so mu(B(z_0,4r_0)) = 0. Let r > 0 with 3r, Lr < r_0 (L from Z2, Lemma 3). mu_j(B(z_j,Lr)) -> 0, so |F^>_{z_j,r}| < 1/4 on B(z_j,r) for large j.
But the mean of |F_j-F^>_{z_j,r}| over B(z_j,r) is <= C r^{-k}mu_j(B(z_j,3r)) -> 0, and F_j -> F in L^1, |F| = b >= 1/2 a.e. on B(z_0,r): contradiction. With z_j = 0 we get u = b|h| on B(0,1), mu = (2b/w_d)H^k on {h = 0}. Hence (i), the second part of (ii) (mu_j -> mu), the first part of (ii) for |x| <= 7/8 (no dust), and then (iii) by the last statement of 1.2, for large j. Contradiction. QED

**Lemma 2.2 (identity).** Let u in U, z in R^d, |e| = 1, b real, x-z = y+he with y orthogonal to e, F_perp = F-(F.e)e. For all chi in C_c^infinity(R^d)
(2.3) (k-1) int chi |F_perp|^2 dx = int ((T-T_{b,e}) grad chi).(y+khe) dx.     Hence (2.4) t^{-d} int_{B(z,t/2)}|F_perp|^2 dx <= C |||T-T_{b,e}|||_{z,t}.
Proof. X = chi(y+khe): T:DX = (T grad chi).(y+khe) + chi[tr T - T_ee + kT_ee], and tr T+(k-1)T_ee = -(k-1)|F|^2/2 + (k-1)(F_e^2-|F|^2/2) = -(k-1)|F_perp|^2 (d = k+1). As int T:DX = 0, (2.3) holds with T in place of T-T_{b,e}. For T_{b,e} (the field F = be) the same computation gives
int (T_{b,e} grad chi).(y+khe) = 0. For (2.4) take chi = chi_0((x-z)/t), chi_0 = 1 on B(0,1/2), supp chi_0 in B(0,3/4). QED

## 3. Improvement of the excess (blow-up in the weak norm)

**3.1 Components.** Fix e and b, x = y+he, F_e = F.e, r_b = (b^2-|F|^2)/2, g = (b^2-F_e^2+|F_perp|^2)/2 = r_b+|F_perp|^2, m = F_e F_perp, P = |F_perp|^2 I - F_perp(x)F_perp, N = gI-P (P, N on e^perp). Then T-T_{b,e} = -g e(x)e + e(x)m + m(x)e + N, and div T = 0 says
(3.1) d_h g = div_y m,  d_h m = -div_y N;   hence (3.2) d_h^2 g + D_y^2:N = 0   in D'(R^d).

**Lemma 3.2 (away from G).** There is eps_3 = eps_3(d) > 0: let u in U, B(x_0,2s) without points of G, b in [1/2,1], F = S(be+w) on B(x_0,2s) with a constant S = +-1, sup|w| <= eps_3. Then sup_{B(x_0,s)}|w| <= C|||T-T_{b,e}|||_{x_0,2s} =: C kap.
Proof. s = 1. T-T_{b,e} = b(e(x)w+w(x)e-w_eI) + w(x)w - |w|^2I/2. Apply this to e: bw = (T-T_{b,e})e - w_e w + |w|^2 e/2. w is harmonic. For |x-x_0| < rho < rho' <= 2 take the mean with a radial bump of radius rho'-rho at x: with a(rho) = sup_{B(x_0,rho)}|w|,
a(rho) <= C(rho'-rho)^{-d-1}kap + 3a(rho')^2. For rho_l = 2-2^{-l}: a(rho_l) <= C2^{l(d+1)}kap + 3eps_3 a(rho_{l+1}). If 3eps_3 <= 2^{-d-2}, iteration gives a(1) <= C kap. QED

**Lemma 3.3.** Let 0 < alpha < 1, N_1 >= 1 and a function A(R) >= 1 be given. There is no sequence u_i in U with 0 in G_i, 0 < kap_i := kappa_{u_i}(0,1) -> 0, optimal pairs (b_i,e_i) of (0,1) with b_i >= 5/8, such that for all R >= 1, delta in (0,1) and i >= i(R,delta)
(H1) kappa_{u_i}(0,t) <= N_1 t^alpha kap_i for 1 <= t <= R;   (H2) kappa_{u_i}(z,t) <= A(R) t^{-alpha} kap_i for z in G_i, |z| <= R, delta <= t <= 1.
Proof. Rotate so that e_i = e; b_i -> b (subsequence). T_i = T[u_i], T_i^0 = T_{b_i,e}. C_R may depend on R, alpha, N_1, A, d, but not on delta, tau, i.
*Step 1.* By (2.2), (H1), (H2) and summation over dyadic scales (geometric series), for i large
(3.3) |||T_i-T_i^0|||_{0,t} <= C_1 t^alpha kap_i (1 <= t <= R);   (3.4) |||T_i-T_i^0|||_{z,t} <= C_R t^{-alpha} kap_i (z in G_i, |z| <= R+1, delta <= t <= 1)   [start at (z,1) with (2.1), (3.3)].
*Step 2.* Fix R and tau in (0,1). By (3.3) and Lemma 2.1 at the scale 2R+2, for i large: |h| <= tau/16 on G_i for |x| <= R+1; every point of {h = 0}, |x| <= R, has distance <= tau/16 to G_i; and w_i := SF_i - b_ie (S = sgn h) tends to 0 uniformly on {|x| <= R+1, |h| >= tau/16}.
*Step 3 (thin slab).* {|x| <= R, |h| <= tau/8} is covered by at most C_R tau^{-(d-1)} balls B(z_l,tau/2), z_l in G_i, |z_l| <= R+1, such that the balls B(z_l,tau) have bounded overlap. By (2.4) (direction e, b = b_i) and (3.4)
(3.5) int_{|x|<R, |h|<tau/8} |(F_i)_perp|^2 dx <= C_R tau^{-(d-1)} tau^d tau^{-alpha} kap_i = C_R tau^{1-alpha} kap_i .
Let theta(h) = 1 for |h| <= tau/16, = 0 for |h| >= tau/8, |theta'| <= C/tau. With a partition of unity for the balls B(z_l,tau), in the same way,
(3.6) |int (T_i-T_i^0):Psi theta dx| <= C_R tau^{1-alpha} kap_i   for Psi in C_c^1(B(0,R)), |Psi|, |D Psi| <= 1.
*Step 4.* By Lemma 3.2 on balls of radius c tau, (2.1) and (3.3), |w_i| <= C_{R,tau} kap_i on {|x| <= R, |h| >= tau/16}. So, for a subsequence, w_i/kap_i -> W with all derivatives, locally uniformly on {h != 0}; W is harmonic with div W = 0, curl W = 0 there.
*Step 5 (limit equation).* By (3.3), for a subsequence, (T_i-T_i^0)/kap_i -> Th in D'(R^d), and |int Th:Psi| <= C_1R^{d+alpha} for Psi in C_c^1(B(0,R)), |Psi| <= 1, |D Psi| <= 1/R, R >= 1. On {h != 0}: Th = b(e(x)W+W(x)e-W_eI). Let -G0, M0 be the ee- and e-perp-components of Th.
By (3.5) and Step 4, int_{B(0,R)}|(F_i)_perp|^2 <= C_R tau^{1-alpha}kap_i + C_{R,tau}kap_i^2; let i -> infinity, then tau -> 0: P_i/kap_i -> 0 in L^1_loc. So the N-part of Th is G0 I, and (3.1) gives d_h G0 = div_y M0, d_h M0 = -grad_y G0 in D'(R^d). Hence Lap G0 = 0 in R^d.
The distribution Lap M0 satisfies d_h Lap M0 = -grad_y Lap G0 = 0, so it does not depend on h; it is 0 for h > 0 (there M0 = bW_perp); so Lap M0 = 0 in R^d. Thus Th is harmonic in R^d; by the mean value property |Th(x)| <= CC_1R^alpha for |x| <= R/2. By Liouville's theorem Th is constant, Th = b(e(x)a+a(x)e-a_eI), W = a.
*Step 6 (contradiction).* By (3.6) (R = 1) and Step 4, limsup |||(T_i-T_i^0)/kap_i - Th|||_{0,1} <= C(tau^{1-alpha}+|a|tau) for every tau, so it is 0. Let f_i = b_ie+kap_i a. At x = e/2, |f_i| <= |F_i(x)|+o(kap_i) <= 1+o(kap_i). Let b_i' = min(1,|f_i|) in [1/2,1], e_i' = f_i/|f_i|. Then T_{b_i',e_i'} = T_i^0+kap_i Th+o(kap_i),
so kap_i <= |||T_i-T_{b_i',e_i'}|||_{0,1} <= o(kap_i). Contradiction. QED

## 4. Entire solutions whose excess decays: here |F| <= 1 is used as a sign

**Lemma 4.1.** Let v in U, |e| = 1, h = x.e, 0 < alpha <= 1, C_3 < infinity, and suppose (a) |||T-T_{1,e}|||_{0,R} <= C_3 R^{-alpha} for all large R, (b) sup_{|x|<R}|v(x)-v(0)-|h|| = o(R) as R -> infinity. Then T[v] = T_{1,e} on R^d.
Proof. Take b = 1 in 3.1: r_1 = (1-|F|^2)/2 >= 0, so g = r_1+|F_perp|^2 >= |F_perp|^2 >= 0 and 0 <= P <= gI. Let psi in C_c^infinity(B(0,1)) be radial, psi >= 0, int psi = 1, psi > 0 on B(0,3/4), and M(R) = R^{-d} int g psi(x/R)dx. As g = -(T-T_{1,e})_{ee}, M(R) <= CC_3R^{-alpha} for large R.
Let p = alpha/2, Phi(R) = R^pM(R) -> 0 (R -> infinity). If Phi = 0 for all large R, then g = 0 a.e., so F_perp = 0, |F| = 1 a.e., T = T_{1,e}. Otherwise, for i = 1,2,..., Phi has a positive maximum on [i,infinity), at R_i say. With M_i = M(R_i) -> 0,
(4.1) M(lam R_i) <= lam^{-p}M_i for lam >= 1.
Let v_i(x) = (v(R_ix)-v(0))/R_i in U, with F_i, g_i, P_i, G_i. By (b) v_i -> |h| locally uniformly. By (4.1), int (g_i/M_i)psi dx = 1 and (4.2) int (g_i/M_i)psi(x/lam)dx <= lam^{d-p} for lam >= 1.
*Off the plane: sup_K|(F_i)_perp|^2/M_i -> 0 for compact K in {h != 0}.* Let K be in {h > 0} (the other side is symmetric), tau = min_K h/2, lam >= 1 so large that K lies in {|y| < lam/4, h < lam}. As in the proof of Lemma 2.1 (no dust), for large i G_i has no points in {|x| < 4lam, h > tau}, and F_i -> e uniformly on
{|x| < 3lam, h > 3tau/2}. There q_i = 1-(F_i)_e is harmonic, 0 <= q_i <= 1, so q_i <= 1-(F_i)_e^2 <= 2g_i. By the mean value property and (4.2), for |y| < lam/4: q_i(y+lam e) <= C lam^{-d} int_{B(0,2lam)}g_i dx <= C lam^{-p}M_i, and |grad q_i| <= C_{lam,tau}M_i at y+h'e, 2tau <= h' <= lam.
Since d_hF_perp = grad_yF_e and |F_perp|^2 <= 1-F_e^2 <= 2q, |(F_i)_perp(y+he)| <= (2q_i(y+lam e))^{1/2} + int_h^lam |grad q_i(y+h'e)|dh' <= C lam^{-p/2}M_i^{1/2}+C_{lam,tau}M_i on K. So limsup_i sup_K|(F_i)_perp|^2/M_i <= C lam^{-p} for all large lam.
*Limit.* By (4.2), for a subsequence, (g_i/M_i)dx -> G0, (P_i/M_i)dx -> P0 weakly as measures, 0 <= P0 <= G0 I, P0 = 0 on {h != 0}. By (3.2): int zeta_hh dG0 + int D_y^2 zeta:(I dG0-dP0) = 0 for zeta in C_c^infinity(R^d).
For 0 <= phi in C_c^infinity(R^k) let pi(A) = int 1_A(h)phi(y)dG0. With zeta = zeta_1(h)phi(y) we see that pi'' is a signed Radon measure on R. So pi has a continuous density, and pi({0}) = 0. Hence G0({h = 0}) = 0, P0 = 0, and Lap G0 = 0 in R^d.
So G0 is a nonnegative harmonic function on R^d, that is, a constant; int psi dG0 = 1 gives G0 = 1; but (4.2) gives lam^d = int psi(x/lam)dG0 <= lam^{d-p} for lam > 1. Contradiction. QED

## 5. Epsilon-regularity: the excess decays at all points of G near a flat point

Fix alpha = 1/2 (any alpha in (0,1) works) and beta = d+1+alpha.

**Lemma 5.1 (weighted supremum).** There are eta_0 in (0,1) and C_4, depending only on d, such that for every eta in (0,eta_0] the following holds. Let u in U, z_* in G, 0 < eps_1 <= eta, s > 0, 0 <= eps <= 1, eta eps^alpha <= eps_1, ell(z) = 2(s+eps|z-z_*|^2), D = {(z,t): z in G, |z-z_*| < 1/8, ell(z) <= t <= 1/2}, and suppose
(a) kappa^1(z,t) <= eta on D;   (b) kappa(z,t) <= eps_1^2 t^{-d-1} on D.
Then kappa(z,t) <= C_4[eps_1t^alpha+eta(ell(z)/t)^alpha] for (z,t) in D with |z-z_*| < 1/16.
Proof. Suppose not. Then the pair (1/i, 16^beta i) in place of (eta_0,C_4) fails for i = 1,2,...: there are eta_i <= 1/i and data u_i, z_*, eps_1, s, eps (index i suppressed) that satisfy the hypotheses with eta_i, but not the conclusion with C_4 = 16^beta i. Let rho(z,t) = eps_1t^alpha+eta_i(ell(z)/t)^alpha, d_z = 1/8-|z-z_*|, W = d_z^beta kappa/rho on D.
S_i = sup_D W > i, and S_i < infinity because t >= 2s on D and kappa <= C. Choose (z_i,t_i) in D with W(z_i,t_i) >= S_i/2, kap_i = kappa(z_i,t_i) > 0. By (b), i/2 <= d_z^beta eps_1^2t^{-d-1}/(eps_1t^alpha) <= (d_z/t)^beta at (z_i,t_i), so t_i/d_{z_i} -> 0.
By (a), kap_i <= eta_i -> 0 and i/2 <= eta_i/(eta_i(ell/t)^alpha), so ell(z_i)/t_i -> 0; the optimal b at (z_i,t_i) tends to 1, because |T_{b,e}-T_{1,e'}| <= C(kappa+kappa^1) for optimal pairs. Let v_i = (u_i)_{z_i,t_i}. We verify (H1), (H2) of Lemma 3.3 for v_i. Let R >= 1, z in G, |z-z_i| <= Rt_i, t = lam t_i. For large i, d_z >= d_{z_i}/2, and
ell(z) <= 2s+4eps|z_i-z_*|^2+4eps R^2t_i^2 <= 2ell(z_i)+4eps R^2t_i^2, so ell(z)/t_i -> 0 uniformly, and (z,t) is in D for delta <= lam <= R (i large). So kappa(z,t) <= S_i rho(z,t)d_z^{-beta} <= 2^{beta+1}(rho(z,t)/rho(z_i,t_i))kap_i. If z = z_i, the quotient is <= max(lam^alpha,lam^{-alpha}): this is (H1). In general, for lam <= 1,
rho(z,t) <= eps_1t_i^alpha+lam^{-alpha}eta_i[2(ell(z_i)/t_i)^alpha+(4R^2)^alpha eps^alpha t_i^alpha] <= lam^{-alpha}(3+(4R^2)^alpha)rho(z_i,t_i), since eta_i eps^alpha <= eps_1: this is (H2). Lemma 3.3 gives a contradiction. QED

**Proposition 5.2.** There are kappa_* in (0,1) and C_5, depending only on d, such that for u in U, 0 in G with kappa^1(0,1) <= kappa_*: kappa(z,t) <= C_5t^{1/2} and the optimal b is >= 5/8 for all z in G, |z| < 1/16, 0 < t <= 1/2.
Proof. *Step 1: there is kappa_* such that kappa^1(z,t) <= eta for all z in G, |z| <= 1/4, 0 < t <= 1/2* (eta <= eta_0 is fixed so small that kappa^1(z,t) <= eta implies b >= 5/8 for the optimal pairs). Suppose not: there are u_j in U, 0 in G_j, k_j = kappa^1(0,1) = |||T-T_{1,e_j}|||_{0,1} -> 0, and (z_0,t_0) with
z_0 in G_j, |z_0| <= 1/4, kappa^1(z_0,t_0) > eta (index j suppressed). For z in G_j, |z| < 1/2, let s(z) = sup{t in (0,1/2]: kappa^1(z,t) > eta}, = 0 if there is no such t. By (2.1), kappa^1(z,t) <= t^{-d-1}k_j; so s(z) <= eps_0 := (k_j/eta)^{1/(d+1)} -> 0. Let eps = eps_0^{1/2}.
*Selection.* If there is z_1 in G_j, |z_1| < 1/2, with s(z_1) > 2(s(z_0)+eps|z_1-z_0|^2), pass to z_1, and so on. Since s(z_i) >= 2^i s(z_0) > 0 and s <= eps_0, this stops at some z_n =: z_*. As s(z_i) <= 2^{i-n}eps_0 and |z_i-z_{i-1}| <= (s(z_i)/2eps)^{1/2}, |z_*-z_0| <= 4(eps_0/eps)^{1/2} = 4eps_0^{1/4} <= 1/16 for large j. So with s_* = s(z_*) > 0:
(5.1) s(z) <= 2(s_*+eps|z-z_*|^2) = ell(z) for all z in G_j, |z| < 1/2; |z_*| <= 5/16.
*Bound at z_*.* Lemma 5.1 applies with s = s_* and eps_1 = max(k_j^{1/2}, eta eps^alpha) -> 0: (a) holds by (5.1) and continuity in t, (b) since kappa <= t^{-d-1}k_j. So kappa(z_*,t) <= C_4[eps_1t^alpha+eta(2s_*/t)^alpha] for 2s_* <= t <= 1/2. By (2.2) along dyadic scales from 1/2 down to t:
(5.2) |||T-T_{1,e_j}|||_{z_*,t} <= C(k_j+eps_1+eta(s_*/t)^alpha) for 2s_* <= t <= 1/2.
*Blow-up.* v_j = (u_j)_{z_*,s_*} -> v in U, e_j -> e (subsequence); s_* -> 0. By (5.2) |||T[v]-T_{1,e}|||_{0,R} <= C eta R^{-alpha} for all R >= 2. This is (a) of Lemma 4.1. (b) of that lemma follows from Lemma 2.1 (i) for v_j (0 in supp of its measure) at the scale R, since kappa_{v_j}(0,R) <= C(eps_1+eta R^{-alpha}) and since the optimal pairs
at the scale R tend to (1,+-e) as j -> infinity and then R -> infinity. So T[v] = T_{1,e} and kappa^1_v(0,1) = 0. But kappa^1_{v_j}(0,1) = kappa^1(z_*,s_*) >= eta by the definition of s_*, so kappa^1_v(0,1) >= eta. Contradiction.
*Step 2.* We may assume kappa_* <= eta^2. Apply Lemma 5.1 with z_* = 0, eps = 0, eps_1 = kappa_*^{1/2} and an arbitrary small s > 0: (a) is Step 1, (b) holds since kappa <= t^{-d-1}kappa_*. So kappa(z,t) <= C_4[kappa_*^{1/2}t^alpha+eta(2s/t)^alpha] for |z| < 1/16, 2s <= t <= 1/2. Let s -> 0. QED

## 6. Local structure and end of the proof

**Lemma 6.1.** Let v in U, 0 in G, and suppose kappa(z,t) <= C_5t^{1/2}, with optimal b >= 5/8, for z in G, |z| < 1/16, 0 < t <= 1/2. Then there are rho > 0 and a harmonic function V on B(0,rho) with v = v(0)+|V|, V(0) = 0, |grad V(0)| = b(0) := lim_{t->0} b(0,t) (b(0,t) from an optimal pair).
Proof. (1) By (2.2) the optimal tensors at (z,t) converge to some T_{b(z),e(z)} as t -> 0, with error <= Ct^{1/2}; comparing (z',t) with (z,2t), t = |z-z'|, we see that T_{b(z),e(z)} is Hoelder continuous in z. So Lemma 2.1 gives numbers eps'(t) -> 0 (t -> 0) such that for z in G, |z| < 1/16, t small, with b = b(z), e = e(z):
(6.1) |v(x)-v(z)-b|(x-z).e|| <= eps'(t)t for |x-z| <= 3t/4;  (6.2) |(z'-z).e| <= eps'(t)t for z' in G, |z'-z| <= 3t/4, and every x with (x-z).e = 0, |x-z| <= 3t/4 has a point of G in distance <= eps'(t)t;  (6.3) |F(x)-b sgn((x-z).e)e| <= eps'(t) if |x-z| <= 3t/4, |(x-z).e| >= eps'(t)t.
Below t is so small that eps'(t) <= 1/100. Choose t_1 > 0 small and the signs so that |e(z)-e_0| <= 1/20 for z in G, |z| <= t_1, e_0 = e(0). Let pi_0 be the projection to e_0^perp.
(2) *Graph.* For z, z' in G, |z|,|z'| <= t_1, (6.2) gives |(z'-z).e_0| <= |z'-z|/10. So G n B(0,t_1) lies on the graph h = gamma(y) of a function with Lipschitz constant <= 1/9 (h = x.e_0). Let D = pi_0(G n closed B(0,t_1/2)), a compact set with 0 in D. If |p| <= t_1/8, p in e_0^perp, p not in D, let q = pi_0(z) in D be nearest to p,
sig = |p-q| <= t_1/8. Then |q| <= t_1/4, |z| <= 0.3t_1. The point x with (x-z).e(z) = 0, pi_0(x) = p has |x-z| <= 1.1sig; by (6.2) with t = 2sig there is z'' in G with |z''-x| <= 2sig/100, so |z''| <= t_1/2 and |pi_0(z'')-p| < sig, a contradiction. So with rho_1 = t_1/8: G n {|y| < rho_1, |h| < rho_1} is the whole graph Gam of gamma over {|y| < rho_1}.
(3) *v = v(0) =: 0 on Gam.* Join two points of Gam by N+1 points of Gam over equidistant points of a segment. By (6.1), (6.2) the increments are <= C eps'(C/N)/N; let N -> infinity.
(4) Let |x| < rho_1/4, x not in Gam, z the nearest point of G, sig = |x-z|; z is in Gam. By the second part of (6.2) (t = 4sig/3) and minimality |(x-z).e(z)| >= (1-2eps')sig. So v(x) >= b(1-2eps')sig-2eps'sig > 0 by (6.1), and by (6.3) F(x) = +-b(z)e(z)+O(eps'(4sig/3)) with + above and - below Gam (the direction x-z is close to +-e(z), and gamma is flat).
(5) Let V = v above Gam, V = -v below, 0 on Gam, |x| < rho_1/4. V is Lipschitz, and by (4) grad V(x) = b(z)e(z)+o(1) on both sides, so grad V extends continuously across Gam; V is C^1 and harmonic off Gam. For a test function chi the divergence theorem above Gam+del e_0 and below Gam-del e_0, del -> 0, gives int grad V.grad chi = 0 (the two boundary terms cancel).
So V is harmonic, v = |V|, grad V(0) = b(0)e(0). QED

**6.2 Proof of the Theorem.** Let u in U, mu != 0, sup|F| = 1. By Z2, (2.3), |F| <= 1/2 a.e. on G; so there are x_j not in G with |F(x_j)| -> 1. Let r_j = dist(x_j,G) in (0,infinity), z_j in G, |z_j-x_j| = r_j.
*Step 1: kappa^1(z_j,Rr_j) -> 0 for every R >= 1.* Let v_j = u_{z_j,r_j}, x_j' = (x_j-z_j)/r_j, |x_j'| = 1. Every subsequence has a further one with v_j -> v in U, x_j' -> x'. B(x_j',1) has no points of the support for v_j, so F_{v_j} -> F_v near x' and |F_v(x')| = 1, x' not in G(v). By Z2, (2.2), the measures of v_j give B(x_j',3L) a mass >= delta_0,
so mu_v != 0. By Prop. 6, v = c+|x.e-b|. As 0 in G(v_j), "no dust" (proof of Lemma 2.1) shows that v is not affine near 0, so b = 0, T[v] = T_{1,e} and kappa^1_{v_j}(0,R) -> kappa^1_v(0,R) = 0.
*Step 2.* Let kappa_* be from Prop. 5.2, and for large j R_j = sup{R >= r_j: kappa^1(z_j,t) <= kappa_* for r_j <= t <= R}. By Step 1 R_j/r_j -> infinity.
*Case A: R_j = infinity for some j.* For every R >= r_j Prop. 5.2 applies to u_{z_j,R}: kappa(z_j,t) <= C_5(t/R)^{1/2} for t <= R/2. Let R -> infinity: kappa(z_j,t) = 0 for all t > 0. So T[u] = T_{b,e} on R^d with fixed b >= 1/2, e. Hence F = +-be a.e., u is a function of x.e, convex since Lap u >= 0, not affine since mu != 0: u = c+b|x.e-h_0|, and b = sup|F| = 1. This is the claim.
*Case B: R_j < infinity for all large j.* We derive a contradiction. Let v_j = u_{z_j,R_j}, tau_j = r_j/R_j -> 0. By continuity kappa^1_{v_j}(0,1) = kappa_*, so for a subsequence v_j -> v in U with (6.4) kappa^1_v(0,1) = kappa_*. By Prop. 5.2 kappa_{v_j}(z,t) <= C_5t^{1/2}, with optimal b >= 5/8, for z in G(v_j), |z| < 1/16, 0 < t <= 1/2.
(i) Let (b_j(t),e_j(t)) be optimal for v_j at (0,t). By (2.2), |b_j(t)-b_j(t')| <= Ct^{1/2} for t' < t <= 1/2. With t' = tau_j and Step 1 (kappa^1_{v_j}(0,tau_j) -> 0): b_j(t) >= 1-Ct^{1/2}-o(1).
(ii) The same bounds hold for v: every z in G(v) is a limit of points of G(v_j), so kappa_v(z,t) <= C_5t^{1/2} with some optimal b >= 5/8 for z in G(v), |z| < 1/16, t <= 1/2; and for z = 0, with an optimal b >= 1-Ct^{1/2}. Moreover 0 in G(v): otherwise v is C^2 near 0, but by Lemma 2.1 (i) for v_j at (0,t), in the limit |v-v(0)-b|x.e|| <= t/20 on B(0,3t/4)
with b >= 5/8, for small t; at x = +-(3t/4)e this contradicts v(x)+v(-x)-2v(0) = O(t^2).
(iii) By Lemma 6.1 v = v(0)+|V| on B(0,rho), V harmonic, |grad V(0)| = 1. |grad V|^2 is subharmonic, and <= 1 because it is |F_v|^2 off {V = 0}. So |grad V| = 1 on B(0,rho), and |F_v| = 1 at points of B(0,rho) outside G(v). Since mu_v != 0, Prop. 6 gives v = c+|x.e-b'|, b' = 0 because 0 in G(v). So T[v] = T_{1,e}, kappa^1_v(0,1) = 0, in contradiction to (6.4). QED

With 1.4 this proves Theorem X' and Theorem X.

## 7. Checks and log
- (2.3), (3.2) and N = gI-P were checked with exact rational arithmetic for random harmonic polynomials u (degree 3, d = 3 and 4, Gaussian weights): both sides agree.
- 04:56 PT start; 05:46 PT plan complete; 05:59 PT all proofs written; then a second critical reading of every step, 1.3 written out in full; 06:01 PT report complete.
