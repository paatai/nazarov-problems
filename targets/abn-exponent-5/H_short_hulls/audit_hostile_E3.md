Curated by Paata Ivanisvili

# Hostile audit: N131, line E (FEW_COMPONENTS_E, TWO_NUMBERS_E, LEVELS_ONLY_E, SHORT_HULLS_E and the programs of levels_only)

Frozen folder n131_night_audit_version/E, md5 checked: FEW d5a59fa6, LEVELS 595d1ca3, SHORT 1dadd2f1, TWO 9c222ea3. 30 December 2026, 18:19-19:02 PT. Programs: folder n131_E3_audit_code.

## Verdict

| Statement | Verdict | Reason in one line |
|---|---|---|
| FEW_COMPONENTS_E: Theorem 1, Lemma 2, Theorem 3, Corollaries 4, 5 | VALID | elementary; every step checked |
| TWO_NUMBERS_E: Theorems 1, 2 | VALID | (S1), (S3) proved again; no extremal pair is used. Section 3 is numerical, as stated there |
| LEVELS_ONLY_E: Sections 1-5 (Lemmas 1, 3, Prop. 4, (5.1)-(5.2), Cor. 2) | VALID | all cases of the induction checked |
| LEVELS_ONLY_E: Section 6 as written | GAP (closed here) | suprema over lengths rest on monotonicities (M1), (M2), (M4) that are only tested on random samples; no error bounds |
| LEVELS_ONLY_E: Theorem 1, all nine pairs | VALID WITH FIXES F1-F3 | F1: Lemma A proves the corner claim; F2: boxes; F3: interval arithmetic, done by me for all nine pairs |
| SHORT_HULLS_E: Theorem, h = 1.08 | VALID WITH FIXES F4-F6 | F4: G* with all splittings instead of (M5), which is only tested; F5: strict inequality in (Q4); F6: (Q4) by hand for e <= 2*10^{-5} and by interval arithmetic above |

**Rigorous computations:** (Q0)-(Q3) for the nine pairs and for (.89,1.08), (.90,1.06), and (Q4), by my own interval program (Sections 5.3, 6). **Not rigorous:** the programs of the text (double precision, sampled monotonicities); I reproduced all their numbers.

## 1. What I read

The four texts and all programs of E/levels_only (md5 checked against n131_night_audit_version/MD5.txt). For the quotations: BOUND_FINAL_D.md ("[B]"), weighted_reflection.md, one_set.md. near_intervals.md was not in the folder: I use (S1), (S3) of its Lemma 13 with my own proofs (Section 3.1). No blind report was opened.

## 2. FEW_COMPONENTS_E.md: VALID

| Statement | What I checked | Result |
|---|---|---|
| Theorem 1 | On K_i: Lambda u_i = 1+J u, J(x,y) = 1/(pi r^2) between different components; v_m increases to a solution of v = G1+GJv, v <= u, and v = u by uniqueness in the slit domain. r = c+sum of the gaps between K_i and K_j with coefficients 0 or 1; r^{-2} = int s e^{-sr}ds. G_i does not depend on g; the coordinates s run over fixed intervals. So every term is a Laplace integral of a positive measure in the whole vector g | correct |
| joint log-convexity | Hoelder for the measure mu_p on [0,inf)^{n-1}: convexity in g as a VECTOR, not only in each gap; a supremum over the fixed parameter s keeps it | correct |
| strict monotonicity | the chain K_i -> K_{i+1} -> ... gives independent s_i,...,s_l > 0 with positive weight | correct |
| Lemma 2 (joining) | T(g) in T'+(-r,r), (F2), (F4); works also if several gaps tend to 0 at the same time (used in [LO], Lemma 1). What is kept when components are joined: the level of a component is <= the level of the block that contains it; measure and lengths are exact. The level of the NEW block may be larger than all old ones, so only inequalities "level >= const" survive | correct |
| Theorem 3 | k inequalities, n-1 >= k: a direction e with q_j e >= 0 exists; strict monotonicity of one level forces e to have a negative coordinate | correct |
| Corollaries 4, 5 | convexity along a motion of one component; at a maximum of a minimum at least n tests are active | correct |

## 3. TWO_NUMBERS_E.md: Theorems 1, 2 VALID; Section 3 is numerical (as the text says)

### 3.1 The pair bounds: which pair, what is assumed

(S3): S is contained in its hull, an interval; so A_y(T,S) <= |hull S| u_T(y) by the Phragmen-Lindeloef principle ((F3) of [B]). (S1): let b/2 bound A_y(T,S) on the components of T outside J, *for this one S*. For F in PW_{tT} with int_{R\S}|F|^2 <= 1 the function f = F1_S satisfies int_{R\tT}|f^|^2 <= 1, so the parts F_K of F with frequencies in tK, K outside J, have norm <= C e^{pi t(b/2+eps)}; the rest has its frequencies in tJ, and (F3) gives 2A_x(S,T) <= |J|2u_S(x)+b. With b = H max{w_T(K) : K not in J} this is (c).
*Attack point: is a minimal counterexample or a maximal pair used?* No. (1.1) of LEVELS_ONLY_E.md is just "2A(S,T) > 1 and 2A(S,T) <= each of the tests" for one given pair; T is an arbitrary set with this property. Nothing about maximal pairs is used, and no universal bound is needed.
(d): Corollary 2 of [B] for the two clusters T n J_1, T n J_2, then Lemma 3 of [B] (removal), whose proof works for one given S. Theorem 2: exp(-pi t(c/2+eps))F is admissible for (S_0,T). Correct.

## 4. LEVELS_ONLY_E.md: the reduction (Sections 1-5) is VALID

| Step | What I checked | Result |
|---|---|---|
| (1.2) | \|J\| = H_T-mu(J)-Gamma(J), 1/M-H_T = -eta; J = hull T gives eta > 0 | correct |
| table for lambda_0 <= M/H | (1.2) with lambda implies (1.2) with lambda_0 also if the bracket is negative (then the right side is < 0 <= omega) | correct |
| Lemma 1 | the weights (g_j/c)(g_j'/c') sum to 1 and give back g; the points (1-eps)(..)+eps g lie in the open orthant; two gaps stay open, all others tend to 0: Lemma 2 of [FC] for several gaps | correct |
| Lemma 3 | last window: Gamma-eta = -eta < 0 < G/2, so i exists; one side has more than G/4 of the gaps; l <= i, Gamma(J_l) >= Gamma(J_i) | correct |
| Prop. 4, induction | T is fixed, induction over the number of components outside J. J_l (l >= 2) and J'' contain J and at least one more component: the hypothesis applies. J with nothing outside: -eta <= 0 = Phi(0) | correct |
| Prop. 4, first index l | exists: otherwise Gamma(J) < 2 zeta Phi_k < Phi_k < G <= Gamma(J) | correct |
| Prop. 4, lower bound | mu(J_l) > mu_k^-: if mu(J_l) <= mu_j then Phi(mu(J_l)) <= Phi_j < (1-2 zeta)Phi_k; if there is no such j, mu(J_l) > 0 | correct |
| Prop. 4, case (i) m <= mu_L | block of length <= mu_R <= mu_k-m, y = 0 in V^ | correct |
| Prop. 4, case (ii) m > mu_L | mu(J'') <= m' + mu_L = m, Gamma(J'') = r_1+Gamma_L; so the gaps in Q have total length >= G-c-Phi(m) > c'. x = m_j-m_j' < mu-m, y = m_j', x+y <= mu_k | correct |
| components of equal level, gaps 0 | b_i is any component of level omega(J_i): ties are harmless. T has positive gaps; gaps that are closed appear only in comparison sets, by Lemma 2 | correct |
| (5.1), (5.2), (Q3) | "outer mass > m" makes R, L right-continuous step functions; Gamma(J) = D_0+eta-R(m_1)-L(m_2); eta cancels. The elimination uses only monotonicity of V_c in the gaps and of R, L | correct |
| Corollary 2 | (1.1) with > theta, divided by theta; \|S_0\| < 1 is allowed, the proof uses only (1.1) | correct |

## 5. The computation of LEVELS_ONLY_E.md

### 5.1 What the programs of the text prove: nothing rigorously; what they compute: correct

| Point | What I found |
|---|---|
| reproduction | verify_center: all 11 pairs "PROVED" with exactly the printed numbers; verify_out for .8182 gives the same table bit by bit; mono, splitmax, ygrid as stated |
| levels (lev3.h) | correct: difference to 50-digit values <= 6*10^{-16} in six cases; the panels are so graded that the Gauss error is tiny. But no error bound is given or proved |
| (Q0), (Q1), (Q2), cells in c | the direction of rounding is right: c at the left end, c' with the right end, n_k with mu_k^-; "break" when the first case holds is right (monotone in c) |
| **suprema over lengths** | **not proved.** V^_2 uses (M1), V^ uses (M1), (M2) and 9 points in y, V_c uses (M4). (M1), (M2), (M4) and the error 1.1*10^{-3} of the y-grid are only observed on random samples. The factor .998 is chosen from these samples |
| (Q3) | V_c is evaluated at the corner and, below rho, on a coarse grid with step .05: no bound between the grid points |
| floating point | double precision without enclosures; harmless in size (10^{-15} against reserves >= 10^{-4}), but not a proof |

So the status line "proved, computer-assisted" is too strong for Section 6 as it is written: **GAP, closable.** It is closed by F1-F3; I have done this for all pairs.

### 5.2 F1: the corner claim for V_c is a theorem (replaces (M4))

**Lemma A.** *Let T = [y_2|l|X|r|y_1] and T~ = [y_2|l|X-delta|r|y_1+delta], 0 < delta < X (l = 0 allowed: no left block). If X-delta >= y_1, the level of the middle block of T~ is at most that of T. The same on the left side.*
*Proof.* Both sets lie in the same interval I (length 1+l+r); only the right gap differs: E in T, E~ = E-delta in T~. Let t be the midpoint of the hull of E u E~, x^ = 2t-x, H = (-inf,t). The part of I right of t has the length y_1+(r+delta)/2, the distance of t from the left gap F is X+(r-delta)/2 >= y_1+(r+delta)/2. So F^ is outside I, and for x in H: (1) x in E~\E: x not in T~, x^ in E; in T it is the other way round; (2) x in F or in E n E~: x and x^ are in none of the sets; (3) otherwise x^ in T~ implies x in T~, and T, T~ coincide at x and at x^. So T is the polarization of T~ with respect to t, and max(u_{T~}(x),u_{T~}(x^)) <= u_T(x) for x in H (the convolution with a symmetric decreasing kernel and the restriction preserve the order "max(f(x),f(x^)) <= g(x), f(x)+f(x^) <= g(x)+g(x^)"; use this in the time discretisation of the Cauchy process). The middle block of T~ lies in H and in the middle block of T. QED

**Consequence.** If X = 1-y_1-y_2 >= max(m_1,m_2), first y_1 -> m_1, then y_2 -> m_2 is allowed: the level is at most the one at the corner. *Only X < max(m_1,m_2) remains.* There I use boxes and three bounds: Lemma G (2u <= 2(z(1-z))^{1/2}, z = the mass on one side), closing one gap (W(y;gap), decreasing in y <= 1/2), and a containing set.

### 5.3 F2, F3: boxes and interval arithmetic

*Exact text for Section 6:* "The suprema over lengths are taken over boxes. For x in [x_1,x_2]: [1-x|c|x] is contained in [1-x_1|c|x_2]. For x in [x_1,x_2], y in [y_1,y_2]: the level of the middle block of [1-x-y|c|x|c'|y] is at most the one of [1-x_1-y_1|c|x_2|c'-(x_2-x_1)|y_2] and of [1-x_1-y_1|c-(x_2-x_1)|x_2|c'|y_2] (enlarge the middle block into one gap: monotonicity of u_T in T). Boxes are bisected until the inequality holds. The levels are bounded from above in interval arithmetic."

*Status line:* replace "they were checked in floating point ... (no interval arithmetic)" by "they are proved by interval arithmetic (program and tables: n131_E3_audit_code, `verify.sh`); the suprema over lengths are covered by Lemma A and boxes".

*My program* (C++, folder n131_E3_audit_code; lev3.h of the text is used only to SEARCH for tables and bounds, never in a verified inequality): level = int_K |u'|dx, u' = Q/|prod|^{1/2}, Q monic with exactly one zero in each block; matrix and right side by 10-point Gauss formulas on graded panels, all operations with outward rounding, remainder bounded on the Bernstein ellipse rho = 4 of every panel (constants from ball arithmetic); the subpanel with the zero by Cauchy-Schwarz. Upper bound minus true value: between 0 and 2.5*10^{-5} (relative), checked against 40- and 50-digit values for two blocks and for 14 random sets of three blocks with gaps down to 10^{-7}. A failure (division by an interval containing 0, NaN) counts as "not verified".
*Own tables:* mu_0 = 2*10^{-4}, ratio 1.03 (1.02 for .8667), zeta = .004 (.003), cells in c of ratio 1.03 (1.02), up to mu = .45, lambda_0 = M/H of the pair (rounded down), no safety factor needed.

| (M,H) | lambda_0 | (Q0)-(Q2) | (Q3): contradiction at m, lower > upper |
|---|---|---|---|
| (.92,1.03) | .8667 | verified (1.8*10^6 interval levels) | .02: .0286 > .0000 |
| (.91,1.05) | .8667 | verified | .04: .0096 > .0071 |
| (.87,1.10) | .7909 | verified (7.0*10^5) | .10: .00270 > .00232 |
| (.84,1.15) | .7304 | verified (6.3*10^5) | .10: .0173 > .0091 |
| (.81,1.20) | .6750 | verified (5.7*10^5) | .10: .0337 > .0231 |
| (.76,1.25) | .6080 | verified (4.9*10^5) | .14: .0308 > .0175 |
| (.72,1.30) | .5538 | verified (4.3*10^5) | .16: .0310 > .0205 |
| (.68,1.35) | .5037 | verified (3.8*10^5) | .18: .0237 > .0182 |
| (.61,1.40) | .4357 | verified (3.0*10^5) | .16: .1125 > .0386 |
| (.89,1.08) | .8182 | verified (7.6*10^5) | .06: .0089 > .0057 |
| (.90,1.06) | .8182 | the same table | .04: .0203 > .0015 |

**So Theorem 1 is proved for all nine pairs, and the two further pairs too, with rigorous computations.** `verify.sh` in the code folder repeats the whole verification (nodes, compilation, all tables, all pairs, (Q4)) in 5 1/2 minutes; its output is results.txt. Building the tables takes about half an hour of CPU time; how they were found is irrelevant for the proof. *Search for a counterexample:* random and local search over T with 2-4 components: the largest minimum of the numbers (1.1) is .977 (for (.91,1.05)), always near two intervals. *Test of Proposition 4 on sets that really fail* (pairs outside the list, (M,H) = (.95,1.2), (.88,1.3), (.85,1.5), 2-4 components, maximized by local search): the largest value of (Gamma(J)-eta)/Phi(mu(J)) is .92 <= 1. Lemma A: 52633 random samples, no exception.

## 6. SHORT_HULLS_E.md

| Step | What I checked | Result |
|---|---|---|
| (1.1) | uses the pair (.89,1.08) of the "further pairs"; now rigorous (Section 5.3) | correct |
| (1.2) | roles exchanged: S is failing for M = M_T, H = H_T, lambda = M_T/H_T > .89/1.08 = .8241 > .8182; 1/M_T-1 <= e(J)+Phi(mu(J)) | correct |
| (1.3) | (W1), (W2) hold for reaches <= \|J\|/3; reflection at beta-\|J\|/3 maps the part beyond into J | correct |
| (2.1) | \|J\| >= H_S-2r, r > \|J\|/3 give r > H_S/5; outer mass >= r-(H_S-1) | correct |
| (2.2) | Lemma 1 with b = a; on the segment L+R = e_S convexity gives an end point; W decreasing in m <= 1/2 (polarization, correct); the cases m > 1/2 and 1-m < m_#: 2(.136*.944)^{1/2} = .717 < .89 | correct |
| (2.3)(i) | uses (M4) and (M5). (M4) is Lemma A here: y_1, y_2 <= \|J°\|/3, so the middle block is longer than the outer ones. **(M5) is only tested on 4000 samples** | F4 |
| (2.3)(ii), (iii) | right-continuity of the step functions gives r(m_1) < g and l(m-m_1) < g; J' contains J° by (2.1), m <= m_# | correct |
| end of (2.3) | for every m one has "<", for the infimum only d(T) <= Xi(e_S) | F5 |
| Section 3 | e_S >= e_T by symmetry, Xi nondecreasing | correct |
| (Q4), e <= 10^{-14}, (i)-(iv) | every constant checked: .643 <= .66; .133 <= .14; .637 <= .64; .7*.77^{-1/2} = .798 <= .8; min u_I >= .3428; Green function >= .1617 at \|xi\| <= .436; .5027/(1+.0314/33.9) >= .49 | correct |
| (Q4), programs | reproduced: smallest quotient 1.0087. The levels are accurate to 5*10^{-16}; for e < 10^{-11} the test "level <= 1-10^{-4}e" is below this accuracy, but it is never decisive there (the program has m >= 10^{-6}, so the loss is >> e). Not rigorous as in 5.1 | F6 |

**F4 (replaces (M5)).** *Definition of G\*:* "For 0 < m <= m_# let G*(m,e) be the smallest g such that for ALL splittings m = m_1+m_2, m_1, m_2 >= 0, the level of the middle block of [m_2|g|1+e-m|g|m_1] is <= 1." In (2.3)(i) replace "[(M4) of [LO] and (M5) ...]" by "[Lemma A: the middle block is longer than y_1 and y_2]; by the definition of g this is <= 1." Everything else is unchanged. *Remark:* the program verify_short2.c already takes the maximum over four splittings.

**F5.** In (2.3) write "d(T) <= Xi(e_S)", and in (Q4) ">" instead of ">=": "Psi(e) > min{.11,Xi(e)}".

**F6 ((Q4) with rigorous numbers).** (a) *e <= 2*10^{-5} by hand:* the proof of the text works for e <= 2*10^{-5} with the constants: (ii) w_b <= .143 e^{1/2}, so 2u <= 1-e+.092e < 1; two small blocks m_1+m_2 = 2e are treated in the same way (sum of w_iP_i <= the bound for one block). (iii) for mu <= 4*10^{-5}: c_0^{1/2}+.66(1+mu/c_0)^{1/2} <= .705, so G < 1.97 mu^{2/3}, against G > 3.1 mu^{2/3}. So Xi(e) may be replaced by 201e+3.1(2e)^{2/3}. (iv) unchanged: Psi(e) >= .33/(ln(2/e)+1)-e, since ln(2/e)+1 >= 12.5. At e = 2*10^{-5}: .0077 < .0263, and (202e+3.1(2e)^{2/3})(ln(2/e)+1) increases in e.
(b) *2*10^{-5} <= e <= .08 by interval arithmetic:* program q4.py with my own table for .8182: cells of ratio 1.03, Psi at the left end, Xi at the right end, all splittings covered by boxes [m-x_1|g|1+e-m|g|x_2], x_1 <= x <= x_2. Result for h = 1.08: (Q4) holds in all 281 cells, smallest quotient 1.0020 at e = .0296 (6013 interval levels).

**So the Theorem of SHORT_HULLS_E.md is proved with h = 1.08**, relative to Corollary W1 of weighted_reflection.md (audited) and with rigorous computations. The reserve is small (0.2 % with my table, .9 % with the finer table of the text), but it is a strict inequality.

## 7. The points named in the task

| Point | Answer |
|---|---|
| joint log-convexity in the gaps | correct, as a function of the whole gap vector (Laplace transform of a positive measure in all gaps together) |
| what is kept when components are joined | measure, lengths, and inequalities "level >= const"; upper bounds for levels are not kept and are never used |
| Proposition 4: induction, (Q0)-(Q2), gaps 0, equal levels | correct in all cases |
| Lemma 13 of near_intervals.md | (S1), (S3) are used for one given pair with 2A(S,T) > 1. No minimal counterexample, no maximal pair, nothing unproved about such pairs. (Lemma 13 itself not opened; both statements proved again in 3.1) |
| do the programs prove what the text says? | the numbers are right and the rounding directions in c, c', mu_k^- are right; but suprema over lengths rest on sampled monotonicities, and there are no error bounds: not a proof. Closed by F1-F3 with an independent program |
| floating point | harmless, but without enclosures; now interval arithmetic |

*Which computations are rigorous?* Rigorous (interval arithmetic, own program): (Q0)-(Q3) for all nine pairs of Theorem 1 and for (.89,1.08), (.90,1.06); (Q4) for h = 1.08, 2*10^{-5} <= e <= .08. Not rigorous: all programs of E/levels_only; Section 3 of TWO_NUMBERS_E.md; "How sharp is it?" in Section 6 of LEVELS_ONLY_E.md; "What limits h" in SHORT_HULLS_E.md (all marked as numerical there). What the rigour of my computation rests on: correct code, IEEE arithmetic with directed rounding, the ball arithmetic library used for the node tables. It should be repeated once by somebody else.

## 8. Two final paragraphs

**(1) What is answered.** These texts settle A(S,T) <= |S||T|/2 for every S with small hull and small level against ALL finite unions T, and for all pairs with both hulls <= 1.08 times the measure, with any number of components. The general case (arbitrary hulls) stays open. As before the result concerns exponents for finite unions; uniform constants for measurable sets are a separate step. I have not opened the sheet of the problem.

**(2) Novelty and credit.** Not searched again in depth. The expansion u = sum (GJ)^k G1 is the usual resolvent expansion for a decomposed domain; complete monotonicity in the gaps comes from r^{-2} = int s e^{-sr}ds. Relatives: contraction principles (Beurling's shove theorem), polarization for stable processes (Betsakos, Trans. AMS, doi 10.1090/S0002-9947-03-03298-7), Brascamp-Lieb-Luttinger. I know no source for the reduction to few components or for Proposition 4.
