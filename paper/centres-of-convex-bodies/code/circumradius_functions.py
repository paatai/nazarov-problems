# Curated by Paata Ivanisvili
# Rigorous enclosures (ball arithmetic, python-flint) of the function F(q) of Section 6.4 of the paper and of F', F''.
# Names: h is the number eta of the paper, r = t_0, r2 = t_0^2, b = A, e = the number E/mu, rhohat = rho*E/r; in class Box eta is the number zeta = H(H+1)/2, w = 1/d.
# Two evaluations:
#   class Fixed : one integer d >= 3, the root h = h_d enclosed in a tiny ball;
#   class Box   : ALL real d with d^(-1/3) in a given interval [mu_a, mu_b], mu_a >= 0 (mu_a = 0 contains the limit d = infinity).
# Truncated power series in the increment T of q (cap 3) give F, F', F''/2 at once.
from flint import arb, acb, arb_series, acb_series, ctx, fmpq
import math
ctx.prec = 80
ctx.cap = 3
ONE = arb(1)

def hull(a, b):
    """ball that contains the interval [a,b] (a, b arb)"""
    return arb(a).union(arb(b))

def up(x):  return arb(x).upper()
def lo(x):  return arb(x).lower()

def bad():  return acb('nan')

class ClipError(Exception):
    pass

def guarded(f):
    """an integrand that cannot be evaluated on a (too large) ball returns a non-finite value; the integrator then bisects"""
    def g(u, an):
        try: return f(u, an)
        except (ValueError, ZeroDivisionError): return bad()
    return g

def right_half(z):
    """True if the ball z lies in Re z > 0 (then log and sqrt are analytic on it)"""
    return bool(z.real > 0)

TOL = 2.0**-24

# ---------------------------------------------------------------- one integer d
class Fixed:
    def __init__(self, d):
        self.d = d; self.n = n = d - 1
        self.h = self.root()
        h = self.h
        self.r2 = 1/(h*h) - 1; self.r = self.r2.sqrt()
        self.rho = (ONE/n - h**n*(1 - (1 - h*h).sqrt())/d)/(1 - h) - 1
        self.E = d*self.r2/2
        self.b = n*d*self.r2*self.r
        self.eps = d*(1 - h)
        self.gamma = d*h/(d + 1)
        self.rhohat = self.rho*self.E/self.r
        self.qminus = -(self.eps/(1 - self.eps**2).sqrt())/self.E
        self.qplus = 1/self.rhohat
    # sign of  n d int_0^{a0} cos^{d-2}a (cos a - h) da - h^d ;  substitution tan a = r x
    def phi(self, h):
        d, n = self.d, self.n
        r2 = 1/(h*h) - 1; b = n*d*r2*r2.sqrt()
        def f(x, an):
            w = 1 + r2*x*x
            if an and not right_half(w): return bad()
            return w.pow(acb(-fmpq(n + 1, 2)))*(w.rsqrt() - h)/r2
        return b*acb.integral(guarded(f), 0, 1, abs_tol=arb(2)**-60, rel_tol=arb(2)**-60).real - h**d
    def root(self):
        d, n = self.d, self.n
        a, c = 0.5, 1 - 1e-13
        def g(hh):                                   # floating point guess
            v = self.phi(arb(hh)); return float(v.mid())
        for _ in range(60):
            m = 0.5*(a + c)
            if g(m) > 0: a = m
            else: c = m
        w = 1e-12*(1 - a) + 1e-15
        l, u = arb(a - w), arb(c + w)
        assert self.phi(l) > 0 and self.phi(u) < 0, ('root', d)   # phi is decreasing in h: exactly one zero
        return hull(l, u)
    def F(self, q, order=2, x0const=None):
        """q: arb ball; returns [F, F', F''] (order 2) or [F] (order 0) valid for all q in the ball"""
        d, n, h, r, r2, E = self.d, self.n, self.h, self.r, self.r2, self.E
        ctx.cap = order + 1
        Q = arb_series([q, 1]) if order else arb_series([q])
        ka = E*Q; k1 = (1 + ka*ka).rsqrt(); s = ka*k1
        c = h - s/d
        X2 = (1/(c*c) - 1)/r2
        x1 = sqrt_clip(X2, order)
        x0 = self.rhohat*Q if x0const is None else arb_series([x0const])
        kc, x0c, dx = tocs(ka*r), tocs(x0), tocs(x1 - x0)
        def f(u, an):
            x = x0c + dx*u
            w = 1 + r2*x*x; v = 1 - kc*x
            if not (right_half(w[0]) and right_half(v[0])): return bad()
            lw = w.log()
            val = (v.log()*(n - 1) - lw*(acb(n + 1)/2)).exp()*((lw/(-2)).exp() - acb(h))/acb(r2)*dx
            return val
        ints = integrate_series(f, order)
        T = k1*c**(n + 1)*(1 - ka*r*x1)**n
        res = [self.b*ints[i] - T[i] for i in range(order + 1)]
        ctx.cap = 3
        if order == 2: res[2] = 2*res[2]
        return res

def tocs(s):
    return acb_series([acb(s[i]) for i in range(ctx.cap)])

def sqrt_clip(X2, order):
    if X2[0] > 0: return X2.sqrt()
    if order: raise ClipError()
    a = X2[0]; assert up(a) >= 0
    return arb_series([hull(0, up(a).sqrt())])

def integrate_series(f, order):
    """integral over u in [0,1] of the coefficients of T^0..T^order of f(u)"""
    out = []
    for i in range(order + 1):
        def g(u, an, i=i):
            v = f(u, an)
            return v[i] if isinstance(v, acb_series) else v
        w = acb.integral(guarded(g), 0, 1, abs_tol=arb(TOL), rel_tol=arb(TOL), eval_limit=20000)
        out.append(w.real)
    return out

# ---------------------------------------------------------------- all real d with d^(-1/3) in [mu_a, mu_b]
NT = 24
def L1s(y):
    """-log(1-y)/y for an acb_series y with |y0| < 1/2: Taylor polynomial of degree NT-1 plus the tail"""
    m = up(abs(y[0]))
    if not (m < 0.5): return None
    p = acb_series([acb(fmpq(1, NT))])
    for k in range(NT - 2, -1, -1): p = p*y + acb(fmpq(1, k + 1))
    return p + tail(y, m)
def L2s(y):
    """log(1+y)/y = L1(-y)"""
    return L1s(-y)
def tail(y, m):
    # R(y) = sum_{k>=NT} y^k/(k+1): |R| <= m^NT/(1-m), |R'| <= m^(NT-1)/(1-m), |R''/2| <= NT m^(NT-2)/(1-m)^2
    t0 = up(m**NT/(1 - m)); t1 = up(m**(NT - 1)/(1 - m)); t2 = up(NT*m**(NT - 2)/(1 - m)**2)
    B = lambda t: acb(arb(0, float(t)*1.0000001 + 1e-300), arb(0, float(t)*1.0000001 + 1e-300))
    if ctx.cap == 1: return acb_series([B(t0)])
    y1, y2 = y[1], y[2]
    return acb_series([B(t0), B(t1)*y1, B(t1)*y2 + B(t2)*y1*y1])
def L2real(y):
    """log(1+y)/y for a real ball y in [0,1/2)"""
    return L2s(acb_series([acb(y)]))[0].real

class Box:
    def __init__(self, mu_a, mu_b, e_a, e_b):
        ctx.cap = 1
        self.mu = mu = hull(arb(mu_a), arb(mu_b))
        ea, eb = arb(e_a), arb(e_b)
        assert mu.lower() > -1e-9 and self.Phi(ea) < 0 and self.Phi(eb) > 0, ('root box', mu_a, mu_b)
        self.e = e = hull(ea, eb)
        self.setpar(e)
        ctx.cap = 3
    def base(self, e):
        mu = self.mu
        w = mu**3; E = e*mu; r = (2*e).sqrt()*mu**2; r2 = 2*e*mu**4; b = (1 - w)*(2*e).sqrt()**3
        return w, E, r, r2, b
    def Phi(self, e):
        """F(0) = b int_0^1 exp(-E x^2 L2(r2 x^2)) D(x) dx - exp(-E L2(r2)); increasing in e for fixed d"""
        w, E, r, r2, b = self.base(e); H = (1 + r2).sqrt()
        def f(x, an):
            W = 1 + r2*x*x
            if not right_half(W): return bad()
            l = L2s(acb_series([r2*x*x]))
            if l is None: return bad()
            sq = W.sqrt()
            return (-E*x*x*l[0]).exp()*(1 - x*x)/(sq*H*(sq + H))
        return b*acb.integral(guarded(f), 0, 1, abs_tol=arb(TOL), rel_tol=arb(TOL)).real - (-E*L2real(r2)).exp()
    def setpar(self, e):
        w, E, r, r2, b = self.base(e); self.w, self.E, self.r, self.r2, self.b = w, E, r, r2, b
        self.H = H = (1 + r2).sqrt(); self.h = h = 1/H
        self.eta = eta = H*(H + 1)/2
        self.hd = hd = (-E*L2real(r2)).exp()
        l2 = L2real(r2)
        y = (1 - w)*E*l2                                   # h^n = exp(-y)
        # phi2(y) = (exp(-y)-1+y)/y^2 = 1/2 - y/6 + y^2/24 - ... : alternating with decreasing terms for 0 <= y <= 1
        yy = hull(0 if not (y.lower() > 0) else y.lower(), y.upper())
        assert yy.upper() < 1
        phi2 = arb(1)/2 - yy/6 + yy**2/24 - hull(0, up(yy)**3/120)
        # g3 = (eta*L2(r2) - 1)/r2 lies in [(1/2-(H-1)/6)/(H+1), (1/2)/(H+1)] : see the paper, Section 6.4
        th = H - 1; g3 = hull(lo((arb(1)/2 - th/6)/(H + 1)), up(arb(1)/2/(H + 1)))
        self.rhohat = eta*hd + E*r*g3 - (r/2)*eta*l2 - eta*(1 - w)*l2**2*(b/4)*phi2 + 2*eta*E/b
        self.rho_over_mu = self.rhohat*(2*e).sqrt()/e       # rho = rhohat r/E = rhohat sqrt(2e) mu/e
        self.eps_over_mu = e/eta                            # eps = d(1-h) = E/eta
        eps = E/eta; self.eps = eps
        self.qminus = -1/(eta*(1 - eps**2).sqrt()); self.qplus = 1/self.rhohat
        self.rho = self.rho_over_mu*self.mu
    def F(self, q, order=2, x0const=None):
        w, E, r, r2, b, H, h = self.w, self.E, self.r, self.r2, self.b, self.H, self.h
        ctx.cap = order + 1
        Q = arb_series([q, 1]) if order else arb_series([q])
        ka = E*Q; k1 = (1 + ka*ka).rsqrt(); s = ka*k1
        y = s*w*H                                           # s/(d h)
        g2 = (1 - y/2)/((1 - y)*(1 - y))
        X2 = 1 + (1 + r2)*H*(Q*k1)*g2                       # x1^2 ;  s/E = q/sqrt(1+kappa^2)
        x1 = sqrt_clip(X2, order)
        x0 = self.rhohat*Q
        kr = ka*r
        B1 = (1 - 2*w)/(1 - w)*(b/2)                        # (n-1) kappa r = B1 q
        krc, Qc, x0c, dx = tocs(kr), tocs(Q), tocs(x0), tocs(x1 - x0)
        def f(u, an):
            x = x0c + dx*u; xx = x*x; W = 1 + r2*xx
            if not right_half(W[0]): return bad()
            l1 = L1s(krc*x); l2 = L2s(r2*xx)
            if l1 is None or l2 is None: return bad()
            sq = W.sqrt()
            return (-(B1*Qc*x*l1) - E*xx*l2).exp()*(1 - xx)/(sq*H*(sq + H))*dx
        ints = integrate_series(f, order)
        X1c = tocs(x1); l1 = L1s(krc*X1c); ly = L1s(tocs(y))
        ex = (-(tocs(s)*H*ly) - (b/2)*Qc*X1c*l1).exp()      # c^d/h^d * (1-kappa r x1)^n ;  n kappa r = (b/2) q
        T = [ (tocs(k1*self.hd)*ex)[i].real for i in range(order + 1)]
        res = [b*ints[i] - T[i] for i in range(order + 1)]
        ctx.cap = 3
        if order == 2: res[2] = 2*res[2]
        return res
