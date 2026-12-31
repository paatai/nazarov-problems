# Curated by Paata Ivanisvili. Repetition of the computations (REPRODUCE.md) by the integrator, 30 December 2026: programs of code_E, code_A, code_P and the unpacked data files in one folder.
export OMP_NUM_THREADS=2
for p in outgen certlow verE certup verify_full_S lpup outT lpT testreal; do nice g++ -O3 -march=native -fopenmp -o $p $p.cpp 2> $p.gcc || echo "compile error $p"; done
t(){ echo "== $*"; date +%H:%M:%S; }
( t certificate P; export CC=2.6 EE=.1 CX=3 CL=5 AA=2 STR=1 LPM=3 GRID=1,2,2,2,2,2; LOAD=gT128.bin nice ./outT 128 11 copy.bin 0 1 1e-8 1.02; nice ./lpT gT128.bin 7 4 128 32 12; nice ./testreal gT128.bin 250 90 7; date +%H:%M:%S ) > P.log 2>&1
( t exact growth; TOPSW=1 KVMIN=3 KVMAX=4 GT=1e-11 nice ./verify_full_S h64.bin 2.85 8 32 25 lp64.bin; t certup; nice ./certup 64 14 16 lp64.bin 7 4 128 32 11; date +%H:%M:%S ) > S2.log 2>&1
( t plain; PLAIN=1 GT=1e-11 KVMIN=3 KVMAX=4 nice ./verify_full_S h64.bin 2.85 8 32 25; date +%H:%M:%S ) > S1.log 2>&1
( t verE; nice ./verE h64.bin 25 32; date +%H:%M:%S ) > E1.log 2>&1
( t outgen; nice ./outgen 256 12 g256.bin; sha256sum g256.bin; t certlow fine; nice ./certlow g256.bin 1.25 128 64 0.00025 0.000244140625; date +%H:%M:%S ) > L.log 2>&1
echo finished > done.flag
