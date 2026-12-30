Curated by Paata Ivanisvili

# N013: constant test vectors suffice; the constants grow with r (29 December 2026, 21:55 PT)

**Status since 29 December 2026, 23:59 PT: both claims passed the two independent paper audits (`paper/matrix-two-weight-cauchy/AUDIT_paper_1.md`, `AUDIT_paper_2.md`); the paper is final, and the claims are (iv) and (v) of Part D on the sheet.** Before: complete proofs, written by the integrator, checked by nobody else. A blind reconstruction from `blind_statements_K.md` was not made.

Text to be audited: EX/integration/n013/paper/matrix-two-weight-cauchy/main.tex (md5 f0b8bfeeb7510e6a809d64aba66c24d4), 23 pages.

| Claim | Place in the paper |
|---|---|
| K1: the two-weight theorem with tests on 1_I e, e constant, and its form for commutators (solvable iff the tests hold; A₂ not needed) | Theorems 1.1 and 1.2; Sections 3–9 |
| 𝒜² ≤ Cr𝔱² | Proposition 1.3, Section 10 (Step 1 is the argument of the second reader of Part D (iii), Steps 2 and 3 are from audit 1; both checked) |
| K2: the constants grow at least like log r; for trace class commutators of infinite rank the tests are not sufficient | Theorem 1.4, Section 11 |

**What is new compared with the verified proof (blind reconstruction, polynomials of degree 1).** The differences annihilate only constants. Then the first order term of the kernel survives; this is the term that needs an energy condition in the older proofs. Three new points treat it:
1. Lemma 5.1 (ii): the embedding theorem for the averages z_Q needs only N_Q = Σ_{P⊇Q}4^{−ℓ(P,Q)}S_P ≤ K·M_Q, and only for the arcs Q with L_Q ≠ 0.
2. Lemmas 6.1 and 6.2: N_Q ≤ C(𝔱² + r⁴𝒜₀²)M̃_Q, where M̃_Q is the true Poisson sum. Only the ancestors of one arc Q occur. The second moment of w is taken about the centre of Q in all terms, and the sum becomes Hardy's inequality with matrix weights (known: J. Chen, arXiv:2612.22148, December 2026; the paper has its own proof of the discrete form).
3. Conditions (4.6), (9.2) and Lemma 9.1: with large probability M̃_P ≤ Λ(|P|/|J|)^{2γ}M_P for all arcs P ⊇ J of the other grid.

**Points to attack.** (a) Lemma 5.1 (ii): the passage from λ > 0 to λ = 0 uses the bound N_Q ≤ K·M_Q only for finitely many Q. (b) Lemma 6.1, Step 1: R_{i+1}^− ≤ R_i and the telescoping. (c) Lemma 6.2: F_{k+1} ⊂ F_k, the weights 4^{−k}, and the hypothesis of Lemma 6.1 after the shift by n. (d) Lemma 9.1: |A| does not depend on a; the union over i. (e) Section 8, second term: (4.6) is used for P = Q with |J| = 2^{−s−1}|Q|. (f) Section 11: the order of the choices (first m and A_I, then ε, then d₁, d₂, …), and the estimate of the tests for all ρ and all arcs.

**Numerical controls** (evidence only; EX/integration/n013/work/code/): `const_tests.py`: N/(𝔱+𝔱*) for r = 1, 2 and up to 8 atoms on each side, hill climbing: at most 0.66, no visible difference between r = 1 and r = 2. `hardy_check.py`: Lemma 6.1, d ≤ 4: at most 1.73 (scalar theorem: at most 4). `embedding_check.py`: Lemma 5.1 (ii) with the weak hypothesis: at most 1.33 (proved: 8d²).

*Added at 22:08 PT.* `selfsim_const.py`: self-similar families with many scales and rotating directions, one sequence of atoms per measure, tests on 1_I e only. Largest value of N/(𝔱+𝔱*) for 3, 6, 12, 24, 40 scales: r = 1 (known theorem): 0.634, 0.697, 0.778, 0.869, 0.935; r = 2: 0.639, 0.710, 0.778, 0.865, 0.927. No difference between r = 1 and r = 2. `growth_check.py`: the example of Section 11 for r = 2, ..., 5: the norm of T agrees with the norm of the Carleson embedding to about 4·10⁻⁴, and all tests are at most 1.08 if the Carleson constant is 1. All results: `results.txt`.
