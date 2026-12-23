Curated by Paata Ivanisvili

# Blind reconstruction F2 of the statements F1-F5 (N183, every shock profile for hard spheres)

Second blind reader, 22 December 2026. Statements: `blind_statements_F.md`, md5 155e0d97f6aedf95437cec119e8be710. The sheet N183, the paper and the other files of the target were not opened, now or before. The hints were not opened. The approach was fixed in writing at 16:43 PT.

## Verdict
| Claim | Verdict | Level | Remarks |
|---|---|---|---|
| F1 (moments) | VALID | 1 | complete proof, Section 2; int D < infinity and the first half of (H4) are not used |
| F2 (Gaussian bound) | VALID | 1 | complete proof, Section 3 |
| F3 (collision frequency) | VALID | 1 | complete proof, Section 4 |
| F4 (density) | VALID | 1 | complete proof, Section 5; the bound of rho depends only on (j,P,E), C_2 and int D |
| F5 (constants) | VALID | 1 | Section 6; uses (K) for the entropy inequality |

## 1. Conventions
Units a = P = j = 1. C, c > 0 depend only on C_2 (>= 1, see below), C_s also on s; other dependences are written out. m_s = int |v|^s f dv. (H1) is understood with int |xi||v|^2f dv < infinity for a.e. x. "Every x": f(.,v) is the continuous representative for a.e. v; then m_2 <= C_2 for every x by Fatou.
**1.1.** From int xi f = int xi^2 f = 1: **rho >= 1** for a.e. x (Cauchy-Schwarz) and 1 <= m_2 <= C_2; m_1 <= (C_2rho)^{1/2}. M_+-: rho = 1/u, T = u(1-u) <= 1/4, E = u^2+5T = 5u-4u^2; u_- in (5/8,1), u_+ = 5/4-u_- in (1/4,5/8). So E in (1,25/16), E-1 = (4u-1)(1-u) > 0, and all moments of M_+- are bounded by absolute constants.
**1.2 Mild formula.** nu(x,v) = int |v-v_*| f_* dv_* <= |v|rho+m_1 is in L^1_loc(dx). So for a.e. v with xi > 0 and all y < x
(1.1) f(x,v) = f(y,v)exp(-int_y^x nu/xi) + int_y^x exp(-int_z^x nu/xi) Q^+(z,v) dz/xi, and correspondingly for xi < 0 with y > x.
Moreover nu >= |v|rho-m_1 >= rho|v|/2 for **|v| >= K_0 := 2C_2^{1/2}**.
**1.3 Collisions.** Write E_* = |v|^2+|v_*|^2. (i) xi' = (xi+xi_*)/2+|v-v_*|sigma_1/2 is uniformly distributed on an interval of length |v-v_*|, and |xi'| <= |v'| <= E_*^{1/2}. (ii) |v'|^2 = E_*(1+omega t)/2, |v_*'|^2 = E_*(1-omega t)/2 with t uniform on [-1,1], omega = |v+v_*||v-v_*|/E_* <= 1.
So for convex Psi: avg_sigma[Psi(|v'|^2)+Psi(|v_*'|^2)] <= 2 int_0^1 Psi(E_*r) dr (the average increases with omega).
**1.4 Moment equations.** If int_I int int f f_*|v-v_*|(|g(v)|+avg_sigma|g(v')|) dv dv_* dx is finite for bounded I and int |xi g|f dv is finite for one x, then int xi g f dv is finite for every x and locally absolutely continuous with derivative (1/2) int int f f_*|v-v_*| avg[g'+g_*'-g-g_*] dv dv_* (integrate the equation over v, Tonelli).

## 2. F1
**2.1 The energy flux above the level R.** For R > 0 let a_R(x) = int_{|v|^2>R} |v| f dv <= C_2R^{-1/2} and
G(R,x) = E - int xi min(|v|^2,R) f dv.
By (H1) G(R,x) = int xi(|v|^2-R)_+ f dv for a.e. x, |G(R,x)| <= E+C_2R^{1/2}, and |G(R,x)-G(R',x)| <= int_R^{R'} a_r(x) dr for R < R' (because min(|v|^2,R')-min(|v|^2,R) = int_R^{R'} 1_{|v|^2>r} dr).
**Lemma 1.** For R >= 2C_2: G(R,.) is locally absolutely continuous and d/dx G(R,x) <= -(R/32) rho a_{2R} + 2C_2 a_{R/2} for a.e. x.
*Proof.* g = min(|v|^2,R) satisfies 1.4: for |v| >= |v_*| one has |v-v_*|(g+g_*+avg(g'+g_*')) <= 2|v|*4min(2|v|^2,R) <= C R^{1/2}|v|^2, so the integral is <= C R^{1/2} rho C_2, in L^1_loc. By conservation of energy the derivative of G is int int_{|v|>=|v_*|} f f_*|v-v_*| B dv dv_*, B = avg[phi'+phi_*'-phi-phi_*], phi = (|v|^2-R)_+.
Put a = |v|^2 >= b = |v_*|^2. If a+b <= R, then B = 0. Otherwise by 1.3 (ii) avg[phi'+phi_*'] <= (a+b-R)^2/(a+b).
 If b >= R: B <= R^2/(a+b) <= b. If b < R <= a, s = a-R: B <= (s+b)^2/(a+b)-s = (b(s+b)-sR)/(a+b) <= b-sR/(a+b), and for a >= 2R this is <= b-R/4. If a < R < a+b: B <= (a+b-R)^2/R <= b, and a >= R/2.
So B <= |v_*|^2 1_{a>=R/2} - (R/4)1_{a>=2R, b<R}. The first term contributes at most int int 2|v||v_*|^2 1_{a>=R/2} f f_* <= 2C_2a_{R/2}. In the second |v-v_*| >= |v|(1-2^{-1/2}) >= |v|/4 and int_{b<R} f_* >= rho-C_2/R >= rho/2, so it contributes at most -(R/4)(1/4)(rho/2)a_{2R}. []

**2.2 Integrated bounds.** For an interval J let A_R(J) = int_J rho a_R dx and Gamma(R) = sup_x|G(R,x)|. Lemma 1 gives
(2.1) (R/32)A_{2R}(J) <= 2Gamma(R)+2C_2 int_J a_{R/2} dx.
With R = 2C_2: A_{4C_2}(J) <= C(1+|J|). For larger R use int_J a_{R/2} <= A_{R/2}(J) (rho >= 1) and iterate: if Gamma(r) <= C r^{-kappa} for r >= 1 (kappa >= -1/2), then for every N
(2.2) A_R(J) <= C_{N,kappa}[R^{-1-kappa}+R^{-N}(1+|J|)], R >= 4C_2.
**Lemma 2.** For every N: Gamma(R) <= C_NR^{-N} for R >= 1. Hence A_R(J) <= C_NR^{-N}(1+|J|) and
(2.3) int_J rho int_{|v|>=K_0} |v|^s f dv dx <= C_s(1+|J|) for every interval J and s >= 1.
*Proof.* Gamma(R) <= CR^{1/2}. We show: Gamma(r) <= Cr^{-kappa}, kappa >= -1/2, implies Gamma(R) <= C'R^{-1-kappa}. Fix N >= kappa+5, R_1 >= 4C_2 large, x_0 real, and let g = G(R_1,x_0) > 0. Put R_n = 4^{n-1}R_1, T_n = R_n^2, I_n = [x_0-T_n,x_0], m_n = average of G(R_n,.) over I_n. By Lemma 1
(2.4) G(R,x') >= G(R,x)-2C_2 int_{x'}^x a_{R/2} for x' < x.
So m_1 >= g-l_0, and for x' in I_{n+1} \ I_n we get G(R_n,x') >= m_n-l_n (average (2.4) over x in I_n), where l_n = 2C_2 int_{I_{n+1}} a_{R_n/2} <= CR_n^{-1-kappa} by (2.2) (T_{n+1} = 16R_n^2, N >= kappa+5); l_0 is of the same kind. So the average of G(R_n,.) over I_{n+1} is >= m_n-l_n.
Moreover the average over I_{n+1} of |G(R_{n+1},.)-G(R_n,.)| is at most T_{n+1}^{-1} int_{R_n}^{R_{n+1}} A_r(I_{n+1}) dr <= CR_n^{-1-kappa}. Hence m_{n+1} >= m_n-CR_n^{-1-kappa}, and m_n >= g-CR_1^{-1-kappa} for all n. In the same way the average over I_n of |G(R_n,.)-G(R_1,.)| is at most
T_n^{-1} int_{R_1}^{R_n} A_r(I_n) dr <= CR_n^{-3/2}+CR_1^{1-N}. So the average of G(R_1,.) over I_n is >= g-CR_1^{-1-kappa}-CR_n^{-3/2}.
Let n -> infinity. |xi|min(|v|^2,R_1) <= R_1|v|, and int |v| 1_{|v|>L} (f+M_-) <= C/L; so by (H4) G(R_1,x) -> G_-(R_1) := E-int xi min(|v|^2,R_1)M_- in measure on unit intervals as x -> -infinity, and the averages over I_n converge to G_-(R_1) = int xi(|v|^2-R_1)_+M_- <= C_NR_1^{-N} (E = int xi|v|^2M_-). So g <= CR_1^{-1-kappa}. If G(R_1,x_0) = -g < 0, use the intervals [x_0,x_0+T_n] and M_+ in the same way.
Start with kappa = -1/2 and iterate. (2.3): write |v|^{s-1} on {|v|^2 > 4C_2} as (4C_2)^{(s-1)/2}+int_{4C_2}^{|v|^2} ((s-1)/2) r^{(s-3)/2} dr. []

**2.3 Every x.** *Kernel lemma.* Let h_t(c) = c^{-1}e^{-t/(2c)} for 0 < c <= 1, h_t(c) = 0 for c <= 0, 0 < t < 1, K(t) = 1+log(1/t). If Phi(r)/r is nonnegative and nondecreasing, then
(2.5) |v-v_*| avg_sigma[ Phi(|v'|)|v'|^{-1}h_t(xi'/|v'|) ] <= C Phi(E_*^{1/2})K(t).
Indeed h_t <= 2^{k+1}e^{-t2^k/2} for 2^{-k-1} < c <= 2^{-k}, and by 1.3 (i) the probability of 0 < xi' <= 2^{-k}|v'| is at most 2^{-k}E_*^{1/2}/|v-v_*|; so the left side is at most Phi(E_*^{1/2}) sum_{k>=0} 2e^{-t2^k/2}.
Let s >= 2, y_s(x) = int_{|v|>=K_0} |v|^sf(x,v) dv, tau(z,x) = |int_z^x rho|. In (1.1) use nu >= rho|v|/2 for |v| >= K_0, multiply by |v|^s, integrate over |v| >= K_0, and average over the starting points y with tau(y,x) < 1 with the weight rho dy. By (2.5) with Phi(r) = r^s and E_*^{s/2} <= C_s(|v|^s+|v_*|^s), for **every** x
(2.6) y_s(x) <= int_{tau(y,x)<1} rho y_s dy + C_s int_{tau(z,x)<1} K(tau(z,x)) (y_s(z)+C_s) rho(z) dz.
The interval {tau(.,x) < 1} has length <= 2, so by (2.3) the first integral is <= C_s. In the variable tau (d tau = rho dx) (2.6) reads Y <= C_s+C_sK*Y with sup over unit intervals of int Y d tau <= C_s. As K is in L^2(0,1), Young's inequality gives first a uniform bound in L^2 of unit intervals and then Y <= C_s everywhere. Finally int_{|v|<K_0} |v|^sf <= K_0^{s-2}C_2. **This proves F1.**

## 3. F2
Let 0 < c <= 1, N >= 2, phi_N(r) = sum_{n=1}^N c^nr^{2n}/n!, S_N(x) = int phi_N(|v|)f dv = sum_{n=1}^N c^nm_{2n}/n!, I_N = sum_{n=1}^N c^nm_{2n+1}/n!, J_N = sum_{n=2}^N (c^n/n!) int xi|v|^{2n}f dv. For fixed N these are bounded functions of x by F1.
**Lemma 3.** There is C_* (depending only on C_2) such that sup_x S_N(.;c) <= 1/8 implies sup_x S_N(.;c) <= C_*c.
*Proof.* By 1.3 (ii) avg[|v'|^{2n}+|v_*'|^{2n}] <= g_nE_*^n, g_n = 2/(n+1) <= 2/3 for n >= 2, and E_*^n = |v|^{2n}+|v_*|^{2n}+sum_{k=1}^{n-1} binom(n,k)|v|^{2k}|v_*|^{2(n-k)}. (1.4 applies: all moments are bounded and rho is in L^1_loc.) So
d/dx int xi|v|^{2n}f <= -(1/3) int nu|v|^{2n}f dv + g_n sum_{k=1}^{n-1} binom(n,k)m_{2k+1}m_{2(n-k)}
(use |v-v_*| <= |v|+|v_*| and the symmetry k <-> n-k). Here int nu|v|^{2n}f >= (rho/2) int_{|v|>=K_0}|v|^{2n+1}f >= (rho/2)(m_{2n+1}-K_0^{2n-1}C_2). Multiply by c^n/n! and sum over 2 <= n <= N; the double sum is at most (2/3)I_NS_N. As m_3 <= C and rho >= 1,
(3.1) J_N' <= -(rho/6)I_N+Cc rho+(2/3)I_NS_N <= -(rho/12)I_N+Cc rho.
|J_N| <= I_N; so dJ_N/dtau <= -|J_N|/12+Cc. J_N is bounded on the line and tau runs over the whole line, so |J_N| <= 12Cc (if J_N > 12Cc at one point, it grows exponentially to the left; if J_N < -12Cc, then to the right). Integrating (3.1) over intervals of tau-length 1 gives int I_N dtau <= Cc on each of them.
Let Y(x) = int_{|v|>=K_0} phi_N f dv <= I_N; S_N <= Y+Cc. Apply 2.3 with Phi = phi_N: phi_N(r)/r is nondecreasing, and phi_N(E_*^{1/2}) = sum_{n<=N} sum_{k+l=n} (c|v|^2)^k(c|v_*|^2)^l/(k!l!) <= phi_N(|v|)+phi_N(|v_*|)+phi_N(|v|)phi_N(|v_*|), so int int f f_* phi_N(E_*^{1/2}) <= 2rho S_N+S_N^2 <= 3rho S_N.
This gives Y <= Cc+C K*Y in the variable tau, and int Y dtau <= Cc on unit intervals. As before (L^1 -> L^2 -> L^infinity) Y <= Cc, so S_N <= C_*c. []
Let c_0 = min(1,1/(16C_*)). For fixed N the function c -> sup_xS_N(.;c) is continuous, nondecreasing and 0 at c = 0. If it exceeded 1/8 at c_0, it would be equal to 1/8 at some c_1 < c_0, but then it is <= C_*c_1 <= 1/16. So sup_x S_N(.;c_0) <= C_*c_0 for all N, and N -> infinity gives int(e^{c_0|v|^2}-1)f dv <= C for every x. **This proves F2.** (The factor j^2/P is the scaling factor of int f dv.)

## 4. F3
**For a.e. x and every v: nu(x,v) >= c_E(1+|v|), c_E > 0 depending only on E and C_2.** For |v| >= K_0, nu >= |v|/2. Let |v| <= K_0 and eps = nu(x,v) <= 1. Since int v_*f_* = (1,0,0) (symmetry), |rho v-(1,0,0)| <= eps; so |v_perp| <= eps, |rho xi-1| <= eps. By Cauchy-Schwarz and F1, for a function q with |q(v)-q(v_*)| <= C|v-v_*|(1+|v|+|v_*|)^2:
|int q(v_*)f_*-rho q(v)| <= C eps^{1/2}(int|v-v_*|(1+|v|+|v_*|)^4f_*)^{1/2} <= C eps^{1/2}; here int|v-v_*|(1+|v|+|v_*|)^4 f_* <= C int |v-v_*|(1+|v_*|^4) f_* <= C(eps+m_4+m_5).
With q = xi^2: |1-rho xi^2| <= Ceps^{1/2}, so |xi-1| <= Ceps^{1/2}. With q = xi|v|^2: |E-rho xi|v|^2| <= Ceps^{1/2}, so |E-1| <= Ceps^{1/2}. By 1.1 E-1 > 0; hence eps >= c(E-1)^2. **This proves F3.** (What is used is Ej > P^2, that is T_- > 0. The constant obtained tends to 0 in the hypersonic limit T_- -> 0.)

## 5. F4
From now on c_E, C_E > 0 depend on E and C_2 only. nu >= c_E (F3).
**5.1 Dense states cost entropy. Lemma 4.** There are K_1, c_D > 0 (depending only on C_2) with D(f(x,.)) >= c_D rho(x) log rho(x) for a.e. x with rho(x) >= K_1.
*Proof.* Let r_0 = 1/(2C_2). As E >= 1, int_{|v|>=r_0}|v|^3f >= E-r_0C_2 >= 1/2, so by Cauchy-Schwarz int_{|v|>=r_0}|v|f >= 1/(4C_5) =: 4c_1. Let A be the set of the (v,v_*,sigma) with |v| >= r_0, |v_*| <= r_0/4, |v'| >= r_0/4, |v_*'| >= r_0/4. For |v| >= r_0 >= 4|v_*| we have |v-v_*| >= 3|v|/4 and omega >= 9/17 in 1.3 (ii), so
P(|v'| < r_0/4) <= (r_0^2/16)/(omega E_*) <= 17/144 < 1/8; the same for v_*'. So X := int_A |v-v_*|f f_* >= (9/16)*4c_1*(rho-16C_2/r_0^2) >= c_1rho for rho >= K_1. By the change of variables (v,v_*,sigma) -> (v',v_*',.)
Y := int_A |v-v_*|f'f_*' <= int int_{|w|,|w_*|>=r_0/4}(|w|+|w_*|)f(w)f(w_*) <= C. The function (p-q)log(p/q) is convex and homogeneous of degree 1, so by Jensen D >= (1/4)int_A |v-v_*|(f f_*-f'f_*')log(f f_*/f'f_*') >= (1/4)(X-Y)log(X/Y) >= c_D rho log rho if K_1 is large. []
So with (H3) (5.1) int_{rho>=K_1} rho log rho dx <= Delta := c_D^{-1} int D dx < infinity.

**5.2 rho is locally bounded.** Average (1.1) over y in (x-1,x), use nu >= c_E and integrate over {xi > 0}. By 1.3 (i), |v-v_*|avg_sigma[xi'^{-1}e^{-ct/xi'}1_{xi'>0}] <= int_0^{E_*^{1/2}} r^{-1}e^{-ct/r} dr <= C_E(1+log(1/t)+E_*), 0 < t < 1. The same for xi < 0. So for every x
(5.2) rho(x) <= C_E int_{|z-x|<1} [rho(z)+(1+log(1/|x-z|))rho(z)^2] dz.
rho^2 is in L^1_loc, so (Young) rho is in L^4_loc, rho^2 in L^2_loc, and rho is in L^infinity_loc.

**5.3 Uniform bound. Proposition 5.** rho <= K_2, where K_2 depends only on E, C_2 and Delta.
*Proof.* Let g(x) = rho(x)^{-1} int int f f_*|v-v_*| dv dv_*. From |v_1-v_2| <= |v_1-v|+|v-v_2|: nu(x,v) >= g(x)/2 for all v; and c_E <= g <= 2m_1 <= 2(C_2rho)^{1/2}. Fix x_0, I = (x_0-1,x_0+1), d(x) = 1-|x-x_0|, Phi = sup_I d rho < infinity (5.2), and x_1 in I with d(x_1)rho(x_1) >= Phi/2; rho_1 = rho(x_1). For |x-x_1| <= d(x_1)/2: rho(x) <= 4rho_1.
Let 0 < s <= d(x_1)/2. Average (1.1) over y in (x_1-s,x_1), with nu >= g/2, and integrate over xi > 0. For z = x_1-t put G(t) = int_z^{x_1} g. The gain term at z gives at most int int f f_* b dv dv_*, b = int_{I'} r^{-1}e^{-G(t)/(2r)} dr, I' = positive part of the interval of length |v-v_*| =: l with centre (xi+xi_*)/2 =: m. If |m| >= l, then b <= log 3; if |m| < l, then b <= int_0^{3l/2} <= 1+log_+(3l/G). So b <= C(1+log_+(l/G)).
With lbar = g/rho (the mean of l with respect to f f_*/rho^2) log_+(l/G) <= l/lbar+log_+(lbar/G), so int int f f_* b <= C rho^2(1+log_+(g/(rho G))). As q -> q^2(1+log_+(A/q)) is increasing and rho <= 4rho_1:
(5.3) int_{xi>0} f(x_1,v) dv <= s^{-1} int_{x_1-s}^{x_1} rho + C rho_1^2 int_0^s (1+log_+(G'(t)/(rho_1G(t)))) dt.
On (2^{-i-1}s,2^{-i}s] the mean of log_+(G'/(rho_1G)) is by Jensen at most log(1+(2^{i+1}/(s rho_1)) log(G(2^{-i}s)/G(2^{-i-1}s))), and G(2^{-i}s)/G(2^{-i-1}s) <= C_Erho_1^{1/2} because c_E <= g <= C rho_1^{1/2} there. With s = q/rho_1, 0 < q <= 1, the last term of (5.3) is at most C_E rho_1 q (1+log(1/q)+log(1+log rho_1)). (Sum over i of 2^{-i-1}(i+1) is finite.)
By (5.1) int_{x_1-s}^{x_1} rho <= s rho_1^{1/2}+2Delta/log rho_1 if rho_1^{1/2} >= K_1. The same for xi < 0. So
(5.4) rho_1 <= 2rho_1^{1/2}+4Delta rho_1/(q log rho_1)+C_E rho_1 q(1+log(1/q)+log(1+log rho_1)).
Take q = q_E/log(2+log rho_1) with a small constant q_E: the last term is <= rho_1/4 for rho_1 large, and the second one is C rho_1 log(2+log rho_1)/log rho_1 -> small. So (5.4) is false for rho_1 > K_3(E,C_2,Delta). Hence either rho_1 <= K_3, or s = q/rho_1 > d(x_1)/2; in both cases Phi <= 2d(x_1)rho_1 <= 2K_3+4, and rho(x_0) <= Phi. []

**5.4 Marginals.** In (1.1) let y -> -infinity along points with f(y,.) -> M_- a.e. (they exist by (H4)); as nu >= c_E the first term tends to 0 for a.e. v. By 1.3 (i), int_{R^2} Q^+(z,xi,v_perp) dv_perp = int int f f_* 1{|xi-(xi_1+xi_2)/2| <= |v-v_*|/2} <= rho(z)^2 for a.e. xi. So
int f(x,xi,v_perp) dv_perp <= K_2^2 int_0^infinity e^{-c_Et/xi} dt/xi = K_2^2/c_E =: R for a.e. xi > 0 and all x, and in the same way for xi < 0.
**5.5 Continuity.** Let h = |x-x'| <= 1. On {|xi| >= h^{1/2}} the equation gives int|f(x,.)-f(x',.)| <= h^{-1/2} int_x^{x'} int(Q^++nu f) dv dz <= 4K_2(C_2K_2)^{1/2}h^{1/2}, and on {|xi| < h^{1/2}} both functions have integral <= 2h^{1/2}R.
**5.6 Convergence.** By (H4) and 5.5 ||f(x,.)-M_+-||_{L^1} -> 0 as x -> +-infinity: for given eps every x with |x| large is at distance <= eps from a point with ||f-M_+-|| <= eps. By F2 int_{|v|>L} e^{b|v|^2}f <= Ce^{-(c_0-b)L^2}, and by Fatou the same holds for M_+-. So int e^{b|v|^2}|f-M_+-| dv <= e^{bL^2}||f-M_+-||_{L^1}+Ce^{-(c_0-b)L^2}: let x -> +-infinity, then L -> infinity. **This proves F4.**

## 6. F5
R and C' depend only on K_2, E, C_2; K_2 depends on E, C_2 and int D. So it is enough to show **int_R D dx <= DH := int xi M_-log M_- - int xi M_+log M_+**, a function of (j,P,E).
By F1-F4 and (K) f is smooth, f <= C_fe^{-b|v|^2}, and f -> M_+- with Gaussian weight. For 0 < delta < 1 let w = e^{-|v|^2}, g = f+delta w; so w'w_*' = w w_*, and |log g| <= C_f+log(1/delta)+|v|^2. H_delta(x) = int xi(g log g-f) dv has the derivative
int Q(f,f)log g dv = -D_delta+e_delta, D_delta = (1/4) int int int |v-v_*|(g'g_*'-g g_*)log(g'g_*'/(g g_*)) >= 0, e_delta = (delta/4) int int int |v-v_*|(f'w_*'+w'f_*'-f w_*-w f_*)log(g'g_*'/(g g_*)),
|e_delta| <= C_f delta(1+log(1/delta)) uniformly in x. So int_{-X}^X D_delta <= H_delta(-X)-H_delta(X)+2XC_f delta(1+log(1/delta)). Let delta -> 0: Fatou on the left, dominated convergence on the right (|g log g| <= C g^{1/2}(1+g)): int_{-X}^X D dx <= int xi f log f(-X)-int xi f log f(X). Let X -> infinity. **This proves F5.**

## 7. Remarks on the statements
1. No correction is necessary. F1-F3 need from (H) only (H1), (H2), rho in L^1_loc, and for F1, F2 the convergence in measure of ||f(x,.)-M_+-||_{L^1} on unit intervals. Symmetry is used only in F3 (int v_perp f dv = 0).
2. *Why (H4) is needed in F1 (heuristic remark).* The inequality of Lemma 1 has solutions that grow exponentially, and a priori energy could come "from |v| = infinity at x = -+infinity": particles of energy 4^n at distance about n. The flux E is then constant and m_2 is bounded, but for fixed R the flux G(R,x) does not tend to its value for M_+-. Lemma 2 excludes exactly this. The constancy of E is needed as well: without it energy could enter from |v| = infinity at finite x (as in the solutions with increasing energy of the homogeneous equation).
3. rho in L^2_loc is used only to know that rho is finite on compact sets (5.2); the size of rho is then controlled by int D, not by the L^2 norm.
4. In F3 a constant that depends on C_2 only is not obtained by this proof; it depends on E - P^2/j.

## 8. Checks
`code_blind_F2/checks.py`, `output.txt` (evidence only): the inequality for B in Lemma 1 for 4*10^6 random pairs (no violation), the kernel lemma (2.5) (largest ratio 0.43), the relations of 1.1, and X, Y of Lemma 4 for a cold bulk with a fast component.

## 9. Literature (searched 16:59-17:02 PT, after the proofs were written; Crossref only, arXiv gave no answer; no page of an older copy of this repository appeared)
Tools with exact references: moment inequalities of Povzner type and sums of moments: A. V. Bobylev, J. Statist. Phys. 88 (1997), 1183-1214; A. V. Bobylev, I. M. Gamba, V. A. Panferov, J. Statist. Phys. 116 (2004), 1651-1682. Homogeneous equation: S. Mischler, B. Wennberg, Ann. Inst. H. Poincare C 16 (1999), 467-501; X. Lu, B. Wennberg, Nonlinear Anal. Real World Appl. 3 (2002), 243-258 (increasing energy); I. M. Gamba, V. Panferov, C. Villani, Arch. Ration. Mech. Anal. 194 (2009), 253-282 (upper Maxwellian bounds).
Weak shock profiles: R. E. Caflisch, B. Nicolaenko, Comm. Math. Phys. 86 (1982), 161-194; T.-P. Liu, S.-H. Yu, Comm. Math. Phys. 246 (2004), 133-179. These papers were not opened; the inequalities used here are proved above. I found no paper with a priori bounds for all (not only weak) shock profiles of the hard sphere equation. Verdict: new as far as this short search shows; a longer search would be needed for a firm statement.
