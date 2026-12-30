Curated by Paata Ivanisvili

# STATUS: paper/zygmund-union-few-scales

Status: DRAFT, paper audit pending.

Version 1.0, 29 December 2026, 20:33 PT. "Zygmund's inequality for unions of spectra: large multiplicities at few scales". 14 pages, 10 references, `amsart`. Problem N132 (stays PARTIAL). Target `targets/union-two-spectra-3`.

| File | md5 |
|---|---|
| `main.tex` | `d7171b6b8df315721cd0922f6f9964e3` |
| `main.pdf` | `6b63f47e2101811aad179319dc4281af` (contains a time stamp, changes with every build) |

Sources: `constructor_A.md` md5 `bb04d89b0716c67e99ab6e51ac805822`; hostile audit A md5 `60408244d5793c13407d99ee465a5939`; blind reconstruction (level 1) md5 `e65ebb6050fb643c8104aaab32da276a`.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull boxes; auxiliary files removed.

**General pairs: the question stays open for mu(E) <= 1/2.** Theorem 1.3 (threshold 1/3) has the hypothesis min(M(k),M(-k)) <= R for all k >= 1.

## How often the statements were checked
"H" = hostile audit A of the target, "R" = blind reader (level 1, own proofs), "W" = writer of the paper. **W and H are the same reader**, so W is no independent check.

| Statement | Source of the proof | Checked by |
|---|---|---|
| Theorem 1.1, Corollary 1.2 | constructor; order of the constants (Proposition 5.1) written out by W | H, R (own proof), W |
| Theorem 1.3, Proposition 6.1 | constructor | H, R (own proof), W |
| Lemma 2.2 (reduction) | blind reader, Lemma 1; other proof: `paper/zygmund-union-large-sets`, Section 2.2 | R, W |
| Lemma 3.1, 3.2 | constructor | H, R, W |
| Lemmas 4.1, 4.2 | constructor's Lemma J, written with quantifiers in place of sequences (audit, 2.1) | H; R has another proof (Fejer kernels, Theorem U); W |
| Propositions 7.1, 7.2 | constructor | H, R (own proof), W |
| Theorem 8.1 | blind reader, S6: shorter, no Gauss sums | R, W; the constructor's other proof: H |
| Remark 8.2 | W | **W only** |
| Proposition 8.3 (indicator functions) | addition of the auditor (audit, 2.6) | **W only** |
| Proposition 8.4 | blind reader, S7, simplified by W; the condition #V_i = #U_i = (#K)^(1/2) of the audited statement is dropped | audited form: H, R; form of the paper: **W only** |
| Proposition 8.5 | constructor's Lemma E; (b) only for m <= 1/2 | H, R, W |

Not in the paper: Lemma A of the target (its hypothesis (ARITH) is false for every R, so it has no consequence), Proposition D (not used), the explicit bound for separated spectra in the audit (no work on constants).

## Points that a paper auditor should attack
1. Lemma 2.2: the function d(m), the choice of a, b, c, delta, and that d(c) = d_0 excludes the space of dimension d_0 + 1.
2. Lemma 4.1: the measure of E', the bounds for the Poisson kernel, W real; that nothing depends on W and on the shape of E.
3. Lemma 4.2: the order (4.3); the number of intervals drops by one; the case without negative frequencies.
4. Proposition 5.1: the numbers beta_j, s_j; orientation of k = lambda' - lambda; that no condition on k > 0 is used.
5. Proposition 6.1 where |g| > 1/2. Theorem 1.3: only one of the factors g^(k), g^(-k) is small.
6. Proposition 7.2: c(m) is chosen before R, delta, Y.
7. Theorem 8.1, Steps 2-4. `code/check_theorem_8_1.py` checks Steps 2, 3 exactly for p <= 17.
8. **Proposition 8.3, Remark 8.2 and the stronger form of Proposition 8.4: nobody except the writer has read them.**
9. Literature: Fournier 1973, Theorem 6, was read only in a scan with a gap in the statement (dependence of K on E) and without the proof. Is there an older uniform bound for separated spectra?
