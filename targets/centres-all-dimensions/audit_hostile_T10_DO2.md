Curated by Paata Ivanisvili

# N121 – hostile audit of (A) Theorem 10 (Section 11) and (B) DO2 (Theorems 6, 7, 12; Lemmas 8, 9)

Started 30 December 2026, 08:31 PST. Status: COMPLETE (30 December 2026, 08:58 PST).

Texts audited:
- (A) `n121_T10_audit_version.md`, md5 f197edd3a14480687f5e822f74113752 (checked: agrees), Section 11 only, with `thm10_check.cpp`.
- (B) `n121_DO2_audit_version.md`, md5 6ea4825b57cfd6f50a3ada8a0e6efc17 (checked: agrees), everything, with the certificates.

## 0. Verdicts

| claim | verdict |
|---|---|
| (A) (11.1), Lemma 11.1 | **VALID** |
| (A) Lemma 11.2 | **VALID** |
| (A) Theorem 10 (d = 7) | **VALID** |
| (B) Theorem 7 (principle of certificates) | **VALID** |
| (B) Lemma 8 | **VALID** |
| (B) Lemma 9 | **VALID** |
| (B) Theorem 6 (all d >= 4) | **VALID** |
| (B) Theorem 12 (d = 4, small diameter) | **VALID** |

## 1. (A) Own derivations and checks

### 1.1 Estimate (11.1) and Lemma 11.1 (derived again)

- **(11.1).** From Lemma 9.1: (d+1)E u >= 1-b.pbar-E[yh], d b.pbar = z.pbar+e_pbar.pbar = -(d-2)zeta t+E[ys]. New step: (1-1/d)y+h/d-y(h+s/d) = (1-h)(h-(1-1/d)s)+s^2/d. I expanded both sides: identical. It is >= 0, because 0 <= h <= 1 (0 is in K, K in the unit ball) and h-(1-1/d)s >= 0 (s >= 0: s <= h; s < 0: h >= 0). Mean: (1-1/d)mu+mu/d = mu. With 1-2E u = |b|^2+E|x-b|^2 >= |b|^2+mu^2 this is (11.1). **Correct.**
- **Field of Lemma 11.1.** phi_i = u+(A-l_i)^2/2 >= 0, X.nu = sum alpha_i phi_i y_{p_i} >= 0. div_S(phi(x-p)) = n phi+grad phi.(x-p)-(grad phi.nu)y_p. With grad phi = -x-(A-l_i)w_i and (A-l_i)l_i = A(A-l_i)-(A-l_i)^2 one gets n phi+grad phi.(x-p_i) = (n+2)phi-1+x.p_i-A(A-l_i): exactly the displayed inequality. **Correct.**
- **Errors.** Component of x+(A-l_i)w_i along w_i: x.w_i+A-(x-p_i).w_i = A+p_i.w_i; the rest is the projection of x, length <= 1. p_i.w_i = (beta_0 p_i.v-1)/l = -(1+beta_0 t)/l, which is where p_i.v = -t for ALL i with alpha_i > 0 is used (true: pbar minimizes p.v on the hull). So the error is <= sqrt(1+K_0^2) E y_{p_i}, sum alpha_i E y_{p_i} = mu. And -E[ys]/d >= -E[h^2]/(4d) >= -mu/(4d). Total -C_* mu. **Correct.**
- **Squares.** b = beta_0 v+e_pbar/d, E l_i = l+eta_i, |eta_i| <= mu/d; E(A-l_i)^2 = Var l_i+(delta-eta_i)^2, delta = l/d. sum alpha_i Var l_i = E[(x-b).(I-Pi)(x-b)]. Cauchy-Schwarz for the semi-definite form Pi and nu.Pi nu <= 1: E[(x-b).Pi(x-b)] >= (E[(x-b).Pi nu])^2 = (tr Pi mu/d)^2 = ((d-1)mu/d)^2 (E[x_i nu_j] = delta_ij mu/d, E nu = 0). 2A/(d+1) = 2l/d = 2 delta, so the linear terms in eta_i cancel: (delta-eta)^2-2delta(delta-eta) = eta^2-delta^2. Finally -(d-1)^2/d^2+1/d^2 = -(d-2)/d. **Lemma 11.1 is correct as stated** (also for mu = 0 or several p_i, and it holds for every d >= 3).
- *Approximation by smooth bodies* is only mentioned ("first for smooth K"). It is harmless: take smooth K_k containing K, K_k -> K, K_k in (1+eps_k)B; then X.nu >= -C eps_k, the mean of the curvature sum H stays bounded, and both sides are integrals of continuous functions of (x,nu) against the area measure on the normal bundle, which converges weakly.

### 1.2 Lemma 11.2 (derived again)

K_x+x is in K, so h_K(w+r theta) >= w.x+r h_{K_x}(theta) for x in L; the theta-mean of h_{K_x} is half of the mean width, >= f(x) (Urysohn; m = 1: equality). x = b_E is in L, because b is in K. Jensen for the concave f on L with the law of x_E under the surface measure: f(b_E) >= E f(x_E). Co-area formula for the projection of the (d-1)-dimensional boundary to E (dim E = d-m <= d-1; Jacobian <= 1), and H^{m-1}(boundary of K_x) >= m omega_m f^{m-1} (m = 1: two points, 2 = 1*omega_1). So |bd K| E f >= m int_L omega_m f^m = m|K|. **Lemma 11.2 is correct** for 0 <= dim E <= d-1, all w in E and r >= 0. Equality test: K = ball, E = 0: both sides r.

### 1.3 The lower bounds for M in 11.3 (derived again)

- **b_v.** b = beta_0 v+e_pbar/d, so b-(b.v)v = e_pbar^perp/d and (b.v)^2 >= |b|^2-mu^2/d^2; b.v > 0, because (d-2)zeta >= 4.68 > mu. |b| = (d-2)rho/d. Correct.
- **(a) A_T.** Given tau, G' = r theta with theta uniform in v^perp, so (11.3) with E = Rv gives the mean b.v tau+((d-1)/d)mu E_{d-1} for h_K(G) and for h_K(G*). For tau < tau_0: |a_j-delta'| <= S-c_j with S = (alpha+alpha*)/2, hence S^2 >= G'.T'G'-theta tau^2, S >= 0. The function B -> int_0^{tau_0} phi max(c tau, sqrt(B-theta tau^2)_+) has the derivative given in the text; both the upper limit and phi(sqrt(B)x) decrease in B, so it is concave, and the minimum over {T' >= 0, tr T' = 1-theta} is at rank one. Every tau_0 is allowed, also infinity. Correct.
- **(b) sigma >= s.** T' >= sigma(1-theta) f f^T; for fixed (tau,g) the mean over G'' in span(v,f)^perp (dimension d-2) of the maximum is >= the maximum of the three means; Lambda is the radial integral: sqrt(2/pi) int (k-(m-a)R)_+ R e^{-R^2/2} dR = sqrt(2/pi)k-(m-a)erf(k/(sqrt2(m-a))). Factor sqrt(pi/2)/pi = (1/2)sqrt(2/pi). Correct.
- **(b) sigma <= s.** {C >= 0, tr C = 1, C <= sI}, 1/2 <= s <= 1: the eigenvalue vector of an extreme point is extreme in {0 <= x_i <= s, sum x_i = 1}, so it is (s,1-s,0,...). Correct. Second half: 1-kappa tau_j <= 1+kappa t; decreasing C by a factor to the trace R_kappa^2 keeps C <= LI. If L < R_kappa^2/2 the set is enlarged to C <= (R_kappa^2/2)I: still a lower bound. If R_kappa^2 <= 0 (this happens, e.g. t = .99, y = .3, h = 1, kappa = 1) both bounds degenerate to t/2, which is true.
- **(11.4).** For sigma in [s_i,s_{i+1}] both groups of bounds hold. sigma lies in [1/6,1]. Correct.

### 1.4 Is the five-variable inequality sufficient? (Section 11.4)

- *Variables.* (c,t,y,h,mu) determine zeta = (nc-t)/(d-2), theta = ty, m = ht sqrt(1-y^2) (Proposition 9.2: m <= t sqrt(1-y^2)). Domain: zeta >= 1-gamma_7/5 is c >= c_0(t); c <= 1; mu <= gamma_7 M <= gamma_7 rho <= gamma_7 U. Boxes with U < 1 or mu > gamma_7 U may be dropped, because 1 < M <= rho <= U. Correct.
- *Elimination of rho.* LB(rho) depends on rho only through b_v; the slope in b_v is <= 1/2 (sqrt(pi/2)phi(0) = 1/2 for A_T, (1/2)int cos = 1/2 for C_1), db_v/drho = (5/7)(1-mu^2/(25rho^2))^{-1/2} <= .72. So LB(U) > U implies LB(rho) > U-.36(U-rho) >= rho, i.e. M > rho. A minimum over i and a maximum over kappa, tau_0 keep the slope bound. Correct; the inequality is strict.
- *Degenerate contact sets.* t = 0 (all contact points in v^perp): then theta = m = 0 and the pair (y,h) is not defined; the point (t,y,h) = (0,0,0) represents the body, all bounds used are true there (D reduces to int c cos), and the first boxes contain it. y = 0 with t > 0 is impossible (theta > 0). Antipodal pairs: T' has rank one, sigma = 1. A multiple largest eigenvalue: any f. theta = 1 only for t = 1, which is in 11.5. Several p_i in pbar: see 1.1. z = 0 is excluded in 6.1.
- *Programs.* I read `thm10_check.cpp` line by line: all corner choices are on the safe side (K_0 increases in beta_0 and t; (nc-t)t is concave in t; tangent line for the convex function K -> E max(.,K) in ATlow; levels of sigma; table H rounded to the safe side). About 10^4 operations per bound, all terms <= 1: rounding error < 1e-11, far below the margin 1e-7. I ran it again: 0 open boxes in all six ranges.
- *Own program* `own_t10.cpp` (interval arithmetic with directed rounding, tables from ball arithmetic by `make_tables.py`; other formulas: closed form K/2+(1/2)<a(a+V)^{-1/2} arctan((a+V)^{1/2}/(K-e))> for all integrals without mu, where the integrand is concave in a = A_2+(A_1-A_2)cos^2 psi, so chords are lower bounds; the trapezoidal rule for the concave function (R sin^2-V cos^2)^{1/2}; polar coordinates with the chi_3-distribution for A_T; bisection in sigma instead of fixed levels). **Result: all of 0 <= t <= .99 verified, 61 442 boxes, none open, 3 seconds**; also .99 <= t <= .997. So the ranges of 11.4 and 11.5 overlap. The bounds were compared with quadrature of the definitions (3000 points) and tested on random boxes.
- *True margin* (numerical): the smallest value of the best bound minus U is .0055, at c = .988, t = .04, y = .45, h = 1, mu = .08; near t = .99 it is .0059, and the inequality becomes false at t = .9985. So a separate argument near t = 1 is necessary, and it is given.

### 1.5 Section 11.5 (t >= .99)

I derived (1)-(4) again, including the quoted facts (Lemma 6.2; 6.4 (1), (2), (4); [H] Lemmas 1.3-1.6, 2.4, 2.5, (2.12)):
(1) p_j.w >= s-(1+s)S_j holds in both cases, so sum lambda_j S_j >= s/(1+s); 1-|q| <= 1-c = (eps-5(zeta-1))/6 gives M-zeta >= .1035s/(1+s)-eps/5. (2) |z+e| <= |z|+e.v+|e|^2/(2(|z|-|e|)); z.e = 5 zeta t because e.v = t; the terms with e_pbar combine to e_pbar.(tv-e), |tv-e|^2 = 1-t^2. (3) and (4): as stated; the range of heights is [-1,h], so (2.12) of [H] has the denominator 2-y, and p_i.p_0 >= 2t^2-1.
All 25 numbers of 11.5 are right (`own_115.py`, ball arithmetic; .568, 1.84 and .65 are exact equalities of decimals). eps = 0 is included: then M >= zeta, mu > 0 since K has interior points, and (2)-(4) work. The contradiction .89 rho_max <= G <= .65 rho_max has a large reserve.

**Theorem 10: VALID.** Sharpness: thin cones, [H, 2.8], for every d >= 3.
## 2. (B) Own derivations and checks

### 2.1 Theorem 7 and Lemma 8 (own derivation)

- **Lemma 8.** (a) is |x-p_j|^2 <= 2(1+delta'). (b): with a_i = max a_j one gets (delta'-d_1)a_i = sum_j lambda_j(<p_i,p_j>+delta')(a_i-a_j) >= 0; every factor is >= 0, also for j = i (there a_i-a_j = 0). So d_1 <= delta'. The trace gives delta' >= 1/d; diam K <= 2R gives delta' <= 1. Correct for every d >= 2 and every choice of contact points with weights > 0 (repeated points do no harm).
- **Operator G.** grad u = -2x, grad h = v, grad t = p, s is constant; <-2x,x-p> = -2(1-u)+2t = -2(1-u-t), <v,x-p> = h-s, <p,x-p> = t-1. So G(Psi) = div_x(Psi(x,p)(x-p)). Correct. (Also tested with exact dual numbers, see 2.3.)
- **Cone A.** (A0), (A1) are sum Q_ij <w_i,w_j> = tr(Q Gram) >= 0; here the monomials m_i may contain all four variables, because x and p are fixed. (A2): W >= 0 is the Cauchy-Schwarz inequality for x', p'. No condition |x|<=1 is used in A; it is used only for the factor u >= 0 in S and Psi.
- **Cone B_delta, signs.** After summation with lambda_j: (B0) gives tr(Q [<y_i,(delta I-N)y_j>]) >= 0; here it is essential that the y_i do not depend on p (the monomials contain only u,h). My verifier tests this for every certificate. (B1): for x' != 0, W(x,p_j) = |x'|^2 |p_j''|^2 with p_j'' the component of p_j orthogonal to v and x'; sum lambda_j|p_j''|^2 = tr(N restricted to {v,x'}^perp) <= (d-2)delta, because N <= delta' I <= delta I and dim = d-2. **Case x' = 0:** Y = 0, C = 0, so W = 0 and the term (d-2)delta Y-W is 0; nothing is needed. For d = 2 the factor is 0 and W = 0. (B2): Z = |p'|^2, dim v^perp = d-1. All signs are right: L is a sum of terms with nonnegative lambda-mean, and it stands on the side of S.
- **Step 4.** a(u,h)t and b(u,h)s have lambda-mean 0 for every fixed x (a, b must not contain t, s: tested). For fixed p_j the factor k_1s+k_2s^2+k_3s^3 is constant, and int_K(t-sh)dx = |K|(<g,p_j>-s<g,v>) = 0, because g = |g|v. Correct.
- **Step 2** needs only that K is convex, p_j in K, Psi(.,p_j) >= 0 on the boundary and Psi is a polynomial. Correct (Lipschitz domain).
- **Direction of the monotonicity in the diameter.** A certificate for delta is valid for all delta' <= delta: used are t+delta+u/2 >= t+delta'+u/2 >= 0 and N <= delta' I <= delta I. So it must be taken at the RIGHT end of an interval, and diam K = R(2(1+delta'))^{1/2} must be bounded below by the LEFT end. This is what Remark 11 and (5.1) do.
- **Remark 10.** On K x {p_j}: 0 <= u <= 1, |h|,|t|,|s| <= 1; int_K r >= -rho|K|. Correct, |g| <= M+rho.
- **Lemma 9.** phi(a) = log E X^a is convex. N even, k = N/2: phi(k+1/2)-phi(k) >= (phi(k)-phi(k-1))/2 (slopes increase). N odd, k = (N+1)/2: phi(k)-phi(k-1/2) >= phi(k-1/2)-phi(k-1), hence >= half of the sum. Both directions are right; strict, because X is not constant. Moments: Dirichlet law with parameters (1,...,1). The case N = 1 (k = 1, X^0 = 1) is included.

**Theorem 7: VALID. Lemma 8: VALID. Lemma 9: VALID** (numbers L_d recomputed, see 2.3).

### 2.2 Theorem 6, hand part (d >= 49)

- (4.1): for Psi = u/2 the divergence is du/2-|x|^2+<x,p_j>; the lambda-mean of the last term is 0; so (d/2+1) mean|x|^2 <= d/2 and |g|^2 <= mean|x|^2 <= d/(d+2). Correct.
- Jung: delta' >= 1/d, so (|g-o|/diam K)^2 <= d^2/(2(d+1)(d+2)). Correct.
- Lower bound: Corollary 3 (b) of Part 1 with (m,N) = (d/2,d/2), resp. ((d-1)/2,(d+1)/2). I recomputed both quotients in exact arithmetic: (d+2)(d+4)/(d(d+1)) and F(d) = d^2(d+3)^3/((d+1)^3(d+2)(d-1)); 1+258/2550 = 1.10118 and F(51) = 409563864/372611200 = 1.09918, both < 1.1025. F'/F has the stated form, and (d-4)(d+1)(d+3) < 6d(d+2)(d-1). Correct; d = 50 is the first dimension where this works without Lemma 9.
- d = 49: L_49 = 0.654006 (m = 24) and 49/51 <= 2(1+1/49)(1.05 L_49)^2 (exact). Correct.

### 2.3 Certificates: own verification

Program `own_verifier.py` (written from the text of the definition and from the description of the format only; no line of the constructor's programs was used). All numbers are exact rationals. For each of the 186+4 certificates:
1. every matrix Q is positive definite (all leading principal minors are positive integers, fraction-free elimination). **No shift tau was necessary**: all 3610 matrices of the two files are exactly positive definite as they stand.
2. the remainder r in Q[u,h,t,s] and rho = sum of |coefficients|: largest value 1.21e-7 (file 1), 6.9e-9 (file 2).
3. structural conditions: monomials of L, a, b contain only u, h; k_1, k_2, k_3 are numbers; only the types and factors of the definition occur.
4. semantic test at random rational points (v, p on the unit sphere of R^d, x in the ball): each block is evaluated from the vectors, div_x(Psi(x,p)(x-p)) with dual numbers; the identity holds exactly with the polynomial r.
5. (5.1) with my own numbers L_d (exact Dirichlet moments, checked with a second formula for m <= 5), the chain 1/d = b_0 < b_1 < ... < b_n = e_d without gaps, and the end condition.
Result: **all d = 4,...,48 verified; d = 49,...,79 also without certificates; the four certificates for d = 4 and delta <= 813/2000 verified** with 0.34482 (c_4/2 = 0.344820817606... in ball arithmetic, 0.344820815926... for the function T of the text; so L_4 < c_4/2 is right, with little room). Smallest reserve 4.15e-5 (d = 6). The verifier rejects changed certificates (tests in `own_tests_B.py`). The table of Section 5 is correct (its bound is the maximum of the certificate bound and of the end range (4.1); this should be said, see issue B-2).

**Theorem 6: VALID. Theorem 12: VALID.**

## 3. Table: step – what was checked – result

| text | step | what I checked | result |
|---|---|---|---|
| A | (11.1) | identity (1-h)(h-(1-1/d)s)+s^2/d, signs, means | right |
| A | (11.2), Lemma 11.1 | divergence of the field, component along w_i, Cauchy-Schwarz with Pi, cancellation of eta_i | right |
| A | (11.3), Lemma 11.2 | Brunn-Minkowski, Urysohn, Jensen, co-area; m = 1, E = 0 | right |
| A | A_T, C_1, H, H_kappa, (11.4) | concavity in the matrix, extreme points, polar coordinates | right |
| A | 11.4, sufficiency | domain, elimination of rho (slope <= .36), t = 0, y = 0, rank one, multiple eigenvalues | right |
| A | 11.4, computation | constructor's program read and run again; own interval program with other formulas: 61 442 boxes, 0 open | verified |
| A | 11.5 | all steps and 25 numbers, quoted lemmas | right |
| B | Lemma 8 | both parts, j = i | right |
| B | Theorem 7 | G = divergence, signs of (B0)-(B2), x' = 0, d = 2, step 4 | right |
| B | Lemma 9 | direction of both convexity inequalities, moments (two formulas) | right |
| B | Remarks 10, 11, (5.1) | right end for the certificate, left end for the diameter | right |
| B | Theorem 6, d >= 49 | exact arithmetic | right |
| B | Theorem 6, 4 <= d <= 48; Theorem 12 | own exact verifier: 190 certificates, 3610 matrices | verified |

## 4. Issues

No fatal issue and no gap was found in either text. Everything below is optional or a side remark.

- **B-1 (to be fixed, side remark; no theorem depends on it).** Section 7 says "For d = 4 it [the conjecture Delta_d = h*_d] says Delta_4 = c_4/2". This needs h_{2,4} <= c_4/2, which is only numerical (h_{2,4} = .3433). Part 1, Section 5, says that a rigorous bound h_{2,4} < .3447 is "a by-product of the certificates of Part 2". It is not: the bodies of h_{2,4} have D^2 = 3R^2, delta' = 1/2, and there the certificates of Part 2 give only .36 (the small-diameter file ends at delta = .4065). *Fix, Part 1:* delete the sentence in brackets, or replace it by "(A rigorous bound h_{2,4} <= c_4/2 is not proved here; h_{2,4} <= .3592 follows from the certificates of Part 2.)" *Fix, Part 2, Section 7:* "For d = 4 it says Delta_4 = h*_4, and numerically h*_4 = h_{1,4} = c_4/2 (h_{2,4} = .3433)."
- **B-2 (cosmetic).** Table in Section 5: add "bound = the maximum of M_i+rho_i over (2(1+b_{i-1}))^{1/2} and of (d/(d+2))^{1/2}/(2(1+e_d))^{1/2}, if e_d < 1". For d = 24, 28, 40, 44, 48 the second number is the larger one.
- **B-3 (cosmetic).** "for 119 of the 190 certificates a multiple tau I ... is added": not necessary, all matrices in the files are exactly positive definite. The text can be shortened: "every matrix Q is positive definite (exact elimination)".
- **B-4 (cosmetic).** Definition of B_delta: say explicitly "the monomials m_i contain only u, h, because x is fixed when we sum over j; this is what makes (B0) and (B1) work".
- **A-1 (cosmetic).** Section 11.4: add the error estimate: "each lower bound is a sum of at most 10^4 terms of absolute value <= 1, computed with relative errors <= 10^{-15}; so the rounding error is below 10^{-10}, the required excess is 10^{-7}". Or cite the interval program of this audit.
- **A-2 (cosmetic).** H_kappa(s) for R_kappa^2 <= 0: add "if R_kappa^2 <= 0, both bounds are replaced by t/2".
- **A-3 (cosmetic).** t = 0: add "for t = 0 we have theta = m = 0 and put y = h = 0".
- **A-4 (cosmetic).** Lemma 11.1, "first for smooth K": add the approximation of 1.1 above. The comment in `thm10_check.cpp` quotes "(10.7)" for the inequality of 11.4.

*Points that decide the validity:* (A) the elimination of rho and the five-variable computation (1.4); (B) the sign of the terms (B0)-(B2) and the exact verification of the 190 identities (2.1, 2.3).

## 5. What the results add to the table on the sheet (Table 2)

- **c(bd K), o, mean width:** with Theorem 9 (audited before) and Theorem 10 the entry is closed for all d >= 7: C = (d-2)/(2d gamma_d), optimal: thin cones; for d = 7: 5/(14 gamma_7) = 8/7. The sheet has d >= 10. Open: 3 <= d <= 6 (d = 3: this number is not the constant). So Theorem 10 alone removes one dimension (d = 7) from the open list. The count "11 open entries for 4 <= d <= 9" becomes "11 for 4 <= d <= 6, 10 for d >= 7".
- **c(K), o, diameter:** still open for every d >= 4, but with bounds of ratio 1.05 in every dimension: h*_d <= Delta_d <= 1.05 h*_d. For d = 4: .34482 < c_4/2 <= Delta_4 <= .36195 (sheet: upper bound .43617); d = 5: .38729 <= Delta_5 <= .40638 (sheet: .37406, .48291); d = 10: .50300 <= Delta_10 <= .52776 (sheet: .48954, .58787). For large d the sheet's asymptotic formula is stronger. New for d = 4: |g-o| < (c_4/2) diam K if (diam K)^2 <= 2.8 R^2.
- Both results answer the question of the source ("other pairs of distinguished points and other notions of linear size") for one more dimension, resp. up to 5 per cent. They do not finish the entries.

## 6. Novelty and credit

A short search (centroid and circumcentre relative to the diameter in higher dimensions; boundary centroid and circumcentre; mean width; papers that cite the source) found only: Eggleston 1969 and Dutkevich 1976 (plane), Nazarov-Ryabogin-Yaskin (arXiv:2305.15646) and Myroshnychenko-Ryabogin-Tatarko-Yaskin (arXiv:2611.11635) for the two centroids. I found no earlier version of Theorem 6, 10 or 12. Credit to be kept: Linhart (M >= R) and its stability, Jung, Urysohn, Alexandrov-Fenchel, Brunn-Minkowski; the field u(x)(x-Y) is from the project's text on b, o relative to R. The method of (B) (nonnegative polynomials plus the divergence theorem, found by semidefinite programming) is standard, as the text says; its use for this problem seems to be new.

**What was not checked:** Sections 1-10 of text (A) as a whole (only the parts used in Section 11: 6.1, Lemma 6.2, 6.4, Proposition 9.2, 9.4, and in HIGHER_2.md Lemmas 1.3-1.6, 2.3-2.6); Part 1 of (B) (only Corollary 3 (b) and the statement of Theorem 2 are used); the numerical statements of Section 7 of (B).
