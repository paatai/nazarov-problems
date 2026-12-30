Curated by Paata Ivanisvili

# N066, second text (D2): hostile audit of n066_D2_audit_version.md

Audited text: md5 8959d8d6d06d62ece202031ef97cd8bc. Quoted first text [A]: n066_T3_audit_version.md, md5 257a6de7a7a50af42cd113b8e9d35d25 (its proofs are audited by another reader; here only its statements and the form of their use).
Started 2026-12-30 04:42 Pacific, last change 05:03 Pacific. Not read: other reports on this problem. Code: n066_D2_audit_code/.

## 0. Verdicts

| claim | verdict | depends on |
|---|---|---|
| Theorem 4 (long separatrices at moderate depth) | VALID | statements of [A] in Table 1.1, and the proof texts of [A], 7.5 and 7.9 |
| Corollary 7, P{D_z >= R} <= C exp(-R^{1+c}) | VALID | Theorem 4; [NSV] Theorems 1.4, 4.3, Lemma 4.1 |
| Theorem 5, P{D_z >= R} >= exp(-CR^{8/5}) | VALID, unconditional, independent of [A] | paper/allocation-tails, Sections 2 and 5 |
| Corollary 8 (if (SB) holds, the order is exp(-Theta(R^{8/5}))) | VALID as a conditional statement | Theorem 5; Corollary 5(a) of [A]; (SB) is open |

No fatal error and no gap was found. All corrections (Section 2) are cosmetic. If another reader finds an error in one of the statements of Table 1.1, Theorem 4 and Corollary 7 fall with it; Theorem 5 does not.

**Definition of D_z.** D_z = max |b-a_z| over the zeros b whose basins are neighbours of B(a_z), the basin that contains z. It is the same in [A] (Corollary 5) and in D2; "neighbour" is that of the sheet (a common boundary gradient curve), and the proofs use
the equivalent form "one saddle is joined to a_z and to b" ((E3) of allocation-tails). Almost surely there are finitely many neighbours, so D_z is finite; its law does not depend on z.

**No contradiction with the sheet.** (i) If D_z >= R, then B(a_z) or a neighbour has diameter >= R/2; [NSV] Theorem 1.3 and stationarity give an upper bound C exp(-cR(log R)^{3/2}), which is larger than exp(-CR^{8/5}). (ii) P{|z-a_z| > R} = exp(-Theta(R^{8/5}))
has the same order; a point z near the saddle that lies in the thin strip costs the additional factor e^{-2T}, T ~ R^{8/5}, which is of the same order, so Theorem 5 and [NSV] Theorem 1.5 fit together. (iii) The theorem on chains gives only exp(-cR) for D_z. (iv) Corollary 7
is stronger than (i) for large R, and 1+c_5 < 8/5, so the two bounds of D2 are compatible: c_5 = 1/(C_4+3) < 1/3.

## 1. What was checked

### 1.1 Statements of [A] and the form in which D2 uses them

| [A] | use in D2 | same form? |
|---|---|---|
| Lemma 7 (local bounds at gamma(r)) | 3.2, for r <= T only, with U(gamma(r)) >= -M in place of (g2), (g3) | changed form; proof re-read: it uses only U <= U(w) on the later part, diam >= 1/2, U <= M near w, U(w) >= -M. Correct |
| Lemma 8(i) (one crossing of Sigma_z) | 5.2, Lemma 28, for all times <= T | same; the proof needs (7.2) along gamma only |
| Lemma 9(i) (start at s) | clock at K^{-5}, (4.2) | same, 15K^3 rho_0 < 1/10 holds for rho_0 = K^{-5} |
| Lemmas 14, 15, 16 | 3.2, 5, 7 | same statements; the total drop of U is 2M, T >= K^{C_6'} suffices, no upper bound for T is used |
| Lemmas 17, 18, 19, (7.5)–(7.11) | 3.3, 4.1 | same, with \|V_g(0)\| <= H^2G^{c_*} and analyticity for \|theta\| <= G^{-3c_*}; \|theta\| <= 4e^{-Y}G^{-10} is much smaller |
| 7.5 (end of the proof) | 3.4 | with G_T, R_T, G^{2c_*}K^9 families, exp(-Lambda^5); recomputed: 30e^{-Delta/2}K^9G^{2c_*}e^{6m_0} <= e^{-Delta/3} |
| Lemma 21 | 4.1 | same |
| Lemma 22 (Z2), (Z3) | Lemma 26, 4.3, Lemma 29 | same; (Z1), (Z4) are not used anywhere in D2 |
| Claim S of 7.7 | 5.2, for two times of possibly different slow intervals | changed form; the proof never uses the common interval. Correct |
| first part of the proof of Lemma 24 | Lemma 27, level 4d instead of K | changed form; every inequality recomputed (1.2) |
| 7.9 (type B), Lemma 23, (7.17) | 4.3 | proof text re-read at all places where T, M or the size of gamma enter (\|u\| <= 15M Lambda, t^# <= r_Lambda, factors e^{O(M)}, times > r_Lambda, times < 0): the changes are correct; the local estimates (7.26)–(7.31) themselves belong to the audit of [A] |
| Corollary 5(a) | Corollary 8 | same |

### 1.2 Steps

| place | what I checked | result |
|---|---|---|
| 3.1 | P*(G_T^c): R_T^2 exp(-ce^{2M}) needs T <= e^M; Rice bound C eps^2 with eps = G^{-c_*}; c Delta >= T/M^{C_4} | correct |
| 3.2, (3.1) | Cauchy–Schwarz with the drop 2M; (7.2) at all gamma(r), r <= T, also at s | correct |
| 3.4 | distance of relevant saddles >= G^{-c_*}/(8K^3); P(\|\|g\|\|_* > M/2) <= CMe^{M-cM^2}; classes <= T^6 | correct |
| 4.1, 4.2 | \|p_f/f\| <= e^{4M}, = 1+O(e^{-Lambda^3/2}) for r <= r_Lambda; J <= -r/2 for r >= r_Lambda; (Z1'): second difference 2 kappa_1 w'^2, Lipschitz constant 30M Lambda, bad length 960M Lambda kappa_1, K^{0.1} scales | correct |
| Lemma 27 | (hf) 160K^2d\|y\| <= 169K^2d\|y\|; step 1 (stop before / after r); step 2, both cases of b(r); window 4 tau_A; delta <= delta_A; exit phases | correct |
| 5.2, Lemma 28 | (i) 2 varpi <= x_0/(20K^2); (ii) both cases of lambda', (5.2)–(5.4), alignment, overlap from both sides | correct |
| Lemma 29 | all sub-cases: x(r_c) >= omega^3; stop in S (arc with one multiple of pi/2, (Z2)); no stop, c_R < 0; no stop, c_R > 0 | correct |
| 6.1, 6.2 | (K^{44}+2)(K^{813}+1) < K^{858}; Bernstein–Walsh; (a), (b), (c) | correct |
| 7.1, 7.2, Lemma 30 | integration by parts, (E_#a)' = E_#(Upsilon+a_{N-1}'), theta <= Y_0^{-1/4} (exponent 3007 < C_1'/4), boundary term at beta', \|J(v)-J(r)\| >= d/2 forces v-r >= 20d | correct |
| 8.1, 8.2 | characters of the torus of side 4W, C_psi, (8.3) expanded by hand and by computer, sign and factor of the derivative term | correct |
| 9.1–9.3 | (9.1), (9.2) by Fubini, 1/tau, mu_tot >= Lambda^{-20}A^2, (9.3) with C_8 = 3338 <= 3500 | correct |
| 9.4, 9.5, 9.6 | both signs, all errors against mu_tot/n_c, n_c <= K^{1244}, C_1' > C_8+1260 | correct |
| 10 | exponents: 2-kappa(C_4+1) = 1+2 kappa; t' >= 2T; distance left 0.073R; M^{C_4} <= T <= e^M; [NSV] 4.3 with rho = R | correct |
| 11.1 | (11.0), (11.1), (11.2), (11.3) (proof and numerics) | correct |
| 11.2, 11.3 | (a), (b), (c) against Lemmas 5.4, 5.7 of allocation-tails; exponent 7S^2/2+S(rho+S)-(rho+2S)^2/2 = 5S^2/2-S rho-rho^2/2 | correct |
| Lemma 31 | (11.4), err <= e/4 without a circle (C_S, c_S do not depend on K_0), three parts, time <= 2(R+C)/g | correct |
| 11.4, Lemma 32 | hypotheses of Lemma 5.3, sign change, d_theta Y >= e^{-2T_0}/2, Gronwall | correct |
| 11.5 | number of discs R^{4/5}, cost rho_1^4 = 16R^{4/5}; norm C/g; (11.5); Cameron–Martin for f_perp; Anderson; Fubini | correct |

The powers of K were also checked by a script (d2_exp.py: 40 relations, no failure). The choice C_1' = 10^5, C_2' = 10C_1', C_3' = 4C_2', then C_4', C_5', C_6' large, satisfies the conditions of D2 and of [A] at the same time.

## 2. Corrections (all cosmetic, exact places)

1. **Section 1, Theorem 4.** C_1 is not defined in the statement. Text: "K = C_1M^2, where C_1 is the absolute constant of Lemma 7 of [A]".
2. **Section 1, "Comparison".** "for fixed M the rate is linear in T" is true only in the window of the theorem. Text: "for M^{C_4} <= T <= e^{M} the rate is linear in T".
3. **Section 3.1, choice of C_4.** Add: "C_4 >= 2C_6'+1 also gives c Delta >= T/M^{C_4} for large M, because Delta = T/K^{60} and C_6' > 60." This is needed to pass from P*(G_T^c) <= C exp(-c Delta) and from e^{-Delta/4} to the bound of the theorem.
4. **Section 5.2.** Add the reason why the two slow eigendirections can be compared if the two times belong to different slow intervals: "By Lemma 14(i) |F| >= 0.99 at both points, and |F'| <= K^3 in the discs of radius 1/K about them; as |delta| <= K^{-12},
|F| >= 0.98 on the segment between them, and the slow eigendirection, as a line field, varies on it by <= CK^3|delta|."
5. **Section 6.2(c).** (Z1') at r = 0 needs |u(0)-u_0| >= 1. Add: "(if |u(0)-u_0| < 1, the second term is <= kappa_1 and the bound follows from (4.2))".
6. **Section 10, item (3).** At q' we have U = -M, not U < -M. Add: "apply (3) to the pieces of gamma from a point after q' to e and pass to the limit".
7. **Section 11, first paragraph.** The constants X_2, eta_0 of Lemma 5.3 depend on X_1, Y_1 and must be fixed before G. Text: "First X_1, Y_1, then X_2, eta_0, C_4 of Lemma 5.3, then G, then l_0 >= 3S, then K_0 >= 100S are fixed."
8. **Section 15, text for the sheet.** On the sheet D(w,r) is a disc, and "(D,K)-regular", "D-short" use D as well. Take another letter for the distance to the farthest neighbour, for example \varrho_z. Also add "for R >= 1, with C, c absolute" to the
upper bound, and say that it rests on two texts ([A], D2).

Not audited: Section 12 (heuristic remarks), the numerical statements quoted from [A], and the claim in 12.3 that Theorem 3 of [A] follows from Theorem 4 (not used).

## 3. Decisive points, own derivations

### 3.1 Theorem 4: why the averaged second variation is not zero

(a) *Algebra.* Let X' = X(1-conj c), alpha' = c_I, e_xi = e^rE_xi/conj X, v_xi = e^rV_xi/conj X, g_xi = (v_xi-e_xi)/2. From V' = E'+2E one gets v' = cv+e^rV'/conj X and g' = cg+e, and the integrand of the form Q(h_1,h_2) is (1/2i)[conj(v_1)v_2'-v_2 conj(v_1')]. Inserting v = e+2g and
g' = cg+e, all products conj(g)g' cancel up to 4c_I conj(g_1)g_2, the products conj(e_1)e_2 cancel, and conj(g_1)e_2' is integrated by parts. This is (8.3). So V enters only through g and only with the factors c_I and 1-c. For h_{-xi}, h_xi the remaining term is
e^{2i Im xi(u-u_0)}[Im(conj(e)e')-i Re(xi X)|e|^2], and -i Re(xi X)e^{2i Im xi q} = -1/2 d_{iX}e^{2i Im xi q}. Hence the sum over xi with the Fourier coefficients of psi is int psi Im(conj(e)e')-1/2 d_{iX}psi |e|^2 plus errors; psi is free. (Checked by computer.)

(b) *The errors.* At slow times |c_I|, |1-c| <= 2 eps_A. At fast times g is of the order E/|y|, |y| >= Y_0/16, because the integral of a function with the phase velocity y has a local primitive. Both are smaller than any fixed power of K^{-1}, in particular than 1/n_c = K^{-1244}; the
constant C_8 of (9.3) does not contain C_1', so C_1' can be chosen after it. Y_0 has to be large here, in (7.e) and in 9.4, always against fixed powers of K; so there is no circle.

(c) *The sign.* In a cell of radius varpi the curve is one strand (Lemma 28). Either zeta X stays away from the real axis on all near-maximal times of the cell, always on the same side; then psi = -+chi_c gives the term |Im y||e|^2 >= phi_1|y||e|^2/20. Or gamma runs along the slow
direction with zeta X close to 1; then the diagonal form degenerates (V = -E+small, Im(conj(V)V') = 0), but psi = <X,e_b>chi_c vanishes on gamma up to K^4x/Lambda and has the transversal derivative d_{iX}psi = lambda x >= 1.9x. In both cases the sign does not depend on the
unknown polynomial Pi, since only |Pi|^2 occurs in the main term; the derivative of Pi costs at most K^CY_0^{-1/2}|y| in the first case, and in the second case
it is multiplied by |psi| <= K^4x/Lambda.

(d) *The constraints.* Pi has n_2+1 > (k+2)(n_3+1) coefficients, so the k+2 conditions hold for Pi p_xi with all |xi| <= Omega at once. That n_2 << d is compatible with this rests on (Z1'): near-maximal points have distances <= W/2 = K^{432}/2, so |Pi p_xi| varies there at most by e^{d/K}.

### 3.2 Theorem 4: large T and curves that travel far

T enters only polynomially: T^2 in Lemma 16(c), T^6 classes in 7.5, factors T^2 in negligible terms. With T <= e^M and K = C_1M^2 these are <= e^{6M}, small against e^{K/100}, e^{d/100}, G. The distance (2MT)^{1/2} enters in (g1) and in the norm ||.||_* (e^{-cM^2}
beats the area CMT <= CMe^M). The test functions see only the times r <= r_Lambda = 100M Lambda^2, since J(r) <= -r/2 later; so a return of gamma after a long way is harmless, except for the geometric Lemma 28, whose proof uses the energy U and Claim S and no bound for the time.

### 3.3 Lemma 28 (one visit), own version of the argument

Let z_0 = gamma(r_0) with |X(z_0)| < omega^3, and suppose that two different passages S_1 < S_2 of the disc D(z_0,omega) come within omega^2 of z_0. In D the flow is linear up to K^3omega^2, with the rates -lambda' (slow) and lambda >= 1.9. If the first passage leaves D with a
fast component >= omega/2, then U has dropped by >= 0.2omega^2 and cannot come back to U(z_0)-2lambda omega^4 on S_2, because U decreases along gamma. This also excludes lambda' > omega^{1/2}, where the slow component cannot grow. So lambda' <= omega^{1/2}, the first passage leaves, and the
second one enters, along the slow axis, and each needs at least the time c omega^{-1/2} = cK^{30} for the distance omega/4. In this time c_I decays to CK^3x: both strands are parallel to the slow axis over the same value a = +-0.3omega, at a fast distance <= 3b_0 = 12K^3omega^2 of each other. Two
parallel strands at the distance delta have velocities whose fast components differ by >= 1.8delta; as both are parallel to the slow axis up to K^{-6}, this forces delta <= 3K^{-6}x, and then one strand crosses the segment Sigma of the other one, against Lemma 8(i). The direction in which the strands
are traversed does not matter. Correct.

### 3.4 Theorem 5: balance and precision

One crest of length R and slope g: depth D = gR, travel time T = 2R/g at most, since e = E'/E >= g on [0,p] (integration by parts, log-concavity). Costs in the exponent: (1) |f-F| <= e^{-D}R^{-6} in the R^{1/5}-neighbourhood of the crest: R^{4/5} discs of radius 2R^{1/5}, each
C rho^4, total CR^{8/5} (= R D^{3/2}); (2) norm of F: C/g = CR^{3/5}; (3) one real parameter lambda with the precision e^{-CT} = e^{-CR^{8/5}}. The critical points are: *(i)* the slope R^{-3/5} is much larger than the error CR^{-5} of the perturbation and than the influence of the side crests, which
is e^{-(rho-1)^2/2}; this is where e(x)-g >= c_S exp(-(l-K_0+1-x)^2/2) is needed, and c_S, C_S are independent of K_0; *(ii)* the flux law det = e^{-2t} gives d_theta Y >= e^{-2T}/2, so a displacement e^{-3T} of lambda is compensated by theta; *(iii)* the coordinate
upsilon = Re<f,e_1> is independent of f_perp, and Re<F_lambda,e_1> = m_0 sinh lambda is strictly increasing with a derivative >= m_0 that does not depend on R. Numerical picture (d2_fork.py): S = 3, R = 20, slope 1, asymmetric perturbation: the tuned separatrix ends at a, |b-a| = 23.56, and
the admissible window of lambda is of the size e^{-2T}.

### 3.5 Corollary 7

If b is a neighbour with |b-a_z| >= R, one separatrix of the common saddle has |s-e| >= R/2. Outside events of probability exp(-cR^{1+3kappa/2}) it stays above -M until it is R/8-close to e, and then R/4 <= (2Mt')^{1/2}, t' >= R^2/(32M) = 2T. Theorem 4 at the time T gives
CR^4exp(-R^{2-kappa(C_4+1)}/100), and kappa = 1/(C_4+3) makes this exponent 1+2kappa. The minimum of 1+3kappa/2 and 1+2kappa exceeds 1+kappa. The value of c_5 is extremely small (C_4 > 2C_6', and the conditions force C_6' to be at least of the order 10^9).

## 4. Bearing on the question; novelty and credit

**4.1 Bearing.** Question 12.4 of [NSV] asks for the order of decay of P{N_z > N}. D2 does not answer it and gives no new bound for N_z; the text says so. What is new is the model quantity with one saddle, the distance D_z to the farthest neighbour: exp(-CR^{8/5}) <= P{D_z >= R} <= C exp(-R^{1+c}),
so a far neighbour is much less likely than a basin of large diameter. The exponent 8/5 in the upper bound is open. Theorem 5 shows that it cannot be larger than 8/5, and Corollary 8 that (SB) would give exactly 8/5. Known before: exp(-CR^{14/5}) (from the tree of allocation-tails; correct, the
longest edges have the length ~ N^{1/2}) and C exp(-cR(log R)^{3/2}). For the sheet N066 the label is "partial". The missing step for D_z is the rate in Theorem 4 (a loss M^{C} with a huge C), as Section 12.2 of the text says; for N_z in addition a joint estimate for N separatrices.

**4.2 Novelty and credit** (short search, two queries, and the source). The source treats the diameter of a basin, the distance to the sink, the travel time of a fixed point (P = e^{-2t}) and the number of neighbours, but not the distance to a neighbour; no later paper on this
quantity or on the travel times of separatrices of the random potential was found. Credit as in Section 13 of the text is adequate: long and deep curves and the balance R D^{3/2} = R/g are from [NSV], the fork and the lemmas on it from paper/allocation-tails, the first variation from paper/gef-basins.
New are the averaging over frequencies with a free polynomial amplitude (Sections 6–9), the use of regularity only along the curve, and the tuning with one parameter.

**4.3 Not checked.** The proofs of [A] that D2 quotes without change (Lemmas 14–19, 21–23, the identity of Lemma 19) were read for the form of the statements and for places where T, M or the size of the curve enter, not audited as such; the same holds for the local estimates of 7.9 (type B). So Theorem 4 and Corollary 7 should get the label "verified" only after [A] has passed its own audit. The published text of Lemma 5.3 of
allocation-tails was used as stated.

## Appendix. Working log (Pacific time)
[04:50] Read: sheet N066; D2 completely; first text [A] (md5 257a6de7) for definitions and statements. First pass through D2 Sections 3-9 (Theorem 4) with all exponents recomputed: no gap so far. Points checked: goodness event G_T, Lemma 7 along the curve only, (Z1') (second difference argument: 960 M Lambda kappa_1), Lemma 27 with level 4d, Lemma 28 (both cases), Lemma 29 (1),(2), count (k+2)(n_3+1) < n_2, sizes 6.2, identity (8.3) (expanded by hand), (9.3), cases (I), (II).
[04:50] Corollary 7 from Theorem 4: arithmetic correct (t' >= 2T, 0.073 R left, exponent 2-kappa(C_4+1) = 1+2 kappa). To be checked: exact hypotheses of [NSV] Theorem 4.3 for M = R^kappa.
[04:56] [NSV] Theorem 4.3 read in the source: curves in the disc of radius rho^4, log^2 rho <= M <= rho^2, bound exp(-c rho M^{3/2}); with rho = R, beta = 1/8, M = R^kappa this is exactly what Section 10 uses. Theorems 1.3, 1.4, 1.5, Lemma 4.1 quoted correctly.
[04:56] Section 11 against paper/allocation-tails: Lemmas 2.1 (proof), 2.2(ii), 5.3(a),(c), 5.4 (= l:forks), 5.7(a) part (4) case (II), 5.10 and (5.7), (5.8), (5.17), (E1)-(E3) are used in the form in which they are stated. First pass: no gap (constants C_S, c_S do not depend on K_0; e(x) >= g; time <= 3R^{8/5}; Cameron-Martin and Anderson used correctly).
[05:00] Algebra of Section 8 checked numerically (d2_alg.py): (8.3), the factor e^{2i Im(xi q)}[Im(conj e e')-iRe(xi X)|e|^2], the integrand of (4.3) in the variables v: errors 1e-14.
[05:00] (11.3) checked numerically (d2_crest.py; S = 3, R = 2000 and S = 5, R = 1000): e >= g + c_S exp(..) (equality up to 1e-12), e >= 0.999 S on the steep parts, e <= 1.0 S, e' in [-0.33, 0.99].
[05:00] Theorem 5, full picture (d2_fork.py; S = 3, R = 20, slope 1, asymmetric perturbation): lambda = -0.01 / +0.01 send the inner separatrix up / down; at the tuned lambda* it ends at the zero a (time 13.95), the outer one at a zero b, |b-a| = 23.56 >= R; the set of good lambda has a size of about 1e-13, exp(-2T) = 7.7e-13. This is the mechanism of Lemma 32.
[05:03] Powers of K: script d2_exp.py, 40 relations, no failure. Literature: two queries, nothing on D_z. Report assembled.
