Curated by Paata Ivanisvili

# STATUS: "The doubling index at the boundary of C^1 domains"

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Date:** 04:10 PT, 22 December 2026. **Pages:** 22, `amsart`, 24 references. **Problem:** N099 (P132-Q1), question of Logunov, Malinnikova, Nadirashvili and Nazarov, GAFA 31 (2021), remark after Lemma 4: disproved for every d ≥ 3. Also a question of Gallegos, Calc. Var. 62 (2023), for harmonic functions in C^1 domains.
- **Targets:** `targets/lipschitz-cone-nodal-count` (Theorem 1), `targets/boundary-doubling-modulus` (Theorems 2 and 3, Corollary 4), `targets/boundary-singular-set-dimension` (Theorem 5, Corollary 6). Verdicts: `AUDIT.md` in the three folders. Proposition 8.1 (the plane) and Remark 9.1 are not in the targets; they were checked by both paper auditors, the additions in Proposition 8.1 (b), (c) by the auditor who wrote them and by one second reader.
- **md5:** `main.tex` 4d40f98064c9d19d16a6582bc5177d36, `main.pdf` 1589580b95647df904f0c75c566c048d. The md5 of the PDF changes with every build.
- **Paper audits:** `AUDIT_paper_1.md` a31b8587292f0293d3956711b0ee29cb (ACCEPT WITH FIXES, 0 fatal, 0 major, 11 minor); `AUDIT_paper_2.md` 5f3bef6153874deebbc39f2520b224ab (ACCEPT WITH FIXES, 0 fatal, 0 major, 10 minor). Both read all of draft 1, `main.tex` 8929cf5d96ba83a3176627ad617bea13, and found all proofs complete and correct. Second check of the optional additions: `SECOND_CHECK_optional.md` c6cd17484f80fbed7833e802ede392b3.
- **Changes against draft 1:** `REVISIONS.md` (all 21 points, with the text that was used). Deviations from the audits: none; where the two audits treat the same point, the texts are merged.
- **Compilation:** `TZ=America/Los_Angeles nice -n 10 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.
- The paper relies on no computation; the scripts in `code_audit1/` and `code_audit2/` are small numerical tests of the auditors.

## Map

| Paper | Source |
|---|---|
| Theorem 1, Sections 2–5 | `lipschitz-cone-nodal-count/constructor_A.md`, sections 1–6, with `constructor_A2.md` |
| Theorems 2, 3, Corollary 4, Section 6 | `boundary-doubling-modulus/constructor_A.md`, sections 1–4 |
| Theorem 5, Corollary 6, Section 7 | `boundary-singular-set-dimension/constructor_A.md`, sections 1–6, with errata |
| Section 8 (the plane) | written for the paper; (b) for every L and (c) from `code_audit1/optional_plane.diff` |
| Remark 9.1; Remark 9.2 | audits of the modulus target |
| Remarks 9.3–9.6 | `lipschitz-cone-nodal-count/constructor_A.md`, section 7, and `constructor_A2.md` |

## Follow-up (not in this paper)

The set of boundary points near which h changes sign: `targets/boundary-sign-change-lipschitz` (dimension can exceed d−2 for every positive Lipschitz constant; infinite measure without the square Dini condition) and `targets/boundary-sign-change-square-dini` (converse). Both have passed a hostile audit and a blind reconstruction since then: sheet N099, Theorems 4 and 5; `paper/boundary-sign-changes` (final).
