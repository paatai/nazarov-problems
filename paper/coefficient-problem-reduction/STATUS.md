Curated by Paata Ivanisvili

# STATUS: "The duality conjecture for the coefficient problem is a finite-dimensional question", version 1.0

**Status: DRAFT, paper audit pending**

Version 1.0, 30 December 2026, 00:25 PT. Problems N141 and N142; both stay open, and the paper says so.

| | |
|---|---|
| Pages | 13, 11 references; abstract 1624 characters |
| `main.tex` | md5 `e85806c71d56366b2e11f03e7ef97c93` |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes |

The numbered theorems, corollaries and propositions have passed a hostile audit and a blind reconstruction in the working texts named below. For Theorem 8 the proof in the paper is new text by the blind reader; it was read line by line by the integrator (`targets/duality-coefficient-problem-8/second_reading_E.md`). **Read by nobody but its author so far:** Remark 6.1(a) (lower bound for corrections with b_j = 0 or b_j ≥ |w_j|; text F of `audit_hostile_A.md`), the remark on completeness after Theorem 2 (Baire's theorem), and Section 4.1 in its present form (compact groups; the audit checked the example in short form).

## Sources

| Text | md5 | Used for |
|---|---|---|
| `targets/duality-coefficient-problem-8/constructor_A.md` | 44068e8b112fd12c7483a00052645b8f | Theorems 1, 2, 3, 5, Corollaries 4, 6, 7, Proposition 9, proofs |
| `audit_hostile_main.md` | 9ab6c847a67933670703598a63bbd59f | Theorem 2(d), wording in Sections 1.2 and 2 (Issues 1 to 6) |
| `audit_hostile_A.md` | 042b0470735b576ba5428422efd953a4 | sentence after Theorem 3 (A1), complex scalars (B1), examples (B2), text F for Section 6, credits (G) |
| `blind_reconstruction_A.md` | 300876dd8c3696b0ba8d25bb44f3626b | proofs of Lemma 3.1, Corollary 4, Theorem 5 (all δ in (0,1)), Corollary 6 |
| `blind_reconstruction_E.md` | 1ed4a43b618116506ade5e5fe7475f43 | Theorem 8 with its proof (Section 5) |
| `audit_hostile_E.md` | 733b32366db4bd8b9310b2ae8b71776e | b with zero entries in (1.9), comparison with the paper `coefficient-problem-banach`; its Theorem E⁺ (factor 1+Cε^0.25, all Banach spaces) is not used |

## What is new in comparison with the audited texts

- Theorem 1 for K = R and C in one statement; the remark that the completeness of X is needed has a new short proof (Baire's theorem).
- Theorem 2(a) for finite families; the preliminary remark in Section 2.2 replaces "max" by an argument with compactness.
- Proposition 3.2 states what the constructor's Remark 2.1 says; Remark 3.3(a) is Remark 2.2 with explicit constants.
- Section 4.1 (compact groups) is written out with the operators; it was a sentence in the example.
- Everything else follows the audited texts.

## Points that a paper auditor should attack

1. Section 2.1: the order of the choices n_1, W_1, n_2, W_2, …; the estimate of E N², where (2.4) is used with the index l−1; the lower bound for E A; total boundedness of the set C.
2. Theorem 2(a) for c_0 in [c/2, c), for finite families and for Σa_j² = 1; (c) uses only (2.1).
3. Theorem 2(d): the passage to real parts.
4. Lemma 3.1, Step 2, and the use of Baire's theorem in the proof of Theorem 3 (relative interior in E, u_0 inside).
5. Proposition 3.2: the classes modulo finite changes; Fort's theorem.
6. Theorem 5: the inequality with (1−θ)^{k−1}; Corollary 6: the order of the subsequences.
7. Section 4.1: existence of the central polynomials k_n; finite rank.
8. Section 5: Lemma 5.1(b) (the majorant (5.1) for y < 0 and for y > T); one step for the indices with x_j ≥ p; the ten starting stages and the constant 2^{−60}; the number of stages k.
9. Section 6: the definition of the game says exactly what is charged; the remark on corrections with b_j = 0 or b_j ≥ |w_j|.
10. The comparison with the literature: Lust-Piquard (last section), Heiman, Lifshits, Jameson.
