Curated by Paata Ivanisvili

# N133, constructor A, Part II: a weak form of the local statement (LF'); beta* <= 19/10 [proved]

(Written Tuesday 29 December 2026, evening PT. Uses the definitions of Part I, `part1_reduction_A.md`, Section I.0.)

## II.0 Statement

> **Theorem L.** For every eps in (0,1/100] there is C_eps such that
>   F(n,rho) = min{ 6n + 6, C_eps n^{2 eps} ( (n rho + 1)^{7/10} n^{9/10} + (n rho + 1)^{7/5} n^{4/5} ) }
> is admissible (in the sense of (LF'), Part I, Section I.0).

> **Theorem 1 (beta* < 2).** For every eps > 0 there is C(eps) with log C(E,Lambda) <= C(eps) (R/mu(E))^{19/10 + eps} for all R >= 1, all Lambda in Z with R(Lambda) <= R and all measurable E, mu(E) > 0.
> So beta* <= 19/10.

*Proof of Theorem 1 from Theorems R and L.* Let n = R/mu(E) and N = n rho. For 1/(K_2 n) <= rho <= 1/500, F([16n], 3 rho)/rho is at most C min{n, n^{2eps}(1+N)^{7/10} n^{9/10}} n/N + C min{n, n^{2eps}(1+N)^{7/5} n^{4/5}} n/N.
The first term is <= C n^{19/10+2eps}. The second one is <= C n^{9/5 + 2 eps} for N <= 1, and for N >= 1 it is <= C n^{2eps} min{n^2/N, N^{2/5} n^{9/5}} <= C n^{2eps} n^{13/7} (consider N <= n^{1/7} and N >= n^{1/7}).
So Phi_F(2n) <= C n^{19/10 + 2 eps} log(en), and Theorem R gives the claim (with 3 eps in place of eps). #

*Cited results.* (TN) Nazarov's Turan lemma [N93, Theorem 1.5], see I.0. (UP) Nazarov's uncertainty principle [N93]: there is an absolute constant A_0 with
int_R |g|^2 <= A_0 e^{A_0 |S||Sigma|} ( int_{R \ S} |g|^2 + int_{R \ Sigma} |hat g|^2 ) for all g in L^2(R) and all measurable S, Sigma of finite measure.

## II.1 Two general facts on exponential sums

**Lemma N (Nikolskii).** Let Q in E_n, J an interval of length l, y in the middle half of J. Then |Q(y)|^2 <= C n (1/l) int_J |Q|^2.
*Proof.* Let x_0, ..., x_P be independent and uniform in [0,l/4], P = 4n, and let v(x) = (e(lambda_j x))_j in C^n. The space of the a in C^{P+1} with sum a_k v(x_k) = 0 has codimension <= n. As in Lemma A of Part I (projections of the unit
vectors), for all but 2n of the indices i there are b_k with v(x_i) = sum_{k != i} b_k v(x_k), sum|b_k|^2 <= 1. By symmetry this holds for i = 0 with probability >= 1/2, and then Q(y) = sum_{k>=1} b_k Q(y - x_0 + x_k).
So |Q(y)|^2 <= 2 E sum_k |Q(y-x_0+x_k)|^2, and y - x_0 + x_k is in J and has a density <= 4/l. #

**Lemma DS (Remez with a solid exceptional set).** There is an absolute constant C_1 with the following property. Let P in E_m, m >= 1, I a bounded interval, 0 < w <= |I|/8, V in I such that I \ V is a finite union of closed intervals of
length >= w, |P| <= 1 on I \ V, and |V + [-w,w]| <= v|I|, v <= 1/2. Let 0 < kappa <= 1/4, Lam = log_2(8|I|/w), u = m v Lam/kappa. Then
  log|P(x)| <= C_1 Lam^2 (1+u)^2 + C_1 Lam log(em)   for all x in I with dist(x, bd I) >= kappa |I|.

*Proof.* Let c_7 > 0 be a small absolute constant. If v >= c_7 kappa/Lam, then m <= u/c_7, and (TN) gives log|P| <= 7m on I. So let v < c_7 kappa/Lam, V not empty, P not 0, l = log|P|. We have 2w <= v|I|.

(1) *Induction over the lengths of the components.* k_0 = ceil(Lam) <= 2 Lam. Let V_0 = V and, for k >= 1, let V_k be the union of the components J of V with |J| >= 2^k w. V_{k_0} is empty. Let I_k = {x in I : dist(x,bd I) >= kappa|I| k/k_0},
rho_0 = kappa|I|/(4k_0) (so I_{k+1} is at distance 4 rho_0 from the complement of I_k). Let g* = C_8 Lam (1+u)^2 + C_8 log(em). *Claim: |P| <= e^{k g*} on I_k \ V_k for k = 0,...,k_0.* For k = k_0 this is the lemma (C_1 = 2C_8). k = 0 is
the hypothesis. Let it hold for k, h = k g*, and let x in I_{k+1} \ V_{k+1}. If x is not in V_k, there is nothing to prove. Otherwise x lies in a component J = (a,b) of V_k with d = b - a < 2^{k+1} w. Since |J| <= v|I|, w <= v|I| and
v|I| <= 8 c_7 rho_0, J and its w-neighbourhood lie in I_k, a, b are not end points of I, and [a-w,a], [b,b+w] are contained in I \ V. So l <= 0 <= h there. Let max_J l = h + g; we have to show that g <= g*. We suppose that g > g*.

(2) *A point with a kink.* Choose alpha in [a-w, a-w/2] and omega in [b+w/2, b+w] with P(alpha), P(omega) not 0. Let psi be the least concave majorant of l on [alpha,omega], Z = {psi = l} the contact set; alpha, omega in Z, and psi is affine on the
components of the complement of Z. l attains its maximum h+g at a point y_0 in J, and psi(y_0) = h+g = max psi. By reflection we may assume y_0 - alpha <= omega - y_0. Let w' = a - alpha in [w/2,w]; for y in [alpha,y_0) let b(y) = psi'(y+) >= 0 be the right
derivative, b(y_0) := 0; b is nonincreasing and right-continuous. Let x_i = alpha + 2^{i-1} w' as long as this is < y_0 (i = 0,1,...,i_1 - 1) and x_{i_1} = y_0; so x_1 = a, i_1 <= Lam, x_{i+1} - x_i <= 2^{i-1} w'. Put kap_i = b(x_i) - b(x_{i+1}) >= 0.
 First, psi(x_0) <= h + b(x_0) w'/2: let z be the last contact point <= a; l(z) <= h. If z >= x_0, then psi(x_0) <= psi(z) = l(z) <= h. If z < x_0, then psi is affine from z to the next contact point, which is > a, and psi(x_0) = l(z) + b(x_0)(x_0 - z).
 Hence g <= b(x_0)w'/2 + sum_i b(x_i)(x_{i+1}-x_i) <= 2 w' sum_i 2^{i-1} b(x_i) <= 2w' sum_i 2^i kap_i, because b(x_i) = sum_{i' >= i} kap_{i'}. Let i_* = Lam + 8 and g_1 = g/(2 i_*). There is an i with 2^i w' kap_i >= g_1; let j be the largest one,
 lam = 2^{j-1} w'. Then 2^i w' kap_i < g_1 for i > j, so b(x_{j+1}) < g_1/(2^j w') = g_1/(2 lam), and b(x_i) <= 2 g_1/(2^i w') for i > j.
 Let M_1 = floor((g_1/32)^{1/2}) (>= 2, if C_8 is large), del = lam/M_1. Divide (x_j, x_{j+1}] (its length is <= lam) into M_1 half-open intervals of equal length (<= del). As kap_j >= g_1/(2 lam), at least one of them, (q_1,q_2], satisfies
 b(q_1) - b(q_2) >= g_1/(2 lam M_1); take the last one with this property. Then b(q_1) - b(q_2) >= 16/del, and b(q_2) <= b(x_{j+1}) + M_1 g_1/(2 lam M_1) <= g_1/lam. Let b_0 = b(q_2) + 8/del. So b(q_1) >= b_0 + 8/del and
 b_0 lam <= g_1 + 8 M_1 <= 2 g_1 <= g/8.                                                                                                                                                 (1)
 Let y* = inf{y >= q_1 : psi'(y+) <= b_0}. By right continuity q_1 < y* <= q_2 (at y_0 the right derivative is <= 0). y* is a contact point: otherwise psi would be affine near y* and psi'(y+) <= b_0 for some y < y*. So l(y*) = psi(y*). For y in [q_1,y*) the
 slope is > b_0, for y < q_1 it is >= b_0 + 8/del, for y in [y*,q_2) it is <= b_0, for y >= q_2 it is <= b_0 - 8/del, and |y* - q_1|, |y* - q_2| <= del. So, with del' = 2 del, for all integers k different from 0 with y* + k del' in [alpha,omega],
  l(y* + k del') <= psi(y* + k del') <= l(y*) + b_0 k del' - 8|k|.                                                                                                                         (2)
 Moreover psi(y_0) - psi(y*) <= b_0 lam + sum_{i>j} b(x_i) 2^{i-1} w' <= g/8 + i_* g_1 = 5g/8, so
  l(y*) >= h + 3g/8.                                                                                                                                                                        (3)
 The distances of y* from alpha and omega are at least x_j - alpha = lam (for omega use omega - y_0 >= y_0 - alpha). Let q = floor(M_1/2) >= 1. Then q del' <= lam, so (2) can be used for |k| < q.

(3) *Random translates.* Let L = omega - alpha <= d + 2w. The set V_k + [-L,L] has measure <= 7v|I|: for k = 0, L <= 4w and V + [-4w,4w] is the union of four translates of V + [-w,w]; for k >= 1, L <= 3 * 2^k w, and V_k consists of intervals of length
 >= 2^k w and total length <= v|I|. Let X_1, X_2, ... be independent and uniform in [0,rho_0]. X_b - X_{b'} has a density <= 1/rho_0. If [alpha,omega] + X_b - X_{b'} meets V_k, then X_b - X_{b'} lies in V_k + [-L,L] - alpha. So this happens with probability
 <= v_* := 7v|I|/rho_0 = 28 v k_0/kappa <= 56 c_7 <= 1/8. Take B_0 = ceil(1/(4v_*)) points; the mean number of ordered pairs (b,b'), b != b', for which it happens is <= B_0(B_0-1)v_* <= B_0/4. So we can fix the points and omit at most B_0/4 of them such that it
 does not happen for the remaining B_1 >= 3B_0/4 >= 1/(8 v_*) points. The intervals [alpha,omega] + X_b - X_{b'} are contained in I_k (c_7 small). Hence |P| <= e^h on them for b != b'.

(4) *Rank.* Consider the square matrix with rows (b,r), columns (b',s), 0 <= r,s < q, and the entries P( (X_b + r del') + (y* - X_{b'} - s del') ). As P in E_m, its rank is <= m. Multiply the row (b,r) by e^{-b_0 r del'} and the column (b',s) by e^{b_0 s del' - l(y*)}.
 The diagonal entries have now modulus 1. For b = b' the entries have modulus <= e^{-8|r-s|} by (2). For b != b' they have modulus <= e^{h - l(y*) + b_0 q del'} <= e^{-3g/8 + g/8} = e^{-g/4} by (3) and (1). If B_1 q > m, take a principal submatrix of size m+1. Its rows
 satisfy: sum of the moduli of the off-diagonal entries <= 2 sum_{k>=1} e^{-8k} + (m+1)e^{-g/4} < 1, if g >= 4 log(8m). So it is invertible, a contradiction. Hence B_1 q <= m, q <= 8 m v_* <= 448 u, M_1 <= 900(1+u), g_1 <= C(1+u)^2, g <= C Lam (1+u)^2. This is a
 contradiction to g > g*, if C_8 is large enough. ###

## II.2 The setting

It is enough to prove: for n >= n_0(eps), p in E_n, W = [-1/2,1/2], H in 5W = [-5/2,5/2], |H| <= 5 rho, |p| <= 1 on 5W \ H, the number T = log sup_W |p| is at most F(n,rho). (Translate and dilate; for n < n_0(eps) and for the first term in the minimum use (TN):
|5W\H| >= 4.95 gives sup_{5W}|p| <= 320^{n-1} <= e^{6n}.) Let N = n rho + 1. If N > n^{1/5}, the second term in the minimum is >= n; so let N <= n^{1/5}. n >= n_0(eps) is tacitly used in all inequalities between powers of n and logarithms. Let
  D = N^{2/5} n^{4/5 + 2 eps},  D_0 = N^{2/7} n^{6/7 + 2 eps},  D <= D_0 <= n.
From (TN) on [-5/2-|x|, 5/2+|x|]:   |p(x)| <= (320(1+|x|))^n for all real x.                                                                                                                (4)

*Scales and clusters.* B = n^{20}, w_k = B^{-k}, xi_k = B^{k+1/2} (k >= 0). Let lambda_1 < lambda_2 < ... be the frequencies of p. P_k is the partition of {lambda_j} in which neighbours lambda_j, lambda_{j+1} belong to the same class if and only if
lambda_{j+1} - lambda_j <= xi_k. For a class gamma let P_gamma be the part of p with the frequencies in gamma, m_gamma = #gamma; so p = sum_{gamma in P_k} P_gamma. conv(gamma) has length <= n xi_k, and different classes of P_k have a distance > xi_k.
P_{k+1} is coarser than P_k. For k >= 1 let s_k be the number of j with xi_{k-1} < lambda_{j+1} - lambda_j <= xi_k; sum s_k <= n - 1.

**Lemma 1.** (a) Let gamma in P_k, y in [-5/2,5/2], 0 < r <= 1/2, [y-r,y+r] in 5W, r xi_k >= n^4. Then |P_gamma(y)| <= C_2 log(en) sup_{[y-r,y+r]}|p| + e^{-n^2}. (b) |P_gamma(y)| <= (C_3(1+|y|))^n for all real y.
*Proof.* Let theta >= 0 be a smooth even function with support in [-1/2,1/2], integral 1 and |hat theta(t)| <= C e^{-3|t|^{1/2}} (Gevrey class). Let conv(gamma) = [a',b'], xi = xi_k, and let psi be the inverse Fourier transform of chi_{[a'-xi/2,b'+xi/2]} * (xi^{-1}theta(./xi)). This symbol
is 1 on gamma and 0 on the other frequencies, so P_gamma = p * psi; and |psi(t)| <= C min(2n xi, 1/|t|) e^{-3(xi|t|)^{1/2}}, so ||psi||_1 <= C log(en). The part |t| <= r of the convolution gives the first term. For |t| > r we have (xi|t|)^{1/2} >= n^2 (|t|/r)^{1/2} >=
n^2 max(1,(2|t|)^{1/2}) >= n log(320(4+|t|)), so by (4) the rest is at most the integral of (C/|t|)e^{-2(xi|t|)^{1/2}} over |t| > r, which is <= e^{-n^2}. (b): the same with r = 1, using 1+|y|+|t| <= (1+|y|)(1+|t|) and xi_k >= n^{10}. #

**Lemma 2 (few clusters, small density).** There are absolute constants m_*, C_4 with the following property. Let x in [-2,2], 0 < w <= 1/10, let Q in E_n have its frequencies in N_0 >= 1 intervals of length <= 1/w, a real, d >= 0, m an integer, m >= m_*, m >= 16nw. Suppose
 (i) |Q| <= e^a on [x-w,x+w] \ H and |H cap [x-w,x+w]| <= 2dw;  (ii) |Q(y)| <= e^{a+m/2}(|y-x|/w)^m for w <= |y-x| <= 1;  (iii) |Q(y)| <= e^{a+m/2} w^{-m} e^{4n}|y-x|^{6n} for |y-x| >= 1.
Then sup_{[x-w/4,x+w/4]} |Q| <= C_4 n^{1/2} e^{a + C_4 d N_0 m}.
*Proof.* For an integer M >= 1 let phi_M(t) = c_M (sin(4 pi t)/(4 pi t))^{2M}, int phi_M = 1; hat phi_M is supported in [-4M,4M], c_M <= C M^{1/2}. Let eta_M = chi_{[-3/4,3/4]} * phi_M. Then 0 <= eta_M <= 1, hat eta_M is supported in [-4M,4M], and for M >= m_*:
eta_M >= 1/2 on [-1/2,1/2], eta_M(t) <= C M^{1/2}(pi|t|)^{-2M} <= e^{-M}|t|^{-2M} for |t| >= 1 (as |t| - 3/4 >= |t|/4). Let g(y) = Q(y) eta_m((y-x)/w) eta_{4n}(y-x). The spectrum of g is contained in the
(4m/w + 16n)-neighbourhood Sigma of the N_0 intervals, |Sigma| <= N_0(1 + 8m + 32nw)/w <= 11 N_0 m/w. Let S = H cap [x-w,x+w]. Outside of S: |g| <= e^a on [x-w,x+w]; for w <= |y-x| <= 1, |g| <= e^{a-m/2}(|y-x|/w)^{-m}; for |y-x| >= 1, |g| <= e^{a-m/2} w^{m} |y-x|^{-2n}. Hence
int_{R\S}|g|^2 <= C w e^{2a}, and (UP) gives int |g|^2 <= C w e^{2a} e^{22 A_0 d N_0 m}. On [x-w/2,x+w/2] we have |g| >= |Q|/4. Use Lemma N. #

*The typical point.* Let c_1 > 0 be a small absolute constant and C_6 a large one, rho' = N/n (>= rho, >= 1/n), and for k >= 1
  m_0(k) = ceil( C_6 (D + n/(k+1)) ),  N_1(k) = c_1 D/(rho' m_0(k)).
We define integers k_1 < k_2 < ... by k_1 = 1 and: if s_{k_i} + s_{k_i+1} + ... <= N_1(k_i)/8 (sum over all l >= k_i), then the round i is the last one. Otherwise let k_i' >= k_i - 1 be the largest integer with sum_{l=k_i}^{k_i'} s_l <= N_1(k_i)/8, and k_{i+1} = max(k_i',k_i) + 1.
In this case sum_{l=k_i}^{k_{i+1}} s_l > N_1(k_i)/8; every l occurs in at most two of these sums, so
  sum over all rounds i except the last one of N_1(k_i) <= 16 n.                                                                                                                             (5)
N_1(k) >= N_1(1) >= c D/N >= 8. So there are at most 2n+1 rounds. The numbers k_i do not depend on the point x that we choose now. Let K = {0} cup {k_i} cup {k_{i+1} - 1}.
**Lemma 3.** There is a point x in W \ H such that
 (T1) |H cap [x-r,x+r]| <= C_5 rho r for 0 < r <= 2;
 (T2) |P_gamma(x)| >= e^{-m_gamma n^eps} sup_{[x-2w_k,x+2w_k]} |P_gamma| for all k in K and all gamma in P_{k+1} cup P_{k-1} (P_{-1} := empty).
*Proof.* By the maximal theorem (T1) fails for x in a set of measure <= 1/4, if C_5 is large. Let k in K, gamma as in (T2), I an interval of length w_k. The set G' of the x in I with |P_gamma(x)| < e^{-m_gamma n^eps} sup_{5I}|P_gamma| has measure <= 1580 e^{-n^eps} w_k by (TN). So (T2) fails on a
subset of W of measure <= C n^2 e^{-n^eps} <= 1/8. And |H| <= 5 rho <= 1/20. #

*We fix this x* and put u_k = log sup_{[x-w_k,x+w_k]}|p|, k >= 0. This is a nonincreasing sequence; T <= u_0 <= 6n; and u_k -> log|p(x)| <= 0 as k -> infinity.

## II.3 No steep steps

**Lemma 4.** (a) If u_0 >= 4 D_0, then u_1 >= u_0 - D_0. (b) Let k in K, k >= 1, u_k >= 4D, and
  (G) u_j <= u_k + 6D(k-j+1) for 1 <= j <= k.
Then u_{k+1} >= u_k - D.

*Proof of (b).* Let M = e^{u_k} and suppose that u_{k+1} < u_k - D.

*Step 1.* Let gamma in P_{k+1}. As w_{k+1} xi_{k+1} = n^{10}, Lemma 1 gives |P_gamma(x)| <= C_2 log(en) e^{u_{k+1}} + e^{-n^2} <= 2 C_2 log(en) M e^{-D}. By (T2), sup_{[x-2w_k,x+2w_k]}|P_gamma| <= e^{m_gamma n^eps} 2C_2 log(en) M e^{-D}. Let G be the set of the gamma in P_{k+1} for which this supremum is
>= M e^{-D/2}. They satisfy m_gamma n^eps >= D/3; so N_0 := #G <= 3 n^{1+eps}/D. Let Q = sum_{gamma in G} P_gamma. Then |p - Q| <= n M e^{-D/2} on [x-2w_k,x+2w_k]. (If G is empty, this contradicts the definition of M.)

*Step 2.* Let w = w_{k+2}, m = m_0(k), I_0 = [x - (7/5)w_k, x + (7/5)w_k], d_0 = D/(8 C_4 N_0 m), and let z in I_0 with |H cap [z-w,z+w]| <= 2 d_0 w. *Then |p| <= M e^{-D/4} on [z-w/4,z+w/4].* To see this we apply Lemma 2 to Q at the point z with e^a = 2nMe^{-D/2} (a >= 0). The classes in G have convex hulls of
length <= n xi_{k+1} = n B^{-1/2}/w <= 1/w. (i) holds, because |Q| <= 1 + nMe^{-D/2} off H. (ii): let s = |y-z|, w <= s <= 1. If s <= w_k/5, then |y-x| <= 2w_k, 2w_k <= w_{k-1}, and |Q(y)| <= e^{u_{k-1}} + nMe^{-D/2}, where u_{k-1} <= u_k + 12D (k >= 2) or u_0 <= 6n (k = 1); this is <= e^{a+m/2}, if C_6 is
large. If s > w_k/5 and 9s <= 1, let j be the largest index with w_j >= 9s; j <= k. Then [y-s,y+s] is contained in [x-9s,x+9s], and Lemma 1(a) with r = s gives |Q(y)| <= n C_2 log(en) e^{u_j} + 1. As w_{j+1} < 9s, s/w >= B^{k+1-j}/9. For j >= 1 (G) shows that log|Q(y)| <= a + 7D(k-j+1) + 3 log n <=
a + m(k+1-j) <= a + m log(s/w). For j = 0 we have log|Q(y)| <= 7n and m log(s/w) >= m(k+1) >= C_6 n. If 9s > 1, Lemma 1(b) gives log|Q(y)| <= Cn, and again m log(s/w) >= m(k+1) >= C_6 n. (iii) follows from Lemma 1(b), because w^{-m} >= e^{C_6 n}. Also m >= 16nw. So Lemma 2 gives
|Q| <= C_4 n^{1/2} 2nMe^{-D/2+D/8} <= (1/2)Me^{-D/4} on [z-w/4,z+w/4], and the claim follows.

*Step 3.* Let Bad be the set of the z in I_0 with |H cap [z-w,z+w]| > 2 d_0 w. By Fubini's theorem and (T1), |Bad| <= |H cap [x-(3/2)w_k,x+(3/2)w_k]|/d_0 <= 2C_5 rho w_k/d_0. Let G_1 be the closure of the union of the sets [z-w/4,z+w/4] cap I_0 over all z in I_0 \ Bad, and V = I_0 \ G_1. G_1 is a finite union of closed intervals of length
>= w/4, |p| <= Me^{-D/4} on G_1. If y in V and |t| <= w/8, then y+t is in Bad or outside of I_0; so |V + [-w/8,w/8]| <= |Bad| + w =: v|I_0|. We have
  n v <= C n rho N_0 m/D + 1 <= C N n^{1+eps}(D + n)/D^2 + 1 <= C N n^{2+eps}/D^2 = C N^{1/5} n^{2/5 - 3 eps},
in particular v <= 1/2. We use Lemma DS for P = p e^{D/4}/M in E_n, I = I_0, w/8 in place of w and kappa = 1/10; here Lam <= C log n. On [x-w_k,x+w_k] we get log|p| <= log M - D/4 + C log^4(n) (1+nv)^2 + C log^2 n <= log M - D/4 + C log^4(n) N^{2/5} n^{4/5 - 6 eps} < log M - D/8.
This contradicts the definition of M.

*Proof of (a).* Let U(r) = log sup_{[x-r,x+r]}|p|, 1 <= r <= 7/5; U(1) = u_0, U <= 6n. Let J_0 = ceil(12n/D_0) and r_i = 1 + 2i/(5J_0). There is an i < J_0 with U(r_{i+1}) <= U(r_i) + D_0. Put R_0 = r_i, kap' = 2/(5J_0), M = e^{U(R_0)} >= e^{u_0}. Suppose that u_1 < u_0 - D_0. We argue as in (b), with D_0 in place of D and k = 0:
Step 1 gives a set G in P_1 of N_0 <= 3n^{1+eps}/D_0 classes with |p-Q| <= nMe^{-D_0/2} on [x-2,x+2]. In Step 2 let w = w_2, m = ceil(C_6 n), I_0 = [x-R_0-kap'/2, x+R_0+kap'/2]. For z in I_0, (ii) holds for |y-z| <= kap'/2, because |p(y)| <= Me^{D_0} there, and for kap'/2 < |y-z| <= 1, because log|Q(y)| <= Cn by Lemma 1(b) and
log(|y-z|/w) >= log(kap' B^2/2) >= 1. In Step 3, Lemma DS is used with kappa = c D_0/n. Here n v <= C N n^{2+eps}/D_0^2, and the loss is at most C log^4(n) (1 + (n/D_0) N n^{2+eps}/D_0^2)^2 <= C log^4(n) N^2 n^{6+2eps}/D_0^6 = C log^4(n) D_0 n^{-12 eps} < D_0/8. So sup_{[x-R_0,x+R_0]}|p| < M, a contradiction. #

## II.4 Many relevant clusters, and one of them survives

**Lemma 5.** Let k = k_i be the beginning of a round, u_k >= 4D, and let (G) hold for k. Then the set of the classes beta in P_{k-1} with sup_{[x-w_k,x+w_k]}|P_beta| >= e^{u_k - 2D} has at least N_1(k) elements.
*Proof.* Let N_0 be their number and Q the sum of their P_beta; |p-Q| <= n e^{u_k-2D} on [x-w_k,x+w_k], so N_0 >= 1. We use Lemma 2 for Q at the point x with w = w_k, m = m_0(k), e^a = 2n e^{u_k - 2D} (a >= 0), d = C_5 rho/2. The convex hulls have length <= n xi_{k-1} = nB^{-1/2}/w_k. (ii): let s = |y-x|, w_k <= s <= 1, and
s' = max(s, n^{14} w_k); so s' xi_{k-1} >= n^4. If 2s' <= 1, let j be the largest index with w_j >= 2s'; j <= k-1, and Lemma 1(a) with r = s' gives |Q(y)| <= n C_2 log(en)e^{u_j} + 1. If j = k-1 >= 1, then u_j <= u_k + 12D and this is <= e^{a+m/2}. If 1 <= j <= k-2, then w_{j+1} < 2s' = 2s, s/w_k >= B^{k-j-1}/2, and
u_j - u_k + 3D <= 6D(k-j+1) + 3D <= m (k-j-1) <= m log(s/w_k). If j = 0, then log|Q(y)| <= 7n; for k = 1 use m/2 >= C_6 n/4, for k >= 2 use m log(s/w_k) >= m(k-1) >= C_6 n/3. If 2s' > 1, then log|Q(y)| <= Cn by Lemma 1(b), and m log(s/w_k) >= mk >= C_6 n/2 for k >= 1 (as s = s' > 1/2). (iii) as before. So
sup_{[x-w_k/4,x+w_k/4]}|Q| <= C_4 n^{1/2} e^{a + C_4 C_5 rho N_0 m/2}. If N_0 < N_1(k), the last exponent is <= a + D/4 (c_1 small), and u_{k+1} <= log sup_{[x-w_k/4,x+w_k/4]}|p| <= u_k - (3/2)D. This contradicts Lemma 4(b). #

**Lemma 6.** Let k = k_i be as in Lemma 5, and let k' >= k be such that sum_{l=k}^{k'} s_l <= N_1(k)/8. Then u_{k'} >= u_k - 3D.
*Proof.* A class beta in P_{k-1} is also a class of P_{k'} unless one of the two gaps next to it is <= xi_{k'}. At most sum_{l=k}^{k'} s_l of the gaps between classes of P_{k-1} have this property. So at least (3/4)N_1(k) of the classes of Lemma 5 belong to P_{k'}, and one of them, beta, has m_beta <= 2n/N_1(k) <= C N m_0(k)/D <= C N n/D
frequencies; m_beta n^eps <= C N^{3/5} n^{1/5 - eps} <= D/2. By (T2), |P_beta(x)| >= e^{u_k - 2D - D/2}, and by Lemma 1(a) (w_{k'} xi_{k'} = n^{10}), |P_beta(x)| <= C_2 log(en) e^{u_{k'}} + e^{-n^2}. #

## II.5 End of the proof of Theorem L

If u_0 < 4D_0, then T <= 4D_0. Let u_0 >= 4D_0; then u_0 <= u_1 + D_0 by Lemma 4(a). *Claim: as long as u_{k_i} >= 10D, the round i is not the last one, and u_l >= u_{k_i} - 4D for k_i <= l <= k_{i+1}.*
We prove it by induction on i, together with (G) for k = k_i and k = k_{i+1}-1. If the claim holds for the rounds before i, then (G) holds for k = k_i, since at most k-j+1 rounds meet the steps between j and k. Lemma 4(b) at k_i gives u_{k_i+1} >= u_{k_i} - D. If the round is the last one, Lemma 6 holds for all k' >= k_i, and
0 >= log|p(x)| >= u_{k_i} - 3D, a contradiction. So the round is not the last one. For k_i <= l <= k_i' Lemma 6 gives u_l >= u_{k_i} - 3D. So with k'' = k_{i+1} - 1 = max(k_i',k_i) we have u_{k''} >= u_{k_i} - 3D >= 7D, (G) holds for k'', and Lemma 4(b) at k'' gives u_{k_{i+1}} >= u_{k_i} - 4D.

Let I be the number of rounds with u_{k_1}, ..., u_{k_I} >= 10D (they are finitely many, and none of them is the last round). Then u_1 = u_{k_1} <= 4D I + 10D. By (5) and k_i >= i,
  16n >= sum_{i<=I} N_1(k_i) >= c (n/N) sum_{i<=I} min{1, D i/n}.
So I <= C max{N, (Nn/D)^{1/2}}. Therefore
  T <= u_0 <= D_0 + 10D + C D N + C (N n D)^{1/2} <= C n^{2 eps}( N^{7/5} n^{4/5} + N^{7/10} n^{9/10} ),
because D_0 = N^{2/7}n^{6/7+2eps} <= N^{7/10} n^{9/10 + 2 eps}. As (1/|W|) int_W |p|^2 <= e^{2T}, Theorem L is proved. ###

## II.6 Remarks

* What limits the exponent: (a) the loss (nv)^2 in Lemma DS (a loss ~ nv would give D ~ (Nn)^{1/2} for large k); (b) the unknown growth of p outside of 5W (the term n/(k+1) in m_0(k)); (c) one round costs D although it uses up only ~ n/N frequency gaps.
* No separation of scales is assumed. The mechanism is: one typical point x; the supremum over windows around x can only decrease if either many frequency gaps are met (they are used up) or a step is "steep"; steep steps are impossible, because a steep step means that only few clusters are large,
 and few clusters cannot be concentrated on a set of density rho except on a very small portion of the window, for which Lemma DS applies.
