# Curated by Paata Ivanisvili
"""Exterior conformal maps of polygons (also with slits) from prevertices t_l and exponents a_l = alpha_l - 1 (alpha_l*pi = angle of the exterior domain):
phi'(w) = prod (1 - w_l/w)^{a_l}, sum a_l = 2, sum a_l w_l = 0, so phi(w) = w + O(1) and the capacity is 1.  On |w| = 1 every side is straight, |phi'| = prod |2 sin((th-t_l)/2)|^{a_l}
and the polygon turns by a_l*pi at the vertex l.  The equilibrium measure is d theta/(2 pi)."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np
from numpy.polynomial.legendre import leggauss
def gj(a, m=12):                                   # nodes and weights for int_0^1 u^a f(u) du, by u = v^{1/(1+a)}
    x, w = leggauss(m); v = (x+1)/2; w = w/2
    return v**(1/(1+a)), w/(1+a)
class Poly:
    def __init__(self, t, a, G=20000, grade=None):
        t = np.asarray(t, float); a = np.asarray(a, float); o = np.argsort(t); self.t, self.a = t[o], a[o]; p = len(t)
        assert abs(self.a.sum()-2) < 1e-9 and abs((self.a*np.exp(1j*self.t)).sum()) < 1e-9, (self.a.sum(), abs((self.a*np.exp(1j*self.t)).sum()))
        self.TH = []; self.S = []; self.V = [0j]; self.D = []; ang = 0.0; gl, gw = leggauss(10)
        for l in range(p):
            t0, t1 = self.t[l], self.t[(l+1) % p]+(2*np.pi if l == p-1 else 0); L = t1-t0
            if grade is None: x = np.linspace(0, 1, max(8, int(np.ceil(L/(2*np.pi/G))))+1)
            else: y = np.logspace(-grade, np.log10(.5), 60*grade); x = np.concatenate([[0], y, 1-y[::-1][1:], [1]])
            x0 = np.minimum(x, 1.0); u = x*L; ur = (1-x)*L
            if grade is not None: k = len(y); ur[k+1:-1] = y[::-1][1:]*L; ur[-1] = 0
            al, ar = self.a[l], self.a[(l+1) % p]
            def rest(uu, vv):                       # density without the two end factors, uu = th - t0, vv = t1 - th
                th = t0+uu; r = np.ones_like(th)
                for j in range(p):
                    if j != l and j != (l+1) % p: r = r*np.abs(2*np.sin((th-self.t[j])/2))**self.a[j]
                return r
            f = lambda uu, vv: np.abs(2*np.sin(uu/2))**al*np.abs(2*np.sin(vv/2))**ar*rest(uu, vv)
            seg = np.zeros(len(x)-1)
            h = u[1]; v, w = gj(al); uu = h*v; seg[0] = h*(w*np.where(uu > 0, (2*np.sin(uu/2)/np.where(uu > 0, uu, 1)), 1)**al*h**al*np.abs(2*np.sin((L-uu)/2))**ar*rest(uu, L-uu)).sum()
            h = ur[-2]; v, w = gj(ar); vv = h*v; seg[-1] = h*(w*(2*np.sin(vv/2)/vv)**ar*h**ar*np.abs(2*np.sin((L-vv)/2))**al*rest(L-vv, vv)).sum()
            A = u[1:-2]; hh = np.where(x[1:-2] < .5, u[2:-1]-u[1:-2], ur[1:-2]-ur[2:-1]); UU = A[:, None]+hh[:, None]*(gl+1)/2; VV = ur[2:-1][:, None]+hh[:, None]*(1-gl)/2
            seg[1:-1] = (f(UU, VV)*gw/2).sum(1)*hh
            s = np.concatenate([[0], np.cumsum(seg)]); sr = np.concatenate([np.cumsum(seg[::-1])[::-1], [0]])
            self.TH.append(t0+u); self.S.append((s, sr, u, ur)); self.D.append(np.exp(1j*ang)); self.V.append(self.V[-1]+s[-1]*np.exp(1j*ang)); ang += self.a[(l+1) % p]*np.pi
        self.gap = abs(self.V[-1]); self.V = np.array(self.V[:-1])
    def points(self):                               # all grid points (each vertex once), with theta
        z = np.concatenate([self.V[l]+self.D[l]*self.S[l][0][:-1] for l in range(len(self.V))]); th = np.concatenate([T[:-1] for T in self.TH]); return z, th
    def mu(self, a, r):                             # mu(D(a,r)), via the intervals cut out of the sides
        m = 0.0
        for l in range(len(self.V)):
            w = (a-self.V[l])/self.D[l]; s, sr, u, ur = self.S[l]; Lg = s[-1]
            if abs(w.imag) >= r: continue
            q = np.sqrt(r*r-w.imag**2); lo, hi = max(0.0, w.real-q), min(Lg, w.real+q)
            if hi <= lo: continue
            m += self.part(l, lo, hi)
        return m/(2*np.pi)
    def part(self, l, lo, hi):                      # theta-length of the piece [lo,hi] (arc length from V[l]) of side l; every end is measured from its own vertex
        s, sr, u, ur = self.S[l]; Lg = s[-1]; e = min(lo, Lg-hi)
        if hi-lo < 1e-3*e:                          # short interval away from the ends: length times density
            t = self.t[l]+(self.end(s, u, self.a[l], (lo+hi)/2) if lo+hi < Lg else L_(u)-self.end(sr[::-1], ur[::-1], self.a[(l+1) % len(self.V)], Lg-(lo+hi)/2)); return (hi-lo)/np.prod(np.abs(2*np.sin((t-self.t)/2))**self.a)
        A = lambda x: self.end(s, u, self.a[l], x); B = lambda y: self.end(sr[::-1], ur[::-1], self.a[(l+1) % len(self.V)], y)
        if hi <= Lg/2: return A(hi)-A(lo)
        if lo >= Lg/2: return B(Lg-lo)-B(Lg-hi)
        return (A(Lg/2)-A(lo))+(B(Lg/2)-B(Lg-hi))
    def end(self, s, u, a, x):                      # angle belonging to the arc length x from a vertex with exponent a (log-log interpolation)
        if x <= 0: return 0.0
        i = min(max(np.searchsorted(s, x)-1, 0), len(s)-2)
        return u[1]*(x/s[1])**(1/(1+a)) if i == 0 else float(np.exp(np.interp(np.log(x), np.log(s[i:i+2]), np.log(u[i:i+2]))))
def L_(u): return u[-1]
def square(G=20000, **k): return Poly(np.pi/4+np.arange(4)*np.pi/2, [.5]*4, G, **k)
def star(p, a, G=20000, **k): return Poly(np.arange(2*p)*np.pi/p, [a, 2/p-a]*p, G, **k)       # p tips with exterior angle (1+a)pi, p vertices with exterior angle (1+2/p-a)pi
def tee(t, G=20000, **k):                                                                    # letter T: a slit attached to the middle of a segment
    u = np.arccos((np.cos(t)-1)/2); h = np.pi/2; return Poly([h, h+t, h+u, h-u+2*np.pi, h-t], [1, -.5, 1, 1, -.5], G, **k)
def bent(b, G=20000, **k):                                                                   # Jordan arc of two equal segments with angle b*pi (0 < b < 1) at the corner; two prevertices there
    s = np.arccos(b-1); return Poly([0, s, np.pi, 2*np.pi-s], [1-b, 1, b-1, 1], G, **k)
if __name__ == "__main__":
    from math import gamma, pi
    P = square(); print("square: closing error %.1e, side %.10f, exact side/cap %.10f" % (P.gap, abs(P.V[1]-P.V[0]), 4*pi**1.5/gamma(.25)**2))
    for p, a in ((4, .9), (3, .95), (2, .97), (2, .5)):
        P = star(p, a); print("star", p, a, "closing error %.1e" % P.gap, "vertices", np.round(P.V, 4))
    P = bent(.5); print("bent segment, right angle: closing error %.1e" % P.gap, "vertices", np.round(P.V, 5))
    P = tee(.6); print("T: closing error %.1e" % P.gap, "vertices", np.round(P.V, 5))
