Curated by Paata Ivanisvili

Programs for constructor_A2.md. None of them is needed for the proofs; check_2p.py checks the formulas, the others are controls.

check_2p.py       closing equations, linear forms, areas, discriminants (sympy, exact): python3 check_2p.py                -> output_check_2p.txt (15 seconds)
corner_test.py    filling of a corner of the triangle with given pentagons (floating point): python3 corner_test.py        -> output_corner_test.txt (3 seconds)
fast.cpp, mark.cpp   lists of marked dual graphs from the output of plantri (Brinkmann, McKay; not included):  plantri -a N | ./fast 5 | ./mark n 5 > graphs.txt   with N = n+3
                  (n = 14: 129664753 triangulations, 104176 pass the filter, 6516 marked graphs, 2 minutes)
pent_fixed.cpp, pent_fixed.py   second program for pentagons, with prescribed angles:  ./pent_fixed n < graphs.txt > labellings.txt;  python3 pent_fixed.py labellings.txt
                  results of both programs for n = 9,...,14 in output_pentagons_9_14.txt
