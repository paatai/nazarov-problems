"""Curated by Paata Ivanisvili

Paper audit 1: independent sanity checks (floating point; the audit does not depend on them).

A  Proposition 3.1: sum_j E_nu y_j^2 <= 2H, and the number of eigenvalues of int_E |g|^2 below mu(E)/2 against 64 log(2/mu(E)).
B  Lemma 4.2: for t outside the exceptional set, the smallest value of sum_z |q(e(zt))|^2 / Theta^2 over unit vectors c; -log / n.
C  Proposition 4.3: the two identities behind the averaged choice, by brute force over all Y, Z.
D  Lemma 4.5(a): dist(e_m, span) against e^{2 pi n} Theta.
E  Section 7: (7.2)-(7.4), the count 2G in Step 3, and the number of bad directions for Hadamard gaps on structured sets E.
F  last part of Theorem 3: the polynomial with a zero of order N-1.

Usage: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 checks.py [A B C D E F]
"""
import sys
from itertools import combinations, product
from math import log, pi, factorial
import numpy as np

rng = np.random.default_rng(20261221)


def e(x):
    return np.exp(2j * pi * x)


def test_A():
    print("A: Proposition 3.1 (k signs, grid of M points in theta)")
    worst, worst_dim = 0, 0
    for trial in range(300):
        k = int(rng.integers(3, 9))
        M = int(rng.choice([16, 32, 64]))
        S = np.array(list(product([1, -1], repeat=k)))  # 2^k x k
        th = np.arange(M) / M
        freq = rng.permutation(np.arange(-M // 2 + 1, M // 2))[:k]
        # sets of several kinds: random, sublevel sets of a random f, cylinders times arcs
        kind = trial % 3
        if kind == 0:
            W = rng.random((2 ** k, M)) < rng.choice([0.5, 0.1, 0.02])
        elif kind == 1:
            a = rng.normal(size=k) + 1j * rng.normal(size=k)
            F = np.abs((S * a) @ e(np.outer(freq, th)))
            W = F < np.quantile(F, rng.choice([0.3, 0.05, 0.01]))
        else:
            j = int(rng.integers(1, k + 1))
            W = (S[:, :j] == 1).all(1)[:, None] & (np.arange(M) < max(1, M // int(rng.choice([1, 2, 8]))))[None, :]
        if W.sum() == 0:
            continue
        mu = W.mean()
        H = log(1 / mu)
        rho = W / mu
        tot = 0
        # conditional expectations: axes are the k signs, then theta
        R = rho.reshape((2,) * k + (M,))
        for j in range(k):
            num = R.mean(axis=tuple(range(j + 1, k)))  # function of xi_1..xi_{j+1}, theta
            plus, minus = np.take(num, 0, axis=j), np.take(num, 1, axis=j)
            den = plus + minus
            y = np.where(den > 0, (plus - minus) / np.where(den > 0, den, 1), 0)
            tot += np.mean(den / 2 * y ** 2)
        if H > 0:
            worst = max(worst, tot / (2 * H))
        Phi = (S[:, None, :] * e(np.outer(th, freq))[None, :, :]).reshape(-1, k)
        G = (Phi.conj().T * W.reshape(-1)) @ Phi / W.size
        bad = np.sum(np.linalg.eigvalsh(G) < mu / 2 - 1e-12)
        worst_dim = max(worst_dim, bad / log(2 / mu))
    print("   max of sum E_nu y^2 / (2H): %.3f (must be <= 1);  max of #bad / log(2/mu): %.3f (claimed <= 64)" % (worst, worst_dim))


def log_cdf_W(t, d, tau):
    v = np.minimum(1, tau * np.abs(d))
    s = np.abs(1 - e(t * d))
    with np.errstate(divide="ignore"):
        return np.maximum(0, np.log(v) - np.log(s))


def test_B():
    print("B: Lemma 4.2, worst case over unit vectors c")
    ell = np.maximum(0, -np.log(2 * np.abs(np.sin(pi * (np.arange(200000) + 0.5) / 200000)))).mean()
    C0 = 4 * ell
    print("   C_0 = 4 int log+ 1/(2|sin pi u|) = %.4f" % C0)
    mres = 0
    for trial in range(400):
        n = int(rng.integers(1, 9))
        tau = 10.0 ** rng.uniform(-3, 0)
        span = int(10 ** rng.uniform(np.log10(2 * n + 3), 4.5))
        kind = trial % 3
        if kind == 0:
            Z = np.sort(rng.choice(np.arange(-span, span + 1), 2 * n + 2, replace=False))
        elif kind == 1:
            Z = np.arange(2 * n + 2)
        else:
            Z = np.unique(np.concatenate([np.arange(n + 1), int(1 / tau) * np.arange(1, n + 2) + rng.integers(0, 2)]))[: 2 * n + 2]
            if len(Z) < 2 * n + 2:
                continue
        D = Z[:, None] - Z[None, :]
        V = np.minimum(1, tau * np.abs(D)).astype(float)
        np.fill_diagonal(V, 1)
        Th = V.prod(1)
        ts = tau / 2 + tau / 2 * (np.arange(160) + 0.5) / 160
        good, vals = 0, []
        for t in ts:
            W = log_cdf_W(t, np.where(D == 0, 1, D), tau)
            np.fill_diagonal(W, 0)
            badpts = (W.sum(1) > 4 * C0 * (2 * n + 1)).sum()
            if badpts <= n + 1:
                good += 1
                A = e(np.outer(Z * t, np.arange(n + 1))) / Th[:, None]
                vals.append(np.linalg.svd(A, compute_uv=False)[-1] ** 2)
        assert good >= 80, (good, n, tau)  # the exceptional set has relative measure at most 1/2
        mres = max(mres, -np.log(min(vals)) / n)
    print("   exceptional set never above half of (tau/2,tau); max of -log(min sum |q|^2/Theta^2)/n = %.3f (<= C_2 needed: %.1f)" % (mres, (np.log(8) + np.log(4) + np.log(2) + 24 * C0)))


def test_C():
    print("C: Proposition 4.3, identities by brute force")
    err = 0
    for _ in range(40):
        n = 1
        N = 7
        ms = rng.choice(np.arange(-20, 21), N, replace=False)
        a2 = rng.random(N)
        tau = rng.uniform(0.02, 0.4)
        v2 = np.minimum(1, tau * np.abs(ms[:, None] - ms[None, :])) ** 2
        def w(Y):
            p = np.prod(a2[list(Y)])
            for i, j in combinations(Y, 2):
                p *= v2[i, j]
            return p
        def F(Y):
            return sum(a2[m] * np.prod(v2[m, list(Y)]) for m in range(N) if m not in Y)
        r = 2 * n + 1
        DY = {Y: w(Y) for Y in combinations(range(N), r)}
        DZ = sum(w(Z) for Z in combinations(range(N), r + 1))
        lhs, rhs = (r + 1) * DZ, sum(DY[Y] * F(Y) for Y in DY)
        err = max(err, abs(lhs - rhs) / rhs)
        # the choice: some Y has F(Y) <= (2n+2) D_{2n+2} / D_{2n+1}
        assert min(F(Y) for Y in DY) <= lhs / sum(DY.values()) * (1 + 1e-12)
    print("   max relative error of (2n+2) D_{2n+2} = sum w(Y) F(Y): %.1e" % err)


def test_D():
    print("D: Lemma 4.5(a), ratio dist / (e^{2 pi n} Theta)")
    import mpmath as mp
    mp.mp.dps = 60
    worst = -1e9
    for _ in range(120):
        n = int(rng.integers(1, 5))
        L = int(rng.integers(1, 2 * n + 2))
        delta = float(rng.choice([1.0, 0.5, 0.1, 0.02]))
        tau = delta / n
        R = max(3 * L + 3, int(3 / tau))
        lam = rng.choice(np.arange(-R, R + 1), L, replace=False)
        m = int(rng.integers(-R, R + 1))
        if m in lam:
            continue
        def ip(p, q):  # <e_p, e_q> in H_delta
            d = int(p - q)
            return mp.mpf(1) if d == 0 else (mp.expjpi(2 * d * mp.mpf(delta)) - 1) / (2j * mp.pi * d * mp.mpf(delta))
        G = mp.matrix(L, L)
        b = mp.matrix(L, 1)
        for i in range(L):
            b[i] = ip(m, lam[i])
            for j in range(L):
                G[i, j] = ip(lam[j], lam[i])
        x = mp.lu_solve(G, b)
        d2 = 1 - mp.re(sum(mp.conj(b[i]) * x[i] for i in range(L)))
        th = mp.mpf(1)
        for l in lam:
            th *= min(mp.mpf(1), mp.mpf(tau) * abs(int(m - l)))
        worst = max(worst, float(mp.log(mp.sqrt(max(d2, mp.mpf(10) ** -50))) - mp.log(th) - 2 * mp.pi * n))
    print("   max of log(dist) - log(Theta) - 2 pi n = %.3f (must be <= 0)" % worst)


def test_E():
    print("E: Section 7")
    ok = True
    for _ in range(2000):
        m, l = int(rng.integers(1, 5000)), int(rng.integers(0, 14))
        h = 2.0 ** -l
        i = int(rng.integers(0, 2 ** l))
        avg = (e(m * (i + 1) * h) - e(m * i * h)) / (2j * pi * m * h)
        ok &= abs(avg) <= 2 ** l / (pi * m) + 1e-12
        x = (i + rng.random()) * h
        ok &= abs(e(m * x) - avg) <= 2 * pi * m * h + 1e-12
    print("   (7.2) on random data:", ok)
    mx = 0
    for G in (1, 2, 3):
        for B in (4 * G, 4 * G + 3, 9 * G):
            for m in range(2 ** G, 5000, 7):
                cnt = 0
                for o in range(1, B + 1):
                    lj = o + B * np.arange(0, 40)
                    cnt += bool(np.any((2.0 ** (lj - G) <= m) & (m < 2.0 ** (lj + G))))
                mx = max(mx, cnt / (2 * G))
    print("   Step 3: number of offsets for which m is a boundary frequency / 2G: max %.3f (<= 1)" % mx)
    for q in (1.3, 2.0, 3.0):
        fr = [1]
        while fr[-1] < 2 ** 13:
            fr.append(max(fr[-1] + 1, int(np.ceil(fr[-1] * q))))
        fr = np.array(fr[:-1] + [-x for x in fr[:-1]])
        M = 2 ** 16
        th = (np.arange(M) + 0.5) / M
        rows = []
        for depth in range(1, 11):
            best = 0
            for kind in range(4):
                if kind == 0:
                    W = th < 2.0 ** -depth
                elif kind == 1:  # binary digits prescribed at every second place
                    W = np.ones(M, bool)
                    for s in range(depth):
                        W &= (np.floor(th * 2 ** (2 * s + 1 if 2 * s + 1 <= 15 else 15)) % 2 == 0)
                elif kind == 2:  # sublevel set of a random lacunary sum
                    a = rng.normal(size=len(fr)) + 1j * rng.normal(size=len(fr))
                    F = np.abs(e(np.outer(th, fr)) @ a)
                    W = F <= np.quantile(F, 2.0 ** -depth)
                else:  # where many cosines are large
                    F = np.cos(2 * pi * np.outer(th, np.abs(fr[: len(fr) // 2]))).sum(1)
                    W = F >= np.quantile(F, 1 - 2.0 ** -depth)
                mu = W.mean()
                P = e(np.outer(th[W], fr))
                ev = np.linalg.eigvalsh(P.conj().T @ P / M)
                best = max(best, np.sum(ev < mu / 2 - 1e-9) / log(2 / mu))
            rows.append(best)
        print("   q=%.1f (%d frequencies): max #bad / log(2/|E|) for |E| about 2^-1..2^-10: %s" % (q, len(fr), " ".join("%.2f" % r for r in rows)))


def test_F():
    print("F: Theorem 3, zero of order N-1 for the frequencies 2^k")
    import mpmath as mp
    for N in (2, 3, 4, 6, 8, 10):
        mp.mp.dps = 40 + 2 * N * N
        k = [mp.mpf(2) ** j for j in range(1, N + 1)]
        c = [1 / mp.fprod(k[i] - k[j] for j in range(N) if j != i) for i in range(N)]
        nrm = mp.sqrt(sum(x * x for x in c))
        c = [x / nrm for x in c]
        r = mp.mpf(2) ** (-2 * N - 3)
        sup = max(abs(sum(c[i] * mp.expjpi(2 * k[i] * r * s / 40) for i in range(N))) for s in range(0, 41))
        print("   N=%2d: sup |p| on the arc / (2*2^{-N(N-1)}) = %.3e" % (N, sup / (2 * mp.mpf(2) ** (-N * (N - 1)))))


if __name__ == "__main__":
    for k in (sys.argv[1:] or ["A", "B", "C", "D", "E", "F"]):
        globals()["test_" + k]()
        sys.stdout.flush()
