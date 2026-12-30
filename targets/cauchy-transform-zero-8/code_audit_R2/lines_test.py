# Curated by Paata Ivanisvili
# Test of 2.4 and 3.7 (N054, complex measures): explicit solutions with total mass 0 on the real line,
#   F = 2 sinh((b_1-b_2)/2), b_i(z) = int_{E_i} dw/(z-w), |E_1| = |E_2|, E_i = generation j of a fat Cantor set (2^j intervals).
# nu = +-(2/pi) cosh(pv b/2) dx on E_1 (+), E_2 (-) is an elementary solution for every generation j, nu(C) = |E_1|-|E_2| = 0.
# For e^{i th} nu the lines dz/ds = 1/(e^{i th}F) start on E_1 (both sides) and end on E_2.  If they cover {F != 0}, then
#   int L dv = int |F|^2 dA.   (th = pi/2: no lines at all.)   Also tested: the end points have the flux distribution of E_2.
import numpy as np

def cantor(lo, hi, gen, frac0):
    I = [(lo, hi)]
    for j in range(gen):
        J = []
        for (a, b) in I:
            g = (b - a) * frac0 / 2 ** (j + 1)
            m = 0.5 * (a + b)
            J += [(a, m - g / 2), (m + g / 2, b)]
        I = J
    return np.array(I)

class Sol:
    def __init__(self, gen, frac1=0.5, frac2=0.7):
        E1 = cantor(-3.0, -1.0, gen, frac1)
        E2 = cantor(0.5, 3.0, gen, frac2)
        l1 = (E1[:, 1] - E1[:, 0]).sum(); l2 = (E2[:, 1] - E2[:, 0]).sum()
        E2 = 0.5 + (E2 - 0.5) * (l1 / l2)              # equal length
        self.E1, self.E2 = E1, E2
        self.pts = np.concatenate([E1[:, 0], E1[:, 1], E2[:, 0], E2[:, 1]])
        n1, n2 = len(E1), len(E2)
        # b = sum log(z-a) - log(z-b) on E1, minus the same on E2
        self.sg = np.concatenate([np.ones(n1), -np.ones(n1), -np.ones(n2), np.ones(n2)])

    def F(self, z, up):
        """branch of F continued from the upper (up=True) or lower half-plane"""
        d = z[:, None] - self.pts[None, :]
        ang = np.angle(d)
        u = up[:, None]
        ang = np.where(u & (ang < -np.pi / 2), ang + 2 * np.pi, ang)
        ang = np.where(~u & (ang > np.pi / 2), ang - 2 * np.pi, ang)
        b = (self.sg * (np.log(np.abs(d)) + 1j * ang)).sum(1)
        return 2 * np.sinh(b / 2)

    def inside(self, x):
        r = np.zeros(len(x), int)
        for k, E in ((1, self.E1), (2, self.E2)):
            for (a, b) in E:
                r[(x > a) & (x < b)] = k
        return r

    def start(self, th, m):
        X, V = [], []
        for (a, b) in self.E1:
            ph = -np.pi / 2 + np.pi * (np.arange(m) + 0.5) / m
            x = 0.5 * (a + b) + 0.5 * (b - a) * np.sin(ph)
            g = np.abs(self.F(x + 0j, np.ones(m, bool))) / np.pi
            X.append(x); V.append(np.pi * g * abs(np.cos(th)) * 0.5 * (b - a) * np.cos(ph) * np.pi / m)
        X = np.concatenate(X); V = np.concatenate(V)
        return np.concatenate([X, X]), np.concatenate([V, V]), np.concatenate([np.ones(len(X), bool), np.zeros(len(X), bool)])

    def area(self, m=4000):
        """int |F|^2 dA = 2 int_H |W'|^2 = Im int conj(W) dW over the boundary R of H (sign so that it is positive)"""
        p = np.sort(self.pts); R = 400.0
        cuts = [(p[i], p[i + 1]) for i in range(len(p) - 1)]
        xs, ws = [], []
        t = 1 / np.linspace(1 / R, 1 / 1e-9, 3)      # unused
        def seg(a, b, mm):
            ph = -np.pi / 2 + np.pi * (np.arange(mm) + 0.5) / mm
            xs.append(0.5 * (a + b) + 0.5 * (b - a) * np.sin(ph)); ws.append(0.5 * (b - a) * np.cos(ph) * np.pi / mm)
        # left tail: x = p0 - s^2 ... use several geometric segments
        L = [p[0] - q for q in (0, 0.5, 2, 8, 32, 128, 512, 4096)][::-1]
        for i in range(len(L) - 1):
            seg(L[i], L[i + 1], 800)
        for (a, b) in cuts:
            seg(a, b, max(200, m // len(cuts)))
        Rr = [p[-1] + q for q in (0, 0.5, 2, 8, 32, 128, 512, 4096)]
        for i in range(len(Rr) - 1):
            seg(Rr[i], Rr[i + 1], 800)
        x = np.concatenate(xs); w = np.concatenate(ws)
        f = self.F(x + 0j, np.ones(len(x), bool))
        dW = f * w
        W = np.cumsum(dW) - 0.5 * dW
        return abs(np.imag(np.sum(np.conj(W) * dW)))   # = 2 * (1/2) |Im int conj(W) dW|

def trace(S, th, m, hmax=0.03, nmax=200000):
    x, v, up = S.start(th, m)
    N = len(x)
    z = x + 1j * np.where(up, 1e-12, -1e-12)
    s = np.zeros(N); end = np.full(N, np.nan); status = np.zeros(N, int); e = np.exp(1j * th)
    act = np.arange(N); turned = np.zeros(N, int)
    def f(zz, uu):
        G = e * S.F(zz, uu); a = np.abs(G)
        return np.conj(G) / a, a
    for it in range(nmax):
        if len(act) == 0:
            break
        za, ua = z[act], up[act]
        d = np.min(np.abs(za[:, None] - S.pts[None, :]), axis=1)
        h = np.minimum(hmax * (1 + 0.3 * np.abs(za)), 0.15 * d + 1e-7)
        k1, a1 = f(za, ua); k2, a2 = f(za + 0.5 * h * k1, ua); k3, a3 = f(za + 0.5 * h * k2, ua); k4, a4 = f(za + h * k3, ua)
        zn = za + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        ds = h * (a1 + 2 * a2 + 2 * a3 + a4) / 6
        yo, yn = za.imag, zn.imag
        cross = np.where(ua, yn < 0, yn > 0)
        fr = np.where(cross, yo / np.where(yo - yn == 0, 1, yo - yn), 1.0)
        xc = za.real + fr * (zn.real - za.real)
        ins = np.where(cross, S.inside(xc), 0)
        stop = cross & (ins > 0)
        s[act] += ds * np.where(stop, fr, 1.0)
        ii = act[stop]
        end[ii] = xc[stop]; status[ii] = ins[stop]
        up[act] = np.where(cross & ~stop, ~ua, ua)
        z[act] = zn
        act = act[~stop]
    return x, v, s, end, status

if __name__ == '__main__':
    for th in (0.35, 1.1):
        print('direction theta = %.2f' % th)
        print(' gen  intervals   flux(start)    int L dv     int|F|^2dA   ratio   lines ending on E_2   max L    KS distance of end points')
        for gen in range(0, 6):
            S = Sol(gen)
            m = max(30, 900 // 2 ** gen)
            x, v, s, end, st = trace(S, th, m)
            A = S.area()
            ok = st == 2
            # flux distribution on E_2
            m2 = 400
            X2, V2 = [], []
            for (a, b) in S.E2:
                ph = -np.pi / 2 + np.pi * (np.arange(m2) + 0.5) / m2
                xx = 0.5 * (a + b) + 0.5 * (b - a) * np.sin(ph)
                g = np.abs(S.F(xx + 0j, np.ones(m2, bool))) / np.pi
                X2.append(xx); V2.append(2 * np.pi * g * abs(np.cos(th)) * 0.5 * (b - a) * np.cos(ph) * np.pi / m2)
            X2 = np.concatenate(X2); V2 = np.concatenate(V2)
            grid = np.linspace(X2.min(), X2.max(), 200)
            c1 = np.array([v[ok][end[ok] <= t].sum() for t in grid]); c2 = np.array([V2[X2 <= t].sum() for t in grid])
            print('%4d %8d %14.6f %13.6f %13.6f %8.4f %12.4f %14.3f %12.4f' % (gen, 2 * 2 ** gen, v.sum(), (v * s).sum(), A, (v * s).sum() / A, v[ok].sum() / v.sum(), s.max(), np.abs(c1 - c2).max() / v.sum()), flush=True)
