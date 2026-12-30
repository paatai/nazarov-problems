Curated by Paata Ivanisvili

# N207: the constants c_p, T_p for 1 < p < 4/3 — Gaussian threshold, certified range p <= 1.115575 (constructor A)

Status line: PARTIAL (started 29 December 2026, 23:27 PT). Tags: [proved], [proved, computer-assisted], [numerical], [heuristic], [fails: why].

## Setting
For f on {-1,1}^n: d_j f(x) = (f(x) - f(S_j x))/2, |grad f| = (sum_j (d_j f)^2)^{1/2}, E = uniform mean. c_p, T_p are the best constants in
(41) c_p (E|f|^p - |Ef|^p) <= E|grad f|^p and (42) T_p E|f - Ef|^p <= E|grad f|^p, for all n and all real f. gamma = standard Gaussian measure on R,
Z ~ gamma. Gaussian constants: G_p = inf over phi of int|phi'|^p dgamma / (int|phi|^p dgamma - |int phi dgamma|^p), G'_p = inf int|phi'|^p dgamma / int|phi - int phi|^p dgamma
(infimum over locally Lipschitz phi on R; by Ehrhard's rearrangement the same in every dimension, see N205 (viii)(a)). Known (sheet N207):
c_p = T_p = 1 on [4/3, 2], c_1 = T_1 = sqrt(2/pi), (2/pi)^{(4-3p)/2} <= c_p <= T_p <= 1 on [1, 4/3], T_p < 1 on [1, 1.1122]; G_p >= 1 on [8/7, 2] (N205 (viii)).

## Claims
1. [proved] Theorem 1 (transfer from Gauss space). For every Lipschitz phi on R that is C^1 off a finite set E, with phi' uniformly continuous on R \ E:
   c_p <= R41(phi) and T_p <= R42(phi), the Gaussian ratios of phi, for 1 <= p <= 2. For odd phi both ratios equal int|phi'|^p dgamma / int|phi|^p dgamma.
2. [proved, computer-assisted] Theorems 2 and 2'. For the odd function phi_0 with phi_0'(x) = (1 + a|x|)^{-k}, a = 2686/10000, k = 2326/100,
   int|phi_0'|^p dgamma < int|phi_0|^p dgamma for every p in [1, 2231/2000]; a three-parameter function phi_1 does the same on [1, 44623/40000].
   Hence c_p <= T_p < 1 for 1 <= p <= 1.115575 (before: 1.1122), 2.3e-6 below the numerical threshold p* = 1.1155772.
3. [proved] Proposition 3 (near p = 1). For 1 < p <= 2: T_p <= sqrt(2/pi) (p-1)^{-(p-1)} / (1 - sqrt(2/pi) p(p-1)/(p+1)), so
   sqrt(2/pi)(1 + 0.677(p-1) + O((p-1)^2)) <= c_p <= T_p <= sqrt(2/pi)(1 + (p-1) log(1/(p-1)) + O(p-1)).
3'. [proved] Proposition 3' (Gauss space, odd monotone functions). For 1 < p <= 1.1: int|phi'|^p dgamma >= sqrt(2/pi) exp((p-1)[log(1/(p-1)) - log log(p/(p-1)) - 2.72]) int|phi|^p dgamma
   for odd nondecreasing phi; with Proposition 3 this gives G^odd_p = sqrt(2/pi)[1 + (p-1) log(1/(p-1))(1 + o(1))] (the exact leading term).
4'. [proved] Theorem 5. The odd Gaussian constant G^odd_p equals the first eigenvalue Lam(p) of the shooting problem below
   (Picone's inequality for the lower bound, the truncated solution for the upper bound); hence T_p <= Lam(p) for all p.
4. [numerical] Proposition 4 (the Gaussian problem). The odd extremal solves phi' = |u|^{q-2}u, u' = xu - lam|phi|^{p-2}phi, phi(0) = 0, u(0) = 1 (q = p/(p-1));
   its eigenvalue lam(p) equals its ratio; lam(p) = 1 exactly at p* = 1.1155772249 (q* = 9.6522237). Table in Section 4. The minimizers of (41) and (42) found
   numerically are odd, so the data are consistent with G_p = G'_p = lam(p) and with the conjecture c_p = T_p = min(1, lam(p)).
5. [proved; known] Remark 5. A two-point (Bellman) inequality cannot give the constant 1 (Proposition E of `paper/poincare-cube-lp`): this excludes step (2a) of the task.
6. [proved; elementary] Remark 6. Cube and Gauss have the same kernel formula Tg(x) = int_0^1 E[(xi - s x) g(xi)] ds/(1-s^2), with biased signs xi of mean s x on the cube and
   xi ~ N(s x, (1-s^2) I) in Gauss space.

## 1. Theorem 1 (transfer from Gauss space) [proved]
**Theorem 1.** Let phi: R -> R be Lipschitz with constant L, let E be a finite set, and suppose phi is C^1 on R \ E with phi' uniformly continuous there (that is, there is omega(h) -> 0 with |phi'(s) - phi'(t)| <= omega(|s-t|) whenever s, t lie in the same component of R \ E). Let 1 <= p <= 2 and m = int phi dgamma. If int|phi|^p dgamma > |m|^p, then c_p <= int|phi'|^p dgamma / (int|phi|^p dgamma - |m|^p); if phi is not constant, then T_p <= int|phi'|^p dgamma / int|phi - m|^p dgamma.

*Proof.* Let S = S_n(x) = n^{-1/2}(x_1 + ... + x_n) and f_n = phi(S_n) on {-1,1}^n. By the central limit theorem S_n -> Z in law.
(i) The functions phi, |phi|^p and |phi - c|^p are continuous with |phi(s)| <= |phi(0)| + L|s|, and E S_n^4 <= 3, so |phi(S_n)|^p (p <= 2) is uniformly integrable. Hence E f_n -> m, E|f_n|^p -> int|phi|^p dgamma, and E|f_n - E f_n|^p -> int|phi - m|^p dgamma: the second follows from E|f_n - m|^p -> int|phi - m|^p dgamma and | |u - b|^p - |u - m|^p | <= p|b - m| (|u| + |b| + |m|)^{p-1} with b = E f_n -> m.
(ii) d_j f_n(x) = (phi(S) - phi(S - 2x_j/sqrt n))/2, so |d_j f_n| <= L/sqrt n and |grad f_n| <= L. Let A_n = {dist(S_n, E) > 2/sqrt n}. On A_n the points S and S - 2x_j/sqrt n lie in the same component of R \ E, and by the mean value theorem d_j f_n = (x_j/sqrt n) phi'(xi_j) with |xi_j - S| <= 2/sqrt n. Hence on A_n, with w_n = omega(2/sqrt n),
  | |grad f_n|^2 - phi'(S)^2 | = | n^{-1} sum_j (phi'(xi_j)^2 - phi'(S)^2) | <= 2L w_n + w_n^2 =: e_n -> 0,
and, since t -> t^{p/2} is (p/2)-Hoelder with constant 1 on [0, infinity), | |grad f_n|^p - |phi'(S)|^p | <= e_n^{p/2} on A_n. Off A_n both |grad f_n|^p and |phi'(S)|^p are at most L^p. So
  | E|grad f_n|^p - E|phi'(S_n)|^p | <= e_n^{p/2} + 2L^p P(dist(S_n, E) <= 2/sqrt n).
For fixed delta > 0 and large n, P(dist(S_n, E) <= 2/sqrt n) <= P(dist(S_n, E) <= delta), which tends to P(dist(Z, E) <= delta) (the set is closed and its boundary is finite, hence gamma-null), and this is small for small delta. Finally |phi'|^p is bounded and continuous off the gamma-null set E, so E|phi'(S_n)|^p -> int|phi'|^p dgamma (portmanteau theorem). Thus E|grad f_n|^p -> int|phi'|^p dgamma.
(iii) By (i) and (ii) the ratios E|grad f_n|^p / (E|f_n|^p - |E f_n|^p) and E|grad f_n|^p / E|f_n - E f_n|^p converge to the two Gaussian ratios of phi (the limits of the denominators are positive). Since c_p and T_p are infima over all n and f, the claim follows. QED

For odd phi, m = 0 and both ratios equal int|phi'|^p dgamma / int|phi|^p dgamma. Theorem 1 is the central limit argument behind the remark "c_p and T_p are at most the corresponding Gaussian constants" of the sheet, written for the class of test functions used below.

## 2. Theorem 2 (certified range) [proved, computer-assisted]
**Theorem 2.** Let a = 2686/10000, k = 2326/100 and phi_0(x) = sign(x)(1 - (1 + a|x|)^{1-k})/(a(k-1)), so phi_0 is odd, phi_0'(x) = (1 + a|x|)^{-k} and 0 <= |phi_0| < 1/(a(k-1)) < 0.168. Then
  int|phi_0'|^p dgamma < int|phi_0|^p dgamma   for every p in [1, 2231/2000].
Consequently c_p <= T_p < 1 for every p in [1, 1.1155].

*Proof.* phi_0 is C^1 on R, |phi_0'| <= 1 and |phi_0''| <= ka, so Theorem 1 applies with E empty, and the consequence follows from the displayed inequality. By symmetry it suffices to compare N(p) = int_0^inf (1 + ax)^{-kp} e^{-x^2/2} dx and D(p) = int_0^inf phi_0(x)^p e^{-x^2/2} dx. Both are nonincreasing in p, because 0 < phi_0' <= 1 and 0 <= phi_0 < 1 on [0, inf). Hence N(p)/D(p) <= N(p_j)/D(p_{j+1}) for p in [p_j, p_{j+1}], and it suffices to check N(p_j) < D(p_{j+1}) for a partition 1 = p_0 < ... < p_J = 2231/2000. This was done in ball arithmetic (`code/certify_gauss.py`, python-flint 0.9.0, 100 bits): on [delta, X] = [10^{-8}, 12] the integrals are computed by the rigorous integrator of Arb (the integrands are holomorphic near the path: the program returns "not analytic" whenever a ball meets the branch cut of (1 + ax)^s or of phi_0^p); the pieces [0, delta] and [X, inf) are enclosed by [0, delta^{p+1}/(p+1)] (since 0 <= phi_0(x) <= x) and by [0, e^{-X^2/2}/X] (times sup phi_0^p for D). The partition has 38 intervals (adaptive bisection from steps 1/200); the largest bound is N(p_j)/D(p_{j+1}) in [0.9999882354 +- 2e-13] on the last interval [4568857/4096000, 2231/2000]. Output: `code/certify_gauss_output.txt`. QED

*Checks.* The ball values agree with a separate mpmath computation (`code/family.py`) to 12 digits at p = 1, 1.1, 1.115, 1.11555. Negative control: the same program on [1.1155, 1.1157] fails at p = 1462189723/1310720000 = 1.115561..., where the ratio of phi_0 crosses 1.
*Where phi_0 comes from.* The two parameters were optimized at p = 1.115 within the family phi' = (1 + a|x|)^{-k} (`code/family.py`); the optimum there, 0.99944106, is within 1.4e-5 of the eigenvalue lam(1.115) = 0.99942781 of Section 4. So this family certifies T_p < 1 up to about p* - 1.5e-5.

**Theorem 2' (closer to p*).** Let a = 8384/10000, k = 11642/1000, b = 43845/10000 and let phi_1 be odd with phi_1'(x) = (1 + a|x|)^{-k}(1 + b|x|), that is phi_1(x) = (b/a)(1 - (1+ax)^{2-k})/(a(k-2)) + (1 - b/a)(1 - (1+ax)^{1-k})/(a(k-1)) for x >= 0. Then int|phi_1'|^p dgamma < int|phi_1|^p dgamma for every p in [1, 44623/40000]. Consequently c_p <= T_p < 1 for every p in [1, 1.115575].
*Proof.* Since b < ka, Bernoulli's inequality gives 1 + bx <= (1 + ax)^k, so 0 < phi_1' <= 1; phi_1 is increasing on [0, inf) with sup phi_1 = (b/a)/(a(k-2)) + (1 - b/a)/(a(k-1)) in [0.1728686185 +- 5e-11] < 1, and phi_1' is Lipschitz. So Theorem 1 applies and N(p), D(p) are nonincreasing in p, as in the proof of Theorem 2. `code/certify_gauss3.py` (same method, 120 bits, the analyticity test also for 1 + bx) certifies N(p_j) < D(p_{j+1}) on 43 intervals covering [1, 44623/40000]; the largest bound is [0.999999728 +- 1e-13] on the last interval. Output `code/certify_gauss3_output.txt`. QED
*Checks.* Ball values agree with mpmath (`code/family3.py`) to 10 digits at p = 1, 1.1155, 1.115574; negative control: the program fails on [1.115575, 1.11558] at p = 14622088351/13107200000 = 1.1155767..., where the ratio of phi_1 crosses 1. The parameters were optimized at p = 1.11557 in the three-parameter family (optimum 0.9999932, within about 1.2e-6 of lam). The certified range ends 2.3e-6 below the numerical threshold p* = 1.1155772249 of Section 4.

## 3. Proposition 3 (the behaviour near p = 1) [proved]
**Proposition 3.** For 1 < p <= 2,
  T_p <= sqrt(2/pi) (p-1)^{-(p-1)} / (1 - sqrt(2/pi) p(p-1)/(p+1)).
Together with c_p >= (2/pi)^{(4-3p)/2} (sheet, item (5)) this gives, as p -> 1,
  sqrt(2/pi)(1 + (3/2) log(pi/2) (p-1) + O((p-1)^2)) <= c_p <= T_p <= sqrt(2/pi)(1 + (p-1) log(1/(p-1)) + O(p-1)),  (3/2) log(pi/2) = 0.6774...

*Proof.* For 0 < w <= 1 let phi_w(x) = sign(x) min(|x|/w, 1): odd, Lipschitz, C^1 off E = {w, -w} with phi_w' locally constant there, so Theorem 1 applies. With g_0 = 1/sqrt(2 pi) the maximum of the Gaussian density,
  int|phi_w'|^p dgamma = w^{-p} P(|Z| < w) <= w^{-p} 2 w g_0 = sqrt(2/pi) w^{1-p},
  int|phi_w|^p dgamma = 1 - E[1 - (|Z|/w)^p ; |Z| < w] >= 1 - g_0 int_{-w}^{w} (1 - (|x|/w)^p) dx = 1 - sqrt(2/pi) w p/(p+1).
Take w = p - 1 (then the last expression is positive, since sqrt(2/pi) p(p-1)/(p+1) <= 0.54) and apply Theorem 1. The expansion follows from (p-1)^{-(p-1)} = exp((p-1) log(1/(p-1))). QED

**Proposition 3' (odd monotone functions in Gauss space) [proved].** For 1 < p <= 1.1 and every odd nondecreasing locally absolutely continuous phi on R with 0 < int|phi|^p dgamma < infinity,
  int|phi'|^p dgamma >= sqrt(2/pi) exp( (p-1) [ log(1/(p-1)) - log log(p/(p-1)) - 2.72 ] ) int|phi|^p dgamma.
Together with the odd ramp of Proposition 3: the infimum G^odd_p of the Gaussian ratio over odd nondecreasing phi satisfies G^odd_p = sqrt(2/pi)[1 + (p-1) log(1/(p-1))(1 + o(1))] as p decreases to 1.

*Proof.* Let rho = 2 times the Gaussian density on [0, inf), v(x) = P(|Z| <= x), J(v) = rho(x(v)), Psi(v) = phi(x(v)) for 0 <= v < 1, and q = p' = p/(p-1). Psi is nondecreasing, locally absolutely continuous, Psi(0) = 0, and by oddness (dv = rho dx, phi'(x) = Psi'(v) J(v))
  D := int|phi|^p dgamma = int_0^1 Psi^p dv,   N := int|phi'|^p dgamma = int_0^1 (Psi' J)^p dv.
Let R(x) = e^{x^2/2} int_x^inf e^{-t^2/2} dt be Mills' ratio; then (1 - v)/J(v) = R(x(v)), R is decreasing, R(0) = sqrt(pi/2), and (log R)' = x - 1/R <= x - sqrt(2/pi). Assume N < infinity.
(a) Layer cake and Hoelder: Psi(v)^p = int_0^v p Psi^{p-1} Psi' ds, so by Tonelli D = int_0^1 p Psi^{p-1} Psi' (1-s) ds = int_0^1 (Psi' J) (p Psi^{p-1} R) ds <= N^{1/p} (int_0^1 p^q Psi^p R^q ds)^{1/q}, because (p-1)q = p. With W = (R/R(0))^q (nonincreasing, W <= 1) and theta = int Psi^p W / D this reads D <= p R(0) N^{1/p} (theta D)^{1/q}, i.e.
  N/D >= (p R(0))^{-p} theta^{-(p-1)}.
(b) For 0 < delta < 1: int_0^delta Psi^p W <= delta Psi(delta)^p <= delta D/(1-delta) (monotonicity: int_delta^1 Psi^p >= (1-delta) Psi(delta)^p), and int_delta^1 Psi^p W <= W(delta) D. So theta <= delta/(1-delta) + W(delta).
(c) Let delta = 2 log(q)/q; for p <= 1.1, q >= 11 and delta <= 0.436. Let x_delta be the point with P(|Z| <= x_delta) = delta; then delta sqrt(pi/2) <= x_delta <= 0.674 (density at most sqrt(2/pi); delta <= 1/2). The function h(x) = x^2/2 - x sqrt(2/pi) is decreasing on [0, 0.79], so log W(delta) <= q h(x_delta) <= q h(delta sqrt(pi/2)) = -q delta (1 - pi delta/4) <= -2(1 - 0.343) log q <= -log q. Hence W(delta) <= 1/q and theta <= delta/0.564 + 1/q <= (3.55 log q + 1)/q <= 4 log(q)/q.
(d) So N/D >= (2/pi)^{p/2} p^{-p} (q/(4 log q))^{p-1}. Write (2/pi)^{p/2} = sqrt(2/pi)(2/pi)^{(p-1)/2}, log q = log(1/(p-1)) + log p >= log(1/(p-1)), and p log p <= p(p-1) <= 1.1(p-1). The exponent of N/D divided by sqrt(2/pi) is at least (p-1)[log(1/(p-1)) - log log q - log 4 - (1/2) log(pi/2) - 1.1] >= (p-1)[log(1/(p-1)) - log log(p/(p-1)) - 2.72]. QED
The bound is weak for moderate p (at p = 1.02 it is below sqrt(2/pi), the true value being 0.859); its content is the leading term. Odd monotone functions are the class in which the numerical minimizers lie (Section 4). For non-odd functions the same argument applies on each side of the zero x_0 of phi, but with R(x_0) and R(-x_0), one of which exceeds R(0); controlling x_0 would need a stability form of the case p = 1, which we do not have.

So T_p - sqrt(2/pi) and c_p - sqrt(2/pi) are at least of order p-1 and at most of order (p-1) log(1/(p-1)). In Gauss space the leading term (p-1) log(1/(p-1)) is the true one (a transition layer of width about p-1 is optimal): numerically lam(1.02) = 0.85896 and lam(1.03) = 0.88049 (Section 4) give (lam - sqrt(2/pi))/(sqrt(2/pi)(p-1) log(1/(p-1))) = 0.978 and 0.984. [Proposition 3' proves the matching lower bound for odd monotone functions.] If the conjecture c_p = min(1, G_p) is true, then c_p - sqrt(2/pi) ~ sqrt(2/pi)(p-1) log(1/(p-1)), and the lower bound (2/pi)^{(4-3p)/2} is not sharp to first order at p = 1.

## 4. The Gaussian problem [numerical, except the derivation]
*Euler-Lagrange equation (odd functions).* If phi is a critical point of R(phi) = int|phi'|^p dgamma / int|phi|^p dgamma, then for all test functions eta: int|phi'|^{p-2}phi' eta' dgamma = lam int|phi|^{p-2}phi eta dgamma with lam = R(phi). Integration by parts (d gamma = (2 pi)^{-1/2} e^{-x^2/2} dx) gives, with u = |phi'|^{p-2}phi' and q = p/(p-1),
  phi' = |u|^{q-2} u,   u' = x u - lam |phi|^{p-2} phi.
For odd phi: phi(0) = 0, and u(0) = 1 by homogeneity. For lam below the eigenvalue the solution has u > 0 and u grows like e^{x^2/2}; above it u changes sign. Bisection on lam (`code/gauss_shoot.py`, DOP853, rtol 1e-12) gives lam(p); the Rayleigh quotient of the computed solution on [0, 7] equals lam(p) to 8 digits in all cases. Multiplying the equation by phi and integrating shows that a solution with the right decay has ratio lam. For (41) the equation has the extra term lam |m|^{p-2} m on the right (m = int phi dgamma), for (42) the extra term -lam int|phi - m|^{p-2}(phi - m) dgamma; for odd phi both vanish.

**Theorem 5 (the odd Gaussian constant is the first eigenvalue) [proved].** Let 1 < p <= 2, q = p/(p-1), and for lam > 0 let (phi_lam, u_lam) be the solution of phi' = |u|^{q-2}u, u' = x u - lam |phi|^{p-2} phi, phi(0) = 0, u(0) = 1, on its maximal interval in [0, inf). Let P = {lam : u_lam > 0 on [0, inf)} and Z = {lam : u_lam has a zero}. Then every element of P is at most every element of Z, and with Lam(p) = sup P = inf Z,
  G^odd_p := inf { int|phi'|^p dgamma / int|phi|^p dgamma : phi odd, phi in W^{1,p}(gamma), phi != 0 } = Lam(p).
In particular c_p <= T_p <= min(1, Lam(p)) for every p (Theorem 1, applied to Lipschitz odd approximants, and the dictator), so the conjectured value is an upper bound; and the numbers lam(p) of the table are numerical values of Lam(p) (the bisection of `code/gauss_shoot.py` locates the boundary between P and Z).

*Proof.* Write rho for the Gaussian density. The solution is unique: near x = 0 take phi as the variable (phi' = u^{q-1} > 0), then dx/dphi = u^{1-q} and du/dphi = (x u - lam phi^{p-1}) u^{1-q} are Lipschitz in (x, u). Note (rho u)' = rho (u' - x u) = -lam rho |phi|^{p-2} phi, and that the solution exists on [0, inf) while u > 0 (u' <= x u gives u <= e^{x^2/2}, and phi' = u^{q-1} is then bounded on bounded sets).
(i) lam in P implies G^odd_p >= lam. Let w = phi_lam: w(0) = 0, w' = u^{q-1} > 0, so w > 0 on (0, inf), and -(rho (w')^{p-1})' = lam rho w^{p-1}. Picone's inequality in one variable: for a in R, b > 0, t >= 0, |a|^p >= b^{p-1}(p t^{p-1} a - (p-1) t^p b) (Young: p|a|(tb)^{p-1} <= |a|^p + (p-1)(tb)^p). With a = phi', b = w', t = phi/w for an odd Lipschitz phi with compact support (apply it to |phi|, so phi >= 0 on [0, inf)) this says |phi'|^p >= (w')^{p-1} (phi^p/w^{p-1})'. Multiply by rho, integrate over (0, inf) and integrate by parts: the boundary term rho u phi^p/w^{p-1} vanishes at infinity (compact support) and at 0 (phi(x) <= Lx and w(x) >= x/2 near 0, so phi^p/w^{p-1} = O(x)). Hence int_0^inf |phi'|^p rho >= -int_0^inf (rho u)' phi^p/w^{p-1} = lam int_0^inf phi^p rho, and by oddness int|phi'|^p dgamma >= lam int|phi|^p dgamma. For a general odd phi in W^{1,p}(gamma) apply this to phi times the even cutoff min(1, max(0, R + 1 - |x|)) and let R -> infinity (the extra term is at most int_{|x|>R} |phi|^p dgamma -> 0); Lipschitz approximation inside [-R-1, R+1] is standard.
(ii) lam in Z implies G^odd_p < lam. Let x_1 be the first zero of u = u_lam and w = phi_lam; w increases on [0, x_1]. Let phi = w on [0, x_1], phi = w(x_1) on [x_1, inf), extended oddly; phi is Lipschitz. Since |w'|^p = u^q = u w',
  int_0^inf |phi'|^p rho = int_0^{x_1} rho u w' = [rho u w]_0^{x_1} - int_0^{x_1} (rho u)' w = lam int_0^{x_1} rho w^p < lam int_0^inf rho phi^p,
because u(x_1) = 0 = w(0) and phi = w(x_1) > 0 on (x_1, inf). So the ratio of phi is smaller than lam.
(iii) By (i) and (ii), lam <= G^odd_p < lam' for lam in P and lam' in Z; so P lies below Z, and since P and Z cover (0, inf), G^odd_p = sup P = inf Z. QED
For p = 2: u = 1, phi = x for lam = 1, and Lam(2) = 1. Theorem 5 does not say that the minimizers of (41), (42) among all functions are odd; that is the remaining gap between Lam(p) and G_p, G'_p (Section 4: numerically they coincide).

| p | lam(p) = odd Gaussian minimum | known lower bound (2/pi)^{(4-3p)/2} for c_p |
|---|---|---|
| 1.02 | 0.85896227 | 0.808767 |
| 1.03 | 0.88048860 | 0.814264 |
| 1.05 | 0.91667990 | 0.825371 |
| 1.10 | 0.98372347 | 0.853804 |
| 1.11 | 0.99437468 | 0.859607 |
| 1.115 | 0.99942781 | 0.862523 |
| p* = 1.1155772249 | 1 | 0.862860 |
| 1.12 | 1.00430969 | 0.865449 |
| 1.15 | 1.03036934 | 0.883216 |
| 1.30 | 1.10400083 | 0.977674 |
| 1.50 | 1.12155428 | (c_p = 1) |
| 1.90 | 1.03486937 | (c_p = 1) |

The values at 1.1, 1.11, 1.115, 1.12, 1.5, 1.9 agree with the piecewise-linear minima of `paper/poincare-cube-lp`, Section 9 (0.9837, 0.9944, 0.99943, 1.0043, 1.121589, 1.034878). At 1.02 and 1.03 the two-parameter family of Theorem 2 gives 0.85896235 and 0.88048889 (`code/family.py`), within 1e-7 and 3e-7 of lam. p* is the root of lam(p) = 1 (`code/pstar.py`); q* = p*/(p*-1) = 9.6522237.
*Are the minimizers odd?* Direct minimization over all monotone piecewise-linear phi (400 cells on [-6, 6], phi' = e^w, `code/gauss_oddness.py`) for (42) at p = 1.115 ends at 0.99959 from the odd start and at 0.99963 from four non-symmetric starts; the discretization error at this resolution is about 2e-4. For (41) the optimizer stalls (the term -|m|^p has a cusp at m = 0, which also shows that adding a small constant to an odd phi increases the ratio (41)). So the data are consistent with odd minimizers, G_p = G'_p = lam(p), but this is not proved.
*Cube data* (from `paper/poincare-cube-lp`, Section 9): the minimum of R_p over functions of x_1 + ... + x_n crosses 1 at about 1.075, 1.098, 1.103, 1.1097, 1.1124 for n = 200, 500, 1000, 2000, 4000, increasing towards p*; for all functions on cubes of dimension n <= 8 the minimum is 1 (dictators) for p >= 1.1.
*Symmetric cube functions, more data* (`code/cube_symmetric.py`, odd start, no symmetry imposed, floating point): the minimum of R_p over functions of the Hamming weight is, for n = 50, 100, 200, 400, 800, 1600: 1.02748, 1.00160, 0.97939, 0.96135, 0.94740, 0.93706 at p = 1.05 (lam = 0.91668), and 1.03426 (n = 100), 1.00615 (400), 0.99199 (1600) at p = 1.10 (lam = 0.98372). The values decrease to lam(p) from above, with error of order n^{-1/2}; no finite symmetric function goes below lam(p).
*Mixed functions* (`code/mixed_test.py`): one cube coordinate eps and a Gaussian variable z (the limit of a large block), f = A(z) + eps B(z), |grad f|^2 = B^2 + (A' + eps B')^2, A and B piecewise linear on [-6, 6] (160 cells), six starts at p = 1.10, 1.115, 1.12, 1.13. Every run ends either at the dictator (ratio 1 + 1e-6, the eps-part carries the whole variance) or at the pure Gaussian odd extremal (ratio lam(p) plus the discretization error of about 1e-3, the eps-part carries at most 0.6 percent): 0.98474 and 1.00000 at p = 1.10; 1.00030 and 1.00000 at 1.115; 1.00514 and 1.00000 at 1.12; 1.01439 and 1.00000 at 1.13. No mixture goes below min(1, lam(p)).
*Conjecture (task).* c_p = T_p = min(1, lam(p)). It would give c_p = T_p = 1 exactly on [p*, 2] and c_p = T_p = lam(p) < 1 on [1, p*). Theorems 2 and 2' prove the inequality c_p <= T_p < 1 predicted by the conjecture on [1, 1.115575].

## 5. Remarks 5 and 6
**Remark 5 (two-point inequalities cannot give the constant 1) [proved; known].** Step (2a) of the task proposes a function M with M(x,0) = |x|^p, monotone in y, and a two-point inequality with the arguments x +- a and sqrt(a^2 + (y +- b)^2). In the orientation in which the induction over coordinates proves (41) with constant 1, that is E|f|^p - E|grad f|^p <= |Ef|^p, one needs M(x,y) >= |x|^p - y^p, M(0,0) <= 0 and M(x,y) >= (M(x+a, sqrt(a^2+y^2)) + M(x-a, sqrt(a^2+y^2)))/2 (the case b = 0). Proposition E of `paper/poincare-cube-lp` (verified) shows that such an M exists with the obstacle C(|x|^p - kappa^{-p} y^p) only if kappa <= 1/s_p, where s_p > 1 is Davis' constant; here C = kappa = 1, a contradiction for every p < 2. (With the inequality sign as written in the task, average >= M, the induction gives a lower bound for E M(f, |grad f|), which proves the reverse inequality.) So no function M of this kind proves c_p = 1, whatever M is (in particular not the one built from the Gaussian extremal). The cases with b != 0 only add conditions. The constant 1 on [4/3, 2] was obtained by the heat-flow sum-of-squares certificate at q = 4; for q = 6 the same scheme with 145 local cubic features appears infeasible on the cube (`cube-poincare-even-exponents`, Section 7, numerical).

**Remark 6 (the same kernel) [proved; elementary].** For g on {-1,1}^n and Tg = grad Delta^{-1}(g - Eg), the sheet proves a.Tg(1) = int_0^1 E_s[a.(xi - s 1) g(xi)] ds/(1-s^2), with independent signs xi_j of mean s; at a point x the signs have mean s x_j. In Gauss space let L = -Delta + x.grad, P_t = e^{-tL} and T^G g = grad L^{-1}(g - int g dgamma_n) = int_0^inf grad P_t g dt. Mehler's formula and Gaussian integration by parts give grad P_t g(x) = e^{-t}(1-e^{-2t})^{-1/2} E[W g(e^{-t}x + (1-e^{-2t})^{1/2} W)], W ~ gamma_n; with s = e^{-t} and Y = s x + (1-s^2)^{1/2} W,
  T^G g(x) = int_0^1 E[(Y - s x) g(Y)] ds/(1-s^2),  Y ~ N(s x, (1-s^2) I).
So T on the cube is T^G with the Gaussian noise replaced by signs with the same mean s x_j and variance 1 - s^2. At q = infinity the theorem of Tomar and of Han and Wang is the statement that the cube kernel is dominated by the Gaussian one in this sense: sup over |g| <= 1 of a.Tg(x) equals int_0^1 E|a.(xi - s x)| ds/(1-s^2) <= int_0^1 E|a.(Y - s x)| ds/(1-s^2) = sqrt(pi/2)|a|. For q < infinity a statement of the same type would have to control E|Tg|^q, not only the kernel, and it cannot hold for q <= q* = 9.65 (there the Gaussian constant is larger than the cube constant 1, because of the dictators); this is the min(1, .) in the conjecture.

## 6. What remains open
- The lower bounds. Nothing here improves c_p >= (2/pi)^{(4-3p)/2} on (1, 4/3). If the conjecture holds, this bound is not sharp anywhere in (1, 4/3), not even to first order at p = 1 (Proposition 3 and Section 4).
- The range with constant 1. The conjecture predicts c_p = T_p = 1 on [p*, 4/3] with p* = 1.1155772 (numerical); proved are [4/3, 2] (sheet) and, as a necessary condition, c_p < 1 on [1, 1.115575] (Theorem 2'). So the threshold p_c = inf{p_1 : c_p = 1 on [p_1, 2]} satisfies 1.115575 < p_c <= 4/3, and the conjecture says p_c = p*.
- In Gauss space: that the minimizers are odd (G_p = G'_p), and G_p >= 1 on [p*, 8/7] (proved on [8/7, 2] in N205 (viii)); the matching lower bound for G_p without the restriction to odd functions (Proposition 3' has it for odd monotone functions, with a loss (p-1) log log(1/(p-1))).
