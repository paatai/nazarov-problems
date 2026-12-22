"""Section 5: contraction of the mixed scheme (2b symmetric visits, then a one-sided visits) for p<2<=q.
Entrance data of a visit: b^1 side (v,w), b^2 side (v',w').  G = (1/Lam)*sum of Lam^2 independent cosines.
one-sided visit first replaces  (v,w) -> (v+gG, w-gG), g=v+w ;  (v',w') -> (h+2w'G, 0), h=v'+w'.
Then: direct exit (prob pi): (v,w)->(w/pi-v, 2v);  exit after a toward move (prob <= 2pi^2): (v,w)->(-v,2v).
The operator f -> E f(next) acts on functions homogeneous of degree p (q): we discretise the angle and
compute the growth factor of a full super-cycle (sup over directions, after several cycles)."""
import numpy as np
def growth(p, pi, a, b, side, ncyc=6, NG=4000):
    ph = np.pi*np.arange(NG)/NG                       # direction (cos,sin) = (v, s*w) in log-compressed form
    # use a grid in t = asinh scale to resolve very different sizes of v and w
    t = np.linspace(-60, 60, NG); V = np.stack([np.cosh(t)**-1*np.sinh(t), np.cosh(t)**-1*np.ones(NG)])  # (v,w)=(tanh,sech)
    V2 = V                                            # all lines with w>=0 are covered, v/w = sinh t
    F = np.ones(NG)                                   # f(v,w)=F(t)*(|v|^2+|w|^2)^(p/2)
    def ev(F, v, w):
        r2 = v*v+w*w; tt = np.arcsinh(np.where(w >= 0, 1, -1)*v/np.maximum(np.abs(w), 1e-300))
        return np.interp(tt, t, F)*r2**(p/2)
    gx, gw = np.polynomial.hermite_e.hermegauss(40); gw = gw/gw.sum(); gx = gx/np.sqrt(2)      # var 1/2
    def S(F, v, w): return pi*ev(F, w/pi-v, 2*v)+2*pi**2*ev(F, -v, 2*v)
    def visit(F, kind):
        v, w = V
        if kind == 'S': return S(F, v, w)
        out = 0
        for x, c in zip(gx, gw):
            if side == 1: g = v+w; out = out+c*S(F, v+g*x, w-g*x)
            else: h = v+w; out = out+c*S(F, h+2*w*x, 0*w)
        return out
    logs = []
    for c in range(ncyc):
        for k in ['A']*a+['S']*(2*b): F = visit(F, k)            # backward in time: last visits first
        m = F.max(); logs.append(np.log2(m)); F = F/m
    return logs
for p, q, a, b in [(1.2, 3.0, 5, 3), (1.1, 5.0, 8, 2), (1.5, 2.2, 3, 5), (1.3, 3.0, 9, 6)]:
    assert p-1 < b/(a+b) < 1/(q-1)
    for nu in (6, 10, 16, 24):
        g1 = growth(p, 2.0**-nu, a, b, 1); g2 = growth(q, 2.0**-nu, a, b, 2)
        th1 = -nu*(a*(1-p)+b*(2-p)); th2 = -nu*(a+b*(2-q))
        print("p=%.2f q=%.2f a=%d b=%d pi=2^-%d: log2 growth per super-cycle  b1: %.1f (theory ~%.1f+C)  b2: %.1f (theory ~%.1f+C)" % (p, q, a, b, nu, g1[-1], th1, g2[-1], th2), flush=True)
