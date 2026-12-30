Curated by Paata Ivanisvili

# Blind reconstruction (second reader), N055, constructor H, fifth report (non-integer s > 5, all dimensions)

| statement | verdict | level |
|---|---|---|
| S4-thin (Sections 6-10) | PROVED | 2 |
| S1 from L7 (Section 2) | PROVED (reduction only) | 2 |
| L2 (Section 3), L3 (4.3), L4 (Section 5) | PROVED | 2 |
| L5 (Section 8), L6 (Section 9) | PROVED WITH CHANGES (closeness constant depends on s only; see Section 11) | 2 |
| L7 | not treated (left, as asked) | - |
| S2 | only the reduction of Section 1 (left to the first reader, as asked) | 1 |

Input: blind_inputs/n055_H5_blind_statements.md (md5 e7ae3f40...). For the facts named there under (i) and (ii): only the statement files blind_inputs/n055_R4_blind_statements.md (S2 = thinness) and blind_inputs/n055_H4_blind_statements.md (S2). Own earlier report: n055_R7_blind_reconstruction.md. The sheet N055 and the other files were not opened. Started: 30 December 2026, 04:56 Pacific.

## 0. Plan (first version)

S2: (a) trivial range r <= T^{-2C_0} from (w0), (w2); (b) test (w1) with X = phi^2 Y: the weighted equation has an error of total mass <= C; (c) compare with a measure on L by (w4); (d) monotonicity / no concentration for the pair energy with kernel |v|^{1-s} on an n-dimensional space.
S1: thinness (i) puts supp mu near an affine plane of dimension <= floor(s)+1 up to the scale t; blow-up at a scale R in [t^2/T, t]; S2 gives the compactness of the energy at the diagonal.

## 1. S2: reduction to a measure without weight (proved)

Notation: v = x-y, e(r) = int phi^2U_r dnu = int int_{|v|<=r}phi(x)^2|v|^{1-s}dnu dnu, lam = phi nu (a finite measure with compact support), e'(r) = int int_{|v|<=r}|v|^{1-s}dlam dlam.

**1.1** e'(r) <= e(r) <= e'(r)+r^2/2 for 0 < r <= 1. Proof. By symmetry e(r)-e'(r) = (1/2)int int_{|v|<=r}(phi(x)-phi(y))^2|v|^{1-s}dnu dnu, and |v|^{1-s} <= r^2|v|^{-s-1}; use (w3). In particular e'(1) <= 1.

**1.2** |int int_{|v|<=1}K(v).(Y(x)-Y(y))dlam dlam| <= 4 sup|Y| for every bounded Lipschitz field Y.
Proof. X = phi^2Y is Lipschitz with compact support in Omega. Write
 phi(x)^2Y(x)-phi(y)^2Y(y) = phi(x)phi(y)(Y(x)-Y(y)) + (phi(x)-phi(y))(phi(x)Y(x)+phi(y)Y(y)).
(Check: the second product is phi(x)^2Y(x)+phi(x)phi(y)Y(y)-phi(x)phi(y)Y(x)-phi(y)^2Y(y).) By (w1), (w2) the left side of (w1) is at most sup|Y|. The second product gives at most (1/2)sup|Y| int int_{|v|<=1}|phi(x)-phi(y)|(phi(x)+phi(y))|v|^{-s} <= (1/2)sup|Y| (w3)^{1/2}(int int 2(phi(x)^2+phi(y)^2)|v|^{1-s})^{1/2} <= sup|Y|, by Cauchy-Schwarz and (w2). So (1/2)|int int phi(x)phi(y)K(v).(Y(x)-Y(y))dnu dnu| <= 2 sup|Y|. []

**1.3** int int_{|v|<=1}|x_N-y_N|^2|v|^{-s-1}dlam dlam <= T^{-c_0} (from (w4), since phi(x)phi(y) <= (phi(x)^2+phi(y)^2)/2).
**1.4** e(r) <= C(s)T^{C_0}r for 0 < r <= 1 (from (w0): U_r(x) <= C(s)T^{C_0}r if phi(x) > 0, and int phi^2dnu <= 1).

So S2 follows from: a finite measure lam with compact support, e'(1) <= 1, with 1.2, 1.3 and e'(r) <= CT^{C_0}r, satisfies e'(r) <= C_1r^z.

**Level 2 from here on.** At 06:08 Pacific the coordinator allowed the level 2 files. I opened blind_inputs/n055_H5_level2.md (md5 d7a5abc9...; lemmas L1-L7 for S1, no proofs) and blind_inputs/n055_H4_level2.md, whose statements that file allows as given. Section 1 above was proved before (level 1). Order of work now: S1 (with S2 = L1 as given), then S2.

## 2. S1 follows from L7 (level 2; quoted: H4-L4, H4-L5, H4-L6 of n055_H4_level2.md, first level of thinness)

Notation of the level 2 files; m = floor(s), k = m+1, E = supp mu, g_s = s/2+3/(2(s-2)) = (s^2-2s+3)/(2(s-2)). Let g' < g_s and suppose M = mu(B(0,T)) <= C_*T^{g'} for a sequence T -> infinity. After a multiplication by a constant and a translation th_mu <= 1 and 0 in E.

**2.1** g_s < (s+1)/2 because s > 5. With eps_0 = 1/(s+4), H4-L6 gives a > 0 and t < T^{1-eps_0} for large T. Also a <= C/T, so t^{s+1} = M/a >= cMT, and M >= mu(B(0,1)) > 0, so t >= cT^{1/(s+1)}.
**2.2 Flat scales.** Let 0 < eps <= eps_0/8, eps_1 = eps' = eps, h = max(1,T^{4eps-1}t^2) (< t/4 for large T). Every scale r in [h,T^{eps}t] is eps-flat over L_1 (dim L_1 <= k): for x in E, |x| <= T^{eps/4}r put r_0 = max(T^{eps/4}r,T^{eps}t) <= T^{1-eps}; then |x_{N_1}-b_1| <= T^{eps-1}r_0^2. If r_0 = T^{eps/4}r this is <= T^{3eps/2-1}T^{eps}t r <= T^{5eps/2-eps_0}r <= T^{-eps}r. If r_0 = T^{eps}t it is T^{3eps-1}t^2 <= T^{-eps}h <= T^{-eps}r.
**2.3 The scale t.** D_T(t)+at <= CM/t^s (th(0,2^jt) <= M(2^jt)^{-s}; at = M/t^s). H4-L4 (t' = t, field q' = q, f(r) = C(d,s)ar) gives FF(t) <= CT^{C_7eps}M/t^s and |Q_h| <= CT^{C_7eps}M/t^s+C log T sup_{h<=r'<=t}th(0,4r').
**2.4 Down to h.** Let al, eps_4 > 0. L7, applied on [r_T,t], where r_T in [h,t] maximises r^{al}FF(r) up to a factor 2, gives FF(r) <= 2T^{eps_4}(t/r)^{al}FF(t) <= 2T^{eps_4+al}FF(t) for h <= r <= t. For 4r' <= t th(0,4r') <= FF(4r'); for t/4 <= r' <= t th(0,4r') <= Mt^{-s}. So FF(4h)+|Q_h| <= T^{C_8(eps+eps_4+al)}M/t^s for large T, C_8 = C_8(d,s).
**2.5 End.** E_mu(B(0,1)) >= 2^{1-s}mu(B(0,1))^2 > 0 does not depend on T. H4-L5 with R = h: c <= h^{(s-3)/2}T^{C_8(eps+eps_4+al)}M/t^s.
If h = 1: M/t^s = at <= CT^{-eps_0}, impossible when C_8(eps+eps_4+al) < eps_0. If h = T^{4eps-1}t^2: c <= T^{C_9(eps+eps_4+al)}T^{-(s-3)/2}Mt^{-3}, and Mt^{-3} <= CM^{(s-2)/(s+1)}T^{-3/(s+1)}; so M >= cT^{((s-3)(s+1)+6)/(2(s-2))-C_{10}(eps+eps_4+al)} = cT^{g_s-C_{10}(eps+eps_4+al)}. For small eps, eps_4, al this contradicts M <= C_*T^{g'}. So S1 follows from L7. []

## 3. L2 (weak limits): proof (level 2; quoted: H4-L1, H4-L2 with n = k; s-1 < k <= s+1)

C denotes constants that depend on d, s, al, A' only; rho = 2^i >= 1 is fixed and j >= j(rho).

**3.1 Local form of the equation.** Let mu in R, rho >= 1, X in Lip_0(B(0,2rho)). (LE) with n > 8rho, after moving the pairs with exactly one point in B(0,4rho) to the right side, reads
 (1/2)int int_{B(0,4rho)^2}K(x-y).(X(x)-X(y))dmu dmu = -int G.X dmu, G(x) = q'+int_{|y|>=4rho}[K(x-y)-K(-y)]dmu(y), q' = q_n+int_{4rho<=|y|<n}K(-y)dmu(y). (3.1)
For |x| <= 2rho: |G(x)-q'| <= C|x|int_{|y|>=4rho}|y|^{-s-1}dmu. (3.2)
For mu = mu_j the last integral is <= sum_{2^i>=4rho, i<I_j}2^{-i(s+1)}A'2^{(i+1)(s-al)}+o(1) <= C rho^{-1-al} (j >= j(rho)); so |G-q'| <= C rho^{-al} on B(0,2rho).
**3.2 Bound for q'.** Use (3.1) with 8rho in place of rho and X = psi e, e = q'/|q'|, psi = 1 on B(0,8rho), 0 off B(0,16rho), Lip psi <= 1/(8rho): |q'|mu_j(B(0,8rho)) <= C rho^{-1}E_{mu_j}(B(0,32rho))+C rho^{-al}mu_j(B(0,16rho)) <= C rho^{s-2al}. The vectors q' for 8rho and for a smaller rho' in [rho/8,8rho] differ by at most int_{4rho'<=|y|<32rho}|y|^{-s}dmu_j <= C rho^{-al}. So for these radii |G| <= C(rho^{-al}+rho^{s-2al}/mu_j(B(0,8rho))) on the balls in question, and int_{B(0,8rho)}|G|dmu_j <= C rho^{s-2al}. (3.3)
**3.3 Transversal energy.** Let L, b be from the definition of flatness, w = x_N-b, |w| <= T_j^{-c_0} on supp mu_j cap B(0,32rho). Take X = psi^2w in (3.1) (radius 4rho in place of rho), psi = 1 on B(0,4rho), 0 off B(0,8rho), Lip psi <= 1/(4rho). With v = x-y, v_N = w(x)-w(y):
 K(v).(X(x)-X(y)) = |v|^{-s-1}[(1/2)(psi(x)^2+psi(y)^2)|v_N|^2+(1/2)(psi(x)^2-psi(y)^2)v_N.(w(x)+w(y))],
and the second term is in modulus <= (1/4)(psi(x)^2+psi(y)^2)|v_N|^2+CT_j^{-2c_0}|psi(x)-psi(y)|^2. With (3.3) for the right side,
 int int_{B(0,4rho)^2}|v_N|^2|v|^{-s-1}dmu_j dmu_j <= CT_j^{-2c_0}rho^{-2}E_{mu_j}(B(0,16rho))+CT_j^{-c_0}rho^{s-2al} <= CT_j^{-c_0}rho^{s-2al}(1+T_j^{-c_0}/rho). (3.4)
**3.4 No concentration.** Let nu(F) = rho^{al-s}mu_j(rho F). Then th_nu <= rho^{al}T_j^{C_0} <= T_j^{C_0+1}; nu(B(0,4))+E_nu(B(0,4)) <= C (scaling: E_nu(B) = rho^{2al-s-1}E_{mu_j}(rho B)); nu satisfies (e2) with G_nu(x) = rho^{al}G(rho x), |G_nu| <= C(1+1/nu(B(0,8))) <= C(1+1/nu(B(0,2))) by (3.3); and (e4) with T_j^{-c_0} by (3.4). H4-L2 (with C_0+1, c_0) gives z > 0 depending on s, C_0, c_0 and C with int int_{B(0,1)^2,|x-y|<=r}|x-y|^{1-s}dnu dnu <= Cr^z. Scaled back: int int_{B(0,rho)^2,|x-y|<=r}|x-y|^{1-s}dmu_j dmu_j <= C rho^{s+1-2al}(r/rho)^z. (3.5)
**3.5 The limit.** Rotate so that L = R^k for all j. The masses of balls are bounded, so mu_j -> nu weakly for a subsequence; |b| <= T_j^{-c_0} since 0 in supp mu_j, so nu lives on R^k. mu_j x mu_j -> nu x nu weakly; with (3.5) (uniform integrability at the diagonal) E_{mu_j}(B) -> E_nu(B) if nu(dB) = 0, nu satisfies (3.5) and nu(B(0,2^i)) <= A'2^{i(s-al)} for all i >= 0.
**3.6 The equation.** Let nu != 0 and X in Lip_0(B(0,rho_1)), 4rho > 2rho_1, nu(dB(0,4rho)) = 0 (change 4rho slightly if necessary). |K(v).(X(x)-X(y))| <= Lip(X)|v|^{1-s}, so the left side of (3.1) for mu_j converges to that for nu. By 3.2 the vectors q'_{j,rho} are bounded in j for large rho (nu(B(0,rho)) > 0); for a subsequence they converge for every rho = 2^i, to q_rho. By (3.2) the limit equation is (1/2)int int_{B(0,4rho)^2}... = -q_rho.int X dnu+O(rho_1rho^{-1-al}nu(B(0,rho_1))). Let rho -> infinity: the left side converges because int_{|y|>=4rho}|y|^{-s}dnu <= C rho^{-al}; so q_rho -> Q and nu has the constant field Q. Thus nu is in the class L_k of H4 with a_1 = al (extend X from R^k to R^d by a cut-off in the normal variable). By H4-L1 Q = 0, i.e. zero field, and th_nu(p,r) <= CD_p(R)(R/r)^{1-be} with be, C depending on s only.
**3.7 Energy.** For x in B(p,R): D_x(2R) <= 2^{s+2}D_p(R), so int_{B(p,R)}|x-y|^{1-s}dnu(y) <= C sum_{i>=0}(2^{-i}R)^{1-s}(2^{-i}R)^sD_p(R)2^{i(1-be)} <= CRD_p(R), and E_nu(B(p,R)) <= CRD_p(R)nu(B(p,R)) <= CD_p(R)^2R^{s+1}. This proves L2. []

Remark. The proof does not use that al is small, nor an upper bound for |b| in advance.

## 4. A sup bound for heights (Lemma H) and L3 (level 2; uses S2)

**4.1 S2 in homogeneous form.** Under (w0), (w1) (no normalization), division of phi by a constant gives
 int phi^2U_rdnu <= C_1r^zA(phi), A(phi) = int phi^2(1+U_2+|G|)dnu+int int_{|v|<=1}|phi(x)-phi(y)|^2|v|^{-s-1}dnu dnu+T^{c_0}int int_{|v|<=1}phi(x)^2|v_N|^2|v|^{-s-1}dnu dnu. (4.1)
For nu = mu_j as in L2 (with limit != 0), Omega = B(0,R+2), 4rho >= 4R+16, (w1) holds with G_1(x) = G(x)+int_{|y|<4rho,|x-y|>1}K(x-y)dmu_j(y), and |G_1| <= C on Omega by (3.1)-(3.3). As in 3.3 (field X = phi^2(x_N-b)) the last term of A(phi) is <= C(second term)+C int phi^2|G_1|dmu_j. (4.2)

**4.2 Lemma H.** Let mu_j be as in L2 with a limit nu != 0, R >= 1, rho = 2^i >= R+4, delta > 0, e_j unit vectors, h_j(x) = (x.e_j-beta_j)/om_j with 0 < om_j <= 1, h_delta = (h_j-delta)_+, p_j = om_j^{-1}G.e_j with G of (3.1). Suppose, with H, kappa_0 > 0 independent of j: (a) |h_j| <= H on supp mu_j cap B(0,4rho); (b) int_{B(0,4rho)}h_delta dmu_j -> 0; (c) for x in supp mu_j cap B(0,R+1) with h_j(x) > delta: F_j(x) := int_{|y|<4rho,h_j(y)<=delta}|x-y|^{-s-1}(h_j(x)-h_j(y))dmu_j(y) >= 2|p_j(x)|+2kappa_0. Then h_j <= delta on supp mu_j cap B(0,R) for large j.
*Proof.* C does not depend on j; we drop j. Let r_i = R+2^{-i}, w = w_i = 2^{-i-1}/5 (so r_{i+1}+5w = r_i), B_i = B(0,r_i),
 Y_i = int_{B_i}h_delta dmu+int int_{B_i^2}|v|^{1-s}h_delta(x)h_delta(y)dmu dmu, Y_* = int_{B(0,4rho)}h_delta dmu.
By (b), (a) and (3.5) Y_*+Y_0 -> 0 as j -> infinity. *Test function.* phi in [0,1], phi = 0 off B(0,r_{i+1}+4w), Lip phi <= 1/w, X = phi^2h_delta e. K(v).e = om|v|^{-s-1}(h(x)-h(y)), so (3.1) is
 (1/2)int int_{B(0,4rho)^2}|v|^{-s-1}(h(x)-h(y))(phi^2h_delta(x)-phi^2h_delta(y))dmu dmu = -int p phi^2h_delta dmu. (4.3)
Pairs with h(x) > delta >= h(y): the integrand is |v|^{-s-1}(h(x)-h(y))phi^2h_delta(x); together (both orders) they give int phi^2h_delta F dmu. Pairs with both h > delta, both in B_i: with W = phi h_delta, (h_delta(x)-h_delta(y))(phi^2h_delta(x)-phi^2h_delta(y)) = |W(x)-W(y)|^2-h_delta(x)h_delta(y)(phi(x)-phi(y))^2. Pairs with both h > delta, x in supp phi, y not in B_i: the integrand is >= -|v|^{-s-1}h_delta(y)phi^2h_delta(x), |v| >= w. So if
 (force_i) int_{y not in B_i,|y|<4rho}|x-y|^{-s-1}h_delta(y)dmu(y) <= kappa_0/2 for |x| <= r_{i+1}+4w_i,
then (c) (F >= F/2+|p|+kappa_0) gives
 (1/2)int int_{B_i^2,h>delta}|v|^{-s-1}|W(x)-W(y)|^2+(1/2)int phi^2h_delta F+(kappa_0/2)int phi^2h_delta <= (1/2)Er(phi), Er(phi) = int int_{B_i^2}|v|^{-s-1}h_delta(x)h_delta(y)(phi(x)-phi(y))^2. (4.4)
*Step 1.* phi = 1 on B(0,r_{i+1}+3w). Pairs with |v| <= w and with |v| > w: Er(phi) <= w^{-2}Y_i+w^{-s-1}Y_i^2 <= 2w^{-s-1}Y_i (Y_i <= 1). We estimate A(W): int W^2(1+|G_1|) <= CH int phi^2h_delta <= C Er; in int W^2U_2 the points y with h(y) <= delta give <= 4 int phi^2h_delta F <= 4Er since h_delta(x) <= h(x)-h(y); the points y in B_i with h > delta give <= int int W(x)W(y)|v|^{1-s}+2 int int|W(x)-W(y)|^2|v|^{-s-1} <= Y_i+2Er; the other points (|v| >= w) give <= Cw^{1-s}int W^2 <= Cw^{1-s}Er. In the same way int int_{|v|<=1}|W(x)-W(y)|^2|v|^{-s-1} <= Er+2Er+Cw^{-s-1}Er. With (4.2) A(W) <= Cw^{-s-1}(Y_i+Er) <= Cw^{-2s-2}Y_i. So by (4.1), for r' = Y_i^{1/s},
 e_i := int int_{B(0,r_{i+1}+3w)^2}|v|^{1-s}h_delta h_delta <= int W^2U_{r'}dmu+r'^{1-s}Y_i^2 <= Cw^{-2s-2}Y_i^{1+z/s}+Y_i^{1+1/s} <= Cw^{-2s-2}Y_i^{1+z/s}.
*Step 2.* phi = 1 on B_{i+1}, 0 off B(0,r_{i+1}+w). By (4.4) (kappa_0/2)int_{B_{i+1}}h_delta dmu <= w^{-2}e_i+w^{-s-1}Y_i^2. Hence Y_{i+1} <= C_*2^{(2s+4)i}Y_i^{1+z/s}. (4.5)
*Iteration.* Let kap = z/s, K = (2s+4)/kap (> s+2), and theta > 0 with C_*theta^{kap}2^K <= 1. If Y_l <= theta 2^{-Kl} for l <= i, then (4.5) gives it for i+1, provided (force_i) holds. For |x| <= r_{i+1}+4w_i = r_i-w_i the left side of (force_i) is <= w_0^{-s-1}Y_*+sum_{l<i}w_{l+1}^{-s-1}Y_l (y in B_l\B_{l+1} has |x-y| >= w_{l+1}) <= C(Y_*+theta) <= kappa_0/2 for small theta and large j. As Y_0 <= theta for large j, Y_i -> 0, so int_{B(0,R)}h_delta dmu = 0. []

**4.3 L3.** Let mu_j -> cH_P, c > 0, R >= 1, delta > 0. There are finitely many unit vectors e^l orthogonal to P with max_l y.e^l >= |y|/2 for y orthogonal to P. Lemma H for h = x.e^l (om = 1, beta = 0): (a) is clear, (b) holds since h_delta = 0 on P. (c): for h(x) > delta the integrand of F is >= 0; the points |y| < R+1, |h(y)| < delta/2 give F(x) >= (2R+2)^{-s-1}(delta/2)mu_j(...) >= 4kappa_0 for large j with kappa_0 > 0 independent of rho. By (3.2) and 3.6 |p_j(x)| <= |q'_{j,rho}|+C(R+1)rho^{-1-al}+o(1), q'_{j,rho} -> q_rho, and q_rho -> Q = 0 as rho -> infinity. So for a fixed large rho |p_j| <= kappa_0 on B(0,R+1) for large j. Hence x.e^l <= delta, |x_perp| <= 2delta on supp mu_j cap B(0,R) for large j. []

## 5. L4 (the heights improve): proof (level 2)

Suppose L4 is false (with a constant C >= 2, see 5.5). Then there are T_j -> infinity, de_j, om_j -> 0 and T_j-flat mu_j, (de_j,om_j)-planar along P (after a rotation the same P), for which no P' as in L4 exists. By (c) of the definition (2^{I_jal2} >= 1/om_j -> infinity) the hypotheses of L2 hold with A' = A, al = g-al4 (s-al = m+al4, s+1-2al = m+1-g+2al4), and mu_j -> H_P. C(rho) does not depend on j; rho = 2^i >= 1, j >= j(rho). Put h_j = x_perp/om_j (values in P^perp); |h_j(x)| <= 2^{i(1+al2)} for x in supp mu_j, |x| <= 2^i.

**5.1 The field.** Let p_{j,rho} = om_j^{-1}G_perp, G from (3.1), and p'_{j,rho} = om_j^{-1}q'_perp. For |x| <= 2rho
 |p_{j,rho}(x)-p'_{j,rho}| = |int_{|y|>=4rho}{|x-y|^{-s-1}h_j(x)-(|x-y|^{-s-1}-|y|^{-s-1})h_j(y)}dmu_j(y)| <= C(rho)+C|x|int_{|y|>=4rho}|y|^{-s-2}|h_j(y)|dmu_j(y) <= C(rho):
for |y| < 2^{I_j} the last integral is <= C sum_i 2^{i(-s-2+1+al2+m+al4)} = C sum_i 2^{-i(1+g-al2-al4)}, and for |y| >= 2^{I_j} we use |h_j(y)| <= |y|/om_j and the tail <= om_j^2. In the same way p'_{j,rho}-p'_{j,rho'} = O(C(rho,rho')). (5.1)
**5.2 Energy of the heights.** D_j(rho) := int int_{B(0,rho)^2}|v|^{-s-1}|h_j(x)-h_j(y)|^2dmu_jdmu_j <= C(rho), |p'_{j,rho}| <= C(rho). Proof. X = psi^2x_perp in (3.1), psi = 1 on B(0,rho), 0 off B(0,2rho): as in 3.3, (1/4)int int psi(x)^2|v|^{-s-1}|h_j(x)-h_j(y)|^2 <= C(rho)E_{mu_j}(B(0,4rho))+int|p_{j,rho}||h_j|psi^2dmu_j <= C(rho)(1+|p'_{j,rho}|). X = psi e, e in P^perp a unit vector: |p'_{j,rho}.e|int psi dmu_j <= C(rho)+(1/2)int int_{B(0,4rho)^2}|v|^{-s-1}|h_j(x)-h_j(y)||psi(x)-psi(y)| <= C(rho)(1+D_j(4rho)^{1/2}). With (5.1): |p'_{j,rho}| <= C(rho)(1+|p'_{j,rho}|)^{1/2}. []
**5.3 The limit of the heights.** For a subsequence h_jmu_j -> hH_P weakly (h_j is locally bounded and mu_j -> H_P), |h| <= 2^{i(1+al2)} on P cap B(0,2^i), and p'_{j,rho} -> p_rho. Let psi be Lipschitz with compact support. In (1/2)int int_{B(0,4rho)^2}|v|^{-s-1}(h_j(x)-h_j(y))(psi(x)-psi(y))dmu_jdmu_j = -int p_{j,rho}psi dmu_j the part |v| <= eta is <= D_j(4rho)^{1/2}Lip(psi)(int int_{|v|<=eta}|v|^{1-s}dmu_jdmu_j)^{1/2} <= C eta^{z/2} by (3.5); the rest converges for a continuous cut-off (products of weakly convergent measures). As rho -> infinity the far parts tend to 0 (sum_i 2^{i(-s-1+1+al2+m+al4)} = sum_i 2^{-i(g-al2-al4)} < infinity), so with some constant vector p_0
 (1/2)int int_{PxP}|x-y|^{-m-g-1}(h(x)-h(y))(psi(x)-psi(y))dxdy = -p_0.int psi dx, that is int_P h(-Lap)^{(1+g)/2}psi dx = c p_0 int psi dx. (5.2)
By approximation this holds for Schwartz functions psi ((-Lap)^{(1+g)/2}psi = O(|x|^{-m-1-g}), |h| = O(|x|^{1+al2}), al2 < g). A Schwartz function with Fourier transform in C_c^infinity(R^m\{0}) is of the form (-Lap)^{(1+g)/2}psi with psi of the same kind, int psi = 0; so h^ is supported in {0}, h is a polynomial, and by its growth (1+al2 < 2) it is affine: h = h(0)+l(x), |l| <= 2 (|h| <= 1 on B(0,1)).
**5.4 Strong and uniform convergence.** For x in supp mu_j cap B(0,R) and fixed r in (0,1), mu_j(B(x,r)) >= cr^m for large j, since dist(x,P) <= C(R)om_j. The mean h_j^r(x) of h_j over B(x,r) (measure mu_j) converges uniformly to the mean of h (B(x,r) replaced by a continuous cut-off), so to h(x) up to 2r, and int_{B(0,R)}|h_j-h_j^r|^2dmu_j <= C r^{s+1-m}D_j(R+1) <= C(R)r^{1+g}. So int_{B(0,R)}|h_j-h|^2dmu_j -> 0, h(x) := h(0)+l(x_P). (5.3)
Lemma H for (h_j-h).e, e in P^perp a unit vector; this is (x.e_j-beta_j)/om'_j with om'_j = om_j/|e-om_jl^*e| <= om_j. (a) clear, (b) from (5.3). The function p_j of Lemma H is e.p_{j,rho}-G.l^*e, bounded by C(rho) (5.1, 5.2, 3.2). (c): if (h_j-h)(x).e > delta, then F_j(x) >= (delta/2)r_0^{-s-1}mu_j{y in B(x,r_0): (h_j-h)(y).e <= delta/2} >= c delta r_0^{-1-g} for fixed r_0 and large j, by (5.3); take r_0 small. So sup{|h_j-h|: x in supp mu_j, |x| <= R} -> 0 for every R. As 0 in supp mu_j, h(0) = 0. (5.4)
**5.5 End.** P'_j := {y+om_jl(y): y in P}; |x_{perp'}| = dist(x,P'_j) <= om_j|h_j(x)-l(x_P)|, |P'_j-P| <= 2om_j; by (|h| <= 1 on B(0,1), h(0) = 0) even |l| <= 1. For |x| <= 2^{i-1}, i >= 1: |x_{perp'}| <= om_j2^{(i-1)(1+al2)}+om_j2^{i-1} = (1/2)om_j2^{i(1+al2)}(2^{-al2}+2^{-i al2}) <= (1/2)2^{-al1}om_j2^{i(1+al2)} for i >= i_0(g), since al2 > al1. For i < i_0 the same bound holds for large j by (5.4). This is a contradiction. L4 is proved. []

# S4-thin (statement: blind_inputs/n055_S4thin_statement.md, md5 84b732b0...; read at 06:38 Pacific)

**Plan.** L3 = 4.3 and L4 = Section 5 are used. New: Proposition R (Section 7): a zero field measure on R^m close to H^m has a point x_0 at which it is asymptotic to a multiple of H^m at all small scales. With L4 this gives L5 (Section 8), then the iteration L6 (Section 9) and S4-thin (Section 10). Quoted: S2 of H4, S2 of H5, L2 (also derived in Section 3 from H4-L1, H4-L2). Constants: al1 = g/4, al2 = g/2, al4 = g/8, alpha := 1-g = m+1-s in (0,1), k = m+1.

## 6. Definitions, L4 in horizon form

**6.1 Planar.** R_om := om^{-1/al2} = om^{-2/g}. mu in R with 0 in supp mu is (de,om)-planar along P (dim P = m) if
(a) mu is de-close to H_P; (b) |x_perp| <= om max(1,|x|)^{1+al2} for all x in supp mu; (c) mu(B(0,rho)) <= A rho^{m+al4} and E_mu(B(0,rho)) <= A rho^{m+1-g+2al4} for 1 <= rho <= R_om, and int_{|y|>=R_om}|y|^{-s-1}dmu <= om^2.
(For |x| >= R_om (b) is void.) A = A(s) := 16E_1+8om_m+1, E_1 = E_{H^m}(B(0,1)), om_m = H^m(B(0,1)). mu^{x,r,c}(F) = c^{-1}r^{-m}mu(x+rF). T-flat for (c_0,C_0): as in the level 2 file.

**6.2 L4 in this form.** For all c_0, C_0 there are de0, om1 in (0,1), T5: if mu is T-flat for (c_0,C_0), T >= T5, and (de0,om)-planar along P, 0 < om <= om1, there is P', |P'-P| <= 2om, with |x_{perp'}| <= (1/2)2^{-al1}om max(1,2|x|)^{1+al2} for all x in supp mu; in other words (b) holds for mu^{0,1/2,c} along P' with 2^{-al1}om in place of om.
*Proof.* Section 5 with R_{om_j} in place of 2^{I_j} (used there: (b) and the growth for |y| < R_{om_j}; |h_j(y)| <= |y|/om_j and the tail <= om_j^2 for |y| >= R_{om_j}); so h_j -> l uniformly on supp mu_j cap B(0,R), |l| <= 1. For |x| >= rho_0(g): |x_{perp'}| <= om_j|x|^{1+al2}+om_j|x| <= 2^{al2-al1}om_j|x|^{1+al2} = (1/2)2^{-al1}om_j(2|x|)^{1+al2}; for |x| <= rho_0 |x_{perp'}| = o(om_j). []

## 7. Proposition R (a regular point of zero field measures on R^m, m < s < m+1)

**Class K(C_1,a').** Measures nu on R^m (nu = 0 allowed) with
(N1) zero field: (1/2)int int K(x-x').(X(x)-X(x'))dnu dnu = 0 for all Lipschitz X: R^m -> R^m with compact support;
(N2) nu(B(p,r)) <= C_g r^s(R/r)^{1-be}Dbar_p(R) for p in R^m, 0 < r <= R, Dbar_p(R) = sum_{j>=0}2^{-j}(2^jR)^{-s}nu(closed B(p,2^jR)); C_g, be in (0,1) fixed (from L2, depending on s only; we may decrease be, so be < 1-g);
(N3) nu(B(0,R)) <= C_1R^{s-a'} for R >= 1 (a' > 0).
(N1), (N2) are invariant under translations, dilations and multiplication by constants.

**Proposition R.** There is de_R = de_R(s,A) > 0: if nu is in K(A,g-al4) and de_R-close to H^m, then there are x_0 in supp nu, |x_0| <= 1/4, and b(r) > 0 such that for r -> 0: nu(x_0+r.)/b(r) -> H^m weakly, b(tr)/b(r) -> t^m uniformly for t in [1,2], r^{s-1}b(r)^{-2}E_nu(B(x_0,r)) -> E_1.

**7.1 Potentials.** a := g in (0,1), so m+a = s, a+alpha = 1. For X = (x,y), y >= 0: u(X) = int[(|x-x'|^2+y^2)^{(1-s)/2}-(1+|x'|^2)^{(1-s)/2}]dnu(x') (convergent by (N3)), U = u(.,0). With L_af = div(y^a grad f): L_au = 0 for y > 0 (|X|^{-(m-1+a)} is the fundamental solution), and -y^a d_yu -> c_a nu weakly as y -> 0, c_a = (s-1)int(1+|x|^2)^{-(s+1)/2}dx. For nu = H^m: u = const-c_2y^alpha, c_2 = c_a/alpha. By (N2), nu(B(p,r)) <= C(R_0)r^{s-1+be} (|p| <= R_0, r <= 1), so u is locally Hoelder continuous (exponent be) for y >= 0; nu has no atoms, and nu(B') = 0 for every (m-1)-dimensional sphere B' (m-1 < s-1+be), so J below is continuous.

**7.2 Compactness.** A sequence nu_l in K(C_1,a') has a subsequence with nu_l -> nu weakly, nu in K(C_1,a'), u_l-u_l(0) -> u-u(0) locally uniformly on {y >= 0} and in H^1_loc(y^a), E_{nu_l}(B) -> E_nu(B) if nu(dB) = 0.
*Proof.* The bound nu_l(B(p,r)) <= C(R_0)r^{s-1+be} is uniform; so int int_{|v|<=eta}|v|^{1-s} is <= C eta^{be} locally, the energies converge and (N1) passes to the limit (far part <= CN^{-a'}). (N2): nu(open ball) <= liminf nu_l(open ball), limsup nu_l(closed ball) <= nu(closed ball), and the tails of Dbar are uniformly small. The u_l-u_l(0) are equicontinuous and converge pointwise. For v_l = (u_l-u_l(0))-(u-u(0)) and a cut-off zeta: int zeta^2y^a|grad v_l|^2 = -2int zeta v_ly^a grad zeta.grad v_l+c_a int zeta^2v_l d(nu_l-nu) (y = 0), so int zeta^2y^a|grad v_l|^2 <= 4int y^a|grad zeta|^2v_l^2+2c_a sup_{supp zeta}|v_l|(nu_l+nu)(supp zeta) -> 0. []

**7.3 Identities.** Let nu satisfy (N1)-(N3), z in R^m, w = U(z)-u, B_r^+ = {|X-z| < r, y > 0}, S_r^+ its spherical boundary, rho = |X-z|, w_rho the radial derivative,
D(r) = int_{B_r^+}y^a|grad w|^2, H(r) = int_{S_r^+}y^aw^2, J(r) = c_a int_{B(z,r)}w dnu, I(r) = int_{S_r^+}y^aww_rho, h = r^{-s}H, G = r^{1-s}D, N = G/h = rD/H, A(r) = mean of w over S_r^+ (weight y^a). Then for a.e. r (h, G, J are locally absolutely continuous or monotone):
(7.1) A(r) = (s-1)int_0^r rho^{-s}nu(B(z,rho))d rho; h >= c A^2; nu(B(z,r)) <= Cr^{s-1}A(2r) <= Cr^{s-1}h(2r)^{1/2}.
(7.2) h' = 2r^{-s}I, I = D+J. (7.3) G' = 2r^{1-s}int_{S_r^+}y^aw_rho^2.
(7.4) If w is not constant near z and H > 0: (log N)' >= 2J/H, (log h)' = 2N/r+2J/H.
*Proof.* (7.1): the mean of |X-x'|^{1-s} over S_r^+ is max(r,|x'-z|)^{1-s} (mean value property of even L_a-harmonic functions; flux), so A(r) = int_{B(z,r)}(|x'-z|^{1-s}-r^{1-s})dnu; then Cauchy-Schwarz and A(2r) >= (s-1)nu(B(z,r))int_r^{2r}rho^{-s}d rho. (7.2): h(r) = int_{S_1^+}theta_y^aw(z+r theta)^2; and D = int_{S_r^+}y^aww_rho-int_{B(z,r)}w(y^ad_yw) with y^ad_yw -> c_a nu. (7.3): for a Lipschitz field Xt = (X,Y) with compact support, Y = 0 on y = 0,
 int_{y>0}{y^a(|grad u|^2div Xt-2grad u.DXt grad u)+ay^{a-1}Y|grad u|^2} = c_a(s-1)int int K(x-x').(X(x)-X(x'))dnu dnu; (7.5)
for smooth densities this is the divergence theorem for y^a(|grad u|^2Xt-2(Xt.grad u)grad u), whose divergence is the integrand; in general replace nu by nu_eta = nu*chi_eta (smooth mollifier in x): grad u_eta = (grad u)*chi_eta -> grad u in L^2_loc(y^a), nu_eta x nu_eta -> nu x nu weakly, and nu_eta(B(p,r)) <= Cr^{s-1+be} with C independent of eta (s-1+be < m), so the pairs |v| <= t contribute O(t^{be}) to the right side, uniformly in eta. By (N1) the right side is 0. Xt = zeta(rho)(X-z), zeta -> 1_{[0,r]}: (s-1)D-rD' = -2r int_{S_r^+}y^aw_rho^2 (m+1+a-2 = s-1). This is (7.3). (7.4): (log N)' = 2int y^aw_rho^2/D-2I/H >= 2I^2/(HD)-2I/H = 2IJ/(HD) >= 2J/H: if J >= 0 use I >= D; if J < 0 <= I use I <= D; if I < 0 then IJ > 0 > J. []

*Proof of Proposition R.* Suppose it is false. Then there are nu_l in K(A,g-al4), nu_l -> H^m, without the conclusion. By 7.2 theta_l := sup{|u_l(X)-u_l(0)+c_2y^alpha| : |X| <= 3, y >= 0} -> 0. We show the conclusion for large l; drop l and put eps = 8theta+1/l, gam = 1-g/2 in (alpha,1).

**7.4 Contact point.** Let x_0 be a maximum point of U(x)-eps|x|^gam on |x| <= 2. Then eps|x_0|^gam <= U(x_0)-U(0) <= theta <= eps/8, so |x_0| <= 1/8; and since |x|^gam <= |x_0|^gam+|x-x_0|^gam,
(7.6) w := U(x_0)-u satisfies w(x,0) >= -eps|x-x_0|^gam for |x-x_0| <= 1.
*Barrier.* Coordinates with x_0 = 0; tau = y/|X| in [0,1]. For q real: L_a|X|^q = q(q+s-1)y^a|X|^{q-2}; L_a(y^alpha|X|^q) = q(q+s-1+2alpha)y^{a+alpha}|X|^{q-2}; L_a(y^2|X|^q) = y^a|X|^q[2(1+a)+q(q+s+3)tau^2]. Let
 Phi_3 = eps(-|X|^gam+K'y^2|X|^{gam-2}+lam'y^alpha|X|^{gam-alpha}), so
 L_aPhi_3/(eps y^a|X|^{gam-2}) = -gam(gam+s-1)+K'[2(1+a)-(2-gam)(gam+s+1)tau^2]+lam'(gam-alpha)(gam+alpha+s-1)tau^alpha.
With K' = gam(gam+s-1)/(1+a) this is >= 0 for tau <= tau_0, tau_0^2 = (1+a)/((2-gam)(gam+s+1)), and with a large lam' = lam'(s) also for tau >= tau_0. Phi := (c_2/2)y^alpha+Phi_3. On y = 0: Phi = -eps|x|^gam <= w. On |X| = 1: Phi <= (c_2/2+eps(K'+lam'))y^alpha-eps <= c_2y^alpha-2theta <= w, if eps(K'+lam') <= c_2/2 (l large). L_aPhi >= 0 = L_aw, so by the maximum principle w >= Phi in B_1^+:
(7.7) w >= (c_2/2)y^alpha-eps|X-x_0|^gam in B_1^+(x_0). Hence A(r) >= c r^alpha-eps r^gam >= c'r^alpha, h(r) >= c'r^{2alpha} for 0 < r <= 1 (l large; centre x_0).
By (7.1) nu(B(x_0,r)) > 0 for all r > 0: x_0 in supp nu.

**7.5 The frequency at x_0.** From now on constants may depend on nu. By (7.6) J(r) >= -c_a eps r^gam nu(B(x_0,r)), and A' = (s-1)r^{-s}nu(B(x_0,r)), H = r^sh >= c r^sA^2. So 2J/H >= -Cr^gam A'/A^2, and for r < rho <= 1 int_r^rho t^gam A'A^{-2}dt <= r^gam/A(r)+gam int_r^rho t^{gam-1}/A(t)dt <= C rho^{gam-alpha}. With (7.4):
(7.8) N(r) <= N(rho)exp(C rho^{gam-alpha}), 0 < r < rho <= 1; so kap := lim_{r->0}N(r) exists.
*kap > 0*: |h(r)^{1/2}-h(r/2)^{1/2}| <= int_{r/2}^r t^{-s/2}(int_{S_t^+}y^aw_rho^2)^{1/2}dt <= CG(r)^{1/2} = C(N(r)h(r))^{1/2}. If kap = 0, then h(2^{-i}) >= c_delta(1-delta)^i for every delta > 0; but h(r) <= Cr^{2be} (Hoelder, w(x_0) = 0). Contradiction.
(7.9) For delta in (0,kap) there is rho_delta: (1/2)(rho/r)^{2(kap-delta)} <= h(rho)/h(r) <= 2(rho/r)^{2(kap+delta)}, 0 < r < rho <= rho_delta. (Lower bound: (log h)' >= 2N/r-2J^-/H; upper bound: (log h)' <= 2N/r+(log N)'.)
(7.10) kap <= alpha, by h(r) >= c'r^{2alpha} and the lower bound in (7.9).

**7.6 Blow-ups.** b_1(r) = r^{s-1}h(r)^{1/2} >= c r^m, nu_r = nu(x_0+r.)/b_1(r); its potential difference U_r(0)-u_r is w_r(X) = w(x_0+rX)/h(r)^{1/2}. Let delta = min(al4,kap/2). By (7.1), (7.9), (7.10) nu_r(B(0,R)) <= CR^{s-1}(h(2Rr)/h(r))^{1/2} <= CR^{s-1+kap+delta} <= CR^{m+al4} for 1 <= R <= rho_delta/(2r), C = C(s); for larger R nu_r(B(0,R)) <= C_delta(Rr)^{m+al4}/b_1(r) <= C_delta r^{al4}R^{m+al4} <= R^{m+al4} for small r. So nu_r is in a fixed class K(C,g-al4) for small r. Let nu_{r_i} -> nu_inf, r_i -> 0, w_inf its potential difference (7.2). Then h_inf(1) = 1, N_inf(rho) = kap for all rho > 0, and w_inf >= 0 on R^m because eps(r|x|)^gam/h(r)^{1/2} <= Cr^{gam-alpha}|x|^gam -> 0. So J_inf >= 0, and (log N_inf)' = 0 in (7.4) forces J_inf = 0, I = D and equality in the Cauchy-Schwarz inequality, w_rho = (kap/rho)w:
(7.11) w_inf is homogeneous of degree kap, w_inf >= 0 on R^m, w_inf = 0 on supp nu_inf, nu_inf != 0.

**7.7 Cones.** Let C be the set of all nu != 0 with (N1)-(N3) for which w = U(0)-u is >= 0 on R^m and homogeneous of a degree kap(nu) in (0,alpha]. H^m is in C, degree alpha. *Claim: every nu in C is cH^m.*
(i) kap_* = inf kap(nu) is attained: normalise h(1) = 1; nu(B(0,R)) <= CR^{s-1}h(2R)^{1/2} <= CR^{s-1+kap(nu)} <= CR^m, so 7.2 applies to a minimising sequence. The limit is homogeneous of degree kap_*, h = 1; kap_* = 0 would give D = 0, w = w(0) = 0, impossible.
(ii) Let nu in C have degree kap_*. By homogeneity D(r) = r^{s-1+2kap_*}D(1), H(r) = r^{s+2kap_*}H(1), so N is constant; (7.4) gives J <= 0, and J >= 0 since w >= 0 on R^m. So J = 0, w = 0 on supp nu, and N = rI/H = kap_* (I = D, w_rho = kap_*w/rho). Let z in supp nu, z != 0 (there are no atoms). U(z) = U(0), so the function U(z)-u is the same w, J_z = 0, and by (7.4) N_z is nondecreasing on (0,infinity); H_z > 0 (if w = 0 on some S_r^+(z), then D_z(r) = I_z(r) = 0 and w = 0 by analyticity in y > 0); and N_z(r) -> kap_* for r -> infinity, since r^{-kap_*}w(z+rX) = w(z/r+X) -> w(X). So kap_z := N_z(0+) <= kap_* <= alpha. 7.5 and 7.6 hold at z with eps = 0 (kap_z > 0 by Hoelder continuity; (log h_z)' = 2N_z/r <= 2kap_*/r, so h_z(tr) <= t^{2kap_*}h_z(r) for t >= 1 and the rescaled measures satisfy nu_{z,r}(B(0,R)) <= CR^{s-1+kap_*} <= CR^m for all R >= 1). So a blow-up of nu at z is in C with degree kap_z; hence kap_z >= kap_*, N_z = kap_* is constant and w is homogeneous of degree kap_* about z too. Then w(z+X) = t^{-kap_*}w(z+tX) = w(z/t+X) -> w(X) (t -> infinity): w and nu are invariant under the translation by z. Since w is homogeneous, nu(tF) = t^{s-1+kap_*}nu(F) and S = supp nu is a closed cone; S+z = S for all z in S, so S is a linear subspace, and nu = cH^j on S. By (N2) nu(B(0,r)) <= Cr^{s-1+be}, so j >= s-1+be > m-1, S = R^m, nu = cH^m, and kap_* = alpha. As all degrees are <= alpha, (ii) applies to every nu in C. []

**7.8 End.** By (7.10), (7.11) nu_inf is in C, so nu_inf = c_3H^m, with c_3 = c_3(s) fixed by h_inf(1) = 1. So nu_r -> c_3H^m for r -> 0. Put b(r) = c_3b_1(r). nu(B(x_0,tr))/b(r) -> t^m om_m uniformly for t in [1,2] (monotone functions, continuous limit) and nu(B(x_0,tr))/b(tr) -> om_m give b(tr)/b(r) -> t^m; the energies converge by 7.2. So nu satisfies the conclusion, a contradiction. QED (Proposition R)

## 8. L5 (one block)

de_* := de_R(s,A) from Proposition R, decreased so that de_*-close to H_P implies mu(B(0,1)) >= om_m/2. It depends on s only (not on c_0, C_0).

**L5.** For all c_0 in (0,1), C_0 >= 1 there are N, om0 in (0,1), T6: if mu in R is T-flat for (c_0,C_0), T >= T6, and (de_*,om)-planar, 0 < om <= om0, then there are x in supp mu, |x| <= 1, 1 <= i <= N, c > 0 such that mu^{x,2^{-i},c} is (de_*,om/2)-planar and th_mu(x,2^{-i}) >= 2th_mu(0,1).

*Proof.* Suppose not. Then there are T_j -> infinity, om_j -> 0, N_j -> infinity and T_j-flat, (de_*,om_j)-planar mu_j (after rotations along the same P) without such a pair (x,i), i <= N_j.
**8.1 The limit.** By (c) L2 applies (al = g-al4, 2^{I_j} ~ R_{om_j}; the shell between 2^{I_j} and R_{om_j} adds O(2^{-I_j(1+g-al4)}) to the tail). For a subsequence mu_j -> nu with convergence of energies; by (b) nu lives on P = R^m; nu is in K(A,g-al4), it is de_*-close to H^m, and E_nu(B(0,rho)) <= A rho^{m+1-g+2al4} for rho >= 1. Let x_0, b(r) be from Proposition R, and x_j in supp mu_j, x_j -> x_0; |x_j| <= 1/2.
**8.2 Growth of nu at x_0.** There is r_3 < 1/8 such that for 0 < r <= rho <= r_3: b(rho) <= 2(rho/r)^{m+al4/2}b(r), nu(B(x_0,rho)) <= 2om_mb(rho), E_nu(B(x_0,rho)) <= 2E_1rho^{1-s}b(rho)^2. So b(r) >= c_6r^{m+al4/2} for r <= r_3. For r <= r_4 (small) and rho' >= 1, rho = r rho':
 nu(B(x_0,rho)) <= (A/2)rho'^{m+al4}b(r), r^{s-1}E_nu(B(x_0,rho)) <= (A/2)rho'^{m+1-g+2al4}b(r)^2. (8.1)
Proof. rho <= r_3: the left sides are <= 4om_m rho'^{m+al4/2}b(r) and <= 8E_1rho'^{1-s+2m+al4}b(r)^2, and 2m+1-s = m+1-g. rho > r_3: they are <= C(r_3)rho^{m+al4} and <= C(r_3)r^{s-1}rho^{m+1-g+2al4}; divided by b(r), b(r)^2 this is <= C r^{al4/2}rho'^{m+al4} and <= C r^{al4}rho'^{m+1-g+2al4}. []
**8.3 Growth of mu_j at x_j.** Let mu_j^{[r]} := mu_j^{x_j,r,c}, c = b(r)/r^m. For fixed r it converges to nu(x_0+r.)/b(r), with energies. Let r <= r_5 and bet > 0 be fixed with
 r bet^{-2/g} <= 1/8 and C_8r <= bet^2 (C_8 = c_6^{-1}2^{s+2}). (8.2)
Then for large j mu_j^{[r]} satisfies (c) of 6.1 with om = bet om_j. Proof. Note rR_{bet om_j} = r bet^{-2/g}R_{om_j} <= R_{om_j}/8. For 1 <= rho' <= 1/r: (8.1) and the convergence (monotone functions of rho', bounded range; A/2 < A). For 1/r <= rho' <= R_{bet om_j}, rho = r rho' >= 1: B(x_j,rho) is in B(0,2rho), 2rho <= R_{om_j}, so mu_j(B(x_j,rho))/b(r) <= A2^{m+1}rho^{m+al4}/(c_6r^{m+al4/2}) = A[2^{m+1}c_6^{-1}r^{al4/2}]rho'^{m+al4}, and in the same way the energy is <= A[2^{m+2}c_6^{-2}r^{al4}]rho'^{m+1-g+2al4}; r_5 is so small that both brackets are <= 1. Tail: with rho_j = rR_{bet om_j} -> infinity it equals b(r)^{-1}r^{s+1}int_{|y-x_j|>=rho_j}|y-x_j|^{-s-1}dmu_j <= b(r)^{-1}r^{s+1}2^{s+1}[om_j^2+CA rho_j^{-(1+g-al4)}]; here rho_j^{-(1+g-al4)} = C(r,bet)om_j^{2/g+7/4} <= om_j^2/(CA) for large j; so the tail is <= C_8r^{1+g-al4/2}om_j^2 <= (bet om_j)^2. []
**8.4 The heights.** For y in supp mu_j: |(y-x_j)_perp| <= om_j(max(1,|y|)^{1+al2}+1) <= 8om_jmax(1,|y-x_j|)^{1+al2}. So (b) holds for mu_j^{[r]}, r = r_5, along P with om = (8/r_5)om_j. Let r(l) = r_52^{-l}, bet_l = 2^{-al1 l}8/r_5, r_5 a power of 2. (8.2) holds for all pairs (r(l),bet_l): r(l)bet_l^{-2/g} = r_5(r_5/8)^{2/g}2^{-l/2} <= 1/8; C_8r_52^{-l} <= 64r_5^{-2}2^{-gl/2} for small r_5. Let de0 = de0(d,s,c_0/2,C_0+1,A) from 6.2, and let r_5 also be so small that nu(x_0+r.)/b(r) is (de0/4)-close to H_P for r <= r_5. *Claim:* for each fixed L and j >= j(L), l = 0,...,L: (b) holds for mu_j^{[r(l)]} with om = bet_lom_j along a plane P_{j,l}, |P_{j,l}-P| <= C(L)om_j. l = 0 is done. Step l -> l+1: mu_j^{[r(l)]} is T_j-flat for (c_0/2,C_0+1) for large j (fixed zoom), de0-close to H_{P_{j,l}} (large j), satisfies (b) and by 8.3 (c) with om = bet_lom_j; so 6.2 gives (b) for its zoom by 1/2, that is for mu_j^{[r(l+1)]}, with 2^{-al1}bet_lom_j = bet_{l+1}om_j. (The normalising constant c plays no role in (b).) []
**8.5 End.** Choose L so large that bet_L <= 1/2, (8.2) holds for (r(L),1/2), nu(x_0+r(L).)/b(r(L)) is (de_*/4)-close to H_P, and (om_m/2)c_6r(L)^{-g+al4/2} >= 2A. Then for large j mu_j^{[r(L)]} is (de_*,om_j/2)-planar along P_{j,L}: (a) by convergence, (b) by 8.4, (c) by 8.3 with bet = 1/2. And th_{mu_j}(x_j,r(L)) = r(L)^{-s}mu_j(B(x_j,r(L))) >= r(L)^{-s}(om_m/2)b(r(L)) >= 2A >= 2th_{mu_j}(0,1). r(L) = 2^{-i} with a fixed i <= N_j: a contradiction. []

## 9. L6 (iteration)

**L6 (form used).** For all c_0 in (0,1), C_0 >= 1 there are om_* in (0,1), T_* such that no mu in R is T-flat for (c_0,C_0) with T >= T_* and (de_*,om_*)-planar.
*Proof.* Let mu_0 = mu be such a measure. For mu in R with 0 in supp mu put Th(mu) = sup_{x,r}th_mu(x,r)/th_mu(0,1), a number in [1,infinity), invariant under multiplication of mu by constants. If mu_l is (de_*,om_l)-planar and L5 applies to it, put mu_{l+1} = mu_l^{x,2^{-i},c}: it is (de_*,om_l/2)-planar, 0 in supp mu_{l+1}, and since th of mu_{l+1} is a constant times th_{mu_l}(x+2^{-i}.,2^{-i}.),
 1 <= Th(mu_{l+1}) = sup th_{mu_l}/th_{mu_l}(x,2^{-i}) <= Th(mu_l)/2. (9.1)
So a contradiction follows if L5 applies for all l with 2^l <= 2Th(mu_0). We show that it applies for every l.
*Densities.* th_{mu_0}(0,1) >= om_m/2, so Th(mu_l) <= Th(mu_0) <= 2T^{C_0}/om_m, and sup th_{mu_l} = Th(mu_l)mu_l(B(0,1)) <= 2A T^{C_0}/om_m <= T^{C_0+1} for T >= T_*.
*Stage 1.* mu_l = mu^{X_l,r_l,c_l} with |X_l| <= 2 and r_l = product of the 2^{-i}. As long as r_l >= T^{-c_0/2}: for y in supp mu_l, |y| <= T^{c_0/8}, X_l+r_ly is in supp mu and |X_l+r_ly| <= T^{c_0/4}, so |y_N-b_l| <= T^{-c_0}/r_l <= T^{-c_0/2} with b_l = (b-(X_l)_N)/r_l. So mu_l is T-flat for (c_0/2,C_0+1). Let N_1, om0^{(1)}, T6^{(1)} be the constants of L5 for (c_0/2,C_0+1); om_* := om0^{(1)}, T_* >= T6^{(1)}. Then r_l >= 2^{-N_1l}, and L5 applies for all l <= l_1 := [c_0 log_2T/(2N_1)].
*Stage 2.* For l >= l_1: om_l <= 2^{-l_1} <= 2T^{-c_0/(2N_1)} <= T^{-c_3}, c_3 := c_0/(3N_1) (T >= T_*). Put c_4 = c_3/2. By (b), for y in supp mu_l, |y| <= T^{c_4/4}: |y_perp| <= T^{-c_3}T^{3c_4/8} <= T^{-c_4}. So mu_l is T-flat for (c_4,C_0+1) (L any k-dimensional subspace containing the plane P of mu_l, b = 0). Let N_2, om0^{(2)}, T6^{(2)} be the constants of L5 for (c_4,C_0+1); they depend on d, s, c_0, C_0 only. For T >= T_* we have T >= T6^{(2)} and T^{-c_3} <= om0^{(2)}, so L5 applies for every l >= l_1. []
(The closeness de_* is the same in both stages because it depends on s only; this is where Proposition R helps. The proof works for every om_* <= om0^{(1)}, with the same T_*; this is used in 10.3.)

## 10. Proof of S4-thin

Let mu_j be as in S4-thin and suppose mu_j -> c_1H^m|_P, c_1 > 0. After multiplication by 1/c_1 (C_0 -> C_0+1) and translations by points z_j in supp mu_j, z_j -> z in P (this changes T_j^{c_0/4}, T_j^{-c_0} by harmless factors), 0 in supp mu_j, P is a linear subspace and mu_j -> H_P.
**10.1 No concentration.** For every R >= 1: int int_{B(0,R)^2,|x-y|<=r}|x-y|^{1-s}dmu_jdmu_j <= C(R)r^z for 0 < r <= 1, j >= j(R). Proof: 3.1-3.4 with rho = R fixed and constants C(R): there the growth was only used for the bounds of mu_j(B(0,32R)), E_{mu_j}(B(0,32R)), int_{|y|>=1}|y|^{-s-1}dmu_j; they hold by (3) and the weak convergence; mu_j(B(0,8R)) >= c by the limit, so (3.3) is |G| <= C(R); (3.4) is <= C(R)T_j^{-c_0}; then S2 of H4 (n = k, Lambda_0 = C(R), exponents C_0+2, c_0/2) for the measure F -> mu_j(RF). Hence E_{mu_j}(B(0,R)) -> E_{H_P}(B(0,R)) = E_1R^{m+1-g}.
**10.2 Zoom.** For l = 1,2,... let r_l = 2^{-l}, mu'_l = r_l^{-m}mu_{j_l}(r_l.) with j_l so large that for 1 <= rho <= 1/(2r_l): mu'_l(B(0,rho)) <= 2om_m rho^m, E_{mu'_l}(B(0,rho)) <= 2E_1rho^{m+1-g} (H_P is invariant under the zoom), mu'_l is (1/l)-close to H_P, and mu'_l is T_{j_l}-flat for (c_0/2,C_0+2). By (3) int_{|y|>=1/(2r_l)}|y|^{-s-1}dmu'_l = r_l^{1+g}int_{|y|>=1/2}|y|^{-s-1}dmu_{j_l} <= Cr_l^{1+g} -> 0. So L2 applies to the sequence mu'_l (al = g-al4, 2^{I_l} ~ 1/(2r_l)), and mu'_l -> H_P. By L3 (4.3)
 sup{|x_perp| : x in supp mu'_l, |x| <= R} -> 0 (l -> infinity) for every R. (10.1)
**10.3 Planar.** Let om_* , T_* be from L6 for (c_0/2,C_0+2) (om_* may be decreased: L6 holds with every smaller om_*, see 9). For large l mu'_l is (de_*,om_*)-planar along P: (a) clear; (b) for |x| <= R_{om_*} by (10.1), for |x| >= R_{om_*} because |x_perp| <= |x| <= om_*|x|^{1+al2}; (c) the growth by 10.2 (2om_m <= A, 2E_1 <= A), the tail is <= C(s)R_{om_*}^{-1-g}+Cr_l^{1+g} = C(s)om_*^{2+2/g}+Cr_l^{1+g} <= om_*^2 if om_* is small (depending on s) and l is large. As T_{j_l} >= T_* for large l, this contradicts L6. So mu_j does not converge weakly to c_1H^m|_P. **S4-thin is proved.** QED

## 11. Summary for the coordinator (S4-thin finished at 07:09 Pacific, 30 December 2026)

**Verdict: S4-thin PROVED, level 2** (the lemma list L1-L7 was open). The targets, audits, constructor texts, CASE_TABLE.md, n055_H5_level2_S2.md and all other reconstructions of H3-H5 were not opened; the folder of the targets was only listed by name.

**Quoted without proof** (all allowed): S2 of H4 (in 10.1, and inside L2); S2 of H5 = L1 (in Lemma H, Section 4, so in L3 and L4); L2 (also derived in Section 3 from H4-L1, H4-L2). Nothing else is quoted except classical facts (Cauchy-Schwarz, maximum principle, a tempered distribution with Fourier support {0} is a polynomial).
**Proved here:** L3 (4.3), L4 (Section 5, horizon form 6.2), L5 (Section 8) and L6 (Section 9) in the forms stated there, S4-thin (Section 10). New: Proposition R (Section 7).

**Changes against the level 2 file.**
1. L5: the closeness constant is de_* = de_R(s), independent of (c_0,C_0), and de' = de_* (the file has de1 = de0(d,s,c_0/2,C_0+1,A)). So the two stages of L6 use the same closeness although the flatness constants change from (c_0/2,C_0+1) to (c_4,C_0+1).
2. Planarity uses the horizon R_om = om^{-2/g} instead of "some I with 2^{I al2} >= 1/om".
3. L6 is proved in the form "no T-flat (de_*,om_*)-planar mu with T >= T_*"; the assumptions are on mu^{x_0,r_0,c} directly.

**Order of constants.** s -> A(s), C_g, be -> de_R(s) = de_* -> [c_0, C_0] -> N_1, om0^{(1)} -> om_* -> c_3 = c_0/(3N_1), c_4 = c_3/2 -> N_2, om0^{(2)} -> T_*. In L5: limit nu, x_0 -> r_3, c_6 -> r_4 -> r_5 (uses de0 of 6.2) -> L -> j.

**Places that decide the proof** (please look here first):
(i) 7.4: the contact point with the cusp eps|x|^gam, alpha < gam < 1, and the barrier; it gives h(r) >= c r^{2alpha}, hence kap <= alpha, although nu is only a zero field measure without any density bound. (Control by computer, not part of the proof: the three L_a formulas with exact derivatives at 200 random points each, error below 1e-12; the sign of L_aPhi_3 on a grid, m = 3,...,39, 49 values of g, 2001 values of tau.)
(ii) 7.5: the frequency is almost monotone at x_0 because w >= -eps|x-x_0|^gam on R^m controls the bad term J^-.
(iii) 7.7: cones of the smallest degree are invariant under translations by their support; (N2) (dimension > m-1) then leaves only H^m.
(iv) 8.3, 8.4: planarity survives the zoom to a fixed small scale at x_j, and L4 is applied L times with fixed L before j -> infinity.
(v) 9: stage 1 loses only T^{-c_0/2} of the flatness; after it the planarity itself (om_l <= T^{-c_3}) gives the flatness for ever.

**Remarks on the statement.** No false or unclear place was found in S4-thin. The proof uses only 3 < s < d-1, s not an integer; s > 5 is not used. In hypothesis (3) only bounds are used, no smallness.
**Not done, as asked:** S2 of H5 (only the reduction in Section 1) and L7. So S1 of H5 is proved in this file only as "S1 follows from L7" (Section 2).
