Curated by Paata Ivanisvili

# STATUS: paper/centres-circumcentre-high-dimensions

**Status: DRAFT, paper audit pending**

"The centroids, the Steiner point and the circumcentre of a convex body in high dimensions". Version 0.2, 30 December 2026, 08:06 PT. Problem N121, dimensions d ≥ 3.

| | |
|---|---|
| Pages | 16 |
| `main.tex` | md5 `40d86333bbaf6ce66f8358b6258b800a` |
| `main.pdf` | md5 `3165105e213d550409a946e8043edc97` |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes above 5 pt |

It is a separate paper, because `paper/centres-higher-dimensions` (72 pages) and `paper/centres-two-distances` (16 pages) are final and the new results stand on their own. Theorem 5 (Section 6) was added in version 0.2 as a new section and not as a paper of its own, because it is short and the entry g, o, diameter stays open.

## Results and sources

| Result | Source of the proof in the paper (md5) | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Theorem 1 (b, o; mean width; d ≥ 8) | constructor, text A9, Section 9 (48054fffaff5c2bbb653c78f2adf1c61), with own program | VALID | PROVED, level 1, for all d ≥ 8: d ≥ 12 and d = 10, 11 in his earlier reports; d = 8, 9 in Sections 2 and 3 of `blind_reconstruction_A9.md` (another proof, with computations in interval arithmetic) |
| Theorem 2 (second term of β_d) | text BO2 (9a4303f6282060001a975897736a12bc), Theorem 6, combined with the blind reader's estimate for large values of u | VALID | PROVED, level 1 (another proof) |
| Theorem 3 (s, o) | blind reader of A9, Section 1; it gives an explicit size of the cap | VALID (for the constructor's proof) | PROVED, level 1 (this proof) |
| Theorem 4 (thin cones) | blind reader of T67, Section 4 (two polygons) | VALID WITH FIXES (for the constructor's proof; one missing step, supplied) | PROVED, level 1 |
| Theorem 5 (g, o; diameter; orthogonal component) | (a), (b): constructor, text DO, Part 1 (b80cf7a92a68a500dd57653ad87c1edf); lower bound in (c): blind reader; h_{1,d} = c_d/2: elementary proof of the auditor (Section 4 of his report), read line by line by the integrator only | VALID | PROVED, level 1 |

All texts and reports: `targets/centres-all-dimensions/` (A9 = `constructor_A.md`, Sections 8 and 9; T67 = Sections 6 and 7) and `targets/centres-boundary-circumcentre/` (BO2 = `constructor_A2.md`), `targets/centres-diameter-circumcentre/` (DO = `constructor_A.md`).

Quoted: `paper/centres-higher-dimensions` 1.0 (Theorems 1, 3, 4, 6; Lemmas 6.4, 6.5, 6.6, 6.9, 6.10, 6.11, 9.1; Sections 6.8, 6.11, 6.12; Table 2), `paper/centres-two-distances` 1.0 (Theorem 2, Lemma 3.1, Section 4.1), `paper/centres-of-convex-bodies` 2 (Theorems 2, 4, 6, 7; Section 6.1; Remark 9.4), and Eggleston's theorem and the case d = 3 (folder `targets/centroid-circumcentre-diameter`) for remarks only.

## What differs from the sources

1. *Theorem 1.* The estimate μ ≤ γ_d M is taken from the isoperimetric inequality and Urysohn's inequality (the source uses Alexandrov–Fenchel). The divergence inequality is quoted for all convex bodies, so that no approximation is needed. For t = 0 only A is used (audit, G4), V_κ is written as a product (G5). The computation is done by a new program of the integrator with outward rounding (`code/four_variables.cpp`; 81 593 and 42 782 boxes, none open). With the programs of the constructor and of the auditor there are three.
2. *Theorem 2.* No Brunn–Minkowski inequality and no mollification: large values of u = ½(1−|x|²) are treated with the field min(u,a)x, and the divergence inequality is used for Lipschitz weights; the nearest-point map is differentiable almost everywhere after a small translation.
3. *Theorem 4.* Only a rearrangement.
4. *Theorem 5.* The sheet's result |g−o| < c_d R is not used; so the proof does not depend on a computation.

## Points for the auditor

1. Section 2.1: the choice of p̄ and the sign of ⟨p̄, v⟩; (2.3).
2. Proposition 2.2: the concavity argument (extreme points of {C ≥ 0, tr C = const}), the weights λ_j(1−κτ_j) and λ_j(1+τ_j/t), Jensen's inequality for the bound D.
3. Section 2.3: the reduction to d = 8 (derivative of N_d² in d). The program against the formulas; the slice t = 0.
4. Lemma 2.4 for t ≥ 0.9875: the numbers are close (0.058√ε ≥ ε/2 for ε ≤ 0.0125).
5. Section 2.5: [High, Lemma 6.11] is used for a body that begins at the height H; the numbers for d = 8 and their monotonicity.
6. Section 3: Lemma 3.1 (second differences in c); the order of the choices ε, κ, d, w; (3.5).
7. Section 4: Lemma 4.1 (one change of sign; the case ρ(ψ₀) = 0). Section 5: the limits of g and b of K_ε.
8. Section 6: the product measure on A_G and the case k = 1; the diameter of K_ε; the proof of h_{1,d} = c_d/2 (it has had only one reader besides its author).
9. Quotations and theorem numbers.

## Checks made by the integrator

Proposition 2.2 on 400 random contact sets in dimensions 2, 3, 4, 8 (no violation within 4 standard errors). All numbers of Section 2.5 for d = 8 to 13. `code/polygons.py`: ALL TRUE. The proofs of all sections were read again line by line after the text was complete. The blind reader's programs for d = 8, 9 (another proof of Theorem 1) were run again with the same results.
