# Curated by Paata Ivanisvili
# General family: nu_1 = union of F coordinate p-planes, J^p in one block, N(0,eps^2) in the other coordinates; s=pm, d=pFm. J={a<=|x|<=b}, f(a)=f(b).
# Smallest m with (i) maximum of the density at the centre (candidates z=(w,..,w)), (ii) I<0; for Gaussian density ("G") and A_delta.
import numpy as np, sys
from scipy.special import erf
from scipy.optimize import brentq
sq=np.sqrt; gx,gw=np.polynomial.legendre.leggauss(12); f=lambda u:u*np.exp(-u*u/2)
P=lambda lo,hi,m,t:.5*(erf((hi-m)/sq(2*t))-erf((lo-m)/sq(2*t)))
class F1:
    def __init__(o,p,F,a,eps):
        o.p,o.F,o.a,o.e2=p,F,a,eps**2; o.b=brentq(lambda u:f(u)-f(a),1,14); ed=a+(o.b-a)*(1-np.cos(np.pi*np.linspace(0,1,21)))/2
        o.X=np.concatenate([(ed[i+1]-ed[i])/2*gx+(ed[i+1]+ed[i])/2 for i in range(20)]); o.W=np.concatenate([(ed[i+1]-ed[i])/2*gw for i in range(20)])
    def lG(o,z,t): return np.log(np.maximum(P(o.a,o.b,z,t)+P(-o.b,-o.a,z,t),1e-300))
    def lE(o,z,t): return .5*np.log(t/(t+o.e2))-z*z/2/(t+o.e2)
    def lT(o,u,v,q,t):        # log Theta_1 at w: block 1 has q coordinates u and p-q coordinates 0; other blocks: all coordinates v
        A=q*o.lG(u,t)+(o.p-q)*o.lG(0*u,t)+(o.F-1)*o.p*o.lE(v,t); B=np.log(max(o.F-1,1e-300))+o.p*o.lG(v,t)+(o.F-2)*o.p*o.lE(v,t)+q*o.lE(u,t)+(o.p-q)*o.lE(0*u,t); return np.logaddexp(A,B)
    def ZN(o,t,tau):          # log Z and N/Z for one factor (scale invariant)
        w=2*o.W*np.exp(-o.X**2/2/t)/sq(2*np.pi*t); T=tau[:,None]; ph=lambda u:np.exp(-u*u/2/T)/sq(2*np.pi*T); X=o.X[None]
        A=(P(o.a,o.b,X,T)+P(-o.b,-o.a,X,T)) @ w; A1=(T*(ph(o.b-X)-ph(o.a-X)+ph(o.a+X)-ph(o.b+X))) @ (w*o.X)
        e=o.e2; TT=T+e; g=lambda lo,hi:P(lo,hi,0,tau+0)       # x in J, y ~ N(0,eps^2): int over y of p_tau(x-y)
        k=np.exp(-X*X/2/TT)/sq(TT)*sq(T); C=k @ w; C1=(k*(X*X)*(T/TT)) @ w                          # normalized with factor sqrt(tau)
        s1=1/(1/t+1/e) if e>0 else 0.; amp=sq(t)*0+sq(s1/e)/1. if e>0 else 1.                     # x ~ N(0,eps^2) weighted by exp(-x^2/2t): variance s1
        D=amp*(P(o.a,o.b,0,tau+s1)+P(-o.b,-o.a,0,tau+s1))*1.; phs=lambda u:np.exp(-u*u/2/(tau+s1))/sq(2*np.pi*(tau+s1)); 
        # E x(x-y) 1{y in J}: x|y ~ N(y s1/(tau+s1), s1 tau/(s1+tau)); x(x-y)=x^2-xy
        th=s1/(tau+s1); vv=s1*tau/(s1+tau); M2=lambda lo,hi:(tau+s1)*(P(lo,hi,0,tau+s1)-(hi*phs(hi)-lo*phs(lo))); m2=M2(o.a,o.b)+M2(-o.b,-o.a); D1=amp*(vv*(P(o.a,o.b,0,tau+s1)+P(-o.b,-o.a,0,tau+s1))+(th*th-th)*m2)
        H=amp*sq(tau/(tau+s1+e)); h=(s1*(tau+e)/(tau+s1+e))-0*tau; H1=H*(s1*tau/(tau+s1+e))      # both N(0,eps^2): E x(x-y)=s1 tau/(tau+s1+e)
        p,F=o.p,o.F; L=lambda x:np.log(np.maximum(x,1e-300))
        same=np.log(F)+p*L(A)+(F-1)*p*L(H); r1=p*A1/A+(F-1)*p*(s1*tau/(tau+s1+e)); dif=np.log(max(F*(F-1),1e-300))+p*L(C)+p*L(D)+(F-2)*p*L(H); r2=p*C1/np.maximum(C,1e-300)+p*D1/np.maximum(D,1e-300)+(F-2)*p*(s1*tau/(tau+s1+e))
        lz=np.logaddexp(same,dif); return lz,(np.exp(same-lz)*r1+np.exp(dif-lz)*r2)
ltau=np.linspace(-20,11,373); tau=np.exp(ltau); hh=ltau[1]-ltau[0]; lt=np.linspace(-14,3.5,421); ts=np.exp(lt); dl=lt[1]-lt[0]
def cands(o):
    r=np.linspace(0,o.b+.5,21); c=[(0.,0.,o.p)]+[(u,0.,q) for u in r[1:] for q in sorted({1,o.p})]+[(u,v,o.p) for u in r[1:11] for v in r[1:11]]
    return np.array([o.lT(np.float64(u),np.float64(v),q,ts) for u,v,q in c])
def tables(o,delta):
    Tc=cands(o); q1=np.arange(np.argmin(abs(lt+2.4)),np.argmin(abs(lt-1.6))+1); return Tc,o.ZN(1.,tau),q1,[o.ZN(ts[q],tau) for q in q1] if delta else None
def gauss(tab,m):
    Tc,(lz,n),_,_=tab; j=np.argmin(abs(lt)); g=n*np.exp(m*lz)*tau**(-.5)*hh; return Tc[0,j-1:j+2].max()>=Tc.max()-1e-7,g.sum()/np.abs(g).sum()
def sing(tab,m,de):
    Tc,_,q1,zn=tab; V=np.exp(np.clip(m*Tc,-700,600)); w=de*np.exp(de*lt)*dl; A=(np.cumsum(V*w,1)-V*w/2)*np.exp(-de*lt); j=A[0].argmax()
    if A[0,j]<A.max()*(1-1e-9) or j>q1[-1] or j<q1[0]+20: return False,0
    num=den=0
    for q,(lz,n) in zip(q1,zn):
        if q>j: break
        g=n*np.exp(m*lz)*tau**(-.5)*hh/sq(ts[q]); c=np.exp(de*(lt[q]-lt[j])); num+=c*g.sum(); den+=c*np.abs(g).sum()
    return True,num/den
if __name__=="__main__":
    p,F=int(sys.argv[1]),int(sys.argv[2]); best={k:None for k in ("G",.8,.9,.97)}
    for eps in (0.,.03,.1,.2):
        for a in (.1,.2,.25,.3,.35,.4,.5,.6,.7,.8):
            o=F1(p,F,a,eps); tab=tables(o,True)
            for k in best:
                for m in range(max(1,6//p),241//p):
                    if best[k] and m*p>=best[k][0]: break
                    ok,ra=gauss(tab,m) if k=="G" else sing(tab,m,k)
                    if ok and ra<0: best[k]=(m*p,m*p*F,a,eps,round(float(ra),4)); break
    print("p",p,"F",F,"smallest s<=240 with maximum at the centre and I<0: (s,d,a,eps,ratio):",best,flush=True)
