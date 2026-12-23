Curated by Paata Ivanisvili

Programs and certificates for the paper "The fifth Busemann-Petty problem in dimensions five to twelve".
In the following N stands for one of the dimensions n, 5 <= n <= 12.

1. FILES

  certs_nN.txt          the certificates (sets of multipliers) for n = N
  verify.cpp            proof of Proposition 5.1: conditions (S), (P), (P') for every certificate
  verify_nN.txt         its output
  cover.py              proof of Proposition 5.2: the certificates cover all parameters (c,v,w)
  cover_nN.txt          its output
  second_verify.py      second verification of the certificates, other methods and other arithmetic (Section 5.6)
  second_verify_nN.txt  its output
  second_cover.py       second proof of Proposition 5.2 (Section 5.6)
  second_cover_nN.txt   its output
  search.py             the search for the certificates; heuristic, not a part of the proof

2. FORMAT OF THE CERTIFICATES

Lines that begin with # are comments.  The other lines are blocks, one block for each set of multipliers.
The notation is that of Section 4.1 of the paper; the numbers are separated by blanks or line ends.

  n 4 e I J M                             e = 0: condition (P);  e = 1: condition (P'), then c1 = 1
  c1 c2 r R
  a_0 a_1 a_2 a_3                         a_0 = n-1, a_1 = n+2
  T^0                                     16 numbers, row by row
  T^1                                     16 numbers, row by row
  sigma                                   4 numbers
  tau                                     4 numbers
  eta Z mu_1(1) mu_2(1) mu_1' mu_2'       mu_i(c) = mu_i(1) + mu_i' (c-1)
  I lines   alpha_j beta_j omega_j
  J lines   t_j gamma_j
  M lines   d_j m_j zeta_j

The numbers are read as binary64 numbers (rounding to nearest).  These binary64 numbers are the multipliers.

3. COMMANDS

First verification (needs a C++ compiler; cover.py needs Python 3 with mpmath and numpy):

  g++ -O2 -frounding-math -ffp-contract=off -o verify verify.cpp
  ./verify < certs_n5.txt > verify_n5.txt
  python3 cover.py verify_n5.txt > cover_n5.txt

The options are necessary, because verify.cpp works with the rounding mode "upward" of the processor.  The program
tests at its start that directed rounding works.  Its last line must say that all certificates are verified.
cover.py uses only the certificates that are marked VERIFIED in its input; its last line must be "RESULT: True".

Second verification (needs Python 3 with python-flint):

  python3 second_verify.py certs_n5.txt > second_verify_n5.txt
  python3 second_cover.py second_verify_n5.txt > second_cover_n5.txt

The last line of the first output must say that all certificates are verified; the second output must contain "ALL COVERED".

Running times on one processor, in seconds:

     n    verify    cover.py    second_verify.py    second_cover.py
     5         3          85                  90                  2
     6         1          63                  10                  2
     7         1          67                  11                  3
     8         1          88                  12                  4
     9         1         120                  18                  4
    10         1         148                  11                  5
    11         1         173                  12                  6
    12         1         192                  19                  7

4. SEARCH

search.py needs numpy, scipy and cvxpy.  It overwrites certs_nN.txt and writes a state file; run it in a copy of this directory:

  python3 search.py 7 600        n = 7, at most about 600 seconds; the same command continues the search

This is the last version of the program.  It was used for n >= 9.  The certificates for n <= 8 were found with earlier versions,
which differ in details (exponents a_2, a_3, terms with zeta_j, scaling).  Every run of the search gives other certificates.
