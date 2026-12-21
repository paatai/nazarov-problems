"""Hostile audit of targets/trig-lower-tail/constructor_A.md: numerical checks of Lemmas S and P (evidence only).

(1) Poisson summation with the constructor's conventions (q_hat(l) = int q(y) e^{-i l.y} dy, lattice 2 pi L Z^m):
    sum_n q(y + 2 pi L n) = (2 pi L)^{-m} sum_kappa q_hat(kappa/L) e^{i kappa.y/L}, tested for a Gaussian q (m = 1, 2)
    and for the constructor's q_eta = inverse Fourier transform of chi_eta (m = 1).
(2) Lemma S(a) for chi_eta (m = 1, 2; cube and ball): chi = 1 on (1-eta)B, chi = 0 off (1-3eta/8)B, 0 <= chi <= 1.
(3) Lemma P(c): c_L^2 (2 pi L)^{-m} = 1/D and 1 <= c_L <= (2 pi sqrt m)^{m/2}; Lemma S(c): e_r <= D^{-1} #(Lambda_L minus (1-eta)LB)
    and the first L after which this is <= 2 m eta; (E3): sigma_L^2 over L.
"""
import numpy as np
from scipy import integrate

TWO_PI = 2.0 * np.pi


def bump(t):
    """Standard even C^infty bump on [-1,1] (unnormalized)."""
    t = np.asarray(t, dtype=float)
    out = np.zeros_like(t)
    inside = np.abs(t) < 1
    out[inside] = np.exp(-1.0 / (1.0 - t[inside] ** 2))
    return out


Z1 = integrate.quad(lambda t: float(bump(np.array([t]))[0]), -1, 1)[0]


def chi_1d(lam, eta):
    """chi = 1_{[-(1-eta/2), 1-eta/2]} * phi_{eta/8}, phi = bump/Z1 (m = 1)."""
    a, R = eta / 8.0, 1.0 - eta / 2.0
    lam = np.atleast_1d(lam).astype(float)
    out = np.empty_like(lam)
    for i, x in enumerate(lam):
        lo, hi = max(-1.0, (x - R) / a), min(1.0, (x + R) / a)
        out[i] = 0.0 if lo >= hi else integrate.quad(lambda t: float(bump(np.array([t]))[0]), lo, hi)[0] / Z1
    return out


def chi_2d(points, eta, body, nq=48):
    """chi = 1_{(1-eta/2)B} * phi_{eta/8} in m = 2, phi radial bump on the unit disc; tensor quadrature."""
    a, R = eta / 8.0, 1.0 - eta / 2.0
    g = (np.arange(nq) + 0.5) / nq * 2 - 1
    zx, zy = np.meshgrid(g, g, indexing="ij")
    w = bump(np.sqrt(zx ** 2 + zy ** 2))
    w = (w / w.sum()).ravel()
    zx, zy = a * zx.ravel(), a * zy.ravel()
    out = np.empty(len(points))
    for i, (x, y) in enumerate(points):
        ux, uy = x - zx, y - zy
        if body == "cube":
            ind = (np.abs(ux) <= R) & (np.abs(uy) <= R)
        else:
            ind = ux ** 2 + uy ** 2 <= R * R
        out[i] = np.dot(w, ind)
    return out


def poisson_gaussian():
    rows = []
    for m in (1, 2):
        for L in (1.0, 1.7, 3.0):
            rng = np.random.default_rng(0)
            y = rng.uniform(-10, 10, size=(5, m))
            n = np.arange(-6, 7)
            N = np.array(np.meshgrid(*([n] * m), indexing="ij")).reshape(m, -1).T
            lhs = np.array([np.exp(-0.5 * np.sum((yy + TWO_PI * L * N) ** 2, axis=1)).sum() for yy in y])
            kap = np.arange(-60, 61)
            K = np.array(np.meshgrid(*([kap] * m), indexing="ij")).reshape(m, -1).T
            qhat = (TWO_PI) ** (m / 2) * np.exp(-0.5 * np.sum((K / L) ** 2, axis=1))
            rhs = np.array([np.real((TWO_PI * L) ** (-m) * np.sum(qhat * np.exp(1j * (K @ yy) / L))) for yy in y])
            rows.append((m, L, float(np.max(np.abs(lhs - rhs)))))
    return rows


def poisson_chi_1d(eta=0.5, L=1.3, nmax=400):
    """q_eta(y) = (2pi)^{-1} int chi(l) cos(l y) dl by quadrature; compare the periodization with the finite Fourier sum."""
    lam = np.linspace(-1, 1, 40001)
    ch = chi_1d(lam, eta)
    dl = lam[1] - lam[0]

    def q(y):
        y = np.atleast_1d(y)
        return (np.cos(np.outer(y, lam)) * ch).sum(axis=1) * dl / TWO_PI

    ys = np.array([0.0, 0.37, 1.9, 4.4])
    n = np.arange(-nmax, nmax + 1)
    lhs = np.array([q(yy + TWO_PI * L * n).sum() for yy in ys])
    kap = np.arange(-int(np.ceil(L)) - 1, int(np.ceil(L)) + 2)
    chk = chi_1d(kap / L, eta)
    rhs = np.array([np.real(np.sum(chk * np.exp(1j * kap * yy / L))) / (TWO_PI * L) for yy in ys])
    return ys, lhs, rhs


def chi_support_checks():
    rows = []
    for eta in (0.5, 0.2):
        x = np.linspace(-1.1, 1.1, 2201)
        c = chi_1d(x, eta)
        on = np.abs(x) <= 1 - eta
        off = np.abs(x) >= 1 - 3 * eta / 8
        rows.append(("m=1", eta, float(np.max(np.abs(c[on] - 1))), float(np.max(np.abs(c[off]))), float(c.min()), float(c.max())))
        for body in ("cube", "ball"):
            rng = np.random.default_rng(1)
            pts = rng.uniform(-1.05, 1.05, size=(4000, 2))
            c = chi_2d(pts, eta, body)
            nrm = np.max(np.abs(pts), axis=1) if body == "cube" else np.sqrt((pts ** 2).sum(axis=1))
            on, off = nrm <= 1 - eta, nrm >= 1 - 3 * eta / 8
            rows.append(("m=2 " + body, eta, float(np.max(np.abs(c[on] - 1))), float(np.max(np.abs(c[off]))),
                         float(c.min()), float(c.max())))
    return rows


def lattice(L, m, body):
    n = int(np.floor(L))
    a = np.arange(-n, n + 1)
    K = np.array(np.meshgrid(*([a] * m), indexing="ij")).reshape(m, -1).T
    if body == "ball":
        K = K[(K ** 2).sum(axis=1) <= L * L + 1e-12]
    return K


def lattice_checks():
    rows = []
    for m in (2, 3):
        cplus = (TWO_PI * np.sqrt(m)) ** (m / 2)
        for body in ("cube", "ball"):
            Ls = np.concatenate([np.linspace(1, 6, 51), np.arange(7, 61 if m == 2 else 31)])
            cl, sig = [], []
            for L in Ls:
                K = lattice(L, m, body)
                D = len(K)
                cl.append(np.sqrt((TWO_PI * L) ** m / D))
                sig.append(np.mean(K[:, 0] ** 2) / L ** 2)
            cl, sig = np.array(cl), np.array(sig)
            first = {}
            for eta in (0.5, 0.25, 0.1):
                LS = None
                for L in np.arange(1, 400 if m == 2 else 120):
                    K = lattice(L, m, body)
                    nrm = np.max(np.abs(K), axis=1) if body == "cube" else np.sqrt((K ** 2).sum(axis=1))
                    shell = np.mean(nrm > (1 - eta) * L + 1e-12)
                    ok = shell <= 2 * m * eta
                    if ok and LS is None:
                        LS = L
                    if not ok:
                        LS = None
                first[eta] = LS
            rows.append((m, body, float(cl.min()), float(cl.max()), cplus, float(sig.min()), first))
    return rows


if __name__ == "__main__":
    print("(1a) Poisson summation, Gaussian q: max |periodization - Fourier sum|")
    for m, L, err in poisson_gaussian():
        print("  m=%d L=%.1f  err=%.2e" % (m, L, err))
    ys, lhs, rhs = poisson_chi_1d()
    print("(1b) Poisson summation for q_eta (m=1, eta=0.5, L=1.3, |n|<=400): y, periodization, Fourier sum")
    for y, a, b in zip(ys, lhs, rhs):
        print("  y=%.2f  %.8f  %.8f  diff=%.1e" % (y, a, b, abs(a - b)))
    print("(2) Lemma S(a): body, eta, max|chi-1| on (1-eta)B, max|chi| off (1-3eta/8)B, min chi, max chi")
    for row in chi_support_checks():
        print("  %-8s eta=%.2f  %.1e  %.1e  %.3f  %.3f" % row)
    print("(3) lattice facts: m, body, min c_L, max c_L, c_+, inf sigma_L^2, first L after which D^-1#shell <= 2m eta")
    for m, body, a, b, cp, s, first in lattice_checks():
        print("  m=%d %-4s  c_L in [%.3f, %.3f]  c_+=%.2f  inf sigma^2=%.4f  L_S: %s" % (m, body, a, b, cp, s, first))
