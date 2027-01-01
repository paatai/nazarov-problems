Curated by Paata Ivanisvili

*Note of 30 December 2026, 14:22 PT. This is the record of the merge of version 1 (29 December 2026, 19:14 PT); the text below is unchanged. The changes that it proposes for the records were made on the same day. Its last section, on `paper/turan-small-sets`, is a suggestion that has not been carried out. Its sentences on the best rate describe version 1; versions 2 and 2.1 have better rates, see `REVISIONS.md` and `STATUS.md`. (Addition of 31 December 2026: the suggestion on `paper/turan-small-sets` was carried out on 30 December 2026, 15:22 PT, in version 2.1, revision 6, of that paper.)*

# Merge of the two paper audits: `paper/small-exceptional-sets` (N234)

Base: commit 5b60a28d7 of `cursor/nazarov-48h-hunt-3ca5` (paper and sheet are the audited versions). Merged by paper auditor 1, 29 December 2026, 19:14 PT.

## Files (relative to the root of the repository)

| File | State |
|---|---|
| `paper/small-exceptional-sets/main.tex`, `main.pdf` | changed (18 pages) |
| `paper/small-exceptional-sets/STATUS.md` | changed: FINAL |
| `paper/small-exceptional-sets/AUDIT_paper_1.md`, `AUDIT_paper_2.md` | new |
| `paper/small-exceptional-sets/code_audit1/` (8 small programs, `outputs.txt`, `merged_fixes.diff`) | new |
| `paper/small-exceptional-sets/code/check_tools.py`, `check_tools_output.txt` | numbers of the lemmas corrected; the other files of `code/` are unchanged and not repeated here |
| `problems/N234-tur-n-s-lemma-with-exponent-b-e-n-b-0-0-when-e-h/problem.tex`, `problem.pdf` | changed (12 pages) |

## Changed or new sentences outside proofs

Paper:
1. Abstract: new sentence on the rate (optimal up to (log log(1/x))² for all n; not known for fixed x and n → ∞).
2. Section 1.1, last paragraph: three new sentences (sharpness; normalized norms).
3. Section 1.2, *General sets*: Friedland–Yomdin "at least |G|"; Yu–Huang: the constant depends on the spread.
4. Section 1.2, *A lower bound*: the exact rate for polynomials is the logarithm; pointer to (1.6).
5. Section 1.2, *The circle*: normalized norms; q > 2; the comparison of the rates.
6. Section 1.2, new paragraph *The rate for all n*: (1.6), B(x) ≥ c/log(1/x), with a complete proof and the credit to Nazarov's second concluding remark of 1995; for n → ∞ only (1.4) is known.
7. Section 1.2, *Companion papers*: "In large parts of these classes the rates … are better"; "the logarithm in (1.4)"; the factor Cn for E ⊂ [2/5, 3/5].
8. Section 1.3, *The step lemma*: growth condition on the coarser levels. Section 1.4: "and two complements".
9. Section 2.1: Zhang's inequality at a distance of at most half the length. Lemma 2.1: C_* ≥ 4 in place of C_* ≥ 1.
10. End of Section 8, new: Proposition 8.2 (exponent 144n/log(1/x) for n ≤ c_1x^{−1/3}), text on the sharpness of (8.1), Proposition 8.3 (normalized L^q norms, constant independent of q; geometric means), all with complete proofs.
11. Section 9.1: new first paragraph (all n: known up to (log log(1/x))²); "By the example after (1.4)"; what is known from below for B_∞; "bounded from below only by a power of β". Section 9.2: X ⊂ [−1/2, 1/2].
12. Reference [Na95]: "first and second remark".

No proof of the audited draft was changed. No number of a section, theorem, lemma or equation changed.

Sheet N234:
13. Header: L^q constant; the rate for all n and with a term o(n); "paper final, passed two independent paper audits".
14. Section 2: "if a term o(n) is admitted" (√x); new item with the second lower bound; normalized norm on the circle; *Origin*; the "expected bound" is false for the sup norm, for all n and without a factor; *Best known results now*.
15. Section 3: "first concluding remark" (two places); outline of the proof, items (2) and (3), growth condition; "In large parts of these classes" (two places); *Open*, first item; the paper is final, 18 pp. Reference Naz95.

## Not applied
Audit 1, optional 3, 4, 6; audit 2, O2, O3, O6 (reasons in STATUS.md). All fixes of both reports were applied.

## Corrected wording for the records

The sentences "between 2√x and the function above" and "it is not even known whether B(x) = O(x^c)" describe the case n → ∞ (or an inequality with a term o(n)). For the B of the theorem (all n, no error term) the first one is misleading and the second one is wrong: B(x) ≥ c/log(1/x), so B is not O(x^c). Every old text below occurs exactly once in the file on the branch. In `problems.yaml` the field is a single-quoted scalar, so apostrophes are doubled; the changed file was parsed.

### `problems.yaml` (entry N234)

- **L^q.** Replace

```text
The same holds for the L^q norms, 0 < q < ∞, with a constant that depends on q; this is an estimate of the kind that Nazarov asks for in the closing remark (i) of his preprint of 1995, with a weaker rate than on the circle (a rate linear in |E| is not possible on an interval).
```

  by

```text
The same holds for the L^q norms, 0 < q < ∞, with a constant that depends on q (with an absolute constant, if the norm over I∖E is normalized); this is an estimate of the kind that Nazarov asks for in the first concluding remark of his preprint of 1995, with a weaker rate than on the circle (a rate linear in |E| is not possible on an interval).
```

- **open.** Replace

```text
Open: the best order of B, between 2√x (Chebyshev polynomials) and the function above; it is not even known whether B(x) = O(x^c) for some c > 0; a linear rate for the value at the centre of an interval; complex exponents.
```

  by

```text
As a bound for all n at once, without an error term, this rate is optimal up to the factor (log log(1/x))²: B(x) ≥ c/log(1/x) is necessary, because of sums of about log(1/x) almost independent exponentials (in essence the second concluding remark of Nazarov''s preprint of 1995). For n ≤ c·|E|^{−1/3} the exponent C·n/log(1/|E|) is enough. Open: whether the factor (log log(1/x))² is necessary; for fixed x and n → ∞, or if a term o(n) is admitted as in the question, the best order, which lies between 2√x (Chebyshev polynomials) and the function above, and for which not even O(x^c) with some c > 0 is known; a linear rate for the value at the centre of an interval; complex exponents.
```

- **readers, paper.** Replace

```text
Two details that the answer does not need have had one reader so far: that this rate holds for small n without an error term, and the L^q form for small n. Paper small-exceptional-sets on the general theorem: draft, paper audits running; the two papers on the special cases are final
```

  by

```text
The paper small-exceptional-sets on the general theorem is final (18 pages, two independent paper audits, which also read again the rate for small n without an error term and the L^q form for small n); the two papers on the special cases are final
```

- **short_title.** Replace

```text
for all real frequencies, all measurable E and all n, also in L^q; the best order of B is open'
```

  by

```text
for all real frequencies, all measurable E and all n, also in L^q; the rate C(log log(1/x))²/log(1/x) is optimal up to (log log(1/x))² for all n at once, the best order for n → ∞ is open'
```


### `catalog/openness/W001_unsolved_page.md`

- **paper.** Replace

```text
paper `paper/small-exceptional-sets`, draft, paper audits running)
```

  by

```text
paper `paper/small-exceptional-sets`, final, two independent paper audits)
```

- **open.** Replace

```text
Still open: the best order of B, between 2√x and this function; the expected bound e^(A(n−1)√ε) is not proved.
```

  by

```text
As a bound for all n at once, without an error term, this rate is optimal up to the factor (log log(1/x))²: B(x) ≥ c/log(1/x) is necessary (in essence the second concluding remark of Nazarov's preprint of 1995). Still open: the best order with a term o(n), as in the question, between 2√x and this function. The expected bound e^(A(n−1)√ε) is false for the sup norm, if it is asked for all n at once and without a further factor; with a factor e^(o(n)) it is not proved.
```


### `catalog/openness/E1_uncertainty.md`

- **target.** Replace

```text
So the right target is e^{A(n−1)√ε}, a Remez-type bound for exponential sums; I found no proof of it for complex coefficients.
```

  by

```text
So the right target is e^{A(n−1)√ε}, a Remez-type bound for exponential sums; I found no proof of it for complex coefficients. (Addition of 29 December 2026: for q = ∞ this can be true only with a further factor such as a power of n, or for large n; for all n at once it contradicts the threshold μ ≤ e^{−const n} of remark (ii).)
```

- **update.** Replace

```text
The Remez-type rate √ε is not proved. Remark (ii) is not touched.
```

  by

```text
With the normalized norm over E the constant does not depend on q, and n can be replaced by n − 1; for q = 0 the exponent is linear in ε (`paper/small-exceptional-sets`, Proposition 8.3). For q = ∞ and all n at once the rate is optimal up to the factor (log log(1/ε))², because remark (ii) implies φ(ε) ≥ c/log(1/ε) (ibid., (1.6), with proof). The Remez-type rate √ε is not proved; for q = ∞ it is false for all n at once without a further factor. Remark (ii) for q = ∞ is carried over to the interval and to all real frequencies: the quotient of the norms stays bounded if ε ≤ e^(−const n) (ibid., Proposition 8.2), and the sums used for (1.6) show that a condition of this kind is necessary. For 2 < q < ∞ remark (ii) is not touched.
```


### `STATE.md`

- **state.** Replace

```text
Still open beyond the question: the best order of B. Two older papers can get a dated note (`INTEGRATION.md`, Section 4).
```

  by

```text
As a bound for all n the rate is optimal up to (log log(1/x))² (B(x) ≥ c/log(1/x) is necessary). Still open beyond the question: the best order for n → ∞, between 2√x and this function. Paper `small-exceptional-sets`: final, 18 pages. Two older papers can get a dated note (`INTEGRATION.md`, Section 4).
```


### `targets/small-exceptional-sets/AUDIT.md`

- **I4.** Replace

```text
With the new rate this step has been read by the integrator only.
```

  by

```text
With the new rate this step was read by the integrator and by both paper auditors.
```

- **archive.** Replace

```text
The Internet Archive refused access (error 429), so the two quotations from Nazarov's page and from his 1995 preprint were taken from the companion papers, where several readers compared them with the archived files.
```

  by

```text
The Internet Archive refused access (error 429), so the two quotations from Nazarov's page and from his 1995 preprint were taken from the companion papers. Both paper auditors opened the archived files later on the same day: the quotations are verbatim, and the TeX source of the paper of 1993 has Theorem 1.5 with A = 316.
```

- **open.** Replace

```text
The order of the best B, between 2√x and C(log log(1/x))²/log(1/x); a linear rate at the centre of the interval; complex exponents.
```

  by

```text
For all n at once, without an error term, the rate C(log log(1/x))²/log(1/x) is optimal up to the factor (log log(1/x))², because B(x) ≥ c/log(1/x) is necessary (found by both paper auditors; in essence the second concluding remark of Nazarov's preprint of 1995). Open: whether this factor is necessary; the best order for fixed x and n → ∞, between 2√x and the function above; a linear rate at the centre of the interval; complex exponents.
```

- **pending.** Replace

```text
Paper: two paper audits pending.
```

  by

```text
Paper: final (two paper audits, merged on 29 December 2026).
```


### `targets/small-exceptional-sets/INTEGRATION.md`

Sections 2, 3 and 7 contain the same sentences. As this file is a record of proposals, one dated note at the top is enough:

```text
Note, 29 December 2026: the paper is final. The sentences on the best order of B in Sections 2 and 3, and points 1 to 3 of Section 7, are superseded; see `paper/small-exceptional-sets/CHANGES_merge.md`.
```

### `PROGRESS.md` (new line)

```text
- 2026-12-29 19:14 PT — **N234: paper `small-exceptional-sets` final** (18 pages; two paper audits, ACCEPT WITH FIXES twice, merged). New in the merge: every B with sup_I|P| ≤ e^(B(|E|)n)·sup_(I∖E)|P| for all n satisfies B(x) ≥ c/log(1/x), so the rate C(log log(1/x))²/log(1/x) is optimal up to the factor (log log(1/x))² for all n at once (found by both auditors; in essence the second concluding remark of Nazarov's preprint of 1995). For n → ∞ and fixed x only 2√x is known from below. Also new: exponent Cn/log(1/|E|) for n ≤ c|E|^(−1/3); the L^q form with an absolute constant for normalized norms. Sheet N234 corrected: the bound e^(A(n−1)√ε), so far called "not proved", is false for the sup norm, for all n and without a factor.
```

### Generated lists

README.md, REPORT.md, OPEN_STATUS.md and CATALOG.md are built by `scripts/build_index.py`, `build_report.py`, `build_open_status.py` and `build_catalog.py`. On the branch README.md, REPORT.md and OPEN_STATUS.md still show N234 as partial; the scripts have to be run after the changes above.

### An older final paper (suggestion, not part of this merge)

`paper/turan-small-sets`, Section 1.2, formula (1.2), quotes Nazarov's theorem on the circle with the norms of the preprint of 1995. With these norms it is false for n = 1. The published paper has normalized norms. In the definition after (1.2) write $\|f\|_{L^q(H)}=(\frac1{\mu(H)}\int_H|f|^q\dd\mu)^{1/q}$ and $\|f\|_{L^0(H)}=\exp\frac1{\mu(H)}\int_H\log|f|\dd\mu$. Proposition 10.1 and its proof stay correct without any other change. The second paper quotes no formula.
