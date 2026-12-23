# Curated by Paata Ivanisvili
# Rigorous (interval arithmetic) verification of three elementary inequalities used in the proof of Theorem 4 (constructor_A2.md).
#   (V1) perimeter of the cut parallelogram < 2 pi for half-height mu0 = 0.56;
#   (V2) the lower bound m_k >= -0.4;
#   (V3) the pointwise inequality P(m,z) > 0 except at (0,0).
from mpmath import iv, mpf
import sys, time
iv.prec=60
I=iv.mpf
def J(a,b): return iv.mpf([a,b])
pi=iv.pi; M0=iv.sqrt(pi**2/4-1); mu0=I('0.56')
lo=lambda x: x.a; hi=lambda x: x.b
def hull(a,b): return iv.mpf([min(lo(a),lo(b)),max(hi(a),hi(b))])

# ---------- (V1) ----------
ell=iv.sqrt(M0**2-mu0**2); cs=(ell-1)/mu0            # for c<=cs the vertex (1+c mu0, mu0) lies in the disc M0 B
half0=2+2*mu0*iv.sqrt(1+cs**2)
assert hi(half0)<lo(pi), half0
def asin(x): return iv.atan(x/iv.sqrt(1-x**2)) if hasattr(iv,'atan') else None
def atan(x):   # enclosure of atan on [0,3] by monotonicity and high precision point values
    from mpmath import mp, atan as at
    mp.prec=80; a=at(mpf(lo(x))); b=at(mpf(hi(x))); e=mpf(2)**-50
    return iv.mpf([a-e,b+e])
asin=lambda x: atan(x/iv.sqrt(1-x**2))
def g(c):      # half of the perimeter of {|s|<=mu0, |x-c s|<=1} cap M0 B for c>=cs
    s1=(-c+iv.sqrt(c**2+(1+c**2)*(M0**2-1)))/(1+c**2)
    return iv.sqrt(1+c**2)*s1+M0*(asin(mu0/M0)-asin(s1/M0))+(ell+1-c*mu0)+mu0*iv.sqrt(1+c**2)
def check1():
    a=mpf(lo(cs)); end=mpf('3'); n=0; worst=mpf(0)
    h=mpf('0.0005')
    while a<end:
        b=a+h; v=g(J(a,b)); n+=1
        assert hi(v)<lo(pi),(a,b,v); worst=max(worst,mpf(hi(v))); a=b
    return n,worst
n,w=check1(); w3=1/iv.sqrt(I(10)); strip=2*(iv.sqrt(M0**2-w3**2)+M0*asin(w3/M0)); assert hi(strip)<lo(pi)      # c>=3: strip of half-width <= 1/sqrt(10) cut by the disc
print("(V1) ok: half perimeter <=",max(w,mpf(hi(half0))),"< pi for c<=3 (",n,"intervals ), <=",hi(strip),"for c>=3")

# ---------- the function Phi(z,tau) = 1/2 int_0^z sqrt(2 - tau e^s) ds ----------
def Phi(z,tau):
    """enclosure for z in an interval, by quadrature with monotone bounds on the integrand (decreasing in s and tau)"""
    def at(zp,upper):   # bound for a point zp
        zp=mpf(zp)
        if zp==0: return mpf(0)
        N=24; h=I(zp)/N; S=I(0)
        for i in range(N):
            s0=I(zp)*i/N; s1=I(zp)*(i+1)/N; sm=(s0+s1)/2
            # midpoint rule: for a concave integrand f, h f(mid) >= int; trapezoid <= int
            fm=iv.sqrt(2-tau*iv.exp(sm)); ft=(iv.sqrt(2-tau*iv.exp(s0))+iv.sqrt(2-tau*iv.exp(s1)))/2
            S=S+h*iv.mpf([min(lo(ft),lo(fm)),max(hi(fm),hi(ft))])
        return hi(S/2) if upper else lo(S/2)
    return iv.mpf([at(lo(z),False),at(hi(z),True)])
# f(s)=sqrt(2-tau e^s) is concave: f''=-(tau e^s/2)(2-tau e^s)^{-1/2}-(tau e^s)^2/4 (2-tau e^s)^{-3/2}<0, so trapezoid <= integral <= midpoint (for h>0; reversed signs for h<0 are covered by the hull)

# ---------- (V2) ----------
import numpy as np
def choose(k0,k1):
    # floating point choice of the parameters (s,l); the choice is verified afterwards by intervals
    M=float(mpf(hi(M0))); rho=np.linspace(.56,M,1501); best=(-9,)
    def ph(y,k,n=400):
        t=lambda x: np.sqrt(np.maximum(2-k*np.exp(x),0)); H=lambda t: 2*t-np.sqrt(2)*np.log((np.sqrt(2)+t)/(np.sqrt(2)-t)); return .5*H(t(y))
    d=[ph(np.log(rho),k)-ph(-.4,k) for k in (k0,k1)]
    for s in np.arange(1.3,1.8,.01):
        f=s*rho**2+1/(s*rho)-2; L=max((f[x>1e-9]/x[x>1e-9]).max() for x in d); H=min((f[x<-1e-9]/x[x<-1e-9]).min() for x in d)
        if H-L>best[0]: best=(H-L,s,(H+L)/2)
    return I(round(best[1],2)),I(round(best[2],3))
def check2():
    m0=I('-0.4'); cnt=0; worst=None
    K=[(mpf(1)+mpf(i)*mpf('0.02')) for i in range(31)]+[mpf('1.612')]
    for i in range(len(K)-1):
        k=J(K[i],K[i+1]); kk=float(K[i+1])
        s,l=choose(float(K[i]),kk)
        # rho = e^{-0.4+t}, t in [t0,t1]
        t0=iv.log(mu0)+I('0.4'); t1=iv.log(M0)+I('0.4'); stack=[(mpf(lo(t0)),mpf(hi(t1)))]
        while stack:
            a,b=stack.pop(); t=J(a,b); rho=iv.exp(t-I('0.4')); tau=k*iv.exp(-I('0.4'))
            v=l*Phi(t,tau)-(s*rho**2+1/(s*rho)-2); cnt+=1
            if lo(v)>0: worst=mpf(lo(v)) if worst is None else min(worst,mpf(lo(v))); continue
            assert b-a>mpf('1e-4'),("V2 fails",k,a,b,v); c=(a+b)/2; stack+= [(a,c),(c,b)]
    return cnt,worst
n,w=check2(); print("(V2) ok:",n,"boxes, min lower bound",w)

# ---------- (V3) ----------
A=I('0.93')
def Tau(m): return iv.mpf([1+min(-hi(m),mpf('0.16'))/2,1+min(-lo(m),mpf('0.16'))/2])
def P(m,z):
    q=iv.exp(-m); tau=Tau(m); ph=Phi(z,tau)
    return 6*ph**2+A*m*ph-q*(iv.exp(-z)-1)-tau*(iv.exp(z)-1)+(tau-1)*(q-1)
def Pmv(m,z):
    """mean value form in z around the midpoint, m kept as an interval"""
    zc=I((lo(z)+hi(z))/2); q=iv.exp(-m); tau=Tau(m)
    ph=Phi(z,tau); phz=iv.sqrt(2-tau*iv.exp(z))/2
    dP=12*ph*phz+A*m*phz+q*iv.exp(-z)-tau*iv.exp(z)
    return P(m,zc)+dP*(z-zc)
def hessian_box(m1,z1):
    """strict convexity on [-m1,0] x [-z1,z1] (there tau = 1 - m/2)"""
    m=J(-m1,0); z=J(-z1,z1); tau=1-m/2; q=iv.exp(-m); ez=iv.exp(z)
    r=iv.sqrt(2-tau*ez); ph=z*r/2; pz=r/2; pzz=-tau*ez/(4*r); pt=-z*ez/(4*r); ptt=-z*ez**2/(8*r**3); pzt=-ez/(4*r)
    Pzz=12*pz**2+12*ph*pzz+A*m*pzz-q/ez-tau*ez
    Pmm=3*pt**2+3*ph*ptt-A*pt+A*m*ptt/4-q*(1/ez-1)+q+(tau-1)*q
    Pmz=-6*(pz*pt+ph*pzt)+A*pz-A*m*pzt/2-q/ez+ez/2
    det=Pzz*Pmm-Pmz**2
    return Pzz,Pmm,Pmz,det
H=hessian_box(mpf('0.03'),mpf('0.06')); assert lo(H[0])>0 and lo(H[1])>0 and lo(H[3])>0,H
print("(V3) strictly convex near (0,0): Pzz>=",H[0].a,"Pmm>=",H[1].a,"det>=",H[3].a)
def check3():
    cnt=0; worst=None; T=time.time(); stack=[]
    n=40
    for i in range(n):
        a=-mpf('0.4')*(i+1)/n; b=-mpf('0.4')*i/n; m=J(a,b)
        z0=mpf(lo(iv.log(mu0)))-b; z1=mpf(hi(iv.log(M0)))-a; stack.append((a,b,z0,z1))
    while stack:
        a,b,c,d=stack.pop()
        # discard the part outside z in [log mu0 - m, log M0 - m]
        if c>mpf(hi(iv.log(M0)))-a or d<mpf(lo(iv.log(mu0)))-b: continue
        if a>=-mpf('0.03') and c>=-mpf('0.06') and d<=mpf('0.06'): continue
        m=J(a,b); z=J(c,d); cnt+=1
        try: v=Pmv(m,z)
        except Exception: v=iv.mpf([-1,1])
        if lo(v)>0: worst=mpf(lo(v)) if worst is None else min(worst,mpf(lo(v))); continue
        assert max(b-a,d-c)>mpf('1e-6'),("V3 fails",a,b,c,d,v)
        if (b-a)*2>(d-c): e=(a+b)/2; stack+=[(a,e,c,d),(e,b,c,d)]
        else: e=(c+d)/2; stack+=[(a,b,c,e),(a,b,e,d)]
        if cnt%2000==0: print("   ...",cnt,len(stack),round(time.time()-T),"s",flush=True)
    return cnt,worst
n,w=check3(); print("(V3) ok:",n,"boxes, min lower bound",w)
print("max of T(m) exp(-m) =",hi(I('1.08')*iv.exp(I('0.4'))),"<= 1.612;  1.612*M0 =",hi(I('1.612')*M0),"< 2")
