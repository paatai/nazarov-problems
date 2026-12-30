Curated by Paata Ivanisvili

# STATUS: paper/zygmund-union-transfer

**Status: DRAFT, paper audit pending**

"Zygmund's inequality for unions of spectra: uniform families and a transfer principle". Version 1.0, 30 December 2026, 01:44 PT. Problem N132 (stays PARTIAL). Target `targets/union-two-spectra-5`.

| | |
|---|---|
| Pages | 15, 13 references, `amsart` |
| `main.tex` | md5 `7677f061cb5e843ad86e1790b678326b` |
| `main.pdf` | md5 `dec27ef2543b0a1f7f9b65c74729e740` (contains a time stamp, changes with every build) |

**General pairs: the question stays open for mu(E) <= 1/2,** already for two sets with R <= 1. Every theorem of the paper has a hypothesis on the pairs of points whose difference has many representations.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no undefined references, no overfull boxes.

## Sources
| File (`targets/union-two-spectra-5/`) | md5 |
|---|---|
| `constructor_A.md`, text above the line of the notes | `b7371d49a6213db07afc14e167d4fbfe` |
| `audit_hostile_A.md`, report without the correction at its end (VALID, 5 small points) | `3e16f72aaf346f8225dfc549e5619904` |
| `blind_statements_A.md` (S1-S12) | `12635f403ec440cb19b85d0d4ad78c7c` |
| `blind_reconstruction_A.md` (level 1, S1-S12 proved) | `67fa3f56022ffb1eb85aa1c016b48a3c` |
| fifth paper (final, version 1.1), quoted: `paper/zygmund-union-popular-differences/main.tex` | `a980ac1cc70b4841787798204651f980` |

Changes after the first delivery (01:40 PT, `main.tex` md5 `58c88ee29d2f956713502eabb62ae190`): only the items (iii), (v), (vi) in Section 1.3 (sequences whose terms divide the next ones; nonempty sets; consecutive blocks), after the corrections in version 1.1 of the fifth paper. All numbers quoted from the fifth paper were compared with version 1.1.

Names (paper = text = blind statement): Theorem 1.2 = Theorem 13 = S12; Corollary 1.3 = Theorem 9, Corollary 10 = S9, S10; Corollary 1.4 = Corollaries 3, 5 = S3, S5; Theorem 1.5 = Theorem 1 = S1; Corollary 1.6 = Corollary 2 = S2; Theorem 1.7 = Theorem 7 = S7; Corollary 1.8 = Corollaries 8, 4 (S8, S4 for (c), (d)); Corollary 1.9 = Corollaries 6, 11, 14 (S6 for one part); Proposition 5.1 = Proposition 12 = S11.

## What is new against the five earlier papers
1. The notion of a uniform family as hypothesis: known results are transferred to larger classes (Theorems 1.2, 1.5, 1.7).
2. Theorem 1.2 for J >= 3 spectra, and for popular differences in a uniform family. For J = 2 and special pairs only, the result is in the fifth paper (`paper/zygmund-union-popular-differences`, Corollary 1.3), in a stronger one-sided form. The paper says this in Section 1.3.
3. Theorem 1.5: no condition on R for the single sets.
4. Proposition 5.1: the density of a small orthonormal family is not close to a polynomial with few frequencies.
5. Lemma 2.1 without a hypothesis for sets of measure close to 1 (against Lemma 2.2 of the fourth paper).
6. Section 8: what is not contained (8.1); popular differences with R <= 3 that form grids of maximal energy (8.2); three spectra (8.3).

## How often the statements were checked
"T" = text, "H" = hostile audit, "B" = blind reader (level 1, own proofs), "I" = integrator, writer of version 1.0. **H and I are the same reader.** T, B and H are different.

| Statement | Proof in the paper | Checked by |
|---|---|---|
| Lemma 2.1 | T (Step 1), fourth paper and T (Step 2) | H; B has another proof |
| Lemmas 2.2, 3.1 | T | H |
| Theorem 1.5, Corollaries 1.4(b), 1.6 | T | H, B |
| Theorem 1.7 | T | H, B |
| Proposition 5.1 | T | H, B (with another eta_0) |
| Lemma 6.1 | T (part of the proof of Theorem 9), stated separately by I | H, B (other proof) |
| Theorem 1.2, also for J = 2 | T | H, B |
| Corollaries 1.3, 1.4(a) | T | H, B |
| Corollary 1.8(a), (b) | T; known before with other proofs | H |
| Corollary 1.8(c) | T, constant 2n by I | H, B |
| Corollary 1.8(d) | T for sums of four numbers; common hypothesis (1.4): I | H, B for sums of four; for growth factors >= 3: H, and known before |
| Corollary 1.9 | T | H; B for R(K_T) -> infinity |
| Remark 2.3 | T | H |
| **Proposition 8.1** | I | **I only** (the example is in the hostile report, Section 5) |
| **Proposition 8.2, Lemma 8.3** | I; Lemma 8.3 after Roth, Raviv, Tamo | **I only**; finite tests for q = 3, 4, 5 (`code_audit_A/baer_grid.py`, `baer_integers_check.py`) |
| **Section 8.3** | I | **I only** |
| comparison in Section 1.3 | I | I only; the quoted theorems were compared with the sources |

## Points to attack (for the paper auditors)
1. Lemma 2.1, Step 1: choice of the translations, orthonormalization, no hypothesis on R.
2. Section 3.2: order j = J, ..., 1; 0 in Gamma_j; dependence of s_* on c_M(m/2) only.
3. Proposition 5.1: eta_0 must not depend on L or R; degree of psi; removed points; components with at most J points.
4. Lemma 6.1: assignment by Hall's theorem; Bonferroni; the 2J classes; ordered and unordered pairs.
5. Section 6.2: order of the choice eps_1, q, N, eps; S_3 may depend on everything, only its size matters; measure of B'.
6. Section 6.3: (b) only for (1,2); passage from H back to the density.
7. Section 8.1(a): decompositions other than Lambda_1, Lambda_2; both signs of k.
8. Section 8.2: Step 1 (four eigenvectors), Step 4 (duality), Step 5 (integers modulo N).
9. Section 1.3: the sentences on what the fifth paper contains and on what is not known.
