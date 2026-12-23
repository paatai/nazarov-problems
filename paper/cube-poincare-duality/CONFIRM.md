Curated by Paata Ivanisvili

# CONFIRM: `paper/cube-poincare-duality/` (problems N205 and N207)

Independent reading of the merged version, Monday 21 December 2026, 17:30–17:50 PT. I did not write, audit or merge the paper.
File read: `main.tex`, md5 `ee3e41d0c9aabb0e2875fb313ef89fb1` (the same at the start and at the end). Statement and formula numbers are those of the compiled paper.

## Verdict: CONFIRMED

No statement and no proof is wrong, nothing in the paper is stronger than what was verified, all fixes of both paper audits are in the text, and none of them
damaged anything. No correction of `main.tex` is needed, so there is no `corrections.diff`. One entry of `STATUS.md` can be updated (Section 6, item 1).

## 1. Demanded fixes

"Verbatim": the text demanded by the audit occurs exactly once in `main.tex`, and the old text no longer occurs. The difference between draft 1 (md5 `8d922ee8…`) and the
final file consists of the places below and of the two changes named after the table. Both files `fixes.diff` were applied to draft 1 and compared with the final file word by word; they
demand nothing beyond the texts of the audits.

| Fix | Place (line of `main.tex`) | In the final text | Correct in its context, nothing damaged |
|---|---|---|---|
| Audit 1, 1a (MAJOR, credit) | §1.5 (178) | merged with audit 2, 1b | yes. All parts are there: C = π/2 for 2 ≤ q ≤ ∞, complex-valued g, the case β = 1 in the proof of Theorem 5.1, part 1; the later proofs; the duality with p = 1. Agrees with the source and with the sheet of N207 |
| Audit 1, 1b | §7.1 (540) | own wording | yes: "for scalar-valued g", then the proof is credited; the lemma itself is for Hilbert spaces, and this is said |
| Audit 1, 1c | references (890) | verbatim | yes |
| Audit 1, 2 | §1.5 (176) | verbatim | yes |
| Audit 1, 3a–3j | §8 (639–727) | verbatim, 10 places | yes. No "T_2" is left; the constant T_p at p = 2 and the operator T_{≥2} are now distinct |
| Audit 1, 4 | §1.2 (73) | contained in audit 2, 2a | yes: "for 1 ≤ p ≤ 2" |
| Audit 1, 5 | §3.3, Step 1 (348) | in the wording of audit 2, 6 | yes. The conclusion of Step 1 still follows |
| Audit 1, 6 | §9.3 (788) | sentence deleted | yes; the information is in §1.2 |
| Audit 1, 7 | §9.2 (780) | not followed literally: "from floating-point computations", no folder name | accepted. The reason is in `STATUS.md`; Section 3.4 no longer names folders, so the pointer would be empty |
| Audit 1, 8a, 8b | Appendix A (804, 831) | verbatim | yes; the program is unchanged except for this comment |
| Audit 1, optional (c_p in Prop. 1.3(b)) | §§1.3, 7.2 | done, see audit 2, 3a–3e | yes |
| Audit 2, 1a (MAJOR, credit) | §1.5 (176) | merged with audit 1, 2 | yes: Hytönen–Naor, §2, for the field Tg; then p = 1 |
| Audit 2, 1b | §1.5 (178) | merged with audit 1, 1a | yes. "smaller than π/2 for 2 ≤ q ≤ 4" is right: 1/s_q ≤ 1/s_4 = 1.3478 < 1.5708 |
| Audit 2, 1c | §6.3 (535) | verbatim except for the last clause | yes; same meaning |
| Audit 2, 1d | references (919) | entry present, in alphabetical order | yes, cited |
| Audit 2, 2a, 2b | §1.2 (73), references (937) | verbatim | yes, cited |
| Audit 2, 3a | Prop. 1.3(b) (159) | "T_p ≥ c_p ≥ (2/π)^{4−3p}" | yes; the proof ends with T_p ≥ c_p from (1.3) |
| Audit 2, 3b | after Prop. 1.3 (162) | equivalent text | yes: each older bound is compared with the constant to which it belongs |
| Audit 2, 3c, 3d | (7.1) and its proof (565–571) | verbatim | yes, re-derived (Section 3) |
| Audit 2, 3e | §7.2 (576–584) | own version without the letter κ | yes, re-derived. The two weights have the product 1 because (4−3p)/p = 1 − 4/q |
| Audit 2, 3f | Remark 7.2 (589) | equivalent text | yes; the preprint is marked as unrefereed, and its Theorem 2.4 with Corollary 6.1 (case q = 2 there) claims exactly this |
| Audit 2, 4 | after Cor. 1.1 (106) | verbatim | yes: the equality cases of Theorem 1 with mean zero are 0 and c·x_j |
| Audit 2, 5 | after Theorem 4 (144) | verbatim | yes: C_p^p is the constant of (1.2) for complex-valued functions |
| Audit 2, 6 | §3.3, Step 1 (348) | verbatim | yes |
| Audit 2, 7 | abstract (48) | verbatim | yes |
| Audit 2, 8a, 8b | §6.2 (518), §1.2 (77) | verbatim | yes. (14) and Corollary 3 are the numbers of the published version (opened) |
| Audit 2, 9 | §9.1 (775) | extended: the question, the search, the consequence | yes. With Rg = (Eg, Tg) on Ω_n, Lemma 4.1 (q_1 = 4) and §8.1 give the stated consequence |

Two further changes are not demanded by an audit: the list of three programs in §3.4 became a description without file names (its statements agree with the stored outputs of these
programs), and §8.1 has a label. Both are correct.

## 2. Statements

Compared with `targets/cube-poincare-duality/` (`AUDIT.md`, `constructor_A.md`, `audit_hostile_A.md`) and with the sheets of N205 and N207.

| Paper | Verified as | Result |
|---|---|---|
| Theorem 1, Theorem 2, Theorem 3 | B, A, Q | same ranges, same equality cases (p < 2, q > 2) |
| Theorem 4 | H | same: 2 ≤ q ≤ 2.001, 1.9991 ≤ p ≤ 2 |
| Corollary 1.1, answers to (Q1), (Q2) and to Problem 1.10 of the companion paper | C, D; hostile audit, §7 item 1 | same |
| Corollary 1.2 | Gaussian corollary with F3 and F4 | same; the density proof is complete |
| Proposition 1.3(a) | E' | same; the companion paper (md5 `84c5f4da…`) has the statements and numbers that are cited |
| Proposition 1.3(b), (7.1) | for T_p: hostile audit, §7 item 3; for c_p: both paper audits, and N207, item (5) | listed in `STATUS.md`; correct |
| Lemma 3.2, Table 2 (minors), Remarks 3.4(b), (c), 7.2 | new in the text, listed in `STATUS.md` | correct, checked again |
| Lemma 4.1 for every q_1 > 2 | hostile audit, §3 | correct |

The abstract and the introduction claim nothing beyond these statements.

## 3. Proofs

I read the proof of Theorem 1 completely: Section 3, then Lemma 4.1 with Theorem 2, then Section 5. I also read Lemma 2.1, Sections 6–8 and all passages that the fixes changed. I found no step
that I cannot justify. In particular:

- (3.3) and (3.4): the factor 1/3, the excluded quadruple and the factor s/4 + 4 are right. (3.10): the three pairings give equal sums, and K(∅,∅;∅,∅) = 0.
- Lemma 3.3: the degrees are at most 5 (no empty set) and 4 (one empty set); after the translations n_4 = 1 + n_4', and n_BC = 1 + ·, n_BD = 1 + ·, the points (3.7) and (3.8) are exactly those that
  Lemma 3.2 needs (792 and 35 points). Step 4 is right: both sides are (3/2)σ³ + 12σ².
- Equality in Theorem 3: the three coordinates are right and force at most one non-zero coefficient. Equality passes to 2 < q < 4 by (4.5) and to 4/3 ≤ p < 2 by (5.1).
- (7.1) and Proposition 1.3(b): |Eg| ≤ |Eg_0| + λ and |Tg| ≤ |Tg_0| + (π/2)λ, Theorem 3 for g_0, and the scaling ∫(t − cλ)_+^4 λ^{q−5} dλ = c^{−(q−4)} t^q · const are right.
- Section 8: all constants were recomputed; the last bracket is 0.1530… > 0.15.

**The computation.** It is used at one place, Step 5 of Lemma 3.3.

1. The program of Appendix A, extracted from the final `main.tex`, runs in 2.3 s without a failed check, prints the pivots of Table 2 and ends with `[1419, 260, 36]`.
2. It covers the claim. It runs through all 1715 non-zero vectors of region counts with sum at most 6; these contain (3.7) and (3.8). Its matrices are the printed ones, its function `phi` agrees line by line with
   Table 1 and (V2), and one order of the elements per vector of counts is enough by Step 1 (equal diagonal and equal off-diagonal entries of G_3ooo).
3. Own check, independent of the program: I read the ten matrices from the display in Section 3.2, typed the vectors from Table 1 and (V2), and expanded the difference of the two sides of (3.6) as a polynomial in the
   seven region counts. It is the zero polynomial for each of the 11 choices of empty sets, with degrees 5, 4 and 3. All principal minors of all ten matrices are positive.
4. The exact programs in `code_audit1/` and `code_audit2/` were rerun on a copy with the final `main.tex`: all pass, and the minors agree with Table 2.
5. The example of Section 9.1 was recomputed exactly (both fractions agree).

Evidence only: random tests of Theorems 1 and 2, of (7.1) and of Proposition 1.3(b) for n ≤ 5 gave no ratio above 1. An own gradient search for n = 2, …, 5 found the maximum 1 in (1.6) for q = 4, 6, 8, 9, in agreement with Section 9.2; for the stronger form of Section 9.1 it found the maximum 1 for q = 4
and values above 1 for q = 6, 8, 9 (1.0065 for q = 6), in agreement with Section 9.1. The search for vector-valued g (Problem 9.3) was rerun: maximum 1.

## 4. Open problems and credit

- Problems 9.1–9.3 and the question in Section 9.1 are proved neither in the paper nor on the sheets of N205 and N207. The interval [1.1122, 4/3] for p_c agrees with the sheets.
- The credits agree with the sheet of N207. The strongest wording for novelty is "As far as we know … are new".
- Sources opened (third-party texts in a temporary folder), with the cited statements found: Ben Efraim–Lust-Piquard (Theorem 5.1, part 1, and its proof: constant k_1 = π/2 for β = 1), Hytönen–Naor (§2, Theorem 2.1, (3.1)–(3.4)), Ivanisvili–Li–van Handel–Volberg (§3: the proof of Lemma 7.1), Zhang–Yang
  (Theorem 2.5 and the quotation), Han–Wang (Theorem 2.4, Corollary 6.1), Ivanisvili–Nazarov–Volberg 2018 (§1, §3.5.1, Corollary 3.5, Lemma A.1), Ivanisvili–Volberg 2017 (published version: Corollary 3, (14)) and 2020 ((12)), Durcik–Ivanisvili–Roos (§1.5, Theorem 1.10) and its second part (Theorem 1.3), Bobkov–Volzone (p. 3).

## 5. Form

Author line and disclosure sentence as prescribed (the sentence occurs once, line 885); no other name of the excluded kind and no e-mail address (Appendix A names the programming language of the printed program, which is needed to run it). A copy compiled in three passes: 0 errors, 0 warnings, 0 undefined
references, 0 overfull boxes, 18 pages, 21 references, all cited. The text of the new PDF is identical with that of `main.pdf`. The md5 values of `main.tex`, `main.pdf` and of both audit files in `STATUS.md` are right.

## 6. Anything else

None of these points needs a change of the paper.

1. `STATUS.md`, table "Sources": the md5 `11c33c87…` of `constructor_A.md` is that of the version of 14:16 PT, which the author of the paper read. Since 16:20 PT the file has the md5 `f2084e8aa716d6aa9b4086218a52e874`; it is the old
   file with `constructor_A_fixes.diff` (F1–F6) applied (checked).
2. The sheet of N205, item (viii), now has the Gaussian inequality with constant 1 for 8/7 ≤ p ≤ 2. This is more than Corollary 1.2. The paper does not say that the range 8/7 ≤ p < 4/3 is open in Gauss space, so there is no contradiction.
3. A reader who compares Section 9.2 with the stored logs should use `weak_form_search.txt`. The log `theoremA_search.txt` in the same folder has values above 1 for q = 6 and q = 8; it tests the stronger form of Section 9.1, not (1.6), so it does not contradict Section 9.2.
