# Numerical test of Lemmas 1-3 and of Theorem E for polygons given by their vertices (counterclockwise).
import numpy as np


def cross(p, q):
    return p[..., 0] * q[..., 1] - p[..., 1] * q[..., 0]


def area(p):
    return 0.5 * np.sum(cross(p, np.roll(p, -1, axis=0)))


def cap(p, th, tau):
    """area, int y dy, chord length l, midpoint coordinate m of the cap {<y,e> >= tau}"""
    e = np.array([np.cos(th), np.sin(th)])
    ep = np.array([-e[1], e[0]])
    q = np.roll(p, -1, axis=0)
    d0, d1 = p @ e - tau, q @ e - tau
    up = np.where((d0 < 0) & (d1 >= 0))[0][0]
    dn = np.where((d0 >= 0) & (d1 < 0))[0][0]
    xu = p[up] + (q[up] - p[up]) * (-d0[up] / (d1[up] - d0[up]))
    xd = p[dn] + (q[dn] - p[dn]) * (d0[dn] / (d0[dn] - d1[dn]))
    n = len(p)
    k = (dn - up) % n
    idx = (up + 1 + np.arange(k)) % n
    c = np.vstack([xu, p[idx], xd])
    c0 = c - xu
    tri = 0.5 * cross(c0[1:-1], c0[2:])
    S = tri.sum()
    P = S * xu + (tri[:, None] * (c0[1:-1] + c0[2:]) / 3).sum(axis=0)
    a, b = xu @ ep, xd @ ep
    return S, P, abs(a - b), 0.5 * (a + b)


def profile(p, s, nth):
    """t, l, m, Phi, Phi_theta on the grid of theta for the area s"""
    out = []
    for th in 2 * np.pi * (np.arange(nth) + 0.5) / nth:
        e = np.array([np.cos(th), np.sin(th)])
        h = p @ e
        lo, hi = h.min(), h.max()
        tau = 0.5 * (lo + hi)
        for _ in range(100):
            S, P, l, m = cap(p, th, tau)
            if S > s:
                lo = tau
            else:
                hi = tau
            new = tau + (S - s) / l
            if not lo < new < hi:
                new = 0.5 * (lo + hi)
            if abs(new - tau) < 1e-15:
                break
            tau = new
        S, P, l, m = cap(p, th, tau)
        out.append((tau, l, m, P @ e, -P[0] * np.sin(th) + P[1] * np.cos(th)))
    return np.array(out).T


def quantities(p, s, nth):
    t, l, m, F, Fth = profile(p, s, nth)
    w = 2 * np.pi / nth
    A = area(p)
    I = w * np.sum(l**2)
    a = 0.5 * w * np.sum(F**2 - Fth**2)
    a1 = w * np.sum(t * l**3) / 12
    Vtt = w * np.sum(t**2 - m**2)
    lem2 = 0.5 * Vtt + I / 8 - A
    D = a1**2 - 2 * a * Vtt
    G = (a1**2 / 2 - 2 * A * a) * a ** (-4 / 3)
    ratio = I**3 / (144 * a)
    return dict(I=I, a=a, a1=a1, lem2=lem2, D=D, G=G, ratio=ratio, A=A)


def run(name, p, nth, fr, omega=None, step=1e-3):
    A = area(p)
    print(name, "area %.6f" % A, "" if omega is None else
          "Omega^3/|K| = %.6f  G(0+) = %.6f" % (omega**3 / A, -0.25 * 12 ** (2 / 3) * omega * A ** (-1 / 3)))
    for x in fr:
        s = x * A
        q = quantities(p, s, nth)
        eta = step * A * min(x, 1 - x)
        qp, qm = quantities(p, s + eta, nth), quantities(p, s - eta, nth)
        a2 = (qp["a1"] - qm["a1"]) / (2 * eta)
        a1num = (qp["a"] - qm["a"]) / (2 * eta)
        print("  s/|K|=%.4f  Lemma2 err %.1e  a' err %.1e  a'' err %.1e  a'=%.4f  D/a'^2=%.3e  G=%.6f  Omega(B)^3/|B|=%.6f"
              % (x, q["lem2"], a1num - q["a1"], a2 - (2 * A - q["I"] / 3), q["a1"],
                 q["D"] / max(q["a1"] ** 2, 1e-30), q["G"], q["ratio"]))


def smooth(c3, c4, n):
    ph = 2 * np.pi * np.arange(n) / n
    h = 1 + c3 * np.cos(3 * ph) + c4 * np.sin(4 * ph)
    h1 = -3 * c3 * np.sin(3 * ph) + 4 * c4 * np.cos(4 * ph)
    R = 1 - 8 * c3 * np.cos(3 * ph) - 15 * c4 * np.sin(4 * ph)
    assert R.min() > 0
    p = np.stack([h * np.cos(ph) - h1 * np.sin(ph), h * np.sin(ph) + h1 * np.cos(ph)], axis=1)
    return p, 2 * np.pi * np.mean(R ** (2 / 3))


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    an = np.sort(rng.uniform(0, 2 * np.pi, 7))
    poly = np.stack([1.7 * np.cos(an) + 0.4, np.sin(an) - 0.3], axis=1)
    run("heptagon (no smoothness)", poly, 6000, [0.02, 0.1, 0.3, 0.5, 0.7])
    run("heptagon, finer grid", poly, 12000, [0.02], step=1e-2)
    p, om = smooth(0.05, 0.02, 6000)
    run("smooth body", p, 600, [0.001, 0.01, 0.1, 0.3, 0.45, 0.5, 0.7, 0.99], om)
    ph = 2 * np.pi * np.arange(6000) / 6000
    run("ellipse 2:1", np.stack([2 * np.cos(ph), np.sin(ph)], axis=1), 600, [0.01, 0.2, 0.5, 0.8],
        2 * np.pi * 2 ** (1 / 3))
