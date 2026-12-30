# Curated by Paata Ivanisvili
# Small sanity checks of the algebra in blind_reconstruction_B.md (no proof depends on them).
# Run: OMP_NUM_THREADS=1 nice -n 10 python3 checks.py
import numpy as np

rng = np.random.default_rng(1)


def check_phase_hessian(trials=2000):
    """Lemma 2.1: (U+iD)P = 0, h-U >= theta/4."""
    worst_eq, worst_gap = 0.0, 1e9
    for _ in range(trials):
        n = int(rng.integers(3, 7))
        Qm, _ = np.linalg.qr(rng.normal(size=(n, n)))
        e1, v = Qm[:, 0], Qm[:, 1]
        h = rng.normal(size=(n, n))
        h = (h + h.T) / 2
        b = rng.choice([rng.uniform(0, 1), rng.uniform(0, 1e-2), 0.0])
        J = b**2 * e1 @ h @ e1 + v @ h @ v
        if J <= 0.02:
            continue
        theta = min(J, 1.0)
        C2 = np.linalg.norm(h, 2)
        b1 = theta if b < 0.3 else 0.3
        M = C2 + 1 + 2 * C2**2 / b1
        b2 = min(b1, np.sqrt(b1 / (4 * (C2 + M))))
        if b >= b2:
            c0 = J / (1 + b**2)
            U = h - c0 * np.eye(n)
            E = Qm[:, 2:]
            D = np.zeros((n, n))
            u = Qm.T @ U @ Qm
            d = np.zeros((n, n))
            d[0, 0] = -u[0, 1] / b
            d[0, 1] = d[1, 0] = b * u[0, 0]
            d[1, 1] = b * u[0, 1]
            d[0, 2:] = d[2:, 0] = -u[1, 2:] / b
            d[1, 2:] = d[2:, 1] = b * u[0, 2:]
            D = Qm @ d @ Qm.T
        else:
            U = -M * (np.eye(n) - np.outer(v, v)) + b**2 * M * np.outer(v, v)
            D = -b * M * (np.outer(e1, v) + np.outer(v, e1))
        P = b * e1 + 1j * v
        worst_eq = max(worst_eq, np.abs((U + 1j * D) @ P).max() / (1 + np.abs(D).max()))
        worst_gap = min(worst_gap, np.linalg.eigvalsh(h - U).min() / theta)
    return worst_eq, worst_gap


def check_saddle(trials=20000):
    """Claim in Lemma 4.1: for every unit nu there is v with D(nu,nu)+D(v,v) >= A-a2."""
    worst = 1e9
    for _ in range(trials):
        n = int(rng.integers(3, 7))
        A = 1.0
        a2 = rng.uniform(0, 0.95)
        ev = np.concatenate([[-a2], [A], rng.uniform(0, A, size=n - 2)])
        D = np.diag(ev)
        nu = rng.normal(size=n)
        if rng.random() < 0.3:
            nu[1] = 0
        nu /= np.linalg.norm(nu)
        B = np.linalg.svd(nu[None, :])[2][1:].T
        m = np.linalg.eigvalsh(B.T @ D @ B).max()
        worst = min(worst, nu @ D @ nu + m - (A - a2))
    return worst


def J_round(eps, eta, delta, k, pts):
    """min over sample points of J/(N h0 q^{eps/2-1}) for Phi on S^3 (round metric), numerically."""
    N = k  # k ~ N
    h0 = 0.5
    kap = 0.125
    chi = lambda t: np.where(t <= 1, 1.0, np.where(t >= 2, 0.0, bump(np.clip(t - 1, 1e-12, 1 - 1e-12))))

    def bump(s):
        a = np.exp(-1 / (1 - s))
        b = np.exp(-1 / s)
        return a / (a + b)

    _t = np.linspace(1, 4, 4001)
    _w = bump(np.clip((_t - 1) / 3, 1e-12, 1 - 1e-12))
    _I = np.concatenate([[0.0], np.cumsum((_w[1:] + _w[:-1]) / 2 * np.diff(_t))])

    def sigma1(t):
        # nondecreasing, = t for t<=1, constant (here 2.5) for t>=4
        return t if t <= 1 else 1 + float(np.interp(t, _t, _I))

    def q(x):
        # x in R^4 on the sphere, p = e_4; xi normal coordinates at p
        rho = np.arctan2(np.linalg.norm(x[:3]), x[3])
        xi = x[:3] * (rho / np.sin(rho)) if rho > 1e-9 else x[:3]
        t = rho / delta
        c = float(chi(np.array(t)))
        rr = c * (xi[0]**2 + xi[1]**2) + (1 - c) * (x[0]**2 + x[1]**2)
        S = delta**2 * sigma1((rho / delta)**2) + (kap / k)**2
        return rr + eta * S

    def Phi(x):
        return N * h0 * q(x / np.linalg.norm(x))**(eps / 2)

    worst = 1e9
    arg = None
    for x in pts:
        x = x / np.linalg.norm(x)
        B = np.linalg.svd(x[None, :])[2][1:].T
        scale = np.sqrt(q(x))
        h = 1e-3 * min(scale, 1.0)
        f = lambda u: Phi(np.cos(np.linalg.norm(u)) * x + (np.sin(np.linalg.norm(u)) / max(np.linalg.norm(u), 1e-300)) * (B @ u))
        n = 3
        g = np.zeros(n)
        H = np.zeros((n, n))
        f0 = f(np.zeros(n))
        E = np.eye(n) * h
        for i in range(n):
            g[i] = (f(E[i]) - f(-E[i])) / (2 * h)
            H[i, i] = (f(E[i]) - 2 * f0 + f(-E[i])) / h**2
            for j in range(i):
                H[i, j] = H[j, i] = (f(E[i] + E[j]) - f(E[i] - E[j]) - f(-E[i] + E[j]) + f(-E[i] - E[j])) / (4 * h**2)
        Q2 = k**2 + g @ g
        if np.linalg.norm(g) > 1e-9 * np.sqrt(Q2):
            nu = g / np.linalg.norm(g)
            C = np.linalg.svd(nu[None, :])[2][1:].T
        else:
            C = np.eye(n)
        J = g @ H @ g / Q2 + np.linalg.eigvalsh(C.T @ H @ C).max()
        val = J / (N * h0 * q(x)**(eps / 2 - 1))
        if val < worst:
            worst, arg = val, x
    return worst, arg


def J_flat(eps, eta, r0, samples):
    """min of q^{1-eps/2} (D2Psi(nu,nu)+max_v D2Psi(v,v)) for Psi of (3.2) in R^3 (Section 3, estimate (3.4))."""
    def bump(s):
        s = np.clip(s, 1e-9, 1 - 1e-9)
        a, b = np.exp(-1 / (1 - s)), np.exp(-1 / s)
        return a / (a + b)

    def step(x, a, b):
        return 0.0 if x <= a else (1.0 if x >= b else 1 - bump((x - a) / (b - a)))

    def q(y):
        rp, yy = np.hypot(y[0], y[1]), abs(y[2])
        chi = step(rp, 0.52 * r0, 0.72 * r0) * (1 - step(rp, 1.55, 1.95)) * (1 - step(yy, 1.55, 1.95))
        return rp**2 + eta * (1 + y @ y) * (1 - chi)

    f = lambda y: q(y)**(eps / 2)
    worst = 1e9
    for _ in range(samples):
        rp = rng.uniform(0.45, 0.8) * r0 if rng.random() < 0.6 else 10**rng.uniform(-3.5, 0.7)
        z = rng.uniform(-5, 5) if rng.random() < 0.7 else 10**rng.uniform(-3, 0)
        y = np.array([rp, 0.0, z])
        h = 1e-3 * np.sqrt(q(y))
        E = np.eye(3) * h
        g, H, f0 = np.zeros(3), np.zeros((3, 3)), f(y)
        for i in range(3):
            a, b = f(y + E[i]), f(y - E[i])
            g[i] = (a - b) / (2 * h)
            H[i, i] = (a - 2 * f0 + b) / h**2
            for j in range(i):
                H[i, j] = H[j, i] = (f(y + E[i] + E[j]) - f(y + E[i] - E[j]) - f(y - E[i] + E[j]) + f(y - E[i] - E[j])) / (4 * h * h)
        nu = g / np.linalg.norm(g)
        C = np.linalg.svd(nu[None, :])[2][1:].T
        worst = min(worst, (nu @ H @ nu + np.linalg.eigvalsh(C.T @ H @ C).max()) * q(y)**(1 - eps / 2))
    return worst


if __name__ == "__main__":
    print("phase Hessian: max|(U+iD)P| rel, min eig(h-U)/theta:", check_phase_hessian())
    print("saddle claim: min of lhs-(A-a2):", check_saddle())
    for eps in (0.2, 0.5, 0.8):
        k = 1e6
        pts = []
        for _ in range(1500):
            # random distance to p on a log scale and random angle to the axis on a log scale
            d = 10 ** rng.uniform(-5.0, 0.49)
            a = 10 ** rng.uniform(-3, 0) * np.pi / 2
            th = rng.uniform(0, 2 * np.pi)
            u = np.array([np.sin(a) * np.cos(th), np.sin(a) * np.sin(th), np.cos(a)])
            x = np.append(np.sin(d) * u, np.cos(d))
            if np.hypot(x[0], x[1]) <= 0.75:
                pts.append(x)
        w, arg = J_round(eps, 1e-3, 0.03, k, pts)
        print("eps1=%.1f  min J-hat = %.4f  (theta_0/4 = %.4f)" % (eps, w, 7 * eps**2 / 128), arg)
    for eps in (0.1, 0.2, 0.5, 0.8):
        print("flat envelope, r0=1/8, eta=1e-7, eps1=%.1f: min = %.4f (eps1^2 = %.4f)" % (eps, J_flat(eps, 1e-7, 0.125, 1500), eps**2))
