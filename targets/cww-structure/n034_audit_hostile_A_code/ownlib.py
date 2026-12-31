# Curated by Paata Ivanisvili
"""Audit library (independent of zonelib.py).  Points: x = sqrt3 - T*theta.  Scaled functions
 Rh = R/T^4, Ph = P/T^4, psih = psi/(phi(sqrt3) T^5), TM = (sqrt3-M)/T, dF(t1,t2) = (Phi(x1)-Phi(x2))/(phi(sqrt3)T).
Tight mode (T known to >20 digits): value at the midpoint of the box straight from the definitions (log, erfc) with 400 bits,
plus first derivatives on the whole box from (1.1),(1.2) (mean value theorem).
Limit mode (T in [0,t0], t0 <= 1e-5): polynomial limit at T=0 plus a remainder that is bounded by ball arithmetic from the
integral representations R(a,b) = -int_a^b R_a(p,b)dp, P(a,b) = int_a^b P_b(a,q)dq, psi(a,b) = 1/2 int_a^b phi(y)(e^{R(a,y)}-1)dy."""
from flint import arb, ctx
ctx.prec=400
S3=arb(3).sqrt(); RT2=arb(2).sqrt(); SP2=(arb.pi()/2).sqrt(); PH3=(-arb(3)/2).exp()
def hull(x,y): return arb(x).union(arb(y))
def sup(x): return arb(x.upper())
def inf(x): return arb(x.lower())
def amag(x): return arb(abs(x).upper())
def pm(x): return arb(0,amag(x).upper())
def sq(x):
    """tight square: [min x^2, max x^2]"""
    u=amag(x)
    if x.contains(0): return hull(0,u*u)
    v=min(abs(x.lower()),abs(x.upper())); return hull(v*v,u*u)
def cells(a,b,n):
    a=arb(a); b=arb(b); 
    for j in range(n): yield hull(a+(b-a)*j/n,a+(b-a)*(j+1)/n)
def fin(x):
    assert x.is_finite(),'non-finite ball'; return x
def bmax(*xs):
    l=max((x.lower() for x in xs)); u=max((x.upper() for x in xs)); return hull(l,u)
def expm1r(x):
    """ball containing (e^x-1)/x for the ball x, |x|<=1/2"""
    y=amag(x); assert y<arb('0.5'); return 1+x/2+x*x/6+arb(0,(y*y*y/20).upper())
class Fn:
    def __init__(s,T,limit=False):
        s.T=T; s.lim=limit
        if limit: s.t=hull(0,T.upper()); s.T=s.t
        else:
            s.Tm=T.mid(); s.rel=arb((arb(T.rad())/arb(T.lower())).upper()) if T.rad()>0 else arb(0)
            assert s.rel<arb('1e-3')
    # --- derivatives with respect to a,b (points), scaled by T^3; and M_a, M_b
    def D(s,ta,tb):
        T=s.T; k=(ta-tb)/2; th=(ta+tb)/2; h=T*k; mu=S3-T*th; d=1+h*h; a=S3-T*ta; b=S3-T*tb
        V=1-a*h; U=1+b*h; sd=d.sqrt(); k2=sq(k)
        c=mu*(th*(S3+mu)+3*T*k2)
        Ra=-k2*c/(2*d*d*V); Pb=-k2*c/(2*d*d*U)
        Rb=k2*(a*(S3+a)*ta-5*(a*a-1)*k-4*a*T*k2-(2*a*a-4)*T*T*k2*k-4*a*T*T*T*k2*k2)/(2*d*d*V)
        Pa=k2*(b*(S3+b)*tb+5*(b*b-1)*k-4*b*T*k2+(2*b*b-4)*T*T*k2*k-4*b*T*T*T*k2*k2)/(2*d*d*U)
        return Ra,Rb,Pa,Pb,U/(2*d*sd),V/(2*d*sd)
    def w(s,t): return (s.T*t*(S3-s.T*t/2)).exp()
    def RPg(s,ta,tb):
        ta=arb(ta); tb=arb(tb); A=ta.mid(); B=tb.mid(); da=ta-A; db=tb-B; T=s.T
        Ra,Rb,Pa,Pb,_,_=s.D(ta,tb)
        if not s.lim:
            T=s.Tm; a=S3-T*A; b=S3-T*B; h=(b-a)/2; d=1+h*h; m2=((a+b)/2)*((a+b)/2)/d
            if not (1-a*h>0) : return (arb('nan'),)*3
            ld=3*d.log()/2; T4=T*T*T*T
            R0=((1-a*h).log()-ld+(b*b-m2)/2)/T4; P0=((1+b*h).log()-ld+(a*a-m2)/2)/T4
            if s.rel>0:                     # d/dT of Rh at fixed theta: (1/T)(-ta Ra - tb Rb - 4 Rh); Q=sup|Rh| over the T-ball satisfies Q <= |Rh(Tm)| + rel(c1+4Q)
                def er(X0,xa,xb):
                    # first pass: crude bound e1 of |X(T)-X(Tm)|; second pass: homogeneity defect E = -ta Xa - tb Xb - 4X (small for small T)
                    c1=amag(ta)*amag(xa)+amag(tb)*amag(xb); X=X0-xa*da-xb*db; Q=2*(amag(X)+c1); e1=arb(0,(s.rel*(c1+4*Q)).upper())
                    return arb(0,(s.rel*amag(-ta*xa-tb*xb-4*(X+e1))).upper())
                eR=er(R0,Ra,Rb); eP=er(P0,Pa,Pb)
            else: eR=eP=arb(0)
            return R0-Ra*da-Rb*db+eR, P0-Pa*da-Pb*db+eP, R0-P0-(Ra-Pa)*da-(Rb-Pb)*db+eR+eP
        DD=A-B; D3=DD*DD*DD
        R0=D3*(3*A+5*B)/32; P0=-D3*(5*A+3*B)/32
        k=(ta-tb)/2; th=(ta+tb)/2; k2=sq(k)     # derivatives of the limit polynomials on the box
        ra=-3*k2*th; rb=k2*(3*ta-5*k); pa=k2*(3*tb+5*k); pb=-3*k2*th
        eR,eP=s.rem(ta,tb)
        return R0-ra*da-rb*db+eR, P0-pa*da-pb*db+eP, R0-P0-(ra-pa)*da-(rb-pb)*db+eR+eP
    def rem(s,ta,tb):
        """|Rh(T)-Rh(0)|, |Ph(T)-Ph(0)| for T in [0,t] : integrand of R: k^2 [mu(th(sqrt3+mu)+3Tk^2)/(2 d^2 V)], limit 3 k^2 th"""
        T=s.t; q=hull(ta,tb).union(hull(tb,ta)); L=amag(ta-tb); res=[]
        k=hull(0,L/2).union(-hull(0,L/2)); th=q; h=T*k; mu=S3-T*th; d=1+h*h
        for W in (d-mu*h,d+mu*h):
            z=sq(k)*((mu*(S3+mu)/(2*d*d*W)-3)*th+3*T*sq(k)*mu/(2*d*d*W)); res.append(arb(0,(L*amag(z)).upper()))
        return res
    def TM(s,ta,tb):
        ta=arb(ta); tb=arb(tb); T=s.T
        if not s.lim:
            A=ta.mid(); B=tb.mid(); T=s.Tm; a=S3-T*A; b=S3-T*B; h=(b-a)/2; v=(S3-(a+b)/2/(1+h*h).sqrt())/T
            _,_,_,_,Ma,Mb=s.D(ta,tb)
            v=v+Ma*(ta-A)+Mb*(tb-B)
            if s.rel>0:
                e1=arb(0,(s.rel*2*(amag(ta)*amag(Ma)+amag(tb)*amag(Mb)+amag(v))).upper()); v=v+arb(0,(s.rel*amag(ta*Ma+tb*Mb-(v+e1))).upper())
            return v
        k=(ta-tb)/2; th=(ta+tb)/2; h=T*k; sd=(1+h*h).sqrt(); return th+T*(S3-T*th)*sq(k)/(sd*(1+sd))
    def psi(s,ta,tb):
        ta=arb(ta); tb=arb(tb); T=s.T; A=ta.mid(); B=tb.mid()
        R,P,_=s.RPg(ta,tb); T4=T*T*T*T
        pa=-s.w(ta)*P*expm1r(P*T4)/2; pb=-s.w(tb)*R*expm1r(R*T4)/2      # d psih/d theta_a, d theta_b
        if not s.lim:
            T=s.Tm; a=S3-T*A; b=S3-T*B; h=(b-a)/2; m=(a+b)/2/(1+h*h).sqrt()
            v=SP2*(((a/RT2).erfc()+(b/RT2).erfc())/2-(m/RT2).erfc())/(PH3*T*T*T*T*T)
            v=v+pa*(ta-A)+pb*(tb-B)
            if s.rel>0:
                c1=amag(ta)*amag(pa)+amag(tb)*amag(pb); e1=arb(0,(s.rel*(c1+10*(amag(v)+c1))).upper()); v=v+arb(0,(s.rel*amag(ta*pa+tb*pb-5*(v+e1))).upper())
            return v
        v=(A+B)*sq(sq(A-B))/64
        k=(ta-tb)/2; D3=(ta-tb)*sq(ta-tb)
        pa0=D3*(5*ta+3*tb)/64; pb0=-D3*(3*ta+5*tb)/64
        # remainder: 1/2 int |w (e^{T^4 R}-1)/T^4 - R0| <= L/2 (|w-1||R|(1+..)+|R|^2T^4+|R-R0|) sup over y between
        y=hull(ta,tb); L=amag(ta-tb); eR,_=s.rem(ta,tb); Rm=L*L*L*8*amag(y)/32+amag(eR)
        e=amag(s.w(y)-1)*Rm*(1+Rm*T4)+Rm*Rm*T4+amag(eR)
        return v+pa0*(ta-A)+pb0*(tb-B)+arb(0,(L*e/2).upper())
    def dF(s,t1,t2):
        t1=arb(t1); t2=arb(t2); T=s.T
        if s.lim: return (t1-t2)*(s.w(t1).union(s.w(t2)).union(arb(1)))
        A=t1.mid(); B=t2.mid(); T=s.Tm
        v=SP2*(((S3-T*A)/RT2).erfc()-((S3-T*B)/RT2).erfc())/(PH3*T)
        q=hull(t1,t2); e=arb(0,(s.rel*2*amag(q)*amag(t1-t2)*amag(s.w(q))).upper()) if s.rel>0 else arb(0)   # d/dT int w dtheta, |T d_T w| <= sqrt3 T |theta| w
        return v+s.w(t1)*(t1-A)-s.w(t2)*(t2-B)+e
    def lh(s,l):
        """(1-e^{-l T^4})/T^4"""
        return l*expm1r(-l*(s.T*s.T*s.T*s.T))
