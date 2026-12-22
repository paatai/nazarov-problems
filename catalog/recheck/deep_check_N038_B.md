Curated by Paata Ivanisvili

# N038: second deep reading (reader B) of a claimed solution

First version 2026-12-22, 00:15 Pacific time; verdict on file 01:12; additions 01:29 (listed in Section 11, no change of the verdict or of a statement).
Sections 1 to 9 were written before I opened the report of reader A (`deep_check_N038_A.md`); Section 10 compares.

## 1. Table statement and verdict

| item | result |
|---|---|
| Claim | Fav(K_n) ~ C log n / n, C = (18/pi) sum_{j>=0} 8^{-j} (1+16^{-j}/4)^{-3/2} = 4.90166747677412907822..., hence c log n/n <= Fav(K_n) <= B log n/n for all n >= 2 |
| Source | Y. Peng, H. Tang, Z. Zheng, *The exact asymptotic for the Favard length of the four-corner Cantor set*, preprint 2612.01998v2, 14 December 2026, 28 pp. (TeX md5 8816808e7da153c667587179edbcc4d2, PDF md5 1dc620ac1d02d62e36db3531f2af8f50) |
| Verdict | **VALID WITH FIXES.** I read the complete proof line by line, from the end to the beginning. I found no error. One proposition ("Compact slope intervals", stated in Section 4, treated in Section 8) is not proved in the text: it is taken from a machine-checked supplement with a very large finite certificate. By our rules this does not count. I replaced it by a complete proof of my own (Section 4 below) with a small finite computation (1010 slope intervals, about two minutes), verified by two programs that I wrote myself. After this replacement nothing in the proof depends on the supplement |
| Question of the sheet | completely answered: phi(n) = log n / n, exponent p = 1, even the constant |

## 2. Match with the question

Theorem 1.1 (verbatim, with their F_n = (1/pi) int_0^pi |pi_theta K_n| d theta, K_n = C_n x C_n, C_0 = [0,1], C_{n+1} = C_n/4 u (C_n+3)/4):
"In particular F_n ~ C n^{-1} log n, and there are absolute constants 0 < c < B such that c(log n)/n <= F_n <= B(log n)/n for every integer n >= 2."

Question (sheet, verbatim): "Find an explicit function phi with c phi(n) <= Fav(K_n) <= C phi(n) for all n >= 2 (absolute constants 0 < c <= C < infinity). In particular, determine whether Fav(K_n) = n^{-p+o(1)} for some p, and find p." Source sentence: "It is still an open problem to determine its exact rate of decay."

| word of the question | theorem |
|---|---|
| K_n: digits {0,3}, base 4, squares of side 4^{-n} in the unit square | the same sets |
| Fav with factor 1/pi over [0,pi] | the same normalisation (I compared with (1.1) of Nazarov-Peres-Volberg and of Bateman-Volberg) |
| all n >= 2, absolute constants | the same |
| explicit phi | phi(n) = log n / n |
| exponent p | p = 1 |

Nothing of the question stays open. (Not part of the question: explicit values of c and B, a rate of convergence, other Cantor sets.)

## 3. What I checked

Notation of the paper: on 1/2 <= t <= 1 put z = t/(1+t), u = 3z = 1+2p, h = t-1/2, L_n(t) = |C_n + tC_n|, P_n = L_n/(1+t); Z_i = multiplicity on the unit hull, E_i = int Z_i^2, D_i = (E_{i+1}-E_i)/2, phi(x) = (1-|x|)_+.

| part | what I did | result |
|---|---|---|
| Section 2 (three estimates => theorem) | logarithmic summation, order of limits (n -> infinity first, then epsilon, gamma -> 0), L_{m+1}(s) = L_m(4s)/2 = 2s L_m(1/(4s)), folding formula with both weights, angular formula F_n = (4/pi) int_0^1 L_n(s)(1+s^2)^{-3/2} ds, total mass 9/4, atoms (9/2) 8^{-j} at 4^{-j}/2 | correct |
| Section 3 (local law) | tent formula D_i = (1/4) 4^i E phi(4^i[A-(A+B)z]); freezing error 4^{l-m}; the strip count (3/8)^b = (4^{-b})^d, d = log_4(8/3); the frequency sum R min(R,T)^{-d}; exponent c_0 = (3d-2)/2 = 0.0613, c_0/(2+c_0) = 0.0297 > 1/40; localisation with s = [r/2], l = [r/8], c_0/8 > 1/160; the majorant does not depend on the test function, also if the test function depends on t | correct |
| Section 4 (stopping lemma) | constants 7/V, 16V, 256 V E_r, 3V, 6 V E_{r+1}, 300V, V = m/(1024H), mu_t(g_m) <= 301/2048 < 1/4, recursion P_{2m} <= P_m/4 + 7168H/m; comparison (1-24p) phi <= L_u phi <= (1+24p) phi (the difference is at most 6p, and phi >= 1/4 where it does not vanish); moments of D_k/p and p/D_k near t = 1/2 | correct |
| Section 5 (covariance, third moment) | pair formula with the two orders of the middle children, Jacobian s s' p^2/B, B >= 5/3, end point terms O(b^3 2^{-d}); chart for three words: z = z_0 + 4^{-k} q (v_3-v_1)/S, v_2 = (1-alpha)v_1 + alpha v_3 - H/q, factor 1/(16q), linearisation coefficients 1, -(1-alpha), -r; cubic Fourier integral (4^{1/16} 3/4 < 1 and 4^{eta+(1+eta)sigma} 3/4 = 0.856 < 1); all parameters eta = 1/16, sigma = 1/32, eps = 1/4096, N = 160, cut-off 8192 log_4 n: final decay 4^{-29s/8192} <= 4^{-s/512} | correct |
| Section 6 (Laplace functional, support) | block moments, delayed weight, the labelled-word cancellation int gX_0 U = O(n^4 4^{-r/2}), removal of the cut-off at lambda = n^{-4}, backward parameter lambda -> lambda/(1+lp lambda), (L/n) error, flatness of the support (1-8p per step, b = log_4(1/p) steps), transfer inequality with sup r e^{-r} = 1/e, conclusion with A -> infinity, then delta -> 0 | correct |
| Section 7 (exterior slopes) | cubic estimate on {g_infinity <= M}: the recursion B_{j+1} <= B_j + C_M (dT^2 + T^{-eta}) B_m, summable; bins E B >= E_m/4, E B^2 <= 8 int Z_m^3, success probability d_0^2/(512K), P_n <= 16/(d_0 m) + (1-rho)^l P_{n-lm}; choice l = sqrt(log n), order M, d_0, K | correct |
| Section 8.1, 8.2 (transfer estimates, reciprocal summability) | D_j >= 3^{-j} p; survivors by the last visit to [-3/4,3/4]; relative mean square tau^b, tau = 9/16; inverse moments; the criterion (16/9)^{1/4} for the inverse square test | correct |
| Section 8.3 to 8.5 (certificates of the eight rows) | not used: replaced by Section 4 below. I did not verify the witness tables of the supplement | replaced |
| Section 9 (enclosure of C) | own integer and rational arithmetic with 45 terms: C = 4.9016674767741290782267136771931922106705... | correct |

No result of another paper is used as a step of the proof. The quoted theorems (Mattila, Peres-Solomyak, Nazarov-Peres-Volberg, Bateman-Volberg) are background only; I compared the statements of the last two with the sources.

Harmless remarks: (i) in Section 6 one needs r = 2[2000 log_4(n+2)]+... < L = (log n)^2, that is log n > about 2900; the proof is purely asymptotic, so c and B are not effective. (ii) The "growth test" with 7/8 is not needed: the inverse square test alone covers all slopes outside the two windows below, including u -> 1.

## 4. The fix: a proof of the proposition on compact slope intervals

**Proposition.** For 1/2 < c < 1 there are B_c and W_c in L^1([c,1]) with D_k(t) > 0 and E_j(t)/D_k(t) <= B_c(1 + j + W_c(t)) for almost every t in [c,1] and all 0 <= j <= k.

It is enough to prove this on finitely many intervals J that cover [c,1]. By the telescoping argument of the paper, (8.4) there (checked), it follows on J from

(4.1) sum_{i>=1} int_J E_i (1/D_i - 1/D_{i-1})_+ dt < infinity.

### 4.1 Notation

d = (i,j) in {-1,0,1}^2, s_d(z) = 3(iz + j(1-z)), kappa(0) = 1/2, kappa(+-1) = 1/4, nu_1(i,j) = kappa(i)kappa(j). x_0 = 3-6z, x_l = 4x_{l-1} + s_{d_l}(z). Then D_n = 4^{n-1} E phi(x_n) for independent digits d_l with law nu_1. For weights nu >= 0 on the nine digits put (L_nu f)(x) = 4 sum_d nu(d) f(4x+s_d), tau(nu) = 4 sum_d nu(d)^2; tau(nu_1) = 9/16. For weights c on digit strings of length b let f^c_{b,z}(x) = 4^b sum_pi c(pi) phi(x_b), start x_0 = x; f_b is the case of the law nu_1. T_n = max(1,D_0,...,D_n)/D_n. As functions of z the points x_l move with speed between 4*4^l and 8*4^l.

### 4.2 Two tools

**(A) Inverse square test ((8.2) to (8.4) of the paper, checked).** If int_{-1+e}^{1-e} f_{b,z}^{-2} dx <= C_e rho^b for all b, uniformly for the slopes of J, and rho < (16/9)^{1/4} = 1.15470..., then (4.1) holds on J.

**(B) Mean square lemma.** Let c be weights on strings of length k_1 with 0 <= c(pi) <= prod_{l<=k_1} lambda_l(d_l), followed by independent digits with laws lambda_l, l > k_1; all lambda_l are symmetric probability laws. Let b >= k_1, H_z = f_{b+1,z} - f_{b,z} for these weights and T = 4^b. Then, with integration over x in R and z in [1/3,1/2],

(4.2) ||H||^2 + T^{-2} ||d_z H||^2 <= C prod_{l<=b} tau(lambda_l).

*Proof.* In x the Fourier transform of H_z is c^(alpha,beta) prod_{k_1<l<=b} P_l(4^{-l}(alpha,beta)) [phi^(xi/4T) P_{b+1}(4^{-b-1}(alpha,beta)) - phi^(xi/T)] with (alpha,beta) = (3z xi, 3(1-z)xi), d alpha d beta = 9|xi| d xi dz, P_l(alpha,beta) = sum lambda_l(i,j)e(i alpha + j beta), c^ = sum c(pi) e(sum 4^{-l}(i_l alpha + j_l beta)). The bracket is at most C min((|xi|/T)^2,(T/|xi|)^2), because phi^ is a squared sinc and the last digit has mean zero. On |xi| ~ R = 4^K, K <= b, keep the first K digits. A string of K entries in {-1,0,1} is determined by its base 4 sum. Hence over a full period the mean of the squared modulus is the sum of the squares of the weights, at most prod_{l<=K} tau(lambda_l)/4. (If K < k_1, bound the integral over the ball by a kernel with nonnegative transform; then c may be replaced by the larger product weights.) So the band contributes at most C R prod_{l<=K}(tau(lambda_l)/4) min((R/T)^4,(T/R)^4), and the sum over R is dominated by R ~ T, since 4/9 <= tau <= 4 > 4^{-4}. For R > T use b digits and the factor (T/R)^4. A z-derivative costs a factor O(R); its coefficients c(pi)N(pi), |N| <= 2/3, are differences of two nonnegative weights of the same kind. QED

For lagged pairs (case B below) the proof is the same: the strings of the i-entries and of the j-entries determine the string of pairs, so the sum of the squares of the weights is again a product over the pairs, up to a constant factor for the two unpaired entries.

Numerical control of (4.2): averages over 1500 slopes for b <= 6 give the factors 0.563 for nu_1, 0.458 for the law nu_0 below, 0.46 for its lagged version.

### 4.3 The window lemma

The inverse square test fails near t = 3/4 (growth 1.197) and near t = 1 (growth 1.40), because there words overlap exactly. There I change the digit law on a block.

*Credit.* Auxiliary digit laws near both slopes, with equal mass 1/4 on the four residue classes, and the shift by one place near t = 3/4 are ideas of the preprint (Section 8.4), which passes from the auxiliary law to nu_1 through a chain of 192 laws, with tables for each step. What is different here: one law on one block, a cut-off of the likelihood ratio, one tilted moment, and the plain mean square decay after the block.

*Case A (window at t = 1).* nu_0(1,1) = nu_0(-1,-1) = 1/8, nu_0 = 1/8 if exactly one entry is zero, nu_0(1,-1) = nu_0(-1,1) = nu_0(0,0) = 1/12, for the digits d_l = (i_l,j_l).
*Case B (window at t = 3/4).* The same with the roles of (1,1) and (1,-1) exchanged, for the lagged pairs e_l = (i_l, j_{l+1}). With U = 3/(1+4t), V = 3-U, Lambda = 1+U and y_l = Lambda x_l + U j_{l+1} one has y_l = 4y_{l-1} + V i_l + U j_{l+1} and Lambda x_l = 4y_{l-1} + V i_l (this is the reindexing of the paper, checked: Lambda u = V, Lambda(3-u) = 4U). Averaging over i_l gives E phi(x_l) ~ E phi(y_{l-1}).

In both cases tau_0 = tau(nu_0) = 4(6/64 + 3/144) = 11/24. The law is chosen so that at t = 1 (at t = 3/4) the four residue classes of the integer digits have mass 1/4 each; the corresponding measure is absolutely continuous with bounded density.

Fix Q > 0, q > 0, r = Q/q >= 1 and nu_h = nu_0^{1+q} nu_1^{-q} (not normalised). Here q = 1, so nu_h = nu_0^2/nu_1.

**Lemma W.** Let J be a compact interval of slopes in (1/2,1]. Suppose that for all slopes of J and all b >= 0
(a) int_{-1+e}^{1-e} f_{b,z}^{-Q} dx <= C_e rho^b,
(b) L_{nu_0}^b phi >= c theta^b phi and L_{nu_0}^b 1 <= C theta_+^b on [-1,1] (theta <= 1 <= theta_+),
(c) int_{-1}^1 (L_{nu_h}^b 1)^r dx <= C sigma^b, sigma >= 1, and 4 nu_h(1,1) <= 1.
(Here 1 is the function that equals 1 on [-1,1] and 0 outside.)
In case B, (b) and (c) refer to the recursion for y. Put k = 1/(log(1/tau_0) - 2 log(theta_+/theta)) > 0 and
M = [1 + k (log rho + log sigma + (Q+r) log(1/theta))]/Q.
If M < 1, then int_J T_n^q' dt <= C(n+1)^C for every q' < 1/M, and (4.1) holds on J.

*Proof.* All constants depend on J only; "poly" is a power of n + w + 1. Bins at depth m are z-intervals of length c4^{-m}. Fix w >= 1 and k_0 = [k w] + 1.

*Step 0 (known from Section 8.1 of the paper).* On a bin I of depth m the numbers D_l, l <= m, are constant up to factors. The prefixes w' of length m that are active (|x_m| < 1) somewhere in I have total probability <= C4^{-m}D_m. The prefixes that stay in [-1+e,1-e] on I carry at least half of the mass of D_m. Let p_{w'} be their normalised weights.

*Step 1 (runs of length k' <= k_0 after a base j >= k_0).* For a string pi let r(pi) = prod nu_0(d_l)/nu_1(d_l), and let Lam > 0. Since nu_1(pi) >= nu_0(pi)1{r(pi) <= Lam}/Lam and 1{r > Lam} <= (r/Lam)^q,

f_{k',z}(x) >= Lam^{-1} f^<=(x), f^<=(x) >= L_{nu_0}^{k'} phi(x) - Lam^{-q} L_{nu_h}^{k'} phi(x),

where f^<= is formed with the weights nu_0(pi)1{r(pi) <= Lam}. For |x| <= 1-e the first term is >= c' theta^{k'}. So f^<=(x) >= c' theta^{k'}/2 unless x lies in the bad set {L_{nu_h}^{k'} phi >= (c'/2) Lam^q theta^{k'}}. Let x = x_j^{w'}(z), z in I. Changing the variable for each w' and using (c), the measure of those z in I for which the bad prefixes have p-weight > 1/2 is at most

C|I| poly (Lam^q theta^{k'})^{-r} sigma^{k'}.

(The slope may be frozen at the centre z_I: |x_l(z)-x_l(z_I)| <= 2c 4^{l-j}; after the last time with |x_l(z_I)| <= 1 all digits are extreme, and 4 nu_h(1,1) <= 1; so L_{nu_h,z}^{k'} phi <= C sum_{l<=k'} L_{nu_h,z_I}^l 1.) Take Lam = e^a theta^{k_0}. Outside a set of measure C|I| poly e^{-Qa} (sigma theta^{-(Q+r)})^{k_0} we get, for all k' <= k_0,

(4.3) D_{j+k'} >= Lam^{-1}(4^j/4) sum over the interior prefixes of f^<= >= c e^{-a} D_j.

In case B the prefix is w' together with the second entry of d_{j+1}; choose for this entry the sign opposite to x_j. As Lambda - U = 1, then y_j = +-(1 - Lambda(1-|x_j|)) lies between -U and 1 - Lambda(1-|x_j|) (up to the sign), so y_j is an interior point; the rest is the same in the variable y.

*Step 2 (all later times).* Let c(pi) = nu_0(pi)1{r(pi) <= Lam} on the block of the k_0 positions after j, nu_1 before and after the block, and let D~_n be the corresponding rate, n >= j+k_0. Then D_n >= Lam^{-1} D~_n, and by Step 1 D~_{j+k_0} >= c_3 theta^{k_0} D_j outside the exceptional set. (In case B start one step later, so that all later digits have the law nu_1.) I claim: outside a further set of measure poly*e^{-w},

(4.4) D~_n >= (c_3/2) theta^{k_0} D_j for all n >= j+k_0.

Let eta_n = c_4 (1+n-j-k_0)^{-2} with small c_4, and let M' = max(j,[(n+1)/2]) be the base depth; the last b = n-M' <= M' digits are treated with (4.2) on bins of depth M'. By Cauchy-Schwarz over the active prefixes, a change of variable for each prefix, and int_I sup_z |H_z|^2 <= C(||H||^2 + 4^{-2M'}||d_z H||^2) summed over the bins:

- j+k_0 <= n <= 2j (M' = j): int_J |D~_{n+1}-D~_n|^2/D_j^2 dt <= C tau_0^{k_0} (9/16)^{n-j-k_0}.
- 2j < n < 2(j+k_0) (M' inside the block): the weight of the suffix is nu_0(pi'')1{r(pi'') <= Lam/r(pi')}; r takes only poly many values. The active prefixes have mass <= C poly theta_+^{k_0} D_j 4^{-M'} by (b). So the same integral is <= poly theta_+^{2k_0} tau_0^{j+k_0-M'} (9/16)^{n-j-k_0} <= poly theta_+^{2k_0} tau_0^{k_0}, because (9/16)^2 < tau_0 and j >= k_0.
- n >= 2(j+k_0): with Y = D~_{M'} + theta_+^{k_0} D_j (this is comparable on bins and bounds the active mass, by the last visit to [-3/4,3/4]), int_J |D~_{n+1}-D~_n|^2/Y^2 dt <= poly (9/16)^{n/2} and (9/16)^{n/2} <= (9/16)^{2k_0} < tau_0^{k_0}.

By Chebyshev, |D~_{n+1}-D~_n| <= eta_n theta^{k_0} D_j (first two ranges), <= eta_n (theta/theta_+)^{k_0} Y (third range) for all n, outside a set of measure poly (theta_+/theta)^{2k_0} tau_0^{k_0} <= poly e^{-w} by the choice of k. In the third range the bound is <= eta_n(D~_{M'} + theta^{k_0}D_j). Since sum eta_n is small, induction gives (4.4). (Details, because D~_{M'} may be much larger than theta^{k_0} D_j: suppose that D~_i >= (c_3/2) theta^{k_0} D_j and D~_m <= 2 D~_i for all j+k_0 <= m <= i <= n. Then every increment up to n is at most C eta_i D~_i with C = 2+4/c_3, so D~_{n+1} >= D~_m prod_i (1 - C eta_i) >= D~_m/2 for every m with j+k_0 <= m <= n, if c_4 is small enough; with m = j+k_0 this is again the first hypothesis.) Together: D_n >= c e^{-a} D_j for all n >= j outside a set which has measure <= poly e^{-Qa}(sigma theta^{-(Q+r)})^{k_0} |I| in each bin I of depth j, plus a set of total measure poly e^{-w}.

*Step 3 (maxima).* By (a) and the bin argument, int_J T_{k_0}^Q dt <= poly rho^{k_0} (halving, as for inverse squares). For n >= k_0 =: j,
T_n = max(T_j D_j/D_n, max_{j<i<=n} D_i/D_n). Split T_j into layers e^l <= T_j < e^{l+1}; a layer is a union of bins and has measure <= poly e^{-Ql} rho^{k_0}. If T_n > C e^{Mw}, then either some layer l has a loss a = Mw - l - O(1) after j, or a loss Mw - O(1) occurs after some base i > j. Hence

|{T_n > C e^{Mw}}| <= poly [e^{-QMw} rho^{k_0} (sigma theta^{-(Q+r)})^{k_0} + e^{-w}] <= poly e^{-w}

by the definition of M. For n < k_0 use only the Q-th moment. Integration over w gives int_J T_n^q' <= C(n+1)^C for q' < 1/M. As 1/M > 1, (4.1) follows as (8.6) implies (8.4) in the paper (checked): with X = |D_n-D_{n-1}|/D_{[(n+1)/2]}, E_n|1/D_n-1/D_{n-1}| <= (2n+3) T min(1,XT), T = T_n+T_{n-1}, and int_J X^2 <= C(9/16)^{n/2}. QED

### 4.4 The finite computation

*Tests.* (I) Let g be even, piecewise linear, comparable with phi, R = g/L_{nu_1} g, and (Ta)(y) = sum_d nu_1(d)(a R^{Q+1})((y-s_d)/4). If T^n a <= K a for a positive step function a, then int f_b^{-Q} <= C K^{b/n} (Jensen and y = 4x+s_d, as for (8.5) of the paper). (II) Let g >= const > 0, S = L_{nu_h} g/g, (Ta)(y) = sum_d nu_h(d)(a S^{r-1})((y-s_d)/4). If T^n a <= K a, then (c) holds with sigma = K^{1/n}. (III) theta and theta_+ come from L^n psi >= K_- psi and L^n psi_+ <= K_+ psi_+ for explicit step functions (psi linear in the last cell). For g I take 2 to 5 iterates of phi (or of 1) at the centre of the slope interval, for a an iterate of 1 (at most the 50th).

*Rigour.* Slopes are treated on whole intervals of u (or U). All abscissae are dyadic rationals, exact in double precision; suprema and infima are taken over complete cells and complete slope intervals; all sums, products and quotients are computed with directed rounding. For |x| >= 3/4 only the shift -3 is active and the quotient of two affine functions is compared at the end points, so nothing is lost at |x| = 1. A second program in another language, written separately (safety factors 1 +- 10^{-12} per step instead of rounding modes, so that compiler effects are excluded), confirms every interval.

| slopes u | slopes t | method | intervals | result |
|---|---|---|---|---|
| [1, 1.283203125] | [1/2, 0.74744] | inverse squares, needed rho < 1.15470 | 265 | rho <= 1.1537 |
| [1.283203125, 1.2880859375] | [0.74744, 0.75242], contains 3/4 | Lemma W, case B, Q = r = 3, q = 1 | 20 | M <= 0.8653 |
| [1.2880859375, 1.49609375] | [0.75242, 0.99481] | inverse squares | 690 | rho <= 1.1540 |
| [1.49609375, 1.5] | [0.99481, 1] | Lemma W, case A, Q = r = 4, q = 1 | 35 | M <= 0.9845 |

(Largest values in the last window: log rho 0.987, log sigma 1.239, |log theta| 0.0047, log theta_+ 0.0045; here log(1/tau_0) = 0.7802.) The second program gives 1.1536, 0.8653, 1.1540, 0.9844. The four ranges cover 1 <= u <= 3/2 without gap. This proves the proposition.

Files (own code and output): `catalog/recheck/code_N038_B/`: `cert.h`, `gh.h`, `inverse_square.cpp`, `window.cpp` (first program), `verify2.py` (second program), `inverse_square_intervals.txt`, `window_intervals.txt` (output of the first program), `verify2_inverse_square.txt`, `verify2_window_1.txt`, `verify2_window_2.txt` (output of the second program), `constant.py`, `constant.txt`; `run_all.sh` reproduces all of them. Compile with `g++ -O2 -march=native -frounding-math`; run `./inverse_square 1 1.283203125 8 1.154 3 18 1 2`, `./inverse_square 1.2880859375 1.49609375 9 1.154 3 18 1 2`, `./window 2 1.283203125 1.2880859375 12 15 3 1`, `./window 1 1.49609375 1.5 13 17 1 1`.

*Plausibility check by floating point* (all active difference words, 4000 slopes per range): the mean of T_n over [0.9948,1] is 1.778, 1.798, 1.805, 1.808 for n = 8, 10, 12, 14; over [0.747,0.753] it is 3.690, 3.706, 3.711, 3.711; the mean of E_n/D_n grows like 2n + const, as the proposition says.

## 5. The special points of the task

1. *Uniformity in the direction and near the exceptional directions.* Near t = 1/2 everything is done on shells I_a = [1/2+a,1/2+2a] with n^{-1+gamma} <= a <= n^{-gamma}, with errors uniform in a. Outside this window only upper bounds are used: L_n <= 2 below 1/n, and n int_{I_a} L_n <= H(1 + a log n) with H independent of gamma. The two end pieces contribute O(gamma) of the total mass. This is correct, and it is the reason why the constant is exactly (9/4)(length of the logarithmic window).
2. *Limit n -> infinity and sum over the directions s_j = 4^{-j}/2.* Scaling is exact: the j-th term is 8^{-j} times an integral of L_{n-j} or L_{n-j-1} over [1/2,1]. For j <= n/2 the normalised term is <= C8^{-j} by int_{1/2}^1 L_m <= C log(m+2)/(m+1); for j > n/2 use L <= 2. Dominated convergence applies.
3. *Dependence on the finite certificate.* Only the statement (n/log n) int_c^1 L_n -> 0 uses it, and only qualitatively (uniform integrability). The constant C does not depend on it. The constants c, B in the two-sided bound are not effective, for this and for other reasons.
4. *Lower bound of Bateman and Volberg.* c log n/n: the same order, no contradiction. The paper does not use it.
5. *Own numerics.* See Section 6.

## 6. Own numerics

Exact sorting of the intervals (double precision, stratified quadrature in t):

| n | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| Fav(K_n) | 0.92790 | 0.84359 | 0.77866 | 0.72606 | 0.68221 | 0.64493 | 0.61272 | 0.58451 | 0.55952 |
| n Fav(K_n)/log n | 2.677 | 2.304 | 2.247 | 2.256 | 2.285 | 2.320 | 2.357 | 2.394 | 2.430 |

The slope of n Fav(K_n) against log n is 2.3, 2.5, 2.7, 2.9, 3.0, 3.2 between consecutive n from 4 to 10; the claim is that it tends to 4.90. This range of n is too small to see the limit. Therefore I tested the leading term for large n: Monte Carlo with exact big integers for I(n) = n int_{1/2}^1 L_n dt, which should grow like (9/4) log n:

| n | 10 | 30 | 100 | 300 | 1000 |
|---|---|---|---|---|---|
| I(n) | 3.893 (quadrature) | 6.50(3) | 9.68(6) | 12.58(8) | 15.4(3) |

The slope between n = 300 and n = 1000 is 2.3 +- 0.2. On shells the quantity n p P_n follows np/(1+np) closely (n = 1000: 0.33, 0.47, 0.62, 0.77 at np = 0.49, 0.91, 1.70, 3.15; about 0.9 to 0.95 at np = 5 to 40). This supports n p P_n -> 1 and the coefficient 9/4.

## 7. The weakest points and why they hold

1. *The proposition on compact slope intervals.* In the paper it rests on the supplement. Near t = 1 inverse moments together with the plain mean square decay do not suffice (I tried this first). My replacement works because on a block of k_0 digits one may pass to a law whose measure is a tile-like absolutely continuous one: the mass stays bounded below, the mean square decays like (11/24)^{k_0}, and the price is controlled by one tilted moment. The margin is 1.5 % at t = 1 (M <= 0.985) and 13 % at t = 3/4; the inequalities are strict and checked twice.
2. *Third moment estimate (Section 5).* A long chain of parameters. I recomputed each exponent; the net decay 4^{-29s/8192} against the needed 4^{-s/512} leaves a factor of almost 2 in the exponent, and at the cut-off the total error is n^{-12}.
3. *Delayed weight (Section 6).* The cancellation of int gX_0 U holds for labelled words only, not for single intervals. The authors say this themselves with an example (-1/96), which I recomputed. The error r/L -> 0 is only logarithmic, but it is enough.
4. *Passage from the Laplace functional to the length of the support.* The needed flatness of the support, | |S_j n J| - P_j|J| | <= C p log(1/p) P_j, is uniform in j and gives n p P_l * p log(1/p) -> 0 in the window.
5. *Exterior slopes.* The bound n P_n = O(log n) on [c,1] is not enough; one needs o(log n). The cubic estimate holds only on sets G_M of slopes, but uniform integrability allows to drop a set of small measure. The order of the choices (M, then d_0, then K) is correct.

## 8. Provenance and reception

Preprint server, version 2 of 14 December 2026 (listed as the current version; versions 1 and 3 are not accessible; no erratum, withdrawal or comment). Three named human authors. Automated assistance disclosed by the authors (derivations, finite certificates, formalisation, drafting); they state that all parts have been checked and understood by a human. The authors also state that a clean build of the formal supplement has not been verified. Not refereed. I found no published objection and no published independent check (search of 22 December 2026). An independent preprint of the same month (arXiv:2612.32861) proves the weaker upper bound (log n)^A/n.

## 9. Proposed text for the sheet

> **Literature status:** SOLVED (preprint \cite{PTZ26}, not refereed; the complete proof was read independently twice by this project). Answer: phi(n) = log n / n. More precisely, Fav(K_n) ~ C log n / n with C = (18/pi) sum_{j>=0} 8^{-j}(1+16^{-j}/4)^{-3/2} = 4.9016..., so the lower bound of Bateman and Volberg \cite{BV10} is sharp; in particular p = 1.
> The mass comes from the directions with slope near 4^{-j}/2, where the projection of K_n is close to an interval: on the slopes t = 1/2 + h one has n h |C_n + tC_n| -> 9/4 in mean over logarithmic windows of h. Slopes away from these directions contribute o(log n / n).
> One proposition of the preprint (reciprocal energy estimate for slopes in [c,1], c > 1/2) relies there on a large machine-checked certificate. This project replaced it by an independent proof with a short finite computation, verified by two own programs (`catalog/recheck/deep_check_N038_B.md`, Section 4).
> What stays open: nothing of the stated problem. The constants for finite n are not effective.

Bibliography:
- [PTZ26] Y. Peng, H. Tang, Z. Zheng, *The exact asymptotic for the Favard length of the four-corner Cantor set*, preprint 2612.01998v2 (14 December 2026), https://hexagonmath.org/2612.01998v2; not refereed; automated assistance disclosed by the authors.
- [BV10] M. Bateman, A. Volberg, *An estimate from below for the Buffon needle probability of the four-corner Cantor set*, Math. Res. Lett. 17 (2010), no. 5, 959-967.

(The status SOLVED needs two readers. Both conditions are met since 02:31 PT: reader A finds the whole theorem valid with the same fix, and he checked the proof in Section 4 line by line; see Section 10.)

## 10. Comparison with reader A

At 01:11 PT, after Sections 1 to 9 were on file, I opened `deep_check_N038_A.md`; it was still the first version (23:56 PT, no verdict). At 01:24 PT I read its version 2, which its author wrote before opening this report.

- *Agreement.* Sections 2 to 7, 8.1 to 8.3 and 9 of the preprint: VALID in both reports, every formula re-derived, no repair needed. Both reports find that the proposition on compact slope intervals (Proposition 4.2) is not proved by the text, and that it is the only such place.
- *Difference in wording only.* Reader A calls this a gap of the text, to be closed by an own argument; I closed it (Section 4) and therefore write "valid with fixes".
- *Independent confirmation of a part of Section 4.4.* Reader A has a certificate of his own, in exact integer arithmetic, for the inverse square test with rate 2309/2000: it holds for u in [1.0104, 1.2855] and in [1.2859, 1.4990] (777 parameter cells), and for u <= 1.0104 the growth test is trivial. This contains my two ranges of ordinary slopes (above 1.0104), and it shows that the two windows could be made smaller.
- *Final version of reader A (02:31 PT).* He checked Section 4 of this report line by line: VALID. A program of his own, in exact integer arithmetic and written from the text of Lemma W before he opened my code, confirms the four ranges (580 cells; M <= 0.9278 near t = 3/4 and M <= 0.9977 near t = 1 with his coarser meshes; the true values at the two slopes are 0.811 and 0.943). Both readers: the whole theorem is VALID WITH FIXES, and the only fix is this proposition.
- *Clarifications from his report (his Section 4.2; no statement changes).* (1) In (4.2), for a band inside the block and for the z-derivative, compare with a kernel that is >= 1 on the band and has a nonnegative Fourier transform, then use the product weights. (2) In case B the weight of the suffix also depends on the entry i_{M'} (three values). (3) In case B only the extreme pair keeps the path inside once |y| > 1 - U/4, not 3/4; since U >= 3/5 it is enough to take the constant c of the bins small. (4) In Step 3 the layers with l > Mw are covered by |{T_{k_0} >= e^{Mw}}| <= poly e^{-QMw} rho^{k_0} <= poly e^{-w}. All four are correct.
- *Difference of opinion.* I called c and B "not effective"; he sees no non-constructive step and calls them only "not computed". I agree with him: every step has explicit constants in principle. This does not affect the answer.

## 11. Changes after the verdict was on file (01:12 PT)

01:29 PT: credit to Section 8.4 of the preprint in 4.3; meaning of the function 1 in (c); details of the induction for (4.4); list of files in 4.4; in Section 6 the value for n = 10 is from a quadrature and was wrongly labelled "exact"; Section 10 updated. No statement, constant or verdict was changed.

03:18 PT: Section 10 completed with the final report of reader A; the closing remark of Section 9 updated. The record of N038 and N040 was applied at 02:38 PT.
