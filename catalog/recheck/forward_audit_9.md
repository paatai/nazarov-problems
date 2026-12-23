Curated by Paata Ivanisvili

# Forward audit 9: N125, N144, N145, N187

22 December 2026, PT. Started 15:26, first version 15:50, **final version 15:54**. None of the four problems is own work of the author of this report, who changed nothing except this file. Old and new texts, tested on copies: `/tmp/coord/forward/9.md` (numbers in the last column). Most of them were entered on the sheets by a recorder at 15:51–15:52; I compared the new sheets with the proposals and compiled copies: correct. Still to be decided: 8, 9a, 9b (`scripts/build_report.py`).

**Result.** All four theorems stand; no DOUBT. N125 and N187 are complete answers to definite questions. N144 and N145 are the soft entries: there the source makes a suggestion and states an expectation, not a problem. Both can stay with the words "solved in the natural reading", but the results table and the summary of `REPORT.md` have to show this, and two sentences on the sheets contradict the label.

| Problem | Verdict | Question fully answered? | Hostile audit / blind reconstruction (in `targets/`) | Own attack | Text changes |
|---|---|---|---|---|---|
| **N125** solved | **KEEP** | Yes: all n and l, one absolute δ, open and closed discs; also the inequality asked for in 1993 | `exponential-sum-zeros-2/audit_hostile_A.md` VALID; `blind_reconstruction_A.md` VALID, level 2, own complete proof with another constant (`blind_reconstruction_B.md` was stopped and is no check) | Proof derived again line by line, all constants; sums with a zero of order n − 1 (n = 4, 9, 16): the excess in \|z\| < R stays below R | Sheet: none. `REPORT.md`, Section 4, lists the solved theorem under "What failed" (9a, 9b). Optional: 10, 13 |
| **N144** solved | **KEEP, TEXT** (softest entry) | The source fixes no statement. All four operations that it names have a rule. Not covered: quotients with cancelling zeros, or in classes not closed under division, if the weight is irregular (said on the sheet and in `our_status`) | `bang-degree-2/audit_hostile_A.md` VALID; `blind_reconstruction_A.md` VALID, level 1. Products in every class with absolute constants: added after these checks, see below | All proofs derived again line by line; six classes tested, also irregular ones: no violation | Needed: 1, 3, 4. Recommended: 6, 8, 15. Optional: 14, 16, 17 |
| **N145** solved | **KEEP, TEXT** (soft) | Yes for the question as restated: a linear bound holds for A(s) = s and fails for A(s) = s log^α(s + e), 0 < α ≤ 1 (φ ≠ x, 1 − x), the two families named by the source. A criterion for irregular weights is open (said everywhere) | the same two files, and `bang-degree/audit_hostile_A.md`, `blind_reconstruction_A.md` (level 1), all VALID | Upper bounds, sharp threshold, algebra weights, large weights and both special weights derived again line by line; loss κ^j of the j-th derivative confirmed for j ≤ 60 | Needed: 2. Recommended: 7, 8 |
| **N187** solved | **KEEP, TEXT** | Yes: every N, all real frequencies, one absolute constant, in L²(3I) itself. The bound is on I, as the source needs it in (9); on 3I it is impossible | `flat-orthonormal-bases/audit_hostile_D.md` VALID; `blind_reconstruction_D.md` VALID, level 1, own complete proof | All six steps derived again; polynomials, clusters, lattices, lacunary, random and multiple complex frequencies: the identity holds, sup d·\|v_j\|² ≤ 1.0 | Needed: 5 (short title is right only for \|I\| = 1). Optional: 11, 12 |

All four sheets have a literature search from December 2026; no new one was made.

## N125
1. Quotation: the Russian original could not be opened here; the hostile auditor compared it with a scan. The sheet gives both sources, and the theorem answers both.
2. The stronger hypothesis (at most n − 1 zeros in discs of radius εn) is open. Sheet and `our_status` say so, but `REPORT.md`, Section 4, prints the solved theorem as the name of the failed target `hciz-stable-nonvanishing`. The same happens to other answered problems (N056 and N127, for example); the change of the script marks all of them.
3. Two records outside the sheet still have "n > 4" for the older result of Voorhoeve; the sheet was corrected to n ≥ 4 at 06:50 PT.

## N144
1. The quotation is exact (compared with arXiv v2, p. 5, and with the journal, p. 63; these two agree word for word). The first arXiv version opens the paragraph with "We finish the introduction with some suggestion", so the authors themselves do not call it a problem. This should be on the sheet (15).
2. The sheet says "This is why the problem is not counted as open or solved", and it is counted as solved (1).
3. Hostile audit and blind reconstruction passed the product rule only for regular classes. The printed form (every class, absolute constants) comes from a paper audit and had one second reader; `our_status` says this, the sheet does not (3). I derived it again completely (paper, Lemmas 3.1, 3.2, 4.1, Theorems 1.2 and 1.5; also Theorem 1.1 on zeros): correct. So it now has two independent readers (4).
4. The part that is not covered is small: for M_k ≤ α^k k! the quotient rule can be applied in a Cauchy class, and for A(j)/j nondecreasing cancelling zeros are treated. Only irregular weights are left (17).
5. If an entry leaves the list because its source fixes no statement (this is discussed for N019), N144 must be treated in the same way. The label "partial" would not be better: no definite question remains open.

## N145
1. The quotation is exact (arXiv v2 and journal): "it looks probable, that Bang's degree has a certain invariance". The restatement (a linear bound in some logarithmically convex class) is natural, is not trivial, and has a definite answer. So the argument against N144 does not apply here.
2. The sheet says "there is no precise statement that could be called open or solved" (2).
3. The expected invariance is confirmed only in a changed form: for A(j)/j → ∞ the threshold e becomes κe, and every linear bound fails. Sheet and `our_status` say this clearly; the short title should name the expectation (7).
4. Item (9), a bound by some function of the degree, was added by the auditor. The main step was proved independently in the blind reconstruction (Section 8.1), and I derived the rest again: correct.

## N187
1. Both versions of the source were opened; both quotations are exact. The sheet quotes Theorem 1.1 from the first version; two of its bounds are better in the published version (11).
2. A bound on all of 3I is impossible for every admissible inner product, not only for that of L²(3I); one sentence with proof is proposed (12). This closes the only other reading that I can see.
3. "We do not know a construction": the basis is explicit up to one real parameter, and at least half of all parameters in [0, 1] work. The sheet says so.

## For the final report
1. *Open-ended questions.* In ten counted entries the source fixes no statement, by their own index text or by the reports of the other lists: N002, N012, N019, N073, N143, N144, N145, N147, N148, N150. Only N144 and N145 are in my list. They should be treated alike. I recommend keeping them and naming them in one sentence of the summary; change 8 has the sentence, and the ten numbers can be put in the place of "N144 and N145 among them".
2. *Status UNCLEAR.* On N144, N145 and N148 (and N143, see forward audit 17) the sheet gave as the reason for this status that nothing can be called solved, although the entry is counted (1, 2, 18). The sheet N012 still says "so no paper can settle it as stated"; this should be changed to "so the literature status is neither open nor solved".
