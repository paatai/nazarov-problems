Curated by Paata Ivanisvili

# STATUS — paper/lattice-lebesgue-general

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** *Lower bounds for Lebesgue constants of planar sets with irregular boundary*. **Pages:** 22, 16 references, `amsart`. **Final version:** 22 December 2026, 12:33 PT.
- **Problem:** N223 (conjecture of F. Nazarov, recorded by Liflyand 2006, Section 4.2). Partial: the conjecture stays open, and the paper says so in the abstract and in Sections 1.1 and 1.9.
- **Target:** `targets/lattice-lebesgue-general-2/` (parts 1, 2 and 3; every part has a hostile audit and a blind reconstruction, all statements VALID).
- **Why a second paper:** `paper/lattice-lebesgue` (version 4, final) uses decompositions into fibres and treats all dimensions. This paper is about the plane, uses mainly other methods, and is self-contained. It cites version 4 as companion paper [I].
- **Paper audits** (both read draft 1, `main.tex` md5 63446a9d789bf26a578b7b6128eb3eff): `AUDIT_paper_1.md` 5df89a18b6c0ab469f2d758ae1206a82 (ACCEPT WITH FIXES, 0 fatal, 0 major, 10 minor); `AUDIT_paper_2.md` 0e8692198e0628483d0b5f5f485d4e2a (ACCEPT WITH FIXES, 0 fatal, 0 major, 8 minor).
- **Applied fixes:** nos. 1–10 of audit 1, I1–I8 of audit 2, and the correction in Section 6 of audit 2. Added at the merge: Section 7.1 (part 3 of the target) and the better constant in Theorem 1.4(2). Complete list: `REVISIONS.md`. No number of a statement or formula of draft 1 is changed.

## Deviations from the audits

1. Where both audits correct the same place, the wording of audit 1 is used (cones, abstract, Lemma 2.1(2)).
2. A1-2 and A2-I8 repair the same link. The paper has `equation*` for (N) (A2-I8), not the option `hypertexnames=false`.
3. The optional addition of audit 2 (Corollary 5.3(1) for cones with arbitrary axes) is not in the paper; it has one reader so far (`REVISIONS.md`, "Not used").

## Statements and how they were checked

"Audits" = both paper audits, each with its own line-by-line derivation. HA, BA = hostile audit and blind reconstruction of part 1; HA2, BA2 of part 2; HB, BB of part 3.

| Item | Checked by |
|---|---|
| Theorem 1.1, Lemma 3.1 | proof of BA (8.1), read by the author of HA; audits |
| Theorem 1.2, Lemma 4.1, Proposition 4.2 | HA; BA; audits |
| Theorem 1.3, Lemma 6.1 | proof of BA (8.2), read by the author of HA; audits |
| Corollary 3.2 | HA; BA; audits |
| Theorem 1.4(1), (3), (4) | HA2; BA2; audits |
| Theorem 1.4(2) | with ⅛C₀²γ: HA2; BA2; audits. With ½C₀²γ: BA2; line by line at the merge |
| Theorem 1.5 and (1.4), Proposition 1.6, the second necessary condition in Section 9, Proposition 9.1 and the example | HA2; BA2; audits |
| Proposition 5.1 | without the mean: HA; BA. With the mean: HA2; BA2 (another form of the mean); audits |
| Theorem 5.2, Corollaries 5.3 and 5.4, Proposition 5.5 | audits |
| Proposition 6.2 | proof from HA; audits |
| Theorem 7.2, Corollary 7.3 | HB; BB; audit 2 (Section 6). The text of item (4) and its proof (B3, B4 of `PAPER_FIXES_B.md`): line by line at the merge |
| Proposition 8.1 | proof from HA2; audits |
| Remarks 4.3 and 7.1 | audits |

## Files

| File | md5 |
|---|---|
| `main.tex` (935 lines) | 19f967828884f3aaf164d3aa3b5939a8 |
| `main.pdf` (22 pages) | 493864db77c6282e0700ec5928a6566a (changes with every build) |
| `REVISIONS.md` | c6ac7e78eefb457a91b65e89f93f02c8 |
| `code_audit1/fixes.diff` | 806bb8daff8d64117e1980cc7fefba5f |
| `code_audit2/fixes.diff` | c4f4448b182deb6f1f34818f59f70ba4 |
| `code_audit2/optional_cones_final.diff` (not used) | d56d9e67639e1a64749d5947e6f9bfd9 |
| target: `blind_reconstruction_A2.md` | df6c2285834be21f82dbf89c7bc525e2 |
| target: `blind_reconstruction_B.md` | 35c692008ec4dfe097197c7bc2e2f649 |
| target: `paper_addition_B.diff`, `PAPER_FIXES_B.md` | a9654d969833b17eb75b2313d6ff3db8, 6904e85da1abcb944bf7d2ddc714a592 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, also none of pdfTeX, no undefined references, no overfull or underfull boxes; auxiliary files removed. The merged text was read once from the beginning to the end, and its pages were looked at as images. The scripts in `code_audit1/`, `code_audit2/` and `code_merge/` are evidence only.

## Relation to the sheet N223

The paper contains, for n = 2, items (x), (xi), (xii) without the last statement of (c), (xiv) and (xvi), and item (xv) for every n. Item (xiii) is not in it. Not on the sheet are: arcs and corners in arbitrary position without a condition on the boundary (Theorem 5.2, Proposition 5.5), the criterion with cones and its application to a disc (Corollaries 5.3, 5.4), cusps without (C2) (Proposition 6.2), the connected set (Proposition 8.1), and the constant ½C₀²γ in (xiv)(b).

## Outdated place in `paper/lattice-lebesgue` (version 4; not changed here)

Section 1.5, item 1: "The model case is a domain with exponentially thin cusps … at all places and at all scales". For a disc this case is settled by Theorem 1.3 and Proposition 6.2 of this paper.

## Open points named in the paper (Section 1.9)

The conjecture for general bounded sets, also for bounded open sets; the bound c ln²N for typical translates of every bounded measurable set of positive area.
