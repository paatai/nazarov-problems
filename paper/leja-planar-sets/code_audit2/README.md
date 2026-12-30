Curated by Paata Ivanisvili

# Programs of paper audit 2 of paper/leja-planar-sets (N162)

In the report this folder is called `n162_code_audit2/`. Evidence only, no proof. Python 3 with numpy and mpmath. Run inside this folder; the seeds are fixed.

| File | What it tests |
|---|---|
| leja_num.py | Leja sequences and Lambda_n for n up to 400 (square, triangle, bent segments, Cantor sets) |
| tau_leja.py | tau-Leja sequences with bad admissible points, tau = 0.5 and 0.1, also with nodes inside the square |
| bem.py, test_one.py | Lemmas 3.2, 3.3 with boundary elements; not reliable for rho = 1e-4 together with h/rho <= 0.025 (negative masses) |
| test_one_exact.py, .out | Lemma 3.3 and (3.5) with exact exterior maps, rho down to 1e-10; replaces test_one.py |
| test_line_mp.py | Lemma 4.1 in 400-digit arithmetic (reliable) |
| test_line.py, test_line_a.py | (4.4) on circles, (4.6), Lemma 4.1 in double precision. The positive values printed for Lemma 4.1(a) are cancellation errors; see test_line_mp.py |
| test_curv.py | (4.4) on curves with jumping curvature |
| test_state_exact.py, .out | Lemma 4.2(a) with the constants of the paper |
| test_vertex_exact.py, .out | Lemma 4.3(a) with the constants of the paper |
| test_wrong_normal.py | the counterexample in Issue 1 |
| test_inner2.py | (7.3) in Lemma 7.1 with the exact Green function of the square |
| test_sec8.py, .out | Lemmas 8.1-8.3 on Leja sequences (ratios left side/right side) |
| test_block_steps.py, .out | the single steps in the proof of Lemma 8.3 |
| test_norm.py | norms of the nodal polynomials |
| apply_fixes.py | puts the fixes 1-7 of audit 2 alone into a copy of the audited draft (usage in line 3) |
| merged_fixes.diff | audited draft against the final text, with the fixes of both audits |
