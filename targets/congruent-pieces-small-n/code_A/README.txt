Curated by Paata Ivanisvili

Programs for constructor_A.md (N230, congruent convex pieces). Everything is exact arithmetic; no output is used that is not checked by assertions or printed here.

pentagon_angles.py   Proposition 3.3 (angles of pentagons).  python3 pentagon_angles.py  (about 2.5 minutes; needs numpy, scipy: the linear programming routine only proposes
                     certificates, which are then verified with fractions)            -> output_pentagon_angles.txt
sporadic.py          Sections 3.2, 7.2, 7.3, 8.3, 8.4 (number fields).  python3 sporadic.py  (5 seconds; needs sympy for factoring integers)  -> output_sporadic.txt
check_forms.py       closed formulas of Sections 6, 7.1, 8 (symbolic).  python3 check_forms.py  (10 seconds; sympy)                          -> output_check_forms.txt
types.cpp, search.cpp  Section 9 (enumeration).  g++ -O2 -std=c++17 -o types types.cpp;  g++ -O2 -std=c++17 -o search search.cpp;
                     ./types n k > graphs.txt;  ./search n k < graphs.txt            (n = 7: 25 + 15 seconds for k = 3, 5 seconds for k = 4)     -> output_enumeration.txt
