Curated by Paata Ivanisvili

# AUDIT — target `random-spectra-compactness` (problem N233, Nazarov's unsolved problem 5; 29 December 2026, PT)

**29 December 2026, 20:18 PT (first record: 18:50 PT). Both checks are passed: the hostile audits of both proofs are VALID, and two blind readers have proved all five claims B1–B5, one of them from the claims alone (level 1, complete at 19:00 PT), the other one with the statements of the key lemmas (level 2, complete at 18:16 PT); see below. The paper `random-spectra-zygmund` is final (version 2.1): two independent paper audits, both ACCEPT WITH FIXES, all fixes applied (`paper/random-spectra-zygmund/STATUS.md`).**

**Subject.** Let 1/2 < p < 1 and let A_n be a random subset of {1,…,n} with n^p elements. Is there F > 0, independent of n, such that with probability 0.99 ∫_E|P|² ≥ F(|E|)∫|P|² for all trigonometric polynomials P with spectrum in A_n and all measurable sets E of positive measure? Before this target the sheet had the inequality for sets E that do not depend on A_n, for unions of few arcs, and for polynomials with at most B log n terms. This target gives the answer: **yes, for every p < 1** (all E, all P, probability tending to 1). Two constructors wrote independent proofs with different methods.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_B.md` | 19ccf68e5eef034b6e4e0ae1ddd6804d | route B, the audited text |
| `constructor_A.md` | 1fc4070de930daa402249d265071c1e5 | route A, the audited text |
| `blind_statements_B.md` (= `n233_blind_statements.md`) | a313a055ebb2f73afcafa17c503f2159 | statements B1–B5, given to both blind readers |
| `n233_blind_statements_level2.md` | 7516bf498569c0208c75f627c3e0c850 | statements of the key lemmas L1–L11 of route B, given only to blind reader B |
| `blind_statements_A.md` | bd58de7115b3920c0889bdec2cf1353d | statements of route A; not used so far |
| `audit_hostile_B.md` (= `n233_audit_hostile_B.md`) | fc343798aa555e6d842dadebf59ce3e2 | hostile audit of route B |
| `audit_hostile_A.md` (= `n233_audit_hostile_A.md`) | a8973d526d192d492ce55e5e529eec77 | hostile audit of route A |
| `blind_reconstruction_B.md` (= `n233_blind_reconstruction_B.md`) | d7aecd3f3a477b8f6cfb1f5db7a3710b | blind reconstruction, level 2, complete |
| `blind_reconstruction_1.md` (= `n233_blind_reconstruction.md`) | 5ade6034ac35a08189ed3ebead12549a | blind reconstruction, level 1, complete |

## Which checks were made, and at which level

| Check | What the reader had | Result |
|---|---|---|
| Hostile audit B | the full text of route B | VALID, no mathematical correction (17:42 PT) |
| Hostile audit A | the full text of route A | VALID, no mathematical correction (18:00 PT) |
| Reading by the coordinator | the full text of route B | no gap |
| Blind reconstruction B, **level 2** | the statements B1–B5 and the statements of the lemmas L1–L11, with two hints, no proofs | B1–B5 PROVED as stated; L1–L11 proved, three of them in a stronger form (18:16 PT) |
| Blind reconstruction 1, **level 1** | only the statements B1–B5 | B1–B5 PROVED (19:00 PT); B5 for all laws with the property (R), with q = 2+(1−p)/16; the step from the dimension bound to the inequality for every finite A, without a Λ(q) hypothesis |

Reconstruction 1 was made from the claims alone, so B1–B5 have a blind reconstruction at level 1. The level of reconstruction B is lower: the reader knew the strategy of route B (random part of the spectrum, dimension bound, small shifts). All proofs in the two reports are the readers' own. **Theorem 2 of route A (all functions with small Fourier coefficients) has passed only the hostile audit. No blind reader has been given its statement.** It is not needed for N233.

## Verdicts

| Claim | Hostile audit | Blind reconstruction B (level 2) | Blind reconstruction 1 (level 1) | In the paper `random-spectra-zygmund` |
|---|---|---|---|---|
| **B1 = Theorem 1 of B** (answer yes for every p < 1; all E, all P; probability → 1) | VALID | PROVED | PROVED (Section 7) | Theorem 1.1, Section 7.1 |
| **B2 = Corollary** (probability ≥ 0.99 for every n) | VALID | PROVED | PROVED (Section 8) | Corollary 1.2 |
| **B3 = Theorem 2 of B** (dimension bound) | VALID | PROVED | PROVED (Section 6) | Theorem 1.3, Section 6 |
| **B4 = Theorem 3 of B** (families of n^s fixed weights) | VALID | PROVED | PROVED (Section 4) | Theorem 1.4, Section 5 |
| **B5 = Theorem 4 of B** (Λ(q) for one q > 2) | VALID | PROVED (all A_n with the property (R), own proof) | PROVED (Section 5) | Theorem 1.5, Section 9 |
| L1, L2, L3 (components, kernel, Turán) = Lemmas 1–3 of B | VALID | PROVED | not given | Lemmas 2.4, 2.5, 2.2 |
| L4 (rows) = Lemma 4 of B | VALID | PROVED, better constants | not given | Lemma 4.2 |
| L5 (main union bound) = Proposition 5 of B | VALID | PROVED | not given | Proposition 4.1 |
| L6 (low complexity) = Proposition 6, Corollary 7 of B | VALID | PROVED | not given | Proposition 5.1, Corollary 5.2 |
| L7, L8, L9 (separation, many scales, one scale) = Lemmas 8, 9 and Section F of B | VALID | PROVED; the wording of L8 was made precise | not given | Lemmas 6.1, 6.2, 6.3, 6.4 |
| L10 (from the dimension bound to the inequality); Proposition 10 of B, Lemma F of audit B | VALID | PROVED, stronger: no Λ(q) hypothesis | not given | Proposition 7.1 |
| L11 (flat polynomials) = Lemma 11 of B | VALID | PROVED, stronger: exponent 1/5 instead of 1/13 | not given | Lemma 9.1 |
| **Theorem 1 of A** (the same as B1) | VALID | covered by B1 | covered by B1 | – |
| **Theorem 2 of A** (all φ with small Fourier coefficients) | VALID | **not made** | **not made** | Theorem 1.7, Section 10 |
| **Theorem 3 of A** (dimension bound) | VALID | statement covered by B3 | statement covered by B3 | Section 10.1 |
| Lemmas 2–13 of A | VALID | – | – | Lemmas 2.4, 10.1–10.11 |
| Lemma 1 and Appendix A of A (known), remark "(Struct)" of Section 9 | VALID / not audited | – | – | not used |

No fatal error, no gap, no mathematical correction in any report.

## What was taken from the blind reconstruction B

The first version of the paper (1.0) followed route B with Lemma F of audit B. The reconstruction has shorter or stronger proofs at several places. Version 2.0 uses them. So these statements now have two proofs: the proof of the constructor, which passed the hostile audit, and the proof in the paper.

| Place in the paper | Taken from the report | What is better |
|---|---|---|
| Lemma 2.1 (counting) | (CF), Section 1 | real k, one simple statement; the exponential moment bound is no longer needed |
| Section 3: decomposition into flat polynomials (Lemma 3.1), fixed functions (Lemma 3.2), separated scales (Lemma 3.3) | Lemma 2.1, (E1), Lemmas 2.2 and 8.3 | one lemma on separated scales serves Section 4 and Section 9 |
| Lemma 4.2 (rows) | Lemma 1 | disjoint sets are chosen greedily; no random part, no two cases; ε_0² = βρ/144 instead of (βρ/182)² |
| Lemma 4.3 and the proof of Proposition 4.1 | Lemma 2.3, Proposition 2.4 | no removal of heavy elements at the beginning and no three classes of levels; ε(δ) does not depend on α |
| Lemma 6.1 (separation) | Lemma 5.1 | the direction u/\|u\| replaces the truncation of u; no Λ(q) hypothesis, one parameter less |
| Lemmas 6.2 and 6.4 (many scales, one scale) | wording of Lemmas 5.2 and 5.4 | two precise statements that contradict each other. The proofs are those of route B, because their L windows have energy ≥ M/(2L) and their disjoint sets have measure ≥ c′ (report: M/(4L) and c′/2), and because one scale needs no Λ(q) hypothesis there |
| Proposition 7.1 | Lemma 6.1 (= L10) | finite proof for every finite set A ⊂ ℤ with a dimension bound, without a Λ(q) hypothesis; better constant. A small change by the writer: the average of the projections over all shifts is the diagonal part of the projection, which shortens step (a) |
| Lemma 9.1 | Lemma 8.1 (= L11) | exponent 1/5 instead of 1/13, half of the length |
| Section 9.3 | Proposition 8.4 | q = 2+2β/(30+β) instead of 2+β/156. A small change by the writer: neighbouring scales are estimated by the Cauchy–Schwarz inequality, so that the residue classes of the report are not needed |

Not taken: the compactness proof of Turán's lemma (the paper has an explicit elementary proof), Grothendieck's inequality in L6(b) (route B has a short direct proof), the function F built by a diagonal argument (Theorem 1.1 has an explicit F).

After these changes the Λ(q) estimate is used at one place only: uniform integrability in the proof of Lemma 6.2, inequality (6.2).

## Points of the hostile audits, and where they were carried out

| Point | Content | Carried out |
|---|---|---|
| B 1 | F is effective (Lemma F) | Theorem 1.1 has an explicit F; finite proof in Proposition 7.1 |
| B 2 | short proof of Turán's lemma | Lemma 2.2; the main theorem does not depend on a quoted theorem |
| B 3 | c(m) ≤ 1 | automatic with the explicit F |
| B 4 | rounding of n^p | Section 11.2 (1) |
| B 5, A I6 and 3.6 | probability 1 − O(n^{−B}) for all measures at once | everywhere: failure probability n^{−α} |
| B 6 | averaged form of the dimension bound | Remark 6.5 |
| B 7 | n_0(δ,p,M) depends neither on Ψ nor on s | text after Proposition 4.1 |
| B 8 | wording of the sheet | sheet, Steps 1 and 2 |
| B 9, A I1 | credits: Mikheev (necessary), Fournier, Hare, Iosevich–Jaming–Mayeli, Talagrand (selector processes) | Sections 1.2 and 1.6; sheet, Section 2 |
| A I2 | "(Struct)" must not be used as a result | not mentioned |
| A I3 | notation | new letters in Section 10 |
| A I4 | one sentence more in Lemma 4 | not needed: Lemma 10.1 uses only P(#(A∩D) ≥ w) (Lemma 2.1) |
| A I5 | the parts of a code of the second kind can be read off | Section 10.8, text before Lemma 10.10 |
| A I7 | p = 1/2 is also new | Section 1.2 |
| A I8 | wording on Corollary 1.2 of the preprint of Burstein, Iosevich and Krause | Section 9.1 |

## What the paper contains beyond the checked texts (checked by both paper auditors: valid; one missing case in a remark of Section 11.1 was added)

1. **Explicit F, for all measures at once:** Theorem 1.1 with F(x) = exp(−exp(exp(Cx^{−C}))), C = C(p,α), and failure probability n^{−α} for every n. The size of the constants (Section 6.7 and (7.1)), the count of the measures 2^{−j} (Section 7.1) and Lemma 2.3 (a Remez-type inequality for all polynomials with spectrum in {1,…,n}, by interpolation; used only for small n) were added by the writer.
2. **Failure probability n^{−α}:** the dependence on α in Lemma 2.4, in C(δ) of Proposition 4.1, in Proposition 5.1, Corollary 5.2 and in Section 9.
3. **Theorem 1.6:** for a fixed measure m and n ≥ exp(exp(Cm^{−C})) the constant is exp(exp(Cm^{−C})). It is Nazarov's method (Corollary 3.5′ and the proof of Theorem 3.6 of the memoir of 1993) with the dimension bound in place of the Hilbert–Schmidt estimate; compare Proposition 3.4 of `paper/zygmund-union`. This is the only place where a theorem is quoted and not proved. It is not needed for Theorem 1.1. The statement of Corollary 3.5′ was compared with the source file.
4. **Section 10.1:** the second proof of the dimension bound uses the splitting of route B (Section 5.1) in place of the one in Section 7 of route A.
5. **Section 11:** proof of the necessary decay (from `paper/random-sparse-zygmund`, here for all p < 1), dependence of C on α, other ground sets.

The writer checked the new constants of Sections 3, 4, 6.3, 7 and 9 also with a small program (exact fractions for the relations between the constants; random tests of the elementary inequalities and of the statements (a), (b), (c) in the proof of Proposition 7.1). No contradiction.

## Known and new

Known: Turán's lemma in Nazarov's form; the deduction of the inequality from a bound for the dimension (Zygmund, Nazarov); Bourgain's theorem on random Λ(q)-sets (Theorem 1.5 is much weaker); Mikheev's theorem for a single set E; the argument of Christ and Kiselev; Maurey's empirical method and the container method, to which the union bound is related. New as far as we can tell (searches of 29 December 2026 by both constructors and both hostile auditors; the blind reader made no search): Theorems 1.1, 1.3, 1.4, 1.6, 1.7 of the paper.

## Status of N233

The theorem answers the question exactly as it is asked (both hostile audits, and Section 7 of the reconstruction: exactly ⌊n^p⌋ elements, probability at least 0.99 for every n, sets E ⊂ [0,2π]). It has passed a hostile audit and a blind reconstruction, so `our_status` begins with "verified (passed hostile audit and blind reconstruction)", `progress: full`, `result: solved`. Open: the true order of F; the deterministic problems N127 and N132. The blind reconstruction at level 1, finished after the first version of this record, proves all claims, too. All checks were made by automated readers.
