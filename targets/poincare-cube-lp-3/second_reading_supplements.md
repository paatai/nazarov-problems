Curated by Paata Ivanisvili

# N207 (poincare-cube-lp-3): second reading of Lemma A and of the supplements 3.1–3.4 of the hostile audit A

Read: `n207_A_audit_hostile.md` (md5 e3d628ec2a91c9e4e63a1914a8192e8f), Sections 3.1–3.4, and for the definitions `targets/poincare-cube-lp-3/constructor_A.md` (md5 4d6fc94962720fbcf6cbe87ea599ddc3). Started 14:09, finished 14:29 Pacific time, 30 December 2026.
Not read: `n207_A_blind_reconstruction.md`. Theorems 1 and 5 of constructor A are used as given (they are not part of this reading).

## Verdict table (final)

| Statement | Verdict | What has to be added |
|---|---|---|
| 3.1 Lemma A: exactly one p* in (1,2) with Lam(p*) = 1; Lam < 1 on [1,p*), > 1 on (p*,2); 1.09 < p* < 1.15 | **VALID** | two lines on strictness and end points (Fix 1, cosmetic) |
| 3.1 Consequences (i), (ii), (iii) | **VALID** | nothing; for (iii) both certificates were re-run (same result) |
| 3.1 Consequence (iv): {G'_p >= 1}, {G_p >= 1} are intervals [p_1,2] | **VALID WITH FIXES** | the operators are not positive: real and complex norms; closedness (Fix 2) |
| 3.2 Proposition B and the expansion of Lam(p) at p = 1 | **VALID** | – |
| 3.3 (a) P, Z not empty; (b) Lam in P | **VALID WITH FIXES** | p = 2 needs one extra line (Fix 3); (b) is complete |
| 3.3 (c) the infimum is attained by one function only | **VALID WITH FIXES** | details of "solves the equation" (Fix 4) |
| 3.3 (d) all functions, constant min_c, every n, 1 < p < infinity | **VALID WITH FIXES** | the proof is right but only sketched; complete text in Fix 5 |
| 3.4 Proposition C (G'_p near p = 1 without oddness) | **VALID WITH FIXES** | proof of k < 1 and of the bound for the outer part (Fix 6); explicit constant C = 4.2 |

No fatal issue, no wrong statement. So the part of the proposed sheet text that rests on 3.1 and 3.2 (Section 6 of the audit: (4)(b), the first claim of (4)(c), formula (E)) has now been confirmed by a second reader.

## 1. Lemma A (3.1): derivation
Notation of the audit: rho = 2 x Gaussian density on (0,inf), (Ah)(x) = int_0^x h, R = Mills ratio, R(0)^2 = pi/2, q = p/(p-1), e = p-1 (the exponential function is written exp).
1. *Lam(p) = |A|^(-p), norm on L^p(rho).* phi odd, h = phi' : |phi| <= A|h|, same numerator. So sup |Ah|_p/|h|_p may be taken over h >= 0. OK.
2. *End points.* p = 1: int Ah rho = int h R rho, so |A|_1 = sup R = R(0), Lam(1) = sqrt(2/pi) (not attained). p = 2: Hermite expansion of odd functions, Lam(2) = 1. So F(s) = log|A|_(1/s) = -s log Lam(1/s) satisfies F(1/2) = 0, F(1) = (1/2) log(pi/2) > 0. A is bounded on L^1(rho) and L^2(rho), one measure for all p, so Riesz–Thorin applies and F is convex on [1/2,1]. For complex h: |Ah| <= A|h|, so real and complex norms agree. OK.
3. *Numbers* (interval arithmetic, and by hand): Lam(1.15) >= 0.85^0.15 M(1.15) = 1.000530, Lam(1.2) >= 1.006329, Lam(1.09) <= 0.987753. OK. By hand for 1.15: 0.575 log(2/pi) + 0.15 log(17/3) = -0.259660 + 0.260190 > 0.

**Fix 1 (text to add in 3.1).** "Put s_1 = 1/1.15, s_2 = 1/1.09; then F(s_1) < 0 < F(s_2). {F <= 0} is an interval that contains 1/2 and s_1, so it contains no s >= s_2. Let s* be its right end; s_1 < s* < s_2. F is continuous on (1/2,1), so F(s*) = 0. By convexity F(s) <= F(s_1)(s-1/2)/(s_1-1/2) < 0 on (1/2,s_1], F(s) <= F(s_1)(s*-s)/(s*-s_1) < 0 on [s_1,s*), and F > 0 on (s*,1]. So p* = 1/s*." (Without the point s_1 a convex F could vanish on a whole interval, and without s_2 it could jump at s = 1.)

(i) and (ii) follow. (iii): Lam(1.115575) < 1 gives p* > 1.115575, Lam(1.11558) >= 1 gives p* <= 1.11558. I re-ran `own_certificate.py` (N/D in [0.9999982008, 0.9999982167] at 1.115575) and `supersolution.py` (Lam >= 1 PROVED at 1.1156 and at 1.11558; not proved at 1.1155, as it must be), and I checked the logic of the second program: tangent-line bound of the cell integrals, tail bound R(x) <= (x^2+2)/(x^3+3x), u' < 0 on a cell if x_(j+1)u_j <= S_j, convexity of u^(q-1) if x^2 <= 4(q-2) (discriminant of (q-2)u'^2 + xuu' + u^2), and Picone with the supersolution w. OK.

**Fix 2 (text to add in (iv)).** "B and (m,h) -> m+Bh are not positive, but the complexification of a real operator T on a real L^p space has the same norm: |a+ib|^p = k_p int_0^(2pi) |a cos t + b sin t|^p dt, so |T(u+iv)|_p^p = k_p int |T(u cos t + v sin t)|_p^p dt <= |T|^p |u+iv|_p^p. For G_p the underlying space is L^p of the measure delta + gamma on the disjoint union of a point and R. So Riesz–Thorin applies, and the two sets are intervals; they contain p = 2. They are closed, because they are the sets of p for which the inequality holds for all bounded Lipschitz phi (these are enough by density), and for such phi both sides are continuous in p."

*By-product.* The chord argument in Section 5 of the audit is right and gives Lam(p) >= (2/pi)^((p*-p)/(2(p*-1))) on [1,p*], which is larger than (2/pi)^((4-3p)/2) for 1 < p < p*.

## 2. Proposition B (3.2): derivation
*Lower bound.* h >= 0 bounded with compact support, Phi = Ah, 0 < D < inf. D = int h(t) (int_t^inf Phi^(p-1) rho) dt (Tonelli), the inner integral is <= D^(1/q) (R rho)(t)^(1/p) (Hoelder with q, p), so D^(1/p) <= int (h rho^(1/p)) R^(1/p) dt <= N^(1/p) (int R^(q/p))^(1/q), q/p = q-1, p/q = p-1: this is (B1). General h: min(h,k) 1_[0,k] increases to h, N and D converge by monotone convergence. OK.
int_0^inf R^(q-1) <= (pi/2) int R^(q-3)(-R') = R(0)^2 R(0)^(q-2)/(q-2) = R(0)^q/(q-2), finite for q > 2, i.e. p < 2. The power -(p-1): R(0)^(-q(p-1)) = R(0)^(-p) = (2/pi)^(p/2) and (q-2)^(p-1) = (2-p)^(p-1) (p-1)^(-(p-1)). OK.
*G = 1-xR-(2/pi)R^2 >= 0.* R' = xR-1 < 0. At a zero of G, 1-xR = (2/pi)R^2 and R' = -(2/pi)R^2, so G' = -R-xR'-(4/pi)RR' = -R+(2/pi)xR^2+(8/pi^2)R^3 = R[(4/pi^2)R^2-(1-2/pi)]. The bracket decreases strictly; at 0 it is 4/pi-1 > 0. x^2 G -> 1-2/pi. If G(x_1) < 0, let a < x_1 < b be the neighbouring zeros: G'(a) <= 0 <= G'(b), but the bracket at b is smaller than at a. Contradiction. OK. (Sampford's theorem also gives it: (1/R)' = (1-xR)/R^2 is nondecreasing, with the value 2/pi at 0.)
*Upper bound.* N <= sqrt(2/pi) w^(-p) (w/p) = M(p)/p, because w^(1-p) = (p-1)^(-(p-1)) (2/pi)^((p-1)/2). D >= 1-sqrt(2/pi) w H_p = 1-e H_p, H_p = int_0^1 (1-(1-s)^p) ds/s (put s = exp(-x/w)). H_p is concave in p, H_1 = 1, H'_1 = pi^2/6-1 = 0.645, so H_p <= p for p >= 1, and p(1-ep) = 1-2e^2-e^3 > 0 for e <= 1/2. phi'(x) = exp(-|x|/w)/w is uniformly continuous, so Theorem 1 applies. OK.
*Expansion.* (2-p)^(p-1) = exp(e log(1-e)) = 1-e^2+O(e^3); M(p) = sqrt(2/pi) exp(e[log(1/e)-(1/2)log(pi/2)]). OK.

## 3. Additions to Theorem 5 (3.3)
**(a), (b).** Right for 1 < p < 2. **Fix 3:** "For p = 2 the integral in (B1) diverges; but there lam = 1 has the solution u = 1, phi = x, so 1 is in P." (The alternative argument with c_p > 0 and Theorem 1 covers p = 2 as well.) With (b), P = (0,Lam] and Z = (Lam,inf), as the sheet text (4)(a) says; u changes sign at its first zero because u' = -lam phi^(p-1) < 0 there.

**(c). Fix 4 (details).** "Let p > 1 and let phi be a minimizer; it exists because int_0^inf x Phi^p rho <= p N^(1/p) D^(1/q) (integrate by parts, the boundary term is <= 0) gives tightness, bounded sets of W^(1,p) are equicontinuous on compact sets, and N is weakly lower semicontinuous. With Phi = A|phi'| we have |phi| <= Phi and the same N, so minimality gives |phi| = Phi; Phi is nondecreasing, so phi does not change its sign on (0,inf) and phi = +-Phi. For eta in W^(1,p) with eta(0) = 0 the Euler equation is int u eta' rho = Lam int Phi^(p-1) eta rho, u = (Phi')^(p-1). The test functions eta(t) = min(1,(t-x)_+/eps), eps -> 0, give rho(x)u(x) = Lam int_x^inf Phi^(p-1) rho > 0 for every x >= 0. So u is continuous, u(0) > 0, Phi' > 0, and (Phi,u) is a solution of the initial value problem of Theorem 5; by its uniqueness and homogeneity Phi is a multiple of phi_Lam."

**(d). Fix 5 (complete proof).** Let 1 < p < inf, m_p(phi) = min_c int |phi-c|^p dgamma, lam_0 = inf int |phi'|^p dgamma / m_p(phi). Lam(p) >= lam_0 because c = 0 is optimal for odd phi (convexity in c). For lam_0 >= Lam(p):
1. *Reduction.* By Ehrhard's theorem (and density of Lipschitz functions) it suffices to treat n = 1 and phi nondecreasing; m_p depends only on the law of phi.
2. *Minimizer.* Take phi_k nondecreasing, c = 0 optimal, int |phi_k|^p = 1, int (phi_k')^p -> lam_0. Then phi_k(0) is bounded (phi_k is bounded in W^(1,p)(-1,1)), and int_0^inf x|phi_k|^p g <= g(0)|phi_k(0)|^p + p int |phi_k|^(p-1) phi_k' g <= const, the same on (-inf,0). As in (c) a subsequence converges in L^p(gamma) to a nondecreasing minimizer phi, with c = 0 optimal; so psi = |phi|^(p-2)phi has int psi dgamma = 0.
3. *Euler equation.* m_p(phi+t eta) <= int |phi+t eta|^p, and by convexity int |phi+t eta-c|^p >= int |phi|^p + p int psi (t eta-c) = 1+pt int psi eta for every c. So the derivative at t = 0 is p int psi eta dgamma, and int u eta' dgamma = lam_0 int psi eta dgamma for all eta in W^(1,p)(gamma), u = (phi')^(p-1). The test functions of (c) give g(x)u(x) = lam_0 int_x^inf psi g. psi is nondecreasing, not 0, with mean 0, so the right side is > 0 for every x. Hence phi is C^1, phi' > 0, and phi has exactly one zero x_0.
4. *Half-lines.* Let lam_1(a) = inf int_a^inf |zeta'|^p g / int_a^inf |zeta|^p g over zeta(a) = 0. eta = max(phi,0) in step 3 gives int_(x_0)^inf (phi')^p g = lam_0 int_(x_0)^inf phi^p g, so lam_1(x_0) <= lam_0; Picone's inequality with w = phi gives >=. The same for -phi(-x) on (-x_0,inf). So lam_1(x_0) = lam_0 = lam_1(-x_0).
5. *lam_1 increases strictly.* For a < b extension by 0 gives lam_1(a) <= lam_1(b). In case of equality the extended minimizer for b would be a minimizer for a; but as in (c) a minimizer for a has a positive derivative on all of (a,inf). Contradiction.
6. So x_0 = -x_0 = 0 and lam_0 = lam_1(0) = Lam(p). QED

## 4. Proposition C (3.4): derivation
*Representation.* psi-(mean of psi) has mean 0 and int (phi-m) dgamma = 0, so D = int (phi-m)(psi-psibar) dgamma = int phi' K dx, K(x) = int_x^inf (psi-psibar) dgamma. (Write phi-phi(0) as an integral of phi' >= 0; Fubini is allowed because |phi-phi(0)||psi-psibar| is integrable by Hoelder.) With v = gamma(-inf,x): K = (1-v)(A_+-psibar) = v(1-v)(A_+-A_-), so T psi = K/g = (pi/2)^(1/2) k B. OK. Test: phi = arctan(3(x-0.4))+x/5, p = 1.2: D = 1.116709527 = int phi' K dx.
*From the claim to the Proposition.* D <= N^(1/p) (pi/2)^(1/2) |kB|_q, |kB|_q^q <= C_0 D/q, so N/D >= (2/pi)^(p/2) (q/C_0)^(p-1); q >= 1/(p-1). OK. p <= 3/2 is q >= 3.
*Inner part, v in [1/4,3/4].* Jensen: B^q <= (|A_+|^q+|A_-|^q)/2 <= D/(2v(1-v)). For v > v_0: 0 <= A_+ <= (4D)^(1/q), -A_- <= t(D/v_0)^(1/q), t = v_0/v. If v_0 >= 1/8: B <= (8D)^(1/q)(1+t)/2 and (1+t)/2 = 1-(v-v_0)/(2v) <= exp(-(2/3)(v-v_0)); integral <= 12D/q. If v_0 < 1/8: t <= 1/2, t(D/v_0)^(1/q) = t^(1-1/q)(D/v)^(1/q) <= (8D)^(1/q)/2, so B^q <= 8D(3/4)^q. The case v < v_0 is the reflection v -> 1-v, y -> -y. So the inner part is at most 24D/q if v_0 is in [1/8,7/8], and at most 4(3/4)^q D <= 5.2D/q otherwise. OK.

**Fix 6 (text to add: k and the outer part; explicit constant).** "Let Phi(x) = gamma(-inf,x), Phi* = 1-Phi, c = 2(2/pi)^(1/2), k = c Phi Phi*/g. *k is even and decreases strictly on [0,inf) from k(0) = 1 to 0.* Indeed (log k)' = m/(Phi Phi*) with m = x Phi Phi* + g(Phi*-Phi); m' = n := Phi Phi*-2g^2; n' = g b, b = Phi*-Phi+4xg; b' = (2-4x^2)g. On [0,inf) b starts at 0, increases on [0,2^(-1/2)] and then decreases to -1; so b is first > 0, then < 0. n(0) = 1/4-1/pi < 0, n first increases, then decreases to 0; so n is first < 0, then > 0. m(0) = 0 and m -> 0 at infinity, m first decreases, then increases; so m < 0 on (0,inf). Also k <= cR(x) <= c/x.
*Outer part.* Let x_1 = 0.6745 (Phi(x_1) = 3/4), kappa = k(x_1) = 0.9416. By Jensen's bound and g/(2v(1-v)) = (2/pi)^(1/2)/k the part of int (kB)^q dv with v outside [1/4,3/4] is at most D(2/pi)^(1/2) int_(|x|>=x_1) k^(q-1) dx <= kappa^(q-3) D (2/pi)^(1/2) 2 (kappa^2(2-x_1)+c^2/2) <= 3.91 kappa^(q-3) D <= 29D/q for q >= 3. So the claim holds with C_0 = 24+29 = 53, and
 G'_p >= sqrt(2/pi) exp((p-1)[log(1/(p-1))-4.2]) for 1 < p <= 3/2 (log 53+(1/2)log(pi/2) = 4.196)."
(The integral of k^(q-1) needs q > 2; "exponentially small" is right, but it uses k < 1 off v = 1/2 *and* the decay k <= c/x.)

*Remark.* T is the adjoint of the operator h -> phi-int phi dgamma of 3.1 (iv) (there also called B), so sup q|kB|_q^q/D = q(2/pi)^(q/2) (G'_p)^(-(q-1)): the claim is equivalent to the Proposition. With Lam(p) in place of G'_p this is 1.2114, 1.1559, 1.0751, 1.0459 for q = 3, 5, 12, 20 and tends to 1; this explains the numbers 1.15 (q = 5) and 1.00 (q = 300) in the audit.

## 5. Numerical tests (own programs with `outputs.txt`, folder `n207_LemmaA_second_reading_code/`)
| Test | Result |
|---|---|
| Lam(p), inverse iteration in x = e^tau (other method than both earlier ones), 12 exponents | agrees with the table of constructor A to all printed digits (max. difference 5*10^(-9)) |
| Lemma A: F on 120 points, p from 1.012 to 3 | all second differences > 0; exactly one sign change on (1/2,1) |
| Proposition B at 100 exponents in [1.012,1.995] | no violation; (Lam/M-1)/e^2 from 0.084 to 0.570 |
| 3.3 (c): four random starts, p = 1.1, 1.4, 1.8, 3 | the same eigenvalue up to 10^(-14) |
| 3.3 (d): lam_1(a) for 13 values of a in [-3,3], p = 1.1, 1.3, 1.8, 3 | strictly increasing |
| 3.3 (d): three non-symmetric starts, same p | all end at x_0 = 0 with ratio Lam(p) up to 10^(-6) |
| 3.3 (d): 4000 random functions, not monotone, not odd | smallest ratio/Lam(p) = 1.007 |
| 3.4: each inequality on 24000 random nondecreasing y (3 degenerate ones left out), q = 3, …, 100 | no violation |
| 3.4: G'_p from non-odd starts, q = 12, 20 | tends to the odd value; the remaining offset is proportional to the mesh size (halving test) |

Not checked: Theorems 1 and 5 (used as given); the original papers of Ehrhard and Sampford (quoted from memory); novelty. arXiv:2609.01269 was looked up: its Section 3 is "The eigenvalue problem on half-lines" (Robin condition), as the audit says.
