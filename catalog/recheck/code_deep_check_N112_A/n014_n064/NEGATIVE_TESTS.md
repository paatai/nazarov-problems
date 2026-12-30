Curated by Paata Ivanisvili

# Negative tests of the final checkers

30 December 2026. Programs: `checkers_final/` (md5 compared before every test). Test programs and raw outputs (`out_*.txt`): `negative_tests/`. "Refused" means: no proof is reported and the exit code is not 0.

| Group | Test | Cases | Result |
|---|---|---|---|
| **Field `triv`** (ball record, n = 57) | field missing or 0; B or L_r too large; radii R, r better than proved; ten times larger box; variance mode; pass on a smaller box; better a or q; no pass (`neg_triv.py`) | 14 false, 1 true | all false ones refused by both, the true one accepted |
| **P1** moment orders | kB = −100, −400 in `ax`, `lx` (`neg_triv.py`); a too weak certificate with kB = −400 (`neg_order.py`) | 3 | refused by both; no parameters are left for the weak certificate |
| **P2, P3** | ξ = 1.01; cap radius 4.7124 (`neg_triv.py`) | 2 | refused by both |
| **P6, P7** signs of B, L_r | B < 0 or L_r < 0 in `ax`, `lx` (`signs.py`) | 6 | refused by both (the old versions accepted five of the six in at least one program) |
| **Removed boxes** | every leaf removed, one at a time, n = 45, 57, 64 (`neg_cover.py`) | 905 | right in all cases, see below |
| **Shortened boxes** | every leaf shortened by 10⁻⁶ on a random side, n = 45, 57, 64 (`neg_cover.py`) | 905 | right in all cases, see below |
| **Complete commands** with damaged data | certificate removed, box shortened, box declared empty, a = 0, certificate used for a longer box, `triv` removed, P1, P6, ball record used as exclusion, root rectangle too small in C or s (`neg_drivers.py`) | 11 for each of n = 45, 57 | both commands end with NOT PROVED / NOT VERIFIED and exit code 1; unchanged data: accepted |
| Damaged certificates, checker 2 | negative values of every multiplier with a sign, last knot removed, a or q or V₁ too good (`negtest2.py` of checker 2), n = 45, 64 | 37 | all refused |
| **Random and complete changes** against a third program | one field changed; both checkers compared with `own_check.py`, `own_ball.py`, which are written from the proof text alone (`fuzz.py`) | 1,532 (all short fields of the ball record) + 280 + 320 (random; ball record, certificate with `t2`) | no invalid record is accepted |

**Removed and shortened boxes in detail.** An own exact cover test decides what must happen. Checker 1 has to refuse as soon as a part of root rectangle × [0,2] is not covered. Checker 2 may accept if no solution can lie in the hole, because it knows that a cell is empty by 7.2 or that ι lies in [1/(Hv), min(1, L^{−m/n}, H^{1/n})]; it has to refuse in all other cases. Both do exactly this. A few leaves can be removed without a hole, because their neighbours overlap (for example 4 of 311 for n = 57).

**About the comparison with the third program.** In the first round my own program had the same omission as the old checkers (no test of the signs of B and L_r), so the comparison could not show it. I found it by reading. After that I added the tests to all three programs and looked at every accepted change of the short fields one by one: all are within the margins or have no effect. Three changes are accepted by checker 2 only (`ul` = 0, one multiplier · 1.0001, p₂₂ · .5); my program accepts them too as soon as it divides the segments, so they are correct proofs.

**Positive control.** `selftest2.py` (numerical test of every inequality on explicit bodies, n = 24): SELFTEST OK with the final version of checker 2.

**Known formal points (reader A), without effect on any record:** checker 2 does not test that the first knot is > 0 (all records: ≥ .4437); both programs still know fields that the proof text does not describe (`phi`, `zl`, `l-`, `l+`, `g-`, `g+`, names of the self-test); no record contains them.
