Curated by Paata Ivanisvili

# STATUS: paper/congruent-convex-pieces

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## 29 December 2026, 15:19 PT: every multiple of 3 is possible with pieces that are not convex (others); two references

Section 1.3, last paragraph: by unrefereed texts of others of 27 December 2026 every multiple of 3 is possible with pieces that are in general not connected. The results on convex pieces are not affected. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `e40304a8bb2955dd9e5a711d62b2ba86`, `main.pdf` md5 `f053d1b9e83817106387dc3250670211`, 27 pages (before: 26). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `0d33d6f98fb3823c10b1bc9fc89163ea`, `main.pdf` md5 `3e8fb1442ff3e969ce20100e1961de12`; the md5 sums and page numbers further below belong to it or to older versions.

## Record of the text before

- **Title:** Dividing an equilateral triangle into congruent convex pieces. **Pages:** 26, 25 references, `amsart`. **Date:** 22 December 2026, 11:47 PT.
- **Problem:** N230 (Nazarov's Problem 2), which stays partial, because the source allows pieces that are not convex or not connected. **Target:** `targets/congruent-pieces-small-n/`.
- **Paper audits:** `AUDIT_paper_1.md` 1de247017ba9a71bf623dab0fae259d5 (0 fatal, 1 major, 6 minor); `AUDIT_paper_2.md` 15a6ddcaeba6653721fd570119f9d944 (0 fatal, 0 major, 2 minor). Both read draft 1 (26 pages, `main.tex` md5 3594244884de32b9406f15f6fdda5c44) line by line, independently. Both found no gap and no error; the major point is a missing credit to Laczkovich.
- **Changes against draft 1:** `REVISIONS.md`. No theorem, proof or number changed.

## Results

- **Theorem 1.** Congruent convex pieces of an equilateral triangle (n ≥ 2) are triangles or quadrilaterals. Quadrilaterals have the angles (60, θ, 120, 180−θ), (60, 90, 90, 120), (60, 30, 150, 120), or one of the sets {30, 90, 120, 120}, {20, 80, 120, 140}, {15, 90, 120, 135}, {30, 45, 120, 165}.
- **Theorem 2.** There is no dissection into p or 2p congruent convex pieces, p ≥ 5 prime.
- **Corollary 3.** For n ≤ 20: possible for 1, 2, 3, 4, 6, 8, 9, 12, 16, 18; impossible for 5, 7, 10, 11, 13, 14, 17, 19. The numbers 15 and 20 are undecided.

## Statements and checks

H = hostile audits of the target (parts 1 and 2, both VALID). B = blind reconstructions: A (part 1), A2 (part 2, final version of 10:47 PT), B2 (part 2, second reader, 11:36 PT). P = both paper audits. **Every statement of the paper now has H, B and P.**

| Part of the paper | Checks |
|---|---|
| Sets of angles, Propositions 4.1 and 4.2 | H, B (A), P; both paper audits also with own programs |
| Theorem 1(a), Lemma 5.1, Proposition 5.2, including case (P4) | H, B (A2 and B2), P |
| Theorem 1(b): orders, Lemmas 6.1(b) and 6.2, Remark 6.3, every n | H, B (B2, 3.3), P |
| Theorem 2, n = p | H, B (A), P |
| Theorem 2, n = 2p: Sections 7–10 | H, B (B2, Section 3), P. The report A2 has only a part of this statement; B2 is complete |
| Second proof for n = 7, Section 11 | H, B (A, other method); P read the programs or ran them again |
| New proofs in the text: Lemmas 2.2 and 2.3, arrangement of Proposition 4.1, tables of Section 10 | P (complete reading by both auditors, tables also by own programs) |

One step is computer-assisted: Proposition 4.2 (exact arithmetic). There are five programs for it, by different readers: the one in `code/`, and those of the hostile audit of part 1, of the blind reconstruction A and of both paper audits. All give the same list.

## Files

| File | md5 |
|---|---|
| `main.tex` (1036 lines) | 0d33d6f98fb3823c10b1bc9fc89163ea |
| `main.pdf` (26 pages; changes with every build) | 3e8fb1442ff3e969ce20100e1961de12 |
| `code/pentagon_angles.py` | 9114e49cd89ff05cfa9c185adb90a809 |
| `code/tables.py` | b391a5635e68d911e575feb88db186c3 |
| `code/types.cpp` | 6348be6a68f0a482a1ce418b18dbc17e |
| `code/search.cpp` | f71d676adfd57490be5271c49556f2fc |
| `code/check_formulas.py` | 86392386290f597f3934dbaada91ce37 |
| `code_audit1/fixes.diff` | cd514823256976bd19eaea16ed182570 |
| `code_audit1/optional.diff` (not used) | 2f57a2184725c8712d4adcd154563717 |
| `code_audit2/fixes.diff` | e1007f819855b7af4940c0f99a68b1e9 |
| `code_audit2/optional.diff` (not used) | ea6a36b92c1ba93ac56d660de82c61f5 |
| source: `constructor_A.md` (audited version; errata may be appended later) | c4c5ce80d097a78f03227f585fcfa7e2 |
| source: `constructor_A2.md` (audited version; errata may be appended later) | 41e6600818e8206ccfb0e282da92a7ce |
| source: `audit_hostile_A.md` | 05b1ca0e1f4edac51a56513d5d4e1f46 |
| source: `audit_hostile_A2.md` | 8d48365af9a3755f054f6f7ab3995d42 |
| source: `blind_reconstruction_A.md` | dbe63465424cb4e41799e8093ca94178 |
| source: `blind_reconstruction_A2.md` | 2dda0ccab7412ade56993a24d71a5d8c |
| source: `blind_reconstruction_B2.md` | 3274f816c6de05b291c161a8b4eb6bec |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, warnings, undefined references, overfull or underfull boxes. No git command that writes was run.

## Deviations from the audits, and additions at the merge

1. **1-4 and 2-m1** are the same point; the text and the place of audit 1 are used.
2. **1-M1:** "Sections 3–10" was made precise ("Sections 3 and 7–10"). **1-3:** the review of Mahlo's dissertation is cited exactly.
3. **Section 1.2:** "We do not know whether the other angles in (b) occur" → "We do not decide whether …", because `blind_reconstruction_B2.md`, 3.3 (e), excludes {30, 45, 120, 165} for every n.
4. **Section 1.3:** one new sentence says that the conjecture on squares with an odd number of pieces is a theorem on the sheet N230 (target `odd-congruent-rectangle`, hostile audit and blind reconstruction VALID; recorded on the sheet at 11:48 PT).
5. **Not used:** the optional remark on n ≡ 2 (mod 4), proposed by both audits (correct, both checks of the target), because the order for the merge does not name it.

Points 3 and 4 were written by the second paper auditor at the merge; the first auditor has not read them.

## Possible later version

Theorem 1(b) with three sets instead of four: {30, 45, 120, 165} never occurs (`blind_reconstruction_B2.md`, 3.3 (e)). The proof was read during the merge: correct, all formulas confirmed exactly. It would also shorten Section 10.3.

## Differences from the reports in the target

1. Proposition 4.1 has a new arrangement of the cases (Case 1: 120 is an angle; Case 2: φ, 360−2φ, a, b with a+b = φ).
2. The cases n = p and n = 2p are treated together. Triangles are treated with Laczkovich's Theorem 3.3 in both cases.
3. Pentagons are excluded only by the argument at a corner of the triangle, for all n. The separate argument of part 1 for n = p is left out.
4. Section 8.5 uses the numbers M = (g+εh)/2 and M′ = (g−εh)/2.
5. Section 10 uses explicit vectors and quadratic forms in two small tables instead of norms and resultants.
6. Lemma 2.2 is new; it gives Remark 6.3 and a part of Lemma 6.2.

## Sources

- Read at the source by at least one auditor or at the merge: Laczkovich 2012 (Theorem 3.3; Section 4, formula (14)), Laczkovich 2020 (abstract), Beeson 2018 (both papers), Beeson–Roşu, Z. He, Rao–Ren–Wang, the questions and answers on MathOverflow and Mathematics Stack Exchange, Sicherman's page, the review of Mahlo's dissertation. Bernheim–Motzkin, Theorem 5: read in the hostile audit of part 2.
- Not opened by any of the readers: Mahlo's dissertation itself, Wagner 1936, the books of Schneider, Niven and Soifer (standard statements). The theorem of T. Chow (2026) is known only from Sicherman's page; no manuscript was found.
- Bibliographic data of the journal articles: compared with Crossref by both auditors.
- Searches of 22 December 2026 (target reports, both paper audits): no earlier result on congruent convex pentagons in a triangle or on 2p convex pieces.

## Notes

- The merge was done by the second paper auditor.
- Section 1.3 cites the sheet N230 for the proof of Reid's conjecture. If a paper with this proof appears, the reference should be replaced.
