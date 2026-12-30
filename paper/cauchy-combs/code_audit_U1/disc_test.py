# Curated by Paata Ivanisvili
# Tests for Proposition 13.8 in a classical case: the plane outside of several segments and circles is replaced by a slit domain with known P, Q:
# the outside of n discs, P and Q computed by least squares (Laurent series at the centres). Checked: a_1(P)-a_1(Q) real, |T-T'|<|S-S'|, omitted area (pi s/2)(1-|lambda|^2).
import numpy as np
rng = np.random.default_rng(3)
def slit(cs, rs, t, K=14, M=240):                                # P^t = z + sum b_{jk} (r_j/(z-c_j))^k with Im(e^{-it}P^t) constant on every circle
    th = 2 * np.pi * np.arange(M) / M; rows = []; rhs = []
    for i, (c, r) in enumerate(zip(cs, rs)):
        z = c + r * np.exp(1j * th); cols = []
        for cj, rj in zip(cs, rs):
            for k in range(1, K + 1):
                w = (rj / (z - cj)) ** k; cols += [np.imag(np.exp(-1j * t) * w), np.imag(np.exp(-1j * t) * 1j * w)]
        for j in range(len(cs)): cols.append(np.full(M, -1. if j == i else 0.))
        rows.append(np.array(cols).T); rhs.append(-np.imag(np.exp(-1j * t) * z))
    A = np.vstack(rows); b = np.concatenate(rhs); x, *_ = np.linalg.lstsq(A, b, rcond=None); err = abs(A @ x - b).max()
    n = len(cs); co = (x[:2 * n * K:2] + 1j * x[1:2 * n * K:2]).reshape(n, K)
    f = lambda z: z + sum(co[j, k - 1] * (rs[j] / (z - cs[j])) ** k for j in range(n) for k in range(1, K + 1))
    return f, (co[:, 0] * rs).sum(), err
cs = np.array([0, 3.1 + .7j, -1.2 + 2.9j]); rs = np.array([1., .8, .9])
P, aP, e1 = slit(cs, rs, 0.); Q, aQ, e2 = slit(cs, rs, np.pi / 2); s = (aP - aQ).real
print("residuals", e1, e2, " a_1(P)-a_1(Q) =", np.round(aP - aQ, 8))
S = lambda z: (P(z) + Q(z)) / 2; T = lambda z: (P(z) - Q(z)) / 2
z = rng.uniform(-6, 7, 4000) + 1j * rng.uniform(-6, 7, 4000); z = z[np.all(abs(z[:, None] - cs) > rs, axis=1)]
near = np.concatenate([c + r * (1 + 1e-6) * np.exp(1j * rng.uniform(0, 2 * np.pi, 400)) for c, r in zip(cs, rs)]); z = np.concatenate([z, near])
dS = abs(S(z)[:, None] - S(z)); dT = abs(T(z)[:, None] - T(z)); np.fill_diagonal(dS, 1); np.fill_diagonal(dT, 0); print("pairs", dS.size, " max |T-T'|/|S-S'| =", (dT / dS).max())
for lam in (0, .5, .3 + .6j, .9j):
    ar = 0
    for c, r in zip(cs, rs):
        th = 2 * np.pi * np.arange(4000) / 4000; w = c + r * np.exp(1j * th); f = S(w) + lam * T(w); ar += .5 * np.imag(np.conj(f) * (np.roll(f, -1) - np.roll(f, 1)) / 2).sum()
    print("lambda", lam, " omitted area", round(ar, 5), " formula", round(np.pi * s / 2 * (1 - abs(lam) ** 2), 5))
