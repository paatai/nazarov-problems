Curated by Paata Ivanisvili

# N130, Theorem U, Corollary V, Theorem R: blind reconstruction

Start time: Tue Dec 29 10:33:26 PM PST 2026. Level: 1 (read: the statements sheet, the sheets N130 and N134, the older targets one-sided-distribution, -3, -uncertainty; nothing else on the problem). Nazarov's 1993 paper itself was not opened: its section 2.5 was read only through the summary in the NOTE of one-sided-distribution-uncertainty. Nothing rests on that summary, the multiplier argument is proved in full in Section 3. The bound in (1.4) was checked in the text of arXiv:1208.3410, formula (1.1); the proofs of the corona theorem were not re-derived.

## Status table (updated 23:48 PT; text re-read line by line once after writing)

| claim | status | level | where |
|---|---|---|---|
| Theorem R | PROVED (as stated; C_2 = 17), uses the corona theorem for countably many functions as a quoted result | 1 | Sections 1-4 |
| Theorem U | PROVED (as stated), from Theorem R | 1 | Section 5 |
| Corollary V | PROVED (as stated), from Theorem U | 1 | Section 6 |

No extra hypothesis was needed. Only quoted deep result: the corona theorem for countably many functions with a polynomial bound in 1/delta (see (1.4)). No level 2 hints were used. Not obtained: any function of ab better than exp(exp(C ab)).

## Plan (written 22:53 PT, strategy A was carried out)

**Strategy A.** Work from the far left to the right. P_- is the projection to negative frequencies. Aim: for "good" points x (E has small density in (x-s,x) for all s > 0) show that P_-(f 1_{(-infinity,x)}) is
tiny. Then f 1_{(-infinity,x)} can be removed from f, and one starts again. Cut (-infinity,-X) at N <= C(1+ab) good points; between two neighbours E has measure <= c/b ("sparse portion", possibly infinitely many
scales), or E is dense in an interval of length <= Ca ("dense portion"). Every portion costs a constant factor in M; this gives M' = M exp(-C(1+ab)).
* Dense portion: Jensen's inequality for f^ in the lower half-plane at the depth 2b.
* Sparse portion: Nazarov's multiplier (section 2.5 of the 1993 paper) for ALL periods L in [l,2l], l = c/b. It gives Phi_L in H^2(C_+) with f = Phi_L + tiny on R_- outside of the translates e_L of E. If O_L is the outer
  function that is tiny on e_L and has modulus 1 elsewhere, then O_L f = O_L Phi_L + tiny on all of R_-. Every point of C_+ sees e_L with small harmonic measure for most L. So the family (O_L) satisfies the corona condition, and
  a solution of int O_L g_L dL = 1 gives f = int g_L O_L Phi_L dL + tiny on R_-: all scales at once.

**Strategy B (reserve, not used).** Dyadic columns in x, removed from the far end, with N134 for each column, and a pigeonhole choice of scales.

## 0. Notation

P_+ and P_- are the orthogonal projections of L^2(R) to the functions with frequencies in (0,infinity) and in (-infinity,0); so H^2(C_+) = P_+ L^2(R). A function h in H^2(C_+) is extended to C_+ by h(z) = int_0^infinity h^(xi) e^{2 pi i z xi} dxi.
The complex conjugates of the functions in P_- L^2 are the functions of H^2(C_+); hence for every v in L^2(R)

  (0.1)  ||P_- v|| = sup { |int_R v G dx| : G in H^2(C_+), ||G|| <= 1 }.

For z = x+iy in C_+ let P_z(t) = (1/pi) y/((x-t)^2+y^2), P_z[g] = int P_z(t) g(t) dt, omega_z(S) = P_z[1_S] (harmonic measure). C, C_0 >= 1 are absolute constants. All sets E, Sigma may be taken to be Borel sets.

## 1. Tools

**Lemma 1 (two constants).** Let A in H^2(C_+), S in R measurable, z in C_+, 0 < theta <= omega_z(S). Then |A(z)| <= 2 p^theta (p+r)^{1-theta} with p = P_z[1_S |A|], r = P_z[1_{R \ S}|A|].

*Proof.* Let omega = omega_z(S). If 0 < omega < 1, Jensen's inequality log|A(z)| <= int log|A| P_z dt and the concavity of log on S and on R \ S give |A(z)| <= (p/omega)^omega (r/(1-omega))^{1-omega} <= 2 p^omega r^{1-omega}, since
omega^{-omega}(1-omega)^{-(1-omega)} <= 2. And p^omega r^{1-omega} = p^theta p^{omega-theta} r^{1-omega} <= p^theta (p+r)^{1-theta}. If omega = 1, then |A(z)| <= p. []
The same holds for the lower half-plane.

**Lemma 2 (vertical line at a good point).** Let E in R_- be measurable and |E cap (-s,0)| <= s/16 for all s > 0. Let A in H^2(C_+), ||A|| <= B, and int_{R_- \ E}|A|^2 dx <= kappa^2, kappa <= B. Then

  (1.1)  ( int_0^infinity |A(iy)|^2 dy )^{1/2} <= 3 kappa^{7/16} B^{9/16}.

*Proof.* Let m(s) = |E cap (-s,0)|. Integration by parts gives omega_{iy}(E) = (1/pi) int_0^infinity m(s) 2ys/(y^2+s^2)^2 ds <= (1/(16 pi)) int_0^infinity 2ys^2/(y^2+s^2)^2 ds = (1/(16 pi)) (pi/2) = 1/32. So omega_{iy}(R_- \ E) >= 1/2 - 1/32 > 7/16.
Lemma 1 with S = R_- \ E, theta = 7/16 and Hoelder's inequality give int|A(iy)|^2 dy <= 4 (int p(y)^2 dy)^{7/16} (int (p+r)^2 dy)^{9/16}. For g >= 0 in L^2(R)

  (1.2)  ( int_0^infinity P_{iy}[g]^2 dy )^{1/2} <= ||g|| :

P_{iy}[g] = (1/pi) int_0^infinity (g(yt)+g(-yt)) dt/(1+t^2), and by Minkowski's inequality the norm is at most (1/pi) int_0^infinity t^{-1/2} dt/(1+t^2) (||g 1_{R_+}|| + ||g 1_{R_-}||) = 2^{-1/2}(||g 1_{R_+}|| + ||g 1_{R_-}||) <= ||g||.
Hence int |A(iy)|^2 dy <= 4 kappa^{14/16} B^{18/16}. []

**(1.3) Cauchy's theorem in the quadrant.** Let A, G in H^2(C_+), and let k be bounded and analytic in Q = {Re z < 0, Im z > 0} and continuous on its closure. Then int_{-infinity}^0 k A G dx = -i int_0^infinity k(iy) A(iy) G(iy) dy.
(AG is in H^1(C_+). Use rectangles (-R_j,0) x (eta,T); for fixed T, int dR int_0^T |AG(-R+iy)| dy <= T ||A|| ||G||, so the left sides tend to 0 for suitable R_j -> infinity; |AG(x+iT)| <= C/T; then T -> infinity and eta -> 0. The integral over
iR_+ converges absolutely, by |A(iy)| <= P_{iy}[|A|], the same for G, and (1.2).)

**(1.4) Corona theorem for countably many functions (quoted).** Let F = (F_j)_{j>=1} be a sequence in H^infinity(C_+) with delta^2 <= sum_j |F_j(z)|^2 <= 1 for all z in C_+, 0 < delta <= 1/2. Then there are G_j in
H^infinity(C_+) with sum_j F_j G_j = 1 in C_+ and sup_z (sum_j |G_j(z)|^2)^{1/2} <= C_0 delta^{-3}.
*References:* M. Rosenblum, Integral Equations Operator Theory 3 (1980), 125-137; V. A. Tolokonnikov, Zap. Nauchn. Sem. LOMI 113 (1981), 178-198 (there is an English translation in J. Soviet Math.; its page data were not checked), with the bound
C delta^{-2} (log 1/delta)^{3/2}; A. Uchiyama (preprint 1980), with C delta^{-2} log(1/delta); proofs with this last bound: T. T. Trent, J. Funct. Anal. 189 (2002), 267-282 (Theorems A and B with n = 1, m = infinity);
the statement in this form is (1.1) in S. Treil, B. D. Wick, arXiv:1208.3410. (These are for the disc; use a conformal map.)
We use it for functions with values in 𝓗 = L^2([1,2],dL): if F: C_+ -> 𝓗 is analytic and delta <= ||F(z)|| <= 1, expand F(z) in an orthonormal basis of real functions of 𝓗. We get an analytic G: C_+ -> 𝓗, z -> (g_L(z))_L, with
||G(z)|| <= C_0 delta^{-3} and int_1^2 F_L(z) g_L(z) dL = 1.

## 2. The dense portion

**Lemma 3.** Let b > 0, w >= 0, 0 < eps <= 1. Let u in L^2(R), ||u|| <= 1, u = 0 a.e. on (-infinity,-w); let E, Sigma in R_-, |E cap (-s,0)| <= s/16 for all s > 0, |Sigma| <= b, and

  int_{R_- \ E} |u|^2 <= eps^2,  int_{R_- \ Sigma} |u^|^2 <= eps^2.

If log(1/eps) >= 200 w b, then ||P_-(u 1_{R_-})|| <= 11 eps^{1/14}.

*Proof.* The function g(zeta) = int_{-w}^infinity u(x) e^{-2 pi i (x+w) zeta} dx belongs to H^2 of the lower half-plane, and |g| = |u^| on R. Let eta = 2b and B = e^{2 pi w eta} = e^{4 pi w b}. For xi <= 0 the harmonic measure of S = R_- \ Sigma at
xi - i eta is at least 1/2 - b/(pi eta) = 1/2 - 1/(2 pi) > 1/3. Lemma 1 (theta = 1/3), Hoelder's inequality and ||P_eta * h|| <= ||h|| give

  int_{-infinity}^0 |g(xi - i eta)|^2 dxi <= 4 (eps^2)^{1/3} (||g||^2)^{2/3} <= 4 eps^{2/3}.

Let v(x) = e^{-2 pi eta x} u(x). Then v = 0 on (-infinity,-w), ||v|| <= B, and |v^(xi)| = B |g(xi - i eta)|. So ||P_- v|| <= 2B eps^{1/3}. Let V = P_+ v; so ||V|| <= B. On R_- we have |v| <= B|u|; hence
||V||_{L^2(R_- \ E)} <= B eps + 2B eps^{1/3} <= 3B eps^{1/3}. Lemma 2 (with kappa = 3B eps^{1/3} and with 3B in place of B) gives (int_0^infinity |V(iy)|^2 dy)^{1/2} <= 9 B eps^{7/48}.
Let G in H^2(C_+), ||G|| <= 1. On R_- we have u = e^{2 pi eta x} V + e^{2 pi eta x} P_- v, and e^{2 pi eta x} <= 1. By (1.3) with k(z) = e^{2 pi eta z}, |k| <= 1 in Q, and since int_0^infinity |G(iy)|^2 dy <= 1 by (1.2),

  |int_{R_-} u G dx| <= int_0^infinity |V(iy)||G(iy)| dy + ||P_- v|| <= 9B eps^{7/48} + 2B eps^{1/3} <= 11 B eps^{7/48}.

By hypothesis B <= eps^{-4 pi/200} <= eps^{-0.063}, and 7/48 - 0.063 > 1/14. Now use (0.1). []

## 3. The sparse portion

**Lemma 4.** There is an absolute constant C such that the following holds. Let b > 0, 0 < eps <= 1, u in L^2(R), ||u|| <= 1; let E, Sigma in R_- be measurable, |E| <= 1/(2400 b), |E cap (-s,0)| <= s/16 for all s > 0,
|Sigma| <= b, and

  (3.1)  int_{R_- \ E} |u|^2 <= eps^2,  int_{R_- \ Sigma} |u^|^2 <= eps^2.

Then ||P_-(u 1_{R_-})|| <= C eps^{1/4}. (No assumption on the number or the position of the pieces of E.)

*Proof.* **(a) Normalization.** The hypotheses and the claim do not change if u(x), E, Sigma are replaced by r^{1/2} u(rx), r^{-1}E, r Sigma. With r = 1/(64b) we may assume |Sigma| <= 1/64 and |E| <= 2/75. Let eps < 1, m = log(1/eps),
gamma = (3/2)|E| <= 1/25 and B = e^{m/31} = eps^{-1/31}. L always denotes a number in [1,2].

**(b) The multiplier (Nazarov).** Let T = R/Z and Sigma_L = {L xi mod 1 : xi in Sigma}; |Sigma_L| <= L|Sigma| <= 1/32. Let q_L(theta) = sum_{k>=0} q_k e^{-2 pi i k theta} be the boundary function of the outer function in the variable
e^{-2 pi i theta} with |q_L| = e^{-m} on Sigma_L and |q_L| = exp(m|Sigma_L|/(1-|Sigma_L|)) on T \ Sigma_L. The mean value of log|q_L| is 0, so we can normalize q_0 = 1. We have |q_L| <= B. (q_k depends on L.) Let T_L be the operator with
(T_L u)^(xi) = q_L(L xi) u^(xi); so ||T_L|| <= B, and since the Fejer means of q_L converge boundedly almost everywhere,

  (3.2)  T_L u = lim_{n -> infinity} sum_{0<=k<n} (1-k/n) q_k u(. - kL)  in L^2(R).

**(c) Approximation by functions of H^2(C_+).** Put Phi_L = P_+ T_L u, r_L = P_- T_L u. By (3.1), ||r_L||^2 <= B^2 eps^2 + e^{-2m} = (B^2+1) eps^2, and ||Phi_L|| <= B. Let

  e_L = R_- cap union_{k>=1} (E + kL),   u_0 = u 1_{R_- \ E},  ||u_0|| <= eps.

If x in R_- \ e_L and k >= 1, then x - kL lies in R_- \ E, so u(x-kL) = u_0(x-kL). Hence by (3.2) T_L u = u + (T_L u_0 - u_0) almost everywhere on R_- \ e_L, and there u - Phi_L = r_L - (T_L u_0 - u_0). So

  (3.3)  ||u - Phi_L||_{L^2(R_- \ e_L)} <= 2(B+1) eps <= 4B eps,   ||u - Phi_L|| <= 1 + B <= 2B.

**(d) Most L are good.** For every x < 0

  (3.4)  |{L in [1,2] : x in e_L}| <= sum_{k>=1} (1/k) |E cap [x-2k,x-k]| = int_E sum_{k: k <= x-s <= 2k} (1/k) ds <= gamma,

because sum_{k>=1, tau/2<=k<=tau} 1/k is 0 for tau < 1, 1 for 1 <= tau < 2, 3/2 for tau = 2 and at most 1/2 + log 2 for tau > 2. Consequently int_1^2 omega_z(e_L) dL <= gamma for all z in C_+.

**(e) Gluing by the corona theorem.** Let O_L be the outer function in C_+ with |O_L| = eps on e_L and |O_L| = 1 on R \ e_L; so |O_L(z)| = exp(-m omega_z(e_L)) <= 1. The map F: z -> (O_L(z))_{1<=L<=2} is analytic with values in
𝓗 = L^2([1,2],dL), and by Jensen's inequality for the probability measure dL

  (3.5)  1 >= ||F(z)||^2 = int_1^2 exp(-2m omega_z(e_L)) dL >= exp(-2m int_1^2 omega_z(e_L) dL) >= e^{-2 m gamma} = eps^{2 gamma}.

By (1.4) with delta = min(1/2, eps^gamma) there is an analytic G: C_+ -> 𝓗, G(z) = (g_L(z))_L, with

  (3.6)  int_1^2 g_L(z) O_L(z) dL = 1,  ||G(z)|| <= C_4 eps^{-3 gamma},  C_4 = 8 C_0.

**(f) The function A.** Put A(z) = int_1^2 g_L(z) O_L(z) Phi_L(z) dL for z in C_+. The 𝓗-valued function W(z) = (O_L(z) Phi_L(z))_L is analytic, and int_R ||W(x+iy)||^2 dx <= int_1^2 ||Phi_L||^2 dL <= B^2 for all y > 0. So A is analytic,
int_R |A(x+iy)|^2 dx <= C_4^2 eps^{-6 gamma} B^2, that is,

  (3.7)  A in H^2(C_+),  ||A|| <= C_4 B eps^{-3 gamma} <= C_4 eps^{-0.153}.

By Fatou's theorem for Hilbert space valued functions G, F and W have strong boundary values almost everywhere (along a sequence y_n -> 0), those of F and W are (O_L(x))_L and (O_L(x)Phi_L(x))_L. Hence for almost every x in R:
int g_L(x) O_L(x) dL = 1, ||G(x)|| <= C_4 eps^{-3 gamma}, and A(x) = int g_L(x) O_L(x) Phi_L(x) dL. Therefore

  u(x) - A(x) = int_1^2 g_L(x) O_L(x) (u(x) - Phi_L(x)) dL   for a.e. x in R_-,

and by the Cauchy-Schwarz inequality |u-A|^2 <= C_4^2 eps^{-6 gamma} int_1^2 |O_L|^2 |u - Phi_L|^2 dL on R_-. By (3.3), and because |O_L| = 1 on R_- \ e_L and |O_L| = eps on e_L,

  int_{R_-} |O_L|^2 |u-Phi_L|^2 dx <= 16 B^2 eps^2 + eps^2 4B^2 = 20 B^2 eps^2.  So

  (3.8)  ||u - A||_{L^2(R_-)} <= 5 C_4 B eps^{1-3 gamma} <= 5 C_4 eps^{0.847}.

(3 gamma + 1/31 <= 0.12 + 0.0323 < 0.153.) This is the main point: *on the whole half-line R_- the function u is a function of H^2(C_+) up to a small error*, although |E| may be spread over infinitely many scales.

**(g) End of the proof.** By (3.1) and (3.8), ||A||_{L^2(R_- \ E)} <= 6 C_4 eps^{0.847}. Lemma 2 with kappa = 6C_4 eps^{0.847} and with 6 C_4 eps^{-0.153} in place of B gives
(int_0^infinity |A(iy)|^2 dy)^{1/2} <= 18 C_4 eps^{0.28}, since 0.847 * 7/16 - 0.153 * 9/16 > 0.28. For G' in H^2(C_+), ||G'|| <= 1, we get from (1.3) with k = 1 and from (1.2)

  |int_{R_-} u G' dx| <= ||u-A||_{L^2(R_-)} + |int_{R_-} A G' dx| <= 5 C_4 eps^{0.847} + int_0^infinity |A(iy) G'(iy)| dy <= 23 C_4 eps^{1/4}.

By (0.1) this is the claim. []

*Measurability.* E and Sigma are Borel sets, so {(x,L): x in e_L} and {(theta,L): theta in Sigma_L} are Borel sets (countable unions); log|q_L| and its conjugate function, hence q_L(theta), T_L u, Phi_L(x) and O_L(z), are jointly measurable.

## 4. Proof of Theorem R

Let c_5 = 1/2400, let f, E, Sigma, a, b, M be as in the theorem, eps = e^{-M}.

**Good points.** Let 𝒢 = {x <= 0 : |E cap (x-s,x)| <= s/16 for all s > 0} and U = (-infinity,0] \ 𝒢. With phi(x) = 16|E cap (-infinity,x)| - x and phi_*(x) = min_{x' <= x} phi(x') (phi is continuous and tends to +infinity at -infinity)
we have x in 𝒢 if and only if phi(x) = phi_*(x). So 𝒢 is closed, and the points where the minimum phi_*(x) is attained belong to 𝒢. Let I be a component of the relatively open set U. To the left of every point of I there is a point
of 𝒢 (a minimum point); so I has a left end point alpha > -infinity, alpha in 𝒢, and phi_* = phi(alpha) on I, phi > phi(alpha) on I; that is, 16|E cap (alpha,x)| > x - alpha for x in I. Hence

  (4.1)  |I| <= 16 |E cap I| for every component I of U,   |U| <= 16 |E| <= 16a.

So 𝒢 contains arbitrarily large negative numbers, and there is x_* in 𝒢 cap [-17a,0]. Put X = -x_* in [0,17a].

**The points x_i.** Put x_0 = -infinity. Suppose that x_i in 𝒢 cup {-infinity}, x_i < x_*, is already defined, and let Y_i = {x in 𝒢 : x_i < x <= x_*, |E cap (x_i,x)| <= c_5/b}.
* *Sparse step:* if Y_i is not empty, let x_{i+1} = max Y_i. (The maximum exists, since 𝒢 is closed.)
* *Dense step:* if Y_i is empty, then x_i > -infinity (because 𝒢 is unbounded from below and |E cap (-infinity,x)| -> 0 as x -> -infinity), and no point of 𝒢 lies in (x_i, x_i + s) for some s > 0. So x_i is the left end point of a
  component I of U. As x_* in 𝒢, I lies to the left of x_*; let x_{i+1} = sup I <= x_*. Then x_{i+1} in 𝒢, |E cap (x_i,x_{i+1})| > c_5/b since Y_i is empty, and x_{i+1} - x_i <= 16a by (4.1).

We stop when x_N = x_*. *The number of steps:* if step i is sparse and x_{i+1} < x_*, then |E cap (x_i,x)| > c_5/b for every x in 𝒢 with x_{i+1} < x <= x_*, in particular for x = x_{i+2}. So in every pair of consecutive steps E has
measure > c_5/b in (x_i,x_{i+2}), also if the first step of the pair is dense. Counting disjoint pairs we see that the process stops, and

  (4.2)  N <= 1 + 2ab/c_5.

**Induction.** Let eta_i = ||P_-(f 1_{(-infinity,x_i)})||, eta_0 = 0, eps_i = eps + eta_i. The function f_i = f 1_{(x_i,infinity)} satisfies ||f_i|| <= 1, and it vanishes on (-infinity,x_i). Let E_i = E cap (x_i,x_{i+1}).
Since f_i^ = f^ - (f 1_{(-infinity,x_i)})^, we have

  int_{(-infinity,x_{i+1}) \ E_i} |f_i|^2 <= eps^2 <= eps_i^2,   ( int_{R_- \ Sigma} |f_i^|^2 )^{1/2} <= eps + eta_i = eps_i.

We have |E_i cap (x_{i+1}-s,x_{i+1})| <= s/16 for all s > 0, because x_{i+1} in 𝒢. Suppose eps_i <= 1. We apply Lemma 4 (sparse step) or Lemma 3 with w = x_{i+1}-x_i <= 16a (dense step) to u(x) = f_i(x + x_{i+1}), with
eps_i in place of eps; |u^| = |f_i^|. In a dense step we need log(1/eps_i) >= 3200 ab. The result is ||P_-(f_i 1_{(-infinity,x_{i+1})})|| <= C_3 eps_i^{1/14}, C_3 >= 1. Since f 1_{(-infinity,x_{i+1})} = f 1_{(-infinity,x_i)} +
f_i 1_{(-infinity,x_{i+1})}, we get eta_{i+1} <= eta_i + C_3 eps_i^{1/14} and eps_{i+1} <= 2C_3 eps_i^{1/14}. With M_i = log(1/eps_i):

  (4.3)  M_0 = M,  M_{i+1} >= M_i/14 - log(2C_3),  hence  M_i >= 14^{-i} M - 2 log(2C_3),

as long as M_j >= 3200 ab for j < i. By (4.2), 14^{N} <= exp(C(1+ab)). So if C_1 (the constant of the theorem) is large enough, then M >= exp(C_1(1+ab)) implies 14^{-N}M >= 4 log(2C_3) + 6400 ab; all steps are possible, and
M_N >= (1/2) 14^{-N} M >= M exp(-C_1(1+ab)) = M'.

**Conclusion.** Let h = P_+(f 1_{(-infinity,-X)}) in H^2(C_+). Then f_1 = f - h = f 1_{(-X,infinity)} + P_-(f 1_{(-infinity,-X)}). So ||f_1|| <= 1 + eta_N <= 2, and

  int_{-infinity}^{-X} |f_1|^2 dx <= ||P_-(f 1_{(-infinity,-X)})||^2 = eta_N^2 <= e^{-2M_N} <= e^{-2M'}.

This is Theorem R, with C_2 = 17 in the notation of the sheet and with an absolute constant C_1. []

**Remark 5.** The proof gives more: P_-(f 1_{(-infinity,x)}) has norm at most e^{-M'} for *every* good point x in 𝒢 (stop the process at x instead of x_*). And only |E cap (-infinity,x)| enters: the loss is exp(C(1+b|E cap (-infinity,x)|)).

## 5. Theorem R implies Theorem U

Let C_1 be the constant of Theorem R (and C_2 = 17), and let C_* > C_1; we show that Theorem U holds with this C_*. Suppose that f satisfies the hypothesis and ||f|| = 1 (the hypothesis is homogeneous). There are a_k, b_k -> infinity with
exp(exp(C_* a_k b_k))(alpha_f(a_k)+beta_f(b_k)) -> 0. Let M_k = (1/2) exp(C_* a_k b_k). For large k there are E_k, Sigma_k in R_- with |E_k| <= a_k, |Sigma_k| <= b_k,

  int_{R_- \ E_k} |f|^2 <= e^{-2M_k},  int_{R_- \ Sigma_k} |f^|^2 <= e^{-2M_k},  and M_k >= exp(C_1(1+a_k b_k)).

Let h_k, X_k <= 17 a_k be given by Theorem R, and M'_k = M_k exp(-C_1(1+a_k b_k)) = (1/2) exp((C_*-C_1) a_k b_k - C_1). Since a_k -> infinity and b_k -> infinity,

  (5.1)  M'_k/(a_k b_k) -> infinity,   M'_k/b_k^2 -> infinity.

**Step 1: P_- f = 0.** Let g_k = (f-h_k) 1_{(-X_k,infinity)}, ||g_k|| <= 2. As h_k^ = 0 on R_-, g_k^ = f^ - ((f-h_k)1_{(-infinity,-X_k)})^ on R_-, so ||g_k^||_{L^2(R_- \ Sigma_k)} <= e^{-M_k} + e^{-M'_k} <= 2e^{-M'_k}. Let eta_k = 4b_k.
For xi <= 2 eta_k the harmonic measure of R_- \ Sigma_k at xi - i eta_k is at least 1/2 - (1/pi) arctan 2 - 1/(4 pi) > 1/15. As in the proof of Lemma 3 (with eta_k, X_k in place of eta, w), the function p_k(x) = e^{-2 pi eta_k x} g_k(x) satisfies,
with B_k = e^{2 pi X_k eta_k} <= e^{136 pi a_k b_k},

  (5.2)  ||p_k|| <= 2B_k,   ||p_k^||_{L^2(-infinity, 2 eta_k)} <= 2B_k (2e^{-M'_k})^{1/15} 2^{14/15} = 4B_k e^{-M'_k/15} <= e^{-M'_k/16}  for large k, by (5.1).

Let psi be a Schwartz function whose Fourier transform is supported in a compact subset of R_-. Define l_k by pi eta_k^2 l_k^2 = M'_k/32; then l_k -> infinity by (5.1), and l_k <= M'_k for large k. Let w_k(x) = e^{-pi x^2/l_k^2}. Then
<h_k,psi> = 0, w_k psi -> psi in L^2, and

  <f,psi> = <f-h_k,psi> = <g_k,psi> + O(e^{-M'_k}) = <g_k,w_k psi> + o(1) = int p_k^ conj(K_k^) dxi + o(1),   K_k(x) = e^{2 pi eta_k x} w_k(x) psi(x).

First, ||K_k|| <= ||psi||_infinity (int e^{4 pi eta_k x - 2 pi x^2/l_k^2} dx)^{1/2} <= ||psi||_infinity l_k^{1/2} e^{pi eta_k^2 l_k^2} = ||psi||_infinity l_k^{1/2} e^{M'_k/32}. Secondly, K_k^(xi) = (w_k psi)^(xi + i eta_k) =
int psi^(xi') l_k e^{-pi l_k^2 (xi - xi' + i eta_k)^2} dxi', and xi' < 0 on the support of psi^; so for xi >= 2 eta_k we get |K_k^(xi)| <= ||psi^||_1 l_k e^{-pi l_k^2 (xi^2 - eta_k^2)} <= ||psi^||_1 l_k e^{-(3/4) pi l_k^2 xi^2}, and
||K_k^||_{L^2(2 eta_k,infinity)} <= ||psi^||_1 l_k^{1/2} e^{-3 pi l_k^2 eta_k^2} = ||psi^||_1 l_k^{1/2} e^{-3M'_k/32}. With (5.2)

  |int p_k^ conj(K_k^)| <= C_psi l_k^{1/2} ( e^{-M'_k/16 + M'_k/32} + 2B_k e^{-3M'_k/32} ) -> 0.

So <f,psi> = 0. These psi are dense in P_- L^2; hence P_- f = 0, that is, f in H^2(C_+).

**Step 2: f = 0.** If f in H^2(C_+) and f is not 0, then int_R |log|f(x)|| dx/(1+x^2) < infinity. Let S_k = (-2a_k,0) \ E_k; so |S_k| >= a_k >= 1 for large k. Since log is concave, int_{S_k} log|f|^2 dx <= |S_k| log(|S_k|^{-1} e^{-2M_k}) <= -2 a_k M_k.
As 1+x^2 <= 5a_k^2 on S_k, int_R log^-|f| dx/(1+x^2) >= a_k M_k/(5 a_k^2) = M_k/(5a_k) -> infinity, a contradiction. This proves Theorem U. []

## 6. Theorem U implies Corollary V

Let f* be the decreasing rearrangement of |f| restricted to R_-. If Phi majorizes |f| in distribution on R_-, then f* <= Phi almost everywhere on (0,infinity), and for every a > 0 there is E in R_-, |E| <= a, with
int_{R_- \ E}|f|^2 = int_a^infinity (f*)^2; so alpha_f(a) <= int_a^infinity Phi^2. In the same way beta_f(b) <= int_b^infinity Psi^2. Let a -> infinity and b = a^{p/q}. Since e^{eps t^p} >= e^{eps a^p} + (t-a) for t >= a >= a_0,

  int_a^infinity Phi^2 <= C int_a^infinity exp(-2 e^{eps t^p}) dt <= exp(-e^{eps a^p}),   int_b^infinity Psi^2 <= exp(-e^{eps b^q}) = exp(-e^{eps a^p})   for large a.

But ab = a^{1+p/q} = a^{p theta} with theta = 1/p+1/q < 1. So exp(C_* ab) - e^{eps a^p} -> -infinity, the hypothesis of Theorem U is satisfied, and f = 0. []

## 7. Remarks

1. *What is used.* Classical facts on H^2 of a half-plane, Nazarov's one-sided multiplier (1993, section 2.5), the rising sun argument (4.1), and one deep quoted theorem: the corona theorem for countably many functions with a bound that is
   polynomial in 1/delta. (A bound exp(C/delta) would not suffice, since delta = eps^gamma; every bound C delta^{-K} suffices, if c_5 is chosen small depending on K.) The solution of N134 is not used.
2. *Constants.* Every C_* > C_1 is admissible in Theorem U; C_1 comes from 14^{N}, N <= 1 + 4800 ab. No attempt was made to make it small. In Theorem R one can take X <= 17a.
3. *Where the double exponential comes from.* Each of the N = O(1+ab) portions costs a factor in the exponent M (two constants theorem and corona estimate). There is no loss that depends on the number of scales or of pieces of E or Sigma.
   In particular for ab <= c the theorem holds with M' = cM. So the "chains through very many scales" of the older report (one-sided-distribution-3, Section 9, H2) do not exist when ab is small.
4. *Symmetric form.* If g = conj(f^), then g^ = conj(f). So Theorem R also holds with (f,E,a) and (f^,Sigma,b) exchanged.

