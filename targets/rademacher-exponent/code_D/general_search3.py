"""Constructor D, rademacher-exponent: dependence on the number of signs N at fixed mu (b = 0, finite model).

Same model and search as general_search2.py (frequencies 0..N-1, R = 512 theta-cells, alternating minimisation from
product, k-fold zero, random-f starts, then 4 basin hops; 50-digit recomputation when lambda_min < 1e-11), for
N = 4, 6, 8, 10, 12 and mu = 2^-4, 2^-6, 2^-8.  By Theorem D13 the ratio is at most exp(C log(12/mu) log(20AN/mu));
the question here is whether the best ratio found grows with N at fixed mu.
Run with: OMP_NUM_THREADS=2 nice -n 10 python3 general_search3.py > general_search3_out.txt
"""
import sys
import mpmath as mp
import numpy as np
from general_search import setup, energies, alt, product_stats

rng = np.random.default_rng(31415)
R = 512
mp.mp.dps = 50


def mp_lambda(E, xi, N):
    classes = {}
    for j in range(R):
        if E[:, j].any():
            classes.setdefault(E[:, j].tobytes(), []).append(j)
    T = mp.zeros(N, N)
    for js in classes.values():
        X = E[:, js[0]]
        C = (xi[X].T @ xi[X]).astype(np.int64)
        runs, start = [], js[0]
        for u, v in zip(js, js[1:] + [None]):
            if v != u + 1:
                runs.append((start, u + 1))
                start = v
        B = {}
        for m in range(-(N - 1), N):
            if m == 0:
                B[m] = mp.mpf(len(js)) / R
            else:
                B[m] = sum(mp.expjpi(mp.mpf(2 * m * hi) / R) - mp.expjpi(mp.mpf(2 * m * lo) / R)
                           for lo, hi in runs) / (2j * mp.pi * m)
        for k in range(N):
            for l in range(N):
                T[l, k] += int(C[k, l]) * B[k - l] / mp.mpf(2) ** N
    return min(mp.eigh(T, eigvals_only=True))


def set_from_f(a, xi, b, M, N):
    en = energies(a / np.linalg.norm(a), xi, b, N)
    E = np.zeros((2 ** N, R), bool)
    E.flat[np.argsort(en, axis=None)[:M]] = True
    return E


def arc_cells(centre, cells):
    c0 = int(round(centre * R - cells / 2.0))
    return np.arange(c0, c0 + cells) % R


def run(N, e):
    xi, b, P, kl_m = setup(N, R)
    mu = 2.0 ** -e
    M = int(round(mu * 2 ** N * R))
    starts = []
    bestP = (mp.inf, None)
    for s in range(0, N + 1):
        cells = int(round(mu * 2 ** s * R))
        if 1 <= cells <= R:
            E = np.zeros((2 ** N, R), bool)
            X = np.all(xi[:, :s] == 1.0, axis=1) if s > 0 else np.ones(2 ** N, bool)
            E[np.ix_(X, arc_cells(0.5, cells))] = True
            lam = mp_lambda(E, xi, N)
            if lam < bestP[0]:
                bestP = (lam, s)
            starts.append(("prod s=%d" % s, E))
    for k in range(1, N):
        cells = int(round(mu * 2 ** (k - 1) * R))
        if not (1 <= cells <= R):
            continue
        E = np.zeros((2 ** N, R), bool)
        for eps, centre in [(1.0, 0.5), (-1.0, 0.0)]:
            X = np.all(xi[:, 1:k + 1] == xi[:, [0]] * eps ** np.arange(1, k + 1)[None, :], axis=1)
            E[np.ix_(X, arc_cells(centre, cells))] = True
        if E.sum() == M:
            starts.append(("%d-fold zero" % k, E))
    for t in range(4):
        a = rng.standard_normal(N) + 1j * rng.standard_normal(N)
        starts.append(("random f", set_from_f(a, xi, b, M, N)))

    def accurate(lam, E):
        return mp_lambda(E, xi, N) if lam < 1e-11 else mp.mpf(lam)

    results = []
    for name, E0 in starts:
        lam, a, E = alt(E0, N, xi, b, P, kl_m, M)
        results.append((accurate(lam, E), a, E, name))
    lam, a, E, name = min(results, key=lambda t: t[0])
    for hop in range(4):
        E1 = E.copy()
        on = np.flatnonzero(E1)
        off = np.flatnonzero(~E1)
        n_ex = max(1, M // 10)
        E1.flat[rng.choice(on, n_ex, replace=False)] = False
        E1.flat[rng.choice(off, n_ex, replace=False)] = True
        lam1, a1, E1 = alt(E1, N, xi, b, P, kl_m, M)
        lam1 = accurate(lam1, E1)
        if lam1 < lam:
            lam, a, E, name = lam1, a1, E1, "basin hop"
    Kth, Kom, _ = product_stats(E)
    nterms = int(np.sum(np.abs(a) > 1e-3))
    return float(mp.log(1 / bestP[0])), bestP[1], float(mp.log(1 / lam)), name, Kth, Kom, nterms


def main():
    print(f"R={R}; columns: N | e (mu=2^-e) | best product log ratio (s) | best log ratio | winning start |"
          " Kth Kom | #terms with |a_k|>1e-3")
    for e in (4, 6, 8):
        for N in (4, 6, 8, 10, 12):
            lrP, sP, lr, name, Kth, Kom, nt = run(N, e)
            print(f"N={N:2d} | e={e} | {lrP:6.2f} (s={sP}) | {lr:6.2f} | {name:13s} | {Kth:4d} {Kom:5d} | {nt}")
            sys.stdout.flush()
    print("EXIT 0")


if __name__ == "__main__":
    main()
