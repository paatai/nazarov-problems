Curated by Paata Ivanisvili

# Blind reconstruction A: `jacobi-simon-counterpart-3` (problem N149)

Version 3, 22 December 2026, 05:47 PT. Level 1. Input: only `blind_statements_A.md` (md5 c4f32480f9f826931e72f0e6a90bf457). No other file of the folder was opened, and no hints were given or used. All proofs below were found and written before any search of the literature.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (a), (b) | **VALID**, complete proof | Section 7.1 |
| Theorem 2 (a), (b) | **VALID**, complete proof | Section 7.2 |
| Theorem 3, both formulations and their equivalence | **VALID**, complete proof | Sections 1-6 |
| Corollary 1 | **VALID**, complete proof | Section 6.3 |
| Corollary 2 (a), (b) | **VALID**, complete proof | Section 7.3 |

No correction of the statements is needed. In Theorem 1, Theorem 2 and Corollary 2 no upper bound for the multiplicities is used.

**Route.** (1) Lambda_A(J(alpha)) < infinity is equivalent to the boundedness of I_N = int W_A log|phi_N|^2 (Jensen's inequality in one direction, semicontinuity of the entropy in the other). (2) I_{N+1} - I_N is an analytic function of alpha_N, ..., alpha_{N-L} only. So, when sum|alpha_{n+P} - alpha_n| < infinity, alpha may be replaced on each block of length P by a P-periodic sequence, and Lambda_A(J(alpha)) < infinity if and only if sum_k H(block k) < infinity, where H(v) = int W_A gamma_v and gamma_v is the Lyapunov exponent of the P-periodic sequence v. (3) For small v, H(v) is comparable to sum_h q_h^2(|s_h| + q_h)^{2m_h}, where q_h measures the gap that opens at theta_h = 2 pi h/P and s_h is its displacement. (4) q_h is computed up to terms of order five: q_h ~ P|a_h - T_h(a)| for noncritical h, where a_h are the Fourier coefficients of v and T_h is a cubic form. This is where the cubic form comes from. (5) Hölder's inequality gives Theorem 3 in terms of the a_h(k); algebra modulo l^2 gives condition (C).

## 1. Conventions; translation to the circle

The definitions of the statement file are used; in particular (1.2) and (C) always denote the natural and the corrected condition of that file.

z = e^{i theta}, T = R/2piZ, W = W_A. W is a trigonometric polynomial, W >= 0, W(-theta) = W(theta), with real Fourier coefficients W_l = W_{-l}, |l| <= L, L = deg A + 2. For real alpha the orthonormal polynomials satisfy, with rho_n = (1 - alpha_n^2)^{1/2} and phi_0 = phi_0^* = 1,

 phi_{n+1} = rho_n^{-1}(z phi_n - alpha_n phi_n^*), phi_{n+1}^* = rho_n^{-1}(phi_n^* - alpha_n z phi_n). (1.1)

|phi_n| = |phi_n^*| on the circle. (With the opposite sign convention alpha is replaced by -alpha. All statements are invariant under this change: N_3 is odd, and H(-v) = H(v) in Section 3.) Let w be the density of the absolutely continuous part of mu_alpha with respect to d theta/2pi; w is even.

*Translation.* For x = 2cos theta, 0 < theta < pi, the density of sigma_alpha is sigma'_ac(x) = 2w(theta)/(2pi · 2 sin theta), i.e. 2pi sigma'_ac = w/sin theta. Also sqrt(4 - x^2) = 2 sin theta and A(x)sqrt(4 - x^2)dx = 4W(theta)d theta (up to orientation). If alpha_n -> 0, then X is empty, and

 Lambda_A(J(alpha)) = 2 int W log(2 sin^2 theta) d theta/2pi + 2 I(alpha), I(alpha) := int W log(1/w) d theta/2pi in (-infinity, +infinity]. (1.3)

The first integral is finite, and I(alpha) > -infinity because log^+ w <= w is integrable. So Lambda_A(J(alpha)) < infinity if and only if I(alpha) < infinity. (Zeros: near an interior zero x_0 of multiplicity mu, W ~ |theta - theta_0|^mu, so mu = 2m; near theta = 0, 2cos theta - 2 ~ -theta^2, so W ~ theta^{2mu(2)+2}, m = mu(2) + 1; the same at pi.)

## 2. Two lemmas

**Lemma 1.** Let alpha be real, |alpha_n| < 1, and I_N := int W log|phi_N|^2 d theta/2pi. Then
I(alpha) < infinity <=> sup_N I_N < infinity <=> liminf_N I_N < infinity.

*Proof.* (a) *I(alpha) >= I_N - C_W.* Let |W|_1 = int W d theta/2pi. By Jensen's inequality for the probability measure W d theta/(2pi|W|_1), and since int |phi_N|^2 w d theta/2pi <= int |phi_N|^2 d mu = 1,
int W log(w|phi_N|^2) d theta/2pi <= |W|_1 log( |W|_1^{-1} int W w |phi_N|^2 d theta/2pi ) <= |W|_1 log(max W/|W|_1).
As log|phi_N|^2 is bounded on the circle, this is the claim.
(b) *I(alpha) <= liminf I_N.* The measures d mu_N = d theta/(2pi|phi_N|^2) are probability measures with the Verblunsky coefficients alpha_0, .., alpha_{N-1}, 0, 0, ..., and mu_N -> mu = mu_alpha weakly ((F3) in Section 10). So it suffices to show: if nu_j -> mu weakly (probability measures on the circle, densities w_j and w), then limsup int W log w_j <= int W log w.
For a continuous f > 0 and a probability measure nu with density w_nu, log t <= t - 1 with t = f w_nu/W gives a.e. W log w_nu <= f w_nu - W + W log(W/f). Hence
int W log w_nu d theta/2pi <= Phi_f(nu) := int f d nu - int (W - W log(W/f)) d theta/2pi, and Phi_f is weakly continuous in nu. So limsup int W log w_j <= inf_f Phi_f(mu). It remains to show inf_f Phi_f(mu) <= int W log w. For K > 1 let f_K = min(max(W/w, 1/K), K) (f_K = K where w = 0) outside a Lebesgue null set S that carries the singular part of mu, f_K = 1/K on S. By Lusin's theorem there are continuous functions with values in [1/K, K] that converge to f_K almost everywhere for mu + d theta; by dominated convergence inf_f Phi_f(mu) <= Phi_{f_K}(mu). The contribution of the singular part is at most 1/K. The integrand f_K w - W + W log(W/f_K) of the other part is: W log w if 1/K <= W/w <= K; at most w/K + W log w if W/w < 1/K (then f_K = 1/K and W log(KW) <= W log w); at most W log(W/K) if W/w > K (then f_K = K and Kw < W). So Phi_{f_K}(mu) <= 2/K + int W log max(w, W/K) d theta/2pi, which tends to int W log w d theta/2pi as K -> infinity by monotone convergence. QED

**Lemma 2 (locality).** There is a real-analytic function g on (-1,1)^{L+1} such that I_{n+1} - I_n = g(alpha_n, alpha_{n-1}, .., alpha_{n-L}) for all n >= L and all real sequences with |alpha_n| < 1.

*Proof.* Let b_n = phi_n/phi_n^*. By (F2) phi_n^* has no zeros in the closed disc, so b_n is analytic in a neighbourhood of the closed disc, |b_n| <= 1 there, b_0 = 1, and by (1.1)

 b_{n+1} = (z b_n - alpha_n)/(1 - alpha_n z b_n), phi_{n+1}^*/phi_n^* = rho_n^{-1}(1 - alpha_n z b_n). (2.1)

As |alpha_n z b_n| <= |alpha_n| < 1, G_n = log(1 - alpha_n z b_n) is analytic near the closed disc, G_n(0) = 0. So, with [·]_l for the l-th Taylor coefficient (all are real),
I_{n+1} - I_n = -W_0 log(1 - alpha_n^2) + 2 int W Re G_n d theta/2pi = -W_0 log(1 - alpha_n^2) + 2 sum_{l=1}^L W_l [G_n]_l.
[G_n]_l is a polynomial in alpha_n and [b_n]_0, .., [b_n]_{l-1}. By (2.1), [b_{n+1}]_i is a polynomial in alpha_n and [b_n]_0, .., [b_n]_{i-1}. By induction on i, [b_n]_i is, for n >= i + 1, a fixed polynomial in alpha_{n-1}, .., alpha_{n-1-i}. So for n >= L the numbers [b_n]_0, .., [b_n]_{L-1} are fixed polynomials in alpha_{n-1}, .., alpha_{n-L}. QED

## 3. Reduction to periodic sequences

Let P = 2N be even. For v in (-1,1)^P (extended P-periodically) and z = e^{i theta} let

 M_v(theta) = z^{-P/2} · product_{n=P-1..0} rho_n^{-1} [[z, -v_n],[-v_n z, 1]] = [[A, B],[conj B, conj A]], |A|^2 - |B|^2 = 1. (3.1)

(Each factor, multiplied by z^{-1/2}, lies in SU(1,1).) Let Delta_v = tr M_v = 2 Re A and let gamma_v(theta) >= 0 be defined by cosh(P gamma_v) = max(1, |Delta_v|/2). Put H(v) = int_T W gamma_v d theta >= 0.

**Proposition 3.** Let alpha be real, |alpha_n| < 1, alpha_n -> 0, V := sum_n|alpha_{n+P} - alpha_n| < infinity, and v^{(k)} = (alpha_{Pk}, .., alpha_{Pk+P-1}). Then

 Lambda_A(J(alpha)) < infinity <=> sum_k H(v^{(k)}) < infinity.

*Proof.* Let r = max|alpha_n| < 1 and G(v) = sum_{n mod P} g(v_n, v_{n-1}, .., v_{n-L}) with indices mod P. The function g of Lemma 2 is Lipschitz on [-r,r]^{L+1}. For n in the block k with Pk >= L and 0 <= j <= L, the number alpha_{n-j} differs from the periodic extension of v^{(k)} at n - j by at most sum_i |alpha_{n-j+iP} - alpha_{n-j+(i-1)P}| over 1 <= i <= L/P + 1. Summed over n and j this is at most C·V. So I_{PK} = sum_{k<K} G(v^{(k)}) + O(1), uniformly in K. Moreover I_N - I_{P[N/P]} is bounded, since it is a sum of fewer than P values of g on [-r,r]^{L+1} (for N >= L + P). By (1.3) and Lemma 1, Lambda_A(J(alpha)) < infinity if and only if the sums sum_{k<K}G(v^{(k)}) are bounded above. It remains to show

 G(v) = (P/pi) H(v) for all v in (-1,1)^P. (3.2)

For the P-periodic sequence v Lemma 2 gives I_{PK} = K G(v) + O(1). Since |phi_{PK}| = |phi_{PK}^*| and (phi_{PK}, phi_{PK}^*)^T = z^{PK/2} M_v^K (1,1)^T, we have 2|phi_{PK}|^2 = |M_v^K(1,1)^T|^2. So |K^{-1}log|phi_{PK}|^2| <= C for all theta and K, because ||M^{-1}|| = ||M|| for M in SU(1,1). If |Delta_v(theta)| < 2, M_v is similar to a rotation and K^{-1}log|phi_{PK}|^2 -> 0 = 2P gamma_v. If |Delta_v| > 2, M_v has the eigenvalues ± e^{± P gamma_v}, and K^{-1}log|phi_{PK}|^2 -> 2P gamma_v unless (1,1)^T is an eigenvector. The exceptional theta are finitely many: |Delta_v| = 2 has finitely many solutions, because Delta_v is a trigonometric polynomial of degree P/2 with leading coefficient product rho_n^{-1}; and if (1,1)^T is an eigenvector of M_v, then A + B = z^{-P/2}phi_P(z) is real, i.e. phi_P = phi_P^* at z; the polynomials phi_P and phi_P^* are different, since their leading coefficients kappa_P and -v_{P-1}kappa_P are. By dominated convergence G(v) = lim K^{-1}I_{PK} = 2P int W gamma_v d theta/2pi. QED

*Consequence.* H = (pi/P)G is Lipschitz on [-r,r]^P. So in sum_k H(v^{(k)}) the vectors v^{(k)} may be replaced by any other vectors u^{(k)} in [-r,r]^P with sum_k|v^{(k)} - u^{(k)}| < infinity. (3.3)

## 4. The size of H(v) for small v

Put theta_h = 2pi h/P = pi h/N, h mod P; let 2m_h be the order of the zero of W at theta_h, K_A := {h mod P: m_h >= 1} (the critical indices; K_A = -K_A, m_{-h} = m_h). |v| is the maximum norm.

For v = 0: A = e^{iP theta/2}, B = 0. A and B are real-analytic in (theta, v), and M_{-v} = sigma M_v sigma with sigma = diag(1,-1), so A is even and B is odd in v. Hence, uniformly in theta, A - e^{iP theta/2} and its theta-derivative are O(|v|^2), B and its theta-derivative are O(|v|). In particular H(-v) = H(v).
Near theta_h, (-1)^h Im A has at v = 0 the simple zero theta_h with derivative P/2. By the implicit function theorem there is for small |v| exactly one zero theta_h^*(v) of Im A near theta_h; it is real-analytic and even in v. Put

 s_h = theta_h^* - theta_h = O(|v|^2), q_h = |B(theta_h^*)| = O(|v|).

**Lemma 4.** There are eps_0 > 0 and c, C > 0, depending on W and P only, such that for |v| <= eps_0
c sum_h q_h^2 (|s_h| + q_h)^{2m_h} <= H(v) <= C sum_h q_h^2 (|s_h| + q_h)^{2m_h}.

*Proof.* Since |A|^2 - |B|^2 = 1, (Delta_v/2)^2 - 1 = (Re A)^2 - 1 = |B|^2 - (Im A)^2. So

 sinh(P gamma_v) = (|B|^2 - (Im A)^2)_+^{1/2}. (4.1)

Choose eta > 0 so small that the intervals U_h = [theta_h - eta, theta_h + eta] are disjoint, that c|theta - theta_h|^{2m_h} <= W(theta) <= C|theta - theta_h|^{2m_h} on U_h, and that P eta <= pi/2. Outside the U_h, |Delta_0| = 2|cos(P theta/2)| <= 2cos(P eta/2) < 2, so |Delta_v| < 2 and gamma_v = 0 for small |v|. On U_h, (-1)^h d(Im A)/d theta lies in [P/4, P] for small |v|. So P|x|/4 <= |Im A| <= P|x| with x = theta - theta_h^*, and |B| differs from q_h by at most C|v||x|.
*Upper bound.* If gamma_v(theta) > 0, theta in U_h, then P|x|/4 < q_h + C|v||x|, so |x| <= 8q_h/P for small |v|. There P gamma_v <= sinh(P gamma_v) <= |B| <= 2q_h, and W <= C(|s_h| + |x|)^{2m_h} <= C(|s_h| + q_h)^{2m_h}. The integral over U_h is at most C q_h · q_h (|s_h| + q_h)^{2m_h}.
*Lower bound.* For |x| <= q_h/(4P): |Im A| <= q_h/4 and |B| >= 3q_h/4 for small |v|, so gamma_v >= c q_h (all quantities are bounded). And W >= c|s_h + x|^{2m_h}, where for x of the sign of s_h and q_h/(8P) <= |x| <= q_h/(4P) we have |s_h + x| = |s_h| + |x| >= c(|s_h| + q_h). So the integral over U_h is at least c q_h · q_h(|s_h| + q_h)^{2m_h}. QED

(Critical points outside the grid {theta_h} play no role here: gamma_v vanishes near them.)

## 5. The expansion of q_h; origin of the cubic form

For v in R^P let a_h = P^{-1} sum_{n=0}^{P-1} v_n e^{i theta_h n}, w_h = e^{-i theta_h}; so v_n = sum_h a_h w_h^n (0 <= n < P), a_{-h} = conj a_h. |a| = max|a_h| is comparable to |v|. Let a^{nc} be the part of a with indices outside K_A, and for h not in K_A

 T_h(a) = sum c(w_{j_1}, w_{j_2}, w_{j_3}) a_{j_1}a_{j_2}a_{j_3}, j_1, j_2, j_3 in K_A, j_1 + j_2 + j_3 = h mod P. (5.1)

*The coefficients are finite:* w_{j_1}w_{j_2} = 1 would give h = j_3 in K_A, and w_{j_2}w_{j_3} = 1 would give h = j_1 in K_A. In the same way all c in the definition of N_3 are finite. Also T_{-h}(a) = conj T_h(a).

**Lemma 5.** For small |v|:
(i) for every h: | q_h - P|a_h| | <= C|a|^3 and |s_h| <= C|a|^2;
(ii) for h not in K_A: | q_h/R - P|a_h - T_h(a)| | <= C(|a^{nc}||a|^2 + |a|^5), where R = product rho_n^{-1} in [1,2].

*Proof.* Put phi_n = z^n u_n. By (1.1), (u_{n+1}, phi^*_{n+1})^T = rho_n^{-1}(1 + X_n)(u_n, phi_n^*)^T with X_n = [[0, -v_n z^{-n-1}],[-v_n z^{n+1}, 0]]. Multiplying out,

 A = e^{iP theta/2} R (1 + Q(theta) + O(|v|^4)), Q(theta) = sum_{n_1>n_2} v_{n_1}v_{n_2} z^{-(n_1-n_2)},
 B = e^{iP theta/2} R B~, B~ = - sum_n v_n z^{-n-1} - sum_{n_1>n_2>n_3} v_{n_1}v_{n_2}v_{n_3} z^{-(n_1-n_2+n_3)-1} + O(|v|^5),

also after differentiation in theta. (i) is clear from this, since B~ = -w_h P a_{-h} + O(|v|^3) at theta_h^* = theta_h + O(|v|^2), and |a_{-h}| = |a_h|.
(ii) Im A = 0 at theta_h + s_h means P s_h/2 + Im Q(theta_h) = O(|v|^4), so s_h = -(2/P) Im Q(theta_h) + O(|v|^4). Inserting theta = theta_h + s_h in B~ we get with z_h = e^{i theta_h} = 1/w_h

 -z_h B~(theta_h^*) = S_1 - i s_h S_2 + S_3 + O(|v|^5), S_1 = sum_n v_n w_h^n = P a_{-h}, S_2 = sum_n (n+1)v_n w_h^n, S_3 = sum_{n_1>n_2>n_3} v_{n_1}v_{n_2}v_{n_3} w_h^{n_1-n_2+n_3}. (5.2)

i s_h S_2 and S_3 are, up to O(|v|^5), cubic forms in a. Replacing a by its critical part changes them by O(|a^{nc}||a|^2). So we may now assume a_j = 0 for j not in K_A in these two terms. Since h is not in K_A = -K_A, all numbers

 x_j := w_j w_h, j in K_A,

are P-th roots of unity different from 1, and so are w_j/w_h = conj x_{-j}. We use for x^P = 1, x != 1: sum_{n=0}^{P-1} x^n = 0, sum_{n=0}^{P-1} n x^n = P/(x - 1).
*S_2.* S_2 = P sum_j a_j/(x_j - 1).
*Q.* Q(theta_h) = sum_{j,i} a_j a_i sum_{n_1>n_2} x_j^{n_1}(w_i/w_h)^{n_2}, and the inner sum is sum_{n_1} x_j^{n_1}((w_i/w_h)^{n_1} - 1)/((w_i/w_h) - 1), i.e. P/((w_i/w_h) - 1) if x_j w_i/w_h = w_jw_i = 1 and 0 otherwise. So i = -j and Q(theta_h) = P sum_j |a_j|^2/(conj x_j - 1). With Y := sum_j |a_j|^2/(x_j - 1): s_h = 2 Im Y + O(|v|^4).
*S_3.* S_3 = sum a_{j_1}a_{j_2}a_{j_3} E(x_{j_1}, y, x_{j_3}), y = w_{j_2}/w_h, E(x,y,u) = sum_{n_1>n_2>n_3} x^{n_1}y^{n_2}u^{n_3}. Summing over n_3 < n_2, then over n_2 < n_1, then over n_1, we find for P-th roots of unity x, y, u != 1:

 E = P/((u-1)(yu-1)) if xyu = 1 (then yu = 1/x != 1);
 E = (P/(u-1)) ( [yu = 1]/(x-1) - [xy = 1]/(y-1) ) if xyu != 1. (5.3)

[The sum over n_3 is (u^{n_2} - 1)/(u - 1). If yu != 1, the sum over n_2 gives ((yu)^{n_1} - 1)/(yu - 1) - (y^{n_1} - 1)/(y - 1), and the sum over n_1 gives P[xyu = 1]/(yu - 1) - P[xy = 1]/(y - 1), where xy = 1 and xyu = 1 exclude each other as u != 1. If yu = 1, it gives sum n_1x^{n_1} - P[xy = 1]/(y - 1) with sum n_1 x^{n_1} = P/(x - 1).]
- *Terms with yu = 1 or xy = 1* (j_3 = -j_2 or j_2 = -j_1): with y = conj x_{-j_2} they add up to
 P sum_j a_j/(x_j - 1) · sum_i |a_i|^2 [1/(x_i - 1) - 1/(conj x_i - 1)] = S_2 · 2i Im Y = i s_h S_2 + O(|v|^5).
 So they cancel the term -i s_h S_2 in (5.2).
- *Terms with xyu = 1:* w_{j_1}w_{j_2}w_{j_3}w_h = 1, i.e. j_1 + j_2 + j_3 = -h. Here u = 1/(xy) = 1/(w_{j_1}w_{j_2}) and yu = w_{j_2}w_{j_3}, so
 E = P/((1/(w_{j_1}w_{j_2}) - 1)(w_{j_2}w_{j_3} - 1)) = - P c(w_{j_1}, w_{j_2}, w_{j_3}), and their sum is -P T_{-h}(a).
Altogether -z_h B~(theta_h^*) = P(a_{-h} - T_{-h}(a)) + O(|a^{nc}||a|^2 + |a|^5). Since q_h = R|B~(theta_h^*)| and T_{-h}(a) = conj T_h(a), (ii) follows. QED

(So the terms with a_j|a_i|^2, which only shift the gaps, do not contribute to the size of the gap; the non-resonant triples give exactly N_3.)

## 6. Theorem 3 and Corollary 1

If sum|alpha_{n+P} - alpha_n| < infinity, the same holds for 2P; so let P = 2N be even. For the block v^{(k)} the numbers of Section 5 are the a_h(k) of the statement, because e^{i theta_h Pk} = 1. As alpha_n -> 0, |a(k)| -> 0. The second condition of Theorem 3 reads

 sum_k |a_h(k)|^{2m_h+2} < infinity (h in K_A), sum_k |a_h(k) - T_h(a(k))|^2 < infinity (h not in K_A). (6.1)

We write l^p for the l^p-spaces over k or n >= 0, and use l^p in l^r for p <= r and Hölder's inequality.

### 6.1. Lambda_A(J(alpha)) < infinity <=> (6.1), if m_h <= 3 for all h in K_A
Lemmas 4 and 5 apply to v^{(k)} for all large k; finitely many blocks do not matter, since each H(v^{(k)}) is finite. By Proposition 3 and Lemma 4 the left side is equivalent to

 sum_k q_h(k)^2(|s_h(k)| + q_h(k))^{2m_h} < infinity for all h mod P. (6.2)

*(6.2) => (6.1).* q_h in l^{2m_h+2} for all h, in particular q_h in l^8. By Lemma 5 (i), P|a| <= max_h q_h + C|a|^3, so |a(k)| <= C max_h q_h(k) for large k, and |a| in l^8, |a|^3 in l^{8/3}. For h in K_A, P|a_h| <= q_h + C|a|^3 is in l^{2m_h+2}, since 2m_h + 2 >= 4. For h not in K_A, P|a_h| <= q_h + C|a|^3 is in l^{8/3}. So |a^{nc}||a|^2 and |a|^5 are in l^{8/5}, hence in l^2, and by Lemma 5 (ii) P|a_h - T_h(a)| <= q_h + C(|a^{nc}||a|^2 + |a|^5) is in l^2.
*(6.1) => (6.2).* By (6.1) a_h in l^8 for h in K_A, so T_h(a) in l^{8/3}, a^{nc} in l^{8/3}, |a| in l^8. As before Lemma 5 (ii) gives q_h in l^2 for h not in K_A. For h in K_A, q_h <= P|a_h| + C|a|^3 is in l^{2m_h+2}, and it remains to see that q_h^2|s_h|^{2m_h} <= C q_h^2|a|^{4m_h} is summable: for m_h >= 2 because |a|^8 in l^1; for m_h = 1 because q_h^2 in l^2 and |a|^4 in l^2. QED

(Here m_k <= 3 is used: for quintic terms |a| in l^10 would suffice, but q_h^2|a|^4 in l^1 for m_h = 1 needs |a| in l^8.)

### 6.2. (6.1) <=> (C), if all m_k <= 3
Let w_k = e^{-i theta_k} for the critical points theta_k. The critical points in the grid correspond to the indices in K_A ("first kind"); the others have w_k^P != 1 ("second kind").

*(6.1) => (C).* For h in K_A put beta^{(h)}_n = a_h([n/P]) w_h^n; for critical points of the second kind put beta = 0. Then beta^{(-h)} = conj beta^{(h)}, beta^{(h)} in l^{2m_h+2}, and (S - w_h)beta^{(h)} is different from 0 only for n = Pk + P - 1, where its modulus is |a_h(k+1) - a_h(k)| <= P^{-1} sum_{n in block k}|alpha_{n+P} - alpha_n|. So (S - w_h)beta^{(h)} in l^1, and (S - w_h)^{m_h}beta^{(h)} in l^2. Since w_{j_1}w_{j_2}w_{j_3} = w_h for j_1 + j_2 + j_3 = h, N_3(beta)_n = sum_{h not in K_A} T_h(a([n/P])) w_h^n. As alpha_n = sum_h a_h([n/P])w_h^n,
rho_n := alpha_n - sum_k beta^{(k)}_n - N_3(beta)_n = sum_{h not in K_A} (a_h - T_h(a))([n/P]) w_h^n is in l^2.

*(C) => (6.1).* Let alpha = sum_k beta^{(k)} + N_3(beta) + rho as in (C), gamma^{(k)}_n = w_k^{-n}beta^{(k)}_n, D = S - 1. Then |((S - w_k)^m beta^{(k)})_n| = |(D^m gamma^{(k)})_n|. As m_k <= 3: gamma^{(k)} in l^{2m_k+2}, contained in l^8, and D^3 gamma^{(k)} in l^2.

**Lemma 6.** If gamma in l^8 and D^3 gamma in l^2 (sequences on n >= 0), then D gamma in l^4.
*Proof.* Let first u: Z -> C have finite support, u' = Du, u'' = D^2u. With psi_n = conj(u'_n)|u'_n|^2, summation by parts gives sum|u'|^4 = sum (Du)psi = sum_n u_n(psi_{n-1} - psi_n) <= C sum |u_n||u''_{n-1}|(|u'_n|^2 + |u'_{n-1}|^2), so by Hölder (1/8 + 3/8 + 1/2 = 1) ||u'||_4^2 <= C||u||_8 ||u''||_{8/3}. In the same way, with chi_n = conj(u''_n)|u''_n|^{2/3}, sum|u''|^{8/3} <= C sum |u'_n||(D^3u)_{n-1}|(|u''_n|^{2/3} + |u''_{n-1}|^{2/3}), so (1/4 + 1/2 + 1/4 = 1) ||u''||_{8/3}^2 <= C||u'||_4 ||D^3u||_2. Together ||u'||_4^3 <= C||u||_8^2 ||D^3u||_2.
Let now u = kappa(n/R)gamma_n for n >= 0, u = 0 for n < 0, with a smooth cut-off kappa = 1 on [0,1], = 0 on [2,infinity). By Leibniz' rule ||D^3u||_2 <= C||D^3 gamma||_2 + C R^{-1}||gamma||_{l^2([0,2R+3])} + C max|gamma| <= C' uniformly in R, since ||gamma||_{l^2([0,2R+3])} <= C R^{3/8}||gamma||_8. Let R -> infinity. QED

So D gamma^{(k)} in l^4 for all k, and products of three gamma's satisfy

 gamma^{(i)}gamma^{(j)}gamma^{(k)} in l^{8/3}, D(gamma^{(i)}gamma^{(j)}gamma^{(k)}) in l^2 (1/4 + 1/8 + 1/8 = 1/2). (6.3)

Write x = y mod l^2 if x - y in l^2. All polynomials in S are bounded on every l^p.
*Step 1: beta^{(k)} in l^2 for the critical points of the second kind.* Fix such k and let R_k(x) = (x^P - 1)^3 product (x - w_i)^3 over the other critical points i of the second kind. R_k(S)alpha in l^2, because (S^P - 1)alpha in l^1. R_k(S)beta^{(i)} in l^2 for all i != k, because R_k contains the factor (x - w_i)^3 and m_i <= 3. So R_k(S)beta^{(k)} = -R_k(S)N_3(beta) mod l^2. By (6.3) this is in l^{8/3}. R_k(w_k) != 0, so U R_k + V (x - w_k)^{m_k} = 1 with polynomials U, V, and beta^{(k)} = U(S)R_k(S)beta^{(k)} + V(S)(S - w_k)^{m_k}beta^{(k)} is in l^{8/3}. This holds for all k of the second kind. Hence all terms of N_3(beta) that contain a factor of the second kind are in l^{8/5}, so in l^2. The sum N' of the other terms is a sum of sequences w^n Gamma_n with w^P = 1 and Gamma a product of three gamma's; (S^P - 1)(w^n Gamma_n) = w^n(Gamma_{n+P} - Gamma_n) is in l^2 by (6.3). So R_k(S)N_3(beta) in l^2, hence R_k(S)beta^{(k)} in l^2, and by the same identity beta^{(k)} in l^2.
*Step 2.* So alpha = sum_{h in K_A} beta^{(h)} + N' mod l^2, N'_n = sum_{h not in K_A} w_h^n T_h(gamma_n), gamma_n = (gamma^{(j)}_n)_{j in K_A}. For h mod P let p_h(x) = P^{-1} sum_{j=0}^{P-1} w_h^{-j}x^j; p_h(w_i) = 1 for i = h, = 0 for i != h. By the Chinese remainder theorem there is a polynomial L_h with L_h = p_h(w_i) mod (x - w_i)^3 for all i mod P. L_h - p_h vanishes at all P-th roots of unity, so it is divisible by x^P - 1. As (S^P - 1)alpha and (S^P - 1)N' are in l^2, p_h(S)alpha = L_h(S)alpha and p_h(S)N' = L_h(S)N' mod l^2. And L_h(S)beta^{(i)} = p_h(w_i)beta^{(i)} mod l^2 for i in K_A. Therefore p_h(S)alpha = [h in K_A] beta^{(h)} + p_h(S)N' mod l^2. Finally, by (6.3), (p_h(S)N')_n = sum_{i not in K_A} w_i^n T_i(gamma_n) P^{-1} sum_j (w_i/w_h)^j = [h not in K_A] w_h^n T_h(gamma_n) mod l^2. At n = Pk, (p_h(S)alpha)_{Pk} = a_h(k). So with e_h in l^2

 a_h(k) = gamma^{(h)}_{Pk} + e_h(k) (h in K_A), a_h(k) = T_h(gamma_{Pk}) + e_h(k) (h not in K_A).

The first formula gives a_h in l^{2m_h+2}. Since T_h is a polynomial in the a_j, j in K_A, and all quantities are bounded, |T_h(a(k)) - T_h(gamma_{Pk})| <= C sum_j|e_j(k)|, and the second formula gives a_h - T_h(a) in l^2. QED

6.1 and 6.2 prove Theorem 3.

### 6.3. Corollary 1
Let the hypotheses of Theorem 3 hold and sum_{i=1}^3 1/(m_{k_i}+1) >= 1 for every triple in N_3. If beta^{(k)} in l^{2m_k+2}, then every product in N_3(beta) is in l^r with 1/r = sum 1/(2m_{k_i}+2) >= 1/2, so N_3(beta) in l^2.
(1.2) => (C): replace beta^{(k)} by (beta^{(k)} + conj beta^{(k')})/2, theta_{k'} = -theta_k; this keeps the conditions of (1.2) and, as alpha is real, the sum; then (C) holds with rho = -N_3(beta).
(C) => (1.2): add N_3(beta) + rho, which is in l^2, to one of the beta^{(k)} (0 is always critical). So for these alpha (1.2) <=> (C) <=> Lambda_A(J(alpha)) < infinity.
In the example the interior m_k are at most 2 and m = 1 at 0 and pi, so 1/(m_k+1) >= 1/3. QED

## 7. Theorems 1 and 2, Corollary 2

Here A is arbitrary (no bound for the m_k). From Lemmas 4 and 5 we get for small v in R^P, P even:

 H(v) >= c|a_h - T_h(a)|^2 - C(|a^{nc}|^2|a|^4 + |a|^{10}) for every h not in K_A, (7.1)
 H(v) <= C[ sum_{h not in K_A}|a_h - T_h(a)|^2 + sum_{h in K_A}|a_h|^{2m_h+2} + |a^{nc}|^2|a|^4 + |a|^8 ]. (7.2)

*Proof.* (7.1): H(v) >= c q_h^2 as m_h = 0; use Lemma 5 (ii). (7.2): for h not in K_A use Lemma 5 (ii). For h in K_A, q_h <= C(|a_h| + |a|^3), |s_h| <= C|a|^2, m_h >= 1, so q_h^2(|s_h| + q_h)^{2m_h} <= C(q_h^{2m_h+2} + q_h^2|a|^{4m_h}) <= C(|a_h|^{2m_h+2} + |a|^{12} + |a_h|^2|a|^{4m_h} + |a|^{6+4m_h}), and |a_h|^2|a|^{4m_h} <= |a|^8 if m_h >= 2, <= |a_h|^4 + |a|^8 if m_h = 1. QED

*Values of c.* For |w| = 1, w = e^{-i theta_0}, w^2 != 1:
 c(w,w,w) = w^2/(1-w^2)^2 = (1/w - w)^{-2} = -1/(4 sin^2 theta_0); (7.3)
 c(1,w,w) + c(w,1,w) + c(w,w,1) = [w + w(1+w) + w^2]/((1-w)(1-w^2)) = 2w/(1-w)^2 = -1/(2 sin^2(theta_0/2)). (7.4)

*Freezing.* If alpha_n = sum_j x_n^{(j)} y_n^{(j)} (finite sum) with x^{(j)} monotone, x^{(j)} -> 0, and y^{(j)} P-periodic, then sum|alpha_{n+P} - alpha_n| < infinity. In Proposition 3 we may replace x_n^{(j)} by x_{Pk}^{(j)} for n in the block k, by (3.3), since sum_k|x_{Pk} - x_{Pk+P}| < infinity (r in (3.3) is chosen in (0,1) such that it bounds the original and the frozen blocks; this is possible in all cases below). The Fourier coefficients a(k) below are those of the frozen blocks. All sequences below satisfy |alpha_n| < 1 and alpha_n -> 0. (In Theorem 1: |alpha_n| <= 2c_0 <= 1/2, |alpha'_n| <= 1/2 + 1/64.)

*Remainder of the statements "P_A(S)alpha' not in l^2".* Let x_n > 0 be decreasing, (Dx) in l^1, e^{i omega} not one of the points e^{-i theta_k}, 2 omega not in 2piZ, and sum x_n^2 = infinity, e^{i omega P} = 1. Then P_A(S)(x_n cos(omega n)) is not in l^2. Indeed P_A has real coefficients (the critical set is symmetric), and P_A(S)(x_n e^{i omega n}) = P_A(e^{i omega})e^{i omega n}x_n + l^1. So the sequence is x_n Re(P_A(e^{i omega})e^{i omega n}) + l^1. Since P_A(e^{i omega}) != 0 and e^{i omega n}, e^{-i omega n} are different characters, the periodic factor is not identically zero; on a residue class mod P where it is not zero the sum of the squares diverges, because x is decreasing. On the other hand (1.2) implies P_A(S)alpha in l^2, since P_A(x) is divisible by (x - e^{-i theta_k})^{m_k}. (7.5)

### 7.1. Theorem 1
P = 8, N = 4, theta_h = pi h/4. +-1 in K_A with m_1 = mu(sqrt 2)/2 >= 3; +-3 not in K_A, because A(-sqrt 2) != 0; 0, 4 in K_A; +-2 arbitrary. Let t = c_0 r_{8k}.
*(1.2).* beta^{(+-1)}_n = c_0 r_n e^{-+ i pi n/4}, all other beta = 0. Dr in l^1, so (S - w)^m beta in l^2; beta in l^{2m_1+2} as (2m_1+2)s >= 8s > 1.
*(a).* a_{+-1} = t, all other a_h = 0, a^{nc} = 0. The sums of three numbers +-1 are +-1, +-3, so T_3(a) = c(w_1,w_1,w_1)t^3 = -t^3/2 by (7.3) with theta_0 = pi/4. By (7.1) H >= c t^6/4 - C t^10. Since sum_k t^6 = c_0^6 sum_k (8k+1)^{-6s} = infinity (6s <= 1) and t -> 0, sum H = infinity, and Lambda_A(J(alpha)) = infinity by Proposition 3.
*(b).* alpha'_n = 2t cos(pi n/4) - t^3 cos(3 pi n/4) on the frozen block, so a_{+-1} = t, a_{+-3} = -t^3/2 = T_{+-3}(a), and a_h = 0 = T_h(a) for the other h not in K_A (T_h depends only on the critical a_j, and these did not change). |a^{nc}| = t^3/2. By (7.2) H <= C(t^{2m_1+2} + t^{10} + t^8) <= C t^8, summable since 8s > 1. So Lambda_A(J(alpha')) < infinity. By (7.5) with x_n = r_n^3, omega = 3pi/4, sum r_n^6 = infinity, P_A(S)alpha' = P_A(S)alpha - c_0^3 P_A(S)(r_n^3 cos(3 pi n/4)) is not in l^2. QED

### 7.2. Theorem 2
P = 6, N = 3. m_0 = mu(2) + 1 >= 3, m_{+-1} >= 2, m_3 >= 1; +-2 not in K_A, because A(-1) != 0. So K_A = {0, +-1, 3}. Let b = b_{6k}, c = c_{6k}.
*(1.2).* beta^{(0)} = b_n, beta^{(+-1)}_n = c_n e^{-+ i pi n/3}: b_n in l^8 (8s_0 > 1), c_n in l^6 (6s_1 > 1).
*(a).* a_0 = b, a_{+-1} = c, a_3 = 0, a^{nc} = 0. For j_i in {0, +-1}, j_1+j_2+j_3 = 2 mod 6 only for the permutations of (0,1,1). By (7.4) with theta_0 = pi/3, T_2(a) = -2bc^2 = T_{-2}(a). By (7.1) H >= 4c' b^2c^4 - C(b^{10} + c^{10}) with c' > 0. sum b^2c^4 = infinity, as 2s_0 + 4s_1 <= 1, and b^{10}, c^{10} are summable. So Lambda_A(J(alpha)) = infinity.
*(b).* Now a_{+-2} = -2bc^2 = T_{+-2}(a), the critical coefficients are unchanged, |a^{nc}| = 2bc^2. By (7.2) H <= C(b^{2m_0+2} + c^{2m_1+2} + b^2c^4(b+c)^4 + (b+c)^8) <= C(b^8 + c^6), summable. So Lambda_A(J(alpha'')) < infinity. (7.5) with x_n = b_nc_n^2, omega = 2pi/3 gives P_A(S)alpha'' not in l^2. QED

### 7.3. Corollary 2
Take P = 2N, theta_0 = theta_l, w = w_l = e^{-i theta_0}; l != 0, N mod P.
*(a).* m_l = 3, a_{+-l} = t = c_0 r_{Pk} (all others 0). Since 3 theta_0 is noncritical, 3l is not in K_A; so 3l != +-l and 3l != -3l mod P (otherwise 3 theta_0 would be 0 or pi). The sums of three numbers +-l are +-l and +-3l, so T_{+-3l}(a) = c(w,w,w)t^3 = -t^3/(4 sin^2 theta_0), and T_h(a) = 0 for the other h not in K_A. alpha' has a_{+-3l} = -t^3/(4 sin^2 theta_0). Now the proof of Theorem 1 applies word by word.
*(b).* m_0 = 3, m_l in {2,3}, a_0 = b, a_{+-l} = c. 2l is not in K_A, so 2l != 0, +-l, and 2l != -2l mod P. The triples of {0, +-l} with sum 2l mod P are the permutations of (0,l,l) and, if 5l = 0 mod P, also (-l,-l,-l) (3l = 2l is impossible). By (7.4) T_{+-2l}(a) = -bc^2/(2 sin^2(theta_0/2)) + O(c^3), T_{+-3l}(a) = O(c^3) if 3l is not in K_A, and T_h(a) = 0 for the other h not in K_A. Here c^3 is square summable, since 6s_1 > 1. (7.1) with h = 2l gives H >= c' b^2c^4 - C(c^6 + b^{10} + c^{10}), c' > 0, so sum H = infinity. alpha'' has a_{+-2l} = -bc^2/(2 sin^2(theta_0/2)); so a_h - T_h(a) = O(c^3) for all h not in K_A, and (7.2) gives H <= C(c^6 + b^8 + c^{2m_l+2} + b^2c^4(b+c)^4 + (b+c)^8), summable. (1.2) for alpha and P_A(S)alpha'' not in l^2 follow as in Theorem 2 (omega = 2 theta_0). QED

## 8. Remarks, special and degenerate cases

1. *Which hypotheses are used.* Only the values H(v^{(k)}) matter (Proposition 3), and this step needs no bound for the m_k. m_k <= 3 enters in Section 6 only (l^8). In Theorem 1, s > 1/8 is needed for (1.2) if m_1 = 3, and s <= 1/6 for sum r_n^6 = infinity: for s > 1/6 (7.2) gives Lambda_A(J(alpha)) < infinity. The parameter ranges are not empty (Theorem 2: 2/8 + 4/6 = 11/12 < 1).
2. *A = 1* (Killip-Simon functional). The critical points are 0 and pi, m = 1; three critical frequencies always add up to a critical one, N_3 = 0. Theorem 3 says: a_0, a_N in l^4 and all other a_h in l^2. For P = 2 this is alpha in l^4. This agrees with the Killip-Simon theorem: with p_{n+1}^2 = (1 - alpha_{2n-1})(1 - alpha_{2n}^2)(1 + alpha_{2n+1}) and q_n = (1 - alpha_{2n-1})alpha_{2n} - (1 + alpha_{2n-1})alpha_{2n-2}, for alpha_{2n} = x, alpha_{2n+1} = y slowly varying, p^2 - 1 = -(x^2 + y^2) + x^2y^2 and q = -2xy, so J - J_0 is Hilbert-Schmidt if and only if x, y in l^4.
3. *All grid points critical.* If K_A = Z/P, there is no second condition in (6.1), and Theorem 3 reads a_h in l^{2m_h+2} for all h; (C) reduces to (1.2) on the grid. This is consistent with 6.2: N_3(beta) is then a sum over triples that contain a critical point of the second kind.
4. *Triples with w_{j_1}w_{j_2} = 1.* They are never in N_3, so the denominators of c do not vanish. Their contribution to the gap is cancelled exactly by the displacement s_h (Lemma 5). So it is important to measure the gap at theta_h^* and not at theta_h.
5. *Sizes.* For h not in K_A, (4.1) gives int_{U_h} W gamma_v ~ pi W(theta_h) q_h^2/P^2. So in Theorem 1 (a) for A = (x - sqrt 2)^6, H(v)/t^6 -> 2·256·pi·16/64 = 128 pi; for alpha' only the critical gaps remain and H(v')/t^8 -> 40 pi. In Theorem 2 (a) for A = (x-2)^2(x-1)^4, H(v)/(b^2c^4) -> 864 pi.

## 9. Numerical checks (evidence only; no proof uses them)

- `code_blind_A/check_cubic.py`: Lemma 5 (ii) for P = 6..14 and random symmetric critical sets, with a noncritical part of size t^3: |-z_h B~(theta_h^*) - P(a_{-h} - T_{-h}(a))|/t^5 is constant for t = 0.04, 0.02, 0.01, while |T|/t^3 is of order one.
- `code_blind_A/check_reduction.py`: (1) the sums of the local terms of Lemma 2 agree with int W log|phi_N|^2 up to 10^{-13}, and the terms with n >= L depend on alpha_n, .., alpha_{n-L} only; (2) identity (3.2) for random v, P = 6 and 8, to 14 digits; (3) Lemma 4 for 120 random v: the quotient lies between 0.4 and 13; (4) Theorem 1: H(v)/t^6 = 402.49 at t = 0.0125 (128 pi = 402.12), H(v')/t^8 = 127.0 (40 pi = 125.7); Theorem 2: H(v)/(b^2c^4) = 2722.8 (864 pi = 2714.3), H(v'')/(b^8+c^6) bounded; (5) the sequences of Theorem 1 with s = 1/7, c_0 = 1/4 up to N = 2^{20}: I_N(alpha) - I_N(alpha') grows from 1.956 (N = 2^{15}) to 2.584 (N = 2^{20}), the predicted increment is 0.619.
- `code_blind_A/check_corollary2.py`: Corollary 2 for eight angles, among them theta_0 = 2pi/5 and 4pi/5 (5l = 0 mod P): the limits agree with 2 pi W(3 theta_0)/(16 sin^4 theta_0) and 2 pi W(2 theta_0)/(4 sin^4(theta_0/2)), and the quotients for alpha', alpha'' are bounded.

## 10. Imported facts
Checked in B. Simon, *OPUC on one foot*, arXiv:math/0502485 (convention Phi_{n+1} = z Phi_n - conj(alpha_n) Phi_n^*, the one of (1.1)):
- (F1) Verblunsky's theorem (Theorem 2.3 there): the map from probability measures on the circle to their Verblunsky coefficients is a bijection onto the sequences in the open disc (completed by the finite sequences that end on the unit circle), and a homeomorphism for the weak topology and componentwise convergence.
- (F2) Theorem 4.1 there: Phi_n has all its zeros in the open unit disc, Phi_n^* has none in the closed disc.
- (F3) Theorem 4.3 there: for a nontrivial probability measure mu, d mu_n = d theta/(2pi|phi_n|^2) is a probability measure with alpha_j(mu_n) = alpha_j(mu) for j < n and alpha_j(mu_n) = 0 for j >= n. By (F1) mu_n -> mu weakly.
Standard tools: Jensen's inequality, monotone and dominated convergence, Lusin's theorem, the implicit function theorem (real-analytic version), the Chinese remainder theorem, Hölder's inequality. The sum rules of the literature are not used.

## 11. Literature
Searched from 05:38 to 05:46 PT, after version 1 of this report was saved. No page with text of this project appeared.
- F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, *On generalized sum rules for Jacobi matrices*, arXiv:math/0311469 (IMRN 2005): the functional Lambda_A is the one of their Definition 1.1; Theorem 1.4 characterizes Lambda_A(J) < infinity by the convergence of a series of local terms. In Section 6.3 they expect the quadratic condition <A(J_0)dj, dj> < infinity to play a role in a counterpart of Simon's conjecture for Jacobi matrices. No explicit condition on the coefficients is given.
- M. Lukic, *On a conjecture for higher-order Szegő theorems*, arXiv:1210.6953: disproves Simon's first conjecture on the circle and proposes the condition that is called (1.2) here (his Conjecture 1.2), with doubts about its truth. L. Golinskii, A. Zlatoš, arXiv:math/0509192, Theorem 1.4: for alpha in l^4 the condition is P(S)alpha in l^2. This agrees with (6.1): a_h in l^4 implies T_h(a) in l^{4/3}, so the conditions reduce to a_h in l^2 for h not in K_A, i.e. to P_A(S)alpha in l^2.
- arXiv:2601.12332 (January 2026) announced a proof of the condition (1.2) for all critical points and multiplicities. This would contradict Theorem 1 (a), whose weight is W_A = 64 (1-cos(theta-pi/4))^3 (1-cos(theta+pi/4))^3 (1-cos theta)(1+cos theta) for A = (x-sqrt 2)^6. The paper was withdrawn by its author on 25 January 2026 (two proofs incorrect).
- J. Yan, *A mixed-resonance counterexample to the Lukic conjecture*, arXiv:2607.26419 (July 2026): alpha_n = c(n+1)^{-3/20}(1 + (-i)^n), critical angles 0 and pi/2 with m = 3, satisfies (1.2), but the weighted entropy is -infinity. This is the same mechanism as in part (a) of Theorems 1 and 2 (3/20 lies in (1/8, 1/6]), for complex coefficients and a critical set that is not symmetric; so it does not concern Jacobi matrices. Part (b), the condition (C) and Theorem 3 are not in that paper; it only says that additional mixed-frequency conditions are needed.
- For Jacobi matrices I found necessary and sufficient conditions on the coefficients only for low order (Killip-Simon; Laptev-Naboko-Safronov; Kupin), and no paper with Theorems 1-3 or the condition (C).
The check `code_blind_A/check_direct.py` integrates W_A log|phi_N|^2 over the whole circle by brute force, without the lemmas of this report: for A = (x-sqrt 2)^6 and constant amplitude t the growth per period divided by 1024 t^6 is 1.31, 1.15, 1.06 for t = 0.2, 0.15, 0.1 (predicted limit 1), and 0.059, 0.020, 0.005 for alpha'. *Cross-check with arXiv:2607.26419.* For alpha_n = t(1 + (-i)^n) and the weight (1-cos theta)^3(1-sin theta)^3 the same program gives growth per period/t^6 = 22.4, 19.2, 17.3, 16.6 for t = 0.2, 0.15, 0.1, 0.07. The sextic coefficients of that paper (2·16/41 per site after division by 41/8) give the limit 4·(41/8)·(32/41) = 16. For complex coefficients the middle factor in (5.1) has to be conjugated (evidence only, not proved here): the noncritical frequencies are pi and 3pi/2, the values of c(w_1, conj w_2, w_3) are -1/2 and -1/2, the weight is 8 at both points, and by Remark 5 the growth per period is (P/pi) sum_h pi W(theta_h)q_h^2/P^2 = 4·8·(1/4 + 1/4)t^6 = 16 t^6. So the form c agrees with an independent computation in the literature.
