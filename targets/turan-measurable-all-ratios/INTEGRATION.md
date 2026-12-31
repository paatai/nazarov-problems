Curated by Paata Ivanisvili

# INTEGRATION, N129: results C (all real frequencies; no large gaps) and O1 (exact constants for progressions)

30 December 2026, 00:17 PT. All paths are relative to the repository and to `EX/integration/n129C/`. `N129_fields.yaml` contains the first three fields with correct quoting.

## (a) problems.yaml, entry N129 (built from the entry in commit 3052cc82f)

**our_status** (complete new field):

verified (passed hostile audit and blind reconstruction) — partial: settled for two intervals; for measurable sets settled if the frequencies belong to an arithmetic progression with n terms, and up to a factor n if the list of the frequencies has no large gaps; open for general frequencies. For intervals J ⊂ I and sums p of n exponentials with arbitrary complex frequencies λ_j the inequality sup_I|p| ≤ (4|I|/|J|)^(n−1) e^(|I| max|Im λ_j|) sup_J|p| holds for every n, and no absolute constant smaller than 4 is possible; so 4·2^(−1/(n−1)) ≤ A_n < 4 for all n ≥ 2 and sup A_n = lim A_n = 4. This follows from an exact L² inequality: |p(0)|² ≤ κ∫_a^b|p|² for 0 ≤ a < b and Im λ_j ≤ 0, where κ is the best constant for algebraic polynomials of degree n − 1, an explicit sum of squares of Legendre polynomials. It also answers questions of Halász (1983), Denisov (2016), Erdélyi (2017) and Zhang (2026). For a fixed ratio r = |I|/|J| the growth rate is 2r − 1 + 2√(r² − r), that of polynomials, for all real frequencies. New as far as we can tell for real frequencies and for complex exponents; for real exponents the L² inequality is a case of a known comparison theorem (Erdélyi 2007, with a method of Smith and Pinkus). Known before: 4 ≤ lim sup A_n ≤ 2e, by the sharp power-sum constant of Dancs and of Makai and de Bruijn, and, up to the factor e, the constant 4 for ratios |I|/|J| ≤ 2. Exact values: A_2 = 2, A_3 = 2√2 (the latter from the classical factor of Makai and de Bruijn); the Chebyshev–Remez value T_{n−1}(2r − 1) is not the best sup-norm constant for n ≥ 3 and r near 1. For measurable sets E ⊂ I in place of J: for n = 2 the best inequality is sup_I|p| ≤ (2|I|/|E| − 1) sup_E|p|, so A_2^meas = 2. For every n ≥ 2, if the real frequencies belong to an arithmetic progression with n terms, then sup_I|p| ≤ ½(4|I|/|E|)^(n−1) sup_E|p| for all measurable E ⊂ I with |E| > 0, without a condition on |I| and the period, and ½·4^(n−1) is best possible for every such n, so the best constant for these frequencies is exactly 4·2^(−1/(n−1)) (hostile audit and blind reconstruction; new as far as we can tell for intervals I whose length is not the period; for the value at an end point of an interval of half the period a sharp inequality is in Ganzburg 2001; on one period of the circle the best inequality is due to Tikhonov and Yuditskii, 2020; earlier bounds: Andrievskii 2002, Ganzburg 2012). For these frequencies the best constant is also known for all given values of |I| and |E|, and the inequality of Remez sup_I|p| ≤ T_{n−1}(2|I|/|E| − 1) sup_E|p| holds (Theorem 10.1 of the paper turan-measurable-progressions; blind reconstruction with a different proof). For all products of N factors a_k + b_k e^(i h_k t) with arbitrary real h_k, sup_I|p| ≤ (4|I|/|E|)^N sup_E|p| for all measurable E ⊂ I with |E| > 0, and 4 is best possible (hostile audit and blind reconstruction); so the constant is 4 for sums with n terms that are products of n − 1 factors with two terms. For arbitrary real frequencies the constant is 4 + o(1) as |E|/|I| → 0, uniformly in n (hostile audit, one step repaired; blind reconstruction; no paper yet). If neighbouring frequencies differ by at most 2.19/|I|, then sup_I|p| ≤ n(4|I|/|E|)^(n−1) sup_E|p| for all measurable E ⊂ I with |E| > 0, without a condition on the spread of the frequencies; for every ratio r = |I|/|E| the exact rate of growth is again (2r − 1 + 2√(r² − r))^(n−1); for lists that are symmetric about a point the factor n is not needed and the differences may be as large as π/|I| (hostile audit and blind reconstruction; new as far as we can tell). For all real frequencies sup_I|p| ≤ (21|I|/|E|)^(n−1) sup_E|p|, also with the geometric mean of |p| over E on the right side, so A_n^meas ≤ 21 for all n (hostile audit; the blind reconstruction has another proof with 200 in place of 21); known before: 316 (Nazarov 1993), and the form with the geometric mean with an unspecified constant (Friedland 2026). Open: whether lim sup A_n^meas = 4, or even sup A_n^meas = 4, for general real frequencies; for the lim sup only lists are open in which the differences larger than 2.19/|I| have a total length of at least εn/|I| with a fixed ε > 0; also A_n^meas for fixed n ≥ 3, and A_n for fixed n ≥ 4. Paper turan-exact-l2: paper final (two independent paper audits); earlier paper turan-constant: final; paper turan-measurable-progressions: final (version 1.3, two independent paper audits; its Section 10 on the exact constants was added later and is verified by a blind reconstruction); paper turan-measurable-gaps: final (version 1.1, two independent paper audits)

**short_title** (complete new field):

Sharp constant in Turán's lemma for exponential sums: for two intervals the best absolute constant is 4 (all n, all complex frequencies); for measurable sets 4 for arithmetic progressions and for products of factors with two terms, 4 up to a factor n if neighbouring frequencies differ by at most 2.19/|I|, and 21 for all real frequencies; open whether 4 is right in general

**papers:** add `turan-measurable-gaps`.

**status_refs:** (i) new label for the entry of Friedland (url and locator unchanged):

O. Friedland, A disk-growth Remez principle and a modular proof of the measurable Turán–Nazarov inequality (2026, unrefereed) — measurable sets, general frequencies, also with the geometric mean of |p| over E, unspecified constant; "No sharpness is claimed for the absolute constant in the algebraic base"

(ii) one new entry (no url; locator: Theorem 1.5):

F. L. Nazarov, Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type, St. Petersburg Math. J. 5 (1994), 663–717 — the inequality for measurable sets and all frequencies with the constant 316; in this project 21 for real frequencies

**keywords:** add "zeros of exponential sums", "univalent functions", "geometric mean". Unchanged: literature_status (STILL OPEN), progress and result (partial).

## (b) catalog/openness/E1_uncertainty.md, block of N129, one new line

- 2026-12-30 (00:17 PT; project results, sheet N129; `targets/turan-measurable-all-ratios/AUDIT.md`, `targets/turan-measurable-sharp/blind_reconstruction_O1.md`): status word unchanged, STILL OPEN (whether 4 is the right constant for measurable sets and all real frequencies). New: (1) for all real frequencies and all measurable E ⊂ I with |E| > 0, sup_I|p| ≤ (21|I|/|E|)^(n−1) sup_E|p|, also with the geometric mean of |p| over E (hostile audit VALID; blind reconstruction with 200 in place of 21); Nazarov 1993 has 316, Friedland 2026 the geometric mean with an unspecified constant. (2) If neighbouring frequencies differ by at most 2.19/|I|, then sup_I|p| ≤ n(4|I|/|E|)^(n−1) sup_E|p|, with the exact rate of growth for every ratio |I|/|E|; for symmetric lists without the factor n and with differences up to π/|I| (hostile audit VALID, blind reconstruction PROVED). (3) The exact constants for arithmetic progressions (Theorem 10.1 of `paper/turan-measurable-progressions`) are now verified by a blind reconstruction. Open for lim sup A_n^meas = 4: lists in which the differences larger than 2.19/|I| have a total length of at least εn/|I|. Literature opened: Friedland, arXiv:2606.24823, Theorem 1.2.

## (c) Files, changed or new

| file | | md5 |
|---|---|---|
| problems/N129-sharp-constant-in-tur-n-s-lemma/problem.tex | changed | 61eb24351deef19320789c9a006e5fb1 |
| problems/N129-sharp-constant-in-tur-n-s-lemma/problem.pdf | changed | 5d3fbb0ce529580ef975967f0408eea0 |
| paper/turan-measurable-gaps/main.tex | new | f8c1298b853955379442a32d41575718 |
| paper/turan-measurable-gaps/main.pdf | new | 53b9bd8ac133428243b7ee9000762fd9 |
| paper/turan-measurable-gaps/STATUS.md | new | fee056f16ac400b027a6b40dc8892089 |
| paper/turan-measurable-progressions/main.tex | changed | 3bc8e24497a008cbaaca8afcf536a025 |
| paper/turan-measurable-progressions/main.pdf | changed | 4f0d9bb1461dca43b7c2093c4ff429a1 |
| paper/turan-measurable-progressions/STATUS.md | changed | 19530164c0fc7a10ecd5925e1274d063 |
| targets/turan-measurable-all-ratios/AUDIT.md | new | 95fd421cbf816f5535b8bc2014380e1a |
| targets/turan-measurable-all-ratios/constructor_C.md | new | cde07cbbd718a64d9069a11e55d4a11f |
| targets/turan-measurable-all-ratios/statements_C.md | new | e8bbbd534eb23a7164e0e19060626ef2 |
| targets/turan-measurable-all-ratios/blind_statements_C.md | new | 5808dad5ade22591dd8062edab06ee7b |
| targets/turan-measurable-all-ratios/audit_hostile_C.md | new | 215f40f4c29378d16cdd5c0a6a8b9520 |
| targets/turan-measurable-all-ratios/blind_reconstruction_C.md | new | e6e801dd27035ba2f774e5deb6889712 |
| targets/turan-measurable-all-ratios/code_integration/const21.py | new | f2080f2c8fcb72985d3952ea8d5196dd |
| targets/turan-measurable-all-ratios/code_integration/const21_output.txt | new | 335fd644737ef3708b2f5bfff647fedd |
| targets/turan-measurable-all-ratios/code_integration/check_paper.py | new | 51ced0d8e738e3b59883fab1721d60f6 |
| targets/turan-measurable-all-ratios/code_integration/check_paper_output.txt | new | f151baaeb683bdca54129803e226b424 |
| targets/turan-measurable-sharp/blind_reconstruction_O1.md | new | 77c597c551fbab5997b6864b11e73256 |
| targets/turan-measurable-sharp/blind_statements_O1.md | new | 6148b39e4ec49098a5618763425e6d55 |

The reports in `targets/` are unchanged copies of the files in EX. The own programs of the two checkers (`n129_C_audit_code/`, `n129_C_blind_code/`, `n129_O1_blind_code/`) and `code_C/` are not copied. *Added later, 31 December 2026:* the programs of the two checkers are here now, under the names used in the reports (`n129_O1_blind_code/` in `targets/turan-measurable-sharp/`); no proof depends on them. In `check_paper.py` only blanks around the sign for the matrix product were added after the table was made (md5 now 43a3626edf5b00a4657116595e421a11). The two outputs have an additional first line (`const21_output.txt` ce108f5262867072a684d2b5e28f0dac, `check_paper_output.txt` 83115242b83658f25ed0e1f6f7e10f9b).

One line of `targets/turan-measurable-sharp/AUDIT.md` (commit 3052cc82f) has to be changed by the coordinator. Replace "Its Section 10 is new, has one proof and waits for a second reader." by: "Version 1.3, 30 December 2026: only the abstract changed. Section 10 is verified: blind reconstruction with a different proof, all four claims PROVED (`blind_reconstruction_O1.md`)."

## (d) What is not done, and what to know

1. **The question of the sheet is not answered.** Status word and result stay as they are. Open: lists in which the gaps larger than 2.19/|I| have a total length of at least εn/|I|.
2. **Large gaps** (`targets/turan-measurable-all-ratios-2/log.md`, last changed 29 December 2026, 23:32 PT): numerical evidence and an exact structure for two groups of frequencies, no proof. Nothing from it is on the sheet. The times in this log run ahead of the clock (last entry "01:20 PT").
3. **The constant 21** has one proof (constructor), checked line by line by the hostile auditor and by the integrator. The blind reader has 200 by another proof. The sheet says so.
4. The paper `turan-measurable-gaps` needs its paper audits. New text of the integrator, read by nobody else: the proof of Lemma 3.2 (Goluzin's inequality by the area method). Lemma 2.3 comes from the blind reconstruction and was checked by the integrator only.
5. Ganzburg 2001 was not accessible to the integrator. That it has no explicit constant for general real frequencies is quoted from STATUS.md of `paper/turan-measurable-progressions` (two readers).
6. A new paper was chosen, not an extension: the paper on progressions is final, and a proof for large gaps could be added to the new paper later.
