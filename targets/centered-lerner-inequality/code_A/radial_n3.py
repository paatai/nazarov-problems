# Curated by Paata Ivanisvili
# Sanity checks for N023 in dimension n = 3 (radial functions, K = unit ball).  Numerical evidence only; not used in the proof.
#
# For radial f on R^3 and |x| = rho,
#   A_r f(x) = 3/(4 pi r^3) [ int_0^{(r-rho)_+} 4 pi u^2 f(u) du + int_{|r-rho|}^{r+rho} f(u) pi u (r^2-(rho-u)^2)/rho du ].
# For a piecewise power function f the three moments int f u^q du (q = 1,2,3) are exact, so every average is exact up to rounding.
# The supremum over r is replaced by a maximum over a finite set of radii: this gives a LOWER bound for M_0 f at each point.
import numpy as np, sys
np.seterr(all='ignore')

class PiecePow:
    """f(u) = c_i u^(-a_i) for t_i <= u < t_{i+1}, i = 0..m-1, and 0 for u >= t_m; t_0 = 0."""
    def __init__(self, t, c, a):
        self.t = np.array(t, float); self.c = np.array(c, float); self.a = np.array(a, float)
        self.cum = {}
        for q in (1, 2, 3):
            vals = [0.0]
            for i in range(len(c)):
                vals.append(vals[-1] + self._int(i, q, self.t[i], self.t[i+1]))
            self.cum[q] = np.array(vals)
    def _int(self, i, q, x, y):
        e = q - self.a[i] + 1
        if abs(e) < 1e-14:
            return self.c[i] * np.log(y / x)
        return self.c[i] * (y**e - np.where(np.asarray(x) > 0, np.asarray(x, float)**e, 0.0)) / e
    def G(self, q, x):
        x = np.minimum(np.asarray(x, float), self.t[-1])
        i = np.clip(np.searchsorted(self.t, x, side='right') - 1, 0, len(self.c) - 1)
        e = q - self.a[i] + 1
        lo = self.t[i]
        with np.errstate(all='ignore'):
            reg = self.c[i] * (x**e - np.where(lo > 0, np.where(lo > 0, lo, 1.0)**e, 0.0)) / np.where(abs(e) < 1e-14, 1, e)
            lg = self.c[i] * np.log(np.where(x > 0, x, 1) / np.where(lo > 0, lo, 1))
        return self.cum[q][i] + np.where(abs(e) < 1e-14, lg, reg)
    def __call__(self, x):
        x = np.asarray(x, float)
        i = np.searchsorted(self.t, x, side='right') - 1
        j = np.clip(i, 0, len(self.c) - 1)
        v = self.c[j] * np.where(self.a[j] == 0, 1.0, np.where(x > 0, x, 1.0)**(-self.a[j]))
        return np.where(i >= len(self.c), 0.0, v)

def average(f, rho, r):
    a = np.abs(r - rho); b = r + rho
    inner = np.where(r > rho, 4 * np.pi * f.G(2, np.maximum(r - rho, 0)), 0.0)
    d1 = f.G(1, b) - f.G(1, a); d2 = f.G(2, b) - f.G(2, a); d3 = f.G(3, b) - f.G(3, a)
    shell = np.pi / rho * ((r**2 - rho**2) * d1 + 2 * rho * d2 - d3)
    return 3 / (4 * np.pi * r**3) * (inner + shell)

def M0(f, rho, nr=1500):
    out = f(rho).copy()
    T = f.t[-1]
    for i, x in enumerate(rho):
        r = np.exp(np.linspace(np.log(x * 1e-2), np.log(3 * (x + T)), nr))
        extra = np.abs(np.concatenate([x - f.t, x + f.t])); extra = extra[extra > 1e-9 * x]
        r = np.concatenate([r, extra])
        out[i] = max(out[i], np.max(average(f, x, r)))
    return out

def lp(vals, rho, p):
    """int |v|^p dx over the range of the grid, log-trapezoid"""
    g = 4 * np.pi * rho**3 * vals**p
    return np.sum((g[1:] + g[:-1]) / 2 * np.diff(np.log(rho)))

def test_single():
    print('A. ratio ||M_0 f||_p / ||f||_p (lower bounds), n = 3, critical exponent n/(n-2) = 3')
    print(' f = 1_B')
    f = PiecePow([0, 1], [1], [0])
    rho = np.exp(np.linspace(np.log(1e-3), np.log(1e5), 2600))
    m = M0(f, rho)
    for p in (1.1, 1.5, 2.0, 2.5, 2.9, 3.0, 4.0):
        # on |x|<1 M_0 f = 1; the part |x|>1 numerically
        s = rho >= 1
        num = 4 * np.pi / 3 + lp(m[s], rho[s], p)
        print('   p=%.2f  ratio=%.5f' % (p, (num / (4 * np.pi / 3))**(1 / p)))
    print(' f = (min(1,1/|x|) - 1/R)_+  is replaced by  f = min(1,|x|^{-1}) 1_{|x|<R}')
    for R in (1e2, 1e4, 1e8):
        f = PiecePow([0, 1, R], [1, 1], [0, 1])
        rho = np.exp(np.linspace(np.log(1e-2), np.log(R * 1e4), 3000))
        m = M0(f, rho, nr=1200)
        res = []
        for p in (2.0, 2.5, 2.9, 3.0, 3.2, 4.0):
            res.append('p=%.1f: %.6f' % (p, (lp(m, rho, p) / lp(f(rho), rho, p))**(1 / p)))
        print('   R=%.0e  ' % R + '  '.join(res))

class GridFun:
    """radial function given by values on a grid (log-spaced), linear interpolation in u, constant near 0, 0 beyond the grid"""
    def __init__(self, rho, v):
        self.r = np.concatenate([[0.0], rho]); self.v = np.concatenate([[v[0]], v])
        self.cum = {}
        x0, x1 = self.r[:-1], self.r[1:]; v0, v1 = self.v[:-1], self.v[1:]
        self.sl = (v1 - v0) / (x1 - x0); self.b = v0 - self.sl * x0
        for q in (1, 2, 3):
            inc = self.b * (x1**(q+1) - x0**(q+1)) / (q+1) + self.sl * (x1**(q+2) - x0**(q+2)) / (q+2)
            self.cum[q] = np.concatenate([[0], np.cumsum(inc)])
        self.t = np.array([0.0, self.r[-1]])
    def G(self, q, x):
        x = np.minimum(np.asarray(x, float), self.r[-1])
        i = np.clip(np.searchsorted(self.r, x, side='right') - 1, 0, len(self.sl) - 1)
        x0 = self.r[i]
        return self.cum[q][i] + self.b[i] * (x**(q+1) - x0**(q+1)) / (q+1) + self.sl[i] * (x**(q+2) - x0**(q+2)) / (q+2)
    def __call__(self, x):
        return np.interp(x, self.r, self.v, right=0.0)

def test_iterates():
    print('B. iterates M_0^N 1_B, n = 3: ||M_0^N 1_B||_p^p/|B| and max of M_0^N 1_B/min(1,1/|x|) (must be <= 1)')
    rho = np.exp(np.linspace(np.log(0.02), np.log(3000.0), 1500))
    v = np.where(rho <= 1, 1.0, 0.0)
    f = PiecePow([0, 1], [1], [0])
    w = M0(f, rho, nr=700)
    vals = {1: w}
    for N in range(2, 25):
        g = GridFun(rho, w)
        w = np.maximum(w, M0(g, rho, nr=500))
        vals[N] = w
    lim = np.minimum(1, 1 / rho)
    for N in (1, 2, 3, 4, 6, 8, 12, 16, 24):
        w = vals[N]
        out = []
        for p in (1.5, 2.0, 2.5, 3.5):
            s = rho >= 1
            out.append('p=%.1f: %7.3f' % (p, 1 + lp(w[s], rho[s], p) / (4 * np.pi / 3)))
        i10 = np.argmin(abs(rho - 10)); i100 = np.argmin(abs(rho - 100))
        print('   N=%2d ' % N + '  '.join(out) + '   |x|=10: %.4f  |x|=100: %.5f   max quotient %.4f' % (w[i10], w[i100], np.max(w / lim)))

def walk_test():
    print("C. Lemma 7.1 / Prop. 7.2 for K = B, n = 3, E' radial in B, |E'| = m|B|, s = m^{1/3}, N = 2 ceil(4/s^2):")
    print("   D = 1 + max V_N^+ with V_N^+ = sum_{1<=j<=N} T^j 1_E' ; last column: V_N^+(y)/(D m^{1/3}) at |y| = 1 (must stay bounded below)")
    for name in ('ball', 'shell', 'two'):
        for s in (0.5, 0.25, 0.125, 0.0625):
            m = s**3
            N = 2 * int(np.ceil(4 / s**2))
            L = 1.5 + 5 * s * np.sqrt(0.6 * N)      # truncation: mass that leaves |x| < L is lost, which only lowers V_N^+
            h = s / 16
            rho = np.arange(h / 2, L, h)
            if name == 'ball':                      # ball of radius s
                g = 1.0 * (rho < s)
            elif name == 'shell':                   # thin shell at the boundary of B (density in one cell, same mass)
                g = 0.0 * rho; g[np.argmin(abs(rho - (1 - h / 2)))] = 1
            else:                                   # shell of thickness about s^2 around |x| = 1/2, rarefied to the right mass
                g = 1.0 * (abs(rho - 0.5) < max(h, s**2 / 2))
            g *= (m * 4 * np.pi / 3) / np.sum(4 * np.pi * rho**2 * h * g)      # total mass m|B|
            R, U = np.meshgrid(rho, rho, indexing='ij')
            W = np.where(U < s - R, 4 * np.pi * U**2, np.where((U > abs(s - R)) & (U < s + R), np.pi * U * (s**2 - (R - U)**2) / R, 0.0)) * h
            W /= (4 * np.pi / 3 * s**3)
            ok = rho < L - s - h
            W[ok] /= W[ok].sum(1)[:, None]          # exact stochasticity in the interior
            W[~ok] /= np.maximum(1.0, W[~ok].sum(1))[:, None]
            V = 0 * g; T = g.copy()
            for j in range(1, N + 1):
                T = W @ T; V += T
            iy = np.argmin(abs(rho - 1)); D = 1 + V.max()
            print('   %-5s s=%.4f m=%.2e N=%5d  D=%.3f  V_N^+(1)=%.4f  quotient=%.3f' % (name, s, m, N, D, V[iy], V[iy] / D / s))

def lemma62():
    print('D. Lemma 6.2, n = 3: k^(j)(0) j^{3/2} for the ball B and the cube [-1,1]^3; constants of the text')
    n = 3; from math import factorial, e, pi, sqrt
    om = 4 * pi / 3; a = n**(-n - 1) / (n + 2); c2 = sqrt(a / (e * (1 + n * factorial(n + 1))))
    C1 = e / (om * c2**n); c1 = 1 / (2 * e * om * (2 * n)**(n / 2))
    print('   c_1=%.3e c_2=%.3e C_1=%.3e' % (c1, c2, C1))
    # characteristic functions
    t = np.linspace(1e-6, 400, 4000001)
    phi = 3 * (np.sin(t) - t * np.cos(t)) / t**3
    dt = t[1] - t[0]
    ph1 = np.sin(t) / t
    for j in (2, 3, 5, 10, 30, 100):
        ball = np.sum(phi**j * t**2) * dt * 4 * pi / (2 * pi)**3
        c1d = np.sum(ph1**j) * dt / pi     # density at 0 of the sum of j uniform variables on [-1,1]
        print('   j=%3d  ball: %.5f   cube [-1,1]^3: %.5f' % (j, ball * j**1.5, c1d**3 * j**1.5))

if __name__ == '__main__':
    test_single(); test_iterates(); walk_test(); lemma62()
