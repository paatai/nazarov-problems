Curated by Paata Ivanisvili

Programs and certificates for the paper "The eighth Busemann-Petty problem in dimensions five and six" (Section 7).

Verification (this is the part that is used in the proof; interval arithmetic, C++17, no libraries):

  g++ -O2 -std=c++17 -frounding-math -ffp-contract=off -o verify5 verify5.cpp
  g++ -O2 -std=c++17 -frounding-math -ffp-contract=off -o verify6 verify6.cpp
  g++ -O2 -std=c++17 -frounding-math -ffp-contract=off -o region6 region6.cpp
  python3 convert5.py p8_n5_certificates.json | ./verify5                 (n = 5; output: verify5.txt)
  python3 convert6.py p8_n6_certificates.json | ./verify6                 (n = 6, lambda >= 1.003; output: verify6.txt)
  python3 convert_region6.py region_n6.json | ./region6                   (n = 6, lambda <= 1.003; output: region6.txt)

The last lines of the outputs must be "ALL PROVED", "ALL PROVED" and "REGION PROVED".

Second verification (Python with numpy and mpmath; the certificates in interval arithmetic; the inequalities (5.7) and (6.2), the function g, the caps
and the numbers A_p + l_p s_max only in double precision with a safety margin):

  python3 verify_n5.py p8_n5_certificates.json                            (output: verify_n5.txt)
  python3 verify_n6.py p8_n6_certificates.json                            (output: verify_n6.txt)
  python3 verify_region_n6.py                                             (output: verify_region_n6.txt)

Second proof for n = 6 (Section 7.5; Python with python-flint, ball arithmetic with 200 bits):

  python3 second_n6.py second_n6_certificates.json                        (output: second_n6.txt; last line "ALL VERIFIED")

and a second verification of the same certificates without that library (C++17, interval arithmetic with long double end points):

  g++ -O2 -std=c++17 -frounding-math -o second_n6 second_n6.cpp
  python3 convert_second_n6.py second_n6_certificates.json | ./second_n6  (output: second_n6_cpp.txt; last line "ALL VERIFIED")

Search programs for the first proof (not needed for the proof; numpy, scipy, mpmath, python-flint):

  search_n5.py 5, search_n6.py 6 1.003 2.666666666666667 .0004 records.json, search_region_n6.py
