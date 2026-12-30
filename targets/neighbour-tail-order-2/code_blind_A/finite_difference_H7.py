# Curated by Paata Ivanisvili
# Test of (H7) against finite differences of the true flow: trajectories of X_theta for f+theta g from a fixed
# point, normal offset on the line through gamma(R) orthogonal to X, sum of the second derivatives for g and i g.
import numpy as np
from scipy.integrate import solve_ivp
from math import lgamma
rng=np.random.default_rng(5)
N=60
sc=np.array([np.exp(-0.5*lgamma(k+1)) for k in range(N+1)])
def pv(c,z):
    return np.polyval(c[::-1],z)
def d(c): return c[1:]*np.arange(1,len(c))
def field(cf,cg,th):
    df,dg=d(cf),d(cg)
    def X(z): return z-np.conj((pv(df,z)+th*pv(dg,z))/(pv(cf,z)+th*pv(cg,z)))
    return X
def run(X,z0,R,ev=None):
    fun=lambda r,y:(lambda w:[w.real,w.imag])(X(y[0]+1j*y[1]))
    return solve_ivp(fun,[0,R],[z0.real,z0.imag],method='DOP853',rtol=3e-14,atol=1e-15,events=ev,dense_output=True)
def test(R,zet):
    while True:
        cf=(rng.normal(size=N+1)+1j*rng.normal(size=N+1))/np.sqrt(2)*sc
        z0=complex(*rng.uniform(-1,1,2)); X=field(cf,0*cf,0)
        try: s=run(X,z0,R)
        except Exception: continue
        if s.status==0 and s.t[-1]==R:
            zz=s.sol(np.linspace(0,R,400)); z=zz[0]+1j*zz[1]
            if np.min(np.abs(pv(cf,z))*np.exp(-abs(z)**2/2))>0.2 and np.max(abs(z))<3: break
    df=d(cf); ddf=d(df)
    F=lambda w:(pv(ddf,w)*pv(cf,w)-pv(df,w)**2)/pv(cf,w)**2
    # h = a1 z + a2 (primitive of exp(zet z)) with V(R)=0
    xg,wg=np.polynomial.legendre.leggauss(3000); r=(xg+1)*R/2; wq=wg*R/2
    zz=s.sol(r); z=zz[0]+1j*zz[1]; Xg=X(z); x=abs(Xg)
    I1=np.sum(wq*np.exp(-2*r)*Xg); I2=np.sum(wq*np.exp(-2*r)*np.exp(zet*z)*Xg)
    a2=1.0; a1=-a2*I2/I1
    hp=lambda w:a1+a2*np.exp(zet*w); h=lambda w:a1*w+a2*np.exp(zet*w)/zet
    # V by dense integration
    fV=lambda rr,y:(lambda v:[v.real,v.imag])(np.exp(-2*rr)*hp(complex(*s.sol(rr)))*X(complex(*s.sol(rr))))
    sv=solve_ivp(fV,[0,R],[0,0],method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True)
    V=sv.sol(r)[0]+1j*sv.sol(r)[1]; Vp=np.exp(-2*r)*hp(z)*Xg
    c=np.conj(F(z)*Xg)/Xg; w=np.exp(2*r)/x**2
    q=4*np.sum(wq*w*(c.imag*abs(V)**2-(Vp*np.conj(V)).imag))
    # finite differences; the perturbation is f(1+th h), h entire, so X_th = X - conj(th h'/(1+th h))
    zR=complex(*s.sol(R)); XR=X(zR); nrm=1j*XR
    def off(th):
        Xt=lambda w0:X(w0)-np.conj(th*hp(w0)/(1+th*h(w0)))
        ev=lambda rr,y:((y[0]+1j*y[1]-zR)*np.conj(XR)).real
        ev.terminal=True; ev.direction=1
        t=run(Xt,z0,R+1.0,ev); p=complex(*t.y_events[0][-1])
        return ((p-zR)/nrm).real*np.exp(-2*R)*abs(XR)**2
    def second(ph,e):
        o0=off(0*ph)
        D=lambda e:(off(e*ph)+off(-e*ph)-2*o0)/e**2
        return (4*D(e/2)-D(e))/3
    size=max(1,np.max(abs(hp(z)))); e=2e-3/size
    fd=second(1,e)+second(1j,e)
    return q,fd
for R,zet in [(1.0,2.0),(1.2,3*np.exp(1j)),(1.5,4*np.exp(2j)),(1.5,-3.0),(2.0,3j),(2.0,5*np.exp(4j))]:
    q,fd=test(R,zet); print(f"R={R} zeta={zet:.3f}  (H7)={q:.8e}  finite differences={fd:.8e}  ratio={fd/q:.6f}")
