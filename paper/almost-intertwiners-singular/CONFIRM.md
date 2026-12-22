Curated by Paata Ivanisvili

# CONFIRM — `paper/almost-intertwiners-singular` (N013), confirmation after the merge

- File read: `main.tex`, md5 `72b216ed9ad0fabdbb5cc153e78f6cc8`; `main.pdf`, md5 `370a0a0040088af8da29482d493b4b85`. Both agree with `STATUS.md`.
- 21 December 2026, 17:30–17:47 PT, final version. The reader did not write, audit or merge the paper.
- Method: word-by-word comparison of the audited draft (md5 `d0117cdd08a26747b1792b7209e00f81`) with the final file, so that every change was seen; then a complete reading of all statements and proofs.

## Verdict

**CONFIRMED WITH CORRECTIONS** (one, small). All theorems, lemmas and proofs of the paper are correct. The correction concerns a quoted theorem that no proof uses.

**K1. Section 1.5, last paragraph (sentence added by fix m6 of audit 2).** The criterion of Kapustin 2015, Theorem 1.1, is quoted for every measure μ, and then it is false: for μ = δ_1 and k = 1 all the regularized kernels vanish, but XU − UX = 0 ≠ K for every X. The source has the same omission. For measures without atoms the criterion is correct, and this is the case that the paper needs.
```latex
% old
He also proved that an operator $K\in\fS_2$ on $L^2(\mu)$ with the kernel $k$ has the form
% new
He also proved that, for a measure $\mu$ without atoms, an operator $K\in\fS_2$ on $L^2(\mu)$ with the kernel $k$ has the form
```
Patch: `code_confirm/corrections.diff` (`patch -p0` in the paper folder; tested on a copy: no warnings, no overfull boxes, 15 pages).

## 1. Demanded fixes

All replacements of both audits are in the text. Every difference between the audited draft and the final file belongs to one of the fixes below; nothing else was changed. Labels, numbering and quoted statements are intact.

| Fix | In the text | Correct in context |
|---|---|---|
| Audit 1, F1 (credits in Appendix A, [K13]) | yes, merged with m7 | yes; assertion 4) of [K05] and Lemma 5.1 of [K13] seen |
| Audit 1, F2 (T vanishes on the complement) | yes, with "(c) below" | yes; proof re-derived |
| Audit 1, F3 (singular U_2) | yes | yes |
| Audit 1, F4 (rank exactly six) | yes, both places | yes; proof re-derived |
| Audit 1, F5 (reason for ℓ\|a−b\| ≤ 1) | yes | yes |
| Audit 1, F6 (preprint of [NV]) | yes | yes |
| Audit 1, F7 (two titles) | yes, both | yes |
| Audit 2, m1 (existence and equality in rank one) | yes | yes |
| Audit 2, m2 ("the conjecture is stated") | yes | yes; Conjecture 1.2 of the source seen |
| Audit 2, m3 (meaning of "vanishes on the diagonal") | yes | yes |
| Audit 2, m4 (Kapustin, p. 50; "those of the Russian originals") | yes, both | yes; p. 50 of the source seen |
| Audit 2, m5 (μ is not a Rajchman measure) | yes, with reasons | yes; n_jℓ_k = 2πN_1⋯N_j/N_k for k ≤ j, and (3.3) gives n_jΣ_{k>j}ℓ_k → 0 |
| Audit 2, m6 ([K13], [K15]) | yes | [K13]: yes. [K15]: correction K1 |
| Audit 2, m7 (credits in Appendix A) | yes, merged with F1 | yes |
| Audit 2, m8 (Poltoratski, Gamal′) | yes | yes; Theorem 1 of Poltoratski and the abstract of Gamal′ seen |
| Audit 2, m9 (titles, four new entries) | yes | yes; every entry is cited |

## 2. Statements

Compared with `constructor_A.md`, `blind_reconstruction_A.md`, `audit_hostile_A.md`, `AUDIT.md` and the sheet. No statement, and no sentence of the abstract or the introduction, is stronger than what was verified, apart from K1.

- Theorem 1: every r ≥ 3, one measure and one sequence N_j for all r. Theorem 2: every r ≥ 4 with exact rank r, one measure. Corollary 3: only for the measure constructed here and for finite sums.
- The points where the text goes beyond the sources are the seven items of `STATUS.md` (both audits found them correct), the exact rank six in Remark 4.2 (audit 1, F4), the first sentences after Proposition A.1 (audit 1, F2) and the remark on Rajchman measures (audit 2, m5). I derived all of them again.
- The constant −9/(2π) belongs to the example of the paper, −64/(15π) on the sheet to another example. There is no conflict.

## 3. Proofs

Every passage changed by a fix was read line by line, and Sections 2–5 and Appendix A were read completely. I found no gap. Re-derived:

- **Theorem 4.** (3.2), (3.4); Step 1 with the exact cancellation of the terms with β_{i,j} and the error (5m+2)t_j; (3.10), (3.11); no atoms and singularity; X_j = Π_jX_jΠ_j from vanishing row and column sums; the commutator and (3.14); (3.15)–(3.17); (3.18), (3.19) for all N ≥ T_1; Steps 9 and 10.
- **Lemmas 3.1–3.3.** Complete.
- **Theorem 1.** The matrix (4.2), balance, rank three, the sign in Lemma 4.1(c), −S(π/6)²/(π/6) = −9/(2π), S(π/3) = 0; Section 4.3; Remark 4.2.
- **Theorem 2.** Lemma 5.1(a)–(c); the bound of the future averages is uniform in N; h(1) = 0.3233 and h(2) = 0.3809 are different.
- **Section 1.** The formula with the Fejér kernel (it holds for every bounded X whose commutator has a bounded kernel), the symmetry after Theorem 2, Corollary 3, Remark 5.2.
- **Appendix A.** (a)–(d) and the text after the proposition.

Own program (evidence only, not kept), computed from the definitions with 150 digits and two scales that satisfy (3.3). Four-point block: the ratio of A_N^−(X)−A_N^+(X) to U^{−1} is −1.432394488 at N_1 (on the pair (z,1)) and at N_2 (−9/(2π) = −1.432394488), at 2N_1 and 2N_2 it is at most 10^{−10}; κ has rank three. Blocks of Section 5 with 3 and 11 points: κ has rank four; the averages of the past at ρ = 1, 2 are −0.224i, −0.323i, those of the future at most 0.058 in absolute value, as expected for so few points.

## 4. Open problems and credit

- None of the four questions in Section 1.5 is answered in the paper or on the sheet. See Section 6 for questions (3) and (4).
- The credits agree with the sheet (ranks one and two: Kapustin, Bessonov). The strongest wording for novelty is "As far as we know".
- The quotations from Nazarov–Volberg (against the sheet) and Bessonov–Kapustin (against the source, with page numbers) are exact.

## 5. Form

- Author line as prescribed; exactly one sentence on the generation of the proofs, in the prescribed wording; no other mention of tools, companies or addresses.
- Copy compiled in three runs: 0 errors, 0 warnings, 0 undefined references, 0 overfull boxes, 15 pages. The text of the fresh PDF is identical to the text of `main.pdf`. All 15 entries of the bibliography are cited; no label is defined twice.

## 6. Anything else

**Questions (3) and (4) may have to leave the list soon.** The supplement S (`supplement_S.md` of the target) claims the answer to both. At 17:42 PT its hostile audit (`audit_hostile_S.md`) and its blind reconstruction (`blind_reconstruction_S.md`) both said VALID, but there was no verdict of the coordinator and nothing on the sheet. I did not check the supplement. If it is recorded, the paper has to be changed: questions (3) and (4), the sentence "We do not know whether they exist in rank three", and "for every r ≥ 4 it may happen that exactly one …" in Section 1.3. The patch `code_audit_S/option_theoremS_rebased.diff` of the target does not touch the sentence of K1. Both patches together apply to the current file (first the supplement, then K1) and compile: 16 pages, no warnings.
