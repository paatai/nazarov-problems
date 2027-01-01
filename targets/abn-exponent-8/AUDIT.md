Curated by Paata Ivanisvili

# targets/abn-exponent-8: audit record (problem N131, results of 31 December 2026, version 7c of the sheet)

Levels of a blind reconstruction: 1 = from the statements alone; 2 = also with a list of the main steps. All readers are automated readers. N131 stays **partial**: the inequality kappa(E,Sigma) <= pi|E||Sigma| for all pairs of finite unions (question (A) of the sheet) is open. Notation of the texts: S, T for E, Sigma; Q_T = the Fourier multiplier 1_T; lambda_0 >= lambda_1 >= ... = the eigenvalues of P_SQ_TP_S.

## Part A (A_theorem_A_blind): blind reconstruction of Theorem A of "finite unions are enough"
Theorem A (scales in [T^{-2/5},T^{2/5}]) is a step in the proof of kappa* = kappa_fin; text: `../abn-exponent-7/A_all_sets/ASSEMBLY_FINAL_B.md`, Part I, with its hostile audits there. The blind reading was open in one inequality when version 7b was published.

| Report | Result |
|---|---|
| assembly3_thmA_blind_reconstruction.md (first reader; Parts 1, 2: 30 and 31 December, Part 3: 31 December, 03:39 PT, corrected 03:46 PT; Part 4: 03:50 PT) | Theorem A PROVED, level 2, under (FC): own reductions (Part 2), own proof of the accounting step (Part 3: Theorem B, Proposition 4); Part 4: the proof of the second reader read line by line, correct, no gap |
| thmA_I1_blind_second_reader.md (second reader, 31 December, 03:40 PT) | Theorem A PROVED, level 2, under (FC): the reductions of the first reader checked (one small correction in the iteration), an own proof of the accounting step (Theorem 1, Proposition 2) |

*Version.* From the first publication until 11:51 PT on 31 December 2026 this folder had the state of 03:40 PT of the first report. There the last iteration still had the choice e_j = εR_j^(−1/2), which does not work with this proof; the second reader had found this ("one small correction", above). The final version takes e_j = ε/log R_j, has the final table at the beginning, and has the cross-check of the other proof as Part 4.

Both proofs of the accounting step give a weaker statement than S4 of the text; it is sufficient. Both readers quote Nazarov's theorem and the published theorem "reductions", (i), and have the hypothesis (FC) with pi; the version with kappa_fin (Theorem K) has two hostile audits and no blind reconstruction.

## Part D (D_determinant): all eigenvalues together
Text: `DETERMINANT_v2.md` = H_D1_reflection.md (audited, md5 d597468da2c2f84779efd75553110ff7) with the fixes F1, C2, C3, C4 of the hostile audit, marked [FIX ...].

| Statement | Hostile audit (reports/D1_audit_hostile.md) | Blind reconstruction (reports/D1_blind_reconstruction.md) |
|---|---|---|
| Theorem 1: for finite unions S, T and an interval J with |J| = |S|: D(S,tT) <= D(J,tT)+o(t^2), t -> oo, where D(S,T) = -log det(1-P_SQ_TP_S) | VALID relative to the reflection theorem; in Lemma 2 the factor is 1+Ct^{-3}, the statement (2.1) was corrected (F1); C2 to C4 are cosmetic | PROVED, level 1, from three facts that were given: simple bounds, the reflection theorem and the gluing statement of `limit_theorem.md` |
| Corollary (D1): D(S,tT) <= (pi^2/8)(|S|t|T|)^2(1+o(1)) for all finite unions, with equality for two intervals | VALID | PROVED, level 1 |

*Source that is used:* the reflection theorem and the estimates of `../abn-exponent-4/R_reflection/limit_theorem.md` (with one hostile audit and a blind reconstruction at level 2 there), and the known asymptotics of D for two intervals. No computer.

*What it does not give.* The exponent of C(S,tT) is the growth rate of the largest factor 1/(1-lambda_0) of the product of all numbers 1/(1-lambda_k). The logarithm of this factor is one term of order t in the sum D, and D is of order t^2. The step from the determinant to this factor is missing. Remark 2 in the text: for finite values of |S||T| the inequality D(S,T) <= D(J,T) with the same T is false in general; only the leading order is claimed.

## Part Q (Q_one_interval): one interval, another short proof
Text: `ONE_INTERVAL_v2.md` = Sections 1 and 2 of exact_flow_C.md (audited, md5 3b66e10e1cc6be76f21d4f86735e2a36) with the fixes 1 to 3 of the hostile audit, and a second proof (Section 3).

**Credit.** The sharp theorem for one interval is Theorem 1.1 of L. D. Abreu and M. Speckbacher, arXiv:2607.19192 (July 2026, unrefereed), the conjecture of Donoho and Stark: two intervals are the extremal case. So the exponent pi for these pairs is not new. The text gives another short proof of the exponent, with an explicit constant and a weight.

| Statement | Hostile audit (reports/exactflow_audit_hostile.md) | Blind reconstruction (reports/exactflow_blind_reconstruction.md) |
|---|---|---|
| Theorem 2: S an interval, T a finite union: int over R minus S of |F|^2 >= int_T |F^|^2 e^{-2 pi|S|u} >= e^{-pi|S||T|}||F||^2 for all F with F^ = 0 outside T | VALID; the auditor wrote out the second proof (finite propagation speed) | PROVED, level 1 |
| 1-lambda_0(S,T) >= e^{-pi|S||T|} if S is a bounded interval and T is measurable with |T| < oo, or the other way round | VALID WITH FIXES: two lines for measurable T were missing; they are in the text [FIX 1] | the case of finite unions; the approximation is in the audit |
| C <= 2e^{pi|E||Sigma|} (Section 4) | follows from the line above | - |

A remark in the working text, that the comb function u_T can take the place of u, is **wrong** for N >= 4 components (counterexample in the audit, Section 2) and was removed [FIX 2]. The Sections 3 to 6 of the working text (conjectures for sets with gaps) are not published here.

*Note (31 December 2026, 20:49 PT).* Section 6 of the report names two of these conjectures, (LY) and (BF). As exact inequalities both are numerically false for some pairs of sets with gaps: part L, note on Section 0 of `GAPS_audited.md`.

## Part P (P_common_peak): a common peak of the components [version 7d]
Text: `COMMON_PEAK_v2.md` = H_common_peak.md (audited, md5 6863a81589d946c1cbae64ca097dc021) with the fixes of the hostile audit, marked [FIX ...].

| Statement | Hostile audit (reports/peak_audit_hostile.md) | Blind reconstruction (reports/peak_blind_reconstruction.md) |
|---|---|---|
| Theorem 1: T = two intervals of equal length, S any finite union: eps(S,T) >= lambda_0(S,T)(2 pi alpha h)^2/(16|S||T|) eps_{n'}, n' = (|S|+Mh)|T| | VALID | PROVED, level 1 |
| Theorem 2: if F^(w) = sigma_j e(-cw)p(w) on the pieces T_j of T, p >= 0 (common peak at c), then eps >= (1-eps) Delta(eta)^2/(N^{N+2}|S||T|) eps_{n'} | VALID | PROVED, level 1; also the consequence for fixed shapes with touching pieces |
| Theorem 3: the hypothesis holds if S is symmetric and T is optimal for S; so the bound holds for every T' with |T'| = |T|; form with K = min(M,N) if both sets are symmetric and optimal for each other | VALID WITH FIXES | PROVED, level 1 ((a) and (c)) |
| Lemma E: for bounded S and every tau > 0 there is an optimal T with |T| = tau (a finite union up to a null set) | the proof is by the auditor; checked step by step by the second reader of the sheet | not in the list of statements |

**Comparison with older results.** Theorem 1 is weaker than the exact inequality of `paper/abn-two-intervals` (two intervals of equal length at any distance against every measurable set: eps(S,T) >= eps_{|S||T|}); it is not on the sheet. The formula on the sheet is the form (c) of Theorem 3 with N = K.

**Second reader (04:35 and 04:41 PT):** the item on the sheet and the whole text of part P; 8 + 12 points, all carried out (among them: the largest eigenvalue is simple if T is optimal for S, so the condition holds for every maximizing function; what is missing for question (A) are three things, not two).

**Sheet, theorem on the gaps (version 7d).** The three new sentences after this theorem are an elementary consequence of its part (ii) (part D of `abn-exponent-4`, valid, blind level 1): log cot(pi/(4(1+x))) <= (pi/2) log(1+x), because sin(pi z/2) >= z on [0,1]; so kappa(E,Sigma) <= pi|E|(h_1+h_2(h_1+h_2)/(2g)). Checked by the second reader. A direct proof of this bound has been in Section 3.4 of the sheet since 30 December (the balance).

**What it does not give.** No new class of pairs for question (A): the number of components of an optimal set is not bounded, and that pairs in which each set is optimal for the other one are symmetric is only a conjecture with numerical evidence (Section 5 of the text); by later computations it is false (second note below).

**The symmetry conjecture (5.1), later numbers (added on 31 December 2026, 19:05 PT; numerical, no proof).** The evidence in Section 5 of the text is for n = |S||T| = 2 and 4, and for pairs in which each set is a level set that belongs to the other one: S = {|F_0| > a}, T = {|FT(1_S F_0)| > b}. This is necessary if each set is optimal for the other one, but it is not sufficient. For n = 5, 6 and 8 the author of the text found such pairs without symmetry in the same night (private text of 04:30 PT). Example, n = 6: S = (0,.330332) u (.400870,1.070538), T/6 = (0,.669668) u (.740206,1.070538), eps = 2.1272e-4. Neither set is symmetric; the values of |F_0| at the four ends of S agree to 4 digits, and so do the values of |FT(1_S F_0)| at the four ends of T (computed again with another program). **This does not contradict (5.1):** in the example an interval of length 6 is a better partner for S (eps = 1.58e-5), and in each of the 22 unsymmetric pairs in the author's two lists (n = 5: 1, n = 6: 8, n = 8: 13; some occur more than once), and in 8 more from a new run for n = 6, one of the two sets has a better partner (computed for this note). For n <= 4 all pairs of level sets that were found are symmetric (author: 426 pairs that are not two intervals, n = 1.5, 2, 3, 4; his program was run again with other starts for this note: 383 pairs). So a proof of (5.1) has to use more than the equations at the ends of the intervals. Theorems 1 to 3 and Lemma E do not use (5.1).

**Second note on (5.1) (added on 31 December 2026, 20:25 PT; numerical, no proof): as it stands (5.1) is numerically false, and the sentence on n <= 4 in the note above is no longer true.** The author's program was run once more, unchanged, with 16,331 random starts (2 to 4 intervals in each set, n = 1.5, 2, 3, 4 or random between 1.5 and 4). Of the limits 4,788 are not two intervals, and 8 of these are not symmetric: n = 2.3718, 2.6720, 2.7398, 3 (twice), 3.1317, 3.6793, 3.7217. In four of them one of the two sets has a better partner; the gain is small, .04 to .8 percent of eps. In the other four no better partner was found, neither for S nor for T. Three of them:

| n | intervals in S, in T | symmetric | eps | eps of two intervals with the same n | starts that end at the pair: partner of S, partner of T | smallest eps found with a symmetric set in the place of the unsymmetric one |
|---|---|---|---|---|---|---|
| 2.7398 | 5, 4 | T only | .1198592 | .00236 | 282 of 300, 240 of 300 | .126032 |
| 2.3718 | 11, 4 | T only | .1772393 | .00676 | 262 of 300, 263 of 300 | .179220 |
| 3 | 6, 9 | S only | .1129338 | .00111 | 280 of 300, 289 of 300 | .164190 |

The ends of the intervals and the check are in `P_common_peak/code/unsymmetric_pairs.py`, a separate program with the exact kernel: S and T are superlevel sets that belong to each other (the values at the ends agree up to 10^-5, no point of a grid of 6001 points is on the wrong side), and the search for a better partner starts from an interval, from random unions of 1 to 8 intervals, from level sets of random functions, and from the pair with moved ends. The fourth pair (n = 3.6793, 15 and 8 intervals, only T symmetric, eps = .07605) was tested with fewer starts, 44 for T and 27 for S. First example: S = (0,.2276159) u (.4255368,.6309167) u (.7096209,.8410879) u (1.0818337,1.3266240) u (1.5217269,1.7124736), T/n = (0,.2591187) u (.6849064,.9257877) u (1.0011653,1.2420465) u (1.6678342,1.9269529).

So it is not enough for the symmetry that each set is optimal for the other one. What (5.2) and the sheet need is less: the symmetry of a pair with the smallest eps for given n. The examples say nothing against that, since their eps is 26 to 102 times as large as for two intervals. No theorem uses (5.1).

## Part L (L_short_components): short components, two texts with both checks that are contained in older theorems [added on 31 December 2026, after the hunt]
The two texts were written and checked on 31 December, 04:32 to 04:58 PT, and had been left out here. **They give nothing beyond the sheet, version 7d**; they are recorded because their proofs are complete and independent of the older ones. Notation: l_1 >= l_2 >= ... = the lengths of the components of T, S any finite union, A(S,T) = kappa(S,T)/(2 pi).

| Statement | Text | Hostile audit | Blind reconstruction | Contained in |
|---|---|---|---|---|
| **Theorem L (layers):** 2A(S,T) <= l_1\|S\|+\|S\|\|T\| max_{k>=2} l_k/g^(k), where g^(k) is the smallest total length of gaps between two neighbours among the k longest components; so short components far from the longer ones cost little, in any number | `LAYERS_audited.md`, Section 1 (md5 8741de05e818cd877331f4a1827e745b) | VALID WITH FIXES: two gaps, in the mass balance and in the passage to the levels, are closed with complete proofs in Sections 2 to 4 of `reports/layers_audit_hostile.md` | PROVED, level 1, in the stronger form 2A <= \|S\|{l_1+(l_1+l_2) rho/2}, rho = max l_k/g^(k) | the theorem on dust, (ii), of the sheet, for single components (part L of `../abn-exponent-4`), see below |
| consequence: T = an interval J and pieces of length at most del with gaps at least d: 2A <= (\|J\|+del\|T\|/d)\|S\| | the same | VALID for \|J\| >= del | PROVED for \|J\| >= del, false without this condition | the same |
| **Theorem 4 (gaps):** 2A(S,T)/(\|S\|\|T\|) <= l_1/\|T\|+l_2/g, g = the smallest gap (N = 2: l_2/(2g)) | `GAPS_audited.md`, Section 4 (md5 a202ded71869c1c353ef5015360ea9d3) | VALID WITH FIXES (two repairs, written out), with the better constant l_2(l_1+l_2)/(2g\|T\|) for every N | PROVED, level 1, with the same better constant for every N | the simple bound on the sheet, Section 3.4, and Theorem 1 of part E of `../abn-exponent-4` |
| **Comparison theorem** (Talenti's type, for (-d^2/dx^2)^{1/2}): if f >= 0 is continuous, f = 0 off S, and the integral of (-d^2/dx^2)^{1/2}f over {f > s} is at most tau\|{f > s}\| for all s > 0, then max f <= tau\|S\|/2 | `GAPS_audited.md`, Section 1 | VALID; without the regularity assumptions of the text | PROVED, level 1, also without them; own proof | not on the sheet; a tool, nothing on the sheet uses it. Earlier statements were not searched |

*Why Theorem L is contained in the theorem on dust.* Take the single components as K_1, K_2, ..., with s_i = l_i, and r = max_{i<j} l_j/d(K_i,K_j). The longer component that is nearest to K_j is its neighbour among the j longest, so d(K_i,K_j) >= g^(j) for all i < j, and r <= rho. By (ii) (s_1-s_2, beta) is an admissible pair with beta = sqrt(l_2(1+r)(l_2+rl_1))/2, that is A(S,T) <= (l_1-l_2) max u_S+beta|S|; since max u_S <= |S|/2, 2A <= |S|(l_1-l_2+2 beta), and 2 beta <= l_2+r(l_1+l_2)/2 by the inequality of the means. So 2A <= |S|{l_1+r(l_1+l_2)/2}: the stronger form of the blind reader.

*Integrator, 31 December 2026, noon:* read the blind proof of Theorem L line by line and derived its steps, no error found; checked the reduction above by hand. The blind proof of Theorem 4 and of the comparison theorem was not read again. *Not audited:* Sections 2 to 4 of `LAYERS_audited.md` (numbers; their programs are not here) and the numerical statements in Section 5 of `GAPS_audited.md`. *Only relative to the limit problem:* Sections 2 and 3 of `GAPS_audited.md`; the hostile auditor calls Theorem 3 there conditional. No label and no statement on the sheet changes; question (A) stays open.

**Note on Sections 1 and 5 of `GAPS_audited.md` (added on 31 December 2026, 20:25 PT; not audited): the condition (FLUX) is false for general pairs.** Section 1 of the text reduces the inequality 2A(S,T) <= |S||T| for a pair to the condition (FLUX) for f = a and tau = |T|: for every s > 0 the integral of (-d^2/dx^2)^{1/2}a over {a > s} is at most |T||{a > s}|. The reduction is right, and the condition holds if T is an interval or two equal intervals (Sections 1 and 2). For general pairs Section 5, (2), has numerical evidence for it. In the same night the author showed in two private texts that it fails for some pairs:
- *By hand, in the limit problem (05:11 PT; followed step by step for this note).* T = a long and a short interval with a tiny gap g and hull of length 1; S = an interval of length 1 and, far away, a comb of many bars of length 1/2 with period 1. The comb makes the gap free, so A(S,T) >= 1/2-g/4. But (FLUX) for all s > .29 would give A(S,T) <= 1/2-.4g up to smaller terms.
- *Numerically, in the limit problem (06:40 PT).* T = two intervals of lengths .985 and .015 with the gap g = .002, S periodic, with bars in one part of the period and an interval with very fine gaps in the other part. For the level sets that contain 10 to 50 percent of S the integral is |T|(1+cg)|{a > s}| with c between .54 and .63 (the author's program, run again for this note on two meshes). Here also the mean over s with the weights from the proof of Theorem 1, which would be enough for the inequality, is larger than |T|, by about .1g.

These pairs are no counterexamples to 2A(S,T) <= |S||T|: in the first one the comb needs about 60 bars, so |S||T|/2 is at least about 15, while A(S,T) is about 1/2. They show that the inequality for general pairs does not follow from (FLUX). Nothing changes for the theorems of the text: in Theorem 1 the condition is a hypothesis, Theorem 2 and the conditional Theorem 3 prove it for the functions that they use, and Theorem 4 does not use it.

**Note on Section 0 of `GAPS_audited.md` (added on 31 December 2026, 20:49 PT; numerical): the slope bound that "survives" there is false for general pairs.** Let S_s = {|phi| < s} be the flow along Boole's map phi of S, |S_s| = 2s, and E(s) = log(1/eps(S_s,T)). Section 0 says that the bound E' <= 2 pi|T|, called (BF), survives; the largest quotient in its tests is .997. For general pairs the bound had been refuted before: remark (b) in the section "Remarks on two general sets" of the sheet, and "R_1 <= 1" in `../abn-exponent-2/AUDIT.md`. The pair is

S = (-1.4583,-.2362) u (-.2358,.7634) u (.7641,1.4583), T = (-1.4578,.0005) u (.0006,1.4578), |S||T| = 8.5.

| Quotient; the bound says <= 1 | this pair | S and T exchanged | two intervals, same \|S\|\|T\| |
|---|---|---|---|
| E'/(2 pi\|T\|): all ends of S move along the flow | 1.0267 | .7223 | .98 |
| (\|F(a)\|^2+\|F(b)\|^2)/(2 pi\|T\|eps): only the two outer ends a, b of S move; F = the top function, norm 1 | 1.0269 | .7219 | .98 |

The second line was computed for this note. So the same bound for the two outer ends is false, too, and with it the condition (LY) of the working text for part Q, from which it would follow (Section 6 of the report on part Q). `L_short_components/code/slope_pair.py` computes both numbers from F and as difference quotients. The program with 40 digits, `../../paper/abn-two-intervals/code_audit1/sheet_b_40_digits.py`, gives the same first number, and with one more line the same second one.

*What this does not touch.* No theorem of this folder uses these bounds. The pair is no counterexample to the inequality in question (A): eps = 1.45e-7, while e^(-pi|S||T|) = 2.5e-12. The condition R_1+R_2 <= 2 of remark (b) on the sheet stays open; here the sum is 1.749. It is also open whether the two bounds hold up to a factor that tends to 1 for |S||T| -> oo and bounded numbers of components; this would be enough for question (A).

**Note on Sections 2 and 3 of `LAYERS_audited.md` (same date; not audited).** The line "Not audited" above calls Sections 2 to 4 numbers. Section 2 also has an inequality: 2A(S,T) <= (8 hcap T)^(1/2) theta (1+zeta(T))|S|, quoted from a text that is not in this repository. It is by hand, for the limit problem, relative to the theorem of part D, and for one of its steps no second reader is recorded. The constants in Section 3 rest on it and on Theorem L. They are weaker than what follows from the sheet. Fill all gaps of Sigma that are shorter than a suitable g. If at most two components are left, use the theorem on two intervals, (a) on the sheet, otherwise (ii) of the theorem on the gaps. This gives kappa(E,Sigma) <= c pi|E||Sigma| for all finite unions E, with the following c (`L_short_components/code/few_components.py`, rounded up):

| Components of Sigma | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| c, from the theorems on the sheet | 1.12 | 1.19 | 1.27 | 1.34 | 1.41 | 1.46 |
| Section 3 of the text (lower bounds for the constants of its method) | 1.331 | 1.434 | 1.457 | 1.491 | 1.500 | 1.475 |

So these constants give nothing beyond the sheet, either.

## Not proved
- kappa(E,Sigma) <= pi|E||Sigma| for all pairs of finite unions (question (A)); so kappa* = pi is not proved.
- The step from the determinant to its largest factor.
- That for given |S||T| there is a pair with the smallest eps(S,T); that such a pair is symmetric (if only each set is optimal for the other one, this is numerically false: part P, second note on (5.1)); any bound for the number of its components and for its gaps.
- The inequality 1-lambda_0(S,T) >= e^{-pi|S||T|} for two sets with gaps in general. (If one of them is a union of two intervals of equal length, it follows from the exact inequality of the paper `abn-two-intervals` and Theorem 2 for two intervals.)

## Recorded

31 December 2026, 03:48 PT, commit bced0092e. Entered: sheet N131 (tex and pdf), `problems.yaml` (N131), `catalog/openness/E1_uncertainty.md` (P005-Q1), `PROGRESS.md`, `STATE.md`, `catalog/recheck/LOG.md`, pointer in `targets/abn-exponent-7/STATUS.md`. N131 stays **partial**, literature status STILL OPEN; no count changed.

## Recorded, version 7d

31 December 2026, 05:01 PT, commit a3f505ef2. Entered: sheet N131 (tex and pdf), `PROGRESS.md`, `STATE.md`, `catalog/recheck/LOG.md`. N131 stays **partial**, literature status STILL OPEN; no count changed; `problems.yaml` is unchanged.

**Paper (31 December 2026, 05:05 PT, commit 4b6642c2f).** Part Q is contained, with a shorter proof and better constants, in `paper/sampling-continuous-part`, version 1.0, final after two paper audits: exact formulas, ||P_Sigma P_E||^2 <= tanh(pi|E||Sigma|/2), C(E,Sigma) <= 1+e^{pi|E||Sigma|} if one set is an interval. The bound with tanh for two intervals is known (abstract of a report of Bell Laboratories, 1985).
