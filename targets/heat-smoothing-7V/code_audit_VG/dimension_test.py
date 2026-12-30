# Curated by Paata Ivanisvili
# (A) sharpness, the functions of item (xii) of the sheet: density of f*gamma = d-th derivative of the N(0,a) density; exact flow a_t=1+(a-1)e^{-2t}
# (B) Theorem G for radial functions in R^n, p=4: minimum of E f^3 Nf/(d E f^4), levels d..d+2m
# (C) Theorem G for complex polynomials on R^2, p=4, levels d..D
import numpy as np
from scipy.optimize import minimize
from scipy.special import roots_genlaguerre, gammaln
rng=np.random.default_rng(1)
def lognorm(a,d,p):                       # log of the L^p norm of (d-th derivative of N(0,a) density)/gamma
    b=p-a*(p-1); Y=3.2*np.sqrt(d)+12; y=np.linspace(0,Y,40*d+4001)
    P0=np.ones_like(y); P1=y.copy(); L=np.zeros_like(y)      # normalised H_k/sqrt(k!) with log scaling
    for k in range(1,d):
        P0,P1=P1,(y*P1-np.sqrt(k)*P0)/np.sqrt(k+1)
        s=np.maximum(np.abs(P0),np.abs(P1)); s[s==0]=1; big=s>1e50
        P0[big]/=s[big]; P1[big]/=s[big]; L[big]+=np.log(s[big])
    e=p*(np.log(np.abs(P1)+1e-300)+L)-b*y*y/2; M=e.max()
    return -(d+1)/2*np.log(a)+(M+np.log(np.exp(e-M).sum()*(y[1]-y[0])*2*np.sqrt(a/(2*np.pi))))/p
def ratio(a,d,p,h=1e-4): return 1+2*(a-1)*(lognorm(a+h,d,p)-lognorm(a-h,d,p))/(2*h)/d
print('(A) p, 2/p, then d: minimum over a of k/d')
for p in (2.5,4,6):
    a0=p/(2*(p-1)); out=[]
    for d in (5,20,100,400,1500):
        g=a0+(p/(p-1)-a0)*np.linspace(.02,.7,18); v=[ratio(a,d,p) for a in g]; out.append('%d: %.4f'%(d,min(v)))
    print(p,round(2/p,4),'; '.join(out),flush=True)
def descend(V,NV,w,d,cplx,starts):        # rows of V: basis functions times w^{1/4}
    K=V.shape[0]
    def F(c):
        c=c[:K]+1j*c[K:] if cplx else c
        f=c @ V; g=c @ NV; A=np.abs(f)**2; D=(A*A).sum(); R=(f.conj()*g).real; Q=(A*R).sum()
        G=V @ ((2*R*f+A*g).conj())+NV @ ((A*f).conj()); H=4*V @ ((A*f).conj())
        z=(G-Q/D*H)/D; z=np.concatenate([z.real,-z.imag]) if cplx else z.real
        return Q/D/d,z/d
    best=9
    for c in starts:
        c=c/np.linalg.norm(c); r=minimize(F,c,jac=True,method='L-BFGS-B',options=dict(maxiter=4000,maxfun=6000)); best=min(best,r.fun)
    return best
print('(B) radial, p=4 (bound 2/p=0.5): n, then d: minimum')
for n in (1,2,3,6,20,100):
    al=n/2-1; out=[]
    for j0 in (1,2,4,8):
        J=j0+16; r,w=roots_genlaguerre(2*J+2,al); w=w/w.sum(); P=np.zeros((J+1,len(r))); P[0]=1; P[1]=1+al-r
        for j in range(1,J): P[j+1]=((2*j+1+al-r)*P[j]-(j+al)*P[j-1])/(j+1)
        j=np.arange(J+1); P*=np.exp(-.5*(gammaln(j+al+1)-gammaln(j+1)-gammaln(al+1)))[:,None]
        V=P[j0:]*w**.25; NV=(2*j[j0:])[:,None]*V; K=len(V)
        st=[rng.normal(size=K)*s**np.arange(K) for s in (.3,.5,.7,.85) for _ in range(6)]+[s**np.arange(K) for s in (-.8,-.5,.3,.5,.7,.85)]
        out.append('%d: %.4f'%(2*j0,descend(V,NV,w,2*j0,False,st)))
    print(n,'; '.join(out),flush=True)
print('(C) complex polynomials on R^2, p=4: levels d..D, minimum of k/d')
for d,D in ((1,5),(2,6),(3,8),(4,10)):
    x,w=np.polynomial.hermite_e.hermegauss(2*D+2); w=w/w.sum(); h=[np.ones_like(x),x]
    for k in range(1,D): h.append((x*h[k]-np.sqrt(k)*h[k-1])/np.sqrt(k+1))
    W=np.outer(w,w).ravel()**.25; ix=[(i,k-i) for k in range(d,D+1) for i in range(k+1)]
    V=np.array([np.outer(h[i],h[j]).ravel()*W for i,j in ix]); NV=np.array([i+j for i,j in ix])[:,None]*V; K=len(V)
    print(d,D,'%.4f'%descend(V,NV,None,d,True,[rng.normal(size=2*K)*np.tile([s**(i+j-d) for i,j in ix],2) for s in (.3,.6,.9) for _ in range(8)]),flush=True)
