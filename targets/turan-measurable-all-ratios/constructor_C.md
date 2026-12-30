Curated by Paata Ivanisvili

# N129, all ratios: constructor C. Complete proofs of the statements in statements_C.md

Status: complete proofs of Theorem U, Theorem U', Lemma Z, Corollary Z1, Lemma K. They are unaudited.
What is NOT proved is listed in the last section ("Open").

Conventions. m = n-1. "p has at most m+1 terms": p(t) = sum c_j e^{i lambda_j t} with at most m+1 different real
frequencies. S = largest minus smallest frequency of p, s = S/m. T-lemma: Turan's lemma for intervals J in I,
sup_I|p| <= (4e|I|/|J|)^m sup_J|p|.

## 1. Lemma K (moving the poles)

**Lemma K.** F(t) = sum_{k=1}^N 1/(t-z_k), z_k in C, A > 0, 0 < |E| < infinity, a = A|E|/(2N). Then
(1/|E|) int_E log(|F|+A) dt <= log( (2N/|E|)(1+a)^{1+1/a} ).

Proof. log(|F|+A) >= log A, so by monotone approximation from inside we may assume E compact. Put
Psi(z_1,...,z_N) = int_E log(|F(t)|+A) dt.
(a) Psi is continuous in each z_k on the Riemann sphere (for z_k = infinity the term is 0): the integrand lies between
log A and log(A + sum 1/|t-z_k|), this family is uniformly integrable on E, and for z_k -> z_k^0 the integrand converges
for all t outside a finite set.
(b) For fixed t in E, log(|F(t)|+A) = max_theta log|F(t) + A e^{i theta}|, and z_k -> F(t) + A e^{i theta} is holomorphic
on the sphere minus {t}. So z_k -> log(|F(t)|+A) is subharmonic on the sphere minus E (continuous maximum of subharmonic
functions), and so is Psi as a function of z_k. By the maximum principle Psi does not decrease if z_k outside E is
replaced by a suitable point of E (E is compact, the sphere minus E is connected, Psi is continuous). Doing this for
k = 1,...,N one after the other we get real poles x_1,...,x_N in E.
(c) For real poles Boole's identity gives |{t in R: |F(t)| > y}| = 2N/y for all y > 0. So |{t in E: |F| > y}| <=
min(|E|, 2N/y), i.e. the decreasing rearrangement of |F| on E is at most 2N/u, 0 < u < |E|, and
(1/|E|) int_E log(|F|+A) <= int_0^1 log( 2N/(|E|v) + A ) dv = log(2N/|E|) + int_0^1 log(1/v + a) dv
= log(2N/|E|) + (1+1/a) log(1+a). QED

Remarks. (1) If F has N_0 <= N poles, the bound with N is true too (use 2N_0/y <= 2N/y in (c)); this includes N_0 = 0.
(2) Q(a) := (1+a)^{1+1/a} = exp int_0^1 log(1/v+a) dv is increasing and concave on (0, infinity): with
l = log Q we have l' = int_0^1 v/(1+av) dv > 0, l'' = - int_0^1 v^2/(1+av)^2 dv <= -(l')^2 (Cauchy-Schwarz), so
Q'' = Q(l'' + l'^2) <= 0. Therefore, for every a_0 > 0,
  Q(a) <= c_1 + c_2 a,  c_1 = Q(a_0) l_0,  c_2 = Q(a_0)(1-l_0)/a_0,  l_0 = log(1+a_0)/a_0      (1.1)
(tangent line at a_0; l'(a_0) = (a_0 - log(1+a_0))/a_0^2).

## 2. Lemma Z (refined zero count)

Statement: see statements_C.md. Proof.
(a) *Real exponential sums.* Let a_0,...,a_m be complex numbers different from 0, P(y) = sum a_j e^{-lambda_j y} without
zeros on R, and let Delta be the total change of a continuous argument of P over R (the limits exist, because one
extreme term dominates at each end). Then |Delta| <= sum_{j=1}^m ang(a_j, a_{j-1}), ang = angle in [0,pi].
Indeed for theta in [0,pi) let n(theta) be the number of real zeros of P_theta(y) = Re(e^{-i theta}P(y)) (number of
different zeros). The argument takes every value between its two limits, so
|Delta| = int_0^pi #{ (theta + pi/2 + pi Z) in the open interval between the limits } dtheta <= int_0^pi n(theta) dtheta.
For all but finitely many theta all numbers Re(e^{-i theta}a_j) are different from 0, and by Descartes' rule for real
exponential sums n(theta) <= V(theta) = number of sign changes in the sequence (Re(e^{-i theta}a_j))_{j=0..m}. The set of
theta in [0,pi) for which Re(e^{-i theta}a_j) and Re(e^{-i theta}a_{j-1}) have opposite signs has measure ang(a_j,a_{j-1}).
Integrate.
(b) *Argument principle.* Suppose first that p has no zeros on Re z = alpha and Re z = beta. For large Y all zeros of p in
the strip have |Im z| < Y. On the side Im z = Y (from beta to alpha) p ~ c_0 e^{i lambda_0 z}, on the side Im z = -Y (from
alpha to beta) p ~ c_m e^{i lambda_m z}; together these two sides contribute (lambda_m - lambda_0) l + o(1) to the change
of the argument. The two vertical sides contribute at most sum ang_j(beta) and sum ang_j(alpha) + o(1) by (a), with
a_j = c_j e^{i lambda_j beta}, resp. c_j e^{i lambda_j alpha}. Let Y -> infinity; S = sum mu_j.
(c) If there are zeros on the two lines, use alpha + eps, beta - eps, and eps -> 0 (ang_j(x) is continuous in x). QED

*Corollary Z1.* ang_j <= pi gives N <= m + Sl/(2 pi). Now let all gaps of Lambda be <= pi/l and let p != 0 be in the
span; some coefficients may be 0. The frequencies which really occur have gaps tau/l which are sums of r consecutive gaps
of Lambda, tau <= r pi. Let psi in (-pi,pi] be the argument of the quotient of two neighbouring terms at alpha; at beta it is
psi + tau. We claim  tau + |psi| + dist(psi+tau, 2 pi Z) <= 2 pi r.  For r = 1: if psi >= 0, then dist <= 2 pi - psi - tau
and the sum is <= 2 pi. If psi < 0 and psi + tau >= 0, then dist <= psi + tau and the sum is <= 2 tau <= 2 pi. If
psi + tau < 0, then dist <= -psi-tau and the sum is <= 2|psi| <= 2 pi. For r >= 2: the sum is <= r pi + 2 pi <= 2 pi r.
Summation over the occurring gaps gives 2 pi N <= 2 pi m. A nontrivial solution of sum_j c_j e^{i lambda_j t_k} = 0
(k = 0..m) would have m+1 zeros in the strip, so the determinant is not 0. QED

## 3. Theorem U: reduction to the one-sided statement S_m

C_0 := 21. For m >= 0 let S_m be the statement: for every p != 0 with at most m+1 terms, every x in R, every bounded
measurable E in [x, infinity) with |E| > 0, b = ess sup E,

  log|p(x)| <= (1/|E|) int_E log|p| dt + m log( C_0 (b-x)/|E| ).                         (S_m)

This is Theorem U'. By reflection t -> -t the same holds for E in (-infinity, x], with b-x replaced by x - ess inf E.

*S_m implies Theorem U.* Let x in the closed interval I = [alpha,beta] with |p(x)| = max_I|p|, E_- = E n [alpha,x],
E_+ = E n [x,beta], w_± = |E_±|/|E|, l_- = x-alpha, l_+ = beta-x. Multiply (S_m) for E_± (only the sets of positive
measure) by w_± and add: log|p(x)| <= (1/|E|) int_E log|p| + m sum w_± log(C_0 l_±/|E_±|), and by concavity of the
logarithm sum w_± log(l_±/|E_±|) <= log( sum w_± l_±/|E_±| ) <= log( (l_- + l_+)/|E| ) = log(|I|/|E|).

S_0 is trivial (|p| is constant). Now let m >= 1, assume S_{m-1}, and suppose that S_m is false for (p, E, x_1).
Then p has exactly m+1 terms (otherwise S_{m-1} gives (S_m), because C_0(b-x)/|E| >= 1).

## 4. Theorem U: the maximal pair (base point, left cut)

b = ess sup E. For x_1 <= c < b put T(c) = |E n [c,b]| > 0, A(c) = T(c)^{-1} int_{E n [c,b]} log|p| dt, and for x <= c

  W(x,c) = log|p(x)| - A(c) - m log( (b-x)/T(c) ).

T <= b-c; T and A are continuous on [x_1,b); W is upper semicontinuous with values in [-infinity, infinity);
W(x_1,x_1) > m log C_0 by assumption.

**Lemma 4.1.** For every eps > 0 there is c_eps < b with W(x,c) <= m + eps for all c in [c_eps,b), x <= c.

Proof. Let k be the order of the zero of p at b (k = 0 is allowed); k <= m since p has m+1 terms (Vandermonde). So
log|p(t)| = k log|t-b| + h(t), h continuous near b. Fix r > 0 with |h(t)-h(b)| <= eps/4 on [b-r,b]. The mean of
log(b-t) over a subset of (-infinity,b] of measure T is at least its mean over [b-T,b], that is log T - 1. So
A(c) >= k(log T(c) - 1) + h(b) - eps/4 for c in [b-r,b).
If b-r <= x <= c, then W <= k log(b-x) + h(b) + eps/4 - A(c) - m log((b-x)/T) <= k + eps/2 + (k-m) log((b-x)/T) <= m+eps/2.
If x < b-r and k < m, then log|p(x)| <= log sum|c_j| =: M and W <= M - h(b) + eps/4 + k + (m-k) log T(c) - m log r, which
tends to -infinity for c -> b, uniformly in x.
If k = m, then p(t) = i^{-m} p^{(m)}(b) times the divided difference of lambda -> e^{i lambda (t-b)} at lambda_0..lambda_m (both
sides are elements of the (m+1)-dimensional span with a zero of order m at b, and they have the same m-th derivative at b), so by the
Hermite-Genocchi formula |p(t)| <= |p^{(m)}(b)| |t-b|^m/m! for all real t, that is log|p(x)| <= m log(b-x) + h(b), and
W <= m log(b-x) + h(b) - m(log T - 1) - h(b) + eps/4 - m log((b-x)/T) = m + eps/4. QED

Since C_0 > e, Lemma 4.1 (eps small) shows that on [c_eps,b) W stays below m log C_0 < sup W. On x_1 <= c <= c_eps
the functions A and T are bounded, T >= T(c_eps) > 0, and W -> -infinity for x -> -infinity uniformly in c (|p| <= sum|c_j|, m >= 1).
So W has a maximum over {x <= c, x_1 <= c < b}, attained at some (x*,c*), and

  W* := W(x*,c*) > m log C_0.  In particular p(x*) != 0.                                   (4.1)

**Boundary case x* = c*.** Suppose first that |E n [c*,c]| > 0 for all c > c*. Write T, A for T(c*), A(c*), and
tau = |E n [c*,c]| = T - T(c). W(c*,c) <= W(c*,c*) means
(T-tau)^{-1} int_{E n [c*,c]} (log|p| - A) dt + m log(1-tau/T) <= 0. Divide by tau/T and let c -> c*+: since log|p| is
continuous at c*, log|p(c*)| - A <= m. So W* <= m - m log((b-c*)/T) <= m < m log C_0, a contradiction.
If |E n [c*,c]| = 0 for some c in (c*,b), then W(x*,c) = W(x*,c*), so (x*,c) is a maximal pair with x* < c. So we may assume

**Interior case x* < c*.** From now on this is assumed.

## 5. Theorem U: the interior case

**5.1 Normalisation.** W and (S_m) are invariant under affine changes of the variable, multiplication of p by constants and by
e^{i lambda t}. So let x* = 0, b = 1, p(0) = 1, lambda_0 = -S/2, lambda_m = S/2, and write E for the set E n [c*,1] in
(0,1]; ess sup E = 1, delta := |E| <= 1. The function x -> W(x,c*) has on (-infinity,c*) a maximum at the interior point 0, so

  Re p'(0) = -m,                                                                            (5.1)
  |p(t)| <= (1-t)^m for all t <= c*; in particular |p(t)| <= (1+|t|)^m for t <= 0,             (5.2)
  0 = log|p(0)| > (1/delta) int_E log|p| dt + m log(C_0/delta)     (this is (4.1)).           (5.3)

**5.2 The differential operator.** Choose the sign of sigma = ± S/2 opposite to the sign of Im p'(0) (any sign if Im p'(0) = 0). Then
|p'(0) - i sigma|^2 = m^2 + (Im p'(0) - sigma)^2 >= m^2 + S^2/4 =: Theta_0^2. The function q = p' - i sigma p has at most m
terms (the term with frequency sigma disappears) and q(0) != 0. S_{m-1} for (q,E,0) reads
log|q(0)| <= (1/delta) int_E log|p| + (1/delta) int_E log|p'/p - i sigma| + (m-1) log(C_0/delta). With (5.3) this gives
log Theta_0 < (1/delta) int_E log|p'/p - i sigma| dt - log(C_0/delta). So we get a contradiction as soon as we prove

  (1/delta) int_E log|p'/p - i sigma| dt <= log( C_0 Theta_0/delta ).                          (5.4)

**5.3 Growth of p.** Let K = log(4e) = 1 + 2 log 2. For t > 0 the T-lemma with J = [-r,0], I = [-r,t], r = sqrt t, and (5.2)
give |p(t)| <= (4e (1+t/r)(1+r))^m = (4e(1+sqrt t)^2)^m. So log|p(t)| <= m gamma(t) for all real t, where
gamma(t) = log(1+|t|), t <= 0, gamma(t) = K + 2 log(1+sqrt t), t > 0. For z = |z|e^{i theta}, 0 <= theta <= pi, put

  G(z) = 2 log|1 + sqrt z| + K(1 - theta/pi)   (principal root),   G(conj z) = G(z).

In the upper half plane G is harmonic, G(z) = O(log|z|), and its boundary values are gamma (for t < 0: 2 log|1+i sqrt|t|| =
log(1+|t|)); so G is the Poisson integral of gamma. The function e^{iSz/2}p(z) is bounded in Im z >= 0 (its frequencies
are in [0,S]), so log|e^{iSz/2}p(z)| is at most the Poisson integral of log|p(t)|. The same holds in the lower half plane. Hence

  log|p(z)| <= B(z) := (S/2)|Im z| + m G(z)   for all z in C.                                 (5.5)

**5.4 Poisson-Jensen formula.** Let rho > 1, D = {|z| < rho}, z_1,...,z_{N_0} the zeros of p in D (z_k != 0 since p(0) = 1).
D lies in the strip |Re z| < rho, so N_0 <= N := m + S rho/pi (Corollary Z1). Let U be the Poisson integral in D of
log|p| on the circle |z| = rho. Then for z in D
log|p(z)| = U(z) + sum_k log| rho(z-z_k)/(rho^2 - conj(z_k) z) |, and therefore for t in [0,1], t not a zero of p,

  p'(t)/p(t) - i sigma = F(t) + g(t),  F(t) = sum_{k=1}^{N_0} 1/(t-z_k),
  g(t) = (U_x - iU_y)(t) - i sigma + sum_k conj(z_k)/(rho^2 - conj(z_k)t).

Since |rho^2/conj(z_k)| > rho, the last sum is at most N/(rho-t) <= N/(rho-1) in absolute value. Let B^ be the Poisson integral in D
of B on |z| = rho. By (5.5), h := B^ - U is harmonic and >= 0 in D. For a harmonic function h >= 0 in D the Poisson formula
(kernel Re((zeta+z)/(zeta-z)), derivative 2 zeta/(zeta-z)^2) gives |grad h(t)| <= 2 rho/(rho-t)^2 h(0). Moreover
h(0) = B^(0) - U(0) <= B^(0), because U(0) = mean of log|p| on the circle >= log|p(0)| = 0. So with
kappa := 2 rho/(rho-1)^2

  |g(t)| <= S/2 + N/(rho-1) + |grad B^(t)| + kappa B^(0),   0 <= t <= 1.                      (5.6)

**5.5 The function B^.** B^ = (S/2)Y^ + m G^, where Y^, G^ are the Poisson integrals in D of |Im z| and G on |z| = rho.
(i) |sin phi| = 2/pi - (4/pi) sum_{k>=1} cos(2k phi)/(4k^2-1). So Y^(0) = 2 rho/pi; by symmetry the gradient of Y^ at a real point
t = rho u is horizontal, and |grad Y^(t)| = (4/pi) sum 2k u^{2k-1}/(4k^2-1) = (2/pi)[artanh u + (artanh u - u)/u^2], which
increases in u. Put d_Y := its value at u = 1/rho.
(ii) On |z| = rho, G = 2 log|1+sqrt(rho)e^{i theta/2}| + K(1-theta/pi), 0 <= theta <= pi. So by concavity of the logarithm
G^(0) = K/2 + (1/pi) int_0^pi log(1+rho+2 sqrt(rho) cos(theta/2)) dtheta <= K/2 + log(1+rho+4 sqrt(rho)/pi) =: g_0.
(iii) On the circle G decreases in theta, so its oscillation is omega = K + log((1+sqrt rho)^2/(1+rho)). A harmonic function in D
with values in an interval of length omega satisfies |grad| <= (2 omega/pi) rho/(rho^2-t^2) (the sharp gradient bound
4/(pi(1-|z|^2)) for harmonic functions with values in (-1,1) in the unit disc). So |grad G^(t)| <= d_G := 2 omega rho/(pi(rho^2-1)).

With N = m(1 + s rho/pi), S = ms, (5.6) gives |g(t)| <= A on [0,1], where

  A := m(A_0 + A_1 s),  A_0 = 1/(rho-1) + d_G + kappa g_0,  A_1 = 1/2 + rho/(pi(rho-1)) + d_Y/2 + kappa rho/pi.   (5.7)

**5.6 End of the proof.** |p'/p - i sigma| <= |F| + A on E, F has N_0 <= N poles. Lemma K with Remark (1), (1.1) and delta <= 1:

  (1/delta) int_E log|p'/p - i sigma| dt <= log( (2N/delta) Q(A delta/(2N)) ) <= log( (2N c_1 + c_2 A)/delta ),

and (2N c_1 + c_2 A)/m = alpha_1 + alpha_2 s, alpha_1 = 2c_1 + c_2 A_0, alpha_2 = 2c_1 rho/pi + c_2 A_1. By the
Cauchy-Schwarz inequality alpha_1 + alpha_2 s <= (alpha_1^2 + 4 alpha_2^2)^{1/2} (1+s^2/4)^{1/2} = (alpha_1^2+4 alpha_2^2)^{1/2} Theta_0/m.
So (5.4) holds if C_0 >= (alpha_1^2 + 4 alpha_2^2)^{1/2}. For rho = 3, a_0 = 3/2, K = 1 + 2 log 2 the values are (interval
arithmetic, code_C/const21_interval_arithmetic.py)
kappa = 3/2, g_0 = 3.01856, d_G = 0.71861, d_Y = 0.29650, A_0 = 5.74644, A_1 = 2.55811, c_1 = 2.81304, c_2 = 1.19467,
alpha_1 = 12.4912, alpha_2 = 8.42860, (alpha_1^2+4 alpha_2^2)^{1/2} = 20.9809 < 21 = C_0.
This contradiction proves S_m, hence Theorem U' and Theorem U for all n. QED

Remark. With the exact interval theorem (turan-exact-l2, (1.2): sup_I|p| <= (4|I|/|J|)^{n-1} sup_J|p|) one has
K = 2 log 2 in 5.3 and the same numbers give 20.2998, i.e. Theorem U with 20.3 instead of 21.
The method cannot give less than 2e = 5.43.. : even without regular part and without extra zeros the step costs 2em/m.

## 6. Lists with small gaps: a univalent function and Goluzin's inequality

Standing assumptions of Sections 6 and 7: m >= 1, lambda_0 < ... < lambda_m real, all gaps <= h, H = span{e^{i lambda_j z}}
(dimension m+1), [0,L] an interval with hL < pi, l := pi/h > L, and Sigma the open vertical strip of width l whose
centre line is Re z = L/2. So [0,L] lies in Sigma. By Corollary Z1 every q in H, q != 0, has at most m zeros in Sigma
(zeros are always counted with multiplicity).

**Lemma 6.1.** Let T be a multiset of k <= m+1 points of Sigma. Then {q in H: q vanishes on T} has dimension m+1-k.
Proof. The dimension is >= m+1-k. If it were d > m+1-k, we could prescribe d-1 further zeros in Sigma and would get q != 0 with
k+d-1 >= m+1 zeros in Sigma. QED

So for every multiset t of m points in Sigma there is, up to a factor, exactly one q_t in H, q_t != 0, that vanishes on t, and
q_t has no other zeros in Sigma. Let t^ be a multiset of m-1 points of Sigma, W = {q in H: q = 0 on t^} (dimension 2),
q_1, q_2 a basis of W and w = q_1/q_2.

**Lemma 6.2.** w is a univalent meromorphic function in Sigma (injective as a map into the Riemann sphere, common zeros of q_1
and q_2 being removed).
Proof. For c in C the function q_1 - c q_2 in W is not 0; it has the zeros t^ and at most one more zero in Sigma. If w(z_1) = w(z_2) = c,
z_1 != z_2, then q_1 - c q_2 would have, besides t^, zeros at z_1 and at z_2 (at a point of t^ of multiplicity mu the function q_1-cq_2 has a zero of order >= mu+1 if
w = c there, because w - c = (q_1-cq_2)/q_2 and the order of q_2 is >= mu; if q_2 has order > mu there, w has a pole there, exchange q_1 and q_2). So
it would have m+1 zeros. The same for the value infinity. QED

For x, x*, s in Sigma, pairwise different, put

  Y(x) = Y(x; x*, s) := w'(s) [ 1/(w(x)-w(s)) - 1/(w(x*)-w(s)) ].                           (6.1)

Y does not change if w is replaced by (aw+b)/(cw+d), so it depends only on t^ (and x, x*, s). If q^{(s)} in W denotes the
function with the additional zero s, then q^{(s)} = const(s) q_2 (w - w(s)) (choose the basis such that w(s), w(x), w(x*) are finite; s may be a
point of t^), hence q^{(s)}(x)/q^{(s)}(x*) = (q_2(x)/q_2(x*)) (w(x)-w(s))/(w(x*)-w(s)) and

  d/ds log| q^{(s)}(x)/q^{(s)}(x*) | = -Re Y(x; x*, s)   for real s.                                  (6.2)

**Goluzin's inequality.** Let f be holomorphic and univalent in the unit disc D, F(z,zeta) = log[(f(z)-f(zeta))/(z-zeta)]
(F(z,z) = log f'(z); holomorphic in D x D). For a, b, c, d in D

  |F(a,c) - F(a,d) - F(b,c) + F(b,d)| <= ( n(a,b) n(c,d) )^{1/2},   n(a,b) = -log(1 - rho(a,b)^2),        (6.3)
  rho(a,b) = |a-b|/|1-conj(a)b|.

(Pommerenke, *Univalent functions*, Section 3.1; Duren, *Univalent functions*, Section 4.3. Derivation: let f(0) = 0, f'(0) = 1, g(1/z) = 1/f(z),
and let gamma_{pq} be the Grunsky coefficients of g. Then F(z,zeta) = log(f(z)/z) + log(f(zeta)/zeta) - sum_{p,q>=1} gamma_{pq}z^p zeta^q. So the left side is
|sum gamma_{pq} x_p y_q|, x_p = a^p-b^p, y_q = c^q-d^q. The Grunsky inequalities |sum gamma_{pq}x_px_q| <= sum |x_p|^2/p say that the symmetric matrix
(sqrt(pq) gamma_{pq}) has norm <= 1 (Takagi's factorisation), so the left side is <= (sum|x_p|^2/p)^{1/2}(sum|y_q|^2/q)^{1/2}, and
sum_p |a^p-b^p|^2/p = -log(1-|a|^2) - log(1-|b|^2) + 2 Re log(1-a conj b) = n(a,b).)

**Lemma 6.3 (sign of Re Y).** Let hL <= 2.19 and let all points of t^ lie in Sigma. Then for real points of [0,L]:
(a) Re Y(x; x*, s) > 0 if x* < s < x;   (b) Re Y(x; x*, s) < 0 if x* < x < s.

Proof. psi(z) = tan( pi(z-L/2)/(2l) ) maps Sigma conformally onto D, and it is real and increasing on Sigma n R. f_0 = w o psi^{-1} is
univalent and meromorphic in D; it omits some value v of the sphere, and after a Moebius transformation (which does not change Y) f_0 is holomorphic. Put
Y_0 = psi'(s)[1/(psi(x)-psi(s)) - 1/(psi(x*)-psi(s))]. This is real; it is > 0 in case (a) and < 0 in case (b), because psi increases. By (6.1)
Y/Y_0 = w'(s)(w(x*)-w(x))/((w(x)-w(s))(w(x*)-w(s))) : (the same with psi) = exp( F(s,s) - F(s,x) - F(x*,s) + F(x*,x) ), where F belongs to f_0 and the points
are to be read as psi(s), psi(x), psi(x*). By (6.3) with a = c = psi(s), b = psi(x*), d = psi(x)
|log(Y/Y_0)| <= ( n(s,x*) n(s,x) )^{1/2}. For real points with u_j = pi(x_j-L/2)/(2l) in [-alpha,alpha], alpha = pi L/(4l) = hL/4,
1 - rho^2 = (1-tan^2 u_1)(1-tan^2 u_2)/(1-tan u_1 tan u_2)^2 = cos 2u_1 cos 2u_2/cos^2(u_1+u_2) >= cos^2(2 alpha).
So |arg(Y/Y_0)| <= -2 log cos(hL/2) <= -2 log cos(1.095) = 1.5616 < pi/2, and Re Y has the sign of Y_0. QED

## 7. Closing the gaps of E

Let F in (0,L] be a finite union of disjoint closed intervals of positive length, a = min F, b = max F. Put

  N(F) := max{ |q_t(x)| / sup_F|q_t| : x in [0,a], t a multiset of m points of [a,b] }.                    (7.1)

The maximum exists: q_t, normalised by the norm of its coefficient vector, depends continuously on t (Lemma 6.1; with divided differences at
multiple points), up to a unimodular factor, and sup_F|q_t| > 0.

**Proposition 7.1.** Let hL <= 2.19, and let F have a gap (b_1,c_1), b_1 < c_1, F_- = F n [a,b_1], F_+ = F n [c_1,b] (both not empty), g = c_1 - b_1.
For 0 <= tau <= g let F(tau) = (F_- + tau) u F_+. If N(F) > 1, then N(F(g)) >= N(F).

Proof. tau -> N(F(tau)) is continuous on [0,g] (for tau -> g the two intervals at the gap touch; sup over F(tau) is continuous in tau, uniformly for normalised q).
We show: if tau < g and N(F(tau)) > 1, then

  liminf_{sigma -> 0+} [ log N(F(tau+sigma)) - log N(F(tau)) ]/sigma >= 0.                             (7.2)

This gives the claim (a continuous function with this property stays >= its initial value > 1). It is enough to take tau = 0.

Let (x*, t) be a maximal pair for F, q = q_t. Since N(F) > 1 and a is in F, we have x* < a and q(x*) != 0. All pairs (x,t), x in [0,a], are admitted, so |q| has on [0,a]
its maximum at x*. Hence

  Re (q'/q)(x*) <= 0      (= 0 if x* > 0).                                                       (7.3)

Let G_- = {k: t_k <= b_1}, G_+ = {k: t_k > b_1} (zeros in the gap belong to G_+). For small sigma >= 0 let t_k(sigma) = t_k + sigma for k in G_-, t_k(sigma) = t_k for
k in G_+, q_sigma = q_{t(sigma)}, and for x in F let x_sigma = x + sigma if x in F_-, x_sigma = x if x in F_+. So F(sigma) = {x_sigma: x in F}, t(sigma) lies in
[a+sigma,b], and x* in [0,a] is an admitted point for F(sigma). Therefore

  log N(F(sigma)) >= - max_{x in F} log| q_sigma(x_sigma)/q_sigma(x*) |.                                (7.4)

Let A = {x in F: |q(x)| = sup_F|q|}. By Danskin's theorem the right derivative at sigma = 0 of the maximum in (7.4) is max_{x in A} D(x),
D(x) = d/dsigma log|q_sigma(x_sigma)/q_sigma(x*)| at sigma = 0 (this derivative is continuous in (x,sigma) where q_sigma(x_sigma) != 0, on F_- and on F_+). At sigma = 0 the
right side of (7.4) is log N(F). So (7.2) follows from D(x) <= 0 for x in A.

For k = 1..m let Y_k(x) = Y(x; x*, t_k), formed with t^ = t without t_k (one copy). By (6.2) the derivative of log|q_t(x)/q_t(x*)| with respect to t_k is -Re Y_k(x)
(for multiple zeros: the derivative in the direction where the zeros of a group move with speed 1 is the sum of these numbers, because q_t(x)/q_t(x*) is a symmetric smooth function of t).

*Case x in F_+.* D(x) = - sum_{k in G_-} Re Y_k(x). For k in G_-: x* < a <= t_k <= b_1 < c_1 <= x, so Re Y_k(x) > 0 by Lemma 6.3(a). So D(x) <= 0.

*Case x in F_-.* D(x) = Re(q'/q)(x) - sum_{k in G_-} Re Y_k(x). H is invariant under translations, so |q_t(x)/q_t(x*)| does not change if x, x* and all t_k are moved by the
same amount; differentiation gives Re(q'/q)(x) - Re(q'/q)(x*) - sum_{k=1}^m Re Y_k(x) = 0. Hence

  D(x) = Re(q'/q)(x*) + sum_{k in G_+} Re Y_k(x).

For k in G_+: x* < a <= x <= b_1 < t_k, so Re Y_k(x) < 0 by Lemma 6.3(b). With (7.3), D(x) <= 0. QED

**Corollary 7.2.** Let hL <= 2.19 and let F in (0,L] be a finite union of disjoint closed intervals of positive length. Then for every q in H with m zeros in
[min F, max F] and every x in [0, min F]:  |q(x)| <= (49/60)^{1/2} (4L/|F|)^m sup_F|q|.

Proof. The number on the right side is at least (49/60)^{1/2} 4 > 1 (times sup_F|q|). So we may assume N(F) > 1 and have to bound N(F). Close the gaps one after the other
(Proposition 7.1); |F| and max F = b do not change, and N does not decrease. At the end F is replaced by J = [b-|F|,b], so N(F) <= N(J). By the exact interval theorem
(`turan-exact-l2/constructor_A.md`, (1.2)) for the intervals J in [x,b], x in [0,b-|F|], |q(x)| <= (49/60)^{1/2} (4(b-x)/|F|)^m sup_J|q|, and b-x <= L. QED

(The step from (7.2) to the claim of Proposition 7.1 in detail: let phi(tau) = log N(F(tau)), phi(0) > 0, eps > 0 small, and suppose phi(tau)+eps tau < phi(0) for some tau.
Let tau_1 be the largest number such that phi(tau)+eps tau >= phi(0) on [0,tau_1]. Then phi(tau_1) = phi(0) - eps tau_1 > 0, and by (7.2) phi(tau)+eps tau > phi(0)
directly to the right of tau_1, a contradiction. Let eps -> 0.)

## 8. Theorems G, S and F

**Theorem G.** Let n >= 2, let lambda_1 < ... < lambda_n be real numbers with lambda_{j+1} - lambda_j <= 2.19/|I| for all j, I a bounded interval, E in I measurable,
|E| > 0. Then for p(t) = sum c_j e^{i lambda_j t}:   sup_I|p| <= n (49/60)^{1/2} (4|I|/|E|)^{n-1} sup_E|p|.

Proof. m = n-1. By inner regularity we may assume that E is compact, and I is closed. Let |p(x_0)| = max_I|p|. One of the two parts of I to the left and to the right of x_0, say the
right one (otherwise use t -> -t), I_1 = [x_0, x_0+L], satisfies L > 0 and |E n I_1|/L >= |E|/|I|. We translate and write 0 for x_0, E for E n I_1. So E is a compact subset of [0,L],
hL <= 2.19, and we have to show |p(0)| <= n (49/60)^{1/2}(4L/|E|)^m sup_E|p|. This is clear if 0 is in E.
 *Fekete points.* V(T) = det(e^{i lambda_j T_k}), T = (T_0,...,T_m) in E^{m+1}. |V| has a maximum on E^{m+1}, and it is > 0 by Lemma 6.1 (E has more than m points). Let T be a maximal
point and l_k(x) = V(T with x in place of T_k)/V(T). Then l_k is in H, l_k(T_j) = delta_{jk}, |l_k| <= 1 on E, and p = sum_k p(T_k) l_k. So |p(0)| <= sup_E|p| sum_{k=0}^m |l_k(0)|.
 *Bound for l_k.* l_k has the m zeros T_j, j != k, in E. For small eta > 0 let F_eta = {x in [0,L]: dist(x,E) <= eta}. This is a finite union of closed intervals of positive length, 0 is not in
F_eta, T_j is in [min F_eta, max F_eta]. By Corollary 7.2 |l_k(0)| <= (49/60)^{1/2} (4L/|F_eta|)^m sup_{F_eta}|l_k|. For eta -> 0: |F_eta| -> |E| and sup_{F_eta}|l_k| -> sup_E|l_k| <= 1. QED

By continuity the theorem also holds for lists with repetitions (functions t^k e^{i lambda t}).

**Theorem S (symmetric lists).** Let the list be symmetric, lambda_j + lambda_{n+1-j} = c for all j, and lambda_{j+1} - lambda_j <= pi/|I|. Then for all measurable E in I
sup_I|p| <= (49/60)^{1/2} (4|I|/|E|)^{n-1} sup_E|p|  (n >= 2).

Proof. We may assume c = 0 and first h|I| < pi (if h|I| = pi, use E n I' for slightly smaller intervals I' with the same end point x_0, and pass to the limit). The functions of H that are real on R
form a real space R_H of dimension m+1, and for p in H and a constant gamma, Re(gamma p) restricted to R belongs to R_H, because the list is symmetric. As |Re(gamma p)| <= |p| on R, we may assume
that p is in R_H. Reduction to [0,L], 0 not in E, and to a finite union of intervals F as before; put N_R(F) = max{|q(x)|/sup_F|q| : q in R_H, q != 0, 0 <= x <= a}, a = min F, b = max F.
 (i) *If N_R(F) > 1, a maximal function q (at the point x*) has m zeros in (a,b).* Let sup_F|q| = 1, q(x*) > 0, x* < a, A = {x in F: |q(x)| = 1}. Suppose that q has only j < m sign changes on A. Then A splits
into j+1 consecutive groups of constant sign. Choose one point between neighbouring groups, one more point in (x*,a) if q > 0 on the first group, and further points in Sigma n (b,infinity), m points in all, and
let r in R_H be the function with these simple zeros and no others in Sigma, r(x*) > 0. Then r q < 0 on A. So for small eps > 0 |q + eps r| < 1 on F and (q + eps r)(x*) > q(x*), a contradiction. So q has at
least m zeros in (a,b), hence exactly m.
 (ii) *Signs.* For real t^ the basis q_1, q_2 of W can be taken in R_H, so w is real on [0,L]; it is injective there. Let x*, x, s be as in Lemma 6.3. After a real Moebius transformation
(which does not change Y) w is finite and strictly increasing on the smallest interval that contains x*, x, s, and w'(s) > 0. So (6.1) gives Y > 0 if x* < s < x and Y < 0 if x* < x < s: Lemma 6.3 holds for
all hL < pi, without Goluzin's inequality.
 (iii) Now the proof of Proposition 7.1 applies word for word to N_R (by (i) the maximal q is some q_t, t in [a,b]), and Corollary 7.2 follows for N_R(F). QED

**Theorem F (all lists).** Let lambda_1 < ... < lambda_n be real, I an interval, mu_j = lambda_{j+1} - lambda_j, K = sum_j ( ceil(mu_j|I|/2.19) - 1 ). Then for all measurable E in I, |E| > 0:
sup_I|p| <= (n+K)(4|I|/|E|)^{n-1+K} sup_E|p|,  and K <= (|I|/2.19) sum' mu_j, where the sum is over the gaps mu_j > 2.19/|I|.

Proof. Divide each gap into ceil(mu_j|I|/2.19) equal parts. The new list has n+K terms and gaps <= 2.19/|I|, and p belongs to its span. Theorem G. QED

**Corollary.** (T4) holds for all families of lists in which the total length of the gaps larger than 2.19/|I| is o(n/|I|); in particular for spread o(n/|I|).

## 9. Checks, and what is open

**Numerical checks (evidence only, not used in the proofs).**
* code_C/monotonicity_multiprecision.py: Proposition M (monotonicity of |q_s(x)/q_s(x*)|) in 73 000 random cases for each class, n <= 7: no violation for gaps up to 3.14/|I| and none
  for arbitrary lists with spread <= 2(n-1)/|I|; violations exist for spread 3(n-1)/|I| with two clusters. So 2.19 in Theorem G can probably be replaced by pi.
* code_C/goluzin_check.py: |log(Y/Y_0)| is at most 0.32 times the bound of Lemma 6.3 (28 000 cases).
* code_C/gap_closing_sanity_LP.py: N(E) <= N([b-|E|,b]) for symmetric lists, n <= 6, in all 1600 tests (also for gaps 4.5 and 6).
* code_C/gap_closing_two_clusters_L2.py: two clusters of frequencies (24 frequencies, 1:1 and 1:3) at distance s n/|I|, 0 <= s <= 9: the L^2 extremal value (1/2n)log K_E(x,x)
  increased in all 42 tests while the gap of E was closed. So closing gaps seems to work on the exponential scale for ALL lists.

**What is proved, what is not.**
* Proved: Theorems U, G, S, F, Lemma Z, Proposition M (= Lemma 6.3 with (6.2)), for every n and every measurable set.
* (T4) is proved for all lists whose gaps larger than 2.19/|I| have total length o(n/|I|). There is no condition on |E|/|I| and none on the spread.
* NOT proved: (T4) for lists in which the large gaps have total length comparable with n/|I|. The simplest open case: two clusters of about n/2 frequencies at the distance
  s n/|I| with s of order 1 (for small s constructor B's Theorem C applies; for large s the removal of frequencies gains, constructor B's Theorem E). In this case a sum with n-1 zeros in E has
  further zeros at a distance of about 1/s from them, the function w of Lemma 6.2 is no longer univalent near I, and Re Y_k(x) changes its sign on the scale 1/n. What is needed is the
  inequality D(x) <= 0 of Section 7 only on the exponential scale, that is: sum over k in G_- of Re Y_k(x) >= -o(n) at the points x of F where |q| is maximal.
* Global maximality ((S) of constructor A) is not used here.

**Steps an auditor should attack hardest.**
1. Corollary Z1 when some coefficients vanish (sum of r neighbouring gaps), and its use for all complex zeros in the strip (Lemma 6.1, 6.2).
2. Lemma 6.3: the bilinear form of Goluzin's inequality, the invariance of Y under Moebius maps, the bound 1-rho^2 >= cos^2(hL/2).
3. Proposition 7.1: (7.3) (the optimal base point x* may lie anywhere in [0,a]), zeros of q in the gap (group G_+), the use of the translation invariance in the case x in F_-,
   Danskin's theorem for the maximum over F.
4. Theorem G: reduction to the functions l_k with n-1 real zeros in E; only here the factor n appears.
