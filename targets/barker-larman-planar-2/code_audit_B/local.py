# Curated by Paata Ivanisvili
# Audit B, independent code: local objects near the hyperbolic fixed point P=(0,1) of
#   F_f(u,S)=(u-g(S+f(u)), S+f(u)),  g(S)=2 arctan S - pi/2,  f0(u)=-delta^2 sin 4u.
# Everything is a power series, computed with ball arithmetic (python-flint) and then rounded to midpoints.
from flint import arb, acb, arb_poly, acb_poly, arb_series, ctx
import math

class Local:
    """sign c=+1: left side of P (y=-u, q=S-1); c=-1: right side of P (y=u, q=1-S).
    On each side the arriving branch has kinetic function K_c, the departing one (reversed in time) K_{-c}."""
    def __init__(L, delta, N=70, bits=300):
        ctx.prec = bits; ctx.cap = N + 1
        L.N = N; L.delta = arb(delta); L.d2 = L.delta**2
        L.kap = 2*L.delta.asinh() if hasattr(arb, 'asinh') else 2*(L.delta + (1 + L.d2).sqrt()).log()
        L.lam = (-L.kap).exp(); L.pi = arb.pi()
        L.Y = {}; L.dY = {}; L.Yi = {}; L.w = {}
        for c in (1, -1):
            co = L._series(c)
            Ys = arb_series(co, N + 1)
            L.Y[c] = arb_poly(co)
            L.dY[c] = arb_poly([(k)*co[k] for k in range(1, N + 1)])
            inv = Ys.reversion()
            L.Yi[c] = L._mid(inv)
            # arriving curve q=w_c(y): w_c(Y(z)) = K_c(Y(z)-Y(z/lam))
            back = arb_series([co[k]*(1 - L.lam**(-k)) for k in range(N + 1)], N + 1)
            wz = L.Kser(back, c)
            L.w[c] = L._mid(wz(inv))
        # psi = Ytilde^{-1} o Y ; e^{-kap psi(x)} = Yi_{-c}(Y_c(zeta)); theta(zeta) = -log(that/zeta)/kap
        L.th = {}; L.a1 = {}
        for c in (1, -1):
            comp = L._ser(L.Yi[-c])(L._ser(L.Y[c]))
            cc = [comp[k] for k in range(1, N + 1)]           # divide by zeta
            t = -arb_series(cc, N).log()/L.kap
            tc = [arb(t[k].mid()) for k in range(N)]; tc[0] = arb(0)
            L.th[c] = arb_poly(tc)
            L.a1[c] = arb_poly([tc[k]*(L.lam**k - 1) for k in range(N)])   # a1(x)=theta(x+1)-theta(x)
    def _ser(L, p):
        return arb_series([p[k] for k in range(L.N + 1)], L.N + 1)
    def _mid(L, s):
        return arb_poly([arb(s[k].mid()) for k in range(L.N + 1)])
    def Kser(L, t, c):
        # K_+(t)=tan(t/2+pi/4)-1 = 2T/(1-T), K_-(t) = 2T/(1+T), T=tan(t/2)
        h = t*arb('0.5'); T = h.sin()/h.cos()
        return 2*T/(1 - c*T)
    def K(L, t, c):
        T = (t/2).tan(); return 2*T/(1 - c*T)
    def k(L, q, c):
        # inverse of K_c: T = q/(2+c q)
        return 2*(q/(2 + c*q)).atan()
    def _series(L, c):
        """coefficients of the solution Y=zeta+... of the second order equation, one order at a time"""
        N = L.N; lam = L.lam; co = [arb(0)]*(N + 1); co[1] = arb(1)
        for n in range(2, N + 1):
            m = n + 1
            D1 = arb_series([co[k]*(lam**(2*k) - lam**k) for k in range(m)], m)
            D0 = arb_series([co[k]*(lam**k - 1) for k in range(m)], m)
            Z = arb_series([4*co[k]*lam**k for k in range(m)], m)
            res = L.Kser(D1, c) - L.Kser(D0, c) - L.d2*Z.sin()
            dn = (1 - lam**(n - 1))*(1 - lam**(n + 1))
            co[n] = arb((-res[n]/dn).mid())
        return co
    # convenience: functions of the time coordinate x (zeta=e^{-kap x})
    def zeta(L, x): return (-L.kap*x).exp()
    def Yx(L, x, c): return L.Y[c](L.zeta(x))
    def dYx(L, x, c): z = L.zeta(x); return -L.kap*z*L.dY[c](z)
    def X(L, y, c): return -(L.Yi[c](y)).log()/L.kap
    def theta(L, x, c): return L.th[c](L.zeta(x))
    def a1x(L, x, c): return L.a1[c](L.zeta(x))
    def psi(L, x, c): return x + L.theta(x, c)

def m(x):
    return arb(x.mid())

if __name__ == '__main__':
    for d in ('0.2', '0.1', '0.05', '0.02'):
        L = Local(d)
        lam, kap = L.lam, L.kap
        for c in (1, -1):
            c2 = c*(1 - lam**2)/(2*(1 + lam + lam**2))
            y = arb('0.02'); x = arb(-(arb('0.03').log()/kap).mid())
            print('delta', d, 'c', c, 'kappa %.5f' % float(kap.mid()),
                  '| c2 formula err %.1e' % abs(float((L.Y[c][2] - c2).mid())),
                  '| (3.6) %.1e' % abs(float((L.w[c](y) + L.w[-c](-y)).mid())),
                  '| psi consistency %.1e' % abs(float((L.X(L.Yx(x, c), -c) - L.psi(x, c)).mid())),
                  '| a1/((1-lam)zeta) at zeta=.03: %.6f' % float((L.a1x(x, c)/((1 - lam)*L.zeta(x))).mid()),
                  ' 2c2/kappa %.6f' % float((2*c2/kap).mid()))
