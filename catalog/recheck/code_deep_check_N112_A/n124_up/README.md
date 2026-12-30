Curated by Paata Ivanisvili

# Dimensions N >= 124 (direct comparison with the corrected parity constant)

**Proved here.** For every integer N>=124: if K is a convex body in R^N, 0 in its interior, and h_K(u)|K cap u^perp| does not depend on the unit vector u, then K is a centred ellipsoid.
The proof is computer-assisted (interval arithmetic); the text is PROOFS.md: Part P (position), Part U (all N>=200 at once), Part R (124<=N<=199, ten groups of dimensions).

**Inputs which are not proved here** (PROOFS.md, section 0): (I1) Letwin's variance inequality, (I2) the transport inequality with the constants 2.92 and 2.895, (I3) a<.19N, (I4) the fourth
cumulant bound 28.223N, (I5) C<1.32 for 124<=N<=199. (I4) and (I5) are used only for N<=199.

**Relation to arXiv:2612.41854v1** (main.tex l. 1502-1646 and 2484-3103). The plan is the one of Part IV of that paper. Its sharper parity test (l. 2723-2726) is wrong; PROOFS.md R.3 contains the correct test, and
all numbers here use it. The printed scores for 124-164 rest on that test and are not used.

## How to run
    bash run_all.sh            # everything below, output logs/final.log ; needs python3 with python-flint and a C++17 compiler (x86-64)
The verifier alone:
    cd cpp && g++ -O2 -std=c++17 -frounding-math -ffp-contract=off -o verify verify.cpp && ./verify 124 199 ../cert/cmp.txt ../cert/cells/c_*.txt
Search for a certificate (not needed for the proof; it rewrites the library cert/rows.txt if it finds new rows):
    cd cpp && g++ -O2 -std=c++17 -frounding-math -ffp-contract=off -o cover cover.cpp && ./cover 185 199 ../cert/cmp.txt ../cert/rows.txt new.txt

## Files
| file | role | statement in PROOFS.md | cpu |
|---|---|---|---|
| code/interior_check.py | proof (arb) | P.3 interior maximizer, all N>=116 and N>=130 | 0.13 s |
| code/prove_unbounded.py 200 76 | proof (arb) | Part U, (U0)-(U8): all N>=200 (`248 38`: all N>=248) | 23 s |
| code/scalar_facts.py | proof (exact, arb) | R.0a, (S1)-(S9) | 0.27 s |
| code/check_kernels.py | proof (exact) | R.8, kernels and the functions g | 0.12 s |
| code/trace_identities.py | proof (exact) | (9.5), traces of products of Hessians | 0.61 s |
| code/cmp_table.py | proof (arb), writes cert/cmp.txt | (8.3), comparison laws | 2 s |
| cpp/verify.cpp with certio.hpp, cell.hpp, chain.hpp, rowlp.hpp, ival.hpp | proof (outward rounded intervals), no search | Part R, all cells, covers, list of dimensions | 9.9 s |
| cert/cells/c_n_u.txt | certificates: cells and parameters of the groups n..u (format: cpp/certio.hpp) | Part R | |
| cert/cmp.txt | table of the comparison laws | (8.3) | |
| cpp/cover.cpp, cert/rows.txt | search program and its library of rows; not part of the proof | | |
| REVIEW_n90.md, code/review_n90_*.py, logs/review_*.log | independent review of the joint matrix system for 90<=n<=123 and its test programs (they need the folder of that system as argument) | | |
| run_all.sh, logs/final.log | runs all proof programs; its output, with md5 sums of the files used | | about 70 s in all |

## Result
N>=200 (76 strips of a/N): 223y/150 <= 0.979477723 < 1 (N>=248, 38 strips: <= .628068987).
124<=N<=199, bounds of cpp/verify (pass 1 proves p/a<1, pass 2 proves Psi^+_r(p/a)<1; the search stops to subdivide at .9994, so values near .9994 are not the true size of the score):

| N | cells pass 1 | max p/a (pass 1) | cells pass 2 | max score (pass 2) |
|---|---|---|---|---|
| 124-125 | 10 | 0.858192655 | 60 | 0.999377613 |
| 126-128 | 10 | 0.861612133 | 63 | 0.999390785 |
| 129-132 | 10 | 0.825798920 | 38 | 0.999396461 |
| 133-137 | 10 | 0.778615174 | 25 | 0.999314695 |
| 138-143 | 10 | 0.723498290 | 18 | 0.999228673 |
| 144-150 | 10 | 0.663462740 | 16 | 0.985197916 |
| 151-159 | 10 | 0.635079937 | 16 | 0.944374594 |
| 160-170 | 10 | 0.566749945 | 16 | 0.843787354 |
| 171-184 | 10 | 0.498919863 | 16 | 0.744132534 |
| 185-199 | 10 | 0.420746410 | 16 | 0.627859028 |

Total: 384 cells.
