Curated by Paata Ivanisvili

# N129, all lists (C2): blind reconstruction

Started: 30 December 2026, 02:53 PT. Level: 1 (only the statements file blind_inputs/n129_C2_blind_statements.md, md5 b7a331c9d999c2d485c246d8c7f82306, was read; no other file on this problem).

## 0. Table of verdicts

| claim | verdict | level | sections |
|---|---|---|---|
| Theorem H | PROVED | 1 | 2-4 |
| Corollary H1 | PROVED | 1 | 4 |
| Corollary H2 | PROVED | 1 | 4 |
| Theorem L2 | PROVED (with n^2 in place of C n^4) | 1 | 8, 10 |
| Theorem L | PROVED (with constant 2^{1/2} in place of 2) | 1 | 8, 9 |
| Lemma 6.1 | PROVED | 1 | 6 |
| Lemma 7.1 | PROVED | 1 | 7 |
| Proposition 8.1 | PROVED | 1 | 5 |
| Corollary 8.2 | PROVED | 1 | 5 |


## 1. Conventions and the one quoted theorem

Order and spread are as in the statements. If q is not identically 0 then log|q| is in L^1_loc(R). P_y(u) = y/(pi(u^2+y^2)) is the Poisson kernel, y > 0. For a probability measure mu with bounded density on a bounded interval and a sum q with q(0) != 0 put

  D_mu(q) := log|q(0)| - int log|q| dmu   (a finite number).

**Theorem T** (F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3-66; Engl. transl. St. Petersburg Math. J. 5 (1994), 663-717; the Turan lemma for measurable sets, Theorem 1.5 there, used only for real frequencies). There is an absolute constant A >= 1 such that for q(t) = sum_{k=1}^n c_k e^{i lambda_k t}, lambda_k real, every bounded interval J and every measurable F in J with |F| > 0:  sup_J|q| <= (A|J|/|F|)^{n-1} sup_F|q|.

This is the only non-elementary tool for Theorem H. In all lemmas the constants do not depend on the frequencies; the dependence is always written.

(Some reviews state T with an extra factor A in front; for n >= 2 it is absorbed by enlarging A, for n = 1 both sides are equal. So the form above is no restriction.)

## 2. The step lemma (removal of one extreme frequency)

**Lemma 1.** Let q be a sum of order m >= 1 and l = log|q|. For x real, y > 0 and M_0 = max_{[x-y,x+y]} l:
  int P_y(x-t)|l(t) - M_0| dt <= C_1 m,   C_1 := (8/pi)(2 + 4 log A + 2 log 2).

Proof. J_k = [x-2^k y, x+2^k y], M_k = max_{J_k} l, k >= 0. For tau > 0 let F_tau = {t in J_k : l(t) < M_k - tau m}. If |F_tau| > 0, Theorem T gives e^{M_k} <= (A|J_k|/|F_tau|)^m e^{M_k - tau m}, so |F_tau| <= A e^{-tau}|J_k|. Hence the mean of M_k - l over J_k is at most m int_0^infty min(1, A e^{-tau}) dtau = m(1+log A). Theorem T with F = J_0 gives M_k - M_0 <= m(log A + k log 2). So the mean of |l - M_0| over J_k is <= m(1 + 2 log A + k log 2). On J_0 we have P_y <= 1/(pi y), on J_k \ J_{k-1} (k>=1) P_y(x-t) <= 4^{1-k}/(pi y). Therefore the integral is at most
  sum_{k>=0} (4^{1-k}/(pi y)) 2^{k+1} y m(1 + 2 log A + k log 2) = (8/pi) m sum_k 2^{-k}(1 + 2 log A + k log 2) = C_1 m. []

**Lemma 2.** Let Q(z) = sum_{j=0}^m c_j e^{i mu_j z}, m >= 1, 0 = mu_0 < mu_1 < ... < mu_m = S, all c_j != 0. Let y > 0, let rho be a finite positive measure on R and let w be bounded, measurable, with compact support, 0 <= w(t) <= int P_y(x-t) drho(x). Then
  int ( log|Q'/(S Q)| + log 2 ) w dt <= rho(R) ( log 2 + log(1 + C_1 m/(S y)) ).

Proof. *Step 1: commensurable frequencies*, mu_j = d k_j with d > 0 and integers 0 = k_0 < ... < k_m = N, S = dN. Then Q(z) = P(e^{idz}), P(w) = sum c_j w^{k_j} a polynomial of degree N with P(0) != 0; let w_1..w_N be its zeros. For |w| = 1, w = e^{idt}, w != w_k:
  Q'(t)/Q(t) = i d Z(w),  Z(w) = sum_k w/(w-w_k),  Re w/(w-w_k) = 1/2 + (1-|w_k|^2)/(2|w-w_k|^2).
Put w_k* = w_k if |w_k| <= 1 and w_k* = 1/conj(w_k) if |w_k| > 1. For |w| = 1 and |w_k| > 1 one has |w - w_k*| = |w-w_k|/|w_k|; hence w/(w-w_k*) has the same imaginary part as w/(w-w_k), namely -Im(w conj(w_k))/|w-w_k|^2, and its real part is 1/2 + (|w_k|^2-1)/(2|w-w_k|^2). So for Z*(w) = sum_k w/(w-w_k*):
  Im Z* = Im Z, Re Z* = N/2 + sum_k a_k, Re Z = N/2 + sum_k (+-)a_k, a_k = |1-|w_k|^2|/(2|w-w_k|^2) >= 0,
thus |Z| <= |Z*| and Re Z* >= N/2 on |w| = 1. With g(t) := log(|Z*(e^{idt})|/N) we get
  log|Q'(t)/(S Q(t))| <= g(t),   g >= -log 2.          (2.1)
*Step 2: Poisson inequality.* For |w| > 1, Re w/(w-w_k*) = 1/2 + (|w|^2-|w_k*|^2)/(2|w-w_k*|^2) > 1/2, so Re Z* > N/2 there, and Z*(infinity) = N. Hence G(w) = log|Z*(w)/N| + log 2 is harmonic and positive in 1 < |w| <= infinity, continuous up to |w| = 1 except at the finitely many w_k* with |w_k*| = 1, where it tends to +infinity. So G~(z) = G(e^{idz}) is positive harmonic in the lower half-plane. For eps > 0 the function z -> G~(z - i eps) is bounded and continuous on {Im z <= 0} (the values e^{id(z-i eps)} stay in the compact set |w| >= e^{d eps} of the sphere) and harmonic inside, so it is the Poisson integral of its boundary values. Let eps -> 0; Fatou's lemma gives for all x, y > 0
  int P_y(x-t)(g(t)+log 2) dt <= G~(x-iy) = log 2 + log|Z*(e^{id(x-iy)})/N|.          (2.2)

*Step 3: bound for Z*.* Let P*(w) = c_m prod_k max(1,|w_k|) prod_k (w-w_k*). On |w| = 1 we have |P*| = |P|. The function log|P*(w) w^{-N}| = log|c_m prod max(1,|w_k|)| + sum_k log|1 - w_k*/w| is, for |w| > 1, the Poisson integral of its boundary values (true for each term since |w_k*| <= 1; for |w_k*| = 1 by a limit |w_k*| -> 1-, the boundary functions converge in L^1). In the variable z = x-iy: with L(z) := log( P*(e^{idz}) e^{-idNz} ), analytic in the lower half-plane (no zeros there),
  Re L(x-iy) = int P_y(x-t) l(t) dt,  l = log|Q|,   L'(z) = i d ( Z*(e^{idz}) - N ).
Since |grad_{(x,y)} P_y(x-t)| = P_y(x-t)/y and int grad P_y dt = 0, for every constant M_0
  d|Z* - N| = |L'(z)| = |grad Re L| <= (1/y) int P_y(x-t)|l(t)-M_0| dt <= C_1 m/y
by Lemma 1. As dN = S:  |Z*(e^{id(x-iy)})/N - 1| <= C_1 m/(S y).                    (2.3)

(2.1)-(2.3) and g + log 2 >= 0 give
  int (log|Q'/(SQ)|+log 2) w dt <= int (g+log 2) w dt <= int drho(x) int P_y(x-t)(g+log 2)dt <= rho(R)(log 2 + log(1+C_1 m/(Sy))).

*Step 4: arbitrary real frequencies.* Choose mu_j^(v) in (S/N_v)Z, N_v -> infinity, with mu_0^(v) = 0, mu_m^(v) = S, distinct, mu_j^(v) -> mu_j, and Q_v = sum c_j e^{i mu_j^(v) z}. Then Q_v -> Q and Q_v' -> Q' uniformly on compact sets, and Q, Q' are not identically 0. On a compact interval J, Theorem T gives |{t in J: |Q_v| < e^{-tau m} max_J|Q_v|}| <= A e^{-tau}|J|, so log|Q_v| is bounded in L^2(J), hence uniformly integrable; it converges to log|Q| off the zeros of Q; so log|Q_v| -> log|Q| in L^1(J). The same for Q_v' (order m-1). The inequality for Q_v (Steps 1-3, with the same S) passes to the limit. []

**Lemma 3.** Let Q be as in Lemma 2, B > 0, 0 <= w <= B on [0,1], w = 0 elsewhere.
(a) int (log|Q'/(SQ)|+log 2) w dt <= (5 pi/4) B ( log 2 + log(1 + C_1 m/S) ).
(b) For every eta > 0 there is K_0(eta) (depending on eta only) such that S >= K_0(eta) m implies int (log|Q'/(SQ)|+log 2) w dt <= B(log 2 + eta).
(c) If J is a bounded interval and S|J| >= K_0(eta) m, then int_J (log|Q'/(SQ)|+log 2) dt <= (log 2 + eta)|J|.

Proof. (a) For t in [0,1]: P_1(1/2-t) >= 4/(5 pi). Lemma 2 with y = 1, rho = (5 pi/4) B delta_{1/2}.
(b) Let 0 < kappa <= 1, y = kappa^2. For t in [0,1]: int_{-kappa}^{1+kappa} P_y(x-t)dx >= 1 - (2/pi)arctan(y/kappa) >= 1 - 2 kappa/pi > 0. Lemma 2 with rho = B(1-2 kappa/pi)^{-1} dx on [-kappa,1+kappa] gives the bound
  B (1+2 kappa)(1-2 kappa/pi)^{-1} ( log 2 + log(1 + C_1 m/(S kappa^2)) ).
First choose kappa = kappa(eta) in (0,1] with (1+2 kappa)(1-2 kappa/pi)^{-1}(log 2 + kappa) <= log 2 + eta, then put K_0(eta) := C_1/(kappa^2(e^kappa - 1)); for S >= K_0(eta)m the last logarithm is <= kappa.
(c) is (b) with B = 1 after the affine change of variable J -> [0,1]; Q'/(SQ) is invariant under dilations, and a translation only changes the c_j. []

**Lemma 4 (one step).** Let q be a sum of order m >= 1 with extreme frequencies lambda_- < lambda_+, S = lambda_+ - lambda_-, q(0) != 0. For a suitable lambda in {lambda_-, lambda_+}, chosen by the values at the point 0 only, q_1 := q' - i lambda q has order m-1, its frequencies are those of q without lambda, |q_1(0)| >= S|q(0)|/2 > 0, and for EVERY probability measure mu with bounded density and compact support
  D_mu(q) <= D_mu(q_1) + int ( log|q_1/(S q)| + log 2 ) dmu.          (2.4)
Moreover |q_1/q| = |Q'/Q| on R for a sum Q as in Lemma 2 with the same m and S.

Proof. Let q_(+-) = q' - i lambda_(+-) q. Then q_(-) - q_(+) = i(lambda_+ - lambda_-) q = iSq, so S|q(0)| <= |q_-(0)| + |q_+(0)|, and one of the two has |q_(+-)(0)| >= S|q(0)|/2. The coefficient of q_(+-) at a frequency nu is i(nu - lambda_(+-)) times that of q, so exactly one frequency is lost. Now log|q(0)| <= log|q_1(0)| + log 2 - log S and -int log|q|dmu = -int log|q_1|dmu + int log|q_1/q|dmu; add. For lambda = lambda_- take Q = e^{-i lambda_- z} q: Q' = e^{-i lambda_- z} q_-. For lambda = lambda_+ take Q(z) = sum conj(c_j) e^{i(lambda_+ - lambda_j)z}; on R, Q(t) = conj( e^{-i lambda_+ t} q(t) ), so |Q| = |q|, |Q'| = |q_+|. In both cases the frequencies of Q go from 0 to S. []

## 3. Small spread: comparison with polynomials

**Lemma 5** (known: Langer's lemma, see Nazarov 1993, Section 1; proof for completeness). A sum q of order m and spread S has at most m + S(b-a)/(2 pi) zeros (with multiplicity) in the strip a < Re z < b.

Proof. For a line Re z = x without zeros of q the variation of arg q along it is at most pi m in modulus: for real theta the function y -> Im(e^{-i theta} q(x+iy)) = sum_j Im(e^{-i theta}c_j e^{i lambda_j x}) e^{-lambda_j y} is a real exponential sum with at most m+1 terms, so it has at most m real zeros or vanishes identically; the latter for some theta means that arg q is constant on the line. If the variation were > pi m, then for all theta in some open interval the curve would meet the line R e^{i theta} at least m+1 times, a contradiction. Let a < a' < b' < b, no zeros on Re z = a', b'. As Im z -> +infinity (-infinity), q(z)e^{-i lambda_- z} (q(z)e^{-i lambda_+ z}) tends to a nonzero constant uniformly for a' <= Re z <= b'. The argument principle in [a',b'] x [-Y,Y], Y -> infinity: 2 pi N <= (lambda_+ - lambda_-)(b'-a') + 2 pi m. Let a' -> a, b' -> b. []

**Lemma 6.** Let q have order m, frequencies in [-S/2,S/2], L_0 = max_{[0,1]} log|q|. For z = x+iy:
  log|q(z)| <= L_0 + (S/2)|y| + m( C_3 + log(1+|x|) + log(1+|y|) ),  C_3 = 1 + log A.

Proof. y = 0: Theorem T with F = [0,1] and J the smallest interval containing [0,1] and x, |J| <= 1+|x|. Let y > 0 (y < 0 is symmetric). f(z) = q(z)e^{iSz/2} is bounded and analytic in the upper half-plane and continuous on its closure, so log|f(x+iy)| <= int P_y(x-t) log|f(t)| dt, i.e. log|q(x+iy)| <= Sy/2 + int P_y(x-t)log|q(t)|dt. Insert the bound for real t and log(1+|t|) <= log(1+|x|) + log(1+|t-x|); finally int P_y(u)log(1+|u|)du <= log(1+y) + (1/pi) int log(1+|v|)/(1+v^2) dv <= log(1+y) + 1. []
(The last integral is (2/pi)((pi/4)log 2 + G) = 0.93, G = Catalan's constant.)

**Lemma 7.** U(z) := log|z| - int_0^1 log|t-z|dt satisfies sup_{z in C, z != 0} U(z) = C_0.
Proof. U is harmonic in C \ [0,1], tends to 0 at infinity, is continuous on C \ {0} and tends to -infinity at 0. By the maximum principle sup U = max(0, sup_{0<x<=1} U(x)). For 0 < x < 1: U(x) = log x - (x log x + (1-x)log(1-x) - 1) = 1 + (1-x)log(x/(1-x)); U(1) = 1. So the supremum is C_0 (>= 1). []

**Lemma 8.** Let 0 < delta <= 1, 0 < h <= 1/4, mu = w dt a probability measure on [0,1], 0 <= w <= 1/delta, and let [0,1] be a union of non-overlapping intervals J_i, |J_i| <= h, with mu(J_i) = |J_i|. Then for all complex z
  | int log|t-z| dmu - int_0^1 log|t-z| dt | <= omega(h) := h^{1/2} + (8/delta) h^{1/2}(1 + log(1/(2h^{1/2}))).
Proof. If dist(z,J_i) >= h^{1/2}, the oscillation of log|t-z| on J_i is <= |J_i|h^{-1/2} <= h^{1/2}; since mu(J_i) = |J_i| the two integrals over J_i differ by at most h^{1/2}|J_i|. On the other cells |t-z| < h^{1/2}+h <= 2h^{1/2} <= 1, so |log|t-z|| <= log(1/|t-Re z|) and these cells contribute at most (1/delta+1) int_{|u|<2h^{1/2}} log(1/|u|)du = (1/delta+1)4h^{1/2}(1+log(1/(2h^{1/2}))). []

**Lemma 9 (small spread).** For every eps' > 0 and 0 < delta <= 1 there are eps, h in (0,1/4], depending only on eps', delta, such that D_mu(q) <= (C_0+eps')m for every sum q of order m >= 1 with q(0) != 0 and spread S <= eps m, and for every mu as in Lemma 8 (with these delta, h).

Proof. Multiplication by e^{-i nu t} does not change D_mu(q), so the frequencies are in [-S/2,S/2]. Let R >= 2, V = {|Re z - 1/2| < R+1}, z_1..z_N the zeros of q in V. By Lemma 5
  N <= m + S(2R+2)/(2 pi) <= m(1 + eps(R+1)/pi).
u(z) = log|q(z)| - sum_{k<=N} log|z-z_k| is harmonic in V. Let L_0 = max_{[0,1]} log|q| = log|q(t_0)|, t_0 in [0,1]. The disc |z-t_0| <= R lies in V; let sigma be normalized arc length on its boundary circle. Subharmonicity gives int log|q|dsigma >= L_0, hence by Lemma 6 (|x| <= R+1, |y| <= R)
  int |log|q| - L_0| dsigma <= 2 int (log|q|-L_0)^+ dsigma <= SR + 2m(C_3 + 2 log(R+2)).
With e_k = log max(R,|z_k-t_0|): int log|z-z_k|dsigma = e_k and log|z-z_k| <= e_k + log 2 on the circle, so int |log|z-z_k| - e_k| dsigma <= 2 log 2. With c = L_0 - sum e_k therefore
  int |u-c| dsigma <= X := SR + 2m(C_3 + 2 log(R+2)) + 2N log 2.
The Poisson kernel of the disc of radius R has gradient at most 2R/(R-1)^2 <= 8/R at points with |z-t_0| <= 1. So |grad u| <= 8X/R on [0,1] and |u(0)-u(t)| <= 8X/R, 0 <= t <= 1. Since z_k != 0, Lemmas 7 and 8 give
  D_mu(q) = sum_{k<=N} ( log|z_k| - int log|t-z_k|dmu ) + u(0) - int u dmu <= N(C_0+omega(h)) + 8X/R
  <= m { (1+eps(R+1)/pi)(C_0+omega(h)) + 8 eps + (16/R)(C_3+2 log(R+2)) + (16 log 2/R)(1+eps(R+1)/pi) }.
Choose first R = R(eps') large, then eps small (depending on R), then h small. []

(No asymptotics m -> infinity is used: the bound holds for every m >= 1.)

## 4. Proof of Theorem H

Let 0 < delta <= 1, b > max(C_0,(log 2)/delta). **Constants, in this order** (all depend only on delta and b):
 1. gamma := (b - max(C_0,(log 2)/delta))/4 > 0.
 2. K := max(1, K_0(delta gamma)) with K_0 from Lemma 3(b). So (1/delta)(log 2 + delta gamma) <= b - 3 gamma.
 3. eps, h in (0,1/4] from Lemma 9 with eps' = gamma. Note C_0 + gamma <= b - 3 gamma.
 4. C_2 := (5 pi/(4 delta))(log 2 + log(1 + C_1/eps)).
 5. N_s := the least integer >= C_2/gamma (number of scales), s_j := (eps/K)^{j-1}, j = 1..N_s. (eps/K <= 1/4.)
 6. r := h s_{N_s}/4.

**Reduction to an end point.** Let p be a sum of exact order m, 0 <= m <= n-1; we prove sup_I|p| <= e^{bm} sup_E|p| (this suffices, b > 0). If m = 0, |p| is constant and E is not empty. Let m >= 1. Replace I by its closure; let |p(x_0)| = max_I|p| > 0. One of the two parts of I at x_0 has length >= |I|/2. By a translation, a reflection t -> -t and a dilation (they keep the class of sums of order m with real frequencies) we may assume x_0 = 0 and [0,1] in I, |I| <= 2. The hypothesis gives
  |E n J| >= delta|J| for every interval J in [0,1] with |J| >= 2r.          (4.1)

**The measures.** For s in {s_1,..,s_{N_s}} divide [0,s] into equal intervals J_i of length in [hs/2, hs]; these lengths are >= h s_{N_s}/2 = 2r. Let mu_s have the density w_s = s^{-1}|J_i|/|E n J_i| on E n J_i and 0 elsewhere. By (4.1) 0 <= w_s <= 1/(delta s); mu_s(J_i) = |J_i|/s, mu_s is a probability measure carried by E n [0,s]. After the dilation t = s tau it is a measure on [0,1] as in Lemmas 8, 9 (density <= 1/delta, cells of length <= h). Under this dilation the spread S becomes Ss, the order and the quantities D_mu(q), q_1/(Sq) do not change.

**One sequence for all scales.** q_0 := p; if q_i has order m-i >= 1 let q_{i+1} := (q_i)_1 be given by Lemma 4. So q_i has order m-i, q_i(0) != 0, its spread S_i is nonincreasing in i, S_i > 0 for i < m and S_m = 0. By Lemma 4 the sequence depends only on p, **not on s**. For every s
  D_{mu_s}(q_i) <= D_{mu_s}(q_{i+1}) + cost_s(i),  cost_s(i) := int (log|q_{i+1}/(S_i q_i)|+log 2) dmu_s.   (4.2)
Lemma 3 (B = 1/delta, after the dilation; order m-i, spread S_i s) gives
  cost_s(i) <= (1/delta)(log 2 + delta gamma) <= b-3 gamma   if S_i s >= K(m-i),          (4.3)
  cost_s(i) <= C_2   if S_i s >= eps(m-i).          (4.4)

**Choice of the scale (pigeonhole).** For s > 0 and kappa > 0 let
  i(s,kappa) := min{ i in {0..m} : S_i s <= kappa(m-i) }   (i = m is always admissible).
Put a_j := i(s_j,K), e_j := i(s_j,eps). Since eps < K, a_j <= e_j. Since s_{j+1} = (eps/K)s_j, the conditions S_i s_{j+1} <= eps(m-i) and S_i s_j <= K(m-i) are the same, so e_{j+1} = a_j. Hence the intervals [a_j,e_j) = [a_j,a_{j-1}) (j >= 2) and [a_1,e_1) are pairwise disjoint subsets of [0,m), and for some j
  e_j - a_j <= m/N_s <= gamma m/C_2.          (4.5)
Fix this j, s = s_j, a = a_j, e = e_j. For i < a we have S_i s > K(m-i), so (4.3) applies; for a <= i < e we have S_i s > eps(m-i), so (4.4) applies. Summing (4.2) for i = 0..e-1:
  D_{mu_s}(p) <= a(b-3 gamma) + (e-a)C_2 + D_{mu_s}(q_e).
If e = m, q_e is a single exponential and D_{mu_s}(q_e) = 0. If e < m, then S_e s <= eps(m-e) and Lemma 9 (after the dilation) gives D_{mu_s}(q_e) <= (C_0+gamma)(m-e) <= (b-3 gamma)(m-e). In both cases, by (4.5),
  D_{mu_s}(p) <= (b-3 gamma)m + gamma m <= bm.
Since mu_s is a probability measure carried by E, log|p(0)| <= bm + int log|p|dmu_s <= bm + log sup_E|p|. **Theorem H is proved.** []

Uniformity: gamma, K, eps, h, C_2, N_s, r were fixed before p was chosen; they do not depend on n, on the frequencies, on the coefficients, on I or on E. The scale s_j depends on p; this is harmless because sup_E|p| >= exp(int log|p|dmu_s) for every s.

**Remark in the statement** (1/4 < delta <= 1). f(delta) := log(4/delta) - (log 2)/delta has f(1/4) = 0, f'(delta) = (log 2 - delta)/delta^2, f(1) = log 2 > 0; so f increases on [1/4,log 2] and then decreases to f(1) > 0, i.e. f > 0 on (1/4,1]. Also log(4/delta) >= log 4 = 1.386.. > C_0. So max(C_0,(log 2)/delta) < log(4/delta) and b can be taken below log(4/delta). []

**Corollary H2.** Take delta = 0.55, b = log 3.6 = 1.2809...: C_0 = 1.2784.. < b (3.6 > e^{C_0} = 3.591..) and (log 2)/0.55 = 1.2602.. < b. Let r_2 := r(0.55, log 3.6). Then sup_I|p| <= 3.6^{n-1} sup_E|p| <= (4|I|/|E|)^{n-1} sup_E|p| since |E| <= |I|. []

**Corollary H1.** delta_1 := 1 - 0.45 r_2 (with r_2 <= 1). If |E| >= delta_1|I| and J in I is an interval with |J| >= r_2|I|, then |J \ E| <= |I \ E| <= 0.45 r_2|I| <= 0.45|J|, so |E n J| >= 0.55|J| and H2 (its proof with 3.6) applies. []

## 5. Proposition 8.1 and Corollary 8.2

**Proof of Proposition 8.1.** w >= 0 is continuous on the compact set E, int_E w = 1 (one-point components of E are null sets and are ignored). Let 0 < kappa <= 1. By uniform continuity E is, up to finitely many points, a union of non-overlapping intervals J_1..J_L with W_i := sup_{J_i} w and sum_i W_i|J_i| <= 1 + kappa. Let l_0 := min_i|J_i| > 0 and y := kappa^2 l_0. For t in J_i = [alpha,beta]
  int_{alpha-kappa l_0}^{beta+kappa l_0} P_y(x-t) dx >= 1 - (2/pi)arctan(y/(kappa l_0)) >= 1 - 2 kappa/pi.
Let rho := (1-2 kappa/pi)^{-1} sum_i W_i 1_{[alpha_i-kappa l_0, beta_i+kappa l_0]}(x) dx. Then w(t) <= int P_y(x-t)drho(x) a.e. and rho(R) <= (1-2 kappa/pi)^{-1}(1+2 kappa)(1+kappa) =: 1 + tau(kappa), tau(kappa) -> 0 as kappa -> 0. (W_i|J_i| + 2 kappa l_0 W_i <= (1+2 kappa)W_i|J_i|.) By Lemma 4 and Lemma 2, with lambda the extreme frequency of Lemma 4,
  D_mu(q) - D_mu(q_1) <= int (log|q_1/(Sq)|+log 2) w dt <= (1+tau(kappa)) ( log 2 + log(1 + C_1 m'/(S kappa^2 l_0)) ).
Choose kappa with (1+tau(kappa))(log 2 + kappa) <= log 2 + eta; then l_0 is fixed (depends on mu and kappa); put K := C_1/(kappa^2 l_0 (e^kappa - 1)). For S >= Km' the right side is <= log 2 + eta. K depends only on mu and eta. []

The proof gives more: the same lambda works for all measures mu simultaneously, and for densities <= B only: cost <= B(log 2 + eta) for S >= K_0(eta)m' (Lemma 3(b)); this uniform version was used for Theorem H.

**Proof of Corollary 8.2.** The hypothesis means: there is omega: {1,2,..} -> [0,infinity), omega(k)/k -> 0, with D_mu(q) <= cm' + omega(m') for all q of order m' >= 1 with spread <= Km', q(0) != 0 (if q(0) = 0 there is nothing to prove). Put omega(0) = 0. Let q have order m' >= 1 and arbitrary spread. Apply Proposition 8.1 as long as the current sum has order k >= 1 and spread > Kk; each step lowers the order by one, keeps q(0) != 0 and costs at most log 2 + eta <= c. After i steps we have a sum of order m'-i which is either of order 0 (then D_mu = 0) or of spread <= K(m'-i). So
  D_mu(q) <= ci + c(m'-i) + omega(m'-i) <= cm' + omega*(m'),  omega*(m') := max_{0<=k<=m'} omega(k).
omega*(m') = o(m'): given tau > 0 take k_0 with omega(k) <= tau k for k >= k_0; then omega*(m') <= max(max_{k<k_0} omega(k), tau m'). So the inequality holds for all q, with the error omega* = o(m') uniform in q. If omega = 0 in the hypothesis then omega* = 0. []

## 6. Lemma 6.1

Notation: a_1 < b_1 < a_2 < ... < a_K < b_K (intervals of positive length), sum(b_i-a_i) = 2e.

**Step 1 (G is a rational Herglotz function of degree K).** For Im t > 0, arg Phi(t) = sum_i (arg(t-b_i) - arg(t-a_i)) is the sum of the angles under which the disjoint intervals are seen from t; it lies in (0,pi). So Im Phi > 0 and Im G = 2 Im Phi/|1-Phi|^2 > 0 in the upper half-plane. G = (prod(t-a_i)+prod(t-b_i))/N(t), N(t) = prod(t-a_i)-prod(t-b_i) = 2e t^{K-1}+...; a common zero of numerator and denominator would be some a_i = b_j, impossible. So G has degree K and G(t) = t/e + O(1) at infinity. For real x all K solutions of G(t) = x are finite; none lies in the open upper half-plane, hence (G is real) none in the lower one; and at a real solution t_0 the function G - x ~ c(t-t_0)^k maps the upper half-plane into itself only if k = 1, c > 0. So there are exactly K different real solutions t_1(x) < ... < t_K(x), smooth in x, t_i' = 1/G'(t_i) > 0. In the same way all finite poles g_1..g_{K-1} are real and simple with negative residues:
  G(t) = t/e + c_0 - sum_{j<K} A_j/(t-g_j),   A_j > 0.          (6.1)

**Step 2 (matrix).** Let M(x) be the real symmetric K x K matrix with M_11 = e(x-c_0), M_{1,j+1} = M_{j+1,1} = (eA_j)^{1/2}, M_{j+1,j+1} = g_j, all other entries 0. By the Schur complement, for t not in {g_j},
  det(t - M(x)) = prod_j(t-g_j) ( t - e(x-c_0) - sum_j eA_j/(t-g_j) ) = e prod_j(t-g_j) (G(t)-x).
So t_1(x) < ... < t_K(x) are the K eigenvalues of M(x). The traces of M(x) and M(x)^2 give
  sum t_i(x) = e(x-c_0) + sum g_j,   sum t_i(x)^2 = e^2(x-c_0)^2 + 2 sum eA_j + sum g_j^2;
differentiating:  sum_i theta_i(x) = 1  and  sum_i theta_i(x) t_i(x) = e(x-c_0).          (6.2)

**Step 3 (monotone partial sums).** M(x) = M(0) + x e E_11. By Ky Fan's maximum principle sum_{i>K-r} t_i(x) = max sum_{k<=r} <M(x)v_k,v_k> over orthonormal v_1..v_r in R^K: a maximum of affine functions of x, hence convex. It is differentiable with derivative e R_r(x), R_r(x) := sum_{i>K-r} theta_i(x). So R_r is nondecreasing. (R_0 = 0, R_K = 1.)

**Step 4 (consequence).** 0 <= D^T <= 1 is clear from theta_i > 0, sum theta_i = 1. Let x < x', t_i = t_i(x), t_i' = t_i(x'), theta_i, theta_i' likewise, Delta R_r = R_r(x')-R_r(x) >= 0, Delta R_K = Delta R_0 = 0. Then
  D^T(x')-D^T(x) = sum_i theta_i'(D(t_i')-D(t_i)) + sum_i (theta_i'-theta_i)D(t_i).
As t_i' > t_i, D(t_i')-D(t_i) >= -a(t_i'-t_i). As theta_i = R_{K-i+1}-R_{K-i}, summation by parts gives
  sum_i (theta_i'-theta_i)D(t_i) = sum_{i=2}^K Delta R_{K-i+1} (D(t_i)-D(t_{i-1})) >= -a sum_{i=2}^K Delta R_{K-i+1}(t_i-t_{i-1}) = -a sum_i (theta_i'-theta_i)t_i.
Adding, D^T(x')-D^T(x) >= -a( sum theta_i' t_i' - sum theta_i t_i ) = -ae(x'-x) by (6.2). So D^T(x)+aex is nondecreasing. **Lemma 6.1 is proved.** []

## 7. Lemma 7.1

p_i^{(l)}(z) = e^{i w_i z} (d/dz + i w_i)^l P_i(z), and (d/dz + i w_i)^l P_i is a polynomial of degree <= k_i - 1. In the Wronskian det(p_i^{(l)})_{1<=i<=r, 0<=l<r} take the factor e^{i w_i z} out of the i-th row; there remains a determinant whose i-th row consists of polynomials of degree <= k_i-1. Its expansion is a polynomial of degree <= sum(k_i-1) = n-r. So the Wronskian is e^{i(w_1+...+w_r)z} times a polynomial of degree <= n-r. Replacing p_i by p_1+...+p_r adds to the i-th row the sum of the other rows (differentiation is linear), which does not change the determinant. [] (The w_i may be complex and need not be different.)

## 8. A comparison theorem (exponential sums against polynomials)

**Theorem M.** Let lambda_1..lambda_n be different real numbers, H = span(e^{i lambda_j x}), b > 0. For every p in H there is a polynomial q of degree <= n-1, depending linearly on p, with
  q(b) = p(b)  and  int_0^s |q|^2 dx <= int_0^s |p|^2 dx for ALL 0 < s <= b.          (8.1)
There is no constant and no condition on the frequencies.

**Notation.** D = d/dx, P(s) = prod_k (s - i lambda_k), L = diag(lambda_1..lambda_n), **1** = (1,..,1)^T in C^n, Pi = (1/n) **1 1**^T (orthogonal projection), v_perp = (1-Pi)v.

*The functions f, g_j.* Let f(x) = sum_j e^{i lambda_j x}/P'(i lambda_j). Then f^{(k)}(0) = 0 for k <= n-2, f^{(n-1)}(0) = 1, and the Laplace transform of f is 1/P. Let g_j(x) = int_0^x e^{i lambda_j(x-y)} f(y) dy; so g_j' = i lambda_j g_j + f, g_j(x) = x^n/n! + O(x^{n+1}). The Laplace transform of x f is -(1/P)' = sum_j 1/((s-i lambda_j)P), hence
  sum_j g_j(x) = x f(x)   (for x > 0, then for all x since both sides are entire).          (8.2)
*The vector chi.* chi(t) := (n-1)! t^{-n} (g_1(t),..,g_n(t))^T is an entire function with values in C^n. (chi_j(t) is the mean of X_j e^{it(lambda_1X_1+...+lambda_nX_n)} for X uniform on the simplex; this is not needed.) By (8.2) f = t^{-1} **1**^T g, so g' = iLg + (n/t) Pi g and
  chi'(t) = iL chi(t) - (n/t)(1-Pi)chi(t),   t > 0,          (8.3)
  **1**^T chi(t) = (n-1)! t^{-(n-1)} f(t).          (8.4)

*Parametrization of H.* For a polynomial N of degree <= n-1 let p = N(D)f. Every p in H has this form: for N(s) = prod_{k != j}(s - i lambda_k), N(D)f = e^{i lambda_j x}.

*The fields.* For t > 0 and real x let d = d/dx + d/dt (sum of the two commuting partial derivatives) and
  k(t,x) = (x^{n-1}/(n-1)!) t^{-1} chi(t),  F = N(d)[t k],  Hh = N(d)[k],  W = N(d)[x k].
All are polynomials in x (F and Hh of degree <= n-1) with coefficients that are smooth C^n-valued functions of t > 0; F is smooth also at t = 0. Facts:
(a) **1**^T F(x,x) = p(x). Indeed by (8.4) **1**^T(t k) = x^{n-1}t^{-(n-1)}f(t) equals f(x) for t = x, and (d Phi)(x,x) = (d/dx)[Phi(x,x)] for every smooth Phi.
(b) F = W + (t-x)Hh, because d(t-x) = 0, so N(d)[(t-x)k] = (t-x)N(d)[k].
(c) dW/dx = n Hh, because d/dx commutes with N(d) and d/dx(x^n) = n x^{n-1}; W(t,0) = 0, because N(d) contains at most n-1 differentiations of x^n.
(d) dF/dt = iLF - n(1-Pi)Hh, by (8.3), because d/dt and constant matrices commute with N(d).

**Proof of Theorem M.** For t >= s > 0 let I(s,t) := n int_0^s |F(t,x)|^2 dx (norm of C^n).

*Step 1: I(s,t) is nonincreasing in t for t >= s.* L is real diagonal, so Re<iLF,F> = 0; by (d)
  dI/dt = 2n Re int_0^s <dF/dt, F> dx = -2n^2 Re int_0^s <Hh_perp, F_perp> dx.
By (b), (c): F_perp = W_perp + (t-x)Hh_perp and Hh_perp = (1/n) dW_perp/dx, so
  Re<Hh_perp,F_perp> = (1/(2n)) (d/dx)|W_perp|^2 + (t-x)|Hh_perp|^2.
Since W(t,0) = 0,
  dI/dt = - n|W_perp(t,s)|^2 - 2n^2 int_0^s (t-x)|Hh_perp(t,x)|^2 dx <= 0   (t >= s).          (8.5)

*Step 2: I(s,s) <= int_0^s |p|^2 dx.* By (8.5) with t = s, and F(s,s) = W(s,s) (by (b)),
  (d/ds) I(s,s) = n|F(s,s)|^2 + (dI/dt)|_{t=s} = n|F(s,s)|^2 - n|F_perp(s,s)|^2 - 2n^2 int_0^s (s-x)|Hh_perp(s,x)|^2 dx.
Here n|F|^2 - n|F_perp|^2 = n|Pi F|^2 = |**1**^T F(s,s)|^2 = |p(s)|^2 by (a). So (d/ds)I(s,s) <= |p(s)|^2, and I(s,s) -> 0 as s -> 0 because F is bounded near (0,0).

*Step 3.* Fix t = b and put q(x) := **1**^T F(b,x), a polynomial of degree <= n-1, linear in p. By (a) q(b) = p(b). By Cauchy-Schwarz |q(x)|^2 <= n|F(b,x)|^2. Hence for 0 < s <= b
  int_0^s |q|^2 dx <= I(s,b) <= I(s,s) <= int_0^s |p|^2 dx. **Theorem M is proved.** []

(Numerical control, not used in the proof: for random frequencies and coefficients, n = 2,3,4, the formulas for dI/dt and (d/ds)I(s,s) and fact (a) were confirmed to 12 and more digits.)

**Corollary M1.** Let omega >= 0 be nondecreasing and bounded on (0,b), p in H. There is a polynomial q of degree <= n-1 with q(0) = p(0) and int_0^b |q|^2 omega dt <= int_0^b |p|^2 omega dt.
Proof. p~(x) = p(b-x) belongs to the span of the e^{-i lambda_j x}. Theorem M gives q~ with q~(b) = p~(b) = p(0); let q(t) = q~(b-t). Then int_s^b |q|^2 <= int_s^b |p|^2 for all 0 <= s < b. As omega is nondecreasing, omega(t) = int_0^infinity 1_{omega(t) > tau} dtau and every set {omega > tau} is, up to one point, an interval (s,b); integrate in tau (Fubini). []

## 9. Theorem L (with the better constant 2^{1/2})

Let alpha = ess inf E, beta = ess sup E, 0 <= alpha < beta <= 1, G_0 = (alpha,beta) \ E. Up to a null set E lies in (alpha,beta). Put omega(t) = W(t)^{-2} for alpha < t < beta and omega = 0 on (0,alpha]. W is nonincreasing and W >= 1, so omega is nondecreasing on (0,beta) and 0 <= omega <= 1.
Let p in H_Lambda (n = number of frequencies), int_E |p|^2 <= 1. For almost all y in G_0: |p(y)| <= K_Lambda(y;E) <= W(y). Therefore
  int_0^beta |p|^2 omega dt = int_E |p|^2 W^{-2} dt + int_{G_0} |p|^2 W^{-2} dt <= 1 + |G_0| <= 2.
Corollary M1 on (0,beta) gives a polynomial q, deg q <= n-1, q(0) = p(0), int_0^beta |q|^2 omega <= 2, in particular int_E |q|^2 W^{-2} dt <= 2. (W <= W(0) < infinity, so the supremum in the statement is finite.) Hence
  K_Lambda(0;E) <= 2^{1/2} sup{ |q(0)| : deg q <= n-1, int_E |q|^2 W^{-2} dt <= 1 }.
This is stronger than the claim (constant 2). The constant is even (1+|G_0|)^{1/2}, i.e. 1 if E is an interval up to a null set. **Theorem L is proved.** []

## 10. Theorem L2 (with n^2 instead of C n^4)

Put rho(r) := ((1+r)^{1/2} + r^{1/2})^2, r >= 0; rho is increasing, rho(0) = 1.

**Lemma 10.** Let J be a closed interval of length l > 0, y real, d = dist(y,J). For every sum p with n different real frequencies: |p(y)| <= n rho(d/l)^{n-1} max_J |p|.
Proof. d = 0 is trivial. Let d > 0; by a translation and a reflection y = 0, J = [d,d+l]. Corollary M1 with b = d+l, omega = 1_{(d,d+l)} gives q, deg q <= n-1, q(0) = p(0), int_J |q|^2 <= int_J |p|^2 <= l max_J|p|^2. Expanding in the orthonormal polynomials ((2k+1)/l)^{1/2} P_k on J (P_k Legendre polynomials transplanted to J, |P_k| <= 1 on J): max_J|q|^2 <= l^{-1} sum_{k<n}(2k+1) int_J|q|^2 = (n^2/l) int_J |q|^2. So max_J|q| <= n max_J|p|. Chebyshev's inequality outside J: |q(0)| <= T_{n-1}(1+2d/l) max_J|q|, and T_N(X) <= (X+(X^2-1)^{1/2})^N with X = 1+2r: X+(X^2-1)^{1/2} = 1+2r+2(r(1+r))^{1/2} = rho(r). []

**Proof of Theorem L2.** Scale |I| = 1; e := |E| >= 3/4, N = n-1. We may take closures; one-point components are dropped (this only makes sup_E smaller), and touching intervals are united. So E is one closed interval or E = J_1 u J_2, disjoint, of lengths l_1, l_2 > 0, l_1+l_2 = e, with a gap of length g > 0 (g = 0 if E is an interval). Let conv E have length L = e+g <= 1.

*Points of the gap.* If y is in the gap, d_i = dist(y,J_i), then d_1+d_2 = g, so min(d_1/l_1, d_2/l_2) <= (d_1+d_2)/(l_1+l_2) = g/e. By Lemma 10 for this J_i:  |p(y)| <= n rho(g/e)^N max_E|p|. So max_{conv E}|p| <= n rho(g/e)^N max_E|p|.
*Points outside conv E.* Let y in I (closure) have distance a > 0 from conv E. Then a+L <= |I| = 1, and Lemma 10 with J = conv E gives |p(y)| <= n rho(a/L)^N max_{conv E}|p| <= n^2 [rho(a/L) rho(g/e)]^N max_E|p|.

*Claim:* rho(a/L) rho(g/e) <= 4/e and rho(g/e) <= 4/e. Since e+g = L,
  rho(g/e) = (L^{1/2}+g^{1/2})^2/e,  rho(a/L) = ((L+a)^{1/2}+a^{1/2})^2/L,
so the product is e^{-1} ( ((L+a)^{1/2}+a^{1/2}) (1+(g/L)^{1/2}) )^2 and we need (1+a^{1/2})(1+(g/L)^{1/2}) <= 2 (as L+a <= 1). From e >= 3/4 and e <= L <= 1-a: a <= 1/4 and g/L = 1-e/L <= 1-(3/4)/(1-a) = (1/4-a)/(1-a) <= (4/3)(1/4-a). Put u = a^{1/2}, v = ((4/3)(1/4-a))^{1/2}; then u^2+(3/4)v^2 = 1/4, and by Cauchy-Schwarz and the arithmetic-geometric inequality
  u+v <= (1+4/3)^{1/2}(u^2+(3/4)v^2)^{1/2} = (7/12)^{1/2} < 0.764,   uv = (2/3^{1/2}) u (3^{1/2}v/2) <= 3^{-1/2}(u^2+(3/4)v^2) = 1/(4*3^{1/2}) < 0.145.
So (1+u)(1+v) = 1+(u+v)+uv < 1.91 < 2. For the second inequality: L <= 1, g <= 1/4, so rho(g/e) <= (3/2)^2/e < 4/e. 

Together: for every interval I, every E in I as in the theorem and every list
  **sup_I|p| <= n^2 (4|I|/|E|)^{n-1} sup_E|p|.**
Since n^2 <= n^4, Theorem L2 holds with C = 1. **Theorem L2 is proved.** []

(The hypothesis |E| >= (3/4)|I| was used only for the points outside conv E. Theorem L itself is not needed; Theorem M for one interval suffices.)

## 11. Summary: ideas, tools, what was not checked

**Main idea for Theorem H.** Compare log|p(0)| with the mean of log|p| over E n [0,s] (density corrected in cells of length ~ hs). Removing one extreme frequency costs at most (log 2)/delta + small when the relative spread Ss/m is large; the point is the lower bound |Q*'/(SQ*)| >= 1/2 on R together with the mean value bound (Mahler type inequality), which gives (log 2)/delta for every set of density >= delta. When Ss/m is small, p is compared with polynomials and the uniform measure gives C_0. The intermediate range of Ss/m has a bounded cost C_2 per step; one sequence of removals serves all scales s_1 > ... > s_{N_s}, the intermediate ranges of different scales are disjoint in the order variable, so for one scale they are negligible (pigeonhole). This gives the exact form e^{b(n-1)} for every n >= 1, without a factor in front and without n -> infinity.

**Main idea for Theorems L, L2.** Theorem M: a linear map from sums to polynomials that keeps the value at the end point and does not increase the L^2 norm on any [0,s]. It comes from the C^n-valued function chi with the dissipative equation (8.3) and the identity F = W + (t-x)W_x/n.

**External results used.** Theorem T (Nazarov 1993; only in Lemma 1, Step 4 of Lemma 2 and Lemma 6, i.e. for Theorem H, Proposition 8.1 and Corollary 8.2). Classical facts: number of real zeros of real exponential sums, argument principle, Poisson integrals and Fatou's lemma, maximum principle, Ky Fan's maximum principle, Legendre and Chebyshev polynomials. Theorems L, L2, M and Lemmas 6.1, 7.1 do not use Theorem T.

**The three points that decide the validity.** (1) Lemma 2: g >= -log 2 on R and the uniform bound (2.3), where the frequencies enter only through m/S. (2) The equality e_{j+1} = a_j in Section 4 and the fact that the removals do not depend on the scale. (3) The identity (8.5) and the diagonal relation F(s,s) = W(s,s) in Section 8.

**Not checked.** The original text of Nazarov's paper was not opened; the statement of Theorem T is quoted in the form in which several published sources give it (the theorem number 1.5 is taken from them). The size of r(delta,b), delta_1, r_2 was not computed (r is extremely small). No claim about novelty is made. Numerical experiments were used only to find Theorem M and to control (2.1)-(2.3) and (8.5); they are not part of the proofs.

**Level.** All nine claims at level 1; no level 2 request was needed. No other project file on this problem was read (apart from the statements file only the two rule files CHECK_BRIEF.md and OWN_VM_RULES.md).

Finished: 30 December 2026, 04:03 PT.
