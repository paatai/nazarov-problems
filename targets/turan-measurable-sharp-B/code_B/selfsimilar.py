# Curated by Paata Ivanisvili
# Large-n stress test of (H') with self-similar sums  P(t) = sum_{j in Z} b^j ( e^{i q^j t} - Taylor_{L-1}(i q^j t) ),  q^{-L} < |b| < q^{-(L-1)},
# P(q t) = b^{-1} P(t).  Truncations are n-term sums (plus at most L extra terms) and every period of scales uses ONE term, so (H') requires
#    I(q,b) = int_1^q log|P(t)/P(-t)| dt/t  <=  pi^2/2 .
import sys, time, math
import numpy as np
from scipy.optimize import minimize


def P(t, q, b, L):
    t = np.asarray(t, float)
    lb = np.log(np.abs(b)); lq = np.log(q)
    rp = -(lb + (L - 1) * lq); rm = lb + L * lq
    jp = int(math.ceil(20 / rp)); jm = int(math.ceil(20 / rm))
    j = np.arange(-jm, jp + 1)
    x = 1j * np.exp(j * lq)[:, None] * t[None, :]
    small = np.abs(x) < 0.7
    val = np.zeros(x.shape, complex)
    xs = np.where(small, x, 0)
    term = xs ** L / math.factorial(L); acc = term.copy()
    for l in range(L + 1, L + 18):
        term = term * xs / l; acc += term
    xb = np.where(small, 0, x)
    big = np.exp(1j * np.mod(xb.imag, 2 * np.pi)) - sum(xb ** l / math.factorial(l) for l in range(L))
    val = np.where(small, acc, big)
    w = np.exp(j * lb + 1j * j * np.angle(b))
    return (w[:, None] * val).sum(axis=0)


def I(q, b, L, M=64):
    u = (np.arange(M) + 0.5) / M
    t = q ** u
    f = np.log(np.abs(P(t, q, b, L))) - np.log(np.abs(P(-t, q, b, L)))
    return f.mean() * np.log(q)


if __name__ == '__main__':
    rng = np.random.default_rng(0)
    B = np.pi ** 2 / 2
    for q in (10.0, 5.0, 3.0, 2.0, 1.5):
        for L in (1, 2, 3):
            t0 = time.time()
            best = (0,)
            def f(z):
                th = 0.12 + 0.76 / (1 + np.exp(-z[0]))
                b = q ** (-(L - 1) - th) * np.exp(1j * z[1])
                return -I(q, b, L)
            for s in range(5):
                z0 = [rng.normal(), rng.uniform(-np.pi, np.pi)]
                r = minimize(f, z0, method='Nelder-Mead', options=dict(maxiter=40, xatol=1e-3, fatol=1e-5))
                if -r.fun > best[0]:
                    best = (-r.fun, r.x)
                if time.time() - t0 > 12:
                    break
            th = 0.12 + 0.76 / (1 + np.exp(-best[1][0]))
            b = q ** (-(L - 1) - th) * np.exp(1j * best[1][1])
            print('q %.2f L %d: max I/(pi^2/2) = %.5f (fine grid %.5f) at theta=%.3f arg b=%.3f  (time %.0f)' % (q, L, best[0] / B, I(q, b, L, 1500) / B, th, np.mod(best[1][1] + np.pi, 2 * np.pi) - np.pi, time.time() - t0))
            sys.stdout.flush()
