Curated by Paata Ivanisvili

# STATUS: `paper/constant-width-minimal-volume`

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## 29 December 2026, 15:10 PT: a better lower bound for r_∞ by L. Eriksson; a credit to K. Bezdek; three references

Dated notes in the abstract, after Theorem 1.2 and in the open question on the value of r_∞: two later texts of L. Eriksson (23 and 26 December 2026, not refereed) have better lower bounds, r_∞ > 0.85607 in place of 0.7919, and bounds for the volume in every dimension. A reader of this project read the proof of the bound 0.85607 and found no gap; the first text was not checked. The conjecture on spherical bodies of width π/2 is credited to K. Bezdek (Discrete Comput. Geom. 47 (2012), Conjecture 1.6). The date line says that notes were added. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `997d1a3c148f2d9945703951b908e26a`, `main.pdf` md5 `7694046dfb195f95c2cb124ac70eb335`, 15 pages (before: 14). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `4590d17ec94350ee048de1a861011461`, `main.pdf` md5 `1599b7acffd3934bb8e484f61f840d4e`; the md5 sums and page numbers further below belong to it or to older versions.

## Record of the text before

Tuesday 22 December 2026, 05:37 PT.

- **Title:** The smallest volume of bodies of constant width in high dimensions. 14 pages, `amsart`, 24 references.
- **Target:** `targets/constant-width-minimal/` (problem N122, partial). The minimum volume in every fixed dimension n ≥ 4 stays open, and so does the value of r_∞.

| File | md5 |
|---|---|
| `main.tex` (757 lines) | 4590d17ec94350ee048de1a861011461 |
| `main.pdf` (14 pages) | 1599b7acffd3934bb8e484f61f840d4e |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; fatal 0, major 1, minor 11) | 0c72e5f3b20ad1f1991cd2339365694a |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; fatal 0, major 1, minor 12) | ac7e86409f2e2997326a4c438d7c7111 |

Both audits read draft 1 (`main.tex` 81225c3b2a2e849a8009b23e6e79c046, 737 lines) line by line. Both find all theorems correct as printed and all proofs complete and correct.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed. No proof uses a computation, so there is no folder `code/`.

## Applied fixes

- **The major point of both audits.** Section 7, (4), asked whether M_n has the smallest volume among the bodies that are invariant under all permutations of the coordinates. The answer is no for every n ≥ 2. Now Remark 6.5 proves this, and (4) asks for the minimizers in the two symmetric classes for n ≥ 4.
- **Audit 1:** m1–m11. **Audit 2:** 2–13. Credits, references, wording, one missing clause (P has diameter 2, Proposition 3.2) and a new letter for a normal vector. Exact places: `REVISIONS.md`.
- No theorem changed, and no step of a proof except the added clause.

## Deviations from the audits (wording only)

- Audit 1, m3: "an *explicit* upper bound for r_n − r_∞", because r_n − r_∞ → 0 is known.
- Audit 2, 4: the reason is given in the text (the centre is a multiple of (1,…,1) and has distance less than √2 from the points √2e_i).
- *Not applied:* `code_audit2/optional_short_c.diff`, a shorter proof of Theorem 1.5(c) as a special case of (b). It is optional, has had one reader, and was not part of the order. The printed proof of (c) was checked by both audits.

## Results and their checks

| Statement | Checks |
|---|---|
| Theorem 1.1: r_(kn) ≤ (6√n)^(1/n) r_n; r_∞ = lim r_n exists | hostile audit and blind reconstruction of level 1 (sheet: 8n in place of 6√n); both paper audits |
| Theorem 1.2: r_∞ ≥ 14√2/25 = 0.7919… | the same; Lemma 4.1 has a new, shorter proof, checked by both paper audits |
| Theorem 1.3: r_∞ = inf over n and K of (n/(2πe))^(1/2) inf_t (∫exp(t(4 − F_K²)))^(1/n) | the same |
| Theorem 1.4: the limit of σ_n(w) on the sphere exists for every w ∈ (0,π) | the same; Lemmas 5.1 and 5.2 as printed: both paper audits |
| Theorem 1.5: Φ_G(K) ≥ Φ_G(M_n); the rate r_0 = 0.89071… in the two symmetric classes | the same; Lemma 6.3 as printed: both paper audits |
| Remark 3.4: Vol K ≥ ¼ r_∞ⁿ κ_n for all n and K (not on the sheet) | both paper audits |
| Remark 6.5: M_n is not a local minimizer in its class, n ≥ 2 (new in the merge) | found and proved by both paper audits independently, with the same perturbation; the merged text was checked line by line in the merge; numerical tests for n = 2 and n = 3 (`code_audit1/check_notmin.py`, `code_audit2/symmetric.py`, `code_audit2/optional_Mn_n3.py`) |
| The number 0.89071… | rigorous interval arithmetic, `code_audit2/r0_interval.py`: 0.8907115850124553… |

## Notes

- *The merge* was done by the second paper auditor.
- *Cited unrefereed preprints* (marked as such in the text): Liu (n = 3), Radchenko (w = π/2), Pullagurla, Wang, and the note curated by A. Prymak. Only their statements were compared.
- *Not in the paper, on purpose:* the constant 0.7959 for Theorem 1.2 (blind reconstruction A, Section 4); the lead for the sphere with w > π/2; the remark on bodies of symmetric matrices. The value 0.7985 in Remark 4.4 (1) is numerical and is called so; both audits confirm it.
- *Search for bodies with Θ(K) < r_0*, which would give r_∞ < r_0: none found (`AUDIT_paper_1.md`, Section 7; not a proof).
- *Not opened by anybody:* Jessen 1929, Jung 1901, Federer 1969, Gardner 2002, Schneider 2014 (cited for standard facts; Corollary 1.7.3 of Schneider was confirmed through papers that quote it); of the book of Martini, Montejano and Oliveros only the table of contents and the summary of Chapter 7.
- Sources of draft 1: `constructor_A.md` ec766a659fc88cff0b49b00bbb185f2e, `constructor_A_symmetric.md` 7cd7ed99cd0b3a5d758d3442913024ce, `blind_reconstruction_A.md` 62a1eb7bf01e9b7bda90ee1d397a5414, `blind_reconstruction_A_symmetric.md` d90a6f00ba95fcbbb0edf64cc91330c3 in the target folder.
