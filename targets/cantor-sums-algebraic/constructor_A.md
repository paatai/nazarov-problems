Curated by Paata Ivanisvili

# Sums of central Cantor sets with algebraic ratios: a self-contained proof (constructor A)

**Status.** Complete version of 29 December 2026, PT. Written by three automated authors one after the other and side by side (Sections 0-5 up to Lemma 5.3; Lemma 5.4 and Sections 6, 9-12; Sections 7 and 8); the whole text was then read from the beginning by two of them. It is meant for a hostile audit and a blind reconstruction; it is not refereed.

**Source of the method.** S. Hokanson, *Sums of missing-digit Cantor sets in independent bases at algebraic ratios*, public repository `shok-ing/maths-2026`, folder `papers/cantor-two-bases`, commit c0dc6d1b50 (23 December 2026), cited as **[H]** with its numbering of lemmas; and the second text of the same author and commit, *Sums of digit series in several independent bases at the dimension threshold*, folder `papers/cantor-several-bases`, cited as **[H2]**. [H] proves the integer case (integer bases, algebraic slope). Every step below that is taken over from [H] or [H2] is marked "(from [H, ...])"; the changes needed for algebraic bases are marked "(new)".

**What has to be changed for algebraic bases.** (1) The values of the digit blocks of length L lie in a free Z-module M_L of rank r = deg beta. If beta is not an algebraic integer, multiplication by A = beta^L does not map M_L (or any other finitely generated group different from 0) into itself. But Q A M_L is contained in M_L for some integer Q >= 1, and this is enough: for the nearest lattice points **k**_j of the lifted readings the corrections are the integer vectors Q **k**_j - N **k**_{j-1} (Lemma 3.2, Section 4). (2) If only the r lowest digits of a block were left free (for r = 1 this is the choice of [H]), the tilt would control only the lattice spanned by 1, ..., beta^{r-1}, while the masks live on the finer lattice M_L (for beta = 5/2 and L = 10 the covolumes are 1 and 1/512). Then the cost of a mask would not be bounded by the tilt, and the support bound (8.4) and the sum of K copies (Lemma 8.5) would fail. Therefore the r lowest and the r highest digits of every block are left free; by Lemma 3.1 these 2r powers of beta generate M_L. (3) The prime number used in [H, Section 4] is replaced by a place v_* of the field Q(beta, gamma), which may be archimedean (Lemma 3.3 (a)). (4) If one of the bases has a second expanding place, an argument at this place replaces the bound for linear forms in logarithms in the transport, and then no condition on lambda is needed (Lemma 8.9).

## 0. Results

Throughout, beta, gamma > 2 are real numbers, s_beta = log 2 / log beta, s_gamma = log 2 / log gamma, (omega_j)_{j>=1} and (omega'_j)_{j>=1} are independent sequences of independent fair bits, and

  X = sum_{j>=1} omega_j beta^{-j},  Y = sum_{j>=1} omega'_j gamma^{-j},  nu_lambda = law of X + lambda Y  (lambda real, lambda != 0).

**Theorem 1.** Let beta, gamma > 2 be algebraic, log beta / log gamma irrational, and s_beta + s_gamma > 1. Let lambda != 0 be real, and assume one of the following:

- **(Alg)** lambda is algebraic;
- **(NP)** at least one of beta, gamma is neither a rational integer nor a Pisot number nor a Salem number.

Then there is p_* < 2, depending only on beta and gamma, with nu_lambda^ in L^{p_*}(R). Consequently nu_lambda has a density in L^t(R) for every t in [1, p_*/(p_*-1)]; note p_*/(p_*-1) > 2.

(A *Pisot number* is a real algebraic integer > 1, not in Z, all of whose other conjugates have modulus < 1. A *Salem number* is a real algebraic integer > 1 all of whose other conjugates have modulus <= 1, at least one of them having modulus 1. By Lemma 8.1 below, (NP) says that for delta = beta or delta = gamma there is a place v of the field Q(delta), different from the given real place, with ||delta||_v > 1. Two special cases of (NP), again by Lemma 8.1: **(Fin)** beta or gamma is not an algebraic integer; **(Pow)** beta or gamma is an algebraic integer, not in Z, with a positive power in Z.)

For 0 < a < 1/2 let C_a = {(1-a) sum_{j>=0} w_j a^j : w_j in {0,1}} be the central Cantor set, mu_a the law of the same series with independent fair bits w_j, d_a = log 2 / log(1/a), and S_lambda(x) = lambda x.

**Corollary 2.** Let 0 < a, b < 1/2 be algebraic with log b / log a irrational and d_a + d_b > 1. Then for every real algebraic lambda != 0, in particular lambda = 1, the measure mu_a * (mu_b o S_lambda^{-1}) has a density in L^t for some t > 2, and Leb(C_a + lambda C_b) > 0. If at least one of 1/a, 1/b is neither a rational integer nor a Pisot number nor a Salem number (for example, if it is not an algebraic integer), this holds for every real lambda != 0.

*Proof of Corollary 2 from Theorem 1.* Put beta = 1/a, gamma = 1/b; then beta, gamma > 2 are algebraic, s_beta = d_a, s_gamma = d_b, and log beta / log gamma = log a / log b is irrational. Since (1-a) a^j = (beta - 1) beta^{-(j+1)}, mu_a is the law of (beta - 1) X and mu_b the law of (gamma - 1) Y. Hence mu_a * (mu_b o S_lambda^{-1}) is the image of nu_{lambda'} under x -> (beta - 1) x, with lambda' = lambda (gamma - 1)/(beta - 1); lambda' is algebraic if lambda is, and the condition (NP) does not involve lambda. A dilation preserves densities in L^t. The measure is a probability measure carried by the compact set C_a + lambda C_b; if it has a density f in L^t, t > 1, then 1 = int_{C_a + lambda C_b} f <= ||f||_t Leb(C_a + lambda C_b)^{1 - 1/t}, so the set has positive measure. QED

In particular **questions N189 and N190 (a) have the answer yes for every pair of algebraic numbers a, b**.

## Plan

Sections 3-4 count near-coincidences of two geometric progressions (Subspace Theorem, uniform in the slope). Section 5 codes an integer frequency by a short header and lattice points at few places. Section 6 bounds |nu_lambda^|^{p_*} by a product F of masks with a tilt and compares sums of F over integers with integrals. Section 7 bounds P = log(sum of F) by exp(C (log n)^{1/30}) for every slope. Section 8 (transport) makes this bound uniform in n; here the algebraicity of lambda, or a second place at which one of the bases expands (NP), enters. Section 9 proves the starting estimate P = o(n) from s_beta + s_gamma > 1. Section 10 concludes. Logical order: 3, 4, 5, 6, 9, 7, 8, 10.

## 1. Conventions and reductions
**Notation.** e(t) = exp(2 pi i t); ||t|| is the distance of t in R to Z; Phi(t) = 1 - cos(2 pi t) = 2 sin^2(pi t), so 8||t||^2 <= Phi(t) <= 2 pi^2 ||t||^2. For x in R^r: ||x||_inf is the maximum norm, ||x||_T = min_{k in Z^r} ||x - k||_inf, and [x] in Z^r is the vector of nearest integers (ties: the smaller integer), so ||x - [x]||_inf <= 1/2, and ||x - [x]||_inf = ||x||_T if ||x||_T < 1/2. For a matrix M, ||M||_inf is the largest row sum of absolute values. The Fourier transform is mu^(xi) = int e(xi x) d mu(x). Logarithms are natural unless a base is written.

*Entropy.* H is Shannon entropy in nats, H(Z | G) conditional entropy given a sigma-field generated by a random variable with countably many values. We use the chain rule and:
(E1) (Gibbs) If c_g, depending on the value g of G, is a nonnegative weight on the countable value set of Z with total mass at most 1, then H(Z | G) <= E[-log c_G(Z)].
(E2) If z -> w(z) is a map into a prefix-free set of finite binary words, then H(w(Z)) <= log 2 * E|w(Z)|.

*Heights.* For a number field K, ||x||_v is the normalized absolute value at the place v (the restriction to Q is the usual |.|_p raised to [K_v:Q_p]/[K:Q]), so prod_v ||x||_v = 1 for x != 0, and h(x) = sum_v log^+ ||x||_v is the absolute logarithmic height (independent of K). Then h(xy) <= h(x) + h(y), h(1/x) = h(x), h(x + y) <= h(x) + h(y) + log 2, and for x != 0 and every place v
(H1) log||x||_v >= -h(x),
because log||x||_v = -sum_{w != v} log||x||_w. If x is an algebraic integer, h(x) <= log^+ max_sigma |sigma(x)| over the embeddings sigma of Q(x) into C.

*Constants.* C, c > 0 denote constants that depend only on beta, gamma, lambda and (after Section 3, once it is fixed) on the block length L; their values may change from line to line. Exceptions are stated.

**Reductions.** nu_lambda^(xi) = X^(xi) Y^(lambda xi), and |Y^(-t)| = |Y^(t)|. So |nu_{-lambda}^| = |nu_lambda^|, and we may assume lambda > 0. Moreover X + lambda Y = lambda (Y + lambda^{-1} X), so the theorem for (beta, gamma, lambda) follows from the theorem for (gamma, beta, 1/lambda); the hypotheses are symmetric. *From now on 2 < beta < gamma, lambda > 0, and theta = log beta / log gamma in (0,1) is irrational.*

## 2. Quoted results
**Theorem 2.1 (Matveev).** Let KK be a real number field of degree D, g_1, ..., g_t in KK positive, b_1, ..., b_t nonzero integers, and Lambda = g_1^{b_1} ... g_t^{b_t} - 1 != 0. Then log|Lambda| > -C(D,t) (1 + log max|b_i|) A_1 ... A_t whenever A_i >= max(D h(g_i), |log g_i|, 0.16), with C(D,t) = 1.4 * 30^{t+3} t^{4.5} D^2 (1 + log D).
(E. M. Matveev, Izv. Math. 64 (2000), 1217-1269; in this form in Ddamulira-Gomez-Luca, Monatsh. Math. 187 (2018), Theorem 2. Any bound of the shape -C (1 + log max|b_i|) A_1...A_t would do, e.g. Baker-Wuestholz 1993.)

**Theorem 2.2 (Evertse-Ferretti).** Let K be a number field, S a finite set of places of K, n >= 2, and 0 < delta <= 1. For v in S let L_1^{(v)}, ..., L_n^{(v)} be linearly independent linear forms, each one of X_1, ..., X_n, X_1 + ... + X_n, and let c_{iv} be reals with sum_i c_{iv} = 0 (v in S) and sum_{v in S} max_i c_{iv} <= 1. For Q >= 1 and x in K^n put
  H_Q(x) = prod_{v in S} max_i ( ||L_i^{(v)}(x)||_v Q^{-c_{iv}} ) * prod_{v not in S} max_i ||x_i||_v .
Let m = [10^5 2^{2n} n^{10} delta^{-2} log(6n/delta)] and omega = delta^{-1} log(6n). There are a proper linear subspace T of Qbar^n and reals n^{1/delta} <= Q_1 < ... < Q_m, depending only on K, S, the forms, the c_{iv} and delta, such that every Q >= 1 for which some x in K^n \ T has H_Q(x) <= Q^{-delta} lies in [1, n^{1/delta}) or in one of the intervals [Q_h, Q_h^omega). Moreover T = {x : sum_{j in I_i} x_j = 0, i = 1, ..., p} for some nonempty pairwise disjoint sets I_1, ..., I_p in {1, ..., n}, p >= 1.
(J.-H. Evertse, R. G. Ferretti, Ann. of Math. 177 (2013), 513-590, Theorem 1.2 and formula (1.7); arXiv:1008.2340.)
*Consequence:* if no nonempty subsum of the coordinates of x in K^n vanishes, then x is not in T.

**Theorem 2.3 (S-unit theorem).** Let K be a number field and S a finite set of places containing the archimedean ones. The image of the group of S-units under x -> (log||x||_v)_{v in S} is a discrete subgroup of R^S.

**Theorem 2.4 (Hausdorff-Young).** If g is in L^p(R), 1 <= p <= 2, then ||g^||_{p'} <= ||g||_p, 1/p + 1/p' = 1.

## 3. Algebraic preliminaries
Let beta be algebraic of degree r_1 =: r with primitive minimal polynomial f = sum_{i=0}^r a_i x^i in Z[x], a_r >= 1 (then a_0 != 0). Fix an integer L >= 2r + 1 (it is chosen in Section 9) and put A = beta^L. The digits of X are used in blocks of length L; in a block, the digit with weight A^{-j} beta^m is said to have *exponent* m, 0 <= m <= L - 1.

**Lemma 3.1 (extreme powers generate; new).** Let M_L = sum_{m=0}^{L-1} Z beta^m and F_L = {0, ..., r-1} u {L-r, ..., L-1}. Then M_L = sum_{m in F_L} Z beta^m, and M_L is a free Z-module of rank r.

*Proof.* Let g in Z[x], deg g < L. We show that there is h in Z[x], deg h < L - r, such that g - f h has no monomial x^k with r <= k <= L - r - 1. Then deg(g - f h) < L and g(beta) = (g - fh)(beta) lies in sum_{m in F_L} Z beta^m, which proves the first claim. Consider the Z-linear map

  Theta: Z^{L-r} -> Z^{L-2r},  (h_0, ..., h_{L-r-1}) -> ( coefficient of x^k in f h )_{r <= k <= L-r-1},  h = sum_j h_j x^j .

It suffices that Theta is surjective (apply it to the coefficients of g in these degrees). Its cokernel C is a finitely generated abelian group, and C/pC is the cokernel of Theta modulo p. If Theta mod p is surjective for every prime p, then C = pC for every p, hence C = 0. So let p be a prime. As f is primitive, f mod p is not 0; write f = x^i g_0 mod p with g_0(0) != 0 and 0 <= i <= deg(f mod p) <= r. Given t_k in F_p for r <= k <= L-r-1, put t(x) = sum_k t_k x^{k-i} and let h be the truncation of the power series g_0^{-1} t in F_p[[x]] to degrees < L - r - i. Then g_0 h = t mod x^{L-r-i}, so f h = x^i g_0 h = sum_k t_k x^k mod x^{L-r}. So the coefficients of f h in the degrees r, ..., L-r-1 are the t_k, and deg h < L - r. This proves the surjectivity.

M_L is a finitely generated torsion-free Z-module, so it is free; its rank is at most dim_Q Q(beta) = r, and it contains the Q-basis 1, beta, ..., beta^{r-1} of Q(beta). QED

*Remark.* If beta is an algebraic integer, a_r = 1 and M_L = sum_{m<r} Z beta^m for every L: the r lowest powers suffice. In general the lowest r powers generate a sublattice whose index in M_L grows exponentially with L (for beta = 5/2 it is 2^{L-1}). This is why both ends of a block are used below.

**The lift.** Choose a Z-basis e_1, ..., e_r of M_L and put **e** = (e_1, ..., e_r) in R^r, phi(u) = u **e** for u in R. Let K_beta = Q(beta); for an embedding sigma of K_beta into C let **e**^sigma = (sigma(e_1), ..., sigma(e_r)), and let id be the given real embedding.

**Lemma 3.2 (lift; from [H, Section 6.2] for integer bases and [H2, Section 7.2] for real digits in integer bases; new: the lattice M_L, (b), (d), (e)).**
(a) If w = sum_k w_k e_k in M_L with w_k in Z, then u w = **w** . phi(u) for all real u.
(b) There are an integer Q >= 1 and an integer r x r matrix N with Q phi(A u) = N phi(u) for all real u, and N **e**^sigma = Q sigma(A) **e**^sigma for every sigma.
(c) The vectors **e**^sigma form a basis of C^r. Let pi^sigma be its coordinate functionals, **x** = sum_sigma pi^sigma(**x**) **e**^sigma, and pi = pi^{id}. Then pi(phi(u)) = u, pi^sigma(phi(u)) = 0 for sigma != id, pi o N = Q A pi, and |pi^sigma(**x**)| <= C_pi ||**x**||_inf for all **x** and sigma.
(d) For **k** in Z^r: pi(**k**) is in K_beta, sigma(pi(**k**)) = pi^sigma(**k**), and pi(**k**) = 0 only for **k** = 0. There is an integer D >= 1 such that D pi(**k**) is an algebraic integer for every **k** in Z^r. Hence ||pi(**k**)||_v <= ||D^{-1}||_v at every finite place v of K_beta, and h(pi(**k**)) <= log(2 + ||**k**||_inf) + C.
(e) There are vectors **b**_m in Z^r (m in F_L) with beta^m u = **b**_m . phi(u) for all real u, and C_Phi^{-1} ||phi(u)||_T^2 <= sum_{m in F_L} Phi(beta^m u) <= C_Phi ||phi(u)||_T^2.
(f) If z in Z, **k** in Z^r and ||**k** - phi(z)||_inf <= 1, then |z - pi(**k**)| <= C_pi. So **k** determines z up to at most 2 C_pi + 1 possibilities.

*Proof of Lemma 3.2.* (a) u w = sum_k w_k (u e_k). (b) A M_L is a finitely generated subgroup of K_beta, and the e_k are a Q-basis of K_beta; clearing the denominators of the coordinates of A e_1, ..., A e_r gives an integer Q >= 1 with Q A M_L contained in M_L. Write Q A e_k = sum_l N_{kl} e_l with N_{kl} in Z, that is N **e** = Q A **e**. Multiply by u to get N phi(u) = Q phi(A u). Applying sigma to the entries (N is rational) gives N **e**^sigma = Q sigma(A) **e**^sigma.

(c) The square of det(sigma(e_k))_{sigma,k} is the discriminant of the Q-basis (e_k) of K_beta, which is not 0. So the **e**^sigma form a basis. By (b), pi^sigma(N **x**) = Q sigma(A) pi^sigma(**x**); for sigma = id this is pi o N = Q A pi. The other statements are clear.

(d) Let (e_k^*) be the basis of K_beta dual to (e_k) for the trace form, and let c = sum_k k_k e_k^* for **k** = (k_1, ..., k_r) in Z^r. Then Tr(c e_k) = k_k, that is sum_sigma sigma(c) sigma(e_k) = k_k for every k. So **k** = sum_sigma sigma(c) **e**^sigma, and by uniqueness of coordinates pi^sigma(**k**) = sigma(c); in particular pi(**k**) = c lies in K_beta and vanishes only if all k_k vanish. The group generated by e_1^*, ..., e_r^* is finitely generated, so some integer D >= 1 multiplies it into the ring of integers of K_beta. Then ||D c||_v <= 1 at every finite place v. Moreover D c is an algebraic integer whose conjugates are D pi^sigma(**k**), of modulus at most D C_pi ||**k**||_inf by (c), so h(c) <= h(D^{-1}) + h(D c) <= log D + log^+(D C_pi ||**k**||_inf) <= log(2 + ||**k**||_inf) + C.

(e) By Lemma 3.1, beta^m in M_L for m in F_L, so beta^m = sum_k b_{mk} e_k with b_{mk} in Z; put **b**_m = (b_{mk})_k. Then beta^m u = **b**_m . phi(u), and ||beta^m u|| <= ||**b**_m||_1 ||phi(u)||_T. Conversely, by Lemma 3.1 every e_k is an integer combination of the beta^m, m in F_L, so ||e_k u|| <= C max_{m in F_L} ||beta^m u||, and ||phi(u)||_T <= C max_m ||beta^m u||. Now use 8||t||^2 <= Phi(t) <= 2 pi^2 ||t||^2.

(f) z - pi(**k**) = pi(phi(z) - **k**), and |pi(**x**)| <= C_pi ||**x**||_inf. QED

**Tilt function.** Put calT(vartheta) = sum_{m in F_L} Phi(**b**_m . vartheta) for vartheta in T^r. By (e), sum_{m in F_L} Phi(beta^m u) = calT(phi(u)), and calT is comparable to ||.||_T^2 on T^r: indeed calT(vartheta) <= C ||vartheta||_T^2 is clear, and calT(vartheta) = 0 forces **b**_m . vartheta in Z for all m in F_L, hence vartheta in Z^r (the **b**_m generate Z^r, because the beta^m generate M_L); by smoothness and compactness calT(vartheta) >= c ||vartheta||_T^2. (new)

**The second base.** The same objects for gamma: degree r_2, B = gamma^L, M'_L, F'_L, basis (e'_k), phi_2, Q_2, N_2, pi_2, D_2, calT_2. For beta write phi_1, Q_1, N_1, pi_1, D_1, calT_1, r_1. The constant C_pi is taken to be the same for both bases. With theta = log beta / log gamma = log A / log B and k(h) = floor(h theta) for integers h >= 0, we have B^{h theta} = A^h.

**Arithmetic of the two bases.** Let K_0 = Q(beta, gamma), a subfield of R, iota the place of K_0 given by this inclusion (so ||x||_iota = |x|^{1/[K_0:Q]}), and let S be a finite set of places of K_0 that contains all archimedean places and all finite places v at which one of beta, gamma, Q_1, Q_2, D_1, D_2 has ||.||_v != 1. Then A, B, Q_1, Q_2, D_1, D_2 are S-units, and by Lemma 3.2 (d) all pi_1(**k**), pi_2(**k**') are S-integers of K_0.

**Lemma 3.3 (from [H, Lemma 3.3]; new: the place v_* and number fields).** Let H >= 0.
(a) There are a place v_* in S, rho_* > 0 and C such that for all integers d >= 1 and e with |e - theta d| <= H, R = A^d B^{-e} satisfies |log||R||_{v_*} - rho_* d| <= C, |log||R||_v| <= C d for every v, and h(R) >= rho_* d - C.
(b) Let KK be a real number field containing K_0. There are a_0, a_1 > 0 and d_0 such that for all integers d >= d_0 and e with |e - theta d| <= H, all real r >= 1, and all positive zeta in KK with h(zeta) <= r <= a_0 d,
  |zeta A^d B^{-e} - 1| >= exp(-a_1 r log(2d)).
(c) There is a_1 > 0 with |A^d B^{-e} - 1| >= exp(-a_1 log(2d)) for all integers d >= 1 and e with |e - theta d| <= H.

*Proof.* (a) Put rho_v = log||A||_v - theta log||B||_v. Then log||R||_v = d rho_v + (theta d - e) log||B||_v, and rho_v = 0 for v not in S. So it suffices to find v_* in S with rho_{v_*} > 0. At iota, rho_iota = (log A - theta log B)/[K_0:Q] = 0. By the product formula sum_v rho_v = 0. If no rho_v were positive, all would be 0, and then l(A) = theta l(B) for l(x) = (log||x||_v)_{v in S}. For integers m, n the S-unit A^m B^{-n} has l(A^m B^{-n}) = (m theta - n) l(B). Here l(B) != 0 since log||B||_iota > 0, and the numbers m theta - n are dense in R because theta is irrational. So the image of the S-units under l is not discrete, which contradicts Theorem 2.3. Finally h(R) >= log^+||R||_{v_*}.

(b) If zeta R = 1, then h(R) = h(1/zeta) = h(zeta) <= a_0 d, which contradicts (a) for a_0 < rho_*/2 and d >= d_0. So Lambda = zeta A^d B^{-e} - 1 != 0, and Theorem 2.1 applies in KK with g_1 = A, g_2 = B, g_3 = zeta and exponents d, -e, 1 (B is omitted if e = 0, zeta if zeta = 1). Here max|b_i| <= C d, the numbers A_1, A_2 are constants, and A_3 = D r is allowed with D = [KK:Q]: |log zeta| = D |log||zeta||_iota| <= D h(zeta) by (H1) for zeta and 1/zeta, and D r >= 0.16. So log|Lambda| >= -C D r (1 + log(C d)) >= -a_1 r log(2d).

(c) d theta - e != 0, so R != 1, and Theorem 2.1 with g_1 = A, g_2 = B applies. QED

(In [H] v_* is the prime l_* and only (b), (c) appear; here v_* may be archimedean, for instance when beta and gamma are units.)

## 4. Near-coincidences of two geometric progressions
In this section c_1 <= C_1 and H >= 0 are fixed positive constants; constants may also depend on them, but **not on the real number alpha != 0 below**.

**Definition 4.1 (witness; from [H, Def. 4.1]).** A *witness* for an integer h >= 0 (and the real alpha != 0) is a triple (u, v, m) with u, v real, m in Z, c_1 <= |u|, |v| <= C_1, |m - theta h| <= H and v/u = alpha A^h B^{-m}. Its *energy through natural time* T >= 0 is
  E_T(u,v) = sum_{j>=0, j log A <= T} ||phi_1(A^j u)||_T^2 + sum_{j>=0, j log B <= T} ||phi_2(B^j v)||_T^2 .

**Corrections and prefixes (new form; [H, Section 4.1] for integer bases).** Let (phi, Q, N, pi, b) be (phi_1, Q_1, N_1, pi_1, A) or (phi_2, Q_2, N_2, pi_2, B), and r its dimension. For real w and j >= 0 let **k**_j = [phi(b^j w)] in Z^r. For j >= 1 the *correction* is **c**_j = Q **k**_j - N **k**_{j-1} in Z^r; j is a correction *of w* if **c**_j != 0, and j log b is its *time*. For T >= 0 the *prefix* is P(w,T) = b^{-J} pi(**k**_J), J = floor(T / log b). Put kappa_N = 1/(2(Q + ||N||_inf)).

**Lemma 4.2 (from [H, Lemma 4.2]; new: the factor Q).** Let |w| <= C_1.
(a) If **c**_j != 0, then ||phi(b^{j-1} w)||_T >= kappa_N or ||phi(b^j w)||_T >= kappa_N. Always ||**c**_j||_inf <= (Q + ||N||_inf)/2 and **k**_j = Q^{-1}(N **k**_{j-1} + **c**_j).
(b) The number of corrections of w with time <= T is at most 2 kappa_N^{-2} sum_{0 <= j log b <= T} ||phi(b^j w)||_T^2.
(c) |w - P(w,T)| <= C_pi b e^{-T}, and h(P(w,T)) <= C_h (T + 1).
(d) P(w,T) = P(w,t) + sum_{t < j log b <= T} b^{-j} Q^{-1} pi(**c**_j) for 0 <= t <= T. In particular P(w,.) is constant on intervals of time without corrections.

*Proof.* (a) Let eps_j = phi(b^j w) - **k**_j, so ||eps_j||_inf <= 1/2 and ||eps_j||_inf = ||phi(b^j w)||_T when the latter is < 1/2. By Lemma 3.2 (b), Q phi(b^j w) = N phi(b^{j-1} w), hence **c**_j = N eps_{j-1} - Q eps_j. This gives the bound for **c**_j. If both distances are < kappa_N, then ||eps_{j-1}||_inf and ||eps_j||_inf are < kappa_N, so ||**c**_j||_inf <= (||N||_inf + Q) kappa_N = 1/2, and the integer vector **c**_j is 0. The last identity is the definition.
(b) Charge each correction j to a reading j-1 or j at distance >= kappa_N from Z^r; a reading is charged at most twice, and both readings have time <= T.
(c) b^J w - pi(**k**_J) = pi(phi(b^J w) - **k**_J), of modulus <= C_pi/2 by Lemma 3.2 (c), and b^{-J} <= b e^{-T}. For the height, h(b^{-J}) = J h(b) <= T h(b)/log b, and ||**k**_J||_inf <= C b^J <= C e^T, so h(pi(**k**_J)) <= T + C by Lemma 3.2 (d).
(d) By (a), pi(**k**_j) = Q^{-1} pi(N **k**_{j-1}) + Q^{-1} pi(**c**_j) = b pi(**k**_{j-1}) + Q^{-1} pi(**c**_j) (Lemma 3.2 (c)). Divide by b^j and sum over floor(t/log b) < j <= J. QED

**Lemma 4.3 (diameter; from [H, Lemma 4.3]).** There is C_2 such that: if h > h' are integers with witnesses (u, v, m), (u', v', m') for the same alpha, both of energy at most M through a natural time T_* >= h - h', then log(2 + h - h') <= C_2 (1 + M) log(2 + M).

*Proof (as in [H]).* Put d = h - h', e = m - m', R = A^d B^{-e}. Then |e - theta d| <= 2H, and R u v' = u' v because (v/u)/(v'/u') = R. We may assume d >= d_0. By Lemma 4.2 (c) there is t_0 such that for t >= t_0 every prefix of u, v, u', v' at time t has the sign of the number and modulus >= c_1/2. Let t_0 <= t < T <= T_* and suppose none of u, u' (base A) and v, v' (base B) has a correction with time in (t, T]. Put zeta = P_A(u,t) P_B(v',t) / (P_A(u',t) P_B(v,t)) > 0 (prefixes in the respective bases). By Lemma 4.2 (d) the prefixes at t equal those at T, and by Lemma 4.2 (c) and R u v' = u' v, |zeta R - 1| <= C e^{-T}. Also h(zeta) <= 4 C_h (t + 1). If 4 C_h (t+1) <= a_0 d, Lemma 3.3 (b) (with 2H, KK = K_0) gives exp(-T + C) >= exp(-a_1 4 C_h (t+1) log(2d)), so T <= C_3 t log(2d). Hence every interval (t, 2 C_3 t log(2d)] with t >= t_0, 4 C_h (t+1) <= a_0 d and 2 C_3 t log(2d) <= T_* contains the time of a correction of one of the four numbers. The intervals (t_k, t_{k+1}] with t_k = t_0 (2 C_3 log(2d))^k are disjoint, and since T_* >= d the conditions hold for k < k_1 with k_1 >= c log d / log log d for large d. By Lemma 4.2 (b) the four numbers have at most C M corrections with time <= T_*. So log d / log log d <= C(1 + M), which gives the claim. QED

**Lemma 4.4 (exceptional levels; from [H, Lemma 4.4]; new: number field, place v_*, factor Q).** Let sigma_* = min(rho_*, 1/[K_0:Q]) and Upsilon_K = C_10 (K+1)^2 / sigma_* with a large constant C_10. There is C_4 such that for every integer K >= 1 there is a set X_K of positive integers, |X_K| <= exp(C_4 K^2 log(2K)), with the following property: if j >= 1 is not in X_K, there are no integers h > h' with 2^{j-1} < h - h' <= 2^j and witnesses (u,v,m), (u',v',m') for a common alpha such that each of u, u' (base A) and v, v' (base B) has at most K corrections with time in (d/Upsilon_K, d], d = h - h'. X_K depends only on beta, gamma, c_1, C_1, H, K (not on alpha).

*Proof.* Let X_K^0 = {j : 2^{j-1} <= C_5 (K+1)^3} with C_5 large; it has O(log 2K) elements. Take a pair as in the statement with d > C_5 (K+1)^3, and put s = d / Upsilon_K, R = A^d B^{-e}, e = m - m', so |e - theta d| <= 2H and R u v' = u' v.

*Terms.* By Lemma 4.2 (c), each prefix at time d approximates its number within C e^{-d}, so

  (4.1)  |R P_A(u,d) P_B(v',d) - P_A(u',d) P_B(v,d)| <= C e^{-d}.

By Lemma 4.2 (d), each prefix at time d is its prefix at time s plus at most K terms b^{-j} Q^{-1} pi(**c**_j) with s < j log b <= d. Expanding the two products, the left side of (4.1) is the sum of a list of at most N_0 = 2(K+1)^2 nonzero elements of K_0. Two of them are x = R P_A(u,s) P_B(v',s) and y = -P_A(u',s) P_B(v,s); every other term contains a factor b^{-j} Q^{-1} pi(**c**_j) with j log b > s. Each term has the form z = eps pi_1(**w**_1) pi_2(**w**_2), where eps is a product of integer powers of A, B, R, Q_1, Q_2 (an S-unit), and each **w**_i is a nonzero integer vector, either some **k**_J with ||**k**_J||_inf <= C e^s, or a correction with ||**c**||_inf <= C.

*Sizes.* (i) At iota: for s >= t_0, c <= |x|, |y| <= C, and every other term has modulus <= C e^{-s}, since |b^{-j} Q^{-1} pi(**c**_j)| <= C b^{-j} <= C e^{-s} and the other factors are bounded. (ii) Each term is an S-integer (Lemma 3.2 (d), S-units), so sum_{v in S} log||z||_v = -sum_{v not in S} log||z||_v >= 0. Since eps is an S-unit, sum_{v in S} log||z||_v = sum_{v in S} log||pi_1(**w**_1) pi_2(**w**_2)||_v; at finite v in S the factors are at most ||D_i^{-1}||_v, and at archimedean v, ||pi_i(**w**_i)||_v <= (C_pi ||**w**_i||_inf)^{d_v/[K_0:Q]} by Lemma 3.2 (c), (d) (the conjugates of pi_i(**w**_i) are the pi_i^sigma(**w**_i)); the exponents d_v/[K_0:Q] add up to 1. Hence

  (4.2)  0 <= sum_{v in S} log||z||_v <= 2s + C.

(iii) For v in S: ||R||_v <= e^{Cd} (Lemma 3.3 (a)), ||b^{-j}||_v <= e^{Cd} for j log b <= d, and ||pi_i(**w**_i)||_v <= C e^{s}. A nonzero S-integer z with ||z||_v <= e^{Cd} for all v in S also has ||z||_v >= prod_{v' in S, v' != v} ||z||_{v'}^{-1} >= e^{-C|S| d}, because prod_{v in S} ||z||_v >= 1. So |log||z||_v| <= C_h d for all terms, all v in S and all nonzero subsums of terms (subsums are S-integers with ||.||_v <= N_0 max ||term||_v up to a factor 2 at archimedean v).
(iv) At v_*: ||A^{-J}||_{v_*}, ||B^{-J}||_{v_*} >= e^{-Cs} for J log b <= s, and ||pi_i(**k**_J)||_{v_*} >= e^{-C|S|(s+1)} by the argument of (iii) with e^{s+C} in place of e^{Cd}. With Lemma 3.3 (a) (for 2H):

  (4.3)  log||x||_{v_*} >= rho_* d - C_9 s - C,   log||y||_{v_*} <= C_9 s + C.

*A vector without vanishing subsums.* A *subsum* is the sum of a nonempty sublist.
- Case 1: no vanishing subsum contains x. Remove vanishing subsums not containing x, one at a time, until none is left. The remaining list **x** contains x, has no vanishing subsum, and has the same total Sigma as the whole list; Sigma != 0 (otherwise **x** would be a vanishing subsum containing x), and |Sigma| <= C e^{-d} by (4.1). At iota use the forms X_i for all coordinates except that of x, which is replaced by X_1 + ... + X_n; at the other places of S use the coordinates. Compared with the coordinates, this lowers sum_{v,i} log||L_i^{(v)}(**x**)||_v by log||x||_iota - log||Sigma||_iota >= (d - C)/[K_0:Q].
- Case 2: some vanishing subsum contains x. Let **x**_0 be one that is minimal under inclusion. It contains y: otherwise -x would be a sum of at most N_0 terms of modulus <= C e^{-s}, impossible as |x| >= c and e^{s} > C N_0 / c (since s >= C_5 (K+1)^3 / Upsilon_K = C_5 sigma_* (K+1)/C_10 and C_5 is large). Let **x** be **x**_0 without y; its total is -y. It has no vanishing subsum: a vanishing subsum **x**' of **x** would give a vanishing subsum of **x**_0 containing x and strictly smaller than **x**_0, namely **x**' if x is in **x**', and **x**_0 \ **x**' otherwise. At v_* replace the coordinate of x by the total, and use coordinates elsewhere. By (4.3) this lowers the total by log||x||_{v_*} - log||y||_{v_*} >= rho_* d - 2 C_9 s - 2C.

Let n be the length of **x**. If n = 1: in Case 1, |x| <= C e^{-d}, against |x| >= c; in Case 2, x = -y, against (4.3) for large d. If n = 2, **x** = (x, z), replace it by (x, l z, (1-l) z) with l in {2,3,4} such that x + l z != 0 and x + (1-l) z != 0 (each condition excludes at most one l); this vector has no vanishing subsum and the same total, and by (4.2) its total log norm is larger by at most 2s + C. So 3 <= n <= N_0 + 1, and in both cases, by (4.2) for each coordinate,

  sum_{v in S} sum_{i=1}^n log||L_i^{(v)}(**x**)||_v <= (N_0 + 1)(2s + C) + 2s + C - sigma_* d + 2 C_9 s + 2C <= -sigma_* d / 2,

because s = sigma_* d / (C_10 (K+1)^2) with C_10 large and d > C_5 (K+1)^3 with C_5 large.

*Profiles.* Write h_{iv} = log||L_i^{(v)}(**x**)||_v; then |h_{iv}| <= C_h d by (iii) and sum h_{iv} <= -sigma_* d/2. Let kappa' = sigma_*/(8 n |S|) and round each h_{iv}/d up to the next multiple r_{iv} of kappa'; then sum r_{iv} <= -sigma_*/4 and |r_{iv}| <= C_h + 1. A *profile* consists of n, the case, the replaced coordinate and the numbers r_{iv}; there are at most exp(C n log(2n)) profiles for each n. Fix a profile, and put rbar_v = n^{-1} sum_i r_{iv}, c_{iv} = (r_{iv} - rbar_v)/C_6, Q_EF = e^{C_6 d}, delta = sigma_*/(4 n C_6), with C_6 >= 2|S|(C_h + 1). Then sum_i c_{iv} = 0, sum_{v in S} max_i c_{iv} <= 1 and 0 < delta <= 1; the forms are as in Theorem 2.2. The coordinates are S-integers, so prod_{v not in S} max_i ||x_i||_v <= 1, and since h_{iv} <= d r_{iv},

  H_{Q_EF}(**x**) <= prod_{v in S} max_i exp(h_{iv} - d(r_{iv} - rbar_v)) <= exp(d sum_v rbar_v) <= e^{-sigma_* d/(4n)} = Q_EF^{-delta}.

**x** has no vanishing subsum, so it is not in the space T of Theorem 2.2 (applied over K_0 with S), which depends only on the profile. Hence Q_EF = e^{C_6 d} lies in [1, n^{1/delta}) or in one of m intervals [Q_h, Q_h^omega): either d < 4 n log n / sigma_*, or d lies in one of m intervals [d_h, omega d_h). Each of these sets meets at most log_2(4n log(2n)/sigma_*) + log_2 omega + 3 dyadic levels (2^{j-1}, 2^j]; here m <= exp(Cn) and omega <= C n^2 since delta^{-1} = O(n).

Let X_K be X_K^0 together with all levels obtained in this way, over all profiles and all 3 <= n <= N_0 + 1. Its size is at most C log(2K) + sum_{n <= N_0+1} exp(C n log 2n) exp(Cn) C log(2n) <= exp(C_4 K^2 log 2K). It depends only on the profiles and the data of Theorem 2.2, not on alpha. QED

**Proposition 4.5 (subexponential count; from [H, Prop. 4.5]).** Let c_h > 0. There is a nondecreasing G: [0,infinity) -> [0,infinity) with G(M)/M -> 0 as M -> infinity, depending only on beta, gamma, c_1, C_1, H, c_h, such that for every real alpha != 0, every interval J of length |J| >= 1 and every M >= 0, the number of integers h in J that admit a witness (for alpha) of energy at most M through natural time c_h |J| is at most exp(G(M)).

*Proof (as in [H]).* Cover J by at most ceil(1/c_h) + 1 intervals J' of length at most min(1, c_h)|J|; two integers in one J' differ by at most T_* := c_h |J|. It suffices to bound the count in one J'. Select a witness for each admissible h in J'. By Lemma 4.3 all admissible h lie in an interval of length 2^{T_0}, T_0 = ceil(2 C_2 (1+M) log(2+M)) + 1. Fix K >= 1.

*Tree.* The root is the set of admissible h in J'; nodes at depth T_0 - j ("level j") have diameter <= 2^j. A node N at level j >= 1 is split as follows. If j in X_K, cut N at the midpoint of its convex hull into at most two children. If j not in X_K, call h in N *expensive* if u or v (of its witness) has more than K corrections with time in W_j = (2^{j-1}/Upsilon_K, min(2^j, T_*)]. The other elements form the *default child*; its diameter is <= 2^{j-1}, because two of its elements with 2^{j-1} < d <= 2^j would have d <= T_* and (d/Upsilon_K, d] in W_j, against Lemma 4.4. The expensive elements are cut at the midpoint into at most two children. So every child at level j - 1 has diameter <= 2^{j-1}, and a node at level 0 has at most two elements.

*Counting.* h is determined by its path and one bit at the end. The path is given by one bit at each level in X_K, the set of the other levels at which h is not in the default child ("non-default levels"), and one bit at each of them. A correction at time tau lies in W_j only for log_2 tau <= j < log_2 tau + log_2 Upsilon_K + 1, that is for at most C log(2K) levels j. By Lemma 4.2 (b), u and v have at most C M corrections with time <= T_*. So h has at most J_K := C M log(2K)/K non-default levels, and the number of admissible h in J' is at most

  2 * 2^{|X_K|} sum_{i <= min(J_K, T_0)} binom(T_0, i) 2^i <= 2 * 2^{|X_K|} (2e T_0 / J_K)^{J_K} if 1 <= J_K <= T_0, and <= 2 * 2^{|X_K|} 3^{T_0} otherwise.

Take K = max(1, floor((log(2+M))^{1/3})). Then |X_K| <= exp(C (log(2+M))^{2/3} log log(4+M)) = M^{o(1)}, and J_K log(2e T_0/J_K) <= C M (log log(4+M))^2 / (log(2+M))^{1/3} = o(M) (enlarge J_K to C M log log(4+M)/(log(2+M))^{1/3}; the bound increases in J_K <= T_0). Adding the logarithms and the factor ceil(1/c_h) + 1 gives G, made nondecreasing by a running maximum. QED

## 5. Paths and the coding lemma
Put k(h) = floor(h theta) for integers h >= 0; then k(h+1) - k(h) is 0 or 1, k(h + h') - k(h) - k(h') is 0 or 1, and A^h B^{-k(h)} = B^{h theta - k(h)} in [1, B). No arithmetic property of lambda is used in this section, and all constants are uniform in the offset d below.

**Paths (from [H, Section 5.1], with lifted distances).** Fix integers d >= 0, n >= 1, put lambda_d = lambda A^d B^{-k(d)} in [lambda, lambda B) and Z_n = {z in Z : |z| <= A^n}. For z in Z_n and 0 <= i <= n define the readings

  x_i(z) = A^{i-n} z,   y_i(z) = lambda_d B^{-k(n-i)} z,

the distance delta_i(z) = max( ||phi_1(x_i(z))||_T, ||phi_2(y_i(z))||_T ), and for a set I of stages the *path energy* E_z(I) = sum_{i in I} delta_i(z)^2. Put a_* = 1/(6 ||**e**||_inf), where **e** = phi_1(1) = (e_1, ..., e_r); then ||phi_1(t)||_inf = |t| ||**e**||_inf, so ||phi_1(t)||_inf > 1/6 iff |t| > a_*.

**Lemma 5.1 (from [H, Lemma 5.1]).** Let 1 <= i <= s <= n and z, z' in Z_n with a_* <= |x_i(z) - x_i(z')| <= 8 A a_*. Put u = x_i(z) - x_i(z'), v = y_i(z) - y_i(z'), h = n - i. Then (u, v, k(h)) is a witness for h and alpha = lambda_d, with constants c_1 = a_* min(1, lambda), C_1 = 8 a_* max(1, lambda) A B^2 and H = 1. (In [H], a_* = 1/6 and 8 A a_* <= 2A; here a_* may be large, e.g. M_L = 2^{1-L} Z for beta = 5/2.) With c_A = (log A)/2, its energy through natural time c_A (s - i) is at most 4(E_z([i,s]) + E_{z'}([i,s])).

*Proof.* v/u = lambda_d B^{-k(n-i)} A^{n-i} = lambda_d A^h B^{-k(h)}, and A^h B^{-k(h)} in [1, B), so lambda |u| <= |v| <= lambda B^2 |u|; this gives the bounds, and |k(h) - theta h| <= 1. Next, A^j u = x_{i+j}(z) - x_{i+j}(z') for 0 <= j <= s - i. The clock k(n - i') decreases by 0 or 1 from one stage to the next; so for 0 <= j <= k(n-i) - k(n-s) there is a stage i' in [i,s] with k(n-i') = k(n-i) - j, and B^j v = y_{i'}(z) - y_{i'}(z'). Natural time c_A (s-i) needs the terms with j <= (s-i)/2 in the first sum and j <= (s-i) theta/2 in the second. If (s-i) theta >= 1 then (s-i) theta/2 <= floor((s-i) theta) <= k(n-i) - k(n-s); if (s-i) theta < 1 only j = 0 is needed. So all needed terms are differences of readings of z and z' at one stage of [i,s], different j using different stages. Since ||p + q||_T <= ||p||_T + ||q||_T, each term is at most 2 ||.||^2 + 2 ||.||^2, and ||phi_1(x_{i'})||_T^2 + ||phi_2(y_{i'})||_T^2 <= 2 delta_{i'}^2; adding, the energy is at most 4(E_z([i,s]) + E_{z'}([i,s])). QED

**Blocks.** Let n >= 3, l_n = log n, let a_1 be the constant of Lemma 3.3 (c) for H = 1, C_0 = ceil(2(a_1 + 3)/log A) and r_n = ceil(C_0 l_n). Split the stages 1, ..., n into consecutive blocks B_a = (s_{a-1}, s_a] (integers), s_a = min(a r_n, n), a = 1, ..., P = ceil(n/r_n); all blocks except possibly the last have r_n stages. Let m be real with 1 <= m <= l_n.

**Definition 5.2 (from [H, Def. 5.2]).** For 1 <= s <= n and U >= 1, D(s,U) is the set of stages i in [1,s] for which there are z, z' in Z_n with a_* <= |x_i(z) - x_i(z')| <= 8 A a_*, E_z([i,s]) <= U and E_{z'}([i,s]) <= U. D_* is the set of stages i in [1, n - r_n] for which there are z, z' in Z_n with a_* <= |x_i(z) - x_i(z')| <= 8 A a_*, E_z([i, i+r_n]) <= m and E_{z'}([i, i+r_n]) <= m. These sets depend only on beta, gamma, lambda, L, d, n, m and s, U.

**Lemma 5.3 (from [H, Lemma 5.3]).** Let G be the function of Proposition 4.5 for the constants c_1, C_1, H = 1 of Lemma 5.1 and c_h = c_A.
(a) |D(s,U)| <= (2 + log_2 n) exp(G(8U)).
(b) There are C_J and n_1 such that for n >= n_1 and 1 <= m <= l_n, |D_*| <= J := exp(C_J m log(e l_n / m)).

*Proof.* (a) Let i in D(s,U), i < s, and 2^j <= s - i < 2^{j+1}. By Lemma 5.1, h = n - i has a witness for alpha = lambda_d of energy at most 8U through natural time c_A (s-i) >= c_A 2^j. The h = n - i with 2^j <= s - i < 2^{j+1} lie in an interval of length 2^j, so by Proposition 4.5 there are at most exp(G(8U)) of them, for every j. There are at most 1 + log_2 n values of j; add the stage i = s.

(b) Let i in D_*, with z, z', and let (u, v, k(h)) be the witness of Lemma 5.1 for h = n - i, s = i + r_n. Its energy through natural time T = c_A r_n is at most 8m, so by Lemma 4.2 (b) u (base A) and v (base B) have together at most C' m corrections with time <= T, at indices j <= T/log A + 1 <= r_n/2 + 1. The *record* of i consists of [phi_1(u)], [phi_2(v)] and the indices and values of these corrections. By Lemma 4.2 (d) with t = 0 (P(w,0) = pi([phi(w)])) the record determines P_A(u,T) and P_B(v,T), and by Lemma 4.2 (c) |u - P_A(u,T)| + |v - P_B(v,T)| <= C e^{-T}. Since |u| >= c_1, the record determines v/u up to C e^{-T} = C A^{-r_n/2} <= C n^{-a_1 - 3}, by the choice of C_0.
Let i != i' be in D_*, h = n - i > h' = n - i'. The two ratios are lambda_d A^h B^{-k(h)} and lambda_d A^{h'} B^{-k(h')}; their quotient is R = A^{h-h'} B^{-e} with e = k(h) - k(h'), |e - theta(h-h')| <= 1, and |R - 1| >= (2n)^{-a_1} by Lemma 3.3 (c). The second ratio is >= lambda, so the ratios differ by at least lambda (2n)^{-a_1} > 2C n^{-a_1-3} for n >= n_1. So different stages of D_* have different records.
Count of records: [phi_1(u)] and [phi_2(v)] take at most C values (|u|, |v| <= C_1); a correction takes at most C_c = (Q_1 + Q_2 + ||N_1||_inf + ||N_2||_inf + 1)^{r_1 + r_2} values (Lemma 4.2 (a)), and lies at one of at most N' = r_n + 4 positions. So the number of records is at most C sum_{k <= C'm} binom(N', k) C_c^k. If C' m <= N', this is at most C (C'm + 1)(e C_c N'/(C'm))^{C'm} (the summand increases in k <= N'), and N' <= (C_0 + 5) l_n gives the stated form. If C'm > N', the sum is at most (C_c + 1)^{N'} <= e^{C l_n} <= e^{C m}. QED

**Lemma 5.4 (coding lemma; from [H, Lemma 5.4]; new: lattice points of Z^{r_1} in the place of integers, and the bits that recover z from its last lattice point).** Let varsigma in (0,1). There are n_varsigma, a constant C and a sequence eps_varsigma(n) -> 0 with the following property. Let n >= n_varsigma, d >= 0 and l_n^varsigma <= m <= l_n. There are a finite prefix-free set calW of binary words, a set Pay(w), a subset of {1, ..., P}, for each w in calW, and a map z -> w(z) from Z_n to calW, such that for every z in Z_n:

(i) There are lattice points tildeq_0, ..., tildeq_P in Z^{r_1} with ||tildeq_a - phi_1(x_{s_a}(z))||_inf <= 2/3 for 0 <= a <= P (where s_0 = 0). The point tildeq_0 is a function of w(z). For a >= 1: if a in Pay(w(z)), then tildeq_a = [phi_1(x_{s_a}(z))]; if a is not in Pay(w(z)), then tildeq_a is a function of w(z) and tildeq_{a-1} alone. The last block P belongs to Pay(w(z)), and z is a function of w(z) and tildeq_P. All these functions, the set calW and the sets Pay(w) depend only on beta, gamma, lambda, L, d, n, m.
(ii) The length of w(z) is at most C + eps_varsigma(n) E_z([1,n]).
(iii) #Pay(w(z)) <= 2 + J + 2 E_z([1,n])/m, with J = exp(C_J m log(e l_n / m)) as in Lemma 5.3 (b).

By induction on a, (i) implies: tildeq_0, ..., tildeq_{a-1} are functions of w(z) and of the *paid* lattice points [phi_1(x_{s_b}(z))], b in Pay(w(z)), b < a. In particular z is a function of w(z) and all paid lattice points.

*Definitions for the proof.* In the proof, C is a constant that depends only on beta, gamma, lambda, L. Let n >= n_1 (Lemma 5.3 (b)), and recall |x_0(z)| = A^{-n}|z| <= 1 for z in Z_n. The *initial point* [phi_1(x_0(z))] is one of at most C lattice points; it is given by a word of fixed length C, and so is the *final rank*, the position of z in the increasing list of all z' in Z_n with [phi_1(z')] = [phi_1(z)]; by Lemma 3.2 (f) this list has at most 2C_pi + 1 members.
If P <= 2, let w(z) consist of these two words and Pay = {1, ..., P}; then (i)-(iii) hold with tildeq_a = [phi_1(x_{s_a}(z))]. *From now on P >= 3.*

*Automatic blocks.* A block B_a is *automatic* if it is one of the last two blocks or contains a stage of D_*. By Lemma 5.3 (b) there are at most 2 + J automatic blocks. They depend only on beta, gamma, lambda, L, d, n, m, not on z.

*Predictors.* For 1 <= b <= P put b^+ = min(P, b+1). For a nonautomatic block a, a block b >= a and a lattice point q in Z^{r_1} let

  calC(a,q) = { z' in Z_n : ||phi_1(x_{s_{a-1}}(z')) - q||_inf <= 2/3 } .

If calC(a,q) is not empty, let z'_* be its element with the least energy E_{z'}([s_{a-1}+1, s_{b^+}]), the smallest such integer in case of ties, and put Pred(a,b,q) = [phi_1(x_{s_a}(z'_*))]; if calC(a,q) is empty, put Pred(a,b,q) = 0.

*Failures.* Fix z in Z_n. A nonautomatic block a <= b is a *failure for b* if there is a lattice point q in Z^{r_1} with

  (5.1)  ||q - phi_1(x_{s_{a-1}}(z))||_inf <= 2/3 and ||Pred(a,b,q) - phi_1(x_{s_a}(z))||_inf > 2/3 .

For such q the set calC(a,q) contains z, so z'_* exists and

  (5.2)  E_{z'_*}([s_{a-1}+1, s_{b^+}]) <= M := E_z([s_{a-1}+1, s_{b^+}]).

(M depends on a, b and z, but not on q.)

*Claim (a stage with small energies is predicted by earlier data).* Let the block a be a failure for b, with M as in (5.2). Then M > m, and B_a contains a stage of D(s_{b^+}, U) for every U >= max(M, 1).

*Proof of the Claim.* Let q be as in (5.1), z'_* the corresponding path, and Delta_i = x_i(z'_*) - x_i(z) = A^{i-n}(z'_* - z); so |Delta_i| = A |Delta_{i-1}|, and phi_1(x_i(z'_*)) - phi_1(x_i(z)) = phi_1(Delta_i) has the sup norm |Delta_i| ||**e**||_inf = |Delta_i|/(6 a_*).
- *Right end.* Pred(a,b,q) = [phi_1(x_{s_a}(z'_*))] has distance at most 1/2 from phi_1(x_{s_a}(z'_*)) and, by (5.1), more than 2/3 from phi_1(x_{s_a}(z)). So ||phi_1(Delta_{s_a})||_inf > 1/6, that is |Delta_{s_a}| > a_*.
- *Left end.* phi_1(x_{s_{a-1}}(z'_*)) and phi_1(x_{s_{a-1}}(z)) both have distance at most 2/3 from q. So ||phi_1(Delta_{s_{a-1}})||_inf <= 4/3, that is |Delta_{s_{a-1}}| <= 8 a_*.

Let i be the first stage of B_a with |Delta_i| > a_*. Then |Delta_{i-1}| <= 8 a_*: for i - 1 = s_{a-1} this is the bound at the left end, and otherwise |Delta_{i-1}| <= a_* by the choice of i. Hence a_* < |Delta_i| <= 8 A a_*. By (5.2), z and z'_* have energy at most M on [s_{a-1}+1, s_{b^+}], which contains [i, s_{b^+}]. By Definition 5.2, i in D(s_{b^+}, U) for every U >= max(M, 1).
As a is not automatic, a <= P - 2. So the block a+1 <= P-1 has r_n stages, b^+ >= a + 1, i + r_n <= s_a + r_n = s_{a+1} <= s_{b^+}, and i <= s_{a+1} - r_n <= n - r_n. If M <= m, then z and z'_* would have energy at most m on [i, i+r_n], a subset of [s_{a-1}+1, s_{b^+}], so i would be in D_* and the block a would be automatic. Hence M > m. (QED Claim)

*The schedule.* Fix z. Start with b = P. If no nonautomatic block a <= b is a failure for b, stop. Otherwise let a be the *largest* failure for b, let M be as in (5.2) and U = 2^{ceil(log_2 M)}, so M <= U < 2M and U >= 1 (as M > m >= 1). *Record* the step (a, U), *assign* the blocks a, ..., b to this step, replace b by a - 1, and repeat; if b = 0, stop. At the stop, assign the remaining blocks 1, ..., b to the final step. For a block a' let b(a') be the value of b at the step to which a' is assigned; so b(a') >= a'. Let Pay consist of the automatic blocks and of the blocks a of the recorded steps. Then

  (5.3)  a nonautomatic block a' not in Pay is not a failure for b(a').

Indeed, if a' is assigned to a recorded step (a, U), then a < a' <= b(a'), and a is the largest failure for b(a'); if a' is assigned to the final step, then there is no failure for b(a') at all.

*The word w(z).* It consists of the initial point and the final rank (two words of fixed lengths) and then, for each step of the schedule in order, of one bit that says whether the schedule stops here; for a recorded step (a, U) this bit is followed by
- the exponent log_2 U, in ceil(log_2(log_2 n + 3)) bits; this suffices because 1 < M <= E_z([1,n]) <= n/4 (each delta_i <= 1/2), so log_2 U is an integer between 0 and log_2 n;
- the position of a in the increasing list of all blocks a' <= b that contain a stage of D(s_{b^+}, U), in ceil(log_2(1 + |D(s_{b^+}, U)|)) bits; a is in this list by the Claim, and the list has at most |D(s_{b^+}, U)| members.

When a step is read, b is known from the steps before it and U is known from its exponent; so the length and the list of the next field are known to a reader who knows beta, gamma, lambda, L, d, n, m. The reader knows when the word ends (stop bit). Hence the set calW of all words w(z), z in Z_n, is prefix-free, and w(z) determines all steps, all the numbers b(a'), and the set Pay =: Pay(w(z)).

*Decoding; proof of (i).* Let tildeq_0 = [phi_1(x_0(z))], which is read from w(z). For a = 1, ..., P let tildeq_a = [phi_1(x_{s_a}(z))] if a in Pay, and tildeq_a = Pred(a, b(a), tildeq_{a-1}) if not. Then ||tildeq_a - phi_1(x_{s_a}(z))||_inf <= 2/3 for all a: this is clear for a = 0 and for a in Pay. If a is not in Pay and the bound holds for a - 1, then q = tildeq_{a-1} satisfies the first inequality in (5.1) for b = b(a); by (5.3) the second one fails, which is the bound for a. The last block is automatic, so tildeq_P = [phi_1(x_n(z))] = [phi_1(z)], and z is the element of {z' in Z_n : [phi_1(z')] = tildeq_P} whose rank is given in w(z). The function Pred depends only on beta, gamma, lambda, L, d, n, m. This proves (i).

*Number of failures; proof of (iii).* The sets {a, ..., b} of the recorded steps are disjoint. To the recorded step (a, U) with its b belongs the *charged range* [s_{a-1}+1, s_{b^+}] of stages; it consists of the blocks a, ..., b and at most one more block b + 1. Different steps have different b. So every stage lies in at most two charged ranges, and by (5.2) the numbers M of the recorded steps have a sum of at most 2 E_z([1,n]). By the Claim each M is > m. So there are at most 2 E_z([1,n])/m recorded steps, and with the at most 2 + J automatic blocks this gives (iii).

*Length of the words; proof of (ii).* By Lemma 5.3 (a), U < 2M and the monotonicity of G, 1 + |D(s_{b^+}, U)| <= 2 (2 + log_2 n) exp(G(16 M)). So a recorded step costs at most

  1 + (1 + log_2(log_2 n + 3)) + (1 + log_2(2(2 + log_2 n)) + G(16M)/log 2) <= 4 + 2 log_2(log_2 n + 3) + G(16 M)/log 2 <= eps'(n) M

bits, where eps'(n) = (4 + 2 log_2(log_2 n + 3)) l_n^{-varsigma} + sup_{M' >= l_n^{varsigma}} G(16 M')/(M' log 2); here we used M > m >= l_n^{varsigma}. As G(M')/M' -> 0, eps'(n) -> 0, and eps' depends only on varsigma and G. The sum over the recorded steps is at most 2 eps'(n) E_z([1,n]); the initial point, the final rank and the last stop bit add a constant. This is (ii) with eps_varsigma = 2 eps'. QED

*Order of the constants in Lemma 5.4.* First beta, gamma, lambda, L; then a_*, c_1, C_1, H = 1, c_A (Lemma 5.1), the function G of Proposition 4.5 for these constants with c_h = c_A, and C_0, C_J, n_1 (Lemma 5.3); then varsigma, which determines the sequence eps_varsigma; one can take n_varsigma = n_1. Only after that n, d, m and z are chosen; nothing depends on d, m or z except as stated. (The encoder builds the schedule from the right, choosing at each step the last failure; the decoder first reads the whole word and then determines tildeq_0, ..., tildeq_P from the left. The two orders are compatible because a failure is defined by testing *every* lattice point q near the left end of the block; the value tildeq_{a-1} of the decoder is one of them, whatever it is. From [H, Remark after Lemma 5.4].)

## 6. Blocks, masks, products

### 6.0 Definitions and statements

The block length L is fixed, with L >= 2 max(r_1, r_2) + 1; it is chosen in Section 9. As before A = beta^L < B = gamma^L, theta = log A / log B, k(h) = floor(h theta). All constants C, C_V, C_*, C_E depend only on beta, gamma, lambda, L.

**Free digits and core digits (new; [H] has one free digit per block).** For j >= 1 the digits omega_{jL-m}, 0 <= m <= L-1, form block j of X; the digit omega_{jL-m} has weight beta^{-(jL-m)} = A^{-j} beta^m, that is exponent m. The 2 r_1 digits of a block with exponents m in F_L = {0, ..., r_1-1} u {L-r_1, ..., L-1} are *free*; the L - 2r_1 >= 1 others are the *core digits*. For a word w = (w_m)_{r_1 <= m < L-r_1} in W_1 := {0,1}^{L-2r_1} put

  val_1(w) = sum_{m=r_1}^{L-r_1-1} w_m beta^m in M_L,

and let **val**_1(w) in Z^{r_1} be its coordinate vector in the basis (e_k) of M_L; by Lemma 3.2 (a), u val_1(w) = **val**_1(w) . phi_1(u) for real u. If w^{(j)} is the word of the core digits of block j, then

  (6.1)  X = sum_{j>=1} A^{-j} ( val_1(w^{(j)}) + sum_{m in F_L} beta^m omega_{jL-m} ),

where all w^{(j)} (uniform on W_1) and all free digits are independent. The same for Y with gamma, B, r_2, F'_L, W_2 = {0,1}^{L-2r_2}, val_2, **val**_2 and phi_2.

**Masks.** For vartheta in T^{r_1} let S_1(vartheta) = |W_1|^{-1} sum_{w in W_1} e(**val**_1(w) . vartheta) and calV_1(vartheta) = A^{-2} + (1 - A^{-2}) |S_1(vartheta)|^2; for vartheta in T^{r_2} let S_2 be the same for W_2, **val**_2, and calV_2(vartheta) = B^{-2} + (1 - B^{-2}) |S_2(vartheta)|^2. With the tilt functions calT_1, calT_2 of Section 3 (calT_i(phi_i(u)) is the sum of Phi(beta^m u), m in F_L, resp. of Phi(gamma^m u), m in F'_L) put for 0 <= t <= 1, i = 1, 2

  Psi_{i,t} = -log calV_i + t calT_i on T^{r_i},  psi_{i,t}(u) = Psi_{i,t}(phi_i(u)) for real u.

The functions exp(-psi_{i,t}) replace the masks varphi_{l,t}, varphi'_{l,t} of [H, Section 6.2].

**No environment.** In [H] the digits may have different weights, the words are sorted by labels, and all objects depend on the random sequence of labels (the environment). Here all words of W_i have the same probability, so there is one label, and *all quantities below are numbers, not random variables*.

**Constants.** kappa = B^{-2}, p_* = 2 - 2 kappa, and s_* = 1/4 is the largest tilt (it is called s in [H]).

**Products, energies, sums, pressure.** For integers d, n >= 0, 0 <= t <= s_* and real x put

  F_{d,n,t}(x) = exp( - sum_{l=1}^n psi_{1,t}(A^{-l} x) - sum_{k(d) < k <= k(d+n)} psi_{2,t}(lambda A^d B^{-k} x) ),

  E_{d,n}(x) = sum_{l=1}^n calT_1(phi_1(A^{-l} x)) + sum_{k(d) < k <= k(d+n)} calT_2(phi_2(lambda A^d B^{-k} x)),

  Z_{d,n,t} = sum_{z in Z_n} F_{d,n,t}(z),  P_{d,n,t} = log Z_{d,n,t},  Z_n = {z in Z : |z| <= A^n}.

The *first index* of the factor exp(-psi_{1,t}(A^{-l} x)) is d + l, the *second index* of exp(-psi_{2,t}(lambda A^d B^{-k} x)) is k. The energy E_{d,n}(x) of a product must not be confused with the path energy E_z(I) of Section 5; they are compared in Lemma 6.6. For a span I = (e, e+j] of offsets write F_{I,t} = F_{e,j,t}, Z_{I,t}, P_{I,t}.

**Statements.** The proofs follow in Sections 6.1 and 6.2.

**Lemma 6.1 (values; new).** Let g_beta = (beta - 2)/(beta - 1) > 0. For w != w' in W_1: g_beta <= |val_1(w) - val_1(w')| <= A/2. For w != w' in W_2: g_gamma <= |val_2(w) - val_2(w')| <= B/2.

**Lemma 6.2 (masks; from [H, Lemma 6.2]; new: functions on the torus T^{r_i}).** Let i in {1, 2} and 0 <= t <= 1. calV_i is an even trigonometric polynomial on T^{r_i} with nonnegative coefficients; A^{-2} <= calV_1 <= 1 = calV_1(0) and B^{-2} <= calV_2 <= 1 = calV_2(0). The function Psi_{i,t} is even and smooth, Psi_{i,t}(0) = 0, all its partial derivatives of the orders 1, ..., 4 are bounded by C_V, and

  t calT_i(vartheta) <= Psi_{i,t}(vartheta) <= C_V min( ||vartheta||_T^2, calT_i(vartheta) ).

The Fourier coefficients c(**k**), **k** in Z^{r_i}, of exp(-Psi_{i,t}) are nonnegative, have the sum 1, and c(-**k**) = c(**k**). So for each i, t there is a symmetric random variable xi_{i,t} with countably many real values and exp(-psi_{i,t}(u)) = E e(u xi_{i,t}) for all real u.

**Lemma 6.3 (Fourier majorant; from [H, Lemma 6.3]).** For every real xi and every n >= 0,

  |nu_lambda^(xi)|^{p_*} <= prod_{j>=1} exp(-psi_{1,s_*}(A^{-j} xi)) prod_{k>=1} exp(-psi_{2,s_*}(lambda B^{-k} xi)) <= F_{0,n,s_*}(xi).

**Simple facts (from [H, Section 6.3]).** By Lemma 6.2, 0 < F_{d,n,t} <= 1 = F_{d,n,t}(0) and F_{d,n,t} is even. Hence

  (6.2)  0 <= P_{d,n,t} <= log(2A^n + 1) <= (n+1) log(3A).

Since log F_{d,n,t} = log F_{d,n,0} - t E_{d,n}, the function t -> P_{d,n,t} on [0, s_*] is smooth, convex and nonincreasing, and

  (6.3)  d/dt P_{d,n,t} = - sum_{z in Z_n} E_{d,n}(z) F_{d,n,t}(z) / Z_{d,n,t}.

**Lemma 6.4 (splitting; from [H, Lemma 6.4]).** Let d <= e < e + j <= d + n. The factors of F_{d,n,t}(x) with first index in (e, e+j] and second index in (k(e), k(e+j)] are exactly the factors of F_{e,j,t}(A^{d-e} x). Consequently, if (d, d+n] is the disjoint union of spans I_1, ..., I_N with left ends e_1, ..., e_N, then F_{d,n,t}(x) = prod_i F_{I_i,t}(A^{d-e_i} x). In particular, for the blocks of stages B_a = (s_{a-1}, s_a] of Section 5 put e_a = d + n - s_a and I_a = (e_a, e_a + |B_a|]; these spans partition (d, d+n], x_{s_a}(z) = A^{d-e_a} z, and F_{d,n,t}(z) = prod_{a=1}^P F_{I_a,t}(x_{s_a}(z)).

**Lemma 6.5 (comparison; from [H, Lemma 6.5]; new: A^n need not be an integer; (c)).** There is C_* >= 1 such that for all d, n >= 0 and 0 <= t <= s_*, with F = F_{d,n,t} and Z = Z_{d,n,t}:
(a) |(log F)'(x)| <= C_* for all real x.
(b) If D' >= 1 and J is an interval of length at most D' A^n, then each of the three quantities sum_{z in J, z in Z} F(z), sum_{z in Z, [z,z+1] meets J} sup_{[z,z+1]} F and int_J F is at most C_* D' Z.
(c) For the same J, sum_{**k** in Z^{r_1}} sup{ F(x) : x in J, [phi_1(x)] = **k** } <= C_* D' Z (the supremum of the empty set is 0).

**Lemma 6.6 (path energy; from [H, Lemma 6.6]).** There is C_E >= 1 with E_z([1,n]) <= C_E (1 + E_{d,n}(z)) for all d >= 0, n >= 1 and z in Z_n, where the left side is the path energy of Section 5 for the same d, n.

**What Sections 7, 8 and 9 prove about these quantities.** (The three statements are listed here because they are the interfaces between the sections.)
- *Section 9 (Proposition 9.1; no condition on lambda):* there is L_0 such that for every L >= L_0 there is a function varpi(n) -> 0 with sup_{d >= 0} P_{d,n,0} <= n varpi(n) for all n >= 1.
- *Section 7 (Proposition 7.2; no condition on lambda):* if the conclusion of Proposition 9.1 holds for L, then there is C_6 with P_{d,n,s_*/2} <= Gamma(n) := exp(C_6 (log(2+n))^{1/30}) for all d, n >= 0.
- *Section 8 (Proposition 8.2; here the hypothesis on lambda or on the bases enters):* if the conclusion of Proposition 7.2 holds, then sup_{n >= 0} P_{0,n,s_*} < infinity.

### 6.1 Proofs of Lemmas 6.1, 6.2 and 6.3

*Proof of Lemma 6.1.* Let w != w' in W_1 and let m_0 >= r_1 be the largest exponent with w_{m_0} != w'_{m_0}. Then |val_1(w) - val_1(w')| >= beta^{m_0} - sum_{0 <= m < m_0} beta^m >= beta^{m_0} - beta^{m_0}/(beta - 1) = beta^{m_0} (beta - 2)/(beta - 1) >= g_beta. The upper bound: |val_1(w) - val_1(w')| <= sum_{m=r_1}^{L-r_1-1} beta^m < beta^{L-r_1}/(beta-1) < beta^{L-1} < A/2, because beta > 2 and r_1 >= 1. The same for gamma. QED

*Proof of Lemma 6.2 (as [H, Lemma 6.2]).* We take i = 1; the case i = 2 is the same with B. We have |S_1(vartheta)|^2 = |W_1|^{-2} sum_{w,w' in W_1} e((**val**_1(w) - **val**_1(w')) . vartheta). This is a trigonometric polynomial with nonnegative coefficients; it is even, because w and w' can be exchanged; its values lie in [0,1], and it is 1 at vartheta = 0. This gives the assertions on calV_1.

Since calV_1 >= A^{-2} > 0, -log calV_1 is smooth, even and nonnegative on T^{r_1} and vanishes at 0. The same holds for calT_1, which is a finite sum of functions Phi(**b**_m . vartheta). So Psi_{1,t} is smooth, even, Psi_{1,t}(0) = 0 and Psi_{1,t} >= t calT_1 >= 0; its derivatives of the orders 1, ..., 4 are bounded uniformly in t in [0,1]. An even smooth function has a vanishing gradient at 0. So Taylor's formula on the cube [-1/2,1/2]^{r_1}, where ||vartheta||_T = ||vartheta||_inf, gives Psi_{1,t}(vartheta) <= C ||vartheta||_T^2, and ||vartheta||_T^2 <= C calT_1(vartheta) by Section 3 (Tilt function).

For the Fourier coefficients write

  exp(-Psi_{1,t}(vartheta)) = calV_1(vartheta) prod_{m in F_L} e^{-t} sum_{j>=0} (t^j / j!) cos^j(2 pi **b**_m . vartheta).

Each cos(2 pi **b** . vartheta) = (e(**b** . vartheta) + e(-**b** . vartheta))/2 has nonnegative coefficients. Hence the right side has an absolutely convergent expansion with nonnegative coefficients c(**k**), and their sum is the value at vartheta = 0, which is 1. As the function is even, c(-**k**) = c(**k**). Let xi_{1,t} take the value **k** . **e** with probability c(**k**) (the map **k** -> **k** . **e** is injective, because the e_k are linearly independent over Q). Then xi_{1,t} is symmetric, and for real u, exp(-psi_{1,t}(u)) = sum_**k** c(**k**) e(**k** . phi_1(u)) = sum_**k** c(**k**) e(u **k** . **e**) = E e(u xi_{1,t}). QED

*Proof of Lemma 6.3 (as [H, Lemma 6.3]; new: 2r_i free digits).* By independence nu_lambda^(xi) = X^(xi) Y^(lambda xi), and by (6.1) and Lemma 3.2 (a)

  X^(xi) = prod_{j>=1} S_1(phi_1(u_j)) prod_{m in F_L} (1 + e(beta^m u_j))/2,  u_j = A^{-j} xi;

the product converges because the series (6.1) converges uniformly. We bound the p_*-th power of the j-th factor; p_* = 2(1 - kappa). For x in [0,1], x^{1-kappa} <= kappa + (1 - kappa) x = x + kappa (1 - x) <= x + A^{-2} (1 - x) = A^{-2} + (1 - A^{-2}) x, because kappa = B^{-2} <= A^{-2}. With x = |S_1(phi_1(u_j))|^2 this gives |S_1(phi_1(u_j))|^{p_*} <= calV_1(phi_1(u_j)). Next, |(1 + e(t))/2|^2 = cos^2(pi t) = 1 - Phi(t)/2 <= exp(-Phi(t)/2), so the free digits contribute at most

  exp( -(1 - kappa)/2 * sum_{m in F_L} Phi(beta^m u_j) ) = exp( -(1 - kappa) calT_1(phi_1(u_j))/2 ) <= exp( -calT_1(phi_1(u_j))/4 ),

because kappa <= 1/2. Altogether the p_*-th power of the j-th factor is at most exp(-psi_{1,s_*}(u_j)) with s_* = 1/4. For Y^(lambda xi) the argument is the same with u = lambda B^{-k} xi and kappa = B^{-2} in the masks. This is the first inequality. The factors of F_{0,n,s_*}(xi) are the factors of the middle term with j <= n and k <= k(n) (note k(0) = 0), and all factors are at most 1; this is the second inequality. QED

### 6.2 Proofs of the simple facts and of Lemmas 6.4, 6.5 and 6.6

*Proof of the simple facts.* 0 is in Z_n and F(0) = 1, so Z_{d,n,t} >= 1; and Z_{d,n,t} <= |Z_n| <= 2A^n + 1 <= 3A^n <= (3A)^{n+1}. Since Psi_{i,t} = Psi_{i,0} + t calT_i, we have log F_{d,n,t} = log F_{d,n,0} - t E_{d,n} with E_{d,n} >= 0. The logarithm of a finite sum of exponentials of affine functions of t is convex; here all slopes are <= 0, so it is nonincreasing, and differentiation gives (6.3). QED

*Proof of Lemma 6.4 (from [H, Lemma 6.4]).* The factor of F_{e,j,t}(A^{d-e} x) with first index e + l is evaluated at A^{-l} A^{d-e} x = A^{-(e+l-d)} x, and this is the argument of the factor of F_{d,n,t}(x) with first index e + l = d + (e + l - d). The factor of F_{e,j,t}(A^{d-e} x) with second index k is evaluated at lambda A^e B^{-k} A^{d-e} x = lambda A^d B^{-k} x, the argument of the factor of F_{d,n,t}(x) with second index k. The index sets (e_i, e_i + |I_i|] of the spans partition (d, d+n], and the sets (k(e_i), k(e_i + |I_i|)] partition (k(d), k(d+n)]. This gives the product formula. For the blocks: e_a + |B_a| = d + n - s_{a-1} = e_{a-1} with e_0 = d + n and e_P = d, so the spans I_a partition (d, d+n], and x_{s_a}(z) = A^{s_a - n} z = A^{d - e_a} z. QED

*Proof of Lemma 6.5.* (a) (from [H]) By Lemma 6.2 the derivative of x -> psi_{1,t}(alpha x) = Psi_{1,t}(alpha x **e**) is at most C_V |alpha| sum_k |e_k| in modulus, and similarly for psi_{2,t}. So |(log F)'| <= C ( sum_{l>=1} A^{-l} + lambda sum_{k > k(d)} A^d B^{-k} ) <= C, because A^d B^{-k(d)} < B. Call the last constant C'. Then F(x) <= e^{C'} F(y) whenever |x - y| <= 1.

(b) (from [H]; new: A^n is not an integer) By Lemma 6.2, F(x) = E e(x W) for a symmetric real random variable W, the sum of independent copies of the variables xi_{1,t}, multiplied by A^{-l}, 1 <= l <= n, and of xi_{2,t}, multiplied by lambda A^d B^{-k}, k(d) < k <= k(d+n). Let Delta(x) = (1 - |x|/A^n)_+. Its Fourier transform Delta^(y) = A^n (sin(pi A^n y)/(pi A^n y))^2 is nonnegative. Let J_0 be an interval of length A^n with centre c. Then 1_{J_0}(x) <= 2 Delta(x - c), so

  int_{J_0} F <= 2 int F(x) Delta(x - c) dx = 2 E[ e(cW) Delta^(W) ] <= 2 E Delta^(W) = 2 int F Delta <= 2 int_{-A^n}^{A^n} F .

With M = floor(A^n), the interval [-A^n, A^n] is contained in the union of the cells [z, z+1], -M-1 <= z <= M; on a cell with z >= -M we have F <= e^{C'} F(z), and on [-M-1, -M], F <= e^{C'} F(-M). So int_{-A^n}^{A^n} F <= 2 e^{C'} Z.
Now let J have length at most D' A^n. The cells [z, z+1], z in Z, that meet J lie in an interval of length D' A^n + 2 <= 3 D' A^n, which is covered by at most 3D' + 1 <= 4D' intervals of length A^n. For each cell, F(z) and sup_{[z,z+1]} F are at most e^{C'} int_z^{z+1} F. Hence each of the three quantities in (b) is at most e^{C'} * 4D' * 2 * 2e^{C'} Z = 16 e^{2C'} D' Z.

(c) (new) On a cell [z, z+1] the k-th coordinate e_k x of phi_1(x) runs through an interval of length |e_k|, so [phi_1(x)] takes at most C'' = prod_k (|e_k| + 2) values. Hence each cell that meets J contributes to at most C'' of the lattice points **k**, and the sum in (c) is at most C'' sum_{z : [z,z+1] meets J} sup_{[z,z+1]} F. Apply (b). QED

*Proof of Lemma 6.6 (from [H, Lemma 6.6]).* We have delta_i(z)^2 <= ||phi_1(x_i(z))||_T^2 + ||phi_2(y_i(z))||_T^2 <= C_Phi ( calT_1(phi_1(x_i(z))) + calT_2(phi_2(y_i(z))) ) by Lemma 3.2 (e), and always delta_i^2 <= 1/4. For 1 <= i <= n-1, x_i(z) = A^{-(n-i)} z is the argument of the term of E_{d,n}(z) with l = n - i; different i have different l. Next, y_i(z) = lambda_d B^{-k(n-i)} z = lambda A^d B^{-(k(d)+k(n-i))} z. If k(n-i) >= 1, then k = k(d) + k(n-i) lies in (k(d), k(d+n)], because k(d) + k(n-i) <= k(d+n-i), and y_i(z) is the argument of the term of E_{d,n}(z) with this k. A given value of k(n-i) occurs for at most 1/theta + 1 stages i. For the stage i = n and for the at most 1/theta + 1 stages with k(n-i) = 0 we use ||phi_1(x_n)||_T^2 <= 1/4 and ||phi_2(y_i)||_T^2 <= 1/4. Adding, E_z([1,n]) <= C_Phi (1/theta + 1) E_{d,n}(z) + (1/theta + 2)/4. QED

## 7. The local bound
*(Second writer. The method is that of [H, Lemma 6.7 and Proposition 6.8]. There is no environment, so the random constants of [H] disappear; new is that the paid data are lattice points in Z^{r_1} instead of integers.)*

In this section lambda > 0 is an arbitrary real number, and all constants are uniform in the offset d >= 0. We write l_n = log n and r_n = ceil(C_0 l_n) as in Section 5, and we use Lemma 5.4 (coding lemma) and Lemmas 6.4 (splitting), 6.5 (comparison) and 6.6 (path energy).

**Lemma 7.1 (one step of the local bound; from [H, Lemma 6.7]).** Let 0 <= v < t <= s_* and varsigma in (0,1). For n >= 3 let m_n be real with l_n^varsigma <= m_n <= l_n, put J_n = exp(C_J m_n log(e l_n / m_n)) with C_J from Lemma 5.3 (b), and

  (7.1)  calQ_n = 1 + sup { P_{e,j,v} : e >= 0, 1 <= j <= r_n } ,

which is finite by (6.2). If calQ_n / m_n -> 0 as n -> infinity, there are C and n_0 with

  P_{d,n,t} <= C calQ_n (2 + J_n)  for all n >= n_0 and all d >= 0 .

*Proof.* Let n >= max(3, n_varsigma) with n_varsigma from Lemma 5.4, let d >= 0, and take the objects of Lemma 5.4 for m = m_n.

*Spans.* To the block B_a = (s_{a-1}, s_a] of stages corresponds the span of offsets I_a = (e_a, e_a + |B_a|], e_a = d + n - s_a. By Lemma 6.4 these spans partition (d, d+n], and for 0 <= t' <= s_* and z in Z_n

  (7.2)  F_{d,n,t'}(z) = prod_{a=1}^P F_{I_a,t'}(x_{s_a}(z)) .

*The Gibbs identity.* Let xi be a random element of Z_n with Pr(xi = z) = F_{d,n,t}(z) / Z_{d,n,t}. Since -log Pr(xi = z) = -log F_{d,n,t}(z) + P_{d,n,t},

  (7.3)  P_{d,n,t} = H(xi) - E[ -log F_{d,n,t}(xi) ] .

Let w = w(xi) be the word and tildeq_0, ..., tildeq_P the lattice points of Lemma 5.4 for z = xi, and let E_xi = E_xi([1,n]) be the path energy. Put hatq_a = tildeq_a = [phi_1(x_{s_a}(xi))] if a is in Pay(w), and hatq_a = * otherwise (1 <= a <= P).

*Reduction to the paid points.* By Lemma 5.4 (i) and induction on a, the lattice points tildeq_0, ..., tildeq_a are functions of w, hatq_1, ..., hatq_a, and xi is a function of w and tildeq_P. (In [H] tildeq_P = xi. Here phi_1(xi) need not be an integer vector, and the word w contains a few more bits that recover xi from tildeq_P.) So by the chain rule

  (7.4)  H(xi) <= H(w) + sum_{a=1}^P H(hatq_a | G_a),  where G_a is the sigma-field generated by w, hatq_1, ..., hatq_{a-1} .

The words form a prefix-free set, so (E2) and Lemma 5.4 (ii) give H(w) <= E|w| <= C + eps_n E[E_xi], where eps_n = eps_varsigma(n) -> 0.

*One paid point.* Fix a in {1, ..., P}. The set Pay(w) and the point tildeq_{a-1} are functions of w, hatq_1, ..., hatq_{a-1}, so they are G_a-measurable. Suppose a is in Pay(w). By Lemma 5.4 (i) and Lemma 3.2 (c),

  | x_{s_{a-1}}(xi) - pi_1(tildeq_{a-1}) | = | pi_1( phi_1(x_{s_{a-1}}(xi)) - tildeq_{a-1} ) | <= (2/3) C_pi .

Since x_{s_a} = A^{|B_a|} x_{s_{a-1}}, the real number x_{s_a}(xi) lies in the closed interval J_a of length 2 C_pi A^{|B_a|} with centre A^{|B_a|} pi_1(tildeq_{a-1}). This interval is a function of w, hatq_1, ..., hatq_{a-1}. (new: the eigencoordinate pi_1 recovers the real reading from the lattice point; in [H] the point is itself an integer near the reading.) On the event {a in Pay(w)} give the lattice point **k** in Z^{r_1} the weight

  c(**k**) = sup{ F_{I_a,v}(x) : x in J_a, [phi_1(x)] = **k** } / ( C_* (2 C_pi + 1) Z_{I_a,v} ) ,

with the supremum of the empty set equal to 0, and on the complementary event give the value * the weight 1. By Lemma 6.5 (c), applied to F_{I_a,v} with D' = 2 C_pi + 1 and with |B_a| in the place of n, the total mass is at most 1. As hatq_a = [phi_1(x_{s_a}(xi))] and x_{s_a}(xi) is in J_a, Gibbs' inequality (E1) gives

  (7.5)  H(hatq_a | G_a) <= E[ 1_{a in Pay(w)} ( -log F_{I_a,v}(x_{s_a}(xi)) + P_{I_a,v} + C ) ] .

*Conclusion.* We use four facts. (1) All numbers -log F_{I_a,v}(.) are >= 0, so by (7.2) with t' = v the sum over a in Pay(w) of -log F_{I_a,v}(x_{s_a}(xi)) is at most -log F_{d,n,v}(xi). (2) Since |B_a| <= r_n, P_{I_a,v} <= calQ_n. (3) By Lemma 5.4 (iii), #Pay(w) <= 2 + J_n + 2 E_xi / m_n. (4) Since log F_{d,n,t} = log F_{d,n,0} - t E_{d,n}, Lemma 6.6 gives

  -log F_{d,n,v}(xi) + log F_{d,n,t}(xi) = -(t - v) E_{d,n}(xi) <= -(t - v) ( E_xi / C_E - 1 ) .

Insert (7.4) and (7.5) into (7.3):

  (7.6)  P_{d,n,t} <= C + (2 + J_n)(calQ_n + C) + ( eps_n + 2 (calQ_n + C) / m_n - (t - v) / C_E ) E[E_xi] .

As n -> infinity, eps_n -> 0, m_n >= l_n^varsigma -> infinity and calQ_n / m_n -> 0. So there is n_0, depending on v, t, varsigma and the sequence (m_n) but not on d, such that the bracket is negative for n >= n_0. Then the last term is <= 0, and since calQ_n >= 1 the lemma follows. QED

*Remark.* The gain (t - v)/C_E per unit of path energy pays for the word w (eps_n per unit) and for the paid blocks that are not automatic (2 (calQ_n + C)/m_n per unit). The slope lambda enters only through constants and through Lemma 5.4, which rests on Proposition 4.5; that count is uniform in the slope.

**Proposition 7.2 (local bound for every slope; from [H, Prop. 6.8]).** Let lambda > 0 be real and suppose that

  (7.7)  sup_{d >= 0} P_{d,n,0} <= n varpi(n)  for all n >= 1, with varpi(n) -> 0 as n -> infinity.

Then there is a constant C_6 such that for all integers d, n >= 0

  (7.8)  P_{d,n,s_*/2} <= Gamma(n) := exp( C_6 (log(2 + n))^{1/30} ) .

(The hypothesis (7.7) is proved in Section 9, Proposition 9.1, from s_beta + s_gamma > 1. Compared with [H, Prop. 6.8] the terms C_6 log(2+d) and H_0 are absent, because there is no environment.)

*Proof.* *First use of Lemma 7.1:* v = 0, t = s_*/4, varsigma = 1/2. Fix delta_0 in (0,1) with C_J delta_0 log(e/delta_0) <= 1/240, and let m_n = max(delta_0 l_n, l_n^{1/2}); then l_n^{1/2} <= m_n <= l_n for n >= 3 (as l_n >= 1), and m_n = delta_0 l_n for large n. We have j varpi(j) = o(j) as j -> infinity, so max_{1 <= j <= r_n} |j varpi(j)| = o(r_n) = o(l_n), and by (7.7)

  calQ_n <= 1 + max_{1 <= j <= r_n} |j varpi(j)| = o(l_n) ,  so calQ_n / m_n -> 0 .

For large n, J_n = exp(C_J delta_0 l_n log(e/delta_0)) <= n^{1/240}. So Lemma 7.1 gives, for n >= n_0 and all d >= 0, P_{d,n,s_*/4} <= C l_n (2 + n^{1/240}) <= C n^{1/200}. For 1 <= n < n_0 the bound (6.2) gives P_{d,n,s_*/4} <= log(2 A^{n_0} + 1). Hence, with a new constant,

  (7.9)  P_{d,n,s_*/4} <= C n^{1/200}  for all d >= 0, n >= 1 .

*Second use of Lemma 7.1:* v = s_*/4, t = s_*/2, varsigma = 1/60, m_n = l_n^{1/60}. By (7.9), calQ_n <= 1 + C r_n^{1/200} <= C l_n^{1/200}, and calQ_n / m_n -> 0 because 1/200 < 1/60. Here

  J_n = exp( C_J l_n^{1/60} log(e l_n^{59/60}) ) <= exp( C l_n^{1/60} log(e l_n) ) .

So there is n_0' such that for n >= n_0' and all d >= 0

  P_{d,n,s_*/2} <= C calQ_n (2 + J_n) <= C l_n^{1/200} ( 2 + exp( C l_n^{1/60} log(e l_n) ) ) <= exp( C (log(2 + n))^{1/30} ) ,

because x^{1/60} log(e x) = O(x^{1/30}) and log x = O(x^{1/30}) for x >= 1. For 0 <= n < n_0' the bound (6.2) gives P_{d,n,s_*/2} <= log(2 A^{n_0'} + 1), which is <= Gamma(n) if C_6 is large, since log(2 + n) >= log 2. QED

## 8. Transport to all lengths
*(Second writer. The method is that of [H, Section 7], Proposition 7.1 to Lemma 7.10; there is no environment here, so H_0 = 0 and the term C_6 log(2+d) of [H, (local)] is absent. New are the lattice states with the relation Q r_i = M r_{i-1}, the lattice of masks, and Lemmas 8.1 and 8.9.)*

### 8.0 The arithmetic conditions and the statement

Let lambda > 0. For a real algebraic number delta > 1 we call a place v of Q(delta) a *second expanding place* of delta if v is different from the place given by the inclusion of Q(delta) in R and ||delta||_v > 1. We consider the conditions

- **(Alg)** lambda is algebraic;
- **(NP)** beta or gamma has a second expanding place.

**Lemma 8.1 (new).** Let delta > 1 be a real algebraic number.
(a) If delta is not an algebraic integer, or if delta is an algebraic integer that is not in Z but has a positive power in Z, then delta has a second expanding place. So each of the conditions (Fin), (Pow) of Section 0 implies (NP).
(b) delta has no second expanding place if and only if delta is an algebraic integer all of whose conjugates other than delta itself have modulus at most 1, that is, if delta is a rational integer, a Pisot number or a Salem number.

*Proof.* If delta is not an algebraic integer, there is a finite place v of Q(delta) with ||delta||_v > 1, because the elements that have ||.||_v <= 1 at all finite places are the algebraic integers of the field. A finite place is different from the given real place. If delta is an algebraic integer, ||delta||_v <= 1 at every finite place v. The archimedean places correspond to the embeddings sigma of Q(delta) into C up to complex conjugation, and the given real place corresponds to sigma = id only. So a second expanding place exists if and only if |sigma(delta)| > 1 for some sigma != id. This proves (b). If delta^k = m in Z with k >= 1 and delta is an algebraic integer not in Z, then delta has degree at least 2, so there is an embedding sigma != id, and sigma(delta)^k = m gives |sigma(delta)| = delta > 1. This proves (a). QED

*Remark.* So the proof below gives the conclusion of Theorem 1 for **every** real lambda != 0 as soon as one of the algebraic numbers beta, gamma is neither a Pisot number (rational integers included) nor a Salem number. This contains (Fin) and (Pow); a further example is beta = 3 + sqrt 2, whose conjugate 3 - sqrt 2 is larger than 1. If beta and gamma are both Pisot numbers (integers included), nu_lambda is singular for a dense G_delta set of numbers lambda > 0, by Theorem 4.1 of the source (Nazarov-Peres-Shmerkin, Israel J. Math. 187 (2012)). So for algebraic beta, gamma the condition (NP) is exact for the conclusion "for every real lambda != 0", except that we do not know what happens if one of the two numbers is a Salem number and the other one is a Salem number, a Pisot number or an integer.

**Proposition 8.2 (transport; from [H, Prop. 7.1]).** Let lambda > 0 be real and let (Alg) or (NP) hold. Suppose that (7.8) holds, that is, P_{d,n,s_*/2} <= Gamma(n) = exp(C_6 (log(2+n))^{1/30}) for all integers d, n >= 0. Then sup_{n >= 0} P_{0,n,s_*} < infinity.

*Overview of the proof.* Suppose that the maximum w(s_*) of P_{d,n,s_*} (minus a small penalty in d) is huge. Section 8.1 finds a tilt t < s_*, a pair (d,n) and a random integer X whose entropy is at least W + (mean cost), W = P_{d,n,t}, and whose mean energy is at most 2W log^2 W. X is read at the stages 0, ..., n (Section 8.2). The last T stages, exp(y^{15}) <= T <= 2 exp(y^{15}) + 2 with y = log W, cost only o(W) more than the mean cost, by the local bound (7.8). It remains to show the same for the first n_1 = n - T stages (8.15). For this we take K independent copies of X, encode first the sum of their readings at stage n_1 (its entropy per copy is the mean cost plus o(W), Section 8.4), and then the states of the copies, given this sum (Section 8.5). Outside a set of negligible entropy, a stage i at which the copies still have entropy forces, by arithmetic, new entropy at later stages (Section 8.6); if i is far from n_1, this can be repeated so often that the total entropy exceeds an a priori bound. So the remaining entropy sits close to n_1, where the energy is negligible (Section 8.7).

The rest of Section 8 is the proof. *Constants C, c > 0 may depend on beta, gamma, lambda, L, C_6 and, under (NP), on the choice of the second expanding place, but never on d, n, N, W, K.* Condition (Alg) or (NP) is used only in Section 8.6 (and in Section 8.7 through the two lemmas proved there).

### 8.1 The contact point and the restricted law (from [H, Section 7.1])

Let N >= 1 be an integer and put

  g(d) = log^2(2 + d),  w(t) = max { P_{d,n,t} - g(d) : d >= 0, 0 <= n <= N }  for s_*/2 <= t <= s_* .

The maximum exists and involves only finitely many pairs (d,n), the same for all t: by (6.2), P_{d,n,t} <= log(2A^N + 1), while g(d) -> infinity, and the pair (0,0) gives a value >= -g(0). Since P_{0,n,s_*} <= w(s_*) + g(0) for n <= N, it suffices to find a constant W_*, independent of N, with w(s_*) <= W_*. *Suppose that w(s_*) > W_*.* We shall derive a contradiction if W_* is large; each time W_* has to be large, the requirement depends only on the allowed constants. The symbols o(1) and o(W) denote quantities bounded by a function of W alone that tends to 0, respectively by W times such a function.

*The contact point.* For fixed d, n we have log F_{d,n,t}(z) = log F_{d,n,0}(z) - t E_{d,n}(z) with E_{d,n} >= 0. So t -> P_{d,n,t} is smooth, convex and nonincreasing, and

  (8.1)  (d/dt) P_{d,n,t} = - sum_{z in Z_n} E_{d,n}(z) F_{d,n,t}(z) / Z_{d,n,t} .

So w is convex and nonincreasing, being a maximum of finitely many such functions; it is Lipschitz and differentiable almost everywhere, and w >= w(s_*) > W_* > e. Hence

  int_{s_*/2}^{s_*} -w'(t) / ( w(t) log^2 w(t) ) dt = 1/log w(s_*) - 1/log w(s_*/2) <= 1/log W_* <= s_*/2 ,

if W_* >= e^{2/s_*}. So there is a point t in (s_*/2, s_*) at which w is differentiable and -w'(t) <= w(t) log^2 w(t). Fix this t, and fix d >= 0, 0 <= n <= N for which the maximum w(t) is attained. **From now on t, d, n are fixed**, and we put

  W = P_{d,n,t} = w(t) + g(d),  y = log W .

The function P_{d,n,.} - g(d) is <= w, with equality at the interior point t, so both have the same derivative at t. Let pi_0 be the law on Z_n with pi_0(z) = F_{d,n,t}(z)/Z_{d,n,t}. By (8.1), the mean of E_{d,n} under pi_0 is -w'(t) <= w(t) log^2 w(t) <= W y^2. Moreover g(d) = W - w(t) < W. So

  (8.2)  W >= w(s_*) > W_* ,   log(2 + d) <= sqrt(W) .

By (7.8) and monotonicity in the tilt (t >= s_*/2), and by the maximality of w(t),

  (8.3)  P_{e,j,t} <= Gamma(j) for all e, j >= 0,   P_{e,j,t} <= w(t) + g(e) <= W + g(e) for all e >= 0, 0 <= j <= N .

*The restricted law.* Let X be a random element of Z_n whose law is pi_0 conditioned on the event {E_{d,n} <= 2 W y^2}, which has pi_0-probability at least 1/2 by Markov's inequality. The functions F_{d,n,t} and E_{d,n} are even and Z_n = -Z_n, so the law of X is symmetric. For z in its support

  -log Pr(X = z) = -log F_{d,n,t}(z) + W + log pi_0(E_{d,n} <= 2 W y^2) .

The last term lies in [-log 2, 0]. By Lemma 6.2, Psi_{i,t} <= C_V calT_i, hence -log F_{d,n,t}(z) <= C_V E_{d,n}(z) <= 2 C_V W y^2 on the support. Therefore

  (8.4)  H(X) >= W + E[ -log F_{d,n,t}(X) ] - log 2 ,   log |supp X| <= C W y^2 .

### 8.2 Stages, readings, rounded states and corrections (from [H, Section 7.2]; new: lattice vectors and the relation (8.6))

*Readings.* For 0 <= i <= n put h_i = d + n - i, and for z in Z_n

  R_{1,i}(z) = A^{i-n} z,  R_{2,i}(z) = lambda A^d B^{-k(h_i)} z,  **r**_i(z) = ( phi_1(R_{1,i}(z)), phi_2(R_{2,i}(z)) ) in R^{r'},  r' = r_1 + r_2,

and D_i(z) = ||**r**_i(z)||_T <= 1/2. As A^d A^{n-i} = A^{h_i}, the quotient R_{2,i}(z)/R_{1,i}(z) = lambda A^{h_i} B^{-k(h_i)} lies in [lambda, lambda B) and does not depend on z. So

  (8.5)  **r**_i(z) = R_{1,i}(z) **f**_i ,  **f**_i = ( phi_1(1), lambda A^{h_i} B^{-k(h_i)} phi_2(1) ) in R^{r'} ,

where the coordinates of **f**_i are nonzero and have modulus in [rho_lo, rho_hi]; here 0 < rho_lo <= rho_hi are the least and the largest of the moduli of the coordinates of phi_1(1), lambda phi_2(1) and lambda B phi_2(1). (The coordinates of phi_1(1), phi_2(1) are basis elements, so they are not 0.) We take rho_hi >= 1.

Let eps_i = k(h_{i-1}) - k(h_i) in {0,1} for 1 <= i <= n. Then R_{1,i} = A R_{1,i-1} and R_{2,i} = B^{eps_i} R_{2,i-1}, and Lemma 3.2 (b) gives

  (8.6)  Q^{(i)} **r**_i(z) = M_i **r**_{i-1}(z),  Q^{(i)} = diag( Q_1 I, Q_2^{eps_i} I ),  M_i = diag( N_1, N_2^{eps_i} ),

with blocks of sizes r_1, r_2 and N_2^0 = I. These matrices have integer entries. (In [H], Q^{(i)} = I and M_i = diag(A, B^{eps_i}).) Put MM = max( Q_1 + ||N_1||_inf, Q_2 + ||N_2||_inf ) >= 2. Then for x, x' in R^{r'}

  (8.7)  ||Q^{(i)} x - M_i x'||_inf <= MM max( ||x||_inf, ||x'||_inf ) .

*Costs.* The *transition* i-1 -> i (1 <= i <= n) carries the cost gamma_i(z) = psi_{1,t}(R_{1,i-1}(z)) + eps_i psi_{2,t}(R_{2,i-1}(z)) >= 0. For 0 <= i_0 < i_1 <= n,

  (8.8)  sum_{i_0 < i <= i_1} gamma_i(z) = -log F_{h_{i_1}, i_1 - i_0, t}( R_{1,i_1}(z) ) .

Indeed let x = R_{1,i_1}(z). Then R_{1,i-1}(z) = A^{-(i_1-i+1)} x, and i_1 - i + 1 runs through 1, ..., i_1 - i_0. If eps_i = 1 and k = k(h_{i-1}), then R_{2,i-1}(z) = lambda A^d B^{-k} z = lambda A^{h_{i_1}} B^{-k} x; as i runs down from i_1 to i_0 + 1, h_{i-1} runs through h_{i_1} + 1, ..., h_{i_1} + (i_1 - i_0), and the numbers k(h_{i-1}) with eps_i = 1 run exactly once through the integers in ( k(h_{i_1}), k(h_{i_1} + i_1 - i_0) ]. This is the definition of F in Section 6.0. For i_0 = 0, i_1 = n the right side is -log F_{d,n,t}(z).

For a set I of transitions put c(I) = E sum_{i in I} gamma_i(X). Let mu_i = E[D_i(X)^2] (0 <= i <= n) and p_i = mu_{i-1} + mu_i (1 <= i <= n). Then

  (8.9)  sum_{i=0}^n mu_i <= C (1 + W y^2) .

By Lemma 3.2 (e), D_i(z)^2 <= C ( calT_1(phi_1(R_{1,i}(z))) + calT_2(phi_2(R_{2,i}(z))) ). For i <= n - 1 the first term is the term with l = n - i of E_{d,n}(z). If k(h_i) > k(d), the second term is the term with second index k(h_i) of E_{d,n}(z). Each value of k(h_i) belongs to at most 1/theta + 1 stages i. The stage n and the at most 1/theta + 1 stages with k(h_i) = k(d) contribute a bounded amount. So sum_i D_i(z)^2 <= C (1 + E_{d,n}(z)), and E_{d,n}(X) <= 2 W y^2.

*Rounded states.* Fix a real number rho in [1/3, 2/3]; it is chosen in Section 8.5, and all statements before that hold for every rho. For x in R^{r'} let floor(x + rho) in Z^{r'} be the vector of the integer parts of x_j + rho. The *(rounded) state* at stage i is

  **n**_i(z) = floor( **r**_i(z) + rho ) in Z^{r'} ,  so  ||**r**_i(z) - **n**_i(z)||_inf <= 2/3 .

(In [H] the states are called N_i; here N_1, N_2 are the integer matrices of the lift.) We write **n**_i = (**n**_{1,i}, **n**_{2,i}) with **n**_{1,i} in Z^{r_1} and **n**_{2,i} in Z^{r_2}. The *correction* at i (1 <= i <= n) is

  **c**_i(z) = Q^{(i)} **n**_i(z) - M_i **n**_{i-1}(z) in Z^{r'} .

By (8.6), **c**_i = Q^{(i)} (**n**_i - **r**_i) - M_i (**n**_{i-1} - **r**_{i-1}), so (8.7) gives ||**c**_i||_inf <= (2/3) MM, and **c**_i takes at most (2 MM + 1)^{r'} values. Since Q^{(i)} is invertible,

  (8.10)  **n**_i = (Q^{(i)})^{-1} ( M_i **n**_{i-1} + **c**_i )

is a function of **n**_{i-1} and **c**_i. (new; this replaces the relation N_i = M_i N_{i-1} + **c**_i of [H]. The lattice Z^{r'} need not be stable under (Q^{(i)})^{-1} M_i, but only (8.10) is used.)

All states are functions of z. Conversely R_{1,n}(z) = z gives ||**n**_{1,n}(z) - phi_1(z)||_inf <= 2/3, so by Lemma 3.2 (f) the state **n**_n(z) determines z up to at most 2 C_pi + 1 possibilities. Hence

  (8.11)  H(X) <= H( **n**_0(X), ..., **n**_n(X) ) + log(2 C_pi + 1) .

(In [H] z is the first coordinate of the last state.)

**Lemma 8.3 (quiet stages; from [H, Lemma 7.3]).** Let c_0 = 1/(4 MM) <= 1/8. If D_{i-1}(z) < c_0 and D_i(z) < c_0, then **c**_i(z) = 0.

*Proof.* If x in R^{r'} has ||x||_T < c_0 <= 1/8, then x = q + eps with q in Z^{r'} and ||eps||_inf < c_0; then every eps_j + rho lies in (0,1), so floor(x + rho) = q and ||floor(x + rho) - x||_inf < c_0. Apply this to x = **r**_{i-1}(z) and x = **r**_i(z). By (8.6) and (8.7), ||**c**_i||_inf < MM c_0 = 1/4. An integer vector of norm < 1 is 0. QED

*Remark.* The threshold must be small compared with 1/MM; it depends on L, but not on W or K.

**Lemma 8.4 (span entropy; from [H, Lemma 7.5]; new: the reading is recovered from the lattice state by pi_1).** Let Z be any random element of Z_n, and let **n**_i = **n**_i(Z). Then H(**n**_0) <= C, and for 0 <= i_0 < i_1 <= n and m' = i_1 - i_0

  H( **n**_{i_0+1}, ..., **n**_{i_1} | **n**_0, ..., **n**_{i_0} ) <= E[ -log F_{h_{i_1}, m', t}( R_{1,i_1}(Z) ) ] + P_{h_{i_1}, m', t} + C log(2 + m') .

*Proof.* Since |R_{1,0}(Z)| = A^{-n} |Z| <= 1, (8.5) gives ||**r**_0(Z)||_inf <= rho_hi, so **n**_0 takes at most C values. This is the first claim.

Put x = R_{1,i_1}(Z). By (8.5), **r**_i(Z) = A^{i-i_1} x **f**_i for i <= i_1. So the word (**n**_{i_0+1}, ..., **n**_{i_1}) is a function omega(x) of the real number x (and of the fixed numbers rho, d, n, i_0, i_1). While x runs through a cell [q, q+1), q in Z, each of the r' coordinates of **r**_i + rho is a nonconstant affine function of x and runs through an interval of length at most rho_hi A^{i-i_1}, so it is an integer for at most rho_hi A^{i-i_1} + 1 values of x. Altogether at most

  sum_{i_0 < i <= i_1} r' ( rho_hi A^{i-i_1} + 1 ) <= r' m' + C

points x of the cell are such that some coordinate of some **r**_i + rho is an integer, and omega is constant between neighbouring points of this kind. So omega takes at most 2 (r' m' + C) + 1 values on a cell.

By Lemma 3.2 (c), |R_{1,i_0}(Z) - pi_1(**n**_{1,i_0})| = |pi_1( phi_1(R_{1,i_0}(Z)) - **n**_{1,i_0} )| <= C_pi. So x = A^{m'} R_{1,i_0}(Z) lies in the interval J of length 2 C_pi A^{m'} centred at A^{m'} pi_1(**n**_{1,i_0}), which is a function of **n**_{i_0}. Give each word the weight

  sum { sup_{[q,q+1]} F_{h_{i_1}, m', t} : q in Z, [q,q+1) meets J, the word is a value of omega on [q,q+1) } .

The q used here lie in an interval of length at most (2 C_pi + 1) A^{m'}. So by Lemma 6.5 (b) the total weight is at most (2(r'm' + C) + 1) C_* (2 C_pi + 1) Z_{h_{i_1}, m', t}, and the weight of omega(x) is at least F_{h_{i_1}, m', t}(x). Divide by the total bound and apply Gibbs' inequality (E1) with G = **n**_{i_0}; further conditioning on **n**_0, ..., **n**_{i_0-1} does not increase the entropy. QED

For Z = X the first term on the right of Lemma 8.4 is c((i_0, i_1]) by (8.8). With (8.3) we get, for the states of X and every rho,

  (8.12)  H( **n**_{i_0+1}, ..., **n**_{i_1} | **n**_0, ..., **n**_{i_0} ) <= c((i_0, i_1]) + Gamma(i_1 - i_0) + C log(2 + i_1 - i_0) .

### 8.3 Parameters, short paths and the cut (from [H, Section 7.3])

Put

  R_* = ceil( exp(y^{14}) ),  T_0 = ceil( exp(y^{15}) ),  eps_* = y^{-3} .

(In [H] these are R, T_0, epsilon.) We use that W = e^y, so every fixed power of y is o(W), and

  Gamma(3 T_0) = exp( C_6 (log(2 + 3T_0))^{1/30} ) <= exp( C y^{1/2} ) = o(W),  log(2 + 3T_0) <= C y^{15} = o(W) .

*Short paths.* Suppose n <= 3 T_0. If n = 0, then W = log Z_{d,0,t} <= log 3, impossible for large W_*. If n >= 1, then (8.11), the first claim of Lemma 8.4 and (8.12) with i_0 = 0, i_1 = n give H(X) <= C + c((0,n]) + Gamma(3T_0) + C log(2 + 3T_0), where c((0,n]) = E[-log F_{d,n,t}(X)] by (8.8). Together with (8.4) this gives W <= o(W), which is impossible for large W_*.

*The cut.* So n > 3 T_0. For an integer T in [T_0, 2T_0] consider the window { n-T-2R_*-1, ..., n-T } of 2R_* + 2 stages; it is contained in [0, n] since 2R_* + 1 <= T_0. Every stage lies in at most 2R_* + 2 of these windows, so by (8.9) the average over T of the sums of mu_i over the windows is at most (2R_* + 2) T_0^{-1} C (1 + W y^2). Choose T for which the sum is not larger than the average. Since W y^2 = y^2 e^y,

  (8.13)  sum_{i = n-T-2R_*-1}^{n-T} mu_i <= C exp( y^{14} - y^{15} ) (1 + W y^2) <= exp( -y^{14} )

for large W_*. Fix this T and put n_1 = n - T >= T_0. The stages 0, ..., n_1 form the *prefix*. By (8.12) with i_0 = n_1, i_1 = n and T <= 2T_0,

  (8.14)  H( **n**_{n_1+1}, ..., **n**_n | **n**_0, ..., **n**_{n_1} ) <= c((n_1, n]) + o(W)  for every rho.

**It remains to prove that for some rho in [1/3, 2/3]**

  (8.15)  H( **n**_0, ..., **n**_{n_1} ) <= c((0, n_1]) + o(W) .

Indeed c((0,n_1]) + c((n_1,n]) = E[-log F_{d,n,t}(X)] by (8.8), so (8.15), (8.14), (8.11) and the chain rule give H(X) <= E[-log F_{d,n,t}(X)] + o(W), and (8.4) gives W <= o(W), a contradiction for large W_*.

*An a priori bound for the prefix.* We have 2 + d + T <= (2+d)(2+T), so log(2+d+T) <= sqrt(W) + log(2 + 2T_0) <= sqrt(W) + C y^{15} by (8.2), and g(d+T) <= C W. As n_1 <= N, (8.3) gives

  (8.16)  P_{d+T, n_1, t} <= W + g(d+T) <= C W .

### 8.4 Many copies and their sum (from [H, Section 7.4]; the vector form of the masks as in [H2, Lemma 8.6])

Let K be a power of 2 with y^4 <= log K <= 2 y^4; it is chosen in Lemma 8.5. Let X^{(1)}, ..., X^{(K)} be independent copies of X. Their readings, states, corrections and distances carry the upper index (k). Put

  x^{(k)} = R_{1,n_1}(X^{(k)}) = A^{-T} X^{(k)} ,  so |x^{(k)}| <= A^{n_1} ,

and let S in Z be the integer nearest to sum_k x^{(k)} (ties: the smaller integer), so |S - sum_k x^{(k)}| <= 1/2.

**Lemma 8.5 (sum of the copies; from [H, Lemma 7.6]).** There is a power K of 2 with y^4 <= log K <= 2 y^4 and

  K^{-1} H(S) <= c((0, n_1]) + o(W) .

*Proof.* *Comparison with F.* Put F_0 = F_{d+T, n_1, t}. The integer S lies in an interval of length 2 K A^{n_1} + 2 <= 4 K A^{n_1}. By Lemma 6.5 (b) and (8.16) the sum of F_0(q) over the integers q of this interval is at most C K exp(P_{d+T,n_1,t}) <= C K e^{C W}. Gibbs' inequality (E1), with the weight proportional to F_0(q), and Lemma 6.5 (a) give

  (8.17)  H(S) <= E[-log F_0(S)] + C W + log(C K) <= E[ -log F_0( sum_k x^{(k)} ) ] + C W + log(C K) .

*The factors.* By definition -log F_0(x) = sum_f Psi_f(alpha_f x **e**_f), a sum over the factors f of F_0. Here Psi_f = Psi_{1,t} and **e**_f = phi_1(1), or Psi_f = Psi_{2,t} and **e**_f = phi_2(1), and alpha_f is the fixed real number A^{-l}, respectively lambda A^{d+T} B^{-k}. Let r_f in {r_1, r_2} be the dimension of **e**_f and calT_f in {calT_1, calT_2} the tilt function. Put p_f = E[ calT_f(alpha_f x^{(1)} **e**_f) ]. Since h_{n_1} = d + T, (8.8) with i_0 = 0, i_1 = n_1 gives

  (8.18)  sum_f E[ Psi_f(alpha_f x^{(1)} **e**_f) ] = E[-log F_0(R_{1,n_1}(X))] = c((0, n_1]) .

By Lemma 6.4 the factors of F_0(A^{-T} z) are factors of F_{d,n,t}(z), so the numbers p_f are the expectations of some of the terms of E_{d,n}(X), and sum_f p_f <= E[E_{d,n}(X)] <= 2 W y^2.

*Lifts.* Fix f. Let **u**_k in [-1/2, 1/2]^{r_f} be congruent to alpha_f x^{(k)} **e**_f modulo Z^{r_f}; a coordinate that is congruent to 1/2 is given the value 1/2 or -1/2 with probability 1/2 each, by independent choices that are also independent of the X^{(k)}. The vectors **u**_1, ..., **u**_K are independent and identically distributed. They are symmetric, because X is symmetric and the rule is compatible with x -> -x. Moreover ||**u**_k||_inf = ||alpha_f x^{(k)} **e**_f||_T, and calT_f >= c ||.||_T^2, so E|**u**_k|^2 <= C p_f for the Euclidean norm |.|. By periodicity Psi_f(alpha_f x^{(k)} **e**_f) = Psi_f(**u**_k) and Psi_f(alpha_f sum_k x^{(k)} **e**_f) = Psi_f(sum_k **u**_k).

*A fourth order inequality.* Let Psi be an even C^4 function on R^m (m >= 1) with Psi(0) = 0, and let ||D^4 Psi|| be the supremum of the norm of its fourth derivative as a symmetric 4-linear form. Then for a, b in R^m

  (8.19)  | (Psi(a+b) + Psi(a-b))/2 - Psi(a) - Psi(b) | <= ||D^4 Psi|| |a|^2 |b|^2 / 4 .

For the proof put G(sigma, tau) = (Psi(sigma a + tau b) + Psi(sigma a - tau b))/2 - Psi(sigma a) - Psi(tau b). Since Psi is even, G is even in tau, and G(sigma, 0) = 0. So |G(1,1)| <= (1/2) sup_{|tau| <= 1} |G_{tau tau}(1, tau)|. Next, G_{tau tau}(sigma, tau) = (D^2Psi(sigma a + tau b) + D^2Psi(sigma a - tau b))[b,b]/2 - D^2Psi(tau b)[b,b]. As D^2Psi is an even function, this is even in sigma and vanishes for sigma = 0. So |G_{tau tau}(1, tau)| <= (1/2) sup |G_{sigma sigma tau tau}| <= (1/2) ||D^4 Psi|| |a|^2 |b|^2. This proves (8.19).

*Summation.* By Lemma 6.2, (8.19) holds for Psi_f with a constant C on the right. Put **S**_j = **u**_1 + ... + **u**_j. Since **u**_{j+1} is symmetric and independent of **S**_j,

  E Psi_f(**S**_{j+1}) = E[ (Psi_f(**S**_j + **u**_{j+1}) + Psi_f(**S**_j - **u**_{j+1}))/2 ] <= E Psi_f(**S**_j) + E Psi_f(**u**_{j+1}) + C E|**S**_j|^2 E|**u**_{j+1}|^2 ,

and E|**S**_j|^2 = j E|**u**_1|^2 <= C j p_f, because the **u**_k are independent with mean 0. Adding over j < K we get K^{-1} E Psi_f(**S**_K) <= E Psi_f(**u**_1) + C K p_f^2. Since Psi_f is bounded, also K^{-1} E Psi_f(**S**_K) <= C/K. So in all cases K^{-1} E Psi_f(**S**_K) <= E Psi_f(**u**_1) + C min(K p_f^2, 1/K). Sum over f and use (8.17) and (8.18):

  K^{-1} H(S) <= c((0, n_1]) + C sum_f min(K p_f^2, 1/K) + K^{-1} ( C W + log(C K) ) .

*Choice of K.* For p > 0 the sum of min(K p^2, 1/K) over all powers K of 2 is at most 4p (the K <= 1/p give at most 2p, and so do the K > 1/p). For large W_* there are at least y^4 powers of 2 between e^{y^4} and e^{2y^4}. Since 4 sum_f p_f <= 8 W y^2, for one of these K the sum over f is at most 8 W y^2 / y^4 = o(W). The last term is o(1) because K >= exp(y^4) and W = e^y. QED

**We fix this K** and put

  eta = K^{-40} ,  DD = y^3 log(2K) = log(2K)/eps_* ,  so DD <= C y^7 .

### 8.5 Conditional records (from [H, Section 7.5])

Let C_8 >= 1 be an integer with rho_hi A^{-C_8} <= c_0/10, and put m_* = n_1 - C_8; for large W_*, m_* >= T_0 - C_8 >= 1. The *summary* is

  calS = ( S, **n**_0^{(1)}, ..., **n**_0^{(K)} ) .

For i <= n_1 we have R_{1,i}(X^{(k)}) = A^{i-n_1} x^{(k)}, so sum_k **r**_i^{(k)} = A^{i-n_1} (sum_k x^{(k)}) **f**_i by (8.5). Put hat**r**_i = A^{i-n_1} S **f**_i, a function of S. Since |S - sum_k x^{(k)}| <= 1/2 and ||**f**_i||_inf <= rho_hi,

  (8.20)  || hat**r**_i - sum_k **r**_i^{(k)} ||_inf < c_0/10  for 0 <= i <= m_* .

The *working stages* are the integers i with 1 <= i <= m_*. For a value sigma of calS of positive probability consider the conditional law of (X^{(1)}, ..., X^{(K)}) given calS = sigma, and define for each working stage i, *with all entropies, probabilities and expectations taken for this conditional law*:

- a_i = H( (**n**_i^{(k)})_{k <= K} | (**n**_{i'}^{(k)})_{k <= K, 0 <= i' < i} );
- V_i = H( (**c**_i^{(k)})_{k <= K} );
- U_i = sum_k E[ (D_{i-1}^{(k)})^2 + (D_i^{(k)})^2 ];
- B_i = the entropy of the *boundary report* at i: this is the list of the pairs (k, j), 1 <= k <= K, 1 <= j <= r', for which the j-th coordinate of **r**_i^{(k)} has distance less than eta from the set Z - rho, together with the side (left or right) of the nearest point of Z - rho on which it lies; the points of Z - rho themselves count as right.

These numbers are functions of sigma, and so is everything that is defined by them below. For a set I of working stages write a(I) = sum_{i in I} a_i, and similarly V(I), U(I), B(I); "all" is the set of all working stages. We write E_S for the expectation over the law of calS, so for example E_S V_i = H( (**c**_i^{(k)})_k | calS ) and E_S U_i = K p_i.

By (8.10), a_i <= V_i. The states are functions of X^{(1)}, ..., X^{(K)}, so by the chain rule and (8.4)

  (8.21)  a(all) <= K log|supp X| <= C K W y^2  for every sigma .

We call sigma *visible at i* if ||hat**r**_{i-1}||_T >= c_0/3 or ||hat**r**_i||_T >= c_0/3, and *invisible at i* otherwise. This depends on S only, not on rho.

**Lemma 8.6 (records; from [H, Lemma 7.7]).** (a) For every rho and every working stage i, E_S V_i <= C K log(2K) p_i.
(b) For every rho and every working stage i, E_S[ a_i 1_{U_i < K^{-40}} ] <= o(1) eps_* K p_i.
(c) There is rho in [1/3, 2/3] with E_S B(all) <= o(1) eps_* K (1 + W y^2).

*Proof of Lemma 8.6.* Let hh(x) = -x log x - (1-x) log(1-x) be the binary entropy; it is concave, increasing on [0, 1/2], and hh(x) <= x log(e/x). We use two elementary bounds. Let Z be a random element of a set with at most M_0 elements, one of which is called "empty", and let q = Pr(Z is not empty). Then

  (8.22)  H(Z) <= hh(q) + q log M_0 ,  and  hh(q) <= q log(1/q_0) + 2 q_0 for every q_0 in (0, 1/2] .

The first is the chain rule for Z and the indicator of {Z not empty}; the second is (E1) with the weights q_0, 1 - q_0, because -log(1 - q_0) <= 2 q_0. In this proof a correction **c**_i^{(k)} is "empty" if it is 0.

By Lemma 8.3, **c**_i^{(k)} != 0 implies (D_{i-1}^{(k)})^2 + (D_i^{(k)})^2 >= c_0^2. So for the conditional law given sigma the probabilities q_k(sigma) = Pr(**c**_i^{(k)} != 0 | sigma) satisfy

  (8.23)  sum_k q_k(sigma) <= U_i(sigma) / c_0^2 ,   E_S sum_k q_k = sum_k Pr(**c**_i^{(k)} != 0) <= K p_i / c_0^2 .

*General bound for V_i.* A correction takes at most (2MM + 1)^{r'} values. So (8.22) with q_0 = K^{-12}, applied to each copy, gives for every sigma

  (8.24)  V_i(sigma) <= sum_k H(**c**_i^{(k)} | calS = sigma) <= sum_k q_k(sigma) (12 log K + C) + 2 K^{-11} .

*Visible summaries.* Let sigma be visible at i. By (8.20) there is tau in {i-1, i} with ||sum_k **r**_tau^{(k)}||_T >= c_0/3 - c_0/10 >= c_0/5 for every realisation with calS = sigma. Since ||sum_k x_k||_T <= sum_k ||x_k||_T, we get sum_k D_tau^{(k)} >= c_0/5, hence sum_k (D_tau^{(k)})^2 >= c_0^2/(25 K) by the Cauchy-Schwarz inequality. So

  (8.25)  U_i(sigma) >= c_0^2 / (25 K) if sigma is visible at i,  and  Pr(calS is visible at i) <= (25 K / c_0^2) E_S U_i = C K^2 p_i .

*Invisible summaries.* Let Omega_i be the event that there are k != k' and tau in {i-1, i} with D_tau^{(k)} >= c_0/(4K) and D_tau^{(k')} >= c_0/(4K). By independence of the copies and Chebyshev's inequality

  (8.26)  Pr(Omega_i) <= 2 K^2 ( 16 K^2 p_i / c_0^2 )^2 <= C K^6 p_i^2 .

*Claim.* Let a realisation be given whose summary is invisible at i, and suppose that for some k, some tau in {i-1, i} and some coordinate j the distance of the j-th coordinate of **r**_tau^{(k)} from Z is at least c_0. Then Omega_i occurs. Indeed by (8.20) the j-th coordinate of sum_{k'} **r**_tau^{(k')} has distance less than c_0/3 + c_0/10 < c_0/2 from Z. If every copy k' != k had D_tau^{(k')} < c_0/(4K), this distance would be larger than c_0 - c_0/4. So some k' != k has D_tau^{(k')} >= c_0/(4K), and D_tau^{(k)} >= c_0.

*A bound on invisible summaries.* Suppose p_i < K^{-12}, and let Z_sigma be a random element (for the conditional law given sigma) of a set with at most e^{C K} elements, such that "Z_sigma is not empty" implies Omega_i whenever sigma is invisible at i. Then

  (8.27)  E_S[ H(Z_sigma) 1_{invisible at i} ] <= C K^{-5} p_i .

To see this let q(sigma) = Pr(Z_sigma not empty | sigma) and q' = E_S[ q(sigma) 1_{invisible} ] <= Pr(Omega_i) <= C K^6 p_i^2 =: x, by (8.26). For large W_*, x <= C K^{-18} <= 1/2. By (8.22) and Jensen's inequality for the concave function hh with hh(0) = 0, the left side of (8.27) is at most hh(q') + C K q' <= hh(x) + C K x <= x log(e/x) + C K x. Here log(e/x) <= C + 2 log(1/p_i), and p log(1/p) is increasing on (0, 1/e), so p_i log(1/p_i) <= 12 K^{-12} log K. Hence x log(e/x) <= C K^6 p_i ( K^{-12} + K^{-12} log K ) <= C K^{-5} p_i, and C K x <= C K^7 K^{-12} p_i. (If p_i = 0, then x = 0 and both sides are 0.)

*Proof of (a).* If p_i >= K^{-12}, take E_S in (8.24) and use (8.23): E_S V_i <= C log(2K) K p_i + 2 K^{-11} <= C K log(2K) p_i. If p_i < K^{-12}, the visible sigma contribute, by (8.24), (8.23) and (8.25), at most C log(2K) K p_i + 2K^{-11} C K^2 p_i <= C K log(2K) p_i. The invisible ones contribute at most C K^{-5} p_i by (8.27) with Z_sigma = (**c**_i^{(k)})_k: this vector takes at most (2MM+1)^{r' K} values, and if it is not 0, then by Lemma 8.3 some D_tau^{(k)} >= c_0 with tau in {i-1, i}, so Omega_i occurs by the Claim.

*Proof of (b).* Let first p_i >= K^{-12}. If U_i(sigma) < K^{-40}, then by (8.23) the conditional probability that some correction at i is not 0 is at most C K^{-40}, and (8.22) for the whole vector gives a_i <= V_i <= hh(C K^{-40}) + C K^{-40} C K <= C K^{-38}. This is o(1) eps_* K p_i, because eps_* K p_i >= y^{-3} K^{-11} and K >= exp(y^4). Now let p_i < K^{-12}. By (8.25) and for large W_*, U_i(sigma) < K^{-40} is possible only if sigma is invisible at i. So (b) follows from a_i <= V_i and the bound C K^{-5} p_i for the invisible part of E_S V_i.

*Proof of (c).* A real number at distance less than eta <= 1/12 from Z - rho has distance at least 1/3 - eta >= 1/4 from Z, because rho is in [1/3, 2/3]. For a fixed real number the set of rho in [1/3, 2/3] for which it has distance less than eta from Z - rho has measure at most 2 eta. Let b_i(rho) be the probability that the report at i has an entry (k,j) for a given k; it does not depend on k. By the last two remarks its mean over rho (uniform on [1/3, 2/3]) is at most 6 eta sum_j Pr( the j-th coordinate of **r**_i(X) has distance >= 1/4 from Z ) <= C eta mu_i <= C eta p_i.

The report at i takes at most 3^{r' K} values (each pair (k,j) is absent, left or right). Fix rho and i, and let q(sigma) be the conditional probability that the report at i is not empty; then E_S q <= K b_i(rho).
- If p_i >= K^{-12}, or if sigma is visible at i, use (8.22) with q_0 = eta: B_i(sigma) <= q(sigma) ( log(1/eta) + C K ) + 2 eta <= C K q(sigma) + 2 eta. The contribution of these sigma to E_S B_i is at most C K^2 b_i(rho) + 2 eta if p_i >= K^{-12}, and at most C K^2 b_i(rho) + 2 eta C K^2 p_i if p_i < K^{-12}, by (8.25). As eta = K^{-40}, it is at most C K^2 b_i(rho) + C K^{-28} p_i in both cases.
- If p_i < K^{-12} and sigma is invisible at i, a report that is not empty gives a coordinate of some **r**_i^{(k)} at distance >= 1/4 >= c_0 from Z, so Omega_i occurs by the Claim. By (8.27) these sigma contribute at most C K^{-5} p_i.

So E_S B_i <= C K^2 b_i(rho) + C K^{-5} p_i for every rho. The mean over rho is at most C K^2 eta p_i + C K^{-5} p_i <= C K^{-5} p_i. Sum over i: by (8.9), sum_i p_i <= C (1 + W y^2), so the mean over rho of E_S B(all) is at most C K^{-5} (1 + W y^2) = o(1) eps_* K (1 + W y^2), and some rho satisfies (c). QED

**We fix this rho.** For each sigma call a working stage i *kept* if a_i > 0, U_i >= K^{-40}, and for every integer q >= 0 the interval I = [i-q, i+q] intersected with [1, m_*] satisfies

  (8.28)  (V + U)(I) <= DD a(I)  and  B(I) <= a(I)/2 .

**Lemma 8.7 (discarded stages; from [H, Lemma 7.8]).** E_S sum_{i not kept} a_i = o(K W). Every kept stage has a_i >= K^{-40} / DD.

*Proof.* Stages with a_i = 0 contribute nothing. Those with U_i < K^{-40} contribute at most sum_i o(1) eps_* K p_i = o(1) eps_* K (1 + W y^2) = o(K W) by Lemma 8.6 (b) and (8.9), as eps_* = y^{-3}.

Fix sigma. The stages for which the first inequality of (8.28) fails for some q are covered by finitely many intervals I of working stages with (V + U)(I) > DD a(I). Take a subfamily with the same union that has the least possible number of members. Then no point lies in three of its intervals: among three intervals with a common point, one with the smallest left end and one with the largest right end cover the third. So the a-mass of these stages is at most

  sum_I a(I) < DD^{-1} sum_I (V + U)(I) <= 2 DD^{-1} (V + U)(all) .

Taking E_S and using Lemma 8.6 (a), E_S U_i = K p_i and (8.9), we get at most C DD^{-1} K log(2K) sum_i p_i <= C eps_* K (1 + W y^2) = o(K W). In the same way the stages for which the second inequality fails have a-mass at most sum_I a(I) < 2 sum_I B(I) <= 4 B(all), and E_S B(all) = o(K W) by Lemma 8.6 (c). The last assertion is the first inequality of (8.28) for q = 0, which gives DD a_i >= U_i >= K^{-40}. QED

### 8.6 One kept stage forces growth (from [H, Section 7.6]; new: lattice differences, eigencoordinates, and Lemma 8.9)

Fix a value sigma of calS of positive probability, a kept stage i, and integers r >= 1 and l with l >= 5r and i + l <= m_*. Put

  I_in = [i-r, i+r] intersected with [1, m_*],  I_fut = [i+5r, i+l],  i_- = max(i-r-1, 0),  h = h_i .

The inequality to be proved, under suitable conditions on r and l, is

  (8.29)  (1/2) a(I_in) <= V(I_fut) .

*Reduction.* The following statement (Det) implies (8.29): *if two realisations of (X^{(1)}, ..., X^{(K)}), both of positive conditional probability given calS = sigma, have the same states of all copies at the stages 0, ..., i_-, the same boundary reports at the stages of I_in and the same corrections of all copies at the stages of I_fut, then they have the same states of all copies at the stages of I_in.* Indeed the stages before I_in are 0, ..., i_-, so by the chain rule a(I_in) is the conditional entropy of the states on I_in given the states at the stages 0, ..., i_-. Under (Det) these states on I_in are a function of the earlier states, the reports on I_in and the corrections on I_fut. Since conditioning does not increase entropy, a(I_in) <= B(I_in) + V(I_fut), and B(I_in) <= a(I_in)/2 by (8.28) with q = r.

*Two realisations.* Suppose that (Det) fails. Then there are a copy k and values z, z' of X^{(k)} in two realisations with the same data but with different states of this copy at some stage tau in I_in. So

- (i) **n**_{i_-}(z) = **n**_{i_-}(z');
- (ii) the entries of copy k in the boundary reports at tau are the same for z and z', but **n**_tau(z) != **n**_tau(z');
- (iii) **c**_iota(z) = **c**_iota(z') for all iota in I_fut.

(If i_- = 0, (i) holds because **n**_0^{(k)} is part of sigma.) Put u = R_{1,i}(z) - R_{1,i}(z') and v = R_{2,i}(z) - R_{2,i}(z'). By Section 8.2, v = lambda A^h B^{-k(h)} u, so lambda |u| <= |v| <= lambda B |u|.

*Upper bound.* By (i), ||**r**_{i_-}(z) - **r**_{i_-}(z')||_inf <= 4/3. Apply pi_1 to the first r_1 coordinates: by Lemma 3.2 (c), |R_{1,i_-}(z) - R_{1,i_-}(z')| <= (4/3) C_pi. As R_{1,i} = A^{i-i_-} R_{1,i_-} and i - i_- <= r + 1,

  (8.30)  |u| <= 2 C_pi A^{r+1} .

*Lower bound.* By (ii) there is a coordinate j' in which the integer parts of the coordinates of **r**_tau(z) + rho and **r**_tau(z') + rho differ. So a point q_0 of Z - rho separates the two coordinates: one of them is < q_0, the other is >= q_0. If they differed by less than eta, both would have distance less than eta from q_0, and they would lie on different sides of q_0; then the reports at tau would have different entries (k, j'), against (ii). So they differ by at least eta. By (8.5) their difference is (R_{1,tau}(z) - R_{1,tau}(z')) times a number of modulus at most rho_hi, and R_{1,i} = A^{i-tau} R_{1,tau} with i - tau >= -r. Hence

  (8.31)  |u| >= eta A^{-r} / rho_hi .

*Future corrections (new form).* Put iota_0 = i + 5r - 1 and l' = l - 5r + 1 >= 1, so that I_fut consists of the l' stages iota_0 + 1, ..., i + l. For i <= iota <= n let

  P_iota = **n**_{1,iota}(z) - **n**_{1,iota}(z') in Z^{r_1},  P'_iota = **n**_{2,iota}(z) - **n**_{2,iota}(z') in Z^{r_2},  kappa_iota = k(h) - k(h_iota) = sum_{i < i' <= iota} eps_{i'} .

(P_iota is a difference of lattice points, not the pressure P_{d,n,t}.) By (iii) and the definition of the corrections, Q_1 P_iota = N_1 P_{iota-1} and Q_2^{eps_iota} P'_iota = N_2^{eps_iota} P'_{iota-1} for iota in I_fut. Since pi_1 o N_1 = Q_1 A pi_1 and pi_2 o N_2 = Q_2 B pi_2 (Lemma 3.2 (c)), pi_1(P_iota) = A pi_1(P_{iota-1}) and pi_2(P'_iota) = B^{eps_iota} pi_2(P'_{iota-1}) for iota in I_fut. Hence

  (8.32)  pi_1(P_{i+l}) = A^{l'} pi_1(P_{iota_0}),   pi_2(P'_{i+l}) = B^{kappa_{i+l} - kappa_{iota_0}} pi_2(P'_{iota_0}) .

On the other hand R_{1,iota} = A^{iota-i} R_{1,i} and R_{2,iota} = B^{kappa_iota} R_{2,i}, and each reading vector is within 2/3 of its state. So for i <= iota <= n

  (8.33)  || P_iota - phi_1(A^{iota-i} u) ||_inf <= 4/3 ,   || P'_iota - phi_2(B^{kappa_iota} v) ||_inf <= 4/3 .

From k(h) - k(h - m) in (m theta - 1, m theta + 1) and B^theta = A we get

  (8.34)  B^{-1} A^{iota-i} <= B^{kappa_iota} <= B A^{iota-i} ,   kappa_{i+l} - kappa_{iota_0} >= l' theta - 1 .

*The differences at iota_0 are not 0 and have small height.* There are constants C_2 >= 1 and C_5 such that, if r >= C_2 (1 + log(1/eta)), then

  (8.35)  P_{iota_0} != 0,  P'_{iota_0} != 0,  and  h(pi_1(P_{iota_0})) <= C_5 r,  h(pi_2(P'_{iota_0})) <= C_5 r;  moreover pi_1(P_{iota_0}) != 0 and pi_2(P'_{iota_0}) != 0 .

For the proof let C_2 >= 1/log A; then eta >= e^{-r/C_2} >= A^{-r}. By (8.31), A^{5r-1} |u| >= A^{5r-1} A^{-2r} / rho_hi >= A^{2r}/rho_hi, and by (8.34) and |v| >= lambda |u|, B^{kappa_{iota_0}} |v| >= lambda B^{-1} A^{2r} / rho_hi. As r >= C_2, for C_2 large enough the vectors phi_1(A^{5r-1} u) and phi_2(B^{kappa_{iota_0}} v) have norm > 4/3, so P_{iota_0}, P'_{iota_0} are not 0 by (8.33). By (8.30), (8.34) and (8.33) their norms are at most e^{C r}. Now Lemma 3.2 (d) gives the heights, and it also says that pi_1, pi_2 do not vanish on nonzero integer vectors.

**Lemma 8.8 (growth under (Alg); from [H, Lemma 7.9]; new: number field, eigencoordinates).** Let lambda be algebraic. There are C_2, C_3 such that, for large W_*, the following holds. Let sigma be a value of calS of positive probability, i a kept stage with j := m_* - i > R_*, h = h_i, and r >= C_2 (1 + log(1/eta)) an integer with l := ceil( C_3 r log(2h) ) <= sqrt(j). Then (8.29) holds for i, r, l.

*Proof.* Let C_3 >= 5; since h >= j > R_*, log(2h) >= 1, so l >= 5r, and i + l <= i + j = m_*. Suppose that (8.29) fails. Then (Det) fails, and we have z, z', u, v, P, P' as above. Put

  p = A^{-(5r-1)} pi_1(P_{iota_0}),   q = B^{-kappa_{iota_0}} pi_2(P'_{iota_0}) .

These are real numbers in K_0 = Q(beta, gamma). Apply pi_1 and pi_2 to (8.33) for iota = i + l, use (8.32) and |pi_j(.)| <= C_pi ||.||_inf, and divide by A^l and B^{kappa_{i+l}}. Since l' - l = -(5r-1), this gives with (8.34)

  (8.36)  |p - u| <= (4/3) C_pi A^{-l} ,   |q - v| <= (4/3) C_pi B^{-kappa_{i+l}} <= (4/3) C_pi B A^{-l} .

By (8.31) and eta >= A^{-r}, |u| >= A^{-2r}/rho_hi and |v| >= lambda A^{-2r}/rho_hi, while A^{-l} <= A^{-5r}. So for C_2 large, |p - u| <= |u|/2 and |q - v| <= |v|/2. Hence p, q are not 0, they have the signs of u, v, and |q| >= |v|/2. Since v/u = lambda A^h B^{-k(h)} > 0, the number zeta := lambda p/q is positive, and

  | zeta A^h B^{-k(h)} - 1 | = | (v/u)(p - u) - (q - v) | / |q| <= 2 ( lambda B |p - u| + |q - v| ) / |v| <= exp( C_4 r - l log A ) ,

where we used v/u <= lambda B, (8.36), the lower bound for |v| and r >= 1.

*Lower bound.* Let KK = Q(beta, gamma, lambda), a real number field. Then zeta is in KK, and by (8.35)

  h(zeta) <= h(lambda) + h(p) + h(q) <= h(lambda) + (5r-1) h(A) + kappa_{iota_0} h(B) + 2 C_5 r <= C_7 r ,

because kappa_{iota_0} <= 5r + 1. We apply Lemma 3.3 (b) in KK with H = 1 (|k(h) - theta h| <= 1), d replaced by h, e = k(h), and r replaced by C_7 r (C_7 >= 1). The conditions are h >= d_0 and C_7 r <= a_0 h. They hold for large W_*, because h = h_i = d + n - i >= m_* - i = j > R_* and r <= l <= sqrt(j) <= sqrt(h). We obtain

  | zeta A^h B^{-k(h)} - 1 | >= exp( -a_1 C_7 r log(2h) ) .

Since l >= C_3 r log(2h) and log(2h) >= 1, the two bounds give C_3 log A <= a_1 C_7 + C_4. The constants a_1, C_4, C_7 do not depend on C_3. So for C_3 chosen large enough this is a contradiction. Hence (Det) and (8.29) hold. QED

(In [H], p and q are rational numbers with denominators A^{5r-1}, B^{kappa}. Here the numerators are the eigencoordinates pi_1(P_{iota_0}), pi_2(P'_{iota_0}), algebraic numbers whose denominators are bounded; their height is controlled by the size of the lattice points, not only by the real number itself.)

**Lemma 8.9 (growth under (NP), for every slope; new).** Let (NP) hold, and let lambda > 0 be any real number. There are C_2, C_3 with the following property. Let sigma be a value of calS of positive probability, i a kept stage with j := m_* - i > R_*, and r >= C_2 (1 + log(1/eta)) an integer with l := ceil( C_3 r ) <= j. Then (8.29) holds for i, r, l.

*Proof.* Let C_3 >= 5, so l >= 5r and i + l <= m_*. Suppose that (8.29) fails, and take z, z', u, v, P, P' as above.

*First case: beta has a second expanding place v_1.* It is a place of K_beta = Q(beta) different from the given real place, and ||beta||_{v_1} > 1. We claim that

  (8.37)  || pi_1(P_{i+l}) ||_{v_1} <= C_8' ,

with a constant that does not depend on r, l, i. If v_1 is a finite place, ||pi_1(**k**)||_{v_1} <= ||D_1^{-1}||_{v_1} for every **k** in Z^{r_1} by Lemma 3.2 (d). If v_1 is archimedean, it belongs to an embedding sigma_1 of K_beta into C, sigma_1 != id, and ||x||_{v_1} is a fixed positive power of |sigma_1(x)|. By Lemma 3.2 (d) and (c), sigma_1(pi_1(P_{i+l})) = pi_1^{sigma_1}(P_{i+l}), and pi_1^{sigma_1}(phi_1(x)) = 0 for every real x. So by (8.33) for iota = i + l,

  |sigma_1(pi_1(P_{i+l}))| = | pi_1^{sigma_1}( P_{i+l} - phi_1(A^l u) ) | <= (4/3) C_pi .

This proves (8.37). By (8.32), pi_1(P_{iota_0}) = A^{-l'} pi_1(P_{i+l}), so

  log ||pi_1(P_{iota_0})||_{v_1} <= log C_8' - l' log ||A||_{v_1} ,   log ||A||_{v_1} = L log ||beta||_{v_1} > 0 .

But pi_1(P_{iota_0}) is a nonzero element of K_beta of height at most C_5 r by (8.35). So (H1) gives log ||pi_1(P_{iota_0})||_{v_1} >= -C_5 r. Therefore l' log||A||_{v_1} <= C_5 r + log C_8', and l = l' + 5r - 1 <= C_9 r with a constant C_9 that does not depend on C_3. For C_3 > C_9 this is a contradiction.

*Second case: gamma has a second expanding place v_2.* The same argument applies to P', pi_2 and v_2: ||pi_2(P'_{i+l})||_{v_2} <= C as in (8.37), with (8.33) for the clock of gamma if v_2 is archimedean; by (8.32) and (8.34), pi_2(P'_{iota_0}) = B^{-m} pi_2(P'_{i+l}) with m = kappa_{i+l} - kappa_{iota_0} >= l' theta - 1; and log||pi_2(P'_{iota_0})||_{v_2} >= -C_5 r by (8.35) and (H1). So (l' theta - 1) log||B||_{v_2} <= C_5 r + C, again a contradiction if C_3 is large. Hence (Det) and (8.29) hold. QED

*Remarks.* (1) The proof uses one base only, no bound for linear forms in logarithms and no property of lambda. What is used: a nonzero algebraic number of height O(r) cannot be smaller than e^{-O(r)} at any place, while the states of the two realisations stay bounded at the place v_1, so that equal corrections during l' stages make their difference at iota_0 as small as ||A||_{v_1}^{-l'}. (2) For a base of type (Pow) this is the argument of [H2, Lemma 8.10] (Liouville's inequality for the ratio of two coordinates of one clock). (3) If beta and gamma are Pisot or Salem numbers (or integers), every place other than the given one contracts or is neutral, and the argument gives nothing.

### 8.7 Kept stages are close to the cut; end of the proof (from [H, Lemma 7.10 and the end of Section 7])

**Lemma 8.10 (from [H, Lemma 7.10] under (Alg) and [H2, Lemma 8.11] under (NP)).** For large W_* and for every value sigma of calS of positive probability, every kept stage i satisfies m_* - i <= R_* .

*Proof.* Suppose that i is kept and j = m_* - i > R_*. Put Lambda = C_3 log(2 h_i) if (Alg) holds, and Lambda = C_3 if (Alg) fails and (NP) holds; C_2, C_3 are the constants of Lemma 8.8, respectively Lemma 8.9. Define r_0 = ceil( C_2 (1 + 40 log K) ), and for k >= 0

  l_k = ceil( Lambda r_k ),  r_{k+1} = l_k + 1 .

As log(1/eta) = 40 log K, all r_k are >= C_2 (1 + log(1/eta)). Let k_1 be the number of indices k >= 0 with l_k <= sqrt(j); as l_k increases, these are k = 0, ..., k_1 - 1. For these k Lemma 8.8 or 8.9 applies with r = r_k, l = l_k. Put

  Mass_k = (a + V)( [i - r_k, i + r_k] intersected with [1, m_*] ) .

*Growth.* The intervals [i - r_k, i + r_k] and [i + 5r_k, i + l_k] are disjoint and contained in [i - r_{k+1}, i + r_{k+1}]. By (8.28) with q = r_k, Mass_k <= (1 + DD) a([i - r_k, i + r_k]). So (8.29) gives for k < k_1

  Mass_{k+1} >= Mass_k + V([i + 5r_k, i + l_k]) >= Mass_k + (1/2) a([i - r_k, i + r_k]) >= ( 1 + 1/(2 + 2DD) ) Mass_k .

By Lemma 8.7, Mass_0 >= a_i >= K^{-40}/DD. By (8.28) with q = r_{k_1} and (8.21), Mass_{k_1} <= (1 + DD) a(all) <= (1 + DD) C K W y^2. Since log K <= 2y^4, DD <= C y^7 and log W = y, we get

  (8.38)  k_1 log( 1 + 1/(2 + 2DD) ) <= log( (1 + DD) DD C K^{41} W y^2 ) <= C y^4 .

*The number of steps.* We have r_{k+1} <= Lambda r_k + 2 <= (Lambda + 2) r_k and l_k <= (Lambda + 2) r_k, so l_k <= (Lambda + 2)^{k+1} r_0. Hence l_k <= sqrt(j) as long as (k+1) log(Lambda + 2) <= log(sqrt(j)/r_0), and therefore

  k_1 >= log( sqrt(j)/r_0 ) / log(Lambda + 2) - 1 .

Here log j >= log R_* >= y^{14} and r_0 <= C y^4, so log(sqrt(j)/r_0) >= (1/4) log j for large W_*.

If Lambda = C_3, this gives k_1 >= c log j - 1 >= c y^{14}. Let Lambda = C_3 log(2h_i). Since n - i = T + C_8 + j, we have h_i = d + T + C_8 + j <= (2+d)(2+T)(2+C_8)(2+j), so by (8.2)

  log(2 h_i) <= sqrt(W) + C y^{15} + C + log(2+j) <= C e^{y/2} log(2+j),  log(Lambda + 2) <= y/2 + log log(2+j) + C <= y + log log(2+j) .

If log log(2+j) <= y, then k_1 >= (log j)/(8y) - 1 >= c y^{13}. If log log(2+j) > y, then k_1 >= (log j)/(8 log log(2+j)) - 1 >= c (log j)/(log log j) - 1, and since x/log x increases for x >= e and log j >= y^{14}, k_1 >= c y^{14}/log y - 1 >= c y^{13}. So k_1 >= c y^{13} in all cases.

*Contradiction.* As DD <= C y^7, log(1 + 1/(2 + 2DD)) >= c y^{-7}, and the left side of (8.38) is at least c y^6. This contradicts (8.38) for large W_*. QED

**End of the proof of Proposition 8.2.** The words (**n**_0^{(k)}, ..., **n**_{n_1}^{(k)}), k = 1, ..., K, are independent and have the law of (**n**_0(X), ..., **n**_{n_1}(X)). The summary calS contains all **n**_0^{(k)}. For m_* < i <= n_1 define a_i(sigma) by the same formula as for working stages. By the chain rule,

  K H( **n**_0(X), ..., **n**_{n_1}(X) ) <= H(calS) + E_S[ sum_{1 <= i <= m_*} a_i ] + E_S[ sum_{m_* < i <= n_1} a_i ] .

- By the first claim of Lemma 8.4 and Lemma 8.5, H(calS) <= H(S) + C K <= K c((0, n_1]) + o(K W).
- The C_8 stages i in (m_*, n_1] contribute at most C_8 K r' log(2MM + 1) <= C K, because by (8.10) the states at i are functions of the states at i - 1 and of the corrections at i.
- The working stages that are not kept contribute o(K W) by Lemma 8.7.
- The kept stages lie in [m_* - R_*, m_*] by Lemma 8.10. Since a_i <= V_i, Lemma 8.6 (a) and (8.13) bound their contribution by C K log(2K) sum_{i = m_* - R_*, i >= 1}^{m_*} p_i <= C K log(2K) sum_{i = n_1 - 2R_* - 1}^{n_1} mu_i <= C K y^4 exp(-y^{14}) = o(K); here we used that m_* - R_* - 1 = n_1 - C_8 - R_* - 1 >= n_1 - 2R_* - 1 for large W_*.

Divide by K: this is (8.15) for the number rho fixed after Lemma 8.6. As was shown after (8.15), this contradicts w(s_*) > W_* if W_* is large. The size of W_* depends only on the allowed constants, not on N. So w(s_*) <= W_* and P_{0,n,s_*} <= W_* + g(0) for all n <= N and all N >= 1. This proves Proposition 8.2. QED

*Remark (the exponents of y; from [H]).* T_0 = exp(y^{15}) makes Gamma(2T_0) = exp(O(y^{1/2})) negligible against W = e^y and dominates R_* = exp(y^{14}) in (8.13). log K of order y^4 makes sum_f min(K p_f^2, 1/K) and K^{-1} W small. The records give eps_* = y^{-3} and DD = O(y^7). The growth lemma then has at least c y^{13} steps, each with a logarithmic gain of at least c y^{-7}, against a total range C y^4.

## 9. The initial estimate

Here only the irrationality of theta and the condition s_beta + s_gamma > 1 are used; lambda > 0 is an arbitrary real number.

**Proposition 9.1 (from [H, Proposition 8.1]; new: no labels, separation of the values by beta, gamma > 2).** There is L_0 >= 2 max(r_1, r_2) + 1, depending only on beta and gamma, such that for every L >= L_0 there is a function varpi(n) -> 0 (n -> infinity) with sup_{d >= 0} P_{d,n,0} <= n varpi(n) for all n >= 1.

**Notation.** V_i(u) = calV_i(phi_i(u)) = exp(-psi_{i,0}(u)) for real u, i = 1, 2; R(z) = prod_{j>=1} V_1(A^{-j} z) and R'(z) = prod_{k>=1} V_2(B^{-k} z) for real z. By Lemma 6.2, 0 <= psi_{i,0}(u) <= C_V ||phi_i(u)||_T^2 <= C u^2, so the products converge locally uniformly to continuous, even, positive functions with values in (0,1]. Let N_beta = floor(4/g_beta) + 1, N_gamma = floor(4/g_gamma) + 1 (g_beta, g_gamma as in Lemma 6.1), and

  rho_1 = min(1, A^{-2} + N_beta 2^{-(L-2r_1)}),  rho_2 = min(1, B^{-2} + N_gamma 2^{-(L-2r_2)}).

(These numbers rho_i have nothing to do with rho_* of Lemma 3.3.)

**Lemma 9.2 (one list; from [H, Lemma 8.2]).** For every K >= 1 there is C_K such that for all r >= 1

  int_{|x| <= K r} R(x) dx <= C_K r rho_1^{floor(log_A r)},  int_{|x| <= K r} R'(x) dx <= C_K r rho_2^{floor(log_B r)}.

*Proof.* Let T_1, T_2, ... be independent random variables with the same law: T_j = 0 with probability A^{-2}, and T_j = val_1(w) - val_1(w') with probability 1 - A^{-2}, where w, w' are independent and uniform on W_1. By the definition of calV_1 and Lemma 3.2 (a), V_1(u) = E e(u T_j). Hence R(x) = E e(x Y_*) with Y_* = sum_{j>=1} A^{-j} T_j; here |T_j| <= A/2 by Lemma 6.1, so the series converges, and |sum_{i>j} A^{j-i} T_i| <= (A/2)/(A-1) <= 1 for every j.

Let v be real and let m >= 0 be an integer. We claim

  (9.1)  Pr( |Y_* - v| <= A^{-m} ) <= rho_1^m .

If |Y_* - v| <= A^{-m} and 1 <= j <= m, then |A^{-1} T_1 + ... + A^{-j} T_j - v| <= A^{-m} + A^{-j} <= 2 A^{-j}. So T_j lies in the interval of length 4 with centre A^j v - sum_{i<j} A^{j-i} T_i, which is determined by v and T_1, ..., T_{j-1}. Given T_1, ..., T_{j-1}, the probability of this is at most A^{-2} + N_beta 2^{-(L-2r_1)}: the first term is the probability of the choice T_j = 0; for the other choice condition also on w'; then val_1(w) lies in a fixed interval of length 4, which contains at most 4/g_beta + 1 of the values val_1(w) by Lemma 6.1, and each value has probability 2^{-(L-2r_1)}. Multiplying the conditional probabilities for j = 1, ..., m we get (9.1).

Next, 1_{|x| <= Kr} <= e exp(-x^2/(Kr)^2) and int e(xY) exp(-x^2/u^2) dx = u sqrt(pi) exp(-pi^2 u^2 Y^2). Since R >= 0,

  int_{|x| <= Kr} R <= e sqrt(pi) K r E exp(-pi^2 K^2 r^2 Y_*^2) <= e sqrt(pi) K r sum_{i in Z} exp(-pi^2 min(i^2, (i+1)^2)) Pr( r Y_* in [i, i+1) ).

If r Y_* is in [i, i+1), then |Y_* - (i + 1/2)/r| <= 1/(2r) <= A^{-m} for m = floor(log_A r). So by (9.1) each probability is at most rho_1^m, and the sum over i converges. The proof for R' is the same with B, gamma, r_2. QED

**Choice of L_0.** Since A = beta^L > 2^L, we have A^{-2} <= 2^{-(L-2r_1)} and rho_1 <= (N_beta + 1) 2^{-(L-2r_1)}; similarly for rho_2. Therefore

  log(1/rho_1)/log A >= s_beta - (2 r_1 log 2 + log(N_beta + 1))/(L log beta),  log(1/rho_2)/log B >= s_gamma - (2 r_2 log 2 + log(N_gamma + 1))/(L log gamma).

So the number e_L := log(1/rho_1)/log A + log(1/rho_2)/log B - 1 is at least s_beta + s_gamma - 1 - C(beta, gamma)/L. We choose L_0 >= 2 max(r_1, r_2) + 1 such that e_L > 0 for all L >= L_0; by the two inequalities one can take for L_0 the least integer L >= 2 max(r_1, r_2) + 1 with

  (9.3)  L (s_beta + s_gamma - 1) > (2 r_1 log 2 + log(N_beta + 1))/log beta + (2 r_2 log 2 + log(N_gamma + 1))/log gamma .

 *This is the only place in the whole proof where s_beta + s_gamma > 1 is used.* From now on L >= L_0 is fixed.

**Lemma 9.3 (average over the slopes; from [H, Lemma 8.4]).** For n >= 0 and y in [0,1] put H_n(y) = int_{|z| <= A^n} R(z) R'(lambda B^y z) dz. Then H_n is continuous on [0,1], c <= H_n(y) <= 2A^n with c > 0 independent of n and y, and int_0^1 H_n(y) dy <= C_I with C_I independent of n.

*Proof.* The continuity follows from the continuity of R' and dominated convergence; H_n <= 2A^n is clear. For |z| <= 1 and 0 <= y <= 1, -log( R(z) R'(lambda B^y z) ) <= C sum_{j>=1} A^{-2j} + C sum_{k>=1} (lambda B)^2 B^{-2k} <= C, so H_n(y) >= 2e^{-C}.
Let r >= 1 and r <= |z| <= 2r. We substitute w = lambda B^y |z| and use that R' is even:

  int_0^1 R'(lambda B^y z) dy = (1/log B) int_{lambda|z|}^{lambda B |z|} R'(w) dw/w <= (1/(lambda r log B)) int_{|w| <= K r} R'(w) dw <= C rho_2^{floor(log_B r)}, K = max(1, 2 lambda B),

by Lemma 9.2. Moreover int_{|z| <= 2r} R <= C r rho_1^{floor(log_A r)}. We apply this for r = 2^i, i >= 0, and use R R' <= 1 for |z| <= 1:

  int_0^1 H_n(y) dy <= 2 + C sum_{i>=0} 2^i rho_1^{floor(i log 2/log A)} rho_2^{floor(i log 2/log B)} <= 2 + C (rho_1 rho_2)^{-1} sum_{i>=0} 2^{-i e_L} =: C_I < infinity,

because rho^{floor(t)} <= rho^{-1} rho^t for 0 < rho <= 1 and rho_1^{i log 2/log A} = 2^{-i log(1/rho_1)/log A}. QED

**Lemma 9.4 (rotation; from [H, Lemma 8.5]).** Let U(y) = y + theta mod 1 on [0,1). There is C_R >= 1 with

  H_{n+m}(y) <= C_R H_n(y) H_m(U^n y)  for all n, m >= 0 and y in [0,1).

*Proof.* Let N_y = floor(y + n theta), so U^n y = y + n theta - N_y. Split off the first n factors of R and the first N_y factors of R': R(z) = R_{<=n}(z) R(A^{-n} z) and R'(w) = R'_{<=N_y}(w) R'(B^{-N_y} w). For w = lambda B^y z we have B^{-N_y} w = lambda B^{U^n y} B^{-n theta} z = lambda B^{U^n y} A^{-n} z. So with

  G_1(z) = R_{<=n}(z) R'_{<=N_y}(lambda B^y z),  G_2(u) = R(u) R'(lambda B^{U^n y} u)

we have R(z) R'(lambda B^y z) = G_1(z) G_2(A^{-n} z). For |z| <= A^n the second factor is at least e^{-C} by the proof of Lemma 9.3; hence int_{|z| <= A^n} G_1 <= C H_n(y).

Cover [-A^{n+m}, A^{n+m}] by the intervals J_i = A^n [i - 1/2, i + 1/2], i in Z, |i| <= A^m + 1/2. By Lemma 6.2, G_1 is a finite product of characteristic functions of symmetric random variables; so the argument with the function Delta in the proof of Lemma 6.5 (b) gives int_{J_i} G_1 <= 2 int_{|z| <= A^n} G_1 <= C H_n(y). By Lemma 6.2 the logarithmic derivative of G_2 is bounded by C, as in Lemma 6.5 (a). So G_2(A^{-n} z) <= C int_{i-1/2}^{i+1/2} G_2 for z in J_i. Summing over i,

  H_{n+m}(y) <= C H_n(y) int_{|u| <= A^m + 1} G_2(u) du <= C H_n(y) int_{|u| <= A^m} G_2(u) du = C H_n(y) H_m(U^n y);

in the second step the integrals of G_2 over [A^m, A^m + 1] and [-A^m - 1, -A^m] are compared with the integrals over the same intervals shifted by -1 and by +1, which lie in [-A^m, A^m]. QED

*Proof of Proposition 9.1 (from [H, Section 8.4]; without expectations).* For y in [0,1] put h_n(y) = log(C_R H_n(y)). By Lemma 9.4

  (9.2)  h_{n+m}(y) <= h_n(y) + h_m(U^n y)  (n, m >= 0, 0 <= y < 1).

Fix m >= 1. For n = qm + n' with integers q >= 0 and 0 <= n' < m, (9.2) gives by induction h_n(y) <= sum_{0 <= i < q} h_m(U^{im} y) + h_{n'}(U^{qm} y), and h_{n'} <= log(2 C_R A^m).
By Lemma 9.3 the function h_m is continuous on the closed interval [0,1]. Let eps > 0. There is a continuous function h^+ on the circle R/Z (that is, continuous on [0,1] with h^+(0) = h^+(1)) with h^+ >= h_m on [0,1) and int_0^1 h^+ <= int_0^1 h_m + eps: raise h_m suitably near the points 0 and 1. Since m theta is irrational, Weyl's theorem gives q^{-1} sum_{0 <= i < q} h^+(U^{im} y) -> int_0^1 h^+ as q -> infinity, uniformly in y. Hence

  limsup_{n -> infinity} n^{-1} sup_{0 <= y < 1} h_n(y) <= m^{-1} ( int_0^1 h_m + eps ).

By Jensen's inequality and Lemma 9.3, int_0^1 h_m(y) dy <= log( C_R int_0^1 H_m(y) dy ) <= log(C_R C_I), a bound that does not depend on m. Let eps -> 0 and then m -> infinity: the limsup is <= 0. So there is a function varpi_0(n) >= 0 with varpi_0(n) -> 0 and log H_n(y) <= n varpi_0(n) for all n >= 1 and 0 <= y < 1.

*Comparison with P_{d,n,0}.* Let d >= 0, n >= 1 and y_d = d theta - k(d) in [0,1). Then lambda A^d B^{-k(d)} = lambda B^{y_d}, so lambda A^d B^{-k} = lambda B^{y_d} B^{-(k - k(d))}, and

  F_{d,n,0}(x) = prod_{l=1}^n V_1(A^{-l} x) prod_{k'=1}^{k(d+n)-k(d)} V_2(B^{-k'} lambda B^{y_d} x)

is a partial product of R(x) R'(lambda B^{y_d} x). For |x| <= A^n the missing factors have a bounded total cost: for l > n, psi_{1,0}(A^{-l} x) <= C A^{-2(l-n)}; and for k' > k(d+n) - k(d) >= k(n), |B^{-k'} lambda B^{y_d} x| <= lambda B^{1-k'} A^n <= lambda B^2 B^{k(n) - k'}, because A^n = B^{n theta} <= B^{k(n)+1}; so psi_{2,0} at this point is at most C B^{-2(k' - k(n))}. Hence F_{d,n,0}(x) <= C R(x) R'(lambda B^{y_d} x) for |x| <= A^n.
By Lemma 6.5 (a), F_{d,n,0}(z) is at most e^{C_*} times the integral of F_{d,n,0} over [z-1, z] if z >= 1 and over [z, z+1] if z <= 0. For z in Z_n these intervals lie in [-A^n, A^n] (as A^n >= 1), and each of them occurs at most twice. So

  Z_{d,n,0} <= 2 e^{C_*} int_{|x| <= A^n} F_{d,n,0}(x) dx <= C H_n(y_d) <= C exp(n varpi_0(n)),

with C independent of d and n. Hence sup_{d >= 0} P_{d,n,0} <= n varpi(n) with varpi(n) = varpi_0(n) + C/n. QED

## 10. Proof of Theorem 1

**Step 0: reductions.** Let beta, gamma, lambda be as in Theorem 1. By the reductions in Section 1 we may assume 2 < beta < gamma and lambda > 0. In detail: |nu_{-lambda}^| = |nu_lambda^|, so the statement nu_lambda^ in L^{p_*}(R) is the same for lambda and -lambda; and if nu'_{mu} denotes the law of Y + mu X, then nu_lambda^(xi) = nu'^_{1/lambda}(lambda xi), so nu_lambda^ is in L^{p_*}(R) if and only if nu'^_{1/lambda} is. The number -lambda or 1/lambda is algebraic if lambda is, and the conditions on the bases are symmetric in beta and gamma. By Lemma 8.1 (b), the condition (NP) of Theorem 1 is the condition (NP) of Section 8.0. So (Alg) or (NP) of Section 8.0 holds.

**Step 1: the pressure is bounded (from [H, Section 9]; here without moments).** Fix the block length L := L_0 from Proposition 9.1; it depends only on beta and gamma. With this L all objects of Sections 3-8 are defined.
- By Proposition 9.1 (this is where s_beta + s_gamma > 1 is used), sup_{d>=0} P_{d,n,0} <= n varpi(n) with varpi(n) -> 0. This is the hypothesis (7.7).
- By Proposition 7.2, P_{d,n,s_*/2} <= Gamma(n) = exp(C_6 (log(2+n))^{1/30}) for all d, n >= 0. This is the hypothesis (7.8) of Proposition 8.2.
- By Proposition 8.2 (this is where (Alg) or (NP) is used), M_* := sup_{n>=0} P_{0,n,s_*} < infinity.

**Step 2: nu_lambda^ is in L^{p_*}.** Let p_* = 2 - 2B^{-2} = 2 - 2 gamma^{-2L}; then 3/2 < p_* < 2, because B > 2. Let n >= 0. By Lemma 6.3, |nu_lambda^(xi)|^{p_*} <= F_{0,n,s_*}(xi) for every real xi. By Lemma 6.5 (b) for the interval [-A^n, A^n] of length 2A^n,

  int_{|xi| <= A^n} |nu_lambda^(xi)|^{p_*} d xi <= int_{|xi| <= A^n} F_{0,n,s_*}(xi) d xi <= 2 C_* Z_{0,n,s_*} = 2 C_* exp(P_{0,n,s_*}) <= 2 C_* exp(M_*) .

The right side does not depend on n. Let n -> infinity: int_R |nu_lambda^|^{p_*} <= 2 C_* exp(M_*) < infinity.

**Step 3: the density.** Put g = nu_lambda^. Since |g| <= 1 and p_* < 2, g is in L^{p_*}(R) and in L^2(R). By Plancherel's theorem there is f in L^2(R) with f^ = g almost everywhere. For every Schwartz function phi, int phi^ d nu_lambda = int phi(xi) nu_lambda^(xi) d xi = int phi f^ = int phi^ f. As phi^ runs through all Schwartz functions, nu_lambda = f(x) dx; in particular f >= 0 almost everywhere and int f = 1. By Fourier inversion in L^2, g^(x) = f(-x) for almost all x. So the Hausdorff-Young inequality (Theorem 2.4) for g in L^{p_*}, 1 <= p_* <= 2, gives

  ||f||_{p_*'} = ||g^||_{p_*'} <= ||nu_lambda^||_{p_*} < infinity,  p_*' = p_*/(p_* - 1) > 2 .

Since f is in L^1 and in L^{p_*'}, it is in L^t for every t in [1, p_*']. This proves Theorem 1. Corollary 2 was derived from it in Section 0. QED

*Remarks.* 1. The exponent p_* = 2 - 2 max(beta, gamma)^{-2 L_0} depends only on beta and gamma, not on lambda; the bound for the norm depends on lambda.
2. The slope lambda is an arbitrary real number in Sections 4, 5, 6, 7 and 9. An arithmetic hypothesis is used at one place only, the growth lemma of Section 8 (Section 8.6).
3. The proof uses the condition beta, gamma > 2 at two places: for the separation of the values of the blocks (Lemma 6.1, used in Lemma 9.2) and in the elementary inequalities beta - 1 > 1, A > 2. It uses that beta and gamma are algebraic for the lift (Lemma 3.2), for the heights in Section 4 and in Section 8.

## 11. Examples and what stays open

**11.1 Examples.** In each line d_a + d_b > 1, log b / log a is irrational, and (1/a - 2)(1/b - 2) > 1, so that Newhouse's gap lemma gives nothing. In the last column "every" means: the conclusion of Corollary 2 holds for every real lambda != 0 (condition (NP) of Section 8.0, in particular (Fin) or (Pow)); "algebraic" means: for every real algebraic lambda != 0. In both cases lambda = 1 is included. The numbers are rounded.

| 1/a | 1/b | d_a + d_b | (1/a-2)(1/b-2) | reason for "log b / log a irrational" | lambda |
|---|---|---|---|---|---|
| 5/2 | 5 | 1.1871 | 1.500 | (5/2)^m = 5^n: factor 2 | every (Fin) |
| 5/2 | 7 | 1.1127 | 2.500 | factor 2 | every (Fin) |
| 7/3 | 9 | 1.1335 | 2.333 | factor 7 | every (Fin) |
| (5 + sqrt 3)/2, root of 2x^2 - 10x + 11 | 3 | 1.2020 | 1.366 | norms (11/2)^m = 9^n | every (Fin) |
| 5/2 | 3 + sqrt 5 (Pisot) | 1.1751 | 1.618 | norms (25/4)^m = 4^n | every (Fin) |
| sqrt 10 | 3 | 1.2330 | 1.162 | 10^m = 9^n | every (Pow) |
| 3 * 2^{1/3}, root of x^3 - 54 | 3 | 1.1522 | 1.780 | 54^m = 27^n | every (Pow) |
| 3 + sqrt 2, conjugate 3 - sqrt 2 > 1 | 3 | 1.0977 | 2.414 | norms 7^m = 9^n | every (NP) |
| 2 + sqrt 3 (Pisot) | 3 | 1.1573 | 1.732 | norms 1 = 9^n | algebraic |
| 2 + sqrt 3 (Pisot) | 4 | 1.0263 | 3.464 | norms 1 = 16^n | algebraic |
| 1 + sqrt 2 (Pisot) | 5, 6, ..., 25 | >= 1.0017 | >= 1.242 | norms (-1)^m = q^{2n} | algebraic |
| 2.89005..., root of x^4 - 2x^3 - 2x^2 - 2x + 1 (Salem) | 4 | 1.1531 | 1.780 | norms 1 = 256^n | algebraic |
| 3 | 4, 5, 6 | 1.1309, 1.0616, 1.0178 | 2, 3, 4 | unique factorization | algebraic ([H]) |

*Explanation of the fifth column.* If log b / log a were rational, there would be integers m, n, not both 0, with (1/a)^m = (1/b)^n, and both would be different from 0. Taking norms from a field containing both numbers (or valuations at the named prime) one gets the displayed equation, which is impossible for m, n != 0. In the line with 1 + sqrt 2 the sum d_a + d_b decreases in q, and it is 1.00177... for q = 25 and 0.99918... for q = 26. The polynomial x^4 - 2x^3 - 2x^2 - 2x + 1 = x^2 (t^2 - 2t - 4), t = x + 1/x, has the roots with t = 1 + sqrt 5 (two positive roots, 2.89005... and its inverse) and with t = 1 - sqrt 5 in (-2, 2) (two roots on the unit circle); it is irreducible over Q: 1 and -1 are not roots, and in a factorization into two quadratic factors the one with the root 2.89005... would be x^2 - (1 + sqrt 5) x + 1, because the two roots that are not real belong to the same factor. So its largest root is a Salem number.

**11.2 The hypotheses.** (a) If d_a + d_b < 1, then dim(C_a + lambda C_b) < 1 and there is no density. (b) The irrationality of log b / log a cannot be omitted: for 1/4 < a = b < 1/3 we have 2 d_a > 1, but C_a + C_a is covered by 3^n intervals of length 2a^n, so it is a null set. (c) If 1/a and 1/b are Pisot numbers (integers included) with log b / log a irrational, then mu_a * (mu_b o S_lambda^{-1}) is singular for a dense G_delta set of real numbers lambda (Nazarov, Peres and Shmerkin, Israel J. Math. 187 (2012), Theorem 4.1). So for such pairs the condition that lambda is algebraic cannot simply be dropped; Corollary 2 says that all these lambda are transcendental. For pairs with (NP) there is no such lambda.

**11.3 What stays open.**
1. *Transcendental ratios.* P. Shmerkin (Geom. Funct. Anal. 24 (2014), 946-958, Theorem 1.3) proved that there is a set E in (0,1) of Hausdorff dimension 0 such that the answers to N189 and N190 (a) are yes, for every real scaling lambda != 0, if a or b is not in E. Together with Corollary 2 this leaves exactly the pairs a, b in E with d_a + d_b > 1, log b / log a irrational, for which at least one of a, b is transcendental. (For N190 (a) one may assume in addition (1/a - 2)(1/b - 2) > 1, by the gap lemma.) We do not know any transcendental element of E, so we know no explicit pair for which N189 or N190 (a) is still open. The proof above does not apply to transcendental ratios: the lift (Lemma 3.2) needs a finitely generated group M_L and integer matrices with Q phi(Au) = N phi(u), and Sections 3, 4 and 8.6 need heights.
2. *Transcendental scalings.* If each of 1/a, 1/b is an integer, a Pisot number or a Salem number, Corollary 2 says nothing about transcendental lambda. For two Pisot numbers there are singular cases, see 11.2 (c). If at least one of the two numbers is a Salem number, we do not know whether there are scalings lambda for which mu_a * (mu_b o S_lambda^{-1}) is singular.
3. *Intervals.* Positive measure of C_a + lambda C_b is proved, not the existence of an interval in it.
4. *Constants.* The exponent p_* = 2 - 2 max(beta,gamma)^{-2L_0}, with L_0 from (9.3), is extremely close to 2; for (1/a, 1/b) = (5/2, 5) one finds L_0 = 35 and p_* = 2 - 2 * 5^{-70}. No bound for the norm of the density is given.
5. *Question N190 (b)* (is there lambda != 0 with Leb(C_a + lambda C_b) = 0 if 1/a, 1/b are Pisot numbers?) is not answered. Corollary 2 only adds that such a lambda must be transcendental. (For the pairs with (NP), to which this question does not refer, Leb(C_a + lambda C_b) > 0 for every real lambda != 0.)

**11.4 What is new compared with [H] and [H2].** [H] proves Theorem 1 (with general digit sets and weights) for integers beta, gamma and algebraic lambda. [H2] treats integer bases and real digits; this contains the pairs for which powers of beta and of gamma are integers, for instance (sqrt 10, 3). New here are: arbitrary algebraic bases; the lattice M_L of block values with the relation Q phi(Au) = N phi(u) in the place of integer multiplication; the free digits at both ends of a block (Lemma 3.1); the counting argument of Section 4 over a number field with a place v_* that may be archimedean; and the growth step at a second expanding place (Section 8.6), which removes every condition on lambda. The structure of the proof, in particular the coding lemma, the local bound, the transport with K copies, and the initial estimate, is that of [H].

**11.5 Numerical values (no part of the proof).** I(N) is the integral of |mu_a^(xi) mu_b^(xi)|^2 over 0 <= xi <= N, lambda = 1 (midpoint rule with step 1/8).

| (1/a, 1/b) | N = (1/a)^n | values of I(N) |
|---|---|---|
| (5/2, 5) | n = 12, 13, 14, 15, 16 | 0.3831, 0.4012, 0.4031, 0.4171, 0.4173 |
| (7/3, 9) | n = 13, 14, 15, 16, 17 | 0.3828, 0.3863, 0.3885, 0.3945, 0.4020 |
| (sqrt 10, 3) | n = 8, 9, 10, 11, 12 | 0.4209, 0.4227, 0.4238, 0.4244, 0.4248 |

By Corollary 2 these integrals are bounded. The increments in the first two lines are irregular. In the first line more than half of each of the two large increments (n = 13 and n = 15) comes from 20 unit intervals near multiples of high powers of 5, for instance near 5^7 = 78125, where the readings of both clocks are close to integers for many stages. The computed range is too short to confirm or to contradict the theorem in these two cases.

## 12. Order of the constants
The parameters are fixed in the following order; each item may depend on all earlier ones and on nothing else. (Some letters, for example C_2, C_5, are used in different sections with different meanings; the section is named.)

1. *Data.* After the reductions of Section 1: algebraic numbers 2 < beta < gamma, lambda > 0, theta = log beta/log gamma, the degrees r_1, r_2 and s_beta, s_gamma. The separation constants g_beta, g_gamma (Lemma 6.1) and N_beta, N_gamma (Section 9).
2. *Block length.* L = L_0 from Proposition 9.1; it depends only on beta and gamma. Then A = beta^L, B = gamma^L, F_L, F'_L.
3. *The lift (Section 3).* The groups M_L, M'_L, their bases **e**, **e**', and then Q_i, N_i, pi_i^sigma, C_pi, D_i, **b**_m, C_Phi, calT_i.
4. *Masks and products (Section 6).* calV_i, Psi_{i,t}, C_V, kappa = B^{-2}, p_* = 2 - 2kappa, s_* = 1/4, C_* (Lemma 6.5), C_E (Lemma 6.6).
5. *Arithmetic (Lemma 3.3).* The field K_0, the set S, v_* and rho_*; the constants a_0, a_1, d_0 for the values of H that occur (H = 1 and H = 2) and for the fields K_0 and, under (Alg), K_0(lambda).
6. *Near-coincidences (Sections 4, 5).* a_*, c_1, C_1, H = 1 and c_A = (log A)/2 (Lemma 5.1). Then the constants of Lemmas 4.2-4.4 (C_2, C_10, C_5, C_6, C_4 in Section 4), the sets X_K and the function G of Proposition 4.5 for c_h = c_A. Then C_0, which gives r_n, and C_J, n_1 (Lemma 5.3).
7. *Initial estimate (Section 9).* C_K, C_I, C_R and the function varpi with sup_d P_{d,n,0} <= n varpi(n).
8. *Local bound (Section 7).* delta_0 with C_J delta_0 log(e/delta_0) <= 1/240. First use of Lemma 7.1: tilts 0 and s_*/4, varsigma = 1/2; second use: tilts s_*/4 and s_*/2, varsigma = 1/60. In each use Lemma 5.4 gives n_varsigma and eps_varsigma(n), and Lemma 7.1 gives n_0. The result is C_6 in Gamma(n) = exp(C_6 (log(2+n))^{1/30}).
9. *Transport (Section 8).* Under (NP) a second expanding place is chosen. Then rho_lo, rho_hi, MM, c_0 = 1/(4MM), C_8, and the constants of Section 8.6: first C_2, then C_5, C_4, C_7 (or C_8', C_9), and then C_3. Finally the threshold W_*. *After that* the integer N is given. If w(s_*) > W_*, the contact point gives t, d, n, W and y = log W, and these determine R_* = ceil(exp(y^{14})), T_0 = ceil(exp(y^{15})), eps_* = y^{-3}, then the cut T in [T_0, 2T_0], then K with log K in [y^4, 2y^4], eta = K^{-40}, DD = y^3 log(2K), then the shift rho in [1/3, 2/3]. The value sigma of the summary, the kept stages and the numbers r_k, l_k come last.
10. *Conclusion (Section 10).* M_* = sup_n P_{0,n,s_*} and the bound 2 C_* exp(M_*) for the p_*-th power of the norm of nu_lambda^.

No constant in 1-9 depends on the offset d or the length n of a product, on an element z of Z_n, or on N.

**Symbols that are used in several sections.**

| symbol | meaning | defined in |
|---|---|---|
| L, A = beta^L, B = gamma^L, theta | block length, block bases, theta = log A/log B = log beta/log gamma | Sections 1, 3 |
| k(h) = floor(h theta) | number of digit blocks of Y that correspond to h blocks of X | Section 3 |
| M_L, **e**, phi_i(u) = u **e** | group of block values, its basis, lift of a real number u to R^{r_i} | Section 3 |
| Q_i, N_i | Q_1 phi_1(Au) = N_1 phi_1(u), Q_2 phi_2(Bu) = N_2 phi_2(u) | Lemma 3.2 (b) |
| pi_i, pi_i^sigma, C_pi, D_i | eigencoordinates, their bound, their denominator | Lemma 3.2 (c), (d) |
| calT_i, calV_i, Psi_{i,t}, psi_{i,t} | tilt function, mask, tilted cost on the torus and on R | Sections 3, 6.0 |
| K_0, S, v_*, rho_* | field Q(beta, gamma), set of places, expanding place of A^d B^{-e} | Section 3 |
| **k**_j, **c**_j, P(w,T) | nearest lattice points, corrections, prefix of a real number w | Section 4 |
| lambda_d, x_i(z), y_i(z), delta_i(z), E_z(I) | normalised slope, readings of z at stage i, distance, path energy | Section 5 |
| l_n, r_n, B_a, P, s_a, m | log n, block length in stages, blocks of stages, their number, their ends, energy threshold | Section 5 |
| D(s,U), D_*, J | lists of stages at which two paths of small energy can separate | Definition 5.2, Lemma 5.3 |
| w(z), Pay(w), tildeq_a | code word, paid blocks, decoded lattice points | Lemma 5.4 |
| F_{d,n,t}, E_{d,n}, Z_{d,n,t}, P_{d,n,t} | product of masks at tilt t, its energy, sum over Z_n, pressure | Section 6.0 |
| s_* = 1/4, kappa = B^{-2}, p_* = 2 - 2kappa | largest tilt, exponent of integrability | Section 6.0 |
| W, y = log W, X, **r**_i, **n**_i, **c**_i(z) | pressure at the contact point, random integer, reading vector, state, correction of states | Sections 8.1, 8.2 |

**Where the hypotheses are used.**

| hypothesis | used in |
|---|---|
| beta, gamma algebraic | Lemma 3.2 (lift), Lemma 3.3, Lemma 4.2 (c) (heights), Lemma 4.4, Section 8.6 |
| beta, gamma > 2 | Lemma 6.1, and through it Lemma 9.2 |
| log beta / log gamma irrational | Lemma 3.3 (the place v_*; A^d B^{-e} != 1), Proposition 9.1 (Weyl's theorem) |
| s_beta + s_gamma > 1 | choice of L_0 in Section 9 |
| (Alg) or (NP) | Section 8.6 (Lemma 8.8 or Lemma 8.9) |
