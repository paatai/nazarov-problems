Curated by Paata Ivanisvili

# STATUS: "The method of successive corrections in the coefficient problem", version 1.0

**Status: DRAFT, two paper audits pending**

Version 1.0, 30 December 2026, 03:24 PT. Problems N141 and N142; both stay open, and the paper says so.

| | |
|---|---|
| Pages | 10, `amsart`, 9 references |
| md5 | `main.tex` f1b4f29cc23fbd0a0829a866453f55f4 (the md5 of the PDF changes with every build) |
| Build | `TZ=America/Los_Angeles nice -n 10 pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes |
| Sources | `targets/duality-coefficient-problem-9/`: constructor_A.md (md5 42115041ffc12b02d50d15c92ea325c5), blind_reconstruction_A.md, audit_hostile_A.md; `targets/duality-coefficient-problem-8/audit_hostile_E.md` (Theorem E⁺), `second_reading_E_2.md` (joint form) |

## Content and origin of the proofs

| Statement | In the target | Proof taken from |
|---|---|---|
| Theorem 1(a), Corollary 2 | Theorem A | blind reconstruction, 2.5 (exponent 30ε in place of 550ε; one potential, a strategy in the game) |
| Theorem 1(b) | Theorem B | blind reconstruction, 2.4 (same exponent η²/24) |
| Theorem 3 | Theorem E⁺ of the audit for target 8, joint form of the second reader | **joined by the integrator**: Lemma 2.2 of the paper (extended to complex scalars) inside the frame of Theorem E⁺; exponents 33ε and 66ε in place of 170ε and 340ε |
| Theorem 4 | Theorem C | blind reconstruction, 2.2 (k ≤ log*(m)+1) |
| Proposition 5 | Proposition 5 | blind reconstruction, 2.3 |
| Proposition 6 | Proposition 7 | both texts |

Proposition 6 of the target (linear noise) is not in the paper. New compared with `paper/coefficient-problem-reduction`: everything except the order of the exponent in Corollary 2.

## Points that a paper auditor should attack

1. **Theorem 3 (Section 4)**: this text was in none of the checked files. In particular (2.2) for complex scalars, the start with 11 and 12 moves, the tail (4.2), infinite systems, the exponents.
2. Section 3: existence of the sets H_k and Q_k, the budget 0.92η²b², the invariant (3.7), the choice of K.
3. Lemma 2.2: the values of φ and φ' at r, the stop condition, the number of moves.
4. Section 5: the claim (5.2) and the count of the vectors.
5. Section 6: the quoted theorem of Mendelson and Vershynin; Step 5.
6. Section 1.5: does the text say clearly that Theorem 1(b) is about the method and not about L(V)?

`code/test_fine_step.py` is a random test of (2.1) and (2.2), no violation; it is evidence only.
