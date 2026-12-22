Curated by Paata Ivanisvili

# Status — paper/sqg-gradient-growth, version 2

**Status: draft 1 of version 2, before the paper audits** (02:10 PT, Tuesday 22 December 2026).

- Title: Lower bounds for gradient growth in the critical surface quasi-geostrophic equation (as before). 11 pages.
- `main.tex` md5 `c0fbe144fc208141b42b19e5fcb8d285`, `main.pdf` md5 `6d443a9141cb91d5ea0676576370fc8c`.
- Problem N165 (P039-Q2), which stays partial. Targets: `targets/sqg-gradient-growth-2` (Theorems 1 and 2), `targets/sqg-gradient-growth` (the statements behind Theorem 3).
- Replaces version 1.1 (commit 0c266332, `main.tex` md5 c298a207fe5145f01176eb02fbdff34a, 15 pages). What became of its results, and which of its sentences were wrong: `REVISIONS.md`, section "Version 2".
- **The files `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code/`, `code_audit1/`, `code_audit2/` belong to versions 1 and 1.1. They are no evidence for version 2**, which contains no computation. Free names for the new audits: `AUDIT_paper_3.md`, `AUDIT_paper_4.md`, `code_audit3/`, `code_audit4/`.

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
| **Theorem 3 (a), (b)** | **new short proofs, Section 5** | the statements are weaker than Theorems B and A of version 1.1, which passed both checks and both paper audits; **the printed proofs have not been read by any checker** |
| **Remark 3.5 (2)** (κ = 0: linear growth for the inviscid equation) | one sentence | a remark in blind reconstruction A; **not in the verdict table of audit B**; known in substance (Drivas–Elgindi–Jeong) |

## Choice of the proof
Of the two verified proofs the shorter one is printed (shear flow cos x₂ with two slits; winding identity; count of crossings on a covering space; family of periodic solutions with varying amplitude for the plane). The other one (vortex sin x₁ sin x₂, H⁴ estimate, weighted L² estimate on the plane; blind reconstruction B) is longer and is not used. The weaker Theorem B of `constructor_A.md` is contained in Theorem 1 and is not mentioned.

## Deviations from the reports
1. The comparison of the two domains is a theorem of its own (Theorem 2). The upper bound on the torus is deduced from it, so that the proof of Theorem 1 uses one cited upper bound only. That the torus bound also follows from Dabkowski–Kiselev–Silvestre–Vicol, Section 3, is said in Section 1.3 but not used.
2. Lemma 2.1 (formula for Λ and the logarithmic bound) is stated for both domains, because Section 5 needs it on ℝ².
3. Theorem 3(a) gives no value of the threshold (version 1.1: 0.1122…). Theorem 3(b) gives G > 1 but not the exact derivative of the norm; on the plane it follows from Theorem 2 instead of a cut-off.

## What a referee should check first
1. Lemma 3.4: the covering space, the points z_m, and the separation argument on one half of the segment L.
2. Lemma 3.3 and (3.8), with the order of the constants: C₁ does not depend on ρ; then ρ, μ, c₂, T₁ are fixed in this order.
3. Lemma 2.2 and its use in Section 3.6 with K = T, δ = T^{-10}, κ = c₂/(T² log T).
4. Section 4: the bounds (4.1), uniform in the amplitude σ; condition (4.5) for the symbol of the velocity; the error F.
5. Section 5 completely (new text): Lemma 5.1 (ii), and the signs in the proof of Theorem 3(b).
6. Section 1.3: the reading of Guo–Luo, (3.27), (3.28), (4.12) with β = 1, q = ∞ (no rate in terms of ‖θ₀‖_∞), and of Jeong–Kim, Remark 4.3.

## Literature
Opened and compared: Miao–Xue (arXiv v6), Dabkowski–Kiselev–Silvestre–Vicol, Drivas–Elgindi–Jeong (arXiv v3), Guo–Luo (arXiv v2), Jeong–Kim, Choi, Constantin–Vicol, Kiselev–Nazarov, He–Kiselev, Kiselev–Nazarov–Volberg, Silvestre. Journal data of all journal references compared with Crossref. A new search on 22 December 2026 found no lower bound for G.

*Drivas–Elgindi–Jeong.* Their correction says that Theorems 1.1 and 2.5 are false as stated (with a counterexample). About Theorem 2.2 it says only that they do not know whether it is true as precisely stated. The paper says exactly this (Section 1.3); none of the three theorems is used. The proof of Theorem 1 does not depend on any result of that paper; the mechanism is credited to it.

## Build
pdfTeX, three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no warnings, no undefined references, no overfull or underfull boxes. PDF author "Curated by Paata Ivanisvili", creator and producer empty. Only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Not changed here (for the recorder, after the audits)
The sheet N165 (its last paragraph names version 1.1 of this paper, and it lists the results of Theorem 3 with the explicit constants) and the row of this paper in `REPORT.md` (15 pages).
