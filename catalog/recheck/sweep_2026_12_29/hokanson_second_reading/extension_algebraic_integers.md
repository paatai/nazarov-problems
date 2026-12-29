Curated by Paata Ivanisvili

# Extension of Hokanson's method to bases that are algebraic integers (Task 3)

**Status.** Proof written by the second automated reader of 29 December 2026, on the basis of the preprint *Sums of missing-digit Cantor sets in independent bases at algebraic ratios* (`shok-ing/maths-2026`, `papers/cantor-two-bases`, commit c0dc6d1b50; called "the preprint" below; numbers of lemmas as in its PDF). Steps marked *verbatim* are proofs of the preprint that apply word for word after the stated substitutions; I checked those proofs (report, Section 2). The new steps are proved in full here. Not checked by anybody else; not a refereed result.

## E.0 Statement

**Theorem E.** Let beta, gamma > 2 be real algebraic integers with log beta / log gamma irrational and

  s_beta + s_gamma > 1,  s_beta = log 2 / log beta,  s_gamma = log 2 / log gamma.

Let X = sum_{j>=1} w_j beta^{-j} and Y = sum_{j>=1} w'_j gamma^{-j} with independent fair bits w_j, w'_j in {0,1}, and let lambda != 0 be a real algebraic number. Then the law nu of X + lambda Y satisfies nu^ in L^{p_*}(R) for some p_* < 2. Hence nu has a density in L^r for every r in [1, p_*/(p_*-1)], in particular in L^2.

**Addendum.** If in addition beta is not an integer but beta^k is an integer for some k >= 2 (or the same holds for gamma), the conclusion holds for every real lambda != 0.

**Corollary E (questions N189, N190 (a)).** Let 0 < a, b < 1/2 such that 1/a and 1/b are algebraic integers, log b / log a is irrational and d_a + d_b > 1. Then for every real algebraic lambda != 0 (in particular lambda = 1) the measure mu_a * (mu_b o S_lambda^{-1}) has a density in L^2, and Leb(C_a + lambda C_b) > 0. Under the condition of the addendum this holds for every real lambda != 0.

*Proof of the corollary.* With the normalization of the sheets, (1-a) sum_{j>=0} w_j a^j = (beta - 1) sum_{j>=1} w_{j-1} beta^{-j} for beta = 1/a. So mu_a is the law of (beta-1) X, mu_b the law of (gamma-1) Y, and nu^lambda_{a,b} is the law of (beta-1)(X + lambda' Y) with lambda' = lambda (gamma-1)/(beta-1), which is algebraic (resp. arbitrary). The measure is carried by C_a + lambda C_b; a probability measure with a density lives on a set of positive measure. Note d_a = s_beta, d_b = s_gamma, and multiplicative independence of beta, gamma is the irrationality of log b / log a. QED

The corollary contains the three integer pairs of the preprint (degree 1), all pairs with a^k = 1/p (Section 4 of the report), and all pairs of reciprocals of Pisot numbers, the case of N190 for which Nazarov, Peres and Shmerkin say "one would need a different method of proof". Examples are in E.11.

## E.1 Conventions and reductions

As in the preprint (Section 6.1): since only |nu^| is used, we may assume lambda > 0; since X + lambda Y = lambda (Y + lambda^{-1} X), we may assume beta < gamma. The digits are uniform, so all words of a block have the same probability: there is **one label**, the "environment" is deterministic, and every expectation over environments in the preprint disappears. Constants C, c depend only on beta, gamma, lambda and the block length L once it is fixed; they may change from line to line.

For a vector x in R^r let ||x||_inf be the maximum norm, ||x||_T = min over k in Z^r of ||x - k||_inf (distance to the lattice), [x] in Z^r the coordinatewise nearest integer vector, and Phi_r(x) = sum_m Phi(x_m). Then 8 ||x||_T^2 <= Phi_r(x) <= 2 pi^2 r ||x||_T^2. For a matrix M, ||M||_inf is the maximal row sum.

## E.2 Lattice lifts

Let beta have degree r_1 and minimal polynomial f_1 (monic, integer coefficients). Put

  phi_1(u) = (u, u beta, ..., u beta^{r_1-1}) in R^{r_1}   (u real).

(L1) If w = sum_m w_m beta^m is in Z[beta] and **w** = (w_m) in Z^{r_1}, then u w = **w** . phi_1(u). So e(u w) is a character of the torus T^{r_1} evaluated at phi_1(u).

(L2) There is N_1 in M_{r_1}(Z) (the companion matrix) with phi_1(beta u) = N_1 phi_1(u). Its eigenvalues are the conjugates sigma(beta), simple, with eigenvectors phi_1^sigma = (sigma(beta)^m)_m. (This is the only place where "algebraic integer" is used, and it is essential; see E.11.)

(L3) Let pi_1^sigma be the coordinate functionals of the basis (phi_1^sigma) of C^{r_1}, and pi_1 = pi_1^{id}. Then pi_1(phi_1(u)) = u, pi_1^sigma(phi_1(u)) = 0 for sigma != id, and pi_1 o N_1 = beta pi_1. For k in Z^{r_1}, pi_1(k) lies in f_1'(beta)^{-1} Z[beta], and sigma(pi_1(k)) = pi_1^sigma(k).

*Proof of (L3).* Let (beta_m^*) be the dual basis of (beta^m) for the trace form of F_1 = Q(beta); by Euler's lemma it lies in f_1'(beta)^{-1} Z[beta]. For c = sum_m k_m beta_m^* we have Tr(c beta^m) = k_m, that is sum_sigma sigma(c) sigma(beta)^m = k_m for all m. So k = sum_sigma sigma(c) phi_1^sigma, and by uniqueness of coordinates pi_1^sigma(k) = sigma(c). The other identities hold on the eigenbasis. QED

(L4) There is C_pi with |pi_1^sigma(x)| <= C_pi ||x||_inf for all x and sigma. Hence: if ||k - phi_1(u)||_inf <= 1 then |u - pi_1(k)| <= C_pi; and for k in Z^{r_1}, h(pi_1(k)) <= log(2 + ||k||_inf) + C, since delta_1 pi_1(k) (delta_1 = f_1'(beta)) is an algebraic integer whose conjugates are at most C ||k||_inf.

The same objects for gamma: r_2, f_2, phi_2, N_2, pi_2, delta_2. For a block length L we use N_1^L and N_2^L, and pi_1 o N_1^L = A pi_1, pi_2 o N_2^L = B pi_2 with A = beta^L, B = gamma^L.

Finally ||phi_1(t)||_inf = |t| beta^{r_1-1} for real t, since beta > 1.

## E.3 Blocks, masks, majorant, products (replaces Lemmas 6.1-6.3; 6.4-6.6 verbatim)

Fix L > max(r_1, r_2), A = beta^L < B = gamma^L, theta = log A / log B = log beta / log gamma in (0,1), k(h) = floor(h theta). In block j of X let w_j be the first L - r_1 digits and xi_{j,m} (0 <= m < r_1) the digit at position jL - m (the *free digits*). Then

  X = sum_{j>=1} A^{-j} ( val(w_j) + sum_{m<r_1} beta^m xi_{j,m} ),  val(w) = sum_{i=1}^{L-r_1} beta^{L-i} w_i in Z[beta].

The 2^{L-r_1} values val(w) are distinct and separated (E.9). Let Q be the uniform law on them, and

  V(u) = A^{-2} + (1 - A^{-2}) |Q^(u)|^2 = calV(phi_1(u)),

where by (L1) calV is an even trigonometric polynomial on T^{r_1} with nonnegative coefficients and A^{-2} <= calV <= 1 = calV(0). For 0 <= t <= 1 put Psi_t = -log calV + t Phi_{r_1} on T^{r_1}, psi_t(u) = Psi_t(phi_1(u)), varphi_t = e^{-psi_t}. The same for Y with B, r_2, calV', Psi', psi', varphi'.

**Lemma E.3.1 (= 6.2).** 0 <= Psi_t <= C_V Phi_{r_1}, all derivatives of order <= 4 of Psi_t are bounded by C_V, and e^{-Psi_t} has nonnegative Fourier coefficients with sum 1. *Proof:* as Lemma 6.2 of the preprint (or Lemma 7.2 of the second text): -log calV is smooth, even, vanishes to second order at 0 and is at most log A^2; e^{-t Phi(theta_m)} has nonnegative coefficients. QED

**Lemma E.3.2 (= 6.3, Fourier majorant).** With kappa = B^{-2}, p_* = 2 - 2 kappa and s = 1/4,

  |nu^(xi)|^{p_*} <= prod_{j>=1} varphi_s(A^{-j} xi) prod_{k>=1} varphi'_s(lambda B^{-k} xi).

*Proof.* nu^(xi) is the product over j of Q^(u_j) prod_{m<r_1} (1 + e(beta^m u_j))/2 with u_j = A^{-j} xi, times the same for Y at lambda B^{-k} xi. As in Lemma 6.3, |Q^|^{2-2kappa} <= kappa + (1-kappa)|Q^|^2 <= V because kappa <= A^{-2}. Next |(1+e(t))/2|^2 = 1 - Phi(t)/2 <= e^{-Phi(t)/2}, so the free digits give at most exp(-(1-kappa) Phi_{r_1}(phi_1(u))/2) <= exp(-Phi_{r_1}(phi_1(u))/4). QED

(The free digits replace Lemma 6.1: they put the tilt on *all* coordinates of phi_1(u), which is needed for the energy bounds below.)

**Products.** F_{d,n,t}(x) = prod_{l=1}^n varphi_t(A^{-l} x) prod_{k(d) < k <= k(d+n)} varphi'_t(lambda A^d B^{-k} x), and

  E_{d,n}(x) = sum_{l=1}^n Phi_{r_1}(phi_1(A^{-l} x)) + sum_{k(d)<k<=k(d+n)} Phi_{r_2}(phi_2(lambda A^d B^{-k} x)),

Z_{d,n,t} = sum over integers |z| <= A^n of F_{d,n,t}(z), P_{d,n,t} = log Z_{d,n,t}. These are numbers (no environment). Convexity in t and the derivative formula hold as in the preprint.

Lemma 6.4 (splitting): verbatim. Lemma 6.5 (comparison): verbatim, with two remarks. In (a) the bound becomes C_V(||phi_1(1)|| sum_l A^{-l} + lambda ||phi_2(1)|| sum_k A^d B^{-k}). In (b), F is the characteristic function of a symmetric random variable because each varphi_t(u) = sum_m c_m e(u m . phi_1(1)) with c_m >= 0 summing to 1 (Lemma E.3.1); and A^n need not be an integer, so the last step uses the unit intervals [z, z+1], |z| <= A^n, plus one more, which only changes C_*.

Lemma 6.6 (path energy): verbatim with the readings of E.6 and ||.||_T^2 <= Phi_r / 8.

## E.4 Arithmetic (replaces Lemma 3.3)

Let KK = Q(beta, gamma, lambda) (a real field, degree D) and K0 = Q(beta, gamma). On K0 use the normalized absolute values ||.||_v (product formula, ||x||_v = |sigma_v x|^{d_v/[K0:Q]} at archimedean v), h(x) = sum_v log^+ ||x||_v, iota the given real place. Let S be the set of archimedean places of K0 together with the places above the primes dividing N(beta delta_1) N(gamma delta_2). Then A, B and delta_1, delta_2 are S-units, and by (L3) pi_1(k), pi_2(k') are S-integers.

**Lemma E.4.** Let H >= 0. (a) There are v_* in S, rho_* > 0 and C such that for all integers d >= 1 and e with |e - theta d| <= H, R = A^d B^{-e} satisfies |log||R||_{v_*} - rho_* d| <= C, |log||R||_v| <= C d for all v, and h(R) >= rho_* d - C. (b) There are a_0, a_1 > 0 and d_0 such that for d >= d_0, positive zeta in KK, r >= 1 and h(zeta) <= r <= a_0 d: |zeta R - 1| >= exp(-a_1 r log(2d)). (c) |R - 1| >= exp(-a_1 log(2d)) for all d >= 1. (These are Lemma 3.3 (b), (c); the preprint writes gamma for zeta, which here is the name of a base.)

*Proof.* (a) Put rho_v = log||A||_v - theta log||B||_v. Then log||R||_v = d rho_v + (theta d - e) log||B||_v, which gives the first two bounds once rho_* = rho_{v_*} > 0 is found. We have rho_v = 0 for v not in S, rho_iota = 0 because log A = theta log B, and sum_v rho_v = 0 by the product formula. If no rho_v were positive, all would vanish, and then l(A) = theta l(B) for the S-logarithmic embedding l(x) = (log||x||_v)_{v in S}. The image of the S-units under l is discrete (Dirichlet-Chevalley-Hasse). But l(A^m B^{-n}) = (m theta - n) l(B) with l(B) != 0 (||B||_iota > 1) and theta irrational, so these points accumulate at 0 without vanishing: a contradiction. Finally h(R) >= log^+ ||R||_{v_*}.
(b), (c): Matveev's bound (it holds for positive real algebraic numbers in a real field) in KK with gamma_1 = A, gamma_2 = B, gamma_3 = zeta and exponents d, -e, 1. The numbers A_1, A_2 = max(D h(.), |log .|, 0.16) are constants, and A_3 = D r is allowed because |log zeta| <= D h(zeta) for zeta in the real field KK. zeta R != 1 for d >= d_0: otherwise rho_* d - C <= h(R) = h(zeta) <= a_0 d, false for a_0 < rho_*/2 and d large. For (c), R != 1 because beta and gamma are multiplicatively independent. QED

In the integer case v_* is the prime l_* of the preprint; for units it is archimedean. Nothing else in Lemma 3.3 used integrality.

## E.5 Near-coincidences of two geometric progressions (replaces Section 4)

Section 4 of the preprint is applied with the block bases A = beta^L, B = gamma^L. Definition 4.1 (witness) is unchanged (u, v real, c_1 <= |u|, |v| <= C_1, |m - theta h| <= H, v/u = alpha A^h B^{-m}), except that the energy is

  E_T(u,v) = sum_{j>=0, j log A <= T} ||phi_1(A^j u)||_T^2 + sum_{j>=0, j log B <= T} ||phi_2(B^j v)||_T^2 .

**Corrections and prefixes.** Write (phi, NN, pi, b) for (phi_1, N_1^L, pi_1, A) or (phi_2, N_2^L, pi_2, B). For real w let k_j = [phi(b^j w)] in Z^r (j >= 0), the *correction* c_j = k_j - NN k_{j-1} in Z^r (j >= 1, time j log b), and the *prefix* P(w,T) = b^{-J} pi(k_J), J = floor(T / log b).

**Lemma E.5.1 (= 4.2).** Let |w| <= C_1.
(a) If c_j != 0 then ||phi(b^{j-1} w)||_T >= 1/(2 ||NN||_inf); moreover ||c_j||_inf <= ||NN||_inf.
(b) The number of corrections with time <= T is at most 4 ||NN||_inf^2 sum_{0 <= j log b <= T} ||phi(b^j w)||_T^2.
(c) |w - P(w,T)| <= C_pi b e^{-T}; P(w,T) lies in b^{-J} delta^{-1} Z[beta] (resp. Z[gamma]), and h(P(w,T)) <= C_h T + C.
(d) P(w,T) = P(w,t) + sum_{t < j log b <= T} b^{-j} pi(c_j) for t <= T.

*Proof.* (a) Write phi(b^{j-1} w) = k_{j-1} + eps with ||eps||_inf <= 1/2. Then phi(b^j w) = NN k_{j-1} + NN eps by (L2). If ||eps||_inf < 1/(2||NN||_inf), then ||NN eps||_inf < 1/2, so [phi(b^j w)] = NN k_{j-1} and c_j = 0. Also ||c_j||_inf <= 1/2 + ||NN||_inf / 2. (b) Charge each correction j to the reading j - 1, as in Lemma 4.2. (c) |b^J w - pi(k_J)| = |pi(phi(b^J w) - k_J)| <= C_pi / 2 by (L3), (L4), and b^{-J} <= b e^{-T}. The membership is (L3). For the height, h(b^{-J}) = J h(b) <= T h(b)/log b, and h(pi(k_J)) <= log(2 + ||k_J||_inf) + C <= T + C by (L4), because ||k_J||_inf <= ||phi(b^J w)||_inf + 1 <= C b^J. (d) By induction k_J = NN^{J-J'} k_{J'} + sum_{J'<j<=J} NN^{J-j} c_j; apply pi and use pi o NN = b pi. QED

**Lemma 4.3 (diameter): verbatim**, with Lemma 3.3 (b) replaced by Lemma E.4 (b) for the field K0 (with H replaced by 2H) and "h(zeta) <= 4t + C" replaced by "h(zeta) <= 4 C_h t + C" for zeta = P_A(u,t) P_B(v',t) / (P_A(u',t) P_B(v,t)) > 0. The upper bound |zeta R - 1| <= C e^{-T} on a time interval (t, T] without corrections follows from E.5.1 (c), (d) as in the preprint, and Lemma E.4 (b) turns it into T <= C t log(2d).

**Lemma E.5.2 (= 4.4, exceptional levels).** The statement of Lemma 4.4 holds with Upsilon_K = C_10 (K+1)^2 / sigma, sigma = min(rho_*, 1/[K0:Q]), C_10 large.

*Proof.* We only list what changes; the structure (S-unit relation, vector without vanishing subsums, profiles, Evertse-Ferretti) is that of the preprint. Let s = d / Upsilon_K.

*Terms.* By E.5.1 (c), (d), the left side of (rays:approx), R P_A(u,d) P_B(v',d) - P_A(u',d) P_B(v,d), has modulus <= C e^{-d} at iota and is the sum of at most N_0 = 2(K+1)^2 nonzero elements of K0: x = R P_A(u,s) P_B(v',s), y = -P_A(u',s) P_B(v,s), and terms that contain a factor b^{-j} pi(c_j) with j log b > s. Every term has the form z = eps pi_1(w_1) pi_2(w_2), where eps is a product of powers of A, B and R (an S-unit) and each w_i in Z^{r_i} is nonzero and is either a k_J with ||k_J||_inf <= C e^{s} or a correction, ||c||_inf <= C.

*(rays:sunit).* By (L3) the factors pi_i(w_i) are S-integers, so z is an S-integer and sum_{v in S} log||z||_v >= 0. As eps is an S-unit, sum_{v in S} log||z||_v = sum_{v in S} log||pi_1(w_1) pi_2(w_2)||_v. At finite v in S, ||pi_i(w_i)||_v <= ||delta_i^{-1}||_v (bounded). At archimedean v, ||pi_i(w_i)||_v <= (C_pi ||w_i||_inf)^{d_v/[K0:Q]} by (L3), (L4), and the exponents d_v/[K0:Q] add up to 1. Hence 0 <= sum_{v in S} log||z||_v <= 2s + C.

*Size at every place.* For v in S, ||R||_v <= e^{Cd} (Lemma E.4 (a)), ||b^{-j}||_v <= e^{Cd} for j <= d, ||pi_i(w_i)||_v <= e^{s+C}. A nonzero S-integer z with ||z||_v <= e^{Cd} for all v in S satisfies ||z||_v >= prod_{v' in S, v' != v} ||z||_{v'}^{-1} >= e^{-C|S|d}. So |log||z||_v| <= C_h d for all terms, all v in S, and all nonzero subsums.

*(rays:padic) at v_*.* ||A^{-J}||_{v_*} >= e^{-Cs} for J <= s/log A, and ||pi_i(k_J)||_{v_*} >= e^{-C|S|(s+1)} by the product formula as above. With Lemma E.4 (a): log||x||_{v_*} >= rho_* d - C_9 s - C and log||y||_{v_*} <= C_9 s + C.

*At iota.* c <= |x|, |y| <= C for s >= t_0, and every other term has modulus <= C e^{-s}, because |b^{-j} pi(c_j)| <= C b^{-j}.

*The rest.* Case 1 (no vanishing subsum contains x) gives a saving >= (d - C)/[K0:Q] at iota (normalized absolute value); Case 2 gives a saving >= rho_* d - 2 C_9 s - C at v_*. In both cases the saving is >= sigma d - 2C_9 s - C. The trick for n = 2 adds <= 2s + C. With the bound (2s+C) for each of at most N_0 + 1 coordinates, the total is <= (N_0+1)(2s+C) + 2 C_9 s + C - sigma d <= -sigma d / 2 for d > C_5 (K+1)^3, if C_10 is large. The profiles, the twisted height over K0 and Theorem 1.2 of Evertse-Ferretti, which is stated for an arbitrary number field with the same m and omega, apply verbatim; the coordinates are S-integers, so prod_{v not in S} max_i ||x_i||_v <= 1, and a vector without vanishing subsums is not in the exceptional space by (1.7). The count of profiles depends on |S|, which is fixed. QED

**Proposition 4.5 (subexponential count): verbatim.** It uses only Lemmas 4.2-4.4 and is uniform in the real number alpha.

## E.6 Paths and the coding lemma (Section 5 with lifted readings)

Readings (scalars, as in the preprint): x_i(z) = A^{i-n} z, y_i(z) = lambda_d B^{-k(n-i)} z, lambda_d = lambda A^d B^{-k(d)}, for z in Z_n = {z in Z : |z| <= A^n}. The *distance* is now

  delta_i(z) = max( ||phi_1(x_i(z))||_T , ||phi_2(y_i(z))||_T ),  E_z(I) = sum_{i in I} delta_i(z)^2 .

Put c_phi = beta^{1-r_1}/6, so that ||phi_1(t)||_inf > 1/6 iff |t| > c_phi.

**Lemma 5.1: verbatim**, with the hypothesis c_phi <= |x_i(z) - x_i(z')| <= 2A and the witness constants c_1 = c_phi min(1,lambda), C_1 = 2 max(1,lambda) A B^2, H = 1. The energy estimate uses ||phi(t - t')||_T <= ||phi(t)||_T + ||phi(t')||_T.

**Definition 5.2 and Lemma 5.3**: verbatim with the hypothesis c_phi <= |x_i(z) - x_i(z')| <= 2A. In (b) the *record* consists of the lattice points [phi_1(u)], [phi_2(v)] and the indices and values of the corrections (E.5.1) with time <= T. By E.5.1 (c), (d) it determines P_A(u,T), P_B(v,T), hence v/u up to C e^{-T}; [phi_1(u)] takes at most C values because |u| <= C_1, and a correction takes at most (2||NN||_inf + 1)^r values. Different stages have different records by Lemma E.4 (c), exactly as in the preprint.

**Lemma 5.4 (coding lemma): verbatim with the following substitutions.** "Integer q" becomes "lattice point q in Z^{r_1}"; "|x_s(z) - q| <= 2/3" becomes "||phi_1(x_s(z)) - q||_inf <= 2/3"; "[x]" becomes "[phi_1(x)]". So C(a,q) = {z' : ||phi_1(x_{s_{a-1}}(z')) - q||_inf <= 2/3}, Pred(a,b,q) = [phi_1(x_{s_a}(z'_*))], and the paid objects are the lattice points [phi_1(x_{s_a}(z))]. Conclusion (i) reads ||q~_a - phi_1(x_{s_a}(z))||_inf <= 2/3, and q~_P = [phi_1(z)], whose first coordinate is z (z is an integer). In the proof of the Claim, ||phi_1(Delta_{s_a})||_inf > 1/6 and ||phi_1(Delta_{s_{a-1}})||_inf <= 4/3 for Delta_i = x_i(z'_*) - x_i(z), that is |Delta_{s_a}| > c_phi and |Delta_{s_{a-1}}| <= 8 c_phi; the first stage i of the block with |Delta_i| > c_phi has c_phi < |Delta_i| <= 8 A c_phi <= 2A. Everything else (automatic blocks, schedule from the right, header, decoding from the left, counting) uses only these inequalities and the energies.

## E.7 The local bound without environment (replaces Lemma 6.7 and Proposition 6.8)

For n >= 3 let l_n = log n, r_n = ceil(C_0 l_n) as in Section 5 of the preprint.

**Lemma E.7.1.** Let 0 <= v < t <= s, varsigma in (0,1), l_n^varsigma <= m_n <= l_n, J_n = exp(C_J m_n log(e l_n / m_n)), and Q_n = 1 + sup_{e >= 0, 1 <= j <= r_n} P_{e,j,v}. If Q_n / m_n -> 0, there are C, n_0 with P_{d,n,t} <= C Q_n (2 + J_n) for all n >= n_0 and d >= 0.

*Proof.* Take the coding lemma (E.6) with m = m_n, the spans I_a, and xi with law proportional to F_{d,n,t} on Z_n, so that P_{d,n,t} = H(xi) - E[-log F_{d,n,t}(xi)]. Let w = w(xi), and q^_a = [phi_1(x_{s_a}(xi))] if a in Pay(w), q^_a = star otherwise. Then xi is a function of (w, q^_1, ..., q^_P), and H(w) <= C + eps E E_xi, eps = eps_varsigma(n) -> 0.

Fix a. Pay(w) and q~_{a-1} are G_a-measurable. On {a in Pay}, (L4) gives |x_{s_{a-1}}(xi) - pi_1(q~_{a-1})| <= C_pi, so x_{s_a}(xi) lies in the interval J_a of length 2 C_pi A^{|B_a|} centred at A^{|B_a|} pi_1(q~_{a-1}). As x runs through a unit interval, the m-th coordinate of phi_1(x) moves by beta^m, so [phi_1(x)] takes at most C_phi' = prod_{m<r_1}(beta^m + 2) values. Cover J_a by unit cells [q, q+1), q in Z, and give each lattice point the weight sum, over the cells in which it occurs as [phi_1(x)], of sup_{[q,q+1]} F_{I_a,v}. By Lemma 6.5 (b) the total weight is at most C_phi' C_* (2C_pi + 2) Z_{I_a,v}, and the weight of q^_a is at least F_{I_a,v}(x_{s_a}(xi)). By Gibbs' inequality

  H(q^_a | G_a) <= E[ 1_{a in Pay} ( -log F_{I_a,v}(x_{s_a}(xi)) + P_{I_a,v} + C ) ].

By splitting (Lemma 6.4), sum_{a in Pay} -log F_{I_a,v}(x_{s_a}(xi)) <= -log F_{d,n,v}(xi). Since P_{I_a,v} <= Q_n and #Pay <= 2 + J_n + 2 E_xi / m_n (Lemma 5.4 (iii)), and -log F_{d,n,v} + log F_{d,n,t} = -(t-v) E_{d,n} <= -(t-v)(E_xi / C_E - 1),

  P_{d,n,t} <= C + (t-v) + (2 + J_n)(Q_n + C) + ( eps + 2(Q_n + C)/m_n - (t-v)/C_E ) E E_xi .

The bracket is negative for n >= n_0. QED

(This is the proof of Lemma 6.7 with the random constant U_{d,n} removed: without environment no union bound over words is needed.)

**Proposition E.7.2 (= 6.8).** If sup_{d >= 0} P_{d,n,0} <= n phi(n) with phi(n) -> 0, then for all d, n >= 0

  P_{d,n,s/2} <= Gamma(n) := exp( C_6 (log(2+n))^{1/30} ).

*Proof.* First use of E.7.1: v = 0, t = s/4, varsigma = 1/2, m_n = delta_0 l_n with C_J delta_0 log(e/delta_0) <= 1/240. Then Q_n <= 1 + max_{j <= r_n} j phi(j) = o(l_n), J_n <= n^{1/240}, and P_{d,n,s/4} <= C n^{1/200} for all d and n >= n_0. Second use: v = s/4, t = s/2, varsigma = 1/60, m_n = l_n^{1/60}. Now Q_n <= C r_n^{1/200} + C = o(m_n), J_n <= exp(C l_n^{1/60} log l_n), so P_{d,n,s/2} <= C Q_n (2 + J_n) <= exp(C (log n)^{1/30}). For n < n_0, P_{d,n,s/2} <= log(2A^{n_0} + 1). QED

Compared with (local) of the preprint, the terms C_6 log(2+d) and H_0 are absent.

## E.8 Transport to all lengths (replaces Section 7)

**Proposition E.8.** If P_{d,n,s/2} <= Gamma(n) for all d, n, then sup_n P_{0,n,s} < infinity.

*Proof.* The proof of Proposition 7.1 of the preprint, with H_0 = 0, with the term C_6 log(2 + h) deleted from (tr:spanbound), and with vector states. In detail, the changes are as follows (the vector version with r' coordinates is also written out in Section 8 of the second text, where however all multipliers are scalars).

*Contact point, restricted law, (tr:support): verbatim.* g(d) = log^2(2+d) is kept, so log(2+d) <= sqrt(W) at the contact point.

*States.* For 0 <= i <= n, h_i = d + n - i, put r_{1,i}(z) = A^{i-n} z, r_{2,i}(z) = lambda A^d B^{-k(h_i)} z and

  **r**_i(z) = ( phi_1(r_{1,i}(z)), phi_2(r_{2,i}(z)) ) in R^{r'},  r' = r_1 + r_2,  D_i(z) = ||**r**_i(z)||_T .

Then **r**_i = M_i **r**_{i-1} with the integer matrix M_i = diag(N_1^L, N_2^{L eps_i}), eps_i = k(h_{i-1}) - k(h_i) in {0,1}. Let MM = max(||N_1^L||_inf, ||N_2^L||_inf) >= 1. Every coordinate of **r**_i(z) is a fixed multiple of r_{1,i}(z), with ratios in [rho_lo, rho_hi], rho_lo = min(1, lambda), rho_hi = max(beta^{r_1-1}, lambda B gamma^{r_2-1}) (because A^h B^{-k(h)} in [1,B)).

*(tr:musum).* The clock-1 block of **r**_i (i < n) is phi_1 of the argument of the clock-1 factor of F_{d,n,t} with index h_i, and ||.||_T^2 <= Phi_{r_1}/8, which is part of E_{d,n}; the same for clock 2, each index serving at most 1/theta + 1 stages, and at most C stages without a product index. So sum_i mu_i <= C(1 + W y^2), mu_i = E D_i(X)^2.

*Rounded states and corrections.* N_i = floor(**r**_i + rho) coordinatewise (rho in [1/3, 2/3]); ||**r**_i - N_i||_inf <= 2/3; the first coordinate of N_n is z. **c**_i = N_i - M_i N_{i-1} in Z^{r'}, ||**c**_i||_inf <= (2/3)(1 + MM), so it takes at most (2MM+3)^{r'} values.

*Lemma 7.3 (quiet) with c_0 = 1/(4(1 + MM)).* If D_{i-1}, D_i < c_0 <= 1/8, then N_{i-1} = [**r**_{i-1}] and N_i = [**r**_i] (as eps + rho is in (0,1) for |eps| < 1/8), and **c**_i = (N_i - **r**_i) - M_i (N_{i-1} - **r**_{i-1}) has sup norm < c_0 + MM c_0 < 1, so **c**_i = 0.

*Lemma 7.5 (span entropy): verbatim* with r' coordinates (they are fixed multiples of **y** = r_{1,i_1}(Z), each of modulus <= rho_hi A^{i - i_1} |**y**|), and with C log(2 + i_1 - i_0) depending on r'. (tr:spanbound) becomes H(N_{i_0+1..i_1} | N_{0..i_0}) <= c((i_0,i_1]) + Gamma(i_1 - i_0) + C log(2 + i_1 - i_0).

*Short paths, cut, suffix, (tr:offsetbound): verbatim* with H_0 = 0; the contradiction is W <= o(W).

*Lemma 7.6 (sum): verbatim*, with the lift of alpha_f x^{(k)} phi_j(1) modulo Z^{r_j} to [-1/2, 1/2]^{r_j} and the fourth order inequality on R^{r_j} (both are written out in Lemma 8.6 of the second text; I checked that proof).

*Conditional records, Lemmas 7.7, 7.8: verbatim* with D_i, r' and c_0 as above. They use only: Lemma 7.3; ||sum_k x_k||_T <= sum_k ||x_k||_T coordinatewise; independence of the copies; the aggregate bound (tr:aggregate), which holds because the coordinates of sum_k **r**_i^{(k)} are fixed multiples of A^{i - n_1} sum_k x^{(k)} and C_8 is chosen with rho_hi A^{-C_8} < c_0/10; and the averaging over rho.

**Lemma E.8.1 (growth, replaces Lemma 7.9).** The statement of Lemma 7.9 holds (with C_2, C_3 depending on beta, gamma, lambda, L).

*Proof.* The reduction to the Claim, and the Claim's setting, are verbatim: two realisations of positive conditional probability agree on the states before I_in = [i-r, i+r], on the boundary reports on I_in and on the corrections on I_fut = [i+5r, i+l], but one copy, with values z, z', has different states at some tau in I_in. Let u = r_{1,i}(z) - r_{1,i}(z') and v = r_{2,i}(z) - r_{2,i}(z'). Then v/u = lambda A^h B^{-k(h)}, h = h_i.

*Upper bound.* The states agree at i_- = max(i-r-1, 0), so the readings differ by at most 4/3 in every coordinate there, in particular |r_{1,i_-}(z) - r_{1,i_-}(z')| <= 4/3. Hence |u| <= (4/3) A^{r+1} and |v| <= (4/3) rho_hi A^{r+1}.

*Lower bound.* At tau some coordinate of the two readings is separated by a point of Z - rho; equal boundary reports force a difference >= eta in that coordinate. Since all coordinates are fixed multiples of r_{1,tau} with ratios in [rho_lo, rho_hi], |r_{1,tau}(z) - r_{1,tau}(z')| >= eta / rho_hi, so |u| >= eta A^{-r} / rho_hi and |v| >= lambda |u|.

*Future corrections.* On I_fut the corrections agree, so N_iota(z) - N_iota(z') = M_iota (N_{iota-1}(z) - N_{iota-1}(z')) for iota in I_fut. Let **P** in Z^{r_1} and **Q** in Z^{r_2} be the clock-1 and clock-2 blocks of N_{iota_0}(z) - N_{iota_0}(z'), iota_0 = i + 5r - 1, and kappa_iota = k(h) - k(h_iota). At stage i + l these blocks are N_1^{L(l-5r+1)} **P** and N_2^{L(kappa_{i+l} - kappa_{iota_0})} **Q**, and they differ from the reading differences phi_1(A^l u) and phi_2(B^{kappa_{i+l}} v) by at most 4/3 in sup norm. Apply pi_1, pi_2 and use pi_j o N_j = (base) pi_j, pi_j o phi_j = id, and (L4):

  |A^{l-5r+1} pi_1(**P**) - A^l u| <= 2 C_pi,  |B^{kappa_{i+l} - kappa_{iota_0}} pi_2(**Q**) - B^{kappa_{i+l}} v| <= 2 C_pi .

Put p = A^{-(5r-1)} pi_1(**P**) and q = B^{-kappa_{iota_0}} pi_2(**Q**). Then |p - u| <= 2 C_pi A^{-l} and |q - v| <= 2 C_pi B^{-kappa_{i+l}} <= 2 C_pi B A^{-l}. By the upper bound, ||**P**||_inf <= ||phi_1(A^{5r-1} u)||_inf + 4/3 <= e^{Cr}, so h(pi_1(**P**)) <= C r by (L4), h(p) <= C r; likewise h(q) <= C r.

From here the proof of Lemma 7.9 is verbatim: for C_2, C_3 large, p and q are nonzero with the signs of u and v, |q| >= |v|/2, and |lambda A^h B^{-k(h)} p/q - 1| <= exp(C_4 r - l log A). With zeta = lambda p / q > 0 in KK, h(zeta) <= h(lambda) + h(p) + h(q) <= C_5 r, Lemma E.4 (b) (d = h, e = k(h), H = 1; r <= l <= sqrt(j) <= sqrt(h), h >= j > R) gives |zeta A^h B^{-k(h)} - 1| >= exp(-a_1 C_5 r log(2h)), a contradiction if C_3 log A > a_1 C_5 + C_4. QED

*Lemma 7.10 (near) and the end of the proof: verbatim* (with r' log(2MM + 3) for the C_8 last stages). QED

## E.9 The initial estimate (replaces Section 8; no labels)

**Proposition E.9.** For every large L, sup_{d >= 0} P_{d,n,0} = o(n) as n -> infinity.

*Separation of values.* Let w != w' in {0,1}^{L-r_1} first differ at position i_0. Since beta > 2,

  |val(w) - val(w')| >= beta^{L-i_0} - sum_{i > i_0} beta^{L-i} >= beta^{L-i_0} (beta-2)/(beta-1) >= g_beta := (beta-2)/(beta-1) > 0 .

So an interval of length 4 contains at most N_beta = floor(4/g_beta) + 1 values. Also |val(w) - val(w')| <= sum_{i <= L - r_1} beta^{L-i} <= A/(beta - 1). This replaces "values lie in aZ" (the only use of integrality in Section 8). The same for gamma.

*Lemma 8.2 (one list): verbatim* for R(x) = prod_{j>=1} V(A^{-j} x), with T_j = 0 with probability A^{-2} and T_j = val(w) - val(w') otherwise, and rho = min(1, A^{-2} + N_beta 2^{-(L - r_1)}). The tail sum_{i > j} A^{j-i} T_i has modulus <= A/((beta-1)(A-1)) < 1 for A large (beta - 1 > 1), so T_j lies in an interval of length < 4 given v and T_1, ..., T_{j-1}; conditionally on v', the value v lies in a set of at most N_beta points, each of Q-mass 2^{-(L-r_1)}. Hence the variable W = sum_j A^{-j} T_j of Lemma 8.2 satisfies Pr(|W - v| <= A^{-m}) <= rho^m, and the Gaussian majorant gives the lemma. The same for R' with rho' = min(1, B^{-2} + N_gamma 2^{-(L-r_2)}).

*Lemma 8.3* is replaced by the direct computation log(1/rho)/log A >= s_beta - (r_1 log 2 + log(N_beta + 1))/(L log beta), and the same for gamma.

*Lemma 8.4 (average over slopes): verbatim* without expectation: int_0^1 H_n(y) dy <= 2 + C sum_{i >= 0} 2^i rho^{floor(i log 2 / log A)} rho'^{floor(i log 2 / log B)} <= C_I, uniformly in n, provided e_L := log(1/rho)/log A + log(1/rho')/log B - 1 > 0. By the previous line, e_L -> s_beta + s_gamma - 1 > 0 as L -> infinity. Fix such an L (this is the only place where s_beta + s_gamma > 1 is used).

*Lemma 8.5 (rotation): verbatim*, now H^{<n>}_m = H_m. So h_n(y) = log(C_R^2 H_n(y)) satisfies h_{n+m}(y) <= h_n(y) + h_m(U^n y), and int_0^1 h_m <= log(C_R^2 C_I) by Jensen. As in the preprint, unique ergodicity of the rotation by theta gives sup_y log H_n(y) = o(n), and Z_{d,n,0} <= C H_n(y_d) with y_d = {d theta} (this comparison is verbatim). QED

## E.10 Conclusion, and the addendum

*Proof of Theorem E.* Proposition E.9 gives the hypothesis of E.7.2, which gives the hypothesis of E.8. So sup_n P_{0,n,s} < infinity. By Lemma E.3.2, |nu^|^{p_*} <= F_{0,n,s} on R for every n (the factors of F_{0,n,s} are among those of the majorant, the others are at most 1), and by Lemma 6.5 (b), int_{|xi| <= A^n} F_{0,n,s} <= 2 C_* Z_{0,n,s}. Hence int_R |nu^|^{p_*} <= 2 C_* exp(sup_n P_{0,n,s}) < infinity with p_* = 2 - 2B^{-2} < 2. As in Section 9 of the preprint (Hausdorff-Young and Hoelder with ||f||_1 = 1), nu has a density in L^{p_*'}, p_*' = p_*/(p_*-1) > 2, hence in every L^r, 1 <= r <= p_*'. QED

*Proof of the addendum.* Let beta^k be an integer, beta not an integer (so r_1 >= 2 and beta is irrational), and take L divisible by k. Then A = beta^L is an integer, multiplication by A on Z[beta] is the scalar A, and N_1^L = A I. In the transport, the first two coordinates of the state vector are r_{1,i} and beta r_{1,i}, and both are multiplied by A at every stage. Replace Lemma E.8.1 by the following variant of Lemma 8.10 of the second text (growth under (Dio)): with u, v the differences of these two coordinates at stage i, v/u = beta; the upper and lower bounds give |u|, |v| <= C A^{r+1} and >= c eta A^{-r}; with agreeing corrections on I_fut, the integers P, Q (differences of these two coordinates of the states at iota_0) satisfy |A^{l-5r+1} P - A^l u| <= 4/3 and |A^{l-5r+1} Q - A^l v| <= 4/3, hence |beta P/Q - 1| <= exp(C_4 r - l log A) for C_2, C_3 large, while |P|, |Q| <= e^{Cr}. Liouville's inequality |beta - Q'/P'| >= c_beta |P'|^{-r_1} (beta irrational algebraic of degree r_1) gives |beta P/Q - 1| >= c exp(-C_5 r), a contradiction for l = ceil(C_3 r) with C_3 large. In the proof of Lemma 7.10 of the preprint one takes l_k = ceil(C_3 r_k), which gives at least c y^14 steps (as in Lemma 8.11 of the second text). If the hypothesis holds for gamma instead, the same argument is applied to the first two coordinates of the clock-2 block, which are multiplied by B or by 1 at each stage (N_2^L = B I), as for the clock nu_* in Lemma 8.10 of the second text. Nothing else in the proof uses lambda: Sections E.5-E.7 and E.9 hold for every real lambda > 0 (the subexponential count is uniform in alpha). QED

If beta is a Pisot number of degree >= 2 (no power of it is rational), N_1^L is never a scalar and the variant above is not available: the two coordinates are mixed by N_1^L. This is consistent with Theorem B (i) of the N190 sheet, which gives null sets C_a + lambda C_b for a dense G_delta set of (transcendental) lambda for many Pisot pairs.

## E.11 Which pairs, and what fails beyond algebraic integers

**New pairs for N189 and N190 (a)** (all with d_a + d_b > 1, log b / log a irrational, below the thickness line (1/a - 2)(1/b - 2) > 1, and with a, b in Shmerkin's exceptional set E, so that no published result applies; the line with sqrt 10 is also covered by the second text):

| 1/a | 1/b | d_a + d_b | (1/a-2)(1/b-2) | conclusion |
|---|---|---|---|---|
| 2 + sqrt 3 (Pisot) | 3 | 1.157 | 1.73 | every algebraic lambda |
| 2 + sqrt 3 | 4 | 1.026 | 3.46 | every algebraic lambda |
| (3 + sqrt 13)/2 (Pisot) | 2 + sqrt 5 (Pisot) | 1.060 | 2.91 | every algebraic lambda |
| (5 + sqrt 21)/2 = alpha_2^+ (Pisot) | 3 | 1.073 | 2.79 | every algebraic lambda |
| sqrt 10 | 3 | 1.233 | 1.16 | every real lambda != 0 (addendum) |
| 1 + sqrt 2 (Pisot) | q = 5, ..., 25 | >= 1.0018 | >= 1.24 | every algebraic lambda |

For the pairs of lines 2-4, Theorem B (i) of the N190 sheet applies (they are (4, beta_2), ((3+sqrt 13)/2, 2+sqrt 5) and (3, alpha_2^+) there): the sets C_a + lambda C_b are null for a dense G_delta set of lambda. For line 1, Lambda(2+sqrt 3) + Lambda(3) = 1/2 + 1/2 = 1 and (1/a-2)(1/b-2) > 1, so neither (i) nor (ii) of Theorem B applies directly (Remark (1) there, with Lambda^*, might). Theorem E shows that all these null scalings are transcendental, and that lambda = 1 is not one of them. For 1/a = 1 + sqrt 2 and 5 <= q <= 7 the N190 sheet leaves part (b) open; Theorem E gives positive measure at every algebraic lambda but says nothing about transcendental lambda. All Pisot pairs above are not in the range of the preprint or of the second text (their bases are integers).

**What uses that the bases are integers, and the analogue over number fields.**

| Step of the preprint | use of integrality | analogue |
|---|---|---|
| masks V_l periodic, comparison 6.5 (b), sums 7.6 | digit values val(w) in Z | val(w) in Z[beta], masks on T^r via phi (L1): needs beta algebraic integer |
| corrections k_j - b k_{j-1} in Z (4.2, 5.4, 7.3) | b integer | c_j = k_j - N^L k_{j-1} in Z^r (L2): needs a finitely generated Z-module stable under beta^L |
| prefixes b^{-J} k_J in Q, heights (4.2 (c)) | rational numbers | b^{-J} pi(k_J) in Q(beta), height O(T) (L3), (L4): any algebraic integer |
| prime l_* with rho_* > 0 (3.3 (a), 4.4 case 2) | prime factorisations | a place v_*, possibly archimedean, by the S-unit theorem (E.4): any multiplicatively independent algebraic numbers |
| Evertse-Ferretti over Q (4.4) | S-integers of Q | the same theorem over K0 = Q(beta, gamma); it is stated for every number field |
| Matveev over Q, Q(lambda) (3.3, 7.9) | none really | Matveev over Q(beta, gamma, lambda) |
| values separated (8.2) | values in aZ | strong separation, beta > 2 (E.9) |
| digit gap (6.1) | gcd of digits | free digits at r consecutive places (E.3) |

**First failing step for algebraic a, b with 1/a not an algebraic integer** (for example a = 2/5, or a = 1/beta with beta = (5 + sqrt 3)/2, a root of 2x^2 - 10x + 11): the lift (L2). The method needs a finitely generated Z-submodule M of R, containing the digit values and with beta^L M contained in M, in order that rounded states and corrections (Lemma 4.2, the coding lemma 5.4, Lemma 7.3) are integral vectors with bounded entries. By the standard integrality criterion such an M != 0 exists if and only if beta^L, equivalently beta, is an algebraic integer. Everything that does not involve rounding (Lemma E.4, Evertse-Ferretti, Matveev, the separation of values for beta > 2, the initial estimate) survives. A version with S-adic components (rounding in R x prod_p Q_p, as for the base 5/2) would be a different proof; I do not see it. **For transcendental a or b**, the lift fails as well, and in addition Lemmas 3.3, 4.4 and 7.9 have no substitute.

**Possible weak points of this extension** (where an error would most likely be): the bookkeeping of absolute values over K0 in E.5.2, in particular at an archimedean v_*; the counting of lattice points in E.7.1; the use of non-scalar integer multipliers in the transport (Lemma 7.3 and the records; the second text has only scalar multipliers). I checked each of these twice.

## E.12 A numerical sanity check (no part of the proof)

I(N) = integral over [0, N] of |mu_a^(x) mu_b^(x)|^2 (lambda = 1, midpoint rule, step 0.1), N = (1/a)^n:

| (1/a, 1/b) | n = 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|
| (2 + sqrt 3, 3), Pisot | 0.4364 | 0.4397 | 0.4480 | 0.4577 | 0.4621 |
| (sqrt 10, 3) | 0.4209 | 0.4227 | 0.4238 | 0.4244 | 0.4248 |
| (3, 4), integers (for comparison; N = 3^n) | 0.4552 | 0.4604 | 0.4743 | 0.4958 | 0.5061 |

For (sqrt 10, 3) the increments decay geometrically, as expected from power Fourier decay. For the Pisot pair the increments are irregular, as for the integer pair (3, 4), whose L^2 density is the preprint's theorem; the data neither confirm nor contradict Theorem E.
