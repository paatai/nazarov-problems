"""Constructor D, rademacher-exponent: alternating search for extremal sets in a finite model (b = 0).

Model: N signs, frequencies S = {0..N-1}, theta-cells [j/R, (j+1)/R). A set E is a union of (pattern, cell) pairs,
mu(E) = |E| / (2^N R).  For f = sum_k a_k xi_k e(k theta):
    int_E |f|^2 = sum_{k,l} a_k conj(a_l) T_kl,  T_kl = 2^-N sum_{(w,j) in E} xi_wk xi_wl b_j(k-l),
    b_j(m) = int_{cell j} e(m theta) d theta   (exact).
Alternating minimisation (monotone): f <- bottom eigenvector; E <- the mu 2^N R cells of smallest energy int_cell |f_w|^2.
Compared with the best product set (atom with s fixed signs) x (arc of R*mu*2^s cells), optimised over s.
For the best set found we report product-structure statistics:
  Kth / Kom = numbers of distinct theta-sections / omega-sections,
  pihat = min over the 'maximal products' X x G with X = E^theta (one theta-cell), G = {cells whose section contains X}
          (and the same with the roles exchanged) of log(6/P(X)) log(4/m(G))  (an upper bound for pi(E) with A = 2).
Run with: OMP_NUM_THREADS=2 nice -n 10 python3 general_search.py > general_search_out.txt
"""
import itertools
import sys
import numpy as np

rng = np.random.default_rng(12345)


def setup(N, R):
    xi = np.array(list(itertools.product([1.0, -1.0], repeat=N)))
    m = np.arange(-(N - 1), N)
    j = np.arange(R)
    with np.errstate(divide="ignore", invalid="ignore"):
        b = (np.exp(2j * np.pi * np.outer(m, j + 1) / R) - np.exp(2j * np.pi * np.outer(m, j) / R)) / (2j * np.pi * m[:, None])
    b[N - 1, :] = 1.0 / R
    # products xi_k xi_l for all (k,l): (N*N) x 2^N
    P = (xi[:, :, None] * xi[:, None, :]).reshape(len(xi), N * N).T
    kl_m = (np.arange(N)[:, None] - np.arange(N)[None, :]).reshape(-1) + (N - 1)
    return xi, b, P, kl_m


def Tmat(E, N, b, P, kl_m):
    W = P @ E.astype(float)  # (N*N) x R
    T = np.einsum("pj,pj->p", W, b[kl_m, :]).reshape(N, N) / 2.0 ** N
    H = T.T
    return 0.5 * (H + H.conj().T)


def energies(a, xi, b, N):
    c = xi * a[None, :]
    r = np.zeros((len(xi), 2 * N - 1), dtype=complex)
    for mm in range(-(N - 1), N):
        if mm >= 0:
            r[:, mm + N - 1] = np.sum(c[:, mm:] * np.conj(c[:, :N - mm]), axis=1)
        else:
            r[:, mm + N - 1] = np.sum(c[:, :N + mm] * np.conj(c[:, -mm:]), axis=1)
    # int_cell |sum_k c_k e(k th)|^2 = sum_{k,l} c_k conj(c_l) b(k-l) = sum_m r(m) b(m), r(m) = sum_{k-l=m} c_k conj(c_l)
    return np.real(r @ b)


def bottom(H):
    w, v = np.linalg.eigh(H)
    return w[0], v[:, 0]


def alt(E, N, xi, b, P, kl_m, M, iters=60):
    lam_prev = np.inf
    best = None
    for _ in range(iters):
        lam, a = bottom(Tmat(E, N, b, P, kl_m))
        if best is None or lam < best[0]:
            best = (lam, a, E.copy())
        if lam > lam_prev * (1 - 1e-10):
            break
        lam_prev = lam
        en = energies(a, xi, b, N)
        idx = np.argsort(en, axis=None)[:M]
        E = np.zeros_like(E)
        E.flat[idx] = True
    return best


def product_stats(E):
    Wn, R = E.shape
    cols = [tuple(np.nonzero(E[:, j])[0]) for j in range(R)]
    rows = [tuple(np.nonzero(E[w, :])[0]) for w in range(Wn)]
    Kth = len(set(cols))
    Kom = len(set(rows))
    pihat = np.inf
    for j in range(R):
        X = E[:, j]
        if X.sum() == 0:
            continue
        G = np.all(E[X, :], axis=0)
        val = np.log(6 * Wn / X.sum()) * np.log(4 * R / G.sum())
        pihat = min(pihat, val)
    for w in range(Wn):
        Gs = E[w, :]
        if Gs.sum() == 0:
            continue
        X = np.all(E[:, Gs], axis=1)
        val = np.log(6 * Wn / X.sum()) * np.log(4 * R / Gs.sum())
        pihat = min(pihat, val)
    return Kth, Kom, pihat


def best_product(N, R, mu, xi, b, P, kl_m):
    best = (np.inf, None)
    for s in range(0, N + 1):
        cells = int(round(mu * 2 ** s * R))
        if cells < 1 or cells > R:
            continue
        E = np.zeros((2 ** N, R), bool)
        X = np.all(xi[:, :s] == 1.0, axis=1) if s > 0 else np.ones(2 ** N, bool)
        E[np.ix_(X, np.arange(cells))] = True
        lam, _ = bottom(Tmat(E, N, b, P, kl_m))
        if lam < best[0]:
            best = (lam, s)
    return best


def main():
    R = 256
    print("columns: N mu | log ratio best product (s) | log ratio best found | start | Kth Kom pihat | log^2(1/mu)")
    for N in [6, 8, 10]:
        xi, b, P, kl_m = setup(N, R)
        for e in [2, 3, 4, 5, 6, 7, 8]:
            mu = 2.0 ** -e
            M = int(round(mu * 2 ** N * R))
            lamP, sP = best_product(N, R, mu, xi, b, P, kl_m)
            results = []
            # starts: best product, products with other s, random sets, random functions
            starts = []
            for s in range(0, N + 1):
                cells = int(round(mu * 2 ** s * R))
                if 1 <= cells <= R:
                    E = np.zeros((2 ** N, R), bool)
                    X = np.all(xi[:, :s] == 1.0, axis=1) if s > 0 else np.ones(2 ** N, bool)
                    E[np.ix_(X, np.arange(cells))] = True
                    starts.append(("prod s=%d" % s, E))
            for t in range(3):
                E = np.zeros((2 ** N, R), bool)
                E.flat[rng.choice(E.size, M, replace=False)] = True
                starts.append(("random set", E))
            for t in range(3):
                a = rng.standard_normal(N) + 1j * rng.standard_normal(N)
                en = energies(a / np.linalg.norm(a), xi, b, N)
                E = np.zeros((2 ** N, R), bool)
                E.flat[np.argsort(en, axis=None)[:M]] = True
                starts.append(("random f", E))
            for name, E0 in starts:
                lam, a, E = alt(E0, N, xi, b, P, kl_m, M)
                results.append((lam, name, E))
            lam, name, E = min(results, key=lambda t: t[0])
            Kth, Kom, pihat = product_stats(E)
            print(f"N={N:2d} mu=2^-{e} | {np.log(1/lamP):6.2f} (s={sP}) | {np.log(1/lam):6.2f} | {name:10s} |"
                  f" {Kth:4d} {Kom:5d} {pihat:6.2f} | {np.log(1/mu)**2:6.2f}")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
