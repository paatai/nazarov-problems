Curated by Paata Ivanisvili

# N066, text A3 (separatrices above a moderate level, exponential rate): hostile audit

Text audited: `n066_A3_audit_version.md` (md5 132b944529dad09bf9b1074ac65a61f7; "line n" = line n of this file; target `neighbour-tail-order-2`). [A] = `n066_T3_audit_version.md`, [A2] = `n066_D2_audit_version.md`.
Audit of 30 December 2026, 6:06 AM - 6:33 AM PT. No other report on this text was read. My programs: `n066_A3_audit_code/`.
(This path contained a report on another text, target `neighbour-tail-order-3`; it is kept unchanged in the repository as `targets/neighbour-tail-order-3/audit_hostile_A.md`.)

## 1. Verdicts

| claim | verdict |
|---|---|
| **Theorem 6** (probability <= Ce^{-T/2}, M^{C_6} <= T <= e^M) | **VALID WITH FIXES.** The proof is correct (given Proposition 25 of [A2] and 7.0-7.5 of [A]). One paragraph has to be replaced: measurability, line 60 (correction 1). No estimate and no step changes |
| **Corollary 9** (Ce^{-T/3}, level -T^{c_6}, clock at e^{-T/4}) | **VALID** (follows from Theorem 6 as written) |
| Lemma 33, Proposition 34 (R) and (N), Lemmas 35, 36 | **VALID** |
| Remark in line 117 (rate 1-eps for M >= C_eps) | **VALID** (recomputed) |
| Section 8 (discussion) | two sentences are wrong or incomplete: line 125 (correction 2), line 127 (correction 3). No theorem uses them |
| Text for the sheet (Section 11) | correct; one cosmetic change (correction 7) |

I found no fatal error and no gap. The new idea, "the rare event at the level Y+Delta costs a factor *times* the expected number of separatrices that reach the level Y", is correct, and the factors multiply without any conditional independence (Section 3.4).
*Strength.* For large M the order e^{-Theta(T)} is right: the event has a probability >= c_eps e^{-(2+eps)T} (Section 4). But the range is far out: C_6 >= 1.9*10^9 and c_6 <= 3*10^{-10} with the constants of [A2]. (L1) is not proved; what is missing is in Section 5.

## 2. Theorem 6: table of steps

| step | what I checked | result |
|---|---|---|
| lines 37-38 (G, Delta no longer tied to T) | I listed every occurrence of T, Delta, G in 7.2-7.9 of [A] and in Sections 3-9 of [A2]. The only relations used are those listed there (and T >= K^{50}, correction 5). In Lemma 18(b) the margin K after r_2 is enough: abs(c_I) <= 2K^2e^{-K}+2CK^3 eta <= K^{-16}, and log G is much larger than K^3 | ok |
| (3.2), choice of C_6 | all relations between powers of K recomputed; T enters only through T^C <= e^{CM} and T >= 100K^{60}Delta | ok |
| (g1) | P(fails) <= C M e^M exp(-ce^{2M}) <= Ce^{-T}, because T <= e^M | ok |
| 3.2 | r_a, r_2 are unique; the interval of the leg lies in a slow interval | ok |
| Lemma 33 | the running maximum grows at most with rate 1 off the slow intervals; b_i >= max-log 2; at least g_i/Delta-17K^2 legs per slow interval; the level intervals are disjoint. Total loss <= 2K^{41}/Delta+17K^{46}+K^4+2K^{44} <= K^{52} | ok |
| (3.4) | own computation: density of saddles with t = abs(F)^2 is (1/pi)(t-1)(1+t/2)^{-3}dt; total 4/(3 pi) per unit area; abs(F)-1 in [d,2d]: (16/9)d^2/pi; below d: (16/27)d^2/pi | ok |
| (R): good directions, rotation | P(B^good) >= 0.1P(B) for each f; Fubini; every regular pair lies in exactly one family over [0,l] | ok |
| (R), Claim 1 | G^{75/2}G^{1/2} = G^{38}; no other factor | ok |
| (R), Claim 2 | window lemma up to r_a+2K (rho <= Y+4K^3); all earlier legs end before r_a, so they are seen at theta = 0; box factor for fixed (f, pair) | ok, Section 3 |
| (R), sum over a | T^3 2^{8m_0} <= G^{1/100}; total G^{40}e^{-Delta} | ok |
| Lemma 35 | derived again; numerically: error <= 0.1 while the main term grows from 0.1 to 7*10^3 (delta = 10^{-1}, ..., 10^{-5}) | ok |
| window l_N, Lemma 36 | second-order term of the initial value: numerically of the size delta^{-3}; the text allows delta^{-6} | ok |
| (5.2), end of (N) | exponents -4-3/2+5 = -1/2; at most 2G^{3/2} windows, each with <= Cl_NG^6e^{3M}e^{-2 Delta} | ok |
| Section 6 | 0.98*0.996 = 0.976 > 0.9+(log G)/T; -1.97T+1.98 log(1/d) <= -1.4T for log(1/d) <= T/4; very degenerate saddles <= Ce^{-T/2} | ok |

## 3. The points of attack named in the task

**3.1 Count of the saddles.** There is no union bound over saddles. The quantity in Proposition 34 is the expected number of pairs (s,gamma), and at the end E N_empty <= 2*(4/3)(1.01)^2 < 3 (Rice). In the rotation step a pair of F_theta lies in exactly one family over [0,l], and the families are labelled by their member at theta = 0, that is, by a pair of
f = F_0. So the sum over b is again a number of pairs of a GEF in D(0,1+u'), and no factor e^{5M} (as in 7.5 of [A]) or G^{2c_*} (as in 3.4 of [A2]) appears. The disc grows by G^{-3} per step, in total by <= T^2G^{-3} <= 1/100.

**3.2 Union over levels and times.** T is fixed, so there is no union over times. The levels are the deterministic numbers j Delta. The union is over the set J(gamma) of the legs. This set is a union of <= m_0 intervals of integers <= T^2, so there are <= (T^2+1)^{2m_0} <= G sets, and this factor G is paid once, not once per step. Inside one step only
the T^3 classes "a" and the 2^{m_0} choices of the box are summed; they are contained in G^{40}. As Delta = 10^4 log G, all these losses together are a fraction 4*10^{-3} of the gain e^{-Delta}.

**3.3 Clock.** (a) theta changes the clock by <= G^{-8}; this is part of the relaxation u. (b) Corollary 9: (7.2) holds from s up to gamma(T), because it needs only U >= -M and diameter >= 1/2 ahead at the point itself; so Lemma 9(i) applies on the whole way from e^{-T/4} to K^{-5}, the time is <= (2/3)(T/4) = T/6, and Theorem 6 is used with 5T/6:
exponent 5/12 > 1/3. The condition M^{C_6} <= 5T/6 <= e^M holds for M = T^{1/(2C_6)} and large T.

**3.4 Independence: where the product of the factors comes from.** No conditional independence of the legs is claimed or used. One step is an inequality between two expectations with respect to the same Gaussian measure:
 0.1e^{-a-1} E N_a <= E N#(f,g) = l^{-1}E sum_b |T_b| <= G^{38.1}e^{-Delta} E_f[ sum_b 1{b is counted in N_{J'}(f)} P_g{T_b not empty} ] <= G^{38.1}e^{-Delta}2^{8m_0}e^{-a} E N_{J'}.
Here f and g are independent; the indicator depends on f only; and the bound P_g{T_b not empty} <= 2^{8m_0}e^{-a} holds for every fixed f and b, so it may be multiplied with the indicator. The information on the earlier legs is not lost, because in the window l = e^{-Y}G^{-10} the curve does not move (relative error G^{-6}) up to the time r_a+2K, and all earlier
legs end before r_a. This is the new idea of the text, and it is correct. The exponent 1/2 in Theorem 6 does not come from this product (it gives e^{-0.9T}), but only from the cut at delta_s = e^{-T/4}.

**3.5 Measurability.** The sentence in line 60 is not sufficient for the quantities N_a, N#, T_b; see correction 1. After this correction E* = E, all sums are Borel functions, and P* may be replaced by P in both claims.

**3.6 The two estimates that decide the proof, own derivation.** Let q = e^{-2rho}omega be the flux offset of the separatrix of f+tg; to first order q(r) = t Im V_g(r). So the displacement at the level rho is omega = e^{2rho}t Im V_g.
*(a) Regular saddle.* In the box Im V_g(r_a) <= e^{-Y}; with t = l tau, l = e^{-Y}G^{-10}, the displacement at the level Y is <= G^{-10}abs(tau): the curve stays. After the level Y the offset from the curve W (which hits gamma(r_2)) is e^{2rho}phi(t), and it must be <= G at the level Y+Delta, otherwise the curve turns away before (Lemma 18(b)). So abs(phi(t)) <= Ge^{-2(Y+Delta)}.
Put psi(tau) = e^{2Y}phi(l tau), abs(psi) <= 1. Its second derivative at 0 is e^{2Y}l^2 phi'' = G^{-20}phi'' >= G^{-25} (Proposition 25), if the first one is small. The set {abs(psi) <= Ge^{-2 Delta}} has a length <= C(Ge^{-2 Delta}G^{25})^{1/2} on each of the CG^{25} intervals of length G^{-25}. Total: CG^{38}e^{-Delta}. The square root is the reason for e^{-Delta} instead of e^{-2 Delta}.
*(b) Nearly degenerate saddle.* On the unstable manifold gamma-s = eta_*e^{lambda r}e_b(1+...), so V_g(0) = int e^{-2r}h'(s)e_b lambda eta_*e^{lambda r}dr+... = lambda eta_*h'(s)e_b/delta_s+O(H^2), because lambda-2 = delta_s. This is of the size 1/delta for most g, at all later times. With l_N = delta e^{-2Y}G^{-5} the displacement at the level Y is e^{2Y}l_N/delta = G^{-5}: no box is needed.
The leg requires abs(phi) <= Ge^{-2(Y+Delta)}, where phi' is of the size 1/delta; so the good t form intervals of the length delta Ge^{-2(Y+Delta)} = l_NG^6e^{-2 Delta}, up to e^{3M}. The condition e^{-Y} <= delta^2 is used only near the saddle: for the initial values (the saddle moves by tH/delta, with second-order terms t^2 delta^{-6}e^{CM}) and for the change of delta_s.

**3.7 Order of the constants.** M; K = C_1M^2; the powers (5.1) of K in [A2]; Y_0, L_1, D_1, m, Lambda (powers of K, in this order); G = exp(Lambda^{12}); Delta = 10^4 log G; then T with 100K^{60}Delta <= T <= e^M; then the levels j Delta, delta and u. C_6 depends only on the exponent of Lambda. There is no circular choice. Limit cases: J empty (r# = 0), J' empty, no saddle in D(0,1), T = e^M: ok.

## 4. Consistency of Theorem 6 with lower bounds

**4.1 Points.** P{tau_w > T} = e^{-2T}, and 2 > 1/2.

**4.2 A lower bound for the event of Theorem 6.** For every eps > 0 there are M_eps and c_eps > 0 such that this event has a probability >= c_eps e^{-(2+eps)T} for M >= M_eps and T >= 1. *Reason:* let f_0 be a real polynomial with a saddle s on the real axis whose separatrix runs along the (invariant) axis into a second saddle s_1 with
1+|F(s_1)| < 2+eps, and such that both exits from s_1 have a diameter > 1/2. For f near f_0 the offset of the separatrix from the stable curve of s_1 is a smooth function of the coefficients with a derivative that is not 0. So it is <= k with a probability >= ck, and then the curve stays near s_1 for a time >= log(c/k)/(1+|F(s_1)|).
Such an f_0 exists: f_0 = (z^2-1.6^2)((z-c)^2+0.7^2) with s = -0.697..., and for c = 0.24, 0.2475, 0.25 the number 1+|F(s_1)| is 2.659, 2.342, 2.095 (it tends to 2 when s_1 merges with a maximum). For f_0+i*10^{-n}, n = 8, ..., 40, the life grows with the slope 0.3770, 0.4264, 0.4752 per unit of n log 10;
the prediction 1/(1+|F(s_1)|) is 0.3761, 0.4269, 0.4773 (`check_lower_bound.py`; the last case converges slowly, because s_1 is nearly degenerate). So e^{-Theta(T)} is the true order in Theorem 6; the rate lies between 1/2 (1-eps by the remark in line 117) and 2.

**4.3 The rate, measured.** I used the rotation of the proof itself: for independent f, g I looked for the angles theta at which a separatrix from D(0,1) hits another saddle, and measured the set of theta with L >= T (`check_rate_rotation.py`, 16000 pairs (f,g), 15555 connections). Expected number of separatrices that have at the time T (clock at the distance 0.1) still a distance >= 1/2 to the end
and U >= -4: 2.6*10^{-4}, 3.6*10^{-7}, 2.0*10^{-9}, 1.3*10^{-11}, 1.6*10^{-13}, 1.1*10^{-15} for T = 2, 4, ..., 12. The local rate falls from 3.5 to about 2.4 (heuristic law e^{-2T}T^{-2}). Widths below 10^{-14} are extrapolated with the local law L = -log abs(theta-theta_*)/(1+abs(F(s_1)))+const; this concerns mainly T > 6. For the *levels* of Proposition 34 the law is sharp: the factor is e^{-2} per unit of rho at each of 4859 connections (rate 2.000; 5% and 95% quantiles 1.993, 2.007).
So (N) has the right rate, and (R), with e^{-Delta}, is on the safe side; it is needed only if the first variation is degenerate.

**4.4 The bounds for D_z and N_z.** exp(-CR^{8/5}) <= P{D_z >= R} is realised at M ~ R^{2/5}, T ~ R^{8/5} ~ M^4, far outside the range T >= M^{C_6}. Even if Theorem 6 were true for T >= M^4/100, it would give only exp(-cR^{8/5}), so there is no contradiction. The lower bound exp(-CN^{7/5}) for N_z uses N separatrices at the same time; Theorem 6 is about one.

## 5. What is still missing for the lemma (L1)

(L1) asks for Ce^{-cT} for *all* separatrices from D(0,1) that live longer than T, clock at e^{-cT}. By Theorem 1 of [A] (nondegenerate initial piece) and Corollary 9, used with T/2, (L1) is now equivalent, with other constants, to the same bound for the separatrices whose initial piece violates (i) or (ii) of Theorem 1 *and* that belong to one of two classes:

**(A) deep ones:** diameter >= 1/2 ahead, but U(gamma(T/2)) < -(T/2)^{c_6}. Known is only the price of the depth. A curve of diameter >= 1/4 below -m costs exp(-cm^2/log m) per unit disc ((g2) in Lemma 6 of [A]), so depths m >= C(T log T)^{1/2} are harmless. The open range is T^{c_6} <= m <= C(T log T)^{1/2}. In other words, the threshold T >= M^{C_6} of Theorem 6
must be lowered to T >= cM^2/log M. The distance is large: with the constants of [A2], 5.1 (C_1' = 10^5, C_5' >= 8*10^7) one has C_6 >= 1.9*10^9 and c_6 <= 3*10^{-10}.

**(B) separatrices that are slow close to their end:** diameter < 1/2 ahead at the time T/2. Here Lemma 7 of [A] (regularity of f along the curve) is not available. A small extension is free: in its proof 1/2 can be replaced by 1/M, if K = C_1M^3. So only the curves with a diameter < T^{-c} ahead are really open. That such a place exists has a small, but only polynomially small probability;
an exponential rate needs a version of Theorem 6 on small scales. (B) does not matter for D_z, and by the remark after Corollary 6 of [A] it does not matter for N_z either.

**For the farthest neighbour D_z** less is needed than (L1): only (A), with M = R^{2/5}, T = R^{8/5}/64, that is, Theorem 6 for T >= M^4/100. The rate e^{-T/2} is good enough; only the threshold is missing. But a better Proposition 25 alone will not give this. The present argument also needs log G >= Cm_0 (boxes) and T >= CK^2m_0 Delta (Lemma 33), and m_0 = K^{44};
so even with a loss-free Proposition 25 the threshold would be T >= CK^{90} = C'M^{180}. The counting of the slow intervals has to be improved too (correction 3).

**For N_z** one needs in addition the joint version for N saddles, (L2). The text claims nothing there.

## 6. Corrections, with exact places and complete text

**Correction 1 (to be fixed; line 60).** The parenthesis speaks only of the classes N_J, and it refers to 4.6 of [A], which is not sufficient either (correction 1 of my audit of [A]). The proof also needs the measurability of N_a, N#, T_b. *New text for the parenthesis:*
"*Measurability.* Let Omega_0 be the set of full measure on which all zeros of f are simple, all critical points of U_f are nondegenerate, and no two saddles are connected. It is covered by countably many relatively open sets on each of which finitely many continuous functions of f give all the saddles in the closed disc of radius 2. So these saddles and their two separatrices can be numbered by Borel functions of f, and
(f,r) -> gamma(r) is a Borel function that is continuous in r. A condition for all r in an interval with Borel end points can be tested at rational r. The times r_a, r_2 of the leg j are unique, and the stops can be numbered in their order; so these times are Borel functions on the Borel sets where they exist. The box B is given by finitely many
linear functionals of g that are Borel functions of f; so P_g(B) is a Borel function of f, and phi'(0), phi''(0) are Borel functions of (f,g). Hence N_J^{(u)} and N_a are Borel functions of f, N#(F_theta,G_theta) is a Borel function of (theta,f,g), and the sets T_b are Borel sets. So E* = E, Fubini's theorem can be used, and P* = P in Theorem 6 and Corollary 9."

**Correction 2 (wording; line 125).** "Separatrices that end near the place where they are slow (diameter < 1/2 ahead) are not considered in the three texts" is not correct: Theorem 1 of [A] has no condition on the diameter. *New text:* "For separatrices that end near the place where they are slow (diameter < 1/2 ahead) we only have Theorem 1 of [A], that is, the
exponential rate if the initial piece satisfies (i) and (ii)."

**Correction 3 (discussion; line 127).** The last sentence is incomplete. *New text:* "The windows and boxes need log G >= C(K^3+M+log T+m_0), and Lemma 33 needs T >= CK^2m_0 Delta. With m_0 = K^{44} these two conditions alone lead to the threshold T >= CK^{90}. So for the exponent 8/5 also the number of the slow intervals and the loss of 17K^2 Delta per slow interval
have to be improved, not only Proposition 25." No theorem is affected.

**Correction 4 (cosmetic; line 57).** Add: "For u > 0 the slow intervals are defined with 2.1 eta in place of 2 eta, as in the proof of Claim 2 in 7.5 of [A]; Lemma 14 of [A] holds for x <= 20 eta."

**Correction 5 (cosmetic; line 37).** Add to the list: "T >= K^{50} (for the bound T^2 in Lemma 16(c) of [A]); this follows from K^{60}Delta <= T/100."

**Correction 6 (cosmetic; line 91).** "(as in 3.3 of [A2] ...)": 3.3 of [A2] states this without a proof. Add: "By the implicit function theorem s_ϑ is analytic for |ϑ| <= delta^2e^{-CM}. For |ϑ| <= delta^3e^{-CM} the eigenvalues of the linearisation at s_ϑ are lambda+O(delta^2) and -delta_s(1+O(delta)); the unstable manifold is the fixed point of a contraction with the
weight e^{-3r/2}, whose constants depend on K and on the gap 2+2 delta_s of the eigenvalues, but not on 1/delta_s."

**Correction 7 (cosmetic; line 145).** "(For a given point the corresponding probability is $e^{-2T}$.)" -> "(A given point lives longer than $T$ with the probability $e^{-2T}$.)"

## 7. Programs (`n066_A3_audit_code/`; none is needed for the proof)

`check_lemma35.py 1` (5.1); `check_window_degenerate.py 2` (second-order term of the initial value); `check_lower_bound.py` (explicit saddle connections, 60 digits); `check_rate_rotation.py 16000` (times) and `check_rate_rotation.py 5000 level` (levels).

## 8. The question of the sheet; novelty and credit

*The question* (order of decay of P{N_z > N}, [NSV] Question 12.4) is not answered, and the text says so: e^{-CN^{7/5}} <= P{N_z >= N} <= Ce^{-cN} stays as it is. What is new is the exponential rate for one separatrix above a moderate level. Open: Section 5, and the joint version for N saddles.
*Novelty.* A short search (30 December 2026) found nothing on travel times along separatrices of this flow. The nearest topic, small white noise near heteroclinic networks (Bakhtin, Chen, Pajor-Gyulai), treats a fixed vector field and uses other methods. So Theorem 6 and Corollary 9 are new as far as I can tell. Credit is given correctly: P{tau > t} = e^{-2t} and Liouville's theorem are from [NSV, 12.2].

## 9. Not checked

* Proposition 25 of [A2] is taken as proved (it has its own reader). I read its proof only to see how T, G, Delta enter; on the way I verified the identities (8.2), (8.3), the count of equations in 6.1 and the signs in 9.4, 9.5. Theorem 6 depends on this proposition completely.
* Sections 7.0-7.5 of [A] are taken with the corrections of my audit of [A]. Theorem 5 of [A2] (lower bound for D_z) is used only in 4.4.
* The report of the blind reader and the reports on [A2] were not read.
