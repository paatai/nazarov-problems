Curated by Paata Ivanisvili

# Status — paper/sqg-gradient-growth, version 2

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Merged 03:00 PT, Tuesday 22 December 2026. Title: Lower bounds for gradient growth in the critical surface quasi-geostrophic equation. 11 pages.
- `main.tex` md5 `077bc4faf5dbc00844b0e69fe63b63f2`, `main.pdf` md5 `45e154a8dbbdcb0b66e6dd28ef914bf9`.
- Problem N165 (P039-Q2), which stays partial. Targets: `targets/sqg-gradient-growth-2` (Theorems 1 and 2), `targets/sqg-gradient-growth` (the statements behind Theorem 3).
- Replaces version 1.1 (commit 0c266332, `main.tex` md5 c298a207fe5145f01176eb02fbdff34a, 15 pages). What became of its results, and which of its sentences were wrong: `REVISIONS.md`, section "Version 2".

## Paper audits of version 2 (both of `main.tex` md5 c0fbe144fc208141b42b19e5fcb8d285, 11 pages)
- `AUDIT_paper_3.md` (md5 7f9ec690c0d6fc3170e9f59751f092a3): ACCEPT WITH FIXES, 0 fatal, 0 major, 2 minor. `code_audit3/fixes.diff` md5 111d2981e3b4bf937d46f601716d9f05.
- `AUDIT_paper_4.md` (md5 7bb20625f902c3dfa916d520612a1a66): ACCEPT WITH FIXES, 0 fatal, 0 major, 5 minor. `code_audit4/fixes.diff` md5 a0ba1e1a0e200663a50e233dddf404c7. Final version of 03:21 PT; the merge used the draft of 02:46 PT, with the same verdict and the same fixes. The final version also checks the merged paper (md5 077bc4faf5dbc00844b0e69fe63b63f2, Section 8): 0 fatal, 0 major, 0 minor.

**Applied:** all seven fixes, word for word (M1, M2 of audit 3; 1 to 5 of audit 4). They concern credit, references and wording; no statement, proof or number changed. The answer to every finding is in `REVISIONS.md`.
**Deviations from the audits:** none. Not used, because the auditors call them optional: a sentence on the rate in the construction of Guo and Luo (audit 3; its author did not track all constants), and the equality G_𝕋 = G_ℝ (audit 4; proof in `code_audit4/optional_equality.diff`; only its author has read it, so it needs a second check).
**Both auditors read the parts that no one had checked before** (Section 5, that is Lemma 5.1 and Theorem 3, and Remark 3.5 (2)) and found them complete and correct.

The files `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code/`, `code_audit1/`, `code_audit2/` belong to versions 1 and 1.1 and are no evidence for version 2, which contains no computation.

## Sources
| file | md5 |
|---|---|
| `targets/sqg-gradient-growth-2/blind_reconstruction_A.md` | 4081885132ca66df2ba10932818ca40c |
| `targets/sqg-gradient-growth-2/audit_hostile_B.md` | ca925abbd0cd666e831eb7ffdfab44a5 |
| `targets/sqg-gradient-growth-2/blind_reconstruction_B.md` | fc4638b7ac8f2e97d6bc4759ebe592d0 |
| `targets/sqg-gradient-growth-2/audit_hostile_A.md` | 8fb14ce742b16a8a510c2d7afe737d3e |
| `targets/sqg-gradient-growth-2/constructor_A.md` | b8193bfb176a487b47affbe0d52da45a |
| `targets/sqg-gradient-growth-2/AUDIT.md` | 21e4b186f2dbd5f26073c552ecf72c2c |
| `targets/sqg-gradient-growth/AUDIT.md` | eab1be16ab28dbe34d3f47e95f9be42e |

## Results, and what covers them
| in the paper | printed proof | checks |
|---|---|---|
| Theorem 1, lower bounds c(M/log M)^{1/2} on 𝕋² and ℝ²; Proposition 3.1 (the data are MΘ₀ with one fixed function Θ₀) | blind reconstruction A, Sections 1, 3, 4 | both: hostile audit B (line by line), blind reconstruction B (from the statement only, by another route) |
| Theorem 2: sup_t‖∇θ(t)‖_∞ ≤ G_ℝ(M)‖∇θ₀‖_∞ for every periodic datum of mean zero with ‖θ₀‖_∞ ≤ M; G_𝕋(M) ≤ G_ℝ(2M) | blind reconstruction A, Section 4 | both: hostile audit B; blind reconstruction B, Section 7 (another proof) |
| Theorem 1, upper bounds Ce^{CM} | cited: Miao–Xue, Theorem 1.1, on ℝ²; Theorem 2 on 𝕋² | known; confirmed by hostile audit A and by blind reconstruction A (own proof, Section 2 there) |
| Theorem 3 (a), (b) | short proofs, Section 5 | the statements are weaker than Theorems B and A of version 1.1, which passed both checks and both paper audits; the printed proofs were checked in paper audits 3 and 4 |
| Remark 3.5 (2) (κ = 0: linear growth for the inviscid equation) | one sentence | a remark in blind reconstruction A; checked in paper audits 3 and 4; known in substance (Drivas–Elgindi–Jeong) |

## Choice of the proof
Of the two verified proofs the shorter one is printed (shear flow cos x₂ with two slits; winding identity; count of crossings on a covering space; family of periodic solutions with varying amplitude for the plane). The other one (vortex sin x₁ sin x₂, H⁴ estimate, weighted L² estimate on the plane; blind reconstruction B) is longer and is not used. The weaker Theorem B of `constructor_A.md` is contained in Theorem 1 and is not mentioned.

## Deviations from the reports
1. The comparison of the two domains is a theorem of its own (Theorem 2). The upper bound on the torus is deduced from it, so that the proof of Theorem 1 uses one cited upper bound only. That the torus bound also follows from Dabkowski–Kiselev–Silvestre–Vicol, Section 3, is said in Section 1.3 but not used.
2. Lemma 2.1 (formula for Λ and the logarithmic bound) is stated for both domains, because Section 5 needs it on ℝ².
3. Theorem 3(a) gives no value of the threshold (version 1.1: 0.1122…). Theorem 3(b) gives G > 1 but not the exact derivative of the norm; on the plane it follows from Theorem 2 instead of a cut-off.

## Literature
Opened and compared: Miao–Xue (arXiv v6), Dabkowski–Kiselev–Silvestre–Vicol, Drivas–Elgindi–Jeong (arXiv v3), Guo–Luo (arXiv v2), Jeong–Kim, Choi, Constantin–Vicol, Kiselev–Nazarov, He–Kiselev, Kiselev–Nazarov–Volberg, Silvestre. Journal data of all journal references compared with Crossref. A new search on 22 December 2026 found no lower bound for G.

*Drivas–Elgindi–Jeong.* Their correction says that Theorems 1.1 and 2.5 are false as stated (with a counterexample). About Theorem 2.2 it says only that they do not know whether it is true as precisely stated. The paper says exactly this (Section 1.3); none of the three theorems is used. The proof of Theorem 1 does not depend on any result of that paper; the mechanism is credited to it.

## Build
pdfTeX, three runs (in `/tmp`) of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. PDF author "Curated by Paata Ivanisvili", creator and producer empty. Only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
