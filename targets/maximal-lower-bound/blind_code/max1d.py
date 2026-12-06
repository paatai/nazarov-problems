r"""1D: rigorous two-sided numerical brackets for ||M chi_E||_p^p / |E|.

M chi_E = max(u, v), u = right maximal function, v = left maximal function.
On every gap of E (and on the two outer half-lines) u is nondecreasing and v is
nonincreasing, so on [z_a, z_b] inside a gap
   max(u(z_a), v(z_b)) <= M <= max(u(z_b), v(z_a)),
which gives lower/upper Riemann brackets.  u(z) for z in a gap (alpha, beta) is
max_b (S(b) - S(beta)) / (b - z) over right endpoints b >= beta of E-runs
(evaluated through the upper concave hull of the suffix points).
Also checks the rising-sun identity  int_{E^c} u^p = |E|/(p-1).
"""
import numpy as np
from swiss import build


def run_structure(E):
    d = np.diff(np.concatenate([[0], E.astype(np.int8), [0]]))
    starts = np.where(d == 1)[0]
    ends = np.where(d == -1)[0]
    return starts, ends


def u_on_gaps(E, tnodes, T_out):
    """u at nodes of every gap (left outer half-line included, truncated at -T_out).
    Returns list of (z_nodes, u_vals) in order of gaps from left to right; the
    first entry is the left outer half-line, then interior gaps."""
    P = len(E)
    S = np.concatenate([[0.0], np.cumsum(E, dtype=float)])
    starts, ends = run_structure(E)
    R = len(starts)
    out = [None] * R
    hx, hy = [], []  # upper hull, hx increasing; stored reversed (leftmost last)
    for j in range(R - 1, -1, -1):
        qx, qy = float(ends[j]), S[ends[j]]
        while len(hx) >= 2:
            x0, y0 = hx[-1], hy[-1]
            x1, y1 = hx[-2], hy[-2]
            if (y0 - qy) / (x0 - qx) <= (y1 - y0) / (x1 - x0):
                hx.pop(); hy.pop()
            else:
                break
        hx.append(qx); hy.append(qy)
        beta = float(starts[j])
        ybeta = S[starts[j]]
        if j == 0:
            z = np.concatenate([beta - np.geomspace(T_out, 1e-9, 6000), [beta]])
        else:
            alpha = float(ends[j - 1])
            z = alpha + (beta - alpha) * tnodes
        HX = np.array(hx)[::-1]
        HY = np.array(hy)[::-1]
        with np.errstate(divide='ignore', invalid='ignore'):
            sl = (HY[None, :] - ybeta) / (HX[None, :] - z[:, None])
        u = np.max(sl, axis=1)
        u = np.where(z >= beta, 1.0, u)  # value at the endpoint (limit)
        out[j] = (z, np.minimum(u, 1.0))
    return out


def bracket(E, p, s=400, T_fac=1e7):
    P = len(E)
    Emeas = float(E.sum())
    T_out = T_fac * P
    t = (1 - np.cos(np.pi * np.arange(s + 1) / s)) / 2
    U = u_on_gaps(E, t, T_out)            # u on left half-line + gaps
    V = u_on_gaps(E[::-1], t, T_out)      # v via reflection
    R = len(U)
    lo = hi = Emeas
    ident = 0.0
    for j in range(R):
        z, u = U[j]
        if j == 0:
            # left outer half-line: v = 0
            dz = np.diff(z)
            hi += np.sum(u[1:] ** p * dz)
            lo += np.sum(u[:-1] ** p * dz)
            ident += np.sum(0.5 * (u[1:] ** p + u[:-1] ** p) * dz)
            continue
        zr, vr = V[R - j]  # reflected gap index
        zv = P - zr[::-1]
        v = vr[::-1]
        assert np.allclose(zv, z), "node mismatch"
        dz = np.diff(z)
        hi += np.sum(np.maximum(u[1:], v[:-1]) ** p * dz)
        lo += np.sum(np.maximum(u[:-1], v[1:]) ** p * dz)
        ident += np.sum(0.5 * (u[1:] ** p + u[:-1] ** p) * dz)
    # right outer half-line: u = 0, v from reflected left half-line
    zr, vr = V[0]
    dz = np.diff(zr)
    hi += np.sum(vr[1:] ** p * dz)
    lo += np.sum(vr[:-1] ** p * dz)
    tail = 2 * Emeas ** p * T_out ** (1 - p) / (p - 1)  # both far tails beyond T_out
    hi += tail
    ident_tail = Emeas ** p * T_out ** (1 - p) / (p - 1)
    return lo / Emeas, hi / Emeas, (ident + ident_tail) / Emeas


def main_term(m, k, p):
    rho = 1.0 / m
    V = [(1 - rho) ** i for i in range(k + 1)]
    Em = V[k]
    return sum((V[i - 1] - V[i]) * (Em / V[i]) ** p for i in range(1, k + 1)) / Em


if __name__ == '__main__':
    for p in (2.0, 1.5, 3.0):
        print(f"p = {p}:  p/(p-1) = {p / (p - 1):.4f}")
        for m, N in [(2, [1]), (2, [1, 8]), (2, [1, 8, 8]), (2, [1, 16, 16]),
                     (3, [1, 8, 8]), (4, [1, 8, 8, 8]), (4, [1, 16, 16, 16]),
                     (2, [1, 8, 8, 8, 8])]:
            S = build(1, m, N)
            lo, hi, ident = bracket(S['E'], p)
            print(f"  m={m} N={N} P={S['P']} |E|={S['E'].mean():.4f}: "
                  f"ratio in [{lo:.4f}, {hi:.4f}];  int_(E^c) u^p/|E| = {ident:.4f} "
                  f"(identity: {1 / (p - 1):.4f});  1+main term = {1 + main_term(m, len(N), p):.4f}")
