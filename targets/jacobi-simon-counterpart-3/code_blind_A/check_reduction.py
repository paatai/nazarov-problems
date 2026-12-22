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


def local_seq(alpha, What):
    """ell_n by the exact recursion B_{n+1} = (z B_n - alpha_n)/(1 - alpha_n z B_n), B_0 = 1 (Taylor series mod z^{L+1})"""
    L = len(What) - 1; B = np.zeros(L + 1); B[0] = 1; out = []
    for x in alpha:
        zB = np.roll(B, 1); zB[0] = 0
        den = -x * zB; den[0] = 1
        out.append(-What[0] * np.log(1 - x * x) + 2 * (series_log(den)[1:] * What[1:]).sum())
        num = zB.copy(); num[0] = -x
        B = mul(num, inv(den))
    return np.array(out)


def local(alpha, What, periodic=False):
    """g(alpha_n, .., alpha_{n-L}) for all n (vectorized): the recursion started from B = 0 at the index n - L"""
    L = len(What) - 1; a = np.asarray(alpha, float); N = len(a)
    def back(k):                              # alpha_{n-k} (zero for n < k if not periodic)
        r = np.roll(a, k)
        if not periodic:
            r[:k] = 0
        return r
    B = np.zeros((N, L + 1))
    for k in range(L, 0, -1):
        x = back(k); zB = np.zeros_like(B); zB[:, 1:] = B[:, :-1]
        num = zB.copy(); num[:, 0] = -x
        den = -x[:, None] * zB; den[:, 0] = 1
        B = mul(num, inv(den))
    zB = np.zeros_like(B); zB[:, 1:] = B[:, :-1]
    p = -a[:, None] * zB; p[:, 0] = 1
    return -What[0] * np.log(1 - a * a) + 2 * (series_log(p)[:, 1:] * What[1:]).sum(axis=1)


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
    ell = local_seq(a, What); L = len(What) - 1
    t = 2 * np.pi * np.arange(4096) / 4096; z = np.exp(1j * t)
    ph, ps = np.ones_like(z), np.ones_like(z); I = [0.0]
    for x in a:
        ph, ps = (z * ph - x * ps) / np.sqrt(1 - x * x), (ps - x * z * ph) / np.sqrt(1 - x * x)
        I.append(np.mean(f(t) * np.log(np.abs(ph) ** 2)))
    print('(1) max |partial sums of ell_n - int W log|phi_N|^2| =', np.abs(np.cumsum(ell) - np.array(I[1:])).max())
    print('    max |ell_n - g(alpha_n..alpha_{n-L})| for n >= L:', np.abs(ell - local(a, What))[L:].max(), '; for n < L:', np.abs(ell - local(a, What))[:L].max())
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
    print('(5) Theorem 1 with s = 1/7, c0 = 1/4: partial sums I_N = int W log(1/w_N) (up to the first L terms)')
    N = 8 * 2 ** 17; n = np.arange(N); r = (n + 1.0) ** (-1 / 7); al = r / 2 * np.cos(np.pi * n / 4)
    S = np.cumsum(local(al, What)); Sp = np.cumsum(local(al - r ** 3 / 64 * np.cos(3 * np.pi * n / 4), What))
    pred = np.cumsum(r ** 6) / 4 ** 6 * 402.12 / np.pi
    for k in (3, 6, 9, 12, 15, 17):
        q = 8 * 2 ** k - 1
        print('    N=%8d  I_N(alpha) = %.4f   I_N(alpha\') = %.4f   difference %.4f   (P/pi) sum of 402.12 (c0 r)^6 per block: %.4f' % (q + 1, S[q], Sp[q], S[q] - Sp[q], pred[q]))
