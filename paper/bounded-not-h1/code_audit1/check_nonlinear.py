# Curated by Paata Ivanisvili
# Paper audit 1 of paper/bounded-not-h1.
# (A) the two-sided bound (6.2) for finite sections, A with spectrum on both sides, random and Hilbert-type B;
# (B) Section 8.3, second case: sup|x| <= 2|h| for data h that are not in K_s, uniformly in the number of modes.
# Solutions: fixed-point iteration, exact exponential integration of piecewise linear forcing on a graded grid.
import numpy as np

rng = np.random.default_rng(7)


def grid(amin, T=60.0, per=14):
    lo, hi = np.log2(amin / 64), np.log2(T)
    return np.concatenate([[0.0], 2.0 ** np.linspace(lo, hi, int((hi - lo) * per))])


def solve_lin(a, f, t, v0):
    """a v' = -v + f, v(0) = v0 for a > 0, decaying solution for a < 0, v = f for a = 0; f has shape (modes, times)"""
    v = np.empty_like(f)
    h = np.diff(t)
    for m, am in enumerate(a):
        if am == 0:
            v[m] = f[m]
            continue
        z = h / abs(am)
        e = np.exp(-z)
        w1 = -np.expm1(-z)
        w2 = np.where(z > 1e-6, 1 - w1 / z, z / 2)
        if am > 0:
            g = f[m, :-1] * w1 + (f[m, 1:] - f[m, :-1]) * w2
            v[m, 0] = v0[m]
            for i in range(len(h)):
                v[m, i + 1] = e[i] * v[m, i] + g[i]
        else:
            g = f[m, 1:] * w1 + (f[m, :-1] - f[m, 1:]) * w2
            v[m, -1] = f[m, -1]
            for i in range(len(h) - 1, -1, -1):
                v[m, i] = e[i] * v[m, i + 1] + g[i]
    return v


def simpson_free_energy(xp, t):
    # trapezoidal rule for int |x'|^2 on the graded grid
    q = np.sum(xp ** 2, axis=0)
    return np.sum(0.5 * (q[1:] + q[:-1]) * np.diff(t))


def random_B(d):
    """tensor B[i,j,k], symmetric in j,k, and a bound b for its norm: |B(u,v)| <= ||B_(i,(jk))||_op |u||v|"""
    M = rng.standard_normal((d, d, d))
    M = 0.5 * (M + M.transpose(0, 2, 1))
    b = np.linalg.norm(M.reshape(d, d * d), 2)
    return M / b


print("(A) ratio sqrt2 ||x'|| / |kappa|_{K_1} and the interval [1/(1+g), 1/(1-g)], g = 2 b sup|x|")
for N in (6, 10, 14):
    for kind in ("random", "hilbert"):
        ap = 2.0 ** (-np.arange(N))
        an = -1.3 * 2.0 ** (-np.arange(N)) / 1.3
        a = np.concatenate([ap, an, [0.0]])
        d = len(a)
        if kind == "random":
            B = random_B(d)
            b = 1.0
        else:
            B = np.zeros((d, d, d))
            for n in range(N):
                for k in range(1, N):
                    if n != k:
                        B[N + n, 0, k] += 0.5 / (n - k)
                        B[N + n, k, 0] += 0.5 / (n - k)
            b = np.pi
        t = grid(ap.min())
        kap = np.zeros(d)
        kap[:N] = np.sqrt(ap) * rng.choice([-1, 1], N)          # borderline: |kappa|_{K_1}^2 = N
        kap *= 0.22 / (2 * b) / np.linalg.norm(kap)
        x = np.zeros((d, len(t)))
        for it in range(200):
            f = np.einsum("ijk,jt,kt->it", B, x, x, optimize=True)
            y = solve_lin(a, f, t, kap + f[:, 0])
            err = np.max(np.abs(y - x))
            x = y
            if err < 1e-13:
                break
        f = np.einsum("ijk,jt,kt->it", B, x, x, optimize=True)
        xp = np.zeros_like(x)
        nz = a != 0
        xp[nz] = (f[nz] - x[nz]) / a[nz, None]
        ff = 2 * np.einsum("ijk,jt,kt->it", B, x, xp, optimize=True)
        xp[~nz] = ff[~nz]
        nrm = np.sqrt(simpson_free_energy(xp, t))
        K1 = np.sqrt(np.sum(kap[:N] ** 2 / ap))
        sup = np.max(np.linalg.norm(x, axis=0))
        g = 2 * b * sup
        r = np.sqrt(2) * nrm / K1
        ok = 1 / (1 + g) - 2e-3 <= r <= 1 / (1 - g) + 2e-3
        print("  N=%2d %-7s it=%3d  g=%.3f  ratio=%.4f in [%.4f,%.4f] %s ; x(0)-G(x(0)) - kappa: %.1e"
              % (N, kind, it, g, r, 1 / (1 + g), 1 / (1 - g), ok,
                 np.max(np.abs((x[:, 0] - f[:, 0] - kap)[:N]))))

print("(B) sup|x|/|h| for the truncated nonlinearity, spectrum of A in {-eps..-alpha} and 2^-k, k < N")
for eps in (1.0, 0.25):
    for N in (6, 10, 14, 18):
        for kind in ("random", "hilbert"):
            ap = 2.0 ** (-np.arange(N))
            an = -np.array([1.0, 0.5 * (1 + eps), eps])
            a = np.concatenate([ap, an, [0.0]])
            d = len(a)
            if kind == "random":
                B = random_B(d)
                b = 1.0
            else:
                B = np.zeros((d, d, d))
                for n in range(1, N):
                    for k in range(1, N):
                        if n != k:
                            B[n, 0, k] += 0.5 / (n - k)
                            B[n, k, 0] += 0.5 / (n - k)
                b = np.pi
            gam = 0.5 / (3 + 1.0 / eps)
            rho = gam / (2 * b)
            h = np.zeros(d)
            h[0] = 1
            k = np.arange(1, N)
            h[1:N] = 1 / (np.sqrt(k) * np.log(k + 1))
            h *= 0.5 * rho / np.linalg.norm(h)
            t = grid(ap.min())

            def G(x):
                nr = np.linalg.norm(x, axis=0)
                P = x * np.minimum(1, rho / np.maximum(nr, 1e-300))
                return np.einsum("ijk,jt,kt->it", B, P, P, optimize=True)

            x = np.zeros((d, len(t)))
            for it in range(300):
                y = solve_lin(a, G(x), t, h)
                err = np.max(np.abs(y - x))
                x = y
                if err < 1e-15:
                    break
            ratio = np.max(np.linalg.norm(x, axis=0)) / np.linalg.norm(h)
            print("  eps=%.2f N=%2d %-7s it=%3d  sup|x|/|h| = %.5f (<= 2)" % (eps, N, kind, it, ratio))
