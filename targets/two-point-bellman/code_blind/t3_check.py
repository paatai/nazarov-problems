"""Numerical sanity checks for T3 (evidence only).

Relaxed pairs (f, G): E[G_j | F_j] = Delta_j f (1 <= j <= n), E G_0 = y, |G|^2 = sum_{j>=0} G_j^2.
 (c) leastness direction: for a two-point supersolution M (source: M(x,y) = Re (x+iy)^{3/2}),
     E M(f,|G|) <= M(E f, E G_0) for every relaxed pair.  Control: M2(x,y) = x^2 - y^2/2 violates (29)
     (2M2(x,y) - RHS = b^2 - a^2), so violations should be found.
 (b) concatenation: the pair built in the proof of (29) for bold-M is admissible and has the averaged value.
Coordinate j (1-based) = bit j-1 of the index; F_j = sigma(bits 0..j-1).
"""
import numpy as np

rng = np.random.default_rng(2026)


def cond_exp(h, n, j):
    """E[h | F_j] as a vector of length 2^n (average over the high n-j bits)."""
    H = h.reshape(2 ** (n - j), 2 ** j)
    return np.tile(H.mean(axis=0), 2 ** (n - j))


def random_pair(n, y, noise):
    f = rng.standard_normal(2 ** n) * rng.choice([0.2, 1.0, 3.0])
    fs = [cond_exp(f, n, j) for j in range(n + 1)]
    G = []
    eta = rng.standard_normal(2 ** n) * noise
    G.append(y + eta - eta.mean())
    for j in range(1, n + 1):
        eta = rng.standard_normal(2 ** n) * noise
        G.append(fs[j] - fs[j - 1] + eta - cond_exp(eta, n, j))
    return f, np.array(G)


def admissible(f, G, n, tol=1e-10):
    fs = [cond_exp(f, n, j) for j in range(n + 1)]
    return all(np.max(np.abs(cond_exp(G[j], n, j) - (fs[j] - fs[j - 1]))) < tol for j in range(1, n + 1))


def M32(x, y):
    return np.real(np.power(x + 1j * y, 1.5))


def M2(x, y):
    return x ** 2 - 0.5 * y ** 2


if __name__ == "__main__":
    worst32, viol32, viol2, trials = -np.inf, 0, 0, 0
    for _ in range(20000):
        n = int(rng.integers(1, 7))
        y = float(rng.choice([0.0, 0.1, 1.0, 5.0])) * rng.random()
        noise = float(rng.choice([0.0, 0.05, 0.5, 2.0]))
        f, G = random_pair(n, y, noise)
        assert admissible(f, G, n)
        g = np.sqrt((G ** 2).sum(axis=0))
        x, yy = f.mean(), G[0].mean()
        d32 = np.mean(M32(f, g)) - M32(x, yy)
        worst32 = max(worst32, d32 / (1 + abs(M32(x, yy))))
        viol32 += d32 > 1e-9
        viol2 += np.mean(M2(f, g)) - M2(x, yy) > 1e-9
        trials += 1
    print(f"(c) {trials} random relaxed pairs (n<=6):")
    print(f"    M = Re(x+iy)^(3/2): violations = {viol32}, max relative excess = {worst32:.3e}")
    print(f"    control M2 = x^2 - y^2/2 (not a supersolution): violations = {viol2}")

    ok, maxerr = 0, 0.0
    O = lambda x, y: 1.25 * np.maximum(x, 0) ** 2 - y ** 2
    for _ in range(2000):
        n = int(rng.integers(1, 5))
        x, a, b = rng.standard_normal(3) * 2
        y = abs(rng.standard_normal()) * 2
        if rng.random() < 0.1:
            a, b = 0.0, -y  # degenerate branch y_- = 0 ... handled below
        ys = {+1: np.hypot(a, y + b), -1: np.hypot(a, y - b)}
        parts = {}
        for e in (+1, -1):
            fe, Ge = random_pair(n, ys[e], 0.7)
            fe = fe - fe.mean() + (x + e * a)
            fs = [cond_exp(fe, n, j) for j in range(n + 1)]
            for j in range(1, n + 1):
                Ge[j] = Ge[j] - cond_exp(Ge[j], n, j) + (fs[j] - fs[j - 1])
            Ge[0] = Ge[0] - Ge[0].mean() + ys[e]
            parts[e] = (fe, Ge)
        N = 2 ** n
        f = np.zeros(2 * N)
        G = np.zeros((n + 2, 2 * N))
        for e, bit in ((+1, 0), (-1, 1)):
            idx = 2 * np.arange(N) + bit      # new first coordinate = lowest bit
            fe, Ge = parts[e]
            f[idx] = fe
            if ys[e] > 0:
                th = Ge[0] / ys[e]
                G[0, idx] = th * (y + e * b)
                G[1, idx] = th * e * a
            else:
                G[0, idx] = Ge[0]
                G[1, idx] = 0.0
            G[2:, idx] = Ge[1:]
        good = admissible(f, G, n + 1) and abs(f.mean() - x) < 1e-10 and abs(G[0].mean() - y) < 1e-10
        val = np.mean(O(f, np.sqrt((G ** 2).sum(axis=0))))
        target = 0.5 * sum(np.mean(O(parts[e][0], np.sqrt((parts[e][1] ** 2).sum(axis=0)))) for e in (+1, -1))
        maxerr = max(maxerr, abs(val - target))
        ok += good
    print(f"(b) concatenation: admissible & correct means in {ok}/2000 cases; max |value - average| = {maxerr:.2e}")
