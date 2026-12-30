Curated by Paata Ivanisvili

# N189/N190 — blind reconstruction of the statements L (sums of two central Cantor sets with rational log-ratio)

Started 2026-12-29 21:29 PST (Pacific). Level 1 (no hints). Read: blind_inputs/n189L_blind_statements.md (md5 6f191c87…), the two briefs, and Theorem E on the sheet N190
(subsection E of problem.tex, version of 29 December 2026). Not opened: targets/cantor-sums-liouville/, targets/cantor-sums-all-pairs/, n189L_audit*.

## Table (updated after every step)

| Claim | Verdict | Level |
|---|---|---|
| Theorem 1 | PROVED | 1 |
| Remark 1.1 | PROVED | 1 |
| Lemma 2 | PROVED | 1 |
| Theorem 3 | PROVED (all four counts confirmed by three own programs) | 1 |
| Lemma 5 | PROVED | 1 |
| Proposition 4 | finitely many curves, rational limits: PROVED; "nowhere dense in Q": FALSE for arbitrary compact Q (one-point Q), PROVED if Q is the closure of its interior, and always "nowhere dense in the plane" | 1 |
| Proposition 6 | PROVED (with Theorem E of the N190 sheet as input) | 1 |

## 0. Notation
p,q >= 1 coprime, 0 < t < 1, a = t^p, b = t^q, r = t^{pq} = a^q = b^p, X = {(1-a) sum_{i<q} e_i a^i}, Y = {(1-b) sum_{i<p} f_i b^i} (e_i, f_i in {0,1}), D = X+Y,
S = C_a+C_b (compact). S_n = {sum_{k<n} r^k d_k : d_k in D}, so N_n = #S_n. Grouping the digits of C_a into blocks of length q and those of C_b into blocks of length p
gives C_a = {sum_k r^k x_k}, C_b = {sum_k r^k y_k}, hence S = {sum_{k>=0} r^k d_k : d_k in D} and
S = union over s in S_n of (s + r^n S), n >= 1.   (0.1)

## 1. Lemma 2 — PROVED
sum_{k<n+m} r^k d_k = sum_{k<n} r^k d_k + r^n sum_{k<m} r^k d_{n+k}; so every element of S_{n+m} is determined by an element of S_n and one of S_m: N_{n+m} <= N_nN_m.
By (0.1) Leb(S) <= N_n r^n Leb(S), and Leb(S) < oo. If N_n r^n < 1, then Leb(S) = 0.  QED

## 2. Theorem 1 — PROVED
**The common value.** max X = (1-a)(1+a+...+a^{q-1}) = 1-a^q = 1-r and max Y = 1-b^p = 1-r. So the two different digit words (all e_i = 1, all f_i = 0) and
(all e_i = 0, all f_i = 1) give the same element 1-r of D. There are 2^{p+q} words, hence
N_1 = #D <= 2^{p+q}-1 for all p, q, t.   (2.1)
If r < 1/(2^{p+q}-1), then N_1 r < 1 and Lemma 2 (n = 1) gives Leb(C_a+C_b) = 0.
**a, b < 1/2.** 2^{p+q}-1 >= 2*2^q-1 >= 2^q+1 > 2^q, so a^q = r < 2^{-q}, a < 1/2; in the same way b^p = r < 2^{-p}, b < 1/2.
**Dimensions.** log(1/a) = log(1/r)/q, log(1/b) = log(1/r)/p, so d_a+d_b = (p+q)log 2/log(1/r). This is >= 1 iff r >= 2^{-(p+q)}, and > 1 iff r > 2^{-(p+q)}.  QED
(Coprimality is not used here.)

## 3. Remark 1.1 — PROVED
Let sum_{k<n} r^k(x_k+y_k) = sum_{k<n} r^k(x'_k+y'_k) with digits e_{k,i}, f_{k,i} and e'_{k,i}, f'_{k,i}. Put u_{kq+i} = e_{k,i}-e'_{k,i} (0<=i<q), v_{kp+i} = f_{k,i}-f'_{k,i} (0<=i<p), all in {-1,0,1},
A(z) = sum_{j<nq} u_j z^j, B(z) = sum_{j<np} v_j z^j. Since r^k a^i = t^{p(kq+i)} and r^k b^i = t^{q(kp+i)}, the equation is
(1-t^p)A(t^p)+(1-t^q)B(t^q) = 0. As t is transcendental, this is an identity of polynomials in a variable t. The first summand contains only exponents divisible by p, the second
only exponents divisible by q; p, q are coprime, so both contain only multiples of pq: with a polynomial H,
(1-z)A(z) = H(z^q),  (1-z)B(z) = -H(z^p).
z = 1 gives H(1) = 0, H(w) = (1-w)h(w), h(w) = sum_k h_k w^k, and A(z) = h(z^q)(1+z+...+z^{q-1}), B(z) = -h(z^p)(1+...+z^{p-1}). So u_{kq+i} = h_k for all i < q and v_{kp+i} = -h_k for all
i < p, h_k in {-1,0,1}. If h_k = 0, block k is the same in both words. If h_k = 1, block k is (e;f) = (1..1;0..0) and (e';f') = (0..0;1..1), with x_k+y_k = 1-r = x'_k+y'_k; h_k = -1 is symmetric.
So x_k+y_k = x'_k+y'_k for every k: different sequences (d_k) in D^n have different sums, N_n = (#D)^n. For n = 1 the only two different words with equal sums are the two words
of part 2, so #D = 2^{p+q}-1.  QED

## 4. Theorem 3 — PROVED (all four counts confirmed; computer-assisted, exact integers)
Here t = 1/theta, r = theta^{-pq}. By Lemma 2 it is enough to show N_n < r^{-n} = theta^{pqn}. The two other claims are d_a+d_b > 1 <=> theta^{pq} < 2^{p+q} (part 2) and
(2^{p+q}-1)r > 1 <=> theta^{pq} < 2^{p+q}-1; the second implies the first.
**Exact count.** theta^{pqn} S_n consists of the numbers sum_{k<n} [sum_{i<q} e_{k,i}(theta^{E_k-pi}-theta^{E_k-p(i+1)}) + sum_{i<p} f_{k,i}(theta^{E_k-qi}-theta^{E_k-q(i+1)})], E_k = pq(n-k); all
exponents are >= 0. The minimal polynomials x^2-3x+1, x^3-2x^2-x-1, x^3-x^2-1, x^2-x-1 are monic, irreducible (degree 2 or 3, +-1 is not a root), so every such number has unique
integer coordinates in the basis 1, theta(, theta^2), and equal numbers have equal coordinates. Counting different integer vectors gives (programs in n189L_blind_code/):
| pair | N_1, N_2, ..., N_n | theta^{pqn} = r^{-n} | theta^{pq} | 2^{p+q}-1 |
|---|---|---|---|---|
| (i) | 7, 49, 327, **2145** | theta^8 > 2206 | 6.854 | 7 |
| (ii) | 7, 49, 311, 1921, 11767, **71873** | theta^12 > 74182 | 6.486 | 7 |
| (iii) | 111, 9801, **832499** | theta^36 > 933586 | 98.19 | 127 |
| (iv) | 123, **12249** | theta^20 > 15126 | 122.99 | 127 |
Method 1 (counts_zbasis.py): level by level, duplicates removed, Python integers. Method 2 (counts_bruteforce.cpp): list of all 2^{(p+q)n} words (2^12, 2^18, 2^21, 2^14), sort, count
different vectors. Method 3 (counts_numeric.py): no algebra, 400-bit real numbers; gaps inside clusters are < 2^{-397}, gaps between clusters are > 2^{-22}. All agree
with the claimed values.
**Inequalities by hand.** (i) theta = phi^2, phi = (1+sqrt5)/2: theta^8 = phi^16 = 2207-phi^{-16} > 2206 > 2145 (Lucas number L_16 = 2207); theta^2 = 7-theta^{-2} < 7.
(iv) phi^20 = 15127-phi^{-20} > 15126 > 12249 (L_20 = 15127), phi^10 = 123-phi^{-10} < 123 <= 127. (ii) 2.546 < theta < 2.547 (signs of x^3-2x^2-x-1), 2.546^12 > 74182 > 71873,
2.547^2 < 6.4873 < 7. (iii) 1.465 < theta < 1.466, 1.465^36 > 933586 > 832499, 1.466^12 < 98.54 < 127.
So N_n r^n < 1 and Leb(C_a+C_b) = 0 in all four cases, although (2^{p+q}-1)r > 1. Also a, b < 1/2, because theta^{min(p,q)} > 2: 2.618, 2.546, 1.465^3 = 3.14, phi^2 = 2.618.
Values d_a+d_b = (p+q)log 2/(pq log theta) = 1.0803, 1.1122, 1.0578, 1.0083: as claimed.  QED
(In each case n is the smallest number with N_n < r^{-n}; e.g. N_3 = 327 > theta^6 = 321.99 in (i), N_5 = 11767 > theta^10 = 11481 in (ii), N_2 = 9801 > theta^24 = 9641 in (iii).)

## 5. Lemma 5 — PROVED
From log beta/log alpha = q/p: beta^p = alpha^q. Let theta > 0 be alpha^{1/p}; then theta^q = (alpha^q)^{1/p} = beta. Choose integers u, v with up+vq = 1; then theta = alpha^u beta^v.
theta > 1 is an algebraic integer (root of x^p - alpha, alpha an algebraic integer). Let sigma be an embedding of Q(theta) into C; alpha = theta^p and beta = theta^q belong to Q(theta).
If sigma(alpha) != alpha, then |sigma(alpha)| < 1 (alpha is a PV number), so |sigma(theta)| = |sigma(alpha)|^{1/p} < 1; if sigma(beta) != beta, then |sigma(theta)| < 1 in the same way. If sigma fixes
alpha and beta, then sigma(theta) = sigma(alpha)^u sigma(beta)^v = theta. So every conjugate of theta other than theta has modulus < 1. If theta is rational, it is a rational
integer > 1, i.e. >= 2; otherwise it is a Pisot number. In both cases theta is a PV number.  QED

## 6. Proposition 4 — first two assertions PROVED; the last one ("nowhere dense in Q") is FALSE for arbitrary compact Q, PROVED in corrected form
**Step 1: only finitely many pairs (p,q) occur.** Let (a,b) = (t^p,t^q) in Q, N = p+q >= 2, r = t^{pq}; d_a+d_b = N log 2/log(1/r).
*Hypothesis of Theorem 1.* log(1/r) > log(2^N-1), so (1+eta)log(2^N-1) < N log 2, i.e. eta log(2^N-1) < -log(1-2^{-N}) <= (4/3)2^{-N} (-log(1-x) <= x/(1-x) <= 4x/3 for
0 < x <= 1/4). As log(2^N-1) >= log 3 > 1, 2^N < 4/(3 eta): finitely many (p,q). (c is not needed.)
*t = 1/theta, theta a PV number.* The PV numbers have a smallest element theta_0 = 1.3247... > 1 (C. L. Siegel, Duke Math. J. 11 (1944), 597-602); an elementary bound theta >= 1.1 is in
the remark below. c <= min(a,b) = theta^{-max(p,q)} <= theta_0^{-max(p,q)}, so max(p,q) <= log(1/c)/log theta_0. (eta is not needed.)
Let F be the finite set of these (p,q) and G_{p,q} = {(a,b) in (0,1)^2 : b = a^{q/p}}. Every point of NN lies on a curve G_{p,q}, (p,q) in F.
**Step 2: limits.** Let points of NN tend to (a,b). Q is compact, so (a,b) is in Q, a subset of (0,1/2)^2. Infinitely many of the points lie on one G_{p,q}, which is closed in (0,1)^2.
So b = a^{q/p} and log b/log a = q/p is rational. Hence the closure of NN lies in Q and in the union of the G_{p,q}, (p,q) in F.
**Step 3: nowhere dense, corrected.** The finite union of the curves is closed in (0,1)^2 and has planar measure 0, so it has no interior points: *NN is nowhere dense in the plane.*
*Correct form for Q:* NN is nowhere dense in Q (relative topology) if no nonempty relatively open subset of Q lies on the finitely many curves; in particular if Q is
the closure of its interior: an open O with O ∩ Q nonempty then meets int Q in a nonempty open planar set, which is not contained in a set of measure 0.
**Counterexample to the literal statement.** Q = {(3/8, 9/64)}: p = 1, q = 2, t = 3/8, 1/8 <= t^2 = 9/64 < 1/7, d_a+d_b = 3log 2/log(64/9) = 1.0600; with eta = 0.05, c = 1/8 all
hypotheses hold and NN = Q, which is open in Q. Without isolated points: Q = {(t,t^2) : 0.36 <= t <= 0.377} (t^2 in [0.1296,0.14213] ⊂ [1/8,1/7), d_a+d_b >= 1.0176, eta = 0.017,
c = 0.12): again NN = Q. So a condition on Q as above has to be added (or "in Q" replaced by "in the plane").

**Remark (PV numbers are >= 1.1, elementary; Siegel's method).** Let theta < 1.1 be a PV number, P its minimal polynomial, n its degree (n >= 2), P*(z) = z^nP(1/z). P != ±P*: otherwise the
inverse of every conjugate is a conjugate, so n = 2 and theta+1/theta is an integer >= 3, theta > 2.6. f = ±P/P* (sign with f(0) >= 1) has integer Taylor coefficients a_k (P*(0) = 1),
|f| = 1 on |z| = 1, and in |z| <= 1 only the simple pole 1/theta; so a_k = C theta^k+o(1), C != 0. Parseval for (1-theta z)f: a_0^2+sum_{k>=1}(a_k-theta a_{k-1})^2 = 1+theta^2 < 2.21, so a_0 = 1
and the sum over k >= 1 is theta^2 < 1.21. If a_k <= 0 < a_{k-1} for some k, this term is >= theta^2, so it is the only nonzero term, k = 1 and all later a_j = 0: impossible. So all
a_k >= 1 and a_k -> +oo. A step from i = a_{k-1} to i+l, l >= 1, costs (l-(theta-1)i)^2 >= sum of (1-m/10)^2 over the m in {i,..,i+l-1} with m <= 5 (a square of a sum of positive numbers is at
least the sum of the squares). Every m = 1,..,5 is passed at least once, so the sum is >= 0.81+0.64+0.49+0.36+0.25 > 1.21: contradiction.

## 7. Proposition 6 — PROVED (uses Theorem E of the N190 sheet and Pisot's theorem)
Let nu = mu_a*mu_b and nu^(xi) = int e^{2 pi i x xi} dnu(x) = mu_a^(xi) mu_b^(xi). supp mu_a = C_a (every cylinder has positive measure), so supp nu = C_a+C_b.
**Step 1: nu^(xi) -> 0 as |xi| -> oo.**
*Case A: 1/a is not a PV number* (or 1/b is not; same proof). Then mu_a^(xi) -> 0 (Erdős-Salem), and |mu_b^| <= 1. Proof for completeness: |mu_a^(xi)| = prod_{j>=0}|cos(pi(1-a)a^j xi)|.
Suppose |mu_a^(xi_m)| >= delta > 0 with xi_m -> +oo. Put theta = 1/a and (1-a)xi_m = lambda_m theta^{n_m}, 1 <= lambda_m < theta, n_m -> oo. From cos^2(pi u) <= exp(-sin^2(pi u)):
sum_{j=0}^{n_m} sin^2(pi lambda_m theta^j) <= 2log(1/delta). For a limit point lambda in [1,theta] of (lambda_m) this gives sum_{j>=0} sin^2(pi lambda theta^j) <= 2log(1/delta) < oo. As
|sin(pi u)| >= 2||u|| (|| . || = distance to the nearest integer), sum_j ||lambda theta^j||^2 < oo with lambda != 0. By Pisot's theorem (C. Pisot, Ann. Scuola Norm. Sup. Pisa (2) 7 (1938),
205-248; see J. W. S. Cassels, An introduction to Diophantine approximation, Chapter VIII, or R. Salem, Algebraic numbers and Fourier analysis, Chapter I) theta is a PV number: contradiction.
*Case B: 1/a and 1/b are PV numbers.* Then a and b are algebraic, d_a+d_b > 1 and log b/log a is irrational. By Theorem E nu is absolutely continuous, and nu^(xi) -> 0 by the
Riemann-Lebesgue lemma. (Only here d_a+d_b > 1 and Theorem E are used.)
**Step 2.** We may assume c < 1. Let phi >= 0 be a smooth function on R/Z with integral 1, supported in [-c/3,c/3] modulo 1; A = sum_{k != 0}|phi^(k)| < oo. Choose T_0 > 0 with
|nu^(xi)| <= 1/(A+1) for |xi| >= T_0. Let T >= T_0 and let I be an interval of length c with centre x_0. Since |kT| >= T_0 for integers k != 0,
int phi(Tx-x_0) dnu(x) = 1+sum_{k != 0} phi^(k)e^{-2 pi i k x_0} nu^(kT) >= 1-A/(A+1) > 0.
So there is x in supp nu = C_a+C_b with phi(Tx-x_0) > 0, i.e. Tx lies in x_0+[-c/3,c/3]+Z, a subset of I+Z. Thus T(C_a+C_b)+Z meets I. T_0 depends only on a, b, c.  QED

## 8. Remarks (finished 2026-12-29 21:32 PST)
- Only one correction is needed: the last clause of Proposition 4 (part 6, Step 3).
- Inputs that are quoted and not proved here: Theorem E (Case B of Proposition 6), Pisot's theorem (Case A), Siegel's smallest PV number (Proposition 4; replaced by the elementary
  bound 1.1 in the remark there). Theorem E itself was not checked.
- Theorem 1 uses only the coincidence max X = max Y = 1-r; in Theorem 3 there are more coincidences because theta is a PV number (N_n < N_1^n).
- log b/log a = q/p is rational in Theorems 1 and 3, so there is no conflict with Theorem E.
- Not checked: novelty and priority.
- Second reading of all parts done (2026-12-29 21:32 PST); no further change.
