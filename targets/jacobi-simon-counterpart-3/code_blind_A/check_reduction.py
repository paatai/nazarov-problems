"""Checks of the reduction (Lemmas 1-5 of the report).

W = A(2cos t) sin^2 t.  ell_n = int W log(|phi_{n+1}|^2/|phi_n|^2) dt/2pi is a local function g(alpha_n, .., alpha_{n-L}).
(1) sum of ell_n = int W log|phi_N|^2 (quadrature) for a random sequence;
(2) sum of g over one period = (P/pi) int W gamma dt for a periodic sequence;
(3) two-sided bound H(v) ~ sum_h q_h^2 (|s_h| + q_h)^{2 m_h};
(4) Theorem 1: H for v = 2t cos(pi n/4) ~ t^6, and for v' = v - t^3 cos(3 pi n/4) ~ t^8; Theorem 2 likewise.
"""
import numpy as np
from numpy.polynomial import polynomial as Pol


def Wcoef(roots):
    """Fourier coefficients W_l, l = 0..L of prod (2cos t - x)^mu sin^2 t; roots = [(x, mu)]"""
    f = lambda t: np.prod([(2 * np.cos(t) - x) ** m for x, m in roots], axis=0) * np.sin(t) ** 2
    L = sum(m for _, m in roots) + 2
    n = 4 * L + 8; t = 2 * np.pi * np.arange(n) / n
    return f, np.real(np.fft.fft(f(t)))[:L + 1] / n


def series_log(p):                            # log of a power series with p[..,0] = 1 (last axis = order)
    n = p.shape[-1]; r = np.zeros_like(p)
    for k in range(1, n):
        r[..., k] = p[..., k] - sum(j * r[..., j] * p[..., k - j] for j in range(1, k)) / k
    return r


def mul(p, q):
    n = p.shape[-1]; r = np.zeros(np.broadcast(p, q).shape)
    for i in range(n):
        r[..., i:] += p[..., i:i + 1] * q[..., :n - i]
    return r


def inv(p):
    n = p.shape[-1]; r = np.zeros_like(p); r[..., 0] = 1 / p[..., 0]
    for k in range(1, n):
        r[..., k] = -sum(p[..., j] * r[..., k - j] for j in range(1, k + 1)) / p[..., 0]
    return r


def local(alpha, What, periodic=False):
    """ell_n for all n (vectorized): B_{n+1} = (z B_n - alpha_n)/(1 - alpha_n z B_n), B_0 = 1"""
    L = len(What) - 1; N = len(alpha)
    a = np.asarray(alpha, float)
    def back(k):                              # alpha_{n-k}
        if periodic:
            return np.roll(a, k)
        r = np.zeros(N); r[k:] = a[:N - k] if k else a; return r
    B = np.zeros((N, L + 1))
    if not periodic:
        B[0, 0] = 1
    for k in range(L + 1, 0, -1):             # B_{n-k+1} from B_{n-k}
        x = back(k)
        zB = np.zeros_like(B); zB[:, 1:] = B[:, :-1]
        num = zB.copy(); num[:, 0] -= x
        den = -x[:, None] * zB; den[:, 0] += 1
        Bn = mul(num, inv(den))
        if not periodic:                      # n - k + 1 <= 0: initial condition B_0 = 1
            Bn[:k - 1] = 0; Bn[k - 1, :] = 0; Bn[k - 1, 0] = 1
            Bn[:k - 1, 0] = 1
        B = Bn
    zB = np.zeros_like(B); zB[:, 1:] = B[:, :-1]
    p = -a[:, None] * zB; p[:, 0] += 1
    lg = series_log(p)
    return -What[0] * np.log(1 - a * a) + 2 * (lg[:, 1:] * What[1:]).sum(axis=1)


def mono(v, th):
    ze = np.exp(1j * th / 2)
    A = np.ones_like(ze); B = np.zeros_like(ze); C = np.zeros_like(ze); D = np.ones_like(ze)
    for x in v:
        r = 1 / np.sqrt(1 - x * x)
        A, B, C, D = r * (ze * A - x / ze * C), r * (ze * B - x / ze * D), r * (-x * ze * A + C / ze), r * (-x * ze * B + D / ze)
    return A, B, C, D


def H(v, f, n=4000):
    """int over the circle of W gamma: Gauss-Chebyshev type quadrature on each gap |Im A| < |B|"""
    P = len(v); tot = 0; info = []
    for h in range(P):
        th = 2 * np.pi * h / P
        g = lambda t: mono(v, np.array([t]))
        for _ in range(7):
            e = 1e-6; F = g(th)[0].imag[0]; dF = (g(th + e)[0].imag[0] - g(th - e)[0].imag[0]) / (2 * e); th -= F / dF
        q = abs(g(th)[1][0]); info.append((th - 2 * np.pi * h / P, q))
        if q < 1e-14:
            continue
        ends = []
        for sg in (-1, 1):                    # bisection for the gap edges
            lo, hi = 0.0, 8 * q / P
            for _ in range(45):
                mid = (lo + hi) / 2; A, B, _, _ = g(th + sg * mid)
                if abs(B[0]) > abs(A.imag[0]): lo = mid
                else: hi = mid
            ends.append(th + sg * lo)
        phi = (np.arange(n) + .5) * np.pi / n
        t = (ends[0] + ends[1]) / 2 + (ends[1] - ends[0]) / 2 * np.cos(phi)
        A, B, _, _ = mono(v, t)
        gam = np.arcsinh(np.sqrt(np.maximum(np.abs(B) ** 2 - A.imag ** 2, 0))) / P
        tot += np.sum(f(t) * gam * np.sin(phi)) * np.pi / n * (ends[1] - ends[0]) / 2
    return tot, info


if __name__ == '__main__':
    import functools
    print = functools.partial(print, flush=True)
    rng = np.random.default_rng(0)
    r2 = np.sqrt(2)
    f, What = Wcoef([(r2, 6)])
    a = rng.uniform(-.6, .6, 40)
    ell = local(a, What)
    t = 2 * np.pi * np.arange(4096) / 4096; z = np.exp(1j * t)
    ph, ps = np.ones_like(z), np.ones_like(z); I = [0.0]
    for x in a:
        ph, ps = (z * ph - x * ps) / np.sqrt(1 - x * x), (ps - x * z * ph) / np.sqrt(1 - x * x)
        I.append(np.mean(f(t) * np.log(np.abs(ph) ** 2)))
    print('(1) max |partial sums of ell_n - int W log|phi_N|^2| =', np.abs(np.cumsum(ell) - np.array(I[1:])).max())
    for P in (6, 8):
        v = rng.uniform(-.15, .15, P)
        print('(2) P', P, 'sum of g over a period', local(v, What, True).sum(), ' (P/pi) int W gamma', P / np.pi * H(v, f)[0])
    m = {0: 1, 4: 1, 1: 3, 7: 3}
    rat = []
    for _ in range(120):
        v = rng.normal(size=8) * 10 ** rng.uniform(-3, -1.3)
        c = np.fft.fft(v) * 10 ** rng.uniform(-2, 0, 8); c = (c + np.conj(np.roll(c[::-1], 1))) / 2; v = np.real(np.fft.ifft(c))
        h, info = H(v, f, 400)
        rat.append(h / sum(q * q * (abs(s) + q) ** (2 * m.get(i, 0)) for i, (s, q) in enumerate(info)))
    print('(3) H / sum q^2 (|s|+q)^(2m): min %.3g max %.3g over 120 random v' % (min(rat), max(rat)))
    n8 = np.arange(8); n6 = np.arange(6)
    print('(4) Theorem 1, A = (x - sqrt2)^6')
    for tt in (.1, .05, .025, .0125):
        v = 2 * tt * np.cos(np.pi * n8 / 4); vp = v - tt ** 3 * np.cos(3 * np.pi * n8 / 4)
        print('    t=%.4f  H(v)/t^6 = %.5f   H(v\')/t^8 = %.5f' % (tt, H(v, f)[0] / tt ** 6, H(vp, f)[0] / tt ** 8))
    f2, W2 = Wcoef([(2, 2), (1, 4)])
    print('    Theorem 2, A = (x-2)^2 (x-1)^4, b = t^(3/4), c = t')
    for tt in (.05, .025, .0125, .00625, .003):
        b, c = tt ** .75, tt
        v = b + 2 * c * np.cos(np.pi * n6 / 3); vp = v - 4 * b * c * c * np.cos(2 * np.pi * n6 / 3)
        print('    t=%.4f  H(v)/(b^2c^4) = %.5f   H(v\'\')/(b^2c^4) = %.5f   H(v\'\')/(b^8+c^6) = %.5f' % (tt, H(v, f2)[0] / (b * b * c ** 4), H(vp, f2)[0] / (b * b * c ** 4), H(vp, f2)[0] / (b ** 8 + c ** 6)))
