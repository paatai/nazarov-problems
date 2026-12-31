Curated by Paata Ivanisvili

# STATUS: paper/pv-cauchy-gluing (problem N054)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Positive measures with vanishing Cauchy transform: gluing data, hidden continua and typical solutions". **Version 1.1**, 30 December 2026, 05:44 PT, 16 pages, amsart, 14 references (12 before the dated notes). Target: `targets/cauchy-transform-zero-6`. It is part (M) of the sheet.

**30 December 2026, 23:23 PT: notes on later papers.** Dated notes in Section 1.1 (the separate paper on all positive solutions is `paper/cauchy-combs` now) and in Section 1.8: explicit natural data that determine a typical solution are known now, the folded comb (`paper/planar-flat-surface-embeddings`, Theorem 1.3(b), final). The note gives only in short why the comb is natural in the sense of Definition 1.6; the proof with all steps is in `NOTE_natural_comb.md`, a new file in this folder, checked step by step by one more reader. Two references added, [CC] and [PE]. The version number stays 1.1. No theorem, no proof and no number of a statement changed; the paper stays final. The new sentences were not read by the paper auditors; one more reader compared them with the cited theorems. `main.tex` md5 68b577e19257a544d47df0bb61fc7123 (before: 1ff13e42b219255e31b7d608dcca551c), `main.pdf` md5 edd71b84059899b026bfeb7333f44d46, 16 pages.

| file | md5 |
|---|---|
| `main.tex` | 68b577e19257a544d47df0bb61fc7123 (version 1.1 before the dated notes: 1ff13e42b219255e31b7d608dcca551c; version 1: 2d98e1c10a2f93b3d4cc850bb43070a7) |
| `AUDIT_paper_1.md` | 1547fbd8a4bae296710a25f276e1fb33; test in `code_audit1/` |
| `AUDIT_paper_2.md` | 63599df5504715054096c6c5ba4ff3ef; test in `code_audit2/` |
| `READER_merge.md` | fdb802b273bc339e9f05564b3fb72feb |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes.

## Results of the audits

No fatal and no major issue. All theorems and lemmas of version 1 are true as printed. Corrected were sentences around them: two were false (how often a solution occurs in the list after Theorem 1.5; the last sentence of Remark 7.2), Definition 1.6 asked too much for points, the last step in the proof of Lemma 2.3 was too short, and Theorem 6 of [AB] was credited to the wrong authors. Exact texts of all 41 changes: `REVISIONS.md`.

**New: Theorem 1.2(c).** A typical solution has no hidden continuum. This is O2 of `targets/cauchy-transform-zero-6/audit_hostile.md`, in a stronger form. There are three proofs: O2 itself (checked by both paper auditors), the proof of audit 1 (found before he read O2), and the proof of audit 2, which is printed. The printed proof was checked by auditor 1 and by the third reader.

## Statements, sources, readers

H = `audit_hostile.md`, B = `blind_reconstruction.md`, A = `constructor_A.md`, I = integrator (author of version 1). P1, P2 = paper auditors 1 and 2; both read everything in version 1. R = third reader (changed passages only).

| paper | target | printed proof | read by |
|---|---|---|---|
| Lemma 2.1 (complete metric) | Lemma 1 | A | H, I, P1, P2, R; B has an own proof |
| Lemma 2.2 (changes near finitely many points) | Lemma 3 | A, compactness as in Lemma E of B | H (A's version), I, P1, P2, R |
| Lemma 2.3 (cutting) | Lemma 4 | B, Lemma D; last step new from P1 | B (author), I, P1, P2; last step: P1 (author), R |
| Lemma 2.4 (new arc) | Lemma 2 | B, Lemma A | B (author), I, P1, P2, each with an own numerical test |
| Theorem 1.1 | Theorem 1 | construction as in both; (b) B | B (author), I, P1, P2 |
| Theorem 1.2(a), (b) | Theorem 2 | B | B (author), I, P1, P2 |
| Theorem 1.2(c) | O2 of H | P2 | P2 (author), P1, R |
| Lemma 5.1, Theorem 1.3 | Theorem 3, claim (5.2) | B; Lemma 5.1 by I | I (author), P1, P2 |
| Theorem 1.5(a) | Theorem 4(a) | A with C1, C2 of H | H, I, P1, P2; B has an own proof |
| Theorem 1.5(b), Remark 6.1 | Theorem 4(b) | B | B (author), I, P1, P2, R |
| Theorem 1.5(c) | Theorem 4(c) | B; slit maps new from P1 and P2 | B (author), I, P1, P2, R |
| Definition 1.6, Proposition 1.7, Lemma 7.1 | Theorem 5, list of natural data | H (Claim R, F1; (1.3) = O1 of H); last sentence of 1.7: R | H (author), I, P1, P2, R |
| Theorem 1.8 | Theorem 5 | A = B | H, B, I, P1, P2 |

## What rests on quoted results

(1.1) = part (B) of the sheet N054; Theorems 1.1, 1.2(d), 1.5, 1.6 and Section 5.1 of `paper/pv-cauchy-arcs`; [AB, pp. 109-112, Theorem 6]; the uniformization theorem.

## References

All data compared with the DOI registry or arXiv. Read in the original at the quoted places: [AB], [JN], [MPV] (journal version), [Ham], [Bis], [Bis2], [ILRS]. [Leu]: abstract. [LR]: abstract and introduction. [AS] was never opened; it is no longer needed and is deleted. Companion papers: [Arc] version 2, [L] version 2.

## Known limits

Theorem 1.2(c) shows that natural data in the abstract sense separate the typical solutions in S(B). When this version was written, we knew no explicit natural data that do this (Section 1.8); now the folded comb is known to be such data, see the dated note there. For solutions without compact support the relation in Definition 1.6 is not defined.

Records of version 1 (points to attack, changes compared with the target): in the git history of this file, version of 30 December 2026, 04:27 PT.
