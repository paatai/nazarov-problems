Curated by Paata Ivanisvili

# Blind reconstruction (level 1): bounds for shock profiles of the Boltzmann equation, hard spheres, Theorems 6 and 7 and Proposition A (problem N183)

Written from `blind_statements_A.md` (md5 71662f47c9f2f824bc5416cbae4ce222) and the definitions and Theorem 5 in `../boltzmann-shock-profiles/blind_statements_A2.md`. Started Tuesday 22 December 2026, 06:59 PT; this version 07:31 PT. Formulas are in plain text; "QED" ends a proof; f' = f(v'), f_* = f(v_*); sums over +- run over the two signs of xi.

## 0. Verdicts

| Claim of `blind_statements_A.md` | Verdict | Where |
|---|---|---|
| Proposition A | VALID, proved with the stated constants 8 and 9 | 2 |
| Theorem 6 (d) | VALID, for all x, C_s absolute for fixed s | 3 (and 4) |
| Theorem 6 (e) | VALID; R_1 = absolute constant times j^2/P is possible | 5.4, 6.5 |
| Theorem 6 (f) | VALID, trivial: c_1 = E | 5.1 |
| Theorem 7 (g) | VALID, absolute c_4 and C | 4 |
| Theorem 7 (h) | VALID; explicit forms R_2 = C(j^2/P)exp(CH/j), and int |v-v_*|f dv_* >= c j(Ej/P^2-1)^2 | 5.2, 6.1-6.3 |
| Theorem 7 (i) | VALID | 6.3 |
| Theorem 7 (j) | VALID, even sup_x int f|log f|dv < oo | 6.4 |

*Stronger result.* Everything is proved for EVERY mild solution that has the properties (a)-(c) of Theorem 5, not only for a suitable choice. Theorem 5 is the only input. In particular the truncated equations, the hypotheses (T1)-(T5) of my report on part A4 and that report itself are not used. As a by-product Theorem 6 of part A4 holds for every solution of Theorem 5 (6.7).

*About the statement file.* It contains no "Lemma S"; its auxiliary statement is Proposition A, which corresponds to the statement S1 of part 2, and I have treated that. No error was found. Two remarks: (f) is trivial, since E = int xi|v|^2f dv <= int |v|^3f dv; and (e) follows from (h) with R_1 = R_2. Here (e) is proved before (h), from the entropy bound, and it is used for (h).

*Structure of the proof.* The bound m_2 <= C_0P gives, by Povzner's inequality for concave weights, the moment of order 5/2. The critical moment of order 3 is reached in 3.2: the energy flux of the particles with |v|^2 > N is monotone in s up to an error that becomes integrable if the level N grows with |s|; its limits at +-oo are controlled by the positivity of the functional int xi^2(chi_N-chi_{N(s)})f dv, whose derivative is minus this flux up to small errors. So this flux is O(N^{-1/4}) everywhere. After that Povzner's inequality on the whole line gives all moments, and a quadratic recursion for m_{2k}/k! gives Gaussian tails, with absolute constants. The entropy production controls log rho (5.3). So every s lies in a short interval at whose end points rho is moderate; on this interval f is equal to the minimal solution of a linear equation with small kernel, because the particle flux is constant, and this bounds rho (6.1).

## 1. Setting

**1.1 Units.** Put v = a v^, x = (a^2/P)x^, f = (P/a^5)f^ with a = P/j. Then f^ solves (1), and its fluxes are j = P = 1, E^ = Ej/P^2. With theta_- = T_-/u_-^2 < 3/5 we have E^ = (1+5theta_-)/(1+theta_-)^2, so 1 < E^ <= 25/16, and E^-1 = theta_-(3-theta_-)/(1+theta_-)^2. Densities are measured in units of P/a^2 = j^2/P, moments int |v|^p f dv in units of P a^{p-2}. FROM NOW ON a = P = j = 1 and 1 < E <= 25/16; the results are translated back at the end of each proof. C, c denote absolute constants, C_f constants that may depend on the solution. By Cauchy-Schwarz rho >= j^2/P = 1.

**1.2 The coordinate s.** Let f be a mild solution with the properties (a)-(c) of Theorem 5. Since rho is in L^1_loc and rho >= 1, s(x) = int_0^x rho dx' is an increasing homeomorphism of R, locally absolutely continuous, and x(s) is Lipschitz with constant 1. Null sets of x and of s correspond to each other. F(s,v) := f(x(s),v). For almost every v, F(.,v) is locally absolutely continuous and
 xi d_sF = G-alpha F,  G = Q^+(f,f)/rho,  alpha(s,v) = rho^{-1} int |v-v_*|F(s,v_*)dv_*.   (1.1)
We always use this representative of F, which is defined for all s and almost all v. Notation: w = v-v_*, m_p(s) = int |v|^pF dv, E_sigma = mean over sigma. In weak form int G psi dv = rho^{-1} int int FF_*|w|E_sigma psi(v')dv dv_*, and for the collision term of (1.1), int(G-alpha F)psi dv = (2rho)^{-1} int int FF_*|w|E_sigma[psi(v')+psi(v'_*)-psi(v)-psi(v_*)] dv dv_*, whenever the integrals converge absolutely.
(i) m_2(s) <= C_0 for all s: for almost every s by Theorem 5 (b), for every s by Fatou's lemma.
(ii) By Jensen's inequality alpha(s,v) >= |v-e_1/rho| >= max(|v_perp|,|v|-1); and alpha(s,v) <= |v|+m_1/rho <= |v|+C_0^{1/2}, because m_1^2 <= rho m_2.
(iii) If a weight psi satisfies |psi(v)| <= C_psi|v|, then int |psi|(G+alpha F)dv <= C C_psi m_2 <= C C_psi C_0 (use m_1^2/rho <= m_2 and |w||v'| <= 2(|v|^2+|v_*|^2)); so s -> int xi psi F dv is Lipschitz and its derivative is int psi(G-alpha F)dv. The same holds (locally absolutely continuous) for |psi| <= C_psi(|v|+|v|^q) if m_{q+1} is in L^1_loc(ds), because rho^{-1} int int FF_*(|v|+|v_*|)^{q+1} <= C_q m_{q+1}.

**1.3 Duhamel's formula.** For every s and almost every v with xi > 0
 F(s,v) = int_0^oo exp(-(1/xi) int_{s-t}^s alpha(s',v)ds') G(s-t,v)dt/xi,   (1.2)
and for xi < 0 the same with s+t instead of s-t and |xi| instead of xi.
*Proof.* On a finite interval [s_0,s] this holds with the additional term e^{-(1/xi)int_{s_0}^s alpha}F(s_0,v) <= e^{-|v_perp|(s-s_0)/xi}F(s_0,v). By Theorem 5 (c) there are s_0 = s_m -> -oo, s_m-s_{m+1} >= 1, with rho(s_m) <= rho_-+1. For every eta > 0 the sum over m of the integrals of e^{-|v_perp|(s-s_m)/xi}F(s_m,v) over {|v_perp| >= eta, |v| <= 1/eta} is finite. So the additional term tends to 0 along s_m for almost every v. QED

**1.4 Lemma (uniform kernels).** Let mu = mu_{v,v_*} be the measure |w| Law(v'). For theta in (0,1/100] and t > 0 let k(t) be the supremum over all pairs of int_{|xi'| <= theta|v'|} e^{-0.9|v'|t/|xi'|}dmu/|xi'|, and k' the supremum of int_{|xi'| > theta|v'|}dmu/|xi'|. Then k(t) <= k_theta(t) := C(1+log_+(1/t))^2e^{-0.45t/theta} and k' <= C(1+log(1/theta))^2. In particular kap_theta := 2 int_0^oo k_theta dt -> 0 as theta -> 0.
*Proof* (as in 1.1-1.3 of my report on part A4). Let c = (v+v_*)/2, R = |w|/2, N = max(|c|,R); |v'| <= 2N. xi' is uniformly distributed on an interval of length 2R = |w|, so mu{|xi'| < y} <= 2y. |v'|^2 = |c|^2+R^2+2|c|Rx with x uniform on [-1,1], which gives mu{|v'| < u} <= 8u^2/R, and = 0 if ||c|-R| >= u. For i, l >= 0 let E_{il} = {2N2^{-l-1} < |v'| <= 2N2^{-l}, |v'|2^{-i-1} < |xi'| <= |v'|2^{-i}}. Then mu(E_{il}) <= CN min(2^{-i-l},4^{-l}): the first bound is clear; for l >= 2 the set is empty unless ||c|-R| <= N/2, so R >= N/2, and the second bound follows. On E_{il} |v'|/|xi'| >= 2^i and 1/|xi'| <= 2^{i+l+1}/N. With 0.9|v'|t/|xi'| >= 0.45t/theta+0.45 2^it the first integral is <= Ce^{-0.45t/theta} sum_i e^{-0.45 2^it} sum_l min(1,2^{i-l}) <= Ce^{-0.45t/theta} sum_i(i+2)e^{-0.45 2^it}. In the second integral only i <= log_2(1/theta) occur. QED
If |xi| <= theta|v|, then alpha >= |v_perp| >= 0.9|v|. So (1.2) gives for every weight h >= 0
 int_{|xi| <= theta|v|} h F(s,v)dv <= sum_{+-} int_0^oo k_theta(t) [rho^{-1} int int FF_* sup_sigma h(v') dv dv_*](s-+t) dt.   (1.3)

## 2. Proposition A

Let f be as in Proposition A, in the original units (j is not needed). As rho is bounded and inf rho > 0, s = int rho dx is a smooth coordinate. Let y(s) = int xi|xi|F dv; |y| <= P. Since |xi'|+|xi'_*| >= |xi'-xi'_*| = |w||sigma_1| and E_sigma|sigma_1| = 1/2,
 |w|E_sigma[|xi'|+|xi'_*|-|xi|-|xi_*|] >= |w|^2/2-|w|(|xi|+|xi_*|) >= |w|^2/4-(|xi|+|xi_*|)^2 >= |w|^2/4-2(xi^2+xi_*^2).
As int int FF_*|w|^2 = 2rho m_2-2|int vF dv|^2 = 2rho m_2-2(int xi F dv)^2 >= 2rho m_2-2rho P, we get
 dy/ds >= (2rho)^{-1}[(2rho m_2-2rho P)/4-4rho P] = m_2/4-9P/4.   (2.1)
Integrate over the image of I = (x_1,x_2): int_I rho m_2dx = int m_2ds <= 4(y(s_2)-y(s_1))+9P(s_2-s_1) <= P(8+9 int_I rho dx). This is the first claim, with the stated constants.
*Second claim.* Let z(s) = int |xi||v|F dv <= (P m_2)^{1/2}. Then |dz/ds| <= rho^{-1} int int FF_*|w|(E_sigma|v'|+|v|) <= C m_2. By the first claim every interval [s,s+1] contains a point with m_2 <= 17P, so z <= 5P there, and z <= 5P+17CP on R. In (1.3) take h = |v|^2; the formula (1.2) holds for |xi| <= |v|/100, because alpha/|xi| >= 90 there and F(s,.) is bounded in L^1. As |v'|^2 <= |v|^2+|v_*|^2, the part |xi| <= theta|v| of m_2(s) is at most 2kap_theta sup m_2. Choose theta absolute with kap_theta <= 1/4. Since sup m_2 < oo by assumption, sup m_2 <= 2 sup int_{|xi| > theta|v|}|v|^2F dv <= (2/theta) sup z <= C_0P. QED

## 3. Theorem 6 (d) for every solution of Theorem 5

In this section f is ANY mild solution with the properties (a)-(c) of Theorem 5. No other information on f is used, in particular no a priori finiteness of moments or of sup rho. Constants C are absolute; C_p depends only on p. Put U_p = sup_s int_s^{s+1} m_p(s')ds'.

**3.0 Two tools.** (i) If Y is bounded and locally absolutely continuous on R and Y' >= c|Y|-C' almost everywhere (or Y' <= -c|Y|+C'), then |Y| <= C'/c. (Otherwise Y would grow exponentially in one of the two directions.)
(ii) If U_{q+1} < oo, q >= 1, then sup_s int |xi||v|^qF dv <= C_qU_{q+1} and sup_s m_{q+1} <= C_qU_{q+1}. Proof: z = int |xi||v|^qF dv <= m_{q+1} is locally absolutely continuous with |z'| <= C_qm_{q+1} (1.2 (iii)); every unit interval contains a point with z <= U_{q+1}. This is the first bound. By (1.3) with h = |v|^{q+1}, theta = 1/100, m_{q+1} <= 100z+C_q int_R k_theta(|t|)m_{q+1}(s-t)dt =: 100z+Km_{q+1}. Insert this inequality into itself once: m_{q+1} <= 100(z+Kz)+K^2m_{q+1}. The kernel of K is in L^2 and decays exponentially, so K^2 has a bounded, exponentially decaying kernel and K^2m_{q+1} <= C_qU_{q+1}. QED

**3.1 Below the critical power:** sup_s m_{5/2} <= C. *Proof.* Let N >= 1 and Psi(z) = z^{3/4} for z <= N, Psi(z) = N^{1/4}z^{1/2} for z > N. Psi is increasing and concave, Psi(yz) >= y^{3/4}Psi(z) for 0 <= y <= 1. Let |v_*| <= |v|, z = |v|^2, z_* = |v_*|^2, S = z+z_*. |v'|^2 = A+Bx, |v'_*|^2 = A-Bx with A = S/2, 0 <= B <= A, x uniform on [-1,1]. For concave Psi the mean of Psi(A+Bx)+Psi(A-Bx) decreases in B, so it is at least
 (2/S) int_0^S Psi(y)dy   (value for B = A),   (3.1)
and this is >= (8/7)Psi(S) >= (8/7)Psi(z). So for psi(v) = Psi(|v|^2) the mean increment E_sigma[psi'+psi'_*-psi-psi_*] is >= Psi(z)/7-Psi(z_*). Let Y = int xi psi F dv. |psi| <= N^{1/4}|v|, so 1.2 (iii) applies, |Y| <= N^{1/4}C_0^{1/2}, and
 Y' >= (1/7)rho^{-1} int int_{|v_*| <= |v|}FF_*|w|Psi(|v|^2)-rho^{-1} int int_{|v_*| <= |v|}FF_*2|v||v_*|^{3/2}.
Let B_1^2 = 8C_0. If |v| >= B_1, then {|v_*| <= |v|/2} has F-mass >= rho-4C_0/B_1^2 >= rho/2, and |w| >= |v|/2 there. The last term is <= 2rho^{-1}m_1m_{3/2} <= 2rho^{-1}(rho m_2)^{1/2}rho^{1/4}m_2^{3/4} <= C. So Y' >= c int |v|psi F dv-C >= c|Y|-C. By 3.0 (i) |Y| <= C, and int_s^{s+1} int |v|psi F dvds' <= C uniformly in N. Let N -> oo: U_{5/2} <= C. Use 3.0 (ii). QED

**3.2 The critical power.** For N >= 1 let Theta_N(z) = Nz/(N+z), phi_N(z) = z-Theta_N(z) = z^2/(N+z), Lam_N(z) = Nz^2/(N+z)^2 = N dTheta_N/dN, and Y_N(s) = int xi Theta_N(|v|^2)F dv. As int xi|v|^2F dv = E, E-Y_N is the energy flux of the fast particles.
*Claim.* There are absolute constants N_0, C with |Y_N(s)-E| <= CN^{-1/4} for all s in R, N >= N_0.
*(A) A lower bound for Y_N'.* Theta_N is concave. By (3.1), for |v_*| <= |v|, the mean increment J of Theta_N(|v|^2) is at least
 [(2/S) int_0^S Theta_N dy-Theta_N(S)]+[Theta_N(S)-Theta_N(z)-Theta_N(z_*)].
The first bracket is S^{-1} int_0^S(Theta_N-yTheta_N')dy = S^{-1} int_0^S Lam_N dy >= Lam_N(S)/3 >= Lam_N(z)/3, because Lam_N is increasing and Lam_N(y) >= (y/S)^2Lam_N(S). The second is -[phi_N(S)-phi_N(z)-phi_N(z_*)] >= -z_*phi_N'(S) >= -2z_*S/(N+S) >= -4zz_*/(N+z), as phi_N is convex. So
 J >= Lam_N(z)/3-4zz_*/(N+z).   (3.2)
If z_* <= min(z,N)/100, the last term is <= (8/100)Lam_N(z), so J >= Lam_N(z)/6. If z_* > min(z,N)/100, then |w| times the last term is <= 8z^{3/2}z_*/(N+z) <= (C/N)(zz_*)^{5/4}, because Nz^{1/4}/(N+z) <= min(z,N)^{1/4} <= Cz_*^{1/4}. By 3.1 rho^{-1} int int FF_*(zz_*)^{5/4} = rho^{-1}m_{5/2}^2 <= C. If |v| >= B_2, B_2 an absolute constant with B_2^2 >= 200C_0 and N >= B_2^2, then {|v_*|^2 <= B_2^2/100} has mass >= rho/2 and |w| >= |v|/2 there. Finally int_{|v| < B_2}|v|Lam_NF dv <= B_2^3m_2/N. Altogether
 Y_N' >= c_1 int |v|Lam_N(|v|^2)F dv-C/N,  N >= N_0,  c_1 = 1/24.   (3.3)
*(B) A moving level.* Fix s_* in R and N >= N_0, and let N(s) = (N^{1/2}+|s-s_*|)^2, Y~(s) = int xi Theta_{N(s)}(|v|^2)F dv. (Theta_N(|v|^2) <= N^{1/2}|v|, so 1.2 (iii) applies, also with this s-dependent weight.) Since dTheta_N/dN = Lam_N/N and |N'(s)|/N(s) <= 2N^{-1/2} <= c_1/2 for N >= N_0 (increase N_0), (3.3) at the level N(s) gives Y~' >= (c_1/2) int |v|Lam_{N(s)}F dv-C/N(s) >= -C/N(s). As int_R ds/N(s) = 2N^{-1/2},
 Y~(s_2) >= Y~(s_1)-CN^{-1/2}  for s_1 < s_2.   (3.4)
*(C) Momentum weights.* Let chi_N(z) = z^{3/2}/(N+z)+2 int_0^z y^{1/2}/(N+y)dy. With h(z) = phi_N(z)/z^{1/2} = z^{3/2}/(N+z) this is chi_N = h+2 int_0^z h dy/y, so int_0^z y chi_N dy = z^2 int_0^z h dy/y and
 chi_N(z)-(2/z^2) int_0^z y chi_N(y)dy = phi_N(z)/z^{1/2}.   (3.5)
chi_N decreases in N, and chi_N+z|chi_N'| <= Cz^{3/2}/(N+z). For M >= N let chi_{N,M} = chi_N-chi_M >= 0; it is <= CM^{1/2}. Let psi(v) = xi chi_{N,M}(|v|^2). For v_* = 0, v' = (v+|v|sigma)/2 has |v'|^2 = z(1+x)/2, x = sigma.v/|v| uniform, and the mean of v' given x is v(1+x)/2; the same for v'_*. So for v_* = 0
 |w|E_sigma[psi'+psi'_*-psi-psi_*] = |v|xi[(2/z^2) int_0^z y chi_{N,M}dy-chi_{N,M}(z)] = -xi(phi_N-phi_M)(z).
If |v_*| <= |v|, then v', v'_* and |w| differ from their values for v_* = 0 by at most |v_*|; as |grad psi| <= C|v|^3/(N+|v|^2), an increasing function of |v| that grows at most by the factor 8 when |v| is doubled, the error is at most C|v_*|z^2/(N+z). The mass of {|v_*| > |v|} is <= C_0/z. So
 int psi(G-alpha F)dv = -int xi(phi_N-phi_M)F dv+Err,  |Err| <= C int [z^2/(N+z)+z^{3/2}/(N+z)]F dv <= CN^{-1/4}m_{5/2} <= CN^{-1/4}.   (3.6)
Let D(s) = int xi^2 chi_{N,N(s)}(|v|^2)F dv >= 0. It is finite (<= CN(s)^{1/2}) and locally absolutely continuous (1.2 (iii)). |M d chi_M/dM| <= C min(z^{3/2}/M,M^{1/2}), and z min(z^{3/2}/M,M^{1/2}) <= z^{5/4}M^{1/4}; so the derivative of the level contributes at most (|N'(s)|/N(s))CN(s)^{1/4}m_{5/2} <= CN(s)^{-1/4}. As phi_N-phi_M = Theta_M-Theta_N,
 D'(s) = Y_N(s)-Y~(s)+O(N^{-1/4}),  with an absolute constant in O.   (3.7)
*(D) End of the proof.* By Theorem 5 (c) Y_N(s) -> int xi Theta_N(|v|^2)M_+-dv as s -> +-oo: approximate xi Theta_N by functions in C_c({xi != 0}); the error is <= rm_2 for |xi| < r and <= Nm_2/L for |v| > L, uniformly in s; s -> int psi F dv is continuous for psi in C_c({xi != 0}), so a null set of s does no harm. The limit differs from E by at most N^{-1} int |v|^5M_+-dv <= C/N (in our units 1/4 < u_+- < 1, rho_+- = 1/u_+-, T_+- <= 1/4).
Let C_7 be a large absolute constant. Suppose Y~(s) <= E-C_7N^{-1/4} for all s < -S. By (3.7) D' >= N^{-1/4} for all s near -oo; so D(s) -> -oo as s -> -oo, which contradicts D >= 0. So there are s_m -> -oo with Y~(s_m) > E-C_7N^{-1/4}, and by (3.4) Y~(s_*) >= E-CN^{-1/4}. In the same way, if Y~(s) >= E+C_7N^{-1/4} for all s > S, then D' <= -N^{-1/4} near +oo, and D -> -oo as s -> +oo: contradiction. So there are s_m -> +oo with Y~(s_m) < E+C_7N^{-1/4}, and by (3.4) Y~(s_*) <= E+CN^{-1/4}. Since Y~(s_*) = Y_N(s_*) and s_* is arbitrary, the claim follows. QED

**3.3 Beyond the critical power:** U_{3+2kap} <= C_kap for 0 < kap < 1/4. *Proof.* Integrate (3.3) over [s,s+1] and use the claim: int_s^{s+1} int |v|Lam_NF dvds' <= CN^{-1/4}. Multiply by N^{kap-1} and integrate over N >= N_0. For z >= N_0, int_{N_0}^oo N^{kap-1}Lam_N(z)dN >= z^2 int_z^{2z}N^kap(3z)^{-2}dN >= cz^{1+kap}. QED

**3.4 All powers.** Let q' > q > 2 and U_{q+1} < oo. Then U_{q'+1} <= C(q,q',U_{q+1}). *Proof.* For N >= 1 let Psi(z) = z^{q'/2} for z <= N, N^{(q'-q)/2}z^{q/2} for z > N; then Psi(yz) <= y^{q/2}Psi(z) for y <= 1 and <= y^{q'/2}Psi(z) for y >= 1. If |v_*| <= lam|v|, then |v'|^2 <= z((1+x)/2+3lam), so E_sigma[Psi(|v'|^2)+Psi(|v'_*|^2)] <= 2Psi(z) int_0^1 max((y+3lam)^{q/2},(y+3lam)^{q'/2})dy, which tends to 4Psi(z)/(q+2) as lam -> 0. So for lam = lam(q,q') small the mean increment is <= -c_qPsi(z), c_q > 0; if lam|v| < |v_*| <= |v|, it is <= CPsi(z). The mass of {|v_*| > lam|v|} is <= C_0/(lam^2z). So for Y = int xi Psi(|v|^2)F dv and a large constant B = B(q,q'),
 Y' <= -(c_q/4) int_{|v| >= B}|v|Psi F dv+(C/(lam^2B^2)) int_{|v| >= B}|v|Psi F dv+C <= -c int |v|Psi F dv+C <= -c|Y|+C.
For fixed N, |Y| <= C_N int |xi|(|v|+|v|^q)F dv is bounded by 3.0 (ii). So |Y| <= C by 3.0 (i), int_s^{s+1} int |v|Psi F dvds' <= C uniformly in N; let N -> oo. QED

**3.5 Conclusion.** By 3.3, 3.4 and 3.0 (ii) sup_s m_p <= C_p for every p >= 2. In the original units: int |v|^pf dv <= C_pPa^{p-2} for all x. This is (d), for every solution as in Theorem 5. QED

## 4. Theorem 7 (g) for every solution of Theorem 5

By Section 3 all moments are bounded in s. For integers k >= 1 let
 X_k = sup_s m_{2k}/k!,  A_k = sup_s int_s^{s+1} m_{2k+1}ds'/k!,  z_k = sup_s int |xi||v|^{2k}F dv/k!.
**4.1 Lemma.** There are absolute constants eta, K_0 > 0 with X_k <= eta K_0^k/k^2 for all k >= 1.
*Proof.* *(i) Sharp Povzner inequality.* The mean of (A+Bx)^k+(A-Bx)^k increases in B <= A = S/2, S = |v|^2+|v_*|^2; for B = A it is 2S^k/(k+1). So E_sigma[|v'|^{2k}+|v'_*|^{2k}] <= gam_k(|v|^2+|v_*|^2)^k, gam_k = 2/(k+1). Expand the power. With int |v|^{2k}alpha F dv >= m_{2k+1}-m_{2k} (1.2 (ii)), |w| <= |v|+|v_*| and rho >= 1, y_k = int xi|v|^{2k}F dv satisfies for k >= 2 (so that 1-gam_k >= 1/3)
 y_k' <= -(1/3)m_{2k+1}+S_k,  S_k = m_{2k}+gam_k sum_{i=1}^{k-1} binom(k,i)m_{2i+1}m_{2(k-i)}.   (4.1)
The integral of S_k over a unit interval is at most k! s_k, s_k := X_k+gam_k sum_{i=1}^{k-1}A_iX_{k-i}. As |y_k| <= m_{2k+1} and y_k is bounded, (4.1) gives y_k(s) <= int_{-oo}^s e^{-(s-s')/3}S_k ds' <= 4k! s_k, and in the same way (from the right) y_k >= -4k! s_k. Integrate (4.1): A_k <= 27s_k for k >= 2.
*(ii) Absolute fluxes.* |d/ds int |xi||v|^{2k}F dv| <= rho^{-1} int int FF_*|w|(E_sigma[|v'|^{2k}+|v'_*|^{2k}]/2+|v|^{2k}) <= 2 int |v|^{2k}alpha F dv+gam_k sum_i binom(k,i)m_{2i+1}m_{2(k-i)}, whose integral over a unit interval is <= Ck! s_k, by (i) and alpha <= |v|+C. Every unit interval contains a point with int |xi||v|^{2k}F dv <= k!A_k. So z_k <= C_1s_k for k >= 2.
*(iii) The cone.* In (1.3) take h = |v|^{2k} <= (|v|^2+|v_*|^2)^k and expand the power: the part |xi| <= theta|v| of m_{2k} is at most kap_theta k! [2X_k+sum_{i=1}^{k-1}X_iX_{k-i}]. (There is no factor 2^k.) Fix an absolute theta with kap_theta <= 1/4. Then
 X_k <= 2theta^{-1} sup_s int |xi||v|^{2k-1}F dv/k!+(1/2) sum_{i=1}^{k-1}X_iX_{k-i}.   (4.2)
*(iv) k >= 3.* |xi||v|^{2k-1} <= (1/2)|xi|(eps k^{-1/2}|v|^{2k}+eps^{-1}k^{1/2}|v|^{2k-2}). So the first term of (4.2) is <= theta^{-1}k^{-1/2}(eps z_k+eps^{-1}z_{k-1}) <= theta^{-1}C_1(eps s_k+eps^{-1}s_{k-1}). With eps = theta/(2C_1) and the definition of s_k,
 X_k <= sum_{i=1}^{k-1}(A_i+X_i)X_{k-i}+C_2s_{k-1},  s_k <= X_k+sum_{i=1}^{k-1}A_iX_{k-i},  A_k <= 27s_k.
So B_k := max(X_k,s_k,A_k) (B_1 := max(X_1,A_1)) satisfies B_k <= C_3 sum_{i=1}^{k-1}B_iB_{k-i}+C_3B_{k-1} for k >= 3.
*(v) k <= 2.* X_1, A_1, X_2, A_2 are bounded by absolute constants by Section 3, hence also s_2.
*(vi) Induction.* sum_{i=1}^{k-1}i^{-2}(k-i)^{-2} <= C_4k^{-2}. Let eta = 1/(2C_3C_4), and let K_0 >= 8C_3 be so large that B_1 <= eta K_0, B_2 <= eta K_0^2/4. If B_i <= eta K_0^i/i^2 for i < k, then B_k <= C_3C_4eta^2K_0^k/k^2+4C_3eta K_0^{k-1}/k^2 <= eta K_0^k/k^2. QED

**4.2 Proof of (g).** With c_4 = 1/(2K_0): int(e^{c_4|v|^2}-1)F dv = sum_{k >= 1}c_4^km_{2k}/k! <= eta sum_k 2^{-k} = eta for all s. In the original units this is int(exp(c_4|v|^2/a^2)-1)f dv <= eta P/a^2 = eta j^2/P for all x, with absolute constants. QED
(It implies (d) again, with C_s <= C^sGamma(s/2+1).)

## 5. (f), the lower bound for the collision frequency, and (e)

**5.1 (f).** E = int xi|v|^2f dv <= int |v|^3f dv for almost every x, so (f) holds with c_1 = E. (For every solution.)

**5.2 Collision frequency.** For every solution of Theorem 5, almost every x and all v
 int |v-v_*|f(x,v_*)dv_* >= c j(Ej/P^2-1)^2 with an absolute constant c > 0,   (5.1)
and int |v-v_*|f(x,v_*)dv_* >= (j^2/P)|v|-j. Together this is the third claim of (h), with an explicit c_9 > 0 that depends only on (j,P,E).
*Proof* (units a = P = j = 1). Let nu(v) = int |v-v_*|F(v_*)dv_*, u = 1/rho in (0,1], V = v_*-ue_1, q_p = int |V|^pF dv_*. As int V F = 0, nu(v) >= rho|v-ue_1|; so q_1 <= nu(v)+rho|v-ue_1| <= 2nu(v). Expand xi = u+V_1, |v_*|^2 = u^2+2uV_1+|V|^2, and use rho u = 1:
 1 = P = u+int V_1^2F,  E = u^2+uq_2+2u int V_1^2F+int V_1|V|^2F <= u^2+2u(1-u)+q_2+q_3 = 1-(1-u)^2+q_2+q_3.
So E-1 <= q_2+q_3 <= (q_1q_3)^{1/2}+(q_1q_5)^{1/2} <= Cq_1^{1/2}, since q_3, q_5 <= C by (d) and rho u^p <= 1. Hence nu(v) >= q_1/2 >= c(E-1)^2. The second bound is nu(v) >= rho|v|-1 >= |v|-1. For |v| >= 2 it gives nu >= (1+|v|)/3; for |v| < 2 use (5.1). The proof applies to every x at which the fluxes have the values j, P, E, hence to almost every x, and by 6.3 to all x. QED

**5.3 Entropy and large densities.** Let d(s) = (1/(4rho)) int int E_sigma|w|(F'F'_*-FF_*)log(F'F'_*/(FF_*))dv dv_* and H_f = int_R d ds, which is 1/4 of the integral in Theorem 5 (b). There are absolute constants R_1, c_6 > 0 such that for every solution of Theorem 5 and almost every s
 rho(s) >= 2R_1  implies  d(s) >= c_6 log(rho(s)/R_1).   (5.2)
*Proof.* For a, b >= 0, M >= 2: a <= Mb+(2/log M)(a-b)log(a/b). Apply this with a = FF_*, b = F'F'_* on Omega = {|w| >= r, |xi'| >= |w|/40, |xi'_*| >= |w|/40}, 0 < r <= 1. By 1.4 P_sigma(Omega) >= 1-4/40 >= 1/2 if |w| >= r. The reversal (v,v_*,sigma) -> (v',v'_*,w/|w|) preserves |w|dvdv_*dsigma; on the image of Omega |w| <= 40(|xi||xi_*|)^{1/2} and |xi|, |xi_*| >= r/40, and int_{|xi| >= r/40}|xi|^{1/2}F <= (40/r)^{3/2}. So
 rho^{-1} int int_{|w| >= r}FF_*|w|dv dv_* <= C[Mr^{-3}/rho+d/log M].   (5.3)
Let rho = rho(s) >= 2R_1, M = rho/R_1, and suppose d < c_6 log M. If eta_0 in (0,r/8] is given, R_1 is large and c_6 small (depending on r, eta_0), then the right side of (5.3) is < eta_0. So there is v_0 with int_{|v-v_0| >= r}|v-v_0|F dv <= eta_0; F has mass <= 1/8 <= rho/8 outside B(v_0,r). By invariance under the rotation by the angle pi |v_{0perp}| <= r; and (|xi_0|-r)_+^2(7rho/8) <= P = 1 gives |xi_0| <= 2r if R_1 >= r^{-2}. So |v_0| <= 3r, and |v| >= 4r implies |v| <= 4|v-v_0|. Hence int_{|v| >= 4r}|v|F dv <= 4eta_0, and with (d), for L >= 1,
 1 < E <= int |xi||v|^2F dv <= 4r int |xi||v|F dv+4L^2eta_0+L^{-1}int |v|^4F dv <= C(r+L^2eta_0+1/L).
For a suitable absolute choice of L, r, eta_0 the right side is < 1: contradiction. QED

**5.4 (e).** By (5.2), int_R rho log_+(rho/(2R_1))dx = int_R log_+(rho/(2R_1))ds <= H_f/c_6, and int_I rho dx <= 2eR_1|I|+int_I rho log_+(rho/(2R_1))dx <= 2eR_1|I|+H_f/c_6. This is (e), with an absolute R_1 (in units of j^2/P) and a constant C_1 that depends on H_f. In 6.5 it is shown that H_f <= H(j,P,E).

## 6. The bound for the density; (h), (i), (j); constants that depend only on (j,P,E)

As before f is ANY mild solution with the properties (a)-(c) of Theorem 5, and the units are a = P = j = 1. C_f denotes constants that depend on E and on an upper bound for H_f; by 6.5 they depend only on (j,P,E) in the end.

**6.1 Upper bound for rho.** There is an absolute constant C_7 with
 rho(s) <= R_2 := C_7e^{C_7H_f}  for all s  (in the original units: rho <= C_7(j^2/P)e^{C_7H_f/j}).   (6.1)
*Proof.* Let q(t) = k_theta(t)+k' with theta = 1/100 (Lemma 1.4); q(t) <= C(1+log_+(1/t))^2. Let eps be an absolute constant with 2 int_0^{4eps}q dt <= 1/4, and K = 2R_1e^{H_f/(c_6eps)}. By (5.2), int_R log_+(rho/(2R_1))ds <= H_f/c_6, so {s: rho(s) > K} has measure <= eps. Call s good if rho(s) <= K and int xi F(s,v)dv = 1; by Theorem 5 (a) the set of the s that are not good has measure <= eps. Let s_0 be arbitrary. There are good s_1 in (s_0-2eps,s_0) and s_2 in (s_0,s_0+2eps). Put I = [s_1,s_2]. We show that rho <= 3K on I.
*(a) The minimal solution.* Let B(g,F)(v) = int int |v-v_*|g(v')F(v'_*)dsigma dv_*; it is linear and monotone in g, B(F,F) = Q^+(F,F), and int B(g,F)psi dv = int int g(v)F(v_*)|w|E_sigma psi(v')dv dv_*. For g >= 0 on I x R^3 let
 (Tg)(s,v) = int_{s_1}^s exp(-(1/xi) int_{s'}^s alpha)rho(s')^{-1}B(g,F)(s',v)ds'/xi  if xi > 0,
and the corresponding integral over [s,s_2] with |xi| if xi < 0. Let F^0(s,v) be exp(-(1/xi) int_{s_1}^s alpha)F(s_1,v) for xi > 0 and the corresponding term with F(s_2,v) for xi < 0. By (1.1) F = F^0+TF on I. Let F_0 = F^0, F_{k+1} = F^0+TF_k. By induction F_k <= F_{k+1} <= F. So F_k increases to a function F_min <= F with F_min = F^0+TF_min. By Lemma 1.4 (alpha >= 0.9|v| in the cone |xi| <= |v|/100; outside the cone the exponential is estimated by 1)
 int (Tg)(s,v)dv <= int_I q(|s-s'|)rho(s')^{-1} int int g(s',v)F(s',v_*)dv dv_*ds' = int_I q(|s-s'|)(int g(s',v)dv)ds'.
As int F^0 dv <= rho(s_1)+rho(s_2) <= 2K and int_I q(|s-s'|)ds' <= 1/4, induction gives int F_k(s,v)dv <= 3K for all k and all s in I. So int F_min dv <= 3K on I.
*(b) F = F_min.* Let g_0 = F-F_min >= 0. Then g_0 = Tg_0. For almost every v F_min(.,v) solves xi d_sF_min = rho^{-1}B(F_min,F)-alpha F_min; both terms on the right have the same integral over v, namely int alpha F_min dv <= int(|v|+C)F_min dv <= C(1+K), which is bounded on I. So int xi F_min(s,v)dv does not depend on s in I. As s_1 and s_2 are good, int xi F(s_1,v)dv = int xi F(s_2,v)dv = 1. Therefore
 int xi g_0(s_1,v)dv = int xi g_0(s_2,v)dv.
But g_0(s_1,v) = 0 for xi > 0 and g_0(s_2,v) = 0 for xi < 0, by the definition of F^0. So the left side is <= 0, the right side is >= 0, both are 0, and g_0(s_1,.) = g_0(s_2,.) = 0 almost everywhere. For xi > 0 this gives (Tg_0)(s_2,v) = 0, hence B(g_0,F)(s',v) = 0 for almost all s' in I and almost all v with xi > 0; for xi < 0 use s_1. So Tg_0 = 0, that is g_0 = 0. QED
(The number flux is essential in (b): without int xi f dv = j for almost every x, a mild solution could have a hidden source of particles at v = 0. No bound for rho, not even local integrability of rho^2, was assumed.)

**6.2 Marginals.** By 5.2 and (6.1) alpha(s,v) >= alpha_0 := c(E-1)^2/R_2 for almost every s and all v. The image of mu_{v,v_*} under v' -> xi' is Lebesgue measure on an interval, so int G(s',xi,v_perp)dv_perp <= rho(s')^{-1} int int FF_* = rho(s') for almost every xi. Integrate (1.2) over v_perp:
 int F(s,xi,v_perp)dv_perp <= R_2 int_0^oo e^{-alpha_0t/|xi|}dt/|xi| = R_2/alpha_0 =: R_3  for all s and almost every xi.   (6.3)

**6.3 Hoelder continuity and convergence (i).** By (6.3) int_{|xi|<r}F dv <= 2rR_3. Since |xi d_sF| <= G+alpha F and int(G+alpha F)dv = 2 int alpha F dv <= 4m_1 <= 4(R_2C_0)^{1/2},
 int |F(s,v)-F(s',v)|dv <= 4rR_3+C(R_2)|s-s'|/r;  with r = |s-s'|^{1/2}: <= C_f|s-s'|^{1/2} for |s-s'| <= 1.   (6.4)
As |s-s'| <= R_2|x-x'|, f is in C^{1/2}(R;L^1(R^3)) (uniformly). In particular rho is continuous, the fluxes are (j,P,E) for all x (the moments are bounded), and rho >= j^2/P for all x. With 5.2, whose proof now applies to all x, this completes (h).
Let eps > 0. If ||f(x,.)-M_-||_{L^1} > 2eps, then ||f(x',.)-M_-||_{L^1} > eps for |x'-x| <= delta(eps). By Theorem 5 (c) this is impossible for x near -oo. So f(x,.) -> M_- in L^1 as x -> -oo, and in the same way f(x,.) -> M_+ as x -> +oo. By Fatou's lemma M_+- satisfy (g). If b < c_4/a^2 and L >= a, then
 int e^{b|v|^2}|f(x,v)-M_+-(v)|dv <= e^{bL^2}||f(x,.)-M_+-||_{L^1}+e^{-(c_4/a^2-b)L^2} int_{|v|>L}e^{c_4|v|^2/a^2}(f+M_+-)dv,
and on |v| > a, e^{c_4|v|^2/a^2} <= C(e^{c_4|v|^2/a^2}-1). Let x -> +-oo and then L -> oo. This is (i). QED

**6.4 Uniform integrability and (j).** *Lemma.* For g >= 0 invariant under rotations about the xi-axis and measurable A
 Q^+(g,g){|v_perp| < r} <= Cr(int g)^2,  Q^+(g,g)(A) <= C|A|^{1/6} int int gg_*|v_perp|^{-1/6}(|v|+|v_*|)^{2/3}dv dv_*.   (6.5)
*Proof.* Let c = (v+v_*)/2, R = |w|/2. Given xi', v'_perp is uniformly distributed on the circle with centre c_perp and radius r(xi') = (R^2-(xi'-c_xi)^2)^{1/2}; the part of this circle in {|v'_perp| < r} is a fraction <= Cr/r(xi') of it, and int dxi'/r(xi') = pi. This is the first bound. For the second let abar(xi,t) be the mean of 1_A over the circle {xi, |v_perp|^2 = t}; |A| = pi int int abar dxi dt. Given xi', t = |v'_perp|^2 has the density (1/pi)(h^2-(t-t_0)^2)^{-1/2}, h = 2|c_perp|r(xi'), whose norm in L^{6/5}(dt) is Ch^{-1/6}. By Hoelder's inequality in t and in xi' the mean of mu(A) over simultaneous rotations of (v,v_*) is <= C|c_perp|^{-1/6}|A|^{1/6}(int r(xi')^{-1/5}dxi')^{5/6} = C|c_perp|^{-1/6}|A|^{1/6}R^{2/3}. The mean of |c_perp|^{-1/6} over the angle between v_perp and v_{*perp} is <= C|v_perp|^{-1/6}. QED
Let A be measurable, 0 < y <= 1 <= B. On {|xi| >= y, |v| <= B} the exponential in (1.2) is <= e^{-alpha_0t/B} and 1/|xi| <= 1/y; so
 int_A F(s,v)dv <= 2yR_3+B^{-2}C_0+(2B/(alpha_0y)) sup_{s'} int_A G(s',v)dv.   (6.6)
For A = {|v_perp| < r}, r <= 1, (6.5) and (6.6) with B = r^{-1/5}, y = r^{2/5} give int_{|v_perp|<r}F dv <= C_fr^{2/5}. So int F|v_perp|^{-1/3}dv <= C_f and, by Cauchy-Schwarz, int F(1+|v|)|v_perp|^{-1/6}dv <= C_f. By (6.5), int_A G dv <= C_f|A|^{1/6} for every A; and (6.6) with B = |A|^{-1/30}, y = |A|^{1/15} gives
 int_A F(s,v)dv <= C_f|A|^{1/15}  for |A| <= 1 and all s.   (6.7)
Since |{F > 2^k}| <= R_22^{-k}, (6.7) gives sup_s int F(1+log_+F)^2dv <= C_f; in the same way sup_s int G(1+log_+G)dv <= C_f. Where F <= 1, F log(1/F) <= |v|F+Ce^{-|v|/2}. So sup_s int F|log F|dv <= C_f, which is more than (j); the change of units adds |log(P/a^5)| rho to int f|log f|dv. QED

**6.5 The total entropy production.** H_f <= H(j,P,E) := int xi M_-log M_-dv-int xi M_+log M_+dv.
*Proof.* Let m(v) = e^{-|v|^2}, 0 < delta < 1, b_delta(s) = int xi[(F+delta m)log(F+delta m)-F]dv. For almost every v the derivative of the integrand is (G-alpha F)log(F+delta m). |log(F+delta m)| <= 1+log_+F+|v|^2+log(1/delta), and G log_+F <= G log_+G+F where F > 1; so by 6.4 and the moment bounds everything is integrable, uniformly in s, and with P_0 = (F+delta m)(F_*+delta m_*), P_1 = (F'+delta m')(F'_*+delta m'_*)
 b_delta' = -(1/(4rho)) int int E_sigma|w|(F'F'_*-FF_*)log(P_1/P_0)dv dv_*.
Because mm_* = m'm'_*, F'F'_*-FF_* = P_1-P_0-delta(F'm'_*+m'F'_*-Fm_*-mF_*). The last bracket contributes at most C_f delta(1+log(1/delta)) (for the terms with log_+F(v') use (6.5) with g = F+m). So
 int_{s_1}^{s_2}(1/(4rho)) int int E_sigma|w|(P_1-P_0)log(P_1/P_0)dv dv_*ds <= b_delta(s_1)-b_delta(s_2)+C_f(s_2-s_1)delta(1+log(1/delta)).
The integrand is >= 0. Let delta -> 0 and use Fatou's lemma: int_{s_1}^{s_2}d ds <= h(s_1)-h(s_2), h(s) = int xi(F log F-F)dv. By 6.3, 6.4 and the moment bounds h(s) -> int xi(M_+-log M_+--M_+-)dv as s -> +-oo, and int xi M_+-dv = j. QED

**6.6 Conclusion.** By 6.5 the constants R_2, alpha_0, R_3, C_f in 6.1-6.4 and C_1 in 5.4 depend only on (j,P,E). So every mild solution with the properties (a)-(c) of Theorem 5 satisfies (d)-(j), with constants of the claimed form. QED

**6.7 Remark (part A4).** This also gives all assertions of Theorem 6 of `../boltzmann-shock-profiles/blind_statements_A4.md` for every solution of Theorem 5, without any hypothesis on the truncated equations: (a) is (6.1), (d) with s = 7/2, and int_{|xi|<r}f dv <= 2rR_3 (in our units); (b) follows from (6.4) and the moment bounds; (c) is contained in (i); (d) follows from 6.4, from int Q^+-(f,f)dv <= 2rho int |v|f dv, and from the mild form of (1), which can be integrated against test functions because Q^+-(f,f) are integrable on bounded x-intervals.

## 7. Numerical checks (not part of the proofs)

`code_blind_A/check_inequalities.py`, output `check_inequalities.txt`: (3.1) for the weight of 3.1; (3.2) for 2*10^6 random pairs, and J/Lam_N >= 0.32 on the sampled pairs with z_* <= min(z,N)/100 (used: 1/6); the identity (3.5) and the bounds chi_N <= 5h, z|chi_N'| <= 3.5h with h = z^{3/2}/(N+z); the identity for v_* = 0 before (3.6) and the error term in (3.6) (observed constant 3.9); the sharp Povzner inequality for k = 2, 3, 5, 10, 20; the identity for E and the inequalities E-1 <= q_2+q_3, nu >= q_1/2 of 5.2 for random discrete densities; the ranges of E, u_+-, T_+- in our units for all Mach numbers. The inequality (2.1) of Proposition A was checked for seven densities in the code of my report on part A4 (`s1_remark.py`). These are samples, not verified bounds.

## 8. What was used, disclosures

- Used as given: Theorem 5, that is, the properties (a)-(c) of the mild solution and the absolute constant C_0 in (b). Lemma 1.4 and the lemma in 6.4 are taken from my own report on part A4 (`../boltzmann-shock-profiles/blind_reconstruction_A4.md`), with their proofs. No other theorem is imported, apart from textbook facts on measure and integration (Fatou, dominated convergence, Jensen, Hoelder, Fubini).
- Files opened for this task: the rules file for blind work, `blind_statements_A.md` of this folder, and, from the earlier task, `blind_statements_A2.md`, `blind_statements_A4.md` and my own report on part A4. Nothing else in the two target folders was opened or listed, except my own report and code.
- A first version (07:27 PT) assumed for (h)-(j) in addition that rho is in L^2_loc; the argument in 6.1 (b) removed this assumption.
- No literature search was made; nothing in the proofs depends on the literature.
