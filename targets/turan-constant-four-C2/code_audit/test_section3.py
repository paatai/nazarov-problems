# Curated by Paata Ivanisvili
# Hostile audit: Lemma 3.2 (log potential of mu_X), Lemma 3.3 (small spread), and the function c(d) of constructor B's Proposition E1 needed for Remark (3).
import numpy as np
from scipy.integrate import quad
C0 = 1.2784645427610738
rng = np.random.default_rng(11)
# mu on [0,1]: K0 cells, in every cell E n J is one interval of relative length d at a random/left/right position, uniform there
def pot(z, L, R):  # int log|t-z| dmu, each piece [L_i,R_i] carries mass 1/K0; exact primitive, z complex array
    z = np.atleast_1d(z)[:, None]; F = lambda w: np.where(abs(w) > 0, (w * np.log(np.where(abs(w) > 0, w, 1)) - w), 0)
    return ((F(R - z + 0j) - F(L - z + 0j)).real / (R - L)).mean(axis=1)
print("Lemma 3.2: sup over z of log|z|-int log|t-z|dmu - C_0, divided by r0 log(2/(d r0)):")
for d in (.9, .5, .1):
    row = []
    for K0 in (4, 16, 64, 256):
        r0 = 1 / K0; best = -9
        for pos in ("left", "right", "rand", "rand", "near.78"):
            c = np.arange(K0) * r0; s = {"left": 0 * c, "right": 0 * c + 1}.get(pos, rng.random(K0)); s = np.where(c < .78, 0., 1.) if pos == "near.78" else s
            L = c + s * (1 - d) * r0; R = L + d * r0
            z = np.concatenate([rng.random(3000) * 1.3, .7 + .16 * rng.random(3000), (L + R)[rng.integers(0, K0, 2000)] / 2, rng.random(1500) + 1j * r0 * rng.normal(size=1500), 3 * rng.normal(size=500) + 3j * rng.normal(size=500)]); z = z[abs(z) > 1e-9]
            best = max(best, (np.log(abs(z)) - pot(z, L, R)).max() - C0)
        row.append("K0=%d: %.3f" % (K0, best / (r0 * np.log(2 / (d * r0)))))
    print("   d=%.1f " % d, "; ".join(row))
# Lemma 3.3: sums with S X/m = eps, X=1: exact potentials impossible, use fine quadrature on E = union of cells with density d
def D(L, c, t): q = np.exp(1j * np.outer(t, L)) @ c; return np.log(abs(c.sum())) - np.log(abs(q)).mean()
import mpmath as mp
mp.mp.dps = 60; out = {}
for eps in (.03, .3, 1., 3.):
    best = -9
    for _ in range(25):
        m = int(rng.integers(1, 7)); x = np.sort(rng.random(m + 1)); x = (x - x[0]) / (x[-1] - x[0]) - .5 if m else x; Lm = [mp.mpf(float(v)) * eps * m for v in x]
        T = .7822 + .08 * rng.normal(size=m) * (rng.random() < .7); Tm = [mp.mpf(float(v)) for v in T]
        M = mp.matrix(m, m + 1)
        for i in range(m):
            for j in range(m + 1): M[i, j] = mp.expj(Lm[j] * Tm[i])
        cf = [(-1) ** j * mp.det(mp.matrix([[M[i, k] for k in range(m + 1) if k != j] for i in range(m)])) if m else mp.mpf(1) for j in range(m + 1)]
        q = lambda t: abs(mp.fsum(cj * mp.expj(l * t) for cj, l in zip(cf, Lm)))
        d, K0 = .5, 50; N = 6; ts = [(k + (1 - d) * (k < 39) * 0 + (1 - d) * (k >= 39) + d * (i + .5) / N) / K0 for k in range(K0) for i in range(N)]
        best = max(best, float(mp.log(q(mp.mpf(0))) - mp.fsum(mp.log(q(mp.mpf(t))) for t in ts) / len(ts)) / m)
    out[eps] = round(best, 4)
print("Lemma 3.3: largest D(q)/m' found for S X/m' = eps (d=.5, 50 cells, zeros near .78):", out, " C_0 = %.4f" % C0)
c = lambda d: quad(lambda v: -np.log(np.sin(np.pi * v / (4 + 2 * v))), 0, d)[0] / d
print("d, c(d), (log 2)/d, log(4/d):"); [print("   %.3f  %.4f  %.4f  %.4f" % (d, c(d), np.log(2) / d, np.log(4 / d))) for d in (.01, .1, .2, .25, .27, .3, .5, .75, 1.)]
