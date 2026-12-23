Curated by Paata Ivanisvili

# Status — paper/factory-moments-characterization

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Text change after the final version (15:59 PT, 22 December 2026).** Credit to C. D. Long completed, in three places (Section 1.6, twice; Section 2.3): the proof of Lemma 2.2 and its use, the idea of the main lemma of the step from (2) to (3), the inequality at the end points, and the disjoint bumps in the case of (U). No theorem, proof or number changed; the new sentences were not read by the paper auditors. `main.tex` md5 9e0ee39ea59cc70357580851c6b95a7a, `main.pdf` md5 06bb27b8a6e6f767bda7ab60502e74d4; the md5 values elsewhere in this file belong to the version before.

- **Title:** *Bernoulli factories with a finite moment: a characterization by local polynomial approximation*. **Pages:** 25, 22 references. **Final version:** 22 December 2026, 09:33 PT.
- **Problem:** N186, target `bernoulli-factory-moments-2`. The question of Holtz, Nazarov and Peres is answered for f:[0,1] → (0,1), every α > 0 and both readings (uniform and pointwise). The criterion contains a free ranking of the scales; the paper says so in the abstract, in Theorem 1.1 and in Section 10. It is not a classical Besov condition.
- **Paper audits** (both read draft 1, `main.tex` md5 df96965d509e37187744af788a8f2657): `AUDIT_paper_1.md` b0d992bd266fc4094fd6c3e61ca8b368 (ACCEPT WITH FIXES, 0 fatal, 0 major, 11 minor); `AUDIT_paper_2.md` 9e1b61206118ffba80cf34da874dd57f (ACCEPT WITH FIXES, 0 fatal, 0 major, 5 minor).
- **Checks of the target:** `audit_hostile_A.md` 407c4159fcaf6c77ec71761f687bd0ff (all VALID); `blind_reconstruction_A.md` 18821d304200eee9ea77fb4bd89cf03b (all VALID except the sufficiency in Theorem 1, which it did not reconstruct); `blind_reconstruction_B.md` 555f5a7ca3e1a2fd40e3aaa24cb83f82 (Theorems 1 and 2 VALID, complete proofs, also of the sufficiency).
- **Applied fixes:** nos. 1–11 of audit 1, I1–I5 of audit 2. Complete list: `REVISIONS.md`. No statement and no number is changed.

## Deviations from the audits

1. A2-I3: "for all s > 0" in place of "for all α > 0", because α is fixed in that section.
2. A1-10: the words "if L₀ is large" stood twice in the sentence after the fix; the second one is removed.
3. The two optional additions of the audits are not in the paper (`REVISIONS.md`, "Not used").

## Statements and how they were checked

"Audits" = both paper audits, each with its own line-by-line derivation. Names of the target in brackets.

| Item | Checked by |
|---|---|
| Theorems 1.1, 1.4, necessity: (1) ⇒ (2) ⇒ (3), (4) (Theorem 1) | hostile audit A; blind A; blind B (level 1, with a different key step); audits |
| Theorems 1.1, 1.4, sufficiency: (3) ⇒ (1) (Theorem 1) | hostile audit A; blind B (after the hints file, with another construction of the estimator); audits. Not reconstructed by blind A |
| Theorem 1.2 (Theorem 2) | hostile audit A; blind A; blind B; audits |
| Corollaries 1.5, 1.6(a) (A, B) | hostile audit A; blind A, given the sufficiency; blind B; audits |
| Corollary 1.6(b) (C) | hostile audit A; blind A; blind B without the last sentence; audits |
| Corollary 1.7 (D) | hostile audit A; blind A, the last statement given Proposition 1.9(a); audits |
| Corollary 1.8 (E) | hostile audit A; blind A, given Corollary 1.6(a); audits |
| Proposition 1.9(a), first statement (F) | hostile audit A; audits. Blind A has only a sketch, blind B did not examine it |
| Proposition 1.9(a), second statement, (b), (c) (F) | hostile audit A; blind A; audits |
| Lemma 2.3, Theorem 6.1, Remark 7.4 | hostile audit A; audits |
| Remark 9.1 | audits; the statement also in `paper/factory-moments`, Theorem 7.6(a) |
| Remark 9.2(b), (c) | audits; (c) with a numerical control in `code_audit1/` |
| Proposition 10.1 | found in hostile audit A; audits |

## Files

| File | md5 |
|---|---|
| `main.tex` (1101 lines) | a4f785b9627673679a612cdc175f48db |
| `main.pdf` (25 pages) | 924943a391b12ab19e2937b3e2a8d048 (changes with every build) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` outside the repository; no warnings, no undefined references, no overfull or underfull boxes.

**Bibliography:** all 14 entries with a DOI agree with Crossref (Crossref has no pages for [McL] and only the first page for [Er]). [Lon] is still version 1 on 22 December 2026, 09:31 PT.

## Outdated places in `paper/factory-moments` (version 2; not changed here)

- Abstract, last sentence: "A characterization by the smoothness of f remains open."
- Section 1, "Scope": the reference to Section 7.5 for what remains open; a pointer to this paper is needed.
- Section 7.5, last paragraph: "What remains open is an answer in the form expected in [HNP] …".

This paper is separate and not version 3 of that one: it has another theorem (a characterization instead of a sufficient condition and counterexamples) and another method (stopping rules, likelihood ratios and unbiased estimators instead of polynomial envelopes). No proof of the earlier paper is used; it is quoted for facts on the classical conditions.

## Open points named in the paper (Section 10.2)

A criterion without a free choice, for example a formula for the best rankings; the pointwise case without a choice, even in the formal sense of Proposition 10.1; functions that take the values 0 or 1.

## Sources (md5)

`constructor_A.md` 9119fd8d710ef3ae6e020f95f2bda513; `blind_statements_A.md` 67b6acae508250371b07793505cf94e4; `blind_hints_A.md` 9f416fb09e7b8242a067a3284ceb71fb; `SKETCH.md` c999f1d986a8a2c7bb75dcc3ca11ac22; `paper/factory-moments/main.tex` 6bff08f852b01ee5894a64b21b8918cf (cited as [FM]); `paper/bernoulli-factory/main.tex` f345aa5d72266b4d59d91bfe0b150246 (cited as [BF]); `catalog/recheck/deep_check_N186_A.md` 590b9b4a4d9acafaa9784cc1ae7584da; `catalog/recheck/deep_check_N186_B.md` f4bc5ae93d274b3bb588b96c01f2cb5e (first characterization, by majorants; origin of Section 6).
