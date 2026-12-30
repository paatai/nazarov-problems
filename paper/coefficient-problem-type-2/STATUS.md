Curated by Paata Ivanisvili

# STATUS: "The coefficient problem for Banach spaces whose dual has type 2", draft 1

**Status: DRAFT, paper audit pending**

Version 1.0, 30 December 2026, 11:23 PT. Problems N141 and N142; both stay open, and the paper says so.

| | |
|---|---|
| Pages | 10, `amsart`, 16 references |
| `main.tex` | md5 `5a83b8d0b8708a9cc6ef71195bc308c5` |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes |
| Target | `targets/dual-type-2/` |
| Sources | `constructor_A.md` (audited md5 e2b7a8e85b697c944818a349c427f1d8), `audit_hostile.md` (c7dd6bb88218c1e854705ef4f1e923ca), `blind_reconstruction_1.md` (400dcd11f57e0e3d7736529358acf2b2) |

**Why a new paper.** All papers on N141 and N142 are final. The new result is one theorem with a short complete proof, and it needs only definitions from the older papers.

## Statements, sources of the proofs, checks before the paper audits

| Paper | Text | Proof printed in the paper | Read by |
|---|---|---|---|
| Lemma 2.1 | Lemma 1 | blind reconstruction, Section 2, written with random signs first | integrator |
| Proposition 3.1 | Theorem 3 | blind reconstruction, Section 1, for all J and all Z at once; Cauchy-Schwarz in the last step (factor 2) | integrator |
| Proposition 4.1, finite systems | Theorem 1(a) | blind reconstruction, Section 1 (Bang's argument) | integrator |
| **Proposition 4.1, infinite systems** | stronger than Theorem 1(b): only Z has type 2 | **integrator** (blocks and signs as in the two reports; new: one element of X for every choice of signs in a block) | **nobody else** |
| Theorem 1, Section 5.2 | Theorem 1; complex scalars: hostile report, issue 4 | as described | integrator |
| Corollary 2 | recommended in the hostile report | integrator | nobody else |
| Theorem 3(a), Section 6.1 | hostile report, Point 3 and the remark for the constructor | integrator | nobody else |
| Corollary 4 | Corollary 4 | blind reconstruction, Section 4 | integrator |
| Proposition 5 | Section 3.5, Remark 4, in the form of the hostile report, issue 5, for ellipsoids | integrator, from the hostile report | nobody else in this form |
| Theorem 6 | Theorem 5 | blind reconstruction, Section 5; in (b) the constant 2/Gamma | integrator |
| Remark 1.1 | hostile report, issue 3 | integrator (Rosenthal's lemma in place of convex combinations) | nobody else in this form |
| Remark 6.1 | Theorems 2 and 3 | Ball's Theorem 8 was read in the source; the change of the normalization is from the hostile report | integrator |
| Remark 6.2 | - | integrator | nobody else |

Theorem 1 (for X* of type 2), Corollary 4, Theorem 6 and Lemma 2.1 have a second proof in `constructor_A.md`, which was checked by the hostile auditor.

## Points that a paper auditor should attack

1. **Proposition 4.1, infinite systems**: the order of the choices (r, D, m_k, n_k, then f_sigma); that E_i(s) depends only on earlier blocks; the second sum in the estimate of Q(s) - Q(s'); that the bound D does not depend on n_k; the limit.
2. Proposition 3.1: compactness and the minimax theorem for infinite J; the functional phi; that equal tensors give equal Gaussian distributions; the use of type 2 only for the u_l.
3. Lemma 2.1: the contraction argument without absolute values, and the numbers at the end.
4. Section 5.2 and 5.3 for complex scalars: which real space Z is used, and the map R - iR(i .).
5. Proposition 5: the mean over the translations, and the claim after the proof.
6. Theorem 6(b): the boundary case |t_j| = 1.
7. Section 1.3: the comparison with the known classes, Remark 1.1, and what is claimed to be new.

## Programs

`code/check_paper.py` with output: constants, the choice of signs with errors in a later block, Theorem 6 on random maps. Not used in the proofs.

**References.** Compared with Crossref: [Ball], [Bang], [DU], [Ja], [Kw], [LT], [Pi] (first page), [Ro], [STV], [Sz]. Opened by the integrator: Ball's paper (arXiv version; Theorems 1, 2, 8 and Section 3) and [STV, Theorem 7] (author's version). Not opened: [dLKK] and [Na] (data as in the earlier papers), [MO] (as on the sheet N141), and the books and papers behind Dunford's theorem, Rosenthal's lemma, Pisier's theorem on type and K-convexity, and Kwapien's theorem.
