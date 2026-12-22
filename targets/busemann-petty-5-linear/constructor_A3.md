Curated by Paata Ivanisvili

# Problem 5 of Busemann and Petty in dimensions @@LIST@@ (problem N112), part A3

Constructor A, target `busemann-petty-5-linear`. Tuesday 22 December 2026. Continuation of `constructor_A2.md` (dimension 6, frozen); that file is assumed to be known, all notation is from there.

**Status: PROVED WITH COMPUTER ASSISTANCE (interval arithmetic) for n ∈ {@@SET@@}. The proof is the one of `constructor_A2.md`; only the numbers are new. Not yet audited.**

> **Theorem 1′.** Let n ∈ {@@SET@@}, and let K = −K ⊂ ℝⁿ be a convex body such that h_K(u)·|K∩u^⊥| does not depend on u ∈ S^{n−1}. Then K is an ellipsoid.

*Proof.* Sections 1–6 of `constructor_A2.md` are written and proved for general n. Section 7.1 there is written for all n ≥ 6 (for n ≥ 7 the number Λ is λ_L|ν_L|, L = 400). Sections 7.2 and 7.3 are carried out with the same programs `verify.cpp`, `check_cover.py` and with the following certificates. In each dimension all certificates are verified and all cells are covered.

| n | exponents a₀,…,a₃ | certificates | with c₁ = 1 | boxes in 7.2 | cells in 7.3 | empty by Descartes | bound for R/r and c | files |
|---|---|---|---|---|---|---|---|---|
@@ROWS@@

So in each of these dimensions a solution in the normalization of Section 1 is the unit ball. ∎

**Commands.** In `code_A2/`, for each n: `./verify < certs_nN.txt > verify_nN.txt; python3 check_cover.py verify_nN.txt > cover_nN.txt` (N = n).

**Checks (floating point, evidence only).** `check_certificates.py certs_nN.txt`: the matrices in (S) are positive for l ≤ 2000, Ψ < 0 at random points, Ψ ≤ −const·((ρ−1)²+(b−1)²+(c−1)²) near the ball, EΨ > 0 for six convex bodies of revolution that are not solutions.

**What is not claimed.** n = 3, 4, 5 and dimensions that are not in the list. For larger n the search needs other exponents (for n ≥ 8 we took a₂ = −(n−2), a₃ = ⌊5n/2⌋) and more nodes t_j; there is no sign of an obstruction, but no uniform argument either. The remaining gap to `constructor_A.md` (n ≥ n₀, n₀ not computed) is finite but unknown.

**n = 5 (numerical evidence only).** Away from the ball (c ≥ 1.01) the semidefinite programme has solutions with room to spare. Near the ball certificates with T¹ = 0, τ = 0, or with T¹ġ(1) = 0, τ ⊥ ġ(1) (this is forced by the growth of λ_l|ν_l| like l^{1/2}, if the multipliers do not depend on c) and with an additional function (c−ρ)₊² in Proposition 2 have the margin −0.001 to −0.002 for c ≤ 1.004. A scaling argument suggests multipliers with T¹ of order (c−1)^{5/4} and τ of order (c−1)^{1/4}. This is the exact missing step for n = 5.
