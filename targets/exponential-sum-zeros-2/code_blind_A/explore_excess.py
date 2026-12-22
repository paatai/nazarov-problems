"""Exploration (evidence only): zeros of p in |z|<=r when n-1 zeros are prescribed inside.

p(z)=sum c_k e^{mu_k z}, |mu_k|<=1, c chosen so that p vanishes at n-1 given points of the disc.
Counts all zeros in |z|<=r by the argument principle in high precision; prints the excess count-(n-1).
"""
import sys, random
import mpmath as mp
mp.mp.dps = 120

def null_vector(mus, zs):
    n = len(mus)
    A = mp.matrix(n - 1, n - 1); b = mp.matrix(n - 1, 1)
    for i, z in enumerate(zs):
        for k in range(n - 1):
            A[i, k] = mp.exp(mus[k] * z)
        b[i] = -mp.exp(mus[n - 1] * z)
    x = mp.lu_solve(A, b)
    return [x[i] for i in range(n - 1)] + [mp.mpf(1)]

def count(mus, c, r, M=1200):
    while True:
        prev = None; total = mp.mpf(0); worst = 0
        first = None
        for t in range(M + 1):
            z = r * mp.expjpi(mp.mpf(2) * t / M)
            v = mp.fsum(ck * mp.exp(mk * z) for ck, mk in zip(c, mus))
            if prev is None:
                first = v
            else:
                d = mp.arg(v / prev); total += d; worst = max(worst, abs(d))
            prev = v
        if worst < 1.5 or M > 20000:
            return int(mp.nint(total / (2 * mp.pi))), float(worst)
        M *= 2

def roots(kind, n):
    if kind == 'cheb': return [mp.mpc(mp.cos(mp.pi * (2 * k + 1) / (2 * n))) for k in range(n)]
    if kind == 'unity': return [mp.expjpi(mp.mpf(2) * k / n) for k in range(n)]
    if kind == 'disc': return [mp.sqrt(random.random()) * mp.expjpi(2 * random.random()) for _ in range(n)]
    if kind == 'ends': return [mp.mpc((-1) ** k * (1 - mp.mpf(k) / (10 * n))) for k in range(n)]

def points(pat, n, r):
    if pat == 'circle': return [0.8 * r * mp.expjpi(mp.mpf(2) * j / (n - 1) + 0.1) for j in range(n - 1)]
    if pat == 'cluster': return [0.02 * r * mp.expjpi(mp.mpf(2) * j / (n - 1)) for j in range(n - 1)]
    if pat == 'imseg': return [mp.mpc(0, 0.9 * r * (2 * j - (n - 2)) / mp.mpf(n - 2 if n > 2 else 1)) for j in range(n - 1)]
    if pat == 'rand': return [r * 0.95 * mp.sqrt(random.random()) * mp.expjpi(2 * random.random()) for _ in range(n - 1)]

if __name__ == '__main__':
    random.seed(1)
    ns = [int(a) for a in sys.argv[1].split(',')]; rs = [mp.mpf(a) for a in sys.argv[2].split(',')]
    for n in ns:
        for r in rs:
            out = []
            for kind in ('cheb', 'unity', 'disc', 'ends'):
                mus = roots(kind, n)
                for pat in ('circle', 'cluster', 'imseg', 'rand'):
                    c = null_vector(mus, points(pat, n, r))
                    N, w = count(mus, c, r)
                    out.append(f'{kind}/{pat}:{N-(n-1)}{"?" if w >= 1.5 else ""}')
            print(f'n={n} r={mp.nstr(r,3)} excess  ' + '  '.join(out), flush=True)
