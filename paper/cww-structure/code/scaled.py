# Curated by Paata Ivanisvili
"""Scaled functions in ball arithmetic (python-flint).  Unit T: a point is x = sqrt3 - T*Y.  For a = sqrt3-T*Y1, b = sqrt3-T*Y2:
   Rh = R/T^4, Ph = P/T^4, gh = Rh-Ph,  yM = (sqrt3-M(a,b))/T,  psih = psi/(phi(sqrt3) T^5),  dPhi(Y1,Y2) = (Phi(x1)-Phi(x2))/(phi(sqrt3) T).
A box (ball) of Y1,Y2 is treated by the mean value theorem: value at the midpoint + derivatives on the whole box.
 * T a number (ball of tiny radius): midpoint values straight from the definitions (log, erfc) with high precision; the dependence on
   the ball T is again estimated by the mean value theorem in T.
 * T in [0,t0] (class argument limit=True): polynomial limit T=0 plus a remainder, bounded through
   Rh = int I dY,  I = k^2 mu(C(sqrt3+mu)+3Tk^2)/(2 d^2 V) at the pairs (Y,Y2), k=(Y-Y2)/2, C=(Y+Y2)/2  (limit 3k^2C), the same for Ph with U,
   psih = 1/2 int w(Y)(e^{T^4 Rh(Y1,Y)}-1)/T^4 dY,  w(Y)=phi(sqrt3-TY)/phi(sqrt3)."""
from flint import arb, ctx
ctx.prec = 420
S3 = arb(3).sqrt(); RT2 = arb(2).sqrt(); SP2 = (arb.pi()/2).sqrt(); PH3 = (-arb(3)/2).exp(); ONE = arb(1)
def hull(x, y): return arb(x).union(arb(y))
def fin(x):
    if not x.is_finite(): raise ArithmeticError("undefined ball")
    return x
def lo(x): return arb(fin(x).lower())
def up(x): return arb(fin(x).upper())
def mag(x): return arb(abs(fin(x)).upper())
def amin(*xs): return min((lo(x) for x in xs))
def amax(*xs): return max((up(x) for x in xs))
def sq(x):
    """[min x^2, max x^2]"""
    u = mag(x)
    if x.contains(0): return hull(0, u*u)
    v = min(abs(x.lower()), abs(x.upper())); return hull(v*v, u*u)
def cells(a, b, n):
    a = arb(a); b = arb(b)
    for j in range(n): yield hull(a+(b-a)*j/n, a+(b-a)*(j+1)/n)
def e1(x):
    """(e^x-1)/x, |x|<1/2"""
    y = mag(x); assert y < arb("0.5"); return 1+x/2+x*x/6+arb(0, (y*y*y/20).upper())
def PhiG(x): return SP2*(x/RT2).erfc()
class Scale:
    def __init__(s, T, limit=False):
        s.lim = limit; s.T = hull(0, T.upper()) if limit else T
        if not limit:
            s.Tm = T.mid(); s.rel = arb((arb(T.rad())/arb(T.lower())).upper()) if T.rad() > 0 else arb(0); assert s.rel < arb("1e-3")
        s.T4 = s.T*s.T*s.T*s.T
    def slopes(s, Y1, Y2):
        """R_a, R_b, P_a, P_b (divided by T^3), M_a, M_b"""
        T = s.T; k = (Y1-Y2)/2; C = (Y1+Y2)/2; h = T*k; mu = S3-T*C; d = 1+h*h; a = S3-T*Y1; b = S3-T*Y2; V = 1-a*h; U = 1+b*h; sd = d.sqrt(); k2 = sq(k)
        c = mu*(C*(S3+mu)+3*T*k2); q = 2*d*d
        Rb = k2*(a*(S3+a)*Y1-5*(a*a-1)*k-4*a*T*k2-(2*a*a-4)*T*T*k2*k-4*a*T*T*T*k2*k2)/(q*V)
        Pa = k2*(b*(S3+b)*Y2+5*(b*b-1)*k-4*b*T*k2+(2*b*b-4)*T*T*k2*k-4*b*T*T*T*k2*k2)/(q*U)
        return -k2*c/(q*V), Rb, Pa, -k2*c/(q*U), U/(2*d*sd), V/(2*d*sd)
    def w(s, Y): return (s.T*Y*(S3-s.T*Y/2)).exp()
    def RPg(s, Y1, Y2):
        """balls for Rh, Ph, gh"""
        Y1 = arb(Y1); Y2 = arb(Y2); A = Y1.mid(); B = Y2.mid(); dA = Y1-A; dB = Y2-B; Ra, Rb, Pa, Pb, _, _ = s.slopes(Y1, Y2)
        if s.lim:
            D = A-B; D3 = D*D*D; k = (Y1-Y2)/2; C = (Y1+Y2)/2; k2 = sq(k); R0 = D3*(3*A+5*B)/32; P0 = -D3*(5*A+3*B)/32
            ra = -3*k2*C; rb = k2*(3*Y1-5*k); pa = k2*(3*Y2+5*k); eR, eP = s.rem(Y1, Y2)
            return R0-ra*dA-rb*dB+eR, P0-pa*dA-ra*dB+eP, R0-P0-(ra-pa)*dA-(rb-ra)*dB+eR+eP
        T = s.Tm; a = S3-T*A; b = S3-T*B; h = (b-a)/2; d = 1+h*h; m2 = ((a+b)/2)*((a+b)/2)/d; T4 = T*T*T*T
        if not (1-a*h > 0): return (arb("nan"),)*3
        ld = 3*d.log()/2; R0 = ((1-a*h).log()-ld+(b*b-m2)/2)/T4; P0 = ((1+b*h).log()-ld+(a*a-m2)/2)/T4; eR = eP = arb(0)
        if s.rel > 0:
            def er(X0, xa, xb):              # T dXh/dT = -Y1 X_a - Y2 X_b - 4 Xh ; first a crude bound of the variation, then the exact expression
                c1 = mag(Y1)*mag(xa)+mag(Y2)*mag(xb); X = X0-xa*dA-xb*dB; e = arb(0, (s.rel*(c1+8*(mag(X)+c1))).upper())
                return arb(0, (s.rel*mag(-Y1*xa-Y2*xb-4*(X+e))).upper())
            eR = er(R0, Ra, Rb); eP = er(P0, Pa, Pb)
        return R0-Ra*dA-Rb*dB+eR, P0-Pa*dA-Pb*dB+eP, R0-P0-(Ra-Pa)*dA-(Rb-Pb)*dB+eR+eP
    def rem(s, Y1, Y2):
        T = s.T; L = mag(Y1-Y2); k = hull(0, L/2); k = k.union(-k); C = hull(Y1, Y2); h = T*k; mu = S3-T*C; d = 1+h*h; r = []
        for W in (d-mu*h, d+mu*h):
            z = sq(k)*((mu*(S3+mu)/(2*d*d*W)-3)*C+3*T*sq(k)*mu/(2*d*d*W)); r.append(arb(0, (L*mag(z)).upper()))
        return r
    def yM(s, Y1, Y2):
        Y1 = arb(Y1); Y2 = arb(Y2)
        if s.lim: k = (Y1-Y2)/2; C = (Y1+Y2)/2; h = s.T*k; r = (1+h*h).sqrt(); return C+s.T*(S3-s.T*C)*sq(k)/(r*(1+r))
        A = Y1.mid(); B = Y2.mid(); T = s.Tm; a = S3-T*A; b = S3-T*B; h = (b-a)/2; v = (S3-(a+b)/2/(1+h*h).sqrt())/T; _, _, _, _, Ma, Mb = s.slopes(Y1, Y2)
        v = v+Ma*(Y1-A)+Mb*(Y2-B)
        if s.rel > 0:
            e = arb(0, (s.rel*2*(mag(Y1)*mag(Ma)+mag(Y2)*mag(Mb)+mag(v))).upper()); v = v+arb(0, (s.rel*mag(Y1*Ma+Y2*Mb-(v+e))).upper())
        return v
    def psih(s, Y1, Y2):
        Y1 = arb(Y1); Y2 = arb(Y2); A = Y1.mid(); B = Y2.mid(); R, P, _ = s.RPg(Y1, Y2)
        pa = -s.w(Y1)*P*e1(P*s.T4)/2; pb = -s.w(Y2)*R*e1(R*s.T4)/2            # derivatives in Y1, Y2
        if s.lim:
            D3 = (Y1-Y2)*sq(Y1-Y2); y = hull(Y1, Y2); L = mag(Y1-Y2); eR = s.rem(Y1, Y2)[0]; Rm = L*L*L*mag(y)/4+mag(eR)
            e = mag(s.w(y)-1)*Rm*(1+Rm*s.T4)+Rm*Rm*s.T4+mag(eR)
            return (A+B)*sq(sq(A-B))/64+D3*(5*Y1+3*Y2)/64*(Y1-A)-D3*(3*Y1+5*Y2)/64*(Y2-B)+arb(0, (L*e/2).upper())
        T = s.Tm; a = S3-T*A; b = S3-T*B; h = (b-a)/2; m = (a+b)/2/(1+h*h).sqrt()
        v = ((PhiG(a)+PhiG(b))/2-PhiG(m))/(PH3*T*T*T*T*T)+pa*(Y1-A)+pb*(Y2-B)
        if s.rel > 0:
            c1 = mag(Y1)*mag(pa)+mag(Y2)*mag(pb); e = arb(0, (s.rel*(c1+10*(mag(v)+c1))).upper()); v = v+arb(0, (s.rel*mag(Y1*pa+Y2*pb-5*(v+e))).upper())
        return v
    def dPhi(s, Y1, Y2):
        Y1 = arb(Y1); Y2 = arb(Y2)
        if s.lim: return (Y1-Y2)*(s.w(Y1).union(s.w(Y2)).union(ONE))
        A = Y1.mid(); B = Y2.mid(); T = s.Tm; v = (PhiG(S3-T*A)-PhiG(S3-T*B))/(PH3*T)+s.w(Y1)*(Y1-A)-s.w(Y2)*(Y2-B)
        if s.rel > 0: q = hull(Y1, Y2); v = v+arb(0, (s.rel*2*mag(q)*mag(Y1-Y2)*mag(s.w(q))).upper())
        return v
    def lch(s, l):
        """(1-e^{-l T^4})/T^4"""
        return l*e1(-l*s.T4)
