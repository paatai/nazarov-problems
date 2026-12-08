"""Independent spot check (paper audit 2): for which bump widths w does Step 2(a) of Lemma 4.1 hold?

Evidence only. Step 2(a): sum_j H_{2n,n}(k,j) (W phi_n)(j/n) >= (1+gamma/2) W(x) phi_{2n}(x), x = k/(2n),
with W(y) = (1+|y-xi|/w)^{-beta} (the factor a w^{-beta} cancels) and phi_n = theta n^{-beta} + (x(1-x)/n)^{beta/2}.
Sec. 6 of the paper reports that it holds whenever n^{-1/2} <= c w with c = 4, 4, 2 for beta = 2, 3, 4 and
theta = theta_0(beta), and with c = 1 for theta = 1. Here w = n^{-1/2}/c, exact laws for all k,
n in {4, 16, 64, 256, 1024}, xi in {0.5, 0.3, 0.05}.
"""
import numpy as np
from scipy.stats import hypergeom

from barriers_check import theta0

NS = [4, 16, 64, 256, 1024]
XIS = [0.5, 0.3, 0.05]
LAWS = {}
for n in NS:
    laws = []
    for k in range(2 * n + 1):
        j = np.arange(max(0, k - n), min(k, n) + 1)
        laws.append((j / n, hypergeom(2 * n, k, n).pmf(j)))
    LAWS[n] = laws


def margin(beta, th, gam, c):
    worst = np.inf
    for n in NS:
        w = n ** -0.5 / c
        for xi in XIS:
            for k, (y, pm) in enumerate(LAWS[n]):
                x = k / (2 * n)
                lhs = np.sum(pm * (1 + np.abs(y - xi) / w) ** (-beta) * (th * n ** (-beta) + (y * (1 - y) / n) ** (beta / 2)))
                rhs = (1 + gam / 2) * (1 + abs(x - xi) / w) ** (-beta) * (th * (2 * n) ** (-beta) + (x * (1 - x) / (2 * n)) ** (beta / 2))
                worst = min(worst, lhs / rhs - 1)
    return worst


if __name__ == "__main__":
    for beta in [2, 3, 4]:
        th0, gam = theta0(beta)
        for th, tag in [(th0, "theta_0"), (1.0, "1")]:
            row = "  ".join(f"c={c}: {margin(beta, th, gam, c):+.4f}" for c in [1, 2, 4, 8])
            print(f"beta={beta} theta={tag:8s} min rel. margin of 2(a): {row}")
