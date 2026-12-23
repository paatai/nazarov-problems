# (P3) for the three ensembles, m = 2, with the definitions of Section 3 (constants C_4 = 100, c_* and N, b as in (3.6)).
# For random polynomials Q of degree <= 3 r^q and random complex points it prints
#   A = max of -log|w| / r^q on B_C(12 r)                                  (a), must stay bounded
#   B = max of [log|W(chi_{c'}(s))| - log|Q|_r] with the claimed shape      (c), must be <= C r'^q - theta r^q - 2m log D
# Evidence only.
import numpy as np

rng = np.random.default_rng(5)
m = 2


def D2N(y, b, N):
    """log |D_b(y)^{2N}| for complex y"""
    if b == 1:
        return 0.0 * y.real
    return 2 * N * np.log(abs(np.sin(b * y / 2) / (b * np.sin(y / 2))) + 1e-300)


def randQ(g, r):
    """random product of g linear factors; returns evaluator of log|Q| and log|Q|_r (lower bound by sampling)"""
    A = rng.normal(size=(g, m)) + 1j * rng.normal(size=(g, m))
    A /= np.linalg.norm(A, axis=1)[:, None]
    c = r * rng.random(g) * np.exp(2j * np.pi * rng.random(g))
    f = lambda s: np.sum(np.log(abs(A @ s - c) + 1e-300))
    pts = rng.normal(size=(400, m)) + 1j * rng.normal(size=(400, m))
    pts *= r / np.linalg.norm(pts, axis=1)[:, None]
    return f, max(f(p) for p in pts)


def cball(rad):
    s = rng.normal(size=m) + 1j * rng.normal(size=m)
    return s * rad * rng.random() ** 0.25 / np.linalg.norm(s)


def frame(c):
    q, _ = np.linalg.qr(np.column_stack([c, rng.normal(size=(3, 2))]))
    return q[:, 1:]


def run(kind, L, r, rp, D, trials=400):
    q = 2 if kind == "K" else 1
    C4 = 100
    out_a, out_c = -1e9, -1e9
    n = int(L * L) if kind == "K" else None
    for _ in range(trials):
        g = int(3 * r ** q)
        Q, Qr = randQ(g, r)
        if kind == "T":
            cs = 1 / (4 * np.sqrt(m))
            N = int(np.ceil(C4 * r)); b = int(np.ceil(cs * L / N))
            kT = np.array([L / 2, 0.0])
            def logW(y):  # y = x - c complex
                return -(kT @ y.imag) + sum(D2N(y[i:i + 1], b, N)[0] for i in range(m)), L * np.sin(y)
            s = cball(12 * r); lw, _ = logW(np.arcsin(s / L)); out_a = max(out_a, -lw / r ** q)
            u = rng.normal(size=m); u *= D / L / np.linalg.norm(u)
            s = cball(12 * rp); lw, ph = logW(u + np.arcsin(s / L)); val = lw + Q(ph) - Qr
        else:
            c = rng.normal(size=3); c /= np.linalg.norm(c)
            t = rng.normal(size=3); t -= t @ c * c; t /= np.linalg.norm(t)
            Oc = np.column_stack([t, np.cross(c, t)])
            def pt(c0, O, s):
                return (c0 + O @ s / L) / np.sqrt(1 + (s @ s) / L ** 2)
            if kind == "S":
                cs = 1 / 8; N = int(np.ceil(C4 * r)); b = int(np.ceil(cs * L / N)); j0 = int(L / 2)
                def logW(z):
                    cz = c @ z; th = np.arccos(cz + 0j)
                    return (j0 * np.log(abs(cz + 1j * (Oc[:, 1] @ z))) + D2N(np.array([th]), b, N)[0] + g * np.log(abs(cz) + 1e-300)), L * (Oc.T @ z) / cz
            else:
                def logW(z):
                    cz = c @ z
                    return n * np.log(abs(cz) + 1e-300), L * (Oc.T @ z) / cz
            s = cball(12 * r); lw, _ = logW(pt(c, Oc, s)); out_a = max(out_a, -lw / r ** q)
            e = np.cos(psi := 2 * np.pi * rng.random()) * Oc[:, 0] + np.sin(psi) * Oc[:, 1]
            cp = np.cos(D / L) * c + np.sin(D / L) * e
            s = cball(12 * rp); lw, ph = logW(pt(cp, frame(cp), s)); val = lw + Q(ph) - Qr
        out_c = max(out_c, val)
    return out_a, out_c


for kind, L in (("T", 2e5), ("S", 2e5), ("K", 2e3)):
    q = 2 if kind == "K" else 1
    print("ensemble", kind, "L =", L)
    for r, rp in ((1, 1), (2, 1), (1, 6), (4, 2)):
        for D in (240 * (r + rp), 1000 * (r + rp), 4000 * (r + rp)):
            if D > 1.5 * L:
                continue
            a, cc = run(kind, L, r, rp, D)
            print("  r=%g r'=%g D=%g: (a) %.2f   (c) log|W| - log|Q|_r = %.1f,  +2m log D = %.1f,  divided by r^q: %.1f" % (
                r, rp, D, a, cc, cc + 2 * m * np.log(D), (cc + 2 * m * np.log(D)) / r ** q))
