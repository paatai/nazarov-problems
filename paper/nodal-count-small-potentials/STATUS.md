Curated by Paata Ivanisvili

# STATUS — paper/nodal-count-small-potentials

**Status: draft 1, before the paper audits** (21 December 2026, 23:16 PT).

- Title: "Small potentials on the sphere and eigenfunctions with few nodal domains". 17 pages, `amsart`.
- Target: `targets/nodal-count-small-potentials` (problem N092, question of Nazarov and Sodin, ICM 2010, Section 6.5; later versions 2016 and 2020).
- Files and md5 sums:

| File | md5 |
|---|---|
| `main.tex` | 7672f2db797af61fbfd760264b6d9ee1 |
| `main.pdf` (17 pages) | 4a1797c252074e00aa6ea4d5c1992fdc |
| `code/count_nodal_domains.py` | f94837bb5673817f8db7f1bfd6757da5 |
| `code/output.txt` | 1d1727802aa8152f0654d2783e45b5f0 |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Verification of the results

- Theorem 1 of the target (Theorem 3 of the paper) and the corollary: hostile audit A and blind reconstruction A, both VALID.
- Theorem B of the target (Theorem 1 of the paper), its corollary, and the uniformity in t: proof in `audit_hostile_A.md`, Section 6; hostile audit B (`audit_hostile_B.md`) and blind reconstruction B (`blind_reconstruction_B.md`), all three statements VALID in both.

## Source versions (md5)

C = `constructor_A.md` ebd146d4fca1a58ccd1ca949a887acd9; HA = `audit_hostile_A.md` ec09149c9ae3857e594a64fb66f665b0; BA = `blind_reconstruction_A.md` 3425d6354b54f0050c569f56715e8173; HB = `audit_hostile_B.md` c1467595c4c25c1aa6e2d9cea6c14fdc; BB = `blind_reconstruction_B.md` d549c2fdd06835753c15a919488d6d3d.

## Map: statements of the paper → sources

| Paper | Source |
|---|---|
| Theorem 1 | HA Section 6 (Theorem B); BB Theorem B⁺ (C¹-neighbourhood, t in a bounded interval) |
| Corollary 2 | HA Section 6; BB Section 6; stated with N ≤ D ≤ δλ (this is what the proof gives); the statement on the upper density: HB, fix B1 |
| Theorem 3 | C Theorem 1; BA Theorem 1⁺ (c independent of ε, C¹-neighbourhood); uniformity in t: BB Section 7, HB Section 3 |
| Theorem 4 (criterion) | BA Proposition P; BB Proposition C (uniform in t). C Theorem A is a similar criterion with another proof |
| Lemma 2.1 (every even polynomial is a mean) | HB; BB Lemma M1 |
| Lemma 2.2, Section 3 (two equations) | BA (5.1), Lemma L1; BB Section 2, Step 1 |
| Section 4 (Weinstein's theorem, uniform in t) | BA Lemma L2; BB (2.1) |
| Section 5 | BA Lemma L3 |
| Section 6 | BA Lemmas L4, L5 |
| Section 7 | BA Lemma L6, Proposition P |
| Lemma 8.1 (stability) | C Lemma 8.2, rewritten as a local statement plus compactness, for functions defined near the circles only |
| Lemmas 8.2, 8.3, proof of Theorem 1 | HA Section 6 (b)–(e); HB Section 1 |
| Lemma 8.5 | C Lemma 8.3 (first part); BA Lemma L7 |
| Lemma 8.6 | BA Lemma L8 |
| N ≤ D−1 | C, proof of Corollary 2 (Cheng's theorem and Euler's formula) |
| Remark 9.5 (numerical evidence) | HB, `code_audit_B/cluster_counts_B.py` |

The proof is that of the blind reconstruction (no averaging theorem to all orders, no Egorov theorem). The proof of `constructor_A.md` is not used.

## Corrections of the checks that are included

F1 (credit to Kurlberg–Wigman, Lemma 6.1; Macià–Rivière for the limit measures); F2 (the versions of 2016 and 2020 of the question; what is decided and what is open, Section 1.3); F3 (the old numbers are not used); F4 (results for the flat torus are mentioned); F5 does not apply (other proof); F6 (Theorem B as main theorem, uniformity in t). HB: B1, B3, B4.

## Not covered by two checks (for the paper auditors)

1. Remark 9.1 (the case t = 0, eigenfunctions of Π_nVΠ_n): short complete argument in the remark; it was not part of the statements that were checked.
2. Lemma 8.1 (b) in its present form (functions of class C¹ near the circles; localization and compactness) is new text.
3. Lemma 8.5: the proof of the four crossings by the two test vectors in x^⊥ is new text.
4. Section 1.5: the sentence on Jung–Zelditch and the numbering of the statements of Macià–Rivière (arXiv version) were checked by the writer only.

## Points that a referee should check first

1. Lemma 3.1 (iii): the exact identity Π_n(V−E)ψ = 0 after division by t, and the homological equation.
2. Proposition 6.1, Steps 3–5: the two equations with errors O(h) give amplitudes that are bounded in H¹; the modulus is computed from the limit measure.
3. Lemma 5.1 (c): uniqueness of the limit measure for real eigenfunctions under condition (1.2).
4. Proposition 7.2: localization of the Dirichlet integral and the count on good discs.
5. The order of the choices in the proof of Theorem 1: r, γ, p, η.

## Bibliography

All 20 entries are cited; the data were checked in Crossref or on the title pages on 21 December 2026. The quotations of the question were compared with the arXiv version of the ICM paper, the author's version of the lecture notes and the slides. Not opened by the writer: Weinstein, Guillemin, Colin de Verdière, Cheng (Theorem 2.5 quoted through three later papers), Gilbarg–Trudinger (Theorem 9.11, checked in the blind reconstruction).
