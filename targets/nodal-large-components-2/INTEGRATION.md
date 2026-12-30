Curated by Paata Ivanisvili

# INTEGRATION, N091 (second round), target `nodal-large-components-2`; also N088, N096, N225

30 December 2026, 11:21 PT. Base: commit b7457d953 (head of the branch; the four sheets, the nodal papers and `C2_nodal.md` are unchanged since c1698c89a). The four labels stay partial; no count changes. The texts for the records are in `records/` and `yaml/` of the package, with the places in `DONE.txt`.

## (a) problems.yaml (program `yaml/apply_fields.py`; complete new fields in `yaml/yaml_fields.json`)

| Entry | our_status | other fields |
|---|---|---|
| N091 | the passage on power bounds is replaced (exponent 7, α > 5/7, four arms, conditional results); the open part is adapted | short_title; target: `nodal-large-components-2`; papers: + `nodal-four-arms-projective-2`, `nodal-lines-topology-transport`; keywords: + projective plane, noise sensitivity, mass transport |
| N096 | the condition for the lower half: π₄(r) ≤ r^(−1/2+o(1)) in place of r^(−1+o(1)) | papers: + `nodal-four-arms-projective-2`; keywords: + four-arm events |
| N088 | one sentence | – |
| N225 | one sentence (marked as not checked separately for the plane) | papers: + `nodal-four-arms-projective-2` |

progress and result stay "partial", literature_status and status_refs are not touched; recorded and recorded_commit are filled in by the coordinator.

## (b) Openness lines (program `records/apply_openness.py`, texts in `records/openness_lines.json`)
One dated line at the end of each block: P067-Q18 (N091), P127-Q1 (N096), P040-Q2/P067-Q16 (N088) in `C2_nodal.md`; ATT-nazarov-sodin-nodal-component-questions (N225) in `ATT_attributed.md`. In all of them the status is unchanged.

## (c) Sheets, papers and other files

| Sheet | constructor / claim | Paper |
|---|---|---|
| N091 (11), (12) | Theorem B (B1, B2) | `nodal-four-arms-projective-2`, Theorems 1.3, 1.1, Corollary 1.2 |
| N091 (13) | Theorem F, Corollary F.2 | `nodal-lines-topology-transport`, Theorem 1.7, Corollary 1.9 |
| N091 (14) | Theorem A (A1, A2) | `nodal-four-arms-projective-2`, Theorem 1.4 |
| N091 (15) | Theorem C.2 (C2) | the same, Theorem 1.6 |
| N091 (16) and the model case | Theorems D, D′, G, E, Corollary D.1 | `nodal-lines-topology-transport`, Theorems 1.1 to 1.6 |
| N096, Theorem 7 | Theorem C.1 (C1) | `nodal-four-arms-projective-2`, Theorem 1.5(a) |
| N088, one paragraph | Theorem C.1 | – |
| N225, addition after (12) | version of C1 for the plane (not checked separately) | `nodal-four-arms-projective-2`, Theorem 1.5(b) |

Changed on sheet N091 besides the new subsection: head (lower bounds, conditional, open), summary, one sentence after (10), "What remains open", audit records, papers, three references. 14 pages (N088: 8, N096: 13, N225: 31).

New: two papers in draft (`paper/nodal-four-arms-projective-2`, 24 pages; `paper/nodal-lines-topology-transport`, 18 pages), this folder. Dated notes in the sections on open problems of `paper/nodal-four-arms-projective` (21 pages with the note, before 20) and `paper/nodal-four-arms` (26 pages as before), each with an entry in `STATUS.md`; `main.pdf` of both has to be built again. `STATE.md`: one passage after the entry of N091. `PROGRESS.md`, `catalog/recheck/LOG.md`: one entry each.

## (d) What could not be done, and what to know
- **Paper audits.** Both papers are drafts. Points that an auditor should attack are listed in their `STATUS.md`. The new proofs by the integrator (list in `AUDIT.md`, Section 5) have been read by nobody else.
- The version of C1 for the random plane wave needs a separate check before the words "claimed, audit pending" on sheet N225 can be removed. An audit of Section 5.2 of `nodal-four-arms-projective-2` is enough.
- "Proposition G*" of the hostile auditor (alternative (b) of N091 (16) without a condition; faster decay at levels u ≠ 0) is not used. A reader could check it (one page, `audit_hostile_DEFG.md`, Section 4.2).
- N093 (boundedness of the nodal domain of the origin) is related to (16): a positive answer for the random plane wave gives the exponent −2 for large nodal lines along a sequence of scales. A cross reference on that sheet is possible; it was not part of the task.
- The older reports [V] and [V′], which the constructor's text cites, were not in the repository; they are here as `uses_V_blind_reconstruction.md` and `uses_Vprime_blind_reconstruction.md`.
- The programs in the four code folders are copied; the integrator did not run them. No proof uses them.
