# Paper audit 1 — paper/rademacher-exponent (main.tex / main.pdf)

**Status: IN PROGRESS** (audit started 2026-12-07 23:55 UTC).

Audited files: `main.tex` md5 75375672d5fe631c98704b7c693df767, `main.pdf` md5 cd1cfc0d919a9a687c49dddf1a798265 (both match `STATUS.md`).

## Notes taken while reading (to be consolidated)
- md5 values in `STATUS.md` match the files.
- First pass, line by line, all proofs: Lemmas 2.1, 2.2, 2.4, 2.8 (incl. Hoeffding for infinite sums), Lemma 3.1 (HW lower tail,
  constant c0 = min{1, c_HW/(16K1)}), Thm 1.3, Cor 3.2, Prop 3.3, Remarks 3.4, 3.5, Lemma 5.1 (N1)-(N4) (857 check), Lemma 5.2,
  Lemma 5.3 (eps-limit device, log L1 <= 6 B beta L^2), Lemma 5.4 (0.45 - 0.002 - 0.1 >= 1/3), Prop 5.5 (a), (b) (80B, 20B),
  proof of Thm 1.1 (3.6, (log 2)^{-3} <= 4), Cor 1.2 (a)-(c) (Gamma bound, (log u)^p bound), Prop 6.1, Remark 6.2, Lemma 7.1
  (beta', C9), Example 7.2, Lemma 7.3, Prop 7.5 (a)-(c), Remark 7.6 (i)-(iv): no mathematical error found.
- NNS source comparison (data/src/P090): quote lines 315-327 verbatim (arXiv v1); numbering per section for theorems/corollaries
  (Thm 1.1, Cor 1.2, Thm 1.3, Thm 2.1, Cor 2.2) and lemmas (2.1-2.3); §§2.1-2.16 headings as in Table 1; §2.10 HS bound via
  bilinear Khinchin; §2.11 V_{E,b} dim <= [C'p^2 mu^{-1/p}]; §2.12 proves "<= kappa" (Remark 4.5(c) correct); §2.14 P(Omega_1) > mu/2
  (no use of n), <= 2mu for n >= 2; §2.15 (II_a) via Khinchin with n >= C''p^2 mu^{-1/p}/2; App. C: Lemma C.1 states M^{2n+1}, proof
  gives M^{2n}; case 2 sets M = 1/tau (needs tau < 1); M <= 16n/Delta both cases (Remark 4.5(b),(c) correct); no Khinchin in App. A-C.
  §4: T_N printed [-e^{CN}, e^{CN}] (line 26) vs |theta| <= e^{-CN} (line 16).
  D is defined in NNS §2.9 and recalled in §2.16 (paper says "the function D of [NNS, §2.16]": acceptable, §2.9 more precise).
- Published version (Algebra i Analiz 25:3, 147-184, Math-Net.Ru full text, kept in /tmp): Theorem 1.1 on p. 150, same formula;
  remark reads "on the right-hand side ... we shall show" (arXiv: "on the RHS ... we will show"); §4 on p. 169, same misprint.
- Nazarov [Na]: Thm 1.5 (316, §1.4) and Ch. III Lemma 3.3 match Theorems 2.5/2.6; order = number of nonvanishing terms.
- References: all 8 DOIs resolve (Crossref) to the stated data; arXiv metadata of NNS, NNS16, LWYY, Ni, RV, TV match.
  RV Thm 1.1 = Thm 2.7 (operator norm form, correctly credited to RV); RV Cor 3.1 = distance to a subspace from Thm 2.1.
  TV: Lemma "Tal" (§2) = concentration of dist(X,W) near sqrt(n-d), proved via Talagrand's inequality, which TV cite as
  Talagrand, "A new look at independence", Ann. Probab. 24 (1996) 1-34 (not the IHES paper); the convex-distance inequality is
  [Ta, Thm 4.1.1], so the paper's attribution is correct.
  NNS16 §2.3 Lemma 1: (Cp)^{6p} and C exp(-c lambda^{1/6}) "by Chebyshev's inequality" -- as cited.
  LWYY: log^6 terms (lines 289, 339, 505) -- as cited. Ni: "(probably) not the best" (log_int_background, line 63) -- as cited;
  thesis has no improvement of 6. Kahane 2nd ed. p. xii (publisher front matter, scanned): "... the range of (G) and the range
  of (S) fill the plane almost surely; this was proved by C. Offord in 1972 ... But the case of (R) is not yet settled." -- as cited.
  Hoeffding Theorem 2 (ranges [a_i,b_i]) -- as cited.
- Build in /tmp: 3 pdflatex passes, no warnings, no undefined refs, no over/underfull boxes; 16 pp.; PDF Author "Curated by Paata
  Ivanisvili", Creator/Producer empty; text identical to the committed PDF. Only product names: the required acknowledgment line.
- Candidate presentation/scope points so far:
  - Abstract does not say explicitly that the optimal power is open / that 2 <= kappa* <= 4 (STATUS says it does).
  - §1.3 last sentence: "a further improvement has to come from a larger gain per step" -- too strong; §7 (after Heuristic 7.7)
    itself names a smaller cost per step (exp(O(n)) instead of exp(O(n log 1/mu))) as an alternative.
  - Heuristic 7.7 uses "white intervals" (NNS App. C terminology) without definition.
  - Spreading statement after Problem 7.4: the constant "C" is not quantified.
  - §1.2: description of the NNS subspace omits U_{E,b} and the fact that NNS take the top m = [C'p^2 mu^{-1/p}] - 1 eigenvectors.
  - Example 7.2 follow-up paragraph: "not long in the sense of Lemma 5.4" needs n = n(mu(E)) (choose r accordingly).
