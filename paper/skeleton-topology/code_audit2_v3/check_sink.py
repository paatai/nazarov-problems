"""Independent numerical tests of Section 2 and of Propositions 5.4, 5.5 (floating point; evidence only).

1  Theorem 1.5(b): gradient of v at random points from the kernel formula (2.3) by quadrature, against the sum of squares of
   Proposition 2.2 for the shifted map Phi o T; random polynomials Phi and random sinks.
2  Remark 2.3(i): density 4|psi'|^2/(1-|psi|^2)^2 of a disk in the hyperbolic plane, against the sum over k.
3  Proposition 2.5(b): critical point -2/(kappa-1) for the density (1+kappa|z|^2)^(-2).
4  Remark 2.6: the quotient |grad V|/rho_D for h(rw), h = w/(1-w)^beta.
5  Proposition 5.4: signs on the circle and the saddle, for n = 60, 120, 240.
6  Proposition 5.5: the four descending separatrices for delta = 0.02 and 0.005."""
import numpy as np
from numpy.polynomial.legendre import leggauss
rng = np.random.default_rng(20261222)

xr, wr = leggauss(120); r = (xr + 1) / 2; wr = wr / 2
M = 256; th = 2 * np.pi * np.arange(M) / M
R, TH = np.meshgrid(r, th, indexing='ij'); W = R * np.exp(1j * TH); dA = (wr * r)[:, None] * np.ones(M) * 2 * np.pi / M


def grad_at_0(p, s0):
    """2 d/dzeta v(0) for the density p (formula (2.6)); the singularity 1/w is integrable in polar coordinates"""
    return ((1 / W + W.conj() - 2 * np.conj(s0)) * p * dA).sum() / np.pi


def mobius(z0): return (lambda w: (w + z0) / (1 + np.conj(z0) * w)), (lambda w: (1 - abs(z0) ** 2) / (1 + np.conj(z0) * w) ** 2)


err = 0; low = 9
for _ in range(200):
    d = rng.integers(1, 7); a = np.concatenate([[0], (rng.normal(size=d) + 1j * rng.normal(size=d)) / np.arange(1, d + 1)])
    s0 = np.exp(2j * np.pi * rng.random()); z0 = .6 * rng.random() * np.exp(2j * np.pi * rng.random())
    T, dT = mobius(z0); da = a[1:] * np.arange(1, d + 1)
    p = np.abs(np.polyval(da[::-1], T(W)) * dT(W)) ** 2
    s1 = (s0 - z0) / (1 - np.conj(z0) * s0)
    lhs = -(grad_at_0(p, s1) * s1).real
    # Taylor coefficients of Phi o T by FFT on a circle of radius .9 (T is holomorphic for |w| < 1/.6)
    N = 1024; u = 1.2 * np.exp(2j * np.pi * np.arange(N) / N); c = np.fft.fft(np.polyval(a[::-1], T(u))) / N / 1.2 ** np.arange(N)
    b = c[:200] * s1 ** np.arange(200); b[0] = 0
    rhs = ((np.arange(1, 200) - .5) * np.abs(np.diff(b)) ** 2).sum()
    err = max(err, abs(lhs - rhs) / rhs); low = min(low, rhs / (.5 * abs(np.polyval(da[::-1], z0)) ** 2 * (1 - abs(z0) ** 2) ** 2))
print('1  identity (2.5) after a Moebius shift: relative error %.1e; min of (left side)/(lower bound) = %.3f' % (err, low))

psi = lambda w: .75 * w / (1 - .2 * w); dpsi = lambda w: .75 / (1 - .2 * w) ** 2
p = 4 * np.abs(dpsi(W)) ** 2 / (1 - np.abs(psi(W)) ** 2) ** 2
lhs = -(grad_at_0(p, 1) * 1).real; tot = 0
for k in range(0, 160):
    N = 2048; rad = 1.0; u = rad * np.exp(2j * np.pi * np.arange(N) / N); c = np.fft.fft(2 * psi(u) ** (k + 1) / np.sqrt(k + 1)) / N / rad ** np.arange(N)
    b = c[:600].copy(); b[0] = 0; tot += ((np.arange(1, 600) - .5) * np.abs(np.diff(b)) ** 2).sum()
print('2  hyperbolic plane: %.8f (quadrature) %.8f (sum over k)' % (lhs, tot))

for kap in (3.5, 5, 20):
    x0 = -2 / (kap - 1); T, dT = mobius(x0); p = np.abs(dT(W)) ** 2 / (1 + kap * np.abs(T(W)) ** 2) ** 2
    print('3  kappa = %4.1f: gradient at -2/(kappa-1): %.1e' % (kap, abs(grad_at_0(p, 1.0))))

for beta, rr in ((.5, .99), (.9, .9999), (.99, 1 - 1e-7), (.999, 1 - 1e-9)):
    m = np.arange(1, 4000001); eps = 1 - beta
    lc = np.concatenate([[0], np.cumsum(np.log1p(-eps / m[:-1]))]); b = np.exp(lc + m * np.log(rr)); b = np.concatenate([[0], b])
    print('4  beta = %.3f, r = 1-%.0e: quotient >= %.4f (first %d terms), c_m <= m^-eps: %s' % (beta, 1 - rr, ((m - .5) * np.diff(b) ** 2).sum() / rr ** 2, len(m), bool((lc <= -eps * np.log(m) + 1e-12).all())))

for n in (60, 120, 240):
    Rn = np.sqrt(n + .5); rho = Rn - .5; N = n + 1; q = (rho / Rn) ** N; kn = 2 * N * N * q / (1 - q) ** 2
    t = np.linspace(1e-6, np.pi - 1e-6, 400001)
    du = -.5 * np.tan(t / 2) + 2 * N * q * np.sin(N * t) / (1 + q * q - 2 * q * np.cos(N * t)) - 2 * Rn * rho * np.sin(t) / (Rn ** 2 + rho ** 2 - 2 * Rn * rho * np.cos(t))
    zj = -rho * np.exp(2j * np.pi * np.arange(1, n + 1) / N); s = -Rn
    L = 1 / (s - Rn) + (1 / (s - zj)).sum() + (-zj.conj() / (Rn ** 2 - zj.conj() * s)).sum()
    w = -1 / (s - Rn) ** 2 - (1 / (s - zj) ** 2).sum() - (zj.conj() ** 2 / (Rn ** 2 - zj.conj() * s) ** 2).sum()
    print('5  n = %d: kappa_n = %.3f, max u\' on (0,pi) = %.2e, |grad U(-R)| = %.1e, U_yy = %.2f < -8 rho/R = %.2f, U_xx = %.2f' % (n, kn, du.max(), abs(np.conj(L) - s), -w.real - 1, -8 * rho / Rn, w.real - 1))

for de in (.02, .005):
    f = lambda z: np.conj(-2 * z / (2 - z * z) + de * z + .75 * z ** 3) - z           # grad U
    k0 = lambda y: y * y * (.75 - 1 / (2 + y * y)) - de
    lo, hi = 0, 2 * de ** .5
    for _ in range(100):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if k0(mid) < 0 else (lo, mid)
    z = 1j * lo + 1e-7; top = lo
    for _ in range(400000):
        v = -f(z); h = 1e-3 * min(1, abs(z - 2 ** .5)) / max(abs(v), 1e-9) * .5; h = min(h, .02)
        k2 = -f(z + h / 2 * v); z = z + h * k2; top = max(top, z.imag)
        if abs(z - 2 ** .5) < 1e-3: break
    print('6  delta = %.3f: y_delta = %.4f <= %.4f, separatrix ends at %.4f%+.4fi, max y = %.4f <= e^(9/4) y_delta = %.4f' % (de, lo, 2 * de ** .5, z.real, z.imag, top, np.exp(2.25) * lo))
