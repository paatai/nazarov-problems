Curated by Paata Ivanisvili

# STATUS: `paper/abn-short-intervals/` (problem N131, third paper)

Status: DRAFT, paper audit pending

**Version 1.0**, 30 December 2026, 01:37 PT. "Short intervals and optimal shapes in the Amrein–Berthier–Nazarov uncertainty inequality". 13 pages, 15 references, `amsart`. Target: `targets/abn-exponent-3/`.

| File | md5 |
|---|---|
| `main.tex` | 7e258a00d847257efed752cfeba6f0ad |
| `main.pdf` (contains a time stamp) | b68bde8b40e38c32c0ccabcdbfc98c18 |
| `code/pw_test.py` (evidence only), output in `pw_test_output.txt` | eb78445c139118807abe9a6d26d58dc5 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes.

## Sources

`constructor_A.md` (204960d71172b278ae9ba6470fc83860), hostile audit `audit_hostile_A.md` (72ec480a690de908eee15eebd196f6a6: valid, fixes I1–I9), blind reconstruction `blind_reconstruction_A.md` (81e0d8fd3e4d0be334f9a753488cf526: all claims proved at level 1). Lemma 2.2 is from the sheet N131. Which proof comes from where: table in `targets/abn-exponent-3/AUDIT.md`.

## What is new (as far as we can tell)

Theorem 1.1 (exponent π for every measurable E if Σ is one interval, or two intervals of equal length, plus q short intervals at arbitrary positions), Theorem 1.2 (removal of short intervals from an arbitrary set), Theorem 1.3 (optimal shapes exist; uniform bounds for boundedly many components), Theorem 1.4 (weights), Theorem 1.5 with E an interval (pointwise bound), Corollary 1.7 (what a pointwise bound for two finite unions would give). Not proved: κ* = π; Section 1.3 names the two missing steps.

## Points that a paper auditor should attack

1. Section 6: Lemma 6.1 (constants simplified against the audited text), Proposition 6.3 (assembled by the integrator from two checked proofs; no second reader): order of the parameters h, s, ρ_2, σ; the use of Theorem 1.2 and Corollary 3.1 in Step 3; groups and clusters in Step 4.
2. Lemma 5.1(b) (uniform convergence of u_{E_h}, end points of E) and formula (5.1).
3. Corollary 5.2: the constant in Theorem 1.5(b) must depend on Σ only through |Σ|.
4. Theorem 1.2: the constants (3.1), the choice of h in Step 4, inequality (3.8). Printed after the blind reconstruction; one further reader so far (the integrator).
5. The general remark in italics after the proof of Theorem 1.1.
6. Credits in Section 1.4 and Remark 4.3; quotation of `abn-two-intervals` in (2.2). Theorem 3.3 of [CMS] and Theorem 2 of [Kov] were read in the arXiv versions; Theorem 3.6.9 of [Ran] was seen only in three papers that quote it; the numbers for [N93] are those of the sheet.
