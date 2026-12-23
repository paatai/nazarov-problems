Curated by Paata Ivanisvili

# AUDIT — target `bernoulli-factory-moments-2` (N186; 22 December 2026, PT)

## Verdict (09:42 PT): VERIFIED. N186 is recorded as SOLVED

Theorem 1 (characterization, for (U) and for (P), every α > 0) and Theorem 2 have passed the hostile audit and a complete blind reconstruction. The corollaries have passed both checks, with one exception: the first half of the first bullet of Corollary F (ΣK_k^{−2α} < ∞ implies (U)) has no independent reconstruction. The sheet says so.

**Subject.** Which f:[0,1]→(0,1) have a Bernoulli factory with sup_p E_pN^α < ∞ (property (U)), or with E_pN^α < ∞ for every p (property (P))? Source: Holtz–Nazarov–Peres, *New coins from old, smoothly*, Section 7, last paragraph.

## Files

| File | md5 |
|---|---|
| `constructor_A.md`, audited text (04:09 PT) | 9119fd8d710ef3ae6e020f95f2bda513 |
| `constructor_A.md`, with the section "Errata after the audit" | 821765c9b0042d9e24cc8b65bc116545 |
| `blind_statements_A.md`, `blind_hints_A.md` | 67b6acae508250371b07793505cf94e4, 9f416fb09e7b8242a067a3284ceb71fb |
| `audit_hostile_A.md` (final 04:58 PT), `code_audit_A/` | 407c4159fcaf6c77ec71761f687bd0ff |
| `blind_reconstruction_A.md` (final 07:17 PT), `code_blind_A/` | 18821d304200eee9ea77fb4bd89cf03b |
| `blind_reconstruction_B.md` (final 09:23 PT), `code_blind_B/` | 555f5a7ca3e1a2fd40e3aaa24cb83f82 |

## The checks, claim by claim

(E) is the condition (∂) of the target. "Level 1": from the statements only. "Level 2": after the hints file. On the sheet, Theorem 1 is split into Theorems 1 and 2, and Theorem 2 is Theorem 3.

| Claim | Hostile audit A | Blind A | Blind B | Both checks? |
|---|---|---|---|---|
| (∂) is necessary for (P) | VALID | VALID (level 1) | VALID (level 1) | yes |
| Theorem 1, 1 ⇒ 2 | VALID | VALID (level 2) | VALID (level 1) | yes |
| Theorem 1, 2 ⇒ 3 and 4, every c > 0 | VALID | VALID (level 2) | VALID (level 1; second moments of likelihood ratios instead of the loss of undecided mass) | yes |
| Theorem 1, 3 ⇔ 4 and 3 ⇒ 2 | VALID | VALID (level 2) | VALID (level 1 up to a factor √2 in c; 3 ⇒ 2 at level 2) | yes |
| **Theorem 1, sufficiency 3 ⇒ 1** (one c > 0; hence 2 ⇒ 1, 4 ⇒ 1) | VALID | not reconstructed | **VALID** (level 2, complete; another construction of the unbiased estimator; end points along hint H7) | yes |
| Theorem 2 | VALID | VALID (level 2) | VALID (level 2; a deterministic path instead of a random one) | yes |
| Corollaries A, B | VALID | VALID, given 2 ⇒ 1 | VALID | yes |
| Corollary C | VALID | VALID, complete | first part VALID; last sentence not examined | yes |
| Corollary D, first two statements | VALID | VALID, complete | not examined | yes |
| Corollary D, last statement (an f with (U), not in C^d) | VALID | VALID, given the first half of F | not examined | yes, by another example: the functions f_ε of the first pass have (U) for small ε (Theorem B of `targets/factory-moments`, both checks on 8 December), and f_ε^{(d)}(ξ_j+2^{−j}t) = εψ^{(d)}(t). The sheet uses this |
| Corollary E | VALID | VALID, given B | not examined (it proves B) | yes |
| Corollary F, bullet 1, second half; bullets 2 and 3 | VALID | VALID, complete | not examined | yes |
| **Corollary F, bullet 1, first half** (ΣK_k^{−2α} < ∞ ⇒ (U)) | VALID | sketch only | not examined | **no: hostile audit only** (and readings of the same proof: both paper audits, and the recorder) |

So the sentence "the condition of Corollary B is sufficient but not necessary" rests, in its second half, on a statement without an independent reconstruction.

## Who has read what

- *Proof of Theorem 1 in `constructor_A.md`, line by line:* auditor A (all sections); the author of `catalog/recheck/status_audit_3.md` (Sections 2–7, both directions, VALID, no correction). The construction in Section 6 comes from Section 5 of `catalog/recheck/deep_check_N186_B.md` (first complete characterization, by majorants).
- *The same proofs in the paper* `paper/factory-moments-characterization` (final): two paper audits, each with its own derivation, ACCEPT WITH FIXES, 0 fatal, 0 major.
- *`blind_reconstruction_B.md`:* **only its author has read it.** The author is also the recorder of this file, on instruction of the coordinator. So the record has no separate third reader for that text.
- The recorder read the constructor's proof of the first half of F for this record and found no error. This reading was not blind.

## Second look at `blind_reconstruction_B.md` before recording (09:28–09:40 PT)

Its author derived Sections 2–6 again. One slip, no effect on a result. The report was final, so it is corrected here and not there:
- *Section 5.3, Step 5 (b′) and Step 6.* The rule T̂_g never stops before the time λ′. So for β > 0 the bound P_x(T̂_g > n) ≤ Cκ₀n^{−β} fails for n < λ′ if κ₀ is small, and κ₀ cannot be chosen as in Step 6. *Repair:* put κ₀ = 1 and use P_x(T̂_g > n) ≤ C₀n^{−β} for nv(x) ≤ 1, with C₀ ≥ λ′^β that depends only on λ′ and β, not on k₀ and L. Section 3 needs exactly this form (τ_n ≤ C₀a_n). The constants of regularity then depend on γ, β, λ′ only, and Step 7 is unchanged.

A gap in Lemma 2 of that report (the supremum over all of [0,1]) was found and repaired by its author before the final version.

## Fixes required by the hostile audit

| Fix | Where applied |
|---|---|
| 1. Credits for the construction; Corollary C is Long's up to its form | errata 1, 2 of `constructor_A.md`; sheet, "Credit"; paper |
| 2. One-sided cusp for integers α | erratum 3; sheet; paper |
| 3. Literature status "partially solved (unrefereed preprint)" | erratum 4; sheet; index file |
| 4. The free ranking in the headline; "windows of constant size are not enough" | erratum 5; sheet; index file; paper |

## Why "solved"

The source asks "which functions f can be simulated with a finite α moment" and suspects the form of the answer. Theorem 1 is a necessary and sufficient condition on f alone, for all f:[0,1]→(0,1), every α > 0 and both readings (`audit_hostile_A.md`, Section 4). Objection that remains: the condition contains a choice, one ranking of the scales for each pair (scale, point). A reader who expects a norm or a formula will call this a partial answer. Therefore the headline names the ranking, and a criterion without a choice is listed as open.

## Known and new

- *C. D. Long*, preprint 2612.01357v1 (12 December 2026, unrefereed; two complete readings here, `deep_check_N186_A.md` and `_B.md`, no gap): dual characterization by inequalities between values of f (Theorem 1.1); necessity of the local condition in the interior (Theorem 2.1, Proposition 2.4), that is Corollary C up to its form; failure of the local condition for (U) and for (P) (Theorem 2.5, Proposition 2.7), that is Theorem 2 with ω = 1 in substance. He has no criterion on the smoothness of f, and he says so.
- *New as far as we can tell:* Theorem 1, Corollaries A, B, F, and in Theorem 2 the disjoint bumps and the size of ω for (P). Searches: hostile audit (04:20–04:50 PT), blind B (09:20 PT), paper (09:31 PT).
- *The remark "C² instead of C^{1,1} for α = 1"* in the credits of the old sheet was false and is removed. For α = 1, (U) gives f′ locally Lipschitz in (0,1), and not f ∈ C²(0,1): f_ε″(ξ_j+2^{−j}t) = εψ″(t), while f_ε = ½ on [0,½]. Long does not claim C².

## What stays open

A criterion without a free choice, for example a formula for the best ranking. Not covered and not asked by the source: functions with the values 0 or 1.

## Recorded

Sheet N186 (solution first, then the earlier results in shortened form), `/tmp/coord/yaml/N186.yaml`, log and progress entries, two lines in `catalog/openness/G_prob_comb.md` (block of P047-Q2 and summary).

*Earlier state (07:42 PT): not verified, because blind A had not reconstructed the sufficiency.*

**Note (15:59 PT, 22 December 2026).** (1) `blind_reconstruction_B.md`: Sections 2-6 have now also been read completely by the author of `catalog/recheck/forward_audit_11.md`; no error beyond the slip in Section 5.3 that is repaired above. (2) Corollary F(b): the annex of the same file contains a second, direct proof, which does not use Theorem 1 (level 2: its author knew the statement and the idea named on the sheet, not the proof in `constructor_A.md`). Another reader has checked this proof line by line, and the bound for the cost of the stopping rule numerically for alpha = 1/2, 1, 2: correct. The remark on the status of this item is therefore removed from the sheet and from the index.
