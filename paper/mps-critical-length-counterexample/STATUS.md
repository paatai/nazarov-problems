Curated by Paata Ivanisvili

# STATUS — paper/mps-critical-length-counterexample

Status: DRAFT, paper audit pending

- **Version 1**, 29 December 2026, 18:03 PT. **Pages:** 9, `amsart`.
- **Title:** "The McGehee–Pigno–Smith inequality for real frequencies fails at the critical length".
- **Problem:** N138 (question of Nazarov, 1995): is Δ = 1 allowed? Answer: no. Target: `targets/mps-critical-length-2`.
- Companion papers: `paper/mps-inequality` ([Iv], version 5) and `paper/mps-critical-length` ([Iv2], version 2). Their positive theorems stay valid; Section 4 compares them with the example.

| File | md5 |
|---|---|
| `main.tex` | b478be5ad78bf0424b4457f4b9b4b961 |
| `main.pdf` (9 pages) | changes with every build |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes.

## Sources

| Source | md5 | Used for |
|---|---|---|
| `constructor_A.md` | 93612267b785957e40a9d2c489f321f6 | the example and the estimates |
| `n138_audit_hostile_A.md` | 8ce2dae1783272b5c0d65339eb9181e0 | remarks R1 (real coefficients), R2 (one sequence), R3 (number of runs; Questions 9.1, 9.4(b), 9.5 of [Iv]) |
| `n138_blind_reconstruction.md` | 62ac2c70af0f614cf140cd214385e326 | second example, sketched in Section 3.5 |
| `short_proof_integrator.md` | 91ee55aaf16b21a7143c536a178b21b5 | the form of the proof in Sections 2 and 3 |

Literature opened by the writer on 29 December 2026: Nazarov's article (Russian original on Math-Net.Ru; the quoted sentence is on p. 107), arXiv:2311.17714 and the published version of this survey (Question 2 and the text before it; Section 2.2; Theorem 4.2), arXiv:2303.10919 (introduction, Theorem 1.1), arXiv:2409.07093 (Theorems 1.4, 1.5 and the text between them), arXiv:0711.0676 (Theorem 5). The data of the other entries were taken over from the bibliographies of the two companion papers, where they had been checked. All theorem numbers of [Iv] and [Iv2] were compared with the present PDF files.

## Statements and what covers them

| Paper | Covered by |
|---|---|
| Theorem 1.1 | hostile audit VALID and blind reconstruction VALID (level 1, other example), both for the statement; the proof printed here is a shorter version of the audited one and has one reader |
| Theorem 1.2(a), (c) with the exponent 1/6 in place of 1/4 | both checks |
| Theorem 1.2(a), (c) with every exponent less than 1/4 | blind reconstruction (Theorem B there) |
| Theorem 1.2(a), (b), (c) as stated | the writer only |
| Theorem 1.2(b) with the exponent 1/6 | hostile audit, remark R3 |
| Theorem 1.3 | hostile audit, remark R2 (same argument) |
| Section 3.5 (sketch) | blind reconstruction, complete proof there |
| Section 4 | hostile audit, Section 4 and remark R3 (own comparison of all theorems with the example) |
| Remark after Question 5.1 (every exponent less than 1/3) | the writer only; no proof given, not used |

## Deviations from the audited text

Shorter proof (decomposition h = u + v in place of the splitting of the interval at δ); centred interval, so real coefficients from the start; exponent 1/4; the parameter a is called b. Details in `targets/mps-critical-length-2/AUDIT.md`.

## Points that a paper auditor should attack

1. Lemma 2.2(b): the factor |D_n(y)| is estimated after the truncation of E at π/2. Is |E″| ≤ (|sin πy| + πb/2)/(2τ) right on all of [1/(2P), ½], and do U_1, …, U_{L/2} cover this interval?
2. Lemma 2.2(b), first part: 0 ≤ τ ≤ 1/(2P). Everything depends on b/2 ≤ y ≤ 1 − b/2, that is, on the peak y = 0 lying outside.
3. (2.2): the sign (−1)^{i+l} needs L even and P + b = L + 1.
4. Lemma 3.1(b): every frequency of the k-th block has rank at most 8n_kL_k, and the first k blocks have at most Σ4n_iL_i elements.
5. Lemma 3.1(c): the mean over the signs is applied to the functions u_k, which are not trigonometric polynomials.
6. Theorem 1.2: the passage from K to N, to m and to Δ; the ranges N ≥ 3, m ≥ 2, Δ ≤ 21/20; monotonicity of κ_N (zero coefficients).
7. Theorem 1.3: the change of the ranks by the factor N_{ν−1} + 1.
8. Section 3.5: is every sentence of the sketch supported by the blind reconstruction?
9. Section 4: are the theorems of [Iv] and [Iv2] quoted correctly? Items (6) and (7): the constants c(q, 0, ½) and c(2, γ) tend to 0.
10. Section 5: are the listed cases really open after the two companion papers? (A work log announces a positive result for two cosets; not audited, not used.)

Numerical tests of the writer (evidence only): `targets/mps-critical-length-2/code_integrator/`.
