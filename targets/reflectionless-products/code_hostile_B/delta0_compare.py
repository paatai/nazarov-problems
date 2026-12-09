"""Hostile audit B: compare three evaluations of delta0(lam, kap, beta) of Proposition 4.2.
(A) constructor's code_B/selfsimilar.py (mp.nsum for S2 and binomial-series S3);
(B) this audit's selfsimilar_check.py (direct sums + geometric tail);
(C) brute force: separate sums of S2 and S3 with huge cutoffs, exact terms, plus geometric tail with 2-term expansion.
"""
import mpmath as mp
import sys
sys.path.insert(0, "../code_B")
import selfsimilar as A
import selfsimilar_check as B

mp.mp.dps = 30


def S2_S3_direct(lam, kap, b, I_max, M):
    lam, kap, b = mp.mpf(lam), mp.mpf(kap), mp.mpf(b)
    s2 = mp.fsum(lam ** (-i * kap) * ((1 / lam - lam ** (-i)) ** (-b) - (1 - lam ** (-i)) ** (-b)) for i in range(2, I_max))
    s3 = mp.fsum(B.s3_term(lam, kap, b, m) for m in range(1, M + 1))
    q = lam ** (kap - 1 - b)
    tail = b * (1 - 1 / lam) * q ** (M + 1) / (1 - q)
    return s2, s3, tail


def S2_S3_constructor(lam, kap, b):
    lam, kap, b = mp.mpf(lam), mp.mpf(kap), mp.mpf(b)
    s2 = mp.nsum(lambda i: lam ** (-i * kap) * ((1 / lam - lam ** (-i)) ** (-b) - (1 - lam ** (-i)) ** (-b)), [2, mp.inf])

    def term_n(n):
        cn = mp.binomial(-b, n) * (-1) ** n
        q = lam ** (kap - b - n)
        return cn * (1 - lam ** (-n)) * q / (1 - q)
    s3 = mp.nsum(term_n, [1, mp.inf])
    return s2, s3


if __name__ == "__main__":
    for (lam, kap, b) in [("100", "1.41296380640", "0.5"), ("100", "1.41356531523", "0.5"), ("2", "1.27094647737", "0.5"),
                          ("100", "1.24376392246", "0.3")]:
        print(f"lam={lam} kap={kap} beta={b}")
        a = A.delta0(lam, kap, mp.mpf(b))
        bb = B.delta0(lam, kap, mp.mpf(b))
        print(f"   (A) constructor delta0 = {mp.nstr(a, 15)}")
        print(f"   (B) audit       delta0 = {mp.nstr(bb, 15)}")
        s2c, s3c = S2_S3_constructor(lam, kap, b)
        for (I_max, M) in [(200, 200), (400, 400)]:
            s2, s3, tail = S2_S3_direct(lam, kap, b, I_max, M)
            first = (1 + mp.mpf(lam) ** (-mp.mpf(kap))) * (1 - 1 / mp.mpf(lam)) ** (-mp.mpf(b))
            print(f"   (C) I_max={I_max}, M={M}: S2 = {mp.nstr(s2, 15)} (constructor nsum {mp.nstr(s2c, 15)}),"
                  f" S3 = {mp.nstr(s3 + tail, 15)} (constructor {mp.nstr(s3c, 15)}); delta0 = {mp.nstr(first - s2 - s3 - tail, 15)}")
