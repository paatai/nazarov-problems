Curated by Paata Ivanisvili

# STATUS — paper/zygmund-exponent-one

Status: DRAFT, paper audit pending

Version 1.1, 29 December 2026, 21:37 PT. "The exponent in Nazarov's quantitative Zygmund theorem". 24 pages, 18 references, `amsart`. Problem N133 (P005-Q4), target `targets/zygmund-exponent-7`.

| File | md5 |
|---|---|
| `main.tex` | `677f24e87d07c48917a70844d8fa14c9` |

Main results: Theorem 1.1, log C(E,Λ) ≤ C·(R/|E|)·log^17(2eR/|E|); Theorem 1.3, small values and log^s for s < 1; Theorem 1.4, the local theorem with log^14(en).

## Which proof of the local theorem, and why

Sections 4 to 7 contain Theorem LF of the blind reader local_3. Compared with version A (the text of version 1.0 of this paper): the same two theorems of Nazarov are used, but no Phragmén–Lindelöf argument and no zeros of analytic functions; there is one kind of step and one jump in place of steep and flat steps; the result is better (log^14, so log^17 in Theorem 1.1, in place of log^17 and log^20). It is not shorter: 11.6 pages here against 9.8 pages for version A with its auxiliary lemmas. Both have a final hostile audit without a gap. Version A is typeset as `targets/zygmund-exponent-7/local_theorem_proof_A.pdf` (11 pages). Versions A, B and C are described in Section 11.1.

## Sources

| Part of the paper | Source (in `targets/zygmund-exponent-7`) | State of the checks |
|---|---|---|
| Sections 4 to 7, Theorem 1.4 | `blind_reconstruction_local.md` (md5 aa3764bd8f3c83715944a6a99040090f) | hostile audit FINAL, VALID, no gap (`audit_hostile_LF.md`, md5 bafa40b348efee5b5969eed7cdf6f08b); read completely by the integrator |
| Section 3 (reduction), Section 9 (small values) | `constructor_A.md`, Parts I, III.0, Section 4 | hostile audit VALID; blind reconstruction, level 1 |
| Proposition 8.1(i) (the term n·rho) | `constructor_A.md`, Section 4 | the same two checks |
| Section 8.1, Step 1 | `paper/zygmund-exponent`, Section 6 | two paper audits |
| s = 1 in Theorem 1.3 | `paper/log-integrability-spectra`, Theorem 1 (quoted) | two paper audits |

## Seen by ONE reader only (the integrator)

1. **Theorem 1.5 (Section 10), exponent 2/q for differences forming a Λ(q)-set.** Found by the auditor of the reduction, who is also the integrator.
2. **Proposition 1.2 (Section 8.1, Steps 2 and 3): one spectrum for all measures m.** Checked by a program for the first nine blocks (`code_integrator/check_new_statements.py`).
3. **Proposition 8.1(ii): a logarithm is needed for the supremum.** The example is from `comparison_B.md` (C2); the proof with weak convergence is written here.
4. The range of φ in Havin's question (Section 9, a > 18).

**Disclosure.** The integrator is also the hostile auditor of the reduction (Section 3). The paper auditors should be other readers.

## Differences from the audited text of Theorem LF

- The fixes F1 to F7 of its audit are built in. F1: Lemma 6.1 requires that no other frequency lies near the convex hull of S. F2: remarks on the constant term and on the order of C_3 and c_*. F4: positive parts in (7.15). F6: order of the constants after (7.2).
- Notation: ℓ for log(en), γ for c_3, m for the degree, M for the number of levels, V for the exceptional set, capital G for groups.
- Proposition 4.3 is stated for a union of intervals of equal length without a common grid; only this is used.
- Lemma 7.1, Step 3: the centres of the cells lie in B(r_3+2h) in place of B(r_3+h).
- The two quoted theorems were compared with the source text of Nazarov 1993: Theorem 1.5 (constant 316) and Theorem 2.2 (130·e^{66μ(E)μ(Σ)}).

## Points that a paper auditor should attack

1. Section 10: the list of the places where n = R/ν was used. Is it complete?
2. Lemmas 3.6 and 3.7: the space V depends on all shifts; averaging of Gram determinants.
3. Proposition 4.3: the two types of cells, the measure that is lost, the average of the losses.
4. Lemma 5.2: the splitting of k^{k/α}; the choice of c_* after C_3.
5. Lemma 5.3: the set Σ_2, multiplicities, uniformity for n ≥ 3.
6. Lemma 7.1: the order of c_8, c_7, C_8, n_0; Step 6 (charged frequencies); Step 9 (K_+ ≤ eK_-).
7. Lemma 7.2: the supremum of the set R is attained; the case N_* < 1.
8. Section 7.4: the sum (7.15), above all the last scale.
9. Credits: Section 1.4 and Section 11.1.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes.
