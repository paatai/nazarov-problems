# Direct test of the statements of Theorem 1 and Theorem 3(a) on random admissible triples.  Evidence only.
#
# u = - sum m_i G(z,w_i) on D, G = Green function of D, w_i in D, m_i > 0, with  sum m_i P_{w_i} <= 1  on T
# (P = Poisson kernel, normalised by its mean 1).  Then u = U_mu with
#   mu = sum m_i (point mass at w_i) + (1 - sum m_i P_{w_i}) dtheta/(2 pi),    mu >= 0,  mu(C) = 1,  M = 0,
# so (u, {u <= -delta}, delta) is an admissible triple for every delta > 0.
# For large delta the sets {u <= -delta} and {u <= -c delta} are unions of N tiny, almost exact discs around the
# w_i, and their capacities come from an N x N linear system.  Only such well separated cases are counted.
# Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_theorem1.py
import numpy as np


def green(z, w):
    return np.log(np.abs((1 - np.conj(w) * z) / (z - w)))


def log_radii(w, m, t):
    """log radii of the (almost) discs that form {u <= -t}."""
    N = len(w)
    lr = np.empty(N)
    for i in range(N):
        others = sum(m[j] * green(w[i], w[j]) for j in range(N) if j != i)
        lr[i] = (-t + others) / m[i] + np.log(1 - abs(w[i]) ** 2)
    return lr


def robin(w, lr):
    """log(1/capacity) of the union of the discs D(w_i, exp(lr_i)), well separated."""
    N = len(w)
    A = np.empty((N, N))
    for i in range(N):
        for j in range(N):
            A[i, j] = -lr[i] if i == j else -np.log(abs(w[i] - w[j]))
    x = np.linalg.solve(A, np.ones(N))
    if (x <= 0).any():
        return None
    return 1.0 / x.sum()


def log_Rstar(delta, Lam):
    lo, hi = -Lam, 0.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        v = Lam + mid
        if v <= 0 or mid + np.log(v) < np.log(delta):
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def separated(w, lr):
    N = len(w)
    for i in range(N):
        gap = 1 - abs(w[i])
        for j in range(N):
            if j != i:
                gap = min(gap, abs(w[i] - w[j]))
        if lr[i] > np.log(0.05 * gap):
            return False
    return True


def random_configuration(rng, theta):
    N = int(rng.integers(1, 25))
    kind = rng.integers(0, 3)
    if kind == 0:                                   # equally spaced on an arc, common distance to T
        arc = 10 ** rng.uniform(-4, 0) * 2 * np.pi
        ang = arc * (np.arange(N) + 0.5) / N
        dist = np.full(N, 10 ** rng.uniform(-8, -0.3))
    elif kind == 1:                                 # random angles, random distances
        ang = 2 * np.pi * rng.uniform(size=N) * 10 ** rng.uniform(-4, 0)
        dist = 10 ** rng.uniform(-8, -0.3, size=N)
    else:                                           # several scales
        ang = 2 * np.pi * 10 ** rng.uniform(-6, 0, size=N)
        dist = ang / (2 * np.pi) * 10 ** rng.uniform(-3, -0.3, size=N)
    w = (1 - dist) * np.exp(1j * ang)
    m = dist * 10 ** rng.uniform(-1, 1, size=N)
    # scale the masses so that the maximum of sum m_i P_{w_i} on T is 1 (checked on a fine adapted grid)
    grid = [theta]
    for a, d in zip(ang, dist):
        grid.append(a + d * np.linspace(-5, 5, 41))
    th = np.concatenate(grid)
    zeta = np.exp(1j * th)
    dens = np.zeros(th.shape)
    for wi, mi in zip(w, m):
        dens += mi * (1 - abs(wi) ** 2) / np.abs(zeta - wi) ** 2
    return w, m / (dens.max() * 1.0000001)


def main():
    rng = np.random.default_rng(3)
    theta = np.linspace(0, 2 * np.pi, 2000)
    need1, need3, count = -1e9, -1e9, 0
    best = None
    while count < 6000:
        w, m = random_configuration(rng, theta)
        if len(w) > 1 and np.min(np.abs(w[:, None] - w[None, :]) + np.eye(len(w))) < 1e-12:
            continue
        delta = 10 ** rng.uniform(-4, 2)
        c = rng.uniform(0.01, 0.99)
        lE, lA = log_radii(w, m, delta), log_radii(w, m, c * delta)
        if not separated(w, lA):
            continue
        Lam, LamA = robin(w, lE), robin(w, lA)
        if Lam is None or LamA is None:
            continue
        Rmax = min(0.5, (1 - c) * delta)
        y = np.linspace(np.log(Rmax) - 60, np.log(Rmax), 6001)      # y = log R
        rhs = c * Lam - (1 - c) * y + np.exp(y) / delta * (Lam + y)
        n1 = LamA - rhs.min()
        if n1 > need1:
            need1, best = n1, (len(w), c, delta, Lam)
        if delta <= Lam:
            n3 = LamA - (c * Lam - (1 - c) * log_Rstar(delta, Lam))
            need3 = max(need3, n3)
        count += 1
    print("admissible triples tested:", count)
    print("largest value of log(1/cap A) - min_R[bound without C_0]: %.4f  (proved: <= log 60 = %.4f)" % (need1, np.log(60)))
    print("  attained for (N, c, delta, Lambda) =", best)
    print("largest value of log((cap E)^c R_*^(1-c) / cap A), delta <= Lambda: %.4f  (Theorem 3(a): bounded above)" % need3)


if __name__ == "__main__":
    main()
