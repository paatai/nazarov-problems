Curated by Paata Ivanisvili

# N055: hostile audit of the texts R4b (Theorem C), R5 (Theorem 1, Lemma 2) and R6 (Theorem R6)

**Verdict: Theorem C (R4b) and Theorem 1 (R5): VALID WITH FIXES. Theorem R6: VALID WITH FIXES, given the input (NG) from H4.** Four fixes of one to three lines; the statements change only in two numerical constants (the range of the dyadic sum in H_λ, R5; the ball in the hypothesis of R6, Lemma 2.2). No fatal gap. Regime D and the case t ≥ T^{1−ε_0} do not use H4. The exponent s/2+3/(s²−7) agrees with H4 in both regimes. Audited texts: n055_R4b_audit_version.md, n055_R5_audit_version.md, n055_R6_audit_version.md (md5 in the log).
Started: Wednesday, 30 December 2026, 4:05 AM PT. Finished: 4:14 AM PT. No blind reconstruction of R4 or H4 and no audit of H4 was opened.

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| **R4b, Theorem C** (thinness on the second level, integers s ≥ 2, all d) | **VALID WITH FIXES** (issue 1, one line) |
| **R5, Theorem 1** (small scales are controlled by the density, all s, all d) | **VALID WITH FIXES** (issue 2, one constant) |
| R5, Lemma 2 (flat measures, truncated potentials) | VALID |
| R6, Lemma 2.1 (field \|x\|^{−4}x) | VALID, for all real s > 5 |
| R6, Lemma 2.2 (top scale) | VALID WITH FIXES (issue 3, one constant) |
| R6, Lemma 2.3; Section 3 (t ≥ T^{1−ε_0} impossible, a > 0) | VALID |
| R6, Proposition 4.1, regime D | VALID, without any input from H4 |
| R6, Proposition 4.1, regime F | VALID WITH FIXES, given (NG) (issue 4: the case h_2 < 1) |
| R6, count (Section 5) | VALID, also by a linear program |
| **R6, Theorem R6** (integers s ≥ 6, all d) | **VALID WITH FIXES, given (NG)**; (NG) follows from [H4, 5.1, 5.2] and [R4b] (Section 5 below). H4, Sections 3 to 5, are not audited here |

## 2. R4b: steps, results

| Step | What I checked | Result |
|---|---|---|
| setting | tr_{L_1}𝐀 ≥ 0, \|A_0\| ≤ sλa; t_2 ≥ t; T_2 ≥ T^{ε_*/2}t_2 | correct |
| (2.1) | q+F = q_{L_1}+A_0x_{L_1}+𝐀(x_{N_1}−b_1)+(F−𝐀x); the last two are ≤ T^{−2ε_1}ϖr because r ≤ λT^{1−3ε_1} | correct; the range must be r ≥ t_2 (issue 1) |
| (4.1), 4.2 with g(y,R) | in [R4, 4.1] Q and F_{y,R} occur only as Q+F_{y,R}(x), x ∈ E∩B(y,2R); g is monotone in R | correct |
| §3 | M = ϖt_2^{s+1}; test fields in L_1; R_*g ≤ R_*(\|q_{L_1}\|+Cϖr); iteration below T_2T^{−ε/2} | correct |
| §4, 6.2 to 6.4 | fields n, ∇Ψ lie in L_1, and 𝐀(x_{N_1}−b_1) ∈ N_1 drops out; error O(ϖr²/(λT)); \|x_{L_2}\| ≥ r/2 for r ≤ \|x\| ≤ 2r | correct |
| pairs with \|y\| ≥ T_2T^{−ε}/2 | see 7.1 | correct |
| 6.5 | Case II with L_1 (dimension s+1) and ρ_0 = CT^{ε_1}w/b_0: \|(x−y)_{N_1}\| ≤ CT^{ε_1−1}r² ≤ CT^{ε_1}w, since w ≥ r²/(λT) ≥ r²/T | correct; needs ε_1 < ε_7 (true: ε_1 ≪ ε_2) |
| iteration, end | 2/ρ ≤ CT^{3ε_1+ε}/(λT) at the top; distance to L_2 ≤ 2Y_2+2Y_1 | correct |

## 3. R5: steps, results

| Step | What I checked | Result |
|---|---|---|
| (a) places of p in [R4, §4] | pairs \|x−x′\| < 8R ≤ 64λ; M(y,ρ) ≤ W′(y,4ρ) for ρ ≤ 2λ; P ≤ p_ν+C(U′+H_λ); ΣG_j uses 2^i ≤ 16λ only | correct |
| (a) outer field | Rg(y,R)+RΣ_{2^i≥R}θ(y,2^i) ≤ C{U′(y,R)+H_λ(y)} for R ≤ λ | correct after issue 2 |
| (a) ρ_min | H_λ ≥ cλT^{−s} ≥ cT^{−s−1} ≥ T^{−4s}; (λ/ρ_min)^{2δ} ≤ T^{C(s)δ} | correct, uniform in λ, f |
| (b), (c) | see 7.2 | correct |
| Lemma 2 | in [R4, 3.2] only \|x_N\| ≤ δ_1ω(x) is used, and ω ≥ max(\|x\|,ρ_0) | correct |

## 4. R6: steps, results

| Step | What I checked | Result |
|---|---|---|
| 2.1 | [V](a) with κ = 4 < s−1; inner cut-off: (iii) h^{s−3}, (iv) h^{s−3}log, (v) h^{s−3}, → 0 for s > 3, integer or not; S_4 < ∞; ∫\|x\|^{−3}dμ ≤ CR^{(s−3)/2}S_4^{1/2}+CR^{s−4}H_R | correct |
| 2.2 | λ = T^{−ε}R; (2.1); index i ≤ C(ε), T^{−ε/4}R ≥ 1 by R ≥ T^{1/(s+2)}; coefficient of \|q′\|: ε/16+ε/4−ε/2 = −3ε/16 | correct after issue 3 |
| 2.3 | [R5, Lemma 2] at 4ρ ≤ R; P_ρ ≤ P_R; sums of θ by en_R | correct (log² is not needed) |
| §3 | RG ≤ CaR² ≤ CMR^{1−s} for R ≤ t; M² ≥ T^{−ε′}R^{s+3}; a = 0; (3.1) for \|x\| ≤ t_+ and above | correct |
| 4.1, D | (t_3/t_2)^{s+2} < T^{ε_*}; λt_3 ≤ T^{ε_*}t_3²/T; t_+ ≤ t_3; Mt_3^{1−s} = P_3; ρ_0 ≤ t_3/8 | correct |
| 4.1, F | ϖt_2h_2 = at_2³/T; ρ_0 ≤ T^{ε′}h_2; t_3^{s+2} = λTt_2^{s+1} ≥ t_2^{s+2} | correct after issue 4 |
| §5 | all identities; coefficient of κ positive; for ρ_0 < 1 the bound 2(s−1)/3 is larger | correct; the case ρ_0 < 1 is even impossible |

## 5. Comparison with H4, Sections 6 and 7

Notation of H4: 𝐅(r) = 𝔇^e(r)+(r^{−s−1}E(r))^{1/2}. The quantities of R6 correspond to (R𝐅)²: cR²·R^{−s−1}E(4R) ≤ en_R(4R) ≤ CR²·R^{−s−1}E(2^7R), and RΣ_{2^i≥R}θ(0,2^i) is comparable to R𝔇_T(0,R). The external field enters R6 through sup|q+F| on E∩B(0,2R) and H4 through |Q_R| and 𝔣. So "rate 1" for 𝐅 means that en_R(4R)+H_R² stays bounded for decreasing R.

| Step | H4 | R6 | Agreement |
|---|---|---|---|
| t ≥ T^{1−ε_0} | 6.2: recursion for P(r) from [R4, §5] | §3: [R5, Theorem 1] at one scale | same bound M ≥ T^{(1−ε_0)(s+3)/2−σ}; H4 fixes ε_0 = 1/(s+4), R6 takes ε_0 small |
| scales [1,h] | 6.1: 𝔠_μ ≤ CR^{(s−3)/2}{𝐅(4R)+\|Q_R\|}, field regularized at height 1 | 2.1: c_μ ≤ CR^{s−5}{en_R(4R)+H_R²}, field cut off at 0 | the same inequality, squared |
| regime D, top t_3 | 5.2 (uses Theorem H5) | 2.2 (uses R5, no flatness) | 𝐅(t_3) ≤ T^σat_3²/T in both |
| regime D, [t²/T,t_3] | 5.1 with n = s+1, rate b < 1 (compactness) | 2.3, one-centre form in ℝ^{s+2}, rate 1 | same result |
| regime D, count | (7.2): αt_3h_1^{(s−5)/2} ≥ T^{−σ} | (4.1) | (4.1) is (7.2) squared: P_3 = αt_3, ρ_0 = h_1 up to T^σ |
| regime F, [h_2,t_2] | 5.1 with n = s, rate 0+ | (NG), quoted | the same input |
| regime F, [h_1,h_2] | 5.1 with n = s+1 | 2.3 | same result |
| regime F, count | (7.3), minimum over λ at λT = t_2 | P_2 ≤ P_3 by t_3^{s+2} = λTt_2^{s+1} | same exponent; R6 is shorter |
| h_1 < 1 or ρ_0 < 1 | shown to be impossible | gives 2(s−1)/3 | consistent (the case is void) |
| h_2 < 1 | excluded by 5.1 and 6.1 at the scale 1 | not treated | issue 4 |

I recomputed the exponents of H4, 7.2 and 7.3: A = (s²−7)/(s+1), B = (s²−13)/(2(s+1)), G = (s³−7s+6)/(2(s²−7)), and (s−2)(s+1)+(s−5) = s²−7: all correct, and G = s/2+3/(s²−7) in both regimes.

*Independence.* The case t ≥ T^{1−ε_0} and regime D in R6 use only [R4], [R5], [V]; nothing from H4, Sections 3 to 5. So for these parts the two proofs confirm each other. Regime F depends on (NG), that is on Theorem H5 and Propositions 3.1, 5.1 of H4. Both texts depend on [R4], [R4b] and [V].

*(NG) from H4.* Let R_2 ≥ 1, T^{ε_4/2}h_2 ≤ R_2 ≤ T^{ε_4}h_2. [H4, 7.3] gives 𝐅(r) ≤ T^σϖt_2 for r ∈ [R_2,t_2]. (1) en_{R_2}(4R_2) ≤ CR_2^{1−s}E(2^7R_2) ≤ C(R_2𝐅(2^7R_2))². (2) R_2Σθ(0,2^i) ≤ R_2{T^σϖt_2 log T+CMt_2^{−s}}, Mt_2^{−s} = ϖt_2. (3) |q+F(x)| ≤ |q_{L_1}|+Cf_e(2R_2) ≤ T^σϖt_2 on E∩B(0,2R_2), by [R4b] ([R4, (5.2)] if dim L_1 ≤ s). Together (NG).

## 6. Issues

**1. To be fixed (R4b, (2.1)).** (2.1) is stated for r ≥ T^{ε_1}t_2, but Section 3 uses it for r ≥ T^εt_2, and Section 4 takes ε ≤ ε_1/10. *Fix:* "(2.1) holds for t_2 ≤ r ≤ T_2: if r < T^{ε_1}t, then a|x_{N_1}−b_1| ≤ CT^{3ε_1}at²/T = CT^{3ε_1}ϖt²/(λT) ≤ CT^{3ε_1−ε_*}ϖr, because λT ≥ T^{ε_*}t_2 and t ≤ t_2 ≤ r." Also write ε_1 < ε_7 in Case II, so that 8ρ_0 ≤ t_2.

**2. To be fixed (R5, definition of H_λ; also R4b, Section 2).** As in issue 1 of my audit of R4: for y ≠ 0 the dyadic sum must run up to T/2 instead of T/4, so that all charges of B(0,T/8) are counted. In R6 (y = 0) nothing changes; all masses stay ≤ M.

**3. To be fixed (R6, Lemma 2.2).** For ρ = 2R the weight f_{0,8R} has points y near |y| = 8R, and H_λ(y) contains the field on B(y,2λ). *Fix:* assume |q+F(x)−q′| ≤ G for x ∈ E∩B(0,9R). In both applications (Section 3, regime D) this holds with another constant.

**4. To be fixed (R6, regime F, the case h_2 < 1).** (NG) is available only at scales ≥ 1, and Lemma 2.1 needs R ≥ 1. *Fix, add:* "If T^{ε_4/2}h_2 < 1, then [H4, 5.1, 5.2] give en_1(4)+H_1² ≤ T^{ε′}(ϖt_2)², and 2.1 with R = 1 gives ϖt_2 ≥ T^{−ε′}. As ϖ ≤ a ≤ C/T, t_2 ≥ T^{1−ε′}, so h_2 ≥ t_2²/T ≥ T^{1−2ε′}, a contradiction."

**5. Cosmetic.** R6: in 2.2 the letter P is also used for potentials; in Section 5 the case ρ_0 < 1 cannot occur (t² ≤ T gives t_3 ≤ T^{(s+3)/(2(s+2))} ≤ T^{9/16}, but at_3³ ≥ T^{1−ε′} needs t_3 ≥ T^{2/3−ε′}); in Section 1 say that s = 3 is not covered; Section 2 holds for all real s > 5.

## 7. The points that decide the validity, own derivations

**7.1 R4b: charges between T_2 and T, and small λ.** Everything is measured against ϖ = λa. The errors that do not carry the factor λ are aY_1(8r) and |F−𝐀x| ≤ Car²/T. Both are ≤ CT^{ε_1}ar²/T = CT^{ε_1}ϖr²/(λT); this is small against ϖr exactly for r ≤ T_2 = λT^{1−3ε_1}. That is why the second level ends at T_2. Beyond T_2 nothing is known about E∩B(0,T/8), and only its mass is used: for |x| < r and |y| ≥ T_2T^{−ε}/2 take |y_{N_2}−b_2| ≤ 2|y|, so K(x−y)·∇Ψ(x) ≥ −Cw|y|^{−s}. The sum is ≥ −CwM(T_2T^{−ε})^{−s}, and with M = ϖt_2^{s+1}
wM(T_2T^{−ε})^{−s} = wϖ·(t_2²/(λT))·(t_2/(λT))^{s−1}·T^{3sε_1+sε} ≤ wϖ(t_2²/(λT))T^{−(s−1)ε_*+3sε_1+sε}.
This is below the admissible error Cwϖr²/(λT). Regime F and s > 1 are used here, nothing else. In the mean potential these charges enter only through u(y,2^i) ≤ M2^{i(1−s)}, 2^i ≥ R_* ≥ t_2.

**7.2 R5: how en′ is absorbed.** For typical y: P(y) ≤ Λ_*{en′(y,64λ)^{1/2}+H_λ(y)}, Λ_* = T^{C(s)δ}. In [R4] en was estimated by the mass M and P itself at the radius 8r. Here en′ is absorbed at the same scale. With u = u(y,128λ), en′^{1/2} ≤ κen′/u+u/κ. The function en′(y,64λ)/u is at most 2^{s−1} times the mean of P over B(y,64λ) with the density 1/μ(B(x,64λ)) at x; Fubini and f(y) ≤ 2f(x) give ∫_Yf en′/u dμ ≤ 2^s∫fP dμ. So ∫fP ≤ (4/3)Λ_*{Cκ∫fP+Cκ^{−1}∫fH_λ}+(4/3)∫_{E∖Y}fP, and κ = c/Λ_* closes the estimate with the loss Λ_*². It is decisive that Λ_* is a small power of T: δ can be chosen after everything else, since C(s) does not depend on δ. Points outside Y stay on the right side with the factor 2; no property of f is lost there. In the local equation only pairs with |x−x′| < 8R ≤ 64λ and the field of the other charges occur, so the truncation of the potential costs nothing.

**7.3 R6, 2.2: |q′| is absorbed.** Let X = |q′|R and 𝒫 = MR^{1−s}+RG. At a scale ρ ∈ [T^{−ε/4}R,R/8] with μ(B(0,4ρ)) ≤ T^{ε/16}μ(B(0,ρ)) the momentum identity and (2.1) give
X ≤ CT^{ε/16}{T^{ε/4}(T^{Cε}𝒫+T^{−ε/2}X)+T^{sε/4}MR^{1−s}+RG}.
The factor T^{−ε/2} in front of X comes from λg(y,λ) with λ = T^{−ε}R, after a loss T^{C_0δ} ≤ T^{ε/4}. It beats T^{ε/16+ε/4}. So X ≤ T^{C′ε}𝒫. No smallness of q′ is assumed; for regime D this gives a new bound of q_{L_1} at the scale t_3, where Theorem C is not available.

**7.4 The chain of scales and the count.** Let 𝒬(R) = (en_R(4R)+H_R²)^{1/2}. Up to factors T^{ε′}:
- regime D: 𝒬(t_3) ≤ Mt_3^{1−s}+t_3·at_3²/T = 2P_3, P_3 = at_3³/T; rate 1 on [ρ_0,t_3]: 𝒬(ρ_0) ≤ P_3;
- regime F: (NG): 𝒬(h_2) ≤ ϖt_2h_2 = at_2³/T = P_2; rate 1 on [ρ_0,h_2]: 𝒬(ρ_0) ≤ P_2 ≤ P_3;
- last scales, field |x|^{−4}x: 1 ≤ ρ_0^{(s−5)/2}𝒬(ρ_0).

So (at_3³/T)(t²/T)^{(s−5)/2} ≥ T^{−ε′} in both regimes, with t_3^{s+2} = t^{s+1}T and a ≤ C/T. This is one linear inequality for τ = log t/log T, and M = at^{s+1}. The minimum is at a = 1/T, τ = (s²+s−8)/(2(s²−7)); for s = 6: t = T^{0.586}, t_3 = T^{0.638}, ρ_0 = T^{0.172}, M = T^{3.1034}. In regime D no gain on the flat scales is needed, because ρ_0 = t²/T is formed with the smaller radius t of the first level.
*How strong is the input (NG)?* If the inward rate on [h_2,t_2] is A instead of 0+, the exponent stays s/2+3/(s²−7) for A ≤ 3/(s+2) (as the text says), and it is > s/2 if and only if A < 3/s (linear program). With A = 1, which [R5, Lemma 2] gives without H4, the exponent is only (s−1)/2. So (NG) cannot be dropped, but any rate below 3/s would do for the answer to the question.

**7.5 R6, 2.1.** The field |x|^{−κ}x gives the growth rate (s+1−κ)/2 for the density. Positivity for all d is known for κ ≤ 4, κ < s−1. So κ = 4, rate (s−3)/2. For ν = χ_h-cut measures the inner errors are h^{−4}·h·h^s, h^{−3}h^s log and h^s·h^{−3}; they vanish for h → 0 because s > 3. That θ(0,r) need not tend to 0 (integer s) plays no role.

## 8. Order of the constants

g → ε_0 → ε_* ≤ ε_0/2 → ε_4 ≪ ε_* (for (NG)) → ε_2 ≪ ε_4 (Theorem C) → ε_1 ≪ ε_2, 4ε_1 < ε_0 → ε ≤ ε_1/10 → δ ≪ ε (then τ, κ, n_0, b_0 of [R4]) → C_3, Λ → T. The subspaces L_1, L_2 and λ, t_2, h_2 depend on η, but not on ε_1, ε_2, so (NG) for a given ε_4 may choose ε_1, ε_2 inside its proof. β and C of [H4, 3.1] depend on n, s only. Consistent; no constant depends on R, λ, ρ or f.

## 9. Answer to the question of the source; novelty and credit

*Question 10.4 of Jaye–Nazarov.* Given (NG), Theorem R6 answers it with yes for all integers s ≥ 6 and all d ≥ s+2, for all large R and with ε = 3/(s²−7) minus any small number; with [H2] and [R3] for s = 4, 5 and [G2] for s = 2 only the integer s = 3 is left. Theorems C and R5 alone give no answer; they are tools. Not covered: s = 3, and non-integer s > 5 outside (C) (there m-planes, m = floor(s), have to be excluded). The strong form ε = s/2 stays open.

*Novelty.* I made no new search for these three texts; my searches of today for R2 and R4 found no result on Question 10.4 outside this project. The positivity for κ ≤ 4 is from [V]; at the end point κ = s−1 it is due to Eilertsen. New: the closed estimate of R5 at one scale, the second level without positivity, and the count with ρ_0 = t²/T (observation of constructor H, as R6 says).

*Scope.* Derived again: all of R4b, R5, R6, and the arithmetic of [H4, 6.1, 6.2, 7.2, 7.3]. [H4, Sections 3 to 5] were read, but not audited. [V], part (a), was checked numerically for κ = 4 (form_kappa4.py), not proved again.

## Log
- 4:05 AM PT skeleton saved; md5: R4b 1d7088b9771f40c2e3ae1189448e63e7, R5 40fb13cae4cfa6831d1eb1c3441233b9, R6 a1d0d450518eee8a818644a408bb6e18, H4 92d57b5272ebe90fd657587f3f359011
- 4:05 AM PT R4b, R5, R6 read completely once
- 4:10 AM PT H4 read (Sections 1-7). First derivation by hand: R4b (2.1), Lemma 4.1 in terms of the field, Section 3, 6.2-6.6; R5 (a)-(c), Lemma 2; R6 2.1, 2.2, 2.3, 3, 4, 5: logic correct; small points to write down
- 4:11 AM PT form_kappa4.py: 2B >= eta E_p with eta = 1-4/(s-1) for the field |x|^(-4)x in 9 dimensions 7..300 (quotient >= 1.0000, sharp for l -> infinity). count.py: both regimes give s/2+3/(s^2-7) for s = 5, 6, 7, 8, 10, 20; rho_0 < 1 infeasible; rate 3/(s+2) in regime F gives the same exponent. Sections 1 to 4 written
- 4:12 AM PT Sections 5 and 6 written; H4, 6.1, 6.2, 7.2, 7.3 compared, exponents recomputed; (NG) derived from H4 5.1, 5.2 and R4b for R_2 >= 1
- 4:13 AM PT Sections 7 to 9 written; regime F with inward rate A on [h_2,t_2]: exponent > s/2 iff A < 3/s (linear program, s = 6, 7, 8, 10, 20), A = 1 gives (s-1)/2
- 4:14 AM PT report proofread; Case II of R4b checked once more: (s-1)(eps_1+eps_7) <= eps_2/8 < eps_2/2; verdict line made precise. Report finished
