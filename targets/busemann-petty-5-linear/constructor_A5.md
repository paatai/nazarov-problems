Curated by Paata Ivanisvili

# Problem 5 of Busemann and Petty in dimension 12 (problem N112), part A5

Constructor A, target `busemann-petty-5-linear`. Tuesday 22 December 2026, 15:47 PT. Continuation of `constructor_A3.md` and `constructor_A4.md` (both frozen).

**Status: PROVED WITH COMPUTER ASSISTANCE (interval arithmetic) for n = 12. Not yet audited.**

> **Theorem 1‴.** Let K = −K ⊂ ℝ¹² be a convex body such that h_K(u)·|K∩u^⊥| does not depend on u ∈ S¹¹. Then K is an ellipsoid.

*Proof.* Lemma 1 and Propositions 2, 3 of A3 (every n ≥ 3), the test for the high degrees of A4, Section 1 (b), and the following certificates. All of them are verified, and all cells of the parameter region are covered. ∎

| n | exponents a₀,…,a₃ | certificates | with c₁ = 1 | boxes | largest upper bound in (P) | cells of the (c,v₀,w)-region | of these empty by the rule of Descartes | bound for R/r and c |
|---|---|---|---|---|---|---|---|---|
| 12 | 11, 14, 6, 20 | 128 | 2, for 1 ≤ c ≤ 1.004 | 303366 | -3e-09 | 586863 | 307852 | 1.894007 |

*Commands, in `code_A5/`:* `g++ -O2 -frounding-math -ffp-contract=off -o verify4 ../code_A4/verify4.cpp; ./verify4 < certs_n12.txt > verify_n12.txt; python3 check_cover5.py verify_n12.txt > cover_n12.txt`. `verify4.cpp` is the frozen program of A4. `check_cover5.py` is `code_A2/check_cover.py` with one changed line: the upper end of the range of v₀ is rounded up, as asked for in the audit of A2 (fix 2). The search is `code_A4/search4.py` (heuristic, not part of the proof).

*Independent floating-point check* (`code_A3/check3.py`, evidence only): smallest scaled eigenvalue in (S) 1.56e-08; largest Ψ at random points -1.10e-05; largest Ψ/((ρ−1)²+(b−1)²+(c−1)²) for c₁ = 1 -6.70e-02; smallest EΨ for six bodies that are not solutions 3.8e-08. The signs are as they must be.

*md5:*

    0a5eea65fff48f763726d399cffc3e79  code_A5/certs_n12.txt
    837356a676a09023cb267721f5dd98f4  code_A5/verify_n12.txt
    93af3f20c4e93195aa047234fe906bb8  code_A5/cover_n12.txt
    245dbdba09cf13c701c698031e9f95a5  code_A5/check3_n12.txt
    e9cbb17786e8806014d668d8a010dcaf  blind_statements_A5.md
    d7e1370e5d442ebc5e5bf2aa80770d16  code_A5/check_cover5.py
    5723086a9c3c30d2dfbb80a8496ecd47  code_A4/verify4.cpp

*Not claimed:* n = 3, n = 4, n ≥ 13. For n = 13 the search has no solutions at c ≈ 1.19, 1.32, 1.52 (A4, Section 3).

# Errata after the audit (22 December 2026, 16:36 PT)

The text above is unchanged (md5 8c44184913a7e5593639cd4a8cc2593b). No step of the proof changes.

1. The theorem is computer-assisted; read "Theorem 1‴ (computer-assisted)".
