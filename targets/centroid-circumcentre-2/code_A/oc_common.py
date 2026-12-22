# Curated by Paata Ivanisvili
"""Closed forms for the one-contact inequality (constructor_A_part2.md), generic in the number type (arb or arb_series of python-flint).
Notation: half plane (sig,rho), Y(u)=sig sin u+tau cos u=rho cos(u-u0), rho^2=sig^2+tau^2, sin u0=sig/rho, cos th=eta/rho."""
from flint import arb, arb_series, ctx
ctx.prec = 80
def S(x, n=None):
    return x
def acos_(x): return x.acos()
def asin_(x): return x.asin()
class Dim:
    def __init__(s, d):
        s.d=d; s.m=d-2; s.dd=d*(d-1)
        # theta_0: unique zero of e(t)=C_{m+1}(t)-cos t C_m(t)-cos(t)^d/(d(d-1)) ; e is increasing on (0,pi/2)
        lo,hi=arb('0.01'),arb('1.4')
        assert s._e(lo)<0 and s._e(hi)>0
        for _ in range(75):
            mid=((lo+hi)/2).mid(); v=s._e(mid)
            if v<0: lo=mid
            elif v>0: hi=mid
            else: break
        assert s._e(lo)<0 and s._e(hi)>0
        s.th0=lo.union(hi); s.eta=s.th0.cos(); s.kap=s.th0.sin(); s.c=s.d*s.eta/(s.d+1); s.g=((s.d-1)*s.kap+1)/s.eta; s.delta=s.d*(1-s.eta); s.N=s.eta**s.d/s.dd
    def _e(s,t): return s.C(s.m+1,t)-t.cos()*s.C(s.m,t)-t.cos()**s.d/s.dd
    def C(s,k,u):
        if k==0: return u
        if k==1: return u.sin()
        return (u.cos()**(k-1)*u.sin()+(k-1)*s.C(k-2,u))/k
    def P(s,sig,tau,u): return -sig*u.cos()**(s.m+1)/(s.m+1)+tau*s.C(s.m+1,u)-s.eta*s.C(s.m,u)       # antiderivative of (Y-eta) cos^m
    def L(s,sig,tau,u): return -sig*u.cos().log()+tau*u-s.eta*((1+u.sin())/u.cos()).log()            # antiderivative of (Y-eta)/cos
    def W(s,sig,Y,u): return 1+(u.sin()-sig*Y)/(1-Y*Y).sqrt()
    def Kpart(s,he):                                                                                  # sup_{0<y<eta} y(eta-y)/(he/(d-1)-y/d)
        a=he/(s.d-1); return s.d**2*(a.sqrt()-(a-s.eta/s.d).sqrt())**2
def iv(a,b): return arb(a).union(arb(b))
