Curated by Paata Ivanisvili

# STATUS — paper/bang-degree

**Status: draft 1, before the paper audits** (22 December 2026, 03:20 PT).

- Title: "On the Bang degree of smooth functions: polynomials, arithmetic operations and changes of variable". 18 pages, `amsart`.
- Problems: N143, N144, N145. Targets: `targets/bang-degree`, `targets/bang-degree-2`. Source of the questions: Nazarov, Sodin, Volberg, Math. Scand. 95 (2004), 59–79, Section 1, p. 63
  (arXiv v2, p. 5). The passage is quoted in full in Section 1.1 (read in the journal version). It fixes no class and no normalization; the paper says so.
- Files:

| File | md5 |
|---|---|
| `main.tex` (798 lines) | 25cb1e3b4424744bcee4ff489ff06f37 |
| `main.pdf` (18 pages) | afa8e2acd4ad1dc14a47bb229c603882 |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Sources of the proofs

| File | md5 |
|---|---|
| `targets/bang-degree/constructor_A.md` | 4c717c823285eeaed30b966b4b23a32c |
| `targets/bang-degree/audit_hostile_A.md` | ba0b15be17ff7b13a6ec593562c5427a |
| `targets/bang-degree/blind_reconstruction_A.md` | 40bba7c2de99b1a525f25b348debc2f0 |
| `targets/bang-degree-2/constructor_A.md` | 064554c254443dbc1f6c4e9d0fbf19cc |
| `targets/bang-degree-2/audit_hostile_A.md` | 8693ef2dfe87da5a6c1bd3b709118b57 |
| `targets/bang-degree-2/blind_reconstruction_A.md` | 1d13cbfbf776e6cb8809ef429e0b54f2 |
| `catalog/recheck/second_check_N143_repair.md` | fbee94ab577b89bb7439bea0d267ce9a |
| sheet N143 (`problem.tex`) | 16c990ea33fb0b34bf141be65cc5d7d2 |
| sheet N144 (`problem.tex`) | 20fc6311af6ce166fb1fa26b573fc2cd |
| sheet N145 (`problem.tex`) | c0961acb69e323f9a50087c7b5ec4f06 |

BD = `targets/bang-degree`, BD2 = `targets/bang-degree-2`. "Both" = hostile audit and blind reconstruction.

| In the paper | Source | Checks |
|---|---|---|
| Theorem 1.1 (zeros), Lemmas 3.3–3.5 | end-point case: BD2, Lemmas 1, 2 and Theorem 2; interior maximum: sheet N143 | end-point case: both. Interior maximum: its author and a second reader with an own proof (`second_check_N143_repair.md`), **no blind reconstruction** |
| Lemma 3.1, Proposition 3.2 | BD2, Lemma 1 and Theorem 1 (proof of the constructor) | both |
| Theorem 1.2 (Remez) | BD2, Theorem 3 | both |
| Theorem 1.3 (polynomials) | BD, Proposition 5.1, Corollary 5.2 (asymptotics as in the blind reconstruction) | both |
| Theorem 1.4 (Bernstein degree) | BD, Remark 5.3, claim B9 | both |
| Theorem 1.5 (products) | BD2, Theorem 4 | both |
| Theorem 1.6 (quotients) | BD2, Theorem 5 | both; better constants in (2) and (3), see below |
| Theorem 1.7 (derivatives) | BD2, Theorem 6 | both |
| Theorem 1.8 (Wronskian), Remark 5.4 | BD2, Theorem 11 with the erratum E1 | both; Remark 5.4: sheet N144 |
| Theorem 1.9 (upper bounds) | (1) BD2, blind reconstruction, Section 8.1, and audit, F7; (2) BD, Theorem 4.3; (3) BD, Proposition 4.4 | both; (3) with a shorter proof, see below |
| Theorem 1.10 (threshold), Corollary 8.3 | BD, Theorems 4.8, 4.13, Corollary 4.9 | both; see below |
| Theorem 1.11 (lower bounds) | BD2, Theorem 8 (proofs of the blind reconstruction: Riesz theory, Chebyshev) | both |
| Theorem 1.12(1), (2), Lemma 9.1 | BD2, Theorems 7, 9, Proposition 8 | both |
| Theorem 1.12(3) | BD2, Theorem 10 (weights of the blind reconstruction, Sections 8.1–8.3) | both |
| Lemma 8.1 | BD2, Lemma 6 (Jensen's formula) | hostile audit of BD2. The two cases that are used are also in the blind reconstructions: every q < κ if A(j)/j → ∞ (BD, Section 4, with Jensen's formula), q = (1+κ)/2 if A(j) ≥ C_1 j (BD2, Lemma 6.4, by duality, with a constant that depends on A) |
| Lemma 8.2 | BD, Lemma 4.7; BD2, Lemma 7 | both |
| Remark 2.2 (logarithmic convexity) | BD, Section 2 of the constructor, Section 1 of the blind reconstruction | both |

## Changes against the reports (please check these first)

1. **Theorem 1.6(2), (3).** In (2) the constant is Q = Σ_{m≥0} b^{−m−1}a_1^m/μ_m (the reports have a larger one). (3) is now the case H = 1 of (1), with r′ = br/2 and the additive constant 3 (the reports: r′ = br/4, constant 4).
2. **Theorem 1.9(3)** is proved with the binomial form (7.1) of the Faà di Bruno bound; this replaces the argument of Proposition 4.4 of BD.
3. **Theorem 1.10** is proved by Lemma 8.1 and Lemma 8.2, along the lines of the blind reconstruction of BD (its Sections 4–6). The constructor of BD uses the extremal functions of Lemma 4.12 instead.
4. **Theorem 1.12(3), explicit map.** The constant 78 of the blind reconstruction does not cover p = 0; the paper has 79, which is enough because 79/1600 < 1/20.
5. **Section 1.4(1)** separates two points in the printed proof of Theorem A of the source: the rounding of log(1/‖f‖), which concerns also a maximum at an end-point, and the step for an interior maximum.

## Facts that only one of the two checks covers (complete proofs in the text; for the paper auditors)

- **Theorem 1.1 for an interior maximum** (Section 3.2): author of the sheet and second reader only.
- **Remark 5.2** (quotients with cancelling zeros): from the hostile audit of BD2, point F3; no second check.
- **Remark 5.5** (an estimate for two functions in the direction opposite to Theorem 1.8): from the hostile audit of BD2, point F1(ii); no second check.
- **Remark 6.1** (polynomials normalized by ‖P‖_G = 1): constructor and hostile audit of BD; no blind reconstruction.
- Items 1–3 of the preceding list in their present form.

Left out: the no-dichotomy example with a regular weight (hostile audit of BD2, F6, one check only), the derivative rule for functions with a zero in the form of BD, Proposition 5.5 (contained in Theorem 1.7), numerical evidence.

## Steps that deserve the closest reading

Section 3.2, Case B (bounds (3.4), (3.5)); Lemma 3.1(2) (the numbers in the start of the induction); Step 2 in the proof of Theorem 1.2; Lemma 8.1, Step 3; the end of the proof of Lemma 8.2; Lemma 9.1, "After the window"; the four cases at the end of Section 9.

## Bibliography

- Read, and the statements used compared with the text: [NSV] in the journal version; Bang 1953 (scan; Theorem V, p. 149, and (25)); Novikov–Yakovenko 1997; Feinstein–Kamowitz 2004 (both papers, arXiv versions; Theorems A, 1.2 and Theorem 4);
  Gröchenig–Klotz II, Theorem 2.14; Rainer 2606.08183, 2610.21725, 2208.04006; Rainer–Schindl 2016, Theorem 1; Rudin 1962 (Theorems A, B, 2.1); Borwein–Erdélyi, Section 5.2 (Theorem 5.2.1 and the comment on V. A. Markov).
- Data checked in a bibliographic database, text not opened by the author of the draft: Bruna; Siddiqi (abstract read); Kamowitz (its theorem is quoted from Feinstein–Kamowitz 2004, Theorem A); V. A. Markov (German version); Rainer–Schindl 2014 (abstract read).
- Roytvarf's thesis was not accessible; it is cited only "as quoted in [NSV]".
- V. A. Markov's bound for the coefficients (used at the centre of an interval in the proof of Theorem 1.2) is cited from [Mar] without a theorem number; [NSV] refers for it to Mandelbrojt, *Séries adhérentes*, Chapter VI, 4.II and 4.III.
- arXiv:2606.08183 and arXiv:2610.21725 are marked as unrefereed preprints.
