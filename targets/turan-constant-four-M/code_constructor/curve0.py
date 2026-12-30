# Curated by Paata Ivanisvili
# genus-0 (nodal) spectral curve: k clusters (mu_j, sigma_j), r atoms (t_i, tau_i).
# z(w)=a0+w+sum_{j>=2} beta_j/(w-om_j) (infinity_1 at w=infinity), zeta(w)=i mu_1+sum_i b_i/(w-v_i)
# equations: z(v_i)=t_i, b_i z'(v_i)=tau_i, zeta(om_j)=i mu_j, beta_j zeta'(om_j)=sigma_j (j>=2)
import numpy as np
from scipy.optimize import fsolve
class Curve:
    def __init__(s,mu,sig,t,tau): s.mu=np.array(mu,float); s.sig=np.array(sig,float); s.t=np.array(t,float); s.tau=np.array(tau,float); s.k=len(mu); s.r=len(t)
    def unpack(s,X):
        k,r=s.k,s.r; return X[0],X[1:k],X[k:2*k-1],X[2*k-1:2*k-1+r],X[2*k-1+r:2*k-1+2*r]   # a0,beta,om,v,b
    def z(s,X,w): a,be,om,v,b=s.unpack(X); w=np.asarray(w); return a+w+sum(be[j]/(w-om[j]) for j in range(s.k-1))
    def dz(s,X,w): a,be,om,v,b=s.unpack(X); w=np.asarray(w); return 1-sum(be[j]/(w-om[j])**2 for j in range(s.k-1))
    def ze(s,X,w): a,be,om,v,b=s.unpack(X); w=np.asarray(w); return 1j*s.mu[0]+sum(b[i]/(w-v[i]) for i in range(s.r))
    def dze(s,X,w): a,be,om,v,b=s.unpack(X); w=np.asarray(w); return -sum(b[i]/(w-v[i])**2 for i in range(s.r))
    def U(s,X,w):   # Re int zeta dz
        a,be,om,v,b=s.unpack(X); w=np.asarray(w,complex)
        # partial fractions of zeta(w) z'(w): residues tau_i at v_i, -sigma_j at om_j, plus double poles i mu_j(-beta_j)/(w-om_j)^2 ... integrate directly
        val=np.real(1j*s.mu[0]*w)+sum(s.tau[i]*np.log(np.abs(w-v[i])) for i in range(s.r))
        for j in range(s.k-1): val=val-s.sig[j+1]*np.log(np.abs(w-om[j]))+np.real(1j*s.mu[j+1]*be[j]/(w-om[j]))
        return val
    def eqs(s,X,mu):
        a,be,om,v,b=s.unpack(X); e=[]
        e+=list(s.z(X,v)-s.t); e+=list(b*s.dz(X,v)-s.tau)
        old=s.mu; s.mu=mu; e+=list(s.ze(X,om)-1j*mu[1:]); s.mu=old
        e+=list(be*s.dze(X,om)-s.sig[1:]); e.append((s.tau*v).sum()); return np.array(e)
    def solve(s,steps=60,s0=0.02):
        # start: all mu scaled by small factor; r atoms look like one atom at mean for large |w|
        k,r=s.k,s.r; muc=s.mu-s.mu[0]; tb=(s.t*s.tau).sum(); f=lambda x:np.concatenate([np.real(s.eqs(x[:len(x)//2]+1j*x[len(x)//2:],mu)),np.imag(s.eqs(x[:len(x)//2]+1j*x[len(x)//2:],mu))])
        # one-atom curve: z-tb = sum sigma_j/(zeta-i mu_j); coordinate w = sigma_1/(zeta-i mu_1) + const
        th=np.concatenate([np.geomspace(s0,.3,20)[:-1],np.linspace(.3,1,steps)]); X=None
        for q in th:
            mu=s.mu[0]+muc*q
            if X is None:
                m=1j*(mu-mu[0]); om=s.sig[0]/m[1:]; be=-s.sig[1:]*s.sig[0]/m[1:]**2; a0=tb-(s.sig[1:]/m[1:]*(-1)).sum()*0
                # zeta-i mu_1 = sigma_1/w ; sigma_j/(sigma_1/w - m_j) = sigma_j w/(sigma_1-m_j w) = -sigma_j/m_j - (sigma_j sigma_1/m_j^2)/(w-sigma_1/m_j)
                a0=tb-(s.sig[1:]/m[1:]).sum()
                v=[]; b=[]
                # near w=0 region: z = tb + w(1+sum sigma_j/sigma_1)=tb+w/sigma_1
                v=(s.t-tb)*s.sig[0]; b=s.tau*s.sig[0]; X=np.concatenate([[a0],be,om,v,b]).astype(complex)
            x=np.concatenate([X.real,X.imag]); sol,info,ier,msg=fsolve(f,x,full_output=True,xtol=1e-13)
            res=np.abs(f(sol)).max()
            if res>1e-8: s.fail=(q,res); return None
            X=sol[:len(sol)//2]+1j*sol[len(sol)//2:]
        s.X=X; return X
if __name__=="__main__":
    C=Curve([-.5,.5],[.5,.5],[.3,.8],[.4,.6]); X=C.solve(); print(X, np.abs(C.eqs(X,C.mu)).max())
    from kernelE import *
    n=121; cl=[(-.5*n,60),(.5*n,61)]; T=[.3+1e-9*j for j in range(48)]+[.8+1e-9*j for j in range(72)]
    F=Fam(cl,T,0.0,prec=9000)
    # physical w at real x near 0..: invert z(w)=x by Newton from w=(x-tb)*sig1
    def wphys(x,start):
        w=start
        for _ in range(60): w=w-(C.z(X,w)-x)/C.dz(X,w)
        return w
    tb=.6; g=[]
    for x in (0.0,0.1,0.55,0.95): w=wphys(x,(x-tb)*.5+0j); g.append((x,C.U(X,w),F.logq(x)/n)); 
    for a in g: print(a, a[1]-g[0][1], a[2]-g[0][2])
