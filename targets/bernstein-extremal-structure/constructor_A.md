Curated by Paata Ivanisvili

# N155: structure of the extremal entire function in Bernstein's problem for |x|^p
## (Conjecture 7.1 of Nazarov-Peherstorfer-Volberg-Yuditskii, arXiv:0903.3652, Appendix 1)

Constructor A, fourteenth pass. Started 12:48 PT, first complete version 13:26 PT, this version 13:28 PT, Monday 21 December 2026.

**Status: PROVED** (subject to the usual audit), for **every p > 0 that is not an even integer**, with the right-hand side of (7.6) read
as sgn(x)|x|^p and L = mu(p)/|sin(pi p/2)|. For p = 1 this is the printed statement word for word; for p != 1 the printed right-hand
side "x" cannot hold with any L (Theorem 4), it is the p = 1 formula. The normalization psi(z) ~ z is proved in the strongest sense,
psi(z) = z + i pi + c_1/z + O(|z|^-3) uniformly in the closed half-plane. The extremal function and the pair (L, psi) are unique under the
condition v(x) -> pi, which the authors state in the text after the conjecture but not in it; **this condition cannot be dropped**: for every
L > mu(p)/|sin(pi p/2)| there is another conformal map with all the properties listed in the conjecture, and in the symmetric class exactly one; for smaller L there
is none (Theorem 3). So mu(p)/|sin(pi p/2)| is the smallest L for which the equation is solvable in the symmetric class, and the coordinator's Step 5
(uniqueness for every L) is false as stated and is replaced by a correct version. As a by-product, the alternation conditions in Lubinsky's
Theorem 1.2(b) (Constr. Approx. 25 (2007)) do not characterize the best approximant, contrary to what is expected in his Remark (b).
**Not claimed:** any closed formula for the conformal map or for mu(p); that u(x) is increasing on the whole half-line (numerically it is; proved only where v >= pi/2).

---

## 1. Claim ledger

| # | Claim | Tag |
|---|---|---|
| T1(a) | mu(p) = lim n^p E_n(p) exists, is positive, equals the error A(p) of best approximation by entire functions of exponential type <= 1; the best approximant F is unique; scaled best polynomials converge to F (reproof of theorems of Bernstein and Lubinsky, included because the proof is short and gives the structure) | [proved], known |
| T1(b),(c) | F(z) = z^p + (-1)^{[p/2]} mu(p) cos phi(z), phi(z) = -i psi(iz), psi conformal from the upper half-plane onto the region above a simple curve gamma with L sin v sinh u = sgn(x)\|x\|^p, L = mu(p)/\|sin(pi p/2)\| | [proved] |
| T1(d) | v increases strictly from 0 to pi on [0, infinity); explicit shape of the region; u' > 0 where v >= pi/2 | [proved] |
| T1(e) | psi(z) = z + i pi - (1/pi) int_R rho(t)/(t-z) dt = z + i pi + c_1/z + O(\|z\|^-3) uniformly in the closed half-plane; rho = pi - v decays exponentially | [proved] |
| T2 | uniqueness: every solution (L, psi) of the corrected equation with v -> pi at +-infinity is the one in T1 (no symmetry or univalence assumed) | [proved] |
| T3 | classification in the symmetric class: no solution for L < mu(p)/\|sin(pi p/2)\|, exactly one for L = mu(p)/\|sin(pi p/2)\| (v -> pi), exactly one for every larger L (conformal, v -> 0) | [proved] |
| T4 | the printed equation (right-hand side x) is false for every p != 1 and every L | [proved] |
| C5 | Lubinsky's alternation conditions (1.6)-(1.8) do not characterize the best approximant | [proved] |
| C6 | phi is strictly concave on [0, infinity); the gaps of the alternation points increase to pi; asymptotics of x_k | [proved] |
| N | numerical solution of the corrected (7.7) for p = 1/2, 1, 3/2, 3 against independent values of mu(p); an example of the second family | [numerical] |
| - | uniqueness for every L > 0 without v -> pi (coordinator's Step 5) | [failed]: false by T3 |

Origin of the parts. From the coordinator's sketch: the correction of the right-hand side and the value of L, the use of Descartes' rule, the
argument principle in the slit plane, the remark that the boundary curve is simple and stays in one strip, the plan of the converse. Changed: only
levels c in (-1,1) are counted, so neither the indentation at 0 nor the cases c = +-1 are needed; the limit is taken at the level of the omitted
values (Hurwitz) and conformality of the limit is obtained directly from the boundary correspondence, not from Caratheodory convergence;
the normalization comes from a two-sided bound 0 <= Im psi(z) - Im z <= pi; v -> pi and the monotonicity of v come from the signs of the Taylor
coefficients; uniqueness is by Jensen's formula. Steps 1 and 2 follow the method of NPVY, Section 5, where the case a > 0 is done.

---

## 2. Setting and statements

p > 0, p not in {2, 4, 6, ...}; alpha = p/2; s = sin(pi p/2) != 0; sigma = (-1)^{[p/2]}, so that sigma s = |s| > 0.
H = {Im z > 0}, Q = {Re z > 0, Im z > 0}, P = {Re z > 0}; bars denote closures in C. z^p is the principal branch on the closed half-plane
Re z >= 0 (continuous, 0^p = 0), and t^alpha is the principal branch on C \ (-infinity, 0].
E_n(p) = min over polynomials of degree <= n of max_{[-1,1]} | |x|^p - P(x) |; the minimizer P_n is unique.
A(p) = inf { sup_R | |x|^p - G(x) | : G entire of exponential type <= 1 }.

**The corrected equation.** For a map psi with boundary values psi(x) = u(x) + i v(x), x real:

  (EQ)  L sin v(x) sinh u(x) = sgn(x) |x|^p,  x in R.

*Notation of the source.* In (7.1) phi is a function of z, Re z > 0; the map of the upper half-plane is psi, z = -i lambda, phi = -i psi ((7.2)). In Conjecture 7.1 and in
(7.6)-(7.7) the letter phi is used for the map of the upper half-plane. We keep phi for (7.1) and write psi for the map in the conjecture: psi(lambda) = i phi(-i lambda).

**Theorem 1.** Let p > 0 not be an even integer.
(a) The limit mu(p) = lim n^p E_n(p) exists, 0 < mu(p) < infinity, and mu(p) = A(p). There is exactly one entire function F of exponential type
<= 1 with sup_R | |x|^p - F | = A(p), and n^p P_n(z/n) -> F(z) locally uniformly in C.
(b) There is a univalent analytic psi: H -> H, continuous on the closed half-plane, psi(0) = 0, psi(-conj z) = -conj psi(z), such that with phi(z) = -i psi(iz)

  F(z) = z^p + (-1)^{[p/2]} mu(p) cos phi(z),  Re z >= 0.

(c) (EQ) holds with L = mu(p)/|sin(pi p/2)|. For x > 0: u(x) > 0, 0 < v(x) < pi; u is odd and v is even. gamma = psi(R) is a simple curve,
regular and real-analytic except at the point 0, tending to infinity at both ends, and lying in {0 <= Im w < pi}; psi(H) is the component of C \ gamma that
contains {Im w >= pi} ("the region above gamma").
(d) v is strictly increasing on [0, infinity), v(0) = 0, v(+infinity) = pi. Hence psi(H) = {Im w >= pi} union {u+iv : 0 < v < pi, |u| < g(v)} with a
continuous g: (0,pi) -> (0,infinity), g(0+) = 0, g(pi-) = infinity. Moreover u'(x) > 0 at every x > 0 with v(x) >= pi/2.
(e) rho = pi - v satisfies rho(x) = (2/L)|x|^p e^{-|x|}(1 + O(1/|x|)) as x -> +-infinity, and

  psi(z) = z + i pi - (1/pi) int_R rho(t) dt/(t - z) = z + i pi + c_1/z + O(|z|^{-3}),  c_1 = (1/pi) int_R rho dt > 0,

the last relation uniformly for z in the closed upper half-plane, z -> infinity. In particular psi(z)/z -> 1 there, and for real x -> +-infinity
F(x) = |x|^p - (-1)^{[p/2]} mu(p) cos(|x| - c_1/|x| + O(|x|^{-3})).

**Theorem 2 (uniqueness).** Let L > 0 and let psi: H -> H be analytic, continuous on the closed half-plane, psi(0) = 0, psi(iy)/(iy) -> 1 as y -> +infinity.
Suppose that (EQ) holds and that v(x) -> pi as x -> +-infinity. Then L = mu(p)/|sin(pi p/2)| and psi is the map of Theorem 1.

**Theorem 3 (classification of the symmetric solutions; the condition v -> pi is needed).** Let L_0 = mu(p)/|sin(pi p/2)|, L > 0. Consider maps psi: H -> H, analytic, continuous on the closed
half-plane, psi(0) = 0, symmetric (psi(-conj z) = -conj psi(z)), with (EQ) and psi(z)/z -> 1 as z -> infinity in the closed half-plane.
(i) If L < L_0 there is none (even if only psi(iy)/(iy) -> 1 is required). (ii) If L = L_0 there is exactly one, the map of Theorem 1.
(iii) If L > L_0 there is exactly one, psi_L. It is univalent and maps H onto the region above the simple curve psi_L(R), but v(x) -> 0 as x -> +-infinity.

**Theorem 4 (printed form).** Let p != 1 and let F be the extremal function. There is no real L and no function phi, analytic in P and continuous on
its closure, such that F(z) = z^p + (-1)^{[p/2]} mu(p) cos phi(z) and L sin v(x) sinh u(x) = x for all x > 0, where u + iv = psi(x) = i phi(-ix).

**Corollary 5.** For L > L_0 the function F_L(z) = z^p + (-1)^{[p/2]} L|s| cos(-i psi_L(iz)) extends to an even entire function of exponential type 1, ||  |x|^p - F_L ||_R = L|s| < infinity,
and there are 0 = y_0 < y_1 < y_2 < ... with y_j in ((j-1)pi, j pi) and |y_j|^p - F_L(+-y_j) = (-1)^{j + [p/2] + 1} || |x|^p - F_L ||_R for all j >= 0. These are
all the conditions (1.6)-(1.8) of Lubinsky's Theorem 1.2(b), but F_L is not the best approximant. If in addition limsup (y_j - (j-1)pi) < pi/2, then the conditions do characterize it (Proposition 9.3).

**Corollary 6 (alternation points of the extremal function).** For the map of Theorem 1, phi is strictly concave on [0,infinity), phi' > 1 and phi(x) - x increases from 0 to pi; and u(x) > x for x > 0. The points of [0,infinity) at which | |x|^p - F | = mu(p) are x_k = phi^{-1}(pi k), k = 0, 1, 2, ...;
the gaps x_{k+1} - x_k increase strictly to pi, x_k - pi(k-1) decreases strictly to 0 (k >= 1), and x_k = pi(k-1) + c_1/(pi(k-1)) + O(k^{-3}).

---

## 3. Tools

**3.1 (Descartes' rule).** Let b_0 < ... < b_N be real, a_j real, not all zero, g(t) = sum a_j t^{b_j}, t > 0. The number of zeros of g in (0,infinity), with multiplicity,
is at most the number V of sign changes in (a_0,...,a_N) (zeros deleted).
*Proof.* Induction on V. If V = 0, g has a strict constant sign. If V >= 1 take consecutive non-zero a_i, a_j (i<j) with a_i a_j < 0 and b in (b_i,b_j). Then h = t^{-b} g
has the same zeros, and h' = sum a_k (b_k - b) t^{b_k-b-1} has V-1 sign changes and is not identically 0. By Rolle's theorem (with multiplicities) h has at most 1 + (V-1) zeros. []

**3.2 (Darboux-Picard).** Let U be H or Q with the point infinity added to its boundary, so that the closure of U in the sphere is a closed Jordan domain. Let f be continuous
on this closure with values in C, analytic in U, and injective on the boundary. Then f is univalent in U, f(U) is the bounded component of C \ f(bd U), and bd f(U) = f(bd U).
*Proof.* Transfer to the unit disc D by a Moebius map (after z -> z^2 for Q). For w off the Jordan curve J = f(bd D) the number N(w) of zeros of f - w in D is the
index of J about w, which is 0 in the unbounded component and constant = +-1 in the bounded one; since N >= 0 it is +1 there. A point w_0 of J is not attained in D: otherwise,
by openness, all points near w_0 would be attained, among them points of the unbounded component, where N = 0. The statement about the boundary follows from compactness. []

**3.3 (lifting through the cosine).** w -> e^{iw} is the universal covering {Im w > 0} -> {0<|q|<1}, and q -> (q + 1/q)/2 maps {0<|q|<1} homeomorphically onto C \ [-1,1]. So
cos: {Im w > 0} -> C \ [-1,1] is a covering, and an analytic g: U -> C \ [-1,1] on a simply connected U has an analytic lift Phi: U -> {Im w>0}, cos Phi = g, unique up to adding 2 pi k.
*Boundary values.* If U = H or Q and g extends continuously to a finite boundary point z_0, then so does Phi: for small d the components of cos^{-1}(B(g(z_0),d)) are bounded sets whose diameters
tend to 0 uniformly as d -> 0 (periodicity, |cos w| -> infinity as |Im w| -> infinity, isolated zeros of cos - g(z_0)); U intersected with a small disc about z_0 is connected and is mapped by Phi into one component; so
Phi satisfies the Cauchy criterion at z_0. Clearly cos Phi = g and Im Phi >= 0 also on the boundary.
For w = a + ib: cos w = cos a cosh b - i sin a sinh b. So cos w is in [-1,1] only for real w, and if cos w is real with |cos w| > 1 then a is in pi Z.

**3.4 (bounded imaginary part).** Let psi_0 be analytic in H, continuous on its closure, 0 <= Im psi_0 <= pi, and v = Im psi_0 on R. Then
psi_0(z) = Re psi_0(i) + (1/pi) int_R v(t) [1/(t-z) - t/(1+t^2)] dt, and |psi_0(z) - psi_0(i)| <= log(2 + |z-i|^2/Im z) for z in H.
*Proof.* Im psi_0 is bounded, harmonic and continuous on the closure, so it is the Poisson integral of v, which is the imaginary part of the integral; at z = i the bracket is i/(1+t^2), so the real constant is Re psi_0(i).
For the second part let psi_0 be non-constant; it maps H into the open strip S = {0<Im w<pi}. The hyperbolic metric |dz|/Im z of H corresponds to |dw|/sin(Im w) >= |dw| on S (use w -> e^w).
By the Schwarz-Pick lemma |psi_0(z)-psi_0(i)| <= d(z,i), and e^d <= 2 cosh d(z,i) = 2 + |z-i|^2/Im z. []

**3.5 (zeros of functions of exponential type <= 1).** Let D be entire, not identically 0, of exponential type <= 1, N real, |D(x)| <= K(1+|x|)^N on R, and let n(r) be the number of zeros in |z| <= r (with multiplicity). Then
int_1^r n(t) dt/t <= 2r/pi + N log r + K' for r >= 1.
*Proof.* f(z) = D(z)(z+i)^{-N} is of exponential type in Im z >= 0, |f| <= K_1 on R, and limsup log|f(iy)|/y <= 1. For eta > 0, f(z)e^{i(1+eta)z} is of exponential type and bounded on R and on iR_+, hence bounded in each quadrant and then <= K_1 in Im z >= 0 (Phragmen-Lindelof, twice). With eta -> 0:
|D(z)| <= K_1 |z+i|^N e^{Im z} for Im z >= 0; similarly below. If D(z) = c z^q(1+O(z)), c != 0, Jensen's formula gives
(1/2pi) int log|D(re^{i th})| d th = log|c| + q log r + int_0^r (n(t)-q) dt/t >= log|c| + int_1^r n(t) dt/t, and the mean of r|sin th| is 2r/pi. []

**3.6 (removing a logarithmic singularity).** If f is entire and |f(z)| <= C (1+|z|)^N e^{|Re z|}/min(1,|Im z|) for Im z != 0, then |f(z)| <= C'(1+|z|)^N e^{|Re z|} for all z.
*Proof.* log|f(z)| is at most its mean over the disc B(z,1); the mean of log(1/min(1,|Im|)) over any unit disc is bounded by an absolute constant. []

---

## 4. Polynomials

Let m >= [alpha]+1. For a real polynomial R(t) = sum_{k=0}^m r_k t^k put g = R - t^alpha. With e > 0 and M in {m, m+1} we say that **(R,e) is of type M** if g(0) = sigma e and there are
0 = t_0 < t_1 < ... < t_M = 1 with g(t_j) = sigma(-1)^j e, |g| <= e on [0,1], and g is strictly monotone on each [t_{j-1},t_j], j < M, and on [t_{M-1}, infinity).
Since m > alpha, g(t) ~ r_m t^m at +infinity (r_m != 0 is assumed), so **sgn r_m = sigma(-1)^M**, and |g| > e on (1,infinity).

**Lemma 4.1.** Let (R,e) be of type M. For every c in (-1,1) the function g - ce has exactly M zeros in C \ (-infinity,0], and all of them lie in (0,1). Consequently g(H) does not meet [-e,e].
*Proof.* By the intermediate value theorem there is a zero in each (t_{j-1},t_j): at least M zeros in (0,1). For the upper bound use the argument principle in {|t|<R_0} \ (-R_0,0], R_0 large.
On the upper side of the slit, t = y e^{i pi}, y>0: Im g = -y^alpha sin(pi alpha) = -s y^alpha has the constant sign -sigma. At y -> 0, g - ce -> sigma e(1 - sigma c), which is non-zero and has the sign sigma; so there is no zero on the
boundary and no indentation at 0 is needed. At y = R_0, g ~ r_m(-R_0)^m, of sign sigma(-1)^{M+m}, that is -sigma if M = m+1 and sigma if M = m.
*Case M = m+1.* From y = R_0 to y = 0 the value g - ce moves inside the half-plane {sgn Im = -sigma} from (almost) the direction -sigma to the direction sigma. If sigma = 1 this is the lower half-plane and the argument goes from -pi + o(1) to 0; if sigma = -1 it is
the upper half-plane and the argument goes from o(1) to pi. In both cases the change is +pi - o(1). *Case M = m.* The value moves inside that half-plane from almost the direction sigma to the direction sigma: change o(1).
The lower side of the slit gives the same change, because g(conj t) = conj g(t), and the circle, from arg t = -pi to pi, gives 2 pi m + o(1). (The orientation is: circle counterclockwise, then the upper side from -R_0 to 0, then the lower side from 0 to -R_0; the domain is on the left.)
The number of zeros is an integer, so it is m+1 resp. m, i.e. M. This proves the first claim. So g(H) misses (-e,e). If g(t_0) = +-e for some t_0 in H, then, g(H) being open, g(H) would meet (-e,e). []

*The coefficients.* Order the exponents of g: 0,1,...,[alpha], alpha, [alpha]+1,...,m. Let (a_0,...,a_{m+1}) be the corresponding coefficients: a_k = r_k for k <= [alpha]; a_{[alpha]+1} = -1; a_{k+1} = r_k for k >= [alpha]+1.
Put b_i = (-1)^i a_i. Then b_{[alpha]+1} = (-1)^{[alpha]} = sigma. The coefficients of g' are the a_i, i >= 1, times positive numbers.

**Lemma 4.2 (best approximation).** Let R_m be the best approximation of t^alpha on [0,1] by polynomials of degree <= m and e_m the error. Then e_m = E_{2m}(p) = E_{2m+1}(p) > 0, P_{2m}(x) = P_{2m+1}(x) = R_m(x^2), (R_m,e_m) is of type m+1, and
sigma(-1)^k r_k > 0 for k <= [alpha], sigma(-1)^k r_k < 0 for [alpha] < k <= m.
*Proof.* The first relations hold because the best approximation of an even function is even. By Chebyshev's theorem there are m+2 points of [0,1] at which g takes the values +-e_m alternately. So g has at least m+1 zeros in (0,1), and by 3.1 at least m+1 sign changes in a sequence of m+2 terms:
all a_i are non-zero and alternate, so all b_i have the sign of b_{[alpha]+1} = sigma. This is the claim on the signs. g' has m+1 terms, hence at most m zeros in (0,infinity) with multiplicity. Interior alternation points are zeros of g', so at most m of the m+2 points are interior: there are
exactly m+2 points, 0 and 1 are among them, and the m interior ones are all the zeros of g' in (0,infinity), each simple. So g is strictly monotone between neighbouring points and on [t_m,infinity). Finally g(0) = r_0 has the sign sigma. []

**Lemma 4.3 (prescribed larger error).** Let m >= [alpha]+2 and e > E_{2m-2}(p). There is a polynomial R of degree m such that (R,e) is of type m, sigma(-1)^k r_k > 0 for k <= [alpha], and for some j in {[alpha]+1,...,m}: sigma(-1)^k r_k <= 0 for [alpha] < k < j and sigma(-1)^k r_k >= 0 for j <= k <= m.
*Proof.* For real c let d(c) be the uniform distance on [0,1] from t^alpha - c t^m to the polynomials of degree <= m-1. It is continuous in c, d(0) = E_{2m-2}(p) < e, and d(c) -> infinity as |c| -> infinity, because t^m is not of degree <= m-1. Choose c with d(c) = e and sigma(-1)^m c > 0, let q be the best approximation, R = c t^m + q, g = R - t^alpha; r_m = c.
By Chebyshev's theorem (the space has dimension m) there are at least m+1 alternation points, so g has at least m zeros in (0,1) and the sequence (a_i) has V >= m sign changes. V = m+1 would force all b_i to have the sign sigma, but b_{m+1} = (-1)^{m+1} c has the sign -sigma. So V = m.
Hence either all a_i are non-zero and exactly one neighbouring pair has a_i a_{i+1} > 0 (i.e. b_i b_{i+1} < 0), or exactly one a_i vanishes and all consecutive non-zero terms alternate (then b changes sign exactly across the vanishing term, if it is not at an end of the sequence). In both cases the non-zero b_i change sign at most once. As b_{[alpha]+1} and b_{m+1} have opposite signs, the change
(and the vanishing term, if any) is situated after the index [alpha]+1. So b_i has the sign sigma for all i <= [alpha]+1, and for i > [alpha]+1 the sign is first sigma, then possibly one zero, then -sigma. Since b_{k+1} = (-1)^{k+1} r_k for k > [alpha], this is the claim on the signs.
In particular a_0 a_1 < 0, so the coefficients of g' have V-1 = m-1 sign changes and g' has at most m-1 zeros in (0,infinity). As in Lemma 4.2, at most m-1 alternation points are interior; so there are exactly m+1 of them, 0 and 1 included, the interior ones are all the zeros of g' in (0,infinity) and are simple, and g is strictly monotone between them and on [t_{m-1},infinity). g(0) = r_0 has the sign sigma, |g(0)| = d(c) = e. []

---

## 5. Compactness

**Lemma 5.1.** sup_m (2m)^p E_{2m}(p) < infinity.
*Proof.* |cos th|^p = a_0/2 + sum_{k>=1} a_{2k} cos 2k th with a_{2k} = (4/pi) int_0^{pi/2} cos^p th cos 2k th d th = 4 Gamma(p+1) / (2^{p+1} Gamma(1+p/2+k) Gamma(1+p/2-k)) (Gradshteyn-Ryzhik 3.631.9). By the reflection formula |a_{2k}| = C_p Gamma(k-p/2)/Gamma(k+1+p/2) = O(k^{-p-1}) for k > p/2.
So the series converges absolutely; cos 2k th is a polynomial of degree 2k in x = cos th, and E_{2m}(p) <= sum_{k>m} |a_{2k}| = O(m^{-p}). []

**Lemma 5.2.** Let n >= 1, let f be a polynomial of degree <= n with | |x|^p - f(x) | <= eps on [-n,n]. Then |f(z)| <= (1+eps)(1+|z|)^p e^{|z|} for all z in C.
*Proof.* Write z = (n/2)(q + 1/q), |q| >= 1, and h(q) = 1 + z/q = 1 + (n/2)(1 + q^{-2}). Then Re h >= 1. For |q| = 1, x = n cos th: |h|^2 = (1 + n cos^2 th)^2 + n^2 cos^2 th sin^2 th = 1 + 2n cos^2 th + x^2 >= 1 + x^2, so |f| <= |x|^p + eps <= (1+eps)|h|^p.
The function log|f(z)| - n log|q| - p log|h(q)| is subharmonic in |q| > 1, bounded above at infinity, and its boundary values are <= log(1+eps). By the maximum principle |f(z)| <= (1+eps)|q|^n |h|^p. Here |h| <= 1+|z|, and |z| >= (n/2)(|q| - 1/|q|) = n sinh(log|q|) >= n log|q|, i.e. |q|^n <= e^{|z|}. []

**5.3 (the limit).** Let m run through an infinite set, n = 2m, let (R_m, e_m) be of type M_m in {m,m+1}, let E_m^* = n^p e_m be bounded, and F_m(z) = n^p R_m(z^2/n^2), a polynomial of degree n. By homogeneity | |x|^p - F_m(x) | <= E_m^* on [-n,n]. By 5.2 and Montel's theorem, along a subsequence E_m^* -> E and F_m -> F locally uniformly in C.
The limit is even, real on R, |F(z)| <= (1+E)(1+|z|)^p e^{|z|} (so of exponential type <= 1), and | |x|^p - F(x) | <= E on R.

(5.4) *For no constant c is F(x) - c = x^p for all x > 0.* Otherwise F - c = z^p on C \ (-infinity,0], and continuity across the negative axis gives e^{i pi p} = e^{-i pi p}, so p is an integer; F even gives (-1)^p = 1, so p is an even integer. In particular **E > 0** (E = 0 would give F(x) = |x|^p).

Put G(z) = sigma (F(z) - z^p)/E on the closed right half-plane and G_m(z) = sigma (F_m(z) - z^p)/E_m^* = sigma (g_m/e_m)(z^2/n^2) for z in closed Q. Then G_m -> G locally uniformly on closed Q, and:

(5.5) G(0) = 1; G is real and |G| <= 1 on [0,infinity); Im G(iy) = -|s| y^p/E < 0 for y > 0; **G(Q) does not meet [-1,1]**.

Indeed G_m(0) = 1; F is real on iR since F is even and real on R, and Im (iy)^p = s y^p. For c in [-1,1] the functions G_m - c have no zeros in Q by Lemma 4.1 (z in Q iff z^2/n^2 in H); by Hurwitz' theorem G - c has no zeros in Q or vanishes identically, and the latter is excluded by (5.4).

---

## 6. The structure of the limit

**Lemma 6.1.** Let F, E, G be as in 5.3. There is a unique continuous phi on closed Q, analytic in Q, with phi(0) = 0, Im phi > 0 in Q, cos phi = G. It has the following properties.
(i) phi is real, strictly increasing and unbounded on [0,infinity).
(ii) For y > 0, phi(iy) = a + ib with 0 < a < pi, b > 0 and E sin a sinh b = |s| y^p; b -> infinity as y -> infinity.
(iii) phi(z) -> infinity as z -> infinity in closed Q. phi is univalent in Q, and the boundary of V = phi(Q) in C is Gamma union [0,infinity), Gamma = {phi(iy): y > 0}; V is contained in Q.
*Proof.* Existence, uniqueness and continuity on closed Q are 3.3 (phi(0) is in 2 pi Z since G(0) = 1; normalize it to 0).
(i) On [0,infinity) G is in [-1,1], so phi is real. By Schwarz reflection phi is analytic across (0,infinity); as Im phi > 0 above, d(Re phi)/dx = d(Im phi)/dy >= 0 on (0,infinity), and phi is not constant, so it is strictly increasing. Unboundedness is shown below.
(ii) By (5.5) sin a sinh b = |s| y^p/E > 0, and b >= 0, so b > 0 and sin a > 0. By continuity and a(0) = 0, a stays in (0,pi). sinh b >= |s| y^p/E.
(iii) f = 1/(phi + i) is bounded by 1 on closed Q. By (ii) f(iy) -> 0. By (i) f(x) has a limit f_0 as x -> +infinity, f_0 = 1/(l+i) or 0 according as phi(x) -> l < infinity or phi(x) -> infinity. The bounded function h = f(f - f_0) tends to 0 along both rays of bd Q. By the two-constants theorem (harmonic measure of a bounded part of bd Q tends to 0
at infinity) h -> 0 uniformly as z -> infinity in Q. If f_0 != 0, then on the arc |z| = r in closed Q, r large, f would pass from near f_0 to near 0 while f(f-f_0) stays small: impossible by continuity. So f_0 = 0, phi(x) -> infinity, and f -> 0 uniformly. Put f(infinity) = 0; f is continuous on the closed Jordan domain and
injective on its boundary: phi is strictly increasing on [0,infinity); on iR_+ the point phi(iy) = a + ib determines y through (ii) and is not real; and f != 0 at finite points. By 3.2 f, and so phi, is univalent in Q and bd V = Gamma union [0,infinity).
Finally V is in {Im w>0}. The set Sigma = {Re w < 0 < Im w} is connected and does not meet bd V. If V met Sigma, then Sigma would be in V, so (-infinity,0) would be in the closure of V, hence (not being in bd V) in V, a contradiction. So V has no points with Re w < 0, and being open none with Re w = 0. []

**6.2 (passing to the half-plane).** Extend phi to closed P by phi(conj z) = conj phi(z). It is continuous, analytic in P, univalent in P (phi(Q) is above the real axis, phi((0,infinity)) = (0,infinity), the rest is below), cos phi = G on closed P, so

  F(z) = z^p + sigma E cos phi(z), Re z >= 0.

Put psi(z) = i phi(-iz), z in closed H. Then psi is univalent in H, psi(0) = 0, psi(H) is in H by (iii), psi(-conj z) = -conj psi(z). For x > 0, psi(x) = i conj(phi(ix)) = i(a - ib) = b + ia, i.e. u(x) = b > 0, v(x) = a in (0,pi). With the symmetry this gives, with **L = E/|s|**,

  L sin v(x) sinh u(x) = sgn(x)|x|^p, x in R.

gamma = psi(R) is simple and tends to infinity at both ends (Lemma 6.1), lies in {0 <= Im w < pi}. By 6.1(iii), psi(H) = i(V union (0,infinity) union conj V) is open, connected, with boundary i(Gamma union {0} union conj Gamma) = gamma. So it is a component of C \ gamma. It contains i(0,infinity), hence the connected set {Im w >= pi}, which does not meet gamma. By the
Jordan curve theorem on the sphere C \ gamma has exactly two components; the other one contains the lower half-plane. For x != 0, cosh psi(z) = sigma(F(-iz) - (-iz)^p)/E is analytic near x and not +-1 at x, so psi is analytic near x; and (Im cosh psi)'(x) = (sinh u sin v)'(x) = p|x|^{p-1}/L != 0, so psi'(x) != 0: gamma is a regular real-analytic curve off 0.

---

## 7. Normalization at infinity

**Lemma 7.1.** In the situation of 5.3 and 6.2: 0 <= Im psi(z) - Im z <= pi for z in H.
*Proof.* *Step 1.* Let (R,e) be of type M, G_0 = sigma g/e on closed H, and Theta the lift: cos Theta = G_0, Im Theta > 0 in H, Theta continuous on closed H, Theta(0) = 0 (3.3 and Lemma 4.1). As in 6.1(i) Theta is real and increasing on [0,1]; since G_0 passes monotonically from (-1)^{j-1} to (-1)^j on [t_{j-1},t_j], Theta(1) = pi M. On (1,infinity) G_0 is real, |G_0| > 1, so Re Theta is in pi Z,
i.e. Re Theta = pi M. On (-infinity,0), Im G_0(-y) = -|s| y^alpha/e < 0 gives, as in 6.1(ii), 0 < Re Theta < pi. Re Theta is bounded: as |t| -> infinity, |G_0| -> infinity and e^{-i Theta} = 2G_0 - e^{i Theta} = (2 sigma r_m/e) t^m (1 + o(1)), so Re Theta = const - m arg t + o(1).
Let B(t) = Re[Theta(t) - 2M arcsin(sqrt t)], where arcsin maps closed Q onto {0 <= Re w <= pi/2, Im w >= 0}. B is bounded and harmonic in H and continuous on its closure. On (0,1) both Theta and arcsin sqrt t are real and analytic, so B extends by B(conj t) = B(t) to a bounded harmonic function in C \ ((-infinity,0] union [1,infinity)). On (-infinity,0], arcsin(sqrt t) is in iR and B = Re Theta is in [0,pi];
on [1,infinity), Re arcsin sqrt t = pi/2 and B = 0. By the maximum principle for bounded harmonic functions (one exceptional boundary point, infinity) 0 <= B <= pi.
*Step 2.* Let phi_m(z) = Theta_m(z^2/n^2), z in closed Q. Then cos phi_m = G_m and by Step 1

  (7.1) 0 <= Re phi_m(z) - 2 M_m Re arcsin(z/n) <= pi, z in Q.

Here 2M_m/n = M_m/m -> 1, so 2M_m arcsin(z/n) -> z.
*Step 3: phi_m -> phi in Q.* For small d let U_d be the component of {|cos w - 1| < d} that contains 0; diam U_d -> 0 as d -> 0. Since G_m -> G uniformly near 0 and G(0) = 1, there are r_d > 0, m_d with |G_m - 1| < d on closed Q intersected with B(0,r_d) for m >= m_d; as phi_m(0) = 0, phi_m maps this connected set into U_d. The maps phi_m: Q -> {Im w>0} form a normal family, and the limit infinity is excluded by this boundedness.
Let phi^ be the limit of a subsequence. Then cos phi^ = G = cos phi, Im phi^ >= 0, and phi^(z) -> 0 as z -> 0. From cos phi^ = cos phi we get phi^ = +-phi + 2 pi k; z -> 0 gives k = 0, and Im phi > 0 gives the sign +. So phi^ = phi, and the whole sequence converges.
*Step 4.* Letting m -> infinity in (7.1): 0 <= Re phi(z) - Re z <= pi in Q, and by symmetry in P. Since Im psi(z) = Re phi(-iz) and Im z = Re(-iz), this is the claim. []

By 3.4 (psi(i) = i phi(1) is purely imaginary) and v = Im psi on R,

  (7.2) psi(z) = z + (1/pi) int_R v(t) [1/(t-z) - t/(1+t^2)] dt,  |psi(z) - z| <= pi + log(2 + |z-i|^2/Im z),  z in H,

where for the second relation we used |psi_0(i)| = Im psi(i) - 1 <= pi, psi_0 = psi - z.

---

## 8. Behaviour of v at infinity

Let F(z) = sum f_k z^{2k}. If f = lim n^{p-2k} r_k along the subsequence, the signs of the r_k pass to the f_k (weakly).

**Lemma 8.1.** In the situation of 5.3-7.1 suppose that for some k_0 and eps in {1,-1}: eps sigma (-1)^k f_k >= 0 for all k >= k_0. Then u(x)/x -> 1 as x -> +infinity, and v(x) -> pi if eps = -1, v(x) -> 0 if eps = +1. For large x the distance of v(x) to this limit is at most (pi/2)|x|^p/(L sinh u(x)).
*Proof.* Let S(r) = sum_{k>=k_0} |f_k| r^{2k}, S_1(r) = sum_{k<k_0} |f_k| r^{2k}. Fix th in (0,pi/2), z = re^{i th}. By 6.2, |F(-iz)| >= E|cosh psi(z)| - r^p >= E sinh|Re psi(z)| - r^p, and by (7.2) Re psi(z) >= r cos th - O(log r). As |F(-iz)| <= S(r) + S_1(r), liminf log S(r)/r >= cos th. Letting th -> 0: liminf log S(r)/r >= 1.
For x > 0, sigma F(ix) = sum sigma(-1)^k f_k x^{2k} = eps S(x) + O(1+x^{2k_0}). Hence S(x) <= |F(ix)| + O(1+x^{2k_0}) and limsup log S(x)/x <= 1. Taking real parts in cosh psi(x) = sigma(F(-ix) - (-ix)^p)/E (F is even):

  (8.1) cosh u(x) cos v(x) = (1/E)[sigma F(ix) - sigma x^p cos(pi p/2)] = (eps S(x) + O(1+x^{2k_0}+x^p))/E.

So for large x, eps cos v(x) > 0 and cosh u(x) >= S(x)/(2E); and sinh u(x) <= |cosh psi(x)| <= (|F(ix)| + x^p)/E. Therefore u(x)/x -> 1. By (EQ) sin v(x) = x^p/(L sinh u(x)) -> 0, and the sign of cos v decides between 0 and pi. The last claim is sin d >= 2d/pi for 0 <= d <= pi/2. []

**Lemma 8.2.** Let psi: H -> H be analytic, continuous on closed H, symmetric, with (EQ) and 0 <= Im psi(z) - Im z <= pi. Suppose that u(x)/x -> 1 and v(x) -> kappa in {0, pi} as x -> +infinity, and that
Phi(z) = (-iz)^p + sigma L|s| cosh psi(z) extends to an entire function with |Phi(z)| <= C_eta e^{(1+eta)|z|} for every eta > 0. (By 8.1, 7.1 and 5.3 this holds in the situation of 8.1, with Phi(z) = F(-iz).)
Let delta = v - kappa. Then delta is even, delta(t) = O(e^{-(1-eta)|t|}) for all eta > 0,

  psi(z) = z + i kappa + (1/pi) int_R delta(t) dt/(t-z),  psi(z) = z + i kappa - (1/(pi z)) int_R delta dt + O(|z|^{-3})

uniformly as z -> infinity in closed H, and phi(x) = x + kappa + (x/pi) int_R delta(t) dt/(t^2+x^2) for x > 0. In both cases x < phi(x) < x + pi.
*Proof.* Decay: sin v(x) = x^p/(L sinh u(x)) and |delta| <= (pi/2) sin v near infinity. As psi(i) is in iR by symmetry, (7.2) holds. (1/pi) int_R kappa[1/(t-z) - t/(1+t^2)]dt = i kappa in H, and int delta t/(1+t^2) dt = 0 by evenness; this gives the first formula from (7.2), and phi(x) = -i psi(ix) the last one (again by evenness). For t != 0 we have 0 < v < pi (6.2, or 11.1 below), so -pi < delta < 0 if kappa = pi and 0 < delta < pi if kappa = 0; and (x/pi) int pi dt/(t^2+x^2) = pi: so x < phi(x) < x+pi.
*Derivative bound.* For x >= 1, psi'(x) = (cosh psi)'(x)/sinh psi(x), |sinh psi(x)| >= sinh u(x) >= c_eta e^{(1-eta)x}, and (cosh psi)' = sigma(Phi'(z) + ip(-iz)^{p-1})/(L|s|) is O(e^{(1+eta)x}) at x by the bound for Phi and Cauchy's estimate. So |delta'(x)| = O(e^{2 eta x}) for every eta.
*Expansion.* 1/(t-z) = -1/z - t/z^2 - t^2/z^3 + t^3/(z^3(t-z)); int t delta dt = 0. So it is enough that J(z) = int k(t)dt/(t-z), k = t^3 delta, is bounded for z in H, |z| >= 2. If Im z >= 1/2 this is clear since k is integrable. If Im z < 1/2, let x = Re z, |x| > 1.9. The part |t-x| >= 1/2 is at most 2||k||_1. For |t-x| < 1/2 write k(t) = k(x) + (k(t)-k(x)); |int_{|t-x|<1/2} dt/(t-z)| <= pi;
with |k| <= C e^{-|x|/2}, |k'| <= C e^{|x|/8} near x, and tau = e^{-|x|/8}/2: int |k(t)-k(x)|/|t-x| dt <= 2 tau C e^{|x|/8} + 4C e^{-|x|/2} log(1/tau) = O(1). Real z are covered by continuity. []

---

## 9. Uniqueness of the extremal function; end of the proof of Theorem 1(a),(b),(c),(e)

**Lemma 9.1.** Let 0 < x_1 < x_2 < ... and limsup (x_k - pi(k-1)) < pi/2. Let D be entire of exponential type <= 1, |D(x)| <= C_eta (1+|x|)^eta on R for every eta > 0, and let D have at least 2 #{k : x_k <= r} zeros in |z| <= r for every r > 0 (with multiplicity). Then D = 0 identically.
*Proof.* Let h_k = max(0, x_k - pi(k-1)), h = limsup h_k < pi/2, H_0 = sup h_k, r = r_J = pi J + H_0 + 1. If D is not 0, then by 3.5: int_1^r n(t)dt/t <= 2r/pi + eta log r + O_eta(1) = 2J + eta log J + O_eta(1). On the other hand
int_1^r n(t)dt/t >= 2 sum_{k=1}^{J+1} log(r/max(1,x_k)) >= 2 log r - O(1) + 2 sum_{j=1}^J [log(J/j) - h_{j+1}/(pi j)], because x_{j+1} <= pi j + h_{j+1} <= r and log(pi j + h) <= log(pi j) + h/(pi j). By Stirling (J! <= e sqrt(J) (J/e)^J), sum_j log(J/j) >= J - (1/2)log J - 1. So the left side is at least 2J + (1 - 2h/pi - o(1)) log J - O(1). For eta < 1 - 2h/pi this is a contradiction as J -> infinity. []

**Lemma 9.2.** If D is real-analytic and not identically 0 near [y_0,y_N], y_0 < ... < y_N and (-1)^j D(y_j) >= 0 for all j, then D has at least N zeros in [y_0,y_N] (with multiplicity).
*Proof.* If all D(y_j) = 0 this is clear. Let j_0 < ... < j_q be the indices with D(y_j) != 0. Between y_{j_i} and y_{j_{i+1}} the number of zeros has the parity of j_{i+1} - j_i and is at least j_{i+1} - j_i - 1, hence at least j_{i+1}-j_i. Before y_{j_0} there are at least j_0 zeros, after y_{j_q} at least N - j_q. Add up. []

**Proposition 9.3 (characterization by alternation).** Let F_0 be entire of exponential type <= 1, e > 0, | |x|^p - F_0(x) | <= e on R, and let 0 = x_0 < x_1 < ... satisfy F_0(+-x_k) - x_k^p = sigma(-1)^k e (k >= 0) and limsup(x_k - pi(k-1)) < pi/2. Then e = A(p), and F_0 is the only entire function G of exponential type <= 1 with sup_R | |x|^p - G | <= e.
*Proof.* For an entire function G put G_r = (G(z) + conj G(conj z))/2, G_i = (G(z) - conj G(conj z))/(2i); these are entire, of exponential type <= 1 if G is, and equal to Re G, Im G on R. If | |x|^p - G | <= e then (G_r - |x|^p)^2 + G_i^2 <= e^2 on R.
For G = F_0: G_i is bounded on R and vanishes at all points +-x_k, so G_i = 0 by 9.1, i.e. F_0 is real on R. Now let G be any function as in the statement. D = F_0 - G_r is real and bounded on R, and sigma(-1)^k D(+-x_k) = e - sigma(-1)^k (G_r(+-x_k) - x_k^p) >= 0. The 2k+1 points -x_k < ... < x_0 < ... < x_k carry alternating signs, so by 9.2 D has at least 2k zeros in [-x_k,x_k] unless D = 0.
By 9.1 D = 0. So G_r = F_0, hence G_i(+-x_k)^2 <= e^2 - e^2 = 0, and G_i vanishes by 9.1. So G = F_0. Clearly A(p) <= e. If A(p) < e, some G has sup | |x|^p - G | < e, but sup | |x|^p - F_0 | = e (attained at 0), a contradiction. []

**Proof of Theorem 1(a),(b),(c),(e).** Apply 5.3 to the best approximations (Lemma 4.2, type m+1; bounded by 5.1). Let F, E be a limit along a subsequence. By 4.2, sigma(-1)^k f_k <= 0 for all k > [alpha]; so 8.1 holds with eps = -1, and v -> pi, kappa = pi. By 6.1(i) and 8.2, phi is an increasing homeomorphism of [0,infinity) and phi(x) = x + pi - o(1). Let phi(x_k) = pi k. Then x_0 = 0, x_k - pi(k-1) -> 0, and
F(+-x_k) - x_k^p = sigma E cos(pi k) = sigma (-1)^k E. By 9.3 E = A(p) and F is the unique extremal function. Thus the limit does not depend on the subsequence: (2m)^p E_{2m}(p) -> A(p) > 0, and F_m -> F for the full sequence. For odd n = 2m+1, E_n = E_{2m}, P_n = P_{2m}, and ((2m+1)/2m)^p -> 1. This is (a). (b), (c) are 6.2 with E = mu(p). (e) is 8.2 with rho = -delta; rho > 0, so c_1 > 0. In particular u(x) = x + c_1/x + O(x^{-3}) for x -> +infinity, so sin rho(x) = x^p/(L sinh u(x)) = (2/L)x^p e^{-x}(1+O(1/x)), which is the first assertion of (e). The formula for F(x), x > 0, follows from
phi(x) = -i psi(ix) = x + pi - c_1/x + O(x^{-3}). []

**Remark 9.4 (the corner at 0; not used).** If p < 2, then 1 - G(z) = z^p(1+o(1))/E at 0, so phi(z) = (2/E)^{1/2} z^{p/2}(1+o(1)): the region above gamma has at 0 an angle of opening pi p/2. If p > 2, phi(z) = kappa_0 z(1+o(1)) with kappa_0^2 = -2 sigma f_1/E > 0 (f_1 = 0 would give phi ~ const z^{q/2} with q > 2, impossible for a
univalent map of Q into Q): the angle is pi. For p = 1 the angle is pi/2.

---

## 10. Monotonicity of v: Theorem 1(d)

Let x > 0. By 6.2, E cosh psi(x) = sigma(F(ix) - (-ix)^p) (F is even). The operator p - x d/dx kills (-ix)^p and multiplies x^{2k} by p - 2k. By Lemma 4.2, in the limit, sigma(-1)^k f_k >= 0 for k <= [alpha], where p - 2k > 0, and sigma(-1)^k f_k <= 0 for k > [alpha], where p - 2k < 0; and f_0 = F(0) = sigma E. Hence

  (10.1) N(x) := p cosh psi(x) - x psi'(x) sinh psi(x) = (1/E) sum_k sigma(-1)^k (p-2k) f_k x^{2k} = (1/E) sum_k |p-2k| |f_k| x^{2k} >= p.

In particular N(x) is real. Multiply x psi' = (p cosh psi - N)/sinh psi by |sinh psi|^2 and use cosh(psi) conj(sinh psi) = (sinh 2u - i sin 2v)/2, conj(sinh psi) = sinh u cos v - i cosh u sin v:

  (10.2) x |sinh psi|^2 v' = sin v (N cosh u - p cos v) >= p sin v (cosh u - cos v) > 0,
  (10.3) x |sinh psi|^2 u' = sinh u (p cosh u - N cos v).

So **v'(x) > 0 for all x > 0**. With v(0) = 0 and v -> pi this proves the first part of (d). Each line Im w = v_0, 0 < v_0 < pi, meets gamma exactly at +-g(v_0) + i v_0, where g(v(x)) = u(x); g is continuous, g(0+) = u(0) = 0, g(pi-) = infinity. The segment |u| < g(v_0) contains i v_0 in psi(H) and does not meet gamma, so it lies in psi(H). The ray u > g(v_0) lies in one component of C \ gamma. As v' != 0, gamma
crosses the line transversally at g(v_0) + i v_0, and near a point of gamma the two sides of the smooth arc belong to different components of C \ gamma (each point of a Jordan curve is a boundary point of both components, and near this point the complement of gamma has exactly two local pieces). So the ray is outside psi(H). By symmetry the same holds on the left. The last assertion of (d) is (10.3). This completes the proof of Theorem 1. []

**Proof of Corollary 6.** dv is a positive measure on (0,infinity) of total mass pi. For z in H, by (7.2), the symmetry of v and integration by parts (v(0) = 0; the logarithm is the branch that tends to 0 as t -> infinity)

  psi(z) = z + (1/pi) int_0^infinity v(t)[1/(t-z) - 1/(t+z)] dt = z + (1/pi) int_0^infinity log((t+z)/(t-z)) dv(t).

For Re z > 0 the real part of the logarithm is positive, so Re psi(z) > Re z, and by Fatou's lemma, z -> x: u(x) - x >= (1/pi) int log|(t+x)/(t-x)| dv(t) > 0. For z = ix: phi(x) = x + (2/pi) int_0^infinity v(t) x dt/(t^2+x^2) = x + pi - (2/pi) int_0^infinity arctan(t/x) dv(t).
For t > 0 the function x -> -arctan(t/x) has the derivative t/(x^2+t^2) > 0, which decreases strictly in x. So phi(x) - x is strictly increasing and strictly concave; its limits are 0 and pi. By (12.1) (or 6.2) | |x|^p - F(x) | = mu(p)|cos phi(x)| for x >= 0, which gives the points x_k. As phi increases by pi on [x_k,x_{k+1}] and phi' decreases to 1, the gaps increase strictly
and tend to pi from below; so x_k - pi(k-1) decreases strictly, and it tends to 0 by Section 9. Finally x_k + pi - c_1/x_k + O(x_k^{-3}) = pi k gives the asymptotics. []

---

## 11. Proof of Theorem 2

Let psi, L be as in Theorem 2, E' = L|s|.
**11.1.** For x != 0 (EQ) gives sin v(x) != 0. Since v >= 0, v is continuous and v(0) = 0, we get 0 < v < pi on R \ {0}. Im psi is a positive harmonic function, continuous on closed H, so Im psi(z) = A Im z + (Poisson integral of v) (Garnett, Bounded Analytic Functions, Thm I.3.5), and A = lim Im psi(iy)/y = 1. So psi_0 = psi - z satisfies 0 <= Im psi_0 <= pi, and 3.4 applies to it.
**11.2 (an entire function).** For z in closed H let Phi(z) = (-iz)^p + sigma E' cosh psi(z). For real x > 0, Im (-ix)^p = -s x^p and Im sigma E' cosh psi(x) = sigma E' sinh u sin v = sigma |s| x^p = s x^p; for x < 0, Im(-ix)^p = s|x|^p and the other term is -s|x|^p. So Phi is real on R and extends by reflection to an entire function, Phi(conj z) = conj Phi(z).
By 3.4, |Phi(z)| <= |z|^p + E' e^{|Re z| + |psi_0(i)|}(2 + |z-i|^2/Im z) in H, and 3.6 gives |Phi(z)| <= C(1+|z|)^N e^{|Re z|} in C with some N. So Phi is of exponential type <= 1.
**11.3 (Phi is even).** Let psi(iy) = U(y) + iV(y), y >= 0. V(y) = y + (Poisson integral of v at iy), and v -> pi at +-infinity, so V(y) = y + pi + o(1); V(0) = 0. Let y_k be the least y with V(y) = pi k, k >= 1. Then y_1 < y_2 < ..., and for each eta > 0, V(pi(k-1) + eta) >= pi k for large k, so limsup(y_k - pi(k-1)) <= 0.
Further U(y) = U(1) + (1/pi) int_0^infinity w(t)[t/(t^2+y^2) - t/(1+t^2)] dt with w(t) = v(t) - v(-t) -> 0; for y >= 1 the bracket has a constant sign and its integral is -log y; so |U(y)| <= eta log y + O_eta(1) for every eta > 0.
Consider D(z) = Phi(iz) - Phi(-iz), entire, odd, of exponential type <= 1. For y > 0, Phi(-iy) = conj Phi(iy), so D(y) = 2i Im Phi(iy) = 2i sigma E' sinh U(y) sin V(y) ((-i . iy)^p = y^p is real). So |D(y)| <= C_eta(1+|y|)^eta for every eta > 0, and D(+-y_k) = 0. By 9.1, D = 0.
**11.4.** So F(z) = Phi(iz) is an even entire function of exponential type <= 1; F(y) is real for real y, since conj Phi(iy) = Phi(-iy) = Phi(iy). For y > 0 we get sinh U(y) sin V(y) = 0. U and V are real-analytic on (0,infinity) and V is not constant, so U = 0 identically. Hence F(y) - y^p = sigma E' cos V(y), y > 0, and | |y|^p - F(y) | <= E' on R; F(+-y_k) - y_k^p = sigma(-1)^k E' for k >= 0 (y_0 = 0). By 9.3, E' = A(p) = mu(p) and F is the extremal function. By 11.2 and Theorem 1(b), cosh psi = cosh psi_1 in H, where psi_1 is
the map of Theorem 1; so psi = +-psi_1 + 2 pi i k; the value at 0 gives k = 0 and the positivity of the imaginary parts gives psi = psi_1. []

---

## 12. Proof of Theorem 3 and Corollary 5

**12.1 (symmetric solutions).** Let psi be symmetric, analytic H -> H, continuous on closed H, psi(0) = 0, psi(iy)/(iy) -> 1, with (EQ); E = L|s|. 11.1 and 11.2 did not use v -> pi, so 0 < v < pi off 0, 0 <= Im psi(z) - Im z <= pi, and Phi(z) = (-iz)^p + sigma E cosh psi(z) extends to an entire function, real on R,
|Phi(z)| <= C(1+|z|)^N e^{|Re z|}. By symmetry psi(iy) = i phi(y) with phi(y) real, so Phi(iy) = y^p + sigma E cos phi(y) is real for y > 0, hence Phi(-iy) = conj Phi(iy) = Phi(iy): Phi is even. So F(z) = Phi(iz) is an even entire function of exponential type <= 1, real on R, and

  (12.1) F(x) - |x|^p = sigma E cos phi(|x|), x in R.  In particular | |x|^p - F(x) | <= E on R.

**(i), (ii).** By (12.1) L|s| = E >= A(p) = mu(p), i.e. L >= L_0. If L = L_0, then F is the function of Theorem 1(a), and psi = psi_1 as at the end of 11.4. The map of Theorem 1 has all the required properties.

**(iii), existence.** Let L > L_0, E = L|s| > mu(p), n = 2m, e = E n^{-p}. As n^p E_{2m-2}(p) -> mu(p) < E, we have e > E_{2m-2}(p) for large m. Take R_m from Lemma 4.3 (type M = m) and apply 5.3 with E_m^* = E. This gives F, phi, psi with all the properties in Sections 6 and 7; in particular psi is univalent, symmetric, maps H onto the region above the simple curve psi(R), and (EQ) holds with L = E/|s|.
Let j = j_m be the index in Lemma 4.3. Pass to a subsequence with j_m -> infinity or j_m = j constant. In the first case sigma(-1)^k f_k <= 0 for every k > [alpha], so 8.1 holds with eps = -1, and v -> pi; by (7.2) psi(iy)/(iy) -> 1, and Theorem 2 gives L = L_0, a contradiction. So j_m = j, sigma(-1)^k f_k >= 0 for k >= j, 8.1 holds with eps = +1, and v -> 0. By 8.2 psi(z)/z -> 1 in the closed half-plane.

**(iii), uniqueness.** Let L > L_0, and let psi_1, psi_2 be two maps as in Theorem 3 with this L; phi_i, F_i as in 12.1. Since u_i(x)/x -> 1, sin v_i(x) = x^p/(L sinh u_i(x)) -> 0 as x -> +infinity, so v_i -> 0 or v_i -> pi by continuity; the second is excluded by Theorem 2. So 8.2 applies with kappa = 0: for x > 0

  (12.2) x < phi_i(x) < x + pi,  phi_i(x) = x + d_i/x + O(x^{-3}) (x -> infinity),  d_i = (1/pi) int_R v_i dt.

Suppose that K = F_1 - F_2 = sigma E (cos phi_1(|x|) - cos phi_2(|x|)) is not identically 0. Let y_0 = 0 and let y_k be the least y > 0 with phi_1(y) = pi k, k >= 1. By (12.2) y_k < pi k; clearly y_k increases. As sigma(-1)^k K(+-y_k) = E(1 - (-1)^k cos phi_2(y_k)) >= 0, by 9.2

  (12.3) K has at least 2k zeros in [-y_k, y_k], k >= 1.

*Case d_1 != d_2*, say d_1 > d_2. Then 0 < phi_1(x) - phi_2(x) < pi for x >= X. Let k be large and pi(k-1) <= x <= y_k. Then phi_2(x) < phi_1(x) <= pi k (y_k is the first point where phi_1 = pi k) and phi_i(x) > x >= pi(k-1). So (phi_1+phi_2)/2 is in (pi(k-1), pi k), and K(x) = -2 sigma E sin((phi_1+phi_2)/2) sin((phi_1-phi_2)/2) is not 0. Hence, for k >= k_0, all the zeros in (12.3)
lie in |x| < pi(k-1). So Lemma 9.1 applies with x_k = y_k for k < k_0 and x_k = pi(k-1) for k >= k_0, and K = 0, a contradiction.
*Case d_1 = d_2.* Then phi_1 - phi_2 = O(x^{-3}) and |K(x)| <= C(1+|x|)^{-3} on R. By 3.5 with N = -3 and r = pi J: int_1^r n(t)dt/t <= 2J - 3 log J + O(1). By (12.3), since max(1,y_k) <= pi k, int_1^r n(t)dt/t >= 2 sum_{k=1}^J log(J/k) >= 2J - log J - 2, a contradiction for large J.
So K = 0, F_1 = F_2, cosh psi_1 = cosh psi_2 in H, and psi_1 = psi_2 as at the end of 11.4. []

**Corollary 5.** Let phi = phi_L. By 6.2 the function F of (iii) is F_L; it has exponential type <= 1, and exactly 1 by 8.1. |F_L - |x|^p| = L|s| |cos phi(|x|)| <= L|s|, with equality at y_j = phi^{-1}(pi j), F_L(+-y_j) - y_j^p = sigma(-1)^j L|s|. By 8.2, y_j < pi j < y_j + pi. The sign in the Corollary is -sigma(-1)^j = (-1)^{j+[p/2]+1}, and [p/2]+1 is the least integer exceeding p/2, as in Lubinsky's (1.8). Since L|s| > mu(p) = A(p), F_L is not the best approximant.
(By (12.2) y_j - (j-1)pi -> pi, whereas for the extremal function this difference tends to 0: F_L has asymptotically one pair of alternation points less.) The last statement of the Corollary is Proposition 9.3. []

---

## 13. The printed equation (Theorem 4) and how it relates to the authors' text

*Proof of Theorem 4.* Let F(z) = z^p + sigma mu(p) cos phi(z), psi(x) = i phi(-ix) = u + iv. For x > 0 take imaginary parts at z = -ix: F(-ix) is real, Im(-ix)^p = -s x^p, Im cos phi(-ix) = Im cosh psi(x) = sinh u sin v. So mu(p) sinh u(x) sin v(x) = sigma s x^p = |s| x^p. If also L sin v sinh u = x for all x > 0, then L|s| x^p = mu(p) x for all x > 0; hence L != 0 and x^{p-1} is constant, i.e. p = 1. []

What the authors write: (7.5), derived from (7.2)-(7.4) for general p, contains lambda^p; the finite-interval analogue (5.3) contains |sin(pi p/2)| y^p. The equation with right-hand side y, "L sin u(y) sinh v(y) = y", is formula (7.2) of the earlier preprint of Peherstorfer and Yuditskii (arXiv:math/0608253, Theorem 7.1), where only |x| (p = 1) is treated. So (7.6) and (7.7) are the p = 1 case, carried over to a statement
that is formulated for general p; the right-hand side should be sgn(x)|x|^p, or the conjecture should be read for p = 1. In both readings it is now proved. For p != 1 the printed equation has, by Theorem 2 applied with p = 1, the solution belonging to |x|, not to |x|^p.
A second slip, without consequences: after "We define rho := pi - v" the kernel -1/(x+z) is lost. With rho extended evenly the correct formula is psi(z) = z + i pi - (1/pi) int_{-infinity}^{infinity} rho(x)dx/(x-z) (Theorem 1(e)), so in (7.7) rho~ must be defined with the integral over R:
**L sin rho(x) sinh(x + rho~(x)) = x^p, x > 0, rho~(x) = -(1/pi) p.v. int_R rho(|t|)dt/(t-x)**. By Theorem 2 this equation has exactly one solution (L, rho) with rho(0) = pi, rho(+infinity) = 0 and psi in the stated class.

---

## 14. Numerical evidence (floating point, not used in the proofs)

`code_A/solve_curve.py` solves the corrected (7.7) by Newton's method for (rho, L) (logarithmic grid, step h; the discretization error is of order h^2). `code_A/remez_check.py` computes E_{2m}(p) by the Remez algorithm (40 digits, m = 4,...,16) and extrapolates (2m)^p E_{2m}(p); it does not use the equation.

| p | mu from the equation, h = 0.1 | h = 0.05 | h = 0.025 | extrapolated in h^2 | mu from Remez |
|---|---|---|---|---|---|
| 1 | 0.2801667531 | 0.2801687990 | 0.2801693223 | 0.2801694967 | 0.2801694989 |
| 3 | 0.5910988234 | 0.5911049618 | 0.5911064642 | 0.5911069650 | 0.5911069475 |
| 1/2 | 0.3486460005 | 0.3486476624 | 0.3486480886 | 0.3486482307 | 0.3486482327 |
| 3/2 | 0.1783580009 | 0.1783597399 | 0.1783601826 | 0.1783603302 | 0.1783603315 |

("mu from the equation" is L|sin(pi p/2)|; the known value for p = 1 is 0.2801694990238691...) The commands are `python3 solve_curve.py p h smin smax` with (smin,smax) = (-40,4.2), (-12,4.2), (-60,4), (-40,4.2) and `python3 remez_check.py p`.

*Second family (Theorem 3(iii)).* `python3 second_family.py p Estar m` computes the polynomials of Lemma 4.3. For p = 1, L|s| = 0.5 (> mu(1) = 0.28017) and m = 12 there are 13 = m+1 alternation points, y_j/pi = 0, 0.644, 1.732, 2.759, 3.706, ... (each in (j-1, j)), and on the boundary curve
v = 1.349, 2.028, 2.035, 1.417, 0.363, 0.034, 0.005 at x = 1, 3, 4, 5, 6, 8, 10: v rises above pi/2, turns and tends to 0, as Theorem 3 says. For p = 3, L|s| = 1 (> mu(3) = 0.5911) the same happens later: v = 0.369, 1.401, 2.351, 2.899, 2.915, 0.001 at x = 1, 3, 6, 10, 15, 20.

*Checks of the lemmas.* `python3 check_lemmas.py` confirms, for p = 0.5, 1, 1.5, 3, 3.7, 5.3 and m = 6 or 7, the sign patterns of Lemmas 4.2 and 4.3 and the numbers m+1 and m of zeros in the slit plane (Lemma 4.1). `python3 check_expansion.py` confirms (e): for p = 1, c_1 = 2.72136, and at x = 12 u - x = 0.23658, c_1/x + c_3/x^3 = 0.23459
(c_3 = (1/pi) int t^2 rho). `python3 check_alternation.py` compares the alternation points computed from the equation, x_k = phi^{-1}(pi k), with those of the best polynomials (Remez, extrapolated in m): for p = 1
x_1, ..., x_5 = 1.203325, 3.742241, 6.659254, 9.693278, 12.773667 (equation) and 1.203326, 3.742243, 6.659255, 9.693261, 12.773564 (polynomials); the gaps 1.2033, 2.5389, 2.9170, 3.0340, 3.0804, 3.1026, 3.1147 increase towards pi (Corollary 6). The outputs are saved in `code_A/output.txt`.

In the runs of the table v is increasing (as proved) and u is increasing (proved only where v >= pi/2), so numerically gamma is also a graph over the u-axis.

---

## 15. What this means for the sheet, and what stays open

- Conjecture 7.1 is proved for p = 1 as printed, and for all p > 0 that are not even integers with the right-hand side sgn(x)|x|^p, L = mu(p)/|sin(pi p/2)|. The assertion "v -> pi" made after the conjecture is proved, also with the rate O(x^p e^{-x}).
- The normalization in the conjecture together with (7.6) does not determine the map: there is one symmetric solution for each L >= L_0 = mu(p)/|sin(pi p/2)|, and none for L < L_0. The one that belongs to the extremal function is singled out by the minimality of L, or by v -> pi. This is an implicit characterization of the Bernstein constant by a nonlinear equation:
  mu(p) = |sin(pi p/2)| min{L : (EQ) is solvable in the symmetric class}.
- Open: an explicit solution of (7.7), i.e. a formula for phi or mu(p) (the authors' "we are unable to find a way to get its explicit solution"; Lubinsky's Problems 2.1 and 2.2); whether u is increasing (i.e. whether gamma is also a graph over the u-axis); whether (EQ) has non-symmetric solutions for L > L_0 (for v -> pi there are none, by Theorem 2).

---

## 16. Literature

**Read (full texts, copies in /tmp).**
- F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, arXiv:0903.3652v1 (Constr. Approx. 29 (2009), 23-39): all of it. Theorem 5.1 is the structure of the extremal *polynomial* on two intervals, a > 0 (Chebyshev's theorem and the argument principle). For a = 0 the paper contains no proof: Section 1 says that "up to the last step" the same program can be followed, Section 7 states Conjecture 7.1.
- F. Peherstorfer, P. Yuditskii, arXiv:math/0608253, Section 7: the same for p = 1, a > 0, with the curve L sin u(y) sinh v(y) = y. This is the origin of the right-hand side in (7.6).
- A. Eremenko, P. Yuditskii, "Comb functions", arXiv:1109.1464 (Contemp. Math. 578 (2012), 99-118): V-combs, MO-combs, MacLane's class, applications to sgn(x), Jacobi polynomials, Remez-type problems, spectral theory. |x|^p does not occur in the text; the region above gamma is not a comb and F - z^p is not entire, so the theorems there do not apply directly. Nothing on a = 0.
- A. Eremenko, P. Yuditskii, "Uniform approximation of sgn(x) by polynomials and entire functions", arXiv:math/0604324 (J. Anal. Math. 101 (2007), 313-324): Theorem 3 gives the extremal entire function of type 1 for sgn(x) on two rays as 1 - L cos phi_B, phi_B the conformal map of the first quadrant onto a region bounded by an *explicit* curve. This is the model of Conjecture 7.1; for |x|^p the curve is not explicit, because the right-hand side of the equation is not constant. |x|^p itself occurs only as motivation ("This question is still open"). The sequel arXiv:1008.3765 (J. Anal. Math., 2011) treats sgn(x) on two arbitrary intervals.
- F. Pausinger, "Elementary solutions of the Bernstein problem on two intervals", J. Math. Phys. Anal. Geom. 8 (2012), 63-78: |x| on two intervals separated by a gap, cases expressible by Chebyshev polynomials. Nothing on a = 0.
- D. S. Lubinsky, "On the Bernstein constants of polynomial approximation", Constr. Approx. 25 (2007), 303-366 (read in the author's preprint of 14 November 2005; the numbering may differ from the printed version): Theorem 1.1 (n^p P_n(z/n) -> H*), Theorem 1.2 (uniqueness of H*, alternation points y_j in [(j-1)pi, j pi]), Theorem 1.3 (integral representation of H* through a canonical product with unknown zeros). Remark (b) after Theorem 1.2: "we ... did not prove that the alternation conditions characterize H*. We believe that ... they do." Corollary 5 shows that they do not. No conformal map there.
- D. S. Lubinsky, "Scaling limits of polynomials and entire functions of exponential type" (2017): Problem 2.2 asks for an explicit description of H*; NPVY is quoted as a mode of attack, without a result for a = 0.
- M. I. Ganzburg and D. S. Lubinsky, "Best approximating entire functions to |x|^alpha in L_2" (other norm).
- M. Revers, arXiv:1801.05008; M. I. Ganzburg, arXiv:2103.09376; D. V. Gorbachev, arXiv:2607.02669; M. J. Colbrook, C. Drysdale, arXiv:2610.31546: limit theorems and interpolation; full-text search for "Nazarov", "Yuditskii", "conformal", "conjecture": no statement about the structure of the extremal function.
- J. Ortega-Cerda, D. Radchenko, K. Seip, "Paley-Wiener extremals via conformal maps", arXiv:2612.21879 (14 December 2026): a conformal map characterizes the extremal functions of point evaluation in PW^p. A different extremal problem; related in spirit (uniqueness through the image of a conformal map).

**Searched (21 December 2026).** arXiv listing (titles/abstracts/authors: "Bernstein constant", "comb functions", "uniform approximation sgn(x)", Yuditskii, Lubinsky, Ganzburg, Nazarov-Peherstorfer); seven web searches (the conjecture by its text, the constant with "conformal map", the characterization by alternation, later work of the Eremenko-Yuditskii circle); OpenAlex citation lists: NPVY (6 citing works: Eremenko-Yuditskii 2011 and 2012, Moale-Yuditskii 2010, Lacey 2011, Lubinsky 2017, Lukashov-Prokhorov 2015), Lubinsky 2007 (24), Comb functions (45), Lubinsky 2017 (9), Revers 2018 (4) - all titles checked. Only abstracts were available for two 2026 deposits on the Bernstein constants (an interval enclosure of mu(1) by H. Yang; "Unimodality of a ratio of Bernstein approximation constants" by H. Wu); their abstracts do not mention a structure theorem or a conformal map.

**Verdict.**
- T1(a): KNOWN (Bernstein 1938; Lubinsky 2007, Theorems 1.1 and 1.2). The proof here is self-contained and different (structure plus Jensen's formula).
- T1(b),(c) for a = 0 (the conjecture), with the corrected right-hand side: NEW AS FAR AS WE CAN TELL. Credit: the method for polynomials is NPVY Section 5, the statement is theirs, and they say that the program carries over up to the explicit solution of the last equation; what is supplied here is the complete proof at a = 0, the passage to the limit, the normalization at infinity and the uniqueness.
- T1(d),(e), T2, T3, T4, Corollaries 5 and 6: NEW AS FAR AS WE CAN TELL. (Known before for the alternation points: y_j in [(j-1)pi, j pi], Lubinsky 2007.)

---

## 17. Steps an auditor should attack hardest

1. Lemma 4.1: the change of the argument on the two sides of the slit and its sign for sigma = +-1 and M = m, m+1; the absence of an indentation at 0.
2. Lemma 4.3: the location of the single defect in the sign sequence (this is what makes Theorem 3 work).
3. Lemma 7.1, Step 1: boundary values of B, boundedness of Re Theta, the reflection across (0,1); Step 3: identification of the limit of phi_m.
4. Lemma 8.1: the lower bound for S(r) (non-tangential information is transferred to the boundary by positivity of the coefficients).
5. Lemma 9.1: the constant in front of log J. The margin is a full log J (two extra alternation points, x_k ~ pi(k-1)); with x_k ~ pi k the argument gives nothing, in accordance with Theorem 3.
6. Section 11.3: the bound U(y) = o(log y) and the count of zeros without symmetry.
7. Theorem 3(iii) (existence) and Corollary 5: they contradict an expectation stated in the literature, so they should be checked independently, also numerically (`code_A/second_family.py`).
8. (10.1)-(10.2): the signs of the Taylor coefficients in the limit are only weak, but f_0 = sigma E is exact; this is what gives N >= p.

---

## 18. Proposed sheet text

Literature status line: SOLVED (in this project), for all $p>0$ not an even integer, with the right-hand side of (7.6) corrected for $p\neq1$. The explicit solution of the equation stays open.

```latex
\section{Our progress}
\textbf{The conjecture is true}, for every $p>0$ that is not an even integer, if the right-hand side of (7.6) is read as
$\operatorname{sgn}(x)|x|^p$; for $p=1$ this is the printed equation. (For $p\ne1$ the printed right-hand side $x$ is not possible: the imaginary
part of (7.1) on the imaginary axis gives $\mu(p)\sin v(x)\sinh u(x)=|\sin\frac{\pi p}2|\,x^p$, $x>0$, as in (7.5) and (5.3) of \cite{NPVY}.)
We write $\psi(\lambda)=i\phi(-i\lambda)$ for the map of the upper half-plane $\mathbb H$, and $\psi(x)=u(x)+iv(x)$ for real $x$.

\begin{theorem*}
Let $p>0$ not be an even integer and $L_0=\mu(p)/|\sin\frac{\pi p}2|$.
\begin{enumerate}
\item There is a conformal map $\psi$ of $\mathbb H$ onto the region above a simple curve $\gamma=\psi(\R)$ with $\psi(0)=0$,
\[
L_0\sin v(x)\sinh u(x)=\operatorname{sgn}(x)|x|^p\quad(x\in\R),\qquad
F(z)=z^p+(-1)^{[p/2]}\mu(p)\cos\bigl(-i\psi(iz)\bigr)\quad(\operatorname{Re}z\ge0),
\]
where $F$ is the extremal entire function. On $[0,\infty)$ the function $v$ increases strictly from $0$ to $\pi$, and with $\rho=\pi-v$
\[
\psi(z)=z+i\pi-\frac1\pi\int_{-\infty}^{\infty}\frac{\rho(t)\,dt}{t-z}=z+i\pi+\frac{c_1}{z}+O(|z|^{-3}),\qquad z\to\infty,
\]
uniformly in the closed half-plane, $c_1=\frac1\pi\int_\R\rho>0$.
\item If $L>0$ and $\psi:\mathbb H\to\mathbb H$ is analytic, continuous up to $\R$, $\psi(0)=0$, $\psi(iy)\sim iy$, $L\sin v\sinh u=\operatorname{sgn}(x)|x|^p$ and $v(x)\to\pi$ as
$x\to\pm\infty$, then $L=L_0$ and $\psi$ is the map in (1).
\item Among the maps with $\psi(-\bar z)=-\overline{\psi(z)}$, $\psi(0)=0$, $\psi(z)\sim z$, the equation $L\sin v\sinh u=\operatorname{sgn}(x)|x|^p$ has no solution for $L<L_0$ and exactly one
for each $L\ge L_0$. For $L>L_0$ it is also a conformal map onto the region above a curve, but $v(x)\to0$ as $x\to\pm\infty$.
\end{enumerate}
\end{theorem*}

\noindent So $\mu(p)=|\sin\frac{\pi p}2|\min L$, the minimum over all $L$ for which the equation is solvable in the symmetric class of (3), and the condition ``$v\to\pi$'', which \cite{NPVY} mention after the conjecture, is
needed to single out the extremal function.

\smallskip\noindent\emph{Proof in brief.} (1) Let $R_m$ be the best approximation of $t^{p/2}$ on $[0,1]$ of degree $m$, with error $e_m$. Descartes' rule gives exactly $m+2$ alternation points,
both endpoints included, and all signs of the coefficients. In the plane slit along $(-\infty,0]$ the argument principle shows that $R_m-t^{p/2}-ce_m$, $-1<c<1$, has exactly $m+1$ zeros,
all in $(0,1)$. So $(R_m-t^{p/2})/e_m$ omits $[-1,1]$ in $\mathbb H$, and its arccosine is well defined. This property passes to the limit $F(z)=\lim n^pP_n(z/n)$, $n=2m$, by Hurwitz' theorem.
On the imaginary axis the equation shows that the boundary curve is simple and stays in one strip of width $\pi$; conformality follows from the boundary correspondence.
Comparison with $\arcsin(z/n)$ gives $0\le\operatorname{Im}\psi(z)-\operatorname{Im}z\le\pi$. The signs of the Taylor coefficients of $F$ give $v\to\pi$ with exponential speed, and the monotonicity of $v$.
(2) From $\psi$ one builds an entire function of exponential type $1$; its deviation from $|x|^p$ equioscillates at points $\pm x_k$, $x_k-\pi(k-1)\to0$. That is one pair of points more than
exponential type $1$ allows for the zeros of a difference of two approximants, and Jensen's formula gives uniqueness. (3) Existence for $L>L_0$ comes from polynomials of degree $m$ with $m+1$ alternation points and
a larger prescribed error; uniqueness from the expansion at infinity and Jensen's formula. Full proofs: \texttt{targets/bernstein-extremal-structure/}.

\smallskip\noindent\emph{A consequence for the characterization of the extremal function.} The functions belonging to $L>L_0$ satisfy all the alternation conditions of \cite[Theorem~1.2(b)]{Lu07}
(alternation points $0=y_0<y_1<\dots$, $y_j\in[(j-1)\pi,j\pi]$, finite deviation) without being extremal. So these conditions do not characterize the extremal function, contrary to
the expectation expressed there in Remark~(b); they do if in addition $\limsup(y_j-(j-1)\pi)<\pi/2$. For the extremal function itself the monotonicity of $v$ shows that the gaps between consecutive alternation points $0=x_0<x_1<\dots$
increase strictly to $\pi$, and $x_k=\pi(k-1)+\frac{c_1}{\pi(k-1)}+O(k^{-3})$.

\smallskip\noindent\emph{Credit and novelty.} The argument for polynomials follows \cite[\S5]{NPVY}, where the case $a>0$ is treated. Existence of $\mu(p)$, uniqueness of $F$ and
the convergence of the scaled polynomials are due to Bernstein \cite{Bern2} and Lubinsky \cite{Lu07}. The rest is new as far as we can tell.

\smallskip\noindent\emph{What remains.} An explicit solution of the equation, i.e.\ a formula for $\phi$ or $\mu(p)$ (see also \cite[Problems 2.1, 2.2]{Lu17}).
Numerically $u$ is increasing, so that $\gamma$ is also a graph over the $u$-axis; this is not proved.
```

In the "Precise restatement" of the sheet: replace the equation by $L\sin v(x)\sinh u(x)=\operatorname{sgn}(x)|x|^p$ (with a footnote that the source prints $x$), let the integral in the definition of $\tilde\rho$ run over $(-\infty,\infty)$ with $\rho$ even (the source prints $\int_0^\infty$, which loses the kernel $-1/(x+z)$), and write (7.7) as $L\sin\rho(x)\sinh(\tilde\rho(x)+x)=x^p$, $x>0$.
Preamble: add `\newtheorem*{theorem*}{Theorem}`.

New bibliography entry (data checked with OpenAlex: volume, issue, pages; DOI 10.1007/s00365-005-0626-5):

```latex
\bibitem{Lu07} D.~S.~Lubinsky, \emph{On the Bernstein constants of polynomial approximation}, Constr.\ Approx.\ \textbf{25} (2007), no.~3, 303--366.
```
