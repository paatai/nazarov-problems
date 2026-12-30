Curated by Paata Ivanisvili

# Programs for the second reader's check of N112 (arXiv:2612.41854v1)

Report: `../deep_check_N112_B.md`. Mathematics of the own proofs: `METHOD_large_n.md` (large n), `n14_24/METHOD.md` and `n14_24/METHOD4.md` (n = 14–24), `n4/README.md` (n = 4).
Python packages: python-flint, numpy, scipy, clarabel, sympy (cvxpy only for `sec14_fourth_cumulant.py`). "Rigorous" means ball arithmetic, exact rationals or directed rounding.

| program | what it does | status |
|---|---|---|
| `sec13_entropy.py`, `sec13_23_support.py` | Prop. 13.2 (1.2296), Prop. 13.3 (2.92), Section 23 (2.895) | rigorous |
| `sec14_fourth_cumulant.py` | Prop. 14.1 (28.223 n), own dual certificate | rigorous |
| `sec16_22_interior.py` | Section 16 (interior maximizer), entry constants of Section 22 | rigorous |
| `sec20_21_scalars.py`, `sec21_C132.py`, `sec21_transport.py` | Sections 20, 21: scalar claims; C < 1.39 / 1.35 / 1.32; B ≥ 1−.35e | rigorous |
| `sec22_25_scalars.py`, `sec24_DW.py`, `sec25_kernels.py`, `sec25_g126.py` | scalar inequalities and kernels of Sections 22, 24, 25 | rigorous |
| `sec24_parity_error.py` | the wrong formula of Section 24.1 and its repair | rigorous |
| `sec3_19_21_formulas.py`, `sec7_local_n3.py` | constants of Theorem 1.2, Sections 19–21, Prop. 7.2 | rigorous |
| `sec8_identities_n3.py`, `sec25_traces.py`, `sec26_checks.py` | identities of Sections 7–10, 25.3, 26 | numerical test |
| `moments.py` | table of Section 26.6 (moments of order 6, 8, 10) | rigorous |
| `hi248.py` | all n ≥ 248 at once | rigorous |
| `hi_ind.py` | one n, scalar chain; used for n = 136–247 | rigorous |
| `rows.py`, `rows.json` | polynomial majorants for the determinant | rigorous |
| `joint.py`, `run_joint.py`, `close_115_117.py` | joint semidefinite comparison; used for n = 115–135 | rigorous |
| `joint2.py`, `caps.py`, `avgtail.py`, `run_caps.py` | the same with long rays restricted by isoperimetry; used for n ≤ 114 | rigorous |
| `test_lp_balls.py`, `test_parallel_body.py`, `test_caps.py`, `test_joint_zonal.py` | the inequalities on explicit bodies | numerical test |
| `n4/`, `n14_24/` | certificates and verifiers | rigorous |
| `n3/` | n = 3: certificates and two verifiers for everything outside a thin region | rigorous, partial result |
| `test_n3_text.py` | the 23 certificates of `../code_deep_check_N112_A/n003_n004/cert_n3/` evaluated again, written only from the text `PROOF_n3_n4.md` (30 December 2026) | numerical test |

`hi_ind.py` was extended after the run for n = 136–247 (options for smaller n, a lower cutoff in D_W). Thirty of these dimensions, among them 136–152, were repeated with the final version and gave the same numbers (`output_hi_ind_repeated_sample.txt`). `run_joint.py` was run before the corrections of `joint2.py`, which it does not use.

`ivl.py` is the small interval toolkit. Files `output_*.txt` are the results of the runs. Example: `python3 run_caps.py 110`, `python3 run_joint.py 124`, `python3 hi_ind.py 136 140`.
