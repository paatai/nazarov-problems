Curated by Paata Ivanisvili

# STATUS: "From the dimension-free dilation inequality to the sharp one: duality and averages over segments", version 1.0

**Status: FINAL (version 1.0; two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

Version 1.0, 30 December 2026, 07:17 PT. Problem N104 (Bobkov and Nazarov 2007, Section 1, p. 55); it is solved since 30 December 2026, 12:21 PT by another derivation, see the note at the end; it was partial when this version was written. (From 06:53 PT to 10:26 PT on 30 December 2026 the label was solved as a remark about a method; the review of pull request #9 set it back, because the derivation of this paper does not need the dimension-free inequality, as the paper itself says. The paper is not concerned.)

| | |
|---|---|
| Pages | 10, `amsart`, 13 references |
| md5 | `main.tex` 691c51791f90a7be132b7172d0b471b6 (the md5 of the PDF changes with every build) |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes |
| Audits | `AUDIT_paper_1.md` (md5 635f3edccc88d382e5205a904843d1bc, programs in `code_audit1/`), `AUDIT_paper_2.md` (md5 4bbfd677660a0c07178ca5745db84525, programs in `code_audit2/`); both read version 0.9, md5 243e125b6c987edb5a2ac256e0e0a284 |
| Target | `targets/dilation-averages/` (AUDIT.md there) |
| Sources | `constructor_A.md` (version 2, md5 18def2a113b85291edc554c221bbf630), `constructor_A_v1_audited.md` (88ed4c2abc6c8136e8000c13b06beb65), `audit_hostile_A.md` (30ae75128f034194bb0a970dbc08b2f7), `blind_reconstruction_A.md` (8ff150d66c2f963ac24a6696541bdd81) |

## Numbers here and in the target

| Paper | Target | Sheet |
|---|---|---|
| Theorem 1.1 (derivation) | Theorem 5 | Theorem 1 |
| Theorems 1.2, 4.1 (pair (K,C)) | Theorem 4 | Theorem 2 |
| Theorem 1.3 (discs) | Theorem 2 | Theorem 3 |
| Theorem 1.4 (duality) | Theorem 1 | Theorem 4 |
| Propositions 5.1, 5.3, Corollary 5.2 | Theorem 3, Proposition 7, Corollary 6 | paragraph after Theorem 4 |

## Who read what

Both paper auditors derived every proof again, with all constants, and found no gap; this holds also for the places where the paper differs from the audited text (Lemma 2.2 and the deterministic step from functions to sets, the bound in Theorem 1.3(a) for all R, the proof of Lemma 4.3).

**Remark 4.5 is new and was read by one person only** (auditor 1, who is also the merger). It carries out remark 3 of `catalog/recheck/panel_N104_v3_G.md`: for a ball in a ball the exponent can be put into the map and into the parameter. No theorem depends on it.

## Changes from version 0.9 to 1.0 (old and new texts: `REVISIONS.md`)

A1 = audit 1, A2 = audit 2. No theorem has changed. The merger was auditor 1.

| No. | Source | Place |
|---|---|---|
| F0 | A1 issue 7 | first line |
| F0b | merger | date line |
| F1 | A1 issue 1 | new Remark 4.5: for the pair of Example 4.4 the exponent can be put into the map (remark 3 of panel_N104_v3_G) |
| F1b | A1 issue 1 | Section 6, the question |
| F1c | A1 issue 1 | Section 1.4 |
| F2 | A1 issues 2, 3; A2 correction 1 | Section 1.5, earlier papers |
| F2b | A1 issue 2, A2 correction 1 | references |
| F2c | A2 correction 1 | Section 1.5, duality: claim of novelty |
| F3 | A2 correction 2 | Lemma 4.3: credit |
| F3b | A2 correction 2, A1 issue 6 | references: Borell |
| F4 | A1 issue 4, A2 correction 3 | Section 1.5: unimodal densities |
| F5 | A1 issue 5, A2 correction 4 | abstract: supremum |
| F6 | A2 correction 5 | proof of Lemma 4.2: the measure is finite |
| F7 | A2 correction 6 | Section 5: sets that are not compact |
| F8 | A2 correction 7 | Section 1.5: origin of the localization |
| F9 | A1 issue 6 | Section 2: minimax theorem |
| F10 | A1 issue 8 | Section 6: other values of kappa |
| O1 | optional: A2 O1, as an alternative | proof of Theorem 4.1: the other theorem of Fradelizi and Guedon |
| O2 | optional: A2 O2 | Theorem 1.3(a): the constant |
| O3 | optional: A2 O3 | Section 1.1: page of the quotation |

Remarks on the merge. F2 joins the texts of both reports on the earlier papers. F3: Theorem 2.2 of Borell 1974 is stated for s in [-infinity, 0] only (Definition 1.1 there), as A2 says; A1 had confirmed the number of the theorem, but had overlooked this restriction. O1: A2 proposed to replace the integral representation (Choquet, Milman, Lemma 4.3) by Theorem 2 of Fradelizi and Guédon; it is given as an alternative in one sentence, because Lemma 4.3 would otherwise be without use and the numbers in Section 4 would change. A1 opened the publisher's text of that paper: Theorems 1 and 2 are as quoted. Everything in both reports is applied, except A1's note on general pairs in Section 2 of its report, which was not proposed for the paper.

## Older record

Version 0.9 (draft), 30 December 2026, 06:49 PT, `main.tex` md5 243e125b6c987edb5a2ac256e0e0a284, 9 pages, commit 0a5eb57bb; written by the integrator of the target.

**Later result (30 December 2026, 12:21 PT; the paper stays FINAL).** N104 is **solved, the answer is yes**, since 30 December 2026, 12:21 PT (commit d4d7849f9; votes 3 of 3, `catalog/recheck/panel_N104_v4_A.md` to `panel_N104_v4_C.md`), by a new theorem: `targets/dilation-self-improvement-3/AUDIT.md`. (1.1), used for half-space cuts of convex bodies in all higher dimensions, gives the Brunn–Minkowski inequality for convex bodies with the exponent 1/n, by a change of scale; the known reduction to segments then gives (1.3). For the volume alone the Brunn–Minkowski inequality can take the place of (1.1); for homogeneous measures on cones (1.1) in all dimensions is necessary and sufficient. New paper: `paper/dilation-homogeneous` (final, version 1.0). The derivation of this paper is another one: it does not need (1.1), as the paper says. The question in Section 5 ("What is not excluded") is answered in part: in the new derivation (1.1) is not replaced by the definition of the core, and the exponent comes from a change of scale; but a decomposition into segments is used. A derivation without it is not known. *Dated note in the printed text (12:29 PT):* Section 6 says now that its question is answered in part, by `dilation-homogeneous`, Theorem 1.1: no inequality except (1.1) is used, and the exponent 1/n comes from a change of scale, but the last step is still a decomposition into segments, and for the volume alone the Brunn–Minkowski inequality can be quoted in place of (1.1). The new sentences were not read by the paper auditors. No theorem, no proof and no number of a statement changed; version number and status stay. `main.tex` md5 d2a76f32417efb8b401da906b80b5128 (before: 691c51791f90a7be132b7172d0b471b6), `main.pdf` 10 pages. Exact old and new text: `REVISIONS.md`.

**Dated note (30 December 2026, 12:48 PT; version number and status unchanged).** `paper/dilation-homogeneous` is final (version 1.0, two independent paper audits, commit feecf0353). In the bibliography entry [Hom] the word "(draft)" is removed; nothing else in the text changed. `main.tex` md5 6ca2d073145482fc7c7895df994c89a5 (before: d2a76f32417efb8b401da906b80b5128), `main.pdf` 10 pages. Old and new text: `REVISIONS.md`.
