"""Sanity check of Lemma 4.1 (floating point; evidence only).

Bodies: K = [-1,1]^n (n = 1, 2, 3; by linear invariance also every parallelepiped) and, in the
plane, the regular hexagon and the disc.  For f = phi^{*j} we test
  (4.3)  f <= f(0) exp(1 - ||x||_L),        (4.4)  1/(e n!) <= f(0)|L| <= e,
  a^{-1} sqrt(j) h_K <= h_L <= a sqrt(j) h_K,   a = 2^{n+1} e (n (n+1)!)^{1/2},
and print the true sizes, which are far from these (deliberately crude) constants.
Run: nice -n 10 python3 lemma41.py
"""
import math
import numpy as np

E = math.e


def irwin_hall_centered(j, N=4001):
    """density of the sum of j independent uniform variables on [-1,1], on a grid of [-j,j], by repeated averaging"""
    x = np.linspace(-j, j, N if N % 2 else N + 1)
    # closed form with exact alternating sum in long double is unstable for large j; use the Fourier inversion
    t = np.linspace(0, 60 / math.sqrt(j) + 40, 40001)
    dt = t[1] - t[0]
    with np.errstate(divide='ignore', invalid='ignore'):
        s = np.where(t == 0, 1.0, np.sin(t) / np.where(t == 0, 1, t))**j
    w = np.ones_like(t); w[0] = w[-1] = 0.5
    f = np.array([(np.cos(xx * t) * s * w).sum() for xx in x]) * dt / math.pi
    return x, f


def a_of(n):
    return 2**(n + 1) * E * math.sqrt(n * math.factorial(n + 1))


print('K = [-1,1]^n: 1-dimensional marginal f_1 of phi^{*j}')
allok = True
for j in (2, 3, 4, 6, 10, 20, 50):
    x, f = irwin_hall_centered(j, 1601)
    f0 = f[len(f) // 2]
    lf = np.where(f > 1e-9 * f0, np.log(np.maximum(f, 1e-300) / f0), -np.inf)
    xp, lp = x[len(x) // 2:], lf[len(x) // 2:]
    assert np.all(np.diff(lp[np.isfinite(lp)]) <= 1e-7)          # even and decreasing on the half line
    inv = lambda lev: np.interp(lev, -lp[np.isfinite(lp)], xp[np.isfinite(lp)])   # x with log f(x)/f(0) = -lev
    for n in (1, 2, 3):
        a = a_of(n)
        # support function of L in the directions e_1 and (1,...,1)
        r1 = inv(1.0) / math.sqrt(j)                               # h_L(e_1)/(sqrt j h_K(e_1)), h_K(e_1) = 1
        r2 = inv(1.0 / n) / math.sqrt(j)                           # h_L(1..1)/(sqrt j h_K(1..1)), h_K = n, h_L = n*inv(1/n)
        # |L| = volume of {sum -log(f_1(x_i)/f_1(0)) <= 1}
        g = np.linspace(-inv(1.0), inv(1.0), 241)
        pot = -np.interp(np.abs(g), xp[np.isfinite(lp)], lp[np.isfinite(lp)])
        if n == 1:
            vol = 2 * inv(1.0)
        elif n == 2:
            vol = sum(2 * inv(max(0.0, 1 - q)) for q in pot[1:-1]) * (g[1] - g[0])
        else:
            vol = 0.0
            for q in pot[1:-1:4]:
                for q2 in pot[1:-1:4]:
                    if q + q2 < 1:
                        vol += 2 * inv(1 - q - q2)
            vol *= (4 * (g[1] - g[0]))**2
        F0 = f0**n
        ok = (1 / (E * math.factorial(n)) <= F0 * vol <= E) and all(1 / a <= r <= a for r in (r1, r2))
        # (4.3) on the axis and on the diagonal
        for q_x, val in ((xp / inv(1.0), lp), (xp / inv(1.0 / n), n * lp)):
            m = np.isfinite(val)
            ok &= bool(np.all(val[m] <= 1 - q_x[m] + 1e-6))
        allok &= ok
        print('  j=%2d n=%d  |K|f(0)j^(n/2)=%.4f  f(0)|L|=%.3f in [%.3f,%.3f]  h_L/(sqrt j h_K)=%.3f,%.3f  a=%.0f  %s'
              % (j, n, 2**n * F0 * j**(n / 2), F0 * vol, 1 / (E * math.factorial(n)), E, r1, r2, a, ok))

print('planar bodies by FFT')
for name in ('hexagon', 'disc'):
    N, X = 1024, 24.0
    g = (np.arange(N) - N // 2) * (2 * X / N)
    xx, yy = np.meshgrid(g, g, indexing='ij')
    if name == 'disc':
        inside = xx**2 + yy**2 <= 1
        hK = lambda th: 1.0
    else:
        c = [np.abs(xx * math.cos(t) + yy * math.sin(t)) for t in (0, math.pi / 3, 2 * math.pi / 3)]
        inside = np.max(c, axis=0) <= 1
        V = [(math.cos(t), math.sin(t)) for t in np.pi / 6 + np.arange(6) * np.pi / 3]
        hK = lambda th: max((2 / math.sqrt(3)) * (v[0] * math.cos(th) + v[1] * math.sin(th)) for v in V)
    h2 = (g[1] - g[0])**2
    area = inside.sum() * h2
    phi = inside / area
    ft = np.fft.fft2(np.fft.ifftshift(phi)) * h2
    for j in (2, 5, 12, 40):
        f = np.fft.fftshift(np.real(np.fft.ifft2(ft**j))) / h2
        f0 = f[N // 2, N // 2]
        L = f >= f0 / E
        vol = L.sum() * h2
        rat = []
        for th in np.linspace(0, math.pi, 25):
            rat.append((xx[L] * math.cos(th) + yy[L] * math.sin(th)).max() / (math.sqrt(j) * hK(th)))
        a = a_of(2)
        ok = 1 / (2 * E) <= f0 * vol <= E and 1 / a <= min(rat) and max(rat) <= a and f.max() <= f0 * (1 + 1e-9)
        allok &= ok
        print('  %-8s j=%2d |K|f(0)j=%.4f f(0)|L|=%.3f  h_L/(sqrt j h_K) in [%.3f,%.3f]  %s' % (name, j, area * f0 * j, f0 * vol, min(rat), max(rat), ok))
print('ALL OK' if allok else 'SOME CHECK FAILED')
