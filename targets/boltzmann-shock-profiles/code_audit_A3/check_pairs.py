# Curated by Paata Ivanisvili
"""Random tests of the pair inequalities of constructor_A3.md (evidence only).

(1) Lemma 3.1: b-mass of the band {|z|<=tau} divided by tau, and p_n >= c_b tau - 4 b_1/(n|g|), for kernels b that vanish on
    large sets; many pairs are near |v|=n or near the hole |xi|=1/n.
(2) Lemma 4.1: b-mass of the set Sigma' (with |sigma_1|>=eps_3, |z|<=1-eta') divided by tau.
(3) (5.2),(5.3): exact value of int_Sigma b {phi(v')+phi(v*')-phi(v)-phi(v*)} against the right side.
Quadrature: t = sigma.g_hat on a midpoint grid, azimuth chi on a midpoint grid (measure dt/2 * dchi/2pi).
"""
import numpy as np

rng = np.random.default_rng(5)
NT, NC = 2000, 400
t = (np.arange(NT) + 0.5) / NT * 2 - 1
chi = (np.arange(NC) + 0.5) / NC * 2 * np.pi

KERNELS = {
    "b=1": lambda t: np.ones_like(t),
    "|t|>0.95": lambda t: (np.abs(t) > 0.95) * 1.0,
    "|t|<0.05": lambda t: (np.abs(t) < 0.05) * 1.0,
    "0.5<|t|<0.55": lambda t: ((np.abs(t) > 0.5) & (np.abs(t) < 0.55)) * 1.0,
    "|t|": lambda t: np.abs(t),
}


def norm(b):
    w = b(t)
    return w / w.mean()


def frame(e):
    a = np.array([1.0, 0, 0]) if abs(e[0]) < 0.8 else np.array([0, 1.0, 0])
    p = a - a.dot(e) * e
    p /= np.linalg.norm(p)
    return p, np.cross(e, p)


def rand_v(n, mode):
    while True:
        d = rng.normal(size=3)
        d /= np.linalg.norm(d)
        if mode == 0:
            r = n * rng.random() ** (1 / 3)
        elif mode == 1:
            r = n * (1 - 10 ** rng.uniform(-6, 0))
        else:
            r = 10 ** rng.uniform(-1, 1) * 3 / n
        v = r * d
        if mode == 2:
            v[0] = np.sign(d[0]) * (1 + 10 ** rng.uniform(-3, 1)) / n
        if np.linalg.norm(v) <= n and abs(v[0]) >= 1 / n:
            return v


T, X = np.meshgrid(t, chi, indexing="ij")
ST = np.sqrt(1 - T ** 2)
for name, bf in KERNELS.items():
    w = norm(bf)
    b1 = w.max()
    W = w[:, None] / (NT * NC)
    r_band, r_pn, r_sig, viol, best = 9e9, 9e9, 9e9, 0, -9e9
    for it in range(400):
        n = rng.choice([30, 300, 3000])
        v, vs = rand_v(n, rng.integers(0, 3)), rand_v(n, rng.integers(0, 3))
        if np.linalg.norm(vs) > np.linalg.norm(v):
            v, vs = vs, v
        g, c = v - vs, (v + vs) / 2
        G, Cn = np.linalg.norm(g), np.linalg.norm(c)
        S = v.dot(v) + vs.dot(vs)
        R = G * Cn
        gh, ch = g / G, c / Cn
        tau = min(1.0, (n * n - S / 2) / R)
        p, q = frame(gh)
        sig = [T * gh[i] + ST * (np.cos(X) * p[i] + np.sin(X) * q[i]) for i in range(3)]
        z = sum(sig[i] * ch[i] for i in range(3))
        band = np.abs(z) <= tau
        xi1, xi2 = c[0] + G / 2 * sig[0], c[0] - G / 2 * sig[0]
        Sigma = band & (np.abs(xi1) >= 1 / n) & (np.abs(xi2) >= 1 / n)
        if tau > 3e-3:                      # resolution of the quadrature
            r_band = min(r_band, (W * band).sum() / tau)
            r_pn = min(r_pn, ((W * Sigma).sum() + 4 * b1 / (n * G)) / tau)
        # (3): several thresholds B
        for B in np.linalg.norm(v) * np.array([0.3, 0.72, 0.9, 0.99]):
            Phi = lambda y: np.maximum(y - B * B, 0) ** 1.25
            Tm = Phi(S / 2 + R * z) + Phi(S / 2 - R * z) - Phi(v.dot(v)) - Phi(vs.dot(vs))
            lhs = (W * Sigma * Tm).sum()
            rhs = 2 * vs.dot(vs) * np.sqrt(np.linalg.norm(v)) * (np.linalg.norm(v) >= B / np.sqrt(2)) - 0.15 * Phi(S) * (W * Sigma * (1 - np.abs(z))).sum()
            scale = Phi(S) + 1e-300
            best = max(best, (lhs - rhs) / scale)
            viol += lhs > rhs + 1e-9 * scale
    # (2): frozen pairs
    for it in range(200):
        n = rng.choice([100, 1000])
        while True:
            v = rand_v(n, 1)
            if v.dot(v) >= n * n / 2 and abs(v[0]) < n / 4:
                break
        vs = rand_v(n, rng.integers(0, 3))
        ph = rng.uniform(np.pi / 3, 2 * np.pi / 3)
        a = np.arctan2(v[2], v[1]) + ph
        rr = np.hypot(vs[1], vs[2])
        vs = np.array([vs[0], rr * np.cos(a), rr * np.sin(a)])
        g, c = v - vs, (v + vs) / 2
        G, Cn = np.linalg.norm(g), np.linalg.norm(c)
        S = v.dot(v) + vs.dot(vs)
        tau = min(1.0, (n * n - S / 2) / (G * Cn))
        if tau < 3e-3:
            continue
        gh, ch = g / G, c / Cn
        p, q = frame(gh)
        sig = [T * gh[i] + ST * (np.cos(X) * p[i] + np.sin(X) * q[i]) for i in range(3)]
        z = sum(sig[i] * ch[i] for i in range(3))
        xi1, xi2 = c[0] + G / 2 * sig[0], c[0] - G / 2 * sig[0]
        ok = (np.abs(z) <= min(tau, 1 - 1e-3)) & (np.abs(xi1) >= 1 / n) & (np.abs(xi2) >= 1 / n) & (np.abs(sig[0]) >= 1e-3)
        r_sig = min(r_sig, (W * ok).sum() / tau)
    print(f"{name:14s} b1={b1:6.2f}  min band/tau={r_band:.4f}  min (p_n+4b1/(n|g|))/tau={r_pn:.4f}  min mass(Sigma')/tau={r_sig:.4f}  (5.3): violations {viol}, max (lhs-rhs)/Phi(S)={best:.3e}", flush=True)
