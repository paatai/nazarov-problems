# Curated by Paata Ivanisvili
# Hostile audit of Lemmas 2.1, 2.2 (removal of one extreme frequency). Integer frequencies 0=k_0<...<k_m=N: q(t)=e^{-iNt/2}P(e^{it}), S=N.
# Exact formula (derived in the report): F(z) = -i sum_k 1/(1-zeta/beta_k), zeta=e^{iz}, beta_k = root alpha_k of P if |alpha_k|>=1, 1/conj(alpha_k) otherwise.
# Checks: (a) |q'/q -+ iS/2| <= |F| on R; (b) Im F <= -S/2; (c) C_1 = sup (|F(xi+iY)|-S)Y/m; Lemma 2.2: mean over [0,X] of v=log(2|F|/S) against r=SX/m.
import numpy as np, sys
from multiprocessing import Pool
def roots(ks, c):
    N = ks[-1]; co = np.zeros(N + 1, complex); co[ks] = c; return np.roots(co[::-1])
def job(seed):
    rng = np.random.default_rng(seed); A = 9.; B = 9.; C1 = 0.; out = []; res = 0.
    for _ in range(6):
        m = int(rng.integers(1, 7)); N = int(rng.integers(max(m, 8), 260)); kind = int(rng.integers(0, 4))
        if kind == 0: ks = np.sort(rng.choice(np.arange(1, N), m - 1, replace=False)) if m > 1 else np.array([], int)
        elif kind == 1: # two clusters
            k = int(rng.integers(0, m)); ks = np.unique(np.concatenate([np.arange(1, k + 1), N - np.arange(1, m - k)])).astype(int)
        elif kind == 2: ks = np.unique((N ** rng.random(max(m - 1, 0))).astype(int)); ks = ks[(ks > 0) & (ks < N)]
        else: h = max(1, N // m); N = h * m; ks = h * np.arange(1, m)
        ks = np.concatenate([[0], ks, [N]]).astype(int); mm = len(ks) - 1
        if kind == 3 and rng.random() < .7:   # (1-e^{iht})^m rotated
            from math import comb
            c = np.array([comb(mm, j) * (-1.) ** j for j in range(mm + 1)]) * np.exp(1j * rng.random() * 7 * np.arange(mm + 1))
        elif rng.random() < .5: c = (rng.normal(size=mm + 1) + 1j * rng.normal(size=mm + 1)) * 10 ** (rng.uniform(-3, 3, mm + 1) * (rng.random() < .5))
        else: # zeros prescribed near 0
            T = np.sort(rng.random(mm)) * 10 ** rng.uniform(-1.2, .3); M = np.exp(1j * np.outer(T, ks)); c = np.linalg.svd(M)[2][-1].conj()
            if abs(c).min() < 1e-9: continue
        al = roots(ks, c)
        if len(al) != N or abs(al).min() < 1e-8: continue
        be = np.where(abs(al) >= 1, al, 1 / al.conj())
        F = lambda z: -1j * np.sum(1 / (1 - np.exp(1j * z)[:, None] / be[None, :]), axis=1)
        t = rng.random(300) * 6.283; E = np.exp(1j * np.outer(t, ks)); q = E @ c; dq = E @ (1j * ks * c); L = dq / q - 1j * N / 2
        ok = abs(q) > 1e-7 * abs(c).max(); Ft = F(t + 0j)
        # control of the root finder: q'/q from the roots
        L2 = 1j * np.sum(1 / (1 - al[None, :] * np.exp(-1j * t)[:, None]), axis=1) - 1j * N / 2; res = max(res, np.median(abs(L - L2)[ok] / (abs(L)[ok] + 1)))
        for s in (.5, -.5): A = min(A, np.min((abs(Ft) / (abs(L2 - 1j * s * N) + 1e-300))[ok]))
        B = min(B, np.min(-Ft.imag / (N / 2)))
        for Y in np.geomspace(1e-3, 30, 14):
            G = F(rng.random(40) * 6.283 + 1j * Y); C1 = max(C1, np.max((abs(G) - N) * Y / mm)); B = min(B, np.min(-G.imag / (N / 2)))
        for X in np.geomspace(.02, 6.2, 14):
            x0 = rng.random() * 6.283; u = x0 + (np.arange(1500) + .5) / 1500 * X
            out.append((N * X / mm, np.mean(np.log(2 * abs(F(u + 0j)) / N)), kind, mm, N))
    return A, B, C1, out, res
if __name__ == "__main__":
    with Pool(8) as P: R = P.map(job, range(int(sys.argv[1]) if len(sys.argv) > 1 else 240))
    print("control of roots (median rel. error) %.1e" % max(r[4] for r in R))
    print("(a) min |F|/|q'/q -+ iS/2| = %.9f (claim >= 1)   (b) min -Im F/(S/2) = %.9f (claim >= 1)   (c) sup (|F|-S)Y/m = %.3f" % (min(r[0] for r in R), min(r[1] for r in R), max(r[2] for r in R)))
    O = np.array([x for r in R for x in r[3]]); print("Lemma 2.2: samples", len(O))
    e = [0, .1, .3, 1, 3, 10, 30, 100, 300, 1000, 1e9]
    for a, b in zip(e[:-1], e[1:]):
        S = O[(O[:, 0] >= a) & (O[:, 0] < b)]
        if len(S): print("  r=SX/m in [%g,%g): max mean v = %.4f, min = %.4f  (%d samples), log 2 = 0.6931" % (a, b, S[:, 1].max(), S[:, 1].min(), len(S)))
