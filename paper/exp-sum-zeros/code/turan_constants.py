"""Constants of Theorem 3.3 / Corollary 3.4:  N <= g(K) (n-1) + C_K r  for every K > 1, where
    g(K) = log(2e(K+1)) / log((K^2+1)/(2K)),   C_K = (K+1) / log((K^2+1)/(2K)).
Interval arithmetic (mpmath.iv).  K = 6 recovers Nazarov's 4(n-1) + 7 lambda r; K = 25 gives 2(n-1) + 10.3 r,
to be compared with Voorhoeve's 2(n-1) + (4/pi) r.  Also checks g(K) - 1 < 2.8 / log(K/2) on a grid of K
(the paper proves this inequality analytically for all K > 2).
"""
from mpmath import iv, mp, mpf

iv.dps = 30
mp.dps = 30


def g(K):
    K = iv.mpf(K)
    return iv.log(2 * iv.e * (K + 1)) / iv.log((K ** 2 + 1) / (2 * K))


def C(K):
    K = iv.mpf(K)
    return (K + 1) / iv.log((K ** 2 + 1) / (2 * K))


def show(x):
    return "[%s, %s]" % (mp.nstr(mpf(x.a), 8), mp.nstr(mpf(x.b), 8))


if __name__ == "__main__":
    print(__doc__)
    print("K = 6 : g = %s (<= 4: %s), C = %s (<= 7: %s)" % (show(g(6)), g(6).b <= 4, show(C(6)), C(6).b <= 7))
    print("K = 25: g = %s (<= 2: %s), C = %s (<= 10.3: %s)" % (show(g(25)), g(25).b <= 2, show(C(25)), C(25).b <= mpf("10.3")))
    print("Voorhoeve's coefficient of r: 4/pi = %s" % show(4 / iv.pi))
    ok = True
    for j in range(1, 4001):
        K = 2 + mpf(j) / 10
        lhs = g(K) - 1
        rhs = iv.mpf("2.8") / iv.log(iv.mpf(K) / 2)
        ok = ok and (lhs.b < rhs.a)
    print("g(K) - 1 < 2.8/log(K/2) for K = 2.1, 2.2, ..., 402: %s" % ok)
    for eps in ("1", "0.5", "0.25"):
        e = mpf(eps)
        K = 2 * mp.exp(mpf("2.8") / e)
        print("eps = %-4s: K_eps = 2 e^(2.8/eps) = %s, g(K_eps) <= %s, C(eps) <= C_K = %s"
              % (eps, mp.nstr(K, 6), mp.nstr(mpf(g(K).b), 6), mp.nstr(mpf(C(K).b), 6)))
