Curated by Paata Ivanisvili

# STATUS: paper/pv-cauchy-level-domains (problem N054)

Status: DRAFT, paper audit pending.

"A geometric criterion for positive measures with vanishing Cauchy transform". **Version 1**, 30 December 2026, 00:16 PT, 15 pages, amsart, 17 references. Target: `targets/cauchy-transform-zero-2`.

| file | md5 |
|---|---|
| main.tex | 577053215132a268a13d4be5e21b6be4 |
| main.pdf | ff195395b4b4ca4c108bf6e65ea89534 (contains a time stamp) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.

## Sources

| source | md5 |
|---|---|
| A: constructor_A.md | 56fc418c564079e1e1d01a991c4b4d99 |
| A': supplement_A.md | 3c7af2d31d1f04a2cdef376eb8999cb4 |
| H: hostile audit, n054_2_audit_hostile.md (VALID WITH FIXES) | aabc99dfc6d933b299f07c1ecb67d349 |
| B: blind reconstruction, n054_2_blind_reconstruction.md (all claims PROVED) | 6183125cd2c587c8f479ef8ab3860594 |

I = integrator, the author of this text, a third reader.

## What is proved, and whose proof is printed

| statement | printed proof | checked by |
|---|---|---|
| Theorem 1.3(a), "balanced ⇒ C(ν)=0", pointwise ν-a.e. (Section 5, Lemmas 2.2–2.5) | A, with Issue 1 of H built in; written for the set of the balanced points only | A's statement: H, B (B with a different proof, also pointwise), I |
| Theorem 1.3(a), "C(ν)=0 ⇒ balanced", strips (Section 4) | B, Section 3.1 (no covering lemma is needed) | H (A's proof), B, I |
| Theorem 1.3(b), Lemma 3.1 | A, with Issue 5 of H | H, B, I |
| Theorem 1.2 | from Theorem 1.3 | H, B, I |
| Theorem 1.4 (constant 8) | B, Section 5 (equilibrium measure in place of A's covering lemma) | H (A's proof, own numerical test), B, I |
| Corollary 1.5 | B, Section 8 | H, B, I |
| Theorem 1.6 (masses) | B, Section 6(a) (finite systems, lower bound for the gaps) | H (A's proof), B, I |
| Theorem 1.7 (completion) | A | H (own numerical example), B (own variant), I |
| Theorem 1.8 (line) | A and B combined; the balance at an atom is A's | H, B, I |
| Remark 8.2 (divergent field at an atom) | H, Issue 9 | H (numerically and by hand), I |

## Deviations from the audited text

1. **Theorem 1.3(a) is stated pointwise**: at ν-almost every point x without mass, C(ν)(x)=0 if and only if ν is balanced at x. A states it for almost all points together. B proves the pointwise form. A's proof gives it, too: one replaces the set of all points without mass by the set 𝓑 of the balanced points; the density theorem is used only at points of 𝓑. I checked this line by line. No other reader has read A's proof in this form.
   **The same care is needed for three more proofs.** For Theorem 1.3(a), "C(ν)=0 ⇒ balanced" (Section 4), Theorem 1.4 (Section 6.1) and Theorem 1.6 (Section 7.1) the paper prints the proofs of B. H checked A's different proofs of these statements. So the printed proofs have been read by their author and by me only. Corollary 1.5 uses facts from the printed proof of Theorem 1.4.
2. Level domains are bounded (Lemma 2.2(a); from B). A proves only that they are not ℂ.
3. Lemma 2.3: 𝓑 is a Borel set.
4. A's Lemma 8 (covering lemma) is not used any more.
5. **Theorem 8 and Corollary 9 of supplement_A2.md (approximation of positive solutions with atoms) are not in the paper.** Their proof depends on the approximation theorem for measures without atoms, which is in `targets/pv-cauchy-measures-3` and in no paper, and they have the hostile audit only.
6. "Examples of infinite discrete measures …" is quoted from [MPV] (Issue credit 2 of H); Haegi, Ogawa, Bandle–Flucher and Stieltjes are cited (Issue 7).

7. Section 1.6 was rewritten on 30 December 2026 after the vote on the status of N054 (2 to 1 for "partial"; `catalog/recheck/panel_N054_A2.md`, `_B2.md`, `_C2.md`). It now says that (S) is close to the equation when ν is a density on a rectifiable set. The displayed limit there follows from the computation in Section 4; it was written by me on a remark of readers B and C and is not in A, B or H. New reference: [MM], for the existence of the principal value (abstract and introduction read).

## Points that a paper auditor should attack first

1. Section 5, the order of the choices: ε, F₀ ⊃ F₁ ⊃ F₂ ⊃ F₃, K (Lemma 5.3 for F₀), 3K, η, r₀.
2. Lemma 5.4: c > 0 if S′ ≠ {0} (this is Issue 1 of H); the limit of r_kC_{r_k}ν(x_k) in case (C).
3. Lemma 5.5: r_k* > 0; the number K′; the use of Lemma 5.4 at the new points x_k′ ∈ F₁.
4. Lemma 2.5, Step 2: the reconstruction of u from its level domains near one boundary point.
5. Section 4: ν − σ is singular with respect to σ; density theorems from Mattila's book.
6. Theorem 1.4: the exceptional set T, and D_t ⊂ B(0,2ϱ).
7. Theorem 1.7: a_k is real and positive for the final parameters; the arcs γ_k are simple.
8. Theorem 2.1 is quoted (two companion papers, both final; for positive measures part (a) is Tolsa's).
9. Quoted from books: Hörmander, Theorem 4.1.9(b), Ransford, Theorem 5.3.2(a), Mattila, Theorem 6.9. The numbers and the statements were confirmed with texts that quote them (web search, 29 December 2026); only for Mattila the page itself was seen. Haegi (Numdam), Ogawa (repository), [JN], [MPV], [S], [Z] were opened.

## Not in this paper

Complex measures: `paper/pv-cauchy-complex-atoms` (target `cauchy-transform-zero-3`), cited in Section 1.6 as [A].
