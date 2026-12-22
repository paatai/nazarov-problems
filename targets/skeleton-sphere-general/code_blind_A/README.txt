Curated by Paata Ivanisvili
Own programs for the blind reconstruction of targets/skeleton-sphere-general (evidence only, not used in the proofs).
skel.hpp        critical points (Newton, checked by S = k + M - 2) and separatrices (Runge-Kutta) of U = sum w_i log|x-a_i| on the sphere
n4.cpp          N = 4: explicit family with a double edge and a maximum of degree two; survey of 20000 random configurations
replace.cpp     Theorem 1 as a statement on labelled graphs, random data, cluster size t -> 0
two_max.py      Theorem 3 and the flux identity for the inner angle        | input for driver.cpp
double_edge.py  Theorem 4 for N = 4,...,7                                    | input for driver.cpp
loops.py        Theorem 5 (values of U on the invariant axis are decisive)    | input for driver.cpp
Build: g++ -O2 -std=c++17 -o NAME NAME.cpp ; use: python3 two_max.py | ./driver
