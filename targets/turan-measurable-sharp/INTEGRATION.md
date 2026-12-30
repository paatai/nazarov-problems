Curated by Paata Ivanisvili

# INTEGRATION: target `turan-measurable-sharp`, problem N129 (second version, with Theorem Q)

Status stays **partial** (`progress: partial`, `result: partial`). `target:` can stay `turan-exact-l2`, the target of the main result.

**Checks.** Theorems U and Q have passed a hostile audit and the second blind reconstruction (PROVED, level 1, 29 December 2026, 22:06 PT). The verdict was entered in these places: `our_status` below ("blind reconstruction in progress"), the line in (b), the sheet (two comments "% CHECKS"), `AUDIT.md` (Section 4, table, and Section 5), `STATUS.md` of the paper (R2). The text of the paper does not mention the checks.

## (a) `problems.yaml`, entry N129

Complete new fields; tested with a YAML parser. Base: the entry of commit e23ed82f7. In `our_status` the first sentence, the part on measurable sets, "Open" and the list of papers are new.

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: settled for two intervals; for measurable sets settled if the frequencies belong to an arithmetic progression with n terms, open for general frequencies. For intervals J ⊂ I and sums p of n exponentials with arbitrary complex frequencies λ_j the inequality sup_I|p| ≤ (4|I|/|J|)^(n−1) e^(|I| max|Im λ_j|) sup_J|p| holds for every n, and no absolute constant smaller than 4 is possible; so 4·2^(−1/(n−1)) ≤ A_n < 4 for all n ≥ 2 and sup A_n = lim A_n = 4. This follows from an exact L² inequality: |p(0)|² ≤ κ∫_a^b|p|² for 0 ≤ a < b and Im λ_j ≤ 0, where κ is the best constant for algebraic polynomials of degree n − 1, an explicit sum of squares of Legendre polynomials. It also answers questions of Halász (1983), Denisov (2016), Erdélyi (2017) and Zhang (2026). For a fixed ratio r = |I|/|J| the growth rate is 2r − 1 + 2√(r² − r), that of polynomials, for all real frequencies. New as far as we can tell for real frequencies and for complex exponents; for real exponents the L² inequality is a case of a known comparison theorem (Erdélyi 2007, with a method of Smith and Pinkus). Known before: 4 ≤ lim sup A_n ≤ 2e, by the sharp power-sum constant of Dancs and of Makai and de Bruijn, and, up to the factor e, the constant 4 for ratios |I|/|J| ≤ 2. Exact values: A_2 = 2, A_3 = 2√2 (the latter from the classical factor of Makai and de Bruijn); the Chebyshev–Remez value T_{n−1}(2r − 1) is not the best sup-norm constant for n ≥ 3 and r near 1. For measurable sets E ⊂ I in place of J: for n = 2 the best inequality is sup_I|p| ≤ (2|I|/|E| − 1) sup_E|p|, so A_2^meas = 2. For every n, if the real frequencies belong to an arithmetic progression with n terms, then sup_I|p| ≤ ½(4|I|/|E|)^(n−1) sup_E|p| for all measurable E ⊂ I, without a condition on |I| and the period, and ½·4^(n−1) is best possible for every n (hostile audit and blind reconstruction; new as far as we can tell for intervals I whose length is not the period). For all products of N factors a_k + b_k e^(i h_k t) with arbitrary real h_k, sup_I|p| ≤ (4|I|/|E|)^N sup_E|p| for all measurable E ⊂ I, and 4 is best possible (hostile audit and blind reconstruction); so the constant is 4 for sums with n terms that are products of n − 1 factors with two terms. For arbitrary real frequencies the constant is 4 + o(1) as |E|/|I| → 0, uniformly in n (hostile audit, one step repaired; blind reconstruction; no paper yet). For general sums with n ≥ 3 terms the constant is open (known: at most 316). Open: A_n^meas for n ≥ 3 and general real frequencies, and A_n for fixed n ≥ 4. Paper turan-exact-l2: paper final (two independent paper audits); earlier paper turan-constant: final; paper turan-measurable-progressions: draft, version 1.1, paper audit pending'
  short_title: 'Sharp constant in Turán''s lemma for exponential sums: for two intervals the best absolute constant is 4 (all n, all complex frequencies); for measurable sets the same if the frequencies are in an n-term arithmetic progression or p is a product of factors with two terms; open in general'
  papers:
  - turan-constant
  - turan-exact-l2
  - turan-measurable-progressions
```

`status_refs`: keep the five present entries and add these two:

```yaml
  - label: 'S. Tikhonov, P. Yuditskii, Sharp Remez inequality, Constr. Approx. 52 (2020), 233–246 — the exact bound for algebraic polynomials and measurable subsets of the circle, that is, integer frequencies and |I| = one period; no statement for other lengths of I'
    url: https://arxiv.org/abs/1809.09726
    locator: Theorem 1.2
  - label: 'O. Friedland, A disk-growth Remez principle and a modular proof of the measurable Turán–Nazarov inequality (2026, unrefereed) — measurable sets, general frequencies, unspecified constant; "No sharpness is claimed for the absolute constant in the algebraic base"'
    url: https://arxiv.org/abs/2606.24823
    locator: Theorem 1.2 and p. 3
```

## (b) `catalog/openness/E1_uncertainty.md`, block P004-Q5, new last line

- 2026-12-29 (project result, `targets/turan-measurable-sharp/AUDIT.md`): status word unchanged, STILL OPEN (measurable sets, general sums with n ≥ 3 terms). If the real frequencies belong to an arithmetic progression with n terms, then sup_I|p| ≤ ½(4|I|/|E|)^{n−1} sup_E|p| for all measurable E ⊂ I and all lengths |I|, and ½·4^{n−1} is best possible for every n (hostile audit VALID, blind reconstruction PROVED). For products of N factors a_k + b_ke^{ih_kt} with arbitrary real h_k, sup_I|p| ≤ (4|I|/|E|)^N sup_E|p|, and 4 is best possible (hostile audit VALID; blind reconstruction PROVED). For arbitrary real frequencies the constant is 4 + o(1) as |E|/|I| → 0, uniformly in n (hostile audit VALID WITH FIXES, one step repaired; blind reconstruction PROVED; no paper yet). Literature for one period (circle): V. V. Andrievskii 2002, M. I. Ganzburg 2012, S. Tikhonov and P. Yuditskii 2020 (exact). Paper: `paper/turan-measurable-progressions`, version 1.1 (draft, paper audit pending).

## (c) Files

Paths are relative to `EX/integration/n129/`; they are the paths in the repository.

| file | state |
|---|---|
| `problems/N129-sharp-constant-in-tur-n-s-lemma/problem.tex`, `problem.pdf` | changed; base and md5 in `SHEET_READY.txt` |
| `paper/turan-measurable-progressions/main.tex`, `main.pdf`, `STATUS.md` | new |
| `targets/turan-measurable-sharp/AUDIT.md`, `INTEGRATION.md`, `code_integration/` | new (no `AUDIT.md` was in the repository) |

To be copied by the coordinator into `targets/turan-measurable-sharp/`; `AUDIT.md` uses the names on the right, in the style of the files `…_P` that are already there:

| in `EX/` | in the repository |
|---|---|
| `n129Q_audit_hostile.md` | `audit_hostile_Q.md` |
| `n129Q_audit_code/` | `code_audit_Q/` |
| `n129Q_blind_reconstruction.md` (when finished) | `blind_reconstruction_Q.md` |
| its programs | `code_blind_Q/` |

**Other texts that mention the question** (all remain correct; a pointer to the new paper is optional): `paper/turan-exact-l2/main.tex`, Section 7, "Measurable sets" (it ends with "We hope to return to measurable sets in a separate text"); `paper/turan-constant/main.tex`, Section 1.2 (Nazarov, A = 316); the sheet N234, Previous results and the item "The theorem says nothing about the best constant A".

## (d) What could not be done, and what is still open

1. (Done) The verdict of the second blind reader on Theorems U and Q.
2. **No independent reader has seen the paper.** The short proof of Theorem Q (Section 6) was written by the hostile auditor and rewritten by me; so it has two readers. Lemma 3.2, the case |I| > 2π/h and the strict inequality are in a new form; see `STATUS.md` of the paper.
3. The strict inequality and Remark 7.1 have been checked by the blind reader and by me only.
4. Theorem R (remark on the sheet) has one reader only.
5. Theorem A (small relative measure) is proved in two different ways, but not yet written as a paper. The sheet says so.
6. Not known: whether the factor ½ is possible in Theorem Q; whether T_N(2|I|/|E| − 1) is the right bound for progressions. Both are questions in Section 9 of the paper.
7. Literature: M. I. Ganzburg, Constr. Approx. 17 (2001), 275–306, could not be opened. Andrievskii (2002) and Ganzburg (2012) were read in extracts. The search for earlier inequalities for products with arbitrary frequencies was short.
