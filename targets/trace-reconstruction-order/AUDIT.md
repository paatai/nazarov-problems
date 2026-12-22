Curated by Paata Ivanisvili

# AUDIT — target `trace-reconstruction-order` (N203; 22 December 2026, PT)

**Subject.** Worst-case trace reconstruction for a fixed deletion probability q. Part 1: how well can two words be told apart by functions of at most k letters of the trace? Part 2: how far can the construction behind the best known lower bound go, in two models? Problem N203 (source: Nazarov–Peres 2017, Section 1).

## Verdict (22 December 2026, 09:01 PT): VERIFIED — N203 becomes PARTIAL
1. **Theorem 1.** For every q ∈ (0,1), n ≥ n_0(q) and 1 ≤ k ≤ log n/(100 log log n) there are words x ≠ y in {0,1}^n with |E f(Y(x)) − E f(Y(y))| ≤ exp(−n^{1/(7k)}) for every [−1,1]-valued function f of at most k coordinates of the padded trace, at arbitrary places.
2. **Theorem 1'.** The same words satisfy the bound exp(−n^{1/(8k)}) for every [−1,1]-valued sum of functions of at most k coordinates each.
3. **Corollary 2.** Statistical-query algorithms with queries of size k need tolerance below exp(−n^{1/(7k)}); for k = 2 below exp(−n^{1/14}). This settles, in a strong form, a goal stated by Chen, De, Lee and Servedio (RANDOM 2024, Section 1.3).
4. **Part 2 (Theorem O1, Lemma O2, Propositions O3, O3', Corollaries O4, O4').** In two models of one step of the known construction (depth b), the certified exponent grows by at most a constant times b. So in the models the iteration gives no lower bound for log T(n) beyond C(log n) log log n.

*Not claimed:* anything new on T(n) for unrestricted estimators; that the exponent 1/(7k) has the right order; that the cap of part 2 holds for the construction itself or for other methods.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 53b751402e1bcd5a3c87364a9fe8fcd6 (audited); 4d1b4adbbb63642483e922508ac4d21c (now) | part 1; only the section "Errata after the audit" was added |
| `constructor_A2.md` | 3e47ae20fe9c01bca982612e5ff6b1d4 (audited); 84fb12078d1cf6b7b00d6a310693c084 (now) | part 2; only the section "Errata after the audit" was added |
| `blind_statements_A.md`, `blind_hints_A.md` | ba3a149f19596c614660fb56e1914933, d60cbe2ebd60ed9df4f2da9883557a7c | statements; hints for level 2 |
| `blind_statements_A2.md` | 3918f863717c3595de8d4ee68041f47b | statements of part 2 |
| `audit_hostile_A.md`, `audit_hostile_A2.md` | d9692674ffaea604c34e50146bf9dd10, d43cf824f8ae4bdb17b8e6a9b99e66fb | each contains one addition that is not verified (see below) |
| `blind_reconstruction_A.md` | 30d61a3fe4f9a826634d36d81de1e17e | part 1 |
| `blind_reconstruction_A2.md` | e288a88a1d9c3c86c04b0da7876918aa | part 2 |

`code_A/`, `code_audit_A/`, `code_audit_A2/`, `code_blind_A/`, `code_blind_A2/`: tests; no proof depends on them. `NOTE_A3.md` and `SKETCH.md` are notes without theorems and were not audited.

## Checks

| Check | Time (PT) | Level | Result |
|---|---|---|---|
| Hostile audit A, part 1 | 06:10–06:40 | – | VALID WITH FIXES (one missing hypothesis in the text of Lemma 4.9; wording of the sheet text) |
| Hostile audit A, part 2 | 07:07–07:15 | – | VALID WITH FIXES (S_0 ≥ 1; M_b = 0; wording) |
| Blind reconstruction A, part 1 | 06:10–08:36 | **level 1:** Proposition 3, Theorem 1 for k = 1, Theorem 1' and Corollary 2 from Theorem 1. **Level 2:** Theorem 1 for k ≥ 2 (hints opened at 07:44) | all VALID, with own complete proofs |
| Blind reconstruction A2, part 2 | 07:07–08:50 | **level 1**, all statements | all VALID; the second inequality of O4, and O4', with S_0 ≥ 1 |
| Third reading | 08:54–09:00 | – | both reconstructions read line by line: correct |

The hostile audits, the third reading and this record are by the same reader. The two blind reconstructions are by two other readers.

**How independent are the proofs?** Theorem 1 for k ≥ 2 was proved twice by the same plan (level 2). The second proof treats the end of the word and the exceptional event differently and has its own estimates. For k = 1 the reconstruction uses the theorem of Nazarov and Peres. Proposition 3 and Theorem O1 were proved in different ways.

| Claim | Hostile audit | Blind | On the sheet |
|---|---|---|---|
| Theorem 1 | VALID, k ≤ log n/(50 log log n) | VALID, k ≤ log n/(100 log log n); every exponent c/k with c < 1/6 if the range is small enough | part (1), range of the blind reconstruction |
| Theorem 1' | VALID | VALID | part (2) |
| Corollary 2 (a)–(c) | VALID | VALID | consequences (b), (c) |
| Consequence for numbers of traces, k fixed places | immediate from Theorem 1 | – | consequence (a) |
| Remark 2' (weaker bound from the unrefereed lower-bound manuscript) | VALID, conditional | – | one sentence in "Credits" |
| Proposition 3 | VALID | VALID | no |
| O1, O2, O3, O3' | VALID (O3' with M_b = 0) | VALID | one paragraph on the model with shared shifts |
| O4, O4' | VALID with S_0 ≥ 1 | VALID with S_0 ≥ 1; counterexample to O4 for S_0 < 1; O4' even with −d−2(b+1) | in the same paragraph, without constants |

## Fixes

| Fix | Status |
|---|---|
| E1 (Lemma 4.9), E2 (meaning of "active", from the blind reconstruction), E3 (range of k), E4 (literature), E5 | errata in `constructor_A.md` |
| S1–S5 of `audit_hostile_A.md` (stronger bound known for k = 1; restricted class named first; f may depend on the pair; numbers of traces; no project language) | in the text of the sheet |
| F1–F5 of `audit_hostile_A2.md` | errata in `constructor_A2.md` |

One correction to the wording accepted in `audit_hostile_A.md`: the upper bound for the least k was given there as O((log n)³), from the second manuscript. The third manuscript gives C(log n)²; the sheet has this value.

## Literature on the question itself (new on the sheet with this record)
The upper bound is now log T(n) ≤ C(1−q)^{−1}(log n)³, without the factor (log log n)⁶. It follows from the proof in *Uniform quasipolynomial-time trace reconstruction* (manuscript without named human authors, 5 October 2026, DOI 10.83295/wutv-gb4e) after a short change of its last comparison (4.23). First complete reading: `catalog/recheck/deep_check_N203_B.md`, Section 18. Second one, with the change written out: `catalog/recheck/deep_check_N203_C.md`. The recorder compared the change with (4.1), (4.2), (4.19), (4.22) and (4.23) of the manuscript: correct.

## Known and new
- **Known:** k = 1 with the stronger bound exp(−cn^{1/3}) (Nazarov–Peres 2017, Theorem 2; De–O'Donnell–Servedio 2017); consecutive letters with exp(−n^{1/5−o(1)}) (Chen–De–Lee–Servedio 2024, Theorem 6; for k-mers Cheng–Grigorescu–Li–Sudan–Zhu, arXiv:2308.14993, Theorem 2). The cancellation along a tree of scales is modelled on the unrefereed lower-bound manuscript of September 2026.
- **New as far as we can tell:** Theorem 1 for k ≥ 2 and arbitrary places, Theorem 1', Corollary 2. Searches of 22 December 2026: 22 arXiv queries and the works citing Chen et al. in two databases.
- **Part 2 and Proposition 3:** elementary; no claim of novelty.

## Decision on the status
The question asks for the growth of T(n) for all estimators; this stays open. The source paper itself proves a lower bound for estimators that see one output letter (Theorem 2 there). Theorem 1 extends it to k letters at arbitrary places. So the progress is "partial", for a restricted class, and the first line of the sheet says so. The remark on small retention probability (target `trace-reconstruction-worst-case`) stays on the sheet.

## Additions that are not part of the verified record
Both are by the hostile auditor and were not checked by anybody else. They are not on the sheet.
1. `audit_hostile_A.md`, Section 8: an estimator that knows the lengths of all traces and reads at most k letters of each trace, adaptively, needs at least (1−2δ)exp(n^{1/(7k)}) traces.
2. `audit_hostile_A2.md`, Section 5: the cap of part 2 without the hypotheses on vanishing moments and on small singleton terms.

## What stays open
The order of log T(n) between c(log n) log log n and C_q(log n)³; the right accuracy for statistics of k ≥ 2 letters; the least k for which statistics of k letters suffice with accuracy exp(−(log n)^A), between c_A log n/log log n and C(log n)².

## Paper (22 December 2026, 10:40 PT)
`paper/trace-reconstruction-few-letters` (final) contains part 1 with a new proof by induction on the scales. Both paper audits checked it line by line. It also contains addition 1 above (lengths of the traces, adaptive reading; Remark 5 and Section 6 there), with a proof that is different from the one in `audit_hostile_A.md`, Section 8. So addition 1 is now checked, and the sheet mentions it together with the paper. Addition 2 is unchanged: not checked, not on the sheet. Credits that were missing in "Known and new": Holenstein et al. 2008, Section 3.2, and Grigorescu–Sudan–Zhu 2022, Theorems 2 and 4 (single letters, sign patterns with vanishing moments); Dudík–Schulman 2003, Lemma 11 (nested words for the deck problem).
