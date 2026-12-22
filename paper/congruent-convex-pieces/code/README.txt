Curated by Paata Ivanisvili

Programs for the paper "Dividing an equilateral triangle into congruent convex pieces" (main.tex in the directory above). All decisions are made in exact arithmetic.

pentagon_angles.py   Proposition 4.2 (angles of pentagons).  python3 pentagon_angles.py   (about 2.5 minutes; numpy and scipy only propose certificates,
                     which are then verified with fractions)                                                     -> output_pentagon_angles.txt
tables.py            the two tables of Section 10 (number fields).  python3 tables.py   (5 seconds; sympy)       -> output_tables.txt
types.cpp            Section 11: list of the graphs.      g++ -O2 -std=c++17 -o types types.cpp;    ./types n k > graphs.txt
search.cpp           Section 11: angles and lengths.      g++ -O2 -std=c++17 -o search search.cpp;  ./search n k < graphs.txt
                     (n = 7: about one minute in total for k = 3, 4, 5)                                          -> output_enumeration.txt
check_formulas.py    symbolic check of the closed formulas in Sections 4-9; not needed for the proofs.  python3 check_formulas.py  (5 seconds; sympy)
                                                                                                                 -> output_check_formulas.txt
