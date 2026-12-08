"""Cap constants for the blind reconstruction of Theorem 4 (level 2).

theta_1: S(theta_1) = log 2, S(theta) = int_theta^{pi/6} sqrt(1/(4 sin^2 u) - 1) du.
c_0(mu) = (2 mu / pi) int_{arcsin mu}^{theta_1} sqrt(1 - mu^2/sin^2 theta) d theta.
Also: Delta_n of Lemma A*, kappa_h thresholds N_0(eta), and I(eta).
"""
from mpmath import mp, mpf, sqrt, sin, cos, asin, acosh, cot, log, pi, quad, findroot

mp.dps = 30


def sig(u):
    return sqrt(max(mpf(0), 1 / (4 * sin(u) ** 2) - 1))


def S(th):
    # integrable square-root singularity at pi/6: split the interval
    return quad(sig, [th, (th + pi / 6) / 2, pi / 6])


theta1 = findroot(lambda th: S(th) - log(2), mpf("0.097"))
sigma1 = sig(theta1)


def I_int(mu, lo, hi):
    f = lambda th: sqrt(max(mpf(0), 1 - mu ** 2 / sin(th) ** 2))
    return quad(f, [lo, (lo + hi) / 2, hi])


def c0(mu):
    a = asin(mu)
    return 2 * mu / pi * I_int(mu, a, theta1)


def Delta(n, th):
    n = mpf(n)
    return ((1 + 1 / (4 * n)) * log(sqrt(3)) + acosh(cot(th) / sqrt(3)) / (2 * n)
            + n * sqrt(4 * n + 5) / (2 * sqrt(3) * sqrt(n ** 2 - 1) * (2 * n - 1)))


if __name__ == "__main__":
    mu = mpf(1) / 28
    print("theta_1 =", theta1)
    print("sigma_1 =", sigma1)
    print("S(theta_1) - log2 =", S(theta1) - log(2))
    print("arcsin(1/28) =", asin(mu))
    I0 = I_int(mu, asin(mu), theta1)
    print("I(0) =", I0, " I(0)/(14 pi) =", I0 / (14 * pi))
    for k in [12, 20, 24, 28, 36]:
        print("c0(1/%d) =" % k, c0(mpf(1) / k))
    # sup over mu (golden search on a grid)
    best = max((c0(mpf(j) / 10000), j) for j in range(300, 500, 2))
    print("max c0 on grid mu=j/1e4:", best)
    print("1/4 + c0(1/28) =", mpf(1) / 4 + c0(mu))
    # Delta_n
    for n in [1008, 2268, 6188]:
        print("Delta_%d =" % n, Delta(n, asin(mu)))
    # kappa_h <= 1/2 thresholds
    for eta in ["0.01", "0.005", "0.002", "0.001"]:
        eta = mpf(eta)
        th2 = asin(mu) + eta / 2
        q2 = 1 - mu ** 2 / sin(th2) ** 2
        nmin = 28 / q2 ** mpf(1.5)
        n0 = 28 * int(mp.ceil(nmin / 28))
        tha = asin(mu) + eta
        q = 1 - mu ** 2 / sin(tha) ** 2
        Ieta = I_int(mu, tha, theta1)
        print("eta=%s q2=%.6f q=%.6f n_min(kappa_h<=1/2)=%.1f -> first n in 28N: %d ; I(eta)=%.8f"
              % (eta, q2, q, nmin, n0, Ieta))
