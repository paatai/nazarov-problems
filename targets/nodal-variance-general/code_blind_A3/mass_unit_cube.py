# Evidence for T4 (d = 2): integrand of E m_s(Q)^2 along |x-y| = delta, for the field with uniform spectral density on the unit disc,
# F_1, F_2 with correlation r, tau^2 = 1-r^2.  Printed: integral over delta in (0,1) of  E[|det H1(x)||det H2(y)| | F1(x)=F2(y)=l, grad=0] * density * delta,
# multiplied by tau (should stay bounded as tau -> 0).
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(1)
# spectral representation by quadrature on the disc
nr,na=40,64
xr,wr=leggauss(nr); r_=(xr+1)/2; wr=wr/2
th=2*np.pi*(np.arange(na)+.5)/na
W=np.array([(a*np.cos(t),a*np.sin(t)) for a in r_ for t in th]); wt=np.array([wa*a*2*np.pi/na for a,wa in zip(r_,wr) for t in th])/np.pi
def vec(x):
    e=np.exp(1j*(W@x)); w1,w2=W.T
    return np.array([e,1j*w1*e,1j*w2*e,-w1*w1*e,-w1*w2*e,-w2*w2*e])   # F, F1, F2, F11, F12, F22
def cov(x,y): return np.real((vec(x)*wt)@vec(y).conj().T)
def integrand(delta,tau,l,n=20000):
    r=np.sqrt(1-tau*tau); x=np.zeros(2); y=np.array([delta,0.])
    C=np.block([[cov(x,x),r*cov(x,y)],[r*cov(y,x),cov(y,y)]])
    c=[0,1,2,6,7,8]; h=[3,4,5,9,10,11]; u=np.array([l,0,0,l,0,0.])
    Cc=C[np.ix_(c,c)]; Ch=C[np.ix_(h,h)]; Cx=C[np.ix_(h,c)]
    s,ld=np.linalg.slogdet(Cc); sol=np.linalg.solve(Cc,u); q=u@sol
    p=np.exp(-ld/2-q/2)/(2*np.pi)**3
    m=Cx@sol; S=Ch-Cx@np.linalg.solve(Cc,Cx.T); e,V=np.linalg.eigh((S+S.T)/2); L=V*np.sqrt(np.maximum(e,0))
    Z=m+rng.standard_normal((n,6))@L.T
    return p*np.mean(np.abs(Z[:,0]*Z[:,2]-Z[:,1]**2)*np.abs(Z[:,3]*Z[:,5]-Z[:,4]**2))
for l in (0.,1.):
    for tau in (.3,.1,.03,.01,.003):
        t=np.linspace(np.log(tau/30),0,70); d=np.exp(t); v=np.array([integrand(a,tau,l) for a in d])
        I=np.trapezoid(v*d*d,t)*2*np.pi
        print('l=%g tau=%g  tau*integral = %.4f   max of integrand*(delta+tau)^3 = %.3f'%(l,tau,tau*I,np.max(v*(d+tau)**3)),flush=True)
