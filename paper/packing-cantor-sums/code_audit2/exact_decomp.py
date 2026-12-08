"""Audit 2: numerical check of Lemma 6.1 (exact decomposition) and Lemma 6.2(b) (spike height >= 1/36).

For each (j,k) and sign pattern, the conditional probability is computed by enum2.bracket in the unscaled form
P(|c_jk + a^{j+1}A_1 + b^{k+1}B_1| <= r); the main terms are recomputed in the scaled form g(lambda_jk, r/a^j).
"""
import math
from enum2 import bracket, E_bracket

JK = 45


def d(x):
    return math.log(2) / math.log(1 / x)


def parts(a, b, r):
    same = [0.0, 0.0]
    opp_small = [0.0, 0.0]
    opp_main = [0.0, 0.0]
    main_scaled = [0.0, 0.0]
    s = d(a) + d(b)
    db = d(b)
    for j in range(JK):
        for k in range(JK):
            w = 2.0 ** (-j - k - 3)
            fams = [(a ** (j + 1), a), (b ** (k + 1), b)]
            c_same = (1 - a) * a ** j + (1 - b) * b ** k
            if (1 - 2 * a) * a ** j + (1 - 2 * b) * b ** k <= r * (1 + 1e-9):
                lo, hi, _, _ = bracket(c_same, fams, r)
                same[0] += w * lo
                same[1] += w * hi
            c_opp = (1 - a) * a ** j - (1 - b) * b ** k
            if abs(c_opp) > r + a ** (j + 1) + b ** (k + 1):
                continue
            lo, hi, _, _ = bracket(c_opp, fams, r)
            tgt = opp_main if a ** j >= 2 * r else opp_small
            tgt[0] += w * lo
            tgt[1] += w * hi
            if a ** j >= 2 * r:
                lam = b ** k / a ** j
                rho = r / a ** j
                glo, ghi, _, _ = bracket((1 - a) - lam * (1 - b), [(a, a), (lam * b, b)], rho)
                main_scaled[0] += lam ** db * glo / rho ** s / 8
                main_scaled[1] += lam ** db * ghi / rho ** s / 8
    trunc = 2 * 2.0 ** (-JK) * 4 / 8
    return same, opp_small, opp_main, main_scaled, trunc


if __name__ == "__main__":
    for (a, b) in [(0.1, 0.13), (0.2, 0.3), (0.05, 0.4)]:
        s = d(a) + d(b)
        CR = 1 / (2 * (1 - 2 * a) * (1 - 2 * b)) + 3 / (1 - 2 * b)
        for r in (0.1, 0.01, 0.001):
            Elo, Ehi, _, _ = E_bracket(a, b, r)
            same, small, main, mscaled, trunc = parts(a, b, r)
            tot = [(same[i] + small[i] + main[i]) / r ** s for i in range(2)]
            Rb = [(same[i] + small[i]) / r ** s for i in range(2)]
            print(f"(a,b)=({a},{b}) r={r}: E in [{Elo:.4f},{Ehi:.4f}]; sum of the partition in [{tot[0]:.4f},{tot[1] + trunc / r ** s:.4f}]")
            print(f"   main (unscaled) [{main[0] / r ** s:.4f},{main[1] / r ** s:.4f}]  main (1/8 sum lambda^d_b g) [{mscaled[0]:.4f},{mscaled[1]:.4f}]")
            print(f"   R in [{Rb[0]:.4f},{Rb[1]:.4f}] (C_R={CR:.4f}); same-sign <= {same[1] / r ** s:.4f} (bound {1 / (2 * (1 - 2 * a) * (1 - 2 * b)):.4f});"
                  f" opposite, a^j<2r <= {small[1] / r ** s:.4f} (bound {3 / (1 - 2 * b):.4f})", flush=True)
    print("Lemma 6.2(b): min over a grid of the lower bracket of g(lambda, rho), |lambda-lambda_*| <= rho/(2(1-b)), rho <= rho_*")
    for (a, b) in [(0.1, 0.13), (0.2, 0.3), (0.05, 0.4), (0.01, 0.1001), (0.3, 0.45)]:
        s = d(a) + d(b)
        lstar = (1 - a) / (1 - b)
        rs = min(4 * a, b, 0.25)
        worst = 1e9
        for rho in (rs, rs / 3, rs / 10, rs / 100, rs / 1000):
            for t in [i / 10 for i in range(-10, 11)]:
                lam = lstar + t * rho / (2 * (1 - b))
                lo, hi, _, _ = bracket((1 - a) - lam * (1 - b), [(a, a), (lam * b, b)], rho, rel_tau=1e-2)
                worst = min(worst, lo / rho ** s)
        print(f"  (a,b)=({a},{b}): rho_*={rs}, min g >= {worst:.4f} (paper's bound 1/36 = {1 / 36:.4f})", flush=True)
