Curated by Paata Ivanisvili

# N148: a constructive proof and a sharp quantitative form of Beurling's theorem

Constructor A, seventeenth pass (area: approximation). Started 15:43 PT, target fixed 15:52 PT, first complete version 16:03 PT, this version 16:05 PT, Monday 21 December 2026.

---

## Claims

**Setting.** T = R/2piZ, ||.|| = sup norm on T, |E| = Lebesgue measure (|T| = 2pi). T_n = trigonometric polynomials of degree <= n with complex coefficients, E_n(f) = min_{P in T_n} ||f - P||. Let n_0 >= 1 be an integer, lambda = (lambda_n)_{n >= n_0} a nondecreasing sequence
with values in [5, infinity], and Lambda in [5, infinity]. No regularity of lambda is assumed. Put (e^{-infinity} = 0)

  S(Lambda) = sum_{n >= n_0} min(lambda_n, Lambda, n)/n^2.

**Theorem 1 (upper bound for level sets).** Let f in C(T), ||f|| = 1, E_n(f) <= e^{-lambda_n} for all n >= n_0. Let E in T be measurable, |E| > 0, and |f| <= e^{-Lambda} on E. Then

  (1.1) S(Lambda) <= C + C log log(C/|E|) with an absolute constant C; explicitly S(Lambda) <= 3*10^5 + 123 log log(76/|E|);
  (1.2) min(lambda_n, Lambda) <= 3 n log(805/|E|) for all n >= n_0.

(1.1) says: |{x : |f(x)| <= e^{-Lambda}}| <= C exp(-exp(c S(Lambda))), with absolute C, c > 0, for every Lambda in [5, infinity]. The proof uses only Bernstein's inequality, Taylor's formula and Remez's inequality.

**Theorem 2 (sharpness).** (a) If S(Lambda) <= 1/10, there is a real even f in C(T) with ||f|| = 1, E_n(f) <= e^{-lambda_n} for all n >= n_0, and |f| <= e^{-Lambda} on {pi/2 <= |x| <= pi}.
(b) For every delta in (0, 1/13] there are f, n_0, lambda as in Theorem 1 with f = 0 on a set of measure 2 delta and S(infinity) >= log log(1/delta).
(c) For every delta in (0, 1/13] and n >= 1 there is f in T_n, ||f|| = 1, with |f| <= e^{-Lambda} on a set of measure 2 delta, Lambda = 2n log(2/delta). (Here n_0 = n and lambda_m = infinity for all m >= n.)

**Corollary 3 (Beurling's theorem, both directions, by constructive methods).** Let 1 >= e_n, e_n decreasing to a limit >= 0, and let F be the class of f in C[-1,1], f not identically 0, whose best uniform approximation by algebraic polynomials of degree <= n is <= e_n for every n >= 1. Then F contains a function vanishing on a set of positive measure
if and only if sum_{n>=1} n^{-2} log(1/e_n) < infinity.

**Corollary 4.** Theorem 1 holds word for word for f in C[-1,1], algebraic polynomials and measurable E in [-1,1].

**Corollary 5 (Bernstein classes).** Let 0 < beta <= 1, n_1 < n_2 < ..., n_{i+1} >= 2n_i, beta n_1 >= 5, ||f|| = 1 and E_{n_i}(f) <= e^{-beta n_i} for all i. Then |{|f| <= e^{-beta n_j}}| <= C exp(-exp(c beta j)) for all j, with absolute C, c > 0.

**Status: PROVED** (all items). The first request of the source (a proof of Beurling's theorem by constructive methods) is answered. The second request (a quantitative version in a sharp form) is answered in part: (1.1), (1.2) hold for every nondecreasing lambda, are sharp for level sets of measure pi for every lambda, and their dependence on |E| is best possible among bounds that hold for all lambda; but for a given sequence and |E| -> 0 they are weaker than Theorem A of the source (very lacunary sequences) and than Theorem B of part I (regular sequences). (Corrected after the audit, F1.)

**In which sense it is sharp, and what is NOT claimed.**
- For level sets of measure pi the result is sharp for every lambda: if S(Lambda) <= 1/10, then |f| <= e^{-Lambda} is possible on a set of measure pi, and if S(Lambda) > C'' it is impossible. (F2)
- As functions of |E| the right-hand sides of (1.1) and (1.2) are best possible, up to the value of C, among bounds for S(Lambda), respectively min(lambda_n, Lambda)/n, that depend on |E| only (Theorem 2(b),(c)). In Theorem 2(b) the sequence lambda depends on delta. (F3) They are **not** sharp for each individual lambda: for regular lambda (Denjoy-Carleman classes) Theorem B of Nazarov-Sodin-Volberg, part I, is much stronger for very small sets,
  and for very lacunary sequences Theorem A of the source is stronger than Corollary 5 as j -> infinity.
- The constants are not optimized. Only the special case of Beurling's theorem that is quoted in the source is treated (two-sided approximation; not his one-sided spectral theorem).

---

## 1. Tools

**(B) Bernstein.** ||P^{(k)}|| <= n^k ||P|| for P in T_n.
**(R) Remez.** If Q is an algebraic polynomial of degree <= m with complex coefficients, J an interval, E in J measurable, |E| > 0, then sup_J |Q| <= (4|J|/|E|)^m sup_E |Q|. (Remez 1936, in the form (1.1) of Nazarov-Sodin-Volberg, part I, for real Q. For complex Q let |Q(x*)| = sup_J |Q| and
apply the real case to Re(e^{-i a}Q), a = arg Q(x*): it is <= |Q| on E and equals |Q(x*)| at x*.)

For an arc (interval) I and t > 0, tI is the concentric arc of length t|I|.

**Lemma 1 (spreading).** Let P in T_n, n >= 1, ||P|| <= 2, mu > 0, 0 < kappa <= 1, R >= 3. Let I be an arc, E in I measurable, |E| >= kappa|I|, and |P| <= e^{-mu} on E. If

  |I| <= (mu/n) kappa^2/(16 e R^3 log(4R/kappa)),

then |P| <= 5 e^{-mu/2} on RI.
*Proof.* Regard P as a function on R. Put A = log(4R/kappa) >= log 12, m = floor(mu/(2A)) >= 0, x_0 = the centre of I, Q = the Taylor polynomial of P at x_0 of degree m, and r = sup_{RI}|P - Q|. By (B) and (m+1)! >= ((m+1)/e)^{m+1},
r <= 2 n^{m+1}(R|I|/2)^{m+1}/(m+1)! <= 2 ( e n R|I|/(2(m+1)) )^{m+1}. Since m+1 > mu/(2A), the bracket is < e n R|I|A/mu <= kappa^2/(16R^2) = e^{-2A}. So r <= 2e^{-2A(m+1)} <= 2e^{-mu}, and |Q| <= 3e^{-mu} on E. By (R) on RI, sup_{RI}|Q| <= (4R/kappa)^m 3e^{-mu} <= 3e^{-mu/2}.
Hence |P| <= 3e^{-mu/2} + 2e^{-mu} on RI. []

(This is a variant of the "polynomial spreading lemma" of the source, Section 2, after Nadirashvili. New is only the way it is used: for mu/n -> 0, on arcs of length comparable to mu/n, where the gain is linear in mu/n.)

**Lemma 2 (Remez on arcs).** Let P in T_n, J an arc with |J| <= pi, E in J measurable, |E| > 0. Then sup_J|P| <= (8|J|/|E|)^{2n} sup_E|P|. Consequently, for measurable E in T with |E| = 2 pi kappa > 0: ||P|| <= (128/kappa)^{2n} sup_E|P|.
*Proof.* Let J = [-b,b], b <= pi/2, and s = tan(x/2). As e^{ix} = (1+is)^2/(1+s^2), Q(s) = (1+s^2)^n P(x) is an algebraic polynomial of degree <= 2n. The image J' of J has length 2 tan(b/2) <= 4b/pi = 2|J|/pi (convexity of tan), the image E' of E has |E'| >= |E|/2, and s^2 <= 1.
So sup_J|P| <= sup_{J'}|Q| <= (4|J'|/|E'|)^{2n} sup_{E'}|Q| <= (16|J|/(pi|E|))^{2n} 2^n sup_E|P|, and (16/pi)2^{1/2} < 8.
For the second part, by averaging there is an arc J of length pi with |E cap J| >= kappa pi; so sup_J|P| <= (8/kappa)^{2n} sup_E|P|. Every x in T lies in an arc J_1 of length pi with |J_1 cap J| >= pi/2; so |P(x)| <= 16^{2n} sup_J|P|. []

---

## 2. Proof of (1.2)

Let n >= n_0, M = min(lambda_n, Lambda), P in T_n with ||f - P|| <= e^{-lambda_n}. Then |P| <= e^{-Lambda} + e^{-lambda_n} <= 2e^{-M} on E, ||P|| >= 1 - e^{-5} > 0.99. By Lemma 2, 0.99 <= 2(128/kappa)^{2n} e^{-M}, kappa = |E|/2pi. So M <= 2n log(128/kappa) + 0.71 <= 3n log(128/kappa) = 3n log(256 pi/|E|). []

In particular min(lambda_n, Lambda) < infinity for all n >= n_0.

---

## 3. Proof of (1.1)

**3.1 Levels.** Let kappa = |E|/2pi, m_n = min(lambda_n, Lambda) in [5,infinity), mu_k = 5*4^k (k = 0,1,2,...). Let K in {0,1,...} or K = infinity be the supremum of the k such that m_n >= mu_k for some n. For integers 0 <= k <= K let N_k = min{n >= n_0 : m_n >= mu_k}; so N_0 = n_0 <= N_1 <= ... .
Choose P_k in T_{N_k} with ||f - P_k|| <= e^{-lambda_{N_k}} <= e^{-mu_k}; then ||P_k|| <= 2. Put

  q_k = mu_k/N_k,  qb_k = min(0.86 q_k, 1),  nu_k = mu_k - log 2 >= 0.86 mu_k.

**3.2 Good arcs.** A closed arc S in T (S = T allowed) is *k-good* if |f| <= 9e^{-mu_k/2} on S. T itself is not k-good for any k, because 9e^{-mu_k/2} <= 9e^{-5/2} < 1 = ||f||. Let G_k in [0,2pi) be the largest length of a k-good arc (0 if there is none; the maximum is attained by compactness).
(i) *|P_k| <= e^{-nu_k} on E*, since |f| <= e^{-Lambda} <= e^{-mu_k} there.
(ii) *|P_k| <= e^{-nu_k} on every (k+1)-good arc (k < K)*, since there |f| <= 9e^{-mu_{k+1}/2} = 9e^{-2mu_k} <= e^{-mu_k}.
(iii) *If |P_k| <= 5e^{-nu_k/2} on an arc, the arc is k-good*, since then |f| <= 5*2^{1/2} e^{-mu_k/2} + e^{-mu_k} <= 9e^{-mu_k/2}.

**3.3 Growth rules.** Let c_1 = 1/5400, c_2 = kappa^2/(400 log(12/kappa)).
(G1) G_k >= c_2 qb_k for all k <= K.
(G2) If k < K and G_{k+1} <= c_1 qb_k, then G_k >= (qb_k/66)^{1/4} G_{k+1}^{3/4} >= 3G_{k+1}.
(G3) If k < K and G_{k+1} > c_1 qb_k, then G_k >= G_{k+1} + 2c_1 qb_k.
*Proof.* We use Lemma 1 with n = N_k, P = P_k, mu = nu_k; note nu_k/N_k >= 0.86 q_k >= qb_k. (G1) Let l = kappa^2 qb_k/(432 e log(12/kappa)) < 2pi. By averaging over translates there is an arc I with |I| = l and |E cap I| >= kappa l. By (i) Lemma 1 applies with R = 3; so 3I is k-good by (iii), and 3l >= c_2 qb_k (432e/3 < 400).
(G2) Let S be a (k+1)-good arc of length G_{k+1}, which is > 0 by (G1). By (ii) we may use E = I = S, kappa = 1, R = (qb_k/(66 G_{k+1}))^{1/4} >= 3 (as 5400 > 66*81). Since log(4R) <= 0.83 R for R >= 3, 16 e R^3 log(4R)|S| <= 37 R^4 |S| = (37/66) qb_k: Lemma 1 applies and RS is k-good. Its length is R G_{k+1} = (qb_k/66)^{1/4}G_{k+1}^{3/4}.
(G3) Let S be as before. For every arc I in S with |I| = c_1 qb_k Lemma 1 applies with E = I, kappa = 1, R = 3 (16e*27*log 12 < 2920 < 5400), so 3I is k-good. The union of these 3I is the c_1 qb_k-neighbourhood of S; it is not T, so its length is G_{k+1} + 2c_1 qb_k. []

In particular G_k >= G_{k+1}.

**3.4 Counting.** *Claim: sum_{k<=K} qb_k <= 17000 + 7 log log(12/kappa).*
*Proof.* Let K' <= K be finite; we bound the sum over k <= K'. The term k = K' is at most 1. A level k < K' is of type (a) if (G2) applies and of type (b) if (G3) applies.
Type (b): sum 2c_1 qb_k <= sum (G_k - G_{k+1}) <= 2pi, so these terms contribute at most pi/c_1 = 5400 pi.
Type (a): for i = 0,1,2,... let A_i = {k <= K' : 2^{-i-1} < qb_k <= 2^{-i}}. Fix i with A_i nonempty and let k_1 = max A_i. For k < k_1 we have G_{k+1} >= G_{k_1} >= c_2 qb_{k_1} > c_2 2^{-i-1} by (G1). Put D(G) = log(2^{-i-1}/(66 G)). For a type (a) level k in A_i, k < k_1, (G2) gives

  D(G_k) <= (3/4) D(G_{k+1}), and D(G_{k+1}) >= log( 2^{-i-1}/(66 c_1 2^{-i}) ) = log(5400/132) > 3.7.

D(G_k) is nonincreasing as k decreases. So if there are s >= 1 such levels, then, looking at the last (smallest) one, 3.7 < (3/4)^{s-1} log(1/(66c_2)). Here 1/(66 c_2) = (400/66) log(12/kappa)/kappa^2 <= (12/kappa)^3, so s <= 1 + log( 3 log(12/kappa)/3.7 )/log(4/3) <= 1 + 3.48 log log(12/kappa).
The type (a) levels of A_i contribute at most 2^{-i}(1 + s), and all i together at most 2(2 + 3.48 log log(12/kappa)). The sum of all contributions is <= 1 + 5400pi + 4 + 6.96 log log(12/kappa). []

**3.5 Comparison with S(Lambda).** *Claim: S(Lambda) <= 2.1 + 17.5 sum_{k<=K} qb_k.*
*Proof.* For n >= n_0 let k = k(n) be the largest k with mu_k <= m_n; so k <= K, N_k <= n, m_n < 4mu_k.
*n >= 4mu_k.* The term of S is <= 4mu_k/n^2. As sum_{n>=N} n^{-2} <= 2/N, the n with a given k = k(n) contribute at most 8mu_k/max(N_k,4mu_k) = min(8q_k,2) <= 10 qb_k.
*5 <= n < 4mu_k.* The term is <= 1/n. Let mu_j <= n < 4mu_j; then j <= k, N_j <= N_k <= n < 4mu_j, so q_j > 1/4 and qb_j >= 0.215. The n with a given j contribute at most sum_{mu_j<=n<4mu_j} 1/n <= log 4 + 1/5 < 1.6 <= 7.5 qb_j.
*n <= 4.* These terms are <= 1/n, together <= 25/12. []

By 3.4 and 3.5, S(Lambda) <= 2.1 + 17.5(17000 + 7 log log(12/kappa)) <= 3*10^5 + 123 log log(24pi/|E|). This is (1.1). []

*Remark (the qualitative theorem alone).* If f = 0 on E and sum_{n} min(lambda_n,n)/n^2 = infinity, then sum qb_k = infinity by 3.5, while (G1)-(G3) allow only a finite sum. The mechanism: if |f| is tiny on an arc at level k+1, then the polynomial P_k of degree N_k is <= 2e^{-mu_k} there, and by Lemma 1 this spreads by c mu_k/N_k to both sides, with a loss of the factor 2 in the
exponent, which is regained because mu_{k+1} = 4mu_k. The sum of the gains mu_k/N_k is the sum of lambda_n/n^2.

---

## 4. Proof of Theorem 2

**(a)** Let m_n = min(lambda_n,Lambda) >= 5 and S(Lambda) <= 1/10.
*Preliminaries.* n_0 >= 50: if n_0 <= 5 then S >= sum_{n>=5} 5/n^2 >= 1; if n_0 >= 5 then S >= 5 sum_{n>=n_0} n^{-2} >= 5/n_0. Moreover m_n < n for all n >= n_0: if m_n >= n, then S >= sum_{k=n}^{2n} n/k^2 >= n(n+1)/(4n^2) > 1/10. So S(Lambda) = sum m_n/n^2, and all m_n are finite.
*Boxes.* For integers n >= n_0 let M(n) = ceil(2m_n + 3 log n), M(n_0 - 1) = 0; M is nondecreasing. For j = 1,2,... let xi_j = min{n >= n_0 : M(n) >= j} and a_j = e/xi_j. For every k >= n_0 exactly M(k) of the a_j satisfy a_j k >= e. By partial summation (M(n)/n -> 0, because sum M(n)/n^2 < infinity and M is nondecreasing)

  sum_j a_j = e sum_{n>=n_0} (M(n) - M(n-1))/n = e sum_{n>=n_0} M(n)/(n(n+1)) <= e [ 2S(Lambda) + sum_{n>=n_0} (3 log n + 1)/n^2 ] <= e [0.2 + (3 log 49 + 4)/49] < 1.42 < pi/2,

where we used sum_{n>=n_0} (3log n + 1)/n^2 <= int_{n_0-1}^infinity (3 log x + 1)x^{-2}dx = (3 log(n_0-1) + 4)/(n_0-1), which decreases in n_0.
Let g be the weak limit of the convolutions of the uniform probability densities on [-a_j,a_j], j <= J, J -> infinity: an even probability measure supported in [-pi/2,pi/2] with Fourier coefficients g^(k) = (1/2pi) prod_j sin(a_jk)/(a_jk). For |k| >= n_0, |g^(k)| <= (1/2pi) e^{-M(|k|)} <= (1/2pi) e^{-2m_{|k|}}|k|^{-3},
since each factor with a_j|k| >= e is at most 1/e. So g has a continuous density, also denoted g, and for n >= n_0 - 1

  (4.1) sum_{|k|>n} |g^(k)| <= (1/pi) e^{-2m_{n+1}} sum_{k>n} k^{-3} <= e^{-2m_{n+1}}/(2 pi n^2).

Since int g = 1 and g lives on an interval of length pi, ||g|| >= 1/pi.
*If lambda_n <= Lambda for all n >= n_0*, let f = g/||g||. By (4.1) E_n(f) <= pi e^{-2lambda_n}/(2pi n^2) <= e^{-lambda_n}, and f = 0 for |x| >= pi/2.
*Otherwise* let N = min{n >= n_0 : lambda_n > Lambda}; then Lambda < infinity, m_n = lambda_n for n_0 <= n < N and m_n = Lambda for n >= N. Let f_1 = the Fourier partial sum of g of degree N - 1. By (4.1), ||g - f_1|| <= eta := e^{-2Lambda}/(2pi(N-1)^2), so ||f_1|| >= 1/pi - eta >= 1/4 and |f_1| <= eta for |x| >= pi/2. Let f = f_1/||f_1||.
For n >= N, E_n(f) = 0. For n_0 <= n < N, E_n(f) <= 4 sum_{n<|k|<N}|g^(k)| <= 4e^{-2lambda_n}/(2pi n^2) <= e^{-lambda_n}. For |x| >= pi/2, |f| <= 4 eta <= e^{-Lambda}. f is real and even because g is. []

**(b)** Let Y = log(1/delta) >= log 13, j >= 1 an integer, chi(x) = 1 for |x - pi| <= delta, 0 for |x - pi| >= 2delta, linear in between, and f(x) = cos^{2j}(x/2)(1 - chi(x)). Then ||f|| = f(0) = 1, f = 0 for |x - pi| <= delta. As cos^{2j}(x/2) = ((1+cos x)/2)^j is in T_j and |cos(x/2)| <= |x-pi|/2 <= delta on the support of chi,
E_n(f) <= delta^{2j} for n >= j. Let n_0 = j, lambda_n = log(1/E_n(f)): nondecreasing, >= 2jY >= 5. So S(infinity) >= sum_{j<=n<=2jY} 1/n >= log(2Y) >= log log(1/delta). []
**(c)** f = cos^{2n}(x/2) in T_n, ||f|| = 1, |f| <= (delta/2)^{2n} for |x - pi| <= delta. []

---

## 5. Proofs of the corollaries

**Transfer.** For f in C[-1,1] let g(x) = f(cos x). If P is an algebraic polynomial of degree <= n then P(cos x) is in T_n, so E_n(g) is at most the algebraic best approximation of f. For E in [-1,1] the set {x in T : cos x in E} has measure >= 2|E|. This gives Corollary 4 (the bounds (1.1), (1.2) decrease with |E|).
Conversely, for even f in C(T) let F(t) = f(arccos t); a best approximant of an even function can be chosen even, i.e. as an algebraic polynomial in cos x, so the algebraic best approximation of F of degree n is E_n(f).
The functions of Theorem 2 are even. So F(t) = f(arccos t) has the same approximation errors; |F| <= e^{-Lambda} on [-1,0] in (a), F = 0 in (b) and |F| <= (delta/2)^{2n} in (c) on [-1, -cos delta], a set of measure d = 1 - cos delta in [delta^2/3, delta^2/2]; and loglog(1/delta) >= loglog(1/d) - log 3. (F4)

**Corollary 3.** Let l_n = log(1/e_n) in [0,infinity], nondecreasing.
*Suppose sum l_n/n^2 = infinity*, f in F, f = 0 on E, |E| > 0. Then l_n -> infinity (a bounded l_n gives a convergent sum). Let h = log(1/||f||), choose n_0 with l_n >= max(2h,10) for n >= n_0, and let lambda_n = l_n - h >= l_n/2 >= 5 for n >= n_0 (if h < 0 this is trivial). The function f/||f|| satisfies the hypotheses of Corollary 4 with this lambda and Lambda = infinity, so
sum_{n>=n_0} min(lambda_n,n)/n^2 < infinity. But this sum is infinite: if lambda_n <= n for all large n, because sum l_n/n^2 = infinity; and if lambda_n > n for infinitely many n, because each such n gives sum_{k=n}^{2n} min(lambda_k,k)/k^2 >= sum_{k=n}^{2n} n/k^2 > 1/4. Contradiction.
*Suppose sum l_n/n^2 < infinity.* Then all l_n are finite. Let lambda_n = max(l_n,5) and choose n_0 with sum_{n>=n_0} lambda_n/n^2 <= 1/10. Take f from Theorem 2(a) with Lambda = infinity (then f = 0 for |x| >= pi/2), and F(t) = e_{n_0} f(arccos t). F is not 0, F = 0 on [-1,0]; its best approximation of degree n is <= e_{n_0} <= e_n for n <= n_0 and <= e_{n_0}e^{-lambda_n} <= e_n for n >= n_0.
So F is in the class. []

**Corollary 5.** Let n_0 = n_1, lambda_n = beta n_i for n_i <= n < n_{i+1}, Lambda = beta n_j. Then min(lambda_n,Lambda,n) = beta n_{min(i,j)} for n_i <= n < n_{i+1}. As sum_{a<=n<b} n^{-2} >= 1/a - 1/b, each i < j contributes >= beta(1 - n_i/n_{i+1}) >= beta/2, and n >= n_j contributes >= beta. So S(Lambda) >= beta j/2, and (1.1) gives the claim. []

---

## 6. What this means for the sheet, and what stays open

- (a) of the sheet ("prove the if part by polynomial methods"): done; also the only-if part has a constructive proof (convolution of boxes instead of the Paley-Wiener theorem).
- (b) ("a sharp lower bound for |{|f| > t}|, or a Remez-type inequality governed by partial sums"): Theorem 1 is such a bound; note that S(Lambda) is, up to the tail Lambda/N, the partial sum of lambda_n/n^2 up to the first N with lambda_N > Lambda. (1.2) contains Remez's inequality (lambda_n = infinity for n >= N), (1.1) with Lambda = infinity contains Beurling's theorem.
- Open: a single formula that is sharp for every lambda and all small |E| (it would have to contain Theorem B of Nazarov-Sodin-Volberg and Theorem A of the source); good constants; a constructive proof of Beurling's one-sided spectral theorem.

---

## 7. Literature

**Read.** A. Borichev, F. Nazarov, M. Sodin, "Lower bounds for quasianalytic functions, II", arXiv:math/0301217: all sections. Theorem A (lacunary sequences, asymptotic), Theorem B (deep zeros), the polynomial spreading lemma (Taylor polynomial, Remez, V. Markov's inequality; degree n fixed, |P| <= e^{-delta n} with delta >= delta_0 > 0) and the comparison lemma; Theorem A is proved by comparing the levels n_{j-1} and n_j of one lacunary sequence, in the regime where log(1/E_n)/n is bounded below. Section 6.1 states Beurling's theorem, says that
Beurling's proof uses the Laplace transform, harmonic estimation and the Paley-Wiener theorem, that the quantitative estimate one can extract from it is "essentially weaker than Theorem A above and Theorem B from the part I", and asks for the proof and the sharp form treated here.
F. Nazarov, M. Sodin, A. Volberg, part I, arXiv:math/0208233 (abstract and the Remez inequality (1.1); Theorem B is used here only for comparison, as quoted on the sheet: a Remez-type inequality with exponent twice the Bang degree in Denjoy-Carleman classes).
B. Jaye, M. Mitkovski, "Quantitative uniqueness properties for L^2 functions with fast decaying, or sparsely supported, Fourier transform", arXiv:1808.02149: for weights W with log W(e^s) convex, a Paneah-Logvinenko-Sereda property holds iff int log W/(1+t^2) = infinity; the proof goes through Denjoy-Carleman classes and Theorem B of part I, with a constant that is explicit in terms of these.
This is the closest quantitative result we found. It needs the convexity of the weight, is for L^2 and Fourier decay, and has no lower bounds for the constant.
Known to us only through that paper: quantitative uniqueness for the special weights exp(|xi|/log^a(e+|xi|)), 0 < a < 1, by Bourgain-Dyatlov and Han-Schlag. W. Plesniak, "Identity principles for Bernstein quasianalytic functions" (Comment. Math. 53 (2013)), abstract and introduction: plane continua and several variables, zero sets of positive capacity; no overlap.
Heuristically, a spreading over a distance of order log(1/e_n)/n is what the two-constants theorem gives in a strip of this width; Lemma 1 is an elementary substitute for it.

**Searched (21 December 2026).** Four web searches (quantitative or constructive versions of Beurling's theorem; the Jaye-Mitkovski paper; elementary proofs without log-convexity; the Plesniak paper). Works citing the source in OpenAlex: part II (4 works) and part I (39 works), all titles checked; none announces a new proof or a quantitative form of Beurling's theorem.
The sheet's openness check of 6 December 2026 found no constructive proof either. Beurling's lectures themselves were not available.

**Verdict.** The constructive proof of the "if" part for arbitrary sequences, (1.1) and Theorem 2(a),(b): new as far as we can tell. For sequences with a regularity condition the "if" part had constructive or real-variable proofs before (Bernstein 1924; Mandelbrojt 1935; Bang's method after passing to a Denjoy-Carleman class). Bang's proof of the Denjoy-Carleman theorem, reproduced in part I, Section 2, is the model for "the lengths of the steps add up"; Beurling's proof and the truncation min(r, M(r)) are in Koosis, The logarithmic integral I, Section VII.B. (F7, F8) Known ingredients: Remez, Bernstein, the spreading idea (source, after Nadirashvili), boxes (standard in non-quasianalytic constructions). Theorem 2(c) and (1.2) are Remez's inequality and its standard extremal example in disguise.
The proof is short; a specialist may know it as folklore. This is the main risk for the novelty claim.

---

## 8. Steps an auditor should attack hardest

1. Lemma 1: the choice of m, the Taylor remainder (complex-valued P: integral form), the case m = 0.
2. 3.2: the loop k+1 -> k (ii)-(iii): 9e^{-2mu_k} <= e^{-mu_k}, and that only mu_k (not lambda_{N_k}) is used; several k may have the same N_k.
3. (G2): R depends on G_{k+1}; the requirement R >= 3 and the inequality for |I|.
4. 3.4: the count of type (a) levels inside one dyadic class when levels of other classes lie in between (only G_k >= G_{k+1} is used for them).
5. 3.5: the case q_k > 1/4, where min(lambda_n, Lambda, n) = n may occur.
6. 4(a): the count "exactly M(k) of the a_j satisfy a_j k >= e", and (4.1) for n = N - 1.

---

## 9. Sanity checks (not used)

`code_A/constants.py` checks every numerical inequality that occurs in Sections 2-4, and the comparison 3.5 on 400 random irregular sequences lambda (largest quotient of the two sides 0.23). Outputs: `code_A/output.txt`.

`code_A/sanity.py`: Lemma 2 on 300 random and clustered examples (largest quotient of the two sides per degree 0.18); the growth rules (G1)-(G3) iterated for constant qb_k = 1/2: the number of levels needed is 33930, 33935, 33939, 33944, 33948 for kappa = 0.5, 1e-3, 1e-10, 1e-50, 1e-150, i.e. the dependence on kappa is of log log type;
the sums of the a_j in 4(a) for lambda_n = n^{1/2}, n/log^2 n, 5: 0.56, 0.57, 0.96 (< pi/2).

---

## 10. Proposed sheet text

Literature status line: unchanged (the literature has no constructive proof and no sharp form; the request has no precise criterion). "Our progress" line: ANSWERED: constructive proof of Beurling's theorem; quantitative form that is sharp in the sense stated below.

```latex
\section{Our progress}
Both requests of \cite[\S6.1]{BNS} are answered: (a) Beurling's theorem has a short proof that uses only Bernstein's inequality, Taylor's formula and Remez's inequality; (b) the same proof gives a quantitative version
which is sharp in the sense explained below.

Let $f$ be a continuous function on the circle $\mathbb T$ or on $[-1,1]$, $\|f\|_\infty=1$, and let $E_n(f)$ be the error of best uniform approximation by trigonometric, respectively algebraic, polynomials of degree at most $n$.
Let $n_0\ge1$, let $5\le\lambda_{n_0}\le\lambda_{n_0+1}\le\dots\le\infty$ be \emph{any} nondecreasing sequence with $E_n(f)\le e^{-\lambda_n}$ for $n\ge n_0$, and put
\[
S(\Lambda)=\sum_{n\ge n_0}\frac{\min(\lambda_n,\Lambda,n)}{n^2},\qquad 5\le\Lambda\le\infty .
\]
\begin{theorem*}
\begin{enumerate}
\item If $|f|\le e^{-\Lambda}$ on a measurable set $E$ with $|E|>0$, then
\[
S(\Lambda)\le C+C\log\log\frac C{|E|}\qquad\text{and}\qquad \min(\lambda_n,\Lambda)\le Cn\log\frac C{|E|}\quad(n\ge n_0),
\]
with an absolute constant $C$. Equivalently, the first bound says $|\{|f|\le e^{-\Lambda}\}|\le C\exp\bigl(-e^{cS(\Lambda)}\bigr)$.
\item If $S(\Lambda)\le\frac1{10}$, there is an $f$ as above with $|f|\le e^{-\Lambda}$ on half of the circle (respectively on $[-1,0]$).
\item For every small $\delta$ there are $f$ and $\lambda$ with $f=0$ on a set of measure at least $\delta$ and $S(\infty)\ge c\log\log\frac1\delta$; and polynomials of degree $n$ with $|f|\le\delta^{cn}$ on a set of measure at least $\delta$.
\end{enumerate}
\end{theorem*}

\noindent With $\Lambda=\infty$, (1) and (2) give Beurling's theorem in both directions: $\sum\log^-(e_n)/n^2=\infty$ if and only if no $f\in\mathcal F_{\{e_n\}}$ vanishes on a set of positive measure. The second bound in (1) contains Remez's inequality.

\smallskip\noindent\emph{Proof in brief.} (1) \emph{Spreading.} Let $P$ be a trigonometric polynomial of degree $n$, $|P|\le2$, $|P|\le e^{-\mu}$ on an arc $I$, $|I|\le c\mu/n$. Compare $P$ on $3I$ with its Taylor polynomial of degree about $\mu/5$:
the remainder is at most $2e^{-\mu}$ by Bernstein's inequality, and Remez's inequality loses at most $e^{\mu/2}$. So $|P|\le5e^{-\mu/2}$ on $3I$. \emph{Levels.} Let $\mu_k=5\cdot4^k$ and let $N_k$ be the first $n$ with $\min(\lambda_n,\Lambda)\ge\mu_k$. If $|f|\le9e^{-\mu_{k+1}/2}$ on an arc,
then the best approximation $P_k$ of degree $N_k$ is at most $2e^{-\mu_k}$ there, hence $|f|\le9e^{-\mu_k/2}$ on the arc enlarged by $c\mu_k/N_k$ on both sides. The gain is linear in $\mu_k/N_k$, and $\sum_k\mu_k/N_k$ is comparable to $\sum\lambda_n/n^2$. So the arc covers the circle, against $\|f\|=1$. Arcs that are short compared with $\mu_k/N_k$
grow faster ($L\mapsto L^{3/4}(\mu_k/N_k)^{1/4}$), which gives the double logarithm. An arc to start with is found by averaging, at every level. (2) $f$ is an infinite convolution of normalized characteristic functions of intervals of half-length $e/\xi_j$, where $\xi_j$ is the first $n$ with $2\min(\lambda_n,\Lambda)+3\log n>j-1$, or a Fourier partial sum of it.
(3) $\cos^{2j}(x/2)(1-\chi)$ with a cut-off $\chi$ near $\pi$; $\cos^{2n}(x/2)$. Full proofs: \texttt{targets/beurling-constructive/}.

\smallskip\noindent\emph{In which sense this is sharp.} For sets of measure bounded below, the largest possible $\Lambda$ is determined for every $\lambda$, up to the value of an absolute constant, by $S(\Lambda)=\mathrm{const}$. For $|E|\to0$ the bounds in (1) are the best ones that hold for all $\lambda$. For individual regular sequences and very small sets,
\cite[Theorem~B]{NSV} is stronger, and for very lacunary sequences \cite[Theorem~A]{BNS} is stronger asymptotically.

\smallskip\noindent\emph{Credit and novelty.} The spreading step is a variant of the polynomial spreading lemma of \cite[\S2]{BNS}. For weights with a convexity condition a quantitative uniqueness theorem in $L^2$ under the divergence of the logarithmic integral was proved by Jaye and Mitkovski \cite{JM} by means of \cite[Theorem~B]{NSV}.
The proof for arbitrary sequences and the sharpness statements are new as far as we can tell.

\smallskip\noindent\emph{What remains.} One formula that is sharp for every $\lambda$ and all small $|E|$; good constants; a constructive proof of Beurling's one-sided spectral theorem.
```

Preamble: add `\newtheorem*{theorem*}{Theorem}`. The disclosure sentence required by `targets/ROLES.md` for new PDFs has to be added by the coordinator.

New bibliography entry:

```latex
\bibitem{JM} B.~Jaye, M.~Mitkovski, \emph{Quantitative uniqueness properties for $L^2$ functions with fast decaying, or sparsely supported, Fourier transform}, Int.\ Math.\ Res.\ Not.\ IMRN (2021), doi:10.1093/imrn/rnab075; arXiv:1808.02149.
```
