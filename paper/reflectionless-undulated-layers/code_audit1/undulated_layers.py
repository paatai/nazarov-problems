# Curated by Paata Ivanisvili
# Paper audit 1: nonlinear test of Theorem 1.1 (d=2, w=(1,...,1)): layers y=j+(-1)^j h(kx), density 1+sigma(kx); solve F=0 on layer 0 by Newton (least squares).
import numpy as np
from scipy.special import roots_jacobi, roots_legendre, gamma, zeta
from scipy.optimize import least_squares
J0=12; NP=60; M=32
def field(th,k,s,hc,sc):
    b=s-1; c1=np.sqrt(np.pi)*gamma(s/2)/gamma((s+1)/2)
    h=lambda t:sum(c*np.cos(n*t) for n,c in hc); sg=lambda t:sum(c*np.cos(n*t) for n,c in sc)
    V=2*np.pi*NP; v=np.arange(-NP*M,NP*M+1)*2*np.pi/M; wt=np.full(v.size,2*np.pi/M); wt[0]=wt[-1]=np.pi/M
    xj,wj=roots_jacobi(80,0,1-s); a=2*np.pi; vj=(xj+1)*a/2; wj=wj*(a/2)**(2-s)      # weight v^{1-s} on [0,a]
    xl,wl=roots_legendre(20); per=np.arange(1,NP)*a; vl=(per[:,None]+(xl+1)*a/2).ravel(); wl=np.tile(wl*a/2,NP-1)
    out=[]
    t2=np.arange(M)*2*np.pi/M; hh=h(t2); ss=1+sg(t2)
    for t in np.atleast_1d(th):
        F=np.zeros(2); ht=h(t)
        A=lambda v:(lambda q,m:np.array([m,k*q*m]))((ht-h(t-v))/v,(1+((ht-h(t-v))/v*k)**2)**(-(s+1)/2)*(1+sg(t-v)))
        G=lambda v:A(v)-A(-v)
        F+=k**(s-1)*((G(vj)/vj*wj).sum(1)+(G(vl)*vl**(-s)*wl).sum(1)); F[1]+=2*k**s*ht*V**(-s)/s
        for j in range(-J0,J0+1):
            if j==0: continue
            e=(-1)**j; dy=ht-j-e*h(t-v); dx=v/k; r=(dx*dx+dy*dy)**(-(s+1)/2)*(1+sg(t-v))*wt/k
            F+=np.array([(dx*r).sum(),(dy*r).sum()]); F[1]+=2*(ht-j)*k**s*V**(-s)/s
        # far layers: zero mode only
        js=np.arange(J0+1,4001)
        for e in (1,-1):
            jj=js[(js%2==0) if e==1 else (js%2==1)][:,None]
            F[1]+=c1*(((ht+jj-e*hh)**(-b)-(jj-ht+e*hh)**(-b))*ss).mean(1).sum()
        N=4000.5; F[1]+=-2*b*c1*ht*N**(-b)/b                                      # tail of the sum over |j|>4000
        out.append(F)
    return np.array(out)
def solve(eps,s,k0):
    th=np.linspace(0.13,3.0,9)
    def res(z): k,a3,a5,b2,b4=z; return field(th,k,s,[(1,eps),(3,a3),(5,a5)],[(2,b2),(4,b4)]).ravel()
    r=least_squares(res,[k0,0,0,0,0],xtol=1e-14,ftol=1e-14,gtol=1e-14); return r.x,np.abs(res(r.x)).max()
if __name__=='__main__':
    for s,k0 in ((1.5,1.858247),(1.2,2.216)):
        lin=[np.abs(field([0.7],kk,s,[(1,1e-4)],[(2,0)])).max()/1e-4 for kk in (k0-.1,k0,k0+.1)]; print('s',s,'|F|/eps at k0-.1,k0,k0+.1:',np.round(lin,5))
        for eps in (.05,.1,.2):
            x,r=solve(eps,s,k0); print(s,eps,'k %.6f a3 %.3e a5 %.2e sigma2 %.3e sigma4 %.2e'%tuple(x),'max residual %.1e'%r,' (k-k0)/eps^2 %.4f sigma2/eps^2 %.4f a3/eps^3 %.4f'%((x[0]-k0)/eps**2,x[3]/eps**2,x[1]/eps**3))
