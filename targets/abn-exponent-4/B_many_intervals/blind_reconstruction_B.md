Curated by Paata Ivanisvili

# Blind reconstruction, N131 file B (Claims 16, 17, 18)

Only source: `blind_inputs/n131_B_blind_statements.md` (md5 c28eec031ce6509a98e3fede0d1e58fc). Nothing else on this subject was opened. Started 30 December 2026, 11:12 PT; all three claims finished 30 December 2026, 13:59 PT.

## Verdict table

| Claim | Verdict | Level | Where |
|---|---|---|---|
| 16 (a) upper bound, exponent kappa(b,h) | PROVED | 1 | Sections 3-6 |
| 16 (b) sharpness of kappa(b,h) | PROVED | 1 | Section 2 |
| 16 consequence (t_2, t_3, t_4) | PROVED | 1 | Section 6 |
| 17 (equal lengths, equal gaps, any size) | PROVED | 1 | Sections 7-9 |
| 18 (every component of length >= |S|/4, arbitrary gaps) | PROVED | 1 | Sections 10-15 |

The proofs of 17 (q = 3,...,6) and 18 use finitely many numerical inequalities for explicit functions (own programs, double precision, no interval arithmetic); they are listed in Section 16, the program for Claim 18 is in the appendix.

## 1. Conventions

A(S,Sigma) := 1/(1-||P_S P_Sigma||^2). By the input A <= C(S,Sigma) <= 2A. Since ||P_SP_Sigma|| = ||P_Sigma P_S||,
(1.1) A(S,Sigma) = sup{ ||f||^2 / int_{Sigma^c}|f^|^2 : f in L^2, f = 0 off S, f != 0 }.
C(S,Sigma) increases with S and with Sigma, C(cS,Sigma/c) = C(S,Sigma), and C(S,Sigma) = C(Sigma,S) (put f^ for f; reflection does not matter). So S and Sigma may be exchanged in every statement below; I treat only one order.

Notation: zeta = xi + i eta; P := b+h; |D| = the operator with symbol 2pi|theta|; 1_E indicator; u^+ = max(u,0); log^+ u = max(log u,0) >= 0. Kernels for d > 0:
p_d(x) = d/(pi(x^2+d^2)) (Poisson), s_d(x) = (1/(2d)) sech(pi x/(2d)), g_d(x) = (1/pi) log coth( pi|x|/(4d) ).
All three are even and decreasing in |x|, int p_d = int s_d = 1, int g_d = d. For the strip {|eta| < d} and its centre line: s_d(x-t)dt is the harmonic measure at x of the two lines eta = +-d together (half on each line), and pi g_d(x-t) is the Green function at (x,t). On the Fourier side p_d^ = e^{-2pi d|theta|}, s_d^ = sech(2pi d theta), g_d^ = tanh(2pi d|theta|)/(2pi|theta|), hence
(1.2) s_d * p_d * w = w - g_d * (|D| w)
for bounded continuous w with compact support for which |D|w is a bounded function. (e^{-u} sech u = 1 - tanh u.)
Tail: int_{|x| > k d} g_d <= C e^{-pi k/2} d.

## 2. Claim 16(b): PROVED (level 1)

Let theta := pi h/(2P) in (0,pi/2), Q_0 := cot(theta/2) = cot(pi h/(4P)) > 1, so kappa(b,h) = 2P log Q_0. The assertion for a smaller eps is stronger, so let eps <= 1/2. By a modulation let I = [-|I|/2,|I|/2]. Put
T_1(x) := -1 + 2(1+cos(2 pi x/P))/(1+cos(pi b/P)), f(x) := T_n(T_1(x)) * ( sin(pi x/P)/(pi x/P) )^k, T_n = Chebyshev polynomial, n, k >= 1 integers.
- For x in a gap of S_inf := U_j [jP-b/2,jP+b/2] we have cos(2 pi x/P) in [-1,cos(pi b/P)], so |T_1(x)| <= 1 and |T_n(T_1(x))| <= 1.
- T_1(0) = -1 + 2/cos^2(pi b/(2P)) = -1 + 2/sin^2 theta = cosh(2 log Q_0), because cosh(log cot(theta/2)) = 1/sin theta. T_1(0) is the maximum of |T_1|, so max|T_n(T_1)| = T_n(T_1(0)) = cosh(2n log Q_0) lies in [Q_0^{2n}/2, Q_0^{2n}].
- The spectrum of f is in [-(2n+k)/(2P),(2n+k)/(2P)], so in I if 2n+k <= P|I|.
*Choice.* Let P|I| >= 8/eps (otherwise the assertion is trivial with C = (1-eps)kappa(b,h)*8/(eps P), since the left side is >= 0). k := ceil(eps P|I|/2), n := floor((P|I|-k)/2); then 2n >= (1-eps)P|I| - 3 >= 1. Let m be so large that log(pi(m+1/2)) >= (2/eps) log Q_0; m depends only on eps and h/b.
*Outside S_m.* On the gaps |f| <= |sin(pi x/P)/(pi x/P)|, so their contribution to int|f|^2 is <= P. On S_inf \ S_m we have |x| >= (m+1/2)P (as (m+1)P-b/2 >= (m+1/2)P), |f(x)| <= Q_0^{2n}(P/(pi|x|))^k, and int_{|x|>=(m+1/2)P} (P/(pi x))^{2k} dx <= 2P (pi(m+1/2))^{-2k} (m+1/2)/(2k-1) <= 2P(m+1) (pi(m+1/2))^{-2k}. As 2k log(pi(m+1/2)) >= eps P|I| (2/eps) log Q_0 = 2P|I| log Q_0 >= 4n log Q_0, this contribution is <= 2P(m+1). So int_{S_m^c}|f|^2 <= 3P(m+1).
*Norm.* f has exponential type <= pi|I| and sup_R|f| = f(0) >= Q_0^{2n}/2. By Bernstein's inequality |f(x)| >= f(0)/2 for |x| <= 1/(2pi|I|), so ||f||^2 >= f(0)^2/(4pi|I|) >= Q_0^{4n}/(16 pi|I|).
Hence 1-||P_{S_m}P_I||^2 <= int_{S_m^c}|f|^2/||f||^2 <= 48 pi P(m+1)|I| Q_0^{-4n}, and with 4n >= 2(1-eps)P|I| - 6,
-log(1-||P_{S_m}P_I||^2) >= (1-eps)kappa(b,h)|I| - 6 log Q_0 - log(48 pi P(m+1)) - log|I|. QED

## 3. The obstacle function

**Lemma 1.** Let P' > h' > 0, sigma' > 0, th := pi h'/(2P') in (0,pi/2), a := sigma'/sin th. There is a continuous even function w >= 0 on R, decreasing on [0,a], w = 0 for |xi| >= a, such that |D|w is bounded and
(3.1) -|D|w <= h' - P' 1_{(-sigma',sigma')} a.e. on R, max w = w(0) = (2 sigma' P'/pi) log cot( pi h'/(4P') ).

*Proof.* In the upper half plane H put phi(zeta) := tan(th) sqrt(zeta^2-a^2)/zeta (root ~ zeta at infinity) and Theta := (2P'/pi) i arctan phi, with arctan phi -> th at infinity. phi^2 = -1 only for zeta^2 = a^2 sin^2 th = sigma'^2, i.e. zeta = +-sigma'; so Theta is analytic in H. Boundary values for xi > 0, with y(xi) := tan(th) sqrt|a^2-xi^2|/xi:
- xi > a: phi = y in (0,tan th), Theta = i(2P'/pi) arctan y, so Re Theta = 0, 0 < Im Theta < (2P'/pi)th = h';
- sigma' < xi < a: phi = iy, 0 < y < 1, Theta = -(2P'/pi) artanh y: real and < 0;
- 0 < xi < sigma': phi = iy, y > 1. Near sigma' arctan phi = (1/2i) log( c(zeta-sigma') )(1+o(1)) with c > 0, so its real part jumps from 0 to pi/2 when zeta passes sigma' through H. Hence Theta = iP' - (2P'/pi) arcoth y.
By phi(-conj zeta) = conj phi(zeta), Re Theta is odd and Im Theta even on R. Theta - ih' = O(|zeta|^{-2}) at infinity, the singularities at +-sigma' are logarithmic. Let X(zeta) := Re int_a^zeta Theta, so X_xi = Re Theta, X_eta = -Im Theta, and w(xi) := X(xi,0+). Since Re Theta is odd and vanishes for |xi| > a, w = 0 for |xi| >= a, w is even, decreasing on [0,a], w >= 0. W := X + h' eta is harmonic in H with W_xi - iW_eta = Theta - ih' = O(|zeta|^{-2}), so W is bounded, and W(.,eta) = p_eta * w. Therefore -|D|w = W_eta(.,0+) = h' - Im Theta, which is h'-P' on (-sigma',sigma'), h' for sigma' < |xi| < a, and lies in (0,h') for |xi| > a. This is (3.1).
Value: with Y := (1/2) log|(1+y)/(1-y)| we have w(0) = (2P'/pi) int_0^a Y dxi = -(2P'/pi) PV int_0^a xi Y' dxi, and y' = -tan(th) a^2/(xi^2 sqrt(a^2-xi^2)), 1-y^2 = (xi^2-sigma'^2)/(xi^2 cos^2 th) give Y' = -a^2 sin th cos th/( sqrt(a^2-xi^2)(xi^2-sigma'^2) ). With v = sqrt(a^2-xi^2)
w(0) = (2P'/pi) a^2 sin th cos th PV int_0^a dv/(a^2cos^2 th - v^2) = (P'/pi) a sin th log( (1+cos th)/(1-cos th) ) = (2sigma'P'/pi) log cot(th/2). QED

**Meaning.** w is the value function of the optimal stopping problem sup_tau E int_0^tau (P'1_{(-sigma',sigma')} - h')(Y_t)dt for the Cauchy process; only (3.1) and w(0) are used.

## 4. A nonlinear iteration and its rearrangement

For measurable E with |E| < infinity let E* be the centred interval of the same length. Let q_d := p_d * s_d (even, decreasing in |x|, positive, integral 1). For c > 0, beta > 0 and E with |E| < infinity put
(T_E g)(xi) := q_d * [g-c]^+ + beta p_d * 1_E, g >= 0 bounded measurable.
T_E is monotone in g. For g, G >= 0 bounded, G even and decreasing in |x|, write g << G if int_A g <= int_{A*} G for all A of finite measure.

**Lemma 2.** g << G implies T_E g << T_{E*} G, and T_{E*}G is even and decreasing in |x|.
*Proof.* Let u := [g-c]^+, U := [G-c]^+. For |A| < infinity let A' := A n {g > c}: int_A u = int_{A'} g - c|A'| <= int_{A'*} (G-c) <= int_{A'*} U <= int_{A*} U. So u << U. Let k := q_d*1_A (integrable, continuous). By Riesz' rearrangement inequality int_E k <= int_{E*} q_d*1_{A*} for all E, and q_d*1_{A*} is even and decreasing. Layer cake: int_A q_d*u = int u k = int_0^inf ( int_{k>t} u ) dt <= int_0^inf ( int_{{k>t}*} U ) dt = int U k^#, where k^# is the even decreasing rearrangement of k. As int_{E*} k^# <= int_{E*} q_d*1_{A*} for all centred intervals E* and U is even and decreasing (a superposition of indicators of centred intervals, or of R), int U k^# <= int U (q_d*1_{A*}) = int_{A*} q_d*U. Finally int_A p_d*1_E <= int_{A*} p_d*1_{E*} (Riesz). Convolution of two even functions decreasing in |x| is even and decreasing in |x|. QED

**Lemma 3.** Let 0 < sigma_0 < sigma', P' > h' > 0, |E| = 2sigma_0, c = pi h' d, and beta <= pi P' int_{|x| < sigma'-sigma_0} g_d. Let w be the function of Lemma 1. If B >= 0 is bounded, continuous and B <= T_E B, then sup B <= pi w(0) + pi h' d.
*Proof.* Let J_0 := E* = (-sigma_0,sigma_0) and V := pi p_d*w + c. Then V - c >= 0, and by (1.2), (3.1)
q_d*[V-c]^+ = pi p_d*(s_d*p_d*w) = pi p_d*( w - g_d*|D|w ) <= pi p_d*( w + h'd - P' g_d*1_{(-sigma',sigma')} ).
For |xi| < sigma_0 we have pi P' g_d*1_{(-sigma',sigma')}(xi) >= pi P' int_{|x|<sigma'-sigma_0} g_d >= beta. So T_{J_0}V = q_d*[V-c]^+ + beta p_d*1_{J_0} <= V.
Let G_0 := sup B (constant), G_{n+1} := T_{J_0}G_n. As B <= T_E B <= ... <= T_E^n G_0 and T_E^nG_0 << G_n (Lemma 2), averaging over small A gives sup B <= G_n(0) for every n.
Claim: m_n := sup (G_n-V)^+ -> 0. Let z := V - T_{J_0}V >= 0; z(xi) -> c for |xi| -> infinity. From G_n <= V+m_n: G_{n+1} <= q_d*(V-c+m_n) + beta p_d*1_{J_0} = V - z + m_n. As V-c >= 0, [G_{n+1}-c]^+ <= V-c+(m_n-z)^+, and therefore G_{n+2} <= T_{J_0}V + q_d*(m_n-z)^+ <= V + m_n - q_d*min(z,m_n). The continuous function q_d*min(z,m) is positive (q_d > 0, z > 0 near infinity) and has a positive limit at infinity, so its infimum nu(m) is positive for m > 0; it is increasing in m. So m_{n+2} <= m_n - nu(m_n) as long as m_{n+2} > 0, and m_n -> 0 (m_n is decreasing). Hence sup B <= V(0) <= pi w(0) + c. QED

## 5. The main inequality for a union of blocks

*Setting.* I_1,...,I_r are intervals in increasing order, |I_k| <= B, consecutive distances >= h > 0 (r >= 2). Sigma is a union of at most N intervals, L := |Sigma| >= L_0. Let f be supported in I_1 u ... u I_r, f_k := f 1_{I_k}, F := f^, F_k := f_k^ (entire functions), int_{Sigma^c}|F|^2 = 1, ||f|| = M_f. By (N), log(1+M_f) <= C(1+L). (B, h, r, N are fixed; C, C_1,... depend only on upper bounds for r, N, B, 1/B, h, 1/h and, where stated, on eps.) Put
b(xi) := log^+ max_k |F_k(xi)|, d := L/log^2 L (>= 1), K := K_0 d log(2+L), Sigma_K := {dist(.,Sigma) < K}.

**Lemma 4.** If K_0 is a suitable constant, then a.e. on R
(5.1) b <= s_d*(p_d*b) + pi B d,
(5.2) b(xi) <= C_1 + e(xi) + ( s_d * [p_d*b + log r - pi h d]^+ )(xi) for xi not in Sigma_K, where e >= 0 and p_d*e <= C_1.

*Proof of (5.1).* Let c_k be the centre and beta_k the right end of I_k. F_k e^{2pi i beta_k zeta} belongs to H^2 of the upper half plane, hence log^+|F_k(xi+i eta)e^{2pi i c_k(xi+i eta)}| <= pi B eta + p_eta*log^+|F_k| for eta > 0, and in the same way for eta < 0. The function log^+|F_k e^{2pi i c_k zeta}| is subharmonic; compare its value at xi with the average over the lines eta = +-d with respect to harmonic measure, whose total density is s_d.

*Proof of (5.2).* For 1 <= m < r let s_m be the centre of the gap between I_m and I_{m+1}, F_- := F_1+...+F_m, F_+ := F_{m+1}+...+F_r, and Phi_m := F_- e^{2pi i s_m zeta} for eta > 0, Phi_m := -F_+ e^{2pi i s_m zeta} for eta < 0. The supports have distance >= h/2 from s_m, so F_- e^{2pi i(s_m-h/2)zeta} is in H^2 of the upper and F_+ e^{2pi i(s_m+h/2)zeta} in H^2 of the lower half plane, and
(5.3) log^+|Phi_m(xi +- i d)| <= [p_d*b(xi) + log r - pi h d]^+.
By Cauchy's formula Phi_m(zeta) = (1/2pi i) int_R F(t)e^{2pi i s_m t}(t-zeta)^{-1} dt. Split F = F1_Sigma + F1_{Sigma^c}: Phi_m = Psi_m + J_m, where Psi_m is analytic off the closure of Sigma, and |J_m(xi+i eta)| <= (4pi|eta|)^{-1/2}, |Phi_m(xi+i eta)| <= M_f(4pi|eta|)^{-1/2}; the boundary values J_m^+ satisfy ||J_m^+||_{L^2(R)} <= 1.
Let dist(xi_0,Sigma) >= K and Q := {|xi-xi_0| < K/2, |eta| < d}. log^+|Psi_m| is subharmonic near the closure of Q. On the horizontal sides, whose harmonic measure from xi_0 is at most s_d(xi-xi_0)dxi (both together), log^+|Psi_m| <= log^+|Phi_m| + log^+|J_m| + log 2, where (5.3) applies and log^+|J_m| = 0. The vertical sides have harmonic measure <= C e^{-pi K/(4d)}, and its density with respect to d eta is at most 1/(2K) on each side (compare with the strip |xi-xi_0| < K/2); there log^+|Psi_m| <= log(1+M_f) + (1/2)log^+(1/|eta|). So their contribution is <= C(1+L)e^{-pi K/(4d)} + 1 <= 2 if K_0 is large. Hence log^+|Psi_m(xi_0)| <= C + s_d*[p_d*b+log r-pi h d]^+(xi_0).
Finally F_k = F_-^{(k)} - F_-^{(k-1)} with F_-^{(0)} = 0, F_-^{(r)} = F, and |F_-^{(m)}(xi_0)| = |Phi_m(xi_0+i0)| <= |Psi_m(xi_0)| + |J_m^+(xi_0)| for a.e. xi_0. With log^+(x+y) <= log^+x+log^+y+log 2 we get (5.2) with e := 1_{Sigma^c}log^+|F| + sum_m log^+|J_m^+|. By Jensen p_d*log^+|g| <= (1/2)log(1+p_d*|g|^2) <= (1/2)log(1+||g||^2/(pi d)) <= 1 for ||g|| <= 1, so p_d*e <= r. QED

## 6. Claim 16(a): PROVED (level 1); the consequence

**Proposition 5.** In the setting of Section 5: for every eps in (0,1] there is C = C(eps,r,N,B,h) (bounded for r, N, B, 1/B, h, 1/h, 1/eps bounded) with
A(S,Sigma) <= C e^{(1+eps) kappa(B,h)|Sigma|} for all S in I_1 u ... u I_r and all unions Sigma of at most N intervals.
*Proof.* For |Sigma| <= L_0 this is (N). Let L = |Sigma| > L_0 and let f be as in Section 5. g := p_d*b is bounded and continuous. (5.1) and (5.2) give a.e.
b <= C_1 + e + s_d*[g+log r-pi h d]^+ + pi(B+h)d 1_{Sigma_K},
because on Sigma_K pi B d + s_d*g = pi(B+h)d + s_d*(g-pi h d). Convolve with p_d; with C_2 := 2C_1+log r and Gt := [g-2C_2]^+ (so g + log r <= Gt + 3C_2):
Gt <= q_d*[Gt-c]^+ + beta p_d*1_{Sigma_K}, c := pi h d - 3C_2 =: pi h' d, beta := pi(B+h)d.
This is Gt <= T_{Sigma_K}Gt. Let |Sigma_K| = 2sigma_0 <= L+2NK, sigma' := sigma_0+k_0 d, P' := (B+h)/(1-C e^{-pi k_0/2}), where C is the constant of the tail estimate for g_d, so that pi P' int_{|x|<k_0 d}g_d >= beta. Lemma 3 gives sup Gt <= pi w(0)+pi h'd = 2sigma'P' log cot(pi h'/(4P')) + pi h'd. For L -> infinity: d/L -> 0, K/L -> 0, h' -> h; and P' -> B+h for k_0 -> infinity. Choose first k_0, then L_0 (depending on eps): sup Gt <= (1/2)(1+eps/4)kappa(B,h)L. By (5.1) sup b <= sup g + pi B d <= (1/2)(1+eps/2)kappa(B,h)L. Therefore ||f||^2 = int|F|^2 <= 1 + int_Sigma|F|^2 <= 1 + L r^2 e^{2 sup b} <= C e^{(1+eps)kappa(B,h)L}, and (1.1) gives the assertion. QED

**Two facts on kappa.** With y := pi b/(4(b+h)) in (0,pi/4): kappa(b,h) = (pi b/2) l(y)/y, l(y) := log tan(pi/4+y) = int_0^y 2 ds/cos 2s. As l is convex, l(0) = 0, l'(0) = 2, the quotient l(y)/y is >= 2 and increasing in y. So kappa(b,h) >= pi b, kappa(b,h) decreases in h, and kappa(b,h) -> pi b for h/b -> infinity.

*Proof of Claim 16(a).* Scale to b = 1, h >= tau. Choose h_1 = h_1(eta) with kappa(1,h_1) <= (1+eta/8)pi; if h > h_1, replace h by h_1 (kappa(1,h_1) <= (1+eta/8)kappa(1,h)). So h lies in the compact interval [tau,max(tau,h_1)]. By (Red_q) with eta/8 there is a union Sigma* of at most N(eta,q) intervals with |Sigma*| <= (1+eta/8)|Sigma| and C(S,Sigma) <= C e^{(eta/8)|Sigma|}C(S,Sigma*). Proposition 5 with r = q, B = 1, eps = eta/8 (for q >= 2) gives C(S,Sigma) <= C e^{(1+eta)kappa(1,h)|Sigma|}, since (eta/8) + (1+eta/8)^3 kappa <= (1+eta)kappa. The constant depends on q, eta, tau only. QED

*Consequence.* If kappa(b,h) <= pi|S|, the exponent is (1+eta)pi|S||Sigma|. For q intervals of equal length b with gaps >= t_q b: kappa(b,h) <= kappa(b,t_q b) = b k(t_q), k(t) := 2(1+t) log cot( pi t/(4(1+t)) ), and k(0.0731) = 6.28212 < 2pi = 6.28319, k(0.0123) = 9.41827 < 3pi = 9.42478, k(0.0025) = 12.50223 < 4pi = 12.56637. (Explicit values; k(t) = pi q holds at t = 0.073050, 0.012258, 0.002420.)

## 7. Claim 17 for q = 2 (two intervals of equal length, every gap): PROVED (level 1)

**Lemma 5 (harmonic majorant).** Let Om be a finite union of bounded open intervals such that every component of R\Om has length >= 1 (at most N components), and let u_Om be the mean exit time. Let H be entire, H in L^1(R) or L^2(R), with spectrum in an interval of length T. For x in Om with dist(x,R\Om) >= 1
(7.1) log|H(x)| <= pi T u_Om(x) + int_{R\Om} log^+|H| d omega_x, omega_x = harmonic measure of C\(R\Om) at x,
and for every g in L^2(R): int_{R\Om} log^+|g| d omega_x <= C(N) + 2 log(1+||g||_2^{1/2}).
*Proof.* After a modulation |H(xi+i eta)| <= e^{pi T|eta|} * (Poisson majorant), and v(zeta) := the harmonic function in C\(R\Om) that vanishes on R\Om and is |eta|+O(1) at infinity satisfies v = u_Om on R (the Cauchy process is the trace of planar Brownian motion on R at the inverse local time, E|eta| = E(local time)); (7.1) is the maximum principle for log^+|H| - pi T v. Second part: the density of omega_x on a component I of R\Om is at most the density of the harmonic measure of C\I at x (bigger domain), which is explicit; as |I| >= 1 and dist(x,I) >= 1, its L^{4/3} norm is bounded by an absolute constant (singularities of order -1/2 at the ends, decay of order -3/2 or better at infinity). So int log^+|g| d omega_x <= 2 int log(1+|g|^{1/2}) d omega_x <= 2 log(1+int|g|^{1/2}d omega_x) <= 2 log(1+C||g||_2^{1/2}) by Jensen and Hoelder. QED

**Proposition 6.** Let I_1, I_2 have the same length B and distance h >= tau_0 > 0, and let Sigma be a union of at most N intervals. Then A(I_1 u I_2,Sigma) <= C e^{(1+eps) 2 pi B|Sigma|} with C = C(eps,N,B,tau_0), for every eps in (0,1].
*Proof.* By (N) let L = |Sigma| >= L_0. Let F = F_1+F_2, int_{Sigma^c}|F|^2 = 1, as in Section 5, M := log max_{k,R}|F_k| (attained, since F_k -> 0 at infinity), and suppose M >= eps L (otherwise nothing is to be proved; M <= C(1+L) by (N)). By symmetry let |F_1(xi_0)| = e^M. Let d_0 = d_0(tau_0) be a large constant, K := K_0 d_0 log(2+L), K_1 := log K + C_1. We may fill all gaps of Sigma that are shorter than 2K+4; this enlarges |Sigma| by at most N(2K+4) = o(L).
For |s| <= K put G_s(zeta) := F_1(zeta)F_1^*(zeta+s) - F_2(zeta)F_2^*(zeta+s), F^*(zeta) := conj F(conj zeta). Both products have their spectrum in [-B,B] (this uses |I_1| = |I_2| = B), so G_s has spectrum in an interval of length 2B, G_s in L^1(R), |G_s| <= 2e^{2M} on R. If xi and xi+s are both in Sigma^c, insert F_1 = F-F_2: the products F_2F_2^* cancel and
(7.2) |G_s(xi)| <= 2e^M( |F(xi)|+|F(xi+s)| ) + |F(xi)||F(xi+s)|.

*Case 1: |G_s(xi_0)| >= e^{2M-K_1} for some |s| <= K.* Let Om be the (K+1)-neighbourhood of Sigma. It contains the 1-neighbourhoods of Sigma and of Sigma-s; the components of R\Om have length >= 2, and |Om| <= L' := L+2N(2K+4). If dist(xi_0,R\Om) >= 1, Lemma 5 with T = 2B, H = G_s, together with (7.2) and ||F 1_{Sigma^c}||_2 = 1, gives 2M-K_1 <= 2 pi B u_Om(xi_0) + M + C. As u_Om <= |Om|/2, M <= pi B L' + K_1 + C = (1+o(1)) pi B L. If dist(xi_0,R\Om) < 1, there is an interval T_1 in R\Om of length 1/2 whose points have distance between 1/2 and 2 from xi_0. In B(xi_0,10)\T_1 we have log^+|G_s| <= 2M+C, on T_1 the integral of log^+|G_s| against the harmonic measure omega' of this domain at xi_0 is <= omega'(T_1)(M+C)+C (as in Lemma 5), and omega'(T_1) >= c_0 > 0. So 2M-K_1 <= 2M-c_0M+C, M <= (K_1+C)/c_0 = o(L), a contradiction to M >= eps L.

*Case 2: |G_s(xi_0)| < e^{2M-K_1} for all |s| <= K.* Divide by F_1(xi_0): since |F_2(xi_0)| <= |F_1(xi_0)| = e^M, after conjugation
F_1 = c' F_2 + E on the window |xi-xi_0| <= K, |E| <= e^{M-K_1}, where c' is a constant with |c'| <= 1.
Let sigma be the centre of the gap between I_1 and I_2 and Phi := F_1 e^{2 pi i sigma zeta} for eta > 0, Phi := c' F_2 e^{2 pi i sigma zeta} for eta < 0. As |F_k| <= e^M on R and the supports have distance h/2 from sigma, |Phi(xi+i eta)| <= e^{M-pi h|eta|}. Let J be the Cauchy integral of E e^{2 pi i sigma t} 1_{|t-xi_0| < K}. Then Psi := Phi - J is analytic in Q := {|xi-xi_0| < K/2, |eta| < d_0}, ||J^+||_{L^2(R)} <= (2K)^{1/2}e^{M-K_1}, |J(xi+i eta)| <= C K^{1/2}e^{M-K_1}|eta|^{-1/2}. For |xi-xi_0| <= 1 the harmonic measure of Q at xi gives, as in the proof of (5.2),
log^+|Psi(xi)| <= M - min( pi h d_0, K_1-(1/2)log K ) + C + C e^{-pi K/(8d_0)} (1+L),
and the last term is <= 1 for a suitable K_0. By Bernstein's inequality |F_1| >= e^M/2 on |xi-xi_0| <= r_1 := min(1,1/(2 pi B)) (F_1 e^{2 pi i c_1 xi} has type <= pi B and maximum e^M). Average log|F_1| <= log^+|Psi| + log^+|J^+| + log 2 over this interval; by Jensen the average of log^+|J^+| is <= (1/2)log(1+||J^+||_2^2/(2r_1)) <= M-K_1+(1/2)log K+C (note M-K_1 > 0). Hence
M - log 2 <= M - min( pi h d_0, K_1-(1/2)log K ) + C'.
With d_0 := (C'+2)/(pi tau_0) and C_1 := C'+2 (so K_1-(1/2)log K >= C'+2) this is a contradiction.

So Case 1 holds and M <= (1+o(1)) pi B L. Finally ||f||^2 = int|F|^2 <= 1+L(2e^M)^2 <= C e^{(1+eps)2 pi B L}. QED

**Claim 17 for q = 2.** S = two intervals of length b, |S| = 2b, gap h; scale to b = 1. If h <= eta/4, S lies in an interval of length 2+h, and (One) gives the exponent (pi+eta/4)(2+h)|Sigma| <= (pi+eta)|S||Sigma|. If h > eta/4, take Sigma* from (Red_q) with q = 2 and a small multiple of eta; Proposition 6 with B = 1, tau_0 = eta/4 gives the exponent (1+eps)2 pi|Sigma*|. Together C(S,Sigma) <= C(eta) e^{(pi+eta)|S||Sigma|}, also uniformly in h. QED

## 8. Tools for small gaps

G_Om(x,y) = Green function of the Cauchy process in Om, u_Om(x) = int G_Om(x,y)dy. For an interval (0,A): u(x) = sqrt(x(A-x)), G(x,y) = (2/pi) artanh sqrt(rho), rho = the ratio (<= 1) of y/(A-y) and x/(A-x).

**Lemma 6 (closing gaps).** Let Om be a finite union of bounded open intervals and let Om' arise by moving everything to the right of one gap to the left by at most the length of the gap (if the gap is closed, the common end point is added). Then max u_Om <= max u_Om'.
*Proof.* Let T: Om -> Om' be this map. It preserves the measure and |Tx-Ty| <= |x-y|. The process observed at the times 0, d, 2d, ... leaves Om after the mean time d sum_{n>=0} int_{Om^n} prod_{i=1}^n p_d(x_{i-1}-x_i) dx_1...dx_n (x_0 = x), which converges to u_Om(x) for d -> 0 (Om is left by a jump into the interior of the complement). As p_d decreases in |x|, each integral is <= the one with Tx_i, i.e. the one for Om' and Tx. So u_Om(x) <= u_Om'(Tx). QED

**Lemma 7 (structure of nearly optimal sets).** Let |Om| = 1, 0 < m_1 < 1/2, gamma > 0, A := 1+gamma, lam := arcosh(A/gamma) + (A/gamma) arcsin(gamma/A), and let x_-, x_+ be points with |Om n (-inf,x_-)| = |Om n (x_+,inf)| = m_1. If the total length of the gaps of Om inside I_c := [x_-,x_+] is > gamma, then
2 max u_Om <= 1 + gamma - (4m_1/lam)(1-2m_1/lam).
*Proof.* By Lemma 6 close all gaps outside I_c and shrink the gaps inside until their total length is gamma. So let Om = I\E, I = (0,A), E a finite union of closed intervals, |E| = gamma, E in [m_1,A-m_1]. By (BLL) int_E G_I(z,y)dy <= int_{|y|<gamma/2} G_{(-A/2,A/2)}(0,y)dy = gamma lam/pi for all z, while u_I(z) >= sqrt(m_1(A-m_1)) on E. With kap := pi sqrt(m_1(A-m_1))/(gamma lam) the function W := u_I - kap int_E G_I(.,y)dy is >= 0 on E and = 0 off I, and |D|W = 1 on I\E. By the maximum principle u_{I\E} <= W. For x in I and y in E, sqrt(rho) >= sqrt(m_1/(A-m_1)) t_x with t_x := sqrt( min(x,A-x)/max(x,A-x) ), so G_I(x,y) >= (2/pi)sqrt(m_1/(A-m_1)) t_x and W(x) <= sqrt(x(A-x)) - 2m_1t_x/lam. Put x = A(1-+z)/2, 0 <= z < 1: t_x >= 1-z, 2sqrt(x(A-x)) <= A(1-z^2/2). The maximum over z of A(1-z^2/2) - (4m_1/lam)(1-z) is at most A - 4m_1/lam + 8m_1^2/(lam^2A). QED

**Lemma 8 (exit from a small set).** Let I_c be an interval, |I_c| >= 1/2, R = R_1 u R_2 a finite union of open intervals, R_1 on one side and R_2 on the other side of I_c, |R_1|, |R_2| <= m; x in R, dist(x,I_c) >= r_0, r_0 <= 1/4. Then with mu := m/r_0
P_x( the first exit from R leads into I_c ) <= p_*(mu) + m^2, p_*(mu) := 0.2123 mu + 5.79 mu^2 + 7.95 mu^{5/2} + 1.45 mu^3.
*Proof.* Let x = 0 in R_1, I_c in (-inf,-r_0], R_r := R n (-r,r), r_0/2 < r < 3r_0/4; so R_r is a part of R_1, |R_r| <= m. Let g_r := G_{R_r}(0,.); int g_r <= m/2 (BLL).
(i) g_r(y) <= 2m/(pi|y|). Let y > 0. On (y-a,y+a), y/4 < a < y/2, |D|g_r <= 0, so g_r(y) <= E_y g_r(exit), and the exit density a/(pi D sqrt(D^2-a^2)), D = |z-y|, averaged over a in (y/4,y/2), is <= (4/(pi y)) for all z. Integrate against g_r.
(ii) g_r(y) <= 0.585 m (r-|y|)^{1/2}|y|^{-3/2}. Let y > 0 and use the exit from (a,r), y/4 < a < 3y/4 (g_r = 0 beyond r). Its density at z < a is (1/pi) sqrt( (y-a)(r-y)/((a-z)(r-z)) )/(y-z), and r-z >= y-z. The average over a is <= (2/pi)(r-y)^{1/2}y^{-3/2} (1-v)^{-3/2} int_{max(v,1/4)}^{3/4} ((1-a)/(a-v))^{1/2}da with v = z/y; the maximum over v < 3/4 of the last two factors is < 1.829 (at v = 0.548; the integral is elementary). (2/pi)1.829 < 1.17; multiply by int g_r <= m/2.
(iii) At the exit from R_r the process may jump into I_c, into R_2, or into R_1\(-r,r) (then it may reach I_c later; use the bound 1), or it is killed.
Into I_c: the rate from y is <= 1/(pi(y+r_0)). For y >= -r_0/4 this is <= 4/(3pi r_0), contribution <= (4/(3pi r_0))(m/2) = 0.2123 mu. For y < -r_0/4 it is <= 4/(pi r_0), and by (i) g_r <= 8m/(pi r_0) there: contribution <= (32/pi^2) mu^2.
Into R_2: distance >= 1/2, contribution <= (m/2) m/(pi/4) < m^2.
Into R_1\(-r,r) from |y| <= r_0/4: contribution <= (m/2) m/(pi(r_0/4)^2) = (8/pi) mu^2. From |y| > r_0/4 to a point on the other side of 0 (distance >= 3r_0/4): <= m (8m/(pi r_0)) m/(pi(3r_0/4)^2) = (128/(9pi^2)) mu^3. From |y| > r_0/4 to z on the same side: average over r in (r_0/2,3r_0/4); by (ii) g_r(y) <= 4.68 m r_0^{-3/2}(r-|y|)^{1/2}, and int_{|y|}^{|z|}(r-|y|)^{1/2}dr = (2/3)(|z|-|y|)^{3/2}, so the average is at most (4/r_0) 4.68 m r_0^{-3/2} (2/(3pi)) int int (|z|-|y|)^{-1/2} dy dz over y, z in R_1 on the same side, |y| < |z|; the double integral is <= 2m^{3/2}. This gives <= 7.95 mu^{5/2}. Choose an r that is not worse than the average and add. QED

**Lemma 9 (time side).** Let S be a finite union of intervals with all gaps >= tau_0 > 0, and omega := 2max u_S. For every eps > 0 there is C = C(eps,S) (bounded on compact families of such S) with
||phi||_{L^2(R)} <= C e^{(pi/2)(omega+eps) l} ||phi||_{L^2(R\S)} for all phi in L^2 whose spectrum is in an interval of length l.
*Proof.* Let S_d be the d-neighbourhood of S, d < tau_0/4. Lemma 5 (after a dilation by 1/d) with Om = S_d, H = phi, T = l gives log|phi| <= pi l max u_{S_d} + C_d on S if ||phi||_{L^2(R\S)} = 1. The maximum of u for unions of intervals with positive gaps depends continuously on the end points (explicit formula), so 2max u_{S_d} <= omega+eps for small d. QED

**Proposition 10.** Let S be a union of q intervals with positive gaps, |S| = 1, |conv S| = 1+G, omega := 2max u_S. Suppose there are gamma > 0, m_1 in (0,1/8), r_0 in (0,1/4] with
(8.1) (4m_1/lam)(1-2m_1/lam) > gamma + G/(1+G) (lam as in Lemma 7),
(8.2) omega(1-2m_1+gamma+2r_0) + 2(1+G)m_1 + p_*(m_1/r_0) + m_1^2 < 1.
Then there are eps_0 > 0 and, for every N, C with A(S,Sigma) <= C e^{(1-eps_0) pi|Sigma|} for all unions Sigma of at most N intervals. For compact families of S on which (8.1), (8.2) hold with a uniform margin, eps_0 and C are uniform.
*Proof.* Let eps > 0 be small, L = |Sigma| >= L_0(eps,N). Take the (eps L/4N)-neighbourhood of Sigma, fill its gaps shorter than eps L/(4N), and let Om_1 be the 1-neighbourhood of the result: Sigma has distance >= 1 from R\Om_1, the components of R\Om_1 have length >= 1, |Om_1| =: L_1 <= (1+eps)L. Let f, F = f^ be as before, supp f in S, int_{Sigma^c}|F|^2 = 1, M := log^+ sup_R|F|. Since F has type <= pi(1+G) (centred), |F| >= e^M/2 on an interval of fixed length around a maximum point; so M <= C or M <= log sup_Sigma|F| + log 2.
*Frequency side.* Lemma 5 (H = F, T = 1+G, Om = Om_1) gives M <= pi(1+G)max u_{Om_1} + C. If 2max u_{Om_1} <= (1-s_1)L_1, where s_1 > G/(1+G) is so close to G/(1+G) that (8.1) holds with s_1, then M <= (1-eps_0)(pi/2)L for small eps, and we are done.
*Time side.* Otherwise 2max u_{Om_1} > (1-s_1)L_1. By Lemma 7 (for Om_1/L_1) and (8.1) the gaps of Om_1 inside I_c = [x_-,x_+] have total length <= gamma L_1, so |I_c| <= (1-2m_1+gamma)L_1. Let J' be the r_0L_1-neighbourhood of I_c, R := Sigma\J', I_c' := [x_-+1,x_+-1], Om_a := Om_1\I_c'; |Om_a| <= 2m_1L_1+2, the components of the complement of Om_a have length >= 1, and R has distance >= 1 from it. Let phi be the function with phi^ = F 1_{J'}. As f = 0 off S, ||phi||_{L^2(R\S)} <= ||F||_{L^2(R\J')} <= 1+||F||_{L^2(R)} (the last R is the set Sigma\J'), and Lemma 9 gives
||F||_{L^2(J')} <= C e^{(pi/2)(omega+eps)|J'|}(1+||F||_{L^2(Sigma\J')}).
For x in Sigma\J' use Lemma 5 with H = F, Om = Om_a: outside Om_a we have |F| <= e^M on I_c', and all other points belong to Sigma^c. So log|F(x)| <= pi(1+G)|Om_a|/2 + p M + C, where p <= p_*(m_1/r_0)+m_1^2+o(1) by Lemma 8 (scaled by L_1). Finally e^{2M} <= C||F||_2^2 and ||F||_{L^2(Sigma\J')} <= (2L)^{1/2} sup_{Sigma\J'}|F|. Together
M <= (pi/2)L_1[ (omega+eps)(1-2m_1+gamma+2r_0) + 2(1+G)m_1 ] + pM + C log L.
By (8.2) the bracket is <= 1-p-2eps_0 for small eps and large L, hence M <= (pi/2)L_1(1-2eps_0) + C log L <= (1-eps_0)(pi/2)L. So ||f||^2 <= 1+Le^{2M} <= C e^{(1-eps_0)pi L}. QED

## 9. Claim 17: PROVED (level 1)

Let S be a union of q intervals of length b with gaps h, scaled to |S| = 1, b = 1/q; G = (q-1)h. The case q = 2 is Section 7. Let q >= 3 and let t_q be the solution of kappa(1,t_q) = pi q.
- *h >= t_q b:* kappa(b,h) <= kappa(b,t_q b) = pi q b = pi|S|, and Claim 16(a) with tau = t_q gives the exponent (1+eta)kappa <= pi+4eta (replace eta by eta/4).
- *G <= eta/8:* S lies in an interval of length 1+G; use (One).
- *G > eta/8 and h < t_q b.* It suffices to verify (8.1), (8.2) for all h in (0,t_q/q). Then for h in the compact interval [eta/(8q),t_q/q] Proposition 10 holds uniformly, and with Sigma* from (Red_q) for a small fixed eta' = eta'(q,eta) we get C(S,Sigma) <= C e^{eta' b|Sigma|}e^{(1-eps_0)(1+eta')pi|Sigma|} <= C e^{pi|Sigma|}.

*Verification for 10^{-5} <= h < t_q/q.* t_3 = 0.012258, t_4 = 0.0024199, t_5 = 0.00049645, t_6 = 0.00010286, and t_q/q < 10^{-5} for q >= 7, so only q = 3,4,5,6 occur. omega decreases in h (Lemma 6). For q = 3 I use omega = 2max u of the three intervals; for q = 4,5,6 all gaps except the one between interval number floor(q/2) and the next one are closed (Lemma 6), so omega <= 2max u of two intervals with lengths m, 1-m, m = floor(q/2)/q, and gap h. On a geometric grid h_0 < h_1 < ... (ratio 1.05 or 1.1) I used omega at h_i and G at h_{i+1}, which covers [h_i,h_{i+1}] by monotonicity, and chose gamma, m_1, r_0 by a search. The largest value of the left side of (8.2):
q = 3: 0.940 (h near t_3/3 = 0.004086, omega = 0.5859, gamma = 0.00104, m_1 = 0.01967, r_0 = 0.19); q = 4: 0.912; q = 5: 0.906; q = 6: 0.834.
(max u of explicit unions of intervals: u' = polynomial/sqrt(product), Gauss-Chebyshev quadrature, stable to 6 digits.)

*Verification for 0 < h < 10^{-5}, h < t_q/q, q >= 3.* From cot x <= 1/x and kappa(1,qh) > pi q: pi q < 2(1+qh) log( 4(1+qh)/(pi q h) ) with qh < t_3, so q < 0.645 log(0.43/h) and G <= 0.645 h log(1/h). Put gamma := h, A := 1+h, lam as in Lemma 7 (lam >= 13.2, lam <= log(2/h)+1.02).
Bound for omega: by Lemma 6 S may be replaced by I\E, I = (0,A), E one gap of length h with distance >= 1/3 from both ends. As in Lemma 7, u_{I\E} <= u_I - kap int_E G_I with kap := pi (2/9)^{1/2}/(h lam); with z = distance of x from the centre and g(z) := (2/pi)artanh sqrt( (1/2-z)/(2(1/2+z)) ), the least value of G_I(x,.) on [1/3,2/3] (up to O(h)), g(z) >= 0.561-1.801z (tangent at z = 0; that it lies below g on [0,1/2] was checked numerically), and
omega <= max_z( 1-2z^2-(2.962/lam)(0.561-1.801z) ) + O(h) <= 1 - 1.661/lam + 3.56/lam^2 + O(h) <= 1 - 1.38/lam.
Choose m_1 := 0.3 lam (h+G) and r_0 := (1-omega)/8 >= 0.172/lam. Then (4m_1/lam)(1-2m_1/lam) = 1.2(h+G)(1-0.6(h+G)) > h+G, so (8.1) holds, and the left side of (8.2) is at most
omega + h + 2r_0 + 2.2m_1 + m_1^2 + p_*(m_1/r_0) = 1 - (3/4)(1-omega) + h + 2.2m_1 + m_1^2 + p_*(m_1/r_0).
Here (3/4)(1-omega) >= 1.035/lam, while h + 2.2m_1 + m_1^2 + p_*(m_1/r_0) <= 0.15 * 1.035/lam: at h = 10^{-5} we have lam = 13.2, m_1 <= 3.4*10^{-4}, m_1/r_0 <= 0.026; and lam times the left side is a sum of terms h^a (polynomial in log(1/h)) that decrease as h decreases below 10^{-5}. So (8.2) holds. QED

By (1.1) and Section 1 the roles of S and Sigma may be exchanged in Claims 16 and 17.


## 10. Sharp structure of nearly optimal sets (for Claim 18)

Notation as in Section 8. For 0 < m <= 1/2, gamma > 0 let
**Omega_2(m;gamma) := 2 max u of (0,1-m) u (1-m+gamma,1+gamma)** (two intervals of lengths 1-m, m, gap gamma).
The time of the chain "process observed at 0, d, 2d, ..." is N_d(Om,x) := d sum_{n>=0} int_{Om^n} prod_{i=1}^n p_d(x_{i-1}-x_i)dx (x_0 = x); N_d(Om,x) -> u_Om(x) for d -> 0 (proof of Lemma 6).

**Lemma 10 (merging two gaps).** Let D be a component of Om between two gaps of lengths g_1 (left) and g_2 (right). Let Om_l (Om_r) arise from Om by moving D to the left by g_1 (to the right by g_2); so the two gaps become one gap of length g_1+g_2. Then max u_Om <= max( max u_{Om_l}, max u_{Om_r} ).
*Proof.* Let Om(t), -g_1 < t < g_2, be Om with D shifted by t, and let x be fixed (moving with D if x in D). In N_d(Om(t),x) the factors are p_d(y+et), e in {-1,0,1}, and for t in [-g_1+d,g_2-d] we have |y+et| >= d if e != 0. Since (log p_d)''(y) = 2(y^2-d^2)/(y^2+d^2)^2 >= 0 for |y| >= d, every product is log-convex in t; integrals and sums of log-convex functions are log-convex. So N_d(Om,x) <= max of the values at t = -g_1+d and t = g_2-d. At t = -g_1+d move D and everything to the right of D to the left by d (this closes the first gap), and for a fixed small delta > d move everything to the right of D by another delta-d to the left. By the contraction argument of Lemma 6, N_d does not decrease. The result is the set Om_l^delta, which is Om_l with the merged gap shortened by delta. For d -> 0, u_Om(x) <= max( max u_{Om_l^delta}, max u_{Om_r^delta} ). Let delta -> 0; max u depends continuously on the end points as long as the gaps stay positive. QED

**Lemma 11 (moving a gap away from the centre).** Let I = (-A/2,A/2), J' = [p',p'+g], J = [p,p+g] in I, p'+g/2 >= 0, p > p'. Then max u_{I\J'} <= max u_{I\J}. In particular Omega_2(m;gamma) is nonincreasing in m in (0,1/2].
*Proof (polarization).* Let t := (p+p'+g)/2 > 0, x^ := 2t-x, H := (-inf,t). The reflection exchanges J' and J, J\J' lies outside H, and x^ in I implies x in I for x in H. So with Om' := I\J', Om := I\J we have for x in H: if x and x^ are in Om', both are in Om; if exactly one of them is in Om', then x in Om, x^ not in Om; if none is in Om', none is in Om.
For f, g >= 0 write f <| g if max(f(x),f(x^)) <= g(x) and f(x)+f(x^) <= g(x)+g(x^) for all x in H. (1) f <| g implies 1_{Om'}f <| 1_{Om}g (three cases above). (2) f <| g implies k*f <| k*g for k = p_d: for x, y in H put a := k(x-y) >= c := k(x-y^) = k(x^-y); then
k*f(x) = int_H [(a-c)f(y)+c(f(y)+f(y^))]dy <= k*g(x), k*f(x^) = int_H [(a-c)f(y^)+c(f(y)+f(y^))]dy <= k*g(x), and k*f(x)+k*f(x^) = int_H (a+c)(f(y)+f(y^))dy <= k*g(x)+k*g(x^).
<| is preserved by sums and limits. Starting from 1_{Om'} <| 1_{Om} we get N_d(Om',.)1_{Om'} <| N_d(Om,.)1_{Om}, hence max u_{Om'} <= max u_{Om}. The last statement is the case A = 1+gamma. QED

**Lemma 12 (structure, sharp form).** Let |Om| = 1, 0 < m_1 < 1/2, and let x_-, x_+ be points with |Om n (-inf,x_-)| = |Om n (x_+,inf)| = m_1. If the total length of the gaps of Om inside [x_-,x_+] is >= gamma > 0, then 2 max u_Om <= Omega_2(m_1;gamma).
*Proof.* By Lemma 6 close the gaps outside [x_-,x_+] and shrink the others until their total length is gamma. Merge them one after the other with Lemma 10; the merged gap has the same mass of Om to its left as one of the two old gaps, so at every step the masses on both sides of every gap are >= m_1. At the end there is one gap of length gamma with masses m, 1-m on its sides, m in [m_1,1/2] after a reflection. Use Lemma 11. QED

*Remark to Lemma 8.* The restriction r_0 <= 1/4 is not used in its proof; the lemma holds for all r_0 > 0. I use it in this form below.

## 11. Blocks of different lengths

*Setting.* As in Section 5, but with individual lengths: S in I_1 u ... u I_r (r >= 2, increasing order), |I_k| <= B_k, consecutive distances >= h > 0. Put B^ := max B_k and
**bbar := (1/2) max_{1<=m<r} ( max_{k<=m} B_k + max_{k>m} B_k )** <= B^.
l_k := log^+|F_k|, A_m := max_{k<=m} l_k, D_m := max_{k>m} l_k, **b := max_m (A_m+D_m)/2**. Constants depend only on bounds for r, N, B^, 1/B^, h, 1/h (h = lower bound of the distances; the true distances may be large). If l_{k1} >= l_{k2} are the two largest numbers l_k at a point, then |F_{k1}| <= |F|+(r-1)|F_{k2}| if l_{k2} > 0 (and <= |F|+r-1 otherwise), and b >= (l_{k1}+l_{k2})/2. Hence on R
(11.1) max_k l_k <= b + log^+|F| + log 2r. (Useful on Sigma^c.)
K, d, Sigma_K as in Section 5. Om := Sigma_K together with the components of R\Sigma_K of length < 1; |Om| <= L+N(2K+1), omega_xi := harmonic measure of C\(R\Om) at xi (= exit law of the Cauchy process). Put b~ := b on R\Om and
b~(xi) := pi bbar u_Om(xi) + int_{R\Om} b d omega_xi for xi in Om.

**Lemma 13.** b <= b~ on R, and sup b~ <= (1/2)(1+eps)kappa(bbar,h)L for L >= L_0(eps).
*Proof.* (i) *A bound like (5.1).* L_k(zeta) := log^+|F_k(zeta)e^{2pi i c_k zeta}| (c_k = centre of I_k) is continuous and subharmonic in C, equal to l_k on R and <= p_{|eta|}*l_k + pi B_k|eta|. So Bf(zeta) := max_m max_{i<=m<j} (L_i+L_j)/2 is subharmonic, Bf = b on R, Bf(xi+i eta) <= p_{|eta|}*b(xi)+pi bbar|eta|. Let v be the function that is harmonic in C\(R\Om), equal to b on R\Om, with v = pi bbar|eta|+O(1) at infinity; it exists, is continuous, and v = b~ on R (see the proof of Lemma 5). Bf-v is bounded above and <= 0 on R\Om, so Bf <= v; in particular b <= b~. v is subharmonic in C: this is clear off R\Om, and at a point of R\Om we have v = Bf <= (circle mean of Bf) <= (circle mean of v). In the half planes v(xi+-i eta) = p_eta*b~(xi)+pi bbar eta. Comparing v(xi) with the lines eta = +-d,
(11.2) b~ <= s_d*(p_d*b~) + pi bbar d on R.
    (ii) *A bound like (5.2).* Let dist(t,Sigma) >= K/2. By (11.1), l_k <= C(1+L), Jensen (p_d*(1_{Sigma^c}log^+|F|) <= 1) and int_{|x|>=K/2}p_d <= 4d/(pi K) we have p_d*A_m(t), p_d*D_m(t) <= p_d*b(t)+delta L, delta := C/(K_0 log(2+L)). In the proof of (5.2) use for Phi_m the bounds [p_d*A_m+log r-pi h d]^+ on the upper and [p_d*D_m+log r-pi h d]^+ on the lower line. With X := p_d*b+log r-pi h d the mean of the two is <= max(X^+,delta L): if both are positive it is <= X because (A_m+D_m)/2 <= b; if one of them is 0 it is <= (1/2)(X+delta L)^+ <= max(X^+,delta L). So the proof of (5.2) gives, with p_d*e <= C_1,
(11.3) b <= max_k l_k <= C_1 + e + s_d*max(X^+,delta L) a.e. on R\Sigma_K.
    (iii) *Conclusion.* Let g~ := p_d*b~ >= p_d*b. By (11.3) (off Om, where b~ = b) and (11.2) (on Om) a.e.
b~ <= C_1+e+s_d*max([g~+log r-pi h d]^+,delta L)+pi(bbar+h)d 1_Om.
Convolve with p_d and use max(u^+,delta L) <= delta L+[u-delta L]^+: for Gt := [g~-delta L-2C_1]^+ this gives Gt <= q_d*[Gt-c]^+ + pi(bbar+h)d p_d*1_Om, c := pi h d-2C_1-log r. As in the proof of Proposition 5, Lemma 3 yields sup Gt <= (1/2)(1+eps/4)kappa(bbar,h)L for large L, and sup b~ <= sup g~+pi bbar d. QED

**Proposition 11.** For every eps in (0,1]: A(S,Sigma) <= C exp( (1+eps)[ pi(B^-bbar)+kappa(bbar,h) ]|Sigma| ) for all unions Sigma of at most N intervals, C = C(eps,r,N,B^,h).
*Proof.* Let e^M = max_{k,R}|F_k| = |F_k(xi_0)|, M >= 1, L >= L_0. By Bernstein |F_k| >= e^M/2 on |xi-xi_0| <= r_1(B^) <= 1. If dist(xi_0,Sigma) >= K-1, choose xi_1 in this interval (contained in Sigma^c) with |F(xi_1)| <= (2r_1)^{-1/2}; (11.1) gives M <= b(xi_1)+C <= sup b~+C. If dist(xi_0,Sigma) < K-1, then dist(xi_0,R\Om) >= 1, and Lemma 5 (H = F_k, T = B_k) with (11.1) gives
M <= pi B_k u_Om(xi_0)+int_{R\Om} b d omega_{xi_0}+C = pi(B_k-bbar)u_Om(xi_0)+b~(xi_0)+C <= (pi/2)(B^-bbar)|Om|+sup b~+C.
Finally ||f||^2 <= 1+L(re^M)^2 and Lemma 13. QED

**Proposition 12 (two blocks).** Let r = 2, bbar = (B_1+B_2)/2. Then A(S,Sigma) <= C exp( (1+eps) max{ kappa(bbar,h), pi(B^-bbar/2)+kappa(bbar,h)/2 }|Sigma| ), C = C(eps,N,B^,h).
*Proof.* Let M, xi_0 be as before, and let F_j be the other function. If dist(xi_0,Sigma) >= K-1, then M <= sup b~+C as before. If |F_j(xi_0)| >= e^{M-1}, then M <= b(xi_0)+1. Otherwise put H := F_1F_1^*-F_2F_2^*; its spectrum lies in [-B^,B^], |H(xi_0)| >= e^{2M}/2, and on Sigma^c, where F_1 = F-F_2, |H| <= |F|(|F_1|+|F_2|), so log^+|H| <= b+2log^+|F|+C by (11.1). Lemma 5 with T = 2B^:
2M <= 2pi B^ u_Om(xi_0)+int_{R\Om} b d omega_{xi_0}+C = pi(2B^-bbar)u_Om(xi_0)+b~(xi_0)+C.
Insert u_Om <= |Om|/2 and Lemma 13. QED

## 12. Two blocks: comparison with a supersolution

*Setting.* r = 2, S in I_1 u I_2, |I_k| <= B_k, distance of I_1 and I_2 = H in [tau_0,1], sigma = centre of the gap, bbar = (B_1+B_2)/2, B^ = max B_k; F, F_k, l_k, b = (l_1+l_2)/2 as in Section 11, L = |Sigma| >= L_0. Scales: **d := L^{1/2}, K' := L^{3/4}, K_1 := L^{7/8}**.
Let Om be a union of at most N bounded open intervals, l := |Om| <= 2L, dist(Sigma,R\Om) >= 2K'+2, all components of R\Om of length >= 1; Y the Cauchy process, tau its exit time from Om, E_xi V(Y_tau) = int_{R\Om} V d omega_xi. Let V(xi) = l V_0((xi-xi_c)/l), V_0 >= 0 continuous, constant outside [-C_V,C_V], V_0 <= C_V, |D|V_0 bounded by C_V, with
(alpha) |D|V >= -h' on R, where h' < H;
(beta) 2V(xi) >= 2 bbar u_Om(xi) + E_xi V(Y_tau) for xi in Om.

**Proposition 13.** For every eps > 0 there is L_0 = L_0(eps,N,B^,tau_0,H-h',C_V) such that for L >= L_0: b <= pi V + eps L on R, and
log max_{k,R}|F_k| <= max{ pi sup V, (pi/2) sup_{xi in Om} [ 2B^ u_Om(xi) + E_xi V(Y_tau) ] } + eps L.

*Preparations.* As |D|V_0 is bounded, O(x^{-2}) and has integral 0, V_0 is a constant plus the convolution of |D|V_0 with -(1/pi)log|x|; hence |V(xi)-V(xi')| <= C|xi-xi'| log L for 1 <= |xi-xi'| <= L. Let kap_1 := C_3 L^{3/4} log L with a large constant C_3; all errors of order K' log L, L/K', dL/K', Hd are absorbed in kap_1, and kap_1 << K_1 << L.
(12.1) If dist(xi,Sigma) >= K' then log^+|F(xi)| <= C(1+L/K') <= kap_1: Lemma 5 for the interval (xi-1,xi+1), H = F, T <= B_1+B_2+1; the exit law has mass <= C/K' on Sigma, where log^+|F| <= C(1+L).
Let psi_* := max_R (b-pi V), attained at xi_* (b is continuous and -> 0 at infinity, V >= 0; assume psi_* > 0). So
(12.2) b <= pi V+psi_* on R, b(xi_*) = pi V(xi_*)+psi_*, and b <= b(xi_*)+kap_1 on W := (xi_*-K',xi_*+K'). Put lam_k := l_k(xi_*); lam_1+lam_2 = 2b(xi_*).

**Lemma 14 (decay).** For L >= L_0 the following is impossible: psi_* >= eps L, lam_1, lam_2 >= 2K_1, and there is a constant c with |log|c|-(lam_1-lam_2)| <= 1, F_1 = cF_2+E on W, |E| <= e^{lam_1-K_1} on W.
*Proof.* (a) l_k <= lam_k+kap_1+1 on W. If l_1(xi) >= lam_1, then |E| <= |F_1|/2, |cF_2| >= |F_1|/2 at xi, so l_2(xi) >= l_1(xi)-lam_1+lam_2-2 and 2l_1(xi)-lam_1+lam_2-2 <= 2b(xi) <= lam_1+lam_2+2kap_1. The same for l_2.
(b) Phi := F_1e^{2pi i sigma zeta} for eta > 0, := cF_2e^{2pi i sigma zeta} for eta < 0; J := Cauchy integral of E e^{2pi i sigma t}1_W; Psi := Phi-J is analytic in {|xi-xi_*| < K'} (no jump on W). ||J^+||_{L^2(R)} <= (2K')^{1/2}e^{lam_1-K_1}, |J(xi+i eta)| <= |eta|^{-1/2}(2K')^{1/2}e^{lam_1-K_1}.
*Lower bound.* By (a), l_k <= C(1+L) and the Poisson majorant, |F_1(zeta)e^{2pi i c_1 zeta}| <= e^{lam_1+2kap_1} for |zeta-xi_*| < 2 (c_1 = centre of I_1). By Cauchy's estimate |F_1| >= e^{lam_1}/2 on |xi-xi_*| <= rho := e^{-2kap_1}/2. Somewhere in this interval |J^+| <= (K'/rho)^{1/2}e^{lam_1-K_1} <= e^{lam_1}/4 and Phi^+ = Psi+J^+, |Phi^+| = |F_1|. So |Psi(xi_1)| >= e^{lam_1}/4 for some |xi_1-xi_*| <= 1.
    (c) *Upper bound.* Let tau_1 := lam_1-K_1/2 > 0 and hh := max(log|Psi|,tau_1), subharmonic in Q := {|xi-xi_*| < K'/2, |eta| < d}. On eta = +-d: |J| <= e^{tau_1}, log|Phi(t+id)| <= x(t) := p_d*l_1(t)-pi Hd, log|Phi(t-id)| <= y(t) := log|c|+p_d*l_2(t)-pi Hd (the supports have distance H/2 from sigma), so hh <= log 2+max(x,tau_1), resp. log 2+max(y,tau_1). The vertical sides contribute at most C(1+L)e^{-cK'/d}+1 <= 2, as in (5.2). Put
R(t) := pi p_d*V(t)+psi_*+(lam_1-lam_2)/2+1-pi Hd.
By (12.2) (x+y)/2 = p_d*b+(1/2)log|c|-pi Hd <= R. For |t-xi_*| < K'/2 we have R(t) >= pi V(xi_*)+psi_*+(lam_1-lam_2)/2-kap_1 = lam_1-kap_1, and x(t), y(t) <= lam_1+2kap_1 by (a). So if x, y >= tau_1, the mean of max(x,tau_1), max(y,tau_1) is <= R; otherwise it is <= (tau_1+lam_1+2kap_1)/2 = lam_1-K_1/4+kap_1 <= R. Hence for |xi-xi_*| <= 1
log|Psi(xi)| <= C+s_d*R(xi) = C+pi s_d*p_d*V(xi)+psi_*+(lam_1-lam_2)/2-pi Hd <= C+pi V(xi)+psi_*+(lam_1-lam_2)/2-pi(H-h')d,
because s_d*p_d*V = V-g_d*|D|V <= V+h'd by (1.2) and (alpha). Since V(xi) <= V(xi_*)+C log L, the right side is <= lam_1+C log L-pi(H-h')L^{1/2}. For large L this contradicts |Psi(xi_1)| >= e^{lam_1}/4. QED

*Proof of Proposition 13.* Suppose psi_* >= eps L; then b(xi_*) >= eps L.
(i) *dist(xi_*,Sigma) >= 2K'.* On W, F_1 = -F_2+F, |F| <= e^{kap_1} by (12.1). As max lam_k >= eps L, we get lam_1, lam_2 >= eps L-1, |lam_1-lam_2| <= 1. Lemma 14 with c = -1, E = F: impossible.
(ii) *dist(xi_*,Sigma) < 2K'.* Then xi_* in Om and dist(xi_*,R\Om) >= 1; so Lemma 5 applies at xi_*. For s in [-K',K'] let G_s(zeta) := F_1(zeta)F_2(zeta+s)-F_1(zeta+s)F_2(zeta); its spectrum lies in an interval of length B_1+B_2 = 2bbar.
(iia) *min lam_k < 2K_1.* Then the larger one, lam_j, is >= 2b(xi_*)-2K_1. H := F_1F_1^*-F_2F_2^* has |H(xi_*)| >= e^{2lam_j}/2, spectrum in [-B^,B^], and log^+|H| <= b+2log^+|F|+C on Sigma^c (proof of Prop. 12). By Lemma 5, (12.2): 4b(xi_*)-4K_1 <= 2pi B^u_Om(xi_*)+pi E_{xi_*}V(Y_tau)+psi_*+C. By (beta) 4V >= 4bbar u_Om+2E V(Y_tau) >= 2B^u_Om+E V(Y_tau). So 4psi_*-4K_1 <= psi_*+C, a contradiction.
(iib) *min lam_k >= 2K_1 and |G_s(xi_*)| >= e^{2b(xi_*)-K_1} for some |s| <= K'.* For xi in R\Om, xi and xi+s are in Sigma^c; inserting F_1 = F-F_2 gives G_s(xi) = F(xi)F_2(xi+s)-F(xi+s)F_2(xi), so by (11.1), (12.2) log^+|G_s(xi)| <= pi V(xi)+kap_1+psi_*+2log^+|F(xi)|+2log^+|F(xi+s)|+C. By Lemma 5 (T = 2bbar) and (beta)
2b(xi_*)-K_1 <= 2pi bbar u_Om(xi_*)+pi E_{xi_*}V(Y_tau)+psi_*+kap_1+C <= 2pi V(xi_*)+psi_*+kap_1+C.
The left side is 2pi V(xi_*)+2psi_*-K_1; so psi_* <= K_1+kap_1+C, a contradiction.
(iic) *min lam_k >= 2K_1 and |G_s(xi_*)| < e^{2b(xi_*)-K_1} for all |s| <= K'.* Divide by F_2(xi_*): F_1 = cF_2+E on W with c = F_1(xi_*)/F_2(xi_*), log|c| = lam_1-lam_2, |E| <= e^{2b(xi_*)-K_1-lam_2} = e^{lam_1-K_1}. Lemma 14: impossible.
So b <= pi V+eps L. *Last statement:* let e^M = |F_k(xi_0)| be the maximum, M >= eps L, F_j the other function. If |F_j(xi_0)| >= e^{M-1}, then M <= b(xi_0)+1. Otherwise |F(xi_0)| >= e^M/2, so dist(xi_0,Sigma) < 2K' by (12.1), xi_0 in Om, and with H as in (iia) 2M-1 <= 2pi B^u_Om(xi_0)+int_{R\Om}b d omega_{xi_0}+C <= 2pi B^u_Om(xi_0)+pi E_{xi_0}V(Y_tau)+eps L+C. QED

## 13. Explicit supersolutions

*Notation.* I := (-1/2,1/2), U(x) := (1/4-x^2)^{1/2} = u_I, 0 < m_1 < 1/4, s_c := 1/2-m_1, I_c := (-s_c,s_c). **O(m_1)** := all finite unions Om of open intervals with |Om| = 1, I_c in Om and |Om n (s_c,inf)| = |Om n (-inf,-s_c)| = m_1. g_s(x) := int_{-s}^{s} G_I(x,y)dy. w_{s,r} (r > 1) := the function of Lemma 1 with sigma' = s, h' = 1, P' = r; so |D|w_{s,r} >= r 1_{(-s,s)}-1, and with a := s/sin(pi/(2r))
w_{s,r}(x) = r int_{-s}^{s}G_{(-a,a)}(x,y)dy-(a^2-x^2)^{1/2} for |x| < a, = 0 for |x| >= a.
(G_{(-a,a)}(x,y) = (1/pi)log( (a^2-xy+((a^2-x^2)(a^2-y^2))^{1/2})/(a|x-y|) ); the integral is elementary.) For s_i in (0,s_c], r_i > 1, lam_i > 0, C_0 >= 0 put
V_0 := C_0+sum lam_i w_{s_i,r_i}, lam := sum lam_i, Lam := sum lam_i r_i 1_{(-s_i,s_i)}, Gam := sum lam_i r_i g_{s_i} = int_I G_I(.,y)Lam(y)dy.
V_0, U, g_s are even and decreasing in |x| (g_s: limit of iterated convolutions and restrictions of even decreasing functions); |D|V_0 >= Lam-lam >= -lam.

**Proposition 14.** Let 1 <= Bh <= 2, t_1 >= 1, u_1(t) := min{ U(s_c), m_1+(1/2)(p_*(m_1/t)+m_1^2) } (p_* of Lemma 8), and assume
(13.1) sum lam_i(r_i-1) <= 1;
(13.2) V_0(x) >= (1+lam)U(x)-Gam(x) for 0 <= x <= s_c;
(13.3) V_0(s_c+t) >= (1+lam)U(s_c+theta)-Gam(s_c+theta) for 0 < t <= t_1m_1, 0 <= theta <= min(t,m_1);
(13.4) V_0(s_c+t) >= (1+lam)u_1(t) for t >= t_1m_1.
Then for every Om in O(m_1) and x in Om (Y, tau as in Section 12):
2V_0(x) >= u_Om(x)+E_xV_0(Y_tau), and Bh u_Om(x)+E_xV_0(Y_tau) <= e_0 := max_{0<=y<=1/2} [ V_0(y)+(Bh+lam)U(y)-Gam(y) ].
*Proof.* By Dynkin's formula E_xV_0(Y_tau) = V_0(x)-int G_Om(x,y)|D|V_0(y)dy <= V_0(x)+int G_Om(x,y)(lam-Lam(y))dy. So the first claim follows from V_0(x) >= int G_Om(x,y)phi(y)dy, phi := 1+lam-Lam, and phi >= 0 by (13.1). Let T: Om -> I close the gaps: Tx = x on I_c, Tx = s_c+|Om n (s_c,x)| for x > s_c, and symmetrically on the left. T preserves the measure, |Tx-Ty| <= |x-y|, and phi(x) = phi(Tx) since Lam = 0 off I_c. As in Lemma 6 (the chain functional d sum_n int prod p_d(x_{i-1}-x_i) phi(x_n) increases if x_i is replaced by Tx_i)
(13.5) int G_Om(x,y)phi(y)dy <= int G_I(Tx,y)phi(y)dy = (1+lam)U(Tx)-Gam(Tx).
For x in I_c use (13.2). Let x = s_c+t in Om, t > 0 (the left side is symmetric). Then Tx = s_c+theta, theta <= min(t,m_1), and (13.3) applies if t <= t_1m_1. If t >= t_1m_1, use phi <= 1+lam and u_Om(x) <= u_1(t): u_Om(x) <= U(Tx) <= U(s_c) by (13.5) with phi = 1, and with R := Om minus the closure of I_c: u_Om(x) = u_R(x)+E_x[u_Om at the exit from R] <= |R|/2+(1/2)P_x(exit from R into I_c) <= m_1+(1/2)(p_*(m_1/t)+m_1^2) by Lemma 8 (|I_c| >= 1/2). Now (13.4).
Second claim: Bh u_Om(x)+E_xV_0(Y_tau) <= V_0(x)+int G_Om(x,y)(Bh+lam-Lam)dy; here Bh+lam-Lam >= phi >= 0, so (13.5) holds for this function too, and V_0(x) <= V_0(Tx) because |Tx| <= |x|. QED

**Proposition 15.** Let 0 < H^- < H^+ <= 1, g^+ >= 0, G^+ := H^++g^+, gamma > 0, let V_0 satisfy (13.1)-(13.4) with some m_1 < 1/4 and Bh := 2(3/4+g^+)/(1+g^+), and suppose
(13.6) (1+g^+)lam < H^-, Omega_2(m_1;gamma)(1+G^+) < 1, e := (1+gamma)(1+g^+)e_0 < 1, e_1 := 2(1+gamma)(1+g^+)V_0(0) < 1.
Then there is eps_0 > 0, and for every N a constant C, such that A(S,Sigma) <= C e^{(1-eps_0)pi|Sigma|} for all unions Sigma of at most N intervals and all S with: |S| = 1, S in I_1 u I_2, dist(I_1,I_2) = H in [H^-,H^+], |I_1|+|I_2| = 1+g' with 0 <= g' <= g^+, max|I_k| <= 3/4+g^+.
*Proof.* Let eps > 0 be small, L = |Sigma| large, d, K' as in Section 12, f, F as before, M := log max_{k,R}|F_k|. Let Om_0 be the (2K'+3)-neighbourhood of Sigma with the gaps shorter than 1 filled, l_0 := |Om_0| <= (1+eps)L.
*Case 1: 2 max u_{Om_0} <= Omega_2(m_1;gamma)l_0.* As in the proof of Proposition 10 (frequency side, F has its spectrum in an interval of length 1+H+g' <= 1+G^+) log^+ sup|F| <= (pi/2)(1+G^+)Omega_2(m_1;gamma)l_0+C, and ||f||^2 <= 1+L sup|F|^2.
*Case 2: otherwise.* By Lemma 12 (applied to Om_0/l_0) the gaps of Om_0 between the points x_-, x_+ with mass m_1l_0 outside have total length gamma'l_0, gamma' < gamma. Let Om := Om_0 u (x_-,x_+), l := |Om| = (1+gamma')l_0. After a translation, Om/l consists of an interval (-1/2+mu,1/2-mu), mu := m_1/(1+gamma') <= m_1, and mass mu on each side; hence Om/l is in O(m_1). Put V(xi) := (1+g^+) l V_0(xi/l). Then |D|V >= -(1+g^+)lam > -H^- >= -H, and by Proposition 14 2V >= (1+g^+)u_Om+E V(Y_tau) >= 2bbar u_Om+E V(Y_tau) with 2bbar = |I_1|+|I_2|. So Proposition 13 applies: M <= (pi/2) l max{ 2(1+g^+)V_0(0), (1+g^+)e_0 }+eps L, because 2B^u_Om(xi)+E_xi V(Y_tau) <= (1+g^+) l [ Bh u_{Om/l}+E V_0 ](xi/l) <= (1+g^+) l e_0 (B^ = max|I_k|). As l <= (1+gamma)(1+eps)L, M <= (pi/2)(1-2eps_0)L for small eps. Finally ||f||^2 <= 1+4Le^{2M}. QED

**Table of supersolutions.** Each row is a choice for Proposition 15. Columns: H^- H^+ g^+ gamma m_1 t_1 C_0 | the triples s_i,r_i,lam_i (c means s_i = s_c = 1/2-m_1) | e, e_1 (rounded up). Everywhere g^+ = min(H^+,0.0155)+min(H^+,0.00061). (The triples were found by linear programming; only the inequalities matter.)
```
0.0006 0.00063 0.00124 0.00015 0.002822 4 0.00293 | 0.149,998,4.1e-05 0.199,998,2.31e-05 0.249,667,9.86e-05 0.298,446,0.000323 0.298,667,3.02e-05 0.348,446,8.28e-05 | 0.9971 0.747
0.00063 0.00067 0.00128 0.000156 0.002943 4 0.00361 | 0.149,960,4.24e-05 0.199,960,2.39e-05 0.248,643,0.000102 0.298,430,0.000345 0.298,643,2.1e-05 0.348,430,9.4e-05 | 0.9962 0.746
0.00067 0.0008 0.00141 0.000177 0.003334 4 0.00345 | 0.0993,1360,1.28e-05 0.149,913,1.51e-05 0.199,913,4.1e-05 0.248,613,9.65e-05 0.298,412,0.000395 0.348,412,0.000108 | 0.9950 0.744
0.0008 0.001 0.00161 0.000209 0.003935 1.5 0.00407 | 0.0992,1170,1.42e-05 0.149,791,2.02e-05 0.198,536,6.31e-05 0.248,536,0.000102 0.298,363,0.000445 0.347,363,0.000153 | 0.9914 0.741
0.001 0.00125 0.00186 0.000249 0.004686 8 0.00493 | 0.0991,965,2e-05 0.198,452,0.000121 0.248,310,6.64e-05 0.248,452,2.09e-05 0.297,310,0.000564 0.347,310,0.000204 | 0.9871 0.736
0.00125 0.0016 0.00221 0.000304 0.005735 1.5 0.00598 | 0.0989,797,2.34e-05 0.198,382,0.000138 0.247,264,0.000116 0.297,264,0.000613 0.346,183,0.000137 0.346,264,0.000219 | 0.9829 0.733
0.0016 0.002 0.00261 0.000552 0.006522 1.5 0.00730 | 0.0987,645,2.79e-05 0.197,316,0.000159 0.247,221,0.000137 0.296,221,0.000672 0.345,155,0.00042 0.345,221,0.000179 | 0.9774 0.726
0.002 0.0026 0.00321 0.000695 0.008207 8 0.00844 | 0.0984,533,3.25e-05 0.197,267,0.000178 0.246,189,0.000161 0.295,189,0.00071 0.344,134,0.000806 0.344,189,0.000103 | 0.9730 0.722
0.0026 0.0034 0.00401 0.000884 0.01045 1.5 0.01063 | 0.0979,426,3.28e-05 0.147,305,4.48e-05 0.196,219,0.000105 0.245,157,0.000324 0.294,157,0.000638 0.343,112,0.00144 | 0.9675 0.715
0.0034 0.0044 0.00501 0.00112 0.01323 4 0.01603 | 0.0974,339,4.58e-05 0.195,178,0.000229 0.243,129,0.000239 0.292,93.9,0.000513 0.292,129,0.000365 0.341,93.9,0.00197 | 0.9636 0.711
0.0044 0.0058 0.00641 0.00145 0.01711 4 0.01770 | 0.0966,272,5.02e-05 0.145,147,3.64e-05 0.193,108,0.000301 0.241,108,0.000316 0.29,79.1,0.000762 0.338,79.1,0.0029 | 0.9582 0.705
0.0058 0.0075 0.00811 0.00185 0.02179 8 0.02320 | 0.0956,215,6.65e-05 0.191,88.6,0.000473 0.287,65.9,0.00163 0.335,49,2.73e-05 0.335,65.9,0.00247 0.383,49,0.00107 | 0.9552 0.701
0.0075 0.01 0.01061 0.00243 0.02858 8 0.03020 | 0.0943,173,7.83e-05 0.189,73.8,0.00053 0.283,55.6,0.00176 0.33,41.9,0.00102 0.33,55.6,0.00178 0.377,41.9,0.00223 | 0.9540 0.698
0.01 0.013 0.01361 0.00312 0.03662 8 0.03820 | 0.139,103,0.000262 0.232,60.2,0.000839 0.278,46,0.000529 0.324,35.1,0.00457 0.324,304,3.74e-06 0.371,35.1,0.00365 | 0.9526 0.695
0.013 0.0165 0.01611 0.0038 0.04455 8 0.04630 | 0.0911,108,0.000129 0.228,38.7,0.00176 0.319,29.9,0.00482 0.364,23.1,0.00157 0.364,29.9,0.00449 0.364,235,8.32e-06 | 0.9516 0.693
0.0165 0.02 0.01611 0.00419 0.04911 8 0.05130 | 0.18,42.2,0.00103 0.271,33,0.00178 0.316,25.8,0.00275 0.361,20.2,0.0081 0.361,25.8,0.00255 0.361,185,1.52e-05 | 0.9465 0.688
0.02 0.024 0.01611 0.00966 0.04898 8 0.05170 | 0.226,29,0.00282 0.316,22.9,0.00597 0.361,18.1,0.00652 c,14.2,0.00277 c,18.1,0.00147 c,46.6,0.000115 | 0.9471 0.687
0.024 0.028 0.01611 0.0106 0.05361 8 0.05800 | 0.134,51,0.000487 0.179,64.1,0.000371 0.223,32.3,0.00158 0.268,25.7,0.00224 c,12.9,0.0189 c,127,1.89e-05 | 0.9534 0.693
0.028 0.032 0.01611 0.0115 0.0582 8 0.06430 | 0.0884,70,0.000522 0.133,45,0.000218 c,11.9,0.0231 c,14.9,0.00315 c,23.2,0.000459 c,109,3.04e-05 | 0.9609 0.700
0.032 0.036 0.01611 0.0174 0.06016 8 0.06550 | c,11.1,0.0277 c,13.8,0.00312 c,21.2,0.000407 c,32.6,0.000107 c,50.1,3.58e-05 c,95.4,2.46e-05 | 0.9674 0.713
0.036 0.04 0.01611 0.0133 0.06726 8 0.07240 | c,10.5,0.0279 c,12.9,0.00658 c,19.6,0.000636 c,29.8,0.000172 c,45.3,5.63e-05 c,84.8,3.74e-05 | 0.9754 0.762
0.04 0.045 0.01611 0.0144 0.07282 8 0.07900 | c,9.91,0.0287 c,12.2,0.00945 c,18.3,0.000604 c,22.4,0.000342 c,33.7,0.000172 c,76.3,6.2e-05 | 0.9852 0.802
0.045 0.05 0.01611 0.0155 0.07833 8 0.08570 | c,9.32,0.031 c,11.4,0.0113 c,16.9,0.00135 c,25.1,0.000388 c,37.4,0.000118 c,67.8,8.2e-05 | 0.9945 0.844
```
*How (13.1)-(13.4), (13.6) were checked.* All functions are explicit; V_0, U, g_s decrease in |x|, U-type and Gam-type terms are monotone, u_1(t) decreases in t. So on a grid x_0 < x_1 < ... the inequality (13.2) on [x_j,x_{j+1}] follows from V_0(x_{j+1}) >= (1+lam)U(x_j)-Gam(x_{j+1}); in the same way (13.3) (running maximum over theta, grid of 3000 points), (13.4) (V_0(s_c+t_{j+1}) >= (1+lam)u_1(t_j), geometric grid up to t = e^{16}t_1m_1, then C_0 >= (1+lam)u_1), and e_0 <= max_j [ V_0(y_j)+(Bh+lam)U(y_j)-Gam(y_{j+1}) ]. Grids: 2*10^4 points on [0,s_c], 4*10^4 on [0,1/2]. In every row all inequalities hold with slack >= 10^{-6}, (1+g^+)lam <= 0.9995 H^-, and 1-Omega_2(m_1;gamma)(1+G^+) >= 6*10^{-6}. The rounding errors are of order 10^{-12}; Omega_2 was computed with two independent programs (agreement 10^{-7}). The largest e is 0.9971 (first row), the largest e_1 is 0.844. The complete program is in the appendix. Independent test: for five sets Om in O(m_1) (two of them with several outer pieces) and four rows I solved the discretised equation (step 1/3000); the claims of Proposition 14 held, and for Om = I the value e was attained up to 10^{-4}.

## 14. Small gaps

**Proposition 16.** Let |S| = 1, S in S'' := I_1 u I_2, dist(I_1,I_2) = H > 0, |S''| = 1+g', G := g'+H, omega'' := 2 max u_{S''}. Let gamma > 0, m_1 in (0,1/8), r_0 > 0 be such that
(14.1) Omega_2(m_1;gamma)(1+G) < 1, or (8.1) holds;
(14.2) omega''(1-2m_1+gamma+2r_0)+2(1+G)m_1+p_*(m_1/r_0)+m_1^2 < 1.
Then A(S,Sigma) <= C e^{(1-eps_0)pi|Sigma|} for all unions Sigma of at most N intervals, with eps_0 > 0; eps_0 and C are uniform on compact families of (S'',gamma,m_1,r_0) on which the two inequalities are strict.
*Proof.* This is the proof of Proposition 10 with two changes: Lemma 9 is used for S'' (f = 0 off S''; omega'' instead of omega; its constant depends only on S'', so gaps of S inside I_1 or I_2 play no role), and Lemma 12 may replace Lemma 7. The spectrum of F lies in an interval of length 1+G. QED

**Range.** Let |I_1|, |I_2| >= 1/4 and g' <= 2H (so G <= 3H). *Then the hypotheses of Proposition 16 can be satisfied for every H in (0,6*10^{-4}], with a uniform margin on [H_0,6*10^{-4}] for every H_0 > 0.*
By Lemma 11 (A = 1+G; the gap of S'' has distance >= 1/4 from both ends) omega'' <= 2 max u of two intervals of lengths 3/4+g', 1/4 with gap H =: om(g',H); om increases with g' and decreases in H (Lemma 6).
*10^{-5} <= H <= 6*10^{-4}.* On the boxes [H_i,1.1H_i] I used om(2H_{i+1},H_i) and G = 3H_{i+1}, gamma in {0.15, 0.45, 0.9}*H_{i+1}, m_1 = the solution of Omega_2(m_1;gamma)(1+G) = 1-10^{-7} and the best r_0 on a grid. The left side of (14.2) increases from 0.9250 to 0.9885 (last box: om = 0.88088, gamma = 5.4*10^{-4}, m_1 = 0.00224, r_0 = 0.0387). [With (8.1) instead of the sharp structure lemma one gets values between 0.934 and 0.967 for H <= 10^{-4}, but > 1 for H > 2.3*10^{-4}.]
*0 < H < 10^{-5}.* Put lam_H := arcosh(A/H)+(A/H)arcsin(H/A), A = 1+G; lam_H >= 13.2. As in Lemma 7, with u_I >= 3^{1/2}/4 on the gap E (I = (0,A)), u_{S''} <= u_I-kap int_E G_I(.,y)dy, kap := pi 3^{1/2}/(4H lam_H). For x at distance zA from the centre and y in E, G_I(x,y) >= (2/pi)artanh( ((1-2z)/(3(1+2z)))^{1/2} )-O(G) >= 0.4192-1.1027z-O(G) (tangent at z = 0; that the tangent lies below the function on [0,1/2] was checked numerically). So
omega'' <= max_z ( 1-2z^2-(2.7207/lam_H)(0.4192-1.1027z) )+O(G) <= 1-1.1405/lam_H+1.126/lam_H^2+O(G) <= 1-1.05/lam_H.
Take gamma := H, m_1 := 0.3 lam_H(H+G), r_0 := (1-omega'')/8 >= 0.131/lam_H. Then (8.1) holds as in Section 9, and the left side of (14.2) is <= 1-(3/4)(1-omega'')+H+2.2m_1+m_1^2+p_*(m_1/r_0), where (3/4)(1-omega'') >= 0.787/lam_H and lam_H times the remaining positive terms is <= 0.08 at H = 10^{-5} (m_1 <= 1.6*10^{-4}, m_1/r_0 <= 0.0162, p_* <= 0.0053) and decreases with H. So (14.2) holds. QED

## 15. Claim 18: PROVED (level 1)

Let |S| = 1 (scaling), every component of S of length >= 1/4, q <= 4 components; let eta in (0,1]. q = 1 is (One). Let q >= 2, let H be the largest gap, and I_1, I_2 the convex hulls of the parts of S to the left and to the right of this gap; g' := sum of the other gaps, G = H+g'. Then |I_1|+|I_2| = 1+g', 1/4 <= |I_k| <= 3/4+g', g' <= (q-2)H <= 2H.
**Reduction.** By (Red_q) (b = 1) for every eta' > 0 there is a union Sigma* of at most N(eta',q) intervals with |Sigma*| <= (1+eta')|Sigma| and C(S,Sigma) <= C e^{eta'|Sigma|}C(S,Sigma*). So it suffices to show, for unions Sigma of at most N intervals, C(S,Sigma) <= C e^{(1+eps)pi|Sigma|} with C = C(eps,N,eta) (eps, eta' small multiples of eta). By C <= 2A I may use the estimates of A(S,Sigma).

*(0) G <= eta/8.* S lies in an interval of length 1+eta/8: (One). From now on G > eta/8, so H >= eta/24.
*(1) eta/24 <= H <= 6*10^{-4}.* Proposition 16 and the range in Section 14 (compact family of S''): exponent (1-eps_0)pi.
*(2) q = 4 and all gaps >= 0.00061.* All lengths are 1/4. Proposition 5 with B = 1/4, h = 0.00061: kappa(1/4,0.00061) = 0.9988 pi. Exponent (1+eps)pi.
*(3) q = 3, both gaps >= 0.0155.* Proposition 11 with r = 3, h = 0.0155: B^ <= 1/2 and bbar = half the sum of two of the lengths <= 3/8. With K(b,h) := kappa(b,h)/pi the exponent is pi e, e = B^-bbar+K(bbar,h); K(b,h)-b increases in b (dK/db = (2/pi)( log cot x+2x/sin 2x ) with x = pi h/(4(b+h)), which is > 1 for x < 0.5), so e <= 1/8+K(3/8,0.0155) = 0.98711.
*(4) q = 4, smallest gap h_3 < 0.00061, the two others >= 0.0155.* Proposition 11 with the r = 3 blocks obtained by joining the two components next to the smallest gap: B^ = 1/2+h_3, bbar = (3/4+h_3)/2, e <= 0.50061-0.375305+K(0.375305,0.0155) = 0.98828.
*(5) All other cases with H >= 6*10^{-4}.* For q = 2, g' = 0. For q = 3 the second gap is < 0.0155 (and <= H). For q = 4 the smallest gap is < 0.00061 and the second largest < 0.0155. In all cases g' <= min(H,0.0155)+min(H,0.00061) <= 0.01611.
 (5a) *6*10^{-4} <= H <= 0.05.* H lies in one of the intervals [H^-,H^+] of the table in Section 13, g' <= g^+, |I_k| <= 3/4+g^+: Proposition 15, exponent (1-eps_0)pi.
 (5b) *H >= 0.05.* Proposition 12 with h = 0.05, bbar = (1+g')/2 <= 0.508055, B^-bbar/2 <= 1/2+(3/4)g' <= 0.51209: K(bbar,0.05) <= 0.94230 and B^-bbar/2+K(bbar,0.05)/2 <= 0.98324. Exponent (1+eps)*0.98324 pi.
Cases (0)-(5) exhaust everything, there are finitely many of them, and in each of them the constant depends only on eps, N, eta. Hence C(S,Sigma) <= C_eta e^{(pi+eta)|S||Sigma|} for every Sigma of finite measure. Since C(S,Sigma) = C(Sigma,S), S and Sigma may be exchanged. QED

## 16. Remarks

*What is quoted.* From the input: (N), (One), (Red_q), (BLL). Standard facts: Riesz rearrangement inequality, Bernstein's inequality, Jensen, Phragmen-Lindeloef/maximum principle for harmonic measure, the identification of the Cauchy process with the trace of planar Brownian motion, continuity of max u_Om in the end points as long as the gaps stay positive.

*What is numerical (own programs, explicit functions, double precision, no interval arithmetic).*
- Claims 16, 17: the values k(0.0731), k(0.0123), k(0.0025); the values of the left side of (8.2) for q = 3,4,5,6 and 10^{-5} <= h < t_q/q (margin >= 0.06).
- Claim 18: the table in Section 13 (final values e <= 0.9971; the inequalities (13.2)-(13.4) hold with slack >= 10^{-6} after the monotonicity argument, which is large compared with rounding errors), the boxes in Section 14 (values <= 0.9885), and the four numbers K(1/4,0.00061) = 0.99870, 0.98711, 0.98828, 0.98324 in Section 15.
Everything else is proved in the text. No step is heuristic.

*Structure of the proof of Claim 18.* The value pi|S| for the exponent is reached only for G -> 0; for G >= eta/8 the proof gives an exponent (1-eps_0)pi with eps_0(eta) > 0, except in case (2), where the margin is 0.0013 (it could be increased by the method of cases (3)-(5)). Three mechanisms are used: small gaps (H <= 6*10^{-4}): Sigma nearly an interval or a gain on the frequency side; medium gaps (up to 0.05): Proposition 13, where the identity |F_1|^2-|F_2|^2 and the determinants F_1(xi)F_2(xi+s)-F_1(xi+s)F_2(xi) give the factor 1/2 at every exit from Sigma; large gaps or several medium gaps: the averaged obstacle bound (Propositions 11, 12).

*Consistency tests (not part of the proof).* (1) For g' = 0 and max|I_k| = 0.5, 0.55,..., 0.75 the exponent given by Propositions 13, 14 with the table was compared with 2 max u_S, the true exponent for Sigma = interval: it is larger in all rows; for two equal blocks and H = 0.0006 the difference is only 0.0023. (2) Direct computation of 1-||P_SP_Sigma||^2 for S = two equal blocks (H = 0.05, 0.02, 0.0075) and several Sigma with |Sigma| <= 14: no contradiction.

*Not used, not checked.* I have not looked at any other text on this subject. The programs were checked by independent recomputation only where this is stated.

## Appendix: verification program (Python, numpy)

Input: a file with the rows of the table in Section 13. Output: for each row (all inequalities true?, e, e_1), then the boxes of Section 14 and the numbers of Section 15. Running time a few seconds.
```python
import numpy as np, math, sys
from numpy import sqrt, log, pi
def Lg(a,x,s):
    with np.errstate(all='ignore'): return log(np.abs((a*a-x*s+sqrt(np.maximum((a*a-x*x)*(a*a-s*s),0)))/(a*(x-s))))
def IG(a,x,s):          # int_{-s}^{s} G_{(-a,a)}(x,y)dy
    p=(s-x)*np.where(np.abs(s-x)<1e-14,0,np.nan_to_num(Lg(a,x,s),posinf=0)); q=(s+x)*np.nan_to_num(Lg(a,x,-s),posinf=0)
    return (p+q+2*sqrt(np.maximum(a*a-x*x,0))*np.arcsin(min(s/a,1.)))/pi
def w(s,r,x):           # w_{s,r}
    a=s/math.sin(pi/(2*r)); y=np.where(x<a,x,0); return np.where(x<a,r*IG(a,y,s)-sqrt(np.maximum(a*a-y*y,0)),0)
GL=np.polynomial.legendre.leggauss(400)
def Om2(m,g,n=4000):    # Omega_2(m;g): u' = (x^2+al x+be)/sqrt|prod(x-e_i)|, int u' = 0 over each interval
    e=[0,1-m,1-m+g,1+g]; al=-sum(e)/2; t=np.cos(pi*(np.arange(n)+.5)/n); y=(e[2]+e[3])/2+(e[3]-e[2])/2*t
    k=1/sqrt((y-e[0])*(y-e[1])); be=-np.sum((y*y+al*y)*k)/np.sum(k); z=-al/2-sqrt(al*al/4-be)
    f=0; c=1-np.concatenate([[1],np.logspace(-.3,-9,40),[0]])
    for a,b in zip(c[:-1],c[1:]):
        x=z*((a+b)/2+(b-a)/2*GL[0])**2; f+=np.sum(GL[1]*(b-a)*(x*x+al*x+be)/sqrt((e[1]-x)*(e[2]-x)*(e[3]-x))*sqrt(z))
    return 2*abs(f)
ps=lambda u: .2123*u+5.79*u**2+7.95*u**2.5+1.45*u**3
U=lambda x: sqrt(np.maximum(.25-x*x,0))
def check(line,n=20000):
    A,B=line.split('|')[:2]; Hm,Hp,g,gam,m,t1,C0=map(float,A.split()); sc=.5-m
    T=[(sc if p.split(',')[0]=='c' else float(p.split(',')[0]),)+tuple(map(float,p.split(',')[1:])) for p in B.split()]
    lam=sum(t[2] for t in T); Bh=2*(.75+g)/(1+g)
    V=lambda x: C0+sum(l*w(s,r,x) for s,r,l in T)
    Ga=lambda x: sum(l*r*IG(.5,x,s) for s,r,l in T)
    ok=[(1+g)*lam<=.9995*Hm, sum(l*(r-1) for s,r,l in T)<=1, max(t[0] for t in T)<=sc, Om2(m,gam)*(1+Hp+g)<1]
    u1=lambda t: np.minimum(U(sc),m+.5*(ps(m/t)+m*m))
    x=np.linspace(0,sc,n); d=[np.max((1+lam)*U(x[:-1])-Ga(x[1:])-V(x[1:]))]                    # (13.2)
    th=np.linspace(0,m,3001); q=np.minimum(sc+th,.5-1e-15); P=np.maximum.accumulate((1+lam)*U(q[:-1])-Ga(q[1:]))
    d+=[np.max(P-V(sc+th[1:])), P[-1]-V(np.array([sc+t1*m]))[0]]                               # (13.3)
    t=t1*m*np.exp(np.linspace(0,16,8001)); d+=[np.max((1+lam)*u1(t[:-1])-V(sc+t[1:])), (1+lam)*u1(t[-1])-C0]  # (13.4)
    x=np.append(np.linspace(0,.5,2*n)[:-1],.5-1e-15); e0=np.max(V(x[:-1])+(Bh+lam)*U(x[:-1])-Ga(x[1:]))
    return all(ok) and max(d)<=0, (1+gam)*(1+g)*e0, 2*(1+gam)*(1+g)*V(np.array([0.]))[0]
def small(a,b):         # Section 14, box a <= H <= b
    g=2*b; G=3*b; om=(1+g)*Om2(.25/(1+g),a/(1+g)); best=9
    for f in (.05,.15,.3):
        lo,hi=.9*G,.12
        for _ in range(45):
            m=(lo+hi)/2; lo,hi=(m,hi) if Om2(m,f*G)*(1+G)>=1-1e-7 else (lo,m)
        r=np.exp(np.linspace(log(.002),log(.2),200)); best=min(best,np.min(om*(1-2*hi+f*G+2*r)+2*(1+G)*hi+ps(hi/r)+hi*hi))
    return best
K=lambda b,h: 2*(b+h)/pi*log(1/math.tan(pi*h/(4*(b+h))))
for line in open(sys.argv[1]): print(line.split()[:2],check(line))      # argv[1] = file with the table
a=1e-5
while a<6e-4*(1-1e-9): b=min(1.1*a,6e-4); print(a,b,small(a,b)); a=b
print(K(.25,.00061), .125+K(.375,.0155), .50061-.375305+K(.375305,.0155), K(.508055,.05), .51209+K(.508055,.05)/2)
```
