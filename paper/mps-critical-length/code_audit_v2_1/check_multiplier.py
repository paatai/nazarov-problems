"""Curated by Paata Ivanisvili
Independent test of the multiplier V_k(y) = sum_m w_m/(y+2D+m) * sum_m w_m/(y+5D+m), w_m = 1-|m|/D, D = 2^k, and of the functions T_k with
hat T_k = V_k hat S for frequencies mu_n = n + delta_n, |delta_n| <= ell < 1/4 (second theorem). Evidence only.
hat S is the Lagrange interpolation series with S_0(y) = sin(pi y) prod_{delta_n != 0} (y-mu_n)/(y-n); values are taken on the coset 1/2+Z (Parseval)."""
import time
import numpy as np
rng = np.random.default_rng(7)


def V(y, k):
    D = 2 ** k; m = np.arange(-D + 1, D); w = 1 - np.abs(m) / D; out = np.empty(len(y))
    for c in np.array_split(np.arange(len(y)), max(1, len(y) * len(m) // 2 ** 24)): out[c] = (w / (y[c, None] + 2 * D + m)).sum(1) * (w / (y[c, None] + 5 * D + m)).sum(1)
    return out


def part1():
    for k in range(0, 13):
        D = 2. ** k; yp = np.concatenate([np.linspace(0, 8 * D, 3000), D * np.logspace(1, 3, 300)]); v = V(yp, k)
        n = rng.integers(-8 * D, 1, 4000); yn = np.concatenate([n + rng.uniform(-.5, .5, 4000), n[:1500] + rng.choice([-1, 1], 1500) * 10. ** rng.uniform(-6, -1, 1500), -D * np.logspace(.9, 3, 400) - .37]); yn = yn[(yn < 0) & (yn != np.round(yn))]
        q = np.abs(V(yn, k)) * (1 + np.abs(yn) / D) ** 2 / (1 + 1 / np.abs(yn - np.round(yn)))
        yh = np.concatenate([.5 + np.arange(-12 * D, 12 * D), -D * np.round(np.logspace(1.1, 3, 200)) - .5]); vh = np.abs(V(yh, k)); one = lambda c: max(abs((np.maximum(0, 1 - np.abs(np.arange(-D + 1, D)) / D) / (h + np.arange(-D + 1, D))).sum()) for h in yh[np.abs(yh + c * D) < 2 * D][::max(1, int(D) // 64)] + c * D)
        half = 'y in 1/2+Z: max |V|(1+|y|/D)^2 = %.2f, largest single sum with |h|<2D = %.2f (bound 6)' % ((vh * (1 + np.abs(yh) / D) ** 2).max(), one(2))
        print('k=%2d  y>=0: min V/(D/(y+6D))^2 = %.3f, max V/(D/(y+D))^2 = %.3f   y<0: max |V|(1+|y|/D)^2/(1+1/dist) = %.2f   %s' % (k, (v * ((yp + 6 * D) / D) ** 2).min(), (v * ((yp + D) / D) ** 2).max(), q.max(), half), flush=True)


def part2(ell, kind, k, nmax):
    n = np.arange(1, nmax + 1)
    if kind == 'random': d = rng.uniform(-ell, ell, nmax)
    elif kind == 'step': d = -ell * np.sign(n - 1.4 * 2 ** k)
    else:
        d = np.empty(nmax); i = 0; sg = 1
        while i < nmax: r = int(rng.integers(1, 2 ** max(1, k - 1))); d[i:i + r] = sg * ell; i += r; sg = -sg
    mu = n + d; R = np.flatnonzero((mu >= (2 ** k if k else 0)) & (mu < 2 ** (k + 1))); K = 24 * 2 ** k; y = .5 + np.arange(-K, K)
    lS = np.zeros(2 * K)
    for c in np.array_split(np.arange(2 * K), max(1, 2 * K * nmax // 2 ** 24)): lS[c] = np.log(np.abs((y[c, None] - mu) / (y[c, None] - n))).sum(1)
    sS = np.sign(np.sin(np.pi * y)) * np.array([np.prod(np.sign((v - mu[max(0, int(v) - 2):int(v) + 3]) / (v - n[max(0, int(v) - 2):int(v) + 3]))) if 0 < v < nmax else 1. for v in y])
    A = np.abs(mu[R, None] - mu); B = np.abs(mu[R, None] - n); A[np.arange(len(R)), R] = 1; B[np.arange(len(R)), R] = 1
    lSp = (np.log(A) - np.log(B)).sum(1) + np.log(np.where(d[R] != 0, np.abs(np.sin(np.pi * mu[R])) / np.where(d[R] != 0, np.abs(d[R]), 1), np.pi))
    best = np.zeros(3); Vy = V(y, k); Vm = V(mu[R], k)
    for u in ((-1.) ** R, np.ones(len(R)), np.exp(2j * np.pi * rng.random(len(R)))):
        b = u / mu[R] / Vm; co = b * (-1.) ** n[R] * np.exp(-lSp); S = np.array([(co / (v - mu[R])).sum() for v in y]) * np.exp(lS) * sS; E = Vy * S
        up = y >= 2 ** (k + 1); best = np.maximum(best, [2 ** (k / 2) * np.sqrt((abs(E) ** 2).sum()), abs(E).sum(), 2 ** (k / 2) * np.sqrt((abs(E[up]) ** 2).sum()) * 4])
    return best


if __name__ == '__main__':
    t0 = time.time(); part1()
    print('T_k: 2^(k/2)||T_k||_2, sum_{1/2+Z}|hat T_k| (a bound for sup|T_k|), decay constant at lambda = 2^(k+1) (maximum over three phase patterns)')
    for ell in (.1, .2, .24):
        for kind in ('random', 'step', 'runs'): print('ell=%.2f %-7s' % (ell, kind), '   '.join('k=%d: %5.1f %6.1f %5.2f' % ((k,) + tuple(part2(ell, kind, k, 4 * 2 ** k))) for k in (0, 2, 4, 6, 8)), flush=True)
    print('time %.0f s' % (time.time() - t0))
