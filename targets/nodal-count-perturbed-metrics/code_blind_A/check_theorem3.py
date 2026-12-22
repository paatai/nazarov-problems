"""Curated by Paata Ivanisvili

Numerical check of Section 3 of the blind reconstruction A (not part of any proof).
E = -alpha z1^2 + beta z3^2 - p (1-z1^2)^2 on the sphere, separatrix level E = -p.  For random x the two points of
C_x on the separatrix arcs (z1 > 0) are found numerically and |dE/ds| along C_x is compared with the closed formula
    A_sigma = 2 beta kappa |x2| (1 + p w^2/(beta x2^2) ((1-x1^2) + sigma x1 x3/kappa)),  w = z1^2, beta kappa^2 = alpha - 2p + p w,
and the logarithm of A_+/A_- with p D_1(x).
"""
import math
import random


def branch(x, al, be, p, sg):
    """w = z1^2 on the arc z3 = sg kappa z1: fixed point of w Den(w) = x2^2"""
    x1, x2, x3 = x
    w = 0.5
    for _ in range(500):
        k = math.sqrt((al - 2 * p + p * w) / be)
        w = x2 * x2 / ((1 - x3 * x3) + k * k * (1 - x1 * x1) + 2 * sg * k * x1 * x3)
    k = math.sqrt((al - 2 * p + p * w) / be)
    z1 = math.sqrt(w)
    return (z1, -(x1 + sg * k * x3) * z1 / x2, sg * k * z1), w, k


def E(z, al, be, p):
    return -al * z[0] ** 2 + be * z[2] ** 2 - p * (1 - z[0] ** 2) ** 2


def dEds(x, z, al, be, p):
    t = (x[1] * z[2] - x[2] * z[1], x[2] * z[0] - x[0] * z[2], x[0] * z[1] - x[1] * z[0])
    h = 1e-5
    f = lambda s: E([z[i] * math.cos(s) + t[i] * math.sin(s) for i in range(3)], al, be, p)
    return (f(h) - f(-h)) / (2 * h)


def D1(x, al, be):
    x1, x2, x3 = x
    k = math.sqrt(al / be)
    w = {sg: x2 * x2 / ((1 - x3 * x3) + k * k * (1 - x1 * x1) + 2 * sg * k * x1 * x3) for sg in (1, -1)}
    return (w[1] - w[-1]) / (2 * al) + (w[1] ** 2 * ((1 - x1 * x1) + x1 * x3 / k)
                                        - w[-1] ** 2 * ((1 - x1 * x1) - x1 * x3 / k)) / (be * x2 * x2)


def rnd(rng):
    v = [rng.gauss(0, 1) for _ in range(3)]
    n = math.sqrt(sum(a * a for a in v))
    return [a / n for a in v]


if __name__ == "__main__":
    rng = random.Random(1)
    e1 = e2 = e3 = e4 = 0.0
    for _ in range(4000):
        al, be = rng.uniform(0.5, 2), rng.uniform(0.5, 2)
        p = rng.uniform(-0.05, 0.05)
        x = rnd(rng)
        if abs(x[1]) < 0.1:
            continue
        A = {}
        for sg in (1, -1):
            z, w, k = branch(x, al, be, p, sg)
            e1 = max(e1, abs(sum(a * b for a, b in zip(x, z))), abs(sum(a * a for a in z) - 1), abs(E(z, al, be, p) + p))
            A[sg] = 2 * be * k * abs(x[1]) * (1 + p * w * w / (be * x[1] ** 2) * ((1 - x[0] ** 2) + sg * x[0] * x[2] / k))
            e2 = max(e2, abs(A[sg] - abs(dEds(x, z, al, be, p))))
        e3 = max(e3, abs(math.log(A[1] / A[-1]) - p * D1(x, al, be)) / p ** 2)
        for sg in (1, -1):
            z, w, k = branch(x, al, be, 0.0, sg)
            e4 = max(e4, abs(abs(dEds(x, z, al, be, 0.0)) - 2 * math.sqrt(al * be) * abs(x[1])))
    print(f"points on the separatrix and on C_x: error {e1:.1e};  formula for |dE/ds|: error {e2:.1e}")
    print(f"p = 0: | |dE/ds| - 2 sqrt(alpha beta)|x2| | <= {e4:.1e} (equal amplitudes)")
    print(f"|log(A_+/A_-) - p D_1| / p^2 <= {e3:.2f}")
    for eta in (0.1, 0.03, 0.01, 0.003, 0.001):
        n = bad = 0
        r2 = random.Random(7)
        for _ in range(40000):
            x = rnd(r2)
            n += 1
            if abs(x[1]) < eta or abs(D1(x, 1.0, 1.0)) < eta:
                bad += 1
        print(f"alpha = beta = 1: fraction of the sphere with |x2| < {eta} or |D_1| < {eta}: {bad / n:.4f}")
