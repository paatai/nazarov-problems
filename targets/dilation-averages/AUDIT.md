Curated by Paata Ivanisvili

# AUDIT — target `dilation-averages` (problem N104, text A; 30 December 2026, PT)

**Subject.** Bobkov and Nazarov (2007, p. 55) on the way from the dimension-free dilation inequality (1.1) to the sharp one (1.3): "it is not clear whether one can go in the opposit direction". The sheet had: a change of scale for n = 1; formal properties of A ↦ A_δ are not enough; applications of (1.1), (1.2) through affine maps are not enough for n ≥ 2 unless they look like segments. The new text gives a derivation for all n, says what (1.1) contributes to it, and describes all bounds of this kind.

## Verdict: VERIFIED (hostile audit: no fatal gap, VALID, two theorems VALID WITH FIXES; blind reconstruction passed, level 1)

| Claim | Hostile audit (06:06–06:27 PT) | Blind reconstruction (06:06–06:20 PT) |
|---|---|---|
| Theorem 1: every true bound w(K∖A) ≤ c for all A with C ⊂ A_δ is an average of the definition over segments that start in C, plus C ⊂ A | VALID, hardest step proved a second time (D1) | PROVED, level 1 |
| Theorem 2: (1.1) for large planar discs returns every such average | VALID | PROVED, level 1, with ε_R = 100kδ^(−2)R^(−1/2) for all R |
| Theorem 3: bounds that come from (1.1), (1.2) through Borel maps are such averages | VALID WITH FIXES (description: F1, F2) | PROVED, level 1 |
| Theorem 4: a measure m that gives (1.3), and (1.5) for −∞ < κ ≤ 1/2, without a set A | VALID WITH FIXES (credit F3, reference F4) | PROVED, level 1 (same route as the sheet: localization) |
| Theorem 5: (1.3) in all dimensions from (1.1) for planar discs | VALID | PROVED; "its hypothesis is not needed logically" |
| Corollary 6, Proposition 7 | VALID | Proposition 7 PROVED |

**The remark that both checks make.** The proof of Theorem 5 stays complete if (1.1) is replaced by the definition of A_δ. The exponent 1/n comes from Theorem 4, i.e. from the Brunn–Minkowski inequality and needles. Every text on this result has to say this.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A_v1_audited.md` | 88ed4c2abc6c8136e8000c13b06beb65 | audited text (version 1) |
| `constructor_A.md` | 18def2a113b85291edc554c221bbf630 | version 2, with all fixes; list in its Section 12 |
| `audit_hostile_A.md`, `audit_code_A/` | 30ae75128f034194bb0a970dbc08b2f7 | hostile audit, programs |
| `blind_statements_A.md` | ba5129420862840d0d36b8cd7fd2754a | statements given to the blind reader |
| `blind_reconstruction_A.md` | 8ff150d66c2f963ac24a6696541bdd81 | blind reconstruction |
| `log.md`, `code/` | | constructor's log and tests |

## Fixes
| Fix | Content | Carried out |
|---|---|---|
| F1 | Theorem 3 with several maps: an average for each single A only | text, Section 0; sheet; paper |
| F2 | "yes" only in a formal sense; (1.1) can be left out; the theorem speaks about bounds, not about proofs | text, Sections 0, 6, 7, 10; sheet, statement of the result and list of what is open; paper, introduction |
| F3 | Theorem 4 is the dual form of Fradelizi's proof (2009) for s ≤ 1/2 | text, Section 8; sheet; paper |
| F4 | compactness of κ-concave measures: Borell 1974, not 1975 (his Theorem 2.2 is stated for κ ≤ 0; the proof is the same for κ > 0); short proof | text, end of Section 5; paper |
| C1–C7 | one slip, (1.5) defined, m = 0, order of cases, supremum not attained, one set of core points for all A, size of R | text; paper |

## Read by the integrator (third reader)
Whole text and both reports: no error found. D1 of the hostile audit was derived again: correct. The paper uses D1 in place of the random construction, and the form of Theorem 2(a) of the blind reconstruction (no condition on R).

## Recorded

30 December 2026, 07:01 PT. Published in commit 0a5eb57bb (06:53 PT), with the draft paper `dilation-averages` and the three votes. Entered: `problems.yaml` (N104; its target is this folder now), `catalog/openness/D_convex.md` (P051-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in `STATUS.md` of the three older papers. N104: **partial → solved**, as a remark about a method (3 of 3; `catalog/recheck/panel_N104_v3_G.md` to `panel_N104_v3_I.md`); literature status UNCLEAR. Counts: 112 solved here (95 solved, 17 disproved), 43 partial, 82 solved in the literature, 0 open.

30 December 2026, 07:26 PT. The paper `dilation-averages` is final (version 1.0, commit a59bcb0bb, 07:22 PT). Both paper auditors derived every proof again, also D1. Entered: `problems.yaml` (N104), `catalog/openness/D_convex.md` (P051-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, `STATUS.md` of the three older papers.

**Added on 30 December 2026, 10:27 PT.** The label of N104 is **partial** again, by the review of pull request #9: the derivation of this folder does not need the dimension-free inequality. This is the reason of the two earlier votes for partial. From 06:53 PT to 10:26 PT the label was solved as a remark about a method, after a vote of 3 to 0. Fixed decision at that time: N104 stays partial (at 12:21 PT the label was changed because of a new theorem, see the next note). The theorems of this folder and their checks are not concerned. Counts: 113 solved here (96 solved, 17 disproved), 42 partial, 82 solved in the literature, 0 open.

**Added on 30 December 2026, 12:21 PT.** N104 is **solved, the answer is yes**, since 30 December 2026, 12:21 PT (commit d4d7849f9; votes 3 of 3, `catalog/recheck/panel_N104_v4_A.md` to `panel_N104_v4_C.md`), by a new theorem: `../dilation-self-improvement-3/AUDIT.md`. (1.1), used for half-space cuts of convex bodies in all higher dimensions, gives the Brunn–Minkowski inequality for convex bodies with the exponent 1/n, by a change of scale; the known reduction to segments then gives (1.3). For the volume alone the Brunn–Minkowski inequality can take the place of (1.1); for homogeneous measures on cones (1.1) in all dimensions is necessary and sufficient. The theorems of this folder and their checks are not concerned. The derivation of this folder does not need (1.1); the new one gets the Brunn–Minkowski inequality from (1.1), and this removes the reason of the review. There is no contradiction to the duality theorem: it says that every bound for all A with C ⊂ A_δ is an average of the definition; in order to find the average one needs information about volumes, and this comes from (1.1) in the new derivation. The question at the end of the paper (`paper/dilation-averages`, Section 5) is answered in part: in the new derivation (1.1) is not replaced by the definition of A_δ, and the exponent comes from a change of scale, but a decomposition into segments is used. A derivation without it is not known.
