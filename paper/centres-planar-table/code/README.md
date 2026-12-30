Curated by Paata Ivanisvili

# Programs for the paper "Seven sharp inequalities for the centres of a planar convex body"

| Program | Proves | How to run | Time |
|---|---|---|---|
| `enclose_partI.py` | digits of k_R, k_w, C_w, phi_w, C_w' (Theorems 1, 2(a)); not needed for the proofs | `python3 enclose_partI.py` | 1 s |
| `cert_N121_plane_diam.py` | (P1) to (P5), Theorem 2(b) | `python3 cert_N121_plane_diam.py` | 1 s |
| `cert_N121_centroid.py` | (R0), (R1), (R3), (R4), (R5), Theorem 3 | `python3 cert_N121_centroid.py` | 3 s |
| `cert_N121_ds.py` | (R2), Theorem 3 | `python3 cert_N121_ds.py` | 1 s |
| `cert_N121_centroid_boxes.cpp` | (R6), Theorem 3 | `g++ -O2 -frounding-math -ffp-contract=off cert_N121_centroid_boxes.cpp -o boxes; ./boxes 0 .93 93` | 10 to 20 s |
| `test_bodies.py`, `test_formulas.py` | nothing; tests in floating point (the seven optimal bodies as polygons; formulas of Section 4) | `python3 test_bodies.py` | 5 s |

The Python programs need the package python-flint (tested with version 0.9.0), the tests numpy and scipy. Each certificate ends with "all parts proved" or, for the C++ program, "proved, 19386 boxes, 0 failures". Outputs: `out_*.txt`, runs of 29 December 2026, 23:44 PT; `out_cert_N121_centroid.txt`, run of 30 December 2026.

Changed after the paper audits: in `cert_N121_centroid.py` the half-width `rad` of the box in (R0) is 1e-15 (before: 1e-12); so all printed digits of C_* are proved. The other programs are the ones that both paper auditors read and ran. The number 19386 of the C++ program counts also the boxes that were divided further. The 10388 boxes of the final cover were counted with a copy of the program, `../code_audit1/boxes_count.cpp`.

Names in the programs and in the paper: `gs`, `ts`, `Gs` are gamma_*, tau_*, G_*; `Bd` is the number B of (6.4) in the paper, `R` the function R(s), `Om` the function Omega; k3, k4, phi6 are k_w, k_R, phi_w. The numbers in the comments of the programs refer to `PLANE_1.md` in `targets/centres-table-complete` (`enclose_partI.py`: to `constructor_A.md` in `targets/centres-planar-table`). They correspond to the paper as follows.

| Program | Comments | Paper |
|---|---|---|
| `cert_N121_plane_diam.py` | Section B.6; (B.6); (*) | Sections 5.7 and 5.8; (5.11); (5.6) |
| `cert_N121_centroid.py` | Part 0; Part 1; Part 2; Part 5 | (R0); (R3); (R4) and (R5); (R1) |
| `cert_N121_ds.py` | Proposition A10; Lemmas A2, A6, A8 | Proposition 6.12 and (R2); Lemmas 6.3, 6.7, 6.10 |
| `cert_N121_centroid_boxes.cpp` | Parts 3 and 4; Lemma A4 | (R6); Lemma 6.5 |
| `enclose_partI.py` | Theorems I, II; Lemma I.1; (1.1) | Theorems 1, 2(a); Lemma 3.2; (3.2), for tau = 0 also (1.1) |
