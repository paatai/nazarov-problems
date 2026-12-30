Curated by Paata Ivanisvili

# N112, covariance position: final run of both final checkers

30 December 2026, state 04:31 PT. **Result: both final checkers accept n = 14–64.**

Programs: `checkers_final/` (md5 list in its README, compared before every dimension). Data: only the packed files. Machine: 8 cores, Python 3.12, python-flint 0.9.0. Raw outputs: `final_run/`. This table is made from the raw outputs by `final_run/table.py`.

**What the two lines mean.** `THEOREM n=N: OK` and `n=N OK2` say, each for itself: the root rectangle is right, the leaves cover it, and every leaf is empty, excluded by a certificate, or the ball box with the local criterion. Together with the proof text (n = 14–64) this is the theorem in dimension N. Checker 1 proves the four scalar lines of `LEMMA_29_30_v2.md` in every run, checker 2 as soon as a certificate uses them.

**Totals.** 51 dimensions, 16,327 leaves (9,412 for n = 14–40 and 6,915 for n = 41–64), no exception, no open leaf. The archives were not changed after the run (md5 compared at the end).

**Remarks.**
1. For n = 14–40 the files hold 900 auxiliary certificates; 889 are named by a leaf, directly or through another one, and checker 2 counts these. The other 11 (n = 29, 30, 32, 34, 35) are not needed.
2. The numbers of radial pieces for n = 25–37 differ from the table in Section 13 of the proof text: the parallel driver verifies an auxiliary certificate again in every range of leaves, and the old table comes from older program versions. The numbers of leaves agree in all 27 dimensions.
3. The certificates for n = 14–40 come from `n112_A.tgz` in the exchange folder. They are not on the branch nazarov-48h-hunt-3ca5 (commit 690f02e86).
4. All 17,227 records satisfy the input tests that were added in the final versions (`checkers_final/negative_tests/scan_all.py`); reader A found the same with an own program (`checkers_final/scan_fields.txt`).
5. Negative tests: `checkers_final/NEGATIVE_TESTS.md`.
6. The runs do not touch the theorems from outside, above all Letwin's theorem (all n ≥ 14).

## n = 41 to 64

| n | leaves = certificates + empty + ball | radial pieces (checker 1) | smallest a | local ratio at the ball (< 1) | checker 1, last line | checker 2 | CPU s, 1 | CPU s, 2 | md5 of certs_n.tgz |
|---|---|---|---|---|---|---|---|---|---|
| 41 | 331 = 310 + 20 + 1 | 18977 | 0.025 | 0.240 | `THEOREM n=41: OK` | `n=41 OK2` | 181 | 84 | 281a2a63ece7c6e7f77bcb486747de65 |
| 42 | 249 = 159 + 89 + 1 | 11865 | 0.0361 | 0.238 | `THEOREM n=42: OK` | `n=42 OK2` | 208 | 111 | b9c7d63994a63927c2c852fab43968a7 |
| 43 | 253 = 163 + 89 + 1 | 12159 | 0.0957 | 0.242 | `THEOREM n=43: OK` | `n=43 OK2` | 214 | 118 | 9007004e9b453d3e9387ff600b2bbbe4 |
| 44 | 256 = 166 + 89 + 1 | 12435 | 0.0372 | 0.245 | `THEOREM n=44: OK` | `n=44 OK2` | 235 | 119 | 2d5661eb1ee1ffc5043bab522293a803 |
| 45 | 258 = 168 + 89 + 1 | 12632 | 0.023 | 0.250 | `THEOREM n=45: OK` | `n=45 OK2` | 238 | 126 | c848d0c4ba9f54f21363b18e6df2c1e7 |
| 46 | 264 = 174 + 89 + 1 | 13111 | 0.00518 | 0.255 | `THEOREM n=46: OK` | `n=46 OK2` | 239 | 132 | e47e9026f352b2609d994657fed9d5dc |
| 47 | 264 = 174 + 89 + 1 | 13149 | 0.0199 | 0.260 | `THEOREM n=47: OK` | `n=47 OK2` | 248 | 133 | 2b530f798bd4c8f3448654c2d3c05259 |
| 48 | 266 = 182 + 83 + 1 | 13840 | 0.0297 | 0.266 | `THEOREM n=48: OK` | `n=48 OK2` | 287 | 145 | beeb2c8d8051b283564d94c8c76383c5 |
| 49 | 266 = 183 + 82 + 1 | 13956 | 0.179 | 0.273 | `THEOREM n=49: OK` | `n=49 OK2` | 282 | 149 | 3561ee4a450b4680a78d710f8a819851 |
| 50 | 268 = 185 + 82 + 1 | 14154 | 0.175 | 0.280 | `THEOREM n=50: OK` | `n=50 OK2` | 291 | 151 | 33690462bb3ed0f4ba3b76e31f230b82 |
| 51 | 270 = 187 + 82 + 1 | 14348 | 0.154 | 0.286 | `THEOREM n=51: OK` | `n=51 OK2` | 290 | 154 | 1f8d05b77049aa7b173cfcae17dcfe47 |
| 52 | 275 = 192 + 82 + 1 | 14742 | 0.138 | 0.294 | `THEOREM n=52: OK` | `n=52 OK2` | 302 | 157 | d6e59a10f8ee74ea7b8701e5f7e338ee |
| 53 | 276 = 193 + 82 + 1 | 14916 | 0.0426 | 0.302 | `THEOREM n=53: OK` | `n=53 OK2` | 314 | 161 | c1030d5273e81e749f5219b672f74488 |
| 54 | 277 = 194 + 82 + 1 | 15018 | 0.156 | 0.311 | `THEOREM n=54: OK` | `n=54 OK2` | 325 | 161 | e3e92fbbb09a9715482338e1916f41d6 |
| 55 | 278 = 195 + 82 + 1 | 15120 | 0.282 | 0.347 | `THEOREM n=55: OK` | `n=55 OK2` | 330 | 164 | 37d9b30185f85cf8d87f5d0529659dc1 |
| 56 | 281 = 198 + 82 + 1 | 15376 | 0.148 | 0.358 | `THEOREM n=56: OK` | `n=56 OK2` | 344 | 175 | d35bf6381a8ac6ad43d59c78000baca0 |
| 57 | 311 = 221 + 89 + 1 | 17110 | 0.0551 | 0.369 | `THEOREM n=57: OK` | `n=57 OK2` | 398 | 184 | 86c72263b1107ac9b3bb503d40d772f9 |
| 58 | 317 = 232 + 84 + 1 | 18101 | 0.159 | 0.382 | `THEOREM n=58: OK` | `n=58 OK2` | 428 | 209 | 9b408abc3c866745ab0de432885a71d2 |
| 59 | 319 = 235 + 83 + 1 | 18395 | 0.13 | 0.395 | `THEOREM n=59: OK` | `n=59 OK2` | 437 | 214 | 0a8cd4d82d549d655eb9edc69bcf3ace |
| 60 | 321 = 237 + 83 + 1 | 18589 | 0.0772 | 0.411 | `THEOREM n=60: OK` | `n=60 OK2` | 444 | 217 | ba5755944a3f7cca7369408f9415c73c |
| 61 | 323 = 239 + 83 + 1 | 18753 | 0.267 | 0.426 | `THEOREM n=61: OK` | `n=61 OK2` | 473 | 229 | ee0750d56f531959163f0d1a3a2bd978 |
| 62 | 326 = 242 + 83 + 1 | 19007 | 0.121 | 0.442 | `THEOREM n=62: OK` | `n=62 OK2` | 479 | 231 | c1ab028da438b7ede5d3ffc5a36ee2fe |
| 63 | 330 = 246 + 83 + 1 | 19375 | 0.0706 | 0.465 | `THEOREM n=63: OK` | `n=63 OK2` | 508 | 246 | 15545673fde6aeea1d82deaaa38d466f |
| 64 | 336 = 251 + 84 + 1 | 19792 | 0.00645 | 0.484 | `THEOREM n=64: OK` | `n=64 OK2` | 525 | 241 | c51679d6e6ea0268d53051876fd3dc51 |
| sum | 6915 | | | | | | 8020 | 4011 | |

## n = 14 to 40

Data: `n112_A.tgz` (md5 e2af95e1c5acbe604b35ac3cdf394b76), folder `code_deep_check_N112_A/n014_n040/data`; md5 of the single files: `final_run/n14_n40_data_md5.txt`.

| n | leaves = certificates + empty + ball | auxiliary certificates used (checker 2) | radial pieces (checker 1) | smallest a | checker 1, last line | checker 2 | CPU s, 1 | CPU s, 2 |
|---|---|---|---|---|---|---|---|---|
| 14 | 147 = 74 + 72 + 1 | 0 | 1056 | 0.0035 | `THEOREM n=14: OK` | `n=14 OK2` | 8 | 5 |
| 15 | 116 = 69 + 46 + 1 | 0 | 998 | 0.000265 | `THEOREM n=15: OK` | `n=15 OK2` | 8 | 5 |
| 16 | 174 = 99 + 74 + 1 | 0 | 1406 | 0.00013 | `THEOREM n=16: OK` | `n=16 OK2` | 8 | 6 |
| 17 | 178 = 114 + 63 + 1 | 0 | 1646 | 0.000155 | `THEOREM n=17: OK` | `n=17 OK2` | 8 | 7 |
| 18 | 263 = 198 + 64 + 1 | 0 | 566 | 0.000154 | `THEOREM n=18: OK` | `n=18 OK2` | 3 | 11 |
| 19 | 379 = 106 + 272 + 1 | 0 | 1656 | 0.000104 | `THEOREM n=19: OK` | `n=19 OK2` | 8 | 11 |
| 20 | 303 = 52 + 250 + 1 | 0 | 976 | 0.000256 | `THEOREM n=20: OK` | `n=20 OK2` | 6 | 6 |
| 21 | 315 = 60 + 254 + 1 | 0 | 1145 | 0.000837 | `THEOREM n=21: OK` | `n=21 OK2` | 7 | 6 |
| 22 | 353 = 91 + 261 + 1 | 0 | 1659 | 0.000279 | `THEOREM n=22: OK` | `n=22 OK2` | 8 | 8 |
| 23 | 601 = 330 + 270 + 1 | 3 | 5499 | 0.000262 | `THEOREM n=23: OK` | `n=23 OK2` | 29 | 23 |
| 24 | 295 = 97 + 197 + 1 | 8 | 2445 | 0.00439 | `THEOREM n=24: OK` | `n=24 OK2` | 16 | 9 |
| 25 | 256 = 120 + 135 + 1 | 8 | 2920 | 0.00037 | `THEOREM n=25: OK` | `n=25 OK2` | 19 | 10 |
| 26 | 263 = 111 + 151 + 1 | 5 | 2636 | 0.00034 | `THEOREM n=26: OK` | `n=26 OK2` | 21 | 11 |
| 27 | 258 = 112 + 145 + 1 | 19 | 3215 | 0.025 | `THEOREM n=27: OK` | `n=27 OK2` | 21 | 9 |
| 28 | 273 = 117 + 155 + 1 | 36 | 3671 | 0.025 | `THEOREM n=28: OK` | `n=28 OK2` | 20 | 9 |
| 29 | 295 = 139 + 155 + 1 | 27 | 4949 | 0.025 | `THEOREM n=29: OK` | `n=29 OK2` | 26 | 10 |
| 30 | 346 = 185 + 160 + 1 | 50 | 8127 | 0.025 | `THEOREM n=30: OK` | `n=30 OK2` | 30 | 12 |
| 31 | 491 = 307 + 183 + 1 | 79 | 13995 | 0.025 | `THEOREM n=31: OK` | `n=31 OK2` | 46 | 16 |
| 32 | 578 = 381 + 196 + 1 | 110 | 18025 | 0.0144 | `THEOREM n=32: OK` | `n=32 OK2` | 68 | 23 |
| 33 | 534 = 331 + 202 + 1 | 115 | 17643 | 0.0151 | `THEOREM n=33: OK` | `n=33 OK2` | 77 | 32 |
| 34 | 585 = 373 + 211 + 1 | 162 | 21089 | 0.0225 | `THEOREM n=34: OK` | `n=34 OK2` | 99 | 36 |
| 35 | 749 = 534 + 214 + 1 | 182 | 28299 | 0.0061 | `THEOREM n=35: OK` | `n=35 OK2` | 156 | 60 |
| 36 | 294 = 262 + 31 + 1 | 85 | 15127 | 0.0181 | `THEOREM n=36: OK` | `n=36 OK2` | 99 | 29 |
| 37 | 312 = 292 + 19 + 1 | 0 | 10817 | 0.0135 | `THEOREM n=37: OK` | `n=37 OK2` | 99 | 36 |
| 38 | 408 = 386 + 21 + 1 | 0 | 21169 | 0.00531 | `THEOREM n=38: OK` | `n=38 OK2` | 175 | 53 |
| 39 | 329 = 305 + 23 + 1 | 0 | 15831 | 0.025 | `THEOREM n=39: OK` | `n=39 OK2` | 147 | 50 |
| 40 | 317 = 293 + 23 + 1 | 0 | 15514 | 0.0177 | `THEOREM n=40: OK` | `n=40 OK2` | 157 | 56 |
| sum | 9412 | | | | | | 1369 | 549 |
