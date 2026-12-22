Curated by Paata Ivanisvili

# Status — paper/p-harmonic-relaxation-times

Status: draft 1, before the paper audits

- Title: *Sharp worst-case bounds for asynchronous ℓ^p-relaxation with boundary values*; 17 pages, 5 references. Draft of 22 December 2026, 00:21 PT.
- Problem N218: Amir–Nazarov–Peres, arXiv:2508.19411, Section 6, Question 6.2 and the conjecture after it (quoted in Section 1.1).
- Target: `targets/p-harmonic-relaxation-2`. It is recorded as solved, see its `AUDIT.md` and the sheet.

| file | md5 |
|---|---|
| `main.tex` | e7c52376806a235f55862aaf0dee72e6 |
| `main.pdf` (17 pages) | c7297d7097e4b0c443e9d9ef7dccf7cf |
| source `constructor_A.md` (Theorems 1–6, with errata) | d121718257e50b627bca130cbde1756e |
| source `constructor_A2.md` (Theorems 7, 8) | 71ae8a512cd76dc30a86b489b926ca4d |
| source `audit_hostile_A.md` | c8dcc6d980719e44c036487e2cc613ed |
| source `blind_reconstruction_A.md` | db0f280999e414471d73367a56ee0d54 |
| source `blind_reconstruction_A2.md` | 0f8a28f6583881cdf8ffced14ceec7d7 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The md5 of the PDF changes with every build. No git command that writes was run.

## Statements and their checks

Two independent checks of the statement (hostile audit and blind reconstruction), as in `AUDIT.md`:
- Theorem 1: p ≥ 2, upper bound C_p n³D^{θ_p} log(1/ε) ≤ C_p n^{β_p} log(1/ε). This is the conjecture for p > 2.
- Theorem 2: 1 < p < 2, upper bound with ε^{−(2−p)/(p−1)}; with log(1/ε) if the boundary values are constant.
- Theorem 3: lower bounds. (a) every p > 1 and every order of the updates; (b) a path, random order; (c) 1 < p < 2, every order.
- Theorem 4: p = 2, every graph.
- Theorem 5: every order, counted in sweeps.
- Theorem 6: consensus without log n, with the average degree.

**Not covered by two checks.** Each of these has a complete proof in the paper and has to be read line by line:
1. Proposition 8.3 (a path, *every* order, τ ≥ c n³ log(1/ε)): only the hostile audit, Section 9A. It is not on the sheet. The introduction refers to it once, after Theorem 5.
2. Remark 6.2 (synchronous updates): in neither report. Short proof in the remark.
3. Remark 7.3 (the constant of Theorem 1 is bounded for p in compact subsets of [2,∞)): only here.
4. Remark 4.2 (the power of n in Proposition 4.1 is optimal) and Remark 11.1 (multiple edges).
5. The sentences "the dependence on D cannot be improved" (after Theorem 3) and "right order in n and D" (after Theorem 6) use the lower bounds of Gan–Peres–Zuo, Theorem 1.3, and Amir–Nazarov–Peres, Theorem 1.9. Those graphs have at most N vertices and average degree at most D. Together with our upper bounds this forces n ≥ cN and, for p < 3, D ≥ c times the given value.

## Deviations from the reports
- The proof of Theorem 1 combines both proofs: counting lemma by ordering the vertices (Lemma 3.1, blind reconstruction; no special case p = 3); descending chain and Doob's inequality (Section 4, constructor); averaging lemma and exponential moments (Section 7, blind reconstruction).
- **Proposition 7.2 is new in form.** The expectations e_t(u) are compared at every single update. The blind reconstruction uses blocks of Cn updates, the constructor a different argument. No report contains this version.
- Theorem 3(a) and (c): clique lemmas of `constructor_A2.md`. Theorem 3(b): first eigenfunction, blind reconstruction.
- Theorem 4: upper bound by the dual random walk (blind reconstruction), lower bound by the constructor's supermartingale argument.
- Theorem 6: constructor, with the average degree (hostile audit, Section 9C).

## Corrections of the hostile audit
All are included: 0 < ε ≤ 1/2 in Theorem 5; "simple" graphs, with the reason (Remark 11.1); definition of a sweep; the range of ε in the source (after the quotation); credit to Gan–Peres–Zuo for Theorem 3(c), for the lower bound in Theorem 4 and for the result at fixed ε; dependence of the constants on p (Remark 7.3).

## What a referee should check first
1. Proposition 7.2, with Lemma 7.1: the weights q_{u,v} must not depend on f_t, and κ must not depend on the graph, on λ or on δ. The union bound needs δ/λ ≥ 4n², see (6.2).
2. Proposition 4.1, Step 5: the bound (4.15) for the upper ends by Doob's inequality, and the use of Lemma 3.1 for the classes S_j.
3. Lemma 3.1: vertices with equal values of F.
4. Proposition 4.1, Step 2, and Proposition 5.1, Step 1: the bounds must not depend on the number of boundary neighbours.
5. Theorem 3(a) for ε close to 1, where t ≥ n is used; Theorem 3(c), recursion (8.2).
6. Proposition 8.3 and Remark 6.2 (see above).
7. Section 1.3: credits and theorem numbers in arXiv:2512.05424v2 and arXiv:2508.19411v1; the sentence that Theorems 1–4 answer the four questions in Section 9 of `paper/lp-boundary`. The sentence on what is new is based on a search in arXiv and Crossref; two citation indexes could not be used (rate limits).

## Numerical evidence (not used in any proof, not mentioned in the paper)
Lemma 3.1: largest quotient found 1.01 (the constant is 8). Lemma 7.1: κ = 6 was enough in all trials for p between 1.2 and 6. Path with a greedy order: τ ≥ 0.35 n³ log(1/ε) for n ≤ 30. Exact simulations of the dynamics: `targets/p-harmonic-relaxation-2/code_audit_A/`.

## After the audits
- Add `p-harmonic-relaxation-times` to `papers` of N218 in `problems.yaml`, and mention the paper on the sheet.
- The earlier paper `paper/lp-boundary` was not changed. It still calls the conjecture open: `main.tex` lines 48, 152, 154, 396, 406 (Problem 6.1), 694 (last sentence) and 767–783 (four open problems, answered by Theorems 1–4); its `STATUS.md`, lines 13 and 16; `catalog/papers/P142.md`, line 44.
