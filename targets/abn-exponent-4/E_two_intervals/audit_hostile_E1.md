Curated by Paata Ivanisvili

# N131, text E (constructor_A.md, two intervals): hostile audit

Audited file: `n131_E_audit_version/constructor_A.md` (md5 01067e3a...). Audit 30 December 2026, 10:52 to 11:38 PT. Not audited here: `near_intervals.md`, `many_intervals.md` (another agent).

## 0. Verdict table

| Claim | Verdict | Remarks |
|---|---|---|
| Main Theorem (Sigma two intervals, S any finite union: A(S,Sigma) <= \|S\|\|Sigma\|/2; exponent pi with C(eps) for every measurable S) | **VALID** | computer-assisted; certificates read, rerun, and tested with exact heights; does not depend on Theorem 4 |
| Theorem 1 ((1.1), (1.2), uniform form of (1.1)) | **VALID** | derived again, see 3.1 |
| Corollary 1 | **VALID** | |
| Theorem 2 ((1.3), exponent pi for g >= \|Sigma\|/4) | **VALID** | |
| Theorem 3 (transplantation bound) | **VALID** | cosmetic issue 4 ((F3) for profiles with jumps) |
| Theorem 4 (two against two intervals) | **VALID WITH FIXES** | issue 2: the program for (6.3) is missing in the folder; I verified (6.3) with an own program. Special case of the Main Theorem |
| Theorem 5 (two clusters) | **VALID WITH FIXES** | issue 1: one sentence (relabelling) |
| Theorem 6 (almost (PW)), Theorem 7 (mixed bound) | **VALID** | |
| Corollary 8, Corollary 9, Corollary 10 | **VALID** | Corollary 9: fixed shapes (issue 7) |
| Section 9, Lemmas 7 to 12 and the programs | **VALID** | cosmetic issues 5, 6 |
| Section 10: (PW) is false | **NOT DECIDED** | numerical evidence only, as the text says; I reproduced the numbers with an own program (4.7); no proof uses it |

**No fatal issue.** All fixes are single sentences or one missing file.

## 1. Step log

**10:55 PT. Sections 0 to 5 and 6.1 (read line by line, every formula derived again).**

| Step | What I checked | Result |
|---|---|---|
| Section 0 | delta(S,tSigma) >= e^(-kappa\|S\|\|tSigma\|) with kappa = pi is A <= \|S\|\|Sigma\|/2; scaling, monotonicity; (F3) for boundary functions phi bounded and continuous (a monotone phi, needed in 6.1, by continuous majorants) | OK |
| Lemma 1, reduction (2.1) | harmonic measure of the half-circle, h^2 <= h/2; passage S -> S_h -> S: h F e^(-C_1ht) is in F(t) for S_h; the o(1) is for fixed S_h, then h -> 0 | OK |
| Lemma 2, Lemma 3 | duality f = F 1_J', Prop. 6(a) of round 3 with exchanged roles; comb map, slits moved to (2/(t l))Z, cos of an even multiple of pi | OK |
| Lemma 4 | kernel K_1 = (2/pi^2)(1+((1-x^2)/2x)log\|(1+x)/(1-x)\|) recomputed, monotone, limit 1/(pi^2x^2) | OK |
| 3.2 (a), (b), (c) | (b): jump function H, Cauchy integral Phi over an interval that misses S (x_0 outside S_r), \|Phi\| <= 1+log(r/\|Im z\|), X >= eta t/2 because r <= eta/(2 pi g); mean over the disc = (1/2)K_r*(beta_+ + beta_-) - g lambda t; y(x_0) <= 2 alpha(x_0). Uniform in x_0: all constants depend on S, Sigma, r, eta only | OK; signs of all measures right |
| 3.3 | integral of K_r*y - y is 0; (a) on S_r, (b) on Z, (c) elsewhere; b_j <= pi s_2 t u_U for all but the longest component; (F2) | OK, gives (1.1) |
| 3.4 | subharmonicity of the modified potential, Riesz, Q_r >= 0, limit (2/pi^2)log, Lemma 5 (value pi^2/2), B and its maximum at theta = pi g'/(2(s+g')) recomputed; order t, r, rho, eta | OK, gives (1.2) |
| 3.5 | (R), then Lemma 4 of round 3 twice, finitely many shapes; the smallest gap of the covering is >= that of Sigma_n/T_n minus C eps', used with Gamma > 0 | OK |
| Section 4 (Theorem 5) | W, two constants, circle mean. The case x_2 < x_1 - 2c is not "an interval of length <= 2c" | OK after relabelling (issue 1) |
| Section 5 (Theorem 2) | max of y lies on S_r by (b); Case 1 (W with small shift), Case 2 (\|F_1\|^2-\|F_2\|^2, type 2 pi sigma_1 t); both estimates of E h | OK, (1.3) recomputed |
| 6.1 (Theorem 3) | round 3, Theorem 4: rational map M, V_k isometries, P V_k^* = P V_k^* P, superlevel sets of the weight are half-lines; both orientations of the profile; K_J by (F3) on Sigma_1+(-h,h) | OK; S enters only by \|S\| |

**11:02 PT. Sections 6.2 to 8 (Theorems 4, 6, 7, Corollaries 8, 9).**

| Step | What I checked | Result |
|---|---|---|
| Lemma 6 | substitution w = Q sin^2, V(tau), V'' < 0, reflection for Sigma_2, monotonicity in r = k/q, value 1.0379 at r = 1/2; (ii) | OK |
| 6.3 (Theorem 4) | cases k >= 1/4, q >= 2k, q < 2k; omega convex in chi because T_0 < 1; cos chi <= 1-4chi^2/pi^2; maximum of the quadratic. (6.3) is checked by code/cert22.py, which is NOT in the frozen folder: see Section 4 below | OK up to (6.3) |
| 7.1 (Theorem 6) | K-1 linear conditions for K coefficients; entire function of type pi l, O(\|xi\|^-2); sign argument: K-2 zeros in the hulls, at most one more, all real; lower bound for \|p_i\| near eta_j by compactness (Hurwitz) | OK |
| 7.2 | spectrum of W is a sum of one part of each cluster: length t(\|Sigma^\|+eps); column operation; minors; Lemma 2 for F_k1, k1 != k*; diagonal at x_0 | OK, (1.5) |
| 7.3 (Theorem 7) | Lemma 2 with J' = hull S, (F3) for F_I with spectrum in tI | OK, (1.6); this is (9.1) after exchange of the roles |
| Corollary 8 | product of the two bounds R(Sigma)m(S) and R(S)m(Sigma) | OK |
| Corollary 9 | convexity of log cot(pi c/4)-(pi N/2)(1-c), values at 1/(4N) and 1; L/2-N^2/(2L) <= (N-1)gamma; constant .576 >= .55 | OK (statement on fixed shapes, no uniformity claimed) |

**11:02 PT. Section 9 (Main Theorem), everything derived again.**

| Step | What I checked | Result |
|---|---|---|
| 9.1 (A), (B), (N) | (B): sup log\|F_2\| <= pi t(H(S)+o(1)) from (9.1) on Sigma_2 and duality, then (5.1), (5.2), and Case 1 of Section 5; (N): profile H(S) up to the far end of Sigma_2, harmonic measure (2/pi)arctan(rho cot(phi/2)) recomputed | OK |
| 9.2 | \|I\| <= 1+r+l, lambda_I <= lambda, (9.2) | OK |
| Lemma 7, 8, merging | half-Laplacian Lambda u_S = 1; translation on components; log-convexity of (x-y-sigma)^-2 on each side; Neumann series; limit at contact by (F4) | OK |
| Lemma 9 | (9.5) maximum c/(2v(v+c)) recomputed; (9.6); X, Z by Cauchy-Schwarz; (9.7); all trigonometric identities (9.8); Phi; bound for s >= .69 (.4493+.0437 <= 1/2) | OK |
| Lemma 10 | convexity in the gap, limsup at 0 is <= 1/2, value at 1/10 <= 1/2-.4p | OK |
| Lemma 11 | (a) both far sets at gap distance 1/10; (b) windows, K and K_C, constant 12.5 = 100/8; (c) disjoint windows; (d) a subadditive, Psi concave | OK |
| 9.7 | (9.13), (9.14); M_i(z)/z nondecreasing | OK |
| Lemma 12 | (i) from (9.7); (ii) conformal map to the disc minus a slit, s = tanh A, w = tanh(A+b), \|zeta-s\|+\|zeta+s\| >= 2; (iii) constants .4895, 1.022, .07, .36 | OK |
| 9.9 (alpha), (beta) | monotone quotient; needs d_N > 0 (true whenever the programs accept a box by (beta)) and n+ >= q or the extra loop | OK |
| n+ >= q in Case III | n+ >= q/(2 sin theta), sin theta <= (k/(1+2k))^(1/2)(1+1.5^(1/2)) = .474 at k = 1/20 | OK |
| 9.10 | 108 Lambda^3 = 4.93e5 at tau = 1e6; loss .56 q^(1/2)/Lambda; monotone profile on the left of Sigma_1; .28-1/12-B/6 = .03; omega >= .54 q^(1/2) | OK |
| 9.11, Corollary 10 | Theorem 5(iii) of round 3 with N = 2; (R) first, then rho | OK |
| Coverage | k >= 1/4 (Theorem 2); 1/20 <= k <= 1/4 (I; q >= 1/4 by Theorem 2, Y(1/20) = .9236 <= 1); k <= 1/20: q <= k/2 (III), k/2 <= q <= 3k (IIa), 3k <= q <= 1e6 k (IIb), q >= 1e6 k (9.10) | complete, end points included |

**Programs** (read line by line, rerun: 138, 56+20+204, 1082, 802+1000, 358 boxes, same output as in the text; 5 seconds in all). Every quantity is bounded in the right direction on each box; the tables for D, D_1, D_2 only choose admissible values.

## 2. Issues, with the complete text of every fix

No fatal issue. Nothing below changes a statement or a constant.

1. **Cosmetic (Section 4, first sentence).** If x_2 < x_1-2c, Sigma does not lie in an interval of length 2c. *Text:* "If x_2 < x_1-2c, exchange the names of the two intervals: x_1' = x_2+c < x_2' = x_1-c. If x_1-2c <= x_2 <= x_1, Sigma lies in an interval of length <= 2c and A <= 2c m(S) is the one-interval bound."

2. **To be fixed (completeness; concerns only Theorem 4).** (6.3) is quoted from code/cert22.py. This file is not in the frozen folder. I verified (6.3) with an own program (Section 4.3, `n131_E1_audit_code/check63.py`, 65 boxes, largest upper bounds .4990 and .4165). *Fix:* put cert22.py (or check63.py) into code/. *Text:* "(6.3) was verified on this rectangle with ball arithmetic by two independent programs (code/cert22.py, 454 boxes; code/check63.py, 65 boxes)." The Main Theorem does not use (6.3), and it contains Theorem 4.

3. **Completeness (numerical remarks only).** testT13.py, testG.py, testN.py, check22.py, testL.py, allS.py, obst.py, exactpw.py are quoted, but they are not in the frozen folder. No proof uses them. *Fix:* add them, or write at the end of Section 11: "The programs of the numerical tests are not part of this package; no proof depends on them."

4. **Cosmetic ((F3) for profiles with jumps).** (F3) is stated for v <= phi with phi continuous; in 6.1, and so in 9.1(N) and 9.10(3), phi = l_h is only monotone on each side of G and has jumps. *Text, to be added to (F3):* "The same holds if phi is bounded, nonincreasing to the right of G and nondecreasing to the left of G (G an interval). Indeed, let phi_i(y) be the mean value of phi over the interval of length 1/i that ends at y and lies on the side of G (phi continued inside G by its values at the end points of G). Then phi_i is continuous, phi_i >= phi, and phi_i -> phi outside a countable set. The claim for phi_i and dominated convergence give the claim for phi, because the exit distribution from G has a density."

5. **Cosmetic (9.9, condition (beta)).** The proof divides by d_N and needs d_N > 0; if H^- < q, (beta) as written would also allow d_N = 0. *Text:* "(beta) d_N > max{0, (H^- - q)/(1-q)}, and either ...". The programs accept a box by (beta) only if the quotient of the two sides is > 1 with a positive denominator, so they check the corrected condition (I read the lines in cert_I.py and cert_III.py for this).

6. **Optional (programs, `iv` in ivlib.py and cert3p.py).** The radius (b-a)/2 (1+1e-12)+1e-18 covers the rounding error of the midpoint only if the box is not extremely narrow (relative width > 1e-3 is enough). I checked in exact rational arithmetic that in the present runs every ball covers its box (all calls; smallest relative width 2e-3). So nothing is wrong; a safer form is: radius (b-a)/2 (1+1e-12)+1e-15(|a|+|b|)+1e-18.

7. **Optional (Corollary 9).** The sets are fixed shapes; no constant C(eps) that is uniform in the numbers of intervals is claimed. *Text:* "(for fixed S and Sigma, t -> infinity; no uniformity in the numbers of intervals is claimed)".

## 3. The points that decide the validity, with my own derivation

**3.1. The mass balance (Theorem 1).** No limit potentials are used: everything is done at finite t, so there is no question of existence. F = F_1+...+F_N, |F| <= 1 off S, b_j = (log|F_j|-eta t)^+, y = max_{i != j}(b_i+b_j), alpha = max b_j, lambda = 4r/3 = mean of pi|Im z| over a disc of radius r with real centre, K_r*y(x) = mean of the Poisson extension P[y] over |z-x| < r.
- *Balance.* K_r is a probability density and y has compact support, so the integral of K_r*y-y is 0.
- *On S_r (and everywhere):* V = P[y]+pi(s+s_2)t|Im z| is >= the subharmonic function max(v_i+v_j), with equality on the real line. Means over the disc: K_r*y-y >= -(s+s_2)lambda t.
- *Off S_r, where alpha(x_0) > 0:* |F(x_0)| <= 1 is tiny against max|F_j(x_0)| = e^{eta t+alpha}, so a partial sum L_k = F_1+...+F_k with 1 <= k <= N-1 has |L_k(x_0)| >= (1/2)e^{eta t+alpha}. Let zeta be the centre of the gap behind Sigma_k. The function H = e(-zeta z)(F_{k+1}+...+F_N) in the upper and -e(-zeta z)L_k in the lower half-plane has the jump e(-zeta x)F on (x_0-r,x_0+r), where |F| <= 1. After subtraction of the Cauchy integral of the jump (modulus <= 1+log(r/|Im z|), and <= C''t at x_0 by Bernstein) it is holomorphic in the disc. Each half gains the factor e^{-pi g t|Im z|}. The mean value inequality at x_0 gives alpha <= (1/2)K_r*(beta_+ + beta_-)-g lambda t+C, where beta_+, beta_- are the maxima of b_j over j > k and j <= k. The factor 1/2 is the share of each half-disc. As beta_+ + beta_- <= y and y <= 2 alpha: K_r*y-y >= 2g lambda t-C at x_0. The constant depends on N only, not on x_0.
- *Where y = 0:* K_r*y-y >= 0.
So 0 >= -(s+s_2)lambda t|S_r|+(2g lambda t-C)|Z|, Z = {alpha > 0} minus S_r, and |Z| <= ((s+s_2)/(2g))|S_r|(1+o(1)). All signs are right. With b_j <= pi s_2 t u_U, U = S_r u Z, and m(U) <= |U|/2 this is (1.1).

**3.2. Theorem 3 (exact transplantation).** Let M be the rational function with M^{-1}(J) = S, M(x) = x+const-sum c_k/(x-p_k), c_k > 0; it exists because |S| = |J|. The maps V_k g = E_k g(M), E_0 = 1, E_k = c_k^{1/2}/(x-p_k), are isometries with orthogonal ranges and sum V_kV_k^* = 1 (residues of E_kE_l/(M-y)). V_k maps H_T = {g^ = 0 off [T,infinity)}, T >= 0, into itself, because Im M(z) >= Im z in the upper half-plane. If P is the projection onto H_T, then (1-P)V_kP = 0, hence PV_k^* = PV_k^*P, and sum||PV_k^*f||^2 <= sum||V_k^*Pf||^2 = ||Pf||^2. The same holds for (-infinity,-T] by conjugation. A weight that is nondecreasing to the right of 0 and nonincreasing to the left of 0 has superlevel sets that are unions of two such half-lines; so sum of int|(V_k^*f)^|^2 w <= int|f^|^2 w. And f^(0) = (V_0^*f)^(0), since E_0 = 1. This gives the inequality for S from the one for the interval J, with the same constant. In Theorem 3 the weight is 0 on Sigma_1 and exp(-2 pi t(l+eps)) off Sigma_1; l decreases away from Sigma_1 on both sides, so the weight has the right monotonicity on both sides for every base point in Sigma_1. Both orientations are covered.

**3.3. Section 9: the logic of the exclusion.** |S| = |Sigma| = 1. A_eta(Sigma,S) <= |I|u_Sigma(eta)+B lambda_I (Theorem 7 with exchanged roles), so A_eta <= H(S) on Sigma_2.
- *(B).* f = F 1_S has |f^(t eta)| <= exp(pi t(H(S)+o(1))) on Sigma_2, hence log|F_2| <= pi t(H(S)+o(1)) on the whole line, and |F_1| <= 1+|F_2| off S. For F_1F_1^#-F_2F_2^# (type 2 pi(1-q)t, size |F|(|F_1|+|F_2|) off S) one gets A <= (1-q)m+H(S)/2, or A <= m from the Wronskian if |F_1|, |F_2| are comparable at the maximum. With m = (1-d)/2 this is <= 1/2 exactly if H(S) <= q+(1-q)d.
- *(N).* Theorem 3 with l = H(S) on the gap and Sigma_2, 0 elsewhere. The map ((xi+a)/(a-xi))^{1/2} to the half-plane gives P(exit there) = (2/pi)arctan(rho cot(phi/2)), rho^2 = (q+k)/(1+k). *(A)* is the bound B m for the hull.
- *If all three fail,* every superlevel set of u_S is spread: (1+r(lambda)+l(lambda))n+B lambda > max{H_N, q+(1-q)d} for all lambda > 0. The larger n^+ and the smaller H^- only weaken this. So r+l > D for lambda = (z(d)-D)n^+/B. The inequalities for u_S turn this into d >= G(d) := (2L_0n^+/B)M(z(d)).
- *Exclusion.* G is nondecreasing, so d >= d_N = G at z_N. (alpha) contradicts d < k/(1+k). In case (beta) q+(1-q)d > H^- for all d >= d_N, and G(d)/d = const (M(z)/z) (z/d), z/d = (1-q)/n^+ - (n^+-q)/(n^+ d). Both factors are nondecreasing if n^+ >= q, and G(d_N)/d_N > 1, since z(d_N) > z_N and M is strictly increasing where it is positive. So G(d) > d on [d_N,1), a contradiction. If n^+ < q the programs check G(d) > d on a subdivision.
- *n^+ >= q in Case III.* n^+ = (q/2)(1+K_C(1-sin theta)/sin theta) >= q/(2 sin theta), K_C >= 1. sin^2 beta = k/(1+2k), sin^2(psi+beta) = (q+k)/(1+2k) <= 1.5k/(1+2k), theta = psi+2 beta. So sin theta <= (k/(1+2k))^{1/2}(1+1.5^{1/2}) <= .2133*2.2248 = .4745 < 1/2 for k <= 1/20.

**3.4. The three-point inequality (9.4),** the main new tool for u_S. Two intervals of lengths c, p, c+p = 1, at distance r, cos gamma = 1/(1+2r), a(r) = sin gamma. If the potential is replaced by its first iteration, the loss on the long interval is p/2-(m^-c/2) and the height of the short one is n^, with m^ = cos(psi+gamma)/(2cos gamma), n^ = sin psi/(2cos gamma). Then m^+sin gamma n^ = [cos(psi+gamma)+sin gamma sin psi]/(2cos gamma) = cos(psi)/2, so 1/2-m^-a(r)n^ = (1-cos psi)/2 > 0. The higher iterations cost at most the part Phi of this slack; Phi <= 1 for r >= 1/10 (by hand for r >= 1/5, 138 boxes for the rest). For general S one merges: a component without marked point is moved to a neighbour (log-convexity of the Neumann series in the position, on each side separately), outer components are moved inwards (contraction, half-Laplacian comparison). Tested in Section 4.2.

**3.5. The degenerate ends.** k -> 0 with q/k bounded: the variables q/k and k^{1/2} are used, all functions are continuous up to k = 0 and the boxes contain the end points. q -> 0 with k fixed: n^+/q and H^-/q are continuous at q = 0 (boxes with q_1 = 0 or tau_1 = 0 are included). q/k -> infinity: 9.10, by hand, for q >= 1e6 k. Pieces of S far away: only r(lambda), l(lambda) enter, and M_1, M_2 use distances <= z or <= 3; Lemma 11 has min(x,3). The number of components of S enters nowhere.

**3.6. Measurable S.** The Main Theorem for finite unions says kappa(S,Sigma) = 2 pi A <= pi|S||Sigma| for each fixed pair with N <= 2. (R) of round 3 replaces a measurable S by a union of at most Q(eps) intervals at the cost e^{eps T}; the splitting lemma (Lemma 4 of round 3), applied to both sets, bounds the hulls; the covering by a grid leaves finitely many pairs of shapes. So a sequence of counterexamples to C(eps) would violate the bound for one fixed pair. I checked this chain in the audit of round 3 and again now; two components stay at most two components under Sigma -> Sigma+[0,eps'].

## 4. Own floating point tests (folder n131_E1_audit_code/)

Heights: `heights.py` computes the Martin function u_G and the heights on every component from the exact hyperelliptic formula (compared with an independent finite element solution; an interval gives .5000, two intervals of length .5 with gap .1 give .28434).

**4.1. Adversarial search (`attack.py`).** For S with |S| = 1 and exact heights put V = min of ((k/(1+k)-d)/(k/(1+k)), (H(S)-q-(1-q)d)/n, (H(S)-H_N)/n). V > 0 would mean that all three criteria (A), (B), (N) fail, so that Section 9 would have a gap. 41 pairs (q,k) with .001 <= k <= .245, .02 <= q/k <= 100, outside the range of Theorem 2; S with 2, 3, 4 components, 18 starts of a Nelder-Mead search for each pair. Largest value found: V = -.506 (k = .001, q = .1, one long and one very short component). So the criteria hold with a large margin when the exact heights are used; the narrow ratios 1.0002 and 1.0003 of the certificates come from the lower bounds for d, not from the criteria.

**4.2. The explicit bounds (`bounds.py`).** 400 random pairs (q,k), 1e-5 <= k <= .25: n+ of Lemma 12(i) and of (ii) are >= n (smallest ratios 1.000000 when the quadrature is fine enough), the smaller one is at most 1.108 n; H_N/H- >= 1.00001 for q <= .06. 12000 random sets S with 2 to 7 components (4439 with d <= 1/21): the quotient of the two sides is >= 1.0000 in (9.4) (47785 triples), >= 6.8 in Lemma 10, >= 1.0038 in (9.10). (A first run with a less accurate integration gave quotients < 1 for 366 triples with a right side below 1e-4; they disappear with spectral integration, the error was in my program.)

**4.3. (6.3) of Theorem 4 (`check63.py`, own ball arithmetic).** The program code/cert22.py is not in the frozen folder. With q = rk, v = k^(1/2) I verified E <= 1/2 and qh <= 1/2 on all of 0 <= v <= 1/2, 0 <= r <= 2 (65 boxes; largest upper bound for E .4990, for qh .4165; the floating point maxima are .4523 at v = 0, r = 2 and .4038). So (6.3) holds.

**4.4. Direct test of the exponent, |S||Sigma| = 8, double precision (`direct.py`).** delta(S,Sigma) = 1-(largest singular value)^2 of the kernel e(-x xi) on S x Sigma. Interval pair: log(1/delta) = 21.945. Search over S with 1 to 5 components and Sigma with 2 components (70 Nelder-Mead runs): log(1/delta(S,Sigma)) never exceeds the value of the interval pair; the search runs into degenerate pairs (gap of Sigma or short components tending to 0), where the difference tends to 0 from below.

**4.5. Exponents in multiple precision (`slopes.py`, 90 digits).** 60 random pairs (S with 1 to 4, Sigma with 2 to 4 components, total lengths 1), smallest eigenvalue for |S||Sigma| = 9 and 18 (stable to 8 decimals when quadrature nodes are added); the slope, normalised by the slope of the interval pair, estimates A(S,Sigma). All bounds hold: smallest value of "bound minus estimate" .077 for |S||Sigma|/2, .060 for (1.1), .023 for (1.2), .030 for the smallest bound of Theorem 7 (maximum over x), .076 for Theorems 2 and 5.

**4.6. Step (2) of 9.10 (`loss910.py`, multiple precision, exact u_Sigma for two intervals).** For q = 1e-4, .01, .1, .3, .5, tau = 1e6, 1e8, 1e12 and eight points y in [q/4,q): (U-u_Sigma)(y) Lambda/q^(1/2) >= .576; the text claims >= .56.

**4.7. Section 10, the example against (PW) (`pw_check.py`, linear algebra with 120 to 190 digits, no error bounds).** S = (-1,1) u (2,2.05), x = 2.025, Sigma = (-1,-.1) u (.1,1). V(t) = (1/2)log sup|F(x)|^2 from an own program. The excess of V(t)/pi over that for one interval of length 1.8 is .0213, .0297, .0394, .0444, .0524 for t = 10, 14, 17, 20, 23. These are the numbers of the text (.0212, .0297, .0393, .0444, .0524). So the evidence is reproduced; it is still no proof. (The value .05138 for |Sigma|u_S(x) in the text comes from its discrete solver; the exact value is .05175. The difference of .0023 is what matters.)

## 5. What was not checked

- code/cert22.py and the programs of the numerical tests (not in the folder). The computer algebra library (python-flint, ball arithmetic) is trusted.
- Quoted from round 3 and derived again only as far as they are used: Theorem 4 (3.2 above), Lemma 4, (R), Theorem 1, Theorem 5(ii), (iii), Proposition 6(a), (F1). (R) goes back to the reduction on the sheet; I checked its use, not its proof on the sheet once more. (I had checked all of these in my audit of round 3, n131_A3_audit_hostile.md.)
- The statements in the header and in Section 11 that quote the addenda near_intervals.md and many_intervals.md.
- The numerical remarks (for example the factor 1.092 in Section 5, the values in "Where the margins are").

## 6. Relation to the question of the sheet; novelty

**The question.** The sheet asks for the optimal exponent kappa* in C(E,Sigma) <= A_delta exp((kappa*+delta)|E||Sigma|) for all sets of finite measure, and says that the case of two intervals of different comparable lengths against an arbitrary set is the first open step. The Main Theorem settles exactly this step: the exponent is pi, with a constant C(eps), for every measurable E and every Sigma with at most two components; pi is optimal there. Theorem 1 with Corollary 1 gives the exponent pi for any fixed number of components if every gap is at least the mean of the two longest components (on the sheet: only for far gaps, with a constant that is not explicit). The question as asked is not answered: for two general sets only pi <= kappa* <= 8 log 2 is known. Open are three or more components with gaps that are short compared with the lengths, and the uniformity in the number of components. So the label stays partial. The sheet should also say that the pointwise inequality of remark (d), proposed there as a route, is probably false at every x (numerical evidence); only its maximum over x is needed.

**Novelty and credit.** One short search (30 December 2026). Found: Nazarov 1993 (exponential bound, constant not sharp); Abreu and Speckbacher, arXiv 2607.19192 (July 2026): exact interval extremality if one of the two sets is an interval; recent papers on the eigenvalues for two intervals S, Sigma (arXiv 2306.12430, 2603.07407), which again treat single intervals; Widom 1994 for the sine kernel determinant on several intervals, which concerns the determinant and not the top eigenvalue. No result for a set with two components against an arbitrary set, and no exponent pi for separated components, was found. The two equal intervals are the earlier theorem of this project. As far as I can tell the Main Theorem, Theorems 1, 3 and 6, and the three-point inequality for the functions u_S are new. The ingredients (subharmonicity, Riesz rearrangement, Boole's map, comb maps) are classical and are credited.
