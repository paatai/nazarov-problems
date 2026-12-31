Curated by Paata Ivanisvili

# STATUS: paper/dilation-transport

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

Version 5, 29 December 2026, 17:41 PT. Title (unchanged): "A transport proof of the one-dimensional sharp dilation inequality and an obstruction for transference plans", 49 pp. (version 4: 37 pp.). Problem N105 (Bobkov and Nazarov 2007, Section 1, p. 56); status since 31 December 2026, 05:27 PT: partial; settled for n = 1, open for n ≥ 2 without localization (from 29 December, 19:09 PT, to 31 December: solved as printed; the paper did not change). See the entries N105 of these days in `catalog/recheck/LOG.md`, `targets/dilation-needles-forced/AUDIT.md` and `targets/dilation-needle-plan/AUDIT.md`.

| File | md5 |
|---|---|
| `main.tex` | f22ef5f5292387719d415f35fc57a5cc |
| `main.pdf` (contains a time stamp) | c6104f655e40855f0f04aab7ed58a958 |
| `AUDIT_v5_1.md` (first auditor of version 5: ACCEPT WITH FIXES, 4 minor, 5 cosmetic) | 82d035a101e2db7dd2b8a02d17606302 |
| `AUDIT_v5_2.md` (second auditor of version 5: ACCEPT WITH FIXES, 4 minor, 3 cosmetic) | 7819bae1b15942cdff731d1843fecc5f |

The audited draft of version 5 had `main.tex` md5 cbb6b07102099aa45d44afae49049a4a (49 pp., commit 19b094528). Version 4 (final, 22 December 2026, `main.tex` md5 ed7e60a7cc77145d660262e88ac3e284): `STATUS_v4.md`; earlier versions: `STATUS_v3.md`, `STATUS_v2.md`. The merger is the first auditor.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` (TeX Live 2023): no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. All 206 labels have the same numbers as in the audited draft (compared by a script), so all numbers of version 4 are unchanged as well. Abstract: 1917 characters (limit 1920).

## The fixes of the two audits and where they were made

"A" = `AUDIT_v5_1.md`, "B" = `AUDIT_v5_2.md`. No equation and no proof step is changed, and no statement except that Corollary 13.6 now introduces K; two short sentences are added in one proof (A7) and one in a remark (B(iv)). The exact texts: `code_audit_v5_1/fixes.diff` (audited draft to final text) and `code_audit_v5_1/merge_v5_fixes.py`.

| No. | Finding | Done in | Text taken from |
|---|---|---|---|
| B1 (minor, "must be fixed") | abstract: "Monge's map for the cost \|x−y\|" without "optimal, monotone on transport rays" (false for other optimal maps, B 3.8); "by transference plans" missing | abstract | B, with "In some strictly convex extremal cases" (see below) |
| A1 = B2 (minor) | "the strictly convex extremal cases" sounds like all of them; the theorem treats three classes, and there are others | abstract; end of 1.6; title and first paragraph of Section 13; title of 13.3 and new paragraph there; Problem 12.1 | B, with the example in the notation of A |
| A2 = B3 (minor) | the extremal needles are only the parts outside C of the needles of Section 11 | 13.3; end of 1.6 | B |
| A3 (minor) | "carries a superposition of needles" is an empty condition without the cost | first paragraph of Section 13; Problem 12.1; 13.4(a) | A |
| B4 (minor) | Problem 12.1: "needle" in two meanings, "up to closure" and "the support of" missing | Problem 12.1 | A and B combined |
| A4 (minor) | 13.4(c): "then the needles are not forced" is false in general (counterexample in A) | 13.4(c): "need not be forced" | A |
| A5 = B5 (cosmetic) | Corollary 13.6: K not introduced | Corollary 13.6 | B |
| A6 = B6 (cosmetic) | Remark 13.16: "true for closed families only"; 13.1: "it does" | Remark 13.16; 13.1 | B; A |
| A7 (cosmetic) | proof of Proposition 13.17: V(x) ∈ K and S_i ∩ F = ∅ are used and not said | two places in the proof | A |
| A8 (cosmetic) | why (1.4) is an equality in the extremal pairs | after Theorem 13.4 | A |
| A9 (cosmetic) | 13.4(a): "initial pieces" of the segments; the needles are deduced from the bound | 13.4(a), first three sentences | A, wording smoothed |
| B7 (cosmetic) | 13.4(a): "So by Corollary 13.3" does not follow from the sentence before | 13.4(a) | B |
| B(iv) (optional) | Remark 13.19: why (v, λ) are coordinates | Remark 13.19, one half-sentence | B; both audits checked the bijection |

**Small deviations from the texts of the audits.**
- Abstract: B has "In strictly convex model cases". The words "model cases" do not occur in the paper, and the title of Section 13 says "in strictly convex extremal cases"; so the abstract now has "In some strictly convex extremal cases". To stay below 1920 characters, "the set of points x ∈ A" became "the set of x ∈ A".
- 13.3: the example has the density c·e^{t−V(y)}, V convex (A), and not c·e^{t+χ(y)} (B), because χ is already the function of (2.1). "Its positivity" is added to the list of the properties of the density that the proof uses (it gives σ > 0 on open sets).

**Not applied** (all optional in the reports).
- B(i), other optimal maps for |x−y| do not have the property: proved in B only.
- B(ii), 1−b is the smallest value along F_γ in Proposition 13.17: in both reports (A, D6; B, 3.6), but the density given there violates the condition on the two lines x_i = cℓ, so it needs a small repair (take the value 1 on the open square (cℓ,ℓ)² only); the paper does not use the statement.
- B(iii), value equal to 1−b and uniqueness of θ in Theorem 13.4(c): stated in B only.
- A(O1), lower bound for the mass of the crossing needles; A(O2), every decomposition into needles contains the extremal ones: proved in A only.

## What is new in version 5, and its checks

- **Section 13** (pp. 37–48), "Which segments suffice for the sharp dilation inequality? A duality, and forced needles in strictly convex extremal cases": Theorem 13.1 (duality), Corollaries 13.2, 13.3; Theorem 13.4 (strictly convex extremal pairs), Corollaries 13.5, 13.6; Section 13.4 (what the theorems say and what they do not say); Lemmas 13.7–13.14; Remark 13.15 (necessity by an explicit set); Remark 13.16 (Borel sets), Proposition 13.17 (needles that must cross), Proposition 13.18 (plans without extremal needles), Remark 13.19 (strict convexity), Remark 13.20 (the classical maps coincide).
- **Changed:** abstract; end of Section 1.6; Sections 1.8, 1.9; Problem 12.1; four references (AHKM, AS, Kel, Tsu24); keywords. Everything else is the text of version 4.

| Statement | Checked by |
|---|---|
| Theorem 13.1 for μ with a density, Corollaries 13.2, 13.3, Theorem 13.4, Corollaries 13.5, 13.6 | hostile audit and blind reconstruction of the target; both paper audits |
| Theorem 13.1 for every Borel probability measure (Lemma 13.9(c)) | hostile audit of the target (another proof, in outline); both paper audits, each with an own second proof of Lemma 13.11 and an own proof of Lemma 13.8 |
| Remark 13.15 | hostile audit (constructor's version) and blind reconstruction, 5.6; both paper audits |
| Remark 13.16 | blind reconstruction, 7.1 and 7.2; both paper audits |
| Proposition 13.17 | hostile audit, E1 (δ = 1/2 in detail); both paper audits (general form and the plan with translations; linear programmes) |
| Proposition 13.18 | hostile audit, E2; both paper audits |
| Remark 13.19 | blind reconstruction, 7.3; both paper audits |
| Remark 13.20 | hostile audit, E4 and Section 11, item 2; both paper audits |

Sources (folder `targets/dilation-needles-forced/`): `constructor_A.md` md5 8c08cbb1df79e2a5e71480e417b9ae20 (audited text), `audit_hostile_A.md` md5 f27fafa1247b9d47555f24d6343e6258 (VALID WITH FIXES, F1–F6), `blind_reconstruction_A.md` md5 ca23b62ac03ec97e8589ef9e0642b060 (every claim proved, level 1), `blind_statements_A.md` md5 b5cbda174ce57660c3e8b795b5063fe9, `AUDIT.md`.

The results of version 4 are unchanged; their checks are listed in `STATUS_v4.md`, `STATUS_v3.md` and `STATUS_v2.md`.

## Notes

- Section 13 stands after "Open problems", so that no number of version 4 changes.
- What is open for n ≥ 2 is said in Section 1.6, in Section 13.4 and in Problem 12.1: a proof that does not decompose μ into needles. Because of this point the label of N105 is “partial”. The paper fits this label: Section 1.6 says that "in this literal sense" the answer is positive for every n, and that for n ≥ 2 the proof is also a localization argument.
- `paper/dilation-lifting` cites version 1 of this paper; see the last section of `STATUS_v4.md`.
- Only Proposition 8.9 depends on a computation. The programs of the audits (`code_audit_v5_1/`, `code_audit_v5_2/`, each with its output) test the statements of Section 13; no proof uses them. In the two reports these folders are called `n105_code_audit1/` and `n105_code_audit2/`. The two files `apply_fixes.py` work on the audited draft only.
- No commit and no push was made by the merger (only `git fetch` and a detached checkout, for reading).
