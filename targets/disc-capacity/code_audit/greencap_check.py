"""Sanity checks of Theorem A (Green capacity) and Theorem B (log capacity) on two-pole Green potentials (evidence only).

u = -(m1 G(., a1) + m2 G(., a2)),  A_t = {u <= -t} = {F >= t},  F = m1 G(., a1) + m2 G(., a2).
A_t has no holes (minimum principle for the superharmonic F), so its boundary is the level curve {F = t}.
Capacities by a first-kind boundary integral equation on the level curve (extracted with contourpy, resampled
uniformly in arc length), with the analytic self-panel correction  int_panel log(1/|z_i - w|) ds = h (1 - log(h/2)).
  Green:  sum_j G(z_i, z_j) q_j = 1 on the boundary,  C = sum_j q_j,  cap_D = exp(-1/C).
  Log:    sum_j log(1/|z_i - z_j|) q_j - V = 0,  sum q_j = 1,  cap = exp(-V).
Validated on pseudo-hyperbolic discs (exact: C = 1/log(1/rho), cap = Euclidean radius).
Theorem A predicts C(A_{c delta}) >= C(A_delta)/c; Theorem B predicts cap A_{c delta} >= (1-r^{2c}) sigma_E^{-c} (cap A_delta)^c.
"""
import numpy as np
import contourpy


def G(z, w):
    return np.log(np.abs(1 - np.conj(w) * z) / np.abs(z - w))


def resample(curve, n):
    seg = np.abs(np.diff(np.append(curve, curve[0])))
    s = np.concatenate([[0], np.cumsum(seg)])
    L = s[-1]
    t = (np.arange(n) + 0.5) * L / n
    zc = np.append(curve, curve[0])
    x = np.interp(t, s, zc.real)
    y = np.interp(t, s, zc.imag)
    return x + 1j * y, np.full(n, L / n)


def level_curves(F, t, a_list, ngrid=1601):
    xs = np.linspace(-1, 1, ngrid)
    X, Y = np.meshgrid(xs, xs)
    Z = X + 1j * Y
    with np.errstate(all="ignore"):
        V = F(Z)
    V[np.abs(Z) >= 0.999999] = 0.0
    V = np.where(np.isfinite(V), V, 1e6)
    gen = contourpy.contour_generator(xs, xs, V)
    lines = gen.lines(t)
    curves = [ln[:, 0] + 1j * ln[:, 1] for ln in lines if len(ln) > 20]
    return curves


def boundary(curves, n_total):
    lens = np.array([np.sum(np.abs(np.diff(np.append(c, c[0])))) for c in curves])
    pts, hs = [], []
    for c, L in zip(curves, lens):
        n = max(64, int(n_total * L / lens.sum()))
        p, h = resample(c, n)
        pts.append(p)
        hs.append(h)
    return np.concatenate(pts), np.concatenate(hs)


def green_cap(z, h):
    Zi, Zj = z[:, None], z[None, :]
    with np.errstate(divide="ignore"):
        A = np.log(np.abs(1 - np.conj(Zj) * Zi)) - np.log(np.abs(Zi - Zj))
    A = A * h[None, :]
    idx = np.arange(len(z))
    A[idx, idx] = h * np.log(1 - np.abs(z) ** 2) + h * (1 - np.log(h / 2))
    q = np.linalg.solve(A, np.ones(len(z)))
    return np.sum(q * h)


def log_cap(z, h):
    Zi, Zj = z[:, None], z[None, :]
    with np.errstate(divide="ignore"):
        A = -np.log(np.abs(Zi - Zj))
    A = A * h[None, :]
    idx = np.arange(len(z))
    A[idx, idx] = h * (1 - np.log(h / 2))
    n = len(z)
    M = np.zeros((n + 1, n + 1))
    M[:n, :n] = A
    M[:n, n] = -1.0
    M[n, :n] = h
    rhs = np.zeros(n + 1)
    rhs[n] = 1.0
    sol = np.linalg.solve(M, rhs)
    return np.exp(-sol[n])


def validate():
    print("[validate] pseudo-hyperbolic discs: (Green C numeric / exact, log cap numeric / exact)")
    for a, rho in [(0.0, 0.3), (0.6, 0.2), (0.9j, 0.5)]:
        c0 = (1 - rho ** 2) * a / (1 - rho ** 2 * abs(a) ** 2)
        R = rho * (1 - abs(a) ** 2) / (1 - rho ** 2 * abs(a) ** 2)
        for n in [400, 1600]:
            th = 2 * np.pi * (np.arange(n) + 0.5) / n
            z = c0 + R * np.exp(1j * th)
            h = np.full(n, 2 * np.pi * R / n)
            print(f"   a={a}, rho={rho}, n={n}: {green_cap(z, h) * np.log(1 / rho):.5f}, {log_cap(z, h) / R:.5f}")


def sigma_sup(z):
    zz = z[:: max(1, len(z) // 600)]
    return np.max(np.abs(1 - np.conj(zz)[:, None] * zz[None, :]))


def poles_enclosed(curves, poles):
    from matplotlib.path import Path
    ok = []
    for p in poles:
        ok.append(any(Path(np.c_[c.real, c.imag]).contains_point((p.real, p.imag)) for c in curves))
    return all(ok)


def run_example(m1, a1, m2, a2, delta, cs, n_total=1600):
    F = lambda Z: m1 * G(Z, a1) + m2 * G(Z, a2)
    out = []
    cE = level_curves(F, delta, [a1, a2])
    if not poles_enclosed(cE, [complex(a1), complex(a2)]):
        print("     WARNING: a component of A_delta around a pole is below grid resolution")
    zE, hE = boundary(cE, n_total)
    CE = green_cap(zE, hE)
    capE = log_cap(zE, hE)
    r = np.max(np.abs(zE))
    sig = sigma_sup(zE)
    for c in cs:
        cC = level_curves(F, c * delta, [a1, a2])
        zC, hC = boundary(cC, n_total)
        CC = green_cap(zC, hC)
        capC = log_cap(zC, hC)
        lowB = (1 - r ** (2 * c)) * sig ** (-c) * capE ** c
        out.append((c, len(cE), len(cC), c * CC / CE, capC / lowB, capC / capE ** c))
    return out


if __name__ == "__main__":
    validate()
    examples = [
        (1.0, 0.3, 1.0, -0.3, 1.0),
        (0.5, 0.5, 1.5, -0.2 + 0.4j, 2.0),
        (0.2, 0.8, 0.2, 0.8j, 0.5),
        (1.0, 0.0, 0.3, 0.7, 3.0),
        (1.0, 0.0, 0.6, 0.7, 2.0),
    ]
    print("[ThmA/B] two-pole Green potentials. Columns: c, #components of A_delta and A_{c delta},")
    print("         c*C(A_{c delta})/C(A_delta) (Thm A: >= 1), cap A_{c delta}/ThmB lower bound (>= 1), cap A_{c delta}/(cap A_delta)^c")
    for (m1, a1, m2, a2, d) in examples:
        print(f"  m1={m1}, a1={a1}, m2={m2}, a2={a2}, delta={d}")
        for row in run_example(m1, a1, m2, a2, d, [0.2, 0.5, 0.8]):
            print("     c={:.1f}  comps {} -> {}   {:.4f}   {:.4f}   {:.4f}".format(*row))
