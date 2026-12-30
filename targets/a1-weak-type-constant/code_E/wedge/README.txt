Curated by Paata Ivanisvili
Wedge scheme (constructor_E.md, Section 6). Files: solve4.cpp (+cert4.h) solver; verify.cpp checker (independent of the solver; also reads the older files without wedge);
mesh2.py graded grid; getg.cpp extracts the generators (g on the grid; for the other levels only the diagonal, the line a=c above c, the line b=B); data/*.g.gz generators.
Rebuild and check, example Q=2, certificate A:
  g++ -O3 -march=native -ffast-math -fno-finite-math-only -o solve4 solve4.cpp;  g++ -O2 -march=native -o verify verify.cpp
  g++ -O2 -DEXACT -o verify_exact verify.cpp -lgmpxx -lgmp
  gunzip -k data/Q2_A.g.gz
  G="1 0.0625 $(python3 mesh2.py 0.015625 0.0009765625 4.57421875 4.5859375 7)"
  LOADG=data/Q2_A.g DP=0.015625 DT=2.5e-6 ./solve4 2 Q2_A.bin 4.5859375 2.5e-7 1.08 300 $G        (half a minute; writes the full data, 250 MB)
  ./verify Q2_A.bin 0.0000025 25          -> C(2) <= 4.580103, 0 failures   (./verify_exact: same command, rational arithmetic)
Without LOADG the same command computes the certificate from the beginning (6 minutes).
Certificate D (Q=2): LOADG=data/Q2_D.g DP=0.015625 DT=6e-7 ./solve4 2 Q2_D.bin 4.58203125 6e-8 1.08 400 1 0.03125 4.0703125 0.0078125 4.44921875 0.00390625 4.54296875 0.001953125 4.56640625 0.0009765625 4.58203125 0.00048828125 4.5859375 0.00048828125 4.59375 0.0009765625 4.609375 0.001953125 4.640625 0.00390625 4.703125 0.0078125 4.828125 0.015625 5.078125 0.03125 5.578125 0.0625 6.328125 0.125 6.578125 0.25 6.828125 0.125 6.953125 0.0625 7.015625 0.03125 7.046875 0.015625 7.0625 0.0078125 7.0703125 0.00390625 7.07421875 0.001953125 7.076171875 0.0009765625 7.07666015625 0.00048828125
  ./verify Q2_D.bin 0.0000006 27          -> C(2) <= 4.576400, 0 failures
