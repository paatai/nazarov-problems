# Curated by Paata Ivanisvili
# (a) ||e^{uN}K||_{L^r(gamma)} <= (int |K|^r w_tau)^{1/r}, e^{2u} = 1+(r/2)(e^{2 tau}-1), K polynomial, n = 1
# (b) log(||f||_p/||P_t f||_p) <= (p/4) log(1+(2(p-1)/p)(e^{2t}-1)) I_p(f)
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
from scipy.optimize import minimize
rng=np.random.default_rng(0); x,wx=hermegauss(70); wx=wx/wx.sum()
def H(z,D):
    h=[np.ones_like(z),z]
    for k in range(1,D): h.append((z*h[k]-np.sqrt(k)*h[k-1])/np.sqrt(k+1))
    return np.array(h[:D+1])
D=7; lev=np.arange(D+1.); HR=H(x.astype(complex),D)
for p in (2.5,4.,8.):
    r=p/(p-1); out=[]
    for tau in (.05,.3,1.):
        A=(np.exp(2*tau)+1)/2; B=(np.exp(2*tau)-1)/2; Z=np.sqrt(A)*x[:,None]+1j*np.sqrt(B)*x[None,:]; W=np.outer(wx,wx); HZ=H(Z,D)
        def q(z,u):          # log of the quotient, to be <= 0
            c=z[:D+1]+1j*z[D+1:]; a=(wx*np.abs((c*np.exp(u*lev)) @ HR)**r).sum(); b=(W*np.abs(np.tensordot(c,HZ,1))**r).sum(); return (np.log(b)-np.log(a))/r
        u=.5*np.log(1+r*B); m=[]
        for f in (1.,1.1):   # with u and with 1.1 u
            b=9.
            for _ in range(14):
                a0=(rng.normal()+1j*rng.normal())*.4; c=np.array([a0**k/np.sqrt(np.prod(np.arange(1,k+1.))) for k in range(D+1)])*np.exp(-u*0)+.05*rng.normal(size=D+1); z=np.r_[c.real,c.imag]*np.exp(-.5*u*np.tile(lev,2))
                o=minimize(q,z,args=(f*u,),method='L-BFGS-B',options=dict(maxiter=80)); b=min(b,o.fun)
            m.append(b)
        out.append("tau=%g: min log quotient %.1e (with 1.1u: %.1e)"%(tau,m[0],m[1]))
    print("(a) p=%g:"%p,"; ".join(out),flush=True)
x2,w2=hermegauss(150); w2=w2/w2.sum(); Bf=H(x2,12); l2=np.arange(13.)
for p in (3.,4.,6.,10.):
    best=(0,)
    for t in (.02,.1,.4,1.,3.,8.):
        T=p/4*np.log(1+2*(p-1)/p*(np.exp(2*t)-1))
        def g(c):
            f=c @ Bf; h=(c*np.exp(-t*l2)) @ Bf; s=(w2*np.abs(f)**p).sum(); I=(w2*np.abs(f)**(p-2)*f*((c*l2) @ Bf)).sum()/s; return -np.log(s/(w2*np.abs(h)**p).sum())/p/(T*I+1e-9)
        for _ in range(10):
            lo=rng.integers(0,8); o=minimize(g,rng.normal(size=13)*(l2>=lo)*np.exp(-rng.uniform(0,.5)*l2),method='L-BFGS-B',options=dict(maxiter=150)); best=max(best,(-o.fun,t))
    print("(b) p=%g: max of left/right side %.3f at t=%g (<= 1 claimed)"%((p,)+best),flush=True)
