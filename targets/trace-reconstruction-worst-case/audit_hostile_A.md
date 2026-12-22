Curated by Paata Ivanisvili

# Hostile audit A: N203, small retention probability and the deck problem

Audited: `constructor_A.md`. My task named the version with md5 c66a919478dbc7ad42f15cec105aec75. At 04:06 PT the file was replaced by md5 b8153fbdc8bb078d5c8db6a2bd50abb5. I compared the two versions: only the credit to Manvel et al. (1991) for the Thue-Morse example was added (four lines). The audit holds for both.
22 December 2026, 04:05-04:30 PT. The verdicts were saved at 04:22 PT (md5 6099846c44ff1fbcad987ef54a1a2918). No `blind_*` file of the target was opened before that. Section 9 was added later.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 1-7 | VALID |
| Theorem 1 (both bounds, every class of words), Corollaries 1, 2 | VALID |
| Theorem 2 (1), (a) | VALID, from first principles |
| Theorem 2 (b) | VALID, given Theorem 4 of Dudik and Schulman (statement compared with the original, proof not read) |
| Theorem 3 (i), (ii) | VALID as stated. It is **not** an equivalence, see Section 3, point 4 |
| Corollary 3 | VALID (first sentence conditional on the manuscript UB1) |
| Novelty claims and proposed sheet text | VALID WITH FIXES: two missing credits and two wordings (Section 5) |

No mathematical error was found. All required fixes concern credit and wording.

**The source question.** Nothing in this target answers any part of it. The source has "some constant probability q" in the abstract, and the restatement on the sheet fixes q. For fixed q the report proves nothing, and it says so. **Recommendation: keep the status of N203, and add the theorem to the sheet as a remark on small retention probability.**

## 2. Line-by-line check

*Decks (Section 3.1).* Lemma 1: the double count is right, and C(n-j,k-j) >= 1, so the k-deck determines all lower decks for words of the same length. Hence kappa is a true threshold. Lemma 2: right. Lemma 3(a): the shift by one is right; for kappa = 1 the 0-deck is constant. Lemma 3(b): the padded words have length m, are different, and k < m. Lemma 3(c): in the induction for |w| = k+1 the two boundary terms add up to a symmetric expression. Lemma 4: S(k) is defined by Dudik and Schulman as the least n with two different words of length n and equal decks up to k; binary words suffice there; Theorem 4 there is S(k) <= exp((3+o(1))/(2 log 3) log^2 k). The passage to all m >= 2 is right.

*Traces (Section 3.2).* Lemma 5(a), (b): right; the mean does not depend on j. Lemma 6: right, 1-p >= e^{-2p} on [0,1/2] by concavity.

*Theorem 1, lower bound.* Words shorter than kappa have the same probability for x and y, because this probability is N(u,x) p^{|u|} (1-p)^{n-|u|}. So the total variation distance is at most pi, and T >= (1-2 delta)/pi, also for randomized estimators.

*Theorem 1, upper bound.* The kappa-decks are integers, so the normalized decks of two words of the class differ by at least 1/C in some coordinate. The statistic is bounded by one and unbiased given |Y| >= kappa. Chernoff for the number of long traces, Hoeffding with t = 1/(2C), union over the 2^kappa test words v (not over the class): both error terms are at most delta/2. The class may have any number of words. The final estimate 2M + 8 log(2/delta) <= 16 C^2 (kappa+1+log(1/delta)) is right.

*Corollaries 1, 2.* Right. In Corollary 2 I recomputed the bracket kappa(log n + 4) + log(2+L) + 3 + log(1/(1-2 delta)).

*Lemma 7 and Theorem 2.* The padding adds an independent block 0^B, so the trace law of the padded word is an image of the trace law of the short word under one random map; the distance cannot grow. m <= 2 p^{-1/2}; (1/4) log 1000 = 1.7269 > log(2e) = 1.6931. The ranges of n, p, a are right.

*Theorem 3.* (i) p = kappa/(e^2 n) lies in [1/n,1] because 8 <= kappa <= n; tail <= e^{-kappa}; then kappa/2 <= C e^{2 alpha} n^alpha kappa^{-alpha} (log 2n)^beta. (ii) z >= 2, m >= z/2, m <= n, emp/kappa(m) <= 1/e. The two exponents alpha/(1+alpha) and gamma/(1-gamma) are inverse to each other.

*Section 5 of the report.* The comparison with QLB (larger if log(1/p) is much smaller than (log log n)^2) is right. The statement on words z^{n/d} has a two-line proof and does not need the unrefereed source: if k is the least number for which the k-decks of z and z' differ at some w, then N(w,z^R) - N(w,z'^R) = R (N(w,z) - N(w,z')).

## 3. The points of attack

1. *Lower bound of Theorem 1; more than two words.* Survives. In all cases that I computed exactly (n = 2,...,7) the minimal distance over all pairs is at most pi; for 0110, 1001 it is equal to pi. For 600 random classes with 2 to 40 words of length 7 the inequality holds as well.
2. *Upper bound.* Survives. The estimator was run for n = 7, kappa = 4, p = 1/2, delta = 0.1 with T = 63372 traces: no error in 256 runs over all 128 words.
3. *Theorem 2, padding.* Survives (data processing), and it is confirmed by exact computation for all pairs of length 4 and all paddings of length 3.
4. *Theorem 3.* Correct, but both parts are the same implication: **a large deck threshold forces many traces**. (i) is its contrapositive for power bounds. The converse, "a small deck threshold gives an upper bound exp(p^{-alpha} (log n)^C) for all p", is not claimed and not proved. From kappa(n) one gets only T_p(n) <= exp(C kappa(n) log n) for p >= 1/n, without any gain for larger p. So the word "equivalence" must not be used, and "Conversely" in `MAIN_READY.txt` is misleading. A two-sided relation holds only for very small p, see Section 6, statement C.
5. *Literature.* See Section 4.
6. *The source question.* See Section 1.

## 4. Literature and novelty

Read for this audit: McGregor-Price-Vorotnikova 2014 (complete), Dudik-Schulman 2003 (introduction, definitions, Theorem 4), Batu-Kannan-Khanna-McGregor 2004 (complete), Gabrys-Milenkovic 2017, Krishnamurthy-Mazumdar-McGregor-Pal 2019 (Section 5), Ban et al. 2019 (Section 2.1, Theorem 4), Chen et al. 2023 (Section 3), Chase's slides of 11 July 2022 (complete), arXiv:2610.41110 (introduction), the introductions of QLB and UB1, the source. Searches: works that cite Dudik-Schulman (102) and McGregor et al. (53), arXiv (all entries for "trace reconstruction", "deletion channel", "k-deck"; 111 titles), DataCite, seven web searches. Holenstein et al. 2008 was seen only in extracts: their lower bounds are for summary statistics at constant deletion probability. Rubinstein 2023: average case at constant deletion probability; no decks. No paper by an author named Hunter on this subject was found.

**McGregor, Price and Vorotnikova 2014, compared with the claims.**
- Introduction: "Given a sufficient number of traces of length greater than k, we can compute the k-deck and thereby determine x if k is large enough." Then the bounds of Scott and of Dudik and Schulman are quoted. This is only the sufficiency of decks. The lower bound of Dudik and Schulman is not turned into a lower bound for traces.
- Theorem 2: exp(sqrt(n) polylog n) traces suffice if the retention probability is at least c sqrt(log n / n).
- Lemma 12: 2 C(n,i)^2 log(2n) random subsequences of length i determine the number of those that end with 1. This is the sampling estimate in the upper half of Theorem 1, with the same factor C(n,kappa)^2.
- Nothing is said about smaller retention probability or about necessity.

**What is known.**

| Ingredient | Source |
|---|---|
| Decks are what unlimited sampling with short traces can give | Kalashnik 1973; explained by Dudik-Schulman, p. 337 |
| kappa(n) >= log_2 n by Thue-Morse words | Manvel et al. 1991 |
| Deck from traces with C(n,k)^2 samples | McGregor et al. 2014, Section 4 |
| Use only the traces of length at least k (for p >= k/n) | Krishnamurthy et al. 2019, Theorem 16 |
| (n/p)^{O(k)} traces give the k-deck, for every p | Ban et al. 2019, Section 2.1 and Theorem 4 (exponent 2k of 1/p) |
| Short traces of objects with equal decks have the same law; hence a lower bound | Chen et al. 2023, Claim 21 (mixtures, k constant, approximate recovery, number of traces up to n^{-c}/p) |
| **From trace reconstruction at small p to the deck problem** | **Chase, slides of 11 July 2022, p. 26: "running through the trace reconstruction argument with very large deletion parameter (about 1 - n^{-1/2}) recovers the O~(n^{1/2}) bound on the k-deck problem"** |

**Novelty verdict.**
- *Theorem 1.* The statement (order p^{-kappa(n)} for fixed n) was not found. Both halves use known ideas; the proof is short. New as far as I can tell, elementary.
- *Theorem 2.* Not found. It is a quick consequence of the lower bound in Theorem 1 and of known deck constructions. New as far as I can tell.
- *Theorem 3.* The general statement was not found. The mechanism of (i) is known in one case, by Chase's remark: the bound exp(C (n/p)^{1/3}) at p about n^{-1/2} gives kappa(n) = O(sqrt n) again. The report lists these slides as read, but does not mention the remark.

## 5. Required fixes

1. **Credit for Theorem 3.** In Section 6 of the report and on the sheet: "One case of (3) was observed by Chase (slides of a talk, 11 July 2022, p. 26): the argument for the bound exp(O(n^{1/3})), used with p about n^{-1/2}, gives again kappa(n) = O~(sqrt n)." References: Z. Chase, *The separating words, k-deck, and trace reconstruction problems*, slides, One World Combinatorics on Words Seminar, 11 July 2022, https://cow-seminar.github.io/slides/2022/20220711chase.pdf. In print: Z. Chase, *Separating words and trace reconstruction*, STOC 2021, Section 2 ("Connections"): the proof of the bound exp(O(n^{1/3})) "is an analytic version of the proof of the upper bound" n^{1/2+o(1)} for the deck problem.
2. **Credit for the upper half of Theorem 1.** McGregor et al. 2014, Section 4 (sampling with C(n,k)^2 subsequences), and Krishnamurthy et al. 2019, Theorem 16 (only traces of length at least k). The sentence "The upper half refines the known deck method: only traces of length at least kappa are used" should say that this is done there for p >= k/n; for smaller p one has to wait for such traces, and this gives the exponent kappa.
3. **Wording of Theorem 3.** No "equivalence", no "conversely": both parts say that a large deck threshold forces many traces.
4. **Status.** On the sheet the result is a remark, not partial progress on the question. The sentence "For fixed q the theorem gives nothing new" has to stand before the theorem, not after it.

## 6. Optional statements (mine; each needs a second look before it is used)

**A. Dependence on delta.** If pi < 1, then T_p(C,delta) >= log(1/(2 delta))/log(1/(1-pi)).
*Proof.* Let P, Q be the two trace laws in the lower bound. Then the integral of min(P,Q) is at least 1-pi, and min(P^T,Q^T) >= the product of the min(P,Q), so the integral of min(P^T,Q^T) is at least (1-pi)^T. The two error probabilities add up to at least this number. So 2 delta >= (1-pi)^T.
Hence for fixed n, T_p(n,delta) is of the order p^{-kappa(n)} log(1/delta), uniformly for 0 < p <= 1/2 and 0 < delta <= 1/4. For 0110, 1001 the bound (1-pi)^T/2 is the exact optimal error (checked for T <= 5).

**B. Theorem 3(i) with a power of n.** Let lambda, alpha, beta >= 0, C >= 1 and log T_p(n,1/3) <= C n^lambda p^{-alpha} (log 2n)^beta for n >= 2, 1/n <= p <= 1. Then kappa(n) <= C' n^{(lambda+alpha)/(1+alpha)} (log 2n)^{beta/(1+alpha)}, C' = C'(C,alpha).
*Proof.* As in the report, with the additional factor n^lambda: kappa^{1+alpha} <= 2C e^{2 alpha} n^{lambda+alpha} (log 2n)^beta.
The known upper bounds have (lambda,alpha) = (1/3,1/3) (De-O'Donnell-Servedio, for p >= C/sqrt n, which is enough) and (0,1) (UB1). Both give the exponent 1/2 of Krasikov and Roditty. An improvement of that exponent follows from any bound with 2 lambda + alpha < 1.

**C. The two-sided relation for very small p.** For fixed a > 1 and delta, log T_p(n,delta) at p = n^{-a} is of the order kappa(n) log n.
*Proof.* Lower bound: Theorem 1 and Lemma 6 give log T >= kappa(n) ((a-1) log n - 1) + log(1-2 delta). Upper bound: the bracket in the proof of Corollary 2.
So at p = n^{-a}, a > 1, trace reconstruction and the deck problem have the same difficulty.

## 7. Numerical checks (`code_audit_A/`, own programs)

- `decks.py`: kappa(n) = 1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 4, 5, 5, 5, 5, 6 for n = 1,...,16, by exhaustion. So S(1),...,S(5) = 2, 4, 7, 12, 16, the known values. Lemma 1 for all words of length 6, 8, 9. Thue-Morse words up to length 32, also padded: equal decks up to k, different (k+1)-decks.
- `traces.py`: exact trace laws for n <= 7: minimal distance <= pi for five values of p; exact optimal error for 0110, 1001; random classes; Lemma 5(b); padding; Lemma 6 and the constants of the upper bound on grids.
- `bounds.py`: the estimator in simulation; the inequality of Theorem 2 for 10^{-9} <= p <= 10^{-3}; the choices of p and m in Theorem 3; the bracket of Corollary 2 for n <= 47.

## 8. Wording that I accept on the sheet

Head line: "**Our progress:** no progress on the question, which is for fixed q. A verified remark on small retention probability p = 1 - q is in Section 4: for fixed n, the number of traces is of the order p^{-kappa(n)} as p -> 0, where kappa(n) is the threshold of the deck problem; for p = n^{-a} it is more than every power of n."

Section: the theorem of the report with parts (1), (2), (3), after the sentence "The question is for fixed q. The following remark is about another regime; for fixed q it gives nothing new." Then the idea of the proof as proposed. Then:

"*Credits.* That short traces carry only decks is the original motivation of the deck problem (Kalashnik, see [DS03]). For lower bounds this was used in approximate reconstruction from few traces [CDLSS, Claim 21]; for upper bounds the deck was computed from traces in [MPV, Section 4], [KMMP, Theorem 16] and [BCFSS, Theorem 4]. The inequality kappa(n) >= log_2 n is due to Manvel et al. One case of (3) was observed by Chase in a talk of 2022: the argument for the bound exp(O(n^{1/3})) with p about n^{-1/2} gives again kappa(n) = O~(sqrt n). The exact exponent in (1), the bounds in (2) and the general form of (3) seem to be new; the proofs are short. For p -> 0, superpolynomial lower bounds follow also from [QLB]; for p = n^{-a} they are smaller than those in (2)."

"*Open here.* The order of log T_p(n,delta) for p = n^{-a}, 0 < a < 1; the order of kappa(n)."

## 9. Added after the verdicts were saved

I then read `blind_statements_A.md` (md5 14f22b4b78350da01b03d0fedeb1afc8) and `blind_reconstruction_A.md` (final version 04:16 PT, md5 0b10ee44ec3971792338029918ef05e1). The statements given to the reader are those of the report. The reader proves all of them at level 1, with own proofs, and rates all of them VALID. This agrees with my verdicts. In particular:
- The reader found the remark of Chase independently (printed version and talk).
- In Theorem 3(i) the constant C' = 2 e^2 C works, so it does not depend on alpha. I checked this: (2C)^{1/(1+alpha)} e^{2 alpha/(1+alpha)} <= 2 e^2 C for C >= 1.
- Remark 3 of the reader is a two-sided relation at p = kappa(n)/(e^2 n), up to a factor log n. It fits statement C in Section 6.

Both checks are positive.
