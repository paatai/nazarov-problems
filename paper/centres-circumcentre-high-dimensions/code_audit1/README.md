Curated by Paata Ivanisvili

# Programs of paper audit 1 (centres-circumcentre-high-dimensions, N121)

| Program | What it does | Output |
|---|---|---|
| `make_nodes.py`, `nodes.h`, `own_four_variables.cpp` | own proof of Lemma 2.3 and of (2.13), d = 8, outward rounding (rounding mode down; nodes from ball arithmetic); less than 1 second | `own_four_variables.txt` |
| `soundness.py`, `lib.cpp`, `explore.py`, `explore2.py` | random test of the box bounds against numerical integration | last two lines of `own_four_variables.txt` |
| `numbers_sec2.py` | all other numbers of Section 2, ball arithmetic | `numbers_sec2.txt` |
| `test_prop22.py`, `test_sec3.py`, `test_h1d.py` | random tests of Proposition 2.2, Lemma 3.1, h_(1,d) = c_d/2; expansion of c_n | `tests_random.txt` |
| `check_sec5.py` | both polygons of Theorem 4 in ball arithmetic; formula (5.3) | in the report |
| `h_family1.py`, `h_family2.py` | numerical lower bounds for h_(m,d), d = 3 to 13 (no proof) | in the report |
| `rev_test.py` | search for counterexamples to Theorem 1 among bodies of revolution (no proof) | in the report |
| `apply_fixes.py`, `O1_shorter_proof.md` | puts the replacement texts of the report into a COPY of main.tex | compiles, 16 pages |

Commands: `python3 make_nodes.py 160 > nodes.h; g++ -O2 -march=native -frounding-math -fopenmp own_four_variables.cpp -o own4; ./own4 1 0; ./own4 2 0` (region, margin).
`g++ -O2 -march=native -frounding-math -fopenmp -shared -fPIC lib.cpp -o lib.so; python3 soundness.py`. Python packages: numpy, scipy, mpmath, python-flint.
