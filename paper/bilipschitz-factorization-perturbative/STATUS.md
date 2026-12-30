Curated by Paata Ivanisvili

# STATUS: paper/bilipschitz-factorization-perturbative

Status: DRAFT, paper audit pending.

Version 1.0, 29 December 2026, 21:02 PT. "A C¹ version of the factorization of Nazarov, Polterovich and Sodin". 22 pages, 18 references, `amsart`. Problem N082. Targets `targets/bilipschitz-factorization-literal` (Theorem 1.1) and `targets/bilipschitz-factorization-3` (Sections 4–8, second approach).

| File | md5 |
|---|---|
| `main.tex` | `692be9ccacfb47deea024ff8b0448ee1` |
| `main.pdf` | contains a time stamp, changes with every build |
| `code/check_identities.py` | symbolic check of (2.2), (2.9), (7.2) and of the Beltrami equation in 2.7; no proof depends on it |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes; auxiliary files removed.

## Contents
- Theorem 1.1: the printed question of N082, answer yes: h ∈ C^{1,1/8} up to the circle, ‖Dh−I‖, ‖φ−1‖ ≤ C‖q‖ in C^{1/8}(closed disc), φ = 1 on the nodal set and on the circle. Corollary 1.2: the area bound named in the source.
- Section 3: idea of the two older proofs (constructor C, constructor A). No proof is given there and nothing depends on it.
- Sections 4–8: φ a positive *solution*. Theorem 4.1 (φ before F, each one-sided bound; contains (A1) of the sheet; Corollary 5.8 contains (A2)), Theorem 4.2 (constants ≥ 1+c‖q‖log(1/‖q‖)), Theorem 4.3 (scale-invariant smallness), Theorem 4.4 (category), Theorem 4.5 (large potentials), Theorem 4.6 (the map of the source). A form of (A4) is in the remark at the end of Section 7. (A3) is contained in Theorem 4.2 up to the domain of F.

## Sources and who has read what
"R_C", "R_B" = blind readers (level 1, own proofs); "H_B" = hostile auditor of constructor B; "W" = writer of this paper. **W and H_B are the same reader**, so W is no independent check of Sections 4–8.

| Statement | Source of the proof in the paper | Read by |
|---|---|---|
| Theorem 1.1 (Section 2) | blind_reconstruction_C.md, merged with W's own write-up (made before the final text of R_C was available) | R_C (author), W. **The merged text: W only** |
| Corollary 1.2 | source and constructor C | W, H_C (similar remark) |
| Theorem 4.1, 5.1 | structures and flux: constructor B; angle lemma, limit on one disc, solutions by a fixed point: R_B | each part by W; B also by H_B. **The combination: W only** |
| Theorem 4.2 | constructor B with repair F2 | H_B, W; R_B has an own proof |
| Theorem 4.3 | energy lemma: constructor B; coordinate log(1/z): R_B | H_B, W; R_B has an own proof |
| Theorem 4.4 | constructor B and R_B | H_B, W |
| Theorem 4.5 (K-quasiconformal h) | audit_hostile_B.md, R1 | **W only** (the bi-Lipschitz case: constructor B, H_B, R_B) |
| Theorem 4.6 | R_B, Section 8 | R_B (author), W; constructor B has another proof (H_B) |

Source files (md5): `constructor_C.md` 05614838e77654568dbcdf8fa2b387fe, `audit_hostile_C.md` 6d1e2eaade752605499e8a2efd4709fd, `blind_reconstruction_C.md` 014c8a1084a23d0cc2b2c680c48dd62a, `constructor_A.md` c640e3510b34bd661dafa307a6670bd7, `audit_hostile_A.md` 53784141b08ebf461e7f0867f4ceef3f, `constructor_B.md` f74e9f42703eea57b74aa80660562a7d, `audit_hostile_B.md` 5455a258fd8cbbdbd785638c82b5d135, `blind_reconstruction_B.md` fb11720ad9e388cf9ffcf954e33ebbe2.

## What a paper auditor should attack
1. Section 2, order of the constants C_1 → δ_1 → ε_0; (2.10), (2.11); Lemma 2.6 (gluing across the nodal set, the set Z); Lemma 2.7, the case β(z) = 0 ≠ β(z').
2. Lemma 2.8: the extension by reflection and the comparison with the principal solution. The blind text has another proof (Schauder estimates for the Riemann map).
3. Lemma 5.4 (angle at the boundary), stated for a strip and with A = A(K,η) only: the kernel convergence and the exclusion of the second case of Herglotz' theorem.
4. Lemma 5.5 (cut-offs χ_i in the frequency variable; fixed point in L^∞) and the claim on the quadrilaterals after it.
5. Lemma 5.6 and Proposition 5.7: n_0 does not depend on h; the choice of the gaps before n; the flux inequality (5.10) for s = −1.
6. Lemma 7.1(ii), Lemma 7.2(i), (iv); Lemma 7.4 is stated for both types of maps, so repair F2 is built in; Section 7.5: which constants depend on q_0 only.
7. Theorem 4.5: no second reader so far. Theorem 4.6: convergence of the coefficients near the points p only.
8. Remark 6.1 (positive solutions without bounds) is only indicated, and the text says so.
9. Bibliographic data and the comparison with [NPS], [CZZ25], [AM94]; novelty searches of 29 December 2026 were not exhaustive.
