Curated by Paata Ivanisvili

# AUDIT — target `scalar-to-convex-body` (N032; third run, eighteenth pass; 21 December 2026, PT)

**Question (N032, P114-Q3).** Does scalar sparse domination of a linear operator $T$ imply convex body domination of $T\otimes I_d$?
**Outcome.** Yes. This is Theorem A of A. Laukkarinen and E. Lorist, arXiv:2608.24802v2 (10 December 2026, preprint) [LL]. N032 is recorded as **solved in the literature**; the credit belongs to them. Our proof (`constructor_A.md`) is a second write-up of the case $r=s=1$ with a pointwise reading of their randomization lemma. One statement in it is not in [LL]: the converse of Lerner's criterion.

## Files
| file | md5 | content |
|---|---|---|
| `constructor_A.md` | a66aeea26bd9a8c3cb7adb47d27d94db (before the errata: 409cace8c8327d8f1b4f070016acf7ed) | our proof; errata E1–E5 at the end |
| `audit_hostile_A.md` | 3be50b6032d9b9c9ef309453ff3f0663 | hostile audit of `constructor_A.md` and `preprint_check.md`; numerics in `code_audit_A/` |
| `blind_statements_A.md` | 2c88debb4a7e3d0b7d7dc37020c9cc1b | statements for the blind reconstruction |
| `blind_reconstruction_A.md` | a7dfbbe145f6dfdaf664369d52808ea7 | blind reconstruction, level 1; numerics in `code_blind_A/` |
| `preprint_check.md` | 901fff95c9f05e06831cbe49537df930 | line-by-line check of [LL], version 2; Section 9: a second proof for all exponents |
| `catalog/recheck/second_check_N032.md` | 83524d4553772f02dfe6a2c837717d74 | second check of the literature solution |

## Checks of our own proof
* **Hostile audit A**, 20:16–21:07 PT. Mathematics: Proposition 2, Theorems 1, 3–6, Corollary 7 VALID. Text: VALID WITH FIXES F1–F5 (credit, statement on the sheet, citations).
* **Blind reconstruction A, level 1.** First complete version 19:37 PT, before any literature search; final version 20:15 PT. Proposition 2 and Theorem 1 VALID, with own complete proofs; the preprint was not opened. It proves more than asked: Proposition 2′ with Remarks (a), (c) covers arbitrary cubes, subadditive operators, the truncation operator $\mathcal M_T$ over all of $\mathbb R^N$, and needs no covering property of the lattices.
* **Third reading** (21:20 PT, by the recorder, who is also hostile auditor A): the blind reconstruction was checked line by line; no error. The proof printed on the sheet is that of Proposition 2′ with $G=\mathbb R^N$.

| claim | hostile audit | blind reconstruction | on the sheet |
|---|---|---|---|
| Proposition 2; the form for $\mathcal M_T$ and sublinear $T$ | VALID (Proposition 2; Proposition 2⁺ of the audit) | VALID (Propositions 2, 2′, Remarks (a), (c)) | yes, with proof |
| Theorem 1 (constant depending on $d$, order $d^2$) | VALID | VALID | yes, as a second proof |
| Corollary 7, (i) ⇔ (iii): sparse domination ⇔ weak type of $T$ and of the truncation operator | VALID | VALID (Section 5, with Lerner's theorem) | yes |
| Theorem 3 (order $d$), Theorem 5 (forms), rest of Corollary 7 | VALID | not covered | no; contained in [LL] |
| Theorem 4 (a) (linear growth, dyadic) | VALID | not covered | no; [LL], Remark 4.6 |
| **Theorem 4 (b)** (linear growth for the Hilbert transform, fixed sparseness) | VALID | not covered | **no: one check only** |
| **Theorem 6** (one lattice, arbitrary measure) | VALID | not covered | **no: one check only** |
| `preprint_check.md`, Theorem R (all $(r,s)$) | VALID | not covered | no; the statement is in [LL] |
| `audit_hostile_A.md`, Theorem S (arbitrary cubes, constant linear in $J$) | written by the auditor | not covered | no: no second check |

## Checks of the literature solution
Three readings, all with the verdict "complete and correct": `catalog/recheck/sweep2_A.md` (block N032; Remark 4.6 only skimmed), `preprint_check.md`, and `catalog/recheck/second_check_N032.md` (with Section 5 of `audit_hostile_A.md`).
*Independence.* The author of the last one read the whole source and worked through the proof of Theorem A (ii) before opening the other two, but wrote the verdict only after reading them, and checked Theorem A (i) and Remark 4.6 after that. So the rule "own verdict in writing first" is not met to the letter. The sheet and the index therefore say "checked by two readers", not "independently".

## Fixes
* **F1–F5** (`constructor_A.md`): applied as errata E1–E5 at the end of the file.
* **P1–P3** (`preprint_check.md`; the file is not changed, read it with these corrections):
  * P1. Section 6, "The ideas were found independently here (the random removal is in the coordinator's sketch)", and Section 10, "an independent proof of the (1,1) case" and "that was found independently", are withdrawn; see E1.
  * P2. Section 9, remark after Theorem R: "bounded on $L^p\times L^{p'}$, $1<p<\infty$" must read "$r<p<s'$".
  * P3. Section 6, "What Part 1 adds": add the references of E4; of Theorem 4 only the statement for the Hilbert transform (and one operator for all $d$) is additional.

## Known and new
* Known: Theorem 1 with linear dependence on $d$, the form version, the randomization ([LL]); weak type bounds for $T$ and $\mathcal M_T$ imply convex body domination (Claro et al. 2026, Theorem 1; for forms Muller–Rivera-Ríos 2022, Theorem 11, and Hytönen 2024, Example 5.11); weak type bounds imply sparse domination (Lerner 2016, Theorem 4.2).
* New as far as we can tell: pointwise sparse domination implies the weak type (1,1) of $\mathcal M_T$. A weaker bound for its level sets is implicit in the proof of [LL], Lemma 4.2.
* Would be new, one check only: Theorem 4 (b), Theorem 6.

## Open
For the question of the source: nothing. A question of this project: the order of $\inf C/\eta$ in pointwise convex body domination for the Hilbert transform, between $\sqrt d$ and $d$, if the sparseness constant $\eta$ may depend on $d$.

## Recorded
21 December 2026, 21:28 PT: sheet N032 (literature status SOLVED; the earlier partial results of `targets/convex-body-domination/` shortened), index entry `/tmp/coord/yaml/N032.yaml`, `catalog/openness/A2_weights.md` (P114-Q3), `catalog/recheck/second_check_N032.md`.
