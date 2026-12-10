"""Pure-Python (no numpy) exact check of all crossing-certificate families whose (m+1)-block contains a hole cell and stays
inside [0,128]^2 (squares crossing a hole), to cross-validate the numpy checker. Integers / Fractions only."""
import json
import sys
from fractions import Fraction

sys.path.insert(0, '/workspace/targets/uncentered-maximal-dimension/code_blind_B')
import blind_check as bc  # noqa: E402  (load() only)

D = 1 << 20


def main():
    hdr, mask, w = bc.load('/workspace/targets/uncentered-maximal-dimension/code_B/cert_cross_L128_g16_h1.txt')
    holes = [(a, b) for a in range(128) for b in range(128) if mask[a][b] == 0]
    # 2D prefix sums of w (Python ints)
    P = [[0] * 129 for _ in range(129)]
    for a in range(128):
        run = 0
        for b in range(128):
            run += w[a][b] if mask[a][b] == 1 else 0
            P[a + 1][b + 1] = P[a][b + 1] + run

    def bsum(a0, a1, b0, b1):  # cells a0..a1-1, b0..b1-1
        return P[a1][b1] - P[a0][b1] - P[a1][b0] + P[a0][b0]

    n_fam = 0
    n_viol = 0
    best = None
    for px in range(129):
        for py in range(129):
            for sx in (1, -1):
                for sy in (1, -1):
                    for m in range(0, 128):
                        # (m+1)-block cells
                        if sx > 0:
                            a0, a1 = px, px + m + 1
                        else:
                            a0, a1 = px - m - 1, px
                        if sy > 0:
                            b0, b1 = py, py + m + 1
                        else:
                            b0, b1 = py - m - 1, py
                        if a0 < 0 or b0 < 0 or a1 > 128 or b1 > 128:
                            break
                        if not any(a0 <= ha < a1 and b0 <= hb < b1 for (ha, hb) in holes):
                            continue
                        n_fam += 1
                        S1 = bsum(a0, a1, b0, b1)
                        # m x m block at the corner p
                        ma0, ma1 = (a0, a1 - 1) if sx > 0 else (a0 + 1, a1)
                        mb0, mb1 = (b0, b1 - 1) if sy > 0 else (b0 + 1, b1)
                        S = bsum(ma0, ma1, mb0, mb1) if m > 0 else 0
                        ca = a1 - 1 if sx > 0 else a0
                        cb = b1 - 1 if sy > 0 else b0
                        c = w[ca][cb] if mask[ca][cb] == 1 else 0
                        R = S1 - S - c
                        q0 = S - m * m * D
                        q1 = S1 - (m + 1) * (m + 1) * D
                        cands = [Fraction(q1)] + ([Fraction(q0)] if m >= 1 else [])
                        a = c - D
                        bq = R - 2 * m * D
                        if a < 0 and 0 < bq < -2 * a:
                            cands.append(Fraction(q0) + Fraction(bq * bq, -4 * a))
                        v = max(cands)
                        if v > 0:
                            n_viol += 1
                        if best is None or v > best[0]:
                            best = (v, (px, py), (sx, sy), m)
    res = dict(hole_families=n_fam, violations=n_viol, max_excess=str(best[0] / D), max_excess_float=float(best[0] / D),
               at=str(best[1:]))
    print(json.dumps(res))
    json.dump(res, open('/workspace/targets/uncentered-maximal-dimension/code_blind_B/blind_check_holes_pure_out.txt', 'w'),
              indent=1)


if __name__ == '__main__':
    main()
