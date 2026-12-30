# Curated by Paata Ivanisvili
# full nonlinear field on curve 0 for curves y=j+h(kx+j pi), density 1+sigma(kx+j pi), d=2; Newton for F=0
import numpy as np
from scipy.special import kv, gamma, zeta
from numpy.polynomial.legendre import leggauss
def setup(s,M=48):
    th=2*np.pi*np.arange(M)/M; return th
def field(k,hc,sc,s,th):
    """hc[i]: coefficient of cos((2i+1)t); sc[i]: coefficient of cos((2i+2)t)"""
    h=lambda t: sum(c*np.cos((2*i+1)*t) for i,c in enumerate(hc)); sg=lambda t: sum(c*np.cos((2*i+2)*t) for i,c in enumerate(sc))
    b=s-1; nu=s/2; c1=np.sqrt(np.pi)*gamma(s/2)/gamma((s+1)/2)
    # curve 0: panels in v, graded near 0
    x,w=leggauss(16); P=200; edges=np.concatenate([[0],2*np.pi*2.0**np.arange(-22,0),np.pi*np.arange(2,2*P+1)]); edges=np.unique(edges)
    a_,b_=edges[:-1],edges[1:]; v=((b_-a_)[:,None]*(x+1)/2+a_[:,None]).ravel(); wv=((b_-a_)[:,None]*w/2).ravel(); V=edges[-1]
    H=h(th)[:,None]
    def A(sign):
        w=sign*v; q=k*sum(-2*c*np.sin((2*i+1)*(th[:,None]-w/2))*np.sin((2*i+1)*w/2) for i,c in enumerate(hc))/w; r=(1+q*q)**(-(s+1)/2)*(1+sg(th[:,None]-sign*v)); return r,q*r
    (ax,ay),(bx,by)=A(1),A(-1)
    Fx=k**(s-1)*((ax-bx)*v**-s @ wv); Fy=k**(s-1)*((ay-by)*v**-s @ wv)
    Fy+=k**(s-1)*k*2*h(th)*V**-s/s
    Fx+=k**(s-1)*sum(c*2*np.sin((2*i+2)*th)*V**-s*np.cos((2*i+2)*V)/(2*i+2) for i,c in enumerate(sc))
    # other curves
    M=len(th); D=th[:,None]-th[None,:]
    N=4000
    for j in range(1,N+1):
        for sj in (j,-j):
            hp=h(th+sj*np.pi); dens=1+sg(th+sj*np.pi); Y=h(th)[:,None]-sj-hp[None,:]; aY=np.abs(Y)
            Kx=np.zeros_like(Y); Ky=c1*np.sign(Y)*aY**-b
            if j<=14:
                for m in range(1,40):
                    z=m*k*aY
                    if z.min()>40: break
                    pre=2*np.sqrt(np.pi)/gamma(nu+.5)*(m*k/(2*aY))**nu
                    Ky+=2*Y*pre*kv(nu,z)*np.cos(m*D)
                    Kx+=2*pre*aY*kv(nu-1,z)*np.sin(m*D)
            Fx+=(Kx*dens[None,:]).mean(1); Fy+=(Ky*dens[None,:]).mean(1)
        if j==N:   # tail of sum_{|j|>N}: pairs give -2 b c1 <(w)(1+sigma)> j^{-s}, w=h(th)-h(th')
            T=zeta(s,N+1); 
            for par in (0,1):
                hp=h(th+par*np.pi); dens=1+sg(th+par*np.pi); Fy+=-b*c1*T*((h(th)[:,None]-hp[None,:])*dens[None,:]).mean(1)
    return Fx,Fy
def solve(eps,k0,s,nh=3,ns=3,it=6):
    th=setup(s); u=np.concatenate([[k0],np.zeros(nh-1),np.zeros(ns)])
    def res(u):
        Fx,Fy=field(u[0],np.concatenate([[eps],u[1:nh]]),u[nh:],s,th)
        return np.concatenate([[2*(Fy*np.cos((2*i+1)*th)).mean() for i in range(nh)],[2*(Fx*np.sin((2*i+2)*th)).mean() for i in range(ns)]]),max(abs(Fx).max(),abs(Fy).max())
    for n in range(it):
        r,mx=res(u); J=np.zeros((len(r),len(u)))
        if abs(r).max()<1e-11: break
        for i in range(len(u)): d=np.zeros(len(u)); d[i]=1e-6; J[:,i]=(res(u+d)[0]-r)/1e-6
        u=u-np.linalg.solve(J,r)
    r,mx=res(u); return u,abs(r).max(),mx
if __name__=="__main__":
    s=1.5; k0=1.858247149; th=setup(s)
    Fx,Fy=field(k0,[1e-4],[0.0],s,th); print("linear check at xi0: |Fy|/eps",abs(Fy).max()/1e-4,"|Fx|/eps",abs(Fx).max()/1e-4)
    Fx,Fy=field(3.0,[1e-4],[0.0],s,th); print("E(3) from nonlinear code",(2*(Fy*np.cos(th)).mean())/1e-4,"(formula 9.840825)")
    for eps in (0.05,0.1,0.2):
        u,r,mx=solve(eps,k0,s); print("eps",eps,"k",round(u[0],7),"(k-xi0)/eps^2 %.4f"%((u[0]-k0)/eps**2),"h3,h5",u[1:3],"sigma2,4,6",u[3:],"mode residual %.1e"%r,"max |F| on the curve %.1e"%mx,flush=True)
