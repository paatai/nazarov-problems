Curated by Paata Ivanisvili

# N112, the fifth Busemann–Petty problem: the proof for all dimensions n ≥ 3

State: 30 December 2026, 05:26 PT.

**Theorem.** Let n ≥ 3 and let K ⊂ Rⁿ be a convex body with 0 in its interior. If h_K(u)·vol_{n−1}(K ∩ u^⊥) does not depend on the unit vector u, then K is an ellipsoid with centre 0.

**Status.** Proved with computer assistance in every dimension. The finite parts are checked in exact rational or ball arithmetic. The texts and programs were read by further readers of this project (Section 2). Nothing has been refereed by a journal. The theorem itself was first claimed by S. Shao, arXiv:2612.41854v1 (25 December 2026); see Sections 4 and 5.

Paths are relative to this folder, `catalog/recheck/code_deep_check_N112_A/`, unless they start with `paper/` or `targets/` (root of the repository).

## 1. Which text and which certificates prove which dimension

| n | proof text | certificates | program 1 | program 2, written independently |
|---|---|---|---|---|
| 3 | `n003_n004/PROOF_n3_n4.md`, Part 1 | `cert_n3/`: 23 | `verify_all.sh` | `second/check3.py`, `second/cover3.py` |
| 4 | the same, Part 2 | `cert_n4/`: 13 | `verify_all.sh` | `second/check4.py`, `second/cover4.py`. Another proof: `n004_records/` (240 records) |
| 5–12 | `paper/busemann-petty-5-certificates/main.pdf` | `code/certs_n<n>.txt` there | `verify.cpp`, `cover.py` | `second_verify.py`, `second_cover.py` |
| 13 | `targets/busemann-petty-5-linear/constructor_A6.md` | `code_A6/certs_n13.txt`: 237 | `verify6.cpp`, `check_cover6.py` | none; hostile audit and blind reconstruction |
| 14–40 | `n014_n064/PROOF_n14_n64.pdf` | `n014_n040/data/`: 9,412 boxes and 900 auxiliary certificates | `n014_n064/checker1/` | `n014_n064/checker2/`. For n ≤ 24 also an own proof of reader B, `../code_deep_check_N112_B/n14_24/` |
| 41–64 | the same | `n014_n064/certs/`: 6,915 boxes in compact form | the same | the same |
| 65–76 | `n065_n076/PROOF_strip.md` with `SYSTEM.md` (in the package) | `n065_n076/certs/`: 408 windows, 519 boxes | `check_65_76_final.tgz` | windows: `second_interior/`; boxes: `cov1` and `cov2` in the package |
| 77–79 | `n077_n079/SYSTEM.md` | `cert/` | `code/prove.py` | `second_77_123/`: the second program of 65–76, unchanged, with own certificates |
| 80–123 | `n080_n123/SYSTEM.md` | `cert/` | `code/prove.py` | the same, `second_77_123/`. For n ≥ 105 also an own proof of reader B, `../code_deep_check_N112_B/` |
| 124–199, ≥ 200 | `n124_up/PROOFS.md` | `cert/`: 384 cells; none for n ≥ 200 | `cpp/verify.cpp`, `code/prove_unbounded.py` | own proof of reader B, `../code_deep_check_N112_B/` |

**Methods.** n = 3, 4: one parameter, the smallest value of the radial function. n = 5–13: linear certificates. n = 14–64: a linear map makes the covariance matrix a multiple of the identity; three parameters (C, s, ι); one semidefinite certificate for each box. n ≥ 77: the interior position with one parameter, the affine invariant a(K). n = 65–76: both positions together.

**Final runs of the final checkers from the packed files, 30 December 2026.** n = 14–64: both programs accept every dimension (`n014_n064/FINAL_RUN_14_64.md`, 04:03 PT). For 41–64 this run used the original archives, whose md5 are in the table of that report. They need 71 MB and are not in the repository. The compact files in `n014_n064/certs/` were made from them by rounding, and both final checkers were run again on the unpacked compact files (`n014_n064/compact/RUN_*.md`). n = 65–76: all three parts of the checker accept every dimension (`n065_n076/FINAL_RUN_65_76.md`, two runs on one machine and one run on another).

## 2. Who wrote and who read what

A = first reader of the preprint, B = second reader. H1, H2, H3 = hostile readers of 30 December. G = author of the variance estimate, S = author of the second checker, C = reader for large n. All are automated readers of this project.

| object | written by | read by | result |
|---|---|---|---|
| `PROOF_n3_n4.md` | A | H1, complete; own programs. B, Part 1; own test of the 23 certificates | valid; credit paragraph and three remarks corrected (`n003_n004/HOSTILE_n3_n4.md`) |
| Sections 2–10 of `PROOF_n14_n64.pdf`, in the older form `n014_n040/PROOF_n14_n40.md` | A | S (wrote checker 2 from it); H2, all, in detail the transport part; H3, the parts used for 65–76 | valid |
| constant B, second transport inequality, entropy start (Sections 7.3, 7.4, 9.3) | A, a helper | H2; A for the helper's parts | valid; three missing words in the text, inserted (`reviews/HOSTILE_transport.md`) |
| Var\|Y\|² ≤ 5.36 n, fourth cumulant (Sections 7.5, 7.6; `VARIANCE.md`, Section 2) | G | A, B, H2; three programs for the certificate | valid |
| proof of Letwin's theorem (Appendix C; `VARIANCE.md`, Section 3) | G after Letwin | H3, A | valid |
| checker 1 (n = 14–76) | A | H2, with own test certificates | formulas right; seven missing tests of the input found and added |
| checker 2 (n = 14–76) | S | A, H2 | formulas right; the same tests added |
| the changes in the final checkers | H2 and the final runner | A (`n014_n064/READER_A.md`), runner for 65–76 | only additional tests |
| the new article `PROOF_n14_n64.pdf` as a whole | A | B, completely (Sections 2–10 and Appendix C); also tested by `programs/check_text.py`, which was written from this text only (85 certificates) | valid |
| `PROOF_strip.md`, `SYSTEM.md` for 65–76 | B, A | H3, complete, with an own program for the interior position; A: Lemmas 1–5 and Theorem 6 | valid; gaps in the documentation closed (`n065_n076/reviews/HOSTILE_strip.md`) |
| `SYSTEM.md` for 77–123 | A | B, completely; C (`n124_up/REVIEW_n90.md`, `n077_n079/REVIEW_n77_n89.md`); H3 for the parts used below 77, with the second program, which now covers 77–123, too (`second_77_123/README.md`) | right |
| `n124_up/` | C | no separate reading is recorded; B proved the same dimensions in his own way with own programs | both proofs agree |
| n = 5–13 | older work of the project | audits in the folders named in Section 1; B: the reductions | valid |

## 3. Theorems from outside

"Proved again" means that a complete proof is in our texts.

| range | theorem | remark |
|---|---|---|
| all n | Brunn–Minkowski, Blaschke–Santaló, Funk–Hecke formula, completeness of spherical harmonics | classical |
| n ≥ 14 | B. Letwin, arXiv:2607.24164, Theorem 1.2: Var⟨MX, X⟩ ≤ 8 tr M² for isotropic log-concave X | unrefereed preprint of 2026; proved again in Appendix C of `PROOF_n14_n64.pdf` from published theorems (moment maps: Cordero-Erausquin and Klartag 2015, Klartag 2014; Brascamp and Lieb 1976; Neumann problem) |
| n ≥ 18 | Brenier map and its regularity (Brenier; Caffarelli; Cordero-Erausquin and Figalli), Caffarelli's contraction theorem | published |
| n ≥ 18 | C. Kipp and E. Milman, arXiv:2611.41211: weighted inequality for the Brenier map | proved again |
| n ≥ 20 | Lévy's isoperimetric inequality on the sphere, Prékopa's theorem | classical |
| n ≥ 32 | H⁻¹ inequality: F. Barthe and B. Klartag, *Spectral gaps, symmetries and log-concave perturbations*, Bull. Hellenic Math. Soc. 64 (2020), 1–31 (arXiv:1907.01823), Proposition 10 | proved again |
| 65–79 | C. Viana, J. Differential Geom. 125 (2023), Corollary 1.3: isoperimetric regions of real projective space | published; statement compared, proof not read; used only for closed windows |

If Letwin's theorem were wrong, all proofs for n ≥ 24 would fall. For 14 ≤ n ≤ 23 the texts named in Section 1 use it, too, but the certificates of reader B in `../code_deep_check_N112_B/n14_24/` do not (table in the README there). This is the most important single input.

## 4. What comes from the preprint, its error, and the repair

**Credit.** The theorem and the plan of the proof for large n are due to S. Shao, *Central sections, polarity, and the fifth problem of Busemann and Petty*, arXiv:2612.41854v1. Our texts use many of his ideas: the weak inequalities for a body and its polar, the covariance and the interior position, the kernel inequalities, the transport inequality, the comparison of angular moments. Every statement that is used is proved again in our texts. Line by line comparisons: `n003_n004/PROOF_n3_n4.md` (paragraph "Relation to earlier work"), `n014_n064/PROOF_n14_n64.pdf` (introduction), `n065_n076/reviews/HOSTILE_strip.md` (Section 5). No certificate and no program of the author is used. His archive (DOI 10.5281/zenodo.25622421) was not public on 30 December 2026. Of his tables only the 21 numbers of l. 2654–2670 are used, for n ≥ 65; what they give is proved by `line0.py`.

**The error** (found by both readers independently). Section 24, l. 2723–2737 of `main.tex`: the maximum over s of 2sp − (1 + H/λ)s² − γλ(p − s)² is p²(1 + γλ − γH)/(1 + H/λ + γλ), not p²(1 − γH)/(1 + H/λ + γλ). So the constants K_e, K_o are about 1 % too small (K_e by 1.50 % at n = 90, .78 % at n = 164). The printed final numbers for 90 ≤ n ≤ 123, and possibly up to 164, are not justified as they stand.

**The repair.** The correct test is γK_e²/(1 + γK_e) > (b₁² + γb₁ − γH)/(b₁ + H + γ) with H = K_e/(1 + γK_e). A better radial weight wins back more than this costs: `SYSTEM.md`, Sections 4 and 5; `n124_up/PROOFS.md`, R.3. The dimensions n ≤ 64 do not use this section of the preprint. Reader B found another repair: with a sharper variance bound the printed constants may be kept (his report, "The wrong formula").

Smaller mistakes of the preprint, all harmless, are listed in both reports (for example l. 2575: log b instead of n log b).

## 5. Verdicts of the two readers on the whole theorem

- **Reader A** (`../deep_check_N112_A.md`, final version of 30 December 2026): *confirmed for every n ≥ 3*, by the proofs in this folder. The statement of Theorem 1.1 is true. The printed proof is not complete as it stands, because of the error above and because its finite tests for n = 3, 4 and n ≥ 26 cannot be repeated without the author's data.
- **Reader B** (`../deep_check_N112_B.md`, final version of 30 December 2026): *confirmed for every n ≥ 3*. Own proofs: n = 4, 14–24 and n ≥ 105 (29 December, without knowledge of A); jointly with others n = 65–76; only read: n = 3, 5–13, 25–64, 77–104.

Together: two independently written programs exist for every n ≥ 3 except n = 13, where there is one program, a hostile audit and a blind reconstruction. For 65 ≤ n ≤ 123 both programs follow the same text `SYSTEM.md`; the text was derived again by two readers.

## 6. How to check everything again

Needed: Python 3.12 with python-flint 0.9.0 and numpy; scipy for 65–79; a C++17 compiler for 5–13 and n ≥ 124. Times are for one core unless stated otherwise.

| n | commands | time |
|---|---|---|
| 3, 4 | `cd n003_n004; bash verify_all.sh`; then `check3.py`, `cover3.py`, `check4.py`, `cover4.py` in `second/` | 40 s and 2 min |
| 5–13 | first lines of the programs in the folders of Section 1 | – |
| 14–40 | `cd n014_n064/checker1; BP5_DATA=../../n014_n040/data python3 check_parallel.py all 14 40 8 log.txt`; `cd n014_n064/checker2; python3 verify2_cov.py -d ../../n014_n040/data all 14 40 log.txt` | 23 and 9 min for all |
| 41–64 | in `n014_n064/`: `python3 compact/compact.py unpack certs/n<n>.pk data`; in `checker1/`: `BP5_DATA=../data python3 check_parallel.py <n> 8` must end with `THEOREM n=<n>: OK`; in `checker2/`: `python3 verify2_par.py ../data <n> 8` must print `n=<n> OK2`. Details: `n014_n064/README.md` | 4 to 12 min per n for both together |
| 65–76 | `tar xzf check_65_76_final.tgz`; copy `checker1/*` to `final_65_76/cov1/` and `checker2/*` to `final_65_76/cov2/`; `bash final_65_76/run_all.sh <folder that contains certs_65.tgz to certs_76.tgz> 8`: twelve lines `COMPLETE` | 55 min (8 min on 8 cores) |
| 77–123 | `python3 code/prove.py check <n>` in `n077_n079/` and `n080_n123/`; second program: `second_77_123/README.md` | 5 to 100 s per n |
| ≥ 124 | `cd n124_up; bash run_all.sh` | 70 s |

Small auxiliary programs for n = 14–64: `part2_entropy.py` (entropy bound), `part3_largeC_27_89.py` (large C, also for n = 25, 26), `n014_n064/programs/scalar_B.py`, `n014_n064/variance/verify_J.py` and `check_J_A.py` (variance constant).

**Reading order.** `PROOF_n14_n64.pdf` first; it is written for a reader who starts from zero. Its Appendix C (Letwin's theorem) carries everything for n ≥ 24. Then `PROOF_n3_n4.md`, then `SYSTEM.md` and `PROOF_strip.md`.

## 7. What can still be doubted

1. No journal has refereed any part. All readers so far are automated readers of this project.
2. The library python-flint and, for n ≥ 124, the compiler's floating-point rounding modes are trusted.
3. Viana's theorem (65–79) and the regularity theory of the Brenier map were taken from the literature, not checked.

## 8. md5

Before the commit spaces were inserted around the signs for matrix products and decorators in some Python programs (a filter of this repository takes them for mail addresses). Nothing else was changed. The md5 values below are those of the files as they are here; the reports quote the values before this change, and the archives (`*.tgz`) contain the programs in the old form.

Certificates: the md5 of the original archives is in the two reports on the final runs, that of the compact files for 41–64 in `n014_n064/compact/RUN_*.md`. `PROOF_strip.md` was reviewed with the md5 c6de01ba56382e214de7cbd9c25fbee5; after that only the following was changed: Section 3 (d)–(f) (passage from smooth bodies to K; start .7999 of the tube comparison; 1.35 for n = 65), the wording of Sections 6, 7, 9 and 10 (a solver proposed the numbers of Section 11.3; second interior program; final runs) and one journal in Section 8.

```
d7af64f03b8ea1266709741a8ed3af05  n003_n004/PROOF_n3_n4.md
89d29d93df35902f90dafd04dfd26bc1  n003_n004/second/check3.py
2217cf4a29889660512bb6c1d355a167  n003_n004/second/check4.py
e5711033e35a3194949c18c392c9a636  n003_n004/second/common.py
afcbd345fa047c5c7641e450b27cbde6  n003_n004/verify.py
30b010c7493b44e9c95c44d211222d82  n003_n004/verifyn.py
c3d92bfd2ea8f87c0d24d71931e688e3  n014_n040/PROOF_n14_n40.md
6c90c98561cdd24727edcf2da4799733  n014_n064/PROOF_n14_n64.pdf
8e67a8c3ae44a977c2ced6914cf7bc5d  n014_n064/PROOF_n14_n64.tex
c002ea50d8a0ab80195947f23ebfa14c  n014_n064/checker1/check_cover.py
66e075355fb1394a2095039e0d311034  n014_n064/checker1/check_parallel.py
947c5635619db0bfc1fa95c63b2eb2bc  n014_n064/checker1/local.py
c864fe4e4fd9579703adbfefa29efff8  n014_n064/checker1/rig.py
87cdafd2435867f06a7a01aba073002a  n014_n064/checker1/verify_cov.py
2dc75d2620f1443ec6a51ed51c84cd4d  n014_n064/checker1/vlemma.py
de3df8f0cc96d867c77ad92e1e0aa19f  n014_n064/checker1/vlines.json
f8b937937027e0afec5263ea2adf972d  n014_n064/checker2/verify2_cov.py
f84addc721b03a6f64a32273c4580b8f  n014_n064/checker2/verify2_par.py
4bdba94b136872a2f101eca2d2a7fa72  n014_n064/checker2/vlines2.py
2dc3d3ea2a04255ff81da1d3d4012139  n014_n064/programs/scalar_B.py
c90ab68f0e5e91598a5e610b5898453a  n014_n064/variance/VARIANCE.md
a86670b82afb6cb6c092a2e4a98fcfdb  n014_n064/variance/cert_J.json
9e680892ee52679fe420361148cedca4  n014_n064/variance/check_J_A.py
cec5a249e16269fed4e2947215a9f468  n014_n064/variance/verify_J.py
56c63381c865681a435946b1f5e266e5  n065_n076/PROOF_strip.md
000409b16b9ea36afe9554ef3952b663  n065_n076/check_65_76_final.tgz
3c32c23f1017291ddc2ce4fa37ca459b  n077_n079/SYSTEM.md
9315382d6c60ca16b715ec8cdf2eed93  n077_n079/code/prove.py
8fa7d8ec4c8e4cedd8ab559bc3ed6de4  n080_n123/SYSTEM.md
f982db91094d11e2c9b8f237f0e7817e  n080_n123/code/prove.py
fb6e9d7ebdaa32ed124b3ced39d8aa60  second_77_123/certs_77_123.tar.xz
e96fc3f4d5bb8479666a08c78d3851e2  second_77_123/scalars_77_123.py
ace6e35da0fd6517de95bb9a6864bcf3  n124_up/PROOFS.md
dd2a976da6b30cab491612dbc9975bba  n124_up/code/prove_unbounded.py
3367beef8a37ed4d8e1427704eb68025  n124_up/cpp/verify.cpp
1ce6cb8ce38f23956048ed9dcea5729e  part2_entropy.py
603a8d650633843280f60d28e54a876e  part3_largeC_27_89.py
```
