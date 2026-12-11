#!/usr/bin/env python3
"""Evidence only (N060, blind reconstruction J): discrete periodic rearrangement minimization.

Reference measure per period: n_light atoms of weight 1/n_light (a discretized Lebesgue part) and heavy atoms at the
dyadic reference positions (2k-1)/2^l, l = 1..L, each of weight c*2^(-l).  The cyclic order of all atoms is fixed (the
discrete analogue of the class of monotone period-equivariant rearrangements), and
    E(x) = 1/2 sum_{i != j} w_i w_j F(x_i - x_j)
is minimized over ordered configurations 0 = x_0 < x_1 < ... < x_{n-1} < 1, F the periodic kernel of the report
(F' = -Phi_1).  E is convex there; we use damped Newton with an order-preserving backtracking line search.
At the minimizer we report the residual max_i |sum_{j != i} w_j Phi_1(x_i - x_j)| (zero means k-reflectionless, by the
periodic criterion), the gaps next to heavy atoms, and the light-light spacings.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import sys
import time
import numpy as np

K = 40  # number of direct terms; Euler-Maclaurin tail for the rest


def _em_tail(fK, dfK, integral):
    return integral - fK / 2.0 - dfK / 12.0


def phi1_pos(u, b):
    """Phi_1(u) for u in (0,1)."""
    out = u ** (-b) - (1 - u) ** (-b)
    for n in range(1, K + 1):
        out += (u + n) ** (-b) - (1 - u + n) ** (-b)
    integral = ((1 - u + K) ** (1 - b) - (u + K) ** (1 - b)) / (1 - b)
    fK = (u + K) ** (-b) - (1 - u + K) ** (-b)
    dfK = -b * (u + K) ** (-b - 1) + b * (1 - u + K) ** (-b - 1)
    return out + _em_tail(fK, dfK, integral)


def F2_pos(u, b):
    """F''(u) = -Phi_1'(u) for u in (0,1)."""
    out = u ** (-b - 1) + (1 - u) ** (-b - 1)
    for n in range(1, K + 1):
        out += (u + n) ** (-b - 1) + (1 - u + n) ** (-b - 1)
    integral = ((u + K) ** (-b) + (1 - u + K) ** (-b)) / b
    fK = (u + K) ** (-b - 1) + (1 - u + K) ** (-b - 1)
    dfK = -(b + 1) * ((u + K) ** (-b - 2) + (1 - u + K) ** (-b - 2))
    return b * (out + _em_tail(fK, dfK, integral))


def F_pos(u, b):
    """F(u) up to an additive constant, u in [0,1]."""
    f = lambda r: -r ** (1 - b) / (1 - b)
    out = f(u) + f(1 - u)
    acc = np.zeros_like(u)
    for n in range(1, K + 1):
        acc += (u + n) ** (1 - b) + (1 - u + n) ** (1 - b) - n ** (1 - b) - (1 + n) ** (1 - b)
    gK = (u + K) ** (1 - b) + (1 - u + K) ** (1 - b) - K ** (1 - b) - (1 + K) ** (1 - b)
    dgK = (1 - b) * ((u + K) ** (-b) + (1 - u + K) ** (-b) - K ** (-b) - (1 + K) ** (-b))
    integral = -((u + K) ** (2 - b) + (1 - u + K) ** (2 - b) - K ** (2 - b) - (1 + K) ** (2 - b)) / (2 - b)
    acc += _em_tail(gK, dgK, integral)
    return out - acc / (1 - b)


def pair_data(x, b):
    z = x[:, None] - x[None, :]
    u = np.abs(z)
    off = ~np.eye(len(x), dtype=bool)
    uu = np.where(off, u, 0.5)
    return z, uu, off


def energy(x, w, b):
    z, uu, off = pair_data(x, b)
    Fm = np.where(off, F_pos(uu, b), 0.0)
    return 0.5 * w @ Fm @ w


def field(x, w, b):
    """sum_{j != i} w_j Phi_1(x_i - x_j)."""
    z, uu, off = pair_data(x, b)
    P = np.where(off, np.sign(z) * phi1_pos(uu, b), 0.0)
    return P @ w


def grad_hess(x, w, b):
    z, uu, off = pair_data(x, b)
    P = np.where(off, np.sign(z) * phi1_pos(uu, b), 0.0)
    g = -w * (P @ w)
    F2 = np.where(off, F2_pos(uu, b), 0.0)
    W2 = F2 * np.outer(w, w)
    H = -W2
    H[np.diag_indices_from(H)] = W2.sum(axis=1)
    return g, H


def ordered(x):
    d = np.diff(np.concatenate([x, [x[0] + 1.0]]))
    return np.all(d > 0)


def build(n_light, L, c):
    xs, ws, kind = [], [], []
    for k in range(n_light):
        xs.append((k + 0.37) / n_light); ws.append(1.0 / n_light); kind.append(0)
    for l in range(1, L + 1):
        for m in range(1, 2 ** (l - 1) + 1):
            xs.append((2 * m - 1) / 2.0 ** l); ws.append(c * 2.0 ** (-l)); kind.append(l)
    xs, ws, kind = map(np.array, (xs, ws, kind))
    o = np.argsort(xs)
    xs, ws, kind = xs[o], ws[o], kind[o]
    return xs - xs[0], ws, kind


def minimize(x, w, b, tol=1e-9, maxit=200, tmax=420.0):
    t0 = time.time()
    E = energy(x, w, b)
    for it in range(maxit):
        g, H = grad_hess(x, w, b)
        gr, Hr = g[1:], H[1:, 1:]
        res = np.max(np.abs(g / w))
        if res < tol or time.time() - t0 > tmax:
            return x, it, res
        dx = np.zeros_like(x)
        dx[1:] = -np.linalg.solve(Hr, gr)
        s = 1.0
        while True:
            xn = x + s * dx
            if ordered(xn):
                En = energy(xn, w, b)
                if En <= E + 1e-4 * s * (g @ dx):
                    break
            s *= 0.5
            if s < 1e-14:
                return x, it, res
        x, E = xn, En
    g, _ = grad_hess(x, w, b)
    return x, maxit, np.max(np.abs(g / w))


def report(n_light, L, c, b):
    t0 = time.time()
    x0, w, kind = build(n_light, L, c)
    E0 = energy(x0, w, b)
    x, it, res = minimize(x0.copy(), w, b)
    E1 = energy(x, w, b)
    n = len(x)
    xp = np.concatenate([x, [x[0] + 1.0]])
    gaps = np.diff(xp)                      # gaps[i] = x_{i+1} - x_i (cyclic)
    light_pairs = (kind == 0) & (np.roll(kind, -1) == 0)
    ll = gaps[light_pairs]
    fld = field(x, w, b)
    scale = np.max(np.abs(w)) * n_light ** b  # crude scale of the individual terms
    print(f"beta={b} L={L} n_light={n_light} c={c} atoms={n} newton_it={it} "
          f"E0-E*={E0 - E1:.3e} max|field|={np.max(np.abs(fld)):.2e} (term scale ~{scale:.1e}) "
          f"time={time.time() - t0:.1f}s")
    print(f"  light-light spacing: min={ll.min():.3e} median={np.median(ll):.3e} max={ll.max():.3e} "
          f"(reference 1/n={1.0 / n_light:.3e})")
    tot = 0.0
    for l in range(1, L + 1):
        idx = np.where(kind == l)[0]
        left = gaps[(idx - 1) % n]
        right = gaps[idx]
        wl = c * 2.0 ** (-l)
        tot += left.sum() + right.sum()
        print(f"  level {l}: weight {wl:.4f}, gaps left/right mean {left.mean():.3e}/{right.mean():.3e}, "
              f"mean gap / w = {0.5 * (left + right).mean() / wl:.3f}, "
              f"mean gap / w^(1/beta) = {0.5 * (left + right).mean() / wl ** (1.0 / b):.3f}")
    print(f"  total length of gaps next to heavy atoms per period = {tot:.4f}")
    sys.stdout.flush()
    return x, w, kind


if __name__ == "__main__":
    runs = [(200, 3, 0.4, 0.5), (400, 3, 0.4, 0.5), (800, 3, 0.4, 0.5),
            (400, 3, 0.4, 0.3), (400, 3, 0.4, 0.7), (400, 4, 0.4, 0.5), (800, 1, 0.4, 0.5)]
    if len(sys.argv) > 1:
        runs = [runs[int(a)] for a in sys.argv[1:]]
    for r in runs:
        report(*r)
