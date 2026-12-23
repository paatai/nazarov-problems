# Curated by Paata Ivanisvili
# Proposition 3 (construction), R1 and R2: direct numerical test.
import numpy as np, math
rng = np.random.default_rng(3)
W, n = 32.0, 2 ** 16                      # circle of length W instead of the line
dt = W / n
t = (np.arange(n) - n // 2) * dt


def one_sided(v):                         # h with Re h = v, superposition of e(xi t), xi >= 0
    V = np.fft.fft(np.fft.ifftshift(v))
    V[1:n // 2] *= 2
    V[n // 2:] = 0
    return np.fft.fftshift(np.fft.ifft(V))


def freq(N, kind):
    if kind == 0:
        gaps = np.ones(N - 1)
    elif kind == 1:
        gaps = 1 + rng.exponential(0.5, N - 1)
    elif kind == 2:
        gaps = 1 + (rng.random(N - 1) < .15) * rng.uniform(0, 30, N - 1)
    else:
        gaps = 1 + .5 * (rng.random(N - 1) < .5)
    return np.concatenate([[0.0], np.cumsum(gaps)])


def cutoffs(L, M, kind):
    I = np.abs(t) <= L / 2
    out = []
    for m in range(M + 1):
        if kind == 0:
            ph = np.maximum(1 - 2 * np.abs(t) / L, 0).astype(complex)
        else:
            x = np.clip(t / (L / 2), -1, 1)
            c = rng.normal(size=5) + 1j * rng.normal(size=5)
            ph = (1 - x ** 2) * sum(c[i] * np.exp(1j * i * 2 * x) for i in range(5)) * I
            ph = ph / np.abs(ph).max()
        out.append(ph)
    return out


ys = np.concatenate([np.linspace(.02, 5, 150), np.linspace(5.1, 60, 200)])
worst_sup = worst_err = 0
min_main = 9e9
cnt = 0
for L in (1.0, 0.5, 2.0):
    Ig = np.abs(t) <= L / 2 + 1e-12
    tg = t[Ig]
    EY = np.exp(2j * np.pi * np.outer(ys, tg)) * dt
    for N in (7, 20, 63):
        for kind in range(4):
            for ck in (0, 1):
                lam = freq(N, kind)
                u = np.ones(N) if ck == 0 else np.exp(2j * np.pi * rng.random(N))
                j = np.arange(1, N + 1)
                mj = np.floor(np.log2(j) + 1e-12).astype(int)
                M = mj[-1]
                ph = cutoffs(L, M, ck)
                B = max(np.abs(EY @ p[Ig] * ys ** 1.5).max() for p in ph)
                A = 1.0
                X = np.exp(-2j * np.pi * np.outer(tg, lam))
                f = np.array([X[:, mj == m] @ (u / j)[mj == m] for m in range(M + 1)])
                for eps in (1.0, 0.3, 0.1):
                    g = np.zeros(n, complex)
                    F = np.zeros(len(tg), complex)
                    for m in range(M, -1, -1):
                        F += ph[m][Ig] * f[m] * np.exp(-eps * g[Ig])
                        v = np.zeros(n)
                        v[Ig] = np.abs(f[m])
                        g = g + one_sided(v)
                    P = sum((ph[m][Ig] * f[m]) @ np.conj(X) * dt for m in range(M + 1))
                    mk = F @ np.conj(X) * dt
                    K = math.pi ** 2 / 4 * (L + 1)
                    C = 28 * A * K + 34 * B * math.sqrt(K)
                    worst_sup = max(worst_sup, np.abs(F).max() / (2 * A / eps))
                    worst_err = max(worst_err, (np.abs(mk - P) * j / eps).max() / C)
                    if ck == 0:
                        min_main = min(min_main, (P.real * j).min() / (L / 2))
                    cnt += 1
print("Proposition 3: %d models; max sup|F|/(2A/eps) = %.3f; max k|m_k-P_k|/(C eps) = %.4f" % (cnt, worst_sup, worst_err))
print("R1: min over k of k P_k/(L/2) = %.4f (>= 1 up to the quadrature error)" % min_main)

# R2
x = (np.arange(40000) + .5) / 40000 - .5
bad = 0
best = 9e9
for _ in range(400):
    N = int(rng.integers(1, 12))
    lam = np.sort(rng.uniform(-10, 10, N) * 10 ** rng.uniform(-1, .7))
    a = rng.exponential(size=N) * (rng.random(N) < .8)
    lhs = np.abs(np.exp(2j * np.pi * np.outer(x, lam)) @ a).mean()
    d = lam[1:] - lam[0]
    rhs = (a[1:] * (1 - np.sinc(d)) / d).sum() / math.pi
    bad += lhs < rhs * (1 - 1e-6) - 1e-9
    if rhs > 0:
        best = min(best, lhs / rhs)
s = np.sinc(np.linspace(1, 60, 2000001)).max()
print("R2: violations %d of 400, smallest quotient %.3f; max of sinc on [1,60] = %.5f" % (bad, best, s))
