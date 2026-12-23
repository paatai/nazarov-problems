# Independent check of the limit objects: Richardson extrapolation (in 1/m^2) of the scaled polynomials.
import sys, re, mpmath as mp, numpy as np
from families import setup, solve_family

def rich(ms, vals):
    """value at 0 of the interpolating polynomial in h = 1/m^2, and the change from the last but one order"""
    def ext(ms, vals):
        hs = [mp.mpf(1)/m**2 for m in ms]; tot = mp.mpf(0)
        for i in range(len(hs)):
            w = mp.mpf(1)
            for j in range(len(hs)):
                if j != i: w *= hs[j]/(hs[j]-hs[i])
            tot += w*vals[i]
        return tot
    return ext(ms, vals), abs(ext(ms, vals)-ext(ms[1:], vals[1:]))

class Lim:
    def __init__(self, p, fam=1, L=None, ms=(8, 11, 14, 17, 20, 24, 28)):
        self.p = mp.mpf(p); self.r = int(mp.floor(self.p/2)); self.sig = (-1)**self.r
        self.s = mp.sin(mp.pi*self.p/2); self.ms = list(ms); self.fam = fam
        self.dat = []
        for m in ms:
            n = 2*m
            if fam == 1: a, M, t, sh = solve_family(p, m, 1)
            else: a, M, t, sh = solve_family(p, m, 2, mp.mpf(L)*abs(self.s)/mp.mpf(n)**self.p)
            assert sh < mp.mpf(10)**(-25), (m, sh)
            self.dat.append((m, a, M, t))
        self.lam, self.lamerr = rich(self.ms, [M*mp.mpf(2*m)**self.p for m, a, M, t in self.dat])
        self.L = self.lam/abs(self.s)
    def y(self, k):
        return rich(self.ms, [2*m*mp.sqrt(t[k]) for m, a, M, t in self.dat])
    def f(self, j):
        """Taylor coefficient f_j of F"""
        return rich(self.ms, [mp.mpf(2*m)**(self.p-2*j)*a[j] for m, a, M, t in self.dat])
    def K(self, x):
        x = mp.mpf(x); vals = []
        for m, a, M, t in self.dat:
            n = 2*m; X = -(x/n)**2
            Pv = mp.polyval(a[::-1], X)
            vals.append(self.sig*(Pv - (x/n)**self.p*mp.cos(mp.pi*self.p/2))/M)
        return rich(self.ms, vals)
    def psi(self, x):
        x = mp.mpf(x); K, e = self.K(x)
        w = mp.acosh(mp.mpc(K, x**self.p/self.L))
        return mp.re(w), mp.im(w), e/abs(mp.sinh(w))

if __name__ == '__main__':
    setup(90)
    print('Section 10.2: mu(p) = L0 |sin(pi p/2)|')
    objs = {}
    for p in ['0.5', '1', '1.5', '3']:
        o = Lim(p); objs[p] = o
        print('  p=%s mu=%s (+-%s)' % (p, mp.nstr(o.lam, 12), mp.nstr(o.lamerr, 2)))
    o = objs['1']
    xs = [o.y(k) for k in range(1, 6)]
    print('p=1: x_1..x_5 =', [mp.nstr(x[0], 9) for x in xs], 'err', [mp.nstr(x[1], 2) for x in xs])
    g = [xs[0][0]] + [xs[k+1][0]-xs[k][0] for k in range(4)]
    print('     gaps', [mp.nstr(x, 7) for x in g])
    c1 = mp.mpf('2.72134')   # computed in c1.py
    print('     k: x_k-(k-1)pi, c_1/((k-1)pi):', [(k, mp.nstr(xs[k-1][0]-(k-1)*mp.pi, 6), mp.nstr(c1/((k-1)*mp.pi), 6)) for k in range(2, 6)])
    print('Properties on the grid (p: min v\', min(W-p), min(u-x), min u\', ratio rho/(2 x^p e^-x/L0) at x=6,8)')
    for p in ['0.5', '1', '1.5', '3']:
        o = objs[p]; xs_ = [mp.mpf(k)/20 for k in range(1, 161)]
        uv = [o.psi(x) for x in xs_]
        dv = min(uv[i+1][1]-uv[i][1] for i in range(len(uv)-1)); du = min(uv[i+1][0]-uv[i][0] for i in range(len(uv)-1))
        ux = min(uv[i][0]-xs_[i] for i in range(len(uv)))
        W = []
        for x in xs_[::8]:
            h = mp.mpf(10)**(-6); d = (o.K(x+h)[0]-o.K(x-h)[0])/(2*h)
            W.append(o.p*o.K(x)[0]-x*d-o.p)
        rat = [(mp.pi-o.psi(x)[1])/(2/o.L*mp.mpf(x)**o.p*mp.exp(-x)) for x in (6, 8)]
        print('  p=%s: %s %s %s %s %s' % (p, mp.nstr(dv, 3), mp.nstr(min(W), 3), mp.nstr(ux, 3), mp.nstr(du, 3), [mp.nstr(q, 5) for q in rat]))
    print('p=1, L=1/2 (family II):')
    q = Lim('1', 2, '0.5')
    ys = [q.y(k) for k in range(1, 5)]
    print('     lambda', mp.nstr(q.lam, 12), ' y_k/pi =', [mp.nstr(y[0]/mp.pi, 9) for y in ys], 'err', [mp.nstr(y[1], 2) for y in ys])
    q1 = Lim('1', 2, '1')
    # Figure 1: every plotted point (u,v) must be (u(x),v(x)) with x = L sin v sinh u
    tex = open('../main.tex').read()
    plots = re.findall(r'plot\[smooth\] coordinates \{(.*?)\};', tex, flags=re.S)
    for obj, pl, name in zip((o1 := objs['1'], q, q1), plots, ('L0', '1/2', '1')):
        pts = [tuple(map(float, c.split(','))) for c in re.findall(r'\(([^()]*)\)', pl)]
        worst = 0
        for (u, v) in pts[1:]:
            # distance from the point to the computed curve near the parameter x
            x0 = float(obj.L)*np.sin(v)*np.sinh(u); best = 9
            for f_ in np.linspace(0.9, 1.1, 81):
                a_, b_, e_ = obj.psi(x0*f_ if x0 > 0 else 1e-6)
                best = min(best, ((float(a_)-u)**2+(float(b_)-v)**2)**.5)
            worst = max(worst, best)
        print('  Figure 1, L=%s: %d points, largest distance to the computed curve %.4f, max v %.4f, last v %.4f' % (name, len(pts), worst, max(v for u, v in pts), pts[-1][1]))
