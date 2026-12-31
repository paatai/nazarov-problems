Curated by Paata Ivanisvili

# AUDIT: target `one-sided-distribution-5` (problem N130; two conditions in distribution, only on a half-line; exceptional sets without clusters)

30 December 2026, times in PT. *Sections 1 to 7 are the record of the first two texts (09:51 AM). The third text is in Section 8, the fourth and the fifth text are in Section 9, the sixth and the seventh text in Section 10, the eighth to the eleventh text in Section 11.* Label of N130: unchanged, **partial**. All checks were made by automated readers (Grok Bot using Grok Build), not by human referees.

## 1. What is claimed
f in L^2(R), E, Sigma in R_- are sets outside of which f and f^ have norm at most e^{-M} on R_-. For 0 < eps <= 1/4, delta absolute, C = C(eps):

* **Theorem I** (`constructor_2_v2.md`, Section 9; on the sheet with the same name). Suppose that for a sequence M -> infinity there are such E, Sigma and lambda in (0,1] with R = C M^{1+eps}/lambda <= M^kappa, such that beyond R/4 each of the two sets is covered by intervals with mutual distances >= lambda, those of them that meet [-2r,-r] and are longer than delta M/r have total length <= delta M/R (all r >= R/4), and (1+|E cap (-2R,0)|)(1+|Sigma cap (-2R,0)|) <= M/log^5 M. Then f = 0.
* **Theorem H** (removal). For one such M (without the last condition) there is F, close to f, that has the same property with E cap (-2R,0), Sigma cap (-2R,0) in place of E, Sigma and M/20 in place of M. The level is lost once, not once for every scale.
* **Proposition F, Theorems D, E.** If the hypothesis holds beyond R_*, then the far quadrant is clean without loss, and in the induction over corners of `one-sided-distribution-4B` the product ab can be replaced by a b_1 + a_1 b (a_1, b_1 = measures of the parts in (-9R_*,0)); so (1+a)(1+b_1) + (1+a_1)(1+b) >= c log^2 M for f not 0.
* **Corollary G** (critical chains). If both sets have measure <= K/i in the i-th dyadic interval, i <= M^K, and are beyond -1 unions of intervals with mutual distances >= M^{-eps(K)}, for a sequence M -> infinity, then f = 0.
* **Theorems A, B** (`constructor_v2.md`): the first form of H and I, for far pieces of length <= delta M/|x| only. They are contained in H and I up to the value of delta. They are not on the sheet.

**Not claimed:** questions (a), (b), (c) of the sheet for all exceptional sets.

## 2. Verdicts
| Statement | Hostile audit | Blind reconstruction | Rests on |
|---|---|---|---|
| Theorem A | VALID | PROVED, level 1, in a stronger form: R >= C M/lambda is enough, and both integrals are <= e^{-(2-eta)M} for every eta > 0 | nothing outside of the text |
| Theorem B | VALID | PROVED, level 1 | A, and Theorem 1 of `one-sided-distribution-3` |
| Proposition F, Theorem H | VALID | PROVED, level 1 (norms e^{-0.43M}, e^{-0.44M}) | nothing outside of the text |
| Theorems D, E, Corollary G | VALID | PROVED, level 1 | F, and Propositions 7, 8, Lemmas 6, 9 of `one-sided-distribution-4B` (both checks passed there, four readers) |
| Theorem I | VALID | PROVED, level 1 | H, and Theorem 1 of `one-sided-distribution-3` |

Level 1 = from the statements alone; no hint was asked or given. *First text:* hostile audit 8:18-8:56 AM, blind reader 8:18-8:43 AM. *Second text:* hostile audit from 8:58 AM (same auditor), blind reader 8:52-9:08 AM (same reader; he used his first report). Auditor and blind reader did not see each other's reports.
The blind proofs have another form: the averaged density |Vf|^2 of f in the phase plane (Gabor transform) in place of the bilinear form B, and Remez' inequality in place of the choice of the nodes. So there are two proofs of every statement.

**The quoted Theorem 1 of `one-sided-distribution-3`.** It needs J log(2+M) <= c_0 M and J ab log^2(2+M) <= c_0 M, where J counts the dyadic intervals that the exceptional set meets. Hostile audit: VALID. The blind reader of that target proved it completely (level 1) only for J(1+log J)^3 <= log^2(2+M), or with J^2(1+log J)^3 ab <= c_0 M in place of the second condition.
This is enough here: in the proofs of Theorems B and I we have J <= 4 + 2 kappa log M and ab <= 2M/log^4 M, so J(1+log J)^3 <= log^2(2+M) for large M (checked by the integrator; the hostile auditor says the same in Section 1.4 of his first report). Hence every step of Theorem I has passed both checks. The record of that target is `../one-sided-distribution-3/AUDIT.md` (new). Its results are not an item of their own on the sheet; this was decided earlier and is not changed.
Theorem 1 of that target uses the answer to N134 (`../semi-one-sided-7/AUDIT.md`: both checks passed).

**Third reading.** The integrator read both texts line by line and found no gap. The points that decide the validity: (i) B is computed in two ways, by the pieces of E and by the pieces of Sigma; (ii) at every scale the new density is compared with the original one, so the errors are added; (iii) condition (2) is used only for the choice of the nodes; (iv) the form "covered by" in Theorems H and I (K2 below) is correct: Lemma 2 uses only that f is small outside of the union, and Step 5 of the proof of H uses E itself.

## 3. Corrections (both audits; none concerns a proof)
Exact old and new texts: `apply_fixes.py`. The audited texts are unchanged; version 2 has all corrections.
| No. | Place | What was changed |
|---|---|---|
| I1 | first text, after Theorem A | two different gaps: minimum, or dilation with changed conditions on the lengths |
| I2 | first text, after Theorem B | a cluster may be replaced by its hull only if the hull is short |
| I3 | first text, Sections 1 and 9 | "at most of the scales" was not proved; now "at some scale beyond M^kappa" |
| I4, I5, I6 (cosmetic) | first text | parameters of the example; the sharper example f_b of the auditor; reference for the quoted theorem |
| K1 | second text, title and Section 1 | by condition 3. each far piece has length <= c(eps) lambda M^{-eps}; "pieces of any length" was misleading |
| K2 | second text, hypothesis | in Theorems H and I "covered by" is enough (used on the sheet) |
| K3 | second text, "Meaning" | critical chains are the simplest scenario, not the only one [heuristic] |
| K4, K5 | second text, Section 10 | the class is the far hypothesis FH; what is left is its exact complement |
| K6 | second text, Theorems D, E | C_D, c_E do not depend on eps, M_f depends on f and eps; hypotheses of Theorem E listed |
| K7 (cosmetic) | second text, Section 2 | a line on letters that are used twice |
Two remarks of the blind reader are not carried out because no statement needs them: R >= C M/lambda in place of M^{1+eps}/lambda, and any exponent larger than 3 of the logarithm is enough in (1.3) and in Theorem I. A later paper should use them.

## 4. What is still open
1. Questions (a), (b), (c) for general exceptional sets. Without a hypothesis on the shape only (1+A(M))(1+B(M)) >= c log^2 M is known; no power of M, and no example in which the product is much smaller than M.
2. Exactly what Theorem I leaves: cut the far part of a set at all gaps >= lambda and take the convex hulls of the parts ("lambda-chains"). If f is not 0, M is large and (1+|E|)(1+|Sigma|) <= M/log^5 M, then for every lambda <= 1 with R = C M^{1+eps}/lambda <= M^kappa there is an r >= R/4 such that the lambda-chains of E or of Sigma that meet [-2r,-r] and are longer than delta M/r have total length > delta M/R. There are two kinds of long chains:
   * *clusters*: many short pieces with gaps < lambda and a long hull. *(Out of date: by the third text, Section 8, clusters are harmless if their gaps are not critical.)* For critical chains (Corollary G) only this kind is left;
   * *heavy intervals*: single intervals longer than delta M/r with total length between about lambda M^{-eps} and M in one dyadic interval. If there are few such dyadic intervals, one would expect a loss of a constant factor at each of them [heuristic, auditor; no proof].
3. Some bound on the total length of the long pieces is necessary for the removal theorem: the auditor's function f_b (first report, Section 2) has, for every large M, pieces of length about M/(pi|x|) with gaps >= 1/2 at all scales. It is no counterexample to (a)-(c), because its exceptional sets are large (|E| of the order M^2).
4. Theorem I does not reach question (b): the factor log^5 M is too large at the exponents 1/p + 1/p' = 1.

## 5. Novelty and credit
Short search of the hostile auditor on 30 December 2026: no quantitative theorem with two conditions on half-lines outside of this project. New as far as we can tell. To be credited: the question and the theorem on sets of finite measure (F. L. Nazarov 1993); the corner induction and the question of critical chains (`one-sided-distribution-4B`); the theorem on few dyadic intervals (`one-sided-distribution-3`); N134. The auditor compares the method with the rigidity of crystalline measures (N. Lev, A. Olevskii 2015, 2017).

## 6. Paper: not now
*(Out of date since 12:33 PT, 30 December 2026: `paper/one-sided-uncertainty-critical-distances`, final, contains all five texts except Corollary G.)*

No section in an existing paper: Theorem I needs the theorem on few dyadic intervals, which is in no paper, and Corollary G needs the corner induction of `paper/one-sided-uncertainty-square-root`; the two final papers on two conditions in distribution are complete in themselves. The constructor is still working on clusters. If this work ends without a stronger theorem, one new paper is the right form (third part of the series, about 20 pages by my estimate): Theorem H (self-contained), the theorem on few dyadic intervals in the form proved by the blind reader of `one-sided-distribution-3`, Theorem I, Corollary G.

## 7. Files
| File | md5 | Content |
|---|---|---|
| `constructor.md` | 49da902e8e3bb47773749b08714eca10 | first text, audited version: Theorems A, B |
| `constructor_2.md` | 1e15eafb71a66c4c16447499c7d6494c | second text, audited version: Proposition F, Theorems D, E, H, I, Corollary G |
| `constructor_v2.md` | 9ee5c768006a00df6f8382da7f612f26 | first text with I1-I6 |
| `constructor_2_v2.md` | db8a6bfc517cbfd19efa809998b77199 | second text with K1-K7; to be cited |
| `apply_fixes.py` | b264c5566b0641da56d5236cf6ea0735 | makes the two corrected texts from the audited ones |
| `blind_statements_1.md` | c46c942f223de3efb6084f43c52faf5c | what the blind reader got, first text |
| `blind_statements_2.md` | e04eff4cf93b1e6aeb624bd96fc74433 | what the blind reader got, second text |
| `audit_hostile_1.md` | 90b4f8e8e4386751408d0e76a7d50a8d | hostile audit of the first text |
| `audit_hostile_2.md` | 5241a9fa3af05c8e80b5b77beaede3da | hostile audit of the second text |
| `blind_reconstruction_1.md` | d350a78371a77ab3cdd565405aecdfe8 | blind reconstruction of Theorems A, B |
| `blind_reconstruction_2.md` | d762450a38fdff485847672675bcf848 | blind reconstruction of F, H, D, E, G, I |
| `INTEGRATION.md` | - | texts for the records |

In the reports the texts are called `n130_5_audit_version.md` (= `constructor.md`) and `n130_5b_audit_version.md` (= `constructor_2.md`); [4B] = `../one-sided-distribution-4B/constructor_B.md`.

## Recorded

30 December 2026, 10:59 PT. Published in commit b6ab4e949 (10:06 PT). Entered: `problems.yaml` (N130; its target stays `one-sided-distribution-4B`), `catalog/openness/E1_uncertainty.md` (P004-Q6), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in `../one-sided-distribution-4B/AUDIT.md`, `../one-sided-distribution-4/INTEGRATION.md` and `paper/one-sided-uncertainty-square-root/STATUS.md`. N130 stays **partial**, literature status STILL OPEN; no count changed.

---

## 8. Third text: only critical distances matter (`constructor_3.md`)

### 8.1 What is claimed
A *critical pair* of E at the scale r, for the level M, is a pair x, y in E with |x| = r and delta M <= |x| |x-y| <= M^3 (delta a small absolute constant). *Hypothesis NL(M,R)*, R >= M^2: 1. f and f^ have norm at most e^{-M} on R_- outside of E, Sigma, ||f|| <= 1; 2., 3. neither E nor Sigma has a critical pair at a scale r >= R/2; 4. E, Sigma in (-X,0) with log_2(X/R) <= e^{M/50}. Put E_0 = E cap (-2R,0), Sigma_0 = Sigma cap (-2R,0).
* **Theorem J** (removal). NL(M,R) implies that there is F close to f which has norms at most e^{-M/6} for E_0, Sigma_0. One loss for all scales. Clusters with any other gaps, infinitely many pieces and infinite measure are allowed.
* **Theorem K.** If NL(M,R) holds for a sequence M -> infinity with R <= M^kappa and (1+|E_0|)(1+|Sigma_0|) <= M/log^5 M, then f = 0.
* **Theorem L.** The same without a bound for R, if (1+|E_0|)(1+|Sigma_0|) <= c log^2 M.
* **Corollary M.** Critical chains (measure <= K/i in the i-th dyadic interval, i <= M^K) must have critical pairs at scales r >= exp(M^{c(K)}).

### 8.2 Verdicts
| Statement | Hostile audit (10:37-10:47 AM) | Blind reconstruction (10:38-10:45 AM), level 1 | Rests on |
|---|---|---|---|
| Theorem J | VALID | PROVED, norms e^{-0.44M}, by another proof | nothing outside of the text |
| Theorem K | VALID | PROVED | J and Theorem 1 of `one-sided-distribution-3`, in the range in which its blind proof is complete |
| Theorem L | VALID | PROVED | J and Theorem C of `one-sided-distribution-4B` |
| Corollary M | VALID | PROVED | L |

Auditor and blind reader are the two readers of the first two texts. No hint was asked. To be fixed according to the audit: P1, P2 (interpretation); P3-P5 cosmetic. All are carried out in `constructor_3_v2.md` (`apply_fixes_3.py`, 7 replacements).

### 8.3 Improvements, and who has checked them
| Improvement | Proof | Readers | Where it is used |
|---|---|---|---|
| Condition 4 of NL is superfluous in J, K, L, and log_2 X <= M^K in Corollary M | A1 of the hostile audit (local masses, sums over blocks); a second, different proof is contained in J+ of the blind report | auditor and blind reader, each with an own proof; integrator read both | Theorem K on the sheet has no condition on the tails |
| **Corollary M for every function**: if f is not 0, theta < 1, t < (1-theta)/2, M is large and (1+\|E\|)(1+\|Sigma\|) <= M^theta, then E or Sigma has a critical pair at a scale >= exp(M^t) | A2 of the hostile audit | auditor, integrator | Corollary M of the sheet. The auditor has t < 1-theta. This needs Theorem 1 of `one-sided-distribution-3` for about M^t dyadic intervals; its blind proof covers J^2(1+log J)^3 ab <= c_0 M, that is t < (1-theta)/2. So the sheet has this range, and it names the larger one as resting on the hostile audit |
| **J+**: only delta M <= \|x\| \|x-y\| <= C_0 M is critical (a window of constant ratio), R >= C_0 M, no condition 4 | blind report, Sections 1-5, 9 | its author and the integrator (line by line, with the lemmas that are taken from `blind_reconstruction_1.md`; no gap). No hostile audit | a remark on the sheet, marked as such |
| A3 of the audit (the same window) | sketch | not checked | not used |

### 8.4 Third reading
The integrator read the text, both reports and the improvements. No gap. The points that decide the validity: (i) hypothesis 2 is used only for pairs with one point in the scale that is considered; clusters may be arbitrary measurable sets; (ii) the smoothing at different scales has different widths, and the moments of order less than k are the same for all of them (text), or the kernels reproduce each other (blind report); (iii) the errors of the scales are added.

### 8.5 What is still open
1. Exceptional sets with critical pairs at arbitrarily large scales. By Corollary M a counterexample to question (c) has such sets for all large M. For them only c log^2 M is known. No example is known.
2. For sets without critical pairs: products between M/log^5 M and c M. So (a) and (b) are open also for them; (c) is settled for them.
3. Neither of Theorems I and K contains the other: long intervals of small total length are allowed only in I, clusters only in K.
4. Critical pairs at few scales are harmless, too: Section 9 (`constructor_4.md`, `constructor_5.md`).

### 8.6 Files of the third text
| File | md5 | Content |
|---|---|---|
| `constructor_3.md` | d1f1f3e2239573e518b71c457d764ccc | third text, audited version |
| `constructor_3_v2.md` | 13b0a3cabf581c01d791765efaf866a1 | third text with P1-P5; to be cited |
| `apply_fixes_3.py` | befee0ff76457e58545cfd7721676799 | makes it from the audited version |
| `blind_statements_3.md` | 9bb48ec6e532fc239700a5fec3205eaf | what the blind reader got |
| `audit_hostile_3.md` | 5ed8170e3d9893da4ec807bb7f4836a8 | hostile audit, with A1-A3 |
| `blind_reconstruction_3.md` | 11f306c82ae0efbe5043c954a445ec72 | blind reconstruction, with J+ |

No programs were left by the two readers of the third text (the auditor made one numerical test of the moment identity; it is described in his report). In the reports the text is called `n130_C3_audit_version.md`; [BR1], [BR2] are `blind_reconstruction_1.md`, `blind_reconstruction_2.md`.
Paper: see the end of Section 9.8.

## 9. Fourth and fifth text: critical distances at many scales (`constructor_4.md`, `constructor_5.md`)

### 9.1 What is claimed
"f has the level m with (E,Sigma)" means: ||f|| <= 1, and f, f^ have norm at most e^{-m} on R_- outside of E, Sigma. An integer i with 2^i >= M^3 is *N-critical* if there are x, y in E or x, y in Sigma with 2^i <= |x| < 2^{i+1} and c_Q M/(N+1)^2 <= |x| |x-y| <= M^3. a = 1+|E|, b = 1+|Sigma|; delta, delta_1, c_Q, A, C are absolute constants.
* **Theorem N, Corollary O** (fourth text). N groups of critical scales are allowed, if 7^N J a b <= M/log^5 M. So a function f that is not 0 has at least (theta/5) log M critical scales, if a b <= M^{1-theta} and M is large.
* **Theorem P** (fifth text; removal with an additive loss). Let M^{-1} log^4 M <= omega <= delta_1 M, k = ceil((A omega M)^{1/2}), h = ceil(M/(9k))+2, r_0 >= M^3, R = 4^h r_0, log_2(X/r_0) <= e^{k/2}. If there are no x, y in E and none in Sigma with |x| >= r_0/4 and omega <= |x| |x-y| <= M^3, then there is F close to f with the level M-35k for the parts of E, Sigma in (-2R,0).
* **Theorem Q.** If E, Sigma are in (-X,0) with log_2 X <= e^{M^{1/2}}, all N-critical scales lie in N disjoint intervals of integers with J elements altogether, and (N+1)^2 (J+(N+1)^2) a b <= M/log^5 M, all this for a sequence M -> infinity, then f = 0.
* **Corollary R.** If f is not 0, 0 < theta < 1, M is large, a b <= M^{1-theta} and log_2 X <= e^{M^{1/2}}, then at least M^{theta/4}/log^2 M integers i with 2^i >= M^3 carry x, y in E or in Sigma with 2^i <= |x| < 2^{i+1} and c_Q M^{1-theta/2} <= |x| |x-y| <= M^3.

Q and R contain N and O. The sheet has Q and R.

### 9.2 Verdicts
| Statement | Hostile audit | Blind reconstruction, level 1 | Rests on |
|---|---|---|---|
| Theorem N | VALID WITH FIXES (F1, F2; F3 cosmetic) | PROVED | Theorem J (Section 8), Step T, Theorem 1 of `one-sided-distribution-3` |
| Corollary O | VALID | PROVED | N |
| Theorem P | VALID | PROVED, by another proof (energy density in the phase plane; absolute constant C_P in place of 35) | nothing outside of the texts |
| Theorem Q | VALID WITH ONE SMALL FIX (S1; S2 cosmetic) | PROVED from P and two black boxes: Step T, Theorem 1 of `one-sided-distribution-3` | P, Step T, Theorem 1 of `one-sided-distribution-3` |
| Corollary R | VALID | PROVED | Q |

Times (PT, 30 December): fourth text 10:58-11:06 (blind), fifth text 11:10-11:21 (hostile), 11:10-11:27 (blind). The readers are those of the first three texts. No hint was asked. In the file for the fifth text there was a paragraph "Hints"; the blind reader did not open it. The fixes are carried out in `constructor_4_v2.md` (7 replacements) and `constructor_5_v2.md` (3 replacements).

### 9.3 Step T: what is proved twice, and what has one proof
**Step T** removes one group of critical scales: if E, Sigma are in (-2^{J'-1}Y,0), Y >= m^3, then their parts on the left of -Y can be deleted, and the level m becomes m-C_3 L, L = kappa J'+(kappa^2 J' a b m^2)^{1/3}, kappa = 1+log ceil(8m), if L <= c_3 m. (In the fourth text: 0.88 m, if J' a b log^2 m <= c m and J' log m <= c m.) The proof is Section 6 of `../one-sided-distribution-3/constructor_A.md` with three changes. It has been read by the hostile auditor of that target (without the changes), by the hostile auditor of this target (all changes) and by the integrator (Section 6 there line by line, with the changes), and both paper auditors derived it again line by line (Theorem 6.1 of `paper/one-sided-uncertainty-critical-distances`). For the fourth and the fifth text the blind reader got Step T as a black box. The blind proof of target 3 does not cover it, because it has J^2(1+log J)^3 ab in place of J ab log^2 M. Theorems N, Q and Corollaries O, R rest on Step T, Theorem P does not.

**Second proof (30 December 2026, 11:42-12:18 PT; `checks/n130_stepT_blind_reconstruction.md`).** The same blind reader got the statement of Step T alone (`checks/n130_stepT_blind_statement.md`). His only black box was the coefficient theorem of N134. Results, all at level 1, with kappa = 1+log(8m+1):
* **T'**: Step T is true with L' = kappa J'+(kappa^2 J'^2 a b m^2)^{1/3} in place of L. For J' = 1 this is Step T itself.
* **T''**, a finer form: the level becomes m-C(kappa J'+sum_i (kappa^2 a_i b m^2)^{1/3}+sum_i (kappa^2 b_i a m^2)^{1/3}), if this loss is at most c_3 m. Here a_i and b_i are the measures of E and Sigma in (-2^{i+1}Y,-2^{i-1}Y), 0 <= i < J'.
* The power J'^{1/3} is not proved by him, and not refuted. His method pays a factor e^{CL} once for every dyadic interval (Section 4 of the report).

The proof differs from the one of the constructor. It treats the dyadic intervals one after the other. Outside of a small set of negative frequencies the harmonic measure of Sigma is small, and there the transform of the part of f in the interval is small. For the frequencies in the small set the coefficient theorem is used on a random arithmetic progression.

*Consequences (Section 5 of the report).* In the proof of Theorem Q the steps T of different groups see different parts of E and Sigma; every point counts at most four times. So by T'' and Hoelder's inequality all steps T together cost at most C(kappa J*+(kappa^2 J*^2 a b M^2)^{1/3}) with J* <= C(J+(N+1)^2). This is at most C M/log M, if (J+(N+1)^2)^2 a b <= M/log^5 M.

| Statement | How often it is proved |
|---|---|
| Step T with J'^{2/3} | two independent proofs |
| Corollary R, exactly as stated | two independent proofs |
| Theorem Q for J <= C(N+1)^2 with a constant C | two independent proofs |
| R+ of Section 9.4 for s <= theta/4, in particular critical scales with mutual distances M^{theta/4} | T'' is enough, too (calculation of the integrator) |
| Step T with J'^{1/3} | one proof, with hostile audits, a third reading and the two derivations by the paper auditors |
| Theorem Q for larger J | as stated: one proof. The second proof needs (J+(N+1)^2)^2 a b <= M/log^5 M |
| Corollary M of Section 8 for (1-theta)/2 <= t < 1-theta, and R+ for s > theta/4 as stated | one proof; they need the power J'^{1/3} |

The second proof of Q and R consists of `blind_reconstruction_5.md`, of T'' and of the blind proof of Theorem 1 of `one-sided-distribution-3`. It has only the coefficient theorem of N134 in common with the first one. The integrator read the report on Step T line by line and found no gap. The condition Y >= m^3 is used there only for one interval of length C kappa m/Y; Y >= m is enough, so the result covers also the form of the paper (Y >= M).
Theorem 1 of `one-sided-distribution-3` is used at the end of the proof of Q for at most C(N+1+log M) dyadic intervals. In this range its blind proof is complete: J_0^2(1+log J_0)^3 ab log M <= C M/log M by the hypothesis of Q.
*(An older estimate of the integrator with a weaker step, which gave only M^{theta/5}/log^2 M scales in Corollary R, is superseded by T''.)*

### 9.4 Improvements, and who has checked them
| Improvement | Proof | Readers | Where it is used |
|---|---|---|---|
| **D1**: no condition on X in Theorem P, Theorem Q and Corollary R; E, Sigma may be unbounded | hostile audit of the fifth text, Section 4 (all errors are localized to the dyadic scales and summed) | its author and the integrator (line by line, no gap) | an addition on the sheet, marked as such |
| **R+**: let 0 <= s < theta, mu = min(theta/4, (theta-s)/3); there are at least M^mu/log^2 M critical integers i >= M^s with mutual distances >= M^s, and c_Q M^{1-2 mu} <= \|x\| \|x-y\| <= M^3 | the same report, Section 4 (a choice of the integers one after the other, and Theorem Q) | its author and the integrator | the case s = theta/4 is an addition on the sheet |
| Corollary M of Section 8 for all t < 1-theta | Theorem Q with N = 1, J of the order M^t | integrator; it rests on Step T with the power J'^{1/3} (Section 9.3) | one sentence on the sheet |
| B1, B2, O+ of the hostile audit of the fourth text (no condition on X in N; 3 in place of 7; groups that are far apart) | that report | its author; read by the integrator | not used, because Q and R are stronger |
| Window delta M <= \|x\| \|x-y\| <= C M in place of M^3, and 2^i >= C M in place of M^3 | blind reports: J+ (Section 8.3); fourth text, Section 3 and Proposition S (the level (1-eps)M in place of M/6); fifth text, remark (c), "checked only in outline" | see Section 8.3 for J+; the others only by their author | not used on the sheet |

### 9.5 Third reading
The integrator read both texts line by line, with the parts of `constructor_3_v2.md` and of `../one-sided-distribution-3/constructor_A.md` that are quoted with other numbers, and the four reports. No gap. The points that decide the validity:
1. *The noise is relative to the content.* c(r) is the size of the part of f with x, xi <= -r, tested with smooth cut-offs. In the bilinear form <rho f, sigma(D)f> the noise e^{-M} stands in one place, and the other place contains a function that is counted in c(r). So the error is e^{-M}c(r).
2. *The growth is relative to the content.* The transforms of the clusters are small on a half-line. In a slit disc the harmonic measure of the far circle is of the order (omega/M)^{1/2}. This gives the factor e^{Ck}, k = (A omega M)^{1/2}, with a constant C = 113 that does not depend on A. A is chosen after it.
3. *The recursion* c(4r)^2 <= e^{23k-M}c(r)+e^{-20k}c(r)^2 needs no information at the start. It takes O(M/k) steps. These scales are not deleted; in Theorem Q they are added to the next group of critical scales.
4. *The balance.* With k = M/(2000(N+1)) the N+1 removals cost at most M/8, and the steps T cost C M/log M under the hypothesis of Q (Hoelder's inequality for the sum over the groups).
5. In the blind proof of P the square root comes from the harmonic measure omega/T of the clusters, seen from the height T/r, against the growth e^{CT}. The gain at each step is e^{-14N'} from Taylor polynomials of degree N' (a large multiple of k) against the loss e^{10.92N'} of the inequalities for polynomials.

### 9.6 What is still open
1. Exceptional sets whose critical scales cannot be covered by N intervals with J elements, (N+1)^2(J+(N+1)^2) a b <= M/log^5 M. Every counterexample to question (c) is of this kind for all large M. Example: critical chains with critical pairs at more than M scales. For them only c log^2 M is known (Theorem B). No example of a function with a product much smaller than M is known. *(Partly out of date: by Sections 10 and 11 critical distances at all scales are harmless near a lattice or a model set, and in some other regular cases.)*
2. For all sets: a bound M^s for one s > 0. For sets without critical pairs: products between M/log^5 M and c M. So (a), (b) and (c) are open, and the label stays partial.
3. An independent proof of Step T with the power J'^{1/3} (Section 9.3). With J'^{2/3} there are two proofs.

### 9.7 Novelty and credit
New as far as we can tell. The short searches of the auditor for the first three texts cover the subject; no separate search was made for the fourth and the fifth text. The method belongs to the constructor. The additions D1 and R+ are due to the hostile auditor, the second proofs of Theorem P and of Step T (T' and T'') are due to the blind reader.

### 9.8 Files of the fourth and the fifth text
| File | md5 | Content |
|---|---|---|
| `constructor_4.md` | fab72e555e0e4e123696275488137091 | fourth text, audited version |
| `constructor_4_v2.md` | 8f7b7b5482e950b3ddde545269829090 | fourth text with F1-F3; to be cited |
| `apply_fixes_4.py` | 8b3c37f87b99946be6d98bbe7a73b2d7 | makes it from the audited version |
| `blind_statements_4.md` | e59d10ae034961913262ea19a81e5ad6 | what the blind reader got |
| `audit_hostile_4.md` | 725c55891c180b178d84cd2f76290b29 | hostile audit, with B1, B2, O+ |
| `blind_reconstruction_4.md` | b1e74f7b398050b583bf285656653d42 | blind reconstruction, with Proposition S |
| `constructor_5.md` | e8ada2cc9aaaa56e780ccc677b1c30d1 | fifth text, audited version |
| `constructor_5_v2.md` | c51d07640f7d931395924a3cbcd0ece7 | fifth text with S1, S2; to be cited |
| `apply_fixes_5.py` | 42a61104622dfb1cb09f28cd04902c23 | makes it from the audited version |
| `blind_statements_5.md` | 9f70788dd4cfeeb62c27d7ce89e374c4 | what the blind reader got (without the last paragraph) |
| `audit_hostile_5.md` | b0305925fe251137f593b7e72a512cbe | hostile audit, with D1, R+ |
| `blind_reconstruction_5.md` | 190773b588894c13be3ead08bbd47bb0 | blind reconstruction, with a second proof of Theorem P |
| `checks/n130_stepT_blind_statement.md` | 35007288fd33364b4158fd0e7294da36 | statement of Step T for the blind reader |
| `checks/n130_stepT_blind_reconstruction.md` | 9f6bf8a7b6dd503da8dcefad83932d10 | blind reconstruction of Step T: T', T'', consequences for Q and R |

In the reports the texts are called `n130_C4_audit_version.md` and `n130_C5_audit_version.md`, and [3A] is `../one-sided-distribution-3/constructor_A.md`. [BR1], [BR2], [BR3], [BR4], [BR5] are `blind_reconstruction_1.md` to `blind_reconstruction_5.md`. No programs were left by the readers (the auditor made a random test of the bookkeeping in Theorem Q and of two estimates of harmonic measure; they are described in his report).
Paper: `paper/one-sided-uncertainty-critical-distances` (final, version 1.0, 23 pages) contains all five texts except Corollary G.

## 10. Sixth and seventh text: critical distances at all scales (`constructor_6.md`, `constructor_7.md`)

### 10.1 What is claimed
*(Theorems S, T and Corollary U are contained in Theorem Z of Section 11, Theorem W in Theorem X. The sheet has the stronger statements now.)*
"f has the level m with (E,Sigma)" as in Section 9.1. C_nu = [-nu-1/2,-nu+1/2] for integers nu >= 1; Q(x) = {y in E : |x-y| < lambda} (*cluster* of x). sigma >= 1 is fixed, c = c(sigma) > 0 is small.
* **LB** (near a lattice): beyond r_0 >= M^3 each of the two sets satisfies |x| dist(x,Z) <= sigma M, and for every D = 2^i >= r_0 at most c D/M of the cells C_nu, nu in [D/2,4D], are *full*, that is, contain more than c M/D of the set. E, Sigma in (-X,0), log_2 X <= e^{M/200}.
* **SC** (separated clusters): R >= (M/lambda)^4, 0 < lambda <= 1; beyond R/8 two points of one set satisfy |x-y| <= sigma M/|x| or |x-y| >= lambda, and |Q(x)-Q(x)| <= c lambda^2/|x|. log_2(X/R) <= e^{M/400}.
* **Theorem S** (removal). LB implies: there are R <= C r_0 and F close to f (up to the factor 9) with the level M/20 for sets in (-2R,0), which are larger than the parts of E, Sigma there by at most 1 in measure.
* **Theorem T.** If LB holds for a sequence M -> infinity, r_0 <= M^kappa and (1+|E cap (-C r_0,0)|)(1+|Sigma cap (-C r_0,0)|) <= M/log^6 M, then f = 0.
* **Corollary U.** Critical chains (measure <= K/i in the i-th dyadic interval) with |x| dist(x,Z) <= sigma M for |x| >= M^3 do not exist, whatever the structure of the clusters is.
* **Theorem V** (removal). SC implies: there is F close to f with the level M/40 for E cap (-2R,0), Sigma cap (-2R,0).
* **Theorem W.** If for a sequence M -> infinity the gaps are as in SC with lambda >= M^{-1/20} for |x| >= r_0 = exp(M^{1/2}), every cluster there is a union of at most M^{1/20} intervals of total length <= M^{1/20}/(|x| log|x|), and (1+|E cap (-16r_0,0)|)(1+|Sigma cap (-16r_0,0)|) <= M^{1/4}, then f = 0.

In both cases critical distances between the pieces of a cluster are allowed at all scales. The sheet has T, U, W; S and V are named there.

### 10.2 Verdicts
| Statement | Hostile audit (14:09-14:54 PT) | Blind reconstruction (14:09-14:40 PT), level 1 | Rests on |
|---|---|---|---|
| Lemma 1 (a function with a small spectrum that is small far out is small on the half-line) | VALID | PROVED, same constants | nothing |
| Theorem S | VALID WITH FIXES (F1: one wrong number, no consequence) | PROVED, level M/12 | Theorem J (Section 8) |
| Theorem T, Corollary U | VALID | PROVED | S, and Theorem 1 of `one-sided-distribution-3` |
| Theorem V | VALID | PROVED, level 0.42M | nothing outside of the texts |
| Theorem W | VALID WITH FIXES (F2, F4) | PROVED | V, and Theorem 1 of `one-sided-distribution-3` |

No hint was asked or given. The blind proof of S works with f itself: for a fixed offset u the part of f with frequencies below -Yd is, as a function of the cell, almost a polynomial, and it is extrapolated from far cells; full cells are replaced by interpolation. The blind proof of V uses the averaged Gabor energy and the argument of Liouville type from his first report. So there are two proofs of S and of V.

### 10.3 In which range is Theorem 1 of `one-sided-distribution-3` used?
Its blind proof is complete if J^2(1+log J)^3 a b <= c_0 M, where J counts dyadic intervals.
* *T, U:* J <= C(kappa) log M and a b <= 4M/log^6 M. This is inside of that range. Both checks are complete.
* *W:* J is about 1.45 M^{1/2} and a b <= (1+log M) M^{1/4}. This is outside of that range. There Theorem 1 has one proof (hostile audit of that target). Proposition 7.1 of `paper/one-sided-uncertainty-critical-distances` gives the last step of W, too: (J+log M) log^2 M a b/M -> 0. Both paper auditors derived that proposition again.
* *Variant with both checks (integrator):* let the hypotheses of W on the clusters hold for all |x| >= exp(M^{1/4}). Then |Q-Q| <= 2M^{1/10}/(|x| M^{1/4}) <= c M^{-1/10}/|x| for large M, so SC holds with R = 8 exp(M^{1/4}); J <= 6+2M^{1/4}, and J^2(1+log J)^3 a b = O(M^{3/4} log^4 M). The sheet says this.

### 10.4 Corrections (made in `constructor_6_v2.md`, `constructor_7_v2.md` by `apply_fixes_67.py`)
| No. | Place | What was changed |
|---|---|---|
| F1 | sixth text, proof of S, Step 3 | \|x-y\| >= 1/4 in place of 1/2 for points of different cells |
| F2 | seventh text, Theorem W | the case lambda > 1: lambda can be replaced by 1. On the sheet lambda <= 1 is a hypothesis |
| F3 (cosmetic) | seventh text, SC | Q-Q may be not measurable; a smaller open set is enough |
| F4 | seventh text, Theorem W, third condition | only the parts of E and Sigma in (-16r_0,0) count; the proof uses no more. The blind proof gives this form, too: it uses \|E\|, \|Sigma\| only as bounds for the measures of these parts. Without this change chains with very many scales would not be covered |
| F5 | both texts | what the condition on X means, and that it can be dropped (10.5) |
| F6 (cosmetic) | both texts | M_0(sigma); translations; class C^{N-1} of the cut-off; letters with two meanings |

### 10.5 Improvements, and who has checked them
| Improvement | Proof | Readers | Where it is used |
|---|---|---|---|
| **No condition on X** in S, T, U, V, W; V with the level M/20 | hostile audit, Sections 7.2, 7.3 (sums over the scales with factors 4^{-(i-n)}; Taylor polynomial of the error function in the sampling lemma), and A1 of `audit_hostile_3.md` for Theorem J | its author and the integrator (line by line, constants computed again; no gap) | an addition on the sheet, marked as such |
| **Lemma E, Corollary E1**: if lambda, the number n of pieces and K are fixed, then W holds with r_0 = (M/lambda)^4 and M/log^6 M in place of M^{1/4} | hostile audit, Section 7.1 | its author and the integrator | the second addition on the sheet, marked as such |
| Levels M/12 (S) and 0.42M (V); lambda >= e^{-M/2} is not needed in V | blind report, Sections 4, 8, 10 | its author; the integrator read the proofs | not used |

### 10.6 Third reading
The integrator read both texts line by line, computed the constants again, and read both reports. No gap beyond F1 to F4. The points that decide the validity:
1. *Lattice.* e(nu mu) = 1 for integers makes the coefficients of the interpolation (Proposition 4) and of the sampling (Lemma 6) independent of the row y. In the seventh text the energy density takes this role; its frequencies are differences of points, so the set Q-Q appears.
2. *Lemma 1 gives the whole half-line*, even (-1,infinity). It needs smallness on (Y,infinity), not only on (Y,SY).
3. *No loss at the single scales.* In the sixth text the sums over cells and scales are sums of squares over sets that overlap at most four times. In the seventh text every replacement is made against the original density, so the errors are added.
4. *Full cells* are replaced by combinations of their neighbours with a norm bound 1, not e^{cM}.
5. *End of the proof of V* (quoted from the third text). A short form: for x < 0 the function a(D)[(1-a)f] is a(D)[(1-a) a_R(D)f] up to e^{-8M}, because multiplication by a moves frequencies by at most lambda/2; and a_R(D)f is small on [-3R,3R] by Proposition 12. Here a_R is the cut-off of Section 8 with p = R.

### 10.7 What is still open
*(Out of date in part: the ninth text settles the case of a lattice completely, up to logarithms, also with many full cells. See Section 11.8.)*
1. The questions (a), (b), (c) for all exceptional sets. The label stays partial. For general sets only c log^2 M is known.
2. For question (c): sets with critical distances at a power of M different scales (Corollary R) that are irregular in one of these ways: distances between a large multiple of M/r and a small negative power of M at the distance r, so that there are no short, separated clusters; clusters with too many pieces or too much mass, away from a lattice; near a lattice, too many full cells at some scales. Theorem W needs a product of at most M^{1/4}.
3. *Some condition like 3. of LB is necessary for the method.* For f_1 = (1+H)^{-1} sum delta_n (Remark 9.1 of the paper) all cells are full, and beyond R the energy density is not small. This is no counterexample to (a)-(c), because |E| is of the order M^2.

### 10.8 Novelty and credit
New as far as we can tell (short search of the auditor, 30 December 2026). The method belongs to the constructor. To be credited: C. Shubin, R. Vakilian, T. Wolff, Geom. Funct. Anal. 8 (1998), no. 5, 932-964 (bibliographic data checked at Crossref): for two sets that are thin on the whole line, with smallness of f and f^ outside of them on the whole line, f = 0 is their theorem; condition 3. of SC says that the far parts are thin in this sense. A preprint on their theorem at density 1/2 (M. Wang, Y. Wang, arXiv:2609.13958, abstract page read) is two-sided, too.
*A wrong number in the audit report:* arXiv:2611.00744 (Section 8 there, "crystalline measures") is an article on Kähler potentials. The reference that was meant was not found; it is not used.

### 10.9 Files of the sixth and the seventh text
| File | md5 | Content |
|---|---|---|
| `constructor_6.md` | 47acd51d8ba1cc2622c330e89f8eefa2 | sixth text, audited version: Lemma 1, Theorems S, T, Corollary U |
| `constructor_7.md` | 191cdd3b493e04c51ac1acd5838c8cb6 | seventh text, audited version: Theorems V, W |
| `constructor_6_v2.md` | 9e01f2f6b2a387e7bf7a13b4f841e8be | sixth text with F1, F5, F6; to be cited |
| `constructor_7_v2.md` | 85d43a95a8c0be0ae7e038582807a5cb | seventh text with F2-F6; to be cited |
| `apply_fixes_67.py` | a895aeae4a23cc25add79c318371fad3 | makes both from the audited versions |
| `blind_statements_6.md` | 125b6d6ca70ecd81b5b79e216cdd617e | what the blind reader got, sixth text |
| `blind_statements_7.md` | 3ca7c3dfb27212fc8a6f4f82b422face | what the blind reader got, seventh text |
| `audit_hostile_67.md` | d452b91eb26527e3eb40cb66a330582a | hostile audit of both texts, with Sections 7.1-7.3 (improvements) |
| `blind_reconstruction_67.md` | ffa7995a54c83bb60fa0cca7762968c6 | blind reconstruction of both texts |
| `code_integrator_67/check_constants.py` | 2015397bd3fe3a4a0da17276dbc71691 | integrator: the numerical inequalities of both texts and of Sections 7.2, 7.3 of the audit, computed again |
| `code_integrator_67/check_constants.txt` | 08b2e97813ee6e9598ed292f45e93a98 | its output |

In the reports the texts are called [C6], [C7]; [C3] is `constructor_3.md`; [BR1], [BR2], [BR3] are `blind_reconstruction_1.md` to `blind_reconstruction_3.md`. The two readers left no programs; the auditor describes his numerical tests in Section 5.4 of his report (illustrations, no proof uses them).
Paper: these two texts are not in a paper. `paper/one-sided-uncertainty-critical-distances` has a dated note of 30 December 2026 in Section 9.

## 11. Eighth to eleventh text: sets near a lattice or a model set; light blocks (`constructor_8.md` to `constructor_11.md`, `addendum_9.md`)

### 11.1 What is claimed
"f has the level m with (E,Sigma)" as in Section 9.1. sigma >= 1 is fixed. All statements have a mild condition on X, where E, Sigma are contained in (-X,0): log_2 X <= e^{M/200}, for text 8 e^{M/400} (it can be dropped: 11.5).
* **Theorem Z** (ninth text; removal near a lattice). Let r_0 >= M^3, |x| dist(x,Z) <= sigma M for x in E or Sigma, |x| >= r_0, and let both sets have measure <= c(sigma) M in [-2D,-D] for all D >= r_0. Then there are R <= C(sigma) r_0 and F = (1-a(D))[(1-a)f], close to f, with the level M/17 for E cap (-2R,0), Sigma cap (-2R,0).
* **Corollary Z1.** If f is not 0, M >= M(f,sigma), and |x| dist(x,Z) <= sigma M for |x| >= M^3, then (1+|E|)(1+|Sigma|) >= M/log^6 M. So near a lattice question (c) has the answer yes for all p, q with 1/p+1/q < 1, and question (a) with e^{C ab log^6(ab)}. The clusters and the distribution of the mass are arbitrary.
* **Corollary Z2** (addendum). The same with M^{1+theta} in place of sigma M, 0 <= theta <= theta_0 (absolute), and the bound min(c' M^{1-4 theta}, M/log^6 M).
* **Theorem Y1, Corollary Y2** (eleventh text). The same near model sets Lambda_1, Lambda_2 (cut-and-project sets of a lattice Gamma in R x R^r, r >= 1, and of the dual lattice, with fixed compact convex windows), for |x| >= r_*(M); r_*(M) depends on sigma, Gamma and the windows. If log r_*(M) <= M^{1/2}: (1+|E|)(1+|Sigma|) >= M/(log^5 M log r_*(M)).
* **Theorem Q of the tenth text, called Q10 here** (it is not Theorem Q of Section 9), and Corollary Q1: the same if every single cluster is small; then c depends on sigma only.
* **Theorem X** (eighth text; removal for separated clusters at arbitrary places). Gaps >= lambda, clusters of a diameter <= sigma M/|x| that are unions of at most n intervals, mass <= c(sigma) lambda/n in every dyadic block beyond r_0 >= (M/lambda)^4. Then the far parts can be removed; level M/120.
* **Theorem Y** (eighth text). With lambda >= M^{-1/20}, n <= M^{1/20}, masses <= M^{1/20}/i of the dyadic intervals beyond exp(M^{1/2}), and a product <= M^{1/4} of the near parts: f = 0.

### 11.2 Verdicts
| Statement | Hostile audit (15:14-15:39 PT) | Blind reconstruction (15:15-15:35 PT), level 1 | Rests on |
|---|---|---|---|
| Theorem Z | VALID WITH FIXES (F1, one line) | PROVED, level 0.26M | sixth text, Sections 2-6; third text |
| Corollary Z1 | VALID | PROVED | Z, and Theorem 1 of `one-sided-distribution-3` |
| Corollary Z2 | VALID | **not given to the blind reader** | Z with explicit constants |
| Theorem Y1 | VALID WITH FIXES (F4, F5) | PROVED, level 0.26M | tenth and ninth text |
| Lemma 1 of the eleventh text (Remez inequality on a box) | VALID | PROVED, C = 180 | nothing |
| Corollary Y2 | VALID | PROVED | Y1, and Theorem 1 of `one-sided-distribution-3` |
| Theorem Q10 | VALID WITH FIXES (F4, F5) | PROVED, level 0.26M | sixth text |
| Corollary Q1 | VALID | PROVED | Q10, and Theorem 1 of `one-sided-distribution-3` |
| Theorem X | VALID | PROVED, level 0.41M | seventh text |
| Theorem Y | VALID WITH FIXES (F2, F3) | PROVED | X, and Theorem 1 of `one-sided-distribution-3` |
| **Steps of the proofs without a blind reader:** Lemmas 1-3 and Propositions 4-10 of the eighth text; Propositions 1, 2 of the ninth; Lemmas 1, 2 and Proposition 3 of the tenth; Lemma 2 and Proposition 3 of the eleventh | VALID | not given; the blind reader proved the theorems by his own steps | - |

No hint was asked or given. The two readers are those of Sections 8 to 10. The blind proofs: for Z, Y1 and Q10 one proof (thinning of the clusters for f itself; for model sets a band-limited function on R x R^r sampled at the points of Gamma); for X the averaged Gabor energy with a Liouville argument on the good points.

### 11.3 Which statement follows from which (blind report, Section 8; hostile audit, Section 8.4)
* Z implies Theorems S, T and Corollary U of the sixth text (condition 3. of LB gives |E cap [-2D,-D]| <= 4cM; use F/9). Z implies Z1; Z with sigma = M^theta implies Z2.
* X implies Theorem Y and Theorem W of the seventh text (the mass of a block is <= C M^{1/10}/log D <= C M^{-2/5} there). Theorem V, with |Q-Q| <= c lambda^2/|x|, is not a formal consequence of X.
* Y1 has the same proof as Z, but it does not contain Z formally. Q10 is the part of that proof without full cells; it is not a formal consequence of Y1, because its c depends on sigma only.
* So the sheet has Z1, Z, Z2, the model sets (Y1, Y2) and Y. Theorems T, W and Corollary U of the last version of the sheet are named there as contained in Z and X. They stay valid; Section 10 is their record.

### 11.4 Corrections (made in the files `constructor_8_v2.md` to `constructor_11_v2.md` by `apply_fixes_811.py`)
| No. | Place | What was changed |
|---|---|---|
| F1 | ninth text, proof of Z, Step 3 | distance of points of different cells: 1/4 in place of 1/2 (the slip F1 of Section 10.4) |
| F2 | eighth text, Theorem Y | the case lambda > 1 |
| F3 | eighth text, Theorem Y, third condition | only the parts of E, Sigma in (-C r_0,0) count; the proof uses no more |
| F4 | tenth and eleventh text | the boundary point between the near and the far part is put into a gap between two cells |
| F5 | tenth and eleventh text, "Meaning" | the windows are fixed while M -> infinity; this excludes every far content (T1 below); a remark on structure theorems was too optimistic |
| F6 | all four texts | what the condition on X means, and that it can be dropped |
| F7 (cosmetic) | eighth and eleventh text | class C^{N-1} of the cut-off; letters; N_i >= 6p; constants for 2 sigma |

### 11.5 Improvements, and who has checked them
| Improvement | Proof | Readers | Where it is used |
|---|---|---|---|
| **No condition on X** in Z, Z1, Z2, Q10, Q1, Y1, Y2, X, Y (X with the level M/70) | hostile audit, Sections 1, 8.2, 8.3, and A1 of `audit_hostile_3.md` | its author and the integrator | an addition on the sheet, marked as such |
| **Lemma E'**: M/log^3 M in place of M/log^6 M in Z1, with a constant that depends on f; M/(log^2 M log r_*(M)) in Y2; question (a) near a lattice with e^{C ab log^3(ab)} | hostile audit, Section 8.1 | its author and the integrator | the bound for Z1 is an addition on the sheet, marked as such |
| **Theorem T1**: for r >= 1 condition 1. of Y1 alone is enough, with the level M/2. Reason: as a function of the internal variable the local transform has its frequencies in the compact set W_2 and is tiny outside of W_1; so it is tiny inside, too | hostile audit, Section 3.3 | its author and the integrator | an addition on the sheet, marked as such |
| r_*(M) <= M^C, if \|x_g\| >= b\|z_g\|^{-K} for g in Gamma and Gamma*, \|z_g\| >= 1 | blind report, Lemma 2.1 and the remark after Theorem 4.1 | its author and the integrator | sheet, (2), with the name of the author |
| Theorem Z with a positive proportion of cells that are not full, in place of the condition on the mass | hostile audit, Section 8.5 | its author and the integrator | not used |
| Levels 0.26M (Z, Y1, Q10) and 0.41M (X) | blind report | its author; read by the integrator | not used |

### 11.6 In which range is Theorem 1 of `one-sided-distribution-3` used?
Its blind proof is complete if J^2(1+log J)^3 a b <= c_0 M (Section 10.3). *Z1, Z2:* J <= C log M and a b <= M/log^6 M, inside. *Y2, Q1:* inside, if r_*(M) <= M^C; in general J may be of the order M^{1/2}. *Y:* J of the order M^{1/2}, a b <= M^{1/4}(1+log M), outside: there is one proof, and Proposition 7.1 of `paper/one-sided-uncertainty-critical-distances` gives the last step, too. If the hypotheses of Y hold for |x| >= exp(M^{1/4}), then both checks are complete (as in Section 10.3: M^{1/20}/i <= M^{-1/5} <= c M^{-1/10} there).

### 11.7 Third reading
The integrator read the four texts, the addendum and both reports line by line, computed the constants again, and derived the end of the proof of Z again with the bounds on [-3R,0] only. No gap beyond F1 to F5. The points that decide the validity:
1. *Full cells.* f in a full cell is compared with an interpolation from good cells nearby. The interpolation costs e^{small M}, because the good cells are a positive proportion of all cells; the error of the Taylor polynomial is e^{-(T_0-1)p} with (T_0-1)p >= M+3p.
2. *Why the factor e^{small M} does no harm.* f = e^{3p+3p_1} f_2+g+G. f_2 has no critical pairs, so its far part has almost no energy (e^{-m/5}, m = M/3). g has almost no frequencies below 1/2, and G is tiny on (-infinity,1/2). At the end f itself is cut, with the original sets.
3. *Theorem X.* The densities of the telescoping live on good windows only. The bad windows are reached at the end, first the far rows (Proposition 7), then the middle rows (Proposition 8), then all rows |s| <= c|t| by the lemma on small spectra.
4. *Model sets.* For fixed windows Theorem T1 is the real reason. The part of Y1 that would be needed for windows of the size M^{1/2} is not proved.

### 11.8 What is still open
1. **Question (c):** exceptional sets that are not near a lattice (a pair of dual lattices) or a model set and have critical distances at a power of M scales. For general sets only c log^2 M is known (Theorem B). Theorem Y is a partial result, for products <= M^{1/4} and separated clusters with few pieces and light blocks. Not covered are, for example: clusters of all sizes between M/|x| and 1; clusters with very many pieces, or heavy blocks, away from a lattice; finite unions of cosets or of different lattices (also E and Sigma both near (1/2)Z); model sets with windows of the radius about M^{1/2}, as for combs over a quasicrystal with a Gaussian window.
2. Questions (a) and (b): near a lattice a power of log M is missing.
3. A counterexample is not known. Every counterexample to (c) has, for all large M, critical distances at a power of M scales (Corollary R) and stays away from every fixed lattice (Corollary Z1).

### 11.9 Novelty and credit
New as far as we can tell (short search of the auditor, 30 December 2026). The method belongs to the constructor; T1, E' and 8.2 to 8.5 belong to the hostile auditor. To be credited: N. Lev, A. Olevskii, Invent. Math. 200 (2015), no. 2, 585-606 (measures on R with uniformly discrete support and spectrum; T1 is a one-sided quantitative form of the fact behind it); Y. Yomdin, Israel J. Math. 186 (2011), 45-60 (Remez inequalities for discrete sets; Lemma 1 of the eleventh text is a dual form and is not claimed as new); C. Shubin, R. Vakilian, T. Wolff (Section 10.8). The bibliographic data of the first two were checked at Crossref.

### 11.10 Files of the eighth to the eleventh text
| File | md5 | Content |
|---|---|---|
| `constructor_8.md` | 0d981eacf76c380d59cbb4bceb9663c9 | eighth text: Theorems X, Y; audited version |
| `constructor_8_v2.md` | dd3f999a019ab41411715140676d25ac | the same with the corrections; to be cited |
| `constructor_9.md` | 1dde7934a7d022f48330bf1bbcb3d8a0 | ninth text: Theorem Z, Corollary Z1; audited version |
| `constructor_9_v2.md` | 70940a97350242ff726ca6ec91d56bf6 | the same with the corrections; to be cited |
| `constructor_10.md` | 703e280f8a353c0d989994b896f7264c | tenth text: Theorem Q10 (there "Theorem Q"), Corollary Q1; audited version |
| `constructor_10_v2.md` | 21b0c26e911cd0f788b13fd297ced373 | the same with the corrections; to be cited |
| `constructor_11.md` | 3562d0d04cabade42d543139051c8050 | eleventh text: Theorem Y1, Corollary Y2; audited version |
| `constructor_11_v2.md` | 88214cc2c6296320c23cd7789867abfd | the same with the corrections; to be cited |
| `addendum_9.md` | 7cf86023679f86db8ac2587f7221fafb | addendum to the ninth text: Corollary Z2, the condition on X; unchanged |
| `apply_fixes_811.py` | 7ae6183a9df0461885a387daa89cad65 | makes the corrected versions |
| `blind_statements_8.md` | 8c0c6dc4df2fa9c3b2c77c2d97f61a32 | what the blind reader got |
| `blind_statements_9.md` | cc6eb56ba1624e8cc732cdb04f9178dd | what the blind reader got |
| `blind_statements_10.md` | 2290c8376357adb06743be61d169d5df | what the blind reader got |
| `blind_statements_11.md` | c8fb6a026c13ebffc001cfc3b56ff8a8 | what the blind reader got |
| `audit_hostile_811.md` | 11f4cacc59dca0afbf6ab8d5e0c5f6fd | hostile audit of the four texts, with T1 (Section 3.3) and Section 8 (improvements) |
| `blind_reconstruction_811.md` | 3464663870b69b0988cddc8498f8bfd6 | blind reconstruction of the four texts |
| `code_integrator_811/check_constants.py` | 8f615492f6e4f4a9a2b9b009095349af | integrator: the numerical inequalities of the four texts and of T1, computed again |
| `code_integrator_811/check_constants.txt` | bda5df2e58eeea7969a5cf6c022c1020 | its output |

In the reports the texts are called [C8] to [C11]; [A67] is `audit_hostile_67.md`, [BR67] is `blind_reconstruction_67.md`. The auditor describes his numerical models in Section 6 of his report (illustrations, no proof uses them); the two readers left no programs.
Paper: these texts are not in a paper. `paper/one-sided-uncertainty-critical-distances` was final before them (12:33 PT); its dated note names Corollary Z1 and Theorem Y.

## Recorded (third, fourth and fifth text)

30 December 2026, 11:41 PT. The third text (Section 8) was published in commit b7457d953 (11:20 PT), the fourth and the fifth text (Section 9) in commit 7d1c342ae (11:37 PT). Entered: `problems.yaml` (N130; its target stays `one-sided-distribution-4B`), `catalog/openness/E1_uncertainty.md` (P004-Q6, two lines), `catalog/recheck/LOG.md` and `PROGRESS.md` (two entries each), `STATE.md`, and dated notes in `../one-sided-distribution-4B/AUDIT.md` and `paper/one-sided-uncertainty-square-root/STATUS.md`. N130 stays **partial**, literature status STILL OPEN; no count changed.

Added at 12:42 PT: the paper `one-sided-uncertainty-critical-distances` is final since commit a62359632 (12:33 PT; version 1.0, two independent paper audits). It proves the additions D1 (no condition on X) and R+ of the auditor and the smaller window, which the blind reader of the third text had found; so both paper auditors have checked these three points, too. Step T still has no independent second proof. *(Later note: it has one now, in the form with J'^{2/3}; Section 9.3.)* Entered: `problems.yaml` (N130), `catalog/openness/E1_uncertainty.md` (P004-Q6), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N130 stays **partial**; no count changed.

Entered at 14:07 PT (second proof of Step T, commit 5bebdf77f, 13:28 PT): `problems.yaml` (N130, one sentence), `catalog/openness/E1_uncertainty.md` (P004-Q6), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`.

Entered at 15:55 PT (sixth and seventh text, Section 10; published at 15:50 PT in commit 0bcadcb33): `problems.yaml` (N130, two places; its target stays `one-sided-distribution-4B`), `catalog/openness/E1_uncertainty.md` (P004-Q6), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in `../one-sided-distribution-3/AUDIT.md` and `paper/one-sided-uncertainty-square-root/STATUS.md`. N130 stays **partial**, literature status STILL OPEN; no count changed.

Entered at 16:29 PT (eighth to eleventh text, Section 11; published at 16:24 PT in commit 31c21472d): `problems.yaml` (N130: `our_status`, `short_title`, keywords; its target stays `one-sided-distribution-4B`), `catalog/openness/E1_uncertainty.md` (P004-Q6), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in `../one-sided-distribution-3/AUDIT.md` and `paper/one-sided-uncertainty-square-root/STATUS.md`. N130 stays **partial**, literature status STILL OPEN; no count changed.
