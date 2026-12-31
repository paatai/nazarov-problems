Curated by Paata Ivanisvili
Programs for Section 5 of n027_def_L_blind_reconstruction.md (one core, about one hour in total).
g++ -O2 -march=native -o outer2 outer2.cpp ; g++ -O2 -march=native -o lp2 lp2.cpp
./outer2 128 60 r128.bin 11 0.0078125 64 6
./outer2 256 60 q256.bin 11 0.0078125 64 6 r128.bin
./outer2 512 10 q512.bin 11 0.0078125 64 6 q256.bin
./lp2 512 q512.bin 1.25 8000 128 128        (P >= 1.26918270)
results.txt: all runs that are quoted in the report.
