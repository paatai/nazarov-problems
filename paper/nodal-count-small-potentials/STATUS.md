Curated by Paata Ivanisvili

# STATUS — paper/nodal-count-small-potentials

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Version 1.1 (05:52 PT, 22 December 2026).** Dated notes in the abstract, in Section 1.3 and in Remark 9.5: the question for metrics has been answered since, also in the negative (companion paper `paper/nodal-count-near-round-metrics`). No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact text: `REVISIONS.md`.

- Title: "Small potentials on the sphere and eigenfunctions with few nodal domains". 18 pages, `amsart`. Final version of 22 December 2026, 00:42 PT.
- Target: `targets/nodal-count-small-potentials` (problem N092, question of Nazarov and Sodin, ICM 2010, Section 6.5; later versions 2016 and 2020). Linked from the sheet N092.

| File | md5 |
|---|---|
| `main.tex` (version 1.1) | 1587a6b2e9f5d54b7e6596d2380a5f2d |
| `main.pdf` (version 1.1, 18 pages) | ee4745e6ef6d506e229609c5e157a853 |
| `main.tex` of the final version of 00:42 PT, which the audits led to | 255b518a4a01e2043cfe8b0f23fe9cff |
| `REVISIONS.md` | e8784d1bde1f0199326e13502d890324 |
| `code/count_nodal_domains.py` | 74cac01bc8871f3686b923a77f22f18a |
| `code/output.txt` | a852d39b4156af16c3da6aabdf5a75d4 |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; 11 minor points) | 8d0fcc1b4d0298060fbd3ec4c22f3c2d |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; 8 minor points) | f815bf4d28b101bf746b838cec2143f7 |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Fixes of the paper audits (all applied)

- Audit 1: M1–M11. Audit 2: m1–m8. No theorem and no proof was changed.
- Same point in both audits: M1/m1 ("most circles", in both places); M2/m4 (credit to Kurlberg and Wigman, wording of audit 1); M3/m6 (one paragraph on single eigenfunctions with few nodal domains: Stern 1924, Lewy 1977, Bérard–Helffer 2016, Haldane 2008); M10/m8 (numbers of samples).
- Optional remark of audit 1 (`code_audit1/optional.diff`): included as Remark 9.3. The proof is due to auditor 1; the writer checked it line by line.

## Changes beyond the audits

1. Remark 9.2, last sentence on Theorem 1. The draft said that circles C_x which miss the level set {V̄ = E} occur "only for a small portion of the values E". This is false: for b_p and 0 < E < 1 the curve Γ lies in {ω₁ > 0}, so C_x misses the level set for every x near e₁ (and near e₃ for −1 < E < 0). The final text says that the set of these x is small for most values E, which is what the proof of Theorem 1 uses. No other statement depends on this sentence.
2. `code/count_nodal_domains.py` now prints the share of the regions that are not counted by area instead of by grid points (point M9); the counting is unchanged. `code/output.txt` was computed again; all counts are the same as before. On the grid of the program the share for n = 240 is 1.32 percent (audit 1: 1.35 percent on a coarser grid), so Remark 9.6 says "about 1.3 percent" instead of 1.4.
3. New citations were compared with their sources: Nazarov–Sodin 2016, Theorem 3 and Section 1.5.2; Sarnak–Wigman 2019, (1.1)–(1.4); Bérard–Helffer 2016, Theorems 2 and 3 (Stern, Lewy); Haldane 2008, Theorem 3.3; Hörmander IV, Definition 25.1.1. Bibliographic data: Crossref, except Haldane.

## Verification of the results

- Theorem 1 of the target (Theorem 3 of the paper) and the corollary: hostile audit A and blind reconstruction A, both VALID.
- Theorem B of the target (Theorem 1 of the paper), its corollary, and the uniformity in t: proof in `audit_hostile_A.md`, Section 6; hostile audit B (`audit_hostile_B.md`) and blind reconstruction B (`blind_reconstruction_B.md`), all three statements VALID in both.
- Remark 9.1 (t = 0), Lemma 8.1 (b), Lemma 8.5 and the sentences on Jung–Zelditch and Macià–Rivière were new in the paper; both paper audits checked them: complete and correct.

## Source versions (md5)

C = `constructor_A.md` ebd146d4fca1a58ccd1ca949a887acd9; HA = `audit_hostile_A.md` ec09149c9ae3857e594a64fb66f665b0; BA = `blind_reconstruction_A.md` 3425d6354b54f0050c569f56715e8173; HB = `audit_hostile_B.md` c1467595c4c25c1aa6e2d9cea6c14fdc; BB = `blind_reconstruction_B.md` d549c2fdd06835753c15a919488d6d3d. Draft 1 (audited): `main.tex` 7672f2db797af61fbfd760264b6d9ee1.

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
| Remark 9.3 (the complement of 𝒢(b,E) has positive measure) | paper audit 1, `code_audit1/optional.diff` |
| Remark 9.6 (numerical evidence) | HB, `code_audit_B/cluster_counts_B.py`; shares by area: paper audit 1 |

The proof is that of the blind reconstruction (no averaging theorem to all orders, no Egorov theorem). The proof of `constructor_A.md` is not used.
