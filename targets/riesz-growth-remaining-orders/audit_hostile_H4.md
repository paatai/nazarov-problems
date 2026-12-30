Curated by Paata Ivanisvili

# Hostile audit of N055: fourth report of constructor H (Theorems H5, H6) and report R4b (thinness on the second level)

**Verdict: Theorem H5 VALID. Theorem H6 VALID** (given [R4, Theorem B] with the two one-line fixes of its audit, and R4b with one added sentence). **R4b, Theorem C: VALID WITH ONE FIX** (one sentence, Section 4). No fatal error, no gap, no counterexample. No exponent and no conclusion changes.

Audited: `EX/n055_H4_audit_version.md`, md5 92d57b5272ebe90fd657587f3f359011; `EX/n055_R4b_audit_version.md`, md5 1d7088b9771f40c2e3ae1189448e63e7. Read as sources: [H2], [H3] (audited before, VALID), [G], [G2], [R2] Lemma 2.2, [R3], [R4] and its audit, [R5], [R6], [Ref], [V] = `paper/reflectionless-all-dimensions/main.tex`. No blind reconstruction was opened. Automated reader. Started 30 December 2026, 04:05 (Pacific time).

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| Proposition 3.1 (class 𝓛_n; beta, C depend on n, s only) | VALID (F1: one term in Step 4) |
| **Theorem H5** (no concentration of energy in thin clusters, all d) | **VALID** |
| Proposition 5.1 (growth on flat scales: b > 1-beta; b > 0 arbitrary if n = s) | VALID |
| Lemma 5.2 (mean potential and constant vector at one flat scale) | VALID |
| Lemma 6.1 (below the flat scales, field abs(x)^{-4}x) | VALID for s > 5, every d |
| Lemma 6.2 (t >= T^{1-eps_0}, or a = 0, is impossible) | VALID (with fix 1 of the audit of [R4]) |
| **Theorem H6**, integers s >= 6, d >= s+2, every g < s/2+3/(s^2-7) | **VALID** (F2: order of three parameters) |
| **Theorem H6**, s = 5, d >= 7, every g < 8/3 | **VALID**, this is [H3, Theorem H3(b)] |
| **R4b, Theorem C** | **VALID WITH ONE FIX** (R1 in Section 4) |

## 2. Table for H5, H6: step – what I checked – result

| Step | What I checked | Result |
|---|---|---|
| 3, class 𝓛_n | invariance under nu -> R^{-s}nu(R·) with the same constants; absolute convergence in (3.3); D = floor(s)+2: s < D-1, s >= D-3, n <= D-1 | OK |
| 3, Step 0 | centre p+r_0u off ℝ^n (needs n <= D-1); identity for psi^2Y; abs(x) >= R/2 and < R/2; S <= C'R uniformly in r_0 | OK |
| 3, Step 1 | r theta <= potential of the pairs closer than r; 2e_1 < zeta | OK |
| 3, Step 2 | [H2, 6.1] for kappa in [-(2-2e_1),-(2-4e)]: four exponents positive; field -Q gives the term -chi Q; start from Step 1 | OK |
| 3, Step 3 | limit eps -> 0 along a sequence by the averaged error (2/e)h(nu'); V, Ŵ in L^2(nu'); ∫V dnu' = 0; absorption of finite sums; constants C(n,s) | OK |
| 3, Steps 4, 5 | only Case 1; S finite by Step 0; supremum over [r_min,R]; beta does not see r_min | OK, F1 |
| 3, Step 6 | (3.4) and (3.1) give abs(Q) <= C'R^{-a_1} along a sequence | OK |
| 4.1 | r_j >= T_j^{-2C_0}, g_j >= r_j^zeta, (4.3) also for Rr_j > 1 | OK |
| 4.2 | (T0)–(T5): every Chebyshev bound and every sum over dyadic R, varrho; covering inequality | OK |
| 4.3 | scaling of measures, energies, field; nu_j against lambda_j; three parts of the field; limsup <= CR'^{2 zeta-1} | OK |
| 4.4 | lambda ≠ 0; (4.6) forces an affine plane; no loss of energy at small distances by (4.5); lambda in 𝓛_n with 2 zeta < beta | OK |
| 5.1 | separation of the pairs with 4 rho' <= abs(y) < T/8; variation of the field | OK |
| Prop. 5.1 (a)–(e) | (5.3), (5.5) with a constant free of rho; hypotheses (e1)–(e4) of H5 for nu = rho^{b-s}mu_j(rho·) one by one; nu ≠ 0 in both cases; Q^rho -> Q; for n = s [H3, 11.1] | OK |
| Lemma 5.2 | number of bad scales; (5.9); hypotheses of H5 if E(R) > R m 𝔇^e(R); both consequences | OK |
| Lemma 6.1 | [V, Cor. 3.6] for psi mu, kappa = 4 < s-1; near and far part of the cut-off; m_i <= C2^{i(s+3)/2}𝓔^{1/2} | OK |
| Lemma 6.2 | recursion of [R4, Section 5] with Mr^{1-s} in place of ar^2, r <= r_0 <= t; case a = 0 | OK |
| 7.1 | flatness over L_1 on [h_1,T^{1-3 eps_1}] | OK |
| 7.2 | t_+ <= t_3 <= T^{1-eps_0/2}; (7.2); h_1 > 1; A, B, G | OK |
| 7.3 | flatness over L_2 on [h_2,t_2]; h_2 >= 1, h_1 > 1; (7.3); elimination of lambda | OK, F2 |

## 3. The seven points of the task, with own derivations

**(1) Section 3.** *Forms only for measures on ℝ^n: yes.* The one-centre form (exponent s-1) is applied to psi nu, nu on ℝ^n, with a centre in ℝ^D∖ℝ^n; the averaged form (exponents s-kappa_R, s) to mollifications in ℝ^D of measures on ℝ^n; D = floor(s)+2, so N = (D+1-s)/2 lies in (1,3/2] and all multipliers are positive ([Ref, Theorem 4(c)], second alternative; [R2, 2.1] with m_1 <= 2). Nothing is applied in ℝ^d. *Constants.* The logic is: (i) nu-dependent constants C' prove that S_p(R) and h(chi_{p,R}nu) are finite (Step 0: S^2 <= C'(R^2+RS) for the regularized centre, uniformly in r_0; Steps 1, 2: from the energy bound (3.2) with any zeta > 0 to h_{-kappa_R} < infinity); (ii) finiteness allows the limit eps -> 0 and the absorption in [H2, 3.3], and after that only C(n,s) remains: h <= C𝔇^3R^{s+kappa_R}, S <= CR𝔇, beta. I checked that zeta, a_1, C_nu, Q do not enter in (ii): the vector Q is estimated by ∫V dnu' = 0, not by abs(Q). *Consistency test:* for non-integer s, m = floor(s), the measure H^m on an m-plane belongs to 𝓛_m and 𝓛_{m+1} (with a_1 = s-m in (3.1) and the exponent 1-(s-m) in (3.2)); (3.4) then says beta <= 1-(s-m). So beta(n,s) -> 0 when s tends to an integer from below; for fixed s this does no harm.

**(2) Section 4.** Let G_j(r) be the energy of the pairs of lambda_j at distance <= r. If H5 fails, take the scale r_j at which r^{-zeta}G_j(r) is almost maximal. Then g_j = G_j(r_j) >= r_j^zeta: the energy is not small there, and it grows by at most 2R^zeta from r_j to Rr_j. With respect to the measure u dlambda_j/g_j typical points have the same property locally ((T1), (T2)). *Convergence:* the energies converge strongly for fixed R: by (4.5) the pairs with abs(y-z) <= varrho carry at most C_R varrho^{zeta/2}, uniformly in j; the other pairs converge weakly. (T2) for varrho < 1 is exactly the statement "no loss at small scales", and it comes from the maximality of r_j. *Field:* (T5) bounds the given field G_j^* by r_j^{-2zeta}u_j, which is small against u_j/r_j; charges at distance >= R'r_j give R'^{2zeta-1}, charges near the edge of Psi or outside give r_j^{1-4zeta}. So the limit has zero field, not only a constant one. *Plane:* ∬abs(x_N-y_N)^2abs(x-y)^{-s-1} has the same homogeneity as the energy, so it is compared with g_j; it is <= Lambda_0T^{-c_0}, while g_j >= r_j^zeta >= T^{-2C_0zeta}. This is why zeta must be small against c_0/C_0, and why (e1) is needed: it is the only lower bound for r_j. *Contradiction:* the limit has mass <= CR^{s-1+2zeta} in B(R), density R^{-1+2zeta}, but by 3.1 a non-zero member of 𝓛_n cannot have density o(R^{-(1-beta)}). Correct, and sharp in the sense that zeta < beta/2 is all that is used.

**(3) Section 5, rate 0+.** The functional 𝐅(r) = 𝔇^e(r)+(r^{-s-1}E(r))^{1/2} contains the energy, so for the blow-ups at an extremal r_j both the masses and the energies are bounded, mu_j(B(rho)) <= 2rho^{s-b}, E_{mu_j}(B(rho)) <= 4rho^{s+1-2b}, without any pointwise bound. The constant vectors are controlled only after multiplication by the mass, (5.5): abs(Q_j^rho)mu_j(B(2rho)) <= Crho^{s-2b}; after scaling to size 1 this is exactly the form Lambda_0/nu(B(0,2)) that (e2) allows. (e4) comes from the test field psi^2(x_N-b_0): the N-part of the energy is <= T^{-2eps}·energy+T^{-eps}(abs(Q)+C)·mass. (e1) holds with C_0 = s+3 because theta <= 1 and 𝔇_T >= T^{-s-2}. So H5 applies with Lambda_0, zeta, C_1 that do not depend on rho, j, and the limit nu on ℝ^n is ≠ 0 and in 𝓛_n with a_1 = b. For n = s, 3.1 gives (L1) with A = 1-beta, (L2⁻), (L3) and Q = 0, so nu = 0 by [H3, 11.1] for every b > 0. For n = s+1 only b > 1-beta is excluded; this is what 7.2 uses. *Uniformity in the scale:* the proposition is stated for sequences (h_*,t_*) depending on T; so the bound holds for all r in [h_1,t_3] at once (choose the worst r for each T). Correct.

**(4) Section 6.** *Exact hypotheses of [V]:* Theorem 1.3(a) needs 0 < kappa <= 4, kappa < s-1, 1 < s < d, a finite measure with compact support and finite energy, p outside the support; Corollary 3.6 (regularized field N^{-kappa}x, positive measures) removes the last condition by one more dimension, eta depends on s, kappa only. With kappa = 4: s > 5; integer s is allowed; d is arbitrary. psi mu satisfies all this since theta <= 1. *Cut-off:* far part CR^{-4}E(4R) <= CR^{s-3}𝐅(4R)^2, near part C𝐅(4R)∫psi abs(Y); ∫psi abs(Y) <= CR^{(s-3)/2}𝓔^{1/2} needs s > 3. So c_mu <= CR^{(s-3)/2}{𝐅(4R)+abs(Q_R)}: below the flat scales the density grows inwards at most with the rate (s-3)/2. *The case t >= T^{1-eps_0}:* for r <= r_0 = T^{1-eps_0}/8 <= t one has ar^2 <= Mr^{1-s}. In the recursion of [R4, Section 5] the terms are: en(y,64R_*) <= CMR_*^{1-s}P(8r), U <= CMR_*^{1-s}, (a abs(y)+aR_*)R_* <= CMr^{1-s}, abs(q)R_* <= CT^{-5eps/32}P(r)+T^{s eps}Mr^{1-s}; so P(r) <= T^{-eps/11}P(8r)+T^{2s eps}Mr^{1-s}, and no hypothesis t < T^{1-eps_0} is used. The result is M >= T^{(1-eps_0)(s+3)/2-o(1)} with (s+3)eps_0/2 < 1/2, that is M > T^{s/2+1}. For a = 0 the same with 𝔣(r) = MT^{-s-1}r (then M is constant, a contradiction). Correct.

**(5) Section 7, the count.** *By hand, regime D:* t_3 = T^{tau_3}, tau_3 = ((s+1)tau+1)/(s+2), a = T^{-1-x}. (7.2) is 3tau_3-2-x+((s-5)/2)(2tau-1) >= -o(1); times s+2: (s²-7)tau >= (s²+s-8)/2+x(s+2). So log_T M = (s+1)tau-1-x >= (s³-7s+6)/(2(s²-7))+x(3s+9)/(s²-7), minimal at x = 0: s/2+3/(s²-7). *Regime F:* lambda = T^{-l}; (7.3) gives (s-2)tau_2 >= (s-1)/2+x+l(s-5)/(s+1), M = lambda a t_2^{s+1} gives log_T M >= s/2+3/(2(s-2))+3x/(s-2)-3l/(s-2), and l <= 1-tau_2 gives l <= (s-3)(s+1)/(2(s²-7)); together the same number. *By program:* exact rational linear programs, s = 5 to 20, 25, 30, 50, 100: the same minimum in D and F; the sub-cases h_1 = 1 are empty. The minimum is attained on the common boundary lambda T = t_2, where t_2 = t_3; so the two regimes fit together. *s = 5:* the formula gives 8/3 = 2(s-1)/3; the proof is [H3], since kappa = 4 = s-1 is not allowed in Lemma 6.1. *dim L_1 <= s:* then always regime F with lambda = 1, t_2 = t, L_2 = L_1, and the exponent is s/2+3/(2(s-2)), larger. If dim L_1 or dim L_2 is smaller than n, the subspace is enlarged; (e4) and flatness become weaker. lambda = 0 means t_2 = infinity and belongs to D.

**(6) Uniformity.** The proof excludes, for each g < s/2+3/(s²-7), every sequence T -> infinity with mu(B(0,T)) <= C_*T^g. So liminf R^{-g}mu(B(0,R)) = infinity, that is the bound holds for ALL R >= R_0(mu,g). All parameters depend on g, s, d; only T_0 depends on mu (through c_mu = mu(B(0,1)) and the energy c_mu of B(0,1)). *Normalization:* mu is multiplied by a constant (theta <= 1) and translated (0 in supp mu); both change mu(B(0,R)) only by a factor and a bounded shift of R. Niceness is used in (e1), in p <= CT, in 0 < c_mu <= E(R) <= CR^{s+1}, and in [R4]; no constant of the final inequality depends on the niceness constant except R_0.

**(7) Counter-scenario, d >= 20, s about d/2.** Extremal profile for (s,d) = (10,20): a = 1/T, t = T^{0.548}, t_3 = T^{0.586}, thickness h_1 = T^{0.097}, density T^{-0.828} at t_3, rate 1 down to h_1, rate (s-3)/2 = 3.5 from h_1 to 1. I tried to realize a contradiction in each range. *Above h_1* only ℝ^{s+2} enters. *Below h_1* the one-centre form with exponent s-1 may be negative (signed densities from d = 20, positive ones from d of about 34, audit of [R4]); the proof does not use it there, it uses kappa = 4, which holds for all d (own test up to d = 60, s up to 0.65d). *Rings around an axis* (the measures that make the form negative) have a normal part of the energy comparable with the energy itself, so they violate (e4) at once; H5 is not touched. *[R6]:* its count is independent and gives the same number. For regime D it does not use H5 at all (rate 1+0 on the flat scales by [R5, Lemma 2]). Its input (NG) for regime F follows from 5.1 with n = s and R4b: en_R(4R) <= CR²𝐅(68R)² and abs(q_{L_1}) <= T^{o(1)}varpi t_2. So [R6] together with 5.1 is a second proof of H6.

## 4. Report R4b, Theorem C (thinness on the second level)

**Verdict: VALID WITH ONE FIX (R1, one sentence); three cosmetic points.** s >= 2 integer, d >= s+2, no condition on (s,d).

| Step | What I checked | Result |
|---|---|---|
| Section 1 | sum of the eigenvalues of A_0 >= (s+1-s-1)a = 0, so lam >= 0 and abs(A_0) <= s lam a; T_2 = lam T^{1-3 eps_1} >= T^{eps_*/2}t_2 | OK |
| (2.1) | q+F = q_{L_1}+A_0x_{L_1}+**A**(x_{N_1}-b_1)+(F-**A**x); a·T^{eps_1-1}r^2 <= T^{-2 eps_1}varpi r for r <= T_2 | OK for r >= T^{eps_1}t_2; needed for r >= T^{eps}t_2: **R1** |
| Lemma 4.1 of [R4] with the field | Q+F_{y,R} = q+F+∫_{B(0,T/8)∖B(y,4R)}K, the integral is <= CR^{-1}U(y,R); only sup abs(Q+F_{y,R}) on E∩B(y,2R) is used in [R4, 4.1]; R g(y,R) is monotone in R, so the runs of [R4, 4.2] are unchanged | OK, R3 |
| Section 3 | recursion with (varpi,t_2): en <= C varpi t_2²P(8r), U <= C varpi t_2², R_*g <= T^{-eps/8}(P(r)+varpi r²); varpi r² >= cT^{1-s}; fields f'e with e in L_1 give q_{L_1} | OK |
| 6.1, 6.2 on L_1 | N_2 ≠ 0 since the largest eigenvalue is varpi; b_2; E_0 = eta eta' varpi r/4; Mr^{-s} = varpi r(t_2/r)^{s+1} | OK |
| 6.3 | grad Psi in L_1, so N_1-components of the field drop out; abs(x_{L_2}) >= r/2 for abs(x) >= r; pairs with abs(y) >= T_2/2: varpi t_2^{s+1}T_2^{-s} = (at_2²/T)(t_2/(lam T))^{s-1}T^{3s eps_1} <= at_2²/T | OK |
| 6.4 | tiny masses, unchanged | OK |
| 6.5 | Case I; Case II with the plane L_1 of dimension s+1 = floor(s)+1, rho_0 = CT^{eps_1}w/b_0, needs eps_1 < eps_7 = eps_2/(16s); V(y,t_2) <= C(t_2/r)²(varpi r²)²; loss T^{(s-1)(eps_1+eps_7)} <= T^{eps_2/8} | OK, R2 |
| 6.6, iteration | contraction 2^{18}theta_0 = 1/2; start at the upper end 2/rho <= CT^{3 eps_1+eps}/(lam T) | OK |
| last line | b_2, b_1 bounded by Y_2, Y_1 because 0 in E; distance T^{5 eps_1+2 eps_2}t_2²/(lam T) from L_2 itself | OK |

**R1 (to be fixed, one sentence).** (2.1) is proved for T^{eps_1}t_2 <= r <= T_2, because the bound of Y_1 needs r >= T^{eps_1}t. But Section 3 uses it for r >= T^{eps}t_2 with eps <= eps_1/10 (at the end of Section 4). *Add after the proof of (2.1):* "(2.1) holds for all r in [t_2,T_2]. Indeed, for t_2 <= r < T^{eps_1}t_2 and x in E, abs(x) <= 8r, we have abs(x_{N_1}-b_1) <= Y_1(8T^{eps_1}t_2) <= CT^{3eps_1-1}t_2², hence a·abs(x_{N_1}-b_1)+abs(F(x)-**A**x) <= CaT^{3eps_1-1}t_2² <= CT^{3eps_1-eps_*}varpi t_2 <= CT^{-2eps_1}varpi r, because t_2 <= T^{-eps_*}lam T (regime F) and 5eps_1 <= eps_*."

**R2 (cosmetic, Section 4).** With T_1 replaced by T_2T^{-eps} the bound of Section 3 is used at the radius 4r <= 2T_2T^{-eps}. *Write:* "We use Section 3 with eps/2 in place of eps; so it holds up to T_2T^{-eps/2}."

**R3 (cosmetic).** U(y,R) is the sum over R <= 2^i <= T/2 (fix 1 of the audit of [R4]); then all charges of B(0,T/8) are counted in Section 2.

**R4 (cosmetic, order).** *Add:* "Order of the choices: eps_*; eps_2; eps_7 = eps_2/(16s); eps_1 with 5eps_1 <= eps_* and eps_1 <= eps_7/2; eps <= min(eps_1/10,eps_7/16); del with del(2s+1) <= eps/200; then C_3, Lam, T. (In [R4] eps was eps_7/16; only eps <= eps_7/16 is used.)"

*The point that decides (own derivation).* On the first level the field on E is q+**A**x+small, of size ar, and thinness has the scale r²/T. On the second level the test fields lie in L_1, where the matrix has size varpi = lam a, possibly much smaller than a. Two terms could spoil this: the component of the field in the directions N_1, of size a·Y_1(r) ~ T^{eps_1}ar²/T, and the quadratic error of F, of size ar²/T. The first one is orthogonal to L_1, so it does not enter when a field in L_1 is tested; but it does enter in the one-centre estimate of the mean potential, where the field is estimated by its absolute value. There it is harmless exactly as long as T^{eps_1}ar²/T << varpi r, that is r << lam T; this is the definition of T_2. The second one is O(varpi r·r/(lam T)) and gives the new thickness r²/(lam T). At the lower end the relation t_2 <= T^{-eps_*}lam T (regime F) leaves the room needed for all losses. The geometry below the thickness of the first level is not used: in Case II the flatness over L_1 (dimension s+1) suffices for [R4, 3.2]. So the argument is not circular.

## 5. Issues in the H4 text with complete texts (none fatal)

**F1 (Section 3, Step 4; one missing remark).** The proof of [H2, 4.2] uses theta <= 1 and abs(V) <= C in two places; both fail for nu in 𝓛_n. *Add:* "In [H2, (4.4)] the term r_0² is here r_0²theta_nu(p,r_0) <= C'r_0 (Step 0), and it tends to 0. The integral ∫V·Y dnu' converges absolutely, because abs(V) <= C𝔇_p(R)+abs(Q_{p,R}) on B(p,R/2), where ∫abs(x-p)^{2-s}dnu < infinity by Step 0, and V is in L²(nu') and abs(Y) <= CR^{2-s} for abs(x-p) > R/2. By Step 0 the left side is bounded uniformly in r_0."

**F2 (Section 7, order of the parameters; to be fixed, one line).** [R4b] needs eps_1 << eps_2 << eps_*, eps_2 the number of [R4b, Theorem C]. *Replace "(eps_* first, then eps_1, then the others)" by:* "(eps_* first, then the number eps_2 of [R4b, Theorem C], small against eps_*, then eps_1, small against eps_2, then the others; so eps_5 = 5eps_1+2eps_2+(arbitrarily small), T^{sigma}t_2 is replaced by T^{eps_2}t_2, and the scales in [max(1,h_2),t_2] are eps-flat over L_2 with eps = min(eps_5,4eps_2))."

**F3 (Section 4; cosmetic).** C_1 must not depend on L. *Add at the beginning of the proof:* "By rotations we may assume that L is the same for all j."

**F4 (7.1, 6.2; cosmetic).** *Add:* "[R4, Theorem B] is used with eps_2 = eps_1. In [R4] U(y,R) is the sum over R <= 2^i <= T/2. That a > 0 is contained in Lemma 6.2."

**F5 (Section 3; optional simplification).** As s >= D-3, the second alternative of [Ref, Theorem 4(c)] gives the positivity in ℝ^D for all exponents 0 < kappa_R < 2; [H3, Lemma 3.1] is not needed here.

**F6 (Remark 3; improvement).** In [H3] condition (C) may be replaced by (C'): s <= 5, or s >= d-3, or d <= 19. *Reason:* [H3, 3.1] and [R2, 2.2] use (C) only through S_l < pi. S = ∫_0^M[T(a+u)-T(a+N+u)]du increases with N, and for fixed M+N with min(M,N); so for d <= 19 it is enough to look at M = N = 19/4. For a >= 1 the sum [R2, (2.1)] with J = 5 is <= 0.781+0.574+0.458+0.382+0.328 < 2.53 < pi; for a = 0, 1/2 the maximum over eta is 0.958 pi, 0.832 pi (one-variable functions, `check_d19.py`). For d = 20, s = 11 it fails.

**F7 (credit; cosmetic).** *Add to Section 6:* "Positivity of such kernels in all dimensions was studied by S. Eilertsen (J. Funct. Anal. 185 (2001), 342-366) in the limiting case kappa = s-1; for kappa <= 4 < s-1 with a constant that does not depend on d see [V, Theorem 1.3(a), Section 1.4]. The count of Section 7 was found independently by constructor R ([R6])." *Add to Section 1 after Theorem H5:* "The quantity in (e4) is the orthogonal energy of arXiv:2609.32179; there (integer dimension, a lower bound for the mass at large scales) finite orthogonal energy over a plane forces the support into a translate of the plane."

**F8 (7.3, optional simplification, from the comparison with [R6]).** The elimination of lambda is not needed. In regime F, t_3^{s+2} = t^{s+1}T = lambda T t_2^{s+1} >= t_2^{s+2}, so t_2 <= t_3, and (7.3) implies a t_3³h_1^{(s-5)/2} >= cT^{1-sigma}, which is (7.2) (alpha t_3 = a t_3³/T). The end of 7.2, including the proof of h_1 > 1, then applies word for word.

## 6. List of the constants in their order (no circle)

*Proposition 3.1.* s -> D = floor(s)+2 -> e, kappa_R = 2-2e -> constants of both forms in ℝ^D -> [H2]: Lambda, Q, eta -> C in (3.5); Lambda_1 -> C in Step 4; c_4, J_0, C_2 -> beta(n,s), C(n,s). Separately, for one nu: C_nu, abs(Q), a_1, zeta -> C' of Step 0 -> e_1 = min(zeta/4,e) -> gamma_0, C' of Step 2 (finiteness only).
*Theorem H5.* beta(n,s) -> zeta = min{beta/8,1/16,c_0/(8(C_0+1))} -> Lambda_0 -> contradiction sequence -> Lambda(d,zeta) in 4.2 -> R, varrho fixed, j -> infinity, then R' -> infinity. C_1 comes from compactness; it depends on d, s, n, C_0, c_0, Lambda_0.
*Proposition 5.1.* n, b, eps, eps_4, C_𝔣 -> C_0 = s+3, c_0 = eps/2 -> Lambda_0 (from (5.3), (5.5); free of rho, j) -> zeta, C_1 -> rho -> j >= j(rho) -> limit nu -> rho -> infinity. *Lemma 5.2.* eps, eps' -> A(eps',s) -> Lambda_0(A) -> zeta, C_1 -> r -> C -> T.
*Lemma 6.2.* eps_0 = 1/(s+4) -> eps -> del -> n_0, C_del of [R4, 4.2] -> C_3, Lam -> J(s,eps) -> T.
*Theorem H6.* g -> eps_0 -> eps_* -> eps_2 of [R4b] -> eps_1 -> eps_5 = 5eps_1+2eps_2+0 -> flatness exponents eps -> eps', eps_4, eps_6, so sigma small against s/2+3/(s²-7)-g -> T >= T_0(mu).

## 7. Which pairs (s,d), 1 < s < d-1, are still missing?

| Range | Proved in | Exponent g below |
|---|---|---|
| 1 < s <= 4/3 | [Ref]: no such mu | – |
| 4/3 < s < 3, s ≠ 2, every d | [G] | g_1(s) |
| s = 2, every d >= 4 | [G2] | 1+eps(d) |
| **s = 3, every d >= 5** | **missing** | – |
| 3 < s < 4, every d | [H2] | (2s-1)/3 |
| s = 4, every d >= 6 | [H2] | 2+eps(d) |
| 4 < s < 5, every d | [H3] | (2s-1)/3 |
| integers s >= 5, every d >= s+2 | [H3], [R3] (s = 5; (C')), H6 (all) | s/2+3/(s²-7); 2(s-1)/3 under (C') |
| non-integer s > 5 with s >= d-3 or d <= 19 | [H3] with F6 ([R2] for d <= 11 or s >= d-3) | (2s-1)/3 |
| **non-integer s, 5 < s < d-3, d >= 20** | **missing** | – |

So your expectation is right: exactly s = 3 (d >= 5), and the non-integer s with 5 < s < d-3 and d >= 20. With (C) as written in [H3] (d <= 15) also d = 16 to 19 would be missing; F6 closes them. For the second family H5, 5.1, R4 and Section 6 are available; what is missing is the exclusion of planes of dimension floor(s) (5.1 gives only the rate b > 1-beta, and 1-beta < 3/s would be needed, see [R6, Remark 2]).

## 8. The question, novelty, credit; what was not checked

**(1) The question.** [JN19, Question 10.4]: for a nice reflectionless mu ≠ 0 and s in (1,d-1), is there eps > 0 with mu(B(0,R)) >= R^{s/2+eps} for all sufficiently large R? H6 answers it with YES for all integers s >= 5 and all d >= s+2, every eps < 3/(s²-7); with [G2] and [H2] all integers except s = 3 are settled. The exponent depends on s only, R_0 depends on mu, as the question allows. The strong form (eps = s/2) stays open for every s.

**(2) Novelty and credit.** One search (30 December 2026) found no result on Question 10.4. Related: arXiv:2609.32179 (orthogonal energy, see F7), arXiv:2607.16457 (survey, Question 4.10). New as far as I can see: Theorem H5 and its proof (blow-up at the scale where the energy per r^zeta is maximal, with points that are typical for the energy measure), the growth functional 𝐅 that contains the energy, and an answer without any positivity condition in ℝ^d. Credit inside the project: thinness [R4], [R4b]; the inequality with kappa = 4 ([V]); the Liouville theorems [G], [G2], [H3]; the count of regime D also in [R6].

**(3) Tests** (folder `code_n055_H4_hostile/`, evidence only): `check_exponents.py` (exact linear programs for both regimes), `check_virial_kappa4.py` (600 positive measures, d <= 60), `check_d19.py` ((C) for d <= 19).

**(4) Not checked.** The facts (F1)–(F3) from [JN18]. [R4]: I followed Sections 4 to 6 while checking R4b and Lemma 6.2; for Sections 2 and 3 I rely on its audit (VALID WITH FIXES, two one-line fixes, both used here). [V, Theorem 1.3(a)]: the proof was read (case h = 2: r_n >= gamma/lambda is an elementary computation, correct) and tested. [H2], [H3], [G], [G2]: audited; I recomputed only the places where T = infinity, unbounded theta, s = k >= 6 or D enter. [R5], [R6] were read for the comparison and not audited. No blind reconstruction was opened.

## 10. Log (working notes)
- Wed Dec 30 04:11:27 AM PST 2026. Read completely: H4 text (H5, H6), R4, R4b, the audit of R4, R3, R5, R6, [V] Theorem 1.3(a), Section 3 and Corollary 3.6. First pass through all steps of H4 (Sections 3-7) and of R4b with pencil: no fatal error; one missing range in R4b (2.1). Second, slower pass follows.
- Wed Dec 30 04:16:20 AM PST 2026. *Program `check_exponents.py`* (exact rational linear programs built from the inequalities that Section 7 proves): minimum of log M/log T = s/2+3/(s^2-7) exactly, in regime D and in regime F, for s = 5, ..., 20, 25, 30, 50, 100; the cases h_1 = 1 are empty; case (A) gives s/2+3/(2(s-2)). *`check_virial_kappa4.py`*: [V, Corollary 3.6] with kappa = 4 on 600 positive measures, d = 8 to 60, s from 6 to 30 (also s = d/2 and 0.65d): quotient always above eta = 1-4/(s-1). *`check_d19.py`*: (C) holds for d <= 19 (max S_0 = 0.958 pi for d = 19), fails for d = 20, s = 11 (1.001 pi).
- (second pass, Section 3) Steps 0 to 6 derived again. Step 0: the identity for psi^2Y, the two ranges of x, S <= C'(R^2+RS)^{1/2}; p' = p+r_0u needs n <= D-1. Step 1: r theta_om(x,r) <= int_{|x-y|<r}|x-y|^{1-s}dom, 2e_1 < zeta. Step 2: numbers 1-al/2 >= 1, e'-e_1/2, 1-e_1, 2e'-e_1 correct; V^chi gets the term -chi Q. Step 3: int_0^infinity eps^{kappa_R}w(r/eps)deps/eps = (2/e)r^{kappa_R} correct; int V dnu' = 0 follows from (3.3) for the field chi^2 e. Step 4: S is finite by Step 0. Step 5: only radii >= r_* are used. Constants C', which depend on nu, enter only through finiteness (absorption, limit eps -> 0). VALID; one term to be added in Step 4.
- (second pass, Section 4) every exponent in (4.1)-(4.6) and (T0)-(T5) derived again; 2C_0 zeta <= c_0/4, 4 zeta <= 1/4, 2 zeta < beta are what is needed; the change from nu_j to lambda_j costs 1+O(R r_j^{1-2 zeta}). VALID.
- Wed Dec 30 04:19:54 AM PST 2026. (second pass, Sections 5-7) all hypotheses (e1)-(e4) for the measures rho^{b-s}mu_j(rho.) and c mu(R.) checked one by one; (5.5), (5.9), the dichotomy E(R) > R m 𝔇^e(R); 7.2, 7.3 with every use of flatness and of the ranges t_+, t_3, T^{1-3eps_1}. VALID; the order of eps_1, eps_2 of [R4b], eps_* has to be written (F2). R4b: derived again line by line together with [R4, Sections 4-6]; one missing range in (2.1) (R1).
- Wed Dec 30 04:21:35 AM PST 2026. Comparison with [R6]: same exponent; [R6] uses P_2 <= P_3, which shortens 7.3 (F8). (NG) of [R6] follows from Proposition 5.1 (n = s) and R4b.
- Wed Dec 30 04:21:58 AM PST 2026. Third reading of the frozen text, formula by formula, against this report; no further point. The report was read once from beginning to end.

Finished: Wed Dec 30 04:21:58 AM PST 2026
