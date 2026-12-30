# Curated by Paata Ivanisvili
# Theorem 1.1(b): minimise the quotient; variables = coefficients in an L2(dx)-orthonormal basis of the space f*gamma^(1/p)
import numpy as np, sys, math, time
from scipy.optimize import minimize
def herm(x,D,p):
    H=np.zeros((D+1,len(x))); H[0]=np.exp(-x*x/(2*p))
    H[1]=x*H[0]
    for k in range(1,D): H[k+1]=(x*H[k]-math.sqrt(k)*H[k-1])/math.sqrt(k+1)
    return H
def setup(n,p,d,D,m):
    R=math.sqrt(2*p*D)+4; x=np.linspace(-R,R,m); h=x[1]-x[0]; H=herm(x,D,p)
    if n==1:
        B=H[d:D+1]; lev=np.arange(d,D+1.); W=np.full(m,h)
    else:
        idx=[(i,j) for i in range(D+1) for j in range(D+1) if d<=i+j<=D]
        B=np.array([np.outer(H[i],H[j]).ravel() for i,j in idx]); lev=np.array([float(i+j) for i,j in idx]); W=np.full(m*m,h*h)
    nb=np.linalg.norm(B,axis=1,keepdims=True); B=B/nb
    Q,Rr=np.linalg.qr(B.T)            # columns of Q: orthonormal basis
    B2=Q.T; L=(B.T*lev) @ np.linalg.inv(Rr)   # L: values of N applied to the basis
    return B2,L.T,W/ h**n
def run(n,p,d,D,cplx,rng,m,tries):
    B,NB,W=setup(n,p,d,D,m); q=len(B); best=9
    def fg(v):
        c=v[:q]+1j*v[q:] if cplx else v
        f=c @ B; g=c @ NB; a2=np.abs(f)**2+1e-30; ap=a2**((p-2)/2)
        re=(np.conj(f)*g).real
        den=np.sum(ap*a2); num=np.sum(ap*re)
        G1=B @ ((p-2)*ap/a2*re*f+ap*g)+NB @ (ap*f); G2=B @ (p*ap*f)
        G=(G1*den-num*G2)/den**2/d
        return num/den/d,(np.concatenate([G.real,G.imag]) if cplx else G.real)
    for _ in range(tries):
        v=rng.normal(size=q*(2 if cplx else 1)); v/=np.linalg.norm(v)
        r=minimize(fg,v,jac=True,method='L-BFGS-B',options=dict(maxiter=400))
        best=min(best,r.fun)
    return best
if __name__=='__main__':
    p=float(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2]))
    for n,d,D,m,t in ((1,2,16,1200,4),(1,8,40,2000,4),(1,32,90,3000,3),(2,1,6,110,3),(2,3,9,120,3),(2,6,12,130,2)):
        t0=time.time()
        a=run(n,p,d,D,False,rng,m,t); b=run(n,p,d,D,True,rng,m,t)
        print('p=%g 2/p=%.4f n=%d d=%d D=%d real %.4f complex %.4f  (%.0fs)'%(p,2/p,n,d,D,a,b,time.time()-t0),flush=True)
