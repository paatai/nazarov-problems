# Curated by Paata Ivanisvili
"""Hostile check of Lemmas 1 and 2 of constructor_A.md (quasiperiodic-halos): direct evaluation, no use of the proof.

Lemma 2: P_m 1_R(k) = sum_h nu(h) 1_R(k-h) e(-m(k-h).theta) against (1-e(-mF(k/N)))/(2 pi i m).
Lemma 1: sup over xi of sum_{m<=M} |nu^(xi+m theta)| (random xi, and xi = -m_0 theta + small), for several N and M = N^a.
Run: nice -n 10 python3 check_lemmas.py > check_lemmas.out"""
import numpy as np

rng = np.random.default_rng(223)
TH = {"(sqrt2-1, sqrt3-1)": (2 ** .5 - 1, 3 ** .5 - 1),
      "(c, c^2), c=2^(1/3)-1": (2 ** (1 / 3) - 1, (2 ** (1 / 3) - 1) ** 2),
      "(golden, 0)": ((5 ** .5 - 1) / 2, 0.0)}


def nu1(h0):
    u = np.ones(2 * h0 + 1) / (2 * h0 + 1)
    v = np.convolve(u, u)
    return np.convolve(v, v)                       # support -4h0..4h0


def F_cone(x, y):                                   # = 1 on |z|<=1/2, 0 for |z|>=3/2
    return np.clip(1.5 - np.hypot(x, y), 0, 1)


def F_star(x, y):                                   # non-concave, Lipschitz: = 1 near 0, with ridges
    r, a = np.hypot(x, y), np.arctan2(y, x)
    return np.clip(1.4 - r * (1 + 0.5 * np.cos(3 * a)), 0, 1)


print("Lemma 2: max over 60 random k (with 0<F<1 for most of them) of |P_m 1_R(k) - prediction|")
for name, th in TH.items():
    for Fn, F in (("cone", F_cone), ("star", F_star)):
        for N in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
            h0 = int(N ** .5 // 8)
            w = nu1(h0)
            H = np.arange(-4 * h0, 4 * h0 + 1)
            ks = []
            while len(ks) < 60:
                z = rng.uniform(-1.6, 1.6, 2)
                if 0.02 < F(*z) < 0.98 or len(ks) % 6 == 0:
                    ks.append(np.round(z * N))
            err = {m: 0.0 for m in (1, 2, 5, 20)}
            for k in ks:
                a = k[0] - H[:, None]
                b = k[1] - H[None, :]
                t = np.mod(a * th[0] + b * th[1], 1.0)
                ind = t < F(a / N, b / N)
                W = w[:, None] * w[None, :]
                u = F(k[0] / N, k[1] / N)
                for m in err:
                    p = (W * ind * np.exp(-2j * np.pi * m * t)).sum()
                    err[m] = max(err[m], abs(p - (1 - np.exp(-2j * np.pi * m * u)) / (2j * np.pi * m)))
            print("  theta=%-22s F=%-4s N=%8d h0=%4d: %s" % (name, Fn, N, h0, "  ".join("m=%d: %.4f" % (m, e) for m, e in err.items())))

print("Lemma 1: max over 4000 xi of sum_{m<=M}|nu^(xi+m theta)|")


def nuhat(h0, eta):
    s = np.sin(np.pi * eta)
    n = 2 * h0 + 1
    with np.errstate(divide="ignore", invalid="ignore"):
        d = np.where(np.abs(s) < 1e-12, 1.0, np.sin(np.pi * n * eta) / (n * np.where(np.abs(s) < 1e-12, 1, s)))
    return d ** 4


for name, th in TH.items():
    for N in (10 ** 4, 10 ** 6, 10 ** 8):
        h0 = int(N ** .5 // 8)
        for a in (0.1, 0.25, 0.5):
            M = int(N ** a)
            m = np.arange(1, M + 1)
            best = 0.0
            for i in range(4000 if M < 200 else 400):
                xi = rng.uniform(0, 1, 2) if i % 2 else -rng.integers(1, M + 1) * np.array(th) + rng.normal(0, 1 / h0, 2)
                best = max(best, np.abs(nuhat(h0, xi[0] + m * th[0]) * nuhat(h0, xi[1] + m * th[1])).sum())
            print("  theta=%-22s N=%.0e M=N^%.2f=%5d: %.4f" % (name, N, a, M, best))
