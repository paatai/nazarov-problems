Curated by Paata Ivanisvili

# N156: the Bernstein constant mu(p) as a function of the exponent p
## Real-analyticity on (0, infinity), a p log p singularity at p = 0, and the exact exponentially small correction at infinity

Constructor A, sixteenth pass, area A2. Started 14:35 PT, target fixed 14:44 PT, first complete version 15:01 PT, this version 15:07 PT, Monday 21 December 2026.

**Status: PARTIAL.** No closed form of mu(p) is found, and none is excluded for a single p such as p = 1. Three exact statements about the function mu are proved. Put

  R(p) = pi mu(p) / (Gamma(p) |sin(pi p/2)|),  p > 0, p not an even integer.

1. (p -> 0) mu(p) = 1/2 - (p/4) log(e/(2p)) + O(p^2 log^2(1/p)). The value 1/2 is Bernstein's (1938, p. 190); the second term is not in his paper and is new as far as we can tell. Consequence: no formula for mu(p) near p = 0 can be built
rationally from functions that are meromorphic at p = 0 (Gamma, zeta, powers c^p, sines, ...): a closed form in p must contain a singularity of the type p log p.
2. (0 < p < infinity) R extends to a positive **real-analytic** function on (0, infinity), also through the even integers (continuity was known to Bernstein). So mu is real-analytic on each (2k, 2k+2), and the sign-changing function M(p) = Gamma(p) sin(pi p/2) R(p)/pi,
|M| = mu, is real-analytic on (0, infinity). By 1 it is not analytic at p = 0. The alternation points of the extremal function are real-analytic in p as well.
3. (p -> infinity) 3^p (R(p) - lambda(p)) -> **3/16**, where lambda(p) is the top eigenvalue of an explicit positive integral operator of trace 1. That R - lambda is exponentially small is a claim of an unrefereed
2026 deposit (H. Wu), with the bound 3^{-p}(1 + o(1)); the exact constant is new. The proof here is independent of that text.

**Dependence.** Theorems 2 and 3 use the structure theorem for N155 (`targets/bernstein-extremal-structure/constructor_A.md`, audited and reconstructed). Theorem 1 does not use it; it needs only Bernstein's identity mu(p) = A(p).
**Not claimed:** a closed form; anything about mu(1) alone; the 1/p-expansion of R at infinity, the log-convexity statement and the bound R - lambda <= 3^{-p} + ... (all in Wu's deposit, see Section 8).

---

## 1. Claim ledger

| # | Claim | Tag |
|---|---|---|
| T1 | mu(p) = 1/2 - (p/4) log(e/(2p)) + O(p^2 log^2(1/p)) as p -> 0+, with explicit constants (3.1) | [proved] |
| C1 | mu agrees on no interval (0, eps) with a function meromorphic at 0 | [proved] |
| T2 | R extends real-analytically and positively to (0, infinity); alternation points real-analytic | [proved], uses N155 |
| C2 | mu(p)/\|p-2k\| -> Gamma(2k) R(2k)/2 = dist(x^{2k} log\|x\|, entire functions of exponential type <= 1) as p -> 2k | [proved], uses N155 |
| T3 | 3^p (R(p) - lambda(p)) -> 3/16 as p -> infinity | [proved], uses N155 |
| N | values of R and lambda, small-p formula, first-order form of T3 up to p = 60 | [numerical] |
| - | closed form of mu(p) | not obtained |

---

## 2. Setting

**2.1 Notation.** H = {Im z > 0}. For p > 0: E_n(p) = error of best uniform approximation of |x|^p on [-1,1] by polynomials of degree <= n, mu(p) = lim n^p E_n(p) (p not an even integer).
E_1 = entire functions of exponential type <= 1; B = those that are bounded on R, with the sup norm on R. For g in B: |g(x+iy)| <= ||g|| e^{|y|} (Boas, Entire Functions, Thm 6.2.4); hence B is closed under uniform convergence on R.
Bernstein: mu(p) = A(p) := inf { sup_R | |x|^p - F | : F in E_1 } (also N155, Theorem 1(a)).

**2.2 A normalized function (up to a factor and a multiple of cos x this is Bernstein's F_p, 1938, formula (38); used also by Wu).** For Re p > 0 put F_p(x) = p int_1^infinity t^{-p-1} cos(tx) dt, x real. F_p is even, |F_p| <= |p|/Re p, F_p(0) = 1, and p -> F_p is analytic with values in the bounded continuous functions on R.
*For p > 0 not an even integer, F_p(x) + kappa_p |x|^p is an even real function of class E_1, kappa_p = pi/(2 Gamma(p) sin(pi p/2)).*
Proof. Let 2m < p < 2m+2 and T(y) = sum_{k<=m} (-1)^k y^{2k}/(2k)!. Then F_p(x) = p int_0^infinity [cos tx - T(tx)] t^{-p-1} dt - p int_0^1 [cos tx - T(tx)] t^{-p-1} dt + p int_1^infinity T(tx) t^{-p-1} dt. The third term is a polynomial, the second is entire of exponential type <= 1. The first is
|x|^p p Gamma(-p) cos(pi p/2) (for 0 < p < 2 Gradshteyn-Ryzhik 3.823; for larger p integrate by parts 2m times), and Gamma(-p) Gamma(p+1) = -pi/sin(pi p) gives p Gamma(-p) cos(pi p/2) = -kappa_p. (Check: p = 1, x > 0: F_1 = cos x - x(pi/2 - Si x).) []

So F -> G = F_p + kappa_p |x|^p - kappa_p F is a bijection from {F in E_1 : |x|^p - F bounded} onto B, and F_p - G = -kappa_p(|x|^p - F). With **d(p) := dist(F_p, B)**, p > 0 (all p),

  (2.1) d(p) = |kappa_p| mu(p), i.e. R(p) = 2 d(p) for p not an even integer. We *define* R(p) = 2 d(p) for all p > 0.

d is continuous, since |d(p) - d(q)| <= ||F_p - F_q||. d(p) > 0 for every p > 0: otherwise F_p would be in B, whose elements have spectrum in [-1,1], but the Fourier transform of F_p is a non-zero multiple of |xi|^{-p-1} on |xi| > 1.

**2.3 F_p off the origin.** For x > 0 rotate the contour, t = 1 + is: F_p(x) = (e^{ix} g_p(x) + e^{-ix} g_p^*(x))/2 with g_p(x) = ip int_0^infinity (1+is)^{-p-1} e^{-sx} ds, g_p^*(x) = -ip int_0^infinity (1-is)^{-p-1} e^{-sx} ds. The right side is analytic in (x,p) for Re x > 0, Re p > 0.
For p in a compact subset of {Re p > 0} and x in S_delta = {Re x >= delta, |Im x| <= 1}: |F_p(x)| <= C/|x|, |F_p(x) - F_q(x)| <= C|p-q|/|x|, and the same for the x-derivatives in a slightly smaller set (Cauchy).

**2.4 What is used from N155** (p > 0 not an even integer; sigma = (-1)^{[p/2]}, L = mu(p)/|sin(pi p/2)| = Gamma(p) R(p)/pi).
(S1) The best approximant F of |x|^p in E_1 is unique, and |x|^p - F(x) = -sigma mu(p) cos phi(|x|), where phi(0) = 0 and phi(x) = x + pi - (2/pi) int_0^infinity arctan(t/x) dv(t) for x > 0. Here v is continuous on [0,infinity), real-analytic on (0,infinity), v(0) = 0, v' > 0, v(infinity) = pi. (Theorem 1(a),(b),(d), Corollary 6.)
(S2) There is u, u(x) > x for x > 0, with L sin v(x) sinh u(x) = x^p for x > 0. (Theorem 1(c), Corollary 6.)
(S3) psi(z) = z + i pi - (1/pi) int_R rho(t) dt/(t-z), rho = pi - v extended evenly, maps H into H, is continuous on the closed half-plane, and psi(x) = u(x) + i v(x), x > 0; rho decays exponentially. Moreover psi(z) = z + (1/pi) int_0^infinity log((t+z)/(t-z)) dv(t), z in H. (Theorem 1(e), proof of Corollary 6.)

**Lemma A.** Let 0 = x_0 < x_1 < ... with x_j - pi(j-1) -> 0. If g in B is real on R and (-1)^j g(x_j) >= 0, (-1)^j g(-x_j) >= 0 for all j >= 0, then g = 0.
*Proof* (N155, Lemmas 9.1 and 9.2; the statement is related to a theorem of Akhiezer, 1965, see the audit of N155). Suppose g is not 0. The 2k+1 points -x_k < ... < x_0 < ... < x_k carry weakly alternating signs, so g has at least 2k zeros in [-x_k,x_k], with multiplicity (N155, Lemma 9.2). Let n(t) be the number of zeros in |z| <= t. Jensen's formula and |g(x+iy)| <= ||g||e^{|y|} give int_1^r n(t)dt/t <= 2r/pi + C.
Put h_k = |x_{k+1} - pi k| -> 0, r = pi J + 1. For large J, int_1^r n(t) dt/t >= 2 sum_{k=1}^{J+1} log(r/max(1,x_k)) >= 2 log J + 2 sum_{k=1}^J [log(J/k) - h_k/(pi k)] - C >= 2J + log J - o(log J) - C, by Stirling's formula. The upper bound is 2J + C: contradiction. []

---

## 3. The behaviour at p = 0

**Theorem 1.** Let l = l(p) = (1/2) log(e/(2p)). There is p_1 > 0 such that for 0 < p < p_1

  (3.1) -(5/4) p^2 l <= mu(p) - [1/2 - (p/2) l] <= 46 p^2 l^2.

In particular mu(p) = 1/2 - (p/4) log(e/(2p)) + O(p^2 log^2(1/p)) as p -> 0+.

*Conventions for the proof.* p_1 is so small that p_1 <= 1/(2e) and p l <= 1/100 for p < p_1; then l >= 1. c_p = (2/pi) sin(pi p/2) <= p. For x > 0 let r(x) = int_0^infinity t^{p-1} (1 - t/sinh t) dt/(x^2+t^2). We use 0 <= 1 - t/sinh t <= min(t^2/6, 1)
(compare the Taylor coefficients of sinh t - t and (t^2/6) sinh t: 1/(2n+1)! <= 1/(6(2n-1)!), n >= 1), and int_0^infinity t^{p-1} dt/(x^2+t^2) = x^{p-2} pi/(2 sin(pi p/2)) = x^{p-2}/c_p. Hence

  (3.2) c_p int_0^infinity t^p dt/((x^2+t^2) sinh t) = x^{p-2} - c_p r(x).

Bounds for r: for 0 < x <= 1, r(x) <= (1/6) int_0^1 t dt/(x^2+t^2) + int_1^infinity t^{p-3} dt <= (1/12) log(1 + 1/x^2) + 1. For x >= 1, r(x) <= 1/(12 x^2) + int_1^infinity t^{p-1}dt/(x^2+t^2) <= 1/(12x^2) + x^{p-2}(1 + log x)
(split at t = x and use t^{p-1} <= x^p/t for 1 <= t <= x); so x r(x) <= 1/12 + x^{-1/2}(1 + log x) <= 1.3 for x >= 1.

**3.1 Lower bound.** Let 0 < a < pi and omega(z) = (1 - z^2/a^2) sin z; its zeros 0, +-a, +-pi k are simple and omega'(0) = 1, omega'(+-a) = -(2/a) sin a, omega'(+-pi k) = (-1)^{k+1}(pi^2k^2/a^2 - 1). Put Lambda(g) = sum_{omega(y)=0} g(y)/omega'(y). Its total mass is, by the partial fractions of cot,
N = 1 + a/sin a + 2 sum_k a^2/(pi^2k^2 - a^2) = 1 + a/sin a + (1 - a cot a) = 2 + a tan(a/2).
Let F in E_1 with g = F - |x|^p bounded. Then |F(x)| <= C(1+|x|)^p on R, so |F(z)| <= C'|z+i|^p e^{|Im z|} in Im z >= 0 (Phragmen-Lindelof) and similarly below. On the squares with sides Re z, Im z = +-(m+1/2)pi we have |omega(z)| >= c|z|^2 e^{|Im z|}. As p < 1, the integral of F/omega over them tends to 0, so Lambda(F) = 0 (all series converge absolutely).
Integrate z^p/omega(z) (principal branch) along iR and close to the right: with J = int_0^infinity t^p dt/((1+t^2/a^2) sinh t),

  sum_{omega(y)=0, y>0} y^p/omega'(y) = -(1/(2 pi i)) int_{-i infinity}^{i infinity} z^p dz/omega(z) = -(1/pi) sin(pi p/2) J.

(On z = it the integrand times dz is e^{i pi p/2} t^p dt/((1+t^2/a^2) sinh t), on z = -it it is -e^{-i pi p/2} times the same.) So Lambda(g) = -Lambda(|x|^p) = c_p J > 0, and |Lambda(g)| <= N sup|g|. Hence for all 0 < p < 1 and 0 < a < pi

  (3.3) mu(p) >= c_p J/(2 + a tan(a/2)).

Take a^2 = 2p. By (3.2), c_p J = a^2 (a^{p-2} - c_p r(a)) = a^p - c_p a^2 r(a) >= (2p)^{p/2} - 2p^2[(1/12)log(1 + 1/(2p)) + 1] >= 1 + (p/2) log(2p) - 2p^2 (l/6 + 1) >= 1 + p/2 - p l - (7/3) p^2 l, since log(2p) = 1 - 2l and log(1+1/(2p)) <= 2l.
As tan y <= y + 0.6 y^3 on [0,1], N <= 2 + a^2/2 + 0.075 a^4 = 2 + p + 0.3 p^2. Finally (2 + p + 0.3p^2)(1/2 - (p/2) l) <= 1 + p/2 - p l + 0.15 p^2. So mu(p) - (1/2 - (p/2)l) >= -((7/3) p^2 l + 0.15 p^2)/N >= -(5/4) p^2 l. []

**3.2 Upper bound.** Put e_0 = 1/2 - (p/2) l, b = 2 e_0 = 1 - p l, and

  F(x) = b sin x/x + sum_{k>=1} (-1)^k (pi k)^p 2x sin x/(x^2 - pi^2k^2) - e_0 cos x.

The series converges locally uniformly in C (terms O(k^{p-2})), so F is entire and even. F is in E_1: if |Im z| >= 1 or Re z = (n+1/2)pi, n an integer, then |z -+ pi k| >= 1 for all k, sum_k k^p |2z|/|z^2-pi^2k^2| <= C(1+|z|)^2, and so |F(z)| <= C(1+|z|)^2 e^{|Im z|};
by the maximum principle in the rectangles {(n-1/2)pi <= Re z <= (n+1/2)pi, |Im z| <= 1} this holds (with another C) in the whole plane.
*Error formula.* For x > 0, x not in pi Z, let K(z) = (z^p/sin z) 2x/(z^2-x^2). The residues in Re z > 0 are x^p/sin x at x and (-1)^k (pi k)^p 2x/(pi^2k^2-x^2) at pi k. Closing the integral over iR to the right, and using that on z = +-it the values combine to -2x(e^{i pi p/2} - e^{-i pi p/2}) t^p/((x^2+t^2) sinh t):
x^p/sin x - sum_k (-1)^k (pi k)^p 2x/(x^2-pi^2k^2) = c_p x int_0^infinity t^p dt/((x^2+t^2) sinh t). With (3.2) we get for D(x) = x^p - F(x), x > 0 (by continuity also at pi Z),

  (3.4) D(x) = e_0 cos x + (x^p - b)(sin x)/x - c_p r(x) x sin x,  D(0) = -F(0) = -(b - e_0) = -e_0.

*x >= 1.* D = e_0 cos x + B sin x with B = (x^p - b)/x - c_p x r(x). Here x r(x) <= 1.3, and |x^p - b|/x <= (p x^p log x + p l)/x <= p(2/e) + p l <= 2 p l (as x^{-1/2} log x <= 2/e). So |B| <= 3.3 p l and |D| <= (e_0^2 + B^2)^{1/2} <= e_0 + B^2/(2e_0) <= e_0 + 12 p^2 l^2.
*0 < x <= 1, lower estimate.* Since b = 2e_0, D + e_0 = -e_0(1 - cos x) + 2e_0(1 - sin x/x) + x^p sin x/x - c_p r(x) x sin x >= -x^2/4 + (5/6)x^p - p x^2[1 + (1/12) log(1+1/x^2)]. Here x^p >= x >= x^2, and x log(1+1/x^2) <= x log 2 + 2x log(1/x) <= 1.5. So D + e_0 >= x(5/6 - 1/4 - p - p/8) > 0.
*0 < x <= 1, upper estimate.* r >= 0. If x^p <= b then D <= e_0 cos x <= e_0. Let x^p > b. Then p log(1/x) <= -log(1 - p l) <= 2 p l, D <= e_0 cos x + x^p - b, x^p <= 1 + p log x + (p log x)^2/2 <= 1 + p log x + 2p^2l^2 and cos x <= 1 - x^2/2 + x^4/24. Since e_0/2 = 1/4 - p l/4,

  D <= e_0 + p l + [p log x - x^2/4] + (p l/4) x^2 + x^4/48 + 2p^2l^2.

The bracket is maximal at x^2 = 2p, with the value (p/2)(log(2p) - 1) = -p l. If x^2 <= 40 p l this gives D <= e_0 + (10 + 1600/48 + 2) p^2l^2 <= e_0 + 46 p^2l^2. If 40 p l < x^2 <= 1, then p log x <= 0 and -x^2/4 + (p l/4)x^2 + x^4/48 <= -0.22 x^2 <= -8 p l, so D <= e_0.
Altogether sup_R |D| <= e_0 + 46 p^2 l^2, and mu(p) = A(p) <= sup|D|. []

**Corollary 1.** (mu(p) - 1/2)/(p log p) -> 1/4 as p -> 0+. Hence no function that is meromorphic in a neighbourhood of 0 coincides with mu on an interval (0,eps). In particular mu(p) is not, on any interval (0,eps), a rational expression with constant coefficients in functions meromorphic at p = 0,
such as Gamma(ap+b), zeta(ap+b), c^p, sin(cp), or any function meromorphic at 0.
*Proof.* A meromorphic f with f = mu on (0,eps) has the limit 1/2 at 0, so it is analytic at 0 and (f(p) - 1/2)/p is bounded. But (mu(p) - 1/2)/p -> -infinity. []

(Expressions like (1/2)(2p/e)^{p/2} have the right expansion up to O(p^2 log^2(1/p)). The corollary says nothing about the number mu(1).)

---

## 4. Real-analyticity

**Theorem 2.** R(p) = 2 dist(F_p, B) is a positive real-analytic function on (0, infinity), and R(p) = pi mu(p)/(Gamma(p)|sin(pi p/2)|) if p is not an even integer. The best approximant G_p of F_p in B is unique for every p > 0; the points 0 = x_0(p) < x_1(p) < ... where |F_p - G_p| attains its maximum on [0,infinity)
are real-analytic functions of p in (0,infinity).

**Lemma 4.1.** For every p > 0 there is exactly one G_p in B with ||F_p - G_p|| = d(p), and there is a probability measure nu_p on (0,infinity) such that

  F_p(x) - G_p(x) = d(p) cos phi_p(|x|),  phi_p(0) = 0,  phi_p(x) = x + pi - 2 int_0^infinity arctan(t/x) d nu_p(t) (x > 0).

For every compact I in (0,infinity) there is C_I with int t d nu_p(t) <= C_I for p in I.
*Proof.* (a) *p not an even integer.* By (2.1), (S1) and sgn kappa_p = sigma the first statement holds with nu_p = dv/pi, and G_p is unique. For p in I the number L = Gamma(p) R(p)/pi is bounded below by some c_I > 0 (R is continuous and positive). By (S2), sin v(x) <= x^p/(c_I sinh x). Choose X_I such that the right side is < 1/2 for x >= X_I, p in I.
Then v is not pi/2 on [X_I,infinity), and v -> pi, so v > pi/2 there and pi - v(x) <= (pi/2) x^p/(c_I sinh x). Hence int t dnu_p = (1/pi) int_0^infinity (pi - v) dx <= X_I + (1/2)int_{X_I}^infinity x^p dx/(c_I sinh x) <= C_I.
(b) *p = 2k.* Let p_n -> 2k, p_n not even, p_n >= 3/2, all in a compact I. For x <= 1, sin v(x) <= x^{p_n-1}/c_I <= x^{1/2}/c_I, which is < 1/2 for x < x_I = min(1, c_I^2/4); since v(0) = 0, v <= (pi/2)x^{1/2}/c_I on (0,x_I). With (a) this shows that the nu_{p_n} are tight on (0,infinity). Along a subsequence nu_{p_n} -> nu weakly, nu a probability measure on (0,infinity) with
int t dnu <= C_I, so phi_{p_n}(x) -> phi(x) for x > 0 (arctan(t/x) is bounded and continuous in t). The G_{p_n} are bounded by 2 on R, so a further subsequence converges locally uniformly in C to some G in B. As F_{p_n} -> F_{2k} uniformly and d(p_n) -> d(2k), F_{2k} - G = d(2k) cos phi(|x|), and phi(0+) = 0 by dominated convergence.
(c) *Uniqueness for p = 2k.* phi is real-analytic on (0,infinity), phi'(x) = 1 + 2 int t dnu(t)/(x^2+t^2) > 1 and 0 <= x + pi - phi(x) <= 2C_I/x. So x_j = phi^{-1}(pi j) satisfies x_0 = 0 and 0 <= x_j - pi(j-1) <= 2C_I/x_j -> 0. Let G' in B with ||F_{2k} - G'|| <= d = d(2k). For g = Re-part of G' (g(z) = (G'(z) + conj G'(conj z))/2) minus G:
(-1)^j g(+-x_j) = d - (-1)^j (F_{2k} - Re G')(+-x_j) >= 0, so g = 0 by Lemma A. Then the function G'' = (G'(z) - conj G'(conj z))/(2i) in B, which equals Im G' on R, satisfies (F_{2k}-G)^2 + (G'')^2 <= d^2 on R, so it vanishes at all +-x_j and is 0 by Lemma A. []

The facts phi_p' > 1 and 0 <= x + pi - phi_p(x) <= 2C_I/x hold for all p > 0 (same formula). From now on x_j(p) = phi_p^{-1}(pi j); these are the points in Theorem 2.

**4.2 The space PW.** PW = B intersected with L^2(R), norm of L^2(R); PW_e = even functions in PW. Facts: (i) ||h||_infinity <= C||h||, ||h'|| <= ||h||; (ii) if the real points y_j satisfy |y_i - y_j| >= c > 0 (i != j), then sum_j sup_{|z-y_j|<=1} |h(z)|^2 <= C(c)||h||^2 (|h|^2 is subharmonic; use means over unit discs and
int_{|Im z|<2} |h|^2 <= C||h||^2, Plancherel-Polya); the same for h'; (iii) h -> (h(pi k))_{k in Z} is an isomorphism of PW onto l^2(Z) (sampling theorem).

**Lemma 4.2.** h_p := G_p - d(p) cos x is in PW_e, and p -> (h_p, d(p)) is continuous from (0,infinity) to PW_e x R.
*Proof.* For x >= 1 and p in I: h_p(x) = F_p(x) - d(p)[cos phi_p(x) + cos x], so |h_p(x)| <= C'_I/x by 2.3 and Lemma 4.1. If p_n -> p_0, every subsequence of G_{p_n} has a locally uniformly convergent subsequence; the limit G is in B and ||F_{p_0} - G|| <= lim d(p_n) = d(p_0), so G = G_{p_0} by uniqueness. With the common bound C'/(1+|x|) this gives convergence in L^2. []

**4.3 The equation.** Fix p_0 > 0 and write d_0, phi_0, h_0, x_j for d(p_0), phi_{p_0}, h_{p_0}, x_j(p_0); D_0 = F_{p_0} - G_{p_0}. D_0 is analytic in Re z > 0 and bounded, with all derivatives, on {Re z >= x_1/4, |Im z| <= 1/2}. For j >= 1: D_0(x_j) = (-1)^j d_0, D_0'(x_j) = 0, |D_0''(x_j)| = d_0 phi_0'(x_j)^2 >= d_0.
The gaps x_{j+1} - x_j are positive and tend to pi. So there is a small rho > 0 (rho < x_1/8, rho < 1/4, 4 rho < all gaps, 2 rho sup|D_0'''| <= d_0/2) such that in the discs U_j = {|z - x_j| < rho}, j >= 1: |D_0'| >= (3/4) d_0 rho on the boundary, and x_j is the only zero of D_0' in U_j.
For (h,d,p) in a small neighbourhood V of (h_0,d_0,p_0) in (complex) PW_e x C x C let D(z) = F_p(z) - d cos z - h(z), Re z > 0. By 2.3 and 4.2, D - D_0 and its first two derivatives are uniformly small on the union of the discs of radius 2 rho. By Rouche's theorem D' has exactly one zero xi_j in U_j; it is simple. Let
c_j = D(xi_j) = (1/(2 pi i)) int_{bd U_j} D D''/D' dz, and

  Psi_0 = 1 - 2d - h(0),  Psi_j = (-1)^j c_j - d (j >= 1),  Psi(h,d,p) = (Psi_j)_{j>=0}.

Psi_0 = 0 means D(0) = d (as F_p(0) = 1). So Psi = 0 says that D takes the values (-1)^j d at 0 and at its critical points xi_j.

*Claim 1: Psi is an analytic map from V to l^2.* Each c_j is analytic in (h,d,p) (the integrand is). Write D = D_0 + a - (d-d_0) cos z, a = (F_p - F_{p_0}) - (h - h_0). By 2.3 and 4.2(ii) the numbers a_j = sup_{|z-x_j|<=2rho} (|a|+|a'|) form an l^2-sequence with norm <= C(|p-p_0| + ||h-h_0||).
Since x_j - pi(j-1) = O(1/j): |(-1)^j cos x_j + 1| = 1 - cos(x_j - pi(j-1)) = O(j^{-2}) and |sin x_j| = O(1/j). So (-1)^j D(x_j) - d = (-1)^j a(x_j) - (d-d_0)[(-1)^j cos x_j + 1] and D'(x_j) = a'(x_j) + (d-d_0) sin x_j are l^2-sequences, bounded on V. In U_j, |D''(z) - D_0''(x_j)| <= (3/4)d_0, so |x_j - xi_j| <= (4/d_0)|D'(x_j)|, and
|c_j - D(x_j)| <= C|x_j - xi_j|^2 <= C'|D'(x_j)|^2. So Psi(V) is a bounded subset of l^2. A locally bounded map into l^2 with analytic coordinates is analytic (its pairings with finitely supported vectors are analytic, those with all vectors of l^2 are locally uniform limits of these; then Dunford's theorem).

*Claim 2: T = the derivative of Psi in (h,d) at (h_0,d_0,p_0) is an isomorphism of PW_e x C onto l^2.* Since c_j is a critical value, its derivative in the direction (eta,eps) is (-eta - eps cos)(x_j). So

  T(eta,eps) = ( -2 eps - eta(0); ((-1)^{j+1} eta(x_j) - eps[(-1)^j cos x_j + 1])_{j>=1} ).

Compare with V_0(eta,eps) = ( -eta(0); -eps; ((-1)^{j+1} eta(pi(j-1)))_{j>=2} ), an isomorphism onto l^2 by 4.2(iii) for even functions. T - V_0 is compact: the coordinates 0 and 1 have finite rank; for j >= 2 the term eps[(-1)^j cos x_j + 1] has rank one, and |eta(x_j) - eta(pi(j-1))| <= |x_j - pi(j-1)| sup|eta'| over the interval between, so by 4.2(ii) this part is a norm limit of
finite-rank operators, because x_j - pi(j-1) -> 0. So T is a Fredholm operator of index 0, and it is enough to show that it is injective. Let T(eta,eps) = 0. T has real coefficients, so we may assume eta real on R and eps real. Let g = eta + eps cos x in B. Then g(0) = eta(0) + eps = -eps, and for j >= 1
(-1)^j g(+-x_j) = (-1)^j eta(x_j) + eps (-1)^j cos x_j = -eps. So (-1)^j g(+-x_j) = -eps for all j >= 0. By Lemma A, applied to g or -g, g = 0; so eps = -g(0) = 0 and eta = 0.

*Conclusion.* By the analytic implicit function theorem there are a complex neighbourhood W of p_0, analytic functions p -> h^(p) in PW_e and p -> d^(p) in C on W, and a neighbourhood of (h_0,d_0,p_0) in which Psi(h,d,p) = 0 is equivalent to (h,d) = (h^(p),d^(p)).
It remains to see that Psi(h_p,d(p),p) = 0 for real p close to p_0; then d(p) = d^(p) by Lemma 4.2, and d is real-analytic at p_0. For these p put D_p = F_p - G_p = d(p) cos phi_p(|x|); in 4.3 it is the function D for (h_p,d(p),p), and D_p(0) = d(p). The critical points of D_p in (0,infinity) are x_1(p) < x_2(p) < ..., with the values (-1)^j d(p). We show x_j(p) = xi_j.
By Lemma 4.2, D_p -> D_0 uniformly on [0,infinity) and D_p' -> D_0' uniformly on [x_1/2,infinity). On [0,x_1/2] D_0 >= d_0 cos phi_0(x_1/2) > -d_0, but D_p(x_1(p)) = -d(p); so x_1(p) > x_1/2 for p near p_0. On [x_1/2,infinity) outside the discs |D_0'| = d_0 phi_0' |sin phi_0| is bounded below, since phi_0' > 1. So all critical points of D_p in (0,infinity) are in the discs,
exactly one in each (real by symmetry). Both sequences are increasing, so x_j(p) = xi_j. Hence c_j = (-1)^j d(p) and Psi = 0. Finally x_j(p) = xi_j(h^(p),d^(p),p) is analytic in p. []

**Corollary 2 (even integers).** For k >= 1: mu(p) = (1/2) Gamma(2k) R(2k) |p - 2k| (1 + O(|p-2k|)) as p -> 2k, and (1/2)Gamma(2k)R(2k) = inf { sup_R | x^{2k} log|x| - G(x) | : G in E_1 }.
*Proof.* The first statement is mu(p) = |sin(pi p/2)| Gamma(p) R(p)/pi and Theorem 2. By 2.2, H_p := F_p + kappa_p(|x|^p - x^{2k}) is in E_1 for p != 2k near 2k; it is bounded by C(1+|x|)^{2k+1} on R, uniformly in p, because kappa_p (p-2k) -> (-1)^k/Gamma(2k). So |H_p(z)| <= C'|z+i|^{2k+1}e^{|Im z|} in Im z >= 0 (similarly below), and by normality F_{2k} + ((-1)^k/Gamma(2k)) x^{2k} log|x| is in E_1.
Therefore dist(x^{2k}log|x|, E_1) = Gamma(2k) dist(F_{2k},B) = Gamma(2k) R(2k)/2. []

*Remark (effective scheme).* T is boundedly invertible, so Newton's method for Psi = 0 converges quadratically from every sufficiently good starting point; it is the Remez iteration on the half-line. `code_A/distance.py` is a truncated version.

---

## 5. The exponentially small correction at infinity

Let w_p(x) = x^p e^{-x}, and let K_p be the integral operator on L^2(0,infinity) with the kernel (w_p(x)w_p(y))^{1/2}/(x+y). Since 1/(x+y) = int_0^infinity e^{-s(x+y)} ds, K_p is positive and of trace class with trace int_0^infinity w_p(x)dx/(2x) = Gamma(p)/2. Let lambda_1(p) be its largest eigenvalue and lambda(p) = 2 lambda_1(p)/Gamma(p) in (0,1].
(lambda(p) is also the top eigenvalue of the Hankel operator with kernel 2p(1+s+t)^{-p-1} on L^2(0,infinity); this is the form used by Wu. In the orthonormal Laguerre functions of parameter p the operator (2/Gamma(p))K_p has the matrix
2p [(p+1)_i (p+1)_j/(i! j!)]^{1/2} (i+j)!/(2p+1)_{i+j+1}, i, j >= 0; this is used only in the numerics.)

**Theorem 3.** lim_{p -> infinity} 3^p (R(p) - lambda(p)) = 3/16.

By continuity of R and lambda it is enough to let p -> infinity through non-even values, p > 4. C, c > 0 denote constants that may depend on delta below but not on p.

**5.1 Linearization.** Let A(z) = -(1/z) exp( -(1/pi) int_0^infinity rho(t)dt/(t-z) ), z in C \ [0,infinity). A > 0 on (-infinity,0). By (S3), for z in H, psi(z) = z + i pi - (1/pi)int_0^infinity rho(t)[1/(t-z) - 1/(t+z)]dt, so e^{psi(z)} = e^z A(z)/A(-z).
arg A = pi - arg z - Im (1/pi)int rho dt/(t-z) is a bounded harmonic function in H with the boundary values pi - rho = v on (0,infinity) and 0 on (-infinity,0), so 0 < arg A < pi and Im A > 0 in H. A(iy) = -1/(iy) + O(y^{-2}), y -> infinity. By the Herglotz representation A(z) = c_0 + int [1/(t-z) - t/(1+t^2)] dsigma(t), sigma >= 0 (no linear term, since A(iy)/y -> 0); y Im A(iy) = int y^2 dsigma(t)/(t^2+y^2) -> 1 shows that sigma has total mass 1,
and A(iy) -> 0 then gives A(z) = int dsigma(t)/(t-z). sigma has no mass on (-infinity,0), where A is real and continuous;
on (0,infinity) A has continuous boundary values, so dsigma = tau(t)dt/pi, tau(t) = Im A(t+i0) > 0; and sigma({0}) = lim_{y->0} y|A(iy)| = lim exp(-(1/pi)int_0^infinity rho(t) t dt/(t^2+y^2)) = 0, because rho(0) = pi. So with h(x) := int_0^infinity tau(t)dt/(t+x):

  (5.1) A(-x) = h(x)/pi (x > 0), int_0^infinity tau dt = pi.

For x > 0: e^{u+iv} = e^x A(x+i0)/A(-x), so tau(x) = |A(x+i0)| sin v = e^{u-x} A(-x) sin v(x). (S2) says (e^u/2)(1 - e^{-2u}) sin v = x^p/L. Therefore

  (5.2) tau(x)(1 - e^{-2u(x)}) = (2/(pi L)) w_p(x) h(x),  x > 0.

**5.2 An exact identity.** K_p has a strictly positive kernel; let e_1 > 0 be the eigenfunction for lambda_1 (Jentzsch), tau_0 = w_p^{1/2} e_1, h_0(x) = int_0^infinity tau_0(t)dt/(t+x). Then tau_0 = lambda_1^{-1} w_p h_0. By Fubini int tau h_0 dx = int tau_0 h dx (finite, since p > 2). Inserting (5.2) and pi L = Gamma(p) R(p):

  (5.3) R(p)/lambda(p) = 1 + Q(p),  Q(p) = int w_p h h_0 (e^{2u} - 1)^{-1} dx / int w_p h h_0 dx > 0.

(Indeed (2/(pi L)) int w_p h h_0/(1-e^{-2u}) = lambda_1^{-1} int w_p h h_0, and 1/(1-e^{-2u}) = 1 + 1/(e^{2u}-1).)
Testing K_p with w_p^{1/2}: <K_p w_p^{1/2}, w_p^{1/2}> = B(p+1,p+1)Gamma(2p+1) = Gamma(p+1)^2/(2p+1), so lambda(p) >= 2p/(2p+1), and R(p) > lambda(p) >= 2/3.

**5.3 Concentration of tau, tau_0.** Let gamma_q(x) = x^{q-1}e^{-x}/Gamma(q). For fixed delta in (0,1/4) and q -> infinity, int_{|x-q|>delta q} gamma_q dx <= C e^{-cq}. Let m = int tau, m_0 = int tau_0. From h <= m/x, h_0 <= m_0/x, (5.2), u > x and 1/(1-e^{-2x}) <= 1 + 1/(2x):

  tau(x)/m <= (2/R(p)) gamma_p(x)(1 + 1/(2x)),  tau_0(x)/m_0 <= (2/lambda(p)) gamma_p(x).

So the probability densities tau/m and tau_0/m_0 have mass <= Ce^{-cp} outside |t-p| <= delta p, and int_{t<(1-delta)p} t^{-1}(tau/m + tau_0/m_0)dt <= Ce^{-cp}. Consequently h(x)/m <= C/p for all x >= 0, and h(x)/m = (1 + O(delta) + o(1))/(p + x) uniformly for 0 <= x <= 2p; the same for h_0/m_0. (O(delta) is with an absolute constant, o(1) for fixed delta as p -> infinity.)
*Denominator.* int w_p h h_0 dx = m m_0 (1 + O(delta) + o(1)) Gamma(p+1)/(4p^2).

**5.4 Concentration of dv.** By (S2) and u > x, sin v(x) <= x^p/(L sinh x), L = Gamma(p)R/pi >= 2Gamma(p)/(3 pi). For x <= 1 this is <= C/Gamma(p). For x >= 1 it is <= C x^p e^{-x}/Gamma(p), a function that increases up to x = p and then decreases, and at x = (1+-delta)p it is <= C p^{1/2} e^{-cp} (Stirling). So for large p, sin v <= Ce^{-cp} < 1 off W = [(1-delta)p,(1+delta)p].
As v is continuous, increases from 0 to pi, and is not pi/2 off W: v <= Ce^{-cp} on (0,(1-delta)p] and pi - v <= Ce^{-cp} on [(1+delta)p,infinity). So the measure dv/pi has mass >= 1 - Ce^{-cp} on W.

**5.5 u near x = p/3.** For every x > 0, u(x) - x = (1/pi)int_0^infinity log|(t+x)/(t-x)| dv(t): take real parts in the last formula of (S3) at z = x + i eps and let eps -> 0 (dv has a continuous density near t = x, and log(1/|t-z|) <= log(1/|t-x|); elsewhere the convergence is uniform with bounded integrands). Let J_delta = [(1-delta)p/3,(1+delta)p/3].
For x in J_delta and t in W, (t+x)/(t-x) = 2 + O(delta). Hence u(x) - x = log 2 + O(delta) + o(1) + Er(x), Er(x) = (1/pi)int_{t not in W} log|(t+x)/(t-x)| dv(t) >= 0.
Let P be the probability measure on J_delta with density proportional to x^p e^{-3x}; its density is bounded by a constant C. For 0 < t <= 2p, int log|(t+x)/(t-x)| dP(x) <= log(3p) + C int_{|s|<1} log(1/|s|)ds <= log(3p) + 2C; for t > 2p the integrand is <= log 2. So int Er dP <= Ce^{-cp}(log(3p) + C) -> 0. By Er >= 0 and Jensen's inequality, 1 >= int e^{-2Er}dP >= exp(-2 int Er dP) -> 1. So

  (5.4) int e^{-2(u(x)-x)} dP(x) = 1/4 + O(delta) + o(1).

**5.6 Numerator and conclusion.** Since u > x, the part of int w_p h h_0 (e^{2u}-1)^{-1}dx over x not in J_delta is at most (C m m_0/p^2) int_{x not in J_delta} x^p e^{-3x}(1 + 1/(2x))dx <= C m m_0 p^{-2} 3^{-p}Gamma(p+1) e^{-cp} (put y = 3x). On J_delta, (e^{2u}-1)^{-1} = e^{-2x}e^{-2(u-x)}(1 + o(1)) and h h_0/(m m_0) = (1+O(delta)+o(1))(4p/3)^{-2}. With (5.4) and int_{J_delta} x^pe^{-3x}dx = 3^{-p-1}Gamma(p+1)(1+o(1)),

  int w_p h h_0 (e^{2u}-1)^{-1}dx = m m_0 (1 + O(delta) + o(1)) (9/(16p^2)) (1/4) 3^{-p-1} Gamma(p+1).

Divide by the denominator from 5.3: Q(p) = (1 + O(delta) + o(1)) (9/16) 3^{-p-1} = (1 + O(delta) + o(1)) (3/16) 3^{-p}. As p -> infinity and then delta -> 0, 3^p Q(p) -> 3/16. Finally R - lambda = lambda Q and lambda(p) -> 1. []

*Meaning.* mu(p) = |sin(pi p/2)| [ (2/pi) lambda_1(p) + (3/(16 pi)) Gamma(p) 3^{-p}(1 + o(1)) ]: the linear eigenvalue problem gives mu(p) up to a relative error that is asymptotically exactly (3/16)3^{-p}. By (5.3) R(p) > lambda(p), so the eigenvalue alone never gives the exact value for p > 2, p not even.

---

## 6. Numerical evidence (floating point, not used in the proofs)

All computations are in `code_A/`, the outputs in `code_A/output.txt`.

**Theorem 1** (`distance.py`, truncated Remez iteration for F_p on the half-line; l = (1/2) log(e/(2p))):

| p | mu(p) | 1/2 - (p/4) log(e/(2p)) | difference / (p l)^2 | x_1(p)/(2p)^{1/2} |
|---|---|---|---|---|
| 0.1 | 0.436156878045 | 0.434764052 | 0.08182 | 0.960 |
| 0.03 | 0.471867854715 | 0.47139942 | 0.1432 | 0.983 |
| 0.01 | 0.487822740721 | 0.487719942 | 0.1704 | 0.9925 |
| 0.003 | 0.49542883183 | 0.495413003 | 0.1881 | 0.9972 |
| 0.001 | 0.498198931742 | 0.498196348 | 0.1986 | 0.9989 |

The fourth column must stay bounded by (3.1); it does. `check_small_p.py` tests the two explicit functions of the proof directly: formula (3.4) agrees with the series defining F to 3e-12, and (3.3) <= mu(p) <= sup|D| reads
0.4878222778 <= 0.4878227407 <= 0.4879249531 for p = 0.01 and 0.4967474458 <= 0.4967474523 <= 0.4967556275 for p = 0.002.

**Theorem 2.** `distance.py` gives R(1.8), R(1.9), R(2), R(2.1), R(2.2) = 0.902402, 0.905012, 0.907543, 0.909995, 0.912365 (error of the truncation about 1e-5): no irregularity at p = 2. `check_linear.py`: the smallest singular value of N x N truncations of T (orthonormal coordinates) for p = 0.3, 1, 2, 5 and
N = 50, ..., 400 stays between 0.398 and 0.399, so T is boundedly invertible, also at p = 2; and 2d'(p) computed from the linear system T agrees with difference quotients of R: p = 1: 0.02571 / 0.02571; p = 2: 0.02492 / 0.02492; p = 5: 0.00844 / 0.00846; p = 0.3: -0.0859 / -0.0859.

**Theorem 3.** `gap_from_polynomials.py` computes R(p) from best polynomial approximation of t^{p/2} on [0,1] (degrees up to 40, extrapolated; it uses neither entire functions nor the structure theorem). `gap_constant.py` evaluates the first-order form of (5.3), in which h, u are replaced by the functions h_0, u_0 of the linear problem:

| p | 3^p (R - lambda), polynomials | first-order form of (5.3) |
|---|---|---|
| 3 | 0.1380 | 0.1370 |
| 5 | 0.12746 | 0.12735 |
| 7 | 0.130035 | 0.130022 |
| 9, 15, 25 | - | 0.1359, 0.1530, 0.1678 |
| 40, 60 | - | 0.1758, 0.1799 |

(R(3) = 0.92850864 from the polynomials agrees with the value mu(3) = 0.5911069586 found in the audit of N155.) The last values approach 3/16 = 0.1875 with an error of about 0.47/p. For p >= 9 there is no direct value of R of sufficient accuracy, so there the comparison with 3/16 rests on the first-order form (and on the proof).

---

## 7. What this means for the question of the sheet, and what stays open

- The question (closed form of mu(p)) stays open. The results restrict possible answers: as a function of p, mu has the singularity (1/4) p log p at p = 0, is (up to the factor |sin(pi p/2)|) real-analytic and positive on (0,infinity), and differs from the natural spectral candidate (2/pi)|sin(pi p/2)| lambda_1(p) by a non-zero amount with an exactly known leading term.
- Open: a closed form or an explicit equation for a single p (p = 1 in particular); the next term at p = 0; the nature of the singularity at p = 0 beyond the first term.

---

## 8. Literature

**Read.** D. S. Lubinsky, Constr. Approx. 25 (2007) (author's preprint of 2005) and his 2017 survey; W. Liu, L.-L. Wang, B. Wu, J. Approx. Theory 291 (2023) 105897 (they compare mu(p) with the constant 2Gamma(p)|sin(pi p/2)|/pi of Fourier-Chebyshev sums and conjecture that the ratio is unimodal); M. Revers, Results Math. 2018 and 2021; M. I. Ganzburg, arXiv:2103.09376;
A. Eremenko, P. Yuditskii, arXiv:math/0604324; H. Stahl, arXiv:math/9301217; NPVY, arXiv:0903.3652.
**S. N. Bernstein, "Sur la meilleure approximation de |x|^p par des polynomes de degres tres eleves", Izv. Akad. Nauk SSSR Ser. Mat. 2 (1938), no. 2, 169-190 (Russian text 169-180, French text 181-190); the original was obtained from Math-Net (paper im3513); Sections 6 and 7 of the French text were read on the page images, the rest was searched in the text layer.**
On mu as a function of p it contains: mu(p) is continuous and satisfies a Lipschitz condition, because the normalized function f_p has a bounded p-derivative (p. 188); mu(p) = A(F_p) with the normalized F_p of (38); mu(p) <= |sin(pi p/2)|Gamma(p)/pi (40);
mu(p) > |sin(pi p/2)|Gamma(p)(1 - 1/(p-1))/pi for p > 1 (45); hence mu(p) ~ |sin(pi p/2)|Gamma(p)/pi as p -> infinity (46); lim_{p->0} mu(p) = 1/2, so that (46) also holds for p -> 0 (p. 190, last lines). There is no second term at p -> 0, no analyticity, and nothing about an eigenvalue problem.
In the note "On the best approximation of |x-c|^p" (Russian; read in an extracted text), Dokl. Akad. Nauk SSSR 18 (1938), no. 7, 379-384, he writes mu(p) = |sin(pi p/2)| L(p)/pi and calls L(p) "a certain definite continuous function"; so the continuity of R at the even integers is his.
**H. Wu, "Unimodality of a ratio of Bernstein approximation constants", deposit of 16 November 2026, doi:10.5281/zenodo.24280405 (unrefereed; read in full, in an automatically extracted text).** With d(p) = R(p)/2 as in 2.2 it states: d is locally Lipschitz on (0,infinity), also at even integers; log d(p) + log Gamma((p+1)/2) is convex; for p > 1,
0 <= R(p) - lambda(p) <= 3^{-p} + (1-lambda(p))e^{-2p+2}; an expansion of R in powers of 1/p to all orders; computer-assisted unimodality of 2/R - 2. It contains no statement about p -> 0 beyond monotonicity, none about differentiability or analyticity in p, and no asymptotic formula for R - lambda.
We do not claim any of the statements listed here. (In a first draft we had found the eigenvalue comparison and a weaker log-convexity statement; they were removed after reading this text.) Our theorems do not depend on it and are consistent with it: Theorem 3 says that its bound has the right exponential order, with 3/16 in place of 1.

**Searched (21 December 2026).** Web searches for the small-exponent behaviour, for analytic dependence on p, for the Liu-Wang-Wu conjecture and for the Wu deposit; text search in the papers above for "analytic", "function of alpha", "alpha -> 0", "differentiable"; the citation lists of Lubinsky 2007 and 2017 and Revers 2018 from the N155 search of the same day.
One automatic search summary asserted that mu is real-analytic in p; none of the texts it referred to contains such a statement.

**Verdict.** T1: leading term KNOWN (Bernstein 1938); second term and C1 NEW AS FAR AS WE CAN TELL. T2, C2: NEW AS FAR AS WE CAN TELL (continuity and the Lipschitz property: Bernstein 1938). T3: the exponential smallness is in Wu's deposit; the constant 3/16 is NEW AS FAR AS WE CAN TELL.
**Credit for methods.** Residue functionals as in (3.3): Bernstein, Lubinsky, Wu (his family contains (3.3)). Interpolation formula in 3.2: Bernstein (see Revers 2018, (2.3)). Structure of the extremal function: N155, after NPVY. Uniqueness through alternation points: Akhiezer 1965, Lubinsky 2007 (the proof used here is the one of N155).

---

## 9. Steps an auditor should attack hardest

1. Section 4, Claim 2: index 0 and injectivity of T (one extra pair of nodes against the one extra unknown d); the sign computation (-1)^j g(+-x_j) = -eps, including j = 0.
2. Section 4, conclusion: identification of the true extremal function with the branch of the implicit function theorem (Lemma 4.2, x_j(p) = xi_j).
3. Lemma 4.1(b): the limit p -> 2k (tightness of nu_p at 0 and at infinity).
4. Section 3.2: the case 0 < x <= 1, x^p > b, where the two-term expansion is decided; F in E_1.
5. Section 5.5: the logarithmic singularity at t = x is treated only on average (Jensen); 5.1: no mass of sigma at 0.

---

## 10. Other targets considered

- N148 (constructive proof of Beurling's theorem): programmatic. The natural polynomial scheme (Remez/Bernstein-Walsh step by step over dyadic degrees) extends smallness by q_j^2, q_j = log^-(e_n)/n at n = 2^j, so it needs sum q_j^2 = infinity instead of sum q_j = infinity; no quick remedy seen.
- N150 (one method for BM1 and BM2): programmatic, no criterion for a solution.
- N153 (Erdos-Herzog-Piranian): the sheet records an unrefereed claim of a full solution; not allowed.
- N157, N160 (radial multipliers, Sph(p,d)): no approach beyond the known ranges seen within the time.

---

## 11. Proposed sheet text

Literature status line: STILL OPEN (unchanged). "Our progress" line: PARTIAL: exact behaviour of $\mu(p)$ as a function of $p$ (at $p\to0$, on $(0,\infty)$, at $p\to\infty$); no closed form.

```latex
\section{Our progress}
No closed form is found. The following exact statements about the function $p\mapsto\mu(p)$ are proved. For $p>0$ not an even integer put
\[
R(p)=\frac{\pi\,\mu(p)}{\Gamma(p)\,|\sin\frac{\pi p}2|}.
\]
\begin{theorem*}
\begin{enumerate}
\item As $p\to0+$,
\[
\mu(p)=\frac12-\frac p4\log\frac{e}{2p}+O\Bigl(p^2\log^2\frac1p\Bigr).
\]
\item $R$ extends to a positive real-analytic function on $(0,\infty)$, also through the even integers. So $\mu$ is real-analytic on every interval $(2k,2k+2)$, and
$\frac1\pi\Gamma(p)\sin(\frac{\pi p}2)R(p)$, whose absolute value is $\mu(p)$, is real-analytic on $(0,\infty)$.
\item Let $\lambda(p)$ be the largest eigenvalue of the positive integral operator on $L^2(0,\infty)$ with kernel $\frac{2}{\Gamma(p)}\,\frac{(xy)^{p/2}e^{-(x+y)/2}}{x+y}$, whose trace is $1$. Then
\[
\lim_{p\to\infty}3^p\bigl(R(p)-\lambda(p)\bigr)=\frac3{16}.
\]
\end{enumerate}
\end{theorem*}

\noindent\emph{What this says about a closed form.} By (1), $\mu$ has a singularity of type $p\log p$ at $p=0$. So no formula for $\mu(p)$ near $p=0$ is a rational expression, with constant coefficients, in functions
that are meromorphic at $p=0$ (such as $\Gamma(ap+b)$, $\zeta(ap+b)$, $c^p$, $\sin cp$). This does not concern a single value such as $\beta=\mu(1)$. By (3), the eigenvalue $\lambda(p)$ gives $\mu(p)$ up to a relative error
that is asymptotic to $\frac3{16}3^{-p}$, but never exactly for $p>2$ not even. By (2), $\mu(p)=\frac12\Gamma(2k)R(2k)\,|p-2k|\,(1+O(|p-2k|))$ as $p\to2k$, $k\ge1$, and $\frac12\Gamma(2k)R(2k)$ is the error of best
uniform approximation of $x^{2k}\log|x|$ on $\R$ by entire functions of exponential type at most $1$.

\smallskip\noindent\emph{Proof in brief.} (1) Lower bound: the residue functional of $(1-z^2/a^2)\sin z$ with $a^2=2p$. Upper bound: the interpolant of $|x|^p$ at the points $\pi k$, $k\neq0$, with a suitable value at $0$, minus a multiple of $\cos x$; the maximum of
$p\log x-x^2/4$ at $x^2=2p$ gives the logarithm. (2) $R(p)=2\operatorname{dist}(F_p,B)$ with $F_p(x)=p\int_1^\infty t^{-p-1}\cos(tx)\,dt$ and $B$ the bounded entire functions of exponential type at most $1$. By the structure theorem of problem N155 the error is $\frac{R(p)}2\cos\phi_p(|x|)$, and it is determined by the
equations ``the critical values alternate''. In the Paley--Wiener space the linearized system is a compact perturbation of the sampling isomorphism, and it is injective because the extremal function has one pair of alternation points more than the
sampling points. The analytic implicit function theorem applies. (3) The boundary equation $L\sin v\sinh u=x^p$ of N155 is equivalent to $\tau(x)(1-e^{-2u(x)})=\frac2{\pi L}x^pe^{-x}\int_0^\infty\frac{\tau(t)\,dt}{t+x}$ with $\tau>0$.
Pairing with the top eigenfunction gives an exact formula for $R/\lambda-1$, which is evaluated by Laplace's method at $x=p/3$. Full proofs: \texttt{targets/bernstein-constant-exponent/}.

\smallskip\noindent\emph{Credit and novelty.} Bernstein \cite{Bern2} proved $\mu(0+)=\frac12$, $R(p)\to1$ $(p\to\infty)$, and that $\mu$ is continuous and locally Lipschitz in $p$. An unrefereed 2026 deposit of H.~Wu \cite{Wu26} states that $0\le R-\lambda\le3^{-p}+(1-\lambda)e^{2-2p}$ for $p>1$, and an
expansion of $R$ in powers of $1/p$; our proofs do not use it. The second term in (1), the analyticity in (2) and the constant $\frac3{16}$ in (3) are new as far as we can tell.

\smallskip\noindent\emph{What remains.} The question itself: a closed form, or an explicit equation, for $\mu(p)$, already for $p=1$.
```

Additions to "Previous results" of the sheet: from Bernstein 1938, $\mu$ is continuous and locally Lipschitz in $p$, $\mu(p)\le\frac1\pi|\sin\frac{\pi p}2|\Gamma(p)$ with equality in the limit both for $p\to\infty$ and for $p\to0$, and $\mu(0+)=\frac12$; Liu-Wang-Wu 2023; the deposit of H. Wu (unrefereed).
Correction of the entry [Bern2]: Izv. Akad. Nauk SSSR Ser. Mat. 2 (1938), no. 2, 169-190 (Russian text 169-180, French text 181-190).
Preamble: add `\newtheorem*{theorem*}{Theorem}`. The disclosure sentence required by `targets/ROLES.md` for new PDFs is not included here and has to be added by the coordinator.

New bibliography entries:

```latex
\bibitem{Wu26} H.~Wu, \emph{Unimodality of a ratio of Bernstein approximation constants}, Zenodo record (16 November 2026), doi:10.5281/zenodo.24280405, unrefereed.
\bibitem{LWW} W.~Liu, L.-L.~Wang, B.~Wu, \emph{Bernstein-type constants for approximation of $|x|^\alpha$ by partial Fourier--Legendre and Fourier--Chebyshev sums}, J.~Approx.\ Theory \textbf{291} (2023), 105897, doi:10.1016/j.jat.2023.105897.
```
