# Curated by Paata Ivanisvili
"""Scaled functions in ball arithmetic (python-flint arb).
x = s3 - T*Y (s3 = sqrt 3).  For a = s3-T*Y1 < b = s3-T*Y2 (Y1>Y2) put C=(Y1+Y2)/2, H=(Y1-Y2)/2,
mu=s3-T*C, h=T*H, d=1+h^2, z=mu*h/d, q=mu*H/d.  All formulas are free of cancellation for T->0,
T may be a ball containing 0 (but T>=0 is always meant).
  yh   = (s3-M(a,b))/T        = C+mu*T*H^2/(sqrt d (1+sqrt d))
  gh   = g/T^4                = 2 mu H^3[(C(2 s3-T C))/3+2 T H^2+T^3 H^4]/d^3 - 2 T q^5 s5(z^2)
  sh   = (R+P)/T^4            = mu^2 H^4/d^2+H^4 u(h^2)-q^4/2-T^2 q^6 t6(z^2)
  Rh, Ph = (sh+gh)/2, (sh-gh)/2
  rb = R_b/T^3, ra = R_a/T^3, pa = P_a/T^3, pb = P_b/T^3, Jh = J/T^6  (Lemma 1.1)
  psih = psi/T^5
with s5(x)=sum x^k/(2k+5), t6(x)=sum x^k/(k+3), u(x)=sum (-x)^k/(k+2)."""
from flint import arb, ctx
ctx.prec = 160
S3 = arb(3).sqrt()
PH3 = (-arb(3)/2).exp()          # phi(s3)
def I(a, b=None):
    """closed interval [a,b] as a ball"""
    if b is None: return arb(a)
    a = arb(a); b = arb(b)
    return a.union(b)
def lo(x): return x.lower()
def hi(x): return x.upper()
def Phi(x): return (arb.pi()/2).sqrt()*(x/arb(2).sqrt()).erfc()
def phi(x): return (-x*x/2).exp()
def _s5_pt(x):
    """x>=0 thin ball; increasing in x"""
    if hi(x) < 0.04:
        s = arb(0); t = arb(1)
        for k in range(40): s += t/(2*k+5); t *= x
        return s + (t/(1-x)).union(arb(0))
    z = x.sqrt()
    return (((1+z)/(1-z)).log()/2-z-z**3/3)/z**5
def _t6_pt(x):
    if hi(x) < 0.04:
        s = arb(0); t = arb(1)
        for k in range(40): s += t/(k+3); t *= x
        return s + (t/(1-x)).union(arb(0))
    return (-(1-x).log()-x-x*x/2)/x**3
def _u_pt(x):
    if hi(x) < 0.04:
        s = arb(0); t = arb(1)
        for k in range(40): s += t/(k+2); t *= -x
        return s + arb(0, 1)*abs(t)
    return (x-(1+x).log())/x**2
def _mono(f, x):
    """enclosure of a monotone function on the ball x intersected with [0,inf)"""
    a = lo(x); b = hi(x)
    if a < 0: a = arb(0)
    return f(arb(a)).union(f(arb(b)))
def geo(Y1, Y2, T):
    C = (Y1+Y2)/2; H = (Y1-Y2)/2; mu = S3-T*C; h = T*H; d = 1+h*h
    return C, H, mu, h, d
def yh(Y1, Y2, T):
    C, H, mu, h, d = geo(Y1, Y2, T); sd = d.sqrt()
    return C+mu*T*H*H/(sd*(1+sd))
def gh0(Y1, Y2, T):
    C, H, mu, h, d = geo(Y1, Y2, T); q = mu*H/d; z = q*T
    return 2*mu*H**3*(C*(2*S3-T*C)/3+2*T*H*H+T**3*H**4)/d**3-2*T*q**5*_mono(_s5_pt, z*z)
def sh0(Y1, Y2, T):
    C, H, mu, h, d = geo(Y1, Y2, T); q = mu*H/d; z = q*T
    return mu*mu*H**4/(d*d)+H**4*_mono(_u_pt, h*h)-q**4/2-T*T*q**6*_mono(_t6_pt, z*z)
def slopes(Y1, Y2, T):
    """ra, rb, pa, pb, Jh, Ma, Mb, d"""
    return slopes_CH((Y1+Y2)/2, (Y1-Y2)/2, T)
def slopes_CH(C, H, T):
    mu = S3-T*C; h = T*H; d = 1+h*h; U = d+mu*h; V = d-mu*h; qq = (mu*mu-d)/d
    N = mu*(C*(S3+mu)+T*H*H)
    rb = H*H/2*(N/(d*V)-H*qq*(1/V+1/d)); ra = -H*H/2*(N/(d*V)+H*qq*(1/V-1/d))
    pa = H*H/2*(N/(d*U)+H*qq*(1/U+1/d)); pb = -H*H/2*(N/(d*U)-H*qq*(1/U-1/d))
    m2 = mu*mu/d
    Jh = -H**6*(m2-1)**2/(U*V)
    sd = d.sqrt(); z = mu*h/d
    return ra, rb, pa, pb, Jh, (1+z)/(2*sd), (1-z)/(2*sd), d
def _mid(x): return arb(x.mid())
def _cent(f, d1, d2, Y1, Y2, T):
    """centered form; d1,d2 = partial derivatives on the box"""
    a = _mid(Y1); b = _mid(Y2)
    return f(a, b, T)+d1*(Y1-a)+d2*(Y2-b)
def thin(x): return x.rad() < 1e-12
def Rh(Y1, Y2, T):
    f = lambda a, b, T: (sh0(a, b, T)+gh0(a, b, T))/2
    if thin(Y1) and thin(Y2): return f(Y1, Y2, T)
    ra, rb = slopes(Y1, Y2, T)[:2]
    return _cent(f, -ra, -rb, Y1, Y2, T)
def Ph(Y1, Y2, T):
    f = lambda a, b, T: (sh0(a, b, T)-gh0(a, b, T))/2
    if thin(Y1) and thin(Y2): return f(Y1, Y2, T)
    s = slopes(Y1, Y2, T)
    return _cent(f, -s[2], -s[3], Y1, Y2, T)
def gh(Y1, Y2, T):
    if thin(Y1) and thin(Y2): return gh0(Y1, Y2, T)
    ra, rb, pa, pb = slopes(Y1, Y2, T)[:4]
    return _cent(gh0, pa-ra, pb-rb, Y1, Y2, T)
def em1(l, T):
    """(1-exp(-l T^4))/T^4 for |l|T^4<=1"""
    w = l*T**4
    # (1-e^{-w})/w is decreasing in w : = 1-w/2+w^2/6-...
    def f(w):
        s = arb(0); t = arb(1)
        for k in range(1, 40):
            t = t/k; s += t; t = -t*w
        return s+arb(0, 1)*abs(t)
    a = f(arb(lo(w))); b = f(arb(hi(w)))
    return l*a.union(b)
def th(y, T):
    """(Phi(s3-T y)-Phi(s3))/T"""
    def f(y):
        if lo(T) > 1e-5 and T.rad() < 1e-25: return (Phi(S3-T*y)-Phi(S3))/T
        return y*phi(S3-T*y.union(arb(0)))
    if thin(y): return f(y)
    m = _mid(y); return f(m)+phi(S3-T*y)*(y-m)
def psih(Y1, Y2, T):
    def f(a, b, T):
        C, H, mu, h, d = geo(a, b, T)
        if lo(T) > 1e-5 and T.rad() < 1e-25:
            x = S3-T*a; y = S3-T*b; m = (x+y)/2/d.sqrt()
            return ((Phi(x)+Phi(y))/2-Phi(m))/T**5
        # T small: psi/T^5 = int int H'^2 kappa, kappa = A(T)(2 s3 C'+T(3H'^2-C'^2)), A=phi(M)mu/(4 d^{7/2})
        # |kappa-(3/2)phi(s3)C'| <= T*K on |C'|<=Cm, 0<=H'<=Hm, and int int H'^2 = H^4/3
        Cm = arb(max(abs(float(hi(a))), abs(float(lo(a))), abs(float(hi(b))), abs(float(lo(b))))+1e-9); Hm = arb(hi(H))
        CC = arb(0, 1)*Cm; HH = Hm*arb(0.5, 0.5)
        TT = arb(0).union(T)
        mu_ = S3-TT*CC; h_ = TT*HH; d_ = 1+h_*h_; sd = d_.sqrt(); M_ = mu_/sd
        A = phi(M_)*mu_/(4*d_**3*sd)
        dlog = -M_*(-CC/sd-mu_*h_*HH/(d_*sd))-CC/mu_-7*h_*HH/d_
        K = abs(A*dlog*2*S3*CC)+abs(A*(3*HH*HH-CC*CC))
        return PH3*C*H**4/2+arb(0, 1)*(arb(hi(TT))*arb(hi(K))*H**4/3)
    if thin(Y1) and thin(Y2): return f(Y1, Y2, T)
    m1 = _mid(Y1); m2 = _mid(Y2)
    P = Ph(Y1, Y2, T); R = Rh(Y1, Y2, T)
    d1 = phi(S3-T*Y1)*em1(-P, T)/2      # (1-e^P)/T^4 = em1(-P)
    d2 = phi(S3-T*Y2)*em1(-R, T)/2      # -(e^R-1)/T^4 = em1(-R)
    return f(m1, m2, T)+d1*(Y1-m1)+d2*(Y2-m2)
