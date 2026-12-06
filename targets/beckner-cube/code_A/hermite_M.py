"""Numerics for the Gaussian improved-Beckner function M_p (Ivanisvili-Volberg) and its Hermite dual.

H_nu  : probabilists' Hermite function, H_nu(x) = exp(x^2/4) D_nu(x)  (D_nu = parabolic cylinder function)
k     = 1/(p-1);  c_k = k^k/(k+1)^(k+1)
dual  : U_k(P,s) = -c_k s^(k+1) H_{k+1}(P/s)
param : x = c_k (k+1) s^k H_k(z),  y = c_k (k+1) k s^k H_{k-1}(z),  M = c_k k s^(k+1) H_{k+1}(z),  z = P/s in (R_k, oo)
Evidence only (floating point / mpmath), never proof.
"""
import mpmath as mp

mp.mp.dps = 30


def H(nu, x):
    """H_nu(x) via the 1F1 representation (exact for all real nu, x); extra working precision against cancellation."""
    nu = mp.mpf(nu); x = mp.mpf(x)
    extra = int(10 + x * x / 2 / 2.3) + 10
    with mp.workdps(mp.mp.dps + extra):
        zp = 4 * mp.mp.prec
        a = mp.cos(mp.pi * nu / 2) * mp.gamma((nu + 1) / 2) * mp.hyp1f1(-nu / 2, mp.mpf(1) / 2, x * x / 2, zeroprec=zp)
        b = mp.sqrt(2) * x * mp.sin(mp.pi * nu / 2) * mp.gamma(nu / 2 + 1) * mp.hyp1f1((1 - nu) / 2, mp.mpf(3) / 2, x * x / 2, zeroprec=zp)
        v = mp.sqrt(2 ** nu / mp.pi) * (a + b)
    return +v


def Rk(k):
    """rightmost zero of H_k (k>0): bracket by scanning down from a large x."""
    k = mp.mpf(k)
    hi = mp.sqrt(4 * k + 2) + 2
    x = hi
    step = mp.mpf('0.01')
    while H(k, x) > 0:
        x -= step
    return mp.findroot(lambda t: H(k, t), (x, x + step), solver='bisect' if False else 'anderson')


def ck(k):
    k = mp.mpf(k)
    return k ** k / (k + 1) ** (k + 1)


def ratio(k, z):
    """y/x = k H_{k-1}(z)/H_k(z) = H_k'(z)/H_k(z)"""
    return k * H(k - 1, z) / H(k, z)


def z_of_t(k, t, R=None):
    """solve k H_{k-1}(z)/H_k(z) = t for z in (R_k, oo); t>0."""
    if R is None:
        R = Rk(k)
    t = mp.mpf(t)
    # ratio decreases from +oo to 0 on (R, oo); ratio ~ k/z for large z
    lo = R + mp.mpf('1e-25')
    hi = max(R + 1, 2 * k / t + 10)
    while ratio(k, hi) > t:
        hi *= 2
    # bisection-safe
    f = lambda z: ratio(k, z) - t
    a, b = lo, hi
    # ensure f(a)>0
    eps = mp.mpf('1e-12')
    a = R + eps
    while f(a) < 0:
        eps /= 10
        a = R + eps
    for _ in range(200):
        m = (a + b) / 2
        if f(m) > 0:
            a = m
        else:
            b = m
        if b - a < mp.mpf(10) ** (-mp.mp.dps + 3):
            break
    return (a + b) / 2


class Mfun:
    def __init__(self, p):
        self.p = mp.mpf(p)
        self.k = 1 / (self.p - 1)
        self.R = Rk(self.k)
        self.c = ck(self.k)
        # M(0,y) = -kappa y^p, kappa = H_k'(R)^(1-p)
        self.kappa = (self.k * H(self.k - 1, self.R)) ** (1 - self.p)

    def F(self, t):
        t = mp.mpf(t)
        if t == 0:
            return mp.mpf(1)
        z = z_of_t(self.k, t, self.R)
        return H(self.k + 1, z) / H(self.k, z) ** (1 + 1 / self.k)

    def __call__(self, x, y):
        x = mp.mpf(x); y = abs(mp.mpf(y))
        if x < 0:
            raise ValueError('x<0')
        if x == 0:
            return -self.kappa * y ** self.p
        return x ** self.p * self.F(y / x)


def U(k, P, s):
    k = mp.mpf(k)
    if s == 0:
        return -ck(k) * max(P, 0) ** (k + 1)
    return -ck(k) * s ** (k + 1) * H(k + 1, mp.mpf(P) / s)


if __name__ == '__main__':
    for p in ['1.5', '1.6', '1.25']:
        Mp = Mfun(p)
        print('p', p, 'k', Mp.k, 'R_k', Mp.R, 'kappa', Mp.kappa)
        # check p=3/2 against Re(1+it)^{3/2}
        for t in ['0.1', '1', '3']:
            val = Mp.F(t)
            ref = mp.re((1 + 1j * mp.mpf(t)) ** mp.mpf(p)) if p == '1.5' else None
            print('  F(', t, ')=', val, ' Re(1+it)^p=', mp.re((1 + 1j * mp.mpf(t)) ** mp.mpf(p)), ' beckner lb', 1 - Mp.p * (Mp.p - 1) / 2 * mp.mpf(t) ** 2)
