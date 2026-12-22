Curated by Paata Ivanisvili

# STATUS — paper/central-section-perimeters, version 2

**Status: draft 1, before the paper audits.** (22 December 2026, 08:51 PT)

Version 2 is `main_v2.tex`, `main_v2.pdf`, this file and `code_v2/`. Until the merge the files `main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`, `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code/`, `code_audit1/`, `code_audit2/` belong to version 1.1 (final, but its open question near the ball is now answered). A copy of version 1.1 (`main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`, `code/`) is in `version_1_1/`; its two paper audits stay in this folder.

- **Title** (unchanged, because other texts cite the paper by its title): *Perimeters of central sections near the ball: local uniqueness, bodies of revolution, and non-convex examples*. 24 pages, `amsart`. A title that also names the new global result would be "Perimeters of central sections: local uniqueness, polars of zonoids, bodies of revolution, and non-convex examples".
- **Problems:** N114 (existence form of Gardner's Problem 7.6; stays partial) and N115 (uniqueness form; answered negatively in `paper/section-perimeters-nonuniqueness`).
- **Targets:** `targets/central-section-perimeters-3` (parts 1, 2, 3; verified) and `targets/central-section-perimeters` (version 1).

| File | md5 |
|---|---|
| `main_v2.tex` | `7ba1fb86f93c93a7946286742697f746` |
| `main_v2.pdf` (24 pages) | `e5d64bfedebc0bc171fbc8b9644bc472` |
| `version_1_1/main.tex` | `af30f4f61698a2f28c41a72aaec96215` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main_v2.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes.

## Results, and who has checked what before this draft

| Statement in the paper | Source | Checks |
|---|---|---|
| **Theorem 1** (near a ball, all n ≥ 3; sections of dimension i) | part 3: Theorem 7, Corollary 8 | hostile audit A3 (constructor's proof) and blind reconstruction A3 (own proof), both VALID. The paper has the proof of the blind reader; it was also read line by line by the author of the hostile audit |
| **Theorem 2** (two bodies, two-sided stability) | part 1: Theorem 2 in the stronger form of the blind reader | author: blind reader; second reader: author of the hostile audit; VALID |
| **Theorem 3** (polars of zonoids; neighbourhood), **(1.1)** = Proposition 9.6 | part 2: Theorems 4, 5, Proposition 6 | hostile audit A2 and blind reconstruction A2, both VALID. The paper has the proof of the blind reader |
| **Proposition 8.13** (the hypothesis on K₁ is needed) | part 1, remark | author: blind reader; second reader: author of the hostile audit |
| **Theorems A, B, B′, C, Corollaries A.1, A.2, B.1** | version 1.1 | both checks of the first target (Theorem B′, case (ii) of Theorem B and the zone-local forms: hostile audit only) and both paper audits of version 1 |
| **Remark 9.7** (room in inequality (1.1)) | new in this draft | the writer only; complete proof in the remark. The target has a computer-assisted variant with the constant 1/200 (one reader) |

The theorem numbers 1, 2, 3 are those of the sheet N114.

## Sources
`targets/central-section-perimeters-3/`: `constructor_A.md` 3b5b9991b2bfef90619ac99d6c858a21, `constructor_A2.md` 0700fc6b44fe0fea3b83e20836d9dfe1, `constructor_A3.md` 0f0f5eaab37f317e7d46c997faa4d016, `blind_reconstruction_A.md` f7e728df28882db8900fd0ca0b8b2a3d, `blind_reconstruction_A2.md` 3ea8c85ab437320169b375112de6e8a6, `blind_reconstruction_A3.md` 2d4b2211c3dca4fde170c564f0d89b58 (final version with the literature section: 473feff39cbbf9b3fff4b47ab2fbd00c), `audit_hostile_A.md` 543f95c0a554b6d9393b426c4ed73403, `audit_hostile_A2.md` ac5c40a8a4af4a7eb538a8042d477649, `audit_hostile_A3.md` a396639a219a67aba760001297dfbba5, `AUDIT.md` b9fb08777d1d99858320d9784d97160f.

## What is new in the text, compared with the sources (please check first)
1. **Lemma 8.5** (Laplacian of the quadratic term H): new short proof with the cosine transform, for Lipschitz f directly. The source decomposes a tensor field and approximates.
2. **Lemma 9.3**: proof by hand of the inequality in one variable; the blind reader used interval arithmetic, so the paper needs no computer.
3. **Section 7**: the approximation of K by smooth bodies is done with averages of the norm over rotations ((7.4)), instead of a general convergence theorem for gradients of convex functions. The multiplier λ_j in the proof of Lemma 7.9 is derived in the text.
4. **Lemma 8.7** is the Liouville step of the constructor (Alexandrov's theorem and superharmonic functions); the rest of Section 8 follows the blind reader. Step 1 of the source (half a derivative) is replaced by Lemma X and Lemma 3.7 (Corollary 3.8).
5. **Theorem A** has the constant 1/3 instead of 0.2743. The bounds 𝒦 ≤ 1.55 (Lemma 3.5), (4√3π)^{1/2} (Lemma 3.7) and δ = 0.2083 (Lemma 4.1) are proved by hand in a few lines. Version 1 used exact rational arithmetic for l ≤ 200.
6. **Corollary B.1(a)** is proved by the short argument that was Remark 5.10 in version 1; the former proof is now Remark 5.10.
7. **Remark 9.7** (see above) and open question (1), which uses it.
8. **Credit to Rusu** (Section 1.2 and after Theorem 1): Conjecture 2 of the thesis is the global form of Theorem 1; the thesis was opened (p. 3; class of origin-symmetric convex bodies, 2 ≤ k ≤ n−1).

## Numbering
Theorems A, B, B′, C and Corollaries A.1, A.2, B.1 keep their names. Sections 1–6 keep their numbers, and so do all numbered items of Sections 3 (up to 3.7), 5 and 6 (up to 6.3), and Lemma 4.1. Changes: old Lemma 2.6 → 2.5, old Proposition 8.3 → Remark 4.2. New: Theorems 1–3, Corollary 3.8, Sections 7–10.

Left out (they remain in `version_1_1/`): Lemma 2.5, the lower bound for 𝒦 and the sharp constant in Lemma 3.7, Remark 4.2 (margins), Corollary 4.3 (now a consequence of Theorem 1), Remarks 4.4, 6.4, 6.5, Section 7 (polytopes, numerical evidence), Section 8.1 (the missing lemma (ML), which follows from Theorem 1 and is not needed any more, and the inequality (ML-X), which is false for pairs that are both only Hausdorff-close to the ball), Section 9 (computations). All remarks on how the results were checked are gone from the text.

## What a referee should check first
1. Section 7: the one-sided bound (7.3), the representation (7.11) and the logarithm in Lemma 7.9, the divergence in the proof of Lemma 7.17, and the sum −1 + 1/(8n) + (n−1)/(2n) + 1/2 = −3/(8n) at the end.
2. Section 8: the limit equation in the proof of Proposition 8.8(b) (scaling of all terms), Lemma 8.7, the order of the constants in 8.6 (η → k(η), ε(η) → C₄ → ε₀).
3. Section 9: Lemma 9.1, property (P3), Lemma 9.3, the use of ν ≥ 0 in Lemma 9.8.
4. Section 4: the numbers 1.63, 4.66, 3.03.

## Checks made for this draft (evidence only, floating point; not used in the proofs)
`code_v2/check_identity_7_12.py`: identity (7.12) for n = 4, a body of revolution and non-constant section areas, 13 digits. `code_v2/check_formula_8_6.py`: formula (8.6) for a random even polynomial and harmonics of degree 2 to 8, 12 digits. `code_v2/check_lemma_9_4.py`: Lemma 9.4 for about 1100 random symmetric polygons (the largest quotient of the two sides, without the terms 2π, is 0.69).

## After the audits
Merge: `main_v2.tex` → `main.tex`. Then adapt: the line on the paper at the end of Section 3 of the sheets N114 and N115; the entry [P2] of `paper/section-perimeters-nonuniqueness/main.tex` could cite Theorems 1 and 2 of this paper (the numbers are the same as on the sheet).
