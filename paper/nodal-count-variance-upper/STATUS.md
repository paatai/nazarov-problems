Curated by Paata Ivanisvili

# STATUS — paper/nodal-count-variance-upper

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## Version 1.2 (15:27 PT, 29 December 2026): the mean densities at and near the level 0 (others); the paper stays FINAL

A dated note after Theorem 1.4: by an unrefereed text of B. Chen (26 December 2026; proof read once by a reader of this project, no gap seen) the density ν is continuously differentiable also at the level 0; by an unrefereed preprint of Zh. Wang (29 December 2026, DOI 10.5281/zenodo.25744948; statement read) the exceptional levels of the level sets do not accumulate at 0. Two new references. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `bea4e0096069863aac1c7d301177cc87`, `main.pdf` md5 `5b46a5bc185fd323ace1720bca75bf5a`, 20 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `431c47690e964bc9f092a31d2717fddf`, `main.pdf` md5 `ae001d3b53522fb97c35a1924e62868a`; the md5 sums and page numbers further below belong to it or to older versions.

## Record of the text before

- **Title:** The variance of the number of nodal and level components of random waves: an upper bound and exact asymptotics. **Version 1.1, pages:** 20, `amsart`, 32 references. **Date:** 22 December 2026, 04:32 PT.
- **Problems:** N096 (Theorems 1.1 (a), 1.2, 1.3), N225 (Theorems 1.1 (b), 1.4), N088 (Theorem 1.3). **Targets:** `nodal-variance-cubic`, `nodal-large-components`, `nodal-small-components-clt`, `level-count-clt`, `nodal-variance-lower` (part C); all results are recorded there after two independent checks (a hostile audit and a blind reconstruction, or two independent proofs).
- **Paper audits:** `AUDIT_paper_1.md` 93acb4da1fe2a7ff7638a5ffd433638a (ACCEPT WITH FIXES, 0 fatal, 0 major, 10 minor); `AUDIT_paper_2.md` b8b8934fc406930694a0a2369785f1de (ACCEPT WITH FIXES, 0 fatal, 0 major, 9 minor). Both read all of draft 1, `main.tex` 6b700d58831568fd246594c4b835825b, and found all proofs complete and correct.
- **Changes against draft 1:** `REVISIONS.md` 28083c83cacd93b11dbbc40f9ae1ae68 (all 19 points, with the text that was used). Optional addition: `SECOND_CHECK_optional.md` 3759735f9609c9e712d94b43ddecda29.
- **Compilation:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.

| File | md5 |
|---|---|
| `main.tex` | 431c47690e964bc9f092a31d2717fddf |
| `main.pdf` | ae001d3b53522fb97c35a1924e62868a (changes with every build) |

## Deviations from the audits

None in the fixes. Where both audits treat the same point, the texts are combined: Theorem 1.4 (a) and the earlier theorems; the values of K and the range 5.0 to 6.8 in Section 7.3. In the sentence on Gass, Peccati and Stecconi the local maxima are restricted to ℓ > 0, as in the original.

## Statements and their sources

| Paper | Statement | Checked before in |
|---|---|---|
| Theorem 1.1 | Var N(f_n) ≤ C n^{5/2}; plane wave in RΩ, Ω convex: C R^{5/2} | two proofs: `targets/nodal-variance-cubic/blind_reconstruction_B.md` (md5 e2ffa37b7e76f8848977a6c3e9383912), `targets/nodal-large-components/audit_lead_variance.md`, Section 2 (md5 f00c9075fd81d52524abc2871afbf1d6); second check `second_check_theorem_E.md` there (md5 9ac212819dfde4e755924262de4be88e) |
| Theorem 1.2 | reduction to m_n(L) ≤ A L^a | the same files |
| Theorem 1.3 | components of diameter ≤ ρ/n: Var = 576 b_ρ² n² log n + O(n²), central limit theorem | `targets/nodal-small-components-clt/AUDIT.md` |
| Theorem 1.3 (c), lower bound | Var N_ρ(f_n) ≥ c n² | Theorem C in `targets/nodal-variance-lower/`; sheet N096, Theorem 2. It is not in the companion paper on lower bounds |
| Theorem 1.4 | levels ℓ ≠ 0: C¹ density, L² approximation by the energy, exact variance, joint limit law | `targets/level-count-clt/AUDIT.md` |

**First written in this paper, checked by both paper auditors (complete and correct):** Proposition 5.3 (error O(R^{5/4} log R) in L²), Remark 5.4 (Var N(R) = o(R^{5/2})), Remark 5.5 (rates; the improved error term checked in `SECOND_CHECK_optional.md`), (6.8), the analyticity in Lemma 6.4 (b), Proposition 7.1 (components of {f_n = ℓ} on the sphere). The proofs of Lemmas 2.3, 3.2, 5.1, 5.2, 6.1 and 6.6 differ from the reports; both auditors checked them line by line.

**Quoted without proof, used in no proof:** b_ρ < 0 for ρ slightly above 2j₀ (sheet N088); the exponent 5/2 − c (sheets N091, N096).

## Links

- The companion paper on lower bounds, `paper/nodal-count-variance-lower` (final, `main.tex` 44aec3703c3846aab39f7dd8218ed8f2), quotes this paper with its title, Theorem 1.1 and Theorem 1.3; numbers and statements are unchanged, so nothing has to be adapted there. It is quoted here for cn and for cR in discs and squares.
- `paper/nodal-variance` (exponent 7/2) and `paper/nodal-concentration` (exponent 10/3 + γ) are quoted here with their present titles and results. Their notes of December 2026 give the bounds of this paper through the sheets N096, N225 and N088; the numbers agree.
- Numerical evidence: folder `code` (see `code/README.md`). No proof depends on it.
