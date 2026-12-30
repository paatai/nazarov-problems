Curated by Paata Ivanisvili

# N133, constructor A, Part III: the local statement (LF') with exponent one; beta* = 1

(Written Tuesday 29 December 2026, from 19:50 PT. Uses only the definitions of Part I, `part1_reduction_A.md`, Section I.0. Independent of Part II.)

## III.0 Statement

> **Theorem L1.** There is an absolute constant C such that F(n,rho) = C (n rho + 1) log^{17}(en) is admissible (in the sense of (LF'), Part I, Section I.0).

> **Theorem 2.** There is an absolute constant C such that log C(E,Lambda) <= C (R/mu(E)) log^{20}(2eR/mu(E)) for all R >= 1, all Lambda in Z with R(Lambda) <= R and all measurable E in T with mu(E) > 0. So beta* <= 1, and with the known lower bound beta* = 1.

*Proof of Theorem 2 from Theorem R (Part I) and Theorem L1.* Let n = R/mu(E). For 1/(2 K_2 n) <= rho <= 1/500 we have F([32n],3rho)/rho <= C log^{17}(32en)(96 n + 1/rho) <= C n log^{17}(2en), and log(2en)/rho <= 2K_2 n log(2en). So Phi_F(2n) <= C n log^{17}(2en). #

*Cited results.* (TN) Nazarov's Turan lemma [N93, Theorem 1.5]: sup_I |p| <= (316|I|/|G|)^{n-1} sup_G |p| for p in E_n, G in I measurable, |G| > 0. (UP) Nazarov's uncertainty principle [N93]: there is an absolute constant A_0 with
int_R |g|^2 <= A_0 e^{A_0 |S||Sigma|} ( int_{R \ S} |g|^2 + int_{R \ Sigma} |hat g|^2 ) for all g in L^2(R) and all measurable S, Sigma of finite measure.
(PL) For an entire function A of exponential type <= sigma, bounded on R, A not 0, and z = xi + i eta, eta not 0:  log|A(z)| <= sigma |eta| + (|eta|/pi) int_R log|A(t)| ((t-xi)^2 + eta^2)^{-1} dt.
[For eta > 0, A(z)e^{i sigma z} is bounded in the upper half-plane by the Phragmen-Lindelof theorem, and log|F| is at most the Poisson integral of its boundary values for every bounded analytic F, F not 0.]

*Exponential polynomials.* E*_q is the set of all functions sum_j Q_j(y) e(lambda_j y) with different real lambda_j and polynomials Q_j, sum_j (deg Q_j + 1) <= q. Such a function lies in a translation invariant space V in E*_q with dim V = q (if necessary, add exponentials),
and it is a locally uniform limit of elements of E_q (y^k e(lambda y) is the limit of ((e(eta y) - 1)/(2 pi i eta))^k e(lambda y), eta -> 0). So (TN) holds for E*_q (exponent q-1). Notation: [z +- r] = [z-r,z+r]; C, c, C_1, ... are positive absolute constants.

## III.1 A linear Remez lemma

**Lemma 1 (Nikolskii).** Let V be a translation invariant space of continuous functions on R, dim V = q, f in V, l > 0. Then |f(y)| <= C (q/l) int_{[y +- l]} |f| and |f(y)|^2 <= C (q/l) int_{[y +- l]} |f|^2.
*Proof.* Let phi: R -> C^q be a basis of V, x_0, ..., x_P independent and uniform in [0,l], P = 4q. The space A of the a in C^{P+1} with sum_k a_k phi(x_k) = 0 has codimension <= q, and sum_k a_k f(z + x_k) = 0 for all z and all a in A, because f(z + .) in V. Let Pi be the orthogonal
projection onto A, u_i the unit vectors. sum_i <Pi u_i,u_i> = dim A >= P+1-q and all terms are <= 1, so <Pi u_i,u_i> >= 1/2 for all but at most 2q indices i. For such an i, dividing Pi u_i by its i-th coordinate, f(z+x_i) = sum_{k != i} b_k f(z+x_k) for all z, sum|b_k|^2 <= 1. By symmetry
this happens for i = 0 with probability >= 1/2; with z = y - x_0 we get |f(y)|^s <= sum_{k>=1} |f(y - x_0 + x_k)|^s for s = 1 and s = 2. Take expectations; y - x_0 + x_k lies in [y +- l] and has a density <= 1/l. #

**Lemma 2 (two-sided extension).** Let 1 <= m <= D, a in C^{m+1}, sum|a_k|^2 = 1, u: {0,...,D} -> C, g(i) = sum_{k=0}^m a_k u(i+k) for 0 <= i <= D-m. If |u(i)| <= 1 for 0 <= i < m and for D-m < i <= D, then |u(i)| <= (C D/m)^{2m} D (1 + sum_i |g(i)|) for all i.
*Proof.* Let Q(z) = sum a_k z^k, m_0 = deg Q, let z_1..z_b be its zeros in the closed unit disc and zeta_1..zeta_{b'} the other ones, b + b' = m_0. Q = c Q_- Q_+, Q_- = prod(z - z_i), Q_+ = prod(1 - z/zeta_i). The coefficients of Q_-Q_+ are bounded by those of (1+z)^{m_0}; so
1 = sum|a_k|^2 <= |c|^2 4^m, |c| >= 2^{-m}. Let S be the shift, (Su)(i) = u(i+1), and B = binom(D+m,m) <= (2eD/m)^m.
 (A) v := Q_+(S)u is defined on [0,D-b'], |v(i)| <= 2^{b'} for 0 <= i < b (only u(0),...,u(m-1) occur), and Q_-(S)v = g/c on [0,D-m]. Put v = 0 on [-b,-1]. Then G := Q_-(S)v on [-b,D-m] satisfies G = g/c on [0,D-m] and |G| <= 2^b 2^{b'} on [-b,-1]. As v vanishes at the first b points,
 v(i) = sum_{l=-b}^{i-b} K(i-1-l) G(l) for i <= D-m+b, where K(j) is the complete homogeneous symmetric polynomial of degree j-b+1 in z_1..z_b, |K(j)| <= binom(j,b-1) <= B. So |v| <= B 2^m (m + sum|g|) on [0,D-m+b]. (For b = 0, v = g/c.)
 (B) Q_+(S)u = v on [0,D-m+b]. Put u = 0 on (D,D+b']. Then G' := Q_+(S)u on [0,D] satisfies G' = v on [0,D-m+b] and |G'| <= 2^{b'} on (D-m+b,D] (there only values u(i), i > D-m, occur). As Q_+(0) = 1, u(i) = sum_{l=i}^{D} K_+(l-i) G'(l), K_+(j) = complete homogeneous symmetric polynomial of degree j
 in 1/zeta_1..1/zeta_{b'}, |K_+(j)| <= binom(j+b'-1,b'-1) <= B (for b' = 0: u = G'). So |u| <= B ( (D+1) max|v| + m 2^m ) <= C^m B^2 D (1 + sum|g|). #

**Lemma 3 (linear Remez lemma for a solid exceptional set).** Let P lie in a translation invariant space V_q in E*_q of dimension q >= 1. Let I be a bounded closed interval, 0 < kappa <= 1/4, 0 < w <= kappa|I|/8, V in I such that I \ V is a non-empty finite union of closed intervals of length >= w,
|P| <= 1 on I \ V, and |V + [-w,w]| <= v|I|. Let Lam = log(|I|/w). Then
  log|P(y)| <= C_1 (1 + q v Lam/kappa) Lam + C_1 log(eq)   for all y in I with dist(y, bd I) >= kappa|I|.
*Proof.* Let I = [0,1]; Lam >= log(8/kappa) >= log 32. If v >= kappa/8, (TN) with a component of I \ V gives log|P| <= q log(316/w) <= C q Lam <= 8C q Lam v/kappa on I. Let v < kappa/8 and V not empty; V' := V + [-w/2,w/2].
 (1) *Choice of a window (a,b).* The set A_0 = [0,kappa/2] \ (V+[-w,w]) has measure >= 3kappa/8. For a in A_0 the distance from V' is >= w/2, so int_{A_0} int_{V'} |y-a|^{-1} dy da <= 2 v log(4/w) <= 4 v Lam. So there is an a in A_0 with int_{V'} |y-a|^{-1}dy <= C v Lam/kappa. In the same way we find
 b in [1-kappa/2, 1-w] \ (V+[-w,w]) with int_{V'} |y-b|^{-1} dy <= C v Lam/kappa.
 (2) *Exceptional directions.* Consider V_q as a (q-dimensional) subspace of L^2(a,b), Pi = orthogonal projection onto V_q. By Lemma 1 with l = min(y-a,b-y), |f(y)|^2 <= C q (1/(y-a) + 1/(b-y)) int_a^b |f|^2 for f in V_q, y in (a,b). So the trace of T = Pi chi_{V'} Pi is
 <= C q int_{V' cap (a,b)} (1/(y-a) + 1/(b-y)) dy <= C q v Lam/kappa. Let m_1 be the number of eigenvalues of T|V_q that are >= 1/4, and X_exc the span of their eigenvectors; m_1 <= min{q, C q v Lam/kappa}, and int_{V' cap (a,b)} |g|^2 <= (1/4) int_a^b |g|^2 for g in V_q orthogonal to X_exc.
 (3) *A short relation.* m := m_1 + 1, s := w/(4m). The functions P(. + ks), 0 <= k <= m, are in V_q; so there is a unit vector (a_0,..,a_m) such that g := sum_k a_k P(. + ks) is orthogonal to X_exc in L^2(a,b). If y in (a,b) \ V', then y + ks in I \ V (0 <= ks <= w/4, b <= 1-w), so |g(y)| <= (m+1)^{1/2}.
 Hence int_a^b |g|^2 <= (4/3)(m+1).
 (4) *Extension.* Let y in V cap (a,b), and let J = (alpha,omega) be the component of V that contains y. As a, b are not in V + [-w,w], [alpha-w,omega+w] is contained in [a,b], and [alpha-w,alpha], [omega,omega+w] are contained in I \ V. Consider the points y + is, i integer, in (alpha-ms,omega+ms). They are
 y_0, y_0+s, ..., y_0+Ds with 2m <= D <= 1/s = 4m/w; the first m of them are <= alpha and the last m are >= omega, so |P| <= 1 there. Lemma 2 for u(i) = P(y_0+is) gives |P(y)| <= (C/w)^{2m} (4m/w) (1 + G(y)), G(y) = sum over the integers i with y+is in (a,b) of |g(y+is)|. Here int_a^b G <= (2/s+1) int_a^b |g| <= C m^{3/2}/w.
 As |P| <= 1 on (a,b) \ V, we get log int_a^b |P| <= C (m+1) Lam + C log(em).
 (5) If dist(y, bd I) >= kappa, then [y +- kappa/2] is contained in [a,b], and |P(y)| <= C (q/kappa) int_a^b |P| by Lemma 1. As m <= q+1 and m <= 1 + C q v Lam/kappa, the lemma follows. #

**Lemma 4 (approximation by polynomials).** Let n >= 4, A(y) = sum_{j <= n} c_j e(mu_j y), 0 <= mu_j <= Delta, y_0 real, rr > 0, Delta rr <= 1, S = sup_{[y_0 +- rr]} |A|. Then |A(z)| <= C_2 S for all complex z with |z-y_0| <= rr/n. So the Taylor polynomial T_D A of degree < D of A at y_0 (D >= 0, T_0 A = 0) satisfies
|A(y) - T_D A(y)| <= 2 C_2 S (n|y-y_0|/rr)^D for real y with |y-y_0| <= rr/(2n).
*Proof.* Let S = 1. By (TN), |A(t)| <= (316|t-y_0|/rr)^n for real t with |t-y_0| >= rr. (PL) with sigma = 2 pi Delta: for z = xi + i eta, |z-y_0| <= rr/n, eta not 0, the integrand is <= 0 for |t-y_0| <= rr, and |t-xi| >= |t-y_0|/2 for |t-y_0| > rr. So
log|A(z)| <= 2 pi + (|eta|/pi) 4n int_{|t-y_0|>rr} log(316|t-y_0|/rr) |t-y_0|^{-2} dt <= 2 pi + C n |eta|/rr <= C. The second claim follows from Cauchy's estimates |A^{(j)}(y_0)|/j! <= C_2 (n/rr)^j. #

## III.2 The setting

*Normalization.* W = [-1/2,1/2], 5W = [-5/2,5/2], p in E_n, H in 5W measurable, |H| <= 5 rho, rho <= 1/100, |p| <= 1 on 5W \ H; put log^+ = max(log,0). We have to show T := log^+ sup_W |p| <= C (n rho + 1) log^{17}(en); then (LF') holds, because the mean of |p|^2 is at most the supremum.
By (TN), |5W \ H| >= 4.95 gives |p(y)| <= (320(1+|y|))^n for all real y   (4),   and log^+|p| <= 6n on 5W. Let ell = log n, rho' = max(rho,1/n), N = n rho' (so 1 <= N <= n rho + 1). We may assume that n >= n_0 (absolute constant, tacitly used in all comparisons between powers of ell, powers of n and e^{h})
and that rho' <= ell^{-17} (otherwise T <= 6n <= 6 ell^{17} N). Parameters:
  h = ell^4,  J = ceil(ell)+1,  w_i = e^{-hi},  xi_i = e^{h(i+1/2)}  (i = 0,1,2,...).
*Partitions.* P_i = partition of the set {lambda_j} of the n frequencies of p in which two neighbours belong to the same class iff their distance ("gap") is <= xi_i. For a class gamma let P_gamma be the part of p with frequencies in gamma, #gamma the number of these frequencies.
conv(gamma) has length <= n xi_i, different classes have a distance > xi_i, P_{i+1} is coarser than P_i. The n-1 gaps are called of index l >= 1, if they lie in (xi_{l-1},xi_l].

**Lemma 5 (extraction of a class).** Let gamma in P_i, i >= 0. (a) If y in [-5/2,5/2], 0 < r <= 1/2, [y +- r] in 5W, r xi_i >= n^4, then |P_gamma(y)| <= C_3 ell sup_{[y +- r]}|p| + e^{-n^2}. (b) |P_gamma(y)| <= (C_4(1+|y|))^n for all real y.
*Proof.* Let theta >= 0 be smooth, even, supported in [-1/2,1/2], int theta = 1, |hat theta(t)| <= C e^{-3|t|^{1/2}} (Gevrey class). Let conv(gamma) = [a',b'], xi = xi_i, and let psi be the inverse Fourier transform of chi_{[a'-xi/2,b'+xi/2]} * (xi^{-1}theta(./xi)). This symbol is 1 on gamma and 0 on the
other frequencies, so P_gamma = p * psi; |psi(t)| <= C min(n xi,1/|t|) e^{-3(xi|t|)^{1/2}} and ||psi||_1 <= C ell. The part |t| <= r of the convolution gives the first term. For |t| > r, (xi|t|)^{1/2} >= n^2 (|t|/r)^{1/2} >= n^2 max(1,(2|t|)^{1/2}) >= n log(320(4+|t|)); so by (4) the rest is
<= int_{|t|>r} (C/|t|) e^{-2(xi|t|)^{1/2}} dt <= e^{-n^2}. (b): the same with r = 1, using 1+|y|+|t| <= (1+|y|)(1+|t|) and xi_i >= n^{10}. #

**Lemma 6 (few clusters, small density).** There are absolute constants m_*, C_5 with the following property. Let x in W, 1 <= R_1 <= 3/2, 1/n <= kap <= 1/8, 0 < w <= n^{-3}, |z-x| <= R_1 - 2 kap, a >= 0, d >= 0, m >= m_* an integer. Let Q in E_n have its frequencies in N_0 >= 1 intervals of length <= 1/w, and suppose
 (i) |Q| <= e^a on [z +- w] \ H and |H cap [z +- w]| <= 2dw;  (ii) |Q(y)| <= e^{a+m/2} (|y-z|/w)^m if |y-z| >= w and |y-x| <= R_1;  (iii) |Q(y)| <= (2C_4(1+|y|))^n for all real y.
Then sup_{[z +- w/4]} |Q| <= C_5 n^{1/2} e^{a + C_5 d N_0 m}.
*Proof.* For an integer M >= 1 let phi_M(t) = c_M (sin(4 pi t)/(4 pi t))^{2M}, int phi_M = 1; its spectrum lies in [-4M,4M], c_M <= C M^{1/2}. Let eta_M = chi_{[-3/4,3/4]} * phi_M. For M >= m_*: 0 <= eta_M <= 1, eta_M >= 1/2 on [-1/2,1/2], eta_M(t) <= C M^{1/2}(pi|t|)^{-2M} <= e^{-M}|t|^{-2M} for |t| >= 1.
Let b = kap/2, M_1 = C_6 n (an integer) and eta'(t) = int_{|t'| <= R_1 - b} b^{-1} phi_{M_1}((t-t')/b) dt'. Then 0 <= eta' <= 1, the spectrum of eta' lies in [-4M_1/b,4M_1/b], eta' >= 1/2 for |t| <= R_1 - kap, and for |t| = R_1 + b sig, sig >= 0,
eta'(t) <= int_{|tau| >= 1+sig} phi_{M_1} <= (10(1+sig))^{-M_1}. If C_6 is large, then (2C_4(1+|y|))^n eta'(y-x) <= (1+|y|)^{-2} for |y-x| >= R_1, by |y| <= 2 + sig.
Let g(y) = Q(y) eta_m((y-z)/w) eta'(y-x). As 4M_1/b <= 1/w, its spectrum lies in a set Sigma, |Sigma| <= N_0 (1+8m+2)/w <= 11 N_0 m/w. Let S = H cap [z +- w]. Outside of S: |g| <= e^a on [z +- w]; |g| <= e^{a-m/2}(|y-z|/w)^{-m} for |y-z| >= w, |y-x| <= R_1; and for |y-x| > R_1 we have |y-z| >= kap,
eta_m((y-z)/w) <= (w/kap)^{2m} <= w, |g| <= w(1+|y|)^{-2}. So int_{R\S} |g|^2 <= C w e^{2a}, and (UP) gives int |g|^2 <= C w e^{2a + 22 A_0 d N_0 m}. On [z +- w/2] we have |g| >= |Q|/4. Use Lemma 1 with l = w/4. #

## III.3 The typical point

For k >= 2, j >= 1 and gamma in P_{k+j}: gamma is a union of classes of P_{k-2}; let beta_0(gamma) be one with the largest number of elements and mu_k(gamma) := #gamma - #beta_0(gamma). For k in {0,1} let mu_k(gamma) := #gamma.
For a class beta let lambda_beta be its smallest frequency and A_beta(y) = P_beta(y) e(-lambda_beta y). Let G_k be the set of the intervals I = [l w_k,(l+1)w_k] (l integer) that meet W, y_I the centre of I, 5I the concentric interval of length 5w_k. For gamma in P_{k+j}, I in G_k, D >= 0 let
  q_{gamma,I,D} = P_gamma - P_{beta_0} + e(lambda_{beta_0} .) T_D A_{beta_0}  (T_D at y_I), if k >= 2;   q_{gamma,I,0} = P_gamma, if k <= 1.
This function lies in a translation invariant space in E*_q of dimension q = mu_k(gamma) + D.

**Lemma 7.** There is a point x in W \ H such that
 (T1) |H cap [x +- r]| <= C_7 rho r for 0 < r <= 2;
 (T2) if k >= 0, 1 <= j <= J, gamma in P_{k+j} (and gamma not in P_{k-2} if k >= 2), 0 <= D <= n^2 (D = 0 if k <= 1), and I in G_k contains x, then |q(x)| >= n^{-6(mu_k(gamma)+D)} sup_{5I}|q| for q = q_{gamma,I,D};
 (T3) sup_{[x +- w_{i+2}]} |P_gamma| <= 2|P_gamma(x)| for all i >= 0 and all gamma in P_i.
*Proof.* (T1) holds outside of a set of measure <= 1/4 by the maximal theorem, if C_7 is large. (T2): fix k, j, gamma, D, I and let q = q_{gamma,I,D}, m = mu_k(gamma) + D, Z = {x in I : |q(x)| < n^{-6m} sup_{5I}|q|}. If m = 1, |q| is constant and Z is empty. If m >= 2, (TN) gives
sup_{5I}|q| <= (1580 w_k/|Z|)^{m-1} n^{-6m} sup_{5I}|q|, so |Z| <= 1580 n^{-6} w_k. If gamma in P_{k+j} is not in P_{k-2}, it contains a gap of index in [k-1,k+j]; so there are at most n J(J+2) triples (k,j,gamma) with k >= 2, and at most 2Jn with k <= 1. Hence (T2) fails on a set of measure <= C n J^2 n^2 n^{-6} <= 1/n.
(T3): the classes of all P_i form a laminar family with at most 2n sets, and for a given class gamma it is enough to consider the smallest i with gamma in P_i. Let rr = e^{-h(i+3/4)}, rr_1 = rr/n, A = A_gamma; the frequencies of A lie in [0,Delta], Delta = n xi_i, Delta rr = n e^{-h/4} <= 1. Cover W by intervals I' of length
rr_1/20 with centres y'; let S' = sup_{[y' +- rr]}|A| > 0. By (TN), |A(x)| >= n^{-4n} S' for x in I' outside of a set of measure <= C n^{-4} rr <= C n^{-3}|I'|. Let x_1 in I' be such a point. By Lemma 4, |A| <= C_2 S' in the disc |z-y'| <= rr_1; so by Jensen's formula A has at most C n ell zeros in the disc
|z-x_1| <= rr_1/2. Let t_0 = n^{-5} rr_1. The points x in I' at a distance <= t_0 from one of these zeros form a set of measure <= C n ell t_0 <= C n^{-3}|I'|. For all other x in I' with |A(x)| >= n^{-4n}S', H_0 = log(C_2 S'/|A|) is a nonnegative harmonic function in |z-x| < t_0, and H_0(x) <= 5 n ell. By Harnack's inequality,
|H_0(y) - H_0(x)| <= (4|y-x|/t_0) H_0(x) <= log 2 for |y-x| <= w_{i+2}, because w_{i+2}/t_0 = n^6 e^{-5h/4}. So (T3) fails on a set of measure <= 2n C n^{-3}. Finally |H| <= 1/20. #

*We fix this point x.*

## III.4 The growth function

Let kap' = 1/(8 ell). For R in [1,5/4] let L(R) = log^+ sup_{[x +- R]}|p| <= 6n; L(1) >= T. We may assume that L(1) >= 1. If L(R+kap') > 2L(R) for R = 1, 1+kap', ..., 1+(l_1-1)kap', l_1 = floor(2 ell), then 6n >= 2^{l_1} >= n^{1.38}/2, a contradiction. So there is an R in [1,5/4] with R^+ := R + kap' <= 5/4 and
  L^+ := L(R^+) <= 2L,  L := L(R),  T <= L <= 6n.
Let U(theta) = log^+ sup_{[x +- R e^{-theta}]}|p| for theta >= -theta_*, where R e^{theta_*} = R^+. U is continuous and nonincreasing, U(-theta_*) = L^+, U(0) = L, and U(theta) -> 0 as theta -> infinity, because |p(x)| <= 1. The *growth rate* at theta >= 0 is
  Gam(theta) = 1 + sup{ (U(theta-s) - U(theta))/max(1,s) : 0 < s <= theta + theta_* };  so  U(theta') <= U(theta) + Gam(theta) max(1,theta-theta') for -theta_* <= theta' <= theta.                    (5)

**Lemma 8.** For every k >= 1 there is a theta_k in [kh+1, kh+h/4] such that for all finite sets K of integers >= 1:  sum_{k in K} Gam(theta_k) <= 3 #K + 20 ell L/h.
*Proof.* Let theta_k be a point at which Gam is at most its mean value over [kh+1,kh+h/4], an interval of length >= h/5. By the rising sun lemma |{theta : Gam(theta) - 1 > t}| <= L^+/t <= 2L/t for t > 0; also Gam - 1 <= 2L <= 12n. So for B of finite measure int_B (Gam-1) <= int_0^{2L} min(|B|,2L/t) dt <= |B| + 2L log^+(2L) <= |B| + 4 ell L.
Take B = union of the intervals with k in K, |B| <= h #K/4:  sum Gam(theta_k) <= (5/h)(2|B| + 4 ell L) <= (5/2)#K + 20 ell L/h. #

Put theta_0 = 0, r_k = R e^{-theta_k}, u_k = U(theta_k), X_k = u_k - u_{k+1} >= 0. So r_0 = R, u_0 = L, and for k >= 1:  e^{-h(k+1/4)} <= r_k <= w_k/2.

## III.5 Steep steps

Let K_1 >= 1 be a large absolute constant and X_* = K_1^2 ell^6. We call k = 0 *steep* if X_0 >= max(L/2,X_*), and k >= 1 *steep* if X_k >= X_* + K_1 ell^2 Gam(theta_k). For k = 0 we have Gam(theta_0) <= 1 + L^+ - L <= 1 + L <= 3X_0. So in all steep cases
  Gam(theta_k) <= 3 X_k,  and  Gam(theta_k) <= X_k/(K_1 ell^2) if k >= 1.                                                                                                                            (6)

**Proposition 9.** If k is steep, then there is a j in {2,...,J} such that X_k <= C ell^{15} rho' Sigma_k, Sigma_k := sum_{gamma in P_{k+j}} mu_k(gamma).

*Proof.* Let X = X_k, u = u_k (so u >= X), del = X/(4J).
*Step 1 (choice of the position j and of the level).* Let rho_i = r_k(1 + i kap'/(5J)), I^{(i)} = [x +- rho_i], tau_i = ell + i del, 0 <= i <= J, and for i <= J-1 let M_i = {gamma in P_{k+J-i} : sup_{I^{(i)}}|P_gamma| >= e^{u - tau_i}}. M_0 is not empty, since sup_{I^{(0)}}|p| = e^u and p is the sum of the at
most n functions P_gamma, gamma in P_{k+J}. If gamma in M_i, then P_gamma is a sum of at most n functions P_beta with classes beta of P_{k+J-i-1} contained in gamma; so one of them satisfies sup_{I^{(i)}}|P_beta| >= e^{u-tau_i}/n >= e^{u-tau_{i+1}}, i.e. beta in M_{i+1}. Hence
#M_0 <= #M_1 <= ... <= #M_{J-1} <= n, and as n^{1/(J-1)} <= e, there is an i <= J-2 with #M_{i+1} <= e #M_i. We fix it and put
  j = J-i in {2,...,J},  M = #M_i,  M' = #M_{i+1} <= eM,  tau = tau_i,  tau' = tau + del.    Note that tau' <= ell + X/4 <= X/3.
*Step 2 (all gamma in M_i have a large mu).* Claim: mu_k(gamma) >= X/(17 ell) for all gamma in M_i. Let mu = mu_k(gamma), and let I in G_k contain x; I^{(i)} is contained in 5I. As r_{k+1} xi_{k+j} >= e^{-h(k+5/4)+h(k+5/2)} >= n^4, Lemma 5(a) gives |P_gamma(x)| <= C_3 ell e^{u_{k+1}} + e^{-n^2} <= 2C_3 ell e^{u-X}.
 If k <= 1, (T2) gives e^{u-tau} <= n^{6 mu} |P_gamma(x)|, hence 6 mu ell >= X - tau - log(2C_3 ell) >= X/2.
 Let k >= 2. If gamma were in P_{k-2}, then by (T3) (i = k-2; I^{(i)} is contained in [x +- w_k]) e^{u-tau} <= 2|P_gamma(x)| <= 4C_3 ell e^{u-X}, which is false. So (T2) can be used. Let beta_0 = beta_0(gamma), A = A_{beta_0}, and
   D = ceil( (8/h)(3h Gam(theta_k) + X + 6 mu ell + ell^2) )   (<= n^2).                                                                                                                          (7)
 We use Lemma 4 at y_I with rr = w_{k-1}; Delta = n xi_{k-2}, Delta rr = n e^{-h/2} <= 1. For |y - y_I| <= (5/2)w_k we get |A(y) - T_D A(y)| <= 2C_2 S (3n e^{-h})^D <= 2C_2 S e^{-hD/2}, S = sup_{[y_I +- w_{k-1}]}|P_{beta_0}|. By Lemma 5(a) with r = n^4/xi_{k-2} = n^4 e^{-h/2} w_{k-2},
 S <= C_3 ell sup_{[x +- w_{k-2}]}|p| + e^{-n^2}. As w_{k-2} <= 1 <= R and theta_k - log(R/w_{k-2}) <= 9h/4, (5) gives S <= 2C_3 ell e^{u + 3h Gam(theta_k)}. Since 6 D ell <= hD/8 and (3/8)hD >= 9h Gam(theta_k) + 3X + 18 mu ell + 3 ell^2,
   err := 2C_2 S e^{-hD/2} satisfies n^{6(mu+D)} err <= e^{u-X}, and |P_gamma - q_{gamma,I,D}| <= err on 5I.                                                                                      (8)
 (T2) gives e^{u-tau} <= sup_{5I}|q| + err <= n^{6(mu+D)}(|P_gamma(x)| + err) + err <= n^{6(mu+D)} 2C_3 ell e^{u-X} + 2e^{u-X}, so 6(mu+D) ell >= X - tau - 2 log ell - C >= X/2. By (6) and (7), 6 D ell <= 144 ell Gam(theta_k) + 48 X/ell^3 + 288 mu/ell^2 + 48/ell + 6 ell <= X/12 + mu ell. So 7 mu ell >= 5X/12.
*Step 3 (p is small on the windows with a small density).* Let w = w_{k+j}, m = ceil(C_8 X), d_0 = del/(4 C_5 M' m), I_0 = [x +- (rho_i+rho_{i+1})/2], and let z in I_0 be *good*, that is, |H cap [z +- w]| <= 2 d_0 w. Claim: |p| <= e^{u - tau - del/2} on [z +- w/4].
 Let Q = sum of the P_beta, beta in M_{i+1}; so |p - Q| <= n e^{u-tau'} on I^{(i+1)}. We use Lemma 6 for Q with R_1 = R + kap'/2, kap = kap'/16, N_0 = M', d = d_0 and e^a = 2n e^{u-tau'} (a >= 0). Here |z-x| <= R + kap'/4 <= R_1 - 2 kap, w <= n^{-3}, and the classes beta in P_{k+j-1} have convex hulls of length
 <= n xi_{k+j-1} = n e^{-h/2}/w <= 1/w. (i): [z +- w] is contained in I^{(i+1)}, since w <= r_k kap'/(10J); so |Q| <= 1 + n e^{u-tau'} <= e^a on [z +- w] \ H. (iii) is Lemma 5(b). (ii): let |y-z| >= w, |y-x| <= R_1, r = n^4/xi_{k+j-1} <= n^4 e^{-h(k+3/2)}. By Lemma 5(a), |Q(y)| <= n(C_3 ell sup_{[y +- r]}|p| + e^{-n^2})
 <= n^2 e^{U(theta')}, R e^{-theta'} := |y-x| + r <= R^+. If theta' >= theta_k, then U(theta') <= u. If s := theta_k - theta' > 0, then U(theta') <= u + Gam(theta_k) max(1,s) <= u + 3X max(1,s). As a >= u - X/3, (ii) is true for s <= 3 (and for theta' >= theta_k) by the factor e^{m/2}, if C_8 is large. For s > 3,
 |y-z| >= r_k e^s - r - 2r_k >= r_k e^s/2, so log(|y-z|/w) >= s and m log(|y-z|/w) >= C_8 X s; so (ii) holds again. Lemma 6 gives |Q| <= C_5 n^{1/2} 2n e^{u-tau-del} e^{del/4} on [z +- w/4], and |p| <= |Q| + n e^{u-tau-del} <= e^{u-tau-del/2}, because del >= X_*/(4J) >= 16 ell.
*Step 4 (one class).* Choose gamma_0 in M_i for which mu := mu_k(gamma_0) is minimal; so M mu <= Sigma_k. If z is good, then Lemma 5(a) with r = w/8 (r xi_{k+j} = e^{h/2}/8 >= n^4) gives
   |P_{gamma_0}| <= C_3 ell e^{u-tau-del/2} + e^{-n^2} <= e^b, b := u - tau - del/4,  on [z +- w/8];   but  sup_{I^{(i)}}|P_{gamma_0}| >= e^{u-tau}.                                               (9)
 Let G be the closure of the union of the sets [z +- w/8] cap I_0, z in I_0 good, V = I_0 \ G. The components of G have length >= w/8. If y in V and |t| <= w/16, then y+t is not a good point of I_0. So |V + [-w/16,w/16]| <= |Bad| + w =: v|I_0|, Bad = {z in I_0 : |H cap [z +- w]| > 2 d_0 w}; by Fubini's theorem and (T1),
 |Bad| <= |H cap [x +- (6/5) r_k]|/d_0 <= C rho r_k/d_0. As M' <= eM, m <= CX, del = X/(4J):   v <= C ell rho M + e^{-h} <= C_9 ell rho' M.                                                         (10)
 *Case A: v >= c_2 ell^{-13}* (c_2 > 0 a small absolute constant, chosen below). Then 1/M <= C ell^{14} rho' and Step 2 gives X <= 17 ell mu <= 17 ell Sigma_k/M <= C ell^{15} rho' Sigma_k.
 *Case B: v < c_2 ell^{-13}.* Then G is not empty. If k <= 1 let D = 0 and q = P_{gamma_0}. If k >= 2 let D be the number (7) for gamma = gamma_0 and q = q_{gamma_0,I,D}; by (8), |P_{gamma_0} - q| <= e^{u-X} <= e^b on 5I, which contains I_0. So |q| <= 2e^b on G. We apply Lemma 3 to q/(2e^b) on I_0 with w/16 in place of w;
 its space has dimension mu + D, kappa = c/ell^2 (the distance from I^{(i)} to bd I_0 is r_k kap'/(10J), |I_0| <= 3 r_k), Lam <= hJ + C <= 3 ell^5:
   sup_{I^{(i)}}|q| <= 2 e^b exp( C ell^5 + C (mu+D) v ell^{12} + C ell ).
 By (9) and (8) the left-hand side is >= e^{u-tau}/2. So del/4 <= C ell^5 + C ell^{12}(mu+D) v, X = 4J del <= C ell^6 + C ell^{13}(mu+D)v, and as X >= X_* = K_1^2 ell^6, X <= C ell^{13}(mu+D)v. By (6) and (7), D <= mu + X. So X <= C ell^{13}(2mu + X)v, and if c_2 is small, X <= C ell^{13} mu v <= C ell^{14} rho' M mu <= C ell^{14} rho' Sigma_k. ###

**Lemma 10 (from small to large).** For any choice of numbers j(k) in {1,...,J}:  sum_{k>=2} sum_{gamma in P_{k+j(k)}} mu_k(gamma) <= (J+2) n log_2 n.
*Proof.* Let k run through one residue class modulo J+2. A frequency lambda contributes 1 to the inner sum for k if and only if it lies in some gamma in P_{k+j(k)} but not in beta_0(gamma). Let beta(lambda) in P_{k-2} be its class; as #beta_0(gamma) >= #beta(lambda), we have #gamma >= 2 #beta(lambda).
gamma is contained in the class of lambda in P_{k+J} = P_{(k+J+2)-2}. So the number of elements of the class of lambda at least doubles each time; this happens at most log_2 n times. #

## III.6 Flat steps

An integer k >= 1 that is not steep is called *flat*; D_k := X_* + K_1 ell^2 Gam(theta_k), so X_k < D_k for flat k. Let N_1 := c_3/(rho' h), c_3 > 0 a small absolute constant; N_1 >= 8, because rho' <= ell^{-17}.

**Lemma 11.** Let k >= 2 be flat and u_k >= 4D_k.
 (a) At least N_1 classes beta in P_{k-2} satisfy sup_{[x +- r_k]} |P_beta| >= e^{u_k - 2D_k}.
 (b) If k' >= k and at most N_1/8 gaps have an index in [k-1,k'], then u_{k'} >= u_k - 3D_k.
*Proof.* (a) Let N_0 be the number of these classes, Q the sum of their P_beta. |p-Q| <= n e^{u_k-2D_k} on [x +- r_k], so N_0 >= 1. We use Lemma 6 for Q with z = x, w = r_k, R_1 = R + kap'/2, kap = kap'/16, m = ceil(8 h D_k), e^a = 2n e^{u_k-2D_k} (a >= 0), d = C_7 rho/2 (see (T1)). The convex hulls of the classes have length
 <= n xi_{k-2} <= 1/r_k. (i) and (iii) are clear. (ii): let |y-x| in [r_k,R_1], r = n^4/xi_{k-2}. By Lemma 5(a), |Q(y)| <= n^2 e^{U(theta')}, R e^{-theta'} = |y-x| + r <= R^+, and with s = theta_k - theta' > 0 we have U(theta') <= u_k + Gam(theta_k) max(1,s) by (5). If |y-x| <= r, then e^s <= 2r/r_k <= 2n^4 e^{7h/4}, s <= 2h, and
 2 ell + u_k + 2h Gam(theta_k) <= a + 2D_k + 2 ell + hD_k <= a + m/2. If |y-x| > r, then log(|y-x|/r_k) >= s - log 2, and 2 ell + u_k + Gam(theta_k) max(1,s) <= a + 2D_k + 2 ell + D_k(1+s) <= a + m/2 + m max(0, s - log 2). So (ii) holds. If N_0 < N_1, then C_5 d N_0 m <= C_5 C_7 rho c_3 (8hD_k+1)/(2 rho' h) <= D_k/4 for small c_3, and
 Lemma 6 gives |p| <= C_5 n^{1/2} 2n e^{u_k - (7/4)D_k} + n e^{u_k-2D_k} <= e^{u_k - (3/2)D_k} on [x +- r_k/4], which contains [x +- r_{k+1}]. So X_k >= (3/2)D_k, a contradiction.
 (b) A class of P_{k-2} is also a class of P_{k'}, unless one of the (at most two) gaps next to it has an index in [k-1,k']. So at least (3/4)N_1 > 0 of the classes in (a) belong to P_{k'}. Let beta be one of them. By (T3) (i = k-2) and r_k <= w_k, |P_beta(x)| >= (1/2)e^{u_k-2D_k}. As r_{k'} xi_{k'} >= e^{h/4} >= n^4, Lemma 5(a) gives
 |P_beta(x)| <= C_3 ell e^{u_{k'}} + e^{-n^2}. Hence u_{k'} >= u_k - 2D_k - log(4C_3 ell) >= u_k - 3D_k. #

## III.7 End of the proof of Theorem L1

If L <= 2X_*, then T <= 2K_1^2 ell^6. Let L > 2X_*. If X_0 >= L/2, then k = 0 is steep and Proposition 9 gives T <= L <= 2X_0 <= C ell^{15} rho' n. Let X_0 < L/2, so u_1 >= L/2. We define an increasing sequence of integers ("states"), beginning with the state k = 1:
 - if k is steep, or if k = 1, the next state is k+1;
 - if k >= 2 is flat and u_k < 4D_k, we stop;
 - if k >= 2 is flat and u_k >= 4D_k, let k' >= k-2 be the largest integer such that at most N_1/8 gaps have an index in [k-1,k'], and let k'' = max(k',k+1) be the next state. [k' is finite: otherwise Lemma 11(b) for k' -> infinity gives 0 >= u_k - 3D_k >= D_k.] Then u_{k''} >= u_k - 3D_k (by Lemma 11(b) if k' >= k+1; otherwise by
   X_k < D_k), and more than N_1/8 gaps have an index in [k-1,k''+1].
The procedure stops: k increases, X_k >= X_* for steep k, and u_k -> 0. Let S_1 be the set of the steep states, S_2 the set of the flat ones (all states are >= 1). The decrease of u from a state to the next one is X_k for k in S_1 and at most 3D_k for k in S_2; at the end u_k < 4D_k. So
  L/2 <= u_1 <= sum_{k in S_1} X_k + 4 sum_{k in S_2} D_k.                                                                                                                                     (11)
*Steep states.* By Proposition 9 and Lemma 10,  sum_{S_1} X_k <= C ell^{15} rho' ( n + (J+2) n log_2 n ) <= C ell^{17} N.
*Number of flat states.* Let k_1 < k_2 < ... be the flat states >= 2 except the last state, k_i'' the state after k_i; so k_{i+1} >= k_i''. A gap of index l is counted for k_i only if k_i - 1 <= l <= k_i'' + 1, so k_i <= l+1 and (if k_{i+1} exists) k_{i+1} >= l-1. Let i_0 be the smallest such i; all other i belong to integers k_i in [l-1,l+1]
(as k_i >= k_{i_0+1} >= l-1). So a gap is counted at most 4 times, and #S_2 <= 4n/(N_1/8) + 2 <= C h rho' n + 2 <= C ell^4 N.
*Sum of the D_k.* By Lemma 8, sum_{S_2} D_k <= #S_2 (X_* + 3K_1 ell^2) + 20 K_1 ell^3 L/h <= C K_1^2 ell^{10} N + 20 K_1 L/ell.
For n >= n_0 the last term is <= L/32, and (11) gives L/2 <= C ell^{17} N + L/8. Hence T <= L <= C ell^{17} N <= C (n rho + 1) log^{17}(en). ###

## III.8 Remarks

* *Where the square is saved.* (a) Lemma 3 is linear in the number of frequencies. (b) A step with a large loss is paid by one class gamma_0 of frequencies which is small off a set of density ~ rho M (M = number of relevant classes); its rank is at most (total rank)/M; so the loss is <= polylog * rho * (total rank used at this scale).
 (c) The total rank used at all scales is <= n polylog ("from small to large", Lemma 10), because the largest subclass is at the typical point x a polynomial of low degree times an exponential, up to an error smaller than the loss. (d) The uncertainty principle needs only the growth rate per unit of the log-scale, and the
 rates are summable with the factor 1/h (Lemma 8).
* The powers 17 and 20 of the logarithm are not optimized.
* *Consequence for Corollary 3.7 of [N93]:* log^s(1+1/|f|) is integrable for every s < 1, with a bound that depends only on R(Lambda) and s for ||f|| = 1.
