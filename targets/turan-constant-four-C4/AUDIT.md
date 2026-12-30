Curated by Paata Ivanisvili

# N129, periodic lists with symmetric clusters, zeros in strips, tools for the middle range: fourth text of constructor C: record of the checks

**Main results.** Let K ⊂ (−D/2, D/2) be a finite set of k real numbers with K = −K, and Λ(K,D,N) = K + D{−(N−1)/2, …, (N−1)/2}.
**S1.** Every p ≠ 0 with frequencies in Λ(K,D,N) has at most kN − 1 real zeros in every open interval of length 2π/D.
**S2.** If Λ is the union of finitely many lists ω + Λ(K_i,D_i,N_i) with one centre ω and D_i ≤ 2π/|I|, n ≥ 2 elements in all, then sup_I|p| ≤ (49/60)^{1/2}(4|I|/|E|)^{n−1} sup_E|p| for all measurable E ⊂ I with |E| > 0. Example: the pairs Dj, Dj+ε, 0 ≤ j < N, for every 0 < ε < D ≤ 2π/|I|.
**S3.** If Λ consists of n consecutive elements of Dℤ ∪ (Dℤ+ε), 0 < ε < D, then every p ≠ 0 with frequencies in Λ and complex coefficients has at most n − 1 complex zeros, with multiplicities, in every closed vertical strip of width 2π/D.
**S4.** For the same lists and points W_i with Im W_i ∈ {0, 2π/D}: |det(e^{λ_jW_i})| ≥ |det(e^{λ_j Re W_i})|.
**The constant 4 for all lists is not proved here.** Label of N129: partial.

| File | md5 | Time (30 December 2026, PT) |
|---|---|---|
| `constructor_C4_audited.md` (frozen text, read by both) | 0fbc1ebb8615421cda958eb6ca09f77c | 09:07 |
| `constructor_C4.md` (corrected text, F1 to F9 carried out) | 07d08513567423524208f1810c40fe2f | 10:25 |
| `blind_statements_C4.md` | 9de870a444b0c4241c4817c39d5bba7c | 09:07 |
| `audit_hostile_C4.md` | 9b083315cb9dd1fb520dd8fd99e47420 | 09:08–09:38 |
| `blind_reconstruction_C4.md` | 88c564fc2c7d9c50995e8bcebb9e4972 | 09:24–09:51 |

## Claims and verdicts

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| S1 (Theorem 1.1) | VALID, also with multiplicities | PROVED, level 1, with multiplicities (for real functions); other proof |
| S2 (Theorem 1.2), one list | VALID; D = 2π/abs(I) is allowed (F2) | PROVED, level 1 |
| S2 for unions with different D_i | VALID | not in the blind statements; follows from the proof there (chain of operators), written out by the integrator |
| S3 (Theorem 1.3) | VALID | PROVED, level 1; the same idea on the boundary lines, other continuity argument |
| S4 (Proposition 1.4) | VALID | PROVED, level 1, with an exact product formula for the quotient |
| Remark (3) (what is left for pairs) | VALID WITH FIXES (F3) | not in the blind statements |
| Corollary 2.1 (a), (b), (d) | VALID; (c) replaced (F1) | not in the blind statements |
| S5 (Lemma 2.2), gradient of the Poisson extension of log abs(p) ≤ 2.71 m/Y | VALID (2.703 computed) | PROVED, level 1, with 1.74 |
| Corollaries 2.3, 2.4 (explicit constants for lists with gaps ≥ 11/abs(I), abs(E) ≤ 0.1 abs(I)) | VALID (F4) | not in the blind statements |
| S6 (Lemma 3.1), derivative at an optimal base point | VALID; more is true (F5) | PROVED, level 1, with equality; the case b = a does not occur for sums |
| Sections 4 and 5 | structure and heuristics; nothing is claimed as proved in Section 5 | — |

The integrator read the text and both reports, and derived S1 to S4 again when he wrote Section 12 of the paper named below. He has checked Remark (3) in the form of F3.

## Corrections (carried out in `constructor_C4.md`, marked there)

**F1** Corollary 2.1(c) was weaker than Theorem M6(c) of this project (2 in place of 9). **F2** D_i = 2π/|I| is allowed. **F3** Remark (3) needs a factor e^{o(n)} and symmetric clusters; new text by the hostile auditor. **F4** Corollary 2.4 says exactly "all gaps are ≥ K/|I|"; Corollary 2.4′ is an addition of the hostile auditor (one reader and the integrator). **F5** addition to Lemma 3.1. **F6** two sentences of Section 4 were too strong. **F7** two numbers in a numerical remark. **F8** the diameter of a cluster must be smaller than D; for larger diameters S1 is false. **F9** references: Hartman 1958, Opial 1967; Theorem D of line P is Theorem 1.7 of `paper/turan-constant-four-lists`.

## Credits

Theorem 1.7 of `paper/turan-constant-four-lists` (line P) turns S1 into S2. Known general bounds for the number of real zeros use only the largest frequency (I. Troch, SIAM J. Math. Anal. 12 (1981), 78–89) or only the largest gap h (M. Voorhoeve, J. London Math. Soc. (2) 20 (1979), 446–456, Corollary 3: at most n − 1 zeros in closed strips of width smaller than π/h, also for complex coefficients). For pairs with ε ≠ D/2 the bound of S1 is better. For real coefficients and the open strip S3 is the classical zero count for forms A+Bf with a Markov function f (see G. López Lagomasino, arXiv:1910.08548, Theorem 2.1); for complex coefficients and closed strips the hostile auditor found nothing. No statement like S1 was found. The search was short.

## What this means for N129

The pairs {5j, 5j+ε} with |I| = 1 were on the list of open examples of the third text; they are settled now, for all sets and without a factor. For pairs with a longer period the constant 4 (up to e^{o(n)}, |E| ≥ δ₀|I|) is open only for 2π < D|I| < 8π (Remark (3)). S3 is a step towards all lists with λ_{j+2} − λ_j ≤ D: if every sum with such a list has at most n − 1 zeros in strips of width 2π/D (conjecture; no counterexample in the tests of the constructor and in 400 lists of the hostile auditor), then the constant 4 with the factor n follows for all lists with λ_{j+2} − λ_j ≤ 4.38/|I|, by the proof for small gaps. Not settled: general lists at a fixed ratio |E|/|I|.

*Names in the text.* [C] is `../turan-measurable-all-ratios/constructor_C.md`; [C2] is `../turan-constant-four-C2/constructor_C2b.md`; [C3] is `../turan-constant-four-C3/constructor_C3.md`; [P] is `../turan-constant-four-P/constructor_P.md`. The programs of the constructor that are named in the text (numerical remarks only) are not in this folder. `code_audit/`, `code_blind/`: programs of the two readers. No proof uses a program.

## Sheet and paper

Sheet N129: Section 3.3, item (j); Section 3.4; Section 3.5 (table and short proofs). Paper: Section 12 of `paper/turan-measurable-progressions`, version 2.1 (final, two paper audits): S1 with multiplicities, S2, S3, S4. S5 and S6 are tools for a proof in the middle range; they are not used in a paper.

## Recorded

30 December 2026, 10:59 PT. This folder was published in commit c88f35cd7 (10:39 PT). Entered: `problems.yaml` (N129), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**, literature status STILL OPEN; no count changed.

Added at 12:42 PT: Section 12 of the paper is final since commit 1a1aed1d1 (12:40 PT). Both paper auditors derived S1 to S4 again, also S2 for unions with different periods. Entered: `problems.yaml` (N129), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**; no count changed.
