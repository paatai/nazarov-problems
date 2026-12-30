# Curated by Paata Ivanisvili
"""Certificates for the functional Phi(K)=int_K (y-k) dA - mu L(K) (N121, centroid/circumcentre/mean width, d=2).
Setting: K convex, K in the unit disc, K above the line through P1=(c,s), P2=(-c,-s), s=sin(delta), c=cos(delta); h = highest level of K.
Side functions x_R on [s,h], x_L on [-s,h]; start height y0 = s or -s.
One side (parameters k, mu, own constant Ei, top constant Et, level ha), q nondecreasing, 0 <= |q| <= mu:
  segment zone  [y0,yT], yT=(3k-y0)/2, q=qT=(k-y0)^2/8-Ei   (only if y0<k; otherwise yT=y0)
  free zone 1   [yT,eta_i], q(y)=(y-k)^2/2-Ei, eta_i = larger root of q(y)=mu*y
  circle zone   [eta_i,eta_t], q(y)=mu*y,  eta_t = larger root of (y-k)^2/2-Et=mu*y
  free zone 2   [eta_t,ha], q(y)=(y-k)^2/2-Et <= mu
  Ei=None: free zone with the constant Et from yT to ha.   circ: circle zone from the start (y0>=k+mu).
bound = (2/3)s^2 c - 2mu - LB_R - LB_L >= Phi(K) for all K with ha <= h <= hb, (hb-k)^2/2-Et=mu.
For ha=1 (Et=(1-k)^2/2-mu, eta_t=1): valid for all K with h>=max(eta_R,eta_L) and J(h)>=0.
The same code runs in floats (choice of parameters) and in ball arithmetic (verification)."""
import math
from flint import arb, ctx
ctx.prec = 64
NQ = 20

class Fl:
    sqrt=staticmethod(lambda x: math.sqrt(x) if x>0 else 0.0); sin=staticmethod(math.sin); cos=staticmethod(math.cos); acos=staticmethod(lambda x: math.acos(min(1.0,x))); num=staticmethod(float)
class Ba:
    sqrt=staticmethod(lambda x: x.sqrt()); sin=staticmethod(lambda x: x.sin()); cos=staticmethod(lambda x: x.cos()); acos=staticmethod(lambda x: x.acos()); num=staticmethod(arb)

def Jt(M,k,mu,y):
    """int_y^1 (t-k-2mu) sqrt(1-t^2) dt"""
    r=M.sqrt(1-y*y); th=M.acos(y)
    return r*r*r/3-(k/2+mu)*(th-r*y)

def eta_of(M,k,mu,E):
    return k+mu+M.sqrt((k+mu)*(k+mu)-k*k+2*E)

def trap(M,k,mu,E,a,b,n):
    """trapezoidal lower bound of int_a^b sqrt(mu^2-q^2), q=(y-k)^2/2-E (concave integrand)"""
    d=(b-a)/n; S=M.num(0)
    for i in range(n+1):
        y=a+d*i; q=(y-k)*(y-k)/2-E; f=M.sqrt(mu*mu-q*q); S=S+(f/2 if i in (0,n) else f)
    return S*d

def side(M,k,mu,y0,c,Ei,Et,ha,circ=False):
    """lower bound LB of one side; ha=None: ha=1, circle zone up to 1"""
    v=M.num(0)
    etat=M.num(1) if ha is None else eta_of(M,k,mu,Et)
    if circ:
        v=mu*y0*c-(Jt(M,k,mu,y0)-(0 if ha is None else Jt(M,k,mu,etat)))
    else:
        E1=Et if Ei is None else Ei
        if M is Fl: below=y0<k
        else:
            below=bool(y0<k)
            if not below and not bool(y0>=k): raise ArithmeticError("y0 vs k")
        if below:
            yT=(3*k-y0)/2; qT=(k-y0)*(k-y0)/8-E1
            v=v+(k-y0)*(k-y0)*3/8*c+M.sqrt(mu*mu-qT*qT)*(k-y0)*3/2
        else: yT=y0; qT=(y0-k)*(y0-k)/2-E1
        v=v+qT*c
        if Ei is None: return v+trap(M,k,mu,Et,yT,ha,NQ)
        etai=eta_of(M,k,mu,Ei)
        v=v+trap(M,k,mu,Ei,yT,etai,NQ)-(Jt(M,k,mu,etai)-(0 if ha is None else Jt(M,k,mu,etat)))
    if ha is not None: v=v+trap(M,k,mu,Et,etat,ha,6)
    return v

def Eopt(k,mu,y0,c):
    """float: maximiser of the side bound with ha=1 over Ei; None: circle zone from the start; False: impossible"""
    if y0>=k+mu: return None
    lo=(k*k-(k+mu)**2)/2; hi=(1-k)**2/2-mu
    if y0<k: Y2=(k-y0)**2/8; yT=(3*k-y0)/2
    else: Y2=(y0-k)**2/2; yT=y0
    lo=max(lo,Y2-mu*0.999999); hi=min(hi,Y2+mu*0.999999)
    if yT>k+mu: lo=max(lo,(yT-k)**2/2-mu*yT)
    if lo>=hi: return False
    f=lambda E: side(Fl,k,mu,y0,c,E,None,None)
    g=(math.sqrt(5)-1)/2; a,b=lo,hi; x1=b-g*(b-a);x2=a+g*(b-a);f1=f(x1);f2=f(x2)
    for _ in range(40):
        if f1<f2: a=x1;x1=x2;f1=f2;x2=a+g*(b-a);f2=f(x2)
        else: b=x2;x2=x1;f2=f1;x1=b-g*(b-a);f1=f(x1)
    return (a+b)/2

FR=(1e-7,0.3,0.6,0.8)
def plan(k,mu,delta,hmin):
    """float: choose ER, EL and the marching steps (ha,Et,useR,useL,hb).  returns (value,data) or None"""
    s,c=math.sin(delta),math.cos(delta)
    if k+mu>=0.99 or hmin<k+mu+1e-3 or hmin>=1: return None
    ER=Eopt(k,mu,s,c); EL=Eopt(k,mu,-s,c)
    if ER is False or EL is False: return None
    circ=ER is None
    B=2*s*s*c/3-2*mu
    eR=s if circ else eta_of(Fl,k,mu,ER); eL=eta_of(Fl,k,mu,EL)
    top=B-side(Fl,k,mu,s,c,ER,None,None,circ)-side(Fl,k,mu,-s,c,EL,None,None)
    worst=top; hs=max(eR,eL)+1e-9
    if max(hs,hmin)>=1 or Jt(Fl,k,mu,max(hs,hmin))<=1e-9: return None
    ha=hmin; steps=[]
    while ha<hs:
        best=None
        for f in FR:
            qh=mu*(ha+f*(1-ha))
            Et=(ha-k)**2/2-qh; hb=k+math.sqrt((ha-k)**2+2*(mu-qh))-1e-12
            if hb<ha+1e-5: continue
            disc=(k+mu)**2-k*k+2*Et
            et=eta_of(Fl,k,mu,Et) if disc>1e-9 else -1.0
            if circ and et<s+1e-13: continue
            if circ: r=side(Fl,k,mu,s,c,None,Et,ha,True); uR=0
            else:
                uR=1 if eR<et-1e-9 else 0
                y1=(3*k-s)/2 if s<k else s; q1=((k-s)**2/8 if s<k else (s-k)**2/2)-Et
                if not uR and (abs(q1)>=mu or y1>ha+1e-13): continue
                r=side(Fl,k,mu,s,c,ER if uR else None,Et,ha)
            uL=1 if eL<et-1e-9 else 0
            q1=(k+s)**2/8-Et
            if not uL and (abs(q1)>=mu or (3*k+s)/2>ha+1e-13): continue
            l=side(Fl,k,mu,-s,c,EL if uL else None,Et,ha)
            b=B-r-l
            if best is None or b<best[0]-(1e-6 if f>1e-6 else 0): best=(b,Et,uR,uL,hb)
        if best is None: return None
        worst=max(worst,best[0]); steps.append((ha,)+best[1:]); ha=best[4]
        if len(steps)>400: return None
    return worst,(ER,EL,steps,max(hs,hmin))

def verify(k,mu,delta,hmin,data):
    """ball arithmetic: rigorous upper bound for sup{Phi(K): h>=hmin}; k,mu,delta,hmin floats (exact dyadic numbers)"""
    ER,EL,steps,hs=data; A=arb; K,Mu,D=A(k),A(mu),A(delta); s,c=D.sin(),D.cos(); circ=ER is None
    def req(x,msg):
        if not bool(x): raise ArithmeticError(msg)
    req(K+Mu<1,"k+mu<1"); 
    if circ: req(s>=K+Mu,"circle start")
    def chk(y0,E,ub):   # |qT|<=mu, yT<=ub, yT>=k
        if bool(y0<K): yT=(3*K-y0)/2; qT=(K-y0)*(K-y0)/8-E
        else:
            req(y0>=K,"y0"); yT=y0; qT=(y0-K)*(y0-K)/2-E
        req(qT<=Mu,"qT"); req(qT>=-Mu,"qT-"); req(yT<=ub,"yT")
        req(qT+(yT-K)*(yT-K)>=0,"concavity")      # => sqrt(mu^2-q^2) is concave from yT on
    B=s*s*c*2/3-2*Mu
    etaL=eta_of(Ba,K,Mu,A(EL)); chk(-s,A(EL),etaL); req(etaL<=A(hs),"etaL")
    if not circ:
        etaR=eta_of(Ba,K,Mu,A(ER)); chk(s,A(ER),etaR); req(etaR<=A(hs),"etaR")
    else: req(s<=A(hs),"s<=hs")
    req(A(hs)<1,"hs"); req(Jt(Ba,K,Mu,A(hs))>0,"J")
    worst=B-side(Ba,K,Mu,s,c,None if circ else A(ER),None,None,circ)-side(Ba,K,Mu,-s,c,A(EL),None,None)
    cur=hmin
    for (ha,Et,uR,uL,hb) in steps:
        req(ha<=cur and ha<=hb,"cover"); H,E=A(ha),A(Et)
        req((A(hb)-K)*(A(hb)-K)/2-E<=Mu,"hb")
        if circ or uR or uL: et=eta_of(Ba,K,Mu,E); req(et<=H,"etat")
        if circ: req(et>=s,"etat>=s"); r=side(Ba,K,Mu,s,c,None,E,H,True)
        elif uR: req(etaR<=et,"eR"); r=side(Ba,K,Mu,s,c,A(ER),E,H)
        else: chk(s,E,H+A(2)**-40); r=side(Ba,K,Mu,s,c,None,E,H)
        if uL: req(etaL<=et,"eL"); l=side(Ba,K,Mu,-s,c,A(EL),E,H)
        else: chk(-s,E,H+A(2)**-40); l=side(Ba,K,Mu,-s,c,None,E,H)
        worst=worst.max(B-r-l); cur=hb
    req(cur>=hs or hmin>=hs,"cover end")
    req(worst.is_finite(),"finite")
    return worst
