Curated by Paata Ivanisvili

Programs for Appendix A (proof of the inequalities (C1), (C2), (C3)).

1. `python3 c1_c3.py` proves (C1) and (C3) with ball arithmetic and writes `coef_c2.txt`. Needs python-flint.
2. `python3 c2_tail.py` proves the bounds for the terms n > 240 that are used in `c2.cpp`.
3. `g++ -O2 -march=native -frounding-math -fno-fast-math -ffp-contract=off -pthread -o c2 c2.cpp && ./c2` proves (C2) with directed rounding (a few seconds on eight cores). Run it in the folder that contains `coef_c2.txt`.

The outputs are in the `.log` files. In the programs the function D_n(z) of the paper is called R_n(v).
