# Curated by Paata Ivanisvili
# (I)  pointwise on the cube: r(s) = P_{rho-s}|P_s f|^2 (y):  (1-exp(-2(rho-s))) * (-d/ds log r) is nonincreasing in s, every y, every complex f
# (II) Phi(s) = E(P_{lam s}|P_s f|^2)^{p/2}, 2<p<=4: D = -(log Phi)' satisfies D' <= 2/(exp(2 lam s)-1) D , i.e. D(s) (1-exp(-2 lam s))^{-1/lam} is nonincreasing
import numpy as np
from scipy.optimize import minimize
class C:
    def __init__(s,n):
        N=2**n;s.N=N;s.H=np.array([[(-1.)**bin(x&k).count('1') for k in range(N)] for x in range(N)]);s.w=np.array([bin(k).count('1') for k in range(N)])
    def P(s,t,f):return s.H @ (np.exp(-t*s.w)*(s.H @ f/s.N))
    def L(s,f):return s.H @ (s.w*(s.H @ f/s.N))      # N f
def test1(c,f,rho,s):
    g=c.P(s,f);W=lambda u:np.real(c.P(rho-s,u));Ng=c.L(g);N2=c.L(Ng);F=np.abs(g)**2
    dF=-2*np.real(np.conj(g)*Ng);d2=2*np.abs(Ng)**2+2*np.real(np.conj(g)*N2)
    r=W(F);r1=W(dF)+np.real(c.L(r));r2=W(d2)+2*np.real(c.L(W(dF)))+np.real(c.L(c.L(r)))
    a=2/(np.exp(2*(rho-s))-1);return (r*r2-r1**2-a*r*r1)/(r*r2+r1**2+1e-300)    # must be >= 0
def test2(c,f,p,lam,s):
    P=p/2;g=c.P(s,f);Ng=c.L(g);N2=c.L(Ng);F=np.abs(g)**2;W=lambda u:np.real(c.P(lam*s,u))
    dF=-2*np.real(np.conj(g)*Ng);d2=2*np.abs(Ng)**2+2*np.real(np.conj(g)*N2);R=W(F);R1=W(dF)-lam*np.real(c.L(R));R2=W(d2)-2*lam*np.real(c.L(W(dF)))+lam**2*np.real(c.L(c.L(R)))
    I=np.mean(R**P);I1=P*np.mean(R**(P-1)*R1);I2=P*np.mean(R**(P-1)*R2)+P*(P-1)*np.mean(R**(P-2)*R1**2);D=-I1/I;Dp=-(I2/I-(I1/I)**2);a=2/(np.exp(2*lam*s)-1)
    return (a*D-Dp)/(a*D+abs(Dp)+1e-300)                                       # must be >= 0
if __name__=="__main__":
    rng=np.random.default_rng(0)
    for n in (1,2,3,4,5):
        c=C(n);m1=9;m2=9
        for t in range(1500):
            f=(rng.normal(size=c.N)+1j*(t%2)*rng.normal(size=c.N))*np.exp((t%4)*.7*rng.normal(size=c.N));rho=np.exp(rng.uniform(-4,1));s=rho*rng.random()*.98
            m1=min(m1,test1(c,f,rho,s).min());m2=min(m2,test2(c,f,rng.uniform(2.01,4),np.exp(rng.uniform(-2,3)),np.exp(rng.uniform(-5,0))))
        print('n',n,'random: min (I) %.2e   min (II) %.2e'%(m1,m2),flush=True)
    for n in (2,3):
        c=C(n);b1=b2=9
        for t in range(12):
            z=np.r_[rng.normal(size=2*c.N),rng.uniform(-3,0),rng.normal()]
            q=minimize(lambda z:test1(c,z[:c.N]+1j*z[c.N:2*c.N],np.exp(np.clip(z[-2],-5,1)),np.exp(np.clip(z[-2],-5,1))/(1+np.exp(-z[-1]))).min(),z,method='Nelder-Mead',options=dict(maxiter=4000,adaptive=True));b1=min(b1,q.fun)
            z=np.r_[rng.normal(size=2*c.N),rng.uniform(-3,0),rng.normal(),rng.normal()]
            q=minimize(lambda z:test2(c,z[:c.N]+1j*z[c.N:2*c.N],2+2/(1+np.exp(-z[-1])),np.exp(np.clip(z[-2],-3,4)),np.exp(np.clip(z[-3],-6,1))),z,method='Nelder-Mead',options=dict(maxiter=4000,adaptive=True));b2=min(b2,q.fun)
        print('n',n,'adversarial: min (I) %.2e   min (II) %.2e'%(b1,b2),flush=True)
