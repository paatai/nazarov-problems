Curated by Paata Ivanisvili

# STATUS: paper/pv-cauchy-arcs (problem N054)

Status: DRAFT, paper audit pending.

"Positive measures on finite unions of arcs with vanishing Cauchy transform". **Version 1**, 30 December 2026, 02:41 PT, 20 pages, amsart, 23 references. Target: `targets/cauchy-transform-zero-4`.

| file | md5 |
|---|---|
| main.tex | 686b5fb0dac4b7ab88ca74353dcc474b |
| main.pdf | 46827bd3994302dad3eab1a7e96be43f (contains a time stamp) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes.

**Only results with both checks are in this version** (hostile audit and blind reconstruction), with the exceptions that the table below names. The supplement of the constructor (all positive solutions on finite unions of disjoint real-analytic arcs by decorated plane trees; an example of two arcs) has the hostile audit only; its blind reconstruction is running. A version of this paper with the supplement (Sections 8 and 9, 26 pages, the same numbers 1.1 to 1.10) is ready in `work/paper_with_supplement/` of the integration folder.

## Sources

| source | md5 |
|---|---|
| A: constructor.md | 4c0c32cb6c5018e3ad6bfb941d04e545 |
| H1: audit_hostile_1.md (Sections 1 to 4 and 6; VALID WITH FIXES F1 to F4) | abac14289bf1c52ba9f5c0a5ad5e055c |
| H2: audit_hostile_2.md (Sections 5 to 7: VALID WITH FIXES F3) | 9da4f02bc379c3cb7537b37e296186a0 |
| B1: blind_reconstruction_1.md (Theorems 1, 2, 4, Proposition 3) | d5f5b754f50e5fcc3054ca0674d6a46f |
| B2: blind_reconstruction_2.md (Theorems 6, 7, Corollary 8) | 058611d86219dc1a92dffd279e5dbada |

I = integrator, the author of this text, a third reader. "Theorem n of A" is the numbering of the constructor; 1.n is the numbering of the paper.

## What is proved, whose proof is printed, and who has read the printed proof

| paper | in A | printed proof | read by |
|---|---|---|---|
| Lemma 2.1 (root) | Lemma 1 | B1 (product over the edges) | B1 (author), I; H1 checked A's proof and has the same idea in 8.1 |
| Lemma 2.2 (class of functions) | Lemma 2 | A, with C1 and C9 of H1 | H1, I |
| Theorem 1.1 | Theorem 1 | A; the principal value at every point of E∖P from B1 | H1 (A's proof), B1 (own proof), I |
| Theorem 1.2(a), (b), (c), (f) | Theorem 2(a), (b), (c), (g) | A = B1 | H1, B1, I |
| Theorem 1.2(d), (e); Proposition 3.3 | Theorem 2(d), (f); Proposition 3 | B1 | B1 (author), I; H1 checked A's proofs |
| **Theorem 1.3** | Theorem 2(e) | **B1 (field of the rational functions that are real on E, Lüroth)** | **B1 (author) and I only.** H2 checked A's different proof (by the comb) with fix F3 |
| Theorem 1.5(a), (c), (d), count in (e) | Theorem 4(a), (c), (d), (e) | A, with C4 of H1 | H1, I; B1 has own proofs |
| **Theorem 1.5(b)** (every solution with these properties) | Theorem 4(b) | A with **F1 of H1** | text of F1: H1 (author) and I only; B1 has a different proof |
| **Theorem 1.5(e), last sentence** (E determines T) | Theorem 4(e) | **F2 of H1** | H1 (author) and I only |
| Theorem 1.6 | Theorem 6(c) | A, first step as in B2 | H1, H2 (A's proof), B2, I |
| Theorem 1.7, Lemmas 7.1 to 7.5 | Theorem 7, Lemmas 7.1 to 7.4 | A with F4 to F6 of H2 | H2, I; B2 has a different proof |
| Corollary 1.8 | Corollary 8 | A | H2, B2 (own proof), I |
| Corollary 1.9 (one arc) | Theorem 7 for n = 1; proof inside Corollary 11 | A, details by I | H2 (A's sketch), I; own proof in `targets/pv-cauchy-measures-4/second_reader_supplement_A.md`, Part B |
| **Proposition 1.10** | Proposition 9 | A | **H2 and I only** (it was not among the statements for the blind readers) |

## Deviations from the audited text

1. Theorem 1.3 has a proof without the comb. The steps of A's proof that Theorem 1.7 also needs (the two sides of a line in D, the types of the crossings, the polynomial, the line p(E)) are written out in Lemma 7.3(b) and in Section 7.5 for the general case. H2 checked them in A's Sections 5 and 7; the text is mine.
2. Theorem 1.5(b) states the uniqueness for all solutions with the listed properties (F1 of H1).
3. Theorem 6(a), (b) of A (approximation) is not a theorem here. It is part (B), (C)(c) of the sheet in other words. Section 1.5 quotes it, and nothing depends on it.
4. The existence of positive solutions on circles, which makes the second half of Theorem 1.6 non-empty, is quoted from the sheet, part (E)(b). It is in no paper.

## Points that a paper auditor should attack first

1. Section 4, Steps 1, 3 and 4 (Möbius map with M(x) = conj x, orders at infinity, the count of ramification).
2. Lemma 2.2(iv): the curve L_s and the error O(tλ_t). Lemma 2.2(ii): approximation by C¹ densities.
3. Section 5.1, the angles at the vertices; Section 5.4, Step 2 (i) to (iv).
4. Section 5.5, the last paragraph (F2).
5. Lemma 7.2(b): the claim on bounded components and the count.
6. Lemma 7.5(b): the constant in U′+iV′ = 𝓡+const, Cases 1 and 2.
7. Section 7.5, Step 2 (symbols (v,±), one-sided slits, gaps) and Step 4.
8. References: Theorem 5.1 of [MFR], Theorem 3 and Remark 2 of [OP], Section 2 of [CER] and the abstract of [Sa] were read. [Ali], [Mu], [Ta], [Str], [So] were not opened by me; the data are from the registry and, for [Mu] and [Ste], from library catalogues. The classical formula is in the chapter "Inversion Formulae for Arcs" of [Mu] (table of contents seen); Section I.7.3 with Corollary 2 of [Ste] was read in the preview of the publisher.
