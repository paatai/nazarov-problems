Curated by Paata Ivanisvili

**30 December 2026, 21:37 PT: a dated note on the range; the paper stays FINAL.** Dated note at the end of Section 1.8 ("What stays open"): the orders between 14 and 15 are settled in every dimension (computer-assisted), and so are all d ≤ 62 (integers: d ≤ 64); the sheet N041 has the present list of pairs. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `40eaec6813814506d17a528dc7f5c588` (before: `4917a1c361754a19cbe83146ff157b43`), `main.pdf` md5 `7562653343564b6d4211923b2ef8252a` (changes with every build), 30 pages. Source: `targets/riesz-null-forms-integer/AUDIT.md`, Part 3 and Part 4.

# STATUS: paper/square-function-riesz-all-odd-kernels

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**2026-12-30, 00:56 PT: a dated note at the end of Section 1.8 ("What stays open"); the paper stays FINAL.** N058 was labelled “solved in the sense of the source” from 29 to 31 December 2026; since 31 December, 05:33 PT, it is partial again (`targets/riesz-implications-2/AUDIT.md`, last line; paper `paper/square-function-sio-averages`): for non-integer s > 15 with d−s > 15, d ≥ 63, the proof goes through a quantity that is comparable to the Wolff energy. The note in the paper points to the proof for all pairs, which is by compactness; it is correct as it stands. No theorem, proof or number changed. 30 pages. `main.tex` md5 before: `41fc56decfdd8865c67984d182c8848b`, `main.pdf`: `abd5a4734b45e8a885a577c6af599229`; the new values are in the table below. Exact text: `REVISIONS.md`. The note was not read by the paper auditors.

- **Title:** Square functions, Riesz transforms and all odd kernels of dimension greater than one. **Pages:** 30, 31 references, `amsart`. **Date:** 22 December 2026, 09:53 PT.
- **Problems:** N058 for s > 1 (partial); N037, N041, N045, N050 for all positive pairs (partial); N046 (solved in the literature; here an independent proof for the positive pairs). N056 is solved for all non-integer s in `paper/homogeneous-kernels-wolff-energy` [HKW]; this paper has the stronger statement (the Riesz kernel alone) for the positive pairs.
- **Targets:** `targets/square-function-sio-direct/` (`AUDIT.md`, Parts 2–4) and `targets/riesz-null-forms-integer/` (`AUDIT.md`, Parts 1 and 2).
- **Paper audits:** `AUDIT_paper_1.md` 4f54abb702206a9c9ee5088bdc353947 (0 fatal, 2 major, 4 minor); `AUDIT_paper_2.md` 9fb49ba0f6e616df81d7066709bc9924 (0 fatal, 1 major, 6 minor). Both read draft 1 (28 pages, `main.tex` md5 2d6f9cfb08d85f4dda80af25f18b6549) line by line, independently. Both found all proofs complete and correct. The major points are sentences that were out of date (N056; the range of the positive pairs).
- **New passages** (Section 4 and the range in Theorem 1.2): complete list with line numbers in `REVISIONS.md`, Section A. The merger checked them line by line. Audit 1 derived the same formulas and verified the same certificates independently (its optional text).
- **Third reading (only the new passages, after the merge; 22 December 2026, 11:34 PT):** `AUDIT_paper_3.md` 1fd83ea7f5e83129c870d261ad79fdd4: ACCEPT, 0 fatal, 0 major, 0 minor; no change of `main.tex`. Every step of Section 4 and the proofs for regular kernels that are needed for d = 58 were derived again. All certificates were verified with a further exact program, and `anc/verify.py` was run again with the same output. The ranges of Theorem 1.2 were computed again, exactly for all real s.

## Files

| File | md5 |
|---|---|
| `main.tex` (1370 lines) | 4917a1c361754a19cbe83146ff157b43 |
| `main.pdf` (30 pages) | fa237599c35d4ef1a871f6c42d29599d |
| `anc/verify.py` (exact arithmetic, standard library, about 3 minutes) | 83eb772f6b2eed73ca64fe77dc54bb22 |
| `anc/certificates.json` (8 positive kernels, 1 printed example, 2 dual certificates) | 886b85947481493bb7e63e960f8a10db |
| `anc/verify.txt` (output: ALL CERTIFICATES VERIFIED) | 32fd4a60396eb4ce7b1d39aeb4b130cb |
| `REVISIONS.md` (all changes against draft 1) | a77da4de7edb5dc32c4a405956f7edc6 |
| `code_merge/check_merged.py`, `.txt` (second program for the kernels; bookkeeping of Theorem 1.2: ALL CHECKS PASSED) | e08ef0a58e4f451f94347df06e763219, 2a62f8b1345ce478e192365eec672be0 |
| `code_merge/check_series.py`, `.txt` (numerical test of (4.3); evidence only) | 6050472aa39a1541e8cc18f26e186522, b255721da1ed9783568029c5e835f7fe |
| `code_audit1/fixes.diff`; `code_audit1/optional_A5_A6/optional_A5_A6.diff` | adff3fa55116545bec2662620b6048d6; 56dbb7d6554d80aface5732bb20b1bc8 |
| `code_audit2/fixes.diff` | a6c3d4095da99c913cdcc78a464c12ce |
| `code_audit3/check_kernels.py`, `.txt` (third reading: all certificates, rational arithmetic) | e85a07d9eeadf7995bdf4d1a3b038231, 330bf88a932da0f7d6286e3c7030c98f |
| `code_audit3/ranges.py`, `.txt` (third reading: ranges of Theorem 1.2 for all real s) | cbdb23670c393d419dd8e933cc50ddd8, bb97f25c0dc8105f174ca6d66cb53338 |
| `code_audit3/series_test.py`, `.txt` (third reading: numerical test of (4.3) and (4.5); evidence only) | d1d2f02bc68cf092518008fa32c91eac, 1c8ce40440ace3d40c4284fa2b64ae50 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in this folder: no errors, warnings, undefined references, overfull or underfull boxes; auxiliary files removed. No git command that writes was run.

Sources (md5 on 22 December 2026): `riesz-null-forms-integer/`: `AUDIT.md` 6dbe86a66cbc7389cb0745c143e3daef; `constructor_A.md` 0b85293272c59f8cec96ea6f1c93fda6; `constructor_A2.md` 2644929f5bb3337fc2486221e020dfe5; `constructor_A5.md` babf545c40a9f93de68f10782085f62e; `constructor_A6.md` 4df64667d76ba2dda9d1fc6877b8b2a7; `audit_hostile_A5.md` ac82f034bec34ab22cc170b4aa825cc9; `audit_hostile_A6.md` 485acc9f73d9b9e8e383e933a7d80256; `blind_reconstruction_A5.md` 5e03bb7c6439ce3d90b07101390dd08a; `blind_reconstruction_A6.md` b91aaceb13aad8c4423fb4157e76f963. `square-function-sio-direct/`: `AUDIT.md` d80af9c67577ef409dd54f26f094dd3c; the other files as in draft 1 (`constructor_A2.md` 2e1548fb33d2f1392f440d4670acc257, `constructor_A3.md` a0a61009566bd5a29dd9b5e2069775c4, `constructor_A4.md` caabc5e097375345534ccf6f65ebf4ef, `constructor_A5.md` 2acdc3cb2967325891db2a7430ef11c9, `blind_reconstruction_A2.md` af2e63ca60914a9e81f9fea8fdb7bc46, `blind_reconstruction_A4.md` 806a0d1c8ef39f7dad91da3d8c87e9b7, `blind_reconstruction_A5.md` 80228ecfb6c9f3329c0edb34966879fd).
`NOTES_FROM_AUDIT_A5.md` in this folder is a hand-over note (credits K1–K6); all its points are in the text, and it can be removed.

## Theorems, sources, problems

| Paper | Content | Source (audit and blind reconstruction: VALID) | Problem |
|---|---|---|---|
| Theorem 1.2 | positive pairs: min(s,d−s) ≤ 14; d ≤ 58; integers s, d ≤ 59; odd s, d = 60 | `riesz-null-forms-integer`, Theorem 3, supplements A5 (Theorem 12) and A6 (Theorem 13); duality: `square-function-sio-direct`, Part 3. For d = 58 see "Deviations", item 2 | all |
| Theorem 1.3 | duality s ↔ d−s for regular kernels | Part 3, Theorem 1, for sums of monomials; for regular kernels both paper audits | all |
| Theorem 1.4 | no positive form for s ≥ 62, d−s ≥ 36 and for s ≥ 32, d−s ≥ 60 | `riesz-null-forms-integer`, Theorems 4–6 | limit of the method |
| Theorem 1.5, Corollary 1.6 | direct proof: the square function, or the Riesz transform alone, bounds all odd kernels; positive pairs, s an integer or not | Part 2 | N058 |
| Theorem 1.7 | all non-integer s ∈ (0,d): the square function bounds the Wolff energy, no compactness; goes through (iv). This is the short proof of N058 for non-integer s through the Wolff energy | Part 4 | N058, no answer to the question on proofs without the energies |
| Theorem 1.8 (a) | Wolff energy, capacities; Riesz transform alone | `riesz-null-forms-integer`, Theorem 2 | N041 |
| Theorem 1.8 (b) | s-dimensional measures | the same | N045 |
| Theorem 1.8 (c) | rectifiability | the same | N050 |
| Theorem 1.8 (d), (e) | two criteria (Jones energy; form of Menger type) | the same | N037 |
| text after Theorem 1.8, last three sentences | Ahlfors–David regular measures: uniform rectifiability; an independent proof for the positive pairs | the same, with [RSF, Theorem 1.6(a)] | N046 |

## Fixes that were applied

- **Audit 1:** F1 (a)–(d) (N056 is solved by [HKW]; Theorem 1.8(a), text after it, Section 1.8, reference), F2 (credit [DT26, Theorem 1.2] in codimension one), F3 (Tolsa 2004), F4 (how [JNT18, Theorem 1.3] is stated), F5 (Section 6, item 3), G1 (new range).
- **Audit 2:** M1 (N056, the same places), m1 (= F4), m2 (Section 1.9: Theorem 1.5 also uses Proposition 6.1), m3 (Section 1.8: more pairs without positive kernel), m4 (= F3), m5 (κ in (3.3)), m6 (references).
- **Order of the coordinator:** supplements A5 and A6 with certificates, programs and tables; the criterion in a fixed dimension (Proposition 1 of A6) is Proposition 4.1, with its proof, unchanged from draft 1.

## Deviations from the audits

1. *Order 14.* Audit 1 offers a complete text (Lemmas 4.2, 4.3, Propositions 4.4–4.6 of its diff). Its range, its list of kernels and its proof of Theorem 1.2 are used. Section 4.2 was written at the merge before that text was complete; it uses the same kernel and the same finite checks, and the formulas for the multipliers are equivalent. It was kept.
2. *All real s for d = 58* (audit 1, G1). The record in `targets/` has d ≤ 57 for real s and some intervals for d = 58, because there the duality from the smaller to the larger order needs sums of monomials. The paper proves the duality for regular kernels, so d = 58 is complete. Checked by audit 1 and by the merger, also by a program.
3. *Printed kernel for (15,56).* Audit 1 would drop it. It is kept as an example; the text says that it is not needed.
4. The pairs (16,65), (49,65) and a few others of the record are not in the paper; Section 1.8 says that further pairs are known.
5. Where both audits propose nearly the same sentence, the text of audit 1 is used.

## For other papers

- `paper/homogeneous-kernels-wolff-energy` (final, md5 e367f35e7f4acf96effc3a43e8803701) quotes [SFR, Theorem 1.4], [SFR, Theorem 1.8(d)] and [SFR, Section 5]: **these numbers are unchanged.** Its ranges ("d ≤ 57 or min{s,d−s} ≤ 14"; integers d ≤ 59; open "d ≥ 58 and 14 < s < d−14, except for some of these pairs") are correct and need no change. If it is edited again: d ≤ 58, and open d ≥ 59.
- `paper/riesz-square-function`, text after Theorem 1.4 and Section 1.8, describes an older state (d ≤ 50, s ≤ 13; the question of [JN16] is called open for the other pairs). It can cite Theorems 1.2–1.4 and 1.8 of this paper and [HKW].

## Not in the paper

Theorem B of part 2 of `square-function-sio-direct` (no comparison with L^(−2s)); the first proofs of its parts 2, 3 and 5; the kernel of order 13 and the 13 kernels of draft 1 (not needed any more); growth of the constant in Theorem 1.7 for s near an integer; removal of the last term in (1.6) by the same method; a weaker sufficient condition for N058. The last three have one check only or none.
