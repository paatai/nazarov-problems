# Curated by Paata Ivanisvili
"""Audit checks for the side junction (own code, independent of code_A).
(1) Lemma 3(a),(b): the stated inequalities for T_h on Omega_n, random points, n = 2..40, h in [1,3].
(2) Lemma 2 / Theorem 3: weighted least squares approximation of phi_h by polynomials in X = z^2 on the
    lines |Im X| <= 1/n with weight e^{-c0|Re X|}: does the error really decrease with the degree?"""
import numpy as np

rng = np.random.default_rng(1)


def T(z, n, h):
    X = z * z
    # stable branch: factor out the larger exponential
    a = X / 2 + np.log1p(np.exp(-n * (X + h))) / n
    b = -h - X / 2 + np.log1p(np.exp(n * (X + h))) / n
    return np.exp(np.where((X + h).real > 0, a, b))


def dlogT(z, n, h):
    return z - 2 * z / (1 + np.exp(np.clip((n * (z * z + h)).real, -700, 700) + 1j * (n * (z * z + h)).imag))


def lemma3(M=400000):
    worst = dict(a=np.inf, sx=np.inf, sy=np.inf, uy=np.inf, ux=np.inf)
    for _ in range(12):
        n = rng.integers(2, 41, M)
        h = rng.uniform(1, 3, M)
        xi = rng.uniform(-6, 6, M)
        eta = rng.uniform(-1, 1, M) / n
        z = np.sqrt(xi + 1j * eta) * rng.choice([1, -1], M)
        z = np.where(rng.random(M) < 0.5, z, z)
        x, y = z.real, z.imag
        t = T(z, n, h)
        worst["a"] = min(worst["a"], np.min(np.abs(t) / np.exp(np.abs(xi) / 2)))
        g = dlogT(z, n, h) - np.conj(z)          # u_x - i u_y
        ux, uy = g.real, -g.imag
        worst["sx"] = min(worst["sx"], np.min(-x * ux))
        worst["sy"] = min(worst["sy"], np.min(-y * uy))
        up = xi >= -h
        worst["uy"] = min(worst["uy"], np.min((-uy * np.sign(y) / np.abs(y))[up & (np.abs(y) > 1e-9)]))
        dn = xi <= -h + 1 / (2 * n)
        worst["ux"] = min(worst["ux"], np.min((-ux * np.sign(x) / np.abs(x))[dn & (np.abs(x) > 1e-9)]))
    print("(1) Lemma 3 on %d random points:" % (12 * M))
    print("    min |T|e^{-|Re X|/2} = %.4f (claim 1/40 = 0.025)" % worst["a"])
    print("    min -x u_x = %.2e, min -y u_y = %.2e (claim >= 0)" % (worst["sx"], worst["sy"]))
    print("    min -u_y sgn y/|y| for x^2-y^2 >= -h : %.4f (claim 0.75)" % worst["uy"])
    print("    min -u_x sgn x/|x| for x^2-y^2 <= -h+1/(2n) : %.4f (claim 0.5)" % worst["ux"])


def fit(n, h, deg, c0, frac=1.0, L=80.0):
    """weighted least squares by Arnoldi orthogonalisation on the lines Im X = 0, +-frac/n (and halves)."""
    s = np.concatenate([np.linspace(-12, 12, 2401), np.linspace(12, L, 900), -np.linspace(12, L, 900)])
    X = np.concatenate([s + 1j * f * frac / n for f in (-1, -0.5, 0, 0.5, 1)])
    w = np.exp(-c0 * np.abs(X.real))
    z = np.sqrt(X)
    phi = T(z, n, h) - np.exp(X / 2) - np.exp(-h - X / 2)
    # avoid cancellation for large |X|: use the asymptotic form
    big = np.abs(X.real) > 25
    phi = np.where(big & (X.real > 0), -np.exp(-h - X / 2), phi)
    phi = np.where(big & (X.real < 0), -np.exp(X / 2), phi)
    N = len(X)
    Q = np.zeros((N, deg + 1), complex)
    q = w.astype(complex)
    Q[:, 0] = q / np.linalg.norm(q)
    for k in range(deg):
        v = X * Q[:, k]
        for _ in range(2):
            v -= Q[:, :k + 1] @ (Q[:, :k + 1].conj().T @ v)
        Q[:, k + 1] = v / np.linalg.norm(v)
    c = Q.conj().T @ (w * phi)
    err = np.abs(Q @ c - w * phi)
    return err.max(), np.abs(w * phi).max()


if __name__ == "__main__":
    lemma3()
    print("(2) weighted sup error of the least squares polynomial (degree in X), h = 2:")
    for n in (2, 3, 4, 6):
        for c0 in (0.125, 0.25):
            print("    n=%d c0=%.3f :" % (n, c0), "  ".join("%d: %.2e" % (d, fit(n, 2.0, d, c0)[0]) for d in (10, 20, 40, 80)))
