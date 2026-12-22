Curated by Paata Ivanisvili

# STATUS — paper/semi-one-sided-extremal

**Status: draft 1, before the paper audits.** Tuesday 22 December 2026, 13:06 PT.

- Title: "An extremal problem for functions without zeros and Nazarov's semi-one-sided uniqueness theorem". 14 pages, `amsart`.
- Problem N134 (Nazarov's question whether the logarithm in Theorem 2.4 of his 1993 paper is needed). The question stays open. The paper contains items (9) and (10) of the
  sheet and the results on extremal measures (`targets/semi-one-sided-maximizers/`), which are not in `paper/semi-one-sided` (version 4). Why a new paper and not version 5:
  version 4 is final and has 32 pages, and the new results are about an extremal problem on the circle and have their own main open problem (Conjecture 1).
- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, warnings, undefined references, overfull or underfull boxes.
  Auxiliary files removed. The disclosure sentence occurs exactly once.

| File | md5 |
|---|---|
| `main.tex` | e5b3421d9b5d2718e24f0cbd5873a8e8 |
| `main.pdf` (14 pages) | fd86d652d5f4ec932511927a250391a4 |
| `code/verify_examples.py`, `.out` | 04c5e5b9ceda5f7f49f2f9f653d3afe9, e32aa3f751e1a48c92541fc140e77f92 |

`code/verify_examples.py` (about 50 seconds) checks the four examples of Proposition 1.4: (a) and (d) in exact rational arithmetic, (b) and (c) in ball arithmetic.

## Sources and checks
Abbreviations: S5 = `targets/semi-one-sided-5`, S6 = `targets/semi-one-sided-6`, Sm = `targets/semi-one-sided-maximizers`. "Both" = hostile audit and blind reconstruction VALID.

| Statement in the paper | Source | Checks |
|---|---|---|
| Theorem A (quoted) | `paper/semi-one-sided` (version 4), Proposition 8.1(c) | paper final |
| Theorem 1 | S5 A, Theorem 1; sheet (9)(a) | both |
| Conjecture 1, inequality (1.3), its cases of equality | S5 A; sheet (9)(b) | both |
| Theorem 2(a) | S5 A, Theorem 2 | both |
| Theorem 2(b) | sheet (9)(b); proof of the sheet | both, with different proofs |
| Theorem 2(c) | S5: audit A, Section 5; blind A, 8.3(b)(iv) | both |
| Lemmas 2.2(d), 2.3 | S5 A, Proposition 3; proof of the blind reconstruction (both signs of ε, no smoothing) | both |
| Theorem 3(a), (b) | Sm A, Theorem 1, Proposition 2; proof of the blind reconstruction | both |
| Theorem 3(c) | Sm A, Proposition 4, Corollary 5(ii) | both; the proof of the identity (1.4) is written by the writer, see below |
| Corollary 1.1(a) | condition with Ψ_n: S5 audit A (4′) and blind A (Proposition 8); with Λ: S5 audit A2 (6′) and the recorder's reading; both on the sheet, (9)(d) | two readers each |
| Corollary 1.1(b) | Sm A, Corollary 3(iii) | both |
| Theorem 4, Corollary 1.2 | S6 A, Theorems 1, 4, Corollaries 3, 5 with #W instead of w+1 (S6 audit A, 8.1; blind A, Remark A); proof of the blind reconstruction | both |
| Theorem 5, first part | S5 A2, Corollary 5.1 | both; the proof is written directly for Laguerre polynomials, see below |
| Theorem 5, K = {1,…,n−1,k} | S5 audit A2, Proposition C (read by the recorder); the inequality L_d(a)² ≤ ∫_a^∞L_d²e^{a−s}ds also in S5 blind A, 8.3(b)(iii) | two readers |
| Proposition 1.3 and the example for k = 3 | Sm A2, Proposition 7, Remark 8 (hypothesis only for extremal measures: second form of Proposition 6(a) there) | both (audit A2 12:35 PT; blind A2, file of 12:56 PT); not yet recorded |
| Proposition 1.4(a) | S5 | three independent counterexamples |
| Proposition 1.4(b) | S5 audit A2; recomputed by the recorder and by the program of the paper | two readers |
| Proposition 1.4(c) | S5 A2; confirmed by audit A2 and blind A2 | both |
| Proposition 1.4(d) | Sm blind A2 (exact example); the audit A2 has another example for the same K | both |

**Checks by the writer:** random tests of Theorem 2(b), Theorem 3(c), formula (2.1), Theorem 4 (with W and J as stated), formula (8.1) and the inequality at the end of
Theorem 5; no violation.

## Deviations from the reports
1. *Theorem 3(c), identity (1.4).* Neither report has this proof in full (the audit mentions it as a second proof): compare two computations of the derivative at r = 1 of the cost for
   the Fourier coefficients r^q\hat\mu(q).
2. *Theorem 5.* The flow for general measures (S5 A2, Proposition 5) is not in the paper, because its hypothesis fails for general measures. For point masses it is derived
   from scratch in L²([a,∞),e^{a−s}ds): differentiate the orthonormal polynomials with respect to the endpoint a.
3. *Theorem 4* is stated without the near block [1,L] of S6 and with R(η) instead of min(q,R(η)).
4. The first form of the exact formula (with V instead of U) and the equivalence in Sm A, Corollary 3(i), are left out.

*Left out although verified:* Sm A2, Proposition 9 (a Laguerre identity) and Remark 10, not needed. *Left out because only one reader checked them:* Conjecture 1 for K = {k},
k ≤ 7 (S5 audit A, Proposition A); the unboundedness of ∫|v|²dμ̄ for fixed mass (S5 audit A2, Proposition B); Theorem J and Lemma 8.2 of S6 audit A, a new case of the question
itself; the remarks of Sm audit A, Sections 3 and 5. If Theorem J is confirmed by a second reader, it should be added here or in a new version of `paper/semi-one-sided`.

## Points a referee should check first
1. Theorem 3(a): the right derivative of the maximum ((5.2), (5.3)), the case M = 0, and the passage from the right derivative to the integral.
2. Theorem 3(c): the comparison of the two derivatives at r = 1 (deviation 1), and the comparison with J_0, whose weight ω is not integrable at 0.
3. Theorem 5: formula (7.3), where the inner product depends on a, and the last zero argument; the sets {1,…,n−1,k}.
4. Theorem 4: the combined form with a general set W and long clusters J, and the count of the factors E.
5. Proposition 1.4(b), (c): the data in the program and the text.
6. Theorem A against Proposition 8.1(c) of `paper/semi-one-sided`, version 4.
7. Credits: of Bondon 2005, Franke 1985 and Moklyachuk–Sidei 2015 only the abstracts were read, and Rogosinski's theorem is cited after the reports, not from the original.
   The preprint arXiv:2612.21364 was not checked (this is said in the text).

## Source reports (md5)
S5: constructor_A 66daa992f71c400f6029ebe323692742, constructor_A2 a0df0bdf77ca7076fa0b05fe0dec267e, audit_hostile_A 764dbfe644e1dd72fe5b6670e7ae6c58,
audit_hostile_A2 1e9f1633b28a4806a4261e62a3d61fda, blind_reconstruction_A be4e613792aaa273354d69bfeddb44a2, blind_reconstruction_A2 987506c4ae3339746231fc06ea9d7d39.
S6: constructor_A 994ddeb735f0bb811fb7cb9cdec51bd4, audit_hostile_A 8179ddde2dcddebd2d0aaf896bc7767f, blind_reconstruction_A ad5242b292d23d02efccc67222a5dc0f.
Sm: constructor_A 294025f1d9096a32c4ebd4f546150f43, constructor_A2 1f855cd8f7175a50efd41a9535328387, audit_hostile_A 4c813d57bcc6cc12a6799f7d53a98ebd,
audit_hostile_A2 df952f26bc77f20d10c432e9e2f78203, blind_reconstruction_A dcc92ccca937d8208e6f6e1dd2784050, blind_reconstruction_A2 799301bb5627b67e5d535c637e1d5bc9.
