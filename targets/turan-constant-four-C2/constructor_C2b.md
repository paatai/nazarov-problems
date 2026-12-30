Curated by Paata Ivanisvili

# N129, all lists: second text of constructor C (additions to constructor_C.md)

Status, 30 December 2026: complete proofs, unaudited. **(T4) for ALL lists is NOT proved.** Main results: Section B (one removal step with the canonical measure costs less than log(4/delta) for ALL ratios), Section C (small gaps, same functional, constant 4 without loss),
Section E (the mixture theorem: every list whose blocks are well spread, or have small gaps, or are carried by few points; this contains lists with large gaps in positive proportion), Section F (room at a fixed ratio), Section G (Remez type inequality). What is open is said at the end of Section E.
In Section A the notation, (U), (Z), (T), Lemmas 2.1, 2.2, 3.1-3.3 and Section 4 refer to `constructor_C.md` (version 1, frozen).

## A. Sharper form of Theorem H: the constant 2^{1/delta}

**Theorem H+.** Let delta in (0,1] and b > (log 2)/delta. There is r = r(delta,b) > 0 such that: if I is a bounded interval, E in I measurable and |E n J| >= delta|J| for every interval J in I with |J| >= r|I|, then for all n and all p with n real frequencies
  sup_I|p| <= e^{b(n-1)} sup_E|p|.                                                                           (A.1)

**Corollary A1.** For every tau > 0 there is eps(tau) > 0 such that for all lists, all n, all measurable E in I with |E| >= (1-eps(tau))|I|:  sup_I|p| <= (2+tau)^{n-1} sup_E|p|.
**Corollary A2.** Let tau > 0. (T4) holds with the exact constant 4, without loss, for all lists and all n, if |E n J| >= (1/2+tau)|J| for all intervals J in I, |J| >= r(tau)|I|. More generally it holds if the lower density is delta in (1/4,1] at all scales >= r|I| and
|E|/|I| <= 4*2^{-1/delta} - tau. (2^{1/delta} < 4/delta for delta > 1/4.)

Proof of Theorem H+. The only change in Section 4: the constant C_0 came from the use of ONE scale after the stopping. We use M scales at once. For M >= 1, X > 0 put
  mu~_X = (1/M) int_{X e^{-M}}^X mu_Y dY/Y,    D~_X(q) = log|q(0)| - int log|q| dmu~_X  (mu_Y from (3.1), with the same r_0).
*(a) Few zeros.* For every eta > 0 there are M, r_0, eps such that D~_X(q) <= eta m' for all q of order m' >= 1 with q(0) not 0, S(q)X <= eps m'. Proof: scale X = 1 and use (3.3) for each mu_Y, e^{-M} <= Y <= 1, with the same disc |z| < rho. The part of W contributes <= 8m'b_rho/(rho-1). For a zero z_k, Lemma 3.2 in the
form log|z| - int log|t-z|dmu_Y <= k(z/Y) + C_2r_0 log(2/(delta r_0)) (this is what its proof gives, by scaling) shows that its bracket, averaged over Y, is at most
  (1/M) int_{e^{-M}}^1 k(z_k/Y) dY/Y + C_2r_0log(2/(delta r_0)) + log(1+1/rho) <= K_2/M + C_2r_0log(2/(delta r_0)) + log(1+1/rho),   K_2 = sup_{|w|=1} int_0^infty max(k(xw),0) dx/x.
K_2 is finite: k <= C_0 everywhere, k(z) <= C/|z| for |z| >= 2, and k(z) < 0 for |z| small (k(z) = log|z| + 1 + o(1)). By (Z) there are <= m'(1+eps rho/pi) zeros. Choose rho_0, then M, r_0, then eps.
*(b) Removal.* (4.2) becomes D~_X(p_j) - D~_X(p_{j+1}) <= (1/M) int_{Xe^{-M}}^X Psi(S_jY/m_j) dY/(delta Y). This is <= ((log 2)+eta)/delta if S_jXe^{-M} >= K m_j, and <= C_6 := Psi(eps e^{-M})/delta if S_jX > eps m_j.
*(c) Stopping and average* as in Section 4, with j(X) = first j with S_jX <= eps m_j: for all X in [X_0,1] (r := r_0X_0e^{-M}/2, so that all mu_Y are defined)
  mL <= D~_X(p) <= ((log 2)+eta)/delta * j(X) + eta m_{j(X)} + C_6 #{ j < m : eps < S_jX/m_j < K e^M }.
The mean over [X_0,1] with respect to dX/X of the last term is <= C_6 m (log(K/eps)+M)/log(1/X_0). With eta small and then X_0 small: L <= b. QED

*Remark A3 (small delta).* In (b) one can replace (log 2)/delta by constructor B's c(delta) (Proposition E1 of `turan-measurable-sharp-B/constructor_B3.md`, applied on each interval J_i of (3.1); needs S_jr_0Xe^{-M} >= K m_j), c(delta) < log(4/delta) for delta <= 1/2. So for every delta in (0,1] there is
theta(delta) < 1 with: lower density >= delta at all scales >= r(delta)|I| implies sup_I|p| <= (theta(delta) 4/delta)^{n-1} sup_E|p| for all lists. (Conditional on the check of constructor B's Proposition E1.)

*Remark A4 (only one point matters).* The proof uses E only near the point x_0 where |p| is maximal: it is enough that |E n J| >= delta|J| for the intervals J of length >= r_0 e^{-M} X in [x_0,x_0+X] (or on the other side), for X in a set of scales whose total length with respect to dX/X is large compared with C_6(log(K/eps)+M).

---

# Second part: one functional for large gaps, small gaps and clusters

Notation for Sections B-F. "Sum" = p(x) = sum_j P_j(x)e^{i mu_j x}, mu_j different real numbers, P_j polynomials, not 0. Its *exact list* contains mu_j with multiplicity 1+deg P_j; if it has m+1 elements, p has *order* m.
S = S(p) = max mu_j - min mu_j. H_Lambda (Lambda a list with repetitions) is the span of x^k e^{i lambda x}, k < multiplicity of lambda. [C] = `constructor_C.md` (version 1), [C1] = `../turan-measurable-all-ratios/constructor_C.md`,
[M] = `../turan-constant-four-M/constructor.md`, [BR] = `../turan-measurable-sharp/blind_reconstruction_A.md`, Section 1.

*The canonical measure* [BR]. Let E be a finite union of disjoint closed intervals of positive length in [0,1] (class Efin), delta = |E|, e = delta/2. There is a rational function G, real on R, G(H) in H (H the open upper half plane),
G(z) = z/e + O(1) at infinity, with |G| <= 1 on R exactly on E, and |{t in R: G(t) in A}| = e|A| for Borel sets A. The canonical measure w_E = 1_E dt/(pi e sqrt(1-G^2)) is a probability measure, and
  U_E(z) := int log|t-z| dw_E(t) >= log(delta/4) for all complex z.                                          (0.1)
For a sum p and a real point b with p(b) not 0 put  **D_E(p;b) := log|p(b)| - int log|p| dw_E.**  As w_E is a probability measure on E, |p(b)| <= e^{D_E(p;b)} sup_E|p|.
(For p = prod(x-t_k): D_E = sum(log|b-t_k| - U_E(t_k)) <= m log(4/delta) if all |b-t_k| <= 1, with equality possible: for polynomials the constant of this functional is exactly 4.)

## B. One removal step costs at most C_R(delta) < log(4/delta), for all ratios

Put  C_R(delta) := log 2 + (1+delta)arcosh(1/delta) - sqrt(1-delta^2),  0 < delta <= 1.
**(B.0)** C_R(delta) <= log(4/delta) - 0.23. (Let d = log(4/delta)-C_R = log(2/delta) - B(delta), B(delta) := (1+delta)arcosh(1/delta) - sqrt(1-delta^2) = int_1^{1/delta} (1-delta(x-1))dx/sqrt(x^2-1). B decreases, so on
[delta_1,delta_2] d >= log(2/delta_2) - B(delta_1); the grid of step 10^{-4} on [0.01,1] gives d >= 0.239 (`code_C2/CR.py`; the minimum is 0.2399 at delta = 0.668). For delta <= 0.01, arcosh(1/delta) <= log(2/delta) and
d >= sqrt(1-delta^2) - delta log(2/delta) > 0.9.)

**Proposition B.** For every eta > 0 there is K(eta) such that: let p be a sum of order m >= 1 with S >= K(eta)m, b real, p(b) not 0. For one of the two extreme frequencies lambda of p the sum p~ = p' - i lambda p (order m-1; its exact list is the one of p
without one copy of lambda) satisfies |p~(b)| >= (S/2)|p(b)| and, **for every E in Efin**,
  D_E(p;b) <= D_E(p~;b) + C_R(|E|) + eta.                                                                   (B.1)

(Constructor B's Proposition E1 is the same step for the Lebesgue mean over E; its constant c(delta) exceeds log(4/delta) for delta near 1, and the Lebesgue mean has the constant 2e, not 4, for polynomials.)

*Proof.* **Step 0.** It is enough to treat different frequencies (all P_j constant): in general take p_i -> p locally uniformly with exact lists of m+1 different numbers that converge to the exact list of p; one of the two choices of lambda occurs infinitely often; the integrals
converge, because int log|x-z|dw_E(x) is continuous in z.
Let F be the function of [C], Lemma 2.1: with O the outer part of p e^{-i lambda_min z} in H, F = O'/O - iS. O is analytic across R (p e^{-i lambda_min z} divided by the Blaschke product of its zeros in H), so F is meromorphic near the closed half plane, its only
singularities on R are simple poles at the real zeros of p, and
 (F1) Im F <= -S/2 in H;  (F2) |p'/p - i lambda| <= |F| on R for both extreme lambda;  (F3) |F(xi+iY)+iS| <= C_1m/Y for all real xi, Y > 0.
Choose the extreme lambda with |p'(b)/p(b) - i lambda| >= S/2. Then D_E(p;b) - D_E(p~;b) = int log|p~/p| dw_E - log|p~(b)/p(b)| <= int log|F|dw_E - log(S/2). So we have to show
  int log(|F|/S) dw_E <= B(delta) + eta    if S >= K(eta)m.                                                  (B.2)

**Step 1 (exact formula).** Let Q = log F in H with arg F in (-pi,0), Q_inf = log(-iS), A = Im(Q-Q_inf) = arg F + pi/2, |A| <= pi/2, and chi(z) = int dw_E(t)/(t-z), z in H. Then
  chi = -1/( e sqrt(G^2-1) )   (branch sqrt(G^2-1) ~ G at infinity; sqrt(G^2-1) is analytic and not 0 in H because G(H) is in H).
Indeed both sides are analytic in H and O(1/|z|) at infinity; on R \ E the right side is real, = -sgn(G)/(e sqrt(G^2-1)) (0 at the poles of G), and on E its imaginary part is 1/(e sqrt(1-G^2)) = pi dw_E/dt; so the
difference has real boundary values with integrable singularities, extends by reflection to an entire function and vanishes at infinity. Claim: there are X_j -> infinity with
  int log(|F|/S)dw_E = lim_j (1/pi) int_{[-X_j,X_j] \ E} sgn(G)A dt/( e sqrt(G^2-1) ).                                     (B.3)
Proof. Integrate (Q-Q_inf)chi over [-X,X] and the half circle C_X = {|z| = X} n H. On R, Q has logarithmic singularities at real zeros of p and chi singularities |t-t_0|^{-1/2} at the end points of E; the product is integrable and small indentations contribute
nothing. *Half circles.* |chi| <= 2/X on C_X (X >= 2). By (F3) |Q-Q_inf| <= 2C_1m/(S Im z) if the right side is <= 1. Let v = log(2|F|/S), a harmonic function >= 0 in H by (F1). For every positive harmonic function v in H, every interval J of length 1 and 0 < y <= 1
  int_J v(xi+iy)dxi <= C v(c_J+i), c_J the centre of J,                                                            (B.4)
by the Poisson representation. So int_J v(xi+iy)dxi <= C log(2+2C_1m/S) for all J and y <= 1, and for y >= 1 v <= log(2+2C_1m/S). As |Q-Q_inf| <= v+3, the mean over X in [X',2X'] of int_{C_X, Im z < theta X}|Q-Q_inf||chi||dz| is
<= C(p)theta. Let first X' -> infinity, then theta -> 0: liminf_X int_{C_X}|(Q-Q_inf)chi||dz| = 0. So int_{-X_j}^{X_j}(Q-Q_inf)chi dt -> 0. The imaginary part is int Re(Q-Q_inf)Im chi + int A Re chi; Im chi = pi w_E, Re chi = 0 on E. This is (B.3).

**Step 2 (far from [0,1]).** Let 0 < eps_1 <= 1/8, rho_0 := 4C_1m/S <= eps_1^2/8. For a suitable a in [eps_1,2eps_1]
  limsup_j | (1/pi)int_{-X_j}^{-a} sgn(G)A dt/(e sqrt(G^2-1)) | <= C eps_1^{-2} rho_0 log(1/rho_0),                                   (B.5)
and the same on [1+a',X_j] for a suitable a' in [eps_1,2eps_1]. Proof. On (-infinity,0) chi is real; the integral is (1/pi)|Im int_{-X_j}^{-a}(Q-Q_inf)chi dt|, and by Cauchy's theorem the path can be replaced by the ray z = -a+rho e^{3 pi i/4}, |z| <= X_j,
and a part of C_{X_j} (contribution -> 0). On the ray |chi| <= 1/|Re z| = 1/(a+rho/sqrt2), because w_E lives on [0,1]. For rho >= rho_0 (F3) gives |Q-Q_inf| <= rho_0/rho; for rho < rho_0, |Q-Q_inf| <= v+3. By (B.4) the mean over
a in [eps_1,2eps_1] of int_0^{rho_0} v(-a+rho e^{3 pi i/4})drho is <= C rho_0/eps_1; choose a (not a zero of p) where it is not larger than the mean. So the integral over the ray is <= C rho_0 eps_1^{-2} + int_{rho_0}^infinity (rho_0/rho)drho/(eps_1+rho/sqrt2). QED

**Step 3 (near [0,1]: |A| is majorised by the uniform law).** Let J = [-a,1+a'], |J| = 1+eps_J, eps_J <= 4eps_1, and varsigma := (C_1m/S)^{1/2} <= 1/16. Claim: for all c in [0,pi/2]
  int_J (|A|-c)_+ dt <= (1+eps'')|J| (2/pi) int_c^{pi/2}(theta-c)dtheta = (1+eps'')|J|(pi/2-c)^2/pi,   eps'' := C varsigma^{1/2}.                        (B.6)
Proof. -F has its values in the closed half plane Pi = {Im w >= S/2}, and A = arg(-F) - pi/2 (arg w in (0,pi) on Pi). Psi(theta) = (theta-c)_+ is convex and increasing on [0,pi/2], |arg w - pi/2| is subharmonic; so Psi(|arg w-pi/2|) is subharmonic and bounded in Pi and
not larger than the harmonic function h with the same boundary values on Im w = S/2. h o (-F) is bounded and harmonic in H, continuous up to the points of R that are not zeros of p, and >= Psi(|A|) there. So for z = xi+iY
  int P_Y(xi-t)Psi(|A(t)|)dt <= h(-F(z)),   P_Y(x) = Y/(pi(x^2+Y^2)).
Take Y = varsigma. By (F3) |-F(z)-iS| <= varsigma S, and iS has the distance S/2 from the boundary of Pi; Harnack: h(-F(z)) <= (1+8 varsigma)h(iS). Seen from iS the point x+iS/2 of the boundary with x = (S/2)tan alpha has a uniformly distributed alpha in (-pi/2,pi/2), and
|arg(x+iS/2)-pi/2| = |alpha|; so h(iS) = (2/pi)int_0^{pi/2}Psi. Integrate over xi in J enlarged by sqrt(Y) on both sides; for t in J the kernel has mass >= 1-sqrt(Y) there. QED

Let |A|^* be the decreasing rearrangement of |A| on J and f(v) = (pi/2)(1-v/|J|). For v in [0,|J|], int_0^v|A|^* = min_c [cv + int_J(|A|-c)_+]; with c = f(v), (B.6) gives
  int_0^v |A|^* <= int_0^v f + eps'' pi v^2/(4|J|).                                                                  (B.7)
Let phi = (G^2-1)^{-1/2} on R \ E and O = J \ E, |O| = |J|-delta. As |{t: 1 < |G(t)| < 1+sigma}| = 2e sigma = delta sigma, the decreasing rearrangement of phi on O is <= phi*(v) := ((1+v/delta)^2-1)^{-1/2} <= delta/v. By Hardy and Littlewood, (B.7) and Abel summation
  (1/(pi e))int_O |A|phi dt <= (2/(pi delta))int_0^{|O|} [ f(v) + eps'' pi v/(2|J|) ] phi*(v)dv <= int_1^{|J|/delta} (1 - (delta/|J|)(x-1)) dx/sqrt(x^2-1) + 2eps''       (x = 1+v/delta).
The last integral is B(delta/|J|). And B(delta/|J|) - B(delta) <= [arcosh(|J|/delta) - arcosh(1/delta)] + (delta-delta/|J|)int_1^{1/delta}(x-1)dx/sqrt(x^2-1) <= arcosh(1+eps_J) + eps_J <= 4 sqrt(eps_1) + 4eps_1,
because arcosh((1+eps_J)x) - arcosh(x) decreases in x >= 1.

**Step 4 (end).** By (B.3), (B.5) (twice) and Step 3: int log(|F|/S)dw_E <= B(delta) + 8 sqrt(eps_1) + 2C(C_1m/S)^{1/4} + C eps_1^{-2}rho_0 log(1/rho_0), rho_0 = 4C_1m/S. Choose eps_1 with 8 sqrt(eps_1) <= eta/2 and then K(eta) large. This is (B.2);
K(eta) depends on eta only. QED

*Remarks.* (1) The bound is uniform over all E, also sets adapted to p at the scale of the zeros. For p = (e^{iht}-1)^m and E a neighbourhood of its zeros of relative density delta the step costs log(2/sin(pi delta/2)); C_R is larger, but the difference to log(4/delta) stays >= 0.23.
(2) Numerical test with adapted sets E: `code_C2/CR.py`.

## C. Small gaps: the constant 4 for the canonical mean, without loss

**Theorem C.** Let Lambda have n = m+1 >= 2 elements (repetitions allowed) and all gaps <= 0.65. Then for all E in Efin and all p in H_Lambda with p(0) not 0:  D_E(p;0) <= m log(4/|E|).
**Corollary C'.** If all gaps are <= 0.65/|I|, then sup_I|p| <= (4|I|/|E|)^{n-1} sup_E|p| for all measurable E in I, |E| > 0. (Theorem G of [C1] has 2.19 and an additional factor n.)

Tools from [C1], Section 6 (h = largest gap, points in an interval of length L, hL < pi, Sigma a vertical strip of width pi/h with the same centre): every q in H_Lambda, q not 0, has at most m zeros in Sigma; for m points t of Sigma there is one q_t in H_Lambda (up to a factor) that
vanishes on t; for given m-1 zeros t^ the quotient w of a basis of the remaining two dimensional space is univalent in Sigma, and with Y(x;x*,s) = w'(s)[1/(w(x)-w(s)) - 1/(w(x*)-w(s))]
 (C.1) d/ds log|q^{(s)}(x)/q^{(s)}(x*)| = -Re Y(x;x*,s);  (C.2) (q'/q)(x) - (q'/q)(x*) = sum_k Y(x;x*,t_k) for q = q_t (translation invariance);
 (C.3) Y = Y_0 e^{kappa}, Y_0 the same expression for psi(z) = tan(h(z-c)/2), c the centre of Sigma, |kappa| <= (n(s,x*)n(s,x))^{1/2}, n(x,y) = log( cos^2(u_x+u_y)/(cos 2u_x cos 2u_y) ), u_x = h(x-c)/2 (Goluzin's inequality).
For |kappa| <= 1: Re e^kappa >= e^{-|kappa|} (on |z| = r <= 1: e^x cos y >= e^x(1-(r^2-x^2)/2), which increases in x).

**Lemma C1 (moving a zero).** Let I = [0,1], h <= 1.39, x in (0,1], and let t^ be m-1 points of (0,1]. Then s -> log|q^{(s)}(x)/q^{(s)}(0)| - log|x-s| does not increase on (0,1].
Proof. By (C.1) we need Re Y(x;0,s) >= 1/(x-s) for s not x (at s = x the function is smooth). Put H = h/2 <= 0.695; then cot H >= H/cos^2H, because cos^3H >= H sin H on [0,0.695] (one side decreases, the other increases; at 0.695: 0.4530 >= 0.4451).
Here c = 1/2, Y_0 = (h/2)[cot(h(x-s)/2) + cot(hs/2)]. Let N(y) = log( cos^2(H-y)/(cos H cos(H-2y)) ); N(0) = 0, N'(y) = 2sin y/(cos(H-y)cos(H-2y)) <= 2y/cos^2H, so N(y) <= y^2/cos^2H on [0,H]. With alpha = hs/2: u_s+u_0 = alpha-H, n(s,0) = N(alpha).
For x, s with difference 2beta/h: n(s,x) = -log(1-sin^2(beta)/cos^2(u_s+u_x)) and |u_s+u_x| <= H-beta, so n(s,x) <= N(beta). Hence |kappa| <= alpha beta/cos^2H <= 0.83.
*s < x:* beta = h(x-s)/2, alpha+beta <= H. beta(cot alpha+cot beta) = (beta/sin beta)sin(alpha+beta)/sin alpha >= exp(int_0^beta cot(alpha+v)dv) >= e^{beta cot H} >= e^{alpha beta/cos^2H} >= e^{|kappa|}. So Re Y >= Y_0e^{-|kappa|} >= (h/2)/beta = 1/(x-s).
*s > x:* beta = h(s-x)/2 < alpha <= H, Y_0 = -(h/2)(cot beta-cot alpha). M(beta) = log[beta(cot beta-cot alpha)] + alpha beta/cos^2H has M(0) = 0 and M' = (1/beta-cot beta) - cot(alpha-beta) + alpha/cos^2H <= 0.36beta - cot alpha - beta/sin^2(alpha) + alpha/cos^2H <= 0,
since 1/beta-cot beta <= 0.36beta on (0,0.7], cot is convex and cot alpha - alpha/cos^2H >= cot H - H/cos^2H >= 0. So |Y| <= |Y_0|e^{|kappa|} <= (h/2)/beta = 1/(s-x), Re Y >= 1/(x-s). QED

For a list Lambda = (lambda_0..lambda_m) let phi^Lambda(r) = E exp(ir sum theta_j lambda_j), theta uniformly distributed on the simplex {theta_j >= 0, sum theta_j = 1}, and q_0^Lambda(z) = sum of the residues of e^{i zeta z}/prod(zeta-lambda_j) = (iz)^m phi^Lambda(z)/m!
(Hermite-Genocchi). q_0^Lambda is in H_Lambda and has a zero of order m at 0; |phi^Lambda(-r)| = |phi^Lambda(r)| for real r. For a number lambda, Lambda+lambda is the list with lambda added once more. Then (D = d/dz)
 (C.4) (D-i lambda)q_0^{Lambda+lambda} = i q_0^Lambda, so phi^Lambda(r)/phi^{Lambda+lambda}(r) = (r/M)[ (q'/q)(r) - i lambda ], q = q_0^{Lambda+lambda}, M = m+1;
 (C.5) d phi^Lambda/d lambda_j = ir E[theta_j e^{ir...}] = (ir/(m+1)) phi^{Lambda+lambda_j},   sum_j phi^{Lambda+lambda_j} = (m+1)phi^Lambda
(weighting the uniform law with theta_j gives the Dirichlet law in which lambda_j counts twice; E theta_j = 1/(m+1)).

**Lemma C2.** Let all gaps be <= h = 0.65, m >= 1. Then |phi^Lambda(r)| does not increase on (0,1].
Proof. *(a) One added knot.* Let Lambda' be a list with M+1 elements, gaps <= h, M >= 1, q = q_0^{Lambda'}, lambda in conv Lambda', 0 < r <= 1, z = (r/M)[(q'/q)(r)-i lambda]. Claim: |arg z| < pi/4. We use the strip Sigma with centre 0 (it contains [-1,1], 2h < pi), psi = tan(hz/2).
*Real part.* |q(-x)| = |q(x)| on R, so Re(q'/q)(-r) = -Re(q'/q)(r) and (C.2) with x = r, x* = -r, all zeros at 0, gives Re(q'/q)(r) = (M/2)Re Y. With u = hr/2: Y_0 = h cot u, |kappa| <= n(0,r) = log(cos^2u/cos 2u) < 1. So
Re(q'/q)(r) >= (M/2)h cot u cos 2u/cos^2u = Mh cot(hr), Re z >= hr cot(hr).
*Imaginary part.* q'/q = M/x + L(x), L = (log phi^{Lambda'})' analytic in Sigma, L(0) = i(mean of Lambda'). Differentiate (C.2) in x: L'(x) = M[ 1/x^2 - w'(0)w'(x)/(w(x)-w(0))^2 ]. Goluzin's inequality in its differentiated form, |f'(a)f'(b)/(f(a)-f(b))^2 - (a-b)^{-2}|
<= ((1-|a|^2)(1-|b|^2))^{-1} for univalent f in the unit disc, transplanted by psi, gives for real x in (0,1], u = hx/2 <= 0.325:
|L'(x)| <= M(h^2/4)[ (1/sin^2u - 1/u^2) + 1/cos 2u ] <= M(h^2/4)(0.35+1.26) <= 0.41Mh^2. So |Im(q'/q)(r) - mean| <= 0.41Mh^2, |mean-lambda| <= Mh, |Im z| <= hr(1+0.41h), and
|tan arg z| <= (1+0.41h)tan h < 0.97 < 1.
*(b)* By (C.4) with Lambda' = Lambda+lambda and Lambda' = Lambda+lambda+lambda: phi^Lambda/phi^{Lambda+lambda+lambda}(r) is a product of two such numbers z, so Re( phi^{Lambda+lambda+lambda}(r)/phi^Lambda(r) ) > 0 for lambda in conv Lambda.
*(c)* J(lambda) := Im( phi^{Lambda+lambda}(r)/phi^Lambda(r) ) has by (C.5) (for the list Lambda+lambda) the derivative (r/(m+2))Re( phi^{Lambda+lambda+lambda}/phi^Lambda ) > 0 on conv Lambda. By (C.5) sum_jJ(lambda_j) = Im(m+1) = 0. So with the mean c of Lambda
sum_j lambda_jJ(lambda_j) = sum_j(lambda_j-c)(J(lambda_j)-J(c)) >= 0. As phi^{s Lambda}(r) = phi^Lambda(sr), r d/dr log|phi^Lambda(r)| = sum_j lambda_j d/dlambda_j log|phi^Lambda(r)| = -(r/(m+1)) sum_j lambda_jJ(lambda_j) <= 0. QED

**Lemma C3 (pointwise comparison).** Let all gaps be <= 0.65, let q in H_Lambda have the m zeros t_1..t_m in (0,1]. Then |q(x)| >= |q(0)| prod_k|x-t_k| for all x in [0,1].
Proof. For x = 0 clear; let x in (0,1], x not in {t_k}. By Lemma C1 log|q(x)/q(0)| - sum log|x-t_k| does not increase if the zeros are moved to 1, one after the other. At the end q(z) = const q_0^Lambda(z-1) and the
expression is log|phi(1-x)/phi(1)| >= 0 (Lemma C2) for x < 1; for x = 1 the claim follows by continuity in x. QED

**Lemma C4 (zeros of a maximiser; any list).** Let Lambda have m+1 elements, E in Efin. The maximum of D_E(q;b) over q in H_Lambda, q(b) not 0, exists and is attained by some q with at least m zeros in E (with multiplicity).
Proof. On the unit sphere of the coefficient space int log|q|dw_E is continuous and D_E -> -infinity for q(b) -> 0; so the maximum exists. Let q be a maximiser with the largest number r of zeros in E, and suppose r < m. The functions that vanish at these zeros form a space of
dimension >= 2; let q~ be in it, not proportional to q, and g the product of the factors (x-t) of these r zeros. K = {-q(x)/q~(x) : x in E} (after division by g) is an infinite compact subset of the sphere, 0 not in K. Let U be the component of the complement of
K that contains 0. epsilon -> D_E(q+epsilon q~;b) is harmonic in U except for the value -infinity at epsilon_0 = -q(b)/q~(b) (at epsilon = infinity it means D_E(q~;b)), so it is subharmonic with a maximum at 0, hence constant in U, and epsilon_0 is not in U.
The boundary of U is contained in K and is not only {epsilon_0}. Take epsilon_1 not epsilon_0 in it. By continuity q+epsilon_1q~ (or q~) is a maximiser, and it has r+1 zeros in E. Contradiction. QED

*Proof of Theorem C.* By Lemma C4 we may assume that p has at least m zeros in E; as p has at most m zeros in a strip of width pi/h > 1 around [0,1], it has exactly m zeros t_k there, all in E, different from 0. By Lemma C3 and (0.1)
D_E(p;0) = -int log|p(x)/p(0)|dw_E(x) <= - sum_k int log|x-t_k|dw_E(x) = - sum_kU_E(t_k) <= m log(4/|E|). QED

*Proof of Corollary C'.* I closed, |p(x_0)| = max_I|p|. For one of the two parts I_+ of I on the two sides of x_0, |E n I_+|/|I_+| >= |E|/|I|. An affine map (and t -> -t) gives I_+ = [0,1], x_0 = 0; the gaps are <= 0.65 again. Let M > sup_{E n I_+}|p| and 0 < tau < |E n I_+|.
The open set {|p| < M} contains a compact part of E n I_+ of measure > |E n I_+|-tau, hence a set E_1 in Efin with |E_1| > |E n I_+|-tau. So |p(0)| <= e^{D_{E_1}(p;0)}M <= (4/|E_1|)^mM. Let tau -> 0, M -> sup. QED

*Remark.* Lemma C1 holds for gaps <= 1.39/|I|. Only Lemma C2 needs 0.65; numerically |phi| decreases on (0,1] for all lists with gaps <= 4, and Lemma C3 holds for gaps <= 4.5 (`code_C2/phidec.py`, `Rtest.py`).

## D. Few different frequencies and atomic lists in the canonical mean

E in Efin, delta = |E|, b in [0,1]. C, C_2, ... absolute constants.

**Lemma D0 (crude bound).** For every sum q of order m >= 0:  int log|q|dw_E >= log sup_{[0,1]}|q| - m log(C_2/delta).
Proof. By Nazarov's lemma A_tau = {x in E: |q| <= e^{-tau m}sup|q|} has |A_tau| <= 316e^{-tau}. The density of w_E has under Lebesgue measure on E the distribution of the arcsine density of an interval of length delta (because |G^{-1}(A)| = e|A|),
so w_E(A) <= (4/pi)(|A|/delta)^{1/2} for A in E. Hence the mean of (log sup|q|-log|q|)/m is <= int_0^infinity min(1,(4/pi)(316/delta)^{1/2}e^{-tau/2})dtau = log(C_2/delta). QED

**Lemma D1.** Let q be a sum with k different frequencies, nu terms, spread S (order nu-1), q(b) not 0, 0 < rho <= 1/4. Then
  D_E(q;b) <= (nu-k)log(4/delta) + (k-1)log( e(S+4nu)/((k-1)rho) ) + C(S+nu)(rho/delta)^{1/2}        (the last two terms are absent for k = 1).
Proof. *A remark:* for every complex t:  int log^+( |b-t|/|a-t| )dw_E(a) <= log(4/delta).  (D.1)
By [M], Lemma 6.2 (reduction), max(1,|b-t|/|a-t|) <= max(1,|b-t'|/|a-t'|) with t' the point of [0,1] nearest to Re t, and this is <= 1/|a-t'|, since |b-t'|, |a-t'| <= 1. So the integral is <= -U_E(t') <= log(4/delta) by (0.1).
k = 1: q = e^{i mu x}times a polynomial with nu-1 zeros; (D.1). k >= 2: let p = e^{-icx}q as in [M], Proposition P. For almost all a in E
  log|q(b)| <= log max_{|z-a|<=rho}|p(z)| + (k-1)log( e(S+4nu)/((k-1)rho) ) + sum_{s<=nu-k} log^+( |b-t_s|/|a-t_s| ),
and by [M], proof of Lemma 6.1, log max_{|z-a|<=rho}|p(z)| <= log|q(a)| + sum_{j<=Z}log(1+rho/|a-Re w_j|) + C(S+nu)rho with Z <= 5S+13nu. Integrate over w_E. By the bound for w_E in the proof of D0 (density rearrangement <= (2/pi)(v delta)^{-1/2})
int log(1+rho/|a-x|)dw_E(a) <= (2/pi)delta^{-1/2}int_0^infinity v^{-1/2}log(1+2rho/v)dv = C(rho/delta)^{1/2}. Use (D.1). QED

**Lemma D2 (atomic lists).** For s_0 >= 1, delta_0, eps in (0,1) there is kappa_0 > 0, and for every q_0 in N there are kappa_1 > 0, n_1, such that: if a list Lambda of n >= n_1 numbers has spread <= s_0n and q_0 intervals of length <= kappa_1n contain all but at most
kappa_0n of its elements, then for E in Efin, |E| >= delta_0, b in [0,1], q in H_Lambda, q(b) not 0:  D_E(q;b) <= n( log(4/|E|) + eps ).
Proof. Let M = sup_{[0,1]}|q|, C_3 = log(C_2/delta_0). If |q(b)| <= e^{-C_3n}M, then D_E(q;b) <= 0 by D0. Let |q(b)| > e^{-C_3n}M. By [M], Section 9 (e = ceil(eps_1n), eps_1 = eps/(16 q_0 log(4/delta_0))) there is q' in H_{Lambda'}, Lambda' with n' <= n+q_0(eps_1n+1) elements, at most
kappa_0n+q_0 different ones, spread <= s_0n, and |q-q'| <= T_nM on [0,1], T_n <= exp(-n[eps_1log(3/kappa_1)-log 44-s_0-3] + log(2q_0(s_0+3)n)). For kappa_1 small and n large T_n <= e^{-C_4n}, C_4 >= C_3+1 to be chosen. Then |q'(b)| >= |q(b)|/2 and M/2 <= sup|q'| <= 2M.
Let B = {a in E: |q'(a)| < 2T_nM}. On E \ B |q| >= |q'|/2. By Nazarov's lemma for q' and the bound for w_E, w_E(B) <= C(C e^{-C_4/2}/delta_0)^{1/2}, and by the distribution estimate in D0 int_B(log M-log|q|)dw_E <= Cn w_E(B)log(C/(delta_0w_E(B))) <= eps n/8 for C_4 large;
int_B log|q'|dw_E <= w_E(B)log M. So int log|q|dw_E >= int log|q'|dw_E - log 2 - eps n/8 and D_E(q;b) <= D_E(q';b) + 2log 2 + eps n/8. Apply D1 to q' (k <= kappa_0n+q_0): D_E(q';b) <= n log(4/|E|) + eps n/8 + 2kappa_0n log( C(s_0+4)/(kappa_0rho) ) + C(s_0+2)n(rho/delta_0)^{1/2}
for large n. Choose rho, then kappa_0 (both depend on s_0, delta_0, eps only), then C_4, kappa_1, n_1. QED

## E. The mixture theorem

A *block* of a list lambda_1 <= ... <= lambda_n is a sublist B = (lambda_i,...,lambda_j) of consecutive elements; |B| = j-i+1, spread(B) = lambda_j-lambda_i.

**Theorem E.** Let delta_0, eps in (0,1). There are K >= 1, kappa_0 > 0 and numbers kappa_1(q) > 0 (q = 1,2,...), depending on delta_0 and eps only, and for every q_max there is n_0 such that the following holds for n >= n_0. Let I be a bounded interval and Lambda a list of n real numbers such that
every block B with |B| >= eps n has at least one of the properties
 (W) spread(B) >= K|B|/|I|   (well spread);      (G) all gaps in B are <= 0.65/|I|   (small gaps);
 (F) B has at most kappa_0n different elements;     (A) for some q <= q_max, q intervals of length <= kappa_1(q)n/|I| contain all but at most kappa_0n elements of B   (atomic).
Then for every measurable E in I with |E| >= delta_0|I| and every p in H_Lambda
  sup_I|p| <= e^{C_5 eps n} (4|I|/|E|)^{n-1} sup_E|p|,   C_5 absolute.                                                (E.1)
If, moreover, every block with more than (1-theta)n elements has property (W), then (E.1) holds with e^{C_5 eps n - theta n/10}.

*Proof.* **Side.** Let |p(x_0)| = max_I|p| (I closed), eps_2 = eps delta_0/2. If both parts of I on the two sides of x_0 have length >= eps_2|I|, let I_+ be one with |I_+|/|E n I_+| <= |I|/|E|. Otherwise let I_+ be the longer part; then |E n I_+| >= |E|-eps_2|I| and |I_+|/|E n I_+| <= e^{eps}|I|/|E|.
An affine map sends I_+ to [0,1] and x_0 to 0; the frequencies are multiplied by |I_+| in [eps_2|I|,|I|]. As in the proof of Corollary C' we take E_1 in Efin, |E_1| close to |E n I_+|/|I_+|, |p| < M on E_1, and have to bound D(p) := D_{E_1}(p;0). Put l = log(4/|E_1|).
With K := K_B/eps_2, K_B := K(0.1) from Proposition B, (W) becomes: spread(B) >= K_B|B|. The other properties are preserved ((A) with kappa_1(q)n, spread(B) <= K|B| if (W) fails).
**Removal.** p_0 = p; B_0 = the smallest block of Lambda that contains the exact list of p. Let p_j, B_j be given, the exact list of p_j in B_j with the two end elements of B_j. If |B_j| >= eps n and B_j has (W), Proposition B (b = 0, eta = 0.1) gives p_{j+1}, whose exact list is the one of p_j without
an end element of B_j; let B_{j+1} be the smallest block in B_j that contains it. So |B_{j+1}| <= |B_j|-1, p_{j+1}(0) is not 0, and by (B.0)  D(p_j) <= D(p_{j+1}) + l - 0.13. Stop at the first J with |B_J| < eps n or without (W). Then J+|B_J| <= n and
  D(p) <= J(l-0.13) + D(p_J).                                                                                     (E.2)
**The last block.** p_J is in H_{B_J}, of order <= |B_J|-1. (|E_1| >= delta_0/3; so D2 is used with delta_0/3 in place of delta_0.)
 If |B_J| < eps n: by D0 D(p_J) <= (|B_J|-1)log(C_2/|E_1|) <= (|B_J|-1)l + 7eps n.   If B_J has (G): D(p_J) <= (|B_J|-1)l by Theorem C.
 If B_J has (F), not (W): D1 with k <= kappa_0n, S <= Kn gives D(p_J) <= |B_J|l + kappa_0n log(C(K+4)/(kappa_0rho)) + C(K+1)n(rho/delta_0)^{1/2} <= |B_J|l + eps n, if first rho, then kappa_0 are small.
 If B_J has (A), not (W): D2 for the list B_J (n' = |B_J| >= eps n elements, spread <= Kn', intervals of length <= (kappa_1(q)/eps)n', at most (kappa_0/eps)n' exceptional elements) gives D(p_J) <= |B_J|(l+eps), if kappa_0, kappa_1(q) are chosen by D2 and n is large.
So D(p) <= (n-1)l + l + 8eps n - 0.13J <= (n-1)l + 9eps n - 0.13J for n >= n_0, and |p(0)| <= e^{D(p)}M. Let |E_1| -> |E n I_+|/|I_+|, M -> sup_E|p|; the factor e^{eps} above costs e^{eps n}. This is (E.1).
If all blocks with more than (1-theta)n elements have (W): either |B_0| <= (1-theta)n, then D(p) <= |B_0|l + 9 eps n <= (n-1)l - theta n log 4 + l + 9 eps n; or J >= theta n - 1. QED

**Corollary E1 (well spread lists, all ratios).** There are absolute constants K_1, eta_1, c_1 > 0: if every block B with |B| >= max(2, eta_1n) has spread(B) >= K_1|B|/|I|, then for ALL measurable E in I, |E| > 0, and p in H_Lambda:
  sup_I|p| <= e^{-c_1(n-1)} (4|I|/|E|)^{n-1} sup_E|p|.
(Constructor B's Theorem E has this for |E| <= |I|/2.) Proof. K_1 = K(0.1), eta_1 = 0.01. No choice of a side is needed (Proposition B holds for every b, and only D0 is used at the end). With l = log(4|I|/|E_1|): D(p) <= J(l-0.13) + m_J(l+7), m_J <= 0.01n, m_J = 0 if n < 100, J+m_J <= |B_0|-1,
and l >= log 4 pays for n-|B_0|. So D(p) <= (n-1)l - 0.13J + 7m_J <= (n-1)(l-0.04). QED

**Corollary E2 (limits).** Let Lambda_n be lists of n real numbers, I_n intervals, and for real c let sigma_{n,c} be the measure (1/n) sum_{lambda in Lambda_n} delta_{(lambda-c)|I_n|/n} on R. Suppose that for every sequence c_n all vague limits of subsequences of sigma_{n,c_n} are purely atomic
(total mass < 1 and the limit 0 are allowed). Then for every delta_0 > 0:  sup_{I_n}|p| <= e^{o(n)}(4|I_n|/|E|)^{n-1} sup_E|p|, uniformly for |E| >= delta_0|I_n|, p in H_{Lambda_n}.
Proof. Fix eps and take K, kappa_0, kappa_1(.) from Theorem E. We claim that for some q_max and all large n every block B of Lambda_n with |B| >= eps n has (W) or (A). If not, there are n_i -> infinity and blocks B_i of Lambda_{n_i}, |B_i| >= eps n_i, without (W) and without (A) for all q <= i. Let c_i = min B_i. The measures
(1/n_i) sum_{lambda in B_i} delta_{(lambda-c_i)|I|/n_i} live on [0,K] and have mass >= eps; let sigma be a weak limit. sigma is <= a vague limit of sigma_{n_i,c_i}, so it is purely atomic. Finitely many atoms, say q, carry all but kappa_0/2 of its mass; q open intervals of length kappa_1(q) around them contain for large i
all but kappa_0n_i elements of B_i: (A) with this q, a contradiction for i >= q. So (E.1) holds for large n with e^{C_5 eps n}; eps is arbitrary. QED

*Examples that are not covered by the earlier theorems (large gaps in positive proportion).* (1) n/2 frequencies in a cluster of diameter o(n/|I|) (or in o(n) different points, or in a progression with step <= 0.65/|I|) and n/2 simple frequencies with mutual distances >= K/|I| at a distance >= Kn/|I| from the cluster.
(2) Finitely many clusters of diameters o(n/|I|) at arbitrary mutual distances, bounded or not, together with a list that is well spread with the larger constant 2K/kappa_0 (then a block without (W) contains at most kappa_0n of its elements). (3) Well spread lists for |E| > |I|/2.
(4) If a proportion theta of the list is removed before the first block without (W) is reached, the constant is even exponentially smaller than 4 (last statement of Theorem E).

**What is still open** (for a fixed ratio delta_0 <= |E|/|I| <= 1 - c): lists that contain a block of positive proportion and bounded normalised spread, which is neither a small-gap block nor carried by o(n) points up to a small proportion. So a positive proportion of its frequencies has gaps comparable to 1/|I| or larger, but the density at the scale n/|I| is
continuous. Simplest open examples for |I| = 1 and, say, |E| = 1/2: pairs {5k, 5k+eps}, random lists of density 1/3, two progressions with step 1/2 at distance n (for |E| near |I| see Section F).

## F. The room at a fixed ratio: frequencies may be added

For 0 < delta < 1 put g(delta) = arcosh(2/delta-1) = log( (1+sqrt(1-delta))/(1-sqrt(1-delta)) ) (the exponential rate of Remez' inequality) and r(delta) = log(4/delta)/g(delta) > 1.
| delta | .3 | .5 | .6 | .7 | .8 | .9 | .95 | .99 |
|---|---|---|---|---|---|---|---|---|
| r(delta) | 1.070 | 1.180 | 1.272 | 1.417 | 1.672 | 2.278 | 3.160 | 6.958 |
| 2.19(r-1) | 0.15 | 0.39 | 0.60 | 0.91 | 1.47 | 2.80 | 4.73 | 13.0 |

**Theorem F.** Let lambda_1 <= ... <= lambda_n be real, mu_j their gaps, I a bounded interval, N = sum_j( ceil(mu_j|I|/2.19) - 1 )_+ (so N <= S|I|/2.19). Then for measurable E in I, delta = |E|/|I| in (0,1), and p in H_Lambda
  sup_I|p| <= (n+N)^2 e^{(n-1+N)g(delta)} sup_E|p|.
So (T4) holds, with the factor (n+N)^2, for every list with N <= (r(delta)-1)(n-1); in particular if the spread is <= 2.19(r(delta)-1)(n-1)/|I|. No condition on the structure of the list is needed.
Proof. Add N frequencies so that all gaps are <= 2.19/|I| ([C1], proof of Theorem F); so let N = 0. In [C1], proof of Theorem G and Corollary 7.2, |p(x_0)| <= n sup_E|p| N(J), where N(J) = max |q(x)|/sup_J|q| for q in H_Lambda and an interval J with |J| >= delta L that is contained in [x,x+L'], L' <= L, and has the right end x+L',
L the length of the side of x_0 on which E has density >= delta. By the exact interval theorem (`turan-exact-l2/constructor_A.md`, Theorem 1)
N(J)^2 <= |J| kappa_n = sum_{k<n}(2k+1)P_k(X)^2 <= n^2P_{n-1}(X)^2, X = (2L'-|J|)/|J| <= 2/delta-1, and P_{n-1}(cosh y) <= e^{(n-1)y}. QED

*Use.* For |E| near |I| only lists with a large normalised spread remain; for |E| <= |I|/2 the gain is small. Line M's Theorem M5 uses the same room for lists with at most kappa_* n different elements.

## G. Sets of almost full measure: a Remez inequality that uses only growth

**Theorem G.** There are absolute constants c, C > 0: if I is a bounded interval, E in I measurable, eps := |I \ E|/|I| <= c, then for all sums p with n real frequencies and spread S
  sup_I|p| <= n^4 exp( C(n-1) sqrt(eps) + C eps S|I| ) sup_E|p|.                                                      (G.1)
(sqrt(eps)(n-1) is the exponent of algebraic polynomials, eps S|I| the one of trigonometric polynomials.) So (T4) holds, even with e^{small (n-1)} in place of (4|I|/|E|)^{n-1}, for all lists with S|I \ E| <= c'(n-1), eps <= c'.

Proof. I = [0,1], frequencies in [-S/2,S/2], |p(x_0)| = max_I|p| = 1, sup_E|p| = e^{-L}. *A mean value inequality for all sums (complex zeros are harmless).* log|p| is subharmonic and log|p(x+iy)| <= S|y|/2 + (Poisson integral of log|p| on R)(x+i|y|).
Take the mean over the circle |z-x_0| = r: with k_r(y) = (1/(pi^2|y|))log| (|y|+r)/(|y|-r) |, a probability density on R,
  log|p(x_0)| <= int_R log|p(x)| k_r(x-x_0)dx + Sr/pi   for all r > 0.                                                  (G.2)
(The mean of the Poisson kernels: (1/pi^2)int_0^pi r sin t dt/(y^2+r^2-2yr cos t) = k_r(y).) On E log|p| <= -L, on I \ E log|p| <= 0, and outside of I the exact interval theorem gives log|p(x)| <= log n + (n-1)arcosh(1+2dist(x,I)) <= log n + 2(n-1)|x-x_0|^{1/2}.
int |y|^{1/2}k_r(y)dy = C r^{1/2}. Let r = A eps <= 1/16. On one side of x_0 I has length >= 1/2, so int_I k_r(x-x_0)dx >= 1/2 - Cr, and a set of measure eps has k_r-mass <= C(eps/r)(1+log(r/eps)) = C(1+log A)/A. For A large (absolute) and c small int_E k_r(x-x_0)dx >= 0.3.
So 0 <= -0.3L + log n + C(n-1)(A eps)^{1/2} + SA eps/pi. QED

## H. Tools for the remaining case, numerical experiments

**Lemma H (near-optimal triples; proved).** Fix m >= 1, A > 0 and put, for sums p of order m, E in [b,e], |E| > 0, R(p;E,b,e) = log|p(b)| - (m/A)log( (1/|E|)int_E|p|^{A/m} ) - m log((e-b)/|E|), M = sup R. If M > (m/A)log(1+A), then for every tau > 0 there is a triple with R >= M-tau and
 (a) b is not in the closure of E and Re(p'/p)(b) = -m/(e-b);  (b) with y = |p/p(b)|^{1/m}: int_{E'}y^A >= e^{-A tau/m}(|E'|/|E|)^{1+A} int_E y^A for all measurable E' in [b,e];
 (c) |p(x)| <= e^tau|p(b)|((e-x)/(e-b))^m for x <= inf E.
So the probability measure y^Adx/int_E y^A is majorised, up to tau, by the law (1+A)v^Adv on [0,1]: its entropy relative to dx/|E| is <= log(1+A) - A/(1+A) + o(1), whatever the set E is.
Proof. Take a triple with R >= M-tau/2; R/m > (1/A)log(1+A) for small tau. *Choice of E.* For given p, b, e and |E| = v the best E is a sublevel set {x in [b,e]: y^A <= T(v)}, and R as a function of v is critical where T = (1+A)(mean of y^A over E) = (1+A)(v/(e-b))^A e^{-AR/m}
< (v/(e-b))^A <= 1 = y(b)^A. At v = e-b we have T >= y(b)^A = 1; so the maximum over v is not there. It is attained at a critical v, or it is approached for v -> 0; the latter happens only if p has a zero of order m in [b,e], and then T/(mean) -> 1+A. In both cases we get E with R not smaller (up to tau/4), closed, and
T < (|E|/(e-b))^A <= ((e-inf E)/(e-b))^A. So b is not in E. *Choice of b.* For fixed p, E, e the function log|p(b')|-m log(e-b') on (-infinity,inf E] tends to -infinity at -infinity, and at b' = inf E it is smaller than at b because y(inf E)^A <= T. So its maximum is attained at an inner critical point; use it as b
(the ratio y(inf E) becomes smaller, so b is still not in E). This is (a). (b) and (c) are the inequality R <= M for (p;E',b,e) and (p;E,x,e). QED

*How H is meant to be used.* If the constant were larger than 4 for some ratio, a near-optimal triple would satisfy (a)-(c), and every removal of an extreme frequency would have to cost at least M/m + log((e-b)/|E|). With B = |lambda/m - Im(p'/(mp))(b)| >= S/(2m), F = p'/(mp), rho = m-normalised -Re F(b) = 1/(e-b), a removal costs
less than that if and only if (m -> infinity)   int_E y^A log[ y|F - i lambda/m| / (rho^2+B^2)^{1/2} ]dx < 0.   By Jensen this holds for all spreads if y is nearly constant on E; the difficulty is the correlation between y and |F| near the end points of E.

*Numerical results (evidence only; `code_C2/`).* (1) `lpg2.py`: sup norm, one interval E: the growth bound (c), its mirror image and subharmonicity alone (no zero count, complex zeros allowed) contradict M >= m log 4 if S(e-b)/m <= .12, .5, 1.3, 2, 3.2, 5.9, 14, 30 for |E|/(e-b) = .1, .3, .5, .6, .7, .8, .9, .95.
(2) `joint.py`: together with one removal step the relaxed problem (real zeros, one interval) has no solution for |E|/(e-b) >= .3 (margins .16 at .5 and .7); below .3 the relaxed problem touches log 4 at spread 0.
(3) `crit2.py`: for the canonical measure the same relaxed problem exceeds log(4/delta) by .004, .008, .016, .028, .056 for delta = .05, .1, .2, .3, .5 (local optimisation; all these maxima occur at spreads <= 1.5m, for delta <= .2 at spreads < m); so this route alone can give an absolute constant about 4.25 for all lists, but not 4.
(4) No list and no set with a constant above 4 was found.

*What would finish the proof along this line:* (i) complex zeros in the removal step at bounded spread ((H') of [C], Section 8; equivalent to |int_0^infinity log|p(x)/p(-x)| dx/x| <= pi^2m/2 for all sums of order m; true in all tests); (ii) a bound for the step at near-optimal triples for general E; (iii) a rigorous evaluation.
