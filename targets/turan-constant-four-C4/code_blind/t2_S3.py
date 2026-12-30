# Curated by Paata Ivanisvili
# Test of S3 (D=1): prescribe n-1 zeros in the closed strip 0<=Re x<=2 pi, count all zeros of p in a big rectangle by the argument principle.
import random
import numpy as np
from mpmath import mp, mpf, mpc, matrix, exp, pi, lu_solve
mp.dps = 50
random.seed(777)

def coeffs(L, zs):
    n = len(L)
    for piv in range(n):
        idx = [j for j in range(n) if j != piv]
        try:
            A = matrix([[exp(1j*L[j]*z) for j in idx] for z in zs]); b = matrix([-exp(1j*L[piv]*z) for z in zs])
            c = lu_solve(A, b)
            out = [None]*n; out[piv] = mpc(1)
            for k, j in enumerate(idx): out[j] = c[k]
            return out
        except ZeroDivisionError: continue

def count(L, c, x0, x1, H):
    # winding number along the rectangle [x0,x1]x[-H,H]; terms are normalised by their maximal modulus
    lc = np.array([complex(mp.log(z)) for z in c]); lam = np.array([float(l) for l in L])
    def val(z):
        E = lc[None, :] + 1j*lam[None, :]*z[:, None]
        E = E - E.real.max(axis=1)[:, None]
        return np.exp(E).sum(axis=1), None
    M = 200001
    t = np.linspace(0, 1, M)
    path = np.concatenate([x0 + (x1-x0)*t - 1j*H, x1 + 1j*(-H + 2*H*t), x1 + (x0-x1)*t + 1j*H, x0 + 1j*(H - 2*H*t)])
    v, _ = val(path)
    d = np.angle(v[1:]/v[:-1])
    return d.sum()/(2*np.pi), np.abs(d).max()

bad = 0; tot = 0; hist = {}
for trial in range(300):
    n = random.randint(2, 7); eps = mpf(random.uniform(0.03, 0.97)); start = random.randint(0, 1)
    full = sorted([mpf(j) for j in range(8)] + [j + eps for j in range(8)]); L = full[start:start+n]
    sp = random.choice([0.5, 2, 5]); mode = trial % 3
    zs = []
    for _ in range(n-1):
        if mode == 0: re = random.uniform(0.02, 0.98)
        elif mode == 1: re = random.choice([0.01, 0.99])
        else: re = random.choice([0.01, 0.99, random.uniform(0.02, 0.98)])
        zs.append(mpc(2*pi*re, random.uniform(-sp, sp)))
    c = coeffs(L, zs)
    if c is None or min(abs(x) for x in c) == 0: continue
    r = [float(mp.log(abs(c[j]/c[j+1]))/(L[j]-L[j+1])) for j in range(n-1)]
    H = max(60.0, 3*max(abs(x) for x in r))
    w, jump = count(L, c, 0.0, 2*np.pi, H)
    if jump > 1.5: continue
    tot += 1; k = int(round(w)); hist[k-(n-1)] = hist.get(k-(n-1), 0) + 1
    if k != n-1: bad += 1; print('S3: count', w, 'n', n, 'eps', float(eps), zs)
print('S3: usable trials', tot, 'bad', bad, 'histogram of (count-(n-1)):', hist)
