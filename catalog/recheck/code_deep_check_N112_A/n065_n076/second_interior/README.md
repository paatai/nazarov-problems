Curated by Paata Ivanisvili

# Second program for the interior position and own cover test, 65 ≤ n ≤ 76 (hostile second reader)

Written from the formulas of `SYSTEM.md` and `PROOF_strip.md` after an own derivation; no function of the first program is called. Python 3.12, python-flint 0.9.0, numpy, scipy (floats only for choices), sympy (only `scalars_second.py`). The paths of the certificates and of `kernels.json`, `vlines.json` are `/tmp/w65/rel/...` (installation of `code_65_76.tgz`).

| file | content |
|---|---|
| `consts.py` | position 2.2, entry constants 2.3, Lemma 2 |
| `slices2.py` | parity constants, weights, D_W, slices, operator norms, heat flow |
| `tails2.py` | tails; kernels proved by Bernstein coefficients; L1 |
| `model2.py` | exact algebra, all blocks of Sections 8–13, 11.3 |
| `majorant2.py` | (12.2) |
| `caps2.py` | caps, tubes |
| `verify2.py` | `python3 verify2.py n certfile planesfile all 8`: every closed and open window; writes `table2_n<n>.json` |
| `cover2.py` | `python3 cover2.py 65,66,...`: cover of the strip in (C, a, iota) with these tables, Lemma 4, necessity of every record |
| `cbound_second.py`, `line0_second.py`, `vlines_second.py`, `scalars_second.py`, `transport_second.py` | C(K) < 1.32 (1.35); V ≤ 2.895 Δ; four lines; L2, L7; scalar facts of [P] 6.2, 6.3 |
| `brute.py`, `brute_test.py`, `brute_blocks.py`, `test_alg2.py` | exact algebra of both programs against explicit tensors |
| `bodies_test.py` | constants on l_p balls, n = 72 (Monte Carlo) |
| `export_planes.py`, `diff_blocks.py` | use the first program: export of the numbers A, B, C of 11.3; comparison of all blocks |
| `runall.sh`, `results/`, `planes/` | all dimensions, outputs, data |

Time: 20 to 40 s for one dimension on 8 processors.
