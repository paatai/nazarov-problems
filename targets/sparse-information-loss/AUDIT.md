Curated by Paata Ivanisvili

# AUDIT — target `sparse-information-loss` (N028; 22 December 2026, PT)

**Question.** A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), Section 14: if the theory of weighted inequalities is built on sparse operators instead of Calderón–Zygmund operators, "how much information will be lost on this way?" The question is a programme; it fixes neither the operators, nor the inequalities, nor a measure of the loss.

## Verdict (22 December 2026, 02:32 PT; items 3b and 5 added 02:50 PT): VERIFIED — partial answer

Four precise versions of the question are answered: all operators together (1), two weights (2, 3), one weight and a class (4), one weight and the Hilbert transform alone (5). 𝒦₀ is the class of all T with T1 = T\*1 = 0 and |||T||| ≤ 1 (L² norm + size constant + Dini integral); ℳ is the class of the martingale transforms of the lattice of 𝒮.

1. **All operators together: nothing is lost** (Theorems 1, 1′). For inequalities that are monotone in |Tf| and see only |f|. Known in substance.
2. **Two weights: the cancellation is lost** (Theorems 2, 3; Propositions 1, 4). One pair of weights for which all T with T1 ∈ L^∞ and all martingale transforms are bounded, and a sparse operator is not. The difference between 𝒦₀ and the sparse operators consists of the BMO paraproducts and their adjoints. Mean oscillations do not repair the loss.
3. **Two weights: how much** (Theorem 4). At most C(n,Λ)·r against 𝒦₀ if consecutive cubes have ratio ≤ 2^r or if every cube has ≤ 2^r children; the order is attained.
   **3b. Fixed modulus of continuity** (Supplement A). The order r belongs to the normalization by the Dini integral. For kernels with the modulus δt^δ the loss is at most C2^{C(Λ)δr}, and for some families and weights at least c2^{δr}.
4. **One weight** (Theorem 5). At most CΛ(1 + log[w]_{A₂}) against ℳ and against 𝒦₀; the logarithm is attained in both cases. All p: see the addendum.
5. **One weight, the Hilbert transform alone** (Theorem S; the sharp form of Supplement B). ‖𝒜_𝒮‖_{L²(w)} ≤ CΛ[w]_{A₂}^{1/4}‖H‖_{L²(w)} and ≤ CΛ‖H‖^{3/2}_{L²(w)}; both exponents are attained.

N028 is recorded as **partial**. The literature status stays UNCLEAR (no precise statement).

**Two statements had passed only one check when this record was written (02:32 PT):** Theorem 5 (a) with the supremum over 𝒦₀, and Theorem 6 (maximal function). Both paper audits have checked them since, and they are on the sheet; see the addendum.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 8eec5c6097d149879e86f431f19c9113 (audited), ea8ec15795b608a01266e93ad3c1cf7a (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 88b5f78341da7899306b22d02a92228d | hostile audit |
| `blind_statements_A.md` | 6e8cceec1b10277dee4f7c8bfd5d1300 (00:58 PT, used by the blind reconstruction), 9589518694b9191401fa58b94ff9bd52 (01:06 PT, final) | the later version has a stronger Theorem 5 (a) and Theorem 6 |
| `blind_reconstruction_A.md` | afa05aa723c9f2a4c6a915b650ac0e54 | blind reconstruction, level 1 |
| `second_check_supplements.md` | 4096ec9cf6d1788cc2284ec77d77eb84 | check of Supplements A and B; Section 5: Theorem S with proof |
| `second_check_section5.md` | 415fdaca2453703988c2903e8d562a05 | check of Theorem S |

Where the proofs of the later items are: Supplement A: `audit_hostile_A.md`, Section 4. Theorem S: `second_check_supplements.md`, Section 5; it uses the construction and (B1)–(B3) of `audit_hostile_A.md`, Section 5, with the added line in `second_check_supplements.md`, 3.4.

`code_A/`, `code_audit_A/`, `code_blind_A/`, `code_second_check/`, `code_check_section5/`: numerical tests on examples, not used in any proof.

## Checks

- **Hostile audit A** (01:06–02:10 PT). All theorems VALID, no gap. Fixes F1–F6 concern interpretation, credit and wording.
- **Blind reconstruction A** (level 1, from the statements only; 01:06–02:07 PT; all proofs on file at 01:33 PT, literature searched after that). All statements in its file VALID, with own complete proofs. No correction.
- **Third reading** (02:12–02:32 PT) by the recorder, who is the author of the hostile audit and opened the blind report after his verdict was final. The blind proofs were read line by line (tools, Lemmas 3.1–6.1, Theorem A, Propositions 4, M, 8.1); no gap. The proof of Theorem 5 (a) for ℳ on the sheet is the shorter one of `constructor_A.md` (principal cubes, sorting); with Step 0 of the blind proof (⟨σ⟩⟨w⟩ ≤ 𝒩²) and the stopping factor 2 it also gives an absolute constant. The sheet has complete proofs of Theorem 1 (given [LN, Theorem 13.2]), of the upper bound in Theorem 4 and of Theorem 5 (a), and the weights with the main idea for the rest.
- **Supplements A and B** (stated and proved by the author of the hostile audit, Sections 4 and 5 of his report). Checked line by line by the author of the blind reconstruction, 02:12–02:33 PT: both VALID; one trivial line added in (B3); for Supplement A a second derivation with the method of his own report.
- **Theorem S** (stated and proved by the author of the blind reconstruction). Checked line by line by the author of the hostile audit, 02:39–02:46 PT: VALID, no correction; a second proof of one step.
- So items 3b and 5 have one proof and one independent line-by-line check each, not a blind reconstruction. The sheet says this.

| Step | `constructor_A.md` | `blind_reconstruction_A.md` |
|---|---|---|
| Theorems 2, 3 | chain of cubes with a core of 3ⁿ small cubes at its end; an oscillation lemma and a weighted sum over the ancestors | chain that ends at the centre of the cube; comparison with averages on every level, a Hardy type inequality |
| Theorem 4 | negative bumps in free subcubes, three disjoint exceptional sets | the same idea, found independently |
| Theorem 5 (a) | principal cubes, sorting by the size of ⟨σ⟩⟨w⟩, testing; for 𝒦₀ in addition averages of martingale transforms over shifted lattices | random signs, upcrossings and entropy along a random sequence of cubes, testing |
| Theorem 5 (b) | the weight is dominated by two weights that are treated separately | one admissible pair, covered by the estimate for Theorem 3 |

## What was checked twice and what once

| Statement (target) | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorem 1 | VALID | VALID | Theorem 1 |
| Theorem 1′ (measures) | VALID | VALID; N depends also on the mollifier | one sentence |
| Proposition 1 | VALID | VALID | Proposition 2 |
| Theorems 2, 3 | VALID | VALID | Theorem 3 |
| Proposition 4 | VALID with c_n | VALID with (9/64)(1 − 1/e); constant checked in the third reading | Proposition 4 |
| Theorem 4 | VALID, with fixes in the interpretation | VALID | Theorem 5 |
| Theorem 5 (a), supremum over ℳ | VALID with C_n | VALID with an absolute constant; proof checked in the third reading | Theorem 7 (a) |
| Theorem 5 (b) | VALID | VALID | Theorem 7 (b) |
| **Theorem 5 (a), supremum over 𝒦₀** | VALID | **not in its file**; both paper audits: complete and correct | since 04:34 PT: text after Theorem 7 |
| **Theorem 6** | VALID | **not in its file**, only a remark on the dyadic analogue for ℳ; both paper audits: complete and correct | since 04:34 PT: text after Theorem 7 |
| Theorem 1 is equivalent to two-sided pointwise domination (Proposition M) | checked in the third reading | proved | one sentence |
| Supplement A (fixed modulus) | proved there | checked by its author, VALID, second derivation | Proposition 6 |
| Supplement B (H alone, exponent 1/6) | proved there | checked by its author, VALID; replaced by Theorem S | no |
| Theorem S (H alone, exponents 1/4 and 3/2) | checked by its author, VALID | proved by its author | Theorem 8 |

## Fixes

- F1–F6 are listed as errata at the end of `constructor_A.md`, together with the points of the blind reconstruction (constants, Proposition M, a new credit). They are applied on the sheet.
- F2: the order r in Theorem 4 belongs to the normalization by the Dini integral. The sheet says this; the case of a fixed Hölder modulus is Proposition 6 of the sheet.

## Known and new

- **Known in substance:** Theorem 1 ([LN, Theorem 13.2] and smoothed sparse operators; Lacey 2016, Theorem D; one Banach function space: Rutsky 2016, Nieraeth 2026). Proposition 1 follows at once from David–Journé; its dyadic analogue is due to Fragkiadaki and Holmes Fay (Rev. Mat. Iberoam. 39 (2023), Section 2.3; found by the blind reconstruction, read at the source).
- **Known for the Hilbert transform alone:** boundedness for two weights without boundedness of sparse operators (Lacey–Sawyer–Uriarte-Tuero 2012, Section 10; Reguera–Scurry 2013, Theorem 1.9).
- **New as far as we can tell:** Theorems 2 and 3 (one pair of weights for all these operators at once), Proposition 4, Theorems 4 and 5.
- Supplement A and Theorem S: new as far as we can tell. The upper bound in Theorem S uses the argument of Hytönen and Pérez for mixed bounds (Anal. PDE 6 (2013), Theorem 1.3); they also show that [w]_{A₂} ≤ C‖T‖_{L²(w)} is false for every T (their (1.5)). A form of [σ]_{A_∞} ≤ C‖H‖ with integrals over 2I goes back to Fujii (1978; quoted by Tsutsui, Proc. Japan Acad. 90 (2014), Remark 2.7, in his preprint 2.3; Fujii's paper itself was not accessible). The idea of masses at the zeros of Hγ: Lacey–Sawyer–Uriarte-Tuero, Reguera–Scurry. For X = L²(w), T = H, Theorem S improves ‖𝒜_𝒮‖ ≤ C‖T‖² of Nieraeth (Theorem A).
- Theorem 5 answers a remark of Fragkiadaki and Holmes Fay: martingale transforms alone control sparse operators on L²(w) up to one logarithm, and not without it.

## Open

- One operator other than H on one weight, for instance one Riesz transform for n ≥ 2.
- The pairs of weights for which all operators of 𝒦₀ are bounded.
- The exact exponential rate for a fixed Hölder modulus (between 2^{δr} and 2^{C(Λ)δr}).
- Theorem S for p ≠ 2 (Theorem 5 is settled for all p, see the addendum); matrix weights; items 2–5 for m-linear operators, m ≥ 2.

## Recorded

22 December 2026, 02:32 PT: sheet N028, index entry `/tmp/coord/yaml/N028.yaml`, `/tmp/coord/log/N028.md`, `/tmp/coord/progress/N028.md`, `catalog/openness/A2_weights.md` (block P103-Q1).

22 December 2026, 02:50 PT: items 3b and 5 added to the sheet (Proposition 6, Theorem 8), to the index entry, log, progress and openness files.

22 December 2026, 03:21 PT: paper `paper/sparse-information-loss/`, draft 1, not yet audited. It contains Theorem 5 (a) for 𝒦₀ and Theorem 6 with complete proofs; its `STATUS.md` asks both paper auditors to check them.

## Addendum (22 December 2026, 04:34 PT): the paper is final

`paper/sparse-information-loss/` (26 pages, `main.tex` md5 eaf16e99c44e3de667e6dea1eacea7c2) passed two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`: ACCEPT WITH FIXES, all proofs complete and correct; the one major point concerned credit). It contains complete proofs of items 1–5.

*Checked again there:* Theorem 5 (a) for 𝒦₀ and Theorem 6 (maximal function) by both paper audits; with the hostile audit these are three checks.

*New in the paper, not in the reports of this folder.* Each of these statements was found in a paper audit and has one proof and one independent line-by-line check (`paper/sparse-information-loss/SECOND_CHECK_optional.md`):
1. **All p** (Theorem 7 of the paper): Theorem 5 and Theorem 6 hold for all 1 < p < ∞, with [w]_{A_p} in place of [w]_{A₂}.
2. **Dependence on Λ** (Remark 6.2 of the paper): in item 3b the exponent C(Λ)δr has to grow linearly in Λ, and in item 3 C(n,Λ) ≥ c_nΛ.
3. **One-sided operators** (Remark 9.4 of the paper): for K(x,y) = 0, y > x, the loss on one weight in A₂ can be [w]^{1/2}, so item 5 does not hold for every single operator.

*Credits added on the sheet and in the paper:* one-sided operators (Aimar, Forzani and Martín-Reyes 1997; Green, Petrov and Wick, arXiv:2511.23313; Lerner, arXiv:2612.03762; Wu and Xie, arXiv:2612.10151); the result of Rutsky (2016) for operators from X to Y.

## Addendum (22 December 2026, 09:05 PT): parts 2, 3, 4

Two points of the section "Open" are settled since, and one in part. *One operator other than H on one weight, and Theorem S for p ≠ 2:* settled for homogeneous singular integrals with smooth kernels, completely for the power of [w] if the kernels are real-analytic (`targets/sparse-information-loss-2/AUDIT.md`, `targets/sparse-information-loss-3/AUDIT.md`). *m-linear operators, m ≥ 2:* nothing is lost if two functions carry no weight; one free function costs at most the root of a logarithm; a power is lost if all functions carry the same weight (`targets/sparse-information-loss-4/AUDIT.md`). On the sheet these are Theorems 9 and 10; the numbers of the older statements have not changed.
