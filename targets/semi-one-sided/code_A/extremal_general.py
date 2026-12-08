"""Extremal head constant K_P(rho) for F a finite union of arcs (see extremal_head.py for the reduction).

O_t = exp(L), L = (log(1+t)/2) * Herglotz(1_F); Herglotz(1_F) = |F| + sum_k H_k z^k,
H_k = sum_i (e^{-2 pi i k a_i} - e^{-2 pi i k b_i}) / (pi i k) for F = union of arcs (a_i, b_i) (in turns).
Taylor coefficients of exp(L) by k O_k = sum_{j=1}^k j L_j O_{k-j}.
Test sets: F_J = {s : prod_{j=1}^J sgn cos(2 pi 2^j s) > 0} (|F_J| = 1/2, porous at the dyadic scales 2^-1..2^-J).
Evidence only; single-threaded.
"""
import sys
import mpmath as mp


def arcs_FJ(J, grid_exp=None):
    """Return the arcs of F_J as a list of (a, b) in [0,1), computed exactly on the dyadic grid of step 2^-(J+2)."""
    N = 2 ** (J + 2)
    def inside(s):
        p = 1
        for j in range(1, J + 1):
            c = mp.cos(2 * mp.pi * (2 ** j) * s)
            p *= 1 if c > 0 else -1
        return p > 0
    cells = [inside(mp.mpf(2 * i + 1) / (2 * N)) for i in range(N)]
    arcs, i = [], 0
    while i < N:
        if cells[i]:
            j = i
            while j + 1 < N and cells[j + 1]:
                j += 1
            arcs.append((mp.mpf(i) / N, mp.mpf(j + 1) / N))
            i = j + 1
        else:
            i += 1
    return arcs


def arcs_from_cells(flags):
    N = len(flags)
    arcs, i = [], 0
    while i < N:
        if flags[i]:
            j = i
            while j + 1 < N and flags[j + 1]:
                j += 1
            arcs.append((mp.mpf(i) / N, mp.mpf(j + 1) / N))
            i = j + 1
        else:
            i += 1
    return arcs


def arcs_sumcos(J, upper=True, cells_exp=6):
    """F = the half of the grid cells (step 2^-(J+cells_exp)) with the largest (upper) or smallest values of
    sum_{j=1}^J cos(2 pi 2^j s) at the cell midpoints; |F| = 1/2 exactly."""
    N = 2 ** (J + cells_exp)
    vals = []
    for i in range(N):
        s = (2 * i + 1) / (2.0 * N)
        import math
        vals.append(sum(math.cos(2 * math.pi * (2 ** j) * s) for j in range(1, J + 1)))
    order = sorted(range(N), key=lambda i: vals[i], reverse=upper)
    chosen = set(order[: N // 2])
    return arcs_from_cells([i in chosen for i in range(N)])


def herglotz_coeffs(arcs, K):
    meas = mp.fsum(b - a for a, b in arcs)
    H = [mp.mpc(meas)]
    for k in range(1, K + 1):
        s = mp.fsum((mp.expjpi(-2 * k * a) - mp.expjpi(-2 * k * b)) for a, b in arcs)
        H.append(s / (mp.pi * 1j * k))
    return meas, H


def outer_coeffs(t, H, K):
    c = mp.log(1 + t) / 2
    L = [c * h for h in H]
    O = [mp.e ** L[0]]
    for k in range(1, K + 1):
        O.append(mp.fsum(j * L[j] * O[k - j] for j in range(1, k + 1)) / k)
    return O


def I_of_t(t, P, H):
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
    return 1 / mp.re(x[0])


def K_of_rho(rho, P, H):
    lam = -mp.log(rho)
    f = lambda u: mp.log(1 + mp.e ** u * rho ** 2) - mp.log(I_of_t(mp.e ** u, P, H))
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
    return mp.sqrt(mp.e ** min(f1, f2, vals[j]))


if __name__ == "__main__":
    mp.mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    J = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    kind = sys.argv[4] if len(sys.argv) > 4 else "FJ"
    arcs = {"FJ": lambda: arcs_FJ(J), "sumcos_up": lambda: arcs_sumcos(J, True),
            "sumcos_low": lambda: arcs_sumcos(J, False)}[kind]()
    print(f"# kind = {kind}")
    patterns = {"dense": lambda n: list(range(1, n + 1)),
                "lacunary": lambda n: [2 ** j for j in range(1, n + 1)]}
    Kmax = 2 ** nmax
    meas, H = herglotz_coeffs(arcs, Kmax)
    print(f"# F = F_J, J = {J}, {len(arcs)} arcs, |F| = {float(meas):.6f}; dps = {mp.mp.dps}")
    print("# columns: pattern n  A  -log K(e^{-An})/n")
    for name, pat in patterns.items():
        for n in range(1, nmax + 1):
            P = pat(n)
            row = []
            for A in [2, 4, 8]:
                Kv = K_of_rho(mp.e ** (-A * n), P, H)
                row.append(float(-mp.log(Kv) / n))
            print(name, n, " ".join(f"A={A}:{v:8.4f}" for A, v in zip([2, 4, 8], row)), flush=True)
