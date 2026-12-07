"""Constants of Theorem 5.6 (radius 0.3358) and of the second part of Theorem 7.1 (constant 0.0904).

B(s) = (10/3) s^2 sqrt(1 + e^{16 s^2}) bounds |E e^{iT} - 1| (Proposition 5.7); the factor 10/3 comes from
(1/2) sqrt(kappa^2 + 32 kappa) <= (1/2) sqrt(16/9 + 128/3) = 10/3 for kappa <= 4/3.
Interval arithmetic (mpmath.iv).
"""
from mpmath import iv, mp, mpf

iv.dps = 30
mp.dps = 30


def B(s):
    s = iv.mpf(s)
    return iv.mpf(10) / 3 * s ** 2 * iv.sqrt(1 + iv.exp(16 * s ** 2))


def show(x):
    return "[%s, %s]" % (mp.nstr(mpf(x.a), 10), mp.nstr(mpf(x.b), 10))


if __name__ == "__main__":
    print(__doc__)
    k = iv.mpf(4) / 3
    print("sqrt(kappa^2 + 32 kappa) at kappa = 4/3: %s (= 20/3)" % show(iv.sqrt(k ** 2 + 32 * k)))
    for s in ("0.1", "0.26", "0.3358", "0.33582", "0.33583"):
        print("B(%s) = %s" % (s, show(B(s))))
    print("B(0.3358) < 1: %s;  B(0.33583) > 1: %s" % (B("0.3358").b < 1, B("0.33583").a > 1))
    const = iv.mpf("0.04") - iv.log(1 - B("0.1"))
    print("cluster constant 4*(0.1)^2 - log(1 - B(0.1)) = %s <= 0.0904: %s" % (show(const), const.b <= mpf("0.0904")))
