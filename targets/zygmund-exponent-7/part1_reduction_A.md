Curated by Paata Ivanisvili

# N133, constructor A, Part I: the reduction to a local statement for exponential sums [proved]

(Separate lemma, to be checked independently of Part II. Written Tuesday 29 December 2026, 19:10-19:50 PT.)

## I.0 Notation and statement

e(x) = e^{2 pi i x}, T = R/Z, |.| = Lebesgue measure on T or on R, ||.|| = norm of L^2(T), v_s = f(. + s). C, C_1, C_2, ... are absolute constants >= 1.
For an interval W with centre c and length l let 5W be the interval with centre c and length 5l. E_n = set of all functions p(x) = sum_{j=1}^n c_j e(lambda_j x), c_j complex, lambda_j real
(coefficients may be 0, so E_n is contained in E_{n+1}).

**Definition (local statement (LF')).** A function F: N x (0,1/100] -> [0,infinity), nondecreasing in each variable, is *admissible* if the following holds for all n, rho, all p in E_n, all bounded
intervals W and all measurable H in 5W with |H| <= rho |5W|:
  |p| <= 1 on 5W \ H  ==>  (1/|W|) int_W |p|^2 <= e^{2F(n,rho)}.

F(n,rho) = C n is admissible by Nazarov's Turan lemma [N93, Theorem 1.5]: (TN) for p in E_n, an interval I and a measurable G in I, |G| > 0:
sup_I |p| <= (316 |I|/|G|)^{n-1} sup_G |p|.

For real n >= 1 let K_2 = 2^{15} and
  Phi_F(n) = sup{ (F([16n], 3 rho) + log(en)) / rho : 1/(K_2 n) <= rho <= 1/500 }.
Phi_F is nondecreasing, and Phi_F(n) >= K_2 n.

> **Theorem R (reduction).** There is an absolute constant C_1 such that for every admissible F, all R >= 1, all Lambda in Z with R(Lambda) <= R and all measurable E in T with mu(E) > 0,
>   log C(E,Lambda) <= C_1 log^3(2en) Phi_F(2n),   n = R/mu(E).

> **Corollary R1.** (a) If F(n,rho) = A(n)(n rho + 1) is admissible with a nondecreasing A >= 1, then log C(E,Lambda) <= C n log^4(2en) A(32n). So if A(n) = n^{o(1)}, then beta* = 1.
> (b) If F(n,rho) = min{C n, A log^b(en) (n rho + 1)^a} is admissible for some a >= 1, b >= 0, A >= 1, then log C(E,Lambda) <= C(A,a,b) n^{2 - 1/a} log^{b+3}(2en). So beta* <= 2 - 1/a < 2.

*Proof of the corollary.* (a) For 1/(K_2 n) <= rho <= 1/500 we have (A(16n)(48 n rho + 1) + log(en))/rho <= C n A(16n) log(en). (b) Let N = n rho >= 1/K_2. If N <= n^{1/a}, then
(N+1)^a/rho <= C(a) max(1,N)^a n/N <= C(a) n max(1,N^{a-1}) <= C(a) n^{1+(a-1)/a}; if N > n^{1/a}, then n/rho = n^2/N <= n^{2-1/a}; and log(en)/rho <= K_2 n log(en). #

## I.1 Preliminaries

*Reduction to polynomials.* Trigonometric polynomials with spectrum in Lambda are dense in L^2_Lambda, so it is enough to consider them. Let f be such a polynomial, f not 0, Lambda_f = spec f (finite),
f = sum_{lambda in Lambda_f} c_lambda e(lambda x), c_lambda not 0. If |f| is constant, then ||f||^2 = mu(E)^{-1} int_E |f|^2. So let |f| be non-constant. Then |f|^2 is a non-constant real trigonometric
polynomial, its level sets are finite, and mu(t) = |{x : |f(x)| <= e^t}| is a continuous nondecreasing function of t, with values 1 for large t.

*(E) Exceptional subspace.* For measurable E' in T, |E'| > 0, there is a subspace V of L^2_{Lambda_f} with dim V <= 4R/|E'| and int_{E'} |g|^2 >= (1/2)|E'| ||g||^2 for all g in L^2_{Lambda_f}, g orthogonal to V.
[In the basis of the exponentials the form int_{E'}|g|^2 has the matrix |E'| Id + T_0, where T_0 is Hermitian and ||T_0||_{HS}^2 = sum_{lambda != lambda'} |hat chi_{E'}(lambda - lambda')|^2 <=
R sum_{r != 0} |hat chi_{E'}(r)|^2 <= R|E'|. So T_0 has at most 4R/|E'| eigenvalues below -|E'|/2; let V be spanned by the corresponding eigenvectors.] Also ||P chi_{H} P|| <= |H| + (R|H|)^{1/2} for every
measurable H, P = projection onto L^2_{Lambda_f}.

**Proposition S (one step).** Let t be real, nu = mu(t) in (0,1), n = R/nu (so n >= 1). Then (i) ||f||^2 <= 2 e^{2t}, or (ii) there are g >= 0 and c in (0,1] with
  mu(t+g) >= (1+c) nu,  g <= C_2 log^2(en) Phi_F(n) c,  c >= 1/(C_2 n log^2(en)).

*Proposition S implies Theorem R.* Let I = int_E |f|^2 > 0, mu = mu(E), and e^{2t_0} = 2I/mu. By Chebyshev's inequality mu(t_0) >= mu/2. We apply Proposition S repeatedly, t_{j+1} = t_j + g_j, as long as
mu(t_j) < 1 and (i) fails for t_j. Here n_j = R/mu(t_j) <= 2n, n = R/mu. Since c_j <= 1, sum_j c_j <= 2 sum_j log(1+c_j) <= 2 log(2/mu) <= 2 log(2en). As the c_j have a positive lower bound, the process stops,
at t_J say, and ||f||^2 <= 2 e^{2t_J}. Phi_F is nondecreasing, so t_J - t_0 = sum g_j <= C_2 log^2(2en) Phi_F(2n) * 2 log(2en), and ||f||^2 <= (4/mu) e^{2(t_J - t_0)} I. #

*From now on* t = 0 (replace f by e^{-t}f), E = {|f| <= 1}, H = T \ E, |E| = nu, n = R/nu, L = log(en), eps = 1/(K_2 n). E is a finite union of closed arcs and points; let E° be its interior.
*Terminal case:* 1 - nu <= eps. Then |H| <= nu/(K_2 R) <= 1/(K_2 R), and by (E) int_H |f|^2 <= (2^{-15} + 2^{-7.5}) ||f||^2 <= (1/2)||f||^2; so ||f||^2 <= 2 int_E |f|^2 <= 2, which is (i). Let now 1 - nu > eps.

## I.2 Step 1: the clean radius

For z in T and 0 < r <= 1/2 let D_r(z) = |H cap [z-r,z+r]|/(2r). For z in E° the function r -> D_r(z) is continuous, 0 for small r, and D_{1/2}(z) = 1 - nu > eps. Let r(z) in (0,1/2) be the largest number such that
D_{r'}(z) <= eps for all 0 < r' <= r(z). So D_{r(z)}(z) = eps. Let sigma in (0,1/2) be a median of r on E:
  E^1 = {z in E° : r(z) >= sigma},  E^2 = {z in E° : r(z) <= sigma},  |E^1| >= nu/2,  |E^2| >= nu/2.

## I.3 Step 2: filling the neighbourhood of the clean points at a polynomial price

Let N = union over z in E^1 of (z - sigma/4, z + sigma/4).

**Lemma A.** int_N |f|^2 <= 20 M, where M = 512 ceil(n).

*Proof.* Let t_1, ..., t_M be independent and uniformly distributed in [0, sigma/4]. For z in E^1, P(z + t_k in H) <= 2 D_{sigma/4}(z) <= 2 eps. Let E' = {z in E^1 : z + t_k in E for all k}. The mean of |E^1 \ E'| is at most
2M eps |E^1| <= |E^1|/16 (as 2M eps <= 2^{11} n/(K_2 n) = 1/16). So the event G = {|E'| >= nu/4} has probability >= 7/8. On G take V from (E) for E'; dim V <= 16n. Let A be the space of the a in C^M with
g_a := sum_k a_k v_{t_k} orthogonal to V; its codimension is at most 16n. On E' all |f(z+t_k)| <= 1, so ||g_a||^2 <= (2/|E'|) int_{E'} |g_a|^2 <= 2M|a|^2 for a in A. Let Pi be the orthogonal projection of C^M onto A and
let u_1, ..., u_M be the unit vectors. sum_i <Pi u_i, u_i> = dim A >= M - 16n, and each term is <= 1; so <Pi u_i,u_i> >= 1/2 for all but at most 32n <= M/16 indices i ("selected" indices). For a selected i let a = Pi u_i;
then a_i = |a|^2 = <Pi u_i,u_i> >= 1/2, and dividing by a_i we get
  f(x + t_i) = sum_{k != i} b_k f(x + t_k) + h_i(x) for all x,  sum_{k != i} |b_k|^2 = 1/a_i - 1 <= 1,  ||h_i||^2 <= 2M/a_i <= 4M.                                    (1)
The t_k are exchangeable, so P(G holds and 1 is not selected) <= 1/16.
Let y in N, |y - z| < sigma/4, z in E^1. Given t_1, the point y - t_1 + t_k (k >= 2) is uniformly distributed in an interval of length sigma/4 in [z - sigma/2, z + sigma/2], and H has measure <= sigma eps in the latter;
so it lies in H with probability <= 4 eps. As 4M eps <= 1/8, with probability >= 7/8 - 1/16 - 1/8 >= 1/2 the event G holds, 1 is selected and y - t_1 + t_k in E for all k >= 2. Then (1) with i = 1, x = y - t_1 gives
|f(y)|^2 <= 2M + 2|h_1(y - t_1)|^2. Hence |f(y)|^2 <= 4M + 4 E[ |h_1(y - t_1)|^2 ; G, 1 selected ]. We integrate over y in N and get 4M + 16M. (All choices can be made measurable in t.) #

N is open and contains E^1. So |N| >= nu/2, and N = T or every component of N is an arc of length >= sigma/2.

## I.4 Step 3: on windows of length sigma/32 f is an exponential sum with 16n terms ("determinantal selection")

Let sigma_1 = sigma/32, m = [16n], e_lambda(x) = e(lambda x), and let <u,v> = (1/sigma_1) int_0^{sigma_1} u conj(v) dx.

**Lemma B.** There are m frequencies in Lambda_f (or fewer) with span T* in L^2([0,sigma_1]) such that sum_{lambda in Lambda_f} |c_lambda|^2 dist(e_lambda, T*)^2 <= kappa_2^2 := C n^5, where the distance is taken in the
norm of <.,.>. Consequently, if Pi* is the orthogonal projection onto T* and p_{x_0}(x) = sum_lambda c_lambda e(lambda x_0) (Pi* e_lambda)(x), then p_{x_0} in E_m for every x_0 and
  int_T (1/sigma_1) int_0^{sigma_1} |f(x_0 + x) - p_{x_0}(x)|^2 dx dx_0 <= kappa_2^2.                                                                                  (2)

*Proof.* If f has at most m frequencies, take all of them. Let #Lambda_f > m. Let E'' = {z : z + s in N for all s in [0,sigma_1]}. If (a,b) is a component of N, then (a, b - sigma_1) is contained in E''; so
|E''| >= (15/16)|N| >= nu/4. Take V from (E) for E''; dim V <= 16n, hence dim V <= m. For arbitrary s_0, ..., s_m in [0,sigma_1] there is a unit vector a in C^{m+1} with sum a_k v_{s_k} orthogonal to V, and by Lemma A
  ||sum_k a_k v_{s_k}||^2 <= (2/|E''|) sum_k int_{E''} |f(z+s_k)|^2 dz <= (8/nu)(m+1) 20 M =: kappa_1^2 <= C n^3   (1/nu <= n).
Let D_l(s_1,...,s_l) be the Gram determinant of v_{s_1}, ..., v_{s_l} in L^2(T). Some |a_i| >= (m+1)^{-1/2}, so the distance of v_{s_i} from the span of the others is at most (m+1)^{1/2} kappa_1, and
  D_{m+1}(s_0,...,s_m) <= (m+1) kappa_1^2 max_i D_m(..., s_i omitted, ...) for ALL s_0, ..., s_m in [0,sigma_1].
We estimate the maximum by the sum and integrate: with av = mean value over the cube [0,sigma_1]^l,
  av D_{m+1} <= (m+1)^2 kappa_1^2 av D_m.                                                                                                                              (3)
By the Cauchy-Binet formula D_l(s) = (1/l!) sum_{(lambda_1..lambda_l) in Lambda_f^l} prod_i |c_{lambda_i}|^2 |det(e(lambda_i s_k))|^2, and by Andreief's identity av |det(e(lambda_i s_k))|^2 = l! G(lambda_1,...,lambda_l),
G = det(<e_{lambda_i}, e_{lambda_j}>). So (3) says
  sum_{lambda_0,...,lambda_m} prod_{i>=0} |c_{lambda_i}|^2 G(lambda_0,...,lambda_m) <= (m+1)^2 kappa_1^2 sum_{lambda_1,...,lambda_m} prod_{i>=1} |c_{lambda_i}|^2 G(lambda_1,...,lambda_m).
The right-hand side is positive, because #Lambda_f >= m and exponentials with different frequencies are linearly independent. If G(lambda_1..lambda_m) = 0, then G(lambda_0,...,lambda_m) = 0. Hence there are lambda_1*,...,lambda_m*
with G* = G(lambda_1*,...,lambda_m*) > 0 and sum_{lambda_0} |c_{lambda_0}|^2 G(lambda_0,lambda_1*,...,lambda_m*)/G* <= (m+1)^2 kappa_1^2 <= C n^5. The quotient is dist(e_{lambda_0}, T*)^2 with T* = span{e_{lambda_i*}}.
For the last statement, for fixed x the function x_0 -> f(x_0+x) - p_{x_0}(x) has the Fourier coefficients c_lambda (e_lambda - Pi* e_lambda)(x); use Parseval's formula and integrate over x. #

## I.5 Step 4: windows in which the density of H is under control

Let theta = 1/1000, M_0 = ceil(log_2(1/eps)) (so M_0 <= C L) and q = 320 M_0.

**Lemma C.** For every z in E^2 there is an interval W, |W| = r(z)/q, with 5W contained in [z - 2r(z), z + 2r(z)] and rho_W := |H cap W|/|W| >= eps, such that
 (alpha) rho_W <= theta and |H cap 5W| <= 2 rho_W |5W|,   or   (beta) rho_W = theta.

*Proof.* Let r = r(z), w = r/q, W(t) = [t - w/2, t + w/2], D(t) = |H cap W(t)|/w, a continuous function. [z-r,z+r] is the union of 2q intervals W(t) without common interior points, and |H cap [z-r,z+r]| = 2 r eps. So the mean of
the numbers D(t) of these intervals is eps < theta. Choose one of them, W(t_1), with D(t_1) >= eps. If D(t_1) > theta, then, as D(t) <= eps for another one, D(t) = theta for some t in between, and we have (beta).
Let D(t_1) <= theta. If |H cap 5W(t_1)| <= 2 D(t_1) 5w, we have (alpha). Otherwise one of the five intervals W(t_1 + iw), |i| <= 2, has D(t_1 + iw) > 2 D(t_1). If this number is > theta, then D(t) = theta for some t between t_1
and t_1 + iw, and we have (beta). Otherwise put t_2 = t_1 + iw and continue with t_2. After j steps theta >= D(t_{j+1}) > 2^j eps, so the procedure stops after at most M_0 steps. All points t that occur satisfy
|t - z| <= r + 2 w M_0, and r + 2wM_0 + 3w <= 2r. #

By Vitali's covering lemma for the arcs B(z,2r(z)) in T (centre z, radius 2r(z)), z in E^2, there are finitely many z_i in E^2 with disjoint arcs B(z_i, 2r(z_i)) and sum_i 20 r(z_i) >= nu/4. Let W_i be the interval of
Lemma C for z_i. The 5W_i are disjoint, |5W_i| <= 5 sigma/q <= sigma_1/2, and
  S := sum_i |W_i| >= nu/(80 q) >= nu/(C L).                                                                                                                            (4)

## I.6 Step 5: transition to exponential sums on the windows

Write 5W_i = [c_i, c_i + l_i]. If x_0 in T and c_i in x_0 + [0, sigma_1/2], then 5W_i is contained in x_0 + [0,sigma_1]. The 5W_i are disjoint. So for every x_0
  sum over these i of int_{5W_i} |f(y) - p_{x_0}(y - x_0)|^2 dy <= int_0^{sigma_1} |f(x_0+x) - p_{x_0}(x)|^2 dx.
We integrate over x_0 in T, use (2) and divide by sigma_1/2: the mean values over the x_0 with c_i - x_0 in [0,sigma_1/2] of int_{5W_i}|f(y) - p_{x_0}(y-x_0)|^2 dy have a sum over i that is at most 2 kappa_2^2. So there are p_i in E_m with
  sum_i int_{5W_i} |f - p_i|^2 <= 2 kappa_2^2.
Let kappa_3^2 = 4 kappa_2^2/(5S) <= C n^7, and call i good if int_{5W_i}|f-p_i|^2 <= kappa_3^2 |5W_i|. The other i have sum |W_i| <= S/2. So sum_{i good} |W_i| >= S/2.

Let i be good, a_0 = (20/eps)^{1/2}, X_i = {y in 5W_i : |f - p_i| > a_0 kappa_3}; then |X_i| <= (eps/20)|5W_i| = (eps/4)|W_i|. On 5W_i \ (H cup X_i) we have |p_i| <= B := 1 + a_0 kappa_3 <= C n^4.

*Case (alpha).* |H cup X_i| <= (2 rho_{W_i} + eps/20)|5W_i| <= 3 rho_{W_i} |5W_i|, and 3 rho_{W_i} <= 3 theta < 1/100. As F is admissible, the mean of |p_i|^2 over W_i is at most B^2 e^{2F(m,3rho_{W_i})}. So |p_i| <= (4/eps)^{1/2} B e^F on W_i
outside of a set of measure <= (eps/4)|W_i|. Therefore, outside of a set of measure <= (eps/2)|W_i|, |f| <= e^{g_i} on W_i, g_i = F(m, 3 rho_{W_i}) + C_4 L. As |H cap W_i| = rho_{W_i}|W_i| >= eps|W_i|,
  |{y in W_i : 1 < |f(y)| <= e^{g_i}}| >= (1/2) rho_{W_i} |W_i|.
*Case (beta).* |p_i| <= B on a subset of W_i of measure >= |W_i|(1 - theta - eps/4) >= |W_i|/2. By (TN), |p_i| <= 632^{m-1} B on W_i, and |f| <= e^{C_5 n} on W_i \ X_i. So |{y in W_i : 1 < |f(y)| <= e^{C_5 n}}| >= (theta - eps/4)|W_i| >= (theta/2)|W_i|.

*Conclusion.* We divide the good i into the class (beta) and the classes (alpha), rho_{W_i} in [2^k eps, 2^{k+1} eps), 0 <= k < M_0. One of these at most M_0 + 1 classes has sum |W_i| >= S/(2(M_0+1)) >= nu/(C L^2).
If it is (beta), then mu(C_5 n) >= nu(1 + c) with c = 1/(C L^2), and C_5 n <= C L^2 Phi_F(n) c. If it is a class (alpha), let rho = 2^{k+1} eps (or rho = theta if this is smaller); then eps <= rho <= 1/500, rho_{W_i} in [rho/2, rho],
g := F(m, 3rho) + C_4 L >= g_i, and mu(g) >= nu + sum (1/2) rho_{W_i}|W_i| >= nu(1 + c) with c = rho/(C L^2) >= 1/(C_2 n L^2); and g <= C_4 rho Phi_F(n) <= C L^2 Phi_F(n) c. This proves Proposition S and Theorem R. ###

## I.7 Remarks

* The window 5W and the constant 1/100 in the definition of (LF') are not important: any fixed dilation and any fixed small bound for rho can be used.
* The price of the reduction is only log^3; no factor e^{Cn} occurs. So beta* = 1 follows from (LF') with F(n,rho) = n^{o(1)}(n rho + 1).
* Credit. The exceptional subspace and the growth of the set are Nazarov's; the Gram determinants are used as in the proof of the power 2 on the sheet. New here: relations at a polynomial price from random shifts (Lemma A),
 the determinantal selection (Lemma B), the choice of the windows (Lemma C) and the accounting "gain rho against price F(n,rho)".
