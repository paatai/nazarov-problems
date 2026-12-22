"""Theorem 2: build the orthogonal matrix from the numbers M_j alone and check it.

For M_1..M_D >= 0 with A0^2 = mean(M_j^2) the matrix O must be real orthogonal,
must depend only on (M_j), and must satisfy  max_i sum_j |O_ij| M_j <= (4 sqrt2 + 2) A0.
"""
import numpy as np


def haar(m):
    """Haar matrix of order n = 2^m; column 0 is constant, rows are the new functions."""
    n = 2 ** m
    H = np.zeros((n, n))
    H[:, 0] = n ** -0.5
    c = 1
    for s in range(m):
        L = n >> s
        for l in range(2 ** s):
            H[l * L:l * L + L // 2, c] = (2.0 ** s / n) ** 0.5
            H[l * L + L // 2:(l + 1) * L, c] = -(2.0 ** s / n) ** 0.5
            c += 1
    return H


def absorption_matrix(M):
    M = np.asarray(M, float)
    D = len(M)
    A0 = np.sqrt(np.mean(M ** 2))
    O = np.eye(D)
    bad = [j for j in range(D) if M[j] > 2 * A0]
    good = [j for j in range(D) if M[j] <= 2 * A0]
    pos = 0
    for j in bad:
        x = M[j] ** 2 / (4 * A0 ** 2)          # x > 1; the half-open interval [x/2, x) contains 2^m, m >= 0
        m = int(np.ceil(np.log2(x))) - 1
        while 2 ** m >= x:
            m -= 1
        while 2 ** m < x / 2:
            m += 1
        assert m >= 0 and x / 2 <= 2 ** m < x
        n = 2 ** m
        idx = [j] + good[pos:pos + n - 1]
        pos += n - 1
        assert len(idx) == n, "not enough good functions"
        O[np.ix_(idx, idx)] = haar(m)
    return O, A0


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    worst = 0.0
    cases = 0
    for D in (1, 2, 3, 5, 8, 17, 64, 100, 257, 700):
        for kind in range(9):
            for rep in range(6):
                if kind == 0:
                    M = np.ones(D)
                elif kind == 1:                       # one function as bad as possible
                    M = np.full(D, 1e-9); M[rng.integers(D)] = 1.0
                elif kind == 2:
                    M = rng.pareto(1.1, D) + 1e-3
                elif kind == 3:                       # log-type profile (greedy selection)
                    M = 1 / np.sqrt(np.arange(1, D + 1))
                elif kind == 4:
                    M = np.exp(rng.normal(0, 3, D))
                elif kind == 5:                       # many functions slightly above the threshold
                    M = np.full(D, 0.01); M[: max(1, D // 5)] = 1.0
                elif kind == 6:
                    M = np.where(rng.random(D) < 0.1, 5.0, 1.0)
                elif kind == 7:
                    M = np.where(rng.random(D) < 0.02, 30.0, rng.random(D) + 1e-6)
                else:
                    M = np.zeros(D); M[: max(1, D // 7)] = rng.random(max(1, D // 7)) + 0.1
                O, A0 = absorption_matrix(M)
                err = np.abs(O @ O.T - np.eye(D)).max()
                assert err < 1e-12
                r = (np.abs(O) @ M).max() / A0
                worst = max(worst, r)
                cases += 1
                assert r <= 4 * 2 ** 0.5 + 2 + 1e-9
    print("cases", cases, " worst ratio", round(worst, 4), " proved bound", round(4 * 2 ** 0.5 + 2, 4))
