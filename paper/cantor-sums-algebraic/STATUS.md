Curated by Paata Ivanisvili

# STATUS — paper/cantor-sums-algebraic

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

Version 1.0, 29 December 2026, 21:13 PT. "Sums of two central Cantor sets with algebraic ratios". 27 pages, 20 references, `amsart`. Problems N189 and N190 (F. Nazarov, Y. Peres, P. Shmerkin, arXiv:0905.3850, Sections 4 and 5; Y. Peres, P. Shmerkin). Both sheets keep the header "partial". Target: `targets/cantor-sums-algebraic`.

| File | md5 |
|---|---|
| `main.tex` (1276 lines) | `4f03eab9a501fdea5284e27e055977bc` |
| `main.pdf` (contains a time stamp, changes with every build) | `7c027219ecbe0182407852e5f9bc3402` |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES: 0 fatal, 0 major, 7 minor, 2 cosmetic; programs in `code_audit1/`) | `5a66796f7dff8345edc7a6853326505b` |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES: 0 fatal, 0 major, 3 minor, 2 cosmetic; programs in `code_audit2/`) | `d8d84c3bc0bbe63b55276d959fa70939` |
| audited version (0.1, 29 December 2026, 20:23 PT), `main.tex` | `1c2e47a92d2391ba98064d3d59bd438e` |
| `code/check_identities.py` (unchanged; sanity checks only, not used in the proofs; output in `code/check_identities_output.txt`) | `ed389d78ff0326447e9fea55980971ab` |

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, four runs outside the repository; no undefined references, no overfull boxes. The numbers of all statements, sections and equations are those of version 0.1 (comparison of the label files, 111 labels). No proof is changed. No git command that writes was run.

`code/pressure.cpp` computes the sums Z_{0,n,τ} for five pairs and n ≤ 16 (output in `code/pressure_output.txt`): no growth is visible. This is an illustration only.

## Fixes of the two audits

"1.n" is issue n of audit 1, "2.n" is issue n of audit 2. Lines are those of the new `main.tex` or of the sheet.

| Fix | Where | What |
|---|---|---|
| 1.1 | line 86 (p. 1) | what [PS] and [NPS] say about λ = 1: conjecture and two verbatim quotations |
| 2.2a (also answers 1.2) | line 88 (p. 1) | which set E is meant (the one in the proof of [Sh, Theorem 1.3]); reciprocals of integers named |
| 2.5 | line 101 (p. 2) | hypotheses on the dimension and on log b/log a added |
| 2.3a | line 101 (p. 2) | open pairs for the measure of C_a + C_b: thickness line and Pourbarat's neighbourhood taken out |
| 1.3 | line 103 (p. 2) | null sets for (1/3, 1/4): credit to [H1], [H4] |
| 1.5 | line 123, Remark 1.3 (p. 2) | [H3, Section 4.2] also uses a second place |
| 1.8 = 2.4a, 2.4b | lines 136, 137, table (p. 3) | which numbers are Pisot numbers (text of audit 2) |
| 1.4 | lines 146, 151 (p. 3) | [H1] treats sets of ordinary digits, not arbitrary digits |
| 2.1a, 2.1b, 2.1c | lines 150, 152 (p. 3), line 365 (p. 8) | the device of the recurrence is credited to Bufetov–Solomyak and Varjú–Yu |
| 2.1d, 2.1e | lines 1217, 1271 (pp. 26, 27) | references [BS], [VY] |
| 1.6 | line 155 (p. 3) | almost every λ: classical projection theorem; the dimension of the exceptional set: [ShS] |
| 2.3b | line 1204, open question 1 (p. 26) | the case near Pourbarat's pair added |
| 1.7 | sheet N189, lines 69, 122 | as 1.4 |
| 1.9 | sheet N189, line 72 | as 2.2a |
| 2.1f, 2.1g | sheet N189, lines 124, 298, 299 | as 2.1a, with the two references |
| 2.2b | sheet N189, line 266 | which set E is meant |
| 2.3c, 2.3d | sheet N190, lines 307, 311 | as 2.3a |

Decisions of the merger:

- **Integers in E.** Audit 1 proposed "integers ≥ 3", audit 2 "integers ≥ 2". With the definition of E in the proof ([Iv, (5.1)], sheet N189, subsection A) the number 1/2 belongs to E: take t = 1, then all numbers 2^n are integers. So "≥ 2" is correct for this set and is used in the paper and on the sheet (line 72). The remark in audit 1 that 2 is excluded concerns the statement of the theorem, not this set.
- The locators in the new references were compared with the arXiv sources: Proposition 5.5 of arXiv:1305.7373 (integer recurrence, growth at a second conjugate) and Lemma 3.1 of arXiv:2004.09358 (all algebraic numbers), with the bibliographic data of the journals.
- Fix 2.1f: "are older" is changed to "is older" (grammar).

Not applied, because they are optional and stand in one report only. Audit 1, Section 4: items 1–5 (Pisot's argument after Lemma 3.4; B. Solomyak 1997 for almost every pair; the computable number outside E of [Iv]; further papers on one series; the letter q in Theorem EF). Audit 2, "Optional improvements": items 1–5 (Salem's first problem and transcendental elements of E; Nguyen's theorem at algebraic λ; the example in the header of N189; a control for `code/pressure.cpp`; uniformity in λ under (NP)).

## Results

- **Theorem 1.1.** Let 0 < a, b < 1/2 be algebraic, d_a + d_b > 1, log b / log a irrational. There is t > 2, depending only on a and b, such that μ_a ∗ (μ_b∘S_λ^{-1}) has a density in L^t and |C_a + λC_b| > 0 (i) for every real algebraic λ ≠ 0, in particular λ = 1; (ii) for every real λ ≠ 0 if 1/a or 1/b is neither an integer nor a Pisot number nor a Salem number.
- **Theorem 1.2.** The same for the law of X + λY, X = Σω_jβ^{-j}, Y = Σω'_kγ^{-k}, under (Alg) or (NP): the Fourier transform is in L^{p_*} with p_* < 2 that depends only on β and γ.
- Remark 1.4: table of examples. Remark 11.1: what is needed from λ in the case (Alg). Remark 11.2: the exponents. Section 11: open questions.

What remains open for λ = 1: absolute continuity for the pairs in the exceptional set E × E of Shmerkin's theorem of which at least one number is transcendental; positive measure of C_a + C_b for those of these pairs with (1/a − 2)(1/b − 2) > 1 that lie outside a neighbourhood of a pair of Pourbarat.

## Sources (md5)

| File | md5 |
|---|---|
| `targets/cantor-sums-algebraic/constructor_A.md` | c0c19ad639745a671029135bc7d45270 |
| `targets/cantor-sums-algebraic/blind_statements_A.md` | 8baaf89368d349b5f068eaba7c2a1903 |
| hostile audit (`exchange/n189_audit_hostile_A.md`) | b9d4e8238352ee359be2594f384fbb40 |
| blind reconstruction (`exchange/n189_blind_reconstruction.md`) | 28e70fe05b6dae1d5d20bb0ed0396424 |
| S. Hokanson, preprint [H1], public repository shok-ing/maths-2026, commit c0dc6d1b50, folder `papers/cantor-two-bases` (unrefereed) | read completely |

The route of the paper is that of the blind reconstruction (it is shorter than the constructor's): single-digit masks, corrections defined by the minimal polynomial, deterministic initial and local bounds, transport without random environment.

## What is taken from Hokanson's preprint, and what is new

The scheme is his (integer bases, algebraic λ). The preprint is unrefereed; the paper says so and contains complete proofs of everything it uses from it. Only two theorems are quoted without proof: Matveev's bound (in the form of Ddamulira–Gómez–Luca, Theorem 2) and the interval theorem of Evertse and Ferretti (Theorem 1.2 with (1.7) and Lemma 15.3).

| Paper | [H1] | Change |
|---|---|---|
| Lemmas 2.1, 2.2 (masks) | 6.1–6.3 | single digits instead of blocks with labels; elementary inequality |
| Lemmas 2.3, 2.4 | 6.4, 6.5 | β^n not an integer |
| Lemmas 3.1, 3.2 | 3.3 | number field, product formula, Northcott; the place may be archimedean |
| Lemmas 3.3, 3.4 | — | **new**: second place under (NP); integer sequences with the recurrence of the minimal polynomial |
| Lemma 4.1 | 4.2 | **new** definition of corrections and prefixes by the minimal polynomial |
| Lemmas 5.2, 5.3, Proposition 5.4 | 4.3, 4.4, 4.5 | S-integers of Q(β,γ), all archimedean places, nonunits q_β, q_γ |
| Lemmas 6.1, 6.3, 6.4 | 5.1, 5.3, 5.4 | small changes (records) |
| Section 7 | Section 8 | deterministic; new mass bound (Lemma 7.1) |
| Section 8 | 6.6–6.8 | deterministic, shorter |
| Section 9 | Section 7 | window of stages; Lemma 9.7 new, two endings |

"New" in this table means new with respect to [H1]. For one series the recurrence of the minimal polynomial, Lemma 3.4 (i), (ii) and the idea of (iv) are older: Bufetov and Solomyak (Adv. Math. 2014), Varjú and Yu (Anal. PDE 2022); the paper says so since version 1.0 (fix 2.1).

Credits that the hostile audit asked for: C1 (reserved digits, [H3, Lemma 7.1]) is no longer needed, because the paper uses no digit blocks; [H3] and the two papers of Cheng, Fang, Ma and Zhang are named for the device of the recurrence. C2: [H3] is named for the condition M(θ) > θ (Remark 1.3). C3: pairs with integer powers, for example (√10, 3), at every real λ are credited to [H2] (Section 1.3 and Remark 1.4). C4: all locators in [H1] are those of the PDF of commit c0dc6d1b50.

## Points that a paper auditor should attack (list of the draft; both auditors went through it)

1. **Lemma 5.3** (Subspace Theorem). Is the exceptional set of d really independent of the pair of witnesses? The profile (n, the case, the position of x, the rounded numbers r_iv) must determine all data of Theorem EF. The case n = 2 (splitting of a term). The set S contains the places where q_β, q_γ are not units. The order C_6, C_7, then C_Υ, then C_5.
2. **Quotation of Theorem EF**: hypothesis (3.1), forms, the description of T by disjoint subsums.
3. **Proposition 5.4**: the tree, the count of expensive levels, the choice q ≈ (log M)^{1/3}.
4. **Lemma 6.4** (coding): largest failure first, test of every integer q; the reader knows the length of every field.
5. **Lemma 7.1** and the exponent in Lemma 7.3: condition (2.2).
6. **Section 9.1**: the maximum is attained; the choice of t; W ≥ W_*.
7. **Lemma 9.2 and the window** L_0: the clock values ℓ_i+1, …, ℓ_i+D_γ are taken in [i−L_0, i−1].
8. **Lemma 9.5**: the three cases with p_i ≷ K^{-12}; the mean over χ for the boundary reports.
9. **Lemma 9.7**: the two recurrent sequences, α ≠ 0 and α' ≠ 0; the constants C_12, C_13 do not depend on C_11; under (NP) nothing is used about λ; under (Alg) Lemma 3.2(a) is used in Q(β, γ, λ) with h ≥ d_0 and C_13 r ≤ a_0 h.
10. **Lemma 9.9**: number of steps ≥ c y^{13} against the range e^{Cy^4}.
11. Section 1: exact statements about the literature ([Sh], [ShS], [H1]–[H4], [CFMZ2]).

Not checked by us: the proofs of the two quoted theorems and of the results that are only mentioned in Section 1.3.
