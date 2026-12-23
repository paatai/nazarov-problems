Curated by Paata Ivanisvili

# Paper audit 1: `paper/jacobi-higher-order-szego` (problem N149)

Tuesday 22 December 2026, 07:46–08:10 PT. Independent of audit 2; its files were not opened.

**Version.** I read `main.tex` 8921fe9f5256b7a3716352ece6083cfa line by line. During the audit it was replaced (07:58 PT) by 155dfc95156e87b18ca1ab3b9e3814f7. I compared the two versions line by line and audited all changes. Everything below, and `fixes.diff`, refers to **155dfc95156e87b18ca1ab3b9e3814f7** (23 pages; compiles without warnings).

## Verdict: ACCEPT WITH FIXES — 0 FATAL, 0 MAJOR, 7 MINOR

All statements are correct as printed, and all proofs are complete. The fixes concern wording, credits and notation. `code_audit1/fixes.diff` (md5 ea33976316513b0ae68d5d37f9cf09b3) contains all of them; tested with `patch -p1` on a copy: 23 pages, no warnings.

## 1. Statements and proofs

"Derived" means: I derived the statement and every formula of its proof again by hand from the text. Own code is in `code_audit1/`; nothing is taken from `code/`.

| Statement | Verdict | How checked |
|---|---|---|
| Lemma 2.1, (2.2)–(2.4) | correct, complete | derived; (2.2) compared with NPVY, Theorem 1.4, (10), Corollary 2.3 |
| Lemma 2.2 | correct, complete | derived (Φ' as Cauchy transform, Thouless formula) |
| Lemma 2.3 | correct, complete | derived, with both Beta integrals for the constant 5/128 (it is the same on both sides of ±2) |
| Lemma 2.4 | correct, complete | derived; (2.11) verified symbolically; discriminant = trace and evenness to 50 digits |
| Lemma 2.5, (2.15), (2.16) | correct, complete | derived |
| Lemma 2.6 (cubic symbol; **new proof**) | correct, complete | derived; ⟨T_3⟩ computed directly from energies for three sets of frequencies, without using the evenness argument, also for A that is not even: agreement to all printed digits |
| Lemmas 2.7, 2.8 | correct, complete | derived, all cases with a frequency ±1; numerical test of the linear part with zeros at 2 and at an interior point |
| Proposition 3.1, Theorem 1(a) | correct, complete | derived; ideal membership of s^± confirmed exactly (Gröbner bases) for nine weights, with zeros at ±2 of order 2 and 4 |
| Lemma 4.2 (**new proof**) | correct, complete | derived: Step 1 (all constants), Step 2 (density of rational points in the rational affine subspace; the resonances of length ≤ 4 are the same) |
| Lemma 4.3 (**new certificate**) | correct, complete | see Section 2 |
| Corollary 4.4 | correct, complete | derived |
| Lemma 4.5 | correct, complete | derived: the three local ideals, the symbols in cases (i)–(iii), Σs_i⁵ = (5/2)s_1s_2s_3Σs_i², the sign at −1. Numerical test of the limit functional with waves at 1, −1 and an interior point; it confirms the sign of the V_{−1} part of the cross term, which `check_formulas.py` does not test |
| Proposition 4.1, Theorem 1(b) | correct, complete | derived; order of the choices (ε, then δ) is right |
| Lemma 5.1 (**new proof of (a)**), Theorem 2 (**J' = J(α)**) | correct, complete | derived. Numerically (10⁶ sites, averaged partial sums): slope in log n equals κ_0/2 for J (0.1757, 0.0625, 0.4108 against 0.1755, 0.0625, 0.4103) and tends to 0 for J' |
| Section 6, Theorem 3 | correct, complete | derived line by line: walks in Lemma 6.1, Lemma 6.2, the exponents in Lemma 6.3, signs in Step 2 of Proposition 6.5, Steps 1–3; H_A = Q/2 to 50 digits; the factor 1/2: energy ~ r⁴/2 for c = 0, 1 and O(r⁶) for c = 1/2 |
| Section 7, Theorem 4, Propositions 7.2, 7.3 | correct, complete | derived |
| Lemma 8.1 | correct, complete | derived, with the cancellation of the terms that only shift the gap; numerically the error is O(t⁵) for a non-critical part of size t³, period 18, six critical indices |
| Lemmas 8.2, 8.4, Proposition 8.3, Theorem 5 | correct, complete | derived (exponents 8, 8/3, 8/5; Bezout step; Chinese remainder step; real parts of β) |
| Theorem 6 | correct, complete | derived; energies of the periodic models scale as claimed in (a) and (b) |
| **Remark 1.1** (Theorem 6 without upper bounds; one earlier check only) | **proof in Section 9 complete and correct in this generality** | (9.1) and (9.2) hold for all multiplicities; the only places where multiplicities enter are 2m_l+2 ≥ 8 in (a), 2m_0+2 ≥ 8 and 2m_l+2 ≥ 6 in (b). Tested for μ(x_0) = 8 at θ_0 = 2π/7, 2π/5 and for (μ(2), μ(x_0)) = (4, 6), (6, 4) |

The examples after Theorems 2, 3, 5 and 6, the case of equal multiplicities, and the comparison with Yan's sequence (rotation by π/4 and a constant phase; s = 3/20) are right.

## 2. The exact certificate (Lemma 4.3)

Repeated with own code (`certificate_own.py`), by a different route: the partial derivatives of γ come from the Jacobian of (s,τ) ↦ (u,p), not from Euler's identity. The polynomial R is the one in (4.3). By Sturm's theorem R has no zero in [−1,1], and R(0) = 551; its minimum there is 335.76…. The Bernstein coefficients agree with the paper (smallest: 2603/6 and 31331/105 > 298). The remark on the KdV equation is right: the densities agree up to a derivative, and the functional is conserved for V_t = 6VV_x − V_xxx.

## 3. Citations

*Opened at the statements used:* NPVY (arXiv v3: Definition 1.1, Theorem 1.4, (9)–(11), Corollary 2.3, Theorem 6.4, Lemma 6.8, the quotation in Section 6.3), Lukic 2011 (Theorem 1.2), 2013 (Conjectures 1.1, 1.2, Theorem 1.3, Corollary 1.4, the last paragraph of Section 1), 2016 (Theorem 1.1, the remarks on test sequences), Golinskii–Zlatoš (Theorem 1.4), Breuer–Simon–Zeitouni (Theorems 7.1, 9.1), Killip–Simon (Theorem 1; for J in the class 𝒥 its conditions (1) and (2) say Λ_1(J) < ∞, because F_1(y) ≍ |y∓2|^{3/2}), Simon–Zlatoš (abstract, which states both results), Yan 2018 (Theorem 4), Yan 2026 (Theorem 1.1), Gamboa–Nagel–Rouault (abstract). They contain what the paper says, with the hypotheses it states.

*Bibliographic data* of all journal articles agree with Crossref, including the new entry Kupin 2003.

*Not accessible to me:* Laptev–Naboko–Safronov, Kupin 2003, 2004, 2005, Safronov 2004, Denisov 2004, Simon's books, Teschl's book. The wording agrees with the hostile audits of the targets, whose authors opened the articles. Only Denisov's theorem, Rakhmanov's theorem and standard facts on periodic matrices are used in proofs. The Geronimus relations (1.7) are checked by the identity (2.11), and for q_0, p_1 by a direct computation of moments.

## 4. Issues (all MINOR; exact text in `fixes.diff`)

1. **Abstract.** "pieces that oscillate at the zeros of A": the points 0 and π are always critical, also if A(±2) ≠ 0. New: "at the zeros of A and at ±2".
2. **Section 1.4, last sentence on Jacobi matrices.** Theorem 1.2 of Lukic 2011 gives a finite set that contains all exceptional energies; it does not say that ±(x_0²−2) occur. New: "are possible exceptional energies". The same energies are in Janas–Simonov (Studia Math. 201 (2010)), who treat c sin(2ωn+δ)/n^γ with 1/3 < γ < 1/2; the sheet cites them, the paper does not. Reference added.
3. **Section 1.4, unit circle.** Two credits of the sheet are missing. For one critical point the other implication is claimed for all multiplicities by D. Piao, arXiv:2605.06722 (May 2026, unrefereed; I did not check the proof). Conditional equivalences are in Z. Du, arXiv:2312.01323 (for example Theorem 4.19 for multiplicities 2, 1 and Theorem 5.12 for the roots of unity). One sentence for each. No claim of novelty in the paper is affected.
4. **Section 1.3.** Rakhmanov's theorem has no reference. New: Chapter 9 of Simon's book, Part 2 (chapter number from memory; please confirm).
5. **Section 4.4, after (4.10).** The estimate of the terms with several factors B_ζ also uses the bounds for B_ζ from the paragraph before. New: "by the bounds for B_ζ, (4.10) and (4.4)".
6. **Lemma 6.3.** The auxiliary sequence is called π, which is also the number π in the paper. Renamed to ϖ in the lemma and its proof.
7. **Preamble.** The operator name `\arcosh` is never used. Removed.

The version 8921fe9f listed Theorem 5 in Section 10, item 4, for weights with a zero of multiplicity at least 4 at ±2, although Theorem 5 assumes μ(±2) ≤ 2. This is corrected in 155dfc95.

## 5. Style

Author line, `pdfauthor` and the Acknowledgments sentence are exact. No other tools, companies or addresses are mentioned. All bibliography items are cited, all citations have an entry, there are no undefined references. The abstract and the introduction claim nothing beyond the theorems, apart from issue 1; novelty is claimed with "as far as we know". The main question is said to be open wherever it matters.

## 6. Files in `code_audit1/`

`fixes.diff`; `certificate_own.py` (exact); `ideal_check.py` (exact); `formulas_own.py`, `limit_functionals.py`, `theorem2_growth.py`, `remark11.py` (numerical evidence); outputs in the `.txt` files.
