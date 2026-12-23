Curated by Paata Ivanisvili

# AUDIT — target `semi-one-sided-6` (N134, sixth pass); 22 December 2026, PT

**Subject.** Nazarov's question whether the factor log(ab) in his semi-one-sided uniqueness theorem (Theorem 2.4 of the 1993 paper) can be removed. It is reduced to a lemma on H² functions h with ‖h‖ ≤ 1, ∫_F|h|² ≤ ρ² and at most n nonzero coefficients below N: is |ĥ(N)| ≤ Cⁿρ^ϑ? (`targets/semi-one-sided/`, `-2/`, `-4/`, `-5/`.) This pass treats low coefficients that form clusters.

## Verdict (11:50 PT): VERIFIED — N134 stays PARTIAL
Notation: 0 < η < 1, R(η) = min{r ≥ 1 : η^r < 1−η}; the distances of the low coefficients from N lie in K_1 ∪ … ∪ K_q, x_j = min K_j, max K_{j−1} ≤ ηx_j.
1. **Clusters of bounded width (Theorem 1, Corollaries 2, 3).** If K_j ⊂ [x_j, x_j+w] for all j and |F| ≥ ν, then |ĥ(N)| ≤ √2ρ^{ν−R(η)(w+1)(1−ν)}, with no dependence on q or n. So the inequality of the lemma holds for these heads when |F| > R(w+1)/(R(w+1)+1). For w = 0 this is Theorem H and Proposition 11.4 of the paper.
2. **A bounded number of clusters of arbitrary width (Theorem 4, Corollary 5).** Each of them costs an additional factor 2^{width}ρ^{−3(1−ν)}.
3. **Tools (Lemmas 2.2, 2.3).** The Gram determinants D(y+T) of the reversed partial sums of δ, and the quotients D(y+W)/D(y+T), T ⊂ W, are non-decreasing in the shift y.
4. **Addition with two independent proofs:** w+1 can be replaced by #W if all sets K_j−x_j lie in one finite set W.

*Not claimed:* the lemma in general, N134, a bound whose exponent does not depend on w, a new case of the question.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 994ddeb735f0bb811fb7cb9cdec51bd4 | with the section "Errata after the audit"; before it 000826e7c8e72aac94b7b3f943bedc51 (the version that was checked) |
| `audit_hostile_A.md` | 8179ddde2dcddebd2d0aaf896bc7767f | hostile audit, first version 11:27 PT, final 11:40 PT |
| `blind_statements_A.md` | 7928ac87dc7b48cab6676015fb8fb365 | statements for the blind reader; compared: the same statements |
| `blind_reconstruction_A.md` | ad5242b292d23d02efccc67222a5dc0f | blind reconstruction, level 1, final 11:09 PT |

`code_A/`, `code_audit_A/`, `code_blind_A/`: tests only; no proof uses them.

## Checks
- **Hostile audit A** (10:58–11:40 PT). Lemmas 2.1–2.5, Theorems 1 and 4, Corollaries 2, 3, 5 VALID, every step derived again; Remarks 3.1, 3.2, 3.4, 3.5 (implication) valid; one inexact sentence in Remark 3.3. Exact tests in rational arithmetic (3000 cases of Theorem 1 with r ≤ 3 and a near block) and tests with outer functions (120 cases). Fixes F1–F6, all minor.
- **Blind reconstruction A** (level 1; 10:59–11:09 PT; proofs written by 11:04 PT). All seven statements VALID with own proofs, no correction. Monotonicity by projections (D(y'+T) belongs to the projections of the vectors with the index set y+T); arbitrary clusters by a direct construction of v (this proof is on the sheet). Exact tests (3000 cases) and the exact extremal values of |ĥ(N)| for 828 examples.
- **Third reading** (by the recorder, who is also the hostile auditor; the blind report was opened only after the final version of the audit). Read line by line: correct. The two proofs are independent; both reports found the addition 4.

| claim | hostile audit | blind reconstruction | on the sheet, item (10) |
|---|---|---|---|
| Lemmas 2.2, 2.3 | VALID | VALID | in the proof of (a) |
| Theorem 1, Corollaries 2, 3 (L = 0, lacunary) | VALID | VALID | (a), complete proof |
| Corollary 3 with a near block [1, L] | VALID | VALID | not stated |
| Theorem 4, Corollary 5 (L = 0, lacunary) | VALID | VALID | (b), complete proof |
| w+1 replaced by #W | Section 8.1 | Remark A | (a) |

## Fixes
F1–F6 are listed at the end of `constructor_A.md`. None concerns a statement or a proof of Sections 1 and 2.

## Known and new
- *Known:* the determinant formula for the least norm (Pourahmadi, Bondon 2002) and the duality (Nakazi 1984; Pourahmadi–Inoue–Kasahara 2007); Hadamard's inequality, Schur complements; the case of one-element clusters (`paper/semi-one-sided`, Section 11).
- *New as far as we can tell:* clusters with w ≥ 1, the use of the shift monotonicity as a potential, clusters of arbitrary width. Novelty moderate; the proofs are short.
- *Not seen in full text:* P. Bondon, J. Time Ser. Anal. 26 (2005), no. 4, 519–525 ("simple bounds for the prediction error variance" when observations are missing; abstract only). To be opened before this goes into a paper.

## Additions of the hostile audit that are NOT part of the verified record (one reader each)
(i) *Theorem J* (`audit_hostile_A.md`, 8.3), a new case of the question: no logarithm is needed if the spectral set consists of a window of length O(b), of a set of measure at most b whose distribution over the scales has bounded entropy, and of any number of sets of diameter at most c/a, c < 1/R(η), at lacunary distances. It contains Theorem I and Corollary D.2 of the paper up to constants. **Needs a second reader; if confirmed, it is the main consequence of this pass for the question itself.** (ii) *Lemma 8.2:* all low coefficients of one scale are removed in one step, in the dual form; close to Lemmas E and M of `targets/semi-one-sided/blind_reconstruction.md`. (iii) The weak form with log log (Corollary D.1 of the paper) for every C_0 > 16 instead of 1600: now two independent proofs (8.4 and Theorem 4.1 of that file); not on the sheet. (iv) *Proposition N(a)* (8.5): for blocks of arbitrary length the product of the one-step factors (12.1) of the paper is not bounded by Cⁿρ^{−τ(1−ν)}; so the question at the end of Remark 12.1(b) there has a negative answer, and Lemma 2.4 alone cannot give a bound that is uniform in w. (v) *Proposition N(b):* inequality (3.1) of `constructor_A.md` fails for the functions of Corollary 3, exponentially in the mass.

## What stays open
The question; the lemma for many low coefficients in each of many scales, in particular for long blocks (w(1−|F|) not small in item 1); the inequality cost_μ(K) ≤ c_0exp(B|K|+Aμ(𝕋)) for the sets K of their distances (`targets/semi-one-sided-5/AUDIT.md`).

## Record
Sheet N134: status line (sixth pass), item (10) with proof, "Limits", credit, "Still open", audit records. Corrected on the sheet at the same time: the best constant in item (1) (and in (6) for q = 1) is no longer open; it is π² (`paper/distributional-uncertainty-tail`). Openness file `catalog/openness/E1_uncertainty.md` (P005-Q5), index entry, log and progress entries handed over. *Status:* partial, unchanged; literature status STILL OPEN. The paper `paper/semi-one-sided` (version 4) does not contain this pass; nothing in it becomes false.
