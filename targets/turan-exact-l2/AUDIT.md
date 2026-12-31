Curated by Paata Ivanisvili

# AUDIT — target `turan-exact-l2` (problem N129; 29 December 2026, PT)

**Subject.** Nazarov remarks (Zap. Nauchn. Sem. POMI 201 (1992), p. 119; English translation J. Math. Sci. 78 (1996), p. 196) that the sharp constant A in his inequality (∗), sup_I|p| ≤ (A|I|/|E|)^{n−1} e^{|I| max|Im λ_j|} sup_E|p| for sums of n exponentials, is "unknown even for the case of two intervals". This target settles the case of two intervals: the best absolute constant is 4, for every n and also for complex frequencies. The main step is an exact L² inequality, for which coinciding frequencies (algebraic polynomials) are extremal. Measurable sets E stay open for n ≥ 3.

## Verdict (29 December 2026, 16:42 PT): VERIFIED (hostile audit: VALID WITH FIXES; blind reconstruction, level 1: every claim VALID)

| claim of `constructor_A.md` | hostile audit A | blind reconstruction A | paper `paper/turan-exact-l2` |
|---|---|---|---|
| Theorem 1: abs(p(0))² ≤ κ_n(a,b)∫_a^b abs(p)², 0 ≤ a < b, Im λ_j ≤ 0; best constant; strict for real λ_j that are not all equal | VALID; second proof of the support statement by formula (A2) | VALID (own proof) | Theorem 1.1, (1.7) |
| Theorem 2: one polynomial for all left endpoints, monotone weights | VALID; explicit formulas (A3), (A4) | VALID (own proof) | Theorem 1.2 |
| Theorem 3: (1.1), (1.2), 4·2^{−1/(n−1)} ≤ A_n < 4, sup A_n = 4 | VALID | VALID | Theorem 1.3, (1.11) |
| Corollary 4 (a), (b), (c) | VALID; (c) for all a > 0; answers Halász' question (p. 259) | VALID | Corollary 1.4 |
| Theorem 5: power sums | VALID, not new for N = n (fix F1), wording (F2); true for m ≥ −1 | VALID | Theorem 1.5 |
| Theorem 6 (a)–(d): polynomials, n = 2, reduction, monotone weights | VALID | VALID | Theorem 1.6 |
| Corollary 7: n = 2, measurable sets | VALID, wording (F3) | VALID | Corollary 1.7 |

Not claimed by anybody: the L² inequality for measurable sets and n ≥ 3; a bound for the measurable constant for n ≥ 3; A_n for a fixed n ≥ 4.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | b6cad8c8328bf46e2d131c0fa269ee8d | the audited text (final version 13:10 PT; ready for review 14:34 PT) |
| `blind_statements_A.md` | 5e995a0543c1087fad6c50866e0a5d64 | statements given to the blind reader |
| `audit_hostile_A.md` | ed299bb9063e047fc84121c88a0ea822 | hostile audit, 14:35–16:42 PT, own programs in `audit_code_A/` |
| `blind_reconstruction_A.md` | fde047e69292da268188e10db4b5911b | blind reconstruction, level 1; proofs complete 15:32 PT, comparison with the text finished 15:49 PT; `blind_code_A/` |

## Fixes required by the hostile audit, and where they are carried out

| fix | content | carried out |
|---|---|---|
| F1(a) | Theorem 5 is classical for N = n (Makai 1958, Dancs 1958; de Bruijn 1960, Section 3) | paper: sentence after Theorem 1.5, "Power sums" and "What is new" in Section 1.6; sheet text in INTEGRATION.md |
| F1(b) | Denisov (2016, after Lemma 3.2) believed in the optimal constant 1; complete quotation of Erdélyi with (1 + ε_n)n | paper: "Evaluation at an endpoint" in Section 1.6; sheet text and bibliography |
| F2 | "value for z_1 = … = z_n = 1" replaced by "value of the confluent case" | paper: (1.13) and the paragraph after Theorem 1.5 |
| F3 | double frequency in Corollary 7 | paper: Section 6.3, proof of (b), first case; it is used in Section 6.4 |
| F4 | the one-line proof of the second inequality in the proposed sheet text was not sufficient | sheet text: uses (2k+1)C(2k,k)² ≤ ¾·16^k for k ≥ 1 and 16r² ≥ 16 |
| F5 | "for n ≥ 4 (A_2 = 2 and A_3 = 2√2 are known)" | paper: Section 7; sheet text |
| F6 (optional) | S is holomorphic: said in the proof of Lemma 2.3. m ≥ −1: Theorem 1.5 is stated so. Halász' question: Corollary 1.4(c), Section 1.6. Carlson's R-function, Turán's and Tijdeman's L² version: Section 1.6. Formula (A2): it is now the main line, see (2.7) | done |

The two remarks of the blind reader (sheet sentence = F4, double frequency = F3) are contained in this list.

## Which proof was taken (the shortest correct one)

- **Lemma 2.1 (averages).** Statement for entire functions W: blind reconstruction, Lemma 3. Proof: generating function of the constructor (Lemma 2 there) applied twice, so that no symmetric polynomials are needed; the result is formula (A1) of the auditor.
- **Lemma 2.2.** (i) all three texts; (ii) constructor, (3.5) (contour integral).
- **Lemma 2.3 (operator S, causality).** Constructor, Section 4, and blind reconstruction, Lemma 2; the same argument.
- **Proposition 2.4 (transplantation).** Statement: blind reconstruction, Proposition 4. Proof: formula (A2) of the auditor for the entire continuation, then Paley–Wiener and divisibility as in 3.5 and 3.6 of the constructor. One growth estimate on ℂ is enough, because Sf lives on (0,∞) and causality gives the left endpoint.
- **Theorem 1.2.** Duality of the constructor (Section 4); weights by the layer cake formula of the blind reader.
- **Theorem 1.1.** The inequality is deduced from Theorem 1.2 (remark at the end of Section 5 of the blind reconstruction). Equality: argument of the blind reader with the vertices of the simplex and periodicity.
- **Theorem 1.3, Corollary 1.4.** Constructor and blind reader (the same proof); constant 49/60 as in the audited text.
- **Theorem 1.5.** Blind reconstruction, Section 7 (shorter with Lemma 2.1).
- **Lemma 6.1.** Constructor, Lemma 3, and blind reconstruction, Lemma 5 (the same computation). **Lemma 6.2, Theorem 1.6(a), (c), (d).** Blind reconstruction, Lemma 6 and Section 8. **Theorem 1.6(b), Corollary 1.7.** Constructor (pointwise bound by 1 − t/z); Remez' inequality for degree 1 is proved in the text.

## Text of the paper that the two checkers did not read (for the paper audit)

1. Theorem 1.1, equality: "if and only if λ_1 = … = λ_n is real", also among complex frequencies. (The audited text has strictness for real λ_j that are not all equal; the general case is a remark in Section 4 of the blind reconstruction.)
2. The proofs of Lemma 2.1 and of Proposition 2.4 in the present combination of the three texts.
3. Theorem 1.5 for m = −1 (fix F6); Remark 5.1 (formula for the constant with the discrete Chebyshev polynomials, Szegő, Section 2.8); Remark 5.2 (exact L² bound for polynomials with prescribed zeros on the unit circle, by-product of the proof; new here); Remark 5.3 (exact value for the extremal problem (7) of Denisov; found and tested numerically by the auditor, Section 7.1 of his report); Remark 5.4 (second proof of the inequality of Theorem 1.1 as a limit of Theorem 1.5).
4. Corollary 1.4(b), the limit of M_n(r)^{1/(n−1)}, and (c), "exact up to the factor 2n" and "2 is best possible" (remark of the auditor, Section 3 of his report).
5. Section 1.6: 4/L and 2(1+L)/L in place of 2e/L for arcs of the circle (Montgomery's form of Turán's lemma); 4 and 2(n − 1) in place of 2e and 2n in Tijdeman's inequality for disjoint intervals (added on 29 December 2026 after the paper audits: the exponent 2(n − 1) is due to A. A. Balkema, note in Tijdeman 1970, p. 362; new are the base 4 and the absence of an additional factor); the interpretation of the case a = 0 as a bound n² for the directivity of n radiators on a line (known in antenna theory as the limit for vanishing distances: Uzkov 1946, Parsons 1987). The sentence after Theorem 1.2 (best constants for monotone weights).
6. Remark 3.1 (formula for Sh and for q if n = 2; formulas (A3), (A4) of the auditor), Remark 3.3 (example cos(πt/2)), Remark 6.3 (example sin πt).
7. Section 7: "if (1.16) holds for some n, then A_n^meas < 4", and the question whether A_n = 4·2^{−1/(n−1)} for all n.

All these points are short. The formulas were tested numerically by the integrator (`code_integration/`, evidence only).

## Checks

- **Hostile audit** (final 16:42 PT): every line of Sections 3–7 recomputed, no gap found; independent programs in ball arithmetic; controls show that the assumptions Im λ_j ≤ 0 and a ≥ 0 are needed.
- **Blind reconstruction** (level 1, statements only; finished 15:49 PT): own complete proofs of all claims; then the audited text was read, "No error found".
- **Integrator** (third reader, 17:02 PT to the time given in STATUS.md): all proofs read and rewritten; nothing found that contradicts the verdicts.
- All checks were made by automated readers.

## Credits

**Correction by the integrator (not in the audited text and not in the two checks).** The constructor and the auditor name as known only the case [a, b] = [0, b] with real exponents of Theorem 1 (Erdélyi 2017, Theorem 4.1). In fact **the inequality of Theorem 1 is known for real exponents (e^{μ_j t}, μ_j ≥ 0) and all 0 ≤ a < b**, and there for all L^q norms and with weights: T. Erdélyi, Adv. Math. 208 (2007), 135–146, Lemma 3.4, with a method of P. W. Smith (Proc. AMS 70 (1978), 26–30) and Pinkus; the same lemma is Lemma 12.9 of arXiv:1602.02315v1. (Take c = 0 there and let the smaller exponents tend to 0.) The proof uses Descartes' rule of signs, so it says nothing about real frequencies or complex exponents, and for the supremum norm and real frequencies the analogous statement is false (Proposition H of `paper/turan-constant`). The claims of novelty in the paper and in the sheet text are restricted accordingly. The verdicts on the proofs are not affected.

**Known.** N = n in Theorem 5 (Makai 1958, Dancs 1958; de Bruijn 1960). Real exponents in Theorem 1 (above). The tools: Boole 1857, Letac 1977; Elliott–Jury 2012; Littlewood 1925; Euler transformation of Carlson's R-function (1963). Lower bound for A_n: classical. A_2 = 2: earlier paper; A_3 = 2√2: classical factor, derived in the earlier paper.

**New as far as we can tell.** Theorem 1.1 for real frequencies and for complex exponents, Theorems 1.2 and 1.3, Corollary 1.4, Theorem 1.5 for N > n, Theorem 1.6 and Corollary 1.7 (elementary; for polynomials it may be known). Answered: Nazarov's remark for two intervals (1992), Halász' questions (1983, p. 259), Denisov (2016, after Lemma 3.2), Erdélyi (2017, Section 1), Zhang (arXiv:2607.10501v2, Section 1.2.4).

The sources that were opened for the paper are listed in `paper/turan-exact-l2/STATUS.md`.

## Status of N129

Not decided by this record. The question is answered for two intervals (this is the part that the source calls unknown "even for the case of two intervals"); it is open for measurable sets and n ≥ 3. Measurable sets are treated in a separate target.

## Earlier text

*(Added 31 December 2026, 13:33 PT.)* `../turan-sharp-constant`, which `constructor_A.md` names, is in the repository now. It has an earlier, weaker form of Theorem 3 and Corollary 4, with a factor C n^C and two other proofs. Both checks are finished (`../turan-sharp-constant/AUDIT.md`). Nothing here depends on it.
