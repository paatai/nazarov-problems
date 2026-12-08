"""Monotone adversarial search over F for the head problem (evidence only; single-threaded).

For F (a union of grid cells, |F| = 1/2) and a head pattern P, K(F) = K_P(rho; F) is computed exactly by the dual
formula of extremal_head.py.  At the optimal t the extremal function is W* = X(zbar) / O_t, where X(zbar) = sum_j X_j zbar^j,
X = u_0 + sum_m w_m u_m is the minimizing combination of the Gram vectors u_d(j) = c_{d-j}.  Replacing F by the half of the
cells where |W*|^2 = |X|^2 / (1 + t 1_F) is smallest keeps W* feasible, so K(F_new) >= K(F) up to the cell discretization;
K(F_new) is then recomputed exactly.  Output: -log K / n along the iteration (decrease = F got worse for the head).
Usage: python3 adversarial_F.py dps nmin nmax iters cells_per_depth
"""
import sys
import mpmath as mp
from extremal_general import herglotz_coeffs, outer_coeffs, arcs_from_cells


def gram_solve(t, P, H):
    depths = [0] + sorted(P)
    K = max(depths)
    c = outer_coeffs(t, H, K)
    n1 = len(depths)
    G = mp.matrix(n1, n1)
    for a in range(n1):
        for b in range(a, n1):
            da, db = depths[a], depths[b]
            s = mp.fsum(c[da - j] * mp.conj(c[db - j]) for j in range(min(da, db) + 1))
            G[a, b] = s
            G[b, a] = mp.conj(s)
    e0 = mp.matrix(n1, 1)
    e0[0] = 1
    x = mp.lu_solve(G, e0)
    x0 = mp.re(x[0])
    alpha = [mp.conj(x[a]) / x0 for a in range(n1)]
    return 1 / x0, alpha, depths, c


def K_and_t(rho, P, H):
    lam = -mp.log(rho)
    f = lambda u: mp.log(1 + mp.e ** u * rho ** 2) - mp.log(gram_solve(mp.e ** u, P, H)[0])
    us = [mp.mpf(j) * (2 * lam + 10) / 30 for j in range(31)]
    vals = [f(u) for u in us]
    j = min(range(len(us)), key=lambda i: vals[i])
    a, b = us[max(j - 1, 0)], us[min(j + 1, len(us) - 1)]
    gr = (mp.sqrt(5) - 1) / 2
    x1, x2 = b - gr * (b - a), a + gr * (b - a)
    f1, f2 = f(x1), f(x2)
    for _ in range(25):
        if f1 < f2:
            b, x2, f2 = x2, x1, f1
            x1 = b - gr * (b - a)
            f1 = f(x1)
        else:
            a, x1, f1 = x1, x2, f2
            x2 = a + gr * (b - a)
            f2 = f(x2)
    best = min([(vals[j], us[j]), (f1, x1), (f2, x2)], key=lambda p: p[0])
    return mp.sqrt(mp.e ** best[0]), mp.e ** best[1]


def step(flags, P, rho):
    ncells = len(flags)
    arcs = arcs_from_cells(flags)
    _, H = herglotz_coeffs(arcs, max(P))
    K, t = K_and_t(rho, P, H)
    _, alpha, depths, c = gram_solve(t, P, H)
    D = max(depths)
    X = [mp.fsum(alpha[a] * c[depths[a] - j] for a in range(len(depths)) if depths[a] >= j) for j in range(D + 1)]
    vals = []
    for i in range(ncells):
        z = mp.expjpi(-mp.mpf(2 * i + 1) / ncells)
        v = mp.mpc(0)
        for xj in reversed(X):
            v = v * z + xj
        vals.append(abs(v) ** 2 / (1 + t * (1 if flags[i] else 0)))
    order = sorted(range(ncells), key=lambda i: vals[i])
    new = [False] * ncells
    for i in order[: ncells // 2]:
        new[i] = True
    return K, new, len(arcs)


if __name__ == "__main__":
    mp.mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    nmin = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    iters = int(sys.argv[4]) if len(sys.argv) > 4 else 5
    cpd = int(sys.argv[5]) if len(sys.argv) > 5 else 16
    patterns = {"dense": lambda n: list(range(1, n + 1)),
                "lacunary": lambda n: [2 ** j for j in range(1, n + 1)]}
    nstarts = int(sys.argv[6]) if len(sys.argv) > 6 else 4
    import math
    import random

    def start_sets(n, ncells, P):
        """half circle, then level sets {sum_{m in P} cos(2 pi m s + phi_m) < median} with phi = 0 and random phases."""
        mids = [(2 * i + 1) / (2.0 * ncells) for i in range(ncells)]
        out = [("half", [(s < 0.25 or s > 0.75) for s in mids])]
        rng = random.Random(12345 + n)
        for k in range(nstarts - 1):
            ph = [0.0] * len(P) if k == 0 else [rng.uniform(0, 2 * math.pi) for _ in P]
            v = [sum(math.cos(2 * math.pi * m * s + p) for m, p in zip(P, ph)) for s in mids]
            order = sorted(range(ncells), key=lambda i: v[i])
            fl = [False] * ncells
            for i in order[: ncells // 2]:
                fl[i] = True
            out.append(("cos0" if k == 0 else f"rnd{k}", fl))
        return out

    print(f"# adversarial search; dps={mp.mp.dps}, cells = {cpd} * max depth, {nstarts} starts, {iters} iterations")
    print("# pattern n A start : -log K/n at iterations 0..iters (arcs of the last F); 'min' = worst over starts")
    for name, pat in patterns.items():
        for n in range(nmin, nmax + 1):
            P = pat(n)
            ncells = cpd * max(P)
            ncells += ncells % 4
            for A in [4, 8]:
                rho = mp.e ** (-A * n)
                worst = None
                for sname, flags in start_sets(n, ncells, P):
                    hist, narcs = [], 0
                    for it in range(iters + 1):
                        K, flags, narcs = step(flags, P, rho)
                        hist.append(float(-mp.log(K) / n))
                    worst = min(hist) if worst is None else min(worst, min(hist))
                    print(name, n, f"A={A}", sname + ":", " ".join(f"{v:7.4f}" for v in hist), f"(arcs {narcs})",
                          flush=True)
                print(name, n, f"A={A} min: {worst:7.4f}", flush=True)
