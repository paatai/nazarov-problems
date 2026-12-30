Curated by Paata Ivanisvili

# REVISIONS: "From the dimension-free dilation inequality to the sharp one: an obstruction and a sufficient property"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1, first form | d50bbea706641136df1bf9b151f9fef4 | the version announced for the audits; replaced at 05:53 PT |
| draft 1 | 9796681a3834044759782e6331dcbc8d | adds Remark 6.2 and one sentence in Section 1.4 that refers to it; read completely by both paper auditors (0 fatal, 0 major) |
| **final** | f161e92aab79110cdac5b593064abed9 | this version (06:59 PT, 22 December 2026) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (MINOR 1, MINOR 2, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (F1-F5, `code_audit2/fixes.diff`). All 7 points are applied. The two patches do not overlap. These are all changes.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Abstract, third sentence | the remark of Bobkov and Nazarov is reported as it stands: it is not clear whether (1.3) can be derived from (1.1), and the difference seems to be very similar to that between the two forms of the Brunn-Minkowski inequality | - | F2 | A2 |
| Section 1.1 | the quoted sentence is on p. 55 of the Zapiski version, not on pp. 54-55 | - | F1 | A2 (A1 also found it on p. 55) |
| Section 2.1, second paragraph | measures that are carried by a smaller convex set K': point masses are treated separately, and K' may be taken relatively open | MINOR 1 | - | A1 |
| Section 5.1, measurability | the quadruples with y = z do no harm for x in A; two connecting words changed | noted as correct (1.1, item 3) | F3 | A2 |
| Section 5.5 | the inequality for the sets of Section 4 is quoted from Section 4.2, where it was proved for these sets, and not from Theorem 1.1, which only says that suitable sets exist | - | F4 | A2 |
| Remark 6.2 | volumes in different dimensions: the volume of the complement is taken in the dimension of K^R | MINOR 2 | - | A1 |
| Remark 6.4 | the sets are those of Section 5.5 (M so large that Lemma 4.1 holds), not of Section 4.1 (any M >= 4) | - | F5 | A2 |

The two texts of A1 were checked again at the merge. For Section 2.1: if a log-concave measure on K is not a point mass, then it is carried by the relative interior of the convex set where its density is positive, and this set lies in K, because K is open and convex and has full measure. So K' may be taken relatively open. For Remark 6.2: with |K^R \ A^R| = |K \ A| and |K^R \ A^R_delta| <= |K \ A_delta| the inequality (1.1) gives the linear inequality in the limit |K^R| -> infinity.

No theorem, proof or constant changed. There are no optional additions.

# Version 1.1 (draft, 21:36 PT, 29 December 2026): changes against version 1.0 (`main.tex` f161e92aab79110cdac5b593064abed9)

`main.tex` of version 1.1: d40664d063a7a4eba59505930c5a2699. No statement, proof or number of version 1.0 was changed. These are all changes.

| Place | Change |
|---|---|
| Title page | `\date{Version 1.1, 29 December 2026}` |
| Abstract | "the last step is the known sharp inequality itself, so we do not obtain a new derivation" becomes "the last step is the known sharp inequality; we quote it and also give a proof by localization, following Fradelizi. So this is not a new derivation." |
| Section 1.4, second paragraph of "The sufficient property" | three new sentences on Section 7 after "which we quote." |
| Section 7 | new: Lemma 7.1, Theorem 7.2, Proposition 7.3, Remark 7.4, equation (7.1) |
| References | two new entries, [KLS] and [LS]; volume, issue and pages compared with the Crossref records |
