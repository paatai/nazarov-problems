Curated by Paata Ivanisvili

# Programs of paper audit 1

Run them in this folder. No proof in the paper uses them.

| Program | What it tests | Output |
|---|---|---|
| `vertex_test.cpp` (`g++ -O2`; arguments Q, d, 1/h, B, levels, n) | Section 3: g_0, ..., g_n and g on a lattice from Lemma 3.2(b); writes `g_line.txt` | `vt_*.txt` |
| `phi_test.py` | Theorem 1.10 and (1.20) on the data in `g_line.txt` | `phi_test_output.txt` |
| `lower_table_check.py` | hypotheses of Theorem 1.9(c) for the seven files in `targets/a1-weak-type-constant/code_F/certificates`, rational arithmetic | `lower_table_check_output.txt` |
| `cstar.py`, `finite_trees_test.py` | the function r and C*(Q); formula (1.11) against a lattice solution for finite trees | `cstar_output.txt`, `finite_trees_output.txt` |
| `star_test.cpp` (`g++ -std=gnu++17`, `-lquadmath`) | (11.5) and Lemma 11.4 (Λ3) at random points | `star_test_output.txt` |
| `jump_inf_test.cpp` (the same) | Lemma 9.7 and (C4) at random points | `jump_inf_output.txt` |
| `loc_test.py` | the function T in the proof of (10.4) | `loc_test_output.txt` |
| `issues.py`, `merged_fixes.diff` | the replacements of audit 1; the difference between version 3 of the draft and version 1.0 | |
