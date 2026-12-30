Curated by Paata Ivanisvili

# STATUS — paper/random-spectra-zygmund

Status: DRAFT, paper audit pending. (Target checks passed: hostile audits of both routes VALID; two blind reconstructions of all claims B1–B5, one at level 1 (complete at 19:00 PT) and one at level 2: PROVED.)

Version 2.0, 29 December 2026, 18:50 PT. "Polynomials with random sparse spectrum on sets of positive measure". 34 pages, 22 references, `amsart`. Problem N233 (Nazarov's unsolved problem 5); target `targets/random-spectra-compactness`.

| File | md5 |
|---|---|
| `main.tex` | `e164e54be48f4cc250afd6f5dd9c2c49` |
| `main.pdf` | `77ee829ea914422deaa98c9308db5488` (contains a time stamp, changes with every build) |

Sources:

| File | md5 |
|---|---|
| `targets/random-spectra-compactness/constructor_B.md` | `19ccf68e5eef034b6e4e0ae1ddd6804d` |
| `targets/random-spectra-compactness/constructor_A.md` | `1fc4070de930daa402249d265071c1e5` |
| hostile audit of route B (`n233_audit_hostile_B.md`) | `fc343798aa555e6d842dadebf59ce3e2` |
| hostile audit of route A (`n233_audit_hostile_A.md`) | `a8973d526d192d492ce55e5e529eec77` |
| blind reconstruction, level 2 (`n233_blind_reconstruction_B.md`) | `d7aecd3f3a477b8f6cfb1f5db7a3710b` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes; auxiliary files removed.

## Content

- **Theorem 1.1:** for 0 < p < 1 and α ≥ 1 there is C = C(p,α) such that for every n, with probability at least 1 − n^{−α}, ∫_E|f|² ≥ F(μ(E))∫|f|² for all f with spectrum in A_n and all measurable E of positive measure, F(x) = exp(−exp(exp(Cx^{−C}))). **Corollary 1.2:** answer to Nazarov's question (yes).
- Theorem 1.3 (dimension bound), Theorem 1.4 (fixed weights of low complexity), Theorem 1.5 (weak form of Bourgain's theorem with q = 2+2(1−p)/(31−p), short proof), Theorem 1.6 (sets of a fixed measure, better constant), Theorem 1.7 (all functions with small Fourier coefficients), Proposition 1.8 (necessary decay), Proposition 7.1 (for every finite A ⊂ ℤ a dimension bound implies the inequality).
- Sections 2–7 and 9 are a complete proof of Theorem 1.1 that does not quote other results. Section 8 (Theorem 1.6) uses Corollary 3.5′ of Nazarov's memoir of 1993. Section 10 (Theorem 1.7) is route A.

## How often the statements were checked

"H" = hostile audit of the target (text of the constructors), "R" = blind reader B (level 2; own proofs), "W" = the writer of the paper (line by line, also against the sources). No paper auditor has seen the text. A second blind reader (level 1: only the statements B1–B5) proved the qualitative part of Theorem 1.1, Corollary 1.2 and Theorems 1.3, 1.4 and 1.5 as well (`targets/random-spectra-compactness/blind_reconstruction_1.md`, 19:00 PT); this report was not used for the paper.

| Statement in the paper | Proof in the paper | Checked by |
|---|---|---|
| Theorem 1.1, qualitative part (some F > 0, probability → 1), Corollary 1.2 | Sections 2–7, 9 | H (both routes), R, W |
| Theorem 1.1, explicit F for all measures at once, probability 1 − n^{−α} for every n | form of F: also counted by auditor B (3.4 of his report); all measures at once: point 5 of audit B, 3.6 of audit A; details (Sections 6.7, 7.1, Lemma 2.3): writer | W |
| Lemma 2.1 | from the reconstruction | R, W |
| Lemma 2.2 (Turán; elementary proof) | writer; a similar proof is in audit B, 3.5. The statement is known (Nazarov 1993) | W |
| Lemma 2.3 (interpolation) | writer; well known | W |
| Lemmas 2.4, 2.5 | route B | H, W; statements also R |
| Lemmas 3.1, 3.2, 3.3 | reconstruction (3.3 combines two of its lemmas) | R, W |
| Lemma 4.2, Lemma 4.3, Proposition 4.1 | reconstruction | R, W; the statements with other proofs: H; dependence on α: W |
| Proposition 5.1, Corollary 5.2, Theorem 1.4 | route B | H, W; statements also R |
| Lemma 6.1 | reconstruction | R, W; the statement with another proof: H |
| Lemmas 6.2, 6.3, 6.4, Theorem 1.3 (first part) | route B | H, W; statements also R |
| Theorem 1.3, bounds for M, ε, n_0 (Section 6.7) | writer; rough count also in audit B, 3.4 | W |
| Remark 6.5 | point 6 of audit B | H, W |
| Proposition 7.1 | reconstruction, step (a) shortened by the writer | R, W; with a Λ(q) hypothesis also proved in audit B (Lemma F) |
| Theorem 1.6, Proposition 8.2 | Nazarov's proof of 1993 with (G); compare `paper/zygmund-union`, Proposition 3.4 | W |
| Lemma 9.1 | reconstruction | R, W; with the exponent 1/13: H |
| Theorem 1.5 (Section 9.3) | reconstruction, neighbouring scales simplified by the writer | R, W; with q = 2+(1−p)/156: H |
| Theorem 1.7, Section 10 | route A | H, W; **no blind reconstruction**; probability n^{−α}: 3.6 of audit A, W |
| Section 10.1 | Theorem 3 of A with the splitting of B | H (for A), W |
| Proposition 1.8, Section 11.1 | `paper/random-sparse-zygmund`, Theorem 1.4 | two paper audits there; the last paragraph of 11.1: W |

## Points that a paper auditor should attack first

1. Lemma 4.3: the set S is replaced by a random part S_0. The variance (4.5) uses only that b does not belong to H and that S ⊂ A. The set D_0 depends only on S_0, on the rounded coefficients on S_0 and on σ, σ′. The numbers ε and c_1 do not depend on M.
2. Lemma 3.3 and its two applications (Section 4.3, Cases 2 and 3; Section 9.3): the size of the fixed families.
3. Lemma 6.1: the set Z disappears when the last term is integrated over 𝕋. Section 6.2: the order of the parameters (M after H and θ). Section 6.7: the size of the constants, in particular that log n_0 is at most exp(Cm^{−C}).
4. Proposition 7.1: the choice of the level λ_i, the estimate of (Z−y)∖Z, and (7.1).
5. Section 7.1: all measures at once; the set 𝒥 has at most log n elements; the case n < n_0(2^{−j}).
6. Lemma 9.1: T, θ and ι are chosen such that Tθ²ι³ is a constant; the reduction to rounded coefficients.
7. Section 8: quotation of Nazarov's corollary, and the use of (G) for the sets G_t.
8. Sections 10.7 and 10.8: the functions X_j and Y″ are determined by the codes.
9. The literature in Sections 1.2, 1.6 and 9.1. Not opened in the original: Zygmund 1948, Miheev 1975, Fournier 1987, Hare 1988, Kleitman–Winston 1982, Balogh–Morris–Samotij 2015, Saxton–Thomason 2015, Christ–Kiselev 2001, Talagrand 2006 (bibliographic data checked in Crossref or Numdam; content quoted from memory of standard facts, from the audits or from other papers).
