Curated by Paata Ivanisvili

# Blind reconstruction, N055, constructor R, supplement R4b: thinness on the second level (Theorem C)

| statement | verdict | level |
|---|---|---|
| Theorem C, full form (C1)-(C4) | PROVED | 1 |
| Weaker form (last paragraph of the statements file) | PROVED | 1 |

Input: blind_inputs/n055_R4b_blind_statements.md (md5 5deae2ba833b6d0fd10af46f606e292e); blind_inputs/n055_R4_blind_statements.md (md5 ce0fd4781c4eaab50242e5d0417bca0e) was read, its S2 is not used. Started: 30 December 2026, 04:55 Pacific (report opened at 05:30). Finished: 05:54 Pacific.

## 0. Working notes (search for the proof; NOT part of the proof; the proof is Sections 1-5)

- N1. For a unit eigenvector f of **A** in L_1 with eigenvalue alpha > 0 and a non-decreasing phi: the field X = phi(x_f)f gives K(v).(X(x)-X(x')) = |v|^{-s-1}v_f(phi(x_f)-phi(x'_f)) >= 0, while -(q+F).X = -(q_f+alpha x_f+O(a|x|^2/T))phi(x_f) has the opposite sign where phi is supported on {q_f+alpha x_f > C a r^2/T}. So without cut-offs mu has no mass there; this would give |x_f-b| <= C r^2/(lam T) pointwise. No positivity condition is needed.
- N2. The whole difficulty is the cut-off: X = psi phi f produces the error (1/2)int int |v|^{-s-1}v_f (phi+phi')/2 (psi-psi'), of size (1/r)int phi p dmu, to be compared with varpi h int phi dmu (h = height). For the average value p ~ M r^{1-s} this is fine if r >> t_2; but p may be large at single points.
- N3. L_2 = span of the eigenvectors of **A** in L_1 with eigenvalue < delta varpi, dim L_2 <= s because the largest eigenvalue is varpi.
- N4. (S1-type positivity) |v|^{-s-1}[|v|^2-(s-1)(v.f)^2] = (3-s)^{-1} d_f^2|v|^{3-s} is positive definite.

- N5. Better than a product cut-off: X = Phi(u-eta(x))f, u = x_f-b, Phi non-decreasing, eta growing (barrier). With z = (u-eta)(x)-(u-eta)(x'), v_f = z+Delta eta, Young's inequality gives v_f(Phi-Phi') >= (1/2)z(Phi-Phi') - (1/2)(Delta eta)^2(Phi-Phi')/z, so
  (I) (1/4)int int|v|^{-s-1}z(Phi-Phi') + int(alpha u - C a r^2/T)Phi dmu <= C|grad eta|^2 int sup(Phi')p dmu.
  The error is of second order in |grad eta| = H/r (H = thickness known before). It is absorbed at points with p(x) <= T^{-c}varpi r^2, with a gain T^{-c'} of the thickness per step.
- N6. A pointwise bound p <= T^{-c}varpi r^2 would follow from a density estimate like F1 of report R7 (exponent < 1), but this is not available here (no condition on s, d). So points with large p need another argument.

- N7. Why (C4) should hold: in B(0,r) the field is q+F = O(varpi r). Large p at scale l << r needs a "pressure" of order p; directions f with alpha_f > 0 carry little energy (test X = psi^2(alpha x_f+q_f)f); in a direction with alpha_f < 0 the energy E_f = int int|v|^{-s-1}v_f^2 is <= E/(s-1) (positivity N4, true for all d > s-1). So a concentration on a set of dimension m <= s-2 is excluded by N4, and a concentration of dimension s-1 or s with p ~ varpi r^2 needs the mass varpi r^{s+1}/log >> M.
- N8. For the weaker form only f = the top eigenvector (alpha = varpi) is needed; then L_2 = f^perp in L_1 has dimension s.
- N9. Refined barrier field X = grad Psi(u-eta) = Phi(u-eta)(f-grad eta), Phi = Psi': the negative part of DX is only -Phi D^2eta, so the error in (I) is C(H/r^2) int Phi p instead of C(H/r)^2 int Phi' p, with no loss 1/kappa. It is absorbed iff p <= c varpi r^2 h/H on the support of Phi.
- N10. Weighted virial test X = w^2(x_i-c_i)f_i bounds the energy of w mu by C varpi r^2 int w^2 + commutator; with level sets of u the commutator is scale invariant, so a De Giorgi iteration in the levels gives P(k+2kappa) <= C P(k) with C > 1 and no gain. Ruled out in this form.
- N11. A virial test with the critical weight |x-x_0|^{-(s-1)+eps'} would give p <= T^{-c}varpi r^2 pointwise (the small mass M << varpi r^{s+1} compensates the loss (r/l)^{eps'}), but its positivity needs a condition on (s,d) if s >= 3. For s = 2 the field is monotone, no condition.
- N12. Virial test centred at x_0 with weight |x-x_0|^{-kappa}: perturbative positivity holds for small kappa in every dimension; localized N4 (IMS partition in shells and sectors) gives every kappa < s-1 but only for pairs |v| <= delta|x-x_0|, with a loss C_delta ~ delta^{-(s-1)} from the other pairs. So persistence of large potential from scale l to larger scales is obtained only with a power loss. Not enough for a pointwise bound of p.
- N13. Since p <= Cl for clusters of size l, p ~ varpi r^2 can occur at scales l >= c varpi r^2, which is below the thickness T^{eps_1-1}r^2 of the first level. So one cannot first reduce to R^{s+1}.
- N14. Mechanism that would give "no point at all": linear decay of the mass above level k by a factor T^{-c} per layer (T^{c'} layers), then the nonlinear step p_A <= C mu(A)^{1/s} for a set A of tiny mass (De Giorgi). Needed: a localized form of (C4), int w^2 p dmu <= T^{-c}varpi r^2 int w~^2 dmu for cut-offs w in x and in the level of u.
- N15 (promising). X = psi(x) sinh(u/kappa) f, psi a cut-off between B(0,r) and B(0,r+r/N): the product error is <= (N/r)E_f^{1/2}P^{1/2} with E_f = int int|v|^{-s-1}v_f^2 cosh, P = int p cosh; half of it is absorbed by the monotone term G ~ E_f/kappa, and
  varpi int_{B(0,r)} u sinh(u/kappa) dmu <= C (N^2 kappa/r^2) int_{B(0,r+r/N)} cosh(u/kappa) p dmu + (error of F).
  If the weighted (C4) holds, int cosh p <= T^{-c}varpi r^2 int cosh, then N steps with N = T^{c/4} give mu(|u| > j kappa) <= e^{-j}mu for kappa = T^{-c/4}H: exponentially small mass above H/2. Then the nonlinear step (p_A <= C mu(A)^{1/s}) removes the rest: the thickness H improves to H/2, and one iterates.
- N16. All linear estimates (level cut-offs, tangential virial) are borderline: the commutators are C times the main term, never small. A gain must come from M << varpi r^{s+1} and N4.
- N17 (KEY). Notation e_l(x) = l^{1-s}mu(B(x,l)), so p ~ sum over dyadic l of e_l. Local virial (V'): with X = g(|x-x_0|)(x-x_0), g ~ (l+|.|)^{-(s-1-eps')}, DX has the sum of its s-1 lowest eigenvalues > 0, so N4 + IMS localization give, delta fixed,
  l^{-(s-1-eps')} int_{B(x_0,l)}p_{<delta l}dmu <= C sum_{rho>=l} rho^{eps'}[e_rho(x_0)^2 + varpi r rho e_rho(x_0)] + top boundary term.
  (C4): put tau_0 = M l_top^{1-s}, l_top = T^{-c_1}r (tau_0 is a power smaller than varpi r^2). For a bad point stop at the largest l with e_l(x) >= beta'. There mu is doubling, e_rho <= C beta' for rho >= l, so (V') says that the average of p over B(x,5l) is <= T^{-c}varpi r^2. Vitali covering => int p dmu <= T^{-c}varpi r^2 mu.
- N18 (plan for the pointwise claim). Do N17 with the weight cosh(u/kappa): the commutator in u has the lever arm rho <= l_top << r, so it is T^{-c_1}N times the energy (beats the borderline constant of N16). Then N15 gives exponentially small mass above H/2, then the nonlinear step.

## 1. Two positivity lemmas (PROVED)

Notation: v = x-x', a prime means "at x'"; dmu dmu integrals are over pairs. k_f(v) = |v|^{-s-1}[|v|^2-(s-1)v_f^2] for a unit vector f. nu, sigma: finite nonnegative measures with compact support and int int|v|^{1-s} < infinity (true for every measure with growth <= r^s).

**Lemma 1.** int int k_f dnu dnu >= 0. Hence for R > 0: int int_{|v|<=R}k_f dnu dnu >= -R^{1-s}nu(R^d)^2.
Proof. With c_1 = 1/Gamma((s-1)/2): |v|^{1-s} = c_1 int_0^inf L^{(s-3)/2}e^{-L|v|^2}dL and (s-1)|v|^{-s-1} = 2c_1 int_0^inf L^{(s-1)/2}e^{-L|v|^2}dL. So k_f(v) = c_1 int_0^inf L^{(s-3)/2}(1-2L v_f^2)e^{-L|v|^2}dL. Here (1-2L v_f^2)e^{-L|v|^2} = -(1/2L)d_f^2 e^{-L|v|^2} has the Fourier transform (xi_f^2/2L)(pi/L)^{d/2}e^{-|xi|^2/4L} >= 0, so it is positive definite for every L. Fubini is allowed (the moduli give C|v|^{1-s}). For the second claim: k_f <= |v|^{1-s} <= R^{1-s} for |v| > R. []

**Lemma 2.** Let 0 < e' < 1/2, kp = s-1-e', l > 0, g(x) = (l^2+|x|^2)^{-kp/2}, Y(x) = g(x)x. There are del in (0,1/8), c_3 > 0, C_3, depending on s,d,e' only, such that for all nu as above, with m(x,x') = l+max(|x|,|x'|) and e_k(nu) = (2^kl)^{1-s}nu(B(0,2^{k+2}l)),
  (1/2)int int|v|^{-s-1}v.(Y-Y')dnu dnu >= c_3 int int_{|v|<=del m}g(x)|v|^{1-s}dnu dnu - C_3 sum_{k>=0}(2^kl)^{e'}e_k(nu)^2.
Proof. (i) DY = g(Id-kp x(x)x/(l^2+|x|^2)). Let h > 0 be small. Take chi_j >= 0, sum chi_j^2 = 1, supp chi_j in B_j = B(x_j,h l_j), l_j = l+|x_j|, |grad chi_j| <= C_h/l_j, overlap <= C(d), at most C_h indices j with l_j in [2^kl,2^{k+1}l]. For x,x' in B_j: Y-Y' = G_jv+O(h g_j|v|), G_j = DY(x_j) = g_j(Id-kp_j e_j(x)e_j), 0 <= kp_j <= kp, |e_j| = 1.
(ii) Near pairs |v| <= del m. From 1 = sum_j(chi_j^2+chi_j'^2)/2 = sum_j chi_jchi_j' + (1/2)sum_j(chi_j-chi_j')^2 and (chi_j-chi_j')^2 <= C_h del^2, the near part of the left side is >= (1/2)sum_j int int_near chi_jchi_j'|v|^{-s-1}v.G_jv - (Ch+C_h del^2)int int_near g|v|^{1-s}. Now v.G_jv = g_j[(1-kp_j/(s-1))|v|^2+(kp_j/(s-1))(|v|^2-(s-1)v_{e_j}^2)] and 1-kp_j/(s-1) >= e'/(s-1). On B_j x B_j the set "near" and the set {|v| <= del l_j} differ only by pairs with |v| >= del l_j/2. So by Lemma 1 for chi_j nu, the j-th term is >= (e'/(2(s-1)))g_j int int_near chi_jchi_j'|v|^{1-s} - C_{h,del}g_jl_j^{1-s}nu(B_j)^2. Sum over j; the last terms give at most C_{h,del}sum_k(2^kl)^{-kp+1-s}nu(B(0,2^{k+2}l))^2 = C sum_k(2^kl)^{e'}e_k^2. Choose h, then del small.
(iii) Pairs |v| > del m, |x| <= |x'|, |x| ~ 2^il, |x'| ~ 2^kl, i <= k: |v|^{-s}(|Y|+|Y'|) <= C_del(2^kl)^{-s}[(2^il)^{1-kp}+(2^kl)^{1-kp}]; the integral over these pairs is <= C_del 2^{i-k}(2^il)^{e'}e_ie_k + C_del(2^kl)^{e'}e_k (2^{i-k})^{s-1}e_i; the sum over i <= k is <= C_del sum_k(2^kl)^{e'}e_k^2. []

Notes to N17: (a) top boundary term of (V') with a cut-off at R: R^{-kp}P(R), P(R) = int int_{B(0,R)^2}|v|^{1-s}. Relative to the main term it is T^{-c} times the average potential at the larger radius; with K = O(1/c) radii between r/2 and r the trivial start p <= Cr is reduced to T^{-c}r Th, Th = |q_{L_1}|+varpi r = size of the field. (b) (C3) follows from (C4) with Th in place of varpi r: test X = psi e, e = q_{L_1}/|q_{L_1}|, at a radius with mu(B(0,4r)) <= T^{c/2}mu(B(0,r)) (pigeonhole, mu(B(0,1)) > 0).

Notes N19 (scheme for the pointwise claim, all exponents checked roughly). kappa = H/N_1, H = a priori bound of |u| at radius 2r, Ch = cosh(u/kappa), W^2 = psi Ch, mu^ = W^2 mu, e_rho = rho^{1-s}mu(B(.,rho)), R_c = T^{-c_1}r, tau_0 = M R_c^{1-s} << b' (stopping level) << r Th.
 A. sinh test: G + varpi int psi u sinh(u/kappa) <= C (N/r)^2 N_1 kappa PP + small, PP = int Ch p on the slightly larger ball, G = int int|v|^{-s-1}v_f tanh(v_f/2kappa)(Ch+Ch').
 B. virial with X = psi_{R_c}(x-x_j) W^2 Y(x-x_j) at stopping balls (x_j,l_j), Lemma 2 for W mu, (W mu)(B)^2 <= mu(B)mu^(B). Multiply by l_j^{kp} and sum over j; sum_j (l_j/rho)^{kp}1_{|x-x_j|<4rho} <= T^{Ce'} (disjoint balls, mass >= b' l_j^{s-1}, and mu(B(x,5rho)) <= C b' rho^{s-1}). Result:
   int_bad W^2 p <= T^{Ce'}[b' + Th R_c]mu^ + T^{Ce'}(tau_0/b')PP + T^{Ce'}(R_c^2/kappa)G.
 C. A + B: PP(r) <= T^{-c}r Th mu^(r+r/N) + T^{-c}PP(r+r/N): iterate N times.

Notes N20 (structure of the whole proof).
 - N_2 = span of the eigenvectors of **A** in L_1 with eigenvalue >= varpi/2, L_2 = the rest (dim <= s). For each such f: H(r) = sup{|x_f-b|: x in E, |x| <= r}, target A(r) = T^{3eps_1+}r^2/(lam T).
 - Downward induction in r from T/8: for r >= CT^{-eps_1}T_2 the target is trivial (A(r) > 2r). Given H(rho) <= A(rho) for rho >= 2r: the far field has relative size (t_2/r)^{s+1} (needs s+1 > 2), the error of F is T^{-3eps_1}A(r)varpi. So only two halvings H -> H/2 on balls B(z,r/2) are needed at each scale.
 - One halving: exponential estimate int cosh(u/kappa)dmu <= C mu (C of N19 iterated N times, N = N_1 = T^{eps_1}); then De Giorgi with Phi = (u-k_i)_+, pairs (x in A_i, x' not in A_i) have the good sign, pairs inside A_i cost p <= C mu(A_i)^{1/s}: m_{i+1} <= C 8^i(varpi r^2)^{-1}m_i^{1+1/s} -> 0, so no point of E with u > H/2.
 - (C4), (C3): Proposition A with kappa = infinity.

## 2. Proposition A: weighted averages of the potential (PROVED)

Remark to Lemma 2: the far pairs were estimated by moduli; so Lemma 2 also holds if the left integral is taken only over a symmetric set of pairs that contains {|v| <= del m}.

**Setting (Loc).** z in R^d, r > 0, B(z,4r) in B(0,T/16), 0 < c_0 <= 1 <= C_0, Th > 0 with
 (2.1) |q+F(x)| <= Th on E cap B(z,2r); (2.2) M r^{-s} <= T^{-c_0}Th; (2.3) T^{-C_0} <= r Th.
c_1 = c_0/(8s), R_c = T^{-c_1}r, b' = T^{-c_0/2}r Th, tau_0 = M R_c^{1-s}. So tau_0 <= T^{-3c_0/8}b' and M R_c^{-s} <= Th. e' = c_1/(100(C_0+3)) < 1/2, kp = s-1-e'; del from Lemma 2 (depends on s,d,e'). 1 <= N <= T^{c_1/2}. f a unit vector, u(x) = x_f-b, kappa in (0,inf], Ch = cosh(u/kappa) (= 1 if kappa = inf), th = tanh(v_f/2kappa). For r <= rho <= 2r (B = B(z,rho)):
 p_c(x) = int_{|v|<R_c}|v|^{1-s}dmu(x'), SS(rho) = int_B Ch dmu, PP(rho) = int_B Ch p_c dmu, GG(rho) = int int_{B x B,|v|<R_c}|v|^{-s-1}v_f th (Ch+Ch')dmu dmu (0 if kappa = inf).
C depends on s,d,c_0,C_0; T is large depending on the same numbers.

**Proposition A.** If r <= rho_1 < rho_2 <= 2r, rho_2-rho_1 >= r/N, then
 PP(rho_1) <= C T^{c_1/20}{ (b'+Th R_c)SS(rho_2) + (R_c^2/kappa)GG(rho_2) + (tau_0/b'+N R_c/r)PP(rho_2) }.
Proof. *Step 1 (stopping balls).* e_rho(x) = rho^{1-s}mu(B(x,rho)) <= rho. For rho in [R_c/200,100R_c] e_rho <= C tau_0 < b'. Call x in E cap B(z,rho_1) bad if e_rho(x) >= b' for some rho <= R_c; then l(x) := sup of these rho satisfies b' <= l(x) < R_c/200, and
 (2.4) mu(B(x,l(x))) >= b' l(x)^{s-1}, mu(B(x,rho)) <= b' rho^{s-1} for l(x) < rho <= 100R_c.
Vitali: bad points x_j, l_j = l(x_j), B(x_j,l_j) disjoint, all bad points in the union of the B(x_j,5l_j).
*Step 2 (counting).* For every x and b' <= sg <= 32R_c:
 (2.5) sum_j (l_j/sg)^{kp}1{|x-x_j|<sg, l_j<=sg} <= C T^{c_1/100}; for sg >= R_c the right side may be multiplied by tau_0/b'.
Indeed the balls with l_j in (2^{-i-1}sg,2^{-i}sg] are disjoint, lie in B(x,2sg) and have mass >= b'(2^{-i-1}sg)^{s-1}; if there is one, mu(B(x,2sg)) <= mu(B(x_j,3sg)) <= b'(3sg)^{s-1} (and <= M = tau_0R_c^{s-1}). So their number is <= C2^{i(s-1)} (times tau_0/b' if sg >= R_c), and sum_i 2^{i(s-1-kp)} = sum_i 2^{ie'} <= C(sg/b')^{e'} <= C T^{(C_0+3)e'}.
*Step 3 (local virial at x_j).* l = 5l_j, y = x-x_j, g, Y as in Lemma 2 in the variable y, m = l+max(|y|,|y'|), rho_k = 2^kl. Cut-offs: thj = 1 for |y| <= R_c/2, 0 for |y| >= R_c, |grad| <= C/R_c; eta = 1 on B(z,rho_1), supp eta in B(z,rho_1+r/(2N)), |grad eta| <= CN/r. V = Ch^{1/2}, W = eta V, W_j = thj W, X = W_j^2Y. In (LE) (n = T/8) the pairs with |v| >= R_c give int X.[int_{|v|>=R_c}v|v|^{-s-1}dmu'], at most int|X|dmu M R_c^{-s} <= Th int|X|. So
 (2.6) (1/2)int int_{|v|<R_c}|v|^{-s-1}v.(X-X')dmu dmu <= 2Th int|Y|W_j^2dmu.
Write X-X' = W_jW_j'(Y-Y')+(W_j-W_j')(W_jY+W_j'Y'). Lemma 2 for W_jmu: the left side of (2.6) is >= c_3 int int_near g|v|^{1-s}W_jW_j' - C sum_k rho_k^{e'}e_k(W_jmu)^2 - int int_{|v|<R_c}|v|^{-s}W_j|Y||W_j-W_j'|. Put mh = W^2mu.
 (3a) By Cauchy–Schwarz and (2.4) e_k(W_jmu)^2 <= rho_k^{2-2s}mu(B(x_j,4rho_k))mh(B(x_j,4rho_k)) <= C b' rho_k^{1-s}mh(B(x_j,4rho_k)) for rho_k <= 2R_c (larger k: geometric series); and rho_k^{e'+1-s} = rho_k^{-kp}.
 (3b) Far pairs |v| > del m, W_j|W_j-W_j'| <= 2(W_j^2+W_j'^2); as in (iii) of Lemma 2, with mu(B(x_j,4rho_k)) <= C b' rho_k^{s-1} for the point without weight: <= C b' sum_k rho_k^{-kp}mh(B(x_j,4rho_k)) (exponents 1, s-1, s-kp = 1+e' > 0 of the ratios of the radii).
 (3c) Near pairs. (V-V')^2 <= C(Ch+Ch')(v_f/kappa)th (with D = v_f/kappa: |V-V'| <= C|D|(V+V') if |D| <= 1, and (V-V')^2 <= Ch+Ch' if |D| > 1). |thj eta-thj'eta'| <= C|v|(R_c^{-1}1{m>=R_c/4}+N/r), m <= 3R_c, |Y| <= gm, |v| <= del m. So for every zt > 0 the near part of the last integral, and also int int_near g|v|^{1-s}(W_j-W_j')^2, are at most
   zt int int_near g|v|^{1-s}W_j^2 + C_zt{ kappa^{-1}int int_near g m^2|v|^{-s-1}v_f th(Ch+Ch') + R_c^{-kp}PP_j + (NR_c/r)int int_near g|v|^{1-s}(Ch+Ch') },
   all points in B(z,rho_2) (as R_c <= r/(2N)), PP_j = int_{B(x_j,2R_c) cap B(z,rho_2)}Ch p_c dmu.
 (3d) W_jW_j' = (W_j^2+W_j'^2)/2-(W_j-W_j')^2/2 and g' >= g/2 for near pairs. With zt small:
 (2.7) c int int_near g|v|^{1-s}W_j^2 <= C{ sum_k [b'+Th rho_k]rho_k^{-kp}mh(B(x_j,4rho_k)) + sum_k [rho_k^2/kappa]rho_k^{-kp}gg(B(x_j,4rho_k)) + sum_k (NR_c/r)rho_k^{-kp}pp(B(x_j,4rho_k)) + R_c^{-kp}PP_j }, rho_k <= 2R_c,
 where gg, pp are the measures on B(z,rho_2) with total masses GG(rho_2) and <= 2PP(rho_2) (first marginals of the double integrals).
*Step 4 (summation).* For |x-x_j| < l we have m >= l, thj = 1, g >= c l^{-kp}; so the left side of (2.7) is >= c l^{-kp}int_{B(x_j,l)}W^2p_{<del l}dmu, p_{<del l}(x) = int_{|v|<del l}|v|^{1-s}dmu'. Multiply (2.7) by l^{kp} and sum over j. For a finite measure m0 and a function ph(rho) <= ph_0 for rho <= 2R_c, (2.5) (with dyadic sg in [4rho_k,8rho_k); O(log T) values of sg) gives sum_j sum_k ph(rho_k)(l/rho_k)^{kp}m0(B(x_j,4rho_k)) <= C T^{c_1/100}log T ph_0 m0(R^d); and sum_j (l/R_c)^{kp}PP_j <= C(tau_0/b')T^{c_1/100}PP(rho_2). So
 (2.8) sum_j int_{B(x_j,5l_j)}W^2p_{<5del l_j}dmu <= C T^{c_1/50}{ (b'+Th R_c)SS(rho_2)+(R_c^2/kappa)GG(rho_2)+(tau_0/b'+NR_c/r)PP(rho_2) }.
*Step 5 (end).* Let x in E cap B(z,rho_1). If x is not bad, p_c(x) <= C sum_{dyadic rho<=2R_c}e_rho(x) <= C b' log T (use e_rho <= rho for rho <= b'). If x is bad, x in B(x_j,5l_j) for some j, and by (2.4) for x_j the part of p_c(x) with |v| >= 5del l_j is <= C b' log T. So int_{B(z,rho_1)}Ch p_c dmu <= C b' log T SS(rho_1) + the left side of (2.8) (W^2 = Ch on B(z,rho_1)). []

**Corollary A (kappa = inf, iteration).** In the setting (Loc) there are c_5 = c_5(s,c_0) > 0 and, for large T, for r <= rho_1 < rho_2 <= 2r with rho_2 = (1+h)rho_1, h > 0 fixed: int_{B(z,rho_1)}p_c dmu <= T^{-c_5} r Th mu(B(z,rho_2)). The same holds for p_T(x) = int_{|v|<T/8}|v|^{1-s}dmu' in place of p_c.
Proof. With kappa = inf, GG = 0, SS(rho) = mu(B(z,rho)). In Proposition A with a fixed N the factors b'/(r Th) = T^{-c_0/2}, R_c/r = T^{-c_1}, tau_0/b' <= T^{-3c_0/8} beat T^{c_1/20}: PP(rho) <= T^{-c_1/4}[r Th mu(B(z,rho'))+PP(rho')] for rho' >= rho+r/N, T large. Iterate K times between rho_1 and rho_2 (N ~ K/h): PP(rho_1) <= 2T^{-c_1/4}r Th mu(B(z,rho_2))+T^{-Kc_1/4}PP(rho_2), and PP(rho_2) <= C R_c mu(B(z,rho_2)) <= C T^{1+C_0}r Th mu(B(z,rho_2)). Take K = K(c_1,C_0) and c_5 = c_1/8. Finally int_{R_c<=|v|<T/8}|v|^{1-s}dmu' <= M R_c^{1-s} = tau_0 <= T^{-c_0/2}r Th.

## 3. The field on E; (C3) and (C4) (PROVED)

Let m_* = mu(B(0,1)) > 0; T is large depending on everything fixed, also on mu. Exponents: eps_2 is given, c_0 := min(1,(s+1)eps_2/4), C_0 := s+4, c_1 = c_0/(8s), c_5 = c_1/8 from Section 2; eps_1 is small depending on eps_2, eps_*.

**3.1 Sizes.** t^{s+1} = M/a >= c m_*T, so 1 <= t <= t_2 <= lam T^{1-eps_*} <= T by (H2); hence lam >= T^{-1}, a = M/t^{s+1} >= m_*T^{-s-1}, varpi >= m_*T^{-s-2}. ||**A**|| <= sa: eigenvalues are <= a, and >= -sa by the trace condition on the span of the eigenvector and s others. T^{eps_2}t_2 < T_2 = lam T^{1-3eps_1} if eps_2+3eps_1 < eps_*.
**3.2** Let T^{eps_2/4}t_2 <= r <= T_2 (so T^{eps_1}t <= r <= T^{1-eps_1}), x in E, |x| <= r. As **A**b_1 = -q_{N_1}, q+**A**x = q_{L_1}+**A**x_{L_1}+**A**(x_{N_1}-b_1), so by (H1) and |F(x)-**A**x| <= Car^2/T
  |q+F(x)-(q_{L_1}+**A**x_{L_1})| <= C C_1 a T^{eps_1-1}r^2 = C C_1 varpi r (T^{eps_1-1}r/lam) <= C C_1T^{-2eps_1}varpi r <= T^{-eps_1}varpi r.   (3.1)
Hence |q+F(x)| <= |q_{L_1}|+(s+1)varpi r, because ||**A** on L_1|| <= s varpi.   (3.2)
Also M r^{-s} = varpi r(t_2/r)^{s+1} <= T^{-c_0}varpi r.   (3.3)
So (Loc) holds, with Th = |q_{L_1}|+C varpi r (C = C(s) large), for every ball B(z,2r') in B(0,r) with r' >= r/64: (2.1) by (3.2), (2.2) by (3.3), (2.3) by 3.1.
**3.3 Proof of (C3).** Q := |q_{L_1}| > 0, e = q_{L_1}/Q. There is r in [T^{eps_2/4}t_2,T^{eps_2/2}t_2] with mu(B(0,2r)) <= T^{c_5/2}mu(B(0,r)): otherwise mu(B(0,T)) >= T^{(c_5/2)c log T}m_* > T^s. Let psi = 1 on B(0,r), 0 off B(0,3r/2), |grad psi| <= C/r, X = psi e in (LE). By (3.1) -int(q+F).X <= -(Q-3s varpi r)int psi. The left side is >= -(C/r)int_{B(0,7r/4)}p_T dmu - C M r^{-s}mu(B(0,2r)) (pairs |v| < r/4, resp. |v| >= r/4). By Corollary A (z = 0, rho_1 = 7r/4, rho_2 = 2r, Th = Q+C varpi r) and (3.3)
  (Q-3s varpi r)mu(B(0,r)) <= C T^{-c_5}(Q+C varpi r)mu(B(0,2r)) + C T^{-c_0}varpi r mu(B(0,2r)) <= C T^{-c_5/2}(Q+varpi r)mu(B(0,r)).
So Q <= C varpi r <= C varpi T^{eps_2/2}t_2 <= T^{eps_2}varpi t_2. This is (C3). []
Consequently |q+F| <= C_6 varpi r on E cap B(0,r) for T^{eps_2/2}t_2 <= r <= T_2.   (3.4)
**3.4 Proof of (C4).** For r in [T^{eps_2}t_2,T_2] apply Corollary A with z = 0, the radius r/2, rho_1 = r/2, rho_2 = r, Th = C_6 varpi r: int_{B(0,r/2)}p dmu <= C T^{-c_5}varpi r^2mu(B(0,r)); note p = p_T. This is (C4) with c = c_5/2. []

## 4. The halving lemma (PROVED)

Let f be a unit eigenvector of **A** in L_1 with eigenvalue al in [varpi/2,varpi], b_f = -q_f/al, u(x) = x_f-b_f. Then (q+**A**x)_f = al u(x), so |(q+F(x))_f - al u(x)| <= C a|x|^2/T = C varpi|x|^2/(lam T).   (4.1)
Put sg = 7eps_1/2, A(rho) = T^{sg}rho^2/(lam T), HH(rho) = sup{|u(x)|: x in E, |x| <= rho}.
Fix rho in [T^{eps_2}t_2,T_2/2] and assume **(IH)** HH(rho') <= A(rho') for all rho' in [2rho,T/8].

**Lemma 3 (halving).** Let r = rho/8, B(z,2r) in B(0,2rho), A(rho)/2 <= H <= 4A(rho), |u| <= H on E cap B(z,2r). Then |u| <= H/2 on E cap B(z,r/2) (T large, eps_1 <= c_1/100).
*4.1 Field and far terms.* By (3.4), (Loc) holds for B(z,2r) with r Th <= C varpi r^2. Let FF = sup over x in E cap B(z,2r) of int_{|v|>=R_c,|x'|<T/8}|v|^{-s-1}|v_f|dmu'. For |x'| < 4rho: |v_f| <= 2A(4rho) = 32A(rho). For 2^irho <= |x'| < 2^{i+1}rho, i >= 2: |v| >= |x'|/2, |v_f| <= 2A(2^{i+1}rho) <= C4^iA(rho). Since s+1 > 2 the sum converges:
  FF <= C M R_c^{-s-1}A(rho) = C varpi(t_2/rho)^{s+1}T^{(s+1)c_1}A(rho) <= T^{-eps_2}varpi A(rho).
With h_1 := 4(FF+sup_{B(0,2rho)}C a|x|^2/T)/varpi we get h_1 <= C T^{-sg}A(rho).   (4.2)
Let N = T^{eps_1}, kappa = H/N, S = sinh(u/kappa), Ch, th, SS, PP, GG as in Section 2. Then h_1 <= kappa and h_1 <= H/64 for large T.
*4.2 The sinh test.* For r <= rho_1 < rho_2 <= 2r, rho_2-rho_1 >= r/N:
 (4.3) GG(rho_1)+varpi int_{B(z,rho_1)}|u||S|dmu <= C (N^3/r^2)kappa PP(rho_2) + C varpi (h_1^2/kappa) mu(B(z,rho_2)).
Take X = eta^2S f, eta = 1 on B(z,rho_1), supp in B(z,rho_1+r/(2N)), |grad eta| <= CN/r. Pairs |v| >= R_c in (LE): by antisymmetry >= -FF int eta^2|S|. Pairs |v| < R_c: use S-S' = 2cosh((w+w')/2)sinh((w-w')/2), w = u/kappa, so v_f(S-S') = (Ch+Ch')v_f th and |S+S'| <= Ch+Ch'. Then
  v_f(eta^2S-eta'^2S') = (1/2)(eta^2+eta'^2)(Ch+Ch')v_f th + (1/2)(S+S')v_f(eta-eta')(eta+eta') >= (1/4)(eta^2+eta'^2)(Ch+Ch')v_f th - (Ch+Ch')(v_f/th)(eta-eta')^2,
and v_f/th <= 2kappa+|v_f| <= 4N kappa, (eta-eta')^2 <= C N^2|v|^2/r^2. The right side of (LE) is <= -al int eta^2|u||S| + (varpi h_1/4)int eta^2|S| (minus FF part), by (4.1). Where |u| >= h_1, varpi h_1|S|/4 <= al|u||S|/2; where |u| < h_1 <= kappa, |S| <= 2h_1/kappa. This is (4.3).
*4.3 Exponential estimate.* (4.4) int_{B(z,r)}cosh(u/kappa)dmu <= C mu(B(z,2r)) <= CM. Hence m^ := mu({x in B(z,r): |u(x)| >= H/4}) <= CM e^{-N/4} <= exp(-T^{eps_1}/8).
Proof. Insert (4.3) into Proposition A (r Th <= C varpi r^2, R_c = T^{-c_1}r, h_1 <= kappa, eps_1 <= c_1/100): for rho_3 = rho_1+2r/N
  PP(rho_1) <= T^{-c_1/4}[varpi r^2SS(rho_3)+PP(rho_3)].   (4.5)
Since Ch <= C for |u| < kappa and Ch <= C|S||u|/kappa for |u| >= kappa, (4.3) gives SS(rho_1) <= C mu(B(z,2r)) + C N^3(varpi r^2)^{-1}PP(rho_3). So TT(rho) := SS(rho)+T^{c_1/8}(varpi r^2)^{-1}PP(rho) satisfies TT(rho_1) <= C mu(B(z,2r)) + T^{-c_1/16}TT(rho_1+2r/N). Iterate [N/2] times from r to 2r: TT(r) <= 2C mu(B(z,2r)) + T^{-c_1N/40}TT(2r), and TT(2r) <= C e^N T^{C}mu(B(z,2r)); as N = T^{eps_1}, the last product is <= mu(B(z,2r)). []
*4.4 De Giorgi iteration.* rho_i = r/2+2^{-i-2}r, k_i = H/2-2^{-i-2}H (i >= 0), A_i = {x in E cap B(z,rho_i): u > k_i}, m_i = mu(A_i); m_0 <= m^. We show m_i <= 16^{-si}m^. Let this be true up to i. eta = eta_i = 1 on B(z,rho_{i+1}), supp in B(z,(rho_i+rho_{i+1})/2), |grad eta| <= C2^i/r, Ph = (u-k_i)_+, X = eta^2Ph f in (LE).
 (a) x, x' in A_i: v_f(eta^2Ph-eta'^2Ph') = (1/2)(eta^2+eta'^2)v_f^2+(1/2)(Ph+Ph')v_f(eta-eta')(eta+eta') >= -(1/2)(Ph+Ph')^2(eta-eta')^2 >= -C4^ir^{-2}|v|^2(Ph^2+Ph'^2). Since int_{A_i}|v|^{1-s}dmu' <= C m_i^{1/s} (growth), these pairs contribute >= -C4^ir^{-2}m_i^{1/s}int_{A_i}Ph^2dmu >= -C4^ir^{-2}H^2m_i^{1+1/s}.
 (b) x in A_i, x' not in A_i: X(x') = 0. If u(x') <= k_i, then v_f > 0 and the contribution is >= 0. Otherwise x' is not in B(z,rho_i). If x' is not in B(z,r), |v| >= r/4 >= R_c: in total >= -FF int eta^2Ph. If x' in B(z,r): x' lies in {u > H/4} cap (B(z,r) minus B(z,rho_0)) with |v| >= r/16, or in A_{j-1} minus B(z,rho_j), 1 <= j <= i, with |v| >= 2^{-j-4}r; in total >= -C r^{-s}[m^+sum_{j<=i}2^{js}m_{j-1}]int eta^2Ph >= -C r^{-s}m^ int eta^2Ph.
 (c) The right side of (LE) is <= -int(al u - C a(2rho)^2/T)eta^2Ph.
 On A_i al u >= varpi H/8, while FF+C a(2rho)^2/T <= varpi h_1/4 <= varpi H/256 and C r^{-s}m^ <= varpi H/64. So (varpi H/16)int eta^2Ph <= C4^ir^{-2}H^2m_i^{1+1/s}; and int eta^2Ph >= (k_{i+1}-k_i)m_{i+1} = 2^{-i-3}H m_{i+1}. Hence m_{i+1} <= C8^i(varpi r^2)^{-1}m_i^{1/s}m_i <= C8^i16^{-i}T^{C}m^^{1/s}m_i <= 16^{-s}m_i for large T.
So mu({x in B(z,r/2): u > H/2}) = 0. This set is open and E = supp mu, so it contains no point of E. With -f in place of f: |u| <= H/2 on E cap B(z,r/2). []

## 5. Proof of Theorem C (PROVED)

**5.1 Choice of the constants.** Given d, s, eps_*: e_2 := eps_*/2. Given eps_2 in (0,e_2]: c_0, C_0, c_1, c_5, e', del as in Sections 2, 3 (they depend on s,d,eps_2 only). e_1 := min(c_1/100, eps_2/100, eps_*/100). Given eps_1 in (0,e_1], C_1: T_0 large, depending also on m_* = mu(B(0,1)).
**5.2 Subspaces.** L_2 := span of the eigenvectors of **A** in L_1 with eigenvalue < varpi/2, N_2 := span of f_1..f_n, orthonormal eigenvectors in L_1 with eigenvalue >= varpi/2 (then <= varpi). The largest eigenvalue varpi belongs to N_2, so dim L_2 <= s. b_2 := sum_i b_{f_i}f_i.
**5.3 (C1).** Fix f = f_i. Claim: HH(rho) <= A(rho) for all rho in [T^{eps_2}t_2,T/8].   (5.1)
A(rho) = rho(rho/T_2)T^{eps_1/2}, because sg = 7eps_1/2 and T_2 = lam T^{1-3eps_1}. By (C3) |b_f| <= 2|q_{L_1}|/varpi <= 2T^{eps_2}t_2. So for T^{-eps_1/4}T_2 <= rho <= T/8: HH(rho) <= rho+|b_f| <= 2rho <= T^{eps_1/4}rho <= A(rho) (T^{eps_2}t_2 <= T^{-eps_1/4}T_2 by (H2)). Now let T^{eps_2}t_2 <= rho <= T_2/2 and suppose (5.1) holds on [2rho,T/8]. Then on E cap B(0,2rho) |u| <= A(2rho) = 4A(rho). Lemma 3 with H = 4A(rho) for all z in B(0,3rho/2) (B(z,rho/4) in B(0,2rho)) gives |u| <= 2A(rho) on E cap B(0,3rho/2); Lemma 3 with H = 2A(rho) for all z in B(0,rho) (B(z,rho/4) in B(0,3rho/2)) gives |u| <= A(rho) on E cap B(0,rho). So (5.1) extends from [rho_0,T/8] to [max(rho_0/2,T^{eps_2}t_2),T/8]; the largeness conditions on T are the same in every step. This proves (5.1).
For x in E, |x| <= r, r in [T^{eps_2}t_2,T_2]: |x_{N_2}-b_2|^2 = sum_i|x_{f_i}-b_{f_i}|^2 <= (s+1)A(r)^2, so |x_{N_2}-b_2| <= (s+1)^{1/2}T^{7eps_1/2}r^2/(lam T) <= T^{4eps_1}r^2/(lam T). This is (C1).
**5.4 (C2).** Let x in E, |x| <= r := T^{eps_2}t_2. (C1) for x and for 0 in E: |x_{N_2}| <= 2T^{4eps_1}r^2/(lam T). (H1) for x and 0 (r >= T^{eps_1}t): |x_{N_1}| <= 2C_1T^{eps_1-1}r^2 <= 2C_1T^{eps_1}r^2/(lam T), as lam <= 1. The distance of x from L_2 is <= |x_{N_1}|+|x_{N_2}| <= T^{5eps_1}T^{2eps_2}t_2^2/(lam T). This is (C2).
**5.5** (C3) and (C4) are 3.3 and 3.4. QED
**5.6 Weaker form.** Given eps > 0 choose eps_2 <= min(e_2,eps/4), eps_1 <= min(e_1,eps/10) in (C2): E cap B(0,t_2) is in the T^{eps}t_2^2/(lam T)-neighbourhood of L_2, dim L_2 <= s. QED

## 6. Summary for the coordinator

**6.1 Verdict.** Theorem C is true as stated; Sections 1–5 are a complete proof (level 1). S2 of the R4 statements was not used. Only (LE), the growth mu(B(x,r)) <= r^s, (H1), (H2) and the elementary facts of the setting are used.
**6.2 Main points.** (1) Lemma 1: the kernel |v|^{-s-1}[|v|^2-(s-1)v_f^2] is positive definite in every dimension; localized (Lemma 2) it allows the weight |x-x_0|^{-(s-1-e')} in the virial test. The pairs |v| > del|x-x_0| have no sign, but they are harmless because M << varpi r^{s+1}. This replaces a positivity condition on (s,d). (2) Stopping balls on which mu is doubling turn this into the integrated bound (C4), also with the weight cosh(u/kappa) (Proposition A). (3) Fields monotone in x_f give an exponentially small mass above H/2, and a De Giorgi iteration removes it (Lemma 3); so (C1) holds for every point of E. (4) Induction from the top scale, where (C1) is trivial because of the factor T^{4eps_1} and T_2 = lam T^{1-3eps_1}.
**6.3 Order of the constants.** eps_* -> eps_2 -> c_0, C_0, c_1, e', del, c_5 -> eps_1 -> (C_1, mu) -> T_0.
**6.4 Remarks.** The proof uses only s >= 2 (the sums need s+1 > 2), not that s is an integer; integrality enters only through dim L_1 = s+1. L_2 is spanned by the eigenvectors with eigenvalue < varpi/2.
**6.5 Places to check first.** Lemma 2(ii); Proposition A, (3c) and Step 4 (counting (2.5)); 4.3; 4.4(b).
**6.6 Not checked.** The equivalence of (LE) with reflectionlessness and the elementary facts stated in the setting (they are inputs). No numerical control was made.
