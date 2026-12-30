Curated by Paata Ivanisvili

# Revisions — paper/small-exceptional-sets

## Version 2 (30 December 2026, 12:08 PT), base: version 1, `main.tex` md5 `e70763daad7cd56437f16b6c62642ae3`

**Reason.** The rate for large n was improved from C(log log(1/x))²/log(1/x) to Cx^{1/21}(log(e/x))^{2/3} (target `targets/small-exceptional-sets-2`).

**Numbers.** All numbers of sections, theorems, lemmas, remarks and equations in Sections 1 to 8 are the same as in version 1. The new statements in the introduction, Theorem 1.4 and Corollary 1.5, stand at the end of Section 1.1, and their formulas have no numbers. Section 9 is new. The old Section 9 "What remains open" is now Section 10, and its formula (9.1) is now (10.1). So a reference to Section 9.1, 9.2 or (9.1) of version 1 has to be changed to 10.1, 10.2, (10.1).

| Place | Change |
|---|---|
| Date | Version 2, 30 December 2026 |
| Abstract | the power rate, and the optimal rate for all n; what is quoted for the second part |
| Section 1.1, end | new: Theorem 1.4 (power rate, all n ≥ 1, factor Cn), Corollary 1.5 (exponent Cn/log(1/x) for all n, sup norm and L^q), three sentences on their proof |
| Section 1.2, *The rate for all n* | one clause: the first rate in Corollary 1.5 is optimal up to a constant; the word "this" replaced by "the bound (1.6)" |
| Section 1.2, *Companion papers* | comparison of the rates: powers of \|E\| with larger exponents than 1/21 |
| Section 1.2, last paragraph | Theorem 1.4 added to the list of new theorems |
| Section 1.3, end | new paragraph *The power rate* (four sentences) |
| Section 1.4 | Section 9 added |
| Section 8, title | "Proofs of Theorems 1.1 and 1.3" (before: "Proofs of the theorems") |
| Section 8, before Proposition 8.2 | Proposition 8.2 is used in the proof of Corollary 1.5 (before: "not used elsewhere in this paper") |
| Section 8, after Proposition 8.2 | one sentence at the end: what Corollary 1.5 and Theorem 9.1 say about the condition (8.1) |
| Section 9 | **new**: complete proof of the power rate; Theorem 9.1, Lemmas 9.2–9.9, Proposition 9.10, Lemma 9.11, proofs of Theorem 1.4 and Corollary 1.5, Remarks 9.12, 9.13 |
| Section 10.1 (old 9.1) | rewritten: for all n the order is known; for n → ∞ the bounds are 2√x and Cx^{1/21}(log(e/x))^{2/3}; the sentence "not even whether B_∞(x) = O(x^c)" and the paragraph on the reason for the logarithms are deleted |
| Section 10.2 (old 9.2) | "which is better than Theorem 1.4"; the dated note on [ZO] is now part of the text, with one more sentence |
| [ZO] | "companion preprint, version 1.2, December 2026" |

### Version 2, final text (12:32 PT): the two paper audits of version 2 are merged

| Fix (1.x = report 1, 2.x = report 2) | Place | Class |
|---|---|---|
| 1.1 relation to [ZO]: for log(en) ≤ x^(−3/49) a direct consequence of [ZO, Theorem 1.4] has a smaller coefficient of n; bound for sup_I\|P\| for all n, with proof | Section 1.1, after Theorem 1.4; Section 10.2; sheet N234, "A linear rate at the centre" | minor |
| 2.1a, b, c credit and use of the Nikolskii-type inequality [Er, Theorem 2.3] (Kós, Denisov); why Corollary 2.2 is not sufficient in the proof of Theorem 1.4. The merger opened [Er]: the introduction speaks of the bound for \|f(0)\|, and the text says this now | Section 2.1; Section 1.1, after Corollary 1.5; Section 9.11 | minor |
| 2.2 the last sentences describe both parts | abstract | cosmetic |
| 2.3 "For all n this is Corollary 1.5" | Section 8, before Proposition 8.2 | cosmetic |
| 1.3 reason for the terms with log(en) and n^(5/2) in (9.4) | Section 9.3 | cosmetic |
| 1.4 letter λ in place of a in Lemma 9.2 (a is the index of P_a) | Lemma 9.2, proofs of Lemmas 9.5 and 9.6 | cosmetic |
| 1.2 "For the sup norm" | Section 10.1 | cosmetic |
| 2.4 the case \|X\| > 1/50 | Section 10.2; sheet | cosmetic |
| optional 2.O1: n ≥ Cβ^(−1)log(e/β) is sufficient in Theorem 9.1 (also in the hostile audit of the target, addition 2′; derived again by the merger) | Remark 9.12(c) | optional |
| optional 2.O2: Theorem 1.4 for the L^q norms, factor 4^(1/q)Cn (proof also in report 1, O1; derived again by the merger) | Remark 9.12(b) | optional |

**Not applied:**
- **1.O1** (L^q norms, fixed q < ∞: a power of x for ALL n ≥ 1, without an error term). Complete proof in `AUDIT_paper_v2_1.md`, ready to be inserted as Remark 9.12(d). Only auditor 1 has read it; by the rules a second reading is necessary. *(Note, 14:22 PT: the second reading is done, VALID; applied in version 2.1, see below.)*
- 2.O3 (what Theorem 1.4 would give in Section 3 of `paper/zygmund-exponent-one`): not necessary, not checked.

The exact old and new texts are in `code_audit_v2_1/merged_fixes.diff`. The version line of the paper stays "Version 2, 30 December 2026"; the draft with the same line has the md5 `612c07025260037f102de440acd9434b`.

No other sentence, proof or constant of version 1 was changed. The exact differences are in `version1_to_version2.diff`.

**Pages:** 27 (version 1: 18).

## Version 2.1 (30 December 2026, 14:22 PT), base: version 2, `main.tex` md5 `7038837801b46569f81a5dd123e3e705`

**Reason.** The second reading of two statements of version 2 is finished (`SECOND_READING_v2.md`): both are valid. All its remarks are carried out.

| Place | Change | Source |
|---|---|---|
| Version line | "Version 2.1, 30 December 2026" | — |
| Abstract | "then the rate is optimal" → "then, for the sup norm, the rate is optimal": for the L^q norms with fixed q < ∞ this would contradict the new Remark 9.12(d) | integrator |
| Section 1.1, after Theorem 1.4 | the bound that follows from [ZO, Theorem 1.4] has the additional term C(log(en))^14 in place of log(Cn) | second reading, Section 1 |
| Section 1.1, after Corollary 1.5 | new sentence: the second rate of the corollary is not optimal; for fixed q < ∞ a power of x is possible for all n | second reading, 3b |
| Remark 9.12 | new item (d) with proof: the L^q norms for fixed q < ∞ and all n ≥ 1, without an error term | second reading, 3a; found by paper auditor 1 of version 2 (O1) |

No theorem, no proof and no number of version 2 changed. The exact texts are in `version2_to_version2.1.diff`. **Pages:** 27, as before.

On the sheet N234 the corresponding sentences were adapted (header, first theorem, checks, open points).

## Version 2.1, revision 1 (30 December 2026, 15:22 PT): a credit

30 December 2026, 15:22 PT: from `main.tex` md5 `f2d18197c8dddd06f86da8a66f282055` to `f7e73ccee4123a1a1ab3e7b89796ed4b`. Section 1.2, *General sets*: one sentence on an older theorem of B. S. Tsirelson (1974), from which an inequality for measurable sets with an unspecified constant follows, as in `paper/turan-small-sets`; new reference [Ts]. No theorem, proof or number of a statement changed.
