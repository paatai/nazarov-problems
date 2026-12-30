Curated by Paata Ivanisvili

# STATUS — paper/heat-smoothing-one-logarithm

Status: DRAFT, paper audit pending

- Version 1, 30 December 2026, 01:12 PT. Title: "Heat smoothing on the Hamming cube for exponents between two and four". 8 pages, 10 references, `amsart`.
- Problem N213 (heat smoothing conjecture of Mendel and Naor, exponents p > 2), partial. Target: `targets/heat-smoothing-7`.
- **The conjecture stays open for every p > 2.** For 2 ≤ p ≤ 4 the paper proves the rate c·d/log(ed) with an absolute constant (before: c_p·d/(log d)², Cortooms), for the heat semigroup, for the weak form and for the form E|f|^{p−2}fΔf, also with values in a Hilbert space and in Gauss space.
- **Places for a stronger theorem.** Three helpers work on the full rate c_p d for 2 < p < 4. The title fits both versions. If it is proved, the text changes at the comment lines "PLACE" in `main.tex` (after Theorem 1.1, in Section 1.4, after Remark 8.2), in the abstract and in Theorem 1.1.

| File | md5 |
|---|---|
| `main.tex` | 26d4e72d5eb3bd6fe191150226564202 |
| `main.pdf` (8 pages) | 2445d928b44bd4fcaaa3a6bfdc9e4dd5 |

Numerical test of the printed formulas (no proof value): `code/check_formulas.py`, output `code/check_formulas_output.txt`.

Build: three runs of `TZ=America/Los_Angeles nice -n 10 pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no overfull or underfull boxes. No program is needed for the proofs.

## Sources

| Short name | File | md5 |
|---|---|---|
| C | `targets/heat-smoothing-7/constructor_A.md` (audited text with dated notes) | b2bf1cf2ccb2adfe1698e4ca880d9e5f |
| H | `targets/heat-smoothing-7/audit_hostile_A.md` | 2c1fa7975548facf0862819b34194e55 |
| B | `targets/heat-smoothing-7/blind_reconstruction_A.md` | d8f5f39ec719f3aa4ad3b0d023d67b7c |

## Map: statements, sources, checks

| Paper | Source of the proof | Checked before |
|---|---|---|
| Theorem 1.1 (a), (b) | B, Section 3 (integration along T′ = L(T), T = s/2; time s = log(ed)/d) | C proves the same with other constants; both checked |
| Theorem 1.1 (c) | B, Section 4 (comparison of two Dirichlet forms at the time log(ed)/d, no case distinction) | both (H, issue 1: absolute constant; other proof) |
| Theorem 1.2 | B, Section 2 (one Cauchy–Schwarz step for F″F−(F′)²; no variances) | both; the sharper factor with T(t) is in B, remark 2 |
| Lemma 3.1 (four points) | B, Lemma 1 (= C, Lemma 3, in another form) | both |
| Lemma 3.2 (noise) | B, Lemma 2 (Taylor expansion); C and H prove it with projections | both |
| Lemma 6.1 (two points) | B, Lemma 4 | both (H checked other constants) |
| Theorem 1.3 (i), Hilbert space | B, Section 5; C, 4.8 with fix [N2] | both |
| Theorem 1.3 (ii), Gauss space, Theorem 1.1 | C, 4.8 (elementary symmetric polynomials, central limit theorem), written out here | H; not in B |
| Theorem 1.3 (ii), Gauss space, Theorem 1.2 | written for this paper (convexity in a new variable passes to the limit; H, issue 3 asked for a proof) | **new, not checked before** |
| Theorem 1.3, last sentence (all f in L^p of Gauss space) | written for this paper (density) | **new, not checked before** |

## New in this paper (not in the target)

1. The proof of Theorem 1.2 in Gauss space (Section 7.2) and the density argument for all of L^p(γ_m; H).
2. The explanation of the method in Section 1.3: log‖P_t f‖_p^p cannot be convex in t for p > 2, because of Theorem 5 of Cortooms.
3. Remark 8.2 (Theorem 1.2 is sharp up to its factor, by Walsh functions).

## Points that a paper auditor should attack

1. Section 4: the coefficients in F″−4E Y² (terms with α², α, 1), and the sign in the last step, where (4.5) is used.
2. Lemma 3.1: the expansion of R_jk and the sum over the four points of a face.
3. Section 5: the choice L(T) = log(e/T), the times τ and τ+T, and the constant 27.
4. Section 6: the constants 3/4, 2, 8/3 and 1/75, and p = 2.
5. Section 7.2: the uniformity of the central limit theorem in s, the extension of (7.1) to functions on the set of values of S, and the passage of the convexity to the limit.
6. The comparison with Cortooms in Section 1.1 (version 2 of the preprint). His Theorem 5 is a bound for the form E|f|^{p−2}fΔf, A_p(d) ≤ 2/p+O(√(log(d+1)/d)); it bounds every rate in (1.1) with the constant 1 in front.

## Literature opened for this draft

Mendel–Naor (arXiv:1207.4705; Lemma 5.4, Remark 5.5), Cortooms (version 2, 17 December 2026), Heilman–Ivanisvili (arXiv:2612.36345), Poon (bibliographic data and abstract). Not opened: Meyer 1984 (cited through Mendel–Naor), Eskenazis–Ivanisvili and Ivanisvili–Nazarov (data from the sheet N213). Search on 30 December 2026: no better rate for p > 2 found.
