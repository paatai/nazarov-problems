Curated by Paata Ivanisvili

# Blind reconstruction, N129, line P

Input: blind_inputs/n129_P_blind_statements.md (md5 336521fb4139c6d33c65455e3d1298a6), my own report n129_M_blind_reconstruction.md (called [M] below), the sheet N129, and the published papers named in the statements. No other file on line P was opened.
Started: 30 December 2026, 03:43 Pacific (reading), report opened at 03:57. Finished: 04:04 Pacific. Level: 1 for all claims (no hints).

## Status table (final)

| claim | verdict | section |
|---|---|---|
| Proposition 2.1 | PROVED | 1 |
| Proposition 3.2 | PROVED (constant 1.81) | 2 |
| Lemma 4.1 | PROVED (for h|I| <= pi) | 3 |
| Lemma 4.2 | PROVED | 4 |
| Theorem L | PROVED (constants 8, 15 as stated) | 5 |
| Theorem L+ | PROVED (C = 15) | 6 |
| Theorem D | PROVED (both parts) | 7 |

## 0. Plan (saved before the details)

- 2.1: formula (W*) of [M] holds for complex x_j; the exponents tend to 0; UXU* - tau is normal also for complex diagonal X.
- 3.2: Cramer's rule for P in V at the nodes w_l; numerators by 2.1; the denominator from below by 2.1 and Cauchy's estimate along the line from (alpha,..,alpha) to (w_1,..,w_k).
- 4.1: reduction to |tau| = 1, then to a real point y* of I by concavity of the sine, then Polya. 4.2: reduction to |tau| = 1, then capacity: cap of a subset of T of measure l is at least sin(l/4).
- L: B = 4|I|/|E| exactly; the room 1-2^{-1/d} (h|I| <= 5/2), or 5/2 > 2 pi/3 (h|I| > 5/2), gives a good set; k nodes of E in a short interval; 3.2.
- L+: annihilate the m_0 extra frequencies, use L, integrate back; derivatives at good points by Lemma P of [M].
- D: extremal problem max |q(b)| under |{|q| <= 1}| >= |E|; a gap is closed by moving one group of zeros; so the extremal set is an interval; then the exact interval theorem. Zero condition: Polya factorization of the operators.

## 1. Proposition 2.1 — PROVED

Both sides are multiplied by |det C| if the basis is changed by a matrix C. So let f_1..f_k be monic of degrees n_1 < .. < n_k (such a basis of V exists). Then kappa = prod_{i<j}(n_j-n_i) != 0 and d = sum n_j - k(k-1)/2 (leading term of the Wronskian).
**1.1 A perturbation with different exponents.** For eps > 0 let f_j^eps(z) = f_j(z)e^{i eps j z}. By [M], 1.0, the Wronskian of these functions is e^{i eps(1+..+k)z}g_eps(z), deg g_eps = d' := sum n_j, and g_eps -> g_0 := kappa prod_{s<=d}(z-tau_s) coefficientwise as eps -> 0. Write g_eps = c_eps prod_{s<=d'}(z-t_s), t_s = t_s(eps). By Hurwitz' theorem we may number the zeros so that t_s -> tau_s for s <= d and |t_s| -> infinity for d < s <= d'. Let z_0 be a point with g_0(z_0) != 0. From g_eps(z_0) -> g_0(z_0) we get |c_eps| prod_{s>d}|z_0-t_s| -> |kappa|, and |x-t_s|/|z_0-t_s| -> 1 (s > d) for every fixed x.
**1.2 The formula of [M] for complex points.** If the one function f_1^eps is replaced by f_1^eps/c_eps, the basis has the normalization c = 1 of [M]. So formula (W*) of [M] (proved there for all complex x_1..x_k) gives
  det(f_i^eps(x_j)) = c_eps Delta(x)/(0!1!..(k-1)!) * tau_eps(X),  |tau_eps(X)| <= ||int_{U(k)}e^{tr(hUXU*)} (tensor)_{s<=d'}(UXU*-t_s)dU||, X = diag(x_1..x_k), h = i eps diag(1..k).
X is a normal matrix, also for complex x_j. So UXU*-t_s = U(X-t_s)U* is normal and has the norm max_l|x_l-t_s|; and |tr(hUXU*)| = |sum_j h_{jj}(UXU*)_{jj}| <= eps k^2 max_l|x_l|. Hence
  |det(f_i^eps(x_j))| <= |c_eps| |Delta(x)|/(0!1!..(k-1)!) * e^{eps k^2 max|x_l|} prod_{s<=d'}max_l|x_l-t_s|.
**1.3 The limit eps -> 0.** The left side tends to |det(f_i(x_j))|; by 1.1 |c_eps|prod_{s>d}max_l|x_l-t_s| -> |kappa| and max_l|x_l-t_s| -> max_l|x_l-tau_s| for s <= d. This is the assertion. QED
(With Theorem 4.1 of Karp–Mukhin–Tarasov for h = 0 the limit is not needed: then (W*) holds directly with h = 0. The limit uses only the case of different exponents, which is Theorem 7.1 of Mukhin–Tarasov–Varchenko.)
Control: 3000 random spaces of polynomials, k <= 4, degrees <= 6, complex x_j: largest quotient 1 up to rounding (equality for d = 0).

## 2. Proposition 3.2 — PROVED (with 1.81 in place of 2.3)

**2.1 The Wronskian.** Let m_j and M_j be the lowest and the highest exponent of F_j. As the blocks are disjoint, m_1 < .. < m_k and M_1 < .. < M_k. The Wronskian of monomials w^{e_1},..,w^{e_k} is prod_{i<j}(e_j-e_i) w^{sum e_j-k(k-1)/2}. So the term of lowest degree of Wr(F_1..F_k) has the exponent N_0 = sum m_j - k(k-1)/2 and a coefficient != 0, and the term of highest degree has the exponent sum M_j - k(k-1)/2 and a coefficient kappa != 0. Hence Wr = kappa w^{N_0}prod_{s=1}^d(w-tau_s), tau_s != 0, d = sum(M_j-m_j) <= sum(|A_j|-1) = N-k.
**2.2 The normalized determinant.** Let V = span(F_1..F_k), and let G(x) = 0!1!..(k-1)! det(F_i(x_j))/(kappa Delta(x)), a symmetric polynomial in x_1..x_k. By Proposition 2.1 (and continuity for coinciding points)
  |G(x)| <= prod_tau max_l|x_l-tau|   for all x in C^k,   (1)
where tau runs over the d+N_0 zeros of Wr: tau_1..tau_d, and 0 with the multiplicity N_0. On the diagonal G(alpha,..,alpha) = Wr(alpha)/kappa = alpha^{N_0}prod_s(alpha-tau_s) (Taylor's formula for the columns); it is != 0. Put theta = eps(N_0+sum_s1/|alpha-tau_s|) <= 1/8; |alpha-0| = 1, so theta = eps sum_tau 1/|alpha-tau|.
**2.3 The denominator.** Let phi(zeta) = G(alpha+zeta(w_1-alpha),..,alpha+zeta(w_k-alpha)), a polynomial. By (1) and |w_l-alpha| <= eps, for |zeta| <= R: |phi(zeta)| <= prod_tau(|alpha-tau|+R eps) <= |phi(0)|e^{R theta} <= |phi(0)|e^{R/8}. With R = 8m the m-th Taylor coefficient is at most |phi(0)|(e/(8m))^m. The sum over m >= 1 is at most 0.3399+0.0289+0.0015+0.0002 < 0.371. Hence |G(w_1..w_k)| = |phi(1)| >= 0.629 |phi(0)| = 0.629 prod_s|alpha-tau_s|.
**2.4 The numerators.** Let w^{(l)} be (w_1..w_k) with beta in place of w_l. By (1), |beta| = |w_j| = 1 (factor 1 for tau = 0) and |w_j-tau_s| <= |alpha-tau_s|(1+eps/|alpha-tau_s|):
  |G(w^{(l)})| <= prod_s max(|beta-tau_s|, max_{j != l}|w_j-tau_s|) <= e^{1/8}prod_s max(|beta-tau_s|,|alpha-tau_s|).
**2.5 End.** The w_l are different and G(w_1..w_k) != 0, so det(F_i(w_j)) != 0, and Cramer's rule for P = F_1+..+F_k in V gives P(beta) = sum_l P(w_l)det(F_i(w^{(l)}_j))/det(F_i(w_j)). Since |Delta(w^{(l)})/Delta(w)| = prod_{j != l}|beta-w_j|/|w_l-w_j|, 2.3 and 2.4 give the assertion with the constant e^{1/8}/0.629 < 1.81 < 2.3. QED
Control: 3000 random cases (k = 2,3), alpha, beta random, nodes at the largest allowed distance: the quotient of |P(beta)| and the right side without the factor 2.3 was at most 0.9997.

## 3. Lemma 4.1 — PROVED (for all h|I| <= pi and B > 0, with the bound 4*2^{-1/d}|I|/B)

**3.1 Reduction to |tau| = 1.** Let tau = r tau', r > 0, |tau'| = 1. For |z| = 1: |z-tau|^2 = (1-r)^2 + r|z-tau'|^2. As (x+p)/(x+q) <= max(1,p/q) for x >= 0, p >= 0, q > 0,
  max(1,|beta-tau|/|z-tau|) <= max(1,|beta-tau'|/|z-tau'|)   for beta, z in T, z != tau'.   (2)
**3.2 A real point for every tau'.** Scale |I| = 1 and let I = [0,1] (closure), H = h/2 <= pi/2, tau' = e^{ihy}, y real modulo the period pi/H >= 2. Then |e^{ihx}-tau'| = 2f(x), f(x) = |sin(H(x-y))|. Claim: there is y* in [0,1] with
  max(1,f(b)/f(x)) <= 1/|x-y*|   for all x in [0,1], x != y*, f(x) != 0.   (3)
*Case A: some representative y is in [0,1].* Put y* = y. By concavity of the sine on [0,H], f(x) = sin(H|x-y|) >= |x-y| sin H, and f(b) <= sin H. This gives (3), since |x-y| <= 1.
*Case B: no representative in [0,1].* Then x -> H(x-y) stays in one interval (j pi,(j+1)pi), so f is positive and concave on [0,1]. Let f have its maximum f(x_m) on [0,1] at x_m, and g = f/f(x_m) <= 1. We have g(0)+g(1) >= 1: this is clear if x_m is 0 or 1; if 0 < x_m < 1, then g(x) = cos(H(x-x_m)) and g(0)+g(1) = 2cos(H/2)cos(H(x_m-1/2)) >= 2cos^2(H/2) = 1+cos H >= 1. Put y* = g(0) <= 1. Then |x-y*| <= g(x) holds at x = 0 and at x = 1 (1-g(0) <= g(1)); the left side is convex and the right side concave, so it holds on [0,1]. As f(b) <= f(x_m), f(b)/f(x) <= 1/g(x) <= 1/|x-y*|, and 1 <= 1/|x-y*|. This is (3).
**3.3 End.** By (2), (3) the set of Lemma 4.1 lies, up to finitely many points, in {x: prod_s|x-y_s*| < B^{-d}} with real y_s*. By Polya's inequality ([M], black box 4) its measure is <= 4*2^{-1/d}/B < 4/B. QED

## 4. Lemma 4.2 — PROVED

**4.1 Reduction.** By (2) and |beta-tau'|, |z-tau'| <= 2, every factor is at most 2/|e^{iu}-tau_s'|. So the set lies in E_0 = {z in T: |Q(z)| <= c^d}, Q(z) = prod_s(z-tau_s'), c = 2/B <= 1. The capacity (logarithmic) of {z in C: |Q(z)| <= c^d} is c, because its Green function is (1/d)log(|Q|/c^d). So cap E_0 <= c. If a = |E_0| = 2 pi, then c >= cap T = 1, so c = 1 and 4 arcsin(c) = 2 pi. If a < 2 pi, the next fact gives sin(a/4) <= c, that is a <= 4 arcsin(2/B). QED
**4.2 Fact.** *If E in T is a finite union of closed arcs (and points), |E| = a in (0,2 pi), then cap E >= sin(a/4).* This is classical (Ransford, Potential Theory in the Complex Plane, Theorem 5.3.2, the statement for subsets of the unit circle; Garnett–Marshall, Harmonic Measure, Example III.1.2; it also follows from the theorem of Polya and Szegö that circular symmetrization does not increase the capacity). Proof (after Garnett–Marshall): omit the isolated points; Omega = (C u {infinity}) minus E, and
  F(z) = (1/4) int_E (e^{i theta}+z)/(e^{i theta}-z) d theta.
In |z| < 1 Re F is pi/2 times the harmonic measure of E, so 0 < Re F < pi/2; since F(1/conj z) = -conj F(z), |Re F| < pi/2 in |z| > 1 too, and Re F = 0 on T minus E. F(0) = a/4, F(infinity) = -a/4. So S = e^{iF} maps Omega into the right half-plane, S(0) = e^{ia/4} =: S_0, S(infinity) = conj S_0. Put
  G(z) = log|z| + log|(S(z)+conj S_0)/(S(z)-S_0)|.
S+conj S_0 has no zero in Omega; S-S_0 has a zero of order >= 1 at 0, which compensates log|z|; at other zeros of S-S_0 G = +infinity. So G is superharmonic in Omega minus {infinity}. At the boundary |z| -> 1 and |S+conj S_0|^2-|S-S_0|^2 = 4 Re S Re S_0 >= 0, so liminf G >= 0. At infinity G(z) = log|z| + log(2/|conj S_0-S_0|) + o(1) = log|z| - log sin(a/4) + o(1). The Green function g of Omega with pole at infinity tends to 0 at E and is log|z| - log cap E + o(1). By the minimum principle for the superharmonic function G-g on Omega, G >= g; at infinity this says -log sin(a/4) >= -log cap E. []
(E_0 in 4.1 is a finite union of closed arcs and points, because |Q|^2 is a trigonometric polynomial on T.)
Control: 4000 random configurations (also Chebyshev-like zeros opposite to beta): the quotient of the measure and the bound was at most 0.82 in Lemma 4.1 (with h|I| up to pi) and 0.96 in Lemma 4.2.

## 5. Theorem L — PROVED (with the stated constants; the proof gives 1.15 in place of 8)

By scaling |I| = 1 (h and S are multiplied by |I|). delta = |E|, B = 4/delta >= 4, M = sup_E|p|, p != 0, P(w) = sum_{m in A}c_mw^m, so |p(x)| = |P(e^{ihx})|. Lengths of subsets of T are arc lengths.

**5.1 Two cases.** *Case 1: h <= 5/2.* beta = e^{ihb}, b in the closure of I, |p(b)| = sup_I|p|. U = {e^{ihx}: x in I}, an arc of length Y = h; E' = the image of E, |E'| = h delta. *Case 2: h > 5/2.* beta in T with |P(beta)| = max_T|P| = sup_R|p|. U = T, Y = 2 pi; E' = the image of E. Every point of T has at most ceil(h/2pi) preimages in a half-open interval of length 1, so |E'| >= h delta/ceil(h/2pi); this is h delta if h <= 2pi and >= h delta/(1+h/2pi) >= pi delta if h > 2pi. So |E'| >= (5/2)delta. In both cases |P| <= M on E'.
Let tau_1..tau_d in C minus {0}, D = max(d,1), X = {z in U: prod_s max(1,|beta-tau_s|/|z-tau_s|) > B^d} (empty if d = 0). Then
  |E' minus X| >= gamma,  gamma := h delta/(2D) in Case 1, gamma := 0.4 delta in Case 2.   (4)
Case 1: by Section 3 |X| <= h*4*2^{-1/d}/B = h delta 2^{-1/d}, and 1-2^{-1/d} >= 1/(2d), because 1-2^{-t} is concave with the values 0 and 1/2 at t = 0 and t = 1. Case 2: by Lemma 4.2 |X| <= 4 arcsin(delta/2) <= (2pi/3)delta (arcsin is convex on [0,1/2], arcsin(1/2) = pi/6), and 5/2-2pi/3 > 0.4.

**5.2 One nonzero block sum.** Let F_j be the part of P with exponents in the j-th block, and let k' be the number of the F_j != 0. If k' = 1 (for example if k = 1), then P = w^mP_1 with P_1(0) != 0, d = deg P_1 <= |A_j|-1 <= N-k. Take the zeros of P_1 as tau_s and z in E' minus X: |P(beta)| = |P(z)|prod_s|beta-tau_s|/|z-tau_s| <= B^dM <= (4/delta)^{N-k}M. This is the assertion for k = 1, and for k > 1 it is stronger than the assertion.

**5.3 Case k' >= 2: good points.** Omit the F_j = 0 and divide P by the power w^{m_1} with its lowest exponent m_1 (|P| does not change on T). Let kappa, N_0, tau_1..tau_d be as in Proposition 3.2 for the k' polynomials F_j. Then d <= sum_{F_j != 0}(|A_j|-1) <= N-k, D <= N-1, and N_0 <= sum_{j >= 2}m_j <= (k'-1)S/h (by 2.1; now m_1 = 0 and all exponents are at most S/h).
Let tau_s = r_se^{i theta_s}, and for z = e^{iu} let v_s in [0,pi] be the distance of u and theta_s modulo 2pi. The distance of z from the ray {re^{i theta_s}: r > 0} is sin v_s if v_s <= pi/2 and 1 otherwise; so |z-tau_s| >= v_s/pi. Put sigma = gamma/(8D), Z_1 = {z in U: v_s <= sigma for some s}; |Z_1| <= 2d sigma <= gamma/4. A decreasing function of v_s has, among all sets of measure Y in {v_s > sigma}, its largest integral over {sigma < v_s < sigma+Y/2}; so
  int_{U minus Z_1} sum_s 1/|z-tau_s| <= 2 pi d log(1+Y/(2sigma)) = 2 pi d log(1+4DY/gamma).
Hence Z_2 = {z in U minus Z_1: sum_s1/|z-tau_s| > Lambda}, Lambda := 8 pi D log(1+4DY/gamma)/gamma, has |Z_2| <= gamma/4, and G' = E' minus (X cup Z_1 cup Z_2) has |G'| >= gamma/2.

**5.4 Nodes.** eps := 1/(8(N_0+Lambda)). As gamma <= Y/2 and log 9 > 2, eps <= gamma/(8*8 pi log 9) < Y/800 < 0.01. Divide U into ceil(Y/eps) arcs J of equal length; |J| <= eps and |J| >= eps/(1+eps/Y) >= 0.998 eps. For one of them |G' cap J| >= |G'||J|/Y >= 0.499 gamma eps/Y. Let K_0 in G' cap J be compact, g := |K_0| >= 0.498 gamma eps/Y, and choose alpha in K_0. Let psi(u) = |K_0 cap (-infinity,u]| (u = the angle in J). For every y in [0,g] there is u in K_0 with psi(u) = y, and |psi(u)-psi(u')| <= |u-u'|. Take u_1 < .. < u_{k'} in K_0 with psi(u_l) = y_l := g(1-cos(pi(l-1)/(k'-1)))/2 and w_l = e^{iu_l}. Then |w_l-alpha| <= eps, |P(w_l)| <= M, and |w_l-w_j| = 2 sin(|u_l-u_j|/2) >= 0.999|y_l-y_j|.
The y_l are the alternation points of T_{k'-1}(2y/g-1) on [0,g]. The divided difference of this polynomial at y_1..y_{k'} is its leading coefficient (1/2)(4/g)^{k'-1}, and all its terms (+-1)/prod_{j != l}(y_l-y_j) have the same sign. So sum_l prod_{j != l}1/|y_l-y_j| = (1/2)(4/g)^{k'-1}. Let Y' = h in Case 1, Y' = 2 in Case 2; then |beta-w_j| <= Y'. As alpha is not in Z_1 cup Z_2, eps(N_0+sum_s1/|alpha-tau_s|) <= 1/8; as alpha is not in X, prod_s max(1,|beta-tau_s|/|alpha-tau_s|) <= B^d. Proposition 3.2 gives
  |P(beta)| <= 2.3 M (1/2) (4Y'/(0.999g))^{k'-1} B^d <= 1.15 B^d R_0^{k'-1} M,  R_0 := 64.4 Y'Y(N_0+Lambda)/gamma.   (5)

**5.5 The numbers.** Claim: R_0 <= (15(N+S)/delta)^4. We use log t <= t/e and D >= 1, 1/delta >= 1.
*Case 1.* 4DY/gamma = 8D^2/delta, log(1+8D^2/delta) <= log 9 + 2D/e + 1/(e delta) <= 3.31 D/delta, so h Lambda <= 16 pi D^2 * 3.31D/delta^2 <= 166.5 D^3/delta^2. With hN_0 <= (k'-1)S:
  R_0 = 128.8 (D/delta)(hN_0+h Lambda) <= 128.8 N^2S/delta + 21450 D^4/delta^3.
Here D <= N, N^2S <= (4/27)(N+S)^3 <= (2/27)(N+S)^4 (N+S >= 2). So R_0 <= 21460(N+S)^4/delta^3 <= 50625(N+S)^4/delta^4.
*Case 2.* 4DY/gamma = 20 pi D/delta, log(1+20 pi D/delta) <= log 64 + D/e + 1/(e delta) <= 4.90 D/delta, Lambda <= 8 pi D*4.90D/(0.4 delta^2) <= 308 D^2/delta^2, N_0 <= (k'-1)S/h <= 0.4NS. So
  R_0 = 64.4*4 pi(N_0+Lambda)/(0.4 delta) <= 2024(0.4NS/delta + 308D^2/delta^3) <= 810 NS/delta + 623400 D^2/delta^3.
Now D^2 <= (N-1)^2 <= N^4/16 and NS <= (N+S)^2/4 <= (N+S)^4/16. So R_0 <= (51+38970)(N+S)^4/delta^3 <= 50625(N+S)^4/delta^4.
Since B^d <= (4/delta)^{N-k}, k' <= k and 15(N+S)/delta >= 1, (5) gives |P(beta)| <= 1.15(4/delta)^{N-k}(15(N+S)/delta)^{4(k-1)}M. In Case 1 the left side is sup_I|p|, in Case 2 it is sup_R|p|. QED

## 6. Theorem L+ — PROVED, with C = 15

By scaling and translation I = [-1/2,1/2] (up to end points), and by a factor e^{-i omega x} Lambda is in [-S/2,S/2]. delta = |E|, M = sup_E|p|, p != 0, m = m_0, Lambda = Lambda_A u Gamma, where Lambda_A consists of different elements of c+hA and Gamma = {gamma_1..gamma_m} are the other elements. D = d/dx. Put W = N+n+S >= 2. For m = 0 the claim follows from Theorem L (8 <= 15^4). Let m >= 1; m <= n.

**6.1 Good points.** Let Q = 204N(S+n)/delta and rho = 1/(2Q log(eQ)) < 1/4. As 2 log(eQ) <= eQ, log(e/rho) = log(2eQ log(eQ)) <= 2 log(eQ), so rho log(e/rho) <= 1/Q. Lemma P of [M] (with C_1 = 102, at most n terms, frequencies in [-S/2,S/2]) says for g(a) = max_{|z-a|<=rho}log|p(z)|-log|p(a)| that int_I g <= 102(S+n)/Q = delta/(2N). So E' = {a in E: g(a) <= 1} has |E'| >= (1-1/(2N))delta, and by Cauchy |p^{(j)}(a)| <= e j! rho^{-j}M for a in E', j >= 0.
Put L_1 = S/2+m/rho. As log t <= (2/e)sqrt t, 1/rho <= 2.43Q^{3/2}; N(S+n) <= W^2/4 gives Q <= 51W^2/delta and 1/rho <= 886W^3/delta^{3/2}. With m <= W and S/2 <= W/2 <= W^4/16: 1 <= L_1 <= 887W^4/delta^{3/2} <= (5.5W/delta)^4.
For a sublist Gamma' of Gamma with j elements and a in E' (i! <= j^i for i <= j):
  |prod_{gamma in Gamma'}(D-i gamma)p(a)| <= sum_{i<=j}binom(j,i)(S/2)^{j-i}e i! rho^{-i}M <= e(S/2+j/rho)^jM <= eL_1^mM.   (6)

**6.2 Annihilation.** Let q_0 = p, q_j = (D-i gamma_j)q_{j-1} (j = 1..m), f = q_m. As H_Lambda is the kernel of prod_{lambda in Lambda}(D-i lambda), f is annihilated by prod_{lambda in Lambda_A}(D-i lambda), so f is a sum of exponentials with (different) frequencies in Lambda_A, i.e. in c+hA. By (6) sup_{E'}|f| <= eL_1^mM. Theorem L for f and E' (h(max A-min A) <= S) gives, with delta' = |E'|,
  sup_I|f| <= 8(4/delta')^{N-k}(15(N+S)/delta')^{4(k-1)} eL_1^mM <= 128(4/delta)^{N-k}(15(N+S)/delta)^{4(k-1)} eL_1^mM,
because N-k+4(k-1) <= 4N and (1-1/(2N))^{-N} <= 2 (N >= 1).

**6.3 Integration.** Let x_0 in E'. From q_{j-1}(x) = e^{i gamma_j(x-x_0)}q_{j-1}(x_0) + int_{x_0}^x e^{i gamma_j(x-t)}q_j(t)dt we get by iteration, for x in I (|x-x_0| <= 1),
  |p(x)| <= sum_{j=0}^{m-1}|q_j(x_0)|/j! + (1/m!)sup_I|f| <= e*eL_1^mM + sup_I|f| <= 356(4/delta)^{N-k}(15(N+S)/delta)^{4(k-1)}L_1^mM,
by (6) for the lists {gamma_1..gamma_j}. Since 356 <= (15W/delta)^4 and L_1 <= (15W/delta)^4, sup_I|p| <= (4/delta)^{N-k}(15W/delta)^{4k+4m_0}M. QED

## 7. Theorem D — PROVED

**7.0 Reductions.** By the factor e^{-icx/2} let c = 0. Then Lambda = -Lambda (as a list), H_Lambda is invariant under complex conjugation, and W := {real valued functions in H_Lambda} has the real dimension n. W is invariant under translations, under x -> -x and under differentiation. Let p in H_Lambda, p != 0, M = sup_E|p| (> 0), b in the closure of I, |p(b)| = sup_I|p|. Then q_1 = Re(e^{-i phi}p)/M is in W, |q_1| <= 1 on E, q_1(b) = |p(b)|/M for a suitable phi. The point b divides I into two intervals; for one of them, I', |E cap I'|/|I'| >= |E|/|I|. By a reflection let I' = [b-l,b], 0 < l <= |I|, delta = |E cap I'| > 0. So it is enough to prove
  (7)  q in W, |{x in [b-l,b]: |q(x)| <= 1}| >= delta > 0  ==>  q(b) <= (49/60)^{1/2}(4l/delta)^{n-1}.
Let J_0 = (b-l-eps/2, b+eps/2), eps from the hypothesis. By hypothesis every q != 0 in W has at most n-1 zeros in J_0 (always with multiplicity). Consequence (H): if n-1 zeros in J_0 (with multiplicities) are prescribed, there is q != 0 in W with these zeros, it is unique up to a factor and has no other zero in J_0. (n-1 linear equations in dimension n; two independent solutions would have a combination != 0 with one more zero.)

**7.1 The extremal function.** Let Q_d be the set of the q in W with the property in (7). It is closed: if q_m -> q, then {|q_m| <= 1} is in {|q| <= 1+eta} for large m; let eta -> 0. It is bounded: otherwise there are q_m in Q_d with ||q_m|| -> infinity and q_m/||q_m|| -> q_0 != 0, and then |{q_0 = 0}| >= delta, which is impossible for an analytic q_0 != 0. So there is q* in Q_d with q*(b) = K := max{q(b): q in Q_d}. Let K > 1 (otherwise (7) is clear, its right side is > 1 because n >= 2, l >= delta). E* := {x in [b-l,b]: |q*(x)| <= 1} is closed, |E*| >= delta, b is not in E*.
 (E) If q in W, |q| < 1 on a compact set E_1 in [b-l,b] with |E_1| >= delta, then q(b) < K. (q/(1-eta) is in Q_d for some eta > 0.)
 (a) q*'(b) >= 0. Otherwise q*(b-s) > K for small s > 0, and q*(x-s) is in Q_d, since E*+s is in [b-l,b].
 (b) There are t_1 < .. < t_n in E* with q*(t_j) = (-1)^{n-j}. Proof. Let A* = {x in E*: |q*(x)| = 1} (finite). Going from b to the left, let t^{(1)} be the first point of A* with q* = 1, then t^{(2)} < t^{(1)} the next one with q* = -1, and so on, as long as possible: t^{(1)} > .. > t^{(r)}. Suppose r <= n-1. Choose points s_1 > .. > s_r in (b-l,b) not in A*, s_i > t^{(i)} so close to t^{(i)} that there is no point of A* in (t^{(i)},s_i). By (H) there is h in W whose zeros in J_0 are s_1..s_r (simple) and one point in (b,b+eps/2) with multiplicity n-1-r; let h(b) > 0. Then h q* < 0 on A*: the points of A* to the right of s_1 have q* = -1 and h > 0; those in (s_{i+1},s_i) have q* = (-1)^{i-1} by the choice of t^{(i+1)}, and h has the sign (-1)^i there. So |q*+eta h| < 1 on E* for small eta > 0, and (q*+eta h)(b) > K, against (E). Hence r >= n. []
 (c) By (b) and the hypothesis q* has exactly one zero z_j in (t_j,t_{j+1}), j = 1..n-1, it is simple, and q* has no other zero in J_0.

**7.2 Moving one zero.** Let e_1..e_n be a basis of W. For Z = {z_1 < .. < z_{n-1}} in J_0 the function q_Z(x) = det(e_i(z_1),..,e_i(z_{n-1}),e_i(x))_i is the function of (H) with the zero set Z; it is smooth in (Z,x), and != 0 for x in J_0 minus Z. For x, b not in Z put Psi(x;Z) = log|q_Z(x)/q_Z(b)|.
 (d) d/dx log|q_Z(x)| + sum_j d/dz_j Psi(x;Z) = q_Z'(b)/q_Z(b). Indeed, by the translation invariance and (H) q_{Z+s}(x+s) = const(s) q_Z(x), so Psi(x+s;Z+s) = log|q_Z(x)| - log|q_Z(b-s)|; differentiate at s = 0.
 (e) If x < b, z_j < b, x not in Z, then d/dz_j Psi(x;Z) has the sign of z_j-x.
Proof of (e). Fix the other zeros Z' = Z minus {z_j}; {q in W: q = 0 on Z'} has dimension 2 by (H); let u, v be a basis and [x,y] = u(x)v(y)-v(x)u(y). Then q_Z = const [z,.] with z = z_j. Let [z',y] = u'(z)v(y)-v'(z)u(y). By the identity [A,B][C,D]-[A,C][B,D]+[A,D][B,C] = 0 for vectors of R^2,
  d/dz Psi(x;Z) = [z',x]/[z,x] - [z',b]/[z,b] = [z',z][x,b]/([z,x][z,b]).
By (H) [y,x], as a function of x in J_0 (y not in Z'), has exactly the simple zeros y and Z'. So sign[y,x] = sigma(y) sgn(x-y) omega(x), omega(x) = prod_{z' in Z'}sgn(x-z'); by antisymmetry sigma(y)omega(x) = sigma(x)omega(y), so sigma = sigma_0 omega with a constant sigma_0 = +-1: sign[y,x] = sigma_0 omega(y)omega(x)sgn(x-y). Near x = z this gives sign(d/dx [z,x] at x = z) = sigma_0, and this derivative is -[z',z]. Therefore the sign of d/dz Psi is
  (-sigma_0)(sigma_0 omega(x)omega(b))/((omega(z)omega(x)sgn(x-z))(omega(z)omega(b))) = -sgn(x-z) = sgn(z-x). []

**7.3 E* is an interval.** Suppose not. Then there are a < a' in E* with |q*| > 1 on (a,a'); |q*(a)| = |q*(a')| = 1, and q* has no zero in [a,a']. Let Z = {z_1..z_{n-1}} be the zeros of q* (all < b), Z_1 = those < a, Z_2 = those > a', E_1 = E* cap [b-l,a], E_2 = E* cap [a',b]; E* = E_1 u E_2. By Rolle q*' (in W, != 0) has at least n-2 zeros between consecutive z_j, and at most n-1 zeros in J_0.
 (f) Z_2 is not empty. Otherwise q* > 0 on (z_{n-1},b], q*(a) = q*(a') = 1, q* > 1 on (a,a'), q*(b) = K > 1. Then q*' has a zero in (a,a'); and q*'(a') <= 0, so either q*'(a') = 0 or q* has a minimum in (a',b): one more zero in [a',b). Together at least n zeros, a contradiction.
 (g) If Z_1 is empty, then q*'(b) > 0. Otherwise by (a) q*'(b) = 0; |q*| has a maximum in (a,a'), left of z_1; with the n-2 zeros between the z_j these are n zeros of q*', a contradiction.
(For n = 2 there is one zero z_1; the number n-2 is 0 and the arguments are the same.)

**7.4 Closing the gap.** Put w_0 = q*'(b)/q*(b) >= 0. For small s >= 0 let Z(s) = Z_1 u (Z_2-s) and q_s = K q_{Z(s)}/q_{Z(s)}(b); so q_0 = q*, q_s(b) = K. Let A* = {y in E*: |q*(y)| = 1}.
For y in A* cap E_1: d/ds log|q_s(y)| at s = 0 is -sum_{z in Z_2} dPsi/dz(y;Z) < 0, by (e) (z > a' > y) and (f).
For y in A* cap E_2: d/ds log|q_s(y-s)| at s = 0 is, by (d),
  -d/dy log|q*(y)| - sum_{z in Z_2}dPsi/dz(y;Z) = -w_0 + sum_{z in Z_1}dPsi/dz(y;Z) < 0,
since every term of the last sum is negative by (e) (z < a < y), and w_0 > 0 if Z_1 is empty, by (g).
The functions q_s(y)^2 on E_1 and q_s(y-s)^2 on E_2 are smooth in (y,s). Near the finite set A* they decrease in s for small s, and away from A* they are <= 1-const at s = 0. So for all small s > 0: |q_s| < 1 on E_1 u (E_2-s). For 0 < s < a'-a these two compact sets are disjoint, they lie in [b-l,b], and their total measure is |E*| >= delta. By (E) q_s(b) < K, a contradiction. So E* is an interval.

**7.5 End of the proof of (7).** E* is a closed interval in [b-l,b] with |E*| >= delta and |q*| <= 1 on E*. The exact interval theorem (n real frequencies with multiplicities, n >= 2) gives K = q*(b) <= (49/60)^{1/2}(4l/|E*|)^{n-1} <= (49/60)^{1/2}(4l/delta)^{n-1}. With 7.0 this is the inequality of Theorem D, because l/|E cap I'| <= |I|/|E|. QED

**7.6 The sufficient condition.** Let c = 0 and Lambda = Lambda_1 u .. u Lambda_r (as lists), Lambda_i = {(-(m_i-1)/2+j)h_i: 0 <= j < m_i}, sum m_i = n, h_i < 2 pi/|I| (h_i is arbitrary if m_i = 1). Choose eps > 0 with |I|+eps <= 2 pi/h_i for all i, and let J_0 be an open interval of length |I|+eps with the centre x_0. Let D = d/dx, L_i = prod_{lambda in Lambda_i}(D-i lambda), a real operator of order m_i, and C_i(x) = cos(h_i(x-x_0)/2) > 0 on J_0. The kernel of L_i is spanned by the products e^{-i(m_i-1)h_ix/2}e^{ijh_ix}, that is by C_i^{m_i-1}t^j, 0 <= j < m_i, t = tan(h_i(x-x_0)/2) (homogeneous polynomials of degree m_i-1 in cos and sin). As dt/dx = (h_i/2)C_i^{-2}, the operator (C_i^2D)^{m_i}C_i^{-(m_i-1)} has the same kernel on J_0; its leading coefficient is C_i^{m_i+1}. Hence on J_0
  L_i = C_i^{-(m_i+1)}(C_i^2D)^{m_i}C_i^{-(m_i-1)}.
So L_1L_2..L_r = rho_nD rho_{n-1}D .. D rho_0 with positive smooth functions rho_j on J_0. H_Lambda is the kernel of L_1..L_r (constant coefficients). Let q in H_Lambda be real valued with at least n zeros (with multiplicity) in J_0. Multiplication by a positive function keeps the zeros and multiplicities, and by Rolle D lowers their number by at most 1. So v_j := rho_jD..D rho_0q (j derivatives) has at least n-j zeros, 0 <= j <= n-1. Dv_{n-1} = 0, so v_{n-1} is constant, and it has a zero: v_{n-1} = 0. Then Dv_{n-2} = 0, v_{n-2} is constant with a zero, and so on; finally q = 0. So q != 0 has at most n-1 zeros in J_0. QED

Control: 400 random unions of 1–3 symmetric progressions (n <= 7, h_i|I| up to 0.999*2 pi): (e) in 4317 cases and the decrease in 7.4 in 1645 cases without exception; random real sums never had more than n-1 sign changes on I.

## 8. Summary for the coordinator

**8.1 What is used.**
- 2.1: formula (W*) of [M] (so Theorem 7.1 of Mukhin–Tarasov–Varchenko and Theorem 4.1 of Karp–Mukhin–Tarasov, and the Harish-Chandra–Itzykson–Zuber series). 3.2 uses only 2.1.
- Lemma 4.1: Polya's inequality. Lemma 4.2: the capacity of subsets of the circle; the proof is included in 4.2.
- L: 3.2, Lemmas 4.1 and 4.2. L+: L and Lemma P of [M] (so the exact interval theorem, through Lemma G of [M]).
- D: the exact interval theorem with the factor (49/60)^{1/2} and Rolle's theorem. D does not use 2.1–4.2.
**8.2 Order of the choices in L.** B = 4|I|/|E| (no loss), then gamma (the room), sigma, Lambda, eps, the arc J, the nodes and alpha. The factor (4|I|/|E|)^{N-k} is exact, because Lemma 4.1 has the room 1-2^{-1/d} >= 1/(2d), and in the case h|I| > 5/2 the image of E is larger than the exceptional set (5/2 > 2pi/3).
**8.3 Differences from the statements.** Nothing has to be changed. The proofs give: 1.81 in place of 2.3 in 3.2; h|I| <= pi in place of 5/2 and the bound 4*2^{-1/d}|I|/B in 4.1; 1.15 in place of 8 in L; C = 15 in L+.
**8.4 The points that decide the validity.** (1) The lower bound of the denominator in 3.2 comes from the upper bound 2.1 for complex points alone (2.3). (2) In L the k nodes must be points of E close to a good point alpha; the good set has only the measure >= |E|/(4d) or so, and this costs the power 4(k-1) and nothing in the main factor. (3) In D the gap is closed by moving the zeros on the side of b away from b (7.4); this needs q*'(b) >= 0, which holds because b may also be varied (7.1 (a)).
**8.5 Not checked.** The proofs of the published theorems and of the exact interval theorem. The books of Ransford and of Garnett–Marshall were not opened; the statement and the proof in 4.2 were found in lecture notes on harmonic measure (Bishop), and I checked the proof step by step. The programs of the controls are not stored in the shared folder; no proof depends on them.
Files read for this report: the statements file of line P, my report [M], and the rule files; web search for 4.2 only.
