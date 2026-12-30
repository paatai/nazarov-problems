Curated by Paata Ivanisvili

# Final run of the checkers for all twelve dimensions 65 ≤ n ≤ 76 (N112)

30 December 2026, 03:59 PT. Worker for 71–76, own machine.

**Result: all twelve dimensions are COMPLETE with the repaired covariance checkers and also with the package exactly as delivered.**
Only the packed files certs_65.tgz to certs_76.tgz of this folder were used; every dimension went through all three parts (interior, cov1, cov2) in fresh folders.

## 1. What was run

| | run 1 (main run) | run 2 |
|---|---|---|
| package | `check_65_76_final.tgz`, md5 000409b16b9ea36afe9554ef3952b663 (newest version, file time 03:26 PT) | the same |
| covariance checkers | repaired versions from `checkers_final/` (03:29 PT, input tests P1–P4, P6–P8): `verify_cov.py`, `local.py`, `check_cover.py`, `verify2_cov.py` replaced in the package | as delivered in the package |
| command | `bash final_65_76/run_all.sh EX 8` | the same |
| time | 2026-12-30 03:37:27 PT to 03:45:42 PT | 2026-12-30 03:45:53 PT to 03:54:12 PT |
| duration, processor time | 8m15.077s, 54m41.904s | 8m19.163s, 54m57.546s |
| result | COMPLETE for 12 of 12 dimensions | COMPLETE for 12 of 12 dimensions |

Machine: 8 cores, x86_64, 47 GB memory, Linux 6.12, no other long computation at the same time. Python 3.12.3, numpy 2.6.0, scipy 1.18.1, python-flint 0.9.0 (FLINT 3.6.0).

My own comparison of the replaced files: the differences are only additional tests of the input (and the proof of the four lines inside `verify2_cov.py`); no formula, constant or rounding is changed. Reader A says the same (`checkers_final/READER_A.md`). For these dimensions `check.py` reaches P2 (0 < ξ < 1), P3 (0 < b₁ ≤ 3) and P4 (four lines). P1, P6, P7 concern records of type "ball", which do not occur here. P8 (no fields `mu`, `mm`) sits in functions that `check.py` does not call, so I tested it separately (Section 4).

## 2. Results of run 1

| n | interior | closed + open windows | a_n | records | cells | cov1: smallest a | cov2: smallest a | CPU s: interior, cov1, cov2 | result |
|---|---|---|---|---|---|---|---|---|---|
| 76 | OK | 42 + 3 | 12.63687 | 3 | 6 | OK, 0.25 | OK, 0.25 | 56, 14, 10 | COMPLETE |
| 75 | OK | 22 + 10 | 12.45396 | 19 | 127 | OK, 0.184 | OK, 0.184 | 37, 85, 49 | COMPLETE |
| 74 | OK | 21 + 10 | 12.27113 | 20 | 128 | OK, 0.25 | OK, 0.25 | 35, 83, 46 | COMPLETE |
| 73 | OK | 21 + 10 | 12.08838 | 20 | 129 | OK, 0.25 | OK, 0.25 | 35, 73, 45 | COMPLETE |
| 72 | OK | 31 + 9 | 11.90572 | 19 | 112 | OK, 0.25 | OK, 0.25 | 58, 74, 36 | COMPLETE |
| 71 | OK | 15 + 15 | 11.72316 | 53 | 316 | OK, 0.0861 | OK, 0.0861 | 29, 204, 84 | COMPLETE |
| 70 | OK | 15 + 15 | 11.54068 | 56 | 330 | OK, 0.0883 | OK, 0.0883 | 29, 214, 88 | COMPLETE |
| 69 | OK | 16 + 15 | 11.35831 | 61 | 446 | OK, 0.169 | OK, 0.169 | 30, 228, 97 | COMPLETE |
| 68 | OK | 16 + 15 | 11.17603 | 62 | 512 | OK, 0.0189 | OK, 0.0189 | 30, 226, 109 | COMPLETE |
| 67 | OK | 19 + 16 | 10.99385 | 62 | 485 | OK, 0.0121 | OK, 0.0121 | 34, 204, 88 | COMPLETE |
| 66 | OK | 18 + 17 | 10.81177 | 71 (1 empty) | 572 | OK, 0.0357 | OK, 0.0357 | 33, 254, 113 | COMPLETE |
| 65 | OK | 18 + 19 | 10.62981 | 73 (3 empty) | 758 | OK, 0.0823 | OK, 0.0823 | 34, 252, 114 | COMPLETE |
| all | | 254 + 154 | | 519 | 3921 | 0.0121 | 0.0121 | 440, 1911, 879 | |

"OK" in the column interior includes in every dimension the proof of V ≤ 2.895 Δ (`line0.py`) and of the lemmas L1–L3, L5–L7. "cells" = rectangles of the cover test. "smallest a" = smallest proved constant a of a semidefinite record (a > 0 excludes the box).

Run 2 (package as delivered): windows, a_n, records, cells and smallest a are the same in all twelve dimensions; processor time 439 + 2027 + 777 s.

## 3. Checksums (md5)

Certificate archives (equal before and after the runs):

    5a13a89017bbb554e93e33b68f133c74  certs_65.tgz
    98b3988088be266149ac3a1043af3ce6  certs_66.tgz
    e2461d8fdebc00e436f8e53412814edf  certs_67.tgz
    cbdc2306e3ea365319e116b54e5a3c57  certs_68.tgz
    1a2ede5ff49de2c33bfffc80f4516dba  certs_69.tgz
    b8173699537d5ad4fb1fdcc6a24f710c  certs_70.tgz
    94dbb705dd730f9482c8f45e328ac71d  certs_71.tgz
    4155515959d9780b3eeecbaa16d6a1b8  certs_72.tgz
    23fcbc0f2e8e56637fdea664e6cb71a1  certs_73.tgz
    64f6050de4f8d77e45ff643dc749ed4d  certs_74.tgz
    9e74e31f021d7cc2cb85d227aa616e69  certs_75.tgz
    31f299e05c1930742be7ada93dd9c7af  certs_76.tgz

Program files of run 1; where run 2 used another version, its md5 is given behind it:

    8f4a572f94b032299aa8039787d1ef3b  check.py
    872be16ad983d1998cf72cadddcca203  interior/code/algebra.py
    5e8402c1b9831ad8b9b49f9f33bbc3c7  interior/code/caps.py
    4af70b55bd04f33727fc2102dad9a24d  interior/code/cbound.py
    d595dea16a24e465eb26da8677ad7484  interior/code/entry.py
    0916a13181345803920746c7c6ddf9aa  interior/code/even.py
    baa49cc95bcdae4239af107cf07b580b  interior/code/kernels.py
    3ea4b36393b41112e93ba1b4eb7768bb  interior/code/lemmas.py
    9fb401fb3c4b66d32808b86df31a1194  interior/code/line0.py
    41172fe25943ca63794cb3c293bd1fab  interior/code/model.py
    9315382d6c60ca16b715ec8cdf2eed93  interior/code/prove.py
    c2d541c03b69eecf42ec2433903d8b77  interior/code/rowcheck.py
    58ef2bbfdcff9e3d48ccffa5dc0b70cc  interior/code/slices.py
    5b9095a57bea59d13f96060fd3d1cc35  interior/code/tail.py
    81cdfd8b3cbcb2cba3419465e4034fd0  interior/code/vlemma.py
    0a66f4b2a1e756806bfc6491d8a4b931  interior/data/kernels.json
    de3df8f0cc96d867c77ad92e1e0aa19f  interior/data/vlines.json
    c002ea50d8a0ab80195947f23ebfa14c  cov1/check_cover.py   (run 2: eb4a506e35a5060ab54b03f8563d417f)
    66e075355fb1394a2095039e0d311034  cov1/check_parallel.py
    947c5635619db0bfc1fa95c63b2eb2bc  cov1/local.py   (run 2: c41b363ec5e32181d67592a73d14a6db)
    c864fe4e4fd9579703adbfefa29efff8  cov1/rig.py
    87cdafd2435867f06a7a01aba073002a  cov1/verify_cov.py   (run 2: 21997856dcf97239ef4c9f0b6dd54b14)
    2dc75d2620f1443ec6a51ed51c84cd4d  cov1/vlemma.py
    de3df8f0cc96d867c77ad92e1e0aa19f  cov1/vlines.json
    b49fabb790d69ead9010af65f3a18b56  cov2/fourth2.py
    f8b937937027e0afec5263ea2adf972d  cov2/verify2_cov.py   (run 2: d335e8d3a6ccfb51b76a76f7a1def824)
    4bdba94b136872a2f101eca2d2a7fa72  cov2/vlines2.py
    de3df8f0cc96d867c77ad92e1e0aa19f  cov2/vlines.json

## 4. Additional observations

1. **Agreement line by line.** The result lines of run 1 and run 2 for all windows and all records (bounds of p/a, scores, ranges of C, constants a) are identical in all twelve dimensions; only the CPU seconds differ. They are also identical with the run of the package as delivered on the machine of the second hostile reader (`second_interior/results/final_package/`, finished 03:36 PT).
2. **Direct scan of all 519 records** (`programs/scan.py`, `programs/scan2.py`): every latitude ξ lies in [.09, .46], every cap radius b₁ in [.611, 1.567]; no record has a field `mu`, `mm`, `pre`, `rR`, `passes` or the type "ball"; every interval of ι is in the right order. The two formal points of `checkers_final/READER_A.md`: the first knot lies in [.5924, .7373], so it is positive; the field `zl` exists in all 515 semidefinite records but is always an empty list, and `phi`, `l-`, `l+`, `g-`, `g+`, `ext`, `eid`, `Be`, `Bphi`, `ph` do not occur. So no inequality of these names is used.
3. **Scores printed as 1.000000.** 40 of the 254 closed windows show this score. It is the rounded print; the program tests score < 1 in ball arithmetic. All 40 windows end exactly at the threshold u_*, which the program chooses by bisection so that Φ_Q(u_*) < 1 (`programs/ustar.py`: proved again in balls, 1 − Φ_Q(u_*) between 6·10⁻¹³ and 8·10⁻¹¹). The score that matters there is the one of the excluded slices; its largest value is .999963 (n = 66, [.15, .1937]).
4. **Not covered by these runs:** the text `PROOF_strip.md` and the derivation of the inequalities.

## 5. Extra run (not asked for): the second program for the interior position

On the same certificates, on this machine, 03:54 to 03:58 PT, I also ran the programs of the second hostile reader (`second_interior/`; in my copy only the paths were changed, to the files of run 1). Output: `extra_second_program/`.
- Interior position: ALL WINDOWS VERIFIED for n = 65, …, 76. Its ranges of C on the open windows differ from those of run 1 by at most 3.2·10⁻⁵.
- His own cover test with his own ranges of C: strip covered in all twelve dimensions, Lemma 4 holds for all 519 records, every record is necessary (519 of 519).
- Statements that are not in the package (issue 8 of `HOSTILE_strip.md`): `transport_second.py` ((T3), (T4), (e1)–(e3)) all True; `code_variance/verify_J.py` with `cert_J.json`: PROVED (c_e = 5.36, 24.48). Second proofs of V ≤ 2.895 Δ, of the four lines, of C(K) < 1.32 (1.35 for n = 65) and of the scalar lemmas: all True.

So on this machine each of the two positions has been checked by two independently written programs, from the packed files.
