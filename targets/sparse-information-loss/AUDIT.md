Curated by Paata Ivanisvili

# AUDIT — target `sparse-information-loss` (N028; 22 December 2026, PT)

**Question.** A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), Section 14: if the theory of weighted inequalities is built on sparse operators instead of Calderón–Zygmund operators, "how much information will be lost on this way?" The question is a programme; it fixes neither the operators, nor the inequalities, nor a measure of the loss.

## Verdict (22 December 2026, 02:32 PT): VERIFIED — partial answer

Four precise versions of the question are answered. 𝒦₀ is the class of all T with T1 = T\*1 = 0 and |||T||| ≤ 1 (L² norm + size constant + Dini integral); ℳ is the class of the martingale transforms of the lattice of 𝒮.

1. **All operators together: nothing is lost** (Theorems 1, 1′). For inequalities that are monotone in |Tf| and see only |f|. Known in substance.
2. **Two weights: the cancellation is lost** (Theorems 2, 3; Propositions 1, 4). One pair of weights for which all T with T1 ∈ L^∞ and all martingale transforms are bounded, and a sparse operator is not. The difference between 𝒦₀ and the sparse operators consists of the BMO paraproducts and their adjoints. Mean oscillations do not repair the loss.
3. **Two weights: how much** (Theorem 4). At most C(n,Λ)·r against 𝒦₀ if consecutive cubes have ratio ≤ 2^r or if every cube has ≤ 2^r children; the order is attained.
4. **One weight** (Theorem 5). At most CΛ(1 + log[w]_{A₂}) against ℳ; the logarithm is attained, also against 𝒦₀.

N028 is recorded as **partial**. The literature status stays UNCLEAR (no precise statement).

**Two statements have passed only one check and are not recorded:** Theorem 5 (a) with the supremum over 𝒦₀, and Theorem 6 (maximal function). See the table below.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 8eec5c6097d149879e86f431f19c9113 (audited), ea8ec15795b608a01266e93ad3c1cf7a (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 88b5f78341da7899306b22d02a92228d | hostile audit |
| `blind_statements_A.md` | 6e8cceec1b10277dee4f7c8bfd5d1300 (00:58 PT, used by the blind reconstruction), 9589518694b9191401fa58b94ff9bd52 (01:06 PT, final) | the later version has a stronger Theorem 5 (a) and Theorem 6 |
| `blind_reconstruction_A.md` | afa05aa723c9f2a4c6a915b650ac0e54 | blind reconstruction, level 1 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical tests on examples, not used in any proof.

## Checks

- **Hostile audit A** (01:06–02:10 PT). All theorems VALID, no gap. Fixes F1–F6 concern interpretation, credit and wording.
- **Blind reconstruction A** (level 1, from the statements only; 01:06–02:07 PT; all proofs on file at 01:33 PT, literature searched after that). All statements in its file VALID, with own complete proofs. No correction.
- **Third reading** (02:12–02:32 PT) by the recorder, who is the author of the hostile audit and opened the blind report after his verdict was final. The blind proofs were read line by line (tools, Lemmas 3.1–6.1, Theorem A, Propositions 4, M, 8.1); no gap. The proof of Theorem 5 (a) for ℳ on the sheet is the shorter one of `constructor_A.md` (principal cubes, sorting); with Step 0 of the blind proof (⟨σ⟩⟨w⟩ ≤ 𝒩²) and the stopping factor 2 it also gives an absolute constant. The sheet has complete proofs of Theorem 1 (given [LN, Theorem 13.2]), of the upper bound in Theorem 4 and of Theorem 5 (a), and the weights with the main idea for the rest.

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
| Theorem 5 (a), supremum over ℳ | VALID with C_n | VALID with an absolute constant; proof checked in the third reading | Theorem 6 (a) |
| Theorem 5 (b) | VALID | VALID | Theorem 6 (b) |
| **Theorem 5 (a), supremum over 𝒦₀** | VALID | **not in its file** | **no** |
| **Theorem 6** | VALID | **not in its file**; only a remark on the dyadic analogue for ℳ | **no** |
| Theorem 1 is equivalent to two-sided pointwise domination (Proposition M) | checked in the third reading | proved | one sentence |
| Audit, Sections 4 and 5 (two supplements of the auditor) | proposed there | not covered; second check under way | no |

## Fixes

- F1–F6 are listed as errata at the end of `constructor_A.md`, together with the points of the blind reconstruction (constants, Proposition M, a new credit). They are applied on the sheet.
- F2: the order r in Theorem 4 belongs to the normalization by the Dini integral. The sheet says this and lists the case of a fixed Hölder modulus as not settled.

## Known and new

- **Known in substance:** Theorem 1 ([LN, Theorem 13.2] and smoothed sparse operators; Lacey 2016, Theorem D; one Banach function space: Rutsky 2016, Nieraeth 2026). Proposition 1 follows at once from David–Journé; its dyadic analogue is due to Fragkiadaki and Holmes Fay (Rev. Mat. Iberoam. 39 (2023), Section 2.3; found by the blind reconstruction, read at the source).
- **Known for the Hilbert transform alone:** boundedness for two weights without boundedness of sparse operators (Lacey–Sawyer–Uriarte-Tuero 2012, Section 10; Reguera–Scurry 2013, Theorem 1.9).
- **New as far as we can tell:** Theorems 2 and 3 (one pair of weights for all these operators at once), Proposition 4, Theorems 4 and 5.
- Theorem 5 answers a remark of Fragkiadaki and Holmes Fay: martingale transforms alone control sparse operators on L²(w) up to one logarithm, and not without it.

## Open

- The loss for one given operator on one weight, for instance the Hilbert transform.
- The pairs of weights for which all operators of 𝒦₀ are bounded.
- Theorem 4 for a fixed modulus of continuity.
- Theorem 5 for p ≠ 2; matrix weights.

## Recorded

22 December 2026, 02:32 PT: sheet N028, index entry `/tmp/coord/yaml/N028.yaml`, `/tmp/coord/log/N028.md`, `/tmp/coord/progress/N028.md`, `catalog/openness/A2_weights.md` (block P103-Q1).
