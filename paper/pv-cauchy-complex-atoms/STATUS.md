Curated by Paata Ivanisvili

# STATUS: paper/pv-cauchy-complex-atoms (problem N054)

Status: DRAFT, paper audit pending.

"Complex measures with vanishing Cauchy transform: a criterion, and the atoms of the solutions". **Version 1**, 30 December 2026, 00:01 PT, 9 pages, amsart, 15 references. Target: `targets/cauchy-transform-zero-3`.

| file | md5 |
|---|---|
| main.tex | 998249a16a89df4c82a6355d0af124db |
| main.pdf | 9f4e476c030e61388a425fd8b7dbd48a (contains a time stamp) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.

## Sources

| source | md5 |
|---|---|
| A: constructor_A.md with errata_A.md | 9e79c1aa2faeb55956be047d0c26e6de |
| H: hostile audit (all claims VALID) | 2a9a4d62fe68929205238bb734e2f67c |
| B: blind reconstruction (Theorems 1 to 5 PROVED, level 1) | 2fef49f5aae2d4f1aae96630d4188141 |

I = integrator, the author of this text, a third reader.

## What is proved, and whose proof is printed

| statement | printed proof | checked by |
|---|---|---|
| Theorem 1.1 (criterion), Remark 1.2 | B, Steps 1 to 4; in Step 3 the function a(r) is A's; the remark is A's | H (A's proof), B, I |
| Theorem 1.1(c) (pointwise form, density) | from the same proof; item 6 of H | H, B, I |
| Remark 2.2 (rectifiability without the companion papers) | H, Section 2 | H, I |
| Theorem 1.3(a) (infinite families) | B (atoms placed one after the other) | B (author; simulation), I. **A's proof is different and was checked by H; B's proof was read by B and I only** |
| Theorem 1.3(b), existence | O'Neil; compactness as in A and B | H, B, I |
| Theorem 1.3(c), four masses | B (with 1/z_i) | H (A's proof), B, I |
| Theorem 1.4 (prescribed masses on a set) | B (product of functions Φ_j, Tychonoff) | B (author; numerical test), I. **A's proof is different and was checked by H; B's proof was read by B and I only** |
| Corollary 1.5 | A, B | H, B, I |

## Deviations from the audited text

1. **Theorem 2 of the target (approximation by elementary solutions with exactly the same large atoms) is not in the paper.** Its proof depends on the approximation theorem of `targets/pv-cauchy-measures-3`, which is in no paper. It is on the sheet, (I)(b).
2. The paper prints proofs of the blind reader at four places. H checked A's proofs of the same statements, so the printed text has been read by its author B and by me only:
   - Theorem 1.1(c), the main step of the criterion: the plan is the same as in A's proof (bounded density, limits on a line, the line passes through 0, mean value). The choice of the radii in Step 1 and the second half of Step 3 (the radii ϱ_k) are B's. The function a(r) in Step 3 is A's.
   - Theorem 1.3(a): a different proof (atoms placed one after the other).
   - Theorem 1.3(c): B's computation with u_i = 1/z_i.
   - Theorem 1.4 with Lemmas 4.1 and 4.2: a different proof.
   They were taken because they are shorter and need less from the literature. The auditors of the paper should read them with special care.
3. A solution may be 0 in this paper, so Corollary 1.5 has the wording that the blind reader asks for.
4. O'Neil's Theorem 8.1.1 is quoted for real masses, as he means it.

## Points that a paper auditor should attack first

1. Section 2.3, Step 1 (the largest radius with T_r ≥ A), Step 2 (the gradient of s has a constant direction), Step 3 (the radii ϱ_k).
2. Lemma 2.1: the constants c_k(R′).
3. Section 3.1: the bound (3.1), and Case 1: which atoms belong to C_rν(w_i) for d_{k+1} ≤ r < d_k.
4. Section 3.3: the equations with u_i = 1/z_i.
5. Lemma 4.1(a): Calderón's theorem for small constants, exponential integrability; (b): the limit n → ∞.
6. Lemma 4.2: the estimates (i) to (iii); the order of the choices z_j, r_j, G_j, U_j, τ_j, s_j, A_j.
7. Section 4.4: the bounds on A_j do not depend on N; F = 𝒞ν off the closed null set.
8. Theorem 1.6 is quoted from two companion papers (both final). [ON] was opened by the constructor and by the hostile auditor, not by me. [SW] and [Ca] were not opened; the bibliographic data are from Crossref.
