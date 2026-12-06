"""Numerical check of Lemma 5.2 (smallness of P on the discs D_k).  Evidence only.  Output: thmB_check.txt.

P(z) = prod_{j>=1} (1 - z/T^j)^{m_j}, m_j = floor(T^{j rho}), D_k = {|z - T^k| < s T^k} with s = e^{-Gamma(T,rho)}/2,
so that log s < -Gamma.  The proof of Lemma 5.2 gives  log|P| <= T^{k rho}(log s + Gamma) - log s  on D_k.
P is holomorphic, so sup_{D_k} |P| is attained on the boundary circle; we sample it at 4096 points.  The product is
truncated at j <= k + EXTRA; on D_k the omitted factors change log|P| by at most
  3 T^k sum_{j > k+EXTRA} T^{-j(1-rho)} = 3 T^k T^{-(k+EXTRA+1)(1-rho)} / (1 - T^{-(1-rho)}),
which is printed as 'tail' (largest value over the table).
"""
import math

import numpy as np

EXTRA = 200


def Gamma(T, rho):
    lt = math.log(T)
    s1 = sum(T ** (-i * rho) * (i * lt + math.log(2.0)) for i in range(1, 5000))
    s2 = 2.0 * sum(T ** (-i * (1.0 - rho)) for i in range(1, 5000))
    return s1 + s2


def max_log_abs_P_on_circle(T, rho, k, s, npts=4096, extra=EXTRA):
    t = np.arange(npts) * (2 * math.pi / npts)
    w = s * np.exp(1j * t)
    total = np.zeros(npts)
    for j in range(1, k + extra + 1):
        mj = math.floor(T ** (j * rho))
        if j == k:
            total += mj * math.log(s)
        else:
            # z/T^j = T^{k-j} (1 + w)
            total += mj * np.log(np.abs(1 - T ** (k - j) * (1 + w)))
    return total.max()


if __name__ == "__main__":
    lines = ["%6s %5s %10s %12s %3s %16s %16s %6s" % ("T", "rho", "Gamma", "s", "k", "max log|P| (obs)",
                                                     "bound", "ok")]
    tail_max = 0.0
    for T, rho in [(10.0, 0.5), (10.0, 0.3), (6.0, 0.8), (math.e ** 4, 0.25)]:
        G = Gamma(T, rho)
        s = math.exp(-G) / 2
        for k in range(1, 7):
            obs = max_log_abs_P_on_circle(T, rho, k, s)
            bound = T ** (k * rho) * (math.log(s) + G) - math.log(s)
            q = T ** (-(1.0 - rho))
            tail_max = max(tail_max, 3 * T ** k * q ** (k + EXTRA + 1) / (1 - q))
            lines.append("%6.2f %5.2f %10.4f %12.4e %3d %16.3f %16.3f %6s" % (T, rho, G, s, k, obs, bound, obs <= bound))
    lines.append("tail (largest over the table): %.2e" % tail_max)
    text = "\n".join(lines)
    print(text)
    with open("thmB_check.txt", "w") as fh:
        fh.write(text + "\n")
