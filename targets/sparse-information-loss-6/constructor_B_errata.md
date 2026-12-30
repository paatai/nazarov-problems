Curated by Paata Ivanisvili

# Errata and supplements to constructor_B.md (version of 29 December 2026, md5 d783d3b0ce14e9d7b3d3c949bb4fdaab) and constructor_B2.md

Status: 30 December 2026, 05:10 PT. I know of no error in `constructor_B.md` or in `constructor_B2.md`. I have read `constructor_B2.md` again line by line and found nothing to correct. This file contains one supplement.

## Supplement 1. The computer part of Lemma 14 with interval arithmetic

In `constructor_B.md` the claims (C1)–(C3) in the proof of Lemma 14 (n = 1, m = 2, the adjoint fields) are checked in double precision, with explicit Lipschitz bounds but without interval arithmetic. They are now verified with interval arithmetic by two new programs, written from the statements of the claims.

* `code_B/verify_iv.py` (balls of the library Arb, 300 bits). It computes b_n, n ≤ 200, with rigorous error bounds (power series in ℚ(√2)-coefficients as balls, radii ≤ 2·10^{−81}).
 (C3): the maximum of n|b_{n−1}−b_n|(10/9)^n over 26 ≤ n ≤ 200 is 0.478125… < ½.
 (C1): R_n > 0 on [0,∞) for 1 ≤ n ≤ 25. On [0,120] the interval is bisected until the mean value form is positive (7012 cells); for v ≥ 120, |Σ_je^{−λ_jv}(A_j+B_jv)| ≤ Σ_je^{−120λ_j}(|A_j|+120|B_j|), because e^{−λv}(|A|+|B|v) decreases for v ≥ 1/λ and λ ≥ ¼.
 It also writes the table `code_B/iv_table.txt`: intervals for the coefficients in (C2) and a bound 4.3·10^{−9} for the part n > 100 of the first sum in (6.4) (|[ρ^n]F_0| ≤ 2(3/2)_n/n!; for n > 200, |b_n| ≤ 110√n(5/6)^n as in the text and (3/2)_n/n! ≤ (2n+1)(πn)^{−1/2}).
* `code_B/verify_iv.c` (doubles, all operations rounded outwards). (C2): W ≥ 1/200 on [−1,1]×[0,1]. The part n ≥ 25 of the second sum in (6.4) is used in closed form, Σ_{n≥25}(9/10)^n([ρ^n]F_0−[ρ^n]F_1) = F_0(9/10)−F_1(9/10)−(the terms n ≤ 24). The rectangle is bisected until, on each box, (lower bound of W at the centre)−max|W_y|·h_y−max|W_q|·h_q ≥ 1/200, where the derivatives are enclosed on the whole box with the recursion for [ρ^n]D^{−5/2}. Result: verified with 95,382 boxes.
* Comparison with the older second program: W(0.42, 10^{−5}) lies in [0.0269068441, 0.0269068529]; `verify_second.log` gives 0.02690684848. Log: `code_B/verify_iv.log`.

So the proof of Lemma 14, and with it Theorem 3 (n = 1), does not depend on rounding errors any more. Files (md5): verify_iv.py 9ad72413aa422a6f67d86bb55dfe5a27, verify_iv.c 73bbde0e4819769a12fefa391f135b44, iv_table.txt 468f25d9fea5f476947aa7a6a1f86143, cert_i1.json 8dd1377006b6977a5bcf619f61cc93b0 (the table of the γ_{nj}, unchanged). Running time: some seconds.
