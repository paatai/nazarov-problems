# Curated by Paata Ivanisvili
"""Test of (3.1) and of Section 3.4 (Theorem 18) with an independent implementation: the damped lattice part F_R is built for the integers of
Lambda_0 with the ranks of Lambda and evaluated at the points y of long runs in other cosets.  Phases: random, alternating, and two adversarial
choices (u_n = sign of sinc(y*-n) for y* at the lower or upper end of a run).  Printed: max of r|F_R^(y)|/(1+log+(r/d)) and the largest sum of
|F_R^(y)| over one run; both should stay bounded when N grows.  The bound for the blocks far below y is 2e/(pi eps r), so for the small eps of
the proof (0.018) saturation is not visible for N <= 10^4: the values grow slowly with log N, far below the bound 94.  With eps = 1 it is visible.
Evidence only."""
import numpy as np
EPS = None


def analytic(x):                                       # completion x^(0) + 2 sum_{n>=1} x^(n) e(n.)
    c = np.fft.fft(x)/len(x); M = len(x); c[1:M//2] *= 2; c[M//2:] = 0; return np.fft.ifft(c)*M


def test(m, phi, kind, rng):
    lam = []; run = []; x = 1.; tag = 0                # dyadic blocks: integers, except three runs in phi+Z (positions m-6, m-4, m-2)
    for i in range(m):
        n = 2**i; off = phi if i in (m-6, m-4, m-2) else 0.; B = x+off+np.arange(n); tag += off > 0
        lam += list(B); run += [tag if off else 0]*n; x = np.floor(B[-1])+2
    lam = np.array(lam); run = np.array(run); N = len(lam); r = np.arange(1, N+1.); q = np.floor(np.log2(r)).astype(int)
    M = 4*int(lam[-1]+2); M = 2**int(np.ceil(np.log2(M))); R = run == 0; n = np.round(lam[R]).astype(int); rn = r[R]; qn = q[R]
    ys = lam[run == 2]; yst = ys[0] if kind == 'lower end' else ys[-1]
    u = {'random': np.exp(2j*np.pi*rng.random(len(n))), 'alternating': (-1.)**n}.get(kind, np.sign(np.sinc(yst-n))+0j)
    F = np.zeros(M, complex); tail = np.zeros(M, complex)                      # function values at t = k/M, k = 0..M-1 (circle)
    for l in range(qn.max(), -1, -1):
        c = np.zeros(M, complex); i = qn == l
        if not i.any(): continue
        c[(-n[i]) % M] = u[i]/rn[i]; f = np.fft.ifft(c)*M                       # sum u/r e(-n t)
        F += f*np.exp(-EPS*tail); tail += analytic(np.abs(f))
    t = np.arange(M)/M; t = np.where(t >= .5, t-1, t); w = np.ones(M)
    y = lam[~R]; P = F*np.exp(2j*np.pi*phi*t); P[M//2] = F[M//2]*np.cos(np.pi*phi)             # jump of e(phi t) at t = 1/2: mean value
    H = np.fft.ifft(P)*1.0; val = np.abs(H[np.round(y-phi).astype(int) % M])                   # int_I F e(yt) dt by the trapezoidal rule
    d = np.min(np.abs(y[:, None]-lam[R][None, :]), axis=1); ry = r[~R]; k = run[~R]
    return N, np.max(ry*val/(1+np.log(np.maximum(1, ry/d)))), max(val[k == j].sum() for j in set(k)), np.max(np.abs(F)), np.max(ry*val)


if __name__ == '__main__':
    rng = np.random.default_rng(2)
    for EPS in (1., .25, 1/(16*(2+np.sqrt(2)))):
        print('eps = %.4f' % EPS)
        for phi in (.5, .25):
            for kind in ('alternating', 'lower end', 'upper end'):
                res = [test(m, phi, kind, rng) for m in (8, 10, 12, 14)]
                print('  phi=%.2f %-11s' % (phi, kind), '  '.join('N=%d: %.2f / %.2f' % v[:3] for v in res), '  largest N: max r|F^| = %.1f, sup|F| = %.1f' % (res[-1][4], res[-1][3]), flush=True)
