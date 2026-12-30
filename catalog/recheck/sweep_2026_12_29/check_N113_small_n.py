# Curated by Paata Ivanisvili
# Test of the scalar conditions in S. Shao, arXiv:2612.41857v1, Lemma 5.2, (5.7),
# with the first choice in (5.4) and A_0 = A_min(n) from (2.8), for 3 <= n <= 22.
# With Lemma 5.2 they exclude nonellipsoidal solutions in these dimensions
# (Proposition 4.1(i)); nothing from the supplement of the paper is used.
# 60 digits; all margins are larger than 1e-4, so rounding plays no role.
from mpmath import mp, mpf, pi, gamma, sqrt, log, exp, e

mp.dps = 60


def kappa(n):
    return pi ** (mpf(n) / 2) / gamma(mpf(n) / 2 + 1)


def conditions(n):
    M = n * kappa(n) / (2 * kappa(n - 1))
    R = sqrt(3) / 2 * M * (n + 1) / (n * sqrt(mpf(n + 2)))              # (5.1)
    u = M * sqrt(mpf(2) / (n + 1))
    B = (u ** n * (u * u - 1) - 2 * (u - 1)) / (u ** n - 1 - n * (u - 1))  # (5.2)
    zeta = 1 / (n * (n * B / 2 - 1))                                    # (5.4), first choice
    cm = mpf(1) / ((n + 1) * (n + 3))
    cp = 3 * cm / (n + 5)
    A0 = exp(n * (log(2 * pi * e) / 2 - mpf("0.18934"))) / (mpf(n + 2) ** (mpf(n) / 2) * kappa(n))  # (2.8)

    def F(t):
        s = sum((n + 1 - i) * t ** i for i in range(n + 1))
        return (cm * t ** (n + 2) / (t + 1) + cp * ((t + 1) * s + n + 2 + 1 / (t + 1))) / 4

    return (
        1 - (n + 2) * zeta,                       # must be > 0
        -zeta * A0 * log(A0) / (1 - A0) - cp,     # must be > 0
        A0 - F(R * A0 ** zeta),                   # must be > 0
        n * B - 2,                                # used for (5.3), must be > 0
    )


if __name__ == "__main__":
    ok = True
    for n in range(3, 26):
        c = conditions(n)
        good = all(x > 0 for x in c)
        print(n, good, " ".join(mp.nstr(x, 6) for x in c))
        if n <= 22:
            ok = ok and good
    print("all conditions hold for 3 <= n <= 22:", ok)
