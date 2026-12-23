# Curated by Paata Ivanisvili
# R^5 (m = 1, SO(3)), NUMERICAL (no error bounds): the two-angle inequality (I) of NOTE_R5.md:
#   S(y,y') = int_0^1 s^-2 sup_tau [ m(x,N;u_s,tau) - k(y) min(tau^2,tau0^2)/2 ] ds  <  p(x,N;q),   x = x(y), N = x(y') unit vectors in the closed chamber, |y|,|y'| <= 30 degrees,
#   k(y) = 0.04/kappa, tau0 = 1/2 for kappa = 30 deg - |y| < 4 deg (kappa in radians); k = -0.1, tau0 = 1 otherwise. tau runs over [-1.3,1.3] (|<x,g.u>| <= 1).
# Given v = g_2 (uniform on S^2): <x,g.u> = a + R cos(chi), <N,g.u> has conditional mean b + C (<x,g.u>-a); the integrals over chi and tau are elementary.
import numpy as np, sys
q = np.array([1, 0, -1])/np.sqrt(2); qp = np.array([-1, 2, -1])/np.sqrt(6); deg = np.pi/180
def sphere(n):      # v in S^2 with the pole at e_1 (for y -> -30 deg the simple eigenvalue of x is the first one); nodes graded towards the pole
    g, w = np.polynomial.legendre.leggauss(n); c = (g+1)/2; z = 1-c**2; wz = c*w; ph = (np.arange(n)+.5)/n*np.pi/2; Z, PH = np.meshgrid(z, ph, indexing='ij'); r2 = 1-Z**2
    return np.array([(Z**2).ravel(), (r2*np.cos(PH)**2).ravel(), (r2*np.sin(PH)**2).ravel()]), np.repeat(wz/n, n)
class Pair:
    def __init__(s, y, yy, A, w):
        x, N = np.cos(y)*q+np.sin(y)*qp, np.cos(yy)*q+np.sin(yy)*qp; s.w = w; s.lx, s.lN = x@A, N@A; s.al = yy-y
        s.Bxx = np.maximum(2-4*(x*x)@A+s.lx**2, 1e-300); s.BNN = np.maximum(2-4*(N*N)@A+s.lN**2, 0); s.BxN = 2*(x@N)-4*(x*N)@A+s.lx*s.lN
    def pq(s): return (s.w*(np.sqrt(s.BNN)-s.BxN/np.sqrt(s.Bxx))).sum()/np.sqrt(2)/np.pi
    def m(s, eps, ts):
        u2 = 2*np.sin(eps)/np.sqrt(6); a = 1.5*u2*s.lx; b = 1.5*u2*s.lN; R = np.cos(eps)/np.sqrt(2)*np.sqrt(s.Bxx); C = s.BxN/s.Bxx
        def prim(z): z = np.clip(z, -R, R); return b*np.arcsin(z/R)-C*np.sqrt(np.maximum(R*R-z*z, 0))
        p0 = prim(-a); return np.array([-(s.w*(prim(t-a)-p0)).sum()/np.pi for t in ts])
    def sup(s, eps, k):
        t0 = .5 if k > 0 else 1.0; pen = lambda t: .5*k*np.minimum(t**2, t0**2)
        tm = min(1.0, 2.0*np.tan(abs(s.al))*abs(np.sin(3*eps))+1e-4); far = np.geomspace(tm*1.3, 1.3, 9) if tm < .99 else np.array([1.15, 1.3])
        pos = np.concatenate([np.geomspace(tm*3e-3, tm, 18), far]); ts = np.concatenate([-pos[::-1], pos]); h = s.m(eps, ts)-pen(ts); j = int(np.argmax(h))
        t2 = np.linspace(ts[max(j-1, 0)], ts[min(j+1, len(ts)-1)], 7); return max((s.m(eps, t2)-pen(t2)).max(), 0.0)
def kfun(y):
    kap = np.pi/6-abs(y); return .04/kap if kap < 4*deg else -.1
g3, w3 = np.polynomial.legendre.leggauss(3)
def ratio(ydeg, yydeg, A, w, k=None):
    y, yy = ydeg*deg, yydeg*deg; kap = np.pi/6-abs(y); ed = [0]+[c*kap for c in (1, 2, 3, 4, 6, 10) if c*kap < .45]+[.6, .85, 1.0]
    if len(ed) < 6: ed = [0, .05, .15, .3, .45, .6, .85, 1.0]
    P = Pair(y, yy, A, w); k = kfun(y) if k is None else k; h1 = ed[1]; nodes = [(.5*h1, .75*h1), (h1, .25*h1)]   # on [0,h1/2] the integrand sup/s^2 is replaced by its value at h1/2 (rounding errors)
    for l, h in zip(ed[1:-1], ed[2:]): nodes += [((l+h)/2+(h-l)/2*x, c*(h-l)/2) for x, c in zip(g3, w3)]
    return sum(c*P.sup(-np.arcsin(s_)/3, k)/s_**2 for s_, c in nodes)/P.pq()
if __name__ == '__main__':
    A, w = sphere(int(sys.argv[1]) if len(sys.argv) > 1 else 200); best = (0,)
    for kd in (.1, .2, .5, 1, 2, 3, 3.9, 4.1, 5, 7, 10, 15, 20, 25, 30):
        y = -30+kd; row = []
        for al in (-25, -15, -8, -4, -2, 2, 4, 8, 15, 25, 40, 55):
            if abs(y+al) > 30: continue
            r = ratio(y, y+al, A, w); row.append('%d:%.3f' % (al, r)); best = max(best, (r, y, y+al))
        print('y = -30+%.1f  k=%.3f  (y\'-y : S/p)  ' % (kd, kfun(y*deg)), ' '.join(row), flush=True)
    print('largest ratio on this grid: %.3f at y=%.2f, y\'=%.2f' % best)
