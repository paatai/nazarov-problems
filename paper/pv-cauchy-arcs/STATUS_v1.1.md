Curated by Paata Ivanisvili

# STATUS: paper/pv-cauchy-arcs (problem N054)

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied).

"Positive measures on finite unions of arcs with vanishing Cauchy transform". **Version 1.1**, 30 December 2026, 03:48 PT, 22 pages, amsart, 26 references, one figure. Target: `targets/cauchy-transform-zero-4`.

| file | md5 |
|---|---|
| main.tex | 51cbe83e0d53ab13c0e8d1c40ba50df6 |
| main.pdf | 8dc3755e08ddd6b406f8b93b321a88d8 (contains a time stamp) |
| AUDIT_paper_1.md (A1) | 53537282a46e187ec49792a855c20181 |
| AUDIT_paper_2.md (A2) | 70ecb230589b8088d2852b54c6b2e0f6 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` (the figure needs the package `tikz`): no errors, no undefined references, no overfull boxes. All numbers of sections, statements and equations are those of version 1. `REVISIONS.md` has the literal old and new text of every change.

## Result of the two paper audits

Both auditors read version 1 (md5 686b5fb0dac4b7ab88ca74353dcc474b) independently and derived every statement again. Both say: all theorems are true and all proofs are correct, up to the small points in `REVISIONS.md`. In the statements only the description of D in Theorem 1.5(a) and the wording of (c) changed. In the proofs one sentence was corrected (end of Section 5.4), and a short explanation was added at two places (the branch of V′ in Lemma 7.5(b); Section 7.5, Step 4).

**What is known, and what is new** (use this in every description of the paper):

1. Theorem 1.1 is known for disjoint arcs: Muskhelishvili for Hölder continuous densities, Pritsker (2008), Lemma 3.1, for densities that are only integrable. New, as far as we know, is the case of arcs that meet.
2. Theorem 1.5(a)–(c): for connected sets known (Tamrazov; Ortega-Cerdà and Pridhnani). In general existence and uniqueness can also be derived from Solynin (arXiv:2011.03855, Theorem 7), Emel'yanov (2010), Shapiro, Takemura and Tater (2012), and Baryshnikov and Shapiro (2021). New, as far as we know, is the parametrization by plane trees with free lengths.
3. The measures of Theorem 1.5 are exactly the positive measures that are critical with respect to some finite set, by Theorem 1.1 and results of Martínez-Finkelshtein and Rakhmanov (2011).
4. No earlier statement was found of the criterion with the matrix M(E) in Theorem 1.2, and of Theorems 1.3, 1.6 and 1.7 (short searches of both auditors).

## Where the two reports differ, and what was taken

| place | A1 | A2 | taken, and why |
|---|---|---|---|
| class of the credits | two major points | minor points | the facts do not contradict each other; A1 found two sources more (Pritsker; Solynin with Emel'yanov). No proof is affected |
| abstract, "infinitely many" | "with vanishing Cauchy transform, no two of which are proportional" | "pairwise non-proportional … of this kind" | A1: "of this kind" means before "density not zero almost everywhere on the arcs", and this is not meant |
| Theorem 1.5(a), the set D | D is the union of the vertical edges | the same, and U is strictly increasing on them | A2: Section 5.4, Step 2(ii), uses the second point |
| Theorem 1.5(c) | "for every ν there is exactly one T …" | "… for exactly one T" | A1: the order of the quantifiers is explicit; with the change A2-3b in Section 5.4 |
| Section 1.2, sets of positive length | [S, Theorem 4(a)] | [N054, (E)(c)] | A1: this is exactly the statement, with a printed proof |
| Section 1.8, "The formula" | Pritsker, Ul'yanov | no remark | A1 |
| Section 1.8, [MFR] | Lemma 5.5 instead of Theorem 5.1 | a paragraph on critical measures | A2, with the lemma of A1 and with the hypotheses of the source |
| Section 1.8, several components | the theorems from which existence and uniqueness follow | "New, as far as we know, is the parametrization by free data" | A1 with the words of A2 |
| Section 1.8, part (E)(d) of the sheet | the set p⁻¹(E₀) | "with compact support … up to a set of length zero" | A2 with the set of A1; "under a polynomial" was missing in both |
| Lemma 7.5(b) | one sentence on the branch of V′ is missing | valid as printed | the sentence of A1 was added; it is correct and closes the step |
| Section 7.5, Step 4 | valid as printed | one sentence is missing | the sentence of A2 was added; it is correct |

## Changes made by the merger that are in neither report

1. Abstract, last sentence: "such measures on finite unions of arcs" was too general. Theorem 1.6 is on measures that fill finite graphs. For measures that are only carried by finite unions of arcs nothing is proved.
2. Section 1.8: [MFR] states after Conjecture 5.13, without details, that absolutely continuous positive measures on finitely many analytic arcs with C(ν) = 0 ν-a.e. are critical with respect to a finite set. The paper says now when this is true.
3. The credits also stand in the abstract and next to Theorems 1.1 and 1.5.
4. All quotations from [MFR], [STT], [BS] and [So2] in the new texts were compared with the arXiv versions.

## Not applied (all of them optional)

- New title (A1-optional 1): it would change every record, and the first sentence of the abstract says what is meant.
- Other letters (A1-optional 3, 4; A2-O5): no reader is misled, and the letter that A2 proposes for the group is already used in the proof of Lemma 7.5(b).
- Names of the excluded levels in Section 7.5, a numerical example of the matrix (A1-optional 5, 6), and a second count of the parameters (A2-O1): not needed; each is in one report only.
- The question of [MFR] on critical measures at the end of Section 1.7 (A2-O3): it is on the sheet, with the credit to Koide; Section 1.8 refers to it.

Applied, because both reports propose them: the example after Theorem 1.3, and the figure. The six lengths in the figure were computed again by a second method (`code_merge/fig_check.py`).

One remark in A1 is not exact: in its Section 4.2 "This is what (T1) expresses" is only a comment. The reason is that U grows on both sides of every horizontal edge. The paper does not use the remark. A1 also counts Section 1.8 as 1.7 and Section 1.7 as 1.6.

## Programs

`code_audit1/nullity.py` (dimension of V(E) in Theorem 1.3 for seven preimages and one other set; the program of A1 with a better conditioned basis), `code_audit2/` (matrix, an example with two arcs, the figure), `code_merge/fig_check.py`. They are tests and not parts of proofs.

## Sources

| source | md5 |
|---|---|
| A: constructor.md | 4c0c32cb6c5018e3ad6bfb941d04e545 |
| H1: audit_hostile_1.md (Sections 1 to 4 and 6; VALID WITH FIXES F1 to F4) | abac14289bf1c52ba9f5c0a5ad5e055c |
| H2: audit_hostile_2.md (Sections 5 to 7: VALID WITH FIXES F3) | 9da4f02bc379c3cb7537b37e296186a0 |
| B1: blind_reconstruction_1.md (Theorems 1, 2, 4, Proposition 3) | d5f5b754f50e5fcc3054ca0674d6a46f |
| B2: blind_reconstruction_2.md (Theorems 6, 7, Corollary 8) | 058611d86219dc1a92dffd279e5dbada |

I = integrator, the author of the text. "Theorem n of A" is the numbering of the constructor; 1.n is the numbering of the paper. The author of H2 is also the auditor of A1.

**Only results with both checks are in the paper** (hostile audit and blind reconstruction), with the exceptions that the table names. The supplement of the constructor (all positive solutions on finite unions of disjoint real-analytic arcs by decorated plane trees; an example of two arcs) is not in this version. When version 1 was written, it had the hostile audit only.

## What is proved, whose proof is printed, and who had read the printed proof before the paper audits

Now A1 and A2 have read every printed proof as well. For Theorem 1.3, Theorem 1.5(b) and the last sentence of (e) both are new readers; for Proposition 1.10 A2 is one.

| paper | in A | printed proof | read by |
|---|---|---|---|
| Lemma 2.1 (root) | Lemma 1 | B1 (product over the edges) | B1 (author), I; H1 checked A's proof and has the same idea in 8.1 |
| Lemma 2.2 (class of functions) | Lemma 2 | A, with C1 and C9 of H1 | H1, I |
| Theorem 1.1 | Theorem 1 | A; the principal value at every point of E∖P from B1 | H1 (A's proof), B1 (own proof), I |
| Theorem 1.2(a), (b), (c), (f) | Theorem 2(a), (b), (c), (g) | A = B1 | H1, B1, I |
| Theorem 1.2(d), (e); Proposition 3.3 | Theorem 2(d), (f); Proposition 3 | B1 | B1 (author), I; H1 checked A's proofs |
| Theorem 1.3 | Theorem 2(e) | B1 (field of the rational functions that are real on E, Lüroth) | B1 (author) and I; H2 checked A's different proof (by the comb) with fix F3 |
| Theorem 1.5(a), (c), (d), count in (e) | Theorem 4(a), (c), (d), (e) | A, with C4 of H1 | H1, I; B1 has own proofs |
| Theorem 1.5(b) (every solution with these properties) | Theorem 4(b) | A with F1 of H1 | text of F1: H1 (author) and I; B1 has a different proof |
| Theorem 1.5(e), last sentence (E determines T) | Theorem 4(e) | F2 of H1 | H1 (author) and I |
| Theorem 1.6 | Theorem 6(c) | A, first step as in B2 | H1, H2 (A's proof), B2, I |
| Theorem 1.7, Lemmas 7.1 to 7.5 | Theorem 7, Lemmas 7.1 to 7.4 | A with F4 to F6 of H2 | H2, I; B2 has a different proof |
| Corollary 1.8 | Corollary 8 | A | H2, B2 (own proof), I |
| Corollary 1.9 (one arc) | Theorem 7 for n = 1; proof inside Corollary 11 | A, details by I | H2 (A's sketch), I; own proof in `targets/pv-cauchy-measures-4/second_reader_supplement_A.md`, Part B |
| Proposition 1.10 | Proposition 9 | A | H2 and I (it was not among the statements for the blind readers) |

## Deviations from the audited text of the target

1. Theorem 1.3 has a proof without the comb. The steps of A's proof that Theorem 1.7 also needs are written out in Lemma 7.3(b) and in Section 7.5 for the general case. H2 checked them in A's Sections 5 and 7; the text is by I.
2. Theorem 1.5(b) states the uniqueness for all solutions with the listed properties (F1 of H1).
3. Theorem 6(a), (b) of A (approximation) is not a theorem here. It is part (B), (C)(c) of the sheet in other words. Section 1.5 quotes it, and nothing depends on it.
4. The existence of positive solutions on circles, which makes the second half of Theorem 1.6 non-empty, is quoted from the sheet, part (E)(b). It is in no paper.

## References

The data of all items agree with the DOI registry or with library catalogues. Opened by at least one auditor: [JN], [MPV], [MFR], [STT], [BS], [OP], [CER], [EY], [Bi], [B], [So2], [Pr]; the introduction of [Ali]; the abstracts of [Sa], [Ta] (with the Erratum) and [Em]; a preview of [Ste]. Opened by nobody: [Al], [Ca], [CMM], [Mu], [So], [Str].

## Older versions

Version 1, 30 December 2026, 02:41 PT, 20 pages, draft (main.tex md5 686b5fb0dac4b7ab88ca74353dcc474b), commit f9a86ea29.
