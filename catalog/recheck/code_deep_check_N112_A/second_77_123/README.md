Curated by Paata Ivanisvili

# N112, dimensions 77 to 123: second proof of the finite part, with own certificates and the second program

30 December 2026. Made by the integrator of N112, because this was the only range in which one program alone had verified the certificates.

**What it is.** The first proof for 77 ≤ n ≤ 123 is `n077_n079/SYSTEM.md` with the program `prove.py` and its certificates (reader A). For 65 ≤ n ≤ 76 the hostile second reader wrote a second program from the text `SYSTEM.md`, after an own derivation of its formulas (`n065_n076/second_interior/`). The text holds for 77 ≤ n ≤ 123 as it stands (it was written for these dimensions). Here this second program, **unchanged**, is applied to them. The old certificates do not fit it: the two programs choose some free parameters in a different way (weights of the slices, tail kernel of degree 10, bound for δ). So new multipliers were computed for its own inequalities.

**What has to be checked.** For each n: `python3 verify2.py n n<n>.json - all 2` (after unpacking `certs_77_123.tar.xz`). The last line must be `n=.. second program: ALL WINDOWS VERIFIED`; the first line says that the windows cover (0, a_n]. Everything is ball arithmetic; the solver only proposed the numbers.

| file | content |
|---|---|
| `certs_77_123.tar.xz` | the new certificates n77.json … n123.json, 645 intervals (format of `SYSTEM.md` 14.2; block numbers of the second program); 23 MB unpacked |
| `search2.py`, `search3.py` | how they were found (semidefinite programming); not part of the proof |
| `results/v2_<n>.txt`, `results/summary.txt` | output of the unchanged `verify2.py` for every n |
| `results/cbound_77_123.txt` | C(K) < 1.32 for these n (`cbound_second.py 77 123`) |
| `scalars_77_123.py`, `results/scalars_77_123.txt` | the scalar inequalities L2, L7 of `SYSTEM.md` for these n; the program of the second reader with the range changed in one line |
| `results/L1.txt`, `vlines.txt`, `line0.txt` | L1; the lines V ≤ αΔ+βn; V ≤ 2.895 Δ |

**How to run it.** Put the files into the folder `second_interior/`. The programs read `kernels.json` and `vlines.json` from `/tmp/w65/rel/interior/data/`; for these dimensions copy them from `n080_n123/data/` (n ≥ 80) or `n077_n079/data/` (n = 77, 78, 79). Both files are only numbers and are proved again. Python 3.12, python-flint 0.9.0, numpy, scipy; the search also needs clarabel.

**Limits of the independence.** Both programs follow the same text `SYSTEM.md`; an error in the mathematics of that text would be in both. The text has been derived again by two readers. Both use the library python-flint. The numbers `rows` (rational coefficients) are taken from the first certificates and are proved again.

**Result (30 December 2026, 05:18 PT).** `verify2.py` (md5 2564c875f6092732716a7a5733257fd7, unchanged): ALL WINDOWS VERIFIED for each n = 77, …, 123 (645 intervals). C(K) < 1.32, L2, L7, L1, the lines and V ≤ 2.895 Δ: proved. The archive was unpacked in a fresh folder and n = 100 verified again from it. Negative tests with n = 110: multipliers of one interval deleted, a gap in the cover, one changed coefficient in `rows`: all three refused.
