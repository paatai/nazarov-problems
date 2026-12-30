Curated by Paata Ivanisvili

# N129, all lists: lists with large gaps (constructor C, second report)

Status (30 December 2026). Goal (T4): sup_I|p| <= (4|I|/|E|)^{n-1} e^{o(n)} sup_E|p| for all real lists and all
measurable E, at a fixed ratio |E|/|I|. **(T4) is NOT proved in general and no counterexample was found.** Proved here, for ALL real
lists (no condition on gaps or spread) and all n:
* Theorem H: sets that are well distributed on many scales; in particular (Corollary H1) all measurable E with |E| >= delta_1|I|,
  delta_1 < 1 absolute: (T4) with the exact constant 4 and without any loss.
* Theorem L (leak and sweep, one-sided) and its consequence for unions of two intervals.
* Structure for tight clusters (Section 5), reduction of sets to intervals in the Pick class (Section 6), and a program (Section 7).
Everything is unaudited. What is only numerical is marked [numerical].

Conventions. m = n-1. "q has order m'" : q(t) = sum_{j=0}^{m'} c_j e^{i lambda_j t}, all c_j different from 0, lambda_j real and different;
S = S(q) = largest minus smallest frequency. [C1] = `../turan-measurable-all-ratios/constructor_C.md`. Used from there:
(U) sup_J|q| <= 21^{m'} exp( (1/|J|) int_J log|q| ) for every interval J (Theorem U with E = I = J);
(Z) q has at most m' + S l/(2 pi) zeros in an open vertical strip of width l (Corollary Z1);
(T) Turan's lemma sup_I|q| <= (4e|I|/|J|)^{m'} sup_J|q| for intervals J in I.
C, C_1, ... are absolute constants.

## 1. Theorem H

**Theorem H.** Let delta in (0,1] and let b > max( C_0, (log 2)/delta ), where C_0 = max_{0<z<1} (1+(1-z)log(z/(1-z))) = 1.2784..., e^{C_0} = 3.591... . There is r = r(delta,b) > 0 with
the following property. Let I be a bounded interval, E in I measurable, and |E n J| >= delta|J| for every interval J in I with |J| >= r|I|. Then for all n and all p with n real frequencies

  sup_I|p| <= e^{b(n-1)} sup_E|p|.                                                                          (1.1)

For delta in (1/4,1] we have max(C_0,(log 2)/delta) < log(4/delta), so b can be chosen < log(4/delta). (log(4/delta) - (log 2)/delta is 0 at delta = 1/4, increases up to delta = log 2, and is log 2 at delta = 1.)

**Corollary H1.** There is an absolute delta_1 < 1 such that for all n, all real lists, all measurable E in I with |E| >= delta_1|I|:
sup_I|p| <= 3.6^{n-1} sup_E|p| <= (4|I|/|E|)^{n-1} sup_E|p|.

Proof of H1. If |I \ E| <= eps|I| and |J| >= 10 eps|I|, then |E n J| >= 0.9|J|. Theorem H with delta = 0.9 (2^{1/0.9} = 2.16) applies if 10 eps <= r(0.9). QED

**Corollary H2.** (T4) holds, with the exact constant 4 and without loss, for all lists and all n if |E n J| >= 0.55|J| for all intervals J in I with
|J| >= r_2|I|, r_2 > 0 absolute (because max(e^{C_0}, 2^{1/0.55}) = e^{C_0} < 3.6 <= 4|I|/|E|). For delta in (1/4, 0.55) it holds for all sets as in Theorem H with
|E|/|I| <= 4/(max(e^{C_0},2^{1/delta})+tau), tau > 0 fixed.

**Remarks.** (1) E may be any measurable set (fat Cantor sets, periodic sets with a tiny period ...). (2) No smallness of n/|I|-scales is used: r does not depend on n.
(3) For delta <= 1/4 the same
proof works with constructor B's Proposition E1 in place of (3.6) (constant e^{c(delta)} < 4/delta). (4) Where the intermediate spread S|I| ~ m enters: only through the crude
bound (2.3) on a small part of the scales.

## 2. One removal step on an interval

**Lemma 2.1.** Let q have order m' >= 1, lambda_0 = -S/2, lambda_{m'} = S/2 its extreme frequencies (this is achieved by multiplication with e^{i kappa t}, which changes
neither |q| nor q'/q - i lambda_j). There is a zero-free holomorphic function F in the upper half plane H with
(a) |q'(t)/q(t) - iS/2| <= |F(t)| and |q'(t)/q(t) + iS/2| <= |F(t)| for all real t with q(t) different from 0 (boundary values from H);
(b) Im F <= -S/2 in H;   (c) |F(xi+iY)| <= S + C_1 m'/Y for all real xi, Y > 0.

Proof. Let U be the Poisson extension of log|q| (restricted to R) to H. *(c'):* |grad U(xi+iY)| <= C_1 m'/Y. Indeed |grad_z P_z(t)| = P_z(t)/Y for the
Poisson kernel P_z(t) = (1/pi)Y/((t-xi)^2+Y^2). With J_k = [xi-2^kY, xi+2^kY] and c = log sup_{J_0}|q| we get |grad U| <= (1/Y) int P_z |log|q| - c| dt. By (U) and (T)
int_{J_k} |log|q| - c| <= |J_k| m'( log 21 + log(4e 2^k) ), and P_z <= (4/pi)4^{-k}/Y on J_k \ J_{k-1} (k >= 1), P_z <= 1/(pi Y) on J_0. Sum over k.

*Factorisation.* g(z) = q(z)e^{iSz/2} = sum c_j e^{i(lambda_j+S/2)z} is bounded and holomorphic in H, entire, |g| = |q| on R, and g(xi+iy) -> c_0 (not 0) for y -> infinity. Let B be the
Blaschke product of its zeros in H, g = B O. O has no zeros. As g is holomorphic near R, the singular inner factor of O could only be e^{i kappa z}, kappa >= 0, and kappa = 0 because
|O(iy)| >= |g(iy)| -> |c_0|. So O is outer, log|O| = U and O'/O = U_x - iU_y in H, and at real t with q(t) not 0. There B'/B = i b_+(t), b_+(t) = sum 2 Im w/|t-w|^2 >= 0
(sum over the zeros w in H). So q'/q = i b_+ + U_x - iU_y - iS/2 at t. The same for g~(z) = conj(q(conj z)) e^{iSz/2} (|g~| = |q| on R, limit conj(c_{m'})) gives
conj(q'/q) = i b_- + U_x - iU_y - iS/2 with b_- >= 0. Comparing the imaginary parts:
  U_y = (b_+ + b_- - S)/2,   Im(q'/q) = (b_+ - b_-)/2,   Re(q'/q) = U_x      on R minus {q = 0}.            (2.1)
Put F = O'/O - iS = U_x - i(U_y+S). By (2.1) |Im(q'/q) -+ S/2| <= (b_+ + b_- + S)/2 = U_y + S, which is (a). (c) follows from (c').

*(b):* V = U_y + S/2 is harmonic in H; we show V >= 0. By (2.1) V = (b_+ + b_-)/2 >= 0 at real points with q not 0. *Local form.* For a zero w of q let w# be w if Im w <= 0 and conj(w) if Im w > 0.
For |x_0| arbitrary, log|q(t)| = sum_{|w-x_0|<=2} log|t-w#| + h(t) on R, h smooth on [x_0-1.5,x_0+1.5] and |h(t)| = O(1+log(1+|t|)) in the mean; so U = sum log|z-w#| + U_1, where U_1 is the Poisson
extension of h, C^1 up to [x_0-1,x_0+1], and d_y log|z-w#| = (y+|Im w|)/|z-w#|^2 >= 0. Hence V >= S/2 + d_yU_1 near [x_0-1,x_0+1]. At a real zero t_0 the function S/2 + d_yU_1 + sum_{w not real}
is >= 0 by continuity from the neighbouring real points; so liminf V >= 0 at every point of R. *V is bounded below in H:* for y >= 1 by (c'). For 0 < y < 1: otherwise there are x_j such that V is not bounded below by -j on
{|x-x_j|<1, 0<y<1}; for a subsequence q(x_j + .) -> q_1 locally uniformly, q_1 a sum with the same frequencies and the same |c_j|; the number of zeros w with |w-x_j| <= 2 stays bounded and the functions h
belonging to x_0 = x_j converge in C^1 near [-1,1] after translation (if zeros lie on the circle |w-x_j| = 2, change the radius a little), so S/2 + d_yU_1 is bounded below uniformly in j, a contradiction. A harmonic function in H that is bounded below with liminf >= 0 on R is >= 0 (Phragmen-Lindelof). QED

**Lemma 2.2.** Let q, S, F be as in Lemma 2.1, v = log|F| - log(S/2). Then v >= 0 on R (boundary values), and for every interval J of length X
  (1/X) int_J v dt <= Psi(SX/m'),                                                                          (2.2)
where Psi: (0,infinity) -> (0,infinity) is a decreasing function that depends on nothing else, with
  Psi(r) -> log 2 for r -> infinity,  Psi(r) < infinity for all r > 0.                                       (2.3)

Proof. By (b) F has no zeros and |F| >= S/2 in H, so v is harmonic and >= 0 in H. A nonnegative harmonic function is at least the Poisson integral of its boundary values. Let 0 < a <= 1,
Y = aX and let J+ be J enlarged by sqrt(a) X on both sides. For t in J: int_{J+} P_{xi+iY}(t) dxi >= 1 - (2/pi)arctan sqrt a >= 1 - (2/pi)sqrt a. So
 (1 - (2/pi)sqrt a) int_J v dt <= int_{J+} int_J P_{xi+iY}(t)v(t) dt dxi <= int_{J+} v(xi+iY) dxi <= (1+2 sqrt a) X log(2 + 2C_1 m'/(aSX))
by (c). Psi(r) := inf_{0<a<=1} (1+2 sqrt a)/(1-(2/pi)sqrt a) log(2+2C_1/(ar)). QED

## 3. Few zeros: small spread

**Lemma 3.1.** k(z) := log|z| - int_0^1 log|t-z| dt satisfies k(z) <= C_0 for all complex z different from 0.
Proof. k is harmonic outside [0,1], k -> 0 at infinity, k is continuous for z not 0 and k -> -infinity for z -> 0. So the supremum is max(0, max_{(0,1]} k), and k(z) = 1 + (1-z)log(z/(1-z)) on (0,1). QED

For r_0 = 1/K_0 (K_0 integer), X > 0 let J_i = [(i-1)r_0X, i r_0X], i = 1..K_0. If E is measurable with |E n J_i| >= delta|J_i| for all i, put
  mu_X = mu_{X,E} := sum_i (|J_i|/X) 1_{E n J_i} dt/|E n J_i|,                                               (3.1)
a probability measure on E n [0,X] with density <= 1/(delta X) and mu_X(J_i) = |J_i|/X.

**Lemma 3.2.** For z not 0: log|z| - int log|t-z| dmu_X(t) <= C_0 + C_2 r_0 log(2/(delta r_0)).
Proof. By scaling X = 1. Let dt be Lebesgue measure on [0,1]; mu(J_i) = |J_i| = r_0. By Lemma 3.1 it is enough to bound int log|t-z| dt - int log|t-z| dmu from above. If |z| >= 2, log|t-z| oscillates by at most
r_0 on each J_i and the difference is <= r_0. Let |z| < 2, x = Re z. On J_i with dist(x,J_i) >= r_0 the oscillation is <= r_0/dist(x,J_i), and at most two J_i have distance in [j r_0,(j+1)r_0), j = 1,2,...; these J_i contribute
at most 2r_0(1+log(1/r_0)). For the at most four other J_i: int_{J_i} log|t-z| dt <= r_0 log 3, and int_{J_i} log|t-z| dmu >= int_{J_i} log|t-x| dmu >= (1/delta) int_{|u|<delta r_0/2} log|u| du
= r_0(log(delta r_0/2)-1), because mu has density <= 1/delta and mass r_0 on J_i. QED

**Lemma 3.3.** For delta in (0,1], eta > 0 there are r_0 = 1/K_0 and eps > 0 such that: if q has order m' >= 1, q(0) is not 0, X > 0, |E n J_i| >= delta|J_i| for all i, and S(q)X <= eps m', then
  log|q(0)| - int log|q| dmu_X <= (C_0+eta)m'.                                                              (3.2)
Proof. By scaling X = 1; let the frequencies lie in [-S/2,S/2], M = max_{[0,1]}|q| = |q(x_1)|. By (T) |q(t)| <= (4e(1+|t|))^{m'}M for real t. As q(z)e^{iSz/2} is bounded in H (and similarly in -H),
log|q(x+iy)| - (S/2)|y| is at most the Poisson integral of log|q|, and 1+|x+yu| <= (1+|x|)(1+|y|)(1+|u|), (2/pi)int_0^infty log(1+u)du/(1+u^2) < 1. So for rho >= 3
  log|q(z)| <= log M + m' b_rho for |z| <= rho,   b_rho = S rho/(2m') + log(4e) + 1 + 2 log(1+rho).
Let z_1,...,z_N be the zeros of q in |z| < rho (rho in [rho_0,rho_0+1] such that there is no zero on |z| = rho; rho_0 is chosen below), W the harmonic function in |z| < rho with boundary values log|q|. By the Poisson-Jensen formula
log|q(z)| = W(z) + sum_k log|rho(z-z_k)/(rho^2-conj(z_k)z)|, so
  log|q(0)| - int log|q| dmu = W(0) - int W dmu + sum_k [ log|z_k| - int log|t-z_k| dmu + int log|1-conj(z_k)t/rho^2| dmu ].     (3.3)
By (Z) N <= m' + S rho/pi. By Lemma 3.2 each bracket is <= C_0 + C_2r_0 log(2/(delta r_0)) + log(1+1/rho) =: B. The function h = log M + m'b_rho - W is harmonic and >= 0 in |z| < rho, and
W(x_1) >= log|q(x_1)| = log M, so h(x_1) <= m'b_rho. By Harnack h <= 4m'b_rho on [0,1] and |grad h| <= 2h/(rho-1) there. So |W(0) - int W dmu| <= 8m'b_rho/(rho-1). Together
  log|q(0)| - int log|q| dmu <= m'[ 8 b_rho/(rho-1) + (1+eps rho/pi)B ].
Choose first rho_0 large (uniformly for rho in [rho_0,rho_0+1]), then r_0 small, then eps small. QED

## 4. Proof of Theorem H

*Constants.* Let eta > 0 be so small that C_0+eta <= b-eta and ((log 2)+eta)/delta <= b-eta. Take r_0, eps from Lemma 3.3, K with Psi(K) <= log 2 + eta, C_5 := Psi(eps)/delta, and X_0 in (0,1) with
C_5 log(K/eps) <= eta log(1/X_0). Put r = r_0X_0/2.

*Normalisation.* I is closed, |p(x_0)| = max_I|p| > 0. One of the parts of I on the two sides of x_0 has length >= |I|/2; after an affine change of the variable (and t -> -t) x_0 = 0 and this part is [0,1]. Then
|E n J| >= delta|J| for all intervals J in [0,1] with |J| >= r_0X_0. Hence for every X in [X_0,1] the measure mu_X of (3.1) is defined. Let p have order m (if some coefficients vanish m is smaller than n-1; this is harmless
because b > 0), m >= 1, sup_E|p| = e^{-mL}|p(0)| > 0. For a sum q with q(0) not 0 put D_X(q) = log|q(0)| - int log|q| dmu_X. As mu_X lives on E,
  D_X(p) >= mL  for all X in [X_0,1].                                                                        (4.1)

*Removal of frequencies.* p_0 = p. Let p_j be given, of order m_j = m-j >= 1, p_j(0) not 0, S_j = S(p_j) > 0. The points i lambda, i lambda' belonging to its two extreme frequencies have distance S_j, so for one of them, call
it lambda_(j), |p_j'(0)/p_j(0) - i lambda_(j)| >= S_j/2. Put p_{j+1} = p_j' - i lambda_(j) p_j. It has order m_j - 1 and p_{j+1}(0) is not 0. This choice does not depend on X. By Lemmas 2.1, 2.2 (v_j belongs to p_j)
  D_X(p_j) - D_X(p_{j+1}) = int log|p_j'/p_j - i lambda_(j)| dmu_X - log|p_j'(0)/p_j(0) - i lambda_(j)| <= int v_j dmu_X <= (1/(delta X)) int_0^X v_j dt <= Psi(S_jX/m_j)/delta.     (4.2)
So D_X(p_j) - D_X(p_{j+1}) <= b-eta if S_jX >= K m_j, and <= C_5 if S_jX > eps m_j.

*Stopping.* For X in [X_0,1] let j(X) be the smallest j < m with S_jX <= eps m_j, and j(X) = m if there is none. For j < j(X) we use (4.2). If j(X) < m, Lemma 3.3 gives D_X(p_{j(X)}) <= (C_0+eta)m_{j(X)} <= (b-eta)m_{j(X)};
if j(X) = m, D_X(p_m) = 0 because |p_m| is constant. Therefore
  mL <= D_X(p) <= (b-eta)m + C_5 #{ j < m : eps < S_jX/m_j < K }.                                            (4.3)

*Average over the scales.* The numbers S_j/m_j do not depend on X. For each j the set of X with eps < S_jX/m_j < K has measure at most log(K/eps) with respect to dX/X. Integrate (4.3) over [X_0,1] with respect to
dX/X and divide by log(1/X_0): mL <= (b-eta)m + C_5 m log(K/eps)/log(1/X_0) <= bm. So |p(0)| <= e^{bm} sup_E|p|. QED

**Comments.** (1) The induction never needs a sharp estimate for a list of intermediate spread at one scale: such a list is "small spread" at smaller scales and "large spread" at larger scales. This is also why the proof does not
apply to a set E that lives on one scale only, for example E = [1-delta,1] and its subsets of positive density; for such sets the intermediate spread S|I| ~ n is still open.
(2) b close to C_0 is forced only by scales where the spread stays at S_jX ~ eps m_j; for lists with S_j/m_j outside a window of bounded logarithmic length the same proof gives constants close to 2 for sets of almost full measure.
(3) p = (1-e^{iht})^m with the base point in the middle between two zeros shows that the cost log 2 per frequency for large spread is attained for the full measure dt.

## 5. Leak and sweep (one-sided), two intervals

For measurable E, |E| > 0, y real, K_Lambda(y;E) := sup{ |p(y)| : p in H_Lambda, int_E|p|^2 <= 1 }; K_0 is the same for polynomials of degree <= m. We use the averaging operator of [L2] = `../turan-exact-l2/constructor_A.md`,
Sections 3, 4: for h in L^2(0,infinity) with h^(s) = int h(t)e^{its}dt let h_Lambda^(s) = E_theta h^(m_theta(s)), m_theta(s) = (sum_j theta_j/(s-lambda_j))^{-1}, theta uniformly distributed on the simplex.
(A1) If h has bounded support in [a_1,a_2], a_1 >= 0, and int h q = q(0) for all polynomials q of degree <= m, then supp h_Lambda is in [a_1,a_2] and int h_Lambda p = p(0) for all p in H_Lambda.
(A2) ||1_{(0,x)} h_Lambda||_2 <= ||1_{(0,x)} h||_2 for all x > 0.
((A2): m_theta maps the upper half plane H into itself, m_theta(s) - s is bounded at infinity and Im m_theta(s) >= Im s; so h^ -> h^ o m_theta is an isometry of H^2(H) that maps e^{ixs}H^2 into e^{ixs}H^2, that is: it is a contraction of
L^2(0,infinity) that maps L^2(x,infinity) into itself for all x; hence the part of h_Lambda on (0,x) depends only on h 1_{(0,x)}. (A1): E_theta m_theta^k is a polynomial divisible by prod(s-lambda_j) for k >= m+1 (Feynman's formula).)

**Theorem L.** Let E in (0,1] be measurable, |E| > 0, and let W: [0,1] -> [1,infinity) be nonincreasing with W(y) >= K_Lambda(y;E) for almost all y in [ess inf E, ess sup E] \ E. Then
  K_Lambda(0;E) <= 2 sup{ |q(0)| : q a polynomial of degree <= m, int_E |q|^2 W^{-2} dt <= 1 }.                (5.1)
Proof. The supremum kappa is attained and, by the Riesz representation in the space of polynomials with norm ||q/W||_{L^2(E)}, there is h in L^2(E) with int_E hq = q(0) for all q and ||Wh||_2 = kappa. By (A2) and since W^2 is nonincreasing
(write W^2 as a constant plus a mixture of indicator functions of intervals (0,x)) ||W h_Lambda||_2 <= ||Wh||_2 = kappa. For p in H_Lambda with int_E|p|^2 <= 1, by (A1)
|p(0)| <= int_E |h_Lambda p| + int_{E^c} |h_Lambda(y)| K_Lambda(y;E) dy <= ||h_Lambda||_2 + ||W h_Lambda||_2 <= 2 kappa. QED

(h_Lambda "leaks" from E into the gaps to the right; the leaked mass is swept back to E. The analogous statement with E on both sides of the base point is FALSE: n = 2, Lambda = {-pi,pi}, base point 0, E = [-3/4,-1/4] u [1/4,3/4]:
K_Lambda(0;E)^2 >= 1/int_E cos^2(pi t)dt = 5.5, K_0(0;E)^2 = 1.)

**Theorem L2 (two intervals).** For all n, all real lists, all unions E of at most two intervals in I with |E| >= (3/4)|I|:  sup_I|p| <= C n^4 (4|I|/|E|)^{n-1} sup_E|p|.
Proof. As usual (base point x_0 = maximum point, the side on which E has ratio >= |E|/|I|, scaling so that the right end of E is 1) let x_0 = 0, E = [a,b] u [c,1], 0 < a, A = b-a, B = 1-c, g = c-b, delta = A+B >= 3/4 (one interval: exact interval theorem).
The exact interval theorem in L^2 ([L2], Theorem 1) gives for an interval J and y not in J: K_Lambda(y;J) <= K_0(y;J) <= (n/|J|^{1/2}) exp(m phi_1), phi_1 = arccosh(1+2 dist(y,J)/|J|).                    (5.2)
(i) Using only [a,b] or only [c,1]: |p(0)| <= C n (e^{phi(A/b)})^m sup_E|p| and <= C n (e^{phi(B)})^m sup_E|p|, phi(r) := arccosh(2/r-1) = 2 log((1+(1-r)^{1/2})/r^{1/2}) < log(4/r).
If A < n^{-2} or B < n^{-2} this is <= Cn(4/delta)^m sup_E|p| (discard the short interval). Let A, B >= n^{-2}.
(ii) For y in the gap take in (5.2) the interval [a,b] if (y-b)/A <= (c-y)/B, otherwise [c,1]: K_Lambda(y;E) <= n^2 e^{m gamma}, gamma = arccosh(1+2g/delta). So W = n^2e^{m gamma} on [0,c), W = 1 on [c,1] is admitted. If int_E|q|^2W^{-2} <= 1, then
|q| <= n^2 W on [a,b] and |q| <= n^2 on [c,1] (Nikolskii: sup_J|q| <= n|J|^{-1/2}||q||_{L^2(J)}), and by the two-constant theorem in the complement of E: |q(0)| <= n^4 exp( m(g_E(0) + w gamma) ), g_E = Green function with pole at infinity, w = harmonic measure
of [a,b] at 0. So |p(0)| <= 2n^4 exp(m(g_E(0)+w gamma)) sup_E|p|.
(iii) g_E(0) <= phi(delta) (Remez), and w <= harmonic measure of [a,c] at 0 for the complement of [a,1] = 1 - (2/pi)arcsin X^{1/2}, X = Ba/((1-B)(1-a)) (invert t -> 1/t: arcsine law on [1,1/a]). As log(4/delta) - phi(delta) = log 4 - 2 log(1+(1-delta)^{1/2}) =: sigma(delta),
it remains to see that for each (delta,B,g) one of  phi(A/b) <= log(4/delta),  phi(B) <= log(4/delta),  (1-(2/pi)arcsin X^{1/2}) gamma <= sigma(delta)  holds. For delta >= 0.87: gamma <= arccosh(1+2(1-delta)/delta) = phi(delta) <= sigma(delta), because phi decreases,
sigma increases and phi(.87) = .75505 < sigma(.87) = .77050. For .75 <= delta <= .87 this is checked by `code_C2/two_int_verify.py`: with B = beta delta, g = g'(1-delta) all functions are monotone in delta, beta, g' separately, so on each of the 3*10^7 boxes the inequality follows from values at
corners; the smallest margin is 0.077. QED
[numerical] With the exact values of g_E(0) and w the same argument works for delta >= 1/2 (code_C2/leak3.py), and gives the constant 6.4 for all delta.

## 6. A tool: trace of the Pick class

This section is used only in the program of Section 8. Let E = U_{i<=K}[a_i,b_i] (a_1 < b_1 < a_2 < ...), e = |E|/2, Phi(t) = prod (t-b_i)/(t-a_i), G = (1+Phi)/(1-Phi). Known (constructor A, canonical measure): G is a rational function of degree K, G(t) = t/e + c - sum_{l<K} mu_l/(t-w_l),
mu_l > 0, w_l real; G maps H into H; E = {|G| <= 1}; G(t) = x has K real solutions t_1(x) < ... < t_K(x) for real x; theta_i = t_i'/e > 0, sum theta_i = 1; omega_E is the image of dx/(pi(1-x^2)^{1/2}) under the kernel sum theta_i(x) delta_{t_i(x)}.
Let Q be holomorphic in H, 0 <= Im Q <= pi, |Q(z)| = O(1+|log|z||+|log Im z|), and D = 1 - (1/pi)Im Q on R (for a real-rooted sum p of order m and spread S = sm: Q = (1/m)log(p e^{iSz/2}) + const, Re Q = u = (1/m)log|p| on R, D' = nu - s/2pi, nu = density of the zeros divided by m;
Langer's two-sided zero count says that D has values in [0,1] after adding a constant).

**Lemma 6.1.** Put Q^T(x) = sum_i theta_i(x)Q(t_i(x)). Then Q^T is holomorphic in H with 0 <= Im Q^T <= pi, D^T(x) = sum theta_i(x)D(t_i(x)), int_E Re Q domega_E = (1/pi)int_{-1}^1 Re Q^T dx/(1-x^2)^{1/2}, and if D(t)+(s/2pi)t is nondecreasing, then D^T(x)+(se/2pi)x is nondecreasing.
Proof. For x in H all solutions t_i(x) are in H, theta_i = 1/(eG'(t_i)), sum_i Q(t_i(x))t_i'(x) = d/dx sum_i (primitive of Q)(t_i(x)) is holomorphic in H. The boundary values are as stated, and theta_i > 0, sum theta_i = 1 on R; so Im Q^T, the Poisson integral of its boundary values, is in [0,pi].
*Monotonicity.* The equation G(t) = x is det(t - M(x)) = 0 with the real symmetric K x K matrix M(x) = [[e(x-c), v^T],[v, diag(w_l)]], v_l = (e mu_l)^{1/2}, which is affine in x. By Ky Fan the sum of the largest r eigenvalues of a symmetric matrix is a convex function; so sum_{i>K-r} t_i(x) is convex in x and
S_r(x) := sum_{i>K-r} theta_i(x) is nondecreasing. For a nondecreasing function D_1 = int 1_{t>=zeta} dD_1(zeta) + const, sum_i theta_i(x)D_1(t_i(x)) = const + int sum_{t_i(x)>=zeta} theta_i(x) dD_1(zeta) is nondecreasing: between the points G(zeta) the number r of i with t_i(x) >= zeta is constant, and at x = G(zeta) it increases by one.
Apply this to D_1(t) = D(t)+(s/2pi)t; sum_i theta_i(x)t_i(x) = (1/2e) d/dx tr M(x)^2 = ex + const. QED

So in the Pick class every estimate for an interval J of length 2 and spread se holds for E, but for the base value sum_i theta_i(x_0)u(t_i(x_0)) (t_1(x_0) = 0, the other t_i(x_0) lie in the gaps of E) in place of u(0).

**Formula 6.2** (constructor A's (1.5) for general Q): int_E Re Q domega_E = Re Q(i infinity) + int_{R\E} K_E(t) Im Q(t)dt, K_E = (Phi^{-1/2} - Phi^{1/2})/(2 pi e), if Q(i infinity) exists; density of omega_E on E: (|Phi|^{1/2}+|Phi|^{-1/2})/(2 pi e).

## 7. Tight clusters

**Lemma 7.1 (r clusters).** Let p = p_1+...+p_r, p_i = P_i(z)e^{i w_i z}, deg P_i <= k_i - 1, k_1+...+k_r = n (r clusters of frequencies of multiplicities k_i). The Wronskian W(p_1,...,p_r) is e^{i(w_1+...+w_r)z} times a POLYNOMIAL of degree <= n-r,
and it does not change if one of the p_i is replaced by p.
Proof. The derivatives of p_i are e^{iw_iz} times polynomials of degree <= k_i-1; the determinant is linear in each column and p - p_i is a combination of the other columns. QED

**Two clusters.** q = P e_+ + Q e_-, e_± = e^{±iSz/2}, deg P <= alpha-1, deg Q <= beta-1, alpha+beta = n. Then
  N := (Pe_+)q' - (Pe_+)'q = PQ' - P'Q - iSPQ,  a polynomial of degree <= n-2 = m-1.                          (7.1)
For polynomials N of degree d, x in I, E in I: log|N(x)| <= int_E log|N| domega_E + d log(4|I|/|E|) (canonical measure; the case d = 1 is constructor A's key inequality for one pole and gives the general case by summation over the zeros).
Hence with A = q'/q - P'/P - iS/2 (so N = Pe_+ q A), for all x in I that are not zeros of N:

  log|q(x)| - int_E log|q| domega_E <= (m-1)log(4|I|/|E|) + [ int_E log|P| domega_E - log|P(x)| ] + [ int_E log|A| domega_E - log|A(x)| ],          (7.2)

and the same with Q, -S in place of P, S. The last bracket is O(log n)-sized unless A(x) is exponentially small (that is, unless q is locally equal to Pe_+ up to an exponentially small relative error; then one uses Q). So
**(T4) for two tight clusters at any distance follows if at the maximum point x the polynomial P (or Q) is not exponentially smaller than its geometric mean on E.** [numerical] In 50 extremal problems (24 frequencies 12+12 and 6+18, S = 1 ... 6 times n/|I|, sets of two
intervals) the first bracket was negative. It is not always bounded by o(n) for arbitrary q; an argument must use extremality. Moreover (exact): if q_1 = P_1e_+ + Q_1e_- is any other element of the span and z a zero of q, q_1(z) = (PQ_1-QP_1)(z)e_-(z)/P(z) with PQ_1-QP_1 a polynomial of degree <= m-1;
so the motion of an additional zero w_l of q, when a prescribed zero t_k moves, is d w_l/d t_k = [A_k/(w_l-t_k)]/sum_j[A_j/(w_l-t_j)], A_k = q'(t_k)P(t_k)e_+(t_k)/prod_{j not k}(t_k-t_j), and these numbers have sum 1 over k.

[heuristic, checked numerically] Limit n -> infinity, two equal clusters, prescribed zeros with distribution nu (mass 1) in one zone (A,B) without other zeros: int dnu/((t-A)(B-t))^{1/2} = s, int (t-(A+B)/2) dnu/((t-A)(B-t))^{1/2} = 0, and u = (1/m)log|q| satisfies
u'(x) = (1/2) int dnu(t)/(x-t) [1 + ((x-A)(B-x))^{1/2}/((t-A)(B-t))^{1/2}] in (A,B), u'(x) = (1/2) int dnu(t)/(x-t) outside. The kernel is decreasing in x on both sides of t: closing gaps of E is monotone for two equal clusters at EVERY distance on the exponential scale.

## 8. What remains: one scale, intermediate spread

**Proposition 8.1 (large spread, nice sets).** Let E in (0,1] be a finite union of closed intervals, mu = w dt a probability measure on E, w continuous on E. For every eta > 0 there is K = K(mu,eta) such that every q of order m' >= 1 with S(q) >= Km', q(0) not 0,
has an extreme frequency lambda such that q_1 = q' - i lambda q (order m'-1) satisfies  log|q(0)| - int log|q| dmu <= log|q_1(0)| - int log|q_1| dmu + log 2 + eta.
Proof. As in (4.2) the difference is <= int v w dt. Divide E into intervals J of length X on which w varies by at most X_1; by Lemma 2.2 int_J v dt <= |J| Psi(SX/m'), so int v w dt <= (1 + X_1|E|)Psi(SX/m'). Take X small, then K large. QED

**Corollary 8.2.** Let E, mu be as above, c >= log 2 + eta, and suppose log|q(0)| - int log|q| dmu <= cm' + o(m') for all q with S(q) <= K(mu,eta)m'. Then this holds for all q (all lists).
(Remove extreme frequencies until S_j <= Km_j.) As log 2 < log(4/|E|), **(T4) for a fixed finite union E and all lists is reduced to lists of bounded spread S <= K m/|I|**, if it is proved there in the form of a log-mean with a bounded density w. For small spread S <= kappa m/|I|
constructor B's Theorems C, C' apply, for small |E|/|I| his Theorem D, for sets with many scales Theorem H. What is open is the intermediate spread for sets E that live on one scale.

**The potential theoretic problem.** In the limit m -> infinity (S = sm, |I| = 1) one has to study u = lim (1/m)log|p|. Let kappa* be the supremum over all lists, sets and base points of u(x) - int_E u domega_E - log(|conv({x} u E)|/|E|); (T4) follows from kappa* <= log 4. If kappa* > log 4 and the
supremum is attained at (u,E,x=0), E in [0,1], 0 < min E, max E = 1, then (exact consequences)
 (O1) u(x) <= u(0) + log(1-x) for x <= min E, u(x) <= u(0) + log(x - min E) for x >= 1; so u'(0) = -1 if u is smooth at 0;
 (O2) one removal step: kappa* + log(1/|E|) <= int_E log|f - i sigma| domega_E - log|f(0) - i sigma|, f = p'/(mp), sigma = s/2 or -s/2, |f(0) - i sigma|^2 >= 1 + s^2/4;
 (O3) Langer's count: zeros in strips of width l have mass between sl/2pi - 1 and sl/2pi + 1.
[numerical] For E = one interval and real zeros (then (O3) says D in [0,1]) these conditions alone are contradictory: (O2) forces s <= s_R(|E|), about .7, 1.1, 1.6, 2.2, 3 for |E| = .1, .3, .45, .6, 1, and for s <= s_R the linear program (O1), (O3) gives kappa* <= log 4 up to an excess <= .06 for
|E| <= .3 and with margins .09 ... 1.3 for |E| >= .45; used jointly they give margins >= .16 for |E| = .5, .7. For unions of two intervals the linear program gives smaller values than for one interval. With complex zeros in the linear program the value is the same. (code_C2: srem.py, lp2int.py, clp.py, joint.py.)
Three gaps separate this from a proof of (T4): (G1) complex zeros in (O2): one needs constructor B's bound (H') osc arg(outer part of p) <= pi m, or a weak form of it (true in 2*10^5 further tests, wtheta.py; its pointwise-in-the-angle version is false); (G2) general sets E in (O2) and at the optimum (Lemma 6.1 is a partial
tool), including the case that the optimal base point is min E; (G3) rigorous evaluation of the two extremal problems. (G1), (G2) are the real ones.
