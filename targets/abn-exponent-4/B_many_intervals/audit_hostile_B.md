Curated by Paata Ivanisvili

# N131, constructor B: hostile audit of Theorems 11, 12, 14, 15, 16

Target: `n131_B_audit_version/constructor_B.md`, md5 96a7c3026afe1f2a9f57a7cb5ef862da (checked before reading and again at the end).
Auditor: hostile auditor, own machine. Started Wed Dec 30, 2026, 10:54 AM PST. Files `n131_*audit*`, `n131_*blind*` of other readers were not opened.

**STATE: complete (Wed Dec 30, 2026, 11:15 AM PST). No fatal error found. One proof (Theorem 14(a)) needs a one-line correction; all numerical values are confirmed rigorously.**

## 0. Verdicts

| claim | verdict |
|---|---|
| **Theorem 11** (q intervals, gaps >= h >= tau b: exponent pi b(1+b'/h)|Sigma|) | **VALID** |
| **Theorem 12** (q intervals >= s_0|S|, very short gaps: exponent pi) | **VALID** |
| **Theorem 14** (lengths <= b, gaps >= h: exponent kappa(b,h); sharp) | (a) **VALID WITH FIXES** (issue 1, one line); (b) **VALID**; "sharp" has to be read as "best exponent that holds for all q" (issue 2) |
| **Theorem 15** (equal lengths, equal gaps of any size: exponent pi) | **VALID** (it uses Theorem 14(a) with the fix, Theorem 13 for q = 2) |
| **Theorem 16** (every component >= |S|/4, arbitrary gaps: exponent pi) | **VALID** (it uses Theorem 14(a) with the fix, Theorems 10(c) and 13) |
| Theorem 10 (a)-(c), Theorem 13, as far as used | VALID (read completely; cosmetic remarks in issue 3) |
| Lemma R, Lemma S, Lemma G, **Lemma S'**, polarization step, Lemma C, Lemma P | VALID |
| (Red_q), and the transplantation by Boole's map | VALID; the transplantation (Prop. 4, Theorem 5) is not used in Theorems 10-16 |
| All numbers used in Theorems 13, 15, 16 | CONFIRMED in ball arithmetic (Section 4) |

"Claim 16, 17, 18" of the task are Theorems 14, 15, 16; the auxiliary statements (a), (b) of Claim 18 are Lemmas C and P of Part X.

## 1. Table: step - what I checked - result

**Part V (as far as used) and Part VI (Theorem 11)**

| step | what I checked | result |
|---|---|---|
| V, Step 0, (1), (2) | windows, covering of Sigma, E <= 2M + C; extremal f exists (P_S P_Sigma P_S compact) | ok |
| V, Step 1, (3) | |f^(xi+iy)| <= e^{2 pi b y}, y > 0; log-majorant for bounded analytic functions, sup over unit vectors; derivative at y = 0; both half planes; Lambda phi <= pi(b-a) | ok, also for half-lines (one inequality only) |
| V, Step 2, (4), (5) | u for an interval = (R^2-xi^2)^{1/2}; G(0,t) = arccosh(R/t)/pi, integral R; BLL; rho(3) = 0.8856 | ok |
| V, Step 3, (6) | recomputed (i), (ii) (Taylor + Markov in L^2, sum (2k+1)k(k+1)/2 <= n^4), (iii); constant 10 = 8+2 | ok |
| V, Step 4, (7), (8) | V-w >= 0; int Lambda V = 0; V = G_Omega(Lambda V); real analyticity gives finitely many components | ok |
| V, Steps 5-7 | (10), (11), cases alpha, beta; in (beta) the constant is (1/2)log 2, not (1/4)log 2 | ok (cosmetic) |
| VI, Step A | (N) for bounded bW; (Red_q) as on the sheet; |Sigma_i| <= (1+i eta/8)W | ok |
| VI, Step B | Gevrey cut-off, |k(s)| <= A g_0 exp(-a (g_0|s|)^{1/2}); tail e^{E/2}(g_0 r)^{3/4}e^{-a(g_0 r)^{1/2}} <= 1 for large A_1 | ok |
| VI, Step C, (12)-(14) | supports after the modulation: S_k-d_k in [-b/2,b/2], G_j: (-inf,-h_j/2], H_j: [h_j/2,inf); the same c_j for G_j and H_j; u, w are not identically 0 | ok |
| VI, Step D, (15)-(17) | w = -u+g with |g| <= 2 sqrt q; recomputed all constants; derivative bounds with hull length H, Hr <= C_q t^2 | ok |
| VI, Step E, (18), (19) | four regions checked: Sigma_3, Sigma_4 \ Sigma_3, off Sigma_4 with |u| < K and |u| >= K; Lambda theta = O(1/r) | ok |
| VI, Step F, (20), (21) | maximum principle on Omega and on Sigma_4; b_1 >= b_2 is used; the group need not contain the longest interval | ok |
| Corollary of Thm 11 | b(1+b'/h) <= |S| iff h >= b b'/(|S|-b); tau = 1/(q-1) | ok |

**Part VII (Theorem 12)**

| step | what I checked | result |
|---|---|---|
| comb map | M = |y|+P_{|y|}[u] is harmonic across Sigma, theta' = 1-Lambda u >= 1 on R \ Sigma, slits of height max u on the components | ok |
| (22) | boundary values 1 on Sigma_0, 0 on R \ Sigma, 1-b(theta) on the rest; both asymptotics at i infinity | ok |
| (23) | recomputed for all heights eta <= H | ok |
| Lemma S | measure 2 sqrt a, gaps of J_1, exit estimate (8/pi+1/(2 pi) = 2.71 <= 3), sum 2 a^{1/4} <= 2.5 a^{1/4} | ok |
| Lemma G | rho m'(rho) = tau_g/pi; log rho >= log(2s/g) on |zeta| = s, <= log(2+sqrt 5) on |zeta| = g; tau_g >= 1.08 s/log(s/g) | ok |
| Step 3, (24) | g_J, hull bound, covering; coefficient (1+3x)(1+x^4/4-S)+5(1+x^4)x <= 1+10x-S, x = (qh)^{1/4} | ok |

**Parts VIII-X (Theorems 13-16)**

| step | what I checked | result |
|---|---|---|
| Lemma R | exit by a jump into the interior of the complement; f_k <= F_k; relation "f < g on all sets" kept by P_delta (Riesz), sums, positive part; G_k symmetric decreasing, bounded support rho <= (A+C)W'/(2C); Psi' = (A+C)(2/pi) arcsin(beta/R) - C; value (W'/pi)(A+C) log cot(phi/2) | ok, for all A, C > 0 |
| Theorem 10(c) | off Sigma': psi <= V+log K+4; P[V] <= P[Y] = Y - A u; 2l_2 >= 1/2; both cases | ok |
| Part 2, Step 1 (polarization) | max(a,b)-p subharmonic for Re z > c except at real x with x, x* not in S (there 0); a+b-p-p^ on the double; alpha <= beta/2, beta <= alpha; both choices of c give exactly the claimed sets (also if the reflected gaps overlap) | ok |
| Lemma S' | see Section 3 | ok |
| D monotone in sigma and h | g increases in sigma, decreases in h; the argument of arctan decreases in g and increases when H_0 decreases | ok |
| h <= 2e-4 | Green's formula; Q <= log(4R_0(1+4h^2)/h) (text: 1+h^2) and int |y| de^ >= (2R_0/pi)(1-h^2/(2R_0^2)) (text: 4R_0^2); both far inside the reserve of 1.025 | ok (cosmetic) |
| Step 4 | (24) with u_Sigma' <= v outside J; continuity in rho | ok |
| Theorem 14(a) | the set Omega with {V >= eps'} | **small error, one-line fix** |
| Theorem 14(b) | Chebyshev polynomial, bandwidth, |f| <= 1 off S_m, Bernstein | ok |
| Theorem 15 | S in S', both parts > |S'|/4; q <= 4 in the first case; q <= Theta(qh) | ok |
| Lemma C, Lemma P | recomputed; overlapping A, A*; second gap untouched because l_2 >= lambda | ok |
| Theorem 16, Step 2 | cases (i)-(iii) are exhaustive together with Step 3; l-L/4+(1/2)L r <= 1 | ok |
| Theorem 16, Step 3 | normalisations .2497|S''| <= .2499, .2498|S'| <= .24996; loss tau+gamma+ resp. tau; coverage of all (gamma, delta) | ok |

## 2. Issues

**Issue 1 (to be fixed, one line). Theorem 14(a), choice of Omega.** The text takes {V >= eps'} u Sigma_4 in Omega in {V > 0} u Sigma_4 and says that (V-eps')^+ satisfies Lambda W <= A 1_{Sigma_4} - C 1_{Omega \ Sigma_4}. At points of Omega \ Sigma_4 with 0 < V <= eps' one has W = 0 and knows only Lambda W <= 0, not Lambda W <= -C. So the inequality W <= Y is not justified for such an Omega.
*Fix.* "Off Sigma_4 we have V = (Gamma+2-lambda)^+: if |u| >= K, then V_0 = Gamma+2 by (16); if |u| < K, then V = 0 and Gamma+2 <= log K+3 < lambda by (17). Gamma is real analytic and tends to -infinity at +-infinity, so {V > 0} \ Sigma_4 has finitely many components, and Omega := {V > 0} u Sigma_4 is a finite union of open intervals. V is Lipschitz, vanishes off Omega, and Lambda V <= A 1_{Sigma_4} - C 1_{Omega \ Sigma_4} a.e. by (18).
Hence V = G_Omega(Lambda V) <= Y, and Lemma R gives V <= (1/2)kappa(b,(1-2 eta)h)|Sigma_4|." (No eps' is needed. With eps' one has to take Omega = {V > eps'} u Sigma_4.) Nothing else changes; Theorems 15 and 16 use only the statement.

**Issue 2 (wording). "SHARP" in Theorem 14.** (b) shows that kappa(b,h) is the supremum of the exponents over all numbers q of intervals (m >= m(eps,h/b), so q -> infinity). For a fixed q the best exponent can be smaller: for q = 2 Theorems 10(c) and 13 are better as soon as kappa(b,h) > pi|S|, and for Sigma an interval the exponent is at most 2 pi max u_S, e.g. for b = 1, h = 0.2: 2 pi max u_S = 4.03, 4.33, 4.56, 4.68 for q = 3, 5, 9, 15 against kappa = 4.866.
*Fix.* In the head of the text and in Theorem 14(b): "kappa(b,h) is the smallest number for which (a) holds for all q".

**Issue 3 (cosmetic).**
(3a) Theorem 10, Step 7(beta): min|f_i(xi_0)|^2 >= e^{2M}/2 gives M <= (phi_1+phi_2)/2 + (1/2)log 2 (text: (1/4)log 2). The next inequality M <= V+log K+2 is still true.
(3b) Theorem 13, h <= 2e-4: on the gap Q <= log(4R_0(1+h^2/(4R_0^2))/h), and 1/(4R_0^2) <= 4, so 1+4h^2 in place of 1+h^2; the balayage satisfies int|y|de^ >= (2R_0/pi)(1-h^2/(2R_0^2)), not (1-h^2/(4R_0^2)). Both effects are below 1e-6; the constant 1.025 (instead of 1.0004) covers them, and int|y|de^ >= 1/(2 pi) remains true, because (1/2+h)(1-8h^2) >= 1/2.
(3c) Theorem 15, last case: Step 3 of Part 2 gives sigma >= sigma_0(h/|S'|) - ..., not sigma_0(h). As |S'| <= 1+h log(1/h), the difference is < 1e-8 and far inside the reserve; or apply the derivation of sigma_0 directly to S' (components >= 1/4, R_0 >= 1/4).
(3d) Theorem 16, delta <= 1e-6: H <= |S''|/2 may be slightly larger than 1/2; this is covered by the third delta in s = sigma_0(delta)-3 delta.
(3e) "D >= 0.48 sigma_0^{3/2}": I checked D(sigma/4,sigma,e) >= 0.4846 sigma^{3/2} for 1e-9 <= sigma <= 0.0094, e <= 2e-4 in ball arithmetic (8037 balls); for sigma -> 0 the quotient tends to 1/2.

**Issue 4 (credit).** For Sigma = an interval and S = the infinite comb the number kappa(b,h) is known: Reznikov (2010), Theorem 2.3, reduces this case to the smallest eigenvalue of the Toeplitz matrix with the symbol 1_arc, and Slepian (Bell Syst. Tech. J. 57 (1978), 1371-1430) has its asymptotics 1-lambda_0(N,W) ~ e^{-gamma N} with gamma = log(1+2 sqrt(a)/(sqrt 2 - sqrt a)), a = 1-cos 2 pi W.
For the arc W = 1/2-h/(2P) this is gamma = 2 log cot(pi h/(4P)), and N = P|I| gives exactly kappa(b,h)|I|. *Fix:* cite both in Theorem 14(b). New is that no set Sigma does better than an interval, i.e. (a).

## 3. The points that decide the validity (own derivation)

**(P1) Lemma S'.** Data: |Sigma| = 1, H = max u_Sigma > H_0 = 1/(2(1+e)) (e = hull excess), comb map theta with slits of heights H_j over t_j, s_0 the longest slit. v < sigma/(2(1+e)) < H_0. J = hull of the components with H_j > v, so u_Sigma <= v outside J and |J| <= 1+g_R+g_L. If (1-sigma)|J|+2(1+e)v > 1, then g_R+g_L > 2g with g = (sigma-2(1+e)v)/(2(1-sigma)); so one side, say the right one, has g_R > g.
Let tau be the distance of the last slit of height > v on the right. The inverse map z has Im z <= Im((theta-t_0)^2+H^2)^{1/2} (more slits, smaller domain), both vanish on the base line; so dxi/dt <= x/(x^2+H^2)^{1/2} there and g < g_R <= (tau^2+H^2)^{1/2}-H. Hence tau^2 > g(2H+g) >= g(2H_0+g) > v^2.
Now keep only s_0 and the lower part of height v of the last slit: the total length 1 of Sigma is at least the total length m_0+m of this two-slit configuration (monotonicity of the domain again), and by (22) 1-2H >= m_0+m-2H = int_{second slit} b >= m min b.
 m: in the variable w = ((theta-t_0)^2+H^2)^{1/2} the second slit is a curve from the real line to a point of height y_1 = tau v/x, tau <= x <= (tau^2+H^2)^{1/2}; reflected in the real line it is a continuum of diameter >= 2y_1 and capacity m/4 >= diameter/4. So m >= 2 v tau/(tau^2+H^2)^{1/2}.
 b: along the second slit Re w >= x_* = (tau^2+H^2-v^2)^{1/2} > H and Im w <= tau v/x_*, so [-H,H] is seen under an angle <= arctan(tau v/(x_*(x_*-H))).
 Both bounds increase with tau (for x_*(x_*-H)/tau the sign of the derivative is that of tau^2-c+Hc/x_*, c = H^2-v^2, and c(1-H/x_*) = c(tau^2-v^2)/(x_*(x_*+H)) <= tau^2/2), so tau may be replaced by tau_* = (g(2H+g))^{1/2}; then H <= 1/2 in the first factor and H >= H_0 in the second one give 1-2H >= D(v,sigma,e). As 1-2H < e/(1+e), D >= e/(1+e) is impossible.
So the lemma is correct; e enters only through H_0 and through the last inequality, and this is why it can be used with the hull excess e of several gaps (Theorems 15, 16).
*Test:* for the rows of the tables with e = .0366, .03, .02, .008, .0944, .0553, .0377, .0517 the true minimum of 1-2max u over two components with gap >= g and second slit >= v is .0503, .0468, .0399, .0211, .1214, .1196, .0502, .1057, against D = .0383, .0356, .0305, .0168, .0906, .0886, .0382, .0786. In 48000 random sets with 2-5 components (20600 of them with 2max u > 1/(1+e)) the left side (1-sigma)|J|+2(1+e)sup_{Sigma\J}u was at most .953.

**(P2) Theorem 14(a) = gluing + optimal stopping.** On Sigma_3 the function V_0 is Phi (one length b counts, Lambda Phi <= pi b), off Sigma_4 it is Gamma+2 (a gap counts, Lambda Gamma <= -pi(1-eta)h). The constants add only O(log q)/r to Lambda, negligible against h because rh >= c(q,eta) tau bW. So V = (V_0-lambda)^+ satisfies Lambda V <= pi b on Sigma_4 and <= -pi(1-2eta)h on the rest of its support.
Therefore V(xi) <= sup_Omega E_xi int_0^{tau_Omega}(A 1_{Sigma_4}-C 1_{complement})(X_s)ds, and by rearrangement (Lemma R) the worst case is one interval: maximize Psi(R) = (A+C)(2/pi)(beta arccosh(R/beta)+R arcsin(beta/R))-CR, beta = |Sigma_4|/2; Psi' = (A+C)(2/pi)arcsin(beta/R)-C. The maximum is (|Sigma_4|/pi)(A+C)log cot(pi C/(4(A+C))) = (1/2)kappa|Sigma_4|.
*Test of Lemma R* on a grid (policy iteration for the stopping problem), A = pi, C = pi h: for one interval of length 1 and h = 1, .3, .1 the computed value is 1.7628, 2.2059, 2.9013, the formula gives 1.7627, 2.2059, 2.9015; 40 random sets of measure 1 with 2-6 components gave smaller values in every case.

**(P3) Moving components (Lemma C, polarization, Lemma P).** Lemma C: the jump density (x-y)^{-2} between different components increases if the components come closer, inside a component nothing changes; so v = u_{S_2} o T satisfies Lambda v >= 1 on S, v = 0 off S, and v >= u_S. Polarization: with x* = 2c-x, p = M_{S^P}, the function max(a,b)-p is subharmonic for Re z > c away from real points where it is 0, and a+b-p-p^ is symmetric and equals max(a,b)-p at the only points where it could fail to be subharmonic. So alpha <= beta/2 and beta <= alpha, both are 0.
Lemma P: reflect in c = (lambda+l_1+alpha)/2. The gap A = [l_1,l_1+alpha] goes to [lambda,lambda+alpha]; the second gap lies in Re z > c and its reflection is <= lambda-l_2 <= 0, outside S; so it stays. This needs l_2 >= lambda only.
*Test:* 400 random triples for Lemma P, 400 random sets (2-5 components) for Lemma C, 300 for the monotonicity of sigma(l_1,h) in both variables: no violation.

**(P4) (Red_q).** Checked again on the sheet: intervals I of length c|E|, Taylor polynomials of degree < M = LcT for the q parts of the extremal function, error sum <= q(2 pi e/L)^{2LcT}, Turan's lemma for at most qM frequencies on I \ E, |I \ E| >= kappa|I|; Lc = eta/(2q Lambda) first, then L large. The constants and the number of intervals depend on q, eta, kappa only, not on the positions of the q intervals. In the text the roles are exchanged, which is allowed by C(S,Sigma) = C(Sigma,-S).

**(P5) Sharpness, Theorem 14(b).** f = T_n(cos(pi x/P)/sin(pi h/(2P)))(sin(pi eps x/P)/(pi eps x/P))^n has its spectrum in an interval of length (1+eps)n/P, |f| <= 1 on all gaps, f(0) = cosh(n kappa_0) with cosh kappa_0 = 1/sin(pi h/(2P)), and for |x| >= mP the second factor beats e^{n kappa_0} if pi eps m >= e^{kappa_0}. Bernstein's inequality gives |f|^2 >= c e^{2n kappa_0} on a length c/|I|. So the exponent is 2n kappa_0 = kappa(b,h)|I|/(1+eps). ok.

**(P6) Order of the constants.** Theorems 11, 14: q, eta, tau -> N(q,eta) (Red) -> A_i absolute, C_q -> r = eta W/(16N), g_0 -> K, lambda -> A(q,eta,tau) (lower bound for bW). Theorems 13, 15, 16: v, s from the tables -> eta -> N(eta) -> rho(eta) (continuity of max u_{S_rho}, gaps >= c(eta)) -> C_eta. No circle. C_eta in Theorem 16 depends only on eta, because the rows of the table are finitely many compact families.

## 4. Recomputed numbers

Method: theta' = Q/prod|x-e|^{1/2}, Q monic of degree p (number of components), integrals over the components = 0; substitution x = m+R sin t; rigorous adaptive integration, linear system and root isolation in ball arithmetic (45 digits); all digits printed are proved (error < 1e-9).

| quantity | text | recomputed |
|---|---|---|
| sigma_*(0.03), (0.02), (0.008), (0.0002) | .193142, .183878, .164053, .108846 | .1931424415, .1838776165, .1640531652, .1088460262 |
| D in the table of Theorem 13 | .03825, .03557, .03055, .01677 | .03825429, .03557043, .03054710, .01677498; quotients 1.083, 1.221, 1.558, 2.114 |
| sigma_*(1e-6) | .07218... | .0721856458 |
| D(.031,.104,.0083), D(.02,.066,.0018) | .01587, .00823 | .01587505, .00823581 (against .00823168, .00179677) |
| sigma_2(1e-6/1.0002)-.0002, D(.0225,.071,.0003) | >= .071, .0091 | .0718926, .00915827 |
| 0.48 sigma_0^{3/2} at 2e-4; at delta = 1e-6 | 4.2e-4; 2.1e-4 | .00042868 (D itself .00043340); .00020856 (D itself .00021219) |
| r(.0366); kappa(1/4,tau)/pi; kappa(1/2+tau,.038)/pi | .9995; .9962; .9917 | .9994871; .9961541; .9916435 |
| G(.00082), G(.00262), G(.01062), G(.03862) | <= .0369, .0376, .0411, .0558 | all four inequalities L r(G/L) <= 1-3 eps/2 are true; smallest reserve 7e-5 (second one) |
| t_2, t_3, t_4, t_5 | .0731, .0123, .00243, .000497 | .07305046, .01225761, .00241988, .00049645 |

Table of Theorem 16, all 15 rows: the lower bounds for 1-2max u are .19306, .17489, .15053, .12995, .11225, .10114; .28341, .25915, .23847, .22013; .31590, .29118, .28103; .35301, .34175 (each >= s of its row), D(v,s,e+) agrees with the text in all digits, the side conditions of Lemma S' (g > v^2/G_0, g(2H_0+g) > v^2, v < s/(2(1+e))) hold,
and D(1+e+)/e+ = 1.0514, 1.0594, 1.843, 4.36, 8.81, 13.7; 1.745, 4.43, 9.10, 13.6; 1.599, 3.186, 4.864; 1.0503, 1.690. So the smallest margin is 5.03 per cent (row (.01,.038] x (.0167,.0558]) and the claim "margin >= 5 per cent" is true.

**Full table of Theorem 16** (sigma_2 resp. sigma_3 at the arguments of the text; lower bound = value minus the loss; all digits rigorous):

| gamma | delta | sigma | lower bound | s | D(v,s,e+) | e+/(1+e+) | quotient |
|---|---|---|---|---|---|---|---|
| (0,.0002] | (.0313,.0369] | .1938816029 | .19306160 | .193 | .038217913 | .036348919 | 1.05142 |
| | (.014,.0313] | .1757080801 | .17488808 | .174 | .032969939 | .031120412 | 1.05943 |
| | (.0042,.014] | .1513465266 | .15052653 | .150 | .026910900 | .014603575 | 1.84276 |
| | (.0012,.0042] | .1307717918 | .12995179 | .129 | .021776554 | .004994926 | 4.35974 |
| | (.0003,.0012] | .1130660676 | .11224607 | .112 | .017757155 | .002015928 | 8.80843 |
| | (.0001,.0003] | .1019592247 | .10113922 | .101 | .015307526 | .001118747 | 13.6827 |
| (.0002,.002] | (.0112,.0376] | .2840293834 | .28340938 | .283 | .067467188 | .038664898 | 1.74492 |
| | (.0033,.0112] | .2597652245 | .25914522 | .259 | .060373938 | .013631611 | 4.42897 |
| | (.0009,.0033] | .2390939493 | .23847395 | .238 | .053572139 | .005885160 | 9.10292 |
| | (.0002,.0009] | .2207489774 | .22012898 | .220 | .047765745 | .003507653 | 13.6176 |
| (.002,.01] | (.0123,.0411] | .3165156285 | .31589563 | .315 | .078640163 | .049176587 | 1.59914 |
| | (.0036,.0123] | .2917974366 | .29117744 | .291 | .071378059 | .022406444 | 3.18560 |
| | (.002,.0036] | .2816549948 | .28103499 | .281 | .068202087 | .014020627 | 4.86441 |
| (.01,.038] | (.0167,.0558] | .3536265755 | .35300658 | .353 | .090612853 | .086274008 | 1.05029 |
| | (.01,.0167] | .3423714053 | .34175141 | .341 | .088589398 | .052420119 | 1.68999 |

**Search for a violation of the final statements** (Gauss quadrature on S, exact kernel of Sigma, random start and local search over Sigma with 1-4 components, |S| = 1): S = 3 equal intervals with gaps .001, .03; lengths .25,.5,.25 with gaps .01,.05; 4 equal intervals with gaps .0005,.04,.01; comb of 3 with gap .05; T = 5 and 7.5. Largest E(S,Sigma) found: 6.8/10.6, 7.2/12.1, 5.8/7.5, 5.5/9.0, against 12.8/20.4 for two intervals and pi T = 15.7/23.6. No violation.

## 5. Relation to the sheet; what is open

**What is answered.** The sheet (N131, "What remains open") says that the bound kappa(E,Sigma) <= pi|E||Sigma| "is open already for sets Sigma that consist of two intervals of different comparable lengths a < b, or of three intervals, at distances comparable to their lengths". For one set S with boundedly many components and an ARBITRARY second set these theorems give the exponent pi in the following new cases:
three intervals of lengths in [|S|/4,|S|/2] and four equal intervals, all gaps (Theorem 16); q intervals of lengths <= b if all gaps are >= h with kappa(b,h) <= pi|S| (Theorem 14), in particular all gaps >= the longest interval (Theorem 11); q equal intervals with equal gaps of any size (Theorem 15); q intervals >= s_0|S| with very short gaps (Theorem 12). So "separated pieces" of the sheet (distance >= K(q,eta)b, K enormous) is now quantitative: K = 1 is enough for pi|S||Sigma|, and pi(1+1/K)b|Sigma| for general K.
These are statements about the exponent (constant C(q,eta,...)), not the exact inequality C(E,Sigma) <= C(J,I) that the sheet has for two equal intervals.
**What is not answered.** kappa^* = pi: (1) q >= 3 with a component shorter than |S|/4 and some gap with kappa(b,h) > pi|S|, in particular a short interval inside or near a gap; gaps of very different size for q >= 5; (2) uniformity in q: all constants here depend on q (through N(q,eta), log q and h_0(q,s_0)), so nothing follows for two general sets of finite measure. On the side of S alone Theorem 14(b) shows that no bound in terms of b and h only can be better.
**Suggestion for the sheet.** One item: Theorem 14 (with the correct meaning of "sharp"), Theorem 16, Theorem 15; Theorems 11 and 12 as corollary/complement. Theorem 11 is needed only when the second length b' is much smaller than b. The two-interval statements should be taken from the other text.

## 6. Novelty and credit (short search)

- I found no result in the literature that gives the exponent for a union of several intervals against an arbitrary set. Known: Nazarov (1993), Jaming (2007) with unspecified constants; one interval: Donoho-Stark, Abreu-Speckbacher (arXiv:2607.19192), Tikhonov-Yuditskii (Remez inequality); spectra in finitely many intervals: Kovrijkine (2001), constants doubly exponential in the number of intervals.
- Periodic comb against an interval: Slepian (1978) and Reznikov (2010), see issue 4; so the number kappa(b,h) is not new, the bound for arbitrary Sigma is.
- Tools: log|f| and the Cauchy process with the rearrangement inequality of Brascamp-Lieb-Luttinger already occur in the second proof for separated pieces on the sheet; polarization, comb maps (Levin, Akhiezer), optimal stopping are standard. New as far as I can see: the two-function gluing of Part VI, the use of the ghost with an optimal stopping bound (Lemma R), the stability argument for max u_Sigma (identity (22), Lemma S'), and the comparison of mean exit times for moving components in this context.
- Not checked: Parts I-IV (except Prop. 4 and Theorem 5(a), whose proofs I read and found correct), Theorem 8, Prop. 9; the literature on comb functions for formula (22).
