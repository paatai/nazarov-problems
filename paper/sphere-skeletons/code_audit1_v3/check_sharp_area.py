"""Curated by Paata Ivanisvili.  Tests for optional_sharp_area.diff (Theorem 1.12(d): the constant 2 pi is best possible).
D_tau = {|arg(z+tau)| < al*pi/2}, 1 < al < 2, map u -> u^al - tau from {Re u > 0}, sink at u = infinity, axis u = x > 0.  The proof does not use these tests."""
import numpy as np, sympy as sp
from scipy.integrate import quad
def gl(n, a, b): x, w = np.polynomial.legendre.leggauss(n); return (b-a)/2*x+(a+b)/2, (b-a)/2*w
def comp(edges, n): L = [gl(n, a, b) for a, b in zip(edges[:-1], edges[1:])]; return np.concatenate([q[0] for q in L]), np.concatenate([q[1] for q in L])
# 1. formula for caps, change of the coordinate, kernel, angular integral
x, y, b, c = sp.symbols('x y b c', real=True); v = b*sp.log((1+x)**2+y**2)-sp.log(1+x**2+y**2+2*b*x)
print("1. dv/dx for caps minus the formula in part (c):", sp.simplify(sp.diff(v, x)+2*(1-b)*x*((1+x)*(1+x+2*b)+y**2)/(((1+x)**2+y**2)*(1+x**2+y**2+2*b*x))))
vz = -sp.log(1+c**2*((x-1)**2+y**2)/((x+1)**2+y**2))+2*c**2/(1+c**2)*sp.log(4/((x+1)**2+y**2)); print("   gradient of v(zeta)-v(u):", [sp.simplify(sp.diff(vz-v.subs(b, (1-c**2)/(1+c**2)), t)) for t in (x, y)])
rng = np.random.default_rng(1); U, W = rng.random(4)*3+1j*rng.standard_normal(4), rng.random(4)*3+1j*rng.standard_normal(4); Z, Y = (U-1)/(U+1), (W-1)/(W+1)
print("   kernel, largest error: %.1e" % abs(-(np.log(abs(Z-Y))+np.log(abs(1-Y.conj()*Z)))/(2*np.pi)+np.log(abs(Z-1))/np.pi+np.log(abs(U-W)*abs(U+W.conj()))/(2*np.pi)-np.log(abs(1+W))/np.pi).max())
ang = lambda al: 2*al*np.sin(al*np.pi/2)/(4-al*al); print("   angular integral, errors:", ["%.1e" % (quad(lambda p: np.cos(2*p)*np.cos(al*p), -np.pi/2, np.pi/2)[0]-ang(al)) for al in (1.1, 1.5, 1.9)])
# 2. I(tau) and tau I'(0)
ph, wp = gl(160, 0, np.pi/2); s, ws = gl(1600, -60, 14); R = np.exp(s)[:, None]
def I_area(al, ta): d = 4*al**2*R**(2*al)/(1+abs(R**al*np.exp(1j*al*ph)[None, :]-ta)**2)**2; m = 2*ws[:, None]*wp[None, :]*d; return (m*np.cos(2*ph)[None, :]/R**2).sum(), m.sum()
dI = lambda al: 16*al**2*ang(al)*quad(lambda r: r**(3*al-3)/(1+r**(2*al))**3, 0, np.inf, limit=300)[0]
print("2. I(tau) against tau*I'(0):")
for al in (1.2, 1.3, 1.5):
    for ta in (0.0, .01, .05, .2): i, a = I_area(al, ta); print("   al=%.1f tau=%.2f: area %.5f pi, I=%+.6f, tau*I'(0)=%.6f" % (al, ta, a/np.pi, i, ta*dI(al)))
# 3. independent test in the disc with formula (8.8): base point u = x, Psi(z) = x^al ((1+z)/(1-z))^al - tau, sink s0 = 1
def disc(al, ta, x0, n=12):
    g = 2.0**-np.arange(0, 34); yy, wy = comp(np.concatenate([[0], g[::-1]]), n); t, wt = comp(np.concatenate([[0], np.pi/2*g[::-1]]), n); T, WT = np.concatenate([t, np.pi-t[::-1]]), np.concatenate([wt, wt[::-1]]); I0 = I1 = 0.0
    for h, w in zip(yy, wy):
        r = 1-h; om = h+2*r*np.sin(T/2)**2-1j*r*np.sin(T); op = h+2*r*np.cos(T/2)**2+1j*r*np.sin(T); p = x0**al*np.exp(al*(np.log(op)-np.log(om))); m = 2*w*r*WT*abs(p)**2*4*al**2/abs(op*om)**2/(1+abs(p-ta)**2)**2; I0 += m.sum(); I1 += (m*(1/r+r)*np.cos(T)).sum()
    return 4*I0/np.pi, I1/(2*I0)-1
print("3. formula (8.8): quotient int(1/z+conj z)rho / (2 int rho) - 1 at the base point x; positive means that V increases towards the sink, so (b) fails:")
for al, ta, x0 in ((1.2, .5, .5), (1.2, .5, .1), (1.2, .2, .01), (1.2, .1, 1e-3), (1.1, .2, 2e-4), (1.12, .1, 1e-5), (.98, .02, 1e-3)): a, q = disc(al, ta, x0); print("   al=%.2f tau=%.2f x=%.0e: area %.5f pi, quotient-1 = %+.3e" % (al, ta, x0, a, q))
# 4. V itself on the axis: V(x)-V(0) = -(1/2pi) int log|1-x^2/u^2| rho dA (k = 1)
def dV(x0, al, ta):
    l = np.log(x0); d = 2.0**-np.arange(1, 26); q, wq = comp(np.concatenate([l+np.array([-60, -20, -8, -3, -1]), l-d, [l], l+d[::-1], l+np.array([1, 3, 8, 30])]), 24); p, w2 = comp(np.concatenate([[0], np.pi/2*2.0**-np.arange(25, -1, -1)]), 12); u = np.exp(q[:, None]+1j*p[None, :])
    return -(2*wq[:, None]*w2[None, :]*4*al**2*np.exp(2*al*q)[:, None]/(1+abs(u**al-ta)**2)**2*np.log(abs(1-x0*x0/u**2))).sum()/(2*np.pi)
print("4. al=1.2, tau=0.5: V(x)-V(0) on the axis:", ", ".join("x=%.3f: %+.6f" % (t, dV(t, 1.2, .5)) for t in (.05, .1, .2, .25, .255, .26, .3, .4, 1.0)), "(maximum inside, near x = 0.254)")
