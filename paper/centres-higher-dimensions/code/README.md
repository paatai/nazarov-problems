Curated by Paata Ivanisvili

# Programs of the paper `centres-higher-dimensions`

Every program prints a last line that says whether the statement is proved. Outputs of complete runs are in the files `out_*.txt` and `cert_N121_d3_sb_iv_output.txt`. The programs in Python need the package python-flint (library Arb) or mpmath, as noted. The C++ programs were compiled with g++ 13; the options in the table are necessary for the correct rounding.

| Place in the paper | Program | What it proves | Command | Time (one processor) |
|---|---|---|---|---|
| Section 3.5, d = 5, 6 | `thm1_numbers.py` | the numbers in the last step for d ≥ 5 (ball arithmetic, python-flint) | `python3 thm1_numbers.py` | 1 s |
| Proposition 4.2 | `nu_table.py` | table of the masses m_j and moments c_j of the measure μ, 60 digits, rounded in the safe direction; writes `nu_table.h` (mpmath) | `python3 nu_table.py` | 1 s |
| Proposition 4.2, region I | `thm2_region1.cpp`, with `ivl.hpp`, `nu_table.h` | all boxes with 0 < ϱ ≤ 0.1: 102822 boxes | `g++ -O2 -ffp-contract=off -fopenmp thm2_region1.cpp -o region1 ; ./region1` | 1 s |
| Proposition 4.2, region II | `thm2_region2.cpp`, with `ivl.hpp`, `nu_table.h` | all boxes with 0.06 ≤ ϱ ≤ 2, T ≥ 0.03: 2190796 boxes; also the case T ≤ ϱ/2 | `g++ -O2 -ffp-contract=off -fopenmp thm2_region2.cpp -o region2 ; ./region2` | 2 min |
| Remark 4.3 | `theorem2_own.cpp` | second, independent proof of Proposition 4.2: 122511 + 2232116 boxes | `g++ -O2 -frounding-math -ffp-contract=off theorem2_own.cpp -o own2 ; ./own2 S ; ./own2 L` | 20 s |
| Section 5, Statement (C) | `cert_N121_d3_sb_iv.cpp` | the computer part of Theorem 1 for d = 3: 17 parts, 743945 boxes | see the head of the file and of the output | 30 min |
| Section 5, second program | `cert_N121_d3_sb_iv_log.cpp`, `check_N121_d3_sb_boxes.cpp` | the first one is a variant that writes the list of all boxes (0.8 GB; not kept); the second one reads the list and proves Statement (C) with own bounds and own interval arithmetic | `out_N121_d3_sb.txt` has the commands | 12 min + 3 min |
| Section 5, numbers in the text | `d3_constants.py` | 34 inequalities between explicit numbers (python-flint) | `python3 d3_constants.py` | 1 s |
| Section 7, first program | `partA_radius.py` | the inequality in one variable for \|g−o\| ≤ (3/5)R (python-flint) | `python3 partA_radius.py` | 1 s |
| Section 7, second program | `partA_small.py` | two statements in one variable for small G (python-flint) | `python3 -u partA_small.py` | 5 s |
| Section 7, third program | `partA_main.cpp` | the main term A > 0.0201: 5091 boxes | `g++ -O2 -frounding-math -ffp-contract=off partA_main.cpp -o main3 ; ./main3` | 1 s |
| Section 7, fourth program | `partA_ends.cpp` | the terms of the ends: 218082 boxes | `g++ -O2 -frounding-math -ffp-contract=off partA_ends.cpp -o ends ; ./ends` | 1 to 4 min |
| Section 7, second programs | `own_h2_BC.cpp` | independent proofs of Lemma 7.11 (4832 boxes) and Proposition 7.12 (263574 boxes) | `g++ -O2 -frounding-math -ffp-contract=off own_h2_BC.cpp -o own_h2 ; ./own_h2 B ; ./own_h2 C` | 1 min |
| Theorem 5(b), Table 3 | `thm5_values.py` | the numbers 𝓔_m, 𝓔′_m for 2 ≤ m ≤ 8 and the condition 𝓔_d−𝓔_{d−1} < r_d for 3 ≤ d ≤ 7 (python-flint) | `python3 thm5_values.py` | 2 s |
| Remark 6.13(b) | `remark_bo_d3.py` | the convex hull of eight points of the sphere with \|b−o\| = 0.3596… w̄ in ℝ³; facets with rational numbers, then ball arithmetic (python-flint) | `python3 remark_bo_d3.py` | 1 s |

## Names in the comments of the programs

The comments of the older programs name the texts from which this paper was made:
- `constructor_A.md`, Theorem 1 and Section 1.6: Theorem 1 and Section 3.5 of the paper; Theorem 2, (2.3), region I and II: Proposition 4.2 and Section 4.3. The numbers `rho`, `s`, `nu`, `G` of these programs are ϱ, σ, μ, 𝒢 in the paper.
- `HIGHER_1.md`, Section 3, Statement (C): Section 5 of the paper.
- `HIGHER_2.md`, Sections 4, 5, 10.2, 10.3: Section 7 of the paper.
