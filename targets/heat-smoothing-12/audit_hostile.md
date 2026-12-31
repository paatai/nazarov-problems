Curated by Paata Ivanisvili

# N213, hostile audit of THEOREM_T7_equivalence.md, THEOREM_T8_product_spaces.md, THEOREM_Z8.md

Started: 31 December 2026, 01:03 PT. Frozen files read (folder n213_t8_audit_version): T7 md5 b0e47133e855d4eb9cf8af15d8b78270, T8 md5 fefb50f5806b604b7ac9f7232c6144a2, Z8 md5 167961f4cea5525e8e8591adf644763c, MAIN_T.md md5 86851ff91f27cdcac3eca4fe96e1155a. Rules: briefs/CHECK_BRIEF.md, briefs/OWN_VM_RULES.md. No other report on these targets was read. Also read: the statement section of the sheet N213 and the papers named in Section 7. Disclosure: on 30 December I wrote the blind reconstruction of the texts P4, P4b, which contains my own proof of an inequality of the same type as MAIN_T.md, Section 4(a); so for Section 2 I am not a reader without previous knowledge. T7, T8 and Z8 were new to me.

## Verdicts

| claim | verdict | main reason |
|---|---|---|
| T7(a) cube => every product space, same constant | VALID | Section 1 |
| T7(b) => Poisson space, same constant | VALID (one definition to be made precise, issue 1) | Section 1 |
| T7(c), (d) groups with c_0/4; converse directions with the constants of the text | VALID | Section 1 |
| T8(a) rate e^{-d(t-t_p)} | VALID | Section 3; sector proved in Section 6, A |
| T8(b) rate with logarithms on all product spaces | VALID | Sections 2, 3 |
| T8(b), energy form | VALID WITH FIXES (issue 2) | Section 5 |
| T8(c) Poisson space | VALID | Section 3 |
| Z8 rate c_p d/(1+log d)^2 | VALID WITH FIXES (sources for two quoted facts, one short inequality to be written out; issues 2, 3) | Section 4 |

## 1. T7: line by line

| step | what I checked | result |
|---|---|---|
| (a) Step 1, map pi | {-1,1}^{n(2^m-1)} -> G^n, G = {0,1}^m, is a surjective homomorphism, so it carries uniform to uniform measure; flipping y_{i,B} translates x_i by B; I-E_i = 2^{-m}sum_{B != 0}(I-R_B). So N_cube(g o pi) = 2^{m-1}(Ng) o pi | correct (also computed for m <= 3, n <= 2, complex g: error 1e-15) |
| isometry, T_d | g -> g o pi is an isometry of every L^r, commutes with all functions of g; level l goes to 2^{m-1}l, T_d into T_{2^{m-1}d} (not into T_d), Q scales by 2^{m-1}; the factor cancels in (R_c) because (R_c) is linear in the level | correct; the user of (a) must have the bound for ALL d with the same c (this is why d/log d does not transfer, Corollary 4) |
| (a) Step 2 | dyadic conditional expectation A_m commutes with every E_i, hence with the Efron-Stein projections; A_mf -> f in L^p; N is bounded (norm <= 2n) and f -> \|f\|^{p-2}f is continuous from L^p to L^{p'} | correct |
| (a) Step 3 | f is measurable for countably generated sub-sigma-algebras of the factors; coding by {0,1}^N gives standard spaces; the maps phi_i exist; composition commutes with E_i | correct |
| (b) density | T_d in L^p is the common kernel of finitely many continuous functionals (Charlier polynomials of degree < d are in L^{p'}); a dense subspace meets such a kernel in a dense subset | correct |
| (b) f_n -> f | symmetrization of prod omega_{a,i} is a polynomial in the counts of the same degree, so g(x^{(n)}) is in T_d iff E g (x^{(n)})^beta = 0 for \|beta\| < d; {x : \|x\| < d} is unisolvent for polynomials of degree < d, so the correction h_n on this set exists and tends to 0 | correct |
| (b) limit | rates (n-x)mu/n and x(1-mu/n); given x the law at time t is Bin(x, e^{-t}+(1-e^{-t})mu/n)*Bin(n-x,(1-e^{-t})mu/n) -> Bin(x,e^{-t})*Poisson(mu(1-e^{-t})); f_n uniformly bounded, laws converge in total variation | correct |
| (b) general intensity | functions of the counts are P_t-invariant, P_t is symmetric, so the conditional expectation commutes with P_t and with the chaos projections; martingale convergence along refining partitions that generate the sigma-algebra | correct |
| (c) | Lemma 2 (modulus 1-(1-r^2)sin^2 a; Chebyshev growth 3^D; -0.32+(log 3)/4 = -0.0453 < -1/25); chi(F) = const prod(cos a_h - i y sin a_h); L >= Md/2; error C_f M e^{-Md/50} | correct, constant c_0/4 |
| (d) | Von Neumann bits: E(number of indices read) = 1/(eps(1-eps)); block i contributes C Re bb'; Poisson: E xNx = 2 log 2 | correct |

Remark on the wording "with the same constant": cube <=> all product spaces and cube => Poisson hold with the same constant c_0. The converse from ONE space loses a factor: c_0 >= eps(1-eps)c from the powers of one Omega, c_0 >= c/(2 log 2) from Poisson space. T7 states this correctly; a summary should not say "equivalent with the same constant" for the Poisson direction.

## 2. MAIN_T.md, Section 4(a) (used by T8)

Question of the task: is D'(s) <= D(s)/(Lambda s) proved for ALL s > 0 and ALL p > 2? **Yes.** I recomputed every step; nothing restricts s, n or p.

| step | what I checked | result |
|---|---|---|
| Lemma 1(i) | N\|u\|^2-2<u,Nu> = -(1/2)sum\|u_j-u\|^2, Theta' = N Theta, f' = -Nf | correct |
| Lemma 1(ii) | h = (1/2)sum(Theta+Theta_i)v_i; the four values of <v_i,v_j> on a face add up to \|w_ij\|^2; Theta Theta_ij = Theta_i Theta_j, so all pairs i != j cancel; diagonal: Theta_i/Theta in {q,1/q}, (1-q)^2/(2q) = 2/(e^{2t}-1) = a_t | correct |
| Lemma 2(i) | Cauchy-Schwarz with weight Theta; r'' >= (r')^2/r+a_rho r' | correct |
| Lemma 2(ii) | the terms linear in e with factor L: from 4E Theta'Ru', 2E Theta(u')^2, 2E Theta R u'' one gets -4L E eR(N Theta R-Theta NR-N(Theta R)) = -4L E eR h_0; square completed to (Lh_0-2Theta eR)^2/Theta; Q_1, Q_2 <= 0 allow max(alpha, L a_rho) | correct |
| Lemma 3 | identity on a face with the factor 1/16 (20,000 random faces, error 1e-13); weighted arithmetic-geometric mean inequality term by term; i = j is the face (A,B,B,A) | correct |
| Prop. 4 | coefficients q-2kappa = 1-kappa, q kappa-kappa^2 = kappa; variance term dropped; D >= qE_m e because E_m xi >= 0 | correct; needs 1 < q <= 2, which is the choice p = 2^kq |
| 4(a), algebra of times | L_1-1 = lambda_1, L_{j+1} = L_j+lambda_{j+1}, so R^j_{s+a} = P_{L_ja}r^j_a; goodness constants L_{j-1}a_{lambda_js} <= L_{j-1}/(lambda_js) = 1/(Lambda s), since a_t <= 1/t for every t > 0 | correct for all s > 0 |
| 4(b) | contraction on L^2, L^4, ..., L^{2q}; Jensen; Phi(0) = \|\|f\|\|_p^p by continuity | correct |

Direct test of the inequality on product spaces (without the dyadic step): 6,000 random cases with 2- and 3-point factors, p from 2.2 to 16, and an adversarial search (4 minutes of hill climbing, also with probabilities down to 10^{-3}): the largest value of D'(s)Lambda s/D(s) was 0.05 (claim: <= 1).

## 3. T8

| step | what I checked | result |
|---|---|---|
| (a) sector | tan theta_p = 2 sqrt(p-1)/(p-2) is the known angle of L^p-contractivity of symmetric Markov semigroups; own short proof in Section 6, A (also for Hilbert space values), so the numerical check in the text is not needed | correct |
| (a) disc | 0 < \|w\| <= e^{-t_p}: w = e^{-z}, Re z >= t_p, \|Im z\| <= pi, \|Im z\|/Re z <= pi/t_p = tan theta_p | correct |
| (a) zero at 0 | S is a polynomial (n finite) with S(w) = O(w^{ceil d}); \|S\| <= (\|w\|e^{t_p})^{ceil d} <= (\|w\|e^{t_p})^d | correct for real d too |
| (b) Step 1, scaling | Phi_cube(s) = Phi(2^{m-1}s), D_cube(s) = 2^{m-1}D(2^{m-1}s); both sides of the inequality get the factor 2^{2(m-1)} | correct, invariant; the constant does not see m |
| (b) lower bound for the integral | log Phi(0)-log Phi(T) >= pd by (a) with T = 1+t_p; D(sigma v/T) >= (sigma/T)^{1/Lambda}D(v) | correct |
| (b) Step 2 | (1) is a norm inequality for bounded operators, stable under A_mf -> f and under measure preserving maps | correct |
| (b) Step 3 | log[(sigma/T)^{-1/Lambda}] <= 1+k+log T; so the exponent is >= dt/(e^{1+k}T^2(2+log(1/t))^k) | correct |
| (b) energy form | the inequality \|\|f-P_tf\|\|_p^p <= C_ptQ(f) is true but not proved in the text; the parenthesis about t = c_p/kappa has the two cases interchanged; the L^p Poincare inequality is used without proof | to be fixed (issue 2); the claim is true |
| (c) | T7, proof of (b), works for every bound \|\|P_tf\|\|_p <= B(d,t)\|\|f\|\|_p that holds for all products of bits | correct |

Attempt to refute: 1,500 product spaces with n <= 5 two-point factors, probabilities down to 10^{-4}, p = 2.2,...,10, numerical maximization of \|\|P_tf\|\|_p/\|\|f\|\|_p on T_d: the true exponent was at least 6.6 times the exponent in (1) and at least 1.06 times d(t-t_p) in (a). No violation.

## 4. Z8

| step | what I checked | result |
|---|---|---|
| fact (a), time 1 | in the source: Mendel-Naor 2014, Lemma 5.4 (p >= 2: \|\|P_tf\|\|_p <= exp(-c_p d min(t,t^2))\|\|f\|\|_p, constant 1 in front). The text gives no source; note that the easy proof by hypercontractivity works only at time 1+(1/2)log(p-1), not at time 1. Own proof in Section 6, B | true; reference to be added (issue 3) |
| fact (b), d = 1 | Heilman-Mossel-Oleszkiewicz 2017; own proof in Section 5, issue 2 | true; reference to be added |
| fact (c) | m+m'-m g'/g-m'g/g' <= m+m'-2(mm')^{1/2}, edge by edge; also if m vanishes somewhere | correct |
| fact (d) | (\|a\|^{p/2}-\|b\|^{p/2})^2 <= (p^2/(4(p-1)))(\|a\|-\|b\|)(\|a\|^{p-1}-\|b\|^{p-1}) <= (p^2/(4(p-1)))Re<a-b,a_p-b_p> | correct, Hilbert space values included |
| E<f_p,(1-P_t)f> <= Ctk | not proved in the text; true with C = p^2/(2(p-1)), see issue 2, (5.1)-(5.2) | true; one line to be added |
| Lemma 1 | expansion at the mean e^{-(T-b)}y; variance 1-e^{-2(T-b)}; product with e^{-2b} is z; R is a polynomial in z with coefficients >= 0, so log R is convex in log z | correct (checked at random points, error 1e-14) |
| choice of T_0, f_1, m | mean value over [t_1/2,t_1]: I(P_{T_0}f) <= 2 log 2/t_1; \|\|f_1\|\|_p >= 1/2 because T_0 <= t_1; J(m) <= Ck | correct |
| one measure m for all scales | (i) is Jensen for the FIXED density m and the contraction of P_{T-b} on L^{p/2}: E m log(R/\|f_1\|^2) <= (2/p)log(E R^{p/2}/E\|f_1\|^p) holds for every pair b < T; (iii) uses J(m) of the same m. No scale-dependent choice is hidden | correct; this is the point that makes p > 4 possible |
| (ii) | the variable x = -log z does not depend on the point y, so the m-average of concave functions of x is concave | correct |
| (iii), (iv) | R(b,T') = P_{T'-T}R(b,T), (c) for g = R > 0; R(b,T_0) >= \|P_{T_0}f\|^2 | correct |
| one step | concavity and l(0,T) >= 0 give l(2b,T) <= q l(b,T); dx/db = 2/(1-e^{-2(T-b)}) is increasing in b; T/(T-2b) <= 1+1/kap iff T >= 2b(1+kap) | correct |
| iteration | r >= 1; T_{j+1} = max(T_0,(1+kap)b_{j+1}) >= (1+kap)2b_j; cost (T_{j+1}-T_j)J <= (1+kap)b_{j+1}J; 2^{r-j}b_{j+1} = 2; T_r = 1+kap > 1 = b_r | correct |
| end | 2^r < 2(1+kap)/T_0 <= C(1+kap)k, r <= C kap, so 2c_1d <= C kap^2 k; k < d gives log(2+k) <= C(1+log d) | correct |

Order of the constants: p; C, c'; c (small, c <= c'); t_1 = c/k; T_0; f_1, m, J; kap = 1+log(2+k); r. Consistent.
Numerical test (about 3,000 random f in T_d, n <= 6, p = 2.2,...,12, random kap): (i)-(iv), the one-step inequality and the iterated bound were never violated.

## 5. Issues and fixes

**No fatal issue was found.**

**Issue 1 (T7, to be made precise; minor).** For unbounded N (Poisson space, convolution semigroups) Q_N(f) is not defined for every f in T_d. *Fix:* add to the definition: "If N is unbounded, (R_c) means ||e^{-tN}f||_p <= e^{-cdt}||f||_p for f in T_d, t >= 0. This is equivalent to Q_N(f) >= cd E|f|^p for f in T_d in the domain of the L^p-generator: the semigroup is analytic on L^p, 1 < p < oo, so P_tf is in the domain for t > 0; integrate over [s,t] and let s -> 0." The proofs of (b), (c), (d) already use this form.

**Issue 2 (T8(b), energy form, to be fixed).** The parenthesis says "assume t = c_p/kappa <= 1, otherwise kappa >= c_p"; the second case is kappa < c_p. Two inequalities are used without proof. *Complete text of the fix.* Let x_p = |x|^{p-2}x, R(x) = |x|^{p/2-1}x, x, y in a Hilbert space, <.,.> real. Then
 (5.1) <x_p-y_p,x-y> <= 2|R(x)-R(y)|^2,   |R(x)-R(y)|^2 <= (p^2/(4(p-1)))<x_p-y_p,x-y>,   |x-y|^p <= 2^{p-1}<x_p-y_p,x-y>.
 Proof: let c = cos of the angle of x, y, G = (|x||y|)^{p/2}, H = |x|^{p-1}|y|+|y|^{p-1}|x|; 2G <= H <= |x|^p+|y|^p. Then <x_p-y_p,x-y> = |x|^p+|y|^p-cH and |R(x)-R(y)|^2 = |x|^p+|y|^p-2cG. First inequality: c >= 0 from H >= 2G; c < 0 from H <= |x|^p+|y|^p. Second: both sides are affine in c, and c = 1, -1 are the known scalar cases. Third: <x_p-y_p,x-y> = (1/2)(|x|^{p-2}+|y|^{p-2})|x-y|^2+(1/2)(|x|^{p-2}-|y|^{p-2})(|x|^2-|y|^2), the last term is >= 0, and |x-y|^{p-2} <= 2^{p-2}(|x|^{p-2}+|y|^{p-2}).
 (5.2) With the reversible pair (x,X) at time t: Re E<f_p,(1-P_t)f> <= E|R(f(x))-R(f(X))|^2 = 2E<R,(1-P_t)R> <= 2tE<R,NR> <= (p^2/(2(p-1))) t Q(f), and ||f-P_tf||_p^p <= E|f(x)-f(X)|^p <= 2^p Re E<f_p,(1-P_t)f> <= C_ptQ(f), C_p = 2^{p-1}p^2/(p-1).
 (5.3) If E f = 0 then Q(f) >= c'_pE|f|^p, c'_p = (p-1)4^{1-p}/p^2, on every product space. [Known for real f with a better constant: Heilman-Mossel-Oleszkiewicz, Theorem 1.18, for every symmetric Markov semigroup with a spectral gap.] Proof: choose a with R(a) = E R(f). N has gap 1, so Q(f) >= (4(p-1)/p^2)E|R(f)-R(a)|^2 >= (4(p-1)/p^2)2^{-p}E|f-a|^p by (5.1), and ||f||_p <= 2||f-a||_p since E f = 0.
 Let f be in T_d, d >= 1, Q(f) = kappa E|f|^p, t_* = 2^{-p}/(C_p kappa). By (5.2) ||P_tf||_p >= (1/2)||f||_p for t <= t_*. *Case t_* <= 1:* (b) at t_* gives c_pd t_*/(1+log(1/t_*)) <= log 2, so d <= C kappa log(e+C kappa) and kappa >= c'd/log(ed). *Case t_* > 1:* (b) at t = 1 gives c_pd <= log 2, so d <= C, and kappa >= c'_p by (5.3). In both cases kappa >= c'd/log(ed). (The same proof gives d/(log(ed))^k for all p.)

**Issue 3 (Z8, to be fixed; references).** (a) quote: Mendel-Naor 2014, Lemma 5.4 (p >= 2, ||P_tf||_p <= exp(-c(p)d min(t,t^2))||f||_p), at t = 1; or Section 6, B. (b) quote: Heilman-Mossel-Oleszkiewicz 2017, Theorem 1.18; or (5.3). Both sources are for real functions; for Hilbert space values use (5.3) and Section 6, B, or average over Gaussian functionals. Write (5.2) in the place of "E<f_p,(1-P_t)f> <= Ctk".

**Issue 4 (T8(a), cosmetic).** "Checked numerically" can be replaced by the proof in Section 6, A.

**Issue 5 (wording of summaries, cosmetic).** "Equivalent with the same constant" is right for cube <=> all product spaces and for cube => Poisson space; from Poisson space (or from the powers of one space) back to the cube a constant is lost (T7(d)).

## 6. Points that decide the validity (own derivations)

**A. The sector (T8(a)).** Let F(x) = |x|^{p-2}x on a complex Hilbert space, p > 2, <.,.> linear in the first place. For x != 0, u = x/|x| and <v,u> = a+ib: <v,dF_x(v)> = |x|^{p-2}(|v|^2+(p-2)a(a+ib)). Its real part is >= |x|^{p-2}((p-1)a^2+b^2), its imaginary part is (p-2)|x|^{p-2}ab, so its argument is at most omega in modulus, tan omega = (p-2)/(2 sqrt(p-1)). Integration along the segment from y to x (F is C^1) and convexity of the cone give
 (6.1) |arg <x-y,F(x)-F(y)>| <= omega.
For N = sum(I-E_i) on a product space, E<Ng,F(g)> = (1/2)sum_i E<g-g^{(i)},F(g)-F(g^{(i)})>, g^{(i)} = g with the i-th variable drawn anew; so E<Ng,F(g)> lies in the same cone. For g_r = exp(-re^{i theta}N)f, d/dr E|g_r|^p = -p Re e^{i theta}E<Ng_r,F(g_r)> <= 0 if |theta| <= pi/2-omega = theta_p, and tan theta_p = 1/tan omega = 2 sqrt(p-1)/(p-2). So the sector used in T8(a) is correct for all product spaces, also for Hilbert space values, and t_p = pi/tan theta_p is the number of the text. (For Poisson space pass to the limit or quote Liskevich-Perelmuter 1995.)

**B. Time 1 (fact (a) of Z8).** (1) of T8 with Lambda = 1, sigma = 2^{-k} gives ||P_1f||_p <= exp(-d/(2^kT)^2)||f||_p, T = 1+t_p. This uses T8(a) and MAIN_T.md 4(a), not Z8; so there is no circle.

**C. T8(b), scaling and integration.** On the cube over G^n: D_cube(s) = 2^{m-1}D(2^{m-1}s), so D_cube'(s) <= D_cube(s)/(Lambda s) reads 4^{m-1}D'(s') <= 2^{m-1}D(s')2^{m-1}/(Lambda s') with s' = 2^{m-1}s. The factor 4^{m-1} cancels. The essential point is that a_t = 2/(e^{2t}-1) is replaced by its bound 1/t, which is homogeneous; the inequality with a_t itself would NOT be invariant. Then (s^{-1/Lambda}D)' <= 0, and with int_0^T D >= pd: int_0^sigma D ds = (sigma/T)int_0^T D(sigma v/T)dv >= (sigma/T)^{1+1/Lambda}pd. As 1/s is not integrable at infinity, a finite time T with ||P_Tf||_p <= e^{-d}||f||_p uniformly in the spaces is really needed; T8(a) supplies it, hypercontractivity could not.

**D. Z8, one step.** phi(x) = l(b,T) as a function of x = -log z is concave on [x(0),x(2b)] and phi(x(0)) = l(0,T) >= 2 log(1/||f||_p) = 0. So phi(x(b)) >= q^{-1}phi(x(2b)), q = (x(2b)-x(0))/(x(b)-x(0)); x' = 2/(1-e^{-2(T-b)}) is increasing, so q <= 2(1-e^{-2T})/(1-e^{-2(T-2b)}) <= 2T/(T-2b) <= 2(1+1/kap) for T >= 2b(1+kap). Together with (iii) this gives the recursion; the product of the factors (1+1/kap)^r stays bounded only because r <= C kap, i.e. kap must be of order log k; this is where the second logarithm comes from (one from kap, one from the r terms of the sum).

## 7. Answer to the question of the sheet; novelty and credit

**(1) The question.** The sheet asks for the rate c_p d (heat smoothing conjecture of Mendel and Naor, real functions on the cube, p > 2). None of the three texts proves it, and none claims it. T7 shows that the full rate on the cube is the same question as the full rate on all product spaces and on Poisson space. T8 gives the rate with k logarithms (one for 2 < p <= 4) on all product spaces and on Poisson space. Z8 gives d/(log ed)^2 on the cube. Open: removal of the last logarithm for p > 2, on any one nontrivial family of product spaces.

**(2) Novelty and credit (one short search, three queries, 31 December 2026).** The rate of Z8 is known with an explicit constant, (p-1)d/(256p^2(1+[log_2 d])^2), also for Hilbert space values: Cortooms, preprint, 17 December 2026; Z8 says so. For 1 < p < 2 the linear rate is false: Heilman-Ivanisvili, preprint, 22 December 2026. The case d = 1 is known for every symmetric Markov semigroup with a spectral gap: Heilman-Mossel-Oleszkiewicz 2017, Theorems 1.17, 1.18; this should be cited in T8. The fixed-time decay on the cube goes back to Meyer and to Mendel-Naor 2014, Lemma 5.4; short complex-analytic proofs of this type are in Eskenazis-Ivanisvili, Polynomial inequalities on the Hamming cube, Section 3, and should be cited next to T8(a). I found no earlier statement of T7(a), (b), (d) or of T8(b), (c) for d > 1 on general product spaces or on Poisson space; this is not a proof of novelty.

**Limits of this audit.** Corollary 3 of T7 (the remarks on (SHARP) and (star)_p), the corollary and Section 5 of MAIN_T.md and the programs named in the texts were not checked. Numerical tests are only a safeguard (n <= 6, local searches). A side test on symmetric functions of n <= 150 biased bits near the Poisson limit was ill-conditioned and gives no information.

Finished: 31 December 2026, 01:18 PT.
