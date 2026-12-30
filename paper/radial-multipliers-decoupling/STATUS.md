Curated by Paata Ivanisvili

# STATUS — paper/radial-multipliers-decoupling

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## 29 December 2026, 15:19 PT: note on a later independent proof, one reference

The paragraph on what is new names a later preprint of D. Goel (first version of 26 December 2026, 01:15 UTC, DOI 10.5281/zenodo.25643897; version 3: Hexagon 2612.09746; not refereed; statements read, proofs not checked by us), which proves the main statements for every d ≥ 3 under the same two hypotheses. Our results were recorded on 22 December 2026. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `23ac71ed984d6b4bc9c7e37b424e9173`, `main.pdf` md5 `38ca13969704c3b63fc707e284092b6f`, 24 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `94e6e5681304d82ee65661bd63ee0ffc`, `main.pdf` md5 `fe272566a63bc2f85ba6b2207a0b1d58`; the md5 sums and page numbers further below belong to it or to older versions.

## Record of the text before

- **Title:** Radial Fourier multipliers, cone multipliers and endpoint local smoothing in dimensions three and higher. **Pages:** 24, `amsart`, 24 references. **Date:** 04:21 PT, 22 December 2026.
- **Problems:** N157, N159, N160, N219 (Heo, Nazarov, Seeger, Acta Math. 206 (2011) and J. Geom. Anal. 21 (2011)). The paper answers all four for every d ≥ 3; for d = 2 the answers are in the literature (X. Lai, preprint; for the cone multipliers above the critical order Guth–Wang–Zhang with Mockenhaupt). **Target:** `targets/radial-multipliers-decoupling`, `AUDIT.md` e4ffc1b87bfd088376399125dc296ce6.
- **Paper audits** of draft 1 (`main.tex` a697081fd1c329b58531625483691d0a, 23 pages): `AUDIT_paper_1.md` 0f4fe48deafbb3210e30925d1eafeabe (ACCEPT WITH FIXES, 0 fatal, 1 major, 8 minor); `AUDIT_paper_2.md` 86e32dabb76905b7fd4356bae36a1d93 (ACCEPT WITH FIXES, 0 fatal, 0 major, 9 minor; joins the major point of audit 1 after the comparison). The major point is the credit to X. Lai, not mathematics. Both auditors read every proof line by line, including d = 3, and found all of them complete and correct.
- **Changes against draft 1:** `REVISIONS.md`. **Deviations from the audits:** none in substance; where both treat the same point, one text is used. Three small additions at the merge: "in an equivalent form" (Cladek's conjecture), "except for Proposition 5.1" (credit sentence), a shorter convention on p_♯.

| File | md5 |
|---|---|
| `main.tex` (1103 lines) | 94e6e5681304d82ee65661bd63ee0ffc |
| `main.pdf` (24 pages) | fe272566a63bc2f85ba6b2207a0b1d58 (changes with every build) |

Compilation: `TZ=America/Los_Angeles nice -n 10 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No proof uses a computation; the scripts in `code_audit1/` and `code_audit2/` are numerical tests of the auditors.

## What rests on what

| Range (d ≥ 3) | Inputs |
|---|---|
| p < 2(d+1)/(d+3), q > 2(d+1)/(d−1); for d = 3: p < 4/3, q > 4 | **refereed only:** Bourgain–Demeter, Theorem 1.2; for (1.1) and for the cone multipliers also Heo–Nazarov–Seeger 2011 (J. Geom. Anal.), Corollaries 1.4 and 1.3 |
| 2(d+1)/(d+3) ≤ p < 2d/(d+1), 2d/(d−1) < q ≤ 2(d+1)/(d−1) | in addition **two unrefereed preprints:** (LS)_d = Theorem 1.2 of the manuscript of N158 (25 October 2026), rescaled; (RS)_d = Theorem 1 of F. Temur, arXiv:2611.07085, which is deduced from that manuscript |
| failure for p ≥ 2d/(d+1) | nothing |

The paper says this in the abstract, in each of Theorems 1.1–1.5 ("or p < p_c if (LS)_d and (RS)_d hold") and, with the exact ranges, in Section 1.3. Both preprints were read completely by at least two readers of the project (`AUDIT.md`). For d = 3 there is a second pair of unrefereed sources (Section 1.3), not used and not checked. If an error is found in one of the preprints, the first row of the table remains.

## Who checked what

| Part | Checks before the paper audits |
|---|---|
| Sections 2–5 and 7 for d ≥ 4; (1.1) for d ≥ 3 | hostile audits A1, A, B; blind reconstruction A (first row of the table above); for the second row audit B and the recorder's third reading |
| **Section 6 (d = 3, arbitrary coefficients)** | hostile audits d3_A, d3_B (of a parallel proof), d3_C (of the text on which Section 6 is based); reconstructions d3_A, d3_B and d3_C (d3_C with its own incidence lemma; final 04:06 PT, 22 December); all VALID |
| Section 7.4, second statement of Theorem 1.3; the common form of Proposition 5.1; the general exponent p_♯ in Sections 4 and 5 | none; written for the paper. Both paper auditors: complete and correct |

*Note, 22 December 2026, 16:12 PT.* The second row of the first table (the range that rests on the two preprints) now has blind reconstructions, too, for d ≥ 4 and for the cone multipliers above the critical order: `blind_reconstruction_B1.md`, `_B2.md`, `_B3.md` in the target folder, level 1; see `AUDIT.md` there, Verdict III. The text of the paper is unchanged.

All statements were read again by both paper auditors. The three additions at the merge named above were read only by the writer.

## Sources

| File in `targets/radial-multipliers-decoupling/` | md5 |
|---|---|
| `blind_reconstruction_A.md` | 0ebad9474113d046cc19df711ddc1a21 |
| `blind_reconstruction_d3_B.md` | a4809d2961af1d524fc8a725f0fc4bc4 |
| `blind_reconstruction_d3_A.md` | 773f2e528f9c74266759e9dc2c95fe0b |
| `blind_reconstruction_d3_C.md` | 0756b9f5c685da043cc33717a3ed9511 |
| `constructor_A.md` | 64e3bca4ab34981274157ca206710435 |
| `constructor_B.md` | 851b966a31bcd945070a8ca50bdad3d6 |

| Section | Source |
|---|---|
| 2 (packets, scalar products, decoupling) | blind A, Sections 1, 2, 6 (Lemma 7); d3_B, Lemmas 3.1, 3.2; `constructor_B.md`, erratum F1 |
| 3 (local estimates) | blind A, Lemmas 3, 4 for the exponent 2(d+1)/(d−1); `constructor_B.md`, Proposition 4.2 for 2d/(d−1) |
| 4 (iterated density decomposition) | blind A, Proposition 5 |
| 5 (level sets, d ≥ 4, strong type) | blind A, Propositions 6, 8, 13 and Theorem 14 |
| 6 (d = 3) | d3_B, Sections 2–6 |
| 7 (applications) | blind A, Sections 9 and 11; `constructor_B.md`, Sections 12 and 14; Section 7.4, second part: new |

## Deviations from the reports of the target

1. *One proposition for both cases* (Proposition 5.1: passage from the local L² bounds to the whole space). For d ≥ 4 it is a computation with scalar products, for d = 3 it is the deletion of contacts. Everything else is the same for all d ≥ 3.
2. *General exponent.* Blind A works at the exponent 2(d+1)/(d−1). Sections 4 and 5 use only 1 < p_♯ < 2 and the two local estimates of Proposition 3.1, so they are written for both exponents.
3. *d = 3.* In d3_B the amplitudes have the scale X^(1/4); here X^(1/2), because the cubes for L² have the side X = D². This enters only through A₀ ≤ A₁/2 (Section 6.5, Step 3). The three equal numbers κ = γ = η are one number κ. The errors are V^(−2) in place of U^(−1).
4. *Scalar products.* Lemma 2.2 contains blind A, Lemma 7, and d3_B, Lemma 3.2, in one statement for all d.
5. *Consequences.* The characterization of radial multipliers and the weak type bound are deduced from Corollaries 1.4 and 1.3 of Heo, Nazarov and Seeger. The inequality for multipliers supported in an annulus and the endpoint of local smoothing are proved in full. For local smoothing the gain 2^(−εℓ) comes from interpolation with an elementary L¹ bound, not from the density.
6. *Added:* boundedness of the cone multipliers above the critical order (Theorem 1.3, second statement), by interpolation of the weak type bound with L² and a subordination formula. The proof of N159(a) on the sheet uses (LS)_d alone; the one in the paper is shorter but uses (LS)_d and (RS)_d in the second range.

## Results of the target that are not in the paper

- Theorem G of `constructor_A.md`: from the annulus inequality at one exponent to all bounded radial multipliers, for every d ≥ 2 (Theorem 2 on the sheet N157). Not needed here, because Sph(p,d) is proved.
- The proof for product coefficients in dimension three (`constructor_A.md`, `constructor_B.md`).
- The proof of N159(a) from local smoothing alone (`constructor_B.md`, Section 13; sheet N159).
- The bound H¹ → L^{1,∞} for the cone multiplier of order (d−1)/2, see `REVISIONS.md`, "Not used".

## Priority and references

- Priority check of the two earlier manuscripts on d = 3: `catalog/recheck/check_d3_priority.md` (6510f6838a1b93f12913019ea4937e4c): they contain neither an estimate without loss, nor Sph(p,3) for any p > 1, nor bounds for cone multipliers. Both paper auditors searched again on 22 December 2026 and found nothing.
- Journal data: Crossref (paper audits 1 and 2). Statements compared with the sources: see Section 2 of audit 1 and Section 4 of audit 2; at the merge also Cladek, Conjecture 1.1 (arXiv version), the question in Lee–Rogers–Seeger, and Gan–He–Li–Wu, Theorem 1.3.
- The journal versions of the two papers of Heo, Nazarov and Seeger were not accessible from here; page numbers of quotations are those of the arXiv versions.
- The title of X. Wang's text (arXiv:2611.30274) contains the name of a company and is therefore not printed. The entries [7], [14], [15] name the preprint server, which is needed to find them.

## To be updated elsewhere

- Sheets N157, N159, N160, N219: done (paragraph on the paper). N157 also: number of Cladek's conjecture.
- `REPORT.md` and the other generated lists: done (24 pages, final).
