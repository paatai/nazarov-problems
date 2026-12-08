"""Independent recomputation of the constants quoted in Appendix A of main.tex.

C_4 (Lemma 5.5), C_{a,I,m} (eq. (CA)), c_1, sigma_+, b^*(0.2), theta and s of the pairs of Table 1,
and a brute-force check of the sum of Lemma 5.5 over Lambda in [0, 400].
"""
import math


def d(x):
    return math.log(2) / math.log(1 / x)


def C4(b1, b2, m):
    c1 = 1 - 2 * b2
    l1, l2 = math.log(1 / b1), math.log(1 / b2)
    C3 = 3 / (2 * c1)
    return l1 / l2 * (1 + (math.log(2) + l2 + math.log(C3)) / (m * l1))


def CA(a, b1, b2, m):
    c1 = 1 - 2 * b2
    dplus = d(b2)
    sigma = d(a) + dplus
    C2 = 3 / (2 * c1 * b1 ** m)
    term1 = 6 * (b2 - b1) / ((1 - 2 * a) * c1 * b1 ** m)
    term2 = C2 ** dplus * C4(b1, b2, m) / (c1 * (1 - 2 * a) * (1 - a ** (1 - sigma)))
    return term1 + term2, term1, term2, c1, sigma


def lemma55_max(b1, b2, m, step=0.01, lam_max=400.0):
    """max over |A| = e^{-Lambda} of sum_{k>=0: b2^N >= |A|/2 and b1^N <= C3 |A|} 1/(m+k), N = m+k."""
    c1 = 1 - 2 * b2
    C3 = 3 / (2 * c1)
    l1, l2 = math.log(1 / b1), math.log(1 / b2)
    best = 0.0
    steps = int(round(lam_max / step))
    for i in range(steps + 1):
        lam = i * step
        n_lo = max(m, math.ceil((lam - math.log(C3)) / l1 - 1e-12))
        n_hi = math.floor((lam + math.log(2)) / l2 + 1e-12)
        s = sum(1.0 / n for n in range(n_lo, n_hi + 1))
        best = max(best, s)
    return best


if __name__ == "__main__":
    print("C_4 (Lemma 5.5) and brute-force maximum of the sum:")
    for (b1, b2, m) in [(0.1, 0.2, 7), (0.3, 0.4, 21), (0.45, 0.49, 200), (0.001, 0.25, 8)]:
        print(f"  I=[{b1},{b2}] m={m}: c1={1 - 2 * b2:.3f} m>=4/c1: {m >= 4 / (1 - 2 * b2) - 1e-12}"
              f"  C4={C4(b1, b2, m):.4f}  max sum={lemma55_max(b1, b2, m):.4f}")
    tot, t1, t2, c1, sigma = CA(0.1, 0.1, 0.2, 7)
    print(f"C_(a,I,m) for a=0.1, I=[0.1,0.2], m=7: c1={c1:.3f} sigma_+={sigma:.4f} "
          f"Phi1 bound={t1:.6g} Phi2 bound={t2:.6g} total={tot:.5g}")
    for (b1, b2, m) in [(0.3, 0.4, 21), (0.02, 0.25, 8), (0.45, 0.49, 200), (0.001, 0.499, 2000)]:
        print(f"  m>=4/c1 for I=[{b1},{b2}], m={m}: {m >= 4 / (1 - 2 * b2) - 1e-12} (4/c1={4 / (1 - 2 * b2):.4f})")
    bstar = 2 ** (-1 / (1 - d(0.2)))
    print(f"b*(0.2) = {bstar:.5f}, d_0.2 + d_b* = {d(0.2) + d(bstar):.6f}")
    print("Table 1: theta = log b / log a and s = d_a + d_b")
    for (a, b) in [(0.05, 0.07), (0.1, 0.13), (0.1, 0.2), (0.15, 0.2), (0.15, 0.27), (0.01, 0.1001),
                   (0.01, 0.1), (1 / 9, 1 / 3), (0.2, bstar)]:
        print(f"  ({a:.4g},{b:.5g}): theta={math.log(b) / math.log(a):.5f} s={d(a) + d(b):.4f}")
    print(f"log a/log b for (0.1,0.13): {math.log(0.1) / math.log(0.13):.4f}")
    print(f"smallest radii: 0.05^20={0.05 ** 20:.3e}, 0.15^14={0.15 ** 14:.3e}, 0.1001^24={0.1001 ** 24:.3e}")
