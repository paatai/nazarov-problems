Curated by Paata Ivanisvili

# STATUS: paper/heat-smoothing-gauss-space

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"The heat smoothing conjecture in Gauss space for exponents at least two". Version 1.0, 30 December 2026, 10:13 PT. Problem N213 (stays PARTIAL: the problem is about the cube). Target `targets/heat-smoothing-7W`.

| | |
|---|---|
| Pages | 14, 29 references, `amsart` |
| `main.tex` | md5 `554533c892461f87650271c66da840b7` |
| `main.pdf` | md5 `a3d1b8804eed1ee2e2207c8d4c2494f5` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` | md5 `54144a41ce4fce63bff10db8ab7fe549` (programs in `code_audit1/`) |
| `AUDIT_paper_2.md` | md5 `f1befff8d10ce779a6f3cf6de2b280e0` |

Both auditors derived all proofs again and found no gap: fatal 0, major 0. The merger is the writer of the paper. Changes: `REVISIONS.md`.

## Results
1. Theorem 1.1. Gauss space, all n, all p ≥ 2, values in a Hilbert space: ‖e^{−tN}f‖_p ≤ e^{−2dt/p}‖f‖_p if f has no Hermite terms of degree less than d. The constant 2/p is best possible for all d together, already for n = 1.
2. Theorem 1.2. Torus and ℝⁿ, frequencies |ξ|² ≥ d: rate d/(p−1), best possible for all n and d together.
3. Corollary 1.3. Dual form for 1 < q ≤ 2 (distance to polynomials of low degree), a second order Jackson inequality; with known theorems a dimension-free Jackson inequality with the gradient for 1 < q ≤ 2, which is false for q > 2.
4. Theorem 1.4. The logarithm of a dual norm of entire functions is convex; for r > 2 this is false in some dimension.
With Heilman and Ivanisvili (p < 2) this answers Problems 2.3 and 2.4 of the AIM list "Analysis on the hypercube with applications to quantum computing" (Gauss space, all 1 < p < ∞).

**What stays open:** the conjecture on the cube for every p > 2. Nothing is claimed there.

## Who read what
All proofs of version 0.9 were read and derived again by both auditors. The new Section 7.1 and the text of Remark 8.1 on the central limit theorem were read by both auditors before they went in (Section 7.1: proof by the blind reader of claim W2). Claims: `targets/heat-smoothing-7W/AUDIT.md` (hostile audits, three blind reconstructions).
Read by the merger only: the sentence after Theorem 1.1 on the constant in (b); in Remark 8.1 the paragraph "In the other direction" (statement without details; its proof is in `audit_hostile_W2.md`, Section 3.5).

## Sources not opened by anybody in this project
Hörmander, Meyer, Weissler, Danchin, Planchon (abstract and review only), Lieb, Hu (heading and first lines of Section 7.1 only), van Eijndhoven–Meyers (review only). For these the statements were taken from reviews or from papers that quote them.

**Not applied (optional):** audit 1, no. 1 and 2 (sharpness of the constants in ‖Nf‖_p ≥ (2d/p)‖f‖_p and in (1.2)): they need the old Lemma 7.1, which is no longer in the paper.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.
