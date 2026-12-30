# Curated by Paata Ivanisvili
# Proposition 4.1: at a good radius t with N large there is g with tau(g)=t and |V_phi(g)| >= c_* N^(3-d/2) mu(t)^2.
# phi = sum c (a.z)^k (odd k, null vectors a) or sinh(kappa z_1). The maximum point z0 on {t(z)=t} is found by ascent; spheres g_b = k a_t k_b, |b|<=1.
# Printed: max over b of |V|/(N^(3-d/2) mu^2) and |int F|^2/|int F^2| (the second term of V should be smaller by about N^(1-d/2)); for t -> infinity the first number tends to 2 pi^((d-2)/2).
import numpy as np
from bodies import sphere,null
from scipy.optimize import minimize
rng=np.random.default_rng(2)
def frame(p,d):
    A=p[:d]/np.linalg.norm(p[:d]);B=p[d:]-A*(A @ p[d:]);return A,B/np.linalg.norm(B)
class Phi:
    def __init__(s,T): s.T=T
    def f(s,Z): return sum(c*(Z @ a)**k for c,a,k in s.T)
    def F(s,X,g): # derivative of phi(g(cos th x + sin th e_d)) at 0
        ed=g[:,-1]; Y=X @ g[:,:-1].T; return sum(c*k*(Y @ a)**(k-1)*(ed @ a) for c,a,k in s.T)
class Sinh:
    def __init__(s,kap): s.k=kap
    def f(s,Z): return np.sinh(s.k*Z[...,0])
    def F(s,X,g): Y=X @ g[:,:-1].T; return s.k*np.cosh(s.k*Y[:,0])*g[0,-1]
def mumax(P,d,t,starts=40):
    best=None; fun=lambda p:-np.log(abs(P.f((np.cosh(t)*frame(p,d)[0]+1j*np.sinh(t)*frame(p,d)[1])[None])[0])+1e-300)
    C=[rng.normal(size=2*d) for _ in range(4000)]; C.sort(key=fun)
    for p in C[:starts]:
        r=minimize(fun,p,method='BFGS',options=dict(gtol=1e-9)); 
        if best is None or r.fun<best[0]: best=(r.fun,r.x)
    return -best[0],frame(best[1],d)
def test(P,d,t,m,name):
    L,(A,B)=mumax(P,d,t); e=.02; N=(mumax(P,d,t+e)[0]-mumax(P,d,t-e)[0])/(2*e)
    k=np.zeros((d,d));k[:,0]=A;k[:,-1]=-B; M=np.linalg.qr(np.concatenate([np.stack([A,-B],1),rng.normal(size=(d,d-2))],1))[0]; k[:,1:-1]=M[:,2:]
    if np.linalg.det(k)<0: k[:,1]*=-1
    at=np.eye(d,dtype=complex);at[0,0]=np.cosh(t);at[-1,0]=-1j*np.sinh(t);at[-1,-1]=np.cosh(t);at[0,-1]=1j*np.sinh(t)
    X,W=sphere(d-1,m); lam=N**-.5; out=[]
    bs=[np.array([b]) for b in np.linspace(-1,1,21)] if d==3 else [np.zeros(d-2)]+[r*u for r in (.25,.5,.75,1) for u in [np.array([np.cos(x),np.sin(x)]) for x in np.arange(12)*np.pi/6]]
    for b in bs:
        kb=np.eye(d); nb=np.linalg.norm(b)
        if nb>0:
            h=np.zeros(d);h[1:-1]=b/nb; ed=np.eye(d)[-1]; c,s=np.cos(lam*nb),np.sin(lam*nb); kb=np.eye(d)+(c-1)*(np.outer(h,h)+np.outer(ed,ed))+s*(np.outer(ed,h)-np.outer(h,ed))
        F=P.F(X,k @ at @ kb)*np.exp(-L); I2=(W*F*F).sum(); I1=(W*F).sum(); out.append((abs(I2-I1**2/W.sum())/N**(3-d/2),abs(I1)**2/W.sum()/abs(I2)))
    j=max(range(len(out)),key=lambda i:out[i][0]); print('d=%d %-26s t=%-4g N=%6.1f  max_b |V|/(N^(3-d/2) mu^2) = %.3f (b=0: %.3f), second/first term %.1e'%(d,name,t,N,out[j][0],out[0 if d>3 else 10][0],out[j][1]),flush=True); return out[j][0]
if __name__=='__main__':
    for d,m in ((3,600),(4,90)):
        print('limit 2 pi^((d-2)/2) = %.3f'%(2*np.pi**((d-2)/2)))
        for t in (.3,1.,3.):
            test(Sinh(40/np.sinh(t)),d,t,m,'sinh(kappa z1)')
            test(Phi([(1.,null(rng,d),41)]),d,t,m,'one power, degree 41')
            r=[test(Phi([((rng.normal()+1j*rng.normal())*np.exp(-kk*.0),null(rng,d),kk) for kk in (37,39,41) for _ in range(3)]),d,t,m,'random, degrees 37-41') for _ in range(2)]
