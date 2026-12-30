Curated by Paata Ivanisvili

# N066, text T3 (long separatrices of one saddle): hostile audit

Text audited: `n066_T3_audit_version.md` (md5 257a6de7a7a50af42cd113b8e9d35d25; "line n" below = line n of this file). Audit of 30 December 2026, 4:42 AM - 5:29 AM PT.
No other report on this text was read. My programs: `n066_T3_audit_code/`.

## 1. Verdicts

| claim | verdict |
|---|---|
| **Theorem 3** (main claim, no hypothesis) | **VALID WITH FIXES**: the proof is correct; two texts have to be changed (measurability, correction 1; the wording "distance" in the summary and in the sheet text, correction 2). No estimate and no step changes |
| Theorem 1 | **VALID** |
| Theorem 2 | **VALID** (same remark on measurability); it also follows from Theorem 3, see Section 5 |
| Corollaries 2, 3 | **VALID** |
| Corollary 4 ((SB) equivalent to (L1)) | **VALID** |
| Corollary 5 (a) (conditional on (SB)), (b) | **VALID** |
| Corollary 6 | **VALID** |

I found no fatal error and no gap that needs a new idea. I read every line of Sections 3-7, derived the second-variation identity again in a different way, checked all 58 order relations between the parameters of Section 7 by a program, and tested the two sign statements
of the deterministic part (types A and B) in independent models.

**How strong is Theorem 3?** It is qualitative. With the constants proposed in line 490 (C_6' = 400*25^5) the exponent is c_3 = 1/(2C_6') at most, about 1.3*10^{-10}. So the bound C exp(-T^{c_3}) is below 1 only for enormous T: larger than exp(10^9) as soon as log C >= 1.2 (and the proof needs a large C). The text says correctly that the known bounds for N_z and D_z do not change.

**Why the usual traps do not occur here.** The field is never conditioned on a random curve. The randomness is used only through (i) an independent copy g and Fubini's theorem, (ii) the invariance of the law of (f,g) under rotations, (iii) area estimates (Theorem 1) or the size of the box of directions (Theorem 3).

## 2. Theorem 3: table of steps

| step | what I checked | result |
|---|---|---|
| Lemma 6 (6.1) | (g1) Gaussian tails; (g2) net of CM^2 points, two-constants theorem, independence of the coefficients of one f_{w_0}: exp(-cM^2/log M) per point; (g3) [NSV] Theorem 1.4; (g4) Rice formula, the weight abs(abs(F)^2-1) gives the square | ok |
| Lemma 7 | U <= U(w) on the later part of the curve; projection theorem with (4/pi)arctan((4 abs(zeta))^{1/2}) <= 3 abs(zeta)^{1/2}; Cauchy | ok |
| 7.0 | time from exp(-T^{c_3}) to rho_0; T is a fixed power of M | ok |
| (7.3), Lemma 14 | recomputed; (i) backward trajectory would end at a local maximum; (ii) c_R' <= -1; (iv) count of slow intervals by the decrease of U | ok |
| Lemma 15 | pigeonhole for max(rho, r+log(1/eta)); r_a >= 8 Delta; c_R >= 0.9 on the leg | ok, see correction 5 |
| Lemma 16 | three cases for x(r); exit phases; total variation T^2 | ok |
| (7.5) | from the box to all times: 4 Lambda^3+H Lambda^3 and 4+3HT are <= G^{1/20} | ok |
| (7.7), Lemma 17 | derived again; every nonlinear term is a multiple of e^{-2rho}abs(omega)^2, e^{-2rho}abs(omega theta)/x or e^{-2rho}abs(theta)^2/x^2 | ok |
| Lemma 18 | (a) q^W; (b) growth of the difference with rate 2c_R, turn-off gives a stop before rho reaches Y+Delta-1; (c) boxes of f and f+theta g are comparable | ok |
| Lemma 19 | own derivation in Section 4; direct integration in 8 cases, 6 digits | ok |
| 7.5, good directions | V_{g_1}(t_i) = 0, so the box is not touched; correlation inequality for g'; P >= 0.25 P(B) | ok |
| 7.5, Claims 1, 2 | powers of G: 38/100 < 1/2; the box probability e^{-a} cancels; union over 2^{m_0} m_0 cases for fixed f and b | ok, Section 3 |
| 7.6, Lemma 21 | reduction (7.13): k+3 functions, k+2 linear conditions; far contributions | ok |
| Lemma 22 | (Z1) second differences; (Z2), (Z3) areas, convexity; (Z4) monotonicity of abs(zeta) along a leg by (7.16), K^{45} arcs, 48K^{-5} Lambda^2 | ok, see correction 3 |
| Lemma 23, Claim S, (7.17) | derived again, also for lambda' slightly negative | ok |
| Lemma 24 | (hf), (sl), distance to the stop (both cases of b(r)), exit phases, the four sign cases | ok; model test |
| 7.8, form and cross terms | (7.18)-(7.23), Schur test, one integration by parts | ok; Q/(main term) -> 1 in the model |
| 7.9, type B | localisation, a > 0, (7.26)-(7.31), sign on both sides of the stop, disjointness of the maxima | ok; model test |
| order of the constants | 58 relations as inequalities between exponents of K, C_j' = 400*25^{j-1} | ok |

## 3. The points of attack named in the task

**3.1 Union bounds and nets.** There is no union over random starting points. Nets are used only at fixed deterministic points w, with Lipschitz bounds on the good event (Lemma 1: CR^2L^2v^{-2}*81v^4 and v^{-86}*v^{80}*v^{10}; Lemma 6 (g2)). The union over saddles is a trivial
deterministic count for fixed f (at most Cv^{-12} families in Theorem 1, e^{5M} in Theorem 3), and all saddles are perturbed by the same g.

**3.2 Conditioning; the bookkeeping of 7.5.** Nothing is conditioned on the field along the curve. For a class (Y,a) the number l = e^{-Y}G^{-10} is deterministic, and
 P(E(Y,a)) <= 10e^{a+1} P(H)                          (for each f in E(Y,a): P_g(B^good) >= 0.1 P_g(B) >= 0.1e^{-a-1}; Fubini)
 P(H) = l^{-1} E|{theta in [0,l]: (F_theta,G_theta) in H}| <= l^{-1} E sum_b |T_b| <= e^{-Delta/2} E sum_b 1{T_b not empty}      (rotation invariance; Claim 1)
 E sum_b 1{T_b not empty} = E_f sum_b P_g{T_b not empty} <= e^{5M} 2^{8m_0} e^{-a}      (g is independent of f, and the labels b depend on f only; Claim 2).
So e^a cancels. In Claim 2 the point is this: for fixed f and b there are at most 2^{m_0}m_0 possible boxes 2B(f,gamma_b,D), and as soon as one g leads to such a box, its probability is <= 2*4^{k+1}e^{-a} for a deterministic reason (it is comparable with the box of f_0 in E(Y,a)).
This is correct. The direction g_1 of Proposition 20 may depend on f in any way; only the lower bound for P_g(B^good) for each single f is used.

**3.3 Non-degeneracy of the Gaussian vectors.** The k+1 functionals Im V_g(t_i) can be almost dependent. The proof uses only two facts that hold for degenerate laws too: Sidak's lower bound and P(4S) <= 4^{k+1}P(S) for a symmetric slab-shaped set S. No density and no inverse covariance occurs.
In Theorem 1 the only non-degeneracy is hypothesis (ii).

**3.4 Small balls.** For fixed w: P{|X_f(w)| <= d} = d^2/(1+d^2) (quotient of two independent complex Gaussian variables). In Lemma 4 the factor m^2e^{2r_j} from this and the factor e^{-2r_j} from Liouville's theorem cancel; with <= TB+1 time steps the sum is CT^4v^{-60}l. Recomputed: ok.

**3.5 Stopping times.** r_a, r_2 and the stops t_i are functionals of (f,gamma); no Markov property and no optional stopping is used. What is missing is only a proof of measurability (correction 1).

**3.6 Uniformity.** After M all parameters are powers of K = C_1M^2 with absolute exponents, and the exponents C_1', ..., C_6' are chosen in this order. With the values of line 490 every relation used in 7.0-7.9 holds with a positive margin; the smallest margins (K^{0.4} to K^{1}) are in the count m_0 = K^{44}
of the slow intervals, in Lemma 15 and in "k+3 <= K^{45}/2". No constant depends on f, on the saddle or on Y.

## 4. Two decisive points, own derivation

**4.1 Lemma 19 (second variation) from (7.7), without the proof of Lemma 10.** Put q = e^{-2rho}omega, w = e^{2r}x^{-2}, V = P+iQ. By (7.7) q' = e^{-2rho}[sigma'omega(1+c_R)+(1+sigma')e_-/(2i)] is a function of omega alone.
If V(r_2) = 0, then the first-order terms of gamma_theta and of W_theta agree on the leg (both are Im V). So their second-order sources agree, the difference of the second-order terms is constant on [r_a,r_2], and since W_theta passes through gamma(r_2) we get
phi''(0) = 2 int_{-inf}^{r_2} S_h dr, where S_h is the second-order part of q' along the separatrix. The first-order quantities are omega_1 = wQ, sigma_1' = w(P'-2c_IQ), (e_-)_1/(2i) = wQ'; the second-order part of e_-/(2i) is
-Im[(1/2)F'omega_1^2X^3 - i omega_1h''X^2 + hh'X]/x^2. For ih instead of h, (P,Q) becomes (-Q,P) and the term with hh' changes its sign. With J := Im(conj(V)V'), h''X^2 = e^{2r}[V''+(1+conj c)V'] and Im(F'X^3)/x^2 = c_I'-2c_Rc_I (this is (7.3)) the sum is
  S_h+S_{ih} = w[ -J' - 2(1+c_R)J - (2+c_R)c_I|V|^2 - (1/2)(c_I|V|^2)' ].
As w' = 2c_Rw, two integrations by parts give int(S_h+S_{ih}) = -2 int w[J+c_I|V|^2]dr. The boundary terms vanish at r_2, because V(r_2) = 0, and at -infinity, because h = O((z-s)^2). So phi''_h(0)+phi''_{ih}(0) = -4 int w[Im(conj(V)V')+|V|^2 alpha']dr. This is (7.11).
Direct integration of trajectories confirms this and phi'(0) = Im V_g(r_2) in 8 random cases to 6 digits (`check_lemma19.py`).

**4.2 Why the form has a sign (Proposition 20).** At a near-maximal time of J the function V is E y/(y-2) up to small terms, and w Im(conj(V)V') = a^2|y|^2|y-2|^{-2} Im y. So the sign is that of Im y, y = zeta X. The dangerous case is a curve that turns at a stop, with maxima on both sides.
With zeta e_a = a+ib and the exit direction kappa i e_a one has Im y = bX_a before the stop and Im y = kappa a X_b after it. The slow approach forces a > 0. On the exit side Re(zeta u) = aA - kappa bB, so a near-maximum there needs kappa b > 0, that is kappa = sign b. Hence both signs are sign b.
This coincidence is the core of type B, and it is correct. In type A the four sign cases in the proof of Lemma 24 give in the same way the sign of sin(arg(zeta e_a)). Models: 278 cases near a stop (share of the exit side between 0 and 100 percent) and 594 cases on slow legs, no violation.

## 5. Theorem 1, Theorem 2, corollaries

| step | what I checked | result |
|---|---|---|
| Lemma 1 | (G2), (G3) with both cases (Newton-Kantorovich: v^{-10}*v^{30}*CL^3v^{-3} small; net: v^{-86}*v^{90}) | ok |
| Lemma 2 | (b) Rouche, zero within 8v^2, reached in time < 1; (c) length by Cauchy-Schwarz | ok |
| Lemma 3 | (4.1), (4.2) recomputed; omega <= 8QB^2/m^2, kappa'; the strict bound 0.6 mu closes the continuity argument | ok |
| Lemma 4 | m^2 = 100Tv^{-50}l; Case 2 uses only f, so the expectation is allowed; the cancellation e^{-2r_j}(me^{r_j})^2 | ok |
| Lemma 5 | existence for lambda' >= v/2; beta = 2+v/4 > 2 makes M_0 finite; bounds for kappa, omega; C_5 does not depend on p, q | ok |
| 4.6, step 1 | P(abs(N(0,1)) >= 2^{-1/2}) = 0.4795 >= 0.47 | ok |
| 4.6, steps 2-4 | l = c_0v^{q+2p+2A+90}/T; (4.8), (4.9); injectivity by the sign of the Jacobian along x = const | ok |
| 4.6, step 5 | exponents 2K-3q-2p-2A-132 and 2A-2q-102 recomputed; A = q+52+C_5; K = 2p+2q+A+70 suffices | ok |
| 6.3-6.6 | Lemma 8 (0.36x^2/(4K^2) > x^2/(800K^2)); r_1 <= N^3; Lemma 9; Lemma 12 (semiconvexity, 5.1*10^{-4}) | ok |
| Prop. 13 | Case S: Laplace transform, doubling, two-constants theorem; Case F: sign of Im y, errors (e1)-(e3), ends | ok |
| 6.8 | quadratic polynomial in one Gaussian variable; same passage for theta and theta_0; exponent 14n^2+5M-t/4 | ok |
| Cor. 2, 3 | test functions (z-s)p_n and (z-s)(p_n'-conj(s)p_n), swept area identity; v^{12}, 2v^{74} | ok |
| Cor. 4 | the clocks: e^{-c_1T} >= v^8 and e^{-cT} = v^8 | ok |
| Cor. 5 | [NSV] 1.4, 4.1, 4.3 are quoted correctly (R^{2/5} lies in the admitted range); Fock translations; CR^4 discs | ok |
| Cor. 6 | p <= CL^4 <= L^{10}, K(p,1)L <= CL^5 <= T; uniformity in p by Remark (4) | ok |

**Theorem 2 from Theorem 3 (line 56, details).** Let N = t^{c_0}, K = N^{small}, and let f be in the good event of 6.1. By Lemma 7 and |F(s_1)| >= 1+N^{-1/20} the point s_1 is the only critical point in D(s_1,3N^{-1/2}). If s = s_1, then U(gamma(r_2)) <= U(s)-N^{-2}, but |U-U(s)| <= K^2e^{-2t} in
D(s,e^{-t}), a contradiction. So |s-s_1| >= 3N^{-1/2}, and gamma enters D(s_1,N^{-1/2}) at some time r' in [0,r_2]. In this disc |X| <= K^2|z-s_1|, hence r_2-r' >= (t-log N)/K^2 >= t^{1/2}. So r_2 >= T := t^{1/2} (an earlier clock makes the times larger), and by (c) the event of Theorem 3 with this T occurs. This gives Theorem 2 with
c_1 = c_3/2 or smaller. So Theorem 2 does not depend on Proposition 13.

## 6. Corrections, with exact places and complete text

**Correction 1 (to be fixed; lines 221-222, and the references to them in 6.8, line 476, and in 7.5, line 589).** Lower semicontinuity of the life does not cover the sets E(Y,a), H, T_b of 7.5 (they contain "there is a leg with this Y" and the value of P_g(B)). *New text for lines 221-222:*
"*Measurability.* Let Omega_0 be the set of full measure on which all zeros of f are simple and all critical points of U_f are nondegenerate. The set of all pairs (f,s), f in Omega_0, s a saddle of U_f in D(0,1), is a Borel set with finite sections. So the saddles and the two separatrices of each of them can be numbered
by Borel functions of f (theorem of Lusin and Novikov), and (f,r) -> gamma(r) is a Borel function on the Borel set where it is defined. All conditions in Sections 4, 6 and 7 have the form: for one of these countably many curves there are finitely many real numbers (times, parameters) that satisfy Borel conditions; here
P_g(B) is a Borel function of f, gamma and the times. So the events considered, and the sets N, H, E(Y,a), T_b, are analytic sets. Analytic sets are measurable with respect to the completion of every Borel probability measure, and so are their sections. Hence Fubini's theorem can be used, and P* can be replaced by P in all theorems."

**Correction 2 (to be fixed; line 10 and line 821).** "still has to travel a distance >= 1" can be read as a statement on the length. The theorem (line 55) is about the diameter: diam gamma([T,tau)) >= 1. *New text:* "... which after T units of time still has a remaining part of diameter >= 1 ..." (in the sheet text: "whose
remaining part after $T$ units of time has diameter $\ge1$"). A remaining part of length >= 1 and diameter < 1 is not covered.

**Correction 3 (cosmetic; line 621; used in lines 627 and 632).** Lemma 14(ii) defines stops on intervals with x <= 20 eta, but the count "<= m_0" in the proof of (Z2) is for slow intervals. Add in line 621: "In 7.7-7.9 *stop* means a stop in a slow interval; so there are at most m_0 of them in (0,r_a)." Only such stops are used later.

**Correction 4 (cosmetic; lines 491, 512, 617).** Lemma 9(i) is stated with the convention rho_0 = N^{-1/2} of 6.0 and up to the distance 10 rho_0. Add in line 491: "The proof of Lemma 9(i) uses only that K^3|gamma-s| is small; so it holds here for |gamma-s| <= 100 rho_0 = 100K^{-5}."

**Correction 5 (cosmetic; Lemma 15, line 514).** Add to (a): "and r_a is at least 8 Delta later than the beginning of its slow interval" (the proof gives this in line 518). It is used in line 622 for the length of the leg before r_a.

**Correction 6 (cosmetic; line 586).** For "standard deviations <= e^{4M}" add: "because |V_g(t)| <= int e^{-2u}|h'||X|du, where h' has a standard deviation <= CKe^{M} on gamma, and the integral near s converges like e^{M} by (g4)".

**Correction 7 (cosmetic; line 56).** The derivation of Theorem 2 from Theorem 3 is only indicated; the details are in Section 5 above.

## 7. Numerical checks (own programs; none is needed for the proof)

Calls: `check_exponents.py`, `check_lemma19.py` (no argument), `check_prop20_model.py 400`, `check_typeA_leg.py 150` (number of samples). All four were run again at the end of the audit with the same output.

* `check_lemma19.py`: truncated GEFs of degree 13, separatrices followed from the distance 10^{-6} of the saddle, sections at r_a = 0.7, r_2 = 1.2. phi'(0) and Im V_g(r_2) agree to 6 digits; phi''_g+phi''_{ig} and (7.11) agree to 6 digits in 8 cases with V_g(r_2) = 0.
* `check_prop20_model.py`: type B on exact orbits of X_a' = -lambda'X_a, X_b' = (lambda'+2)X_b near a stop, |zeta| = 1.6*10^3 ... 1.6*10^4, multipliers m = 120 ... 700: in 278 cases (102 with maxima on the exit side) the sign of Q is sign b for all three multipliers, the largest normalised off-diagonal
  element is 0.07, and the smallest eigenvalue of the normalised matrix sigma Q is 0.92.
* `check_typeA_leg.py`: type A on slow legs through the "ghost" of a degenerate critical point (nonlinear flow), |zeta| = 10^4 ... 10^7: the sign rule holds in 594 cases (two zeta each); Q/(main term) lies in [0.856, 1.004], [0.953, 1.001], [0.985, 1.000], [0.995, 1.000] for |zeta| = 10^4, 10^5, 10^6, 10^7, and the largest
  normalised cross term is 0.25, 6*10^{-3}, 5*10^{-8}, 10^{-11}.
* `check_exponents.py`: the 58 order relations of Section 7.

## 8. What the results say about the question of the sheet; novelty and credit

*The question* (order of decay of P{N_z > N}) is not touched: the known bounds e^{-CN^{7/5}} <= P{N_z >= N} <= Ce^{-cN} stay as they are, and the text says so. Theorem 3 is the one-saddle estimate (L1) without any hypothesis, but with a stretched exponential rate instead of e^{-cT}; for the exponent 7/5 one needs the exponential rate and the
joint version for N saddles. Theorem 1 gives the exponential rate under the hypothesis that the initial piece is nondegenerate, and Corollary 4 shows that this hypothesis is all that is missing for one saddle. For D_z (farthest neighbour) Corollary 5(a) is conditional. I agree with Section 9 of the text.
*Novelty.* A short search (30 December 2026) found no other work on the travel time along separatrices of this flow; the only source for the question is [NSV, Section 12.3]. Credit is given correctly: P{tau_z > t} = e^{-2t} and the use of Liouville's theorem are from [NSV, 12.2], the bounds for long curves from [NSV, Sections 4-9], the first variation from the
project's paper. New as far as I can tell: the rotation argument with the area of the slow set (Theorem 1), the use of the second variation with side conditions, and the box of directions whose small probability cancels (Theorem 3).

## 9. Not checked

* The facts quoted from the project's papers (`paper/gef-basins`: absence of saddle connections, Rice formula for critical points, smooth dependence of the unstable manifold; `targets/neighbour-tail-upper`, Section 3: a neighbour is given by a saddle with separatrices to both zeros) and the proofs of [NSV] 1.4, 4.1, 4.3. I compared only the statements of [NSV].
* The programs and the numerical statements of Section 8 of the text, and the heuristic remarks in its Sections 9 and 10.
* The second text (`n066_D2_audit_version.md`) was not read.
