Curated by Paata Ivanisvili

# code_blind_B4: finite verification for `blind_reconstruction_B4.md`

- `run_all.sh`: everything below, from the certificate and the planar targets (about 4 minutes on one core).
- `iv.h`: interval arithmetic with directed rounding. `verify_lower.cpp`: Proposition 4.3. `verify_point.cpp`: Proposition 5.1. `gen_tables.py`: tables in ball arithmetic.
- `certificate.txt`: the 84 multipliers (and `t0` = 2^-9). `lower_table.txt`: intervals of rho and the planar lower bound (r0, r1, c, l, s). `mu_table.txt`: the values mu_i.
- `verify_*.txt`: outputs. `nodes.txt` and `delta_table.txt` (2 MB, md5 baa24ae8718bdde423e95bdacf7e1445) are written by `gen_tables.py`.
- `tests/`: tests, not part of the proof; run them in this folder with `PYTHONPATH=.:search` (results: `tests/results.txt`). `search/`: floating point programs that found the multipliers.
