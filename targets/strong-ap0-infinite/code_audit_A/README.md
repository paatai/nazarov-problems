Curated by Paata Ivanisvili

# code_audit_A (hostile audit A of `constructor_A.md`)

Independent scripts; none of them imports or copies code from `code_A/`. Floating point, evidence only. Run with `OMP_NUM_THREADS=2 nice -n 10 python3 <file>`
(numpy, scipy, cvxpy). Outputs are the `.out` files with the same name.

| File | What it tests |
|---|---|
| `propA_checks.py` | Proposition A on random decompositions with multi-dimensional summands: the minimal norm of the lifting X (semidefinite programme) equals the largest corner norm; the form tau is triangular; the values of phi lie in the sector; the growth bound for phi; extremal value K*(N) for Q near 1 and Q large |
| `propA_sdp_large.py` | extremal value K*(N) up to N = 32 (reflection symmetry imposed), comparison with N^beta and with the exponent log_2(1+rho) of the doubling argument |
| `exponentials.py` | Lemmas 4-7: Fourier coefficients of the weight by quadrature, projection norms up to N = 512, all constants in (8.2)-(8.5) for 50 values of beta and N up to 1024, slope of the alternating multiplier norm |
| `dyadic_weights.py` | Theorem 4: W_N cell by cell from the definition, A_2 constant over all dyadic intervals, K_N, multiplier norms; the direct sum of (c) with three summands; the ratio in (d) for p = 1.3 and p = 4 |
| `strong_condition.py` | Theorem 3(a): inequality (7.1) and the bound for P_m in the new norm on random weights, also strongly non-doubling ones; Theorem 1(i) with quotients of codimension 1, 2, 3; Theorem 1(iv) |
| `theorem5.py` | Theorem 5: the A_2 constant over a fine grid of intervals (exact averages), and a direct discrete Hilbert transform test |
| `examples.py` | the examples in Theorem 1(vi) and Theorem 3(b); Theorem 2(c) on weights with bounded scalar A_infinity constant and unbounded strong constant |
| `n002_sheet.diff` | patch for the problem sheet; apply with `patch -p1` from the repository root |
