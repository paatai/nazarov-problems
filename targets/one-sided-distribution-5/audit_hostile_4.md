Curated by Paata Ivanisvili

# Hostile audit of N130, text `n130_C4_audit_version.md`

Started: 2026-12-30 10:58 PST. Hostile auditor (same as for the texts n130_5, n130_5b, n130_C3). No other report on this target is read.

## 0. Verdicts (filled at the end)

* **Theorem N: VALID WITH FIXES.** Two small gaps in the statement and proof of Step T (F1, F2 in Section 2, complete texts there); after them every step is correct. It depends on Theorem J (audited by me: valid) and on Section 6 of [3A] (through it on N134).
* **Corollary O: VALID** (from Theorem N as fixed); it is far from the full strength of Theorem N, see Section 3.
* A1 can be used (the conditions on X disappear, and 7 becomes 3). A2 is contained in Theorem N (case N = 1), but its idea improves Corollary O (Section 3, O+).

## 1. Table: step - what I checked - result

| step | what I checked | result |
|---|---|---|
| Step J | "level m" is hypothesis 1. of NL (norms <= e^{-m}); 2., 3. of NL for abs(x) >= R/2; conclusion m/6 with the *original* sets cut at -2R (no enlargement) | quoted correctly |
| Step T (i): use of X_* in [3A] | all places where X_* occurs were listed: definition of the columns, (6.a), Prop. 7 (X >= 2.4*10^7 kappa a), last line of Prop. 12, and Section 7 (inner part, not used here). So X_i = 2^i Y is allowed if Y >= 2.4*10^7 kappa a | correct |
| Step T (i): number of columns | column i = [-2^{i+1}Y,-2^{i-1}Y] meets (-2^{J'-1}Y,0) in positive measure only if i <= J'-1: at most J' columns, counted from Y outwards; J enters Section 6 of [3A] only through (6.a) and (1.2) | correct |
| Step T (i): conditions | (1.2) of [3A] with log(2+m) in place of log m: c_2 <= 0.9 c_0; T1 with E' bounded: I = J' | correct |
| Step T (ii) | G = beta F, abs(G) <= abs(F), norm e^{-m}+e^{-0.95m} | correct |
| Step T (iii) | (i) for G^#: the roles of a and b are exchanged | **hypothesis Y >= 10^9 b log m is missing (F1); the cut-off theta depends on the level (F2)** |
| Step T, levels | 0.95*0.94 = 0.893; result 0.88m | correct |
| Lemma 1 | alpha: shift g_0 <= R/100; beta: r_0 = N_0/(lambda Y) <= u_s/20 as Y^2 >= C m log m; first term: frequencies <= -0.95 u_s < -v_{s+1}; second term 0; P Gamma_s g = P g + O(e^{-m}) for *every* g with norm <= 1, so the factors s = 1,2,... are cancelled one after the other | correct |
| start of Section 4 | 7^N <= M; J a b <= 7M_*/log^5 M; M_* >= log^5 M/7; a, b <= M | correct |
| intervals | joining at gaps of < 12 integers gives q_{l+1} <= p_l-13; total <= J+11(N-1) <= 13J since N <= J; cutting at n_0 loses no critical scale (critical means 2^i >= M^3) | correct |
| (J_l) | points with abs(x) >= 2^{q_l+1} of the present sets have scales in [q_l+1,p_{l-1}-1] (l = 1: >= q_1+1): not critical; the present sets are subsets of E, Sigma, so no new critical pairs | correct |
| window after the losses | M_* <= m <= M, so [delta m/abs(x), m^3/abs(x)] is contained in [delta M_*/abs(x), M^3/abs(x)] for every step: the definition with M_* and M^3 is the right one | correct |
| (T_l) | sets in (-2^{q_l+10},0) = (-2^{J'-1}Y,0); J' = q_l-p_l+11 <= 143J; J'ab log^2 M <= 1001 M_*/log^3 M; Y >= M^3 | correct (with F1: b <= M) |
| levels | (1/6)^{N+1}(0.88)^N 7^{N+1} = (7/6)(1.0267)^N > 1 | correct |
| measure bounds | E, Sigma are only cut, never enlarged; a, b are bounds for all steps | correct |
| order of the cut-offs | all cases (J after T, T after J, T after T, final J) give v_{s+1} <= u_s/2; u_s >= M^3/2 | correct |
| own simulation | 200000 random configurations (N <= 7, random intervals, X): joining, supports, J', levels, order of the cut-offs, hypotheses of J and T: no violation; smallest level/M_* = 7/6 | consistent |
| F -> f | gamma(D)gamma f - f; 2N+1 factors; (log M) e^{-M_*} -> 0 since M_* >= log^5 M/7 | correct |
| inner part | J_0 = 20+5 log M >= 16+4.33 log M; J_0 a b' log^2 <= C log^4 M * 7M_*/log^5 M = C M_*/log M; b' -> inf, M_*/b' -> inf | correct |
| order of the limits | N may depend on M; all constants (M_1, M_2, c_2, c_0, c_1) are absolute and M_* -> inf, so "M large" is uniform in N; f is fixed | correct |
| Corollary O | 7^N <= M^{1.95 theta/5} = M^{0.39 theta}; M_* >= M^{1-0.39 theta}/7 >= M^{1-theta/2}: the S(M,N)-critical scales are among the n_c scales; J = max(1,N); M^{1-0.61 theta} log M <= M/log^5 M; M_*/50 >= M^{1/2} because theta < 1 | correct; N is chosen after n_c, no circle (N = n_c, then M_*, then the critical scales, which are fewer) |

## 2. Issues, with the complete text of every fix

**F1 (to be fixed; Step T, statement).** In part (iii) claim (i) is applied to G^#, where Sigma' (measure <= b) plays the role of E'. Proposition 7 of [3A] then needs Y >= 2.4*10^7 kappa b, which is not among the hypotheses. *Fix.* In Step T replace "Y >= 10^9 a log m" by "Y >= 10^9 max(a,b) log m". In part (iii) add: "Here the first column needs Y >= 2.4*10^7 kappa b, which holds." In (T_l) of Section 4 replace "Y >= M^3 >= 10^9 a log M" by "Y >= M^3 >= 10^9 max(a,b) log M, since a, b <= ab <= M".

**F2 (to be fixed; Step T, proof).** The cut-off theta of Lemma 2 of [3A] is built with N_0 = ceil(8M), M the level. In (iii) the level is 0.94m, so claim (i) as quoted gives the smallness of theta_Y(D)G for *another* function theta, while F' = beta(D)[beta F] uses the same beta twice. *Fix.* Add at the end of (i): "The number N_0 in Lemma 2 of [3A] need not be ceil(8m). For a function of the level m' the proof there uses only 8m' <= N_0 <= 9m' (N_0 <= 9m' for R_X <= S_X/24, and N_0 >= 8m' for the part abs(s) > R_X in Proposition 5 and for the terms e^{-N_0} in Proposition 8); kappa = 1+log N_0. We take N_0 = ceil(8m) for the level m in (i) and for the level m' = 0.94m in (iii); this is allowed, because 8m' <= ceil(8m) <= 8.52m'+1 <= 9m' for large m. So the function beta is the same in both variables." (Alternatively allow two functions beta, beta~ of the same type; Lemma 1 does not change.)

**F3 (cosmetic).** Header: Theorem J is no longer "not yet audited". Lemma 1: say that P Gamma_s g = P g + O(e^{-m}) holds for all g with norm <= 1 (this is what allows the cancellation one after the other). Section 1: "N intervals ... with J elements altogether" - the intervals may contain non-critical scales; this freedom is what makes O+ below possible.

No fatal issue.

## 3. Can A1 and A2 be used? (complete proofs, mine, not audited)

**B1 (A1: no condition on X).** By A1 (report on the third text, Section 3) Step J holds without log_2(X'/R) <= e^{m/50}, for arbitrary measurable E', Sigma' in R_-. In the proof of Theorem N the condition on X is used only in (J_l). If the present sets are not contained in (-2^{q_1+10},0) (in particular if they are unbounded), (J_1) is applied and makes them bounded; Step T is used only afterwards. For N' = 0 the final step J is applied whenever the sets are not contained in (-2^{n_0+12},0). So *"E, Sigma in (-X,0), log_2 X <= ..." can be deleted in S(M,N), in Theorem N and in Corollary O*: the "mild tail condition" disappears. Also in (1.1) only abs(E cap (-2^{q+3},0)), abs(Sigma cap (-2^{q+3},0)) are needed, q the largest element of the N intervals (q = n_0 if N = 0), if one applies (J_1) (for N = 0: the final step J) in any case; the number of the steps J is still at most N+1, and a, b are needed only from then on.

**B2 (A1: 3 in place of 7).** The estimates of A1 give more than was stated there: sum (eta_n+e_n) <= C Lambda^2 e^{-m} <= C e^{-0.952m}; the interpolation in Prop. 6' costs C k^2 e^{0.0392m}; so sum gamma_n <= C k^2 e^{-0.91m}, Prop. 8' holds with e^{-0.45m}, and Theorem J with the level 0.44m in place of m/6 (4e^{-0.45m}+e^{-m} <= e^{-0.44m}). Since 0.44 > 1/3 and 0.44*0.88 = 0.387 > 1/3, the level after N+1 steps J and N steps T is >= 3^{-N-1}M. So *Theorem N holds with 3^N J(1+abs(E))(1+abs(Sigma)) <= M/log^5 M and with M_* = 3^{-N-1}M in the definition of the critical scales* (the proof does not change: 3^N <= M, J a b <= 3M_*/log^5 M). (With k = [nu M], A = e^{C/nu}, delta = delta(nu), and smaller c_2 every number > 2 is possible; 2 is the limit of the method, as Section 6 of the text explains.)

**A2** is the case N = 1 of Theorem N (one interval [n_0, 1.45M^t+2], J about M^t), up to a constant factor; it gives nothing new for Theorem N. But the same idea, J may be a power of M, improves Corollary O:

> **O+.** *Let 0 < theta < 1, 0 <= s < theta, 0 < eta < 1, 0 < c < min(eta, theta-s)/log 3, f in L^2(R), f not 0, norm(f) <= 1. For all M >= M_f and all measurable E, Sigma in R_- with int_{R_- \ E}abs(f)^2 + int_{R_- \ Sigma}abs(f^)^2 <= e^{-2M} and (1+abs(E))(1+abs(Sigma)) <= M^{1-theta} there are at least c log M integers i_1 < i_2 < ... with i_1 >= M^s, 2^{i_1} >= M^3 and i_{j+1}-i_j >= M^s, such that for each of them E or Sigma contains x, y with 2^{i_j} <= abs(x) < 2^{i_j+1} and delta M^{1-eta}/abs(x) <= abs(x-y) <= M^3/abs(x).*

*Proof.* Let S_c be the set of all integers i >= max(M^s, 3 log_2 M) with such a pair. Suppose that for a sequence M -> infinity there are not c log M such integers. Choose i_1 = min S_c, i_{j+1} = min{i in S_c: i >= i_j+M^s} as long as possible; this ends after n < c log M steps, and S_c is contained in the union of the n intervals [i_j, i_j+M^s). Together with [n_0, max(n_0, ceil(M^s))] and after joining intervals that meet, these are N <= n+1 disjoint non-empty intervals of integers with J <= (n+1)(M^s+2) elements. Put M_* = 3^{-N-1}M >= M^{1-c log 3}/9 >= M^{1-eta} for large M, since c log 3 < eta. So every critical scale in the sense of S(M,N) lies in one of the N intervals. Moreover 3^N J (1+abs(E))(1+abs(Sigma)) <= 3 M^{c log 3}(c log M+1)(M^s+2) M^{1-theta} <= M/log^5 M for large M, since c log 3+s < theta. By Theorem N (with B1, B2) f = 0, a contradiction. []

For s = 0, eta = theta/2 this is Corollary O with 0.45 theta in place of theta/5 and without the condition on X. For s > 0 it says that the critical lags of a counterexample to (c) (theta < 1-1/p-1/q) occur in at least c log M groups of scales that are separated by factors 2^{M^s} in r, and reach beyond r = exp(c' M^s log M). (With 7 in place of 3 and with the old condition on X the same proof works from the text as it stands; then c < min(eta,theta-s)/log 7.)

## 4. The points that decide the validity (own derivation)

1. *The sets are never enlarged.* Step J and Step T end with the original exceptional sets, cut at -2R or -Y. So measures, critical pairs and the definition of the critical scales survive all steps; only the level changes. The level m stays in [M_*,M], and for each such m the window [delta m/abs(x), m^3/abs(x)] is contained in [delta M_*/abs(x), M^3/abs(x)]. This is why the definition with M_* (below) and M^3 (above) is right for all steps.
2. *Additive against multiplicative loss.* A group of J' columns is removed at once by Section 6 of [3A]; its loss is a small multiple of m as long as J' ab log^2 m <= c_2 m, whatever J' is. Each noncritical range costs one factor (6, or 2.3 with A1), whatever its length is. So the total loss is (constant)^N, N the number of changes, and (1.1) is what is needed at the lowest level M_*.
3. *The composition of 2N+1 cut-offs is one cut-off.* A later cut-off lies strictly inside of the earlier one (v_{s+1} <= u_s/2) and is local in the other variable up to u_s/10; so P Gamma_s = P up to e^{-m}. Hence F -> f although about log M operations were made.

## 5. What remains open after this text

* (a), (b), (c) for sets whose critical scales form more than c log M groups that are far apart (O+). For a counterexample to (c) this is necessary for all large M, not only for a sequence.
* Every improvement of the factor per noncritical range from a constant to 1+o(1) (loss o(m)) would enlarge the number of the groups that are allowed; with loss m^{1-c} per range one could pass M^{c'} groups. With an energy form this seems impossible (noise e^{-m} in f gives e^{-m/2} for norms) [heuristic].
* Known examples: no conflict. Combs have one group of critical scales (N = 1, J = number of the occupied scales up to a constant), and products >= c M^2.

Not checked: the proofs in Sections 4-6 of [3A] themselves (audited elsewhere); I checked how X_*, J, a, b, N_0 enter there.
