Curated by Paata Ivanisvili

# STATUS: "Turán's lemma for measurable sets: dense sets and widely spread frequencies", version 1.0

**Status: DRAFT, paper audit pending**

Version 1.0, 30 December 2026, 05:11 PT. Problem N129; it stays open, and the paper says so.

| | |
|---|---|
| Pages | 11, `amsart`, 11 references |
| md5 | `main.tex` 8afa7ca60105ac24918c3c3defb7999d (the md5 of the PDF changes with every build) |
| Build | `TZ=America/Los_Angeles nice -n 10 pdflatex -interaction=nonstopmode main.tex`, four runs; no undefined references, no overfull boxes |
| Sources | `targets/turan-constant-four-C2/`: `constructor_C2.md` 9abe8be75f7151be84743677c29c901d, `audit_hostile_C2.md` c4932ad3977a86e8f782d5875292b8cd, `blind_reconstruction_C2.md` 988a27bff52607e1f166b27b8c942cef; `targets/turan-constant-four-P/audit_hostile_P.md` (Section 6, item 6) |
| Companion | `paper/turan-constant-four-lists` (lines M and P) |

## Content and origin of the proofs

| Statement | In the targets | Checks |
|---|---|---|
| Theorem 1.1, base e^b with b > β(δ) | Theorem H has b > max(C_0, (log 2)/δ), C_0 = 1.278… | Theorem H: hostile VALID, blind PROVED. **Stronger form, two changes.** (1) C_0 is removed by a mean over the scales: Section 8 of the hostile report, read and written again by the integrator. (Constructor C has the statement for b > (log 2)/δ in a later text, md5 190745438e52d6ad7b6adfbbe12f53a5, Section A. The checks of that text were not finished when this version was written.) (2) **(log 2)/δ is replaced by β(δ) ≤ log(2/δ): Lemma 2.3(b), found by the integrator, no second reader yet** |
| Corollary 1.2 | contains Corollary H2 (relative density 0.55) | consequence of Theorem 1.1. Corollary H2 itself has both checks |
| Theorem 1.3 | item 6 in Section 6 of the hostile report on P (there for a fixed ratio, with numbers that depend on it) | **one proof, read by the integrator; with Lemma 2.3(b) it holds for all measurable sets with absolute θ and K. No second reader yet.** Corollary E1 of the later text (see the row above) has a constant smaller than 4 for lists of the same kind (with other numbers θ and K), with another proof; if its checks are positive, this is an independent check of a weaker form |
| Theorem 1.4 | Theorem L2, factor n^4 | blind C2, Section 10 (factor n²); the number 3.65 is from the same computation |
| Theorem 1.5 | Theorem L, constant 2 | blind C2, Section 9 (constant √2) |
| Proposition 5.2, Corollary 5.3 | Proposition 8.1, Corollary 8.2 | both checks; form of the error term from the hostile audit |
| Lemmas 2.1, 2.2, 2.5, Section 3 | Lemmas 2.1, 2.2, 3.1–3.3 | blind C2, Sections 2 and 3 |

Not in the paper: Corollary H1 (it is contained in `paper/small-exceptional-sets`, Theorem 1.1), Lemmas 6.1 and 7.1 (no theorem uses them; both are proved in the target).

**Second reading by the same reader.** When the text was complete, the integrator read Sections 1 to 5 again, line by line, with all constants. No error was found. This does not replace an independent check.

## Points that a paper auditor should attack

1. **Lemma 2.3(b)**: the majorant H of (log abs(ζ) − T)^+ in the half-plane Re ζ > 1, the inequality (2.4), Harnack's inequality, the value H(2) = δ(β(δ) − T), the order of the constants.
2. **Section 4**: order of the constants (1)–(7); e_{j+1} = a_j; one sequence of steps for all scales; the mean over the block with at most 2m' zeros.
3. **Theorem 1.3**: the stopping index, the count m'+1 ≤ θn, lists with multiplicities.
4. Lemma 2.2(b): gradient of the Poisson kernel, zeros on the unit circle.
5. Proposition 3.5: order of the constants R, ε', h.
6. Section 1.3(b): is the example compatible with Theorem 1.1? (cot(πδ/4) < e^{β(δ)} for δ < 1.)

`code/constants.py` checks the decimal constants. `targets/turan-constant-four-C2/code_integration/check_step.py` tests Lemma 2.3(b) with 6000 random sums: the excess over β(δ) is at most 0.017 for S/m ≥ 100 and 0.002 for S/m ≥ 1000. This is evidence only.
