Curated by Paata Ivanisvili

# The dimensions 14 ≤ n ≤ 64: proof text, certificates, two checkers

**Statement for each n.** Every convex body K ⊂ Rⁿ with 0 in its interior, for which h_K(u)·vol_{n−1}(K ∩ u^⊥) does not depend on u, is an ellipsoid with centre 0.

| file or folder | content |
|---|---|
| `PROOF_n14_n64.pdf`, `.tex` | complete proof; Appendix A explains the data files |
| `certs/n41.pk` … `n64.pk` | certificates for 41–64 in compact form |
| `../n014_n040/data/` | certificates for 14–40 (read directly by the checkers) |
| `checker1/`, `checker2/` | two checkers, written independently; final versions |
| `CHECKERS.md`, `NEGATIVE_TESTS.md`, `negative_tests/` | what was changed in the final versions; tests with false input |
| `compact/` | program that unpacks the compact files; reports of the runs with them |
| `FINAL_RUN_14_64.md`, `final_run/` | complete run of both checkers on the original archives |
| `programs/`, `variance/` | small programs for scalar statements of the text; Letwin's theorem and the variance bound |
| `LEMMA_29_30.md` | first form of Section 7.3 of the text; comments in the checkers refer to it |
| `READER_A.md`, `scan_fields.py`, `scan_fields.txt`, `reviews/` | readings of the checkers and of the text |

## How to check

Needed: Python 3.12 with python-flint 0.9.0 and numpy. All commands start in this folder; 8 is the number of processes.

**n = 41 to 64.** First unpack, then run both checkers:

    for n in $(seq 41 64); do python3 compact/compact.py unpack certs/n$n.pk data; done
    cd checker1; BP5_DATA=../data python3 check_parallel.py all 41 64 8 log1.txt; cd ..
    cd checker2; for n in $(seq 41 64); do python3 verify2_par.py ../data $n 8; done; cd ..

The folder `data/` is new. It contains the files that Appendix A of the text describes, compressed with xz. Program 1 must print `THEOREM n=<n>: OK` for every n, program 2 `n=<n> OK2`. One dimension: `python3 check_parallel.py 41 8`. Together about 3.5 core hours.

**n = 14 to 40.**

    cd checker1; BP5_DATA=../../n014_n040/data python3 check_parallel.py all 14 40 8 log1.txt; cd ..
    cd checker2; python3 verify2_cov.py -d ../../n014_n040/data all 14 40 log2.txt; cd ..

About half a core hour.

## Originals and compact files

The final run of 30 December 2026 used the original archives `certs_41.tgz` to `certs_64.tgz` (71 MB; md5 in the table of `FINAL_RUN_14_64.md`). They are not in this repository. The compact files were made from them: the multipliers were rounded to fewer digits, and the constant a of each certificate was lowered. The boxes are the same. So the compact files are certificates of their own, and both final checkers were run on the unpacked files again: `compact/RUN_*.md` (size, result and md5 for every n).

The unpacking program needs no trust. The checkers read what it writes and verify it completely.
