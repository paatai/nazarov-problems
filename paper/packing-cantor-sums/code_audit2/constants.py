"""Audit 2: recompute the constants of Theorem 5.1 / (5.6), Lemma 5.5 (C_4), and Lemma 6.1 (C_R)."""
import math


def d(x):
    return math.log(2) / math.log(1 / x)


def CA(a, b1, b2, m):
    c1 = 1 - 2 * b2
    assert m >= 4 / c1 - 1e-9, (m, 4 / c1)
    dplus = d(b2)
    sig = d(a) + dplus
    assert sig < 1
    C2 = 3 / (2 * c1 * b1 ** m)
    C3 = 3 / (2 * c1)
    l1, l2 = math.log(1 / b1), math.log(1 / b2)
    C4 = (l1 / l2) * (1 + (math.log(2) + l2 + math.log(C3)) / (m * l1))
    phi1 = 6 * (b2 - b1) / ((1 - 2 * a) * c1 * b1 ** m)
    phi2 = C2 ** dplus * C4 / (c1 * (1 - 2 * a) * (1 - a ** (1 - sig)))
    return dict(c1=c1, sigma_plus=sig, C2=C2, C4=C4, Phi1=phi1, Phi2=phi2, C=phi1 + phi2)


def C4only(b1, b2, m):
    c1 = 1 - 2 * b2
    C3 = 3 / (2 * c1)
    l1, l2 = math.log(1 / b1), math.log(1 / b2)
    return (l1 / l2) * (1 + (math.log(2) + l2 + math.log(C3)) / (m * l1))


def lemma55_bruteforce(b1, b2, m, Lmax=400.0, step=0.01):
    """max over Lambda of sum_{k: N=m+k in [N0,N1]} 1/(m+k), using the two necessary conditions."""
    c1 = 1 - 2 * b2
    C3 = 3 / (2 * c1)
    best = 0.0
    L = 0.0
    while L <= Lmax + 1e-12:
        A = math.exp(-L)
        tot = 0.0
        k = 0
        while True:
            N = m + k
            if b2 ** N < A / 2:
                break
            if b1 ** N <= C3 * A:
                tot += 1.0 / N
            k += 1
        best = max(best, tot)
        L += step
    return best


if __name__ == "__main__":
    r = CA(0.1, 0.1, 0.2, 7)
    print("Theorem 5.1 constant for a=0.1, I=[0.1,0.2], m=7:")
    for k, v in r.items():
        print(f"  {k} = {v:.6g}")
    print("C_4 values and brute-force maxima of the Lemma 5.5 sum (Lambda in [0,400], step 0.01):")
    for (b1, b2, m) in [(0.1, 0.2, 7), (0.3, 0.4, 21), (0.45, 0.49, 200), (0.001, 0.25, 8)]:
        print(f"  I=[{b1},{b2}] m={m}: C4={C4only(b1, b2, m):.4f}  max sum={lemma55_bruteforce(b1, b2, m):.4f}")
    for (a, b) in [(0.1, 0.13), (0.2, 0.3)]:
        CR = 1 / (2 * (1 - 2 * a) * (1 - 2 * b)) + 3 / (1 - 2 * b)
        print(f"  C_R(a={a},b={b}) = {CR:.4f}")
    a = 0.2
    bstar = 2 ** (-1 / (1 - d(a)))
    print(f"b*(0.2) = {bstar:.6f}, d_a+d_b* = {d(a)+d(bstar):.12f}")
    for (a, b) in [(0.05, 0.07), (0.1, 0.13), (0.1, 0.2), (0.15, 0.2), (0.15, 0.27), (0.01, 0.1001), (0.01, 0.1), (1/9, 1/3)]:
        print(f"  ({a:.4g},{b:.4g}): theta={math.log(b)/math.log(a):.5f}  s={d(a)+d(b):.4f}")
