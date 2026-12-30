Curated by Paata Ivanisvili

# Data and programs for the paper "No reflectionless measures in the middle range"

## The data

**`cert_S_1333_1400.txt`: the functions H, F_a, F_b, F_c of Section 6.** All numbers are integers.

- Line 2: 1000·s_ref, then for each of s′, ℓ, m, i₀, j₀, η, η₁, η₂ two numbers u, v; the parameter is (u + v(s − s_ref))/1000. Here s_ref = 7/5. (i₀, η, η₁, η₂ are used for the scaling only: the exponents β in Section 6.3 are −s−1, −i₀, −s−3+η, −s−1−η₁ near the pole, and s′+1+η₂ for c at infinity.)
- Line 3: 10⁶·s_m and 10⁶·h, centre and half-length of the interval of s; number of terms.
- Every further line: type, q, l, l′, j, j′, g, g′, k, c₀, c₁. The type is H, A, B, C for H, F_a, F_b, F_c. The term is c·f for H, c·f·P for q = 1, and c·f·p for q = 0, with
  f = ϱ^λ |p|^μ ((1+|p|²)/2)^{ν/2} (|p|²−1)^k, λ = (l + l′(s − 7/5))/1000, μ = (j + j′(s − 7/5))/1000, ν = (g + g′(s − 7/5))/1000,
  c = (c₀ + c₁(s − s_m)/h)·10⁻⁹.
  For all terms l′ = j′ = −1000 and g′ = 2000; this is the common factor w^{7/5−s} in the paper.

## The proof of Proposition 6.4

**`verify_S.cpp`**: the program of Section 6.4 (one file, no libraries).
`g++ -O2 -march=native -frounding-math -ffp-contract=off -std=c++17 -o verify_S verify_S.cpp ; ./verify_S cert_S_1333_1400.txt all 8 0.125 0.0625 80 0 1 1`
The arguments are: data, regions, order of the Taylor polynomials, half-widths of the first cells in log z and in the angle, exponent of the last cell (z ≤ e^{−80}), and "one layer for the whole interval of s". The compiler options are necessary, because the program changes the rounding mode. Output of a complete run: `verify_S_output.txt`. The last line must contain VERIFIED and "failures 0".

**`check_matrix.py`**, part (a): checks the conditions (4.1), (4.4), (4.5) and (5.5) with exact rational arithmetic. All exponents are affine functions of s, so the end points of the interval are sufficient. Command for both parts: `python3 check_matrix.py cert_S_1333_1400.txt 60 1` (number of random points and seed for part (b)).

**`second_program/`**: the second verification of Section 6.4, written independently from the statement and the data file. It needs no result of `verify_S.cpp`.
`python3 gen11.py ../cert_S_1333_1400.txt terms11.txt ; g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o cert11 cert11.cpp ; ./cert11 terms11.txt 110`
Output of a complete run (without the list of the boxes): `cert11_output.txt`. Every line must contain "failed 0".

**`third_program/`**: the third verification of Section 6.4.
`g++ -O3 -march=native -ffp-contract=off -std=c++17 -o indep_verify_S indep_verify_S.cpp ; ./indep_verify_S ../cert_S_1333_1400.txt 0` (then 1, 2, 3; about 4 minutes together). Output: `indep_verify_S_output.txt`. With the further arguments `1.4 1.401` the program treats this interval of s (remark at the end of Section 6.4; about 3 minutes; the output is in the same file).

## Evidence that is not a part of the proof

**`check_matrix.py`**, part (b): computes the matrix M(p;s) with 60 digits directly from formula (5.12), without the formulas of `verify_S.cpp`, and prints the smallest eigenvalue of the scaled matrix at random points (p,s). Output: `check_matrix.out`.

**`check_identity.py`**: tests the identity in Step 1 of the proof of Proposition 5.7 (the divergence of the field (5.8) is the integrand (5.6)) at eight random points in the half-space of ℝ⁴, for the functions of the data file; relative error about 10⁻⁴⁰. Command: `python3 check_identity.py cert_S_1333_1400.txt`. Output: `check_identity.out`.
