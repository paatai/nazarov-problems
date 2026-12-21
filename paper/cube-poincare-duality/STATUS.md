Curated by Paata Ivanisvili

# STATUS: paper/cube-poincare-duality

**Status: draft 1, before the paper audits.** The paper cannot become final before the blind reconstruction of
`targets/cube-poincare-duality/` has passed. The writer did not open any `blind_*` file, `code_blind_A/` or `AUDIT.md`.

- Title: *The sharp L^p Poincaré inequality on the Hamming cube for 4/3 ≤ p ≤ 2*. Problems N207 and N205.
- Written 21 December 2026 (PT). 17 pages, 19 references.

| file | md5 |
|---|---|
| `main.tex` | `8d922ee8f3515b0ea9e0be4a94f80827` |
| `main.pdf` | `9096d7c6cd1c7b9ccceb8ea0c613abab` |

Build: pdfTeX 1.40.25 (TeX Live 2023), three runs of `TZ=America/Los_Angeles pdflatex` in a folder under `/tmp`; only `main.pdf` was copied back.
0 errors, 0 warnings, no undefined references, no overfull or underfull boxes. The PDF contains a time stamp, so its md5 changes with every build.
Nothing was committed; no git write command was run.

## Sources (read only)

| file | md5 |
|---|---|
| `targets/ROLES.md` | `7b20597746d6e3b58cd6d8d06b7ad008` |
| `targets/cube-poincare-duality/constructor_A.md` (main source, "C" below) | `11c33c8732dd24d3b0c6e5860403ca6a` |
| `targets/cube-poincare-duality/audit_hostile_A.md` ("H" below) | `6e93869d2fa3a5a2004dc88405dc2180` |
| `targets/cube-poincare-duality/code_audit_A/constructor_A_fixes.diff` (F1–F6) | `8d4ff0c16b7a926a5bf040513364721a` |
| `targets/cube-poincare-duality/code_A/verify_quartic_certificate.py` | `e68075974298e8bebe8441b406042bd3` |
| `targets/cube-poincare-duality/code_A/verify_symbolic.py` | `12150e78538fe95bac0e4e20a953b3f4` |
| `targets/cube-poincare-duality/code_audit_A/certificate_independent.py` | `d3236107bae38e25bfa8b11affc39a28` |
| `paper/poincare-cube-lp/main.tex` (companion paper, "P" below) | `84c5f4da5ee824143f629105b27450b4` |

Also read: the sheets of N207 and N205, `n207_sheet.diff`, `n205_sheet.diff`, and the stored outputs of the scripts.

## Map: numbered statements of the paper and their sources

"new" means: not in the sources in this form; a paper auditor has to check it from scratch.

| paper | source | remarks |
|---|---|---|
| Theorem 1 | C, Theorem B (§2, proof §5) | H: VALID |
| Corollary 1.1, and the answers to (Q1), (Q2) after it | C, Corollary C (§2, §5), ledger D, §6 | H: VALID. (Q1), (Q2) are the questions of P, §1.1. Answer to P, Problem 1.10: H, §7 item 1 |
| Theorem 2 | C, Theorem A (§2, proof §4) | H: VALID |
| Theorem 3 | C, Theorem Q (§2, proof §3) | H: VALID WITH FIXES (F1), F1 applied |
| Theorem 4 | C, Theorem H (§8) | H: VALID |
| Corollary 1.2 | C, §6 "Gaussian corollary", with F3 and F4 | H: VALID WITH FIXES, both applied |
| Proposition 1.3(a) | C, ledger E' and §6; P, Theorem C(a) | H: VALID given P, Theorem C(a) |
| **Proposition 1.3(b)** and (7.1) | H, §7 item 3 | **added after the audit; needs its own check** (complete proof in §7.2) |
| Lemma 2.1 | C, (2.1) | stated for Hilbert-valued functions, as used in C, §8 |
| (3.1)–(3.4) | C, (3.1)–(3.2) | |
| Table 1, (V1)–(V3), the ten matrices, (3.5) | C, §3.2 | matrices compared by a script with the printed program and by H with C |
| Lemma 3.1, Table 2 | C, §3.2 (pivots) | the integer leading minors are new (exact computation) |
| Lemma 3.2 | C, proof of Lemma 3.1(a), where the fact is used without proof | the short proof is new |
| Lemma 3.3 | C, Lemma 3.1, with F1 | Step 1 is written out in more detail |
| (3.9)–(3.11), proof of Theorem 3 | C, (3.4) and §3.3 | (3.11) is the monotonicity argument of C in integrated form |
| Remark 3.4 | (a) H, §4 item 1; (d) C, §9 item 3 | (b) a test for n = 1 and (c) an illustration are new; both checked in exact arithmetic |
| Lemma 4.1 | C, Lemma 4.1 | stated for (L², L^{q₁}), q₁ > 2, instead of q₁ = 4; see C, §9 item 2, and H, §3 ("Section 9") |
| Lemma 7.1 | C, Lemma 8.2(b), first part | separated, because Section 7 also uses it |
| Remark 7.2 | H, §7 item 3 (statement only) | the proof of the comparison with s_{p'}^p is new: **needs its own check** |
| Lemma 8.1 | C, Lemma 8.1 | |
| Lemma 8.2 | C, Lemma 8.2 | uses Lemma 7.1 |
| Lemma 8.3 | C, Lemma 8.3 | other notation (f_z, b_0) |
| Lemma 8.4 | C, Lemma 8.4 | |
| Remark 8.5 | H, §7 item 2 | |
| Section 6.2 | F3, F5; P, Corollary H | |
| Section 6.3 | C, §6 "Why the ceiling…"; P, Proposition E | one added sentence: the sharp constant for the martingale field is 1/s_q (INV18, §1) |
| Section 9.1 | C, §9 item 1 | recomputed exactly |
| Section 9.2, Problem 9.2 | C, §9 item 2; H, §3 ("Section 9") | numerical evidence is marked as such |
| Problem 9.1 | C, §6 | |
| Problem 9.3 | C, §9 item 4; H, §7 item 2 | |
| Appendix A | new | compact version of the computation of `verify_quartic_certificate.py` |

## Fixes of the audit

F1 applied (Lemma 3.3, Step 1). F2 applied (§1.2, §9.3: p = 1 is claimed in unrefereed preprints; no "first exact values" claim). F3 applied (§6.2). F4 applied
with a full density proof (§6.1, Step 2). F5 applied (§1.5, §6.2). F6 applied (§1.5). F7 concerns the sheets only.

## Deviations from the sources

1. Theorems B, A, Q, H of C are Theorems 1, 2, 3, 4 of the paper.
2. Notation: symmetric difference ⊕ instead of +; |A∩B| = r, o(i) = ℓ(i), Tg = h, vectors φ = **y**, sums Φ = **z**, ℓ_r = Λ_λ.
3. The Gaussian corollary is proved first for C_c^∞ functions and then by density, so no uniform integrability is needed.
4. Added sentences without a source in C or H, all elementary: κ_{4/3} ≥ s_4 = (3−√6)^{1/2} = 0.741… is the old bound at p = 4/3; the Riesz–Thorin theorem does not apply
   directly (§1.5); for p = 2 equality holds exactly for affine f (§5).
5. Numerical evidence is limited to §9.2, §9.3 and one sentence in §1.3, and is marked as evidence. The dimensions of the runs are given exactly (10, 40, 100, 200 for weight functions).
6. Not in the paper: the audit history, the tables of numerics, the sheet texts.

## Remarks on the sources and on citations

- No mathematical error was found in C or H beyond F1–F6.
- IV17 (Anal. PDE 10 (2017)): "Corollary 3" is the numbering of the **published** version (checked there). In arXiv:1606.08500v3 the number 3 belongs to another statement.
- IV20 (Rev. Mat. Iberoam. 36 (2020)): "(12)" is the numbering of the **arXiv** version; the published version was not accessible. The title is "Poincaré inequality 3/2 on the Hamming cube".
- BELP08: the published author name is "Ben Efraim", without a hyphen.
- The preprint record 10.5281/zenodo.23524863 now shows the date 28 November 2026 (the sheet of N207 has 21 October 2026).
- All 18 external references were compared with Crossref, arXiv or DataCite records. The quotations from INV17, INV18, DIR and ZY were compared with the texts.

## Checks made for this draft (scripts in `/tmp`, not part of the repository)

- The program of Appendix A was extracted from `main.tex` and, separately, copied from the text of `main.pdf`. Both copies run and end with `[1419, 260, 36]`.
  Thirteen single changes of matrix or table entries were all detected by it.
- The printed matrices and the printed Table 1 (read from the LaTeX source) agree with the program; Table 1 was compared on 1240 random pairs of sets.
- With the functions of Appendix A, (3.6) holds for all quadruples of subsets of {1,…,n}, n ≤ 5 (this also tests the independence of names in Step 1).
- (3.10) and Remark 3.4(c) were compared with the definitions in exact arithmetic, n ≤ 3; Remark 3.4(b), Table 2, the numbers 792 and 35, and Section 9.1 were recomputed exactly.
- The constants of Section 8 and of Remark 7.2 were recomputed in floating point.
- Random tests (n ≤ 7) of Theorems 1, 2, 4, of (7.1), of Proposition 1.3(b) and of Lemma 7.1 found no violation (evidence only).

## What an auditor should check first

1. Lemma 3.3: Table 1 and (V2) against C, §3.2; Step 1 (dependence on region counts only, block 3ooo); the degree bounds in Steps 2 and 3; the finite sets (3.7) and (3.8). Run Appendix A.
2. The normalization in (3.3), (3.4), (3.10) (factor 1/3, ordered pairs, excluded quadruple), and the sign in the step to (3.11).
3. **Proposition 1.3(b), (7.1) and Remark 7.2** (added after the audit).
4. Lemma 4.1 for general q₁ > 2, and the equality case in Theorem 2.
5. The statements about the literature in §1.2, §1.5, §6.2 and §6.3.
