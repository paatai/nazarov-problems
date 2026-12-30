Curated by Paata Ivanisvili

# STATUS: paper/sparse-information-loss-multilinear

Status: DRAFT, paper audit pending

Version 1.0 (draft), 29 December 2026, 18:28 PT. "Multilinear sparse operators and multilinear Riesz transforms on a weighted space". 28 pages, 21 references, `amsart`.

- **Problem:** N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14), partial: the case m ≥ 2, all functions carry the same weight.
- **Target:** `targets/sparse-information-loss-5/` (record: `AUDIT.md` there).
- **Why a new paper:** the results stand on their own, and the complete proofs need about 23 pages. The two older papers on N028 (`paper/sparse-information-loss`, `paper/sparse-loss-one-weight`) treat m = 1; they are final and were not changed.

## Files

| file | md5 |
|---|---|
| `main.tex` | 55b6d389a9a1c0b09b2bf111725dbe59 |
| `main.pdf` | 5f24f8fae30d4eb336b593f36882bc87 (changes with every build) |

Build: pdfTeX, three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No proof uses a computation. (Exact checks of the exponents and a numerical check of the weights in Section 7, evidence only: `targets/sparse-information-loss-5/code_integrator/`.)

## Sources

| file in `targets/sparse-information-loss-5/` | md5 |
|---|---|
| `constructor_A.md` (audited text) | 8bf0e039801f336754077cead527b6a8 |
| `audit_hostile_A.md` | bd38e01e3fa5c4b05c7d6af9202eb411 |
| `blind_reconstruction_A.md` (final version, 16:53 PT) | c139ea7a4c7c4ad454117146a6d98906 |
| `blind_statements_A.md` | 7866bbb4bc4a528dc5cfde777f0cf2c4 |

Not used: `constructor_A2.md`, `constructor_B.md` (work in progress, not checked).

## Statements, sources of the proofs, checks

C = constructor, H = hostile audit, B = blind reconstruction (level 1, own complete proofs), I = integrator (writer of the paper, third reader). "Claim" is the numbering of `blind_statements_A.md`.

| paper | claim | proof in the paper | read by |
|---|---|---|---|
| Theorem 1(a) | 1 | B, Part II, simplified (one argument for all p in the case of the non-slab cubes) | statement: C, H, B; this text: I |
| **Theorem 1(b), with log(e+N)** | 3 (there with log²) | B, II.4 | **B and I only** (with the square of the logarithm: C, H, B) |
| Theorem 1(c) | 2 | from Theorem 3(a), (b) | C, H, B, I |
| Theorem 2(a), first inequality | 4(a) | C, Lemma 5, with B, Lemma 2 and (4.8), (4.9): new combination | statement: C, H, B; this text: I |
| **Theorem 2(a), second inequality for p > 2, without a logarithm** | 4(b) (there with a logarithm) | the same; B, end of IV.3 | **B and I only** (with the logarithm, and p = 2: C, H, B) |
| Theorem 2(b), first inequality | 4(a) | C, Lemma 5 and Proposition 4(b), with B | statement: C, H, B; this text: I |
| **Theorem 2(b), second inequality** (power of the norm, p < 2) | not in the claims; remark at the end of Section 4 of C | short proof by I: the two bounds in (5.2) | C (remark), H (read as part of the text), I |
| **Theorem 2(c), first inequality, with (log)^{−1/(mp+s)}** | 4(c) (there with (log)^{−1}) | C, Section 7, with a finer count of the nodes (Lemma 8.1) | **B (own proof) and I only** |
| Theorem 2(c), second and third inequality | 4(c), 4(d) | C, Section 7 | C, H, B, I |
| **Theorem 2(c), fourth inequality** (1 + 1/(2m)) | not in the claims; one line in 7.8 of C | the same | C, H (as part of the text), I |
| **Theorem 3(a)** (one common zero (u,…,u), exponent 1/(mp+p−1)) | not in the claims in this form | B, Part III, type P | known from part 4 of the target (`targets/sparse-information-loss-4`, Theorem 3(b), audited there); this proof: B and I |
| Theorem 3(b) | 5(a) | B, Part III, type D | C (other weight), H, B, I |
| Theorem 3(c), (d) | 5(b), 5(c) | C, Section 7 | C, H, B, I |
| Corollary 4 | "Consequences" | Section 8.5 | C, H, B, I |

So the following statements have been read by two people only: the first power of the logarithm in Theorem 1(b); the missing logarithm in Theorem 2(a) for p > 2; the power of the logarithm in the first inequality of Theorem 2(c). The second inequality in Theorem 2(b) and the fourth one in Theorem 2(c) were not among the claims given to the blind reader.

## Points that a paper auditor should attack first

1. **Section 5 is a new combination** of the two sources (cubes that split, from C; levels, dual sum and Carleson condition for w, from B). Only the writer has read it in this form. Critical: Lemma 5.2 with a general function h; Proposition 5.3 (the averages ⟨σ⟩_T grow geometrically on the cubes with the same k(T)); Proposition 5.4, Step 1 (p' ≤ 2) and Step 3 (Jensen, p ≥ 2).
2. Lemma 2.1(b): the same signs on two inputs; the sign of the kernel of R_1^{(1)} − R_1^{(2)} does not depend on x; the terms are nonnegative for all x, also far from the cube.
3. Lemma 3.1: the two families of stopping cubes; the sums over the classes of ⟨σ⟩_R converge in both cases (r > m).
4. Lemma 4.1 and Proposition 4.2: F_P lies in P_* ∩ E_P; the powers of N.
5. Proposition 6.1, Step 3: the left-right argument (6.9); the constants C_2(λ), ε_0(λ) and that (6.8) does not depend on λ; F_T may lie outside Q, see (6.12); m ≥ 2 in the choice of b_T.
6. Proposition 6.1, Step 4: the trivial bound κ_a ≤ C2^{a/(r−1)} is enough for all p (B distinguishes p ≥ 2 and p < 2).
7. Absorption of X in Section 6: X < ∞; the order of the constants C_1, C_3, C_4, λ_a.
8. Section 7: (7.7) for the two cases; the scales ρ ≤ c_3|x|, where (7.6) is used; all powers of k.
9. Section 8: the profile of the peaks (exponent n+1 and δ^{−1} ≈ χ^{r'}, resp. J^{p/2}; C uses n+1/2) and the peak nodes; Lemma 8.1, where the factor t_ν replaces JL nodes by J; (8.10).
10. Section 8.3, main terms: (8.13) holds for w and not only for ω. Section 8.4, main terms: the product U_1⋯U_m does not occur.
11. The comparison with the literature in Section 1.4 (statements and numbers were compared with the arXiv versions or the open full texts, see `AUDIT.md` of the target).
