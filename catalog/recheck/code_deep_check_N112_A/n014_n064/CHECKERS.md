Curated by Paata Ivanisvili

# N112, covariance position: final versions of both checkers (n = 14 to 64)

30 December 2026, 03:29 PT. Basis: `code_53_64/checker1`, `code_53_64/checker2` of 02:09 PT. The changes only add tests of the input; no formula and no constant is changed. They are listed below and in `changes_against_0209.diff` (apply with `patch -p1` in a copy of `code_53_64`).

## Commands
Python 3.12 with python-flint 0.9.0 and numpy. `<dir>` = unpacked archive `certs_NN` (or `n014_n040/data`).
- Checker 1: `cd checker1; BP5_DATA=<dir> python3 check_parallel.py NN 8` — last line must be `THEOREM n=NN: OK`. Several dimensions: `check_parallel.py all 14 40 8 log.txt`.
- Checker 2: `cd checker2; python3 verify2_par.py <dir> NN 8` — must print `n=NN OK2 ...`. If there is a file `nNN_pre.jsonl` (n = 20 to 40): `python3 verify2_cov.py -d <dir> all 14 40 log.txt`.
- The four lines of LEMMA_29_30_v2.md are proved inside both programs (checker 1: `vlemma.py`, checker 2: `vlines2.py`).
- Negative tests: folder `negative_tests` (first lines of each file).

## Changes against 02:09 PT
| No. | File | Change | Why |
|---|---|---|---|
| P1 | checker1/local.py, checker2/verify2_cov.py (`axes_ok`) | moment orders kB, kL, k must be integers >= 1 | with kB = -400 checker 1 accepted c/R > 1.02 |
| P2 | checker1/verify_cov.py | 0 < xi < 1 for the latitudes | no mean M_xi and no tail bound otherwise |
| P3 | checker1/verify_cov.py, checker2/verify2_cov.py | cap radius 0 < b1 <= 3 | constant of checker 1 not proved for b1 > pi |
| P4 | checker2/verify2_cov.py | `sB2` first proves the four lines (`lines_proved`; the precision is restored) | they were only proved by a separate run |
| P6 | checker1/local.py, checker2/verify2_cov.py | B > 0 and 0 < L_r < 1 in the axis bounds | **new, found after the report of 02:42 PT: with B < 0 in `ax` both old versions accepted every radius R** (B enters the test by its square, then R < 1/(il B)) |
| P7 | checker1/local.py (`contraction`), checker2/verify2_cov.py (`contracts`) | 0 < L < 1 < H is tested | hypothesis of Proposition 9.1 |
| P8 | checker1/check_cover.py, checker2/verify2_cov.py (`leaf_box`) | records with the fields `mu`, `mm` are refused | not described in the proof text, used by no certificate; checker 1 did not exclude them in ball records |

(P5 of the report is part of P1.) All 17,227 records (n = 14-64, leaves and auxiliary certificates) satisfy the added tests: `negative_tests/scan_all.py`. Complete run: `../FINAL_RUN_14_64.md`. Negative tests: `NEGATIVE_TESTS.md`. Second reading of the changes: `READER_A.md`.

## md5
    c002ea50d8a0ab80195947f23ebfa14c  checker1/check_cover.py
    66e075355fb1394a2095039e0d311034  checker1/check_parallel.py
    947c5635619db0bfc1fa95c63b2eb2bc  checker1/local.py
    c864fe4e4fd9579703adbfefa29efff8  checker1/rig.py
    87cdafd2435867f06a7a01aba073002a  checker1/verify_cov.py
    2dc75d2620f1443ec6a51ed51c84cd4d  checker1/vlemma.py
    de3df8f0cc96d867c77ad92e1e0aa19f  checker1/vlines.json
    b49fabb790d69ead9010af65f3a18b56  checker2/fourth2.py
    a5c7e6948c22c3412b7643a7ab594970  checker2/negtest2.py
    dd2465dc14923a63a69f63aa160ca1d7  checker2/README.md
    86076737fe521f1605760603101f6ca0  checker2/selftest2.py
    f8b937937027e0afec5263ea2adf972d  checker2/verify2_cov.py
    f84addc721b03a6f64a32273c4580b8f  checker2/verify2_par.py
    4bdba94b136872a2f101eca2d2a7fa72  checker2/vlines2.py
    de3df8f0cc96d867c77ad92e1e0aa19f  checker2/vlines.json
