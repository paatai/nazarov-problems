Curated by Paata Ivanisvili

# STATUS — paper/leja-doubling

Status: draft 1, before the paper audits.

- Title: *Lebesgue constants of Leja points on polygons and on sets with doubling equilibrium measure*. Problem N162 (after V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607, Section 2). 11 pages, 13 references. 22 December 2026, 12:57 PT.
- Target: `targets/leja-complex-5` (`AUDIT.md`: verified, N162 stays partial). Sheet N162, result (d).
- Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

| File | md5 |
|---|---|
| `main.tex` | 71ffccf8c36d7555330ab99835e408f7 |
| `main.pdf` (11 pages) | eff21d5eae3b5e55ac7078136f9a85b1 (changes with every build) |

| Source | md5 |
|---|---|
| `constructor_A.md` | 52440833d151eb5c0a5154232dd70a56 |
| `audit_hostile_A.md` | 86a8d4635c401212c5228bc0730e070d |
| `blind_reconstruction_A.md` | 8f1184347c2ad219b904adcf7c668b16 |
| `AUDIT.md` | dbc7054da79a56906402501c719904b6 |
| `constructor_A2.md` (note on the limits, not audited) | 486e7a77cf032bec9cbe2c82ac5a2916 |
| sheet N162, `problem.tex` | e27a39574b9f2f2012e0f81ebd813f31 |

## Statements, proofs and checks
| Statement | Proof in the paper | Checks so far |
|---|---|---|
| Theorem 1 (lower bounds for abs(w_n) and abs(w_n'), Λ_n ≤ exp(C(log n)^q), local law) | the proof of the blind reconstruction, which is shorter than the constructor's; it is also the proof on the sheet | hostile audit and blind reconstruction of the target |
| Corollary 2 (Jordan polygons) | reflection principle, as in both reports | same |
| Remark 7.3 (the letter T is not covered) | short computation | on the sheet; hostile audit, A3 |
| **Proposition 6.2** (any starting point) | new short proof by the writer | **not on the sheet.** The hostile audit has another proof (A1), which nobody else has checked |
| **Remark 7.1** (polygonal arcs, bent segments) | as in the hostile audit, A2(ii) | **not on the sheet**; proved by the auditor, read by the writer |
| **Remark 7.2** (quasicircles) | citation of Jerison–Kenig, and a short passage from arcs to discs by the writer | **not on the sheet**; the hostile audit has another proof (A2(i)) |
| **Proposition 8.1** (Key Lemma at a vertex; "Remark V" of `constructor_A2.md`) | three lines | **one author, no check so far** |
| Section 8.1, second paragraph | heuristic, marked as such in the text | one author |

The four statements in bold are not used in the proofs of Theorem 1 and Corollary 2. If one of them is removed, only the sentences that announce or discuss it have to go (Section 1.2, Section 8.2). **The paper auditors are asked to check them line by line.**

## Deviations from the sources
- The theorem has the form exp(C(log n)^q) with two constants, for n ≥ 2, where q depends only on c_0 and B (by-product in `AUDIT.md`). So the correction E0 (n ≥ 3) is not needed.
- Proposition 6.1 is stated for nodes anywhere in K and for points z_0 at distance at most 5δ from Γ (sources: nodes on Γ, |z_0 − x_l| = 3δ). The proof is the same. Only the last step of the proof of Theorem 1 uses that the nodes lie on Γ, and this makes Proposition 6.2 short.
- Fixes of the hostile audit. E0: see the first point. E1 and E4 concern passages of the constructor's proof that are not used here. E2 and E3 are in Section 7.1: the reflection principle in place of the Schwarz–Christoffel formula, and r_1 so small, depending on Γ, that only the two sides at the vertex matter.
- Section 8.1 corrects a sentence of `constructor_A2.md`. The note says that the method stops at exp(C log² n) "even with an ideal local law". This is meant only if the term −G_j(∞) in (3.3) is dropped, and the paper says so.

## Not in the paper
- Averages of the norms of the fundamental polynomials: they are a result of `targets/leja-complex-3` and are already in `paper/leja-plane`, Theorem 4. Section 1.3 quotes them.
- The result for smooth outer boundaries (sheet, item (b)); there is no paper on it, and the text does not mention it.
- Finite unions of disjoint quasicircles and arcs (hostile audit, A2(iii)); Lemma S and the statement (P) of `constructor_A2.md`.
- Numerical values.

## What a referee should check first
1. Lemma 3.1: the same Brownian path for all W_j, and the lower bound for the fall of the Robin constant.
2. Lemma 4.1: the cancellation of the terms with pole ∞ and with g, and that all values of the deficit are taken at distance ≥ δ from the nodes.
3. Lemma 5.1: the constant p_0 depends only on c_0 and B; the nearest y_i is treated separately.
4. Proposition 6.1: Q, r_k, R_k, the near nodes in the three cases, and that Lemma 5.1 applies for all ρ in (r_k, d].
5. Proposition 6.2 and Remarks 7.1, 7.2.

## References
Opened or checked for this draft: Crossref data of [1]–[3], [8], [12], [13]. The numbers of theorems in [2], [3], [10], [11] are those of the sheet and of `paper/leja-plane` (audited there). Not opened in the original: [8] and [4]. For [8], Theorem 2.7, the statement was checked in H. Aikawa, K. Hirata, Ann. Inst. Fourier 58 (2008), p. 431; for [4], Theorem VII.3.5, in lecture notes that follow the book.
