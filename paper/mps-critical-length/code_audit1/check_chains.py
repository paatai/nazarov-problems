# Curated by Paata Ivanisvili
"""Numerical test of the optional section on chains (floating point, not used in any proof).

Part 1.  For the sets Lambda_n (n = 11) and i odd: the relations P_lambda(mu) = delta, and for p_i = sum beta_lambda Psi_lambda with six
         families beta of norm 1 the constants in |p_i| <= C, ||p_i||_3 <= C 2^{-i/3}, in the weighted l^2 bound, and 2^{i/2} ||p_i||_2,
         which is not bounded.
Part 2.  The iteration of the proof: F with Fhat(lambda) = u_lambda / r(lambda) on Lambda_n for several unimodular u.  Printed: the largest
         ratio of the norms of two successive remainders and max |F|; eps = 0.7 in both damping steps.
"""
import numpy as np

rng = np.random.default_rng(5)
EPS = 0.7


def D(x):
    m = np.floor(np.log2(x))
    return 2.0 ** (-m) * np.minimum(x - 2 ** m + 1, 2 ** (m + 1) - x)


class Chain:
    def __init__(self, n):
        self.n, self.A = n, [i for i in range(1, n + 1) if i % 2]
        self.blocks = {i: np.arange(2 ** i, 2 ** (i + 1) - 1) + (.5 if i % 2 else 0.) for i in range(1, n + 1)}
        self.S = np.concatenate([self.blocks[i] for i in self.A])
        self.J = np.concatenate([np.arange(2 ** i, 2 ** (i + 1)) for i in self.A]).astype(float)
        self.z = {i: 1.5 * 2 ** i - .5 + 1j * 2 ** i for i in self.A}
        self.X = {i: self.matrix(i) for i in self.A}

    def logQ(self, x):                      # log|Q| and phase; residue-type values at J, derivative at S
        a, b = x - self.S, x - self.J
        s, ph = 0., 1. + 0j
        for z in self.z.values():
            s += np.log(abs(x - z))
            ph *= (x - z) / abs(x - z)
        zero, pole = np.abs(a) < 1e-9, np.abs(b) < 1e-9
        a, b = a[~zero], b[~pole]
        s += np.log(np.abs(a)).sum() - np.log(np.abs(b)).sum()
        ph *= (-1.) ** (np.sum(a < 0) + np.sum(b < 0))
        if pole.any():
            return s + np.log(np.pi), ph * np.cos(np.pi * x)
        sn = np.sin(np.pi * x)
        return s + np.log(abs(sn)), ph * np.sign(sn)

    def matrix(self, i):                    # P_lambda(n), n in J, lambda in block i
        lam = self.blocks[i]
        ql, qn = [self.logQ(x) for x in lam], [self.logQ(x) for x in self.J]
        ls, lp = np.array([q[0] for q in ql]), np.array([q[1] for q in ql])
        ns, npf = np.array([q[0] for q in qn]), np.array([q[1] for q in qn])
        T = self.J[:, None]
        return np.exp(ns[:, None] - ls[None, :]) * (npf[:, None] / lp[None, :]) * (lam - self.z[i]) / ((T - lam) * (T - self.z[i]))


def norm3(p):
    return (np.abs(p) ** 3).mean() ** (1 / 3)


ch = Chain(11)
for i in ch.A[:-1]:
    lam, M = ch.blocks[i], ch.X[i]
    Lam = np.concatenate(list(ch.blocks.values()))
    pick = rng.choice(len(Lam), 60)
    err = np.abs(np.sinc(Lam[pick][:, None] - ch.J[None, :]) @ M - (np.abs(Lam[pick][:, None] - lam) < 1e-9)).max()
    d, res = D(lam), []
    for beta in [np.ones(len(lam)), (-1.) ** np.arange(len(lam)), np.exp(2j * np.pi * rng.random(len(lam))),
                 np.exp(1j * np.pi * np.arange(len(lam)) ** 2 / len(lam)), d ** (-.35), (d < 4 * 2. ** -i) * 1.]:
        beta = beta / (2 ** (i / 2) * np.sqrt((np.abs(beta) ** 2 * d ** -.25).sum()))
        a = M @ beta
        inside = (ch.J >= 2 ** i) & (ch.J < 2 ** (i + 1))
        G = 2 ** 14
        c = np.zeros(G, complex)
        c[(-ch.J.astype(int)) % G] = a
        p = np.fft.ifft(c) * G
        res.append((np.abs(p).max(), 2 ** (i / 3) * norm3(p), 2 ** (i / 2) * np.sqrt((np.abs(a[inside]) ** 2 * D(ch.J[inside]) ** .25).sum()),
                    2 ** (i / 2) * np.sqrt((np.abs(p) ** 2).mean())))
    r = np.array(res).max(0)
    print(f"i={i}: error {err:.0e}; max|p| {r[0]:.3f}, 2^(i/3)||p||_3 {r[1]:.3f}, weighted l2 {r[2]:.3f}, 2^(i/2)||p||_2 {r[3]:.3f}", flush=True)


def completion(v):
    N = len(v)
    c = np.fft.fft(v) / N
    h = np.zeros(N, complex)
    h[0] = c[0].real
    h[1:N // 2] = 2 * c[1:N // 2]
    return np.fft.ifft(h) * N


def damped(pieces, C0, eps, N):
    F, tot = np.zeros(N, complex), np.zeros(N, complex)
    for i in sorted(pieces, reverse=True):
        F += pieces[i] * np.exp(-eps * tot)
        tot += completion(np.abs(pieces[i]) / C0)
    return F


def star(ch, e):
    return max(2 ** (m / 2) * np.sqrt((np.abs(e[m]) ** 2 * D(ch.blocks[m]) ** -.25).sum()) for m in ch.blocks)


for n in range(4, 11):
    ch = Chain(n)
    N = 2 ** (n + 4)
    k = np.fft.fftfreq(N, 1 / N)

    def values(F):
        c = np.fft.fft(F) / N
        out = {}
        for m, b in ch.blocks.items():
            if m % 2:
                out[m] = np.concatenate([np.sinc(b[s:s + 64, None] + k[None, :]) @ c for s in range(0, len(b), 64)])
            else:
                out[m] = c[(-b.astype(int)) % N]
        return out

    def poly(freq, a):
        c = np.zeros(N, complex)
        c[(-freq.astype(int)) % N] = a
        return np.fft.ifft(c) * N
    worst, sup = 0, 0
    r0, rank = 0, {}
    for m, b in ch.blocks.items():
        rank[m] = r0 + 1 + np.arange(len(b))
        r0 += len(b)
    for kind in ['ones', 'signs', 'random', 'chirp']:
        u = {m: {'ones': np.ones(len(b)), 'signs': (-1.) ** np.arange(len(b)), 'random': np.exp(2j * np.pi * rng.random(len(b))),
                 'chirp': np.exp(1j * np.pi * np.arange(len(b)) ** 2 / len(b))}[kind] for m, b in ch.blocks.items()}
        e = {m: u[m] / rank[m] for m in ch.blocks}
        F, size = np.zeros(N, complex), star(ch, e)
        for step in range(6):
            t = star(ch, e)
            g = {m: e[m] / t for m in e}
            F1 = damped({m: poly(ch.blocks[m], g[m]) for m in ch.blocks if m % 2 == 0}, 1., EPS, N)
            v = values(F1)
            beta = {m: g[m] - v[m] for m in ch.A}
            F1 = F1 + damped({m: poly(ch.J, ch.X[m] @ beta[m]) for m in ch.A}, 1., EPS, N)
            v = values(F1)
            F += t * F1
            e = {m: t * (g[m] - v[m]) for m in e}
            worst = max(worst, star(ch, e) / t)
        sup = max(sup, np.abs(F).max())
    print(f"n={n} (N={r0}): largest contraction factor {worst:.3f}, max|F| {sup:.3f}, last remainder {star(ch, e):.1e}", flush=True)
