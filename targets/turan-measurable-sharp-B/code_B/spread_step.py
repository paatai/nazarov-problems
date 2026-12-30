# Curated by Paata Ivanisvili
# One step of the removal of an extreme frequency (well spread frequencies).
# X_e = p'/p - i lam_e, x = argmax_I |p|, e chosen with |Im(p'/p)(x) - lam_e| >= S/2.
# Compare  max_E avg_E log|X_e| - log|X_e(x)|  with  c(delta) = (1/delta) int_0^delta -log sin(pi v/(4+2v)) dv.
import numpy as np

def cdelta(d, N=200000):
    v = (np.arange(N) + 0.5) * d / N
    return np.mean(-np.log(np.sin(np.pi * v / (4 + 2 * v))))

print("delta, c(delta), log(4/delta), gain")
for d in (0.01, 0.1, 0.2, 0.3, 1 / 3, 0.4, 0.5, 0.6, 0.7, 1.0):
    c = cdelta(d)
    print("%.3f %.4f %.4f %.4f" % (d, c, np.log(4 / d), np.log(4 / d) - c))

rng = np.random.default_rng(3)
N = 400001
t = np.linspace(0, 1, N)
for n in (3, 5, 9):
    for kap in (20, 60, 200):
        worst = {0.1: -9, 0.3: -9, 0.5: -9}
        for trial in range(60):
            m = n - 1
            lam = np.sort(rng.uniform(0, 1, n)); lam = (lam - lam[0]) / (lam[-1] - lam[0]) * kap * m
            c = (rng.normal(size=n) + 1j * rng.normal(size=n)) * np.exp(rng.uniform(0, 2) * rng.normal(size=n))
            E = np.exp(1j * np.outer(t, lam))
            p = E @ c; dp = E @ (1j * lam * c)
            i = np.argmax(abs(p)); q = dp[i] / p[i]
            le = lam[0] if abs(q.imag - lam[0]) >= abs(q.imag - lam[-1]) else lam[-1]
            X = np.sort(np.abs(dp / p - 1j * le))[::-1]
            X0 = abs(q - 1j * le)
            for d in worst:
                worst[d] = max(worst[d], np.mean(np.log(X[: int(d * N)])) - np.log(X0))
        print("n", n, "kappa", kap, {d: "%.3f (c=%.3f)" % (w, cdelta(d, 20000)) for d, w in worst.items()}, flush=True)
